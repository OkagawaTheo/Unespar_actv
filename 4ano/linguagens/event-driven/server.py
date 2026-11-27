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
        return "endereco desconhecido"
    return f"{address[0]}:{address[1]}"


async def distribute_message(message: bytes) -> None:
    recipients = tuple(clients)
    delivered_to: list[str] = []
    failed_for: list[str] = []

    for writer in recipients:
        if writer.is_closing():
            continue
        info = clients.get(writer)
        name = info.name if info is not None else "desconhecido"
        try:
            writer.write(message)
            await writer.drain()
            delivered_to.append(name)
        except ConnectionError:
            failed_for.append(name)

    recipients_text = ", ".join(delivered_to) if delivered_to else "nenhum"
    bus.trace(
        f"BROADCAST | enviados={len(delivered_to)} "
        f"| destinatarios={recipients_text}"
    )
    for name in failed_for:
        bus.trace(f"ERRO_ENVIO | destinatario={name}")


async def log_client_connected(data: dict) -> None:
    bus.trace(
        f"DADOS | usuario={data['name']} "
        f"| endereco={describe_address(data['address'])}"
    )


async def announce_client_connected(data: dict) -> None:
    message = f"*** {data['name']} entrou no chat. ***\n".encode("utf-8")
    bus.trace(f"ACAO | notificar entrada de {data['name']}")
    await distribute_message(message)


async def log_message_received(data: dict) -> None:
    bus.trace(
        f"DADOS | usuario={data['name']} | mensagem={data['text']}"
    )


async def forward_message(data: dict) -> None:
    message = f"{data['name']}: {data['text']}\n".encode("utf-8")
    bus.trace(f"ACAO | encaminhar mensagem de {data['name']}")
    await distribute_message(message)


async def log_client_disconnected(data: dict) -> None:
    bus.trace(
        f"DADOS | usuario={data['name']} "
        f"| endereco={describe_address(data['address'])}"
    )


async def announce_client_disconnected(data: dict) -> None:
    message = f"*** {data['name']} saiu do chat. ***\n".encode("utf-8")
    bus.trace(f"ACAO | notificar saida de {data['name']}")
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
                f"[CONEXAO RECUSADA] identificacao invalida "
                f"de {describe_address(address)}",
                flush=True,
            )
            return

        client_info = ClientInfo(name=name, address=address)
        clients[writer] = client_info
        await bus.publish(
            "cliente_conectado",
            {"name": name, "address": address},
            source="server.handle_client()",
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
                source="server.handle_client()",
            )
    except (ConnectionError, UnicodeDecodeError) as error:
        print(
            f"[CONEXAO] erro com {describe_address(address)}: {error}",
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
                source="server.handle_client()",
            )

        writer.close()
        try:
            await writer.wait_closed()
        except ConnectionError as error:
            print(f"[CONEXAO] erro ao fechar: {error}", flush=True)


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
