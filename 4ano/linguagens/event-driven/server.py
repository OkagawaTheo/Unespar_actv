import asyncio
from dataclasses import dataclass

from config import IP_LOCAL, PORT
from event_bus import EventBus

Address = tuple[str, int] | None


@dataclass(frozen=True)
class ClientInfo:
    name: str
    address: Address


clients: dict[asyncio.StreamWriter, ClientInfo] = {}
bus = EventBus()


def describe_address(address: Address) -> str:
    if address is None:
        return "endereço desconhecido"
    return f"{address[0]}:{address[1]}"


async def distribute_message(message: bytes) -> None:
    recipients = tuple(clients)
    print(f"[BROADCAST] enviando para {len(recipients)} cliente(s)", flush=True)

    for writer in recipients:
        if writer.is_closing():
            continue
        try:
            writer.write(message)
            await writer.drain()
        except ConnectionError as error:
            info = clients.get(writer)
            name = info.name if info is not None else "desconhecido"
            print(f"[BROADCAST] falha ao enviar para {name}: {error}", flush=True)


async def log_client_connected(data: dict) -> None:
    print(
        f"[CHAT] entrou: {data['name']} "
        f"({describe_address(data['address'])})",
        flush=True,
    )


async def announce_client_connected(data: dict) -> None:
    message = f"*** {data['name']} entrou no chat. ***\n".encode("utf-8")
    await distribute_message(message)


async def log_message_received(data: dict) -> None:
    print(
        f"[CHAT] mensagem de {data['name']} "
        f"({describe_address(data['address'])}): {data['text']}",
        flush=True,
    )


async def forward_message(data: dict) -> None:
    message = f"{data['name']}: {data['text']}\n".encode("utf-8")
    await distribute_message(message)


async def log_client_disconnected(data: dict) -> None:
    print(
        f"[CHAT] saiu: {data['name']} "
        f"({describe_address(data['address'])})",
        flush=True,
    )


async def announce_client_disconnected(data: dict) -> None:
    message = f"*** {data['name']} saiu do chat. ***\n".encode("utf-8")
    await distribute_message(message)


bus.subscribe("cliente_conectado", log_client_connected)
bus.subscribe("cliente_conectado", announce_client_connected)
bus.subscribe("mensagem_recebida", log_message_received)
bus.subscribe("mensagem_recebida", forward_message)
bus.subscribe("cliente_desconectado", log_client_disconnected)
bus.subscribe("cliente_desconectado", announce_client_disconnected)


async def handle_client(
    reader: asyncio.StreamReader,
    writer: asyncio.StreamWriter,
) -> None:
    address: Address = writer.get_extra_info("peername")
    client_info: ClientInfo | None = None

    try:
        identification = await reader.readline()
        if not identification:
            return

        decoded_identification = identification.decode("utf-8").rstrip("\r\n")
        prefix, separator, name = decoded_identification.partition(":")
        name = name.strip()

        if prefix != "JOIN" or not separator or not name or len(name) > 30:
            print(
                f"[CONEXÃO RECUSADA] identificação inválida "
                f"de {describe_address(address)}",
                flush=True,
            )
            return

        client_info = ClientInfo(name=name, address=address)
        clients[writer] = client_info
        await bus.publish(
            "cliente_conectado",
            {"name": name, "address": address},
        )

        while line := await reader.readline():
            text = line.decode("utf-8").strip()
            if not text:
                continue

            await bus.publish(
                "mensagem_recebida",
                {
                    "name": client_info.name,
                    "address": client_info.address,
                    "text": text,
                },
            )
    except (ConnectionError, UnicodeDecodeError) as error:
        print(
            f"[CONEXÃO] erro com {describe_address(address)}: {error}",
            flush=True,
        )
    finally:
        disconnected_info = clients.pop(writer, None)
        if disconnected_info is not None:
            await bus.publish(
                "cliente_desconectado",
                {
                    "name": disconnected_info.name,
                    "address": disconnected_info.address,
                },
            )

        writer.close()
        try:
            await writer.wait_closed()
        except ConnectionError as error:
            print(f"[CONEXÃO] erro ao fechar: {error}", flush=True)


async def main() -> None:
    dispatcher = asyncio.create_task(
        bus.dispatch_forever(),
        name="event-dispatcher",
    )

    try:
        server = await asyncio.start_server(handle_client, IP_LOCAL, PORT)
        print(f"Servidor criado em {IP_LOCAL}:{PORT}", flush=True)

        async with server:
            await server.serve_forever()
    finally:
        await bus.join()
        dispatcher.cancel()
        await asyncio.gather(dispatcher, return_exceptions=True)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nServidor encerrado.", flush=True)
