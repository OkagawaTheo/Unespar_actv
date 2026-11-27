import asyncio
from config import IP_LOCAL, PORT


def ler_mensagem() -> str:
    texto = input("> ")
    print("\033[1A\r\033[2K", end="", flush=True)
    return texto


async def receber_mensagens(leitor: asyncio.StreamReader) -> None:
    while True:
        mensagem = await leitor.readline()

        if not mensagem:
            break

        print(f"\n{mensagem.decode().rstrip()}\n> ", end="", flush=True)


async def enviar_mensagens(
    escritor: asyncio.StreamWriter,
) -> None:

    while True:
        texto = await asyncio.to_thread(ler_mensagem)

        if texto.strip().lower() == "/sair":
            break

        if texto.strip():
            mensagem = f"{texto.strip()}\n"
            escritor.write(mensagem.encode("utf-8"))
            await escritor.drain()

async def main() -> None:
    nome = (await asyncio.to_thread(input, "Seu nome: ")).strip()
    if not nome or len(nome) > 30 or "\n" in nome or "\r" in nome:
        print("O nome precisa ter entre 1 e 30 caracteres.")
        return

    leitor, escritor = await asyncio.open_connection(IP_LOCAL, PORT)
    escritor.write(f"JOIN:{nome}\n".encode("utf-8"))
    await escritor.drain()

    print(f"\n=== Chat conectado como: {nome} ===")
    print("Digite /sair para sair.")

    recebimento_fila = asyncio.create_task(receber_mensagens(leitor))

    try:
        await enviar_mensagens(escritor)
    finally:
        escritor.close()
        await escritor.wait_closed()
        recebimento_fila.cancel()
        await asyncio.gather(
            recebimento_fila,
            return_exceptions=True,
        )

if __name__ == "__main__":
    asyncio.run(main())
