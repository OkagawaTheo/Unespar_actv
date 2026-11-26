import asyncio
from collections.abc import Awaitable, Callable
from datetime import datetime
from typing import Any

EventData = dict[str, Any]
Handler = Callable[[EventData], Awaitable[None]]
QueuedEvent = tuple[int, str, EventData]


class EventBus:
    def __init__(self) -> None:
        self._handlers: dict[str, list[Handler]] = {}
        self._queue: asyncio.Queue[QueuedEvent] = asyncio.Queue()
        self._next_event_id = 0

    @staticmethod
    def _log(message: str) -> None:
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] {message}", flush=True)

    def subscribe(self, event_name: str, handler: Handler) -> None:
        self._handlers.setdefault(event_name, []).append(handler)
        self._log(
            f"HANDLER REGISTRADO | evento={event_name} "
            f"| handler={handler.__name__}"
        )

    async def publish(self, event_name: str, data: EventData) -> None:
        self._next_event_id += 1
        event_id = self._next_event_id
        await self._queue.put((event_id, event_name, data))
        self._log(
            f"ENFILEIRADO | id={event_id} | evento={event_name} "
            f"| aguardando={self._queue.qsize()}"
        )

    async def dispatch_forever(self) -> None:
        while True:
            event_id, event_name, data = await self._queue.get()
            failed_handlers = 0

            try:
                self._log(
                    f"PROCESSANDO | id={event_id} | evento={event_name} "
                    f"| aguardando={self._queue.qsize()}"
                )
                handlers = self._handlers.get(event_name, [])

                if not handlers:
                    self._log(f"SEM HANDLERS | id={event_id} | evento={event_name}")
                else:
                    for handler in handlers:
                        self._log(
                            f"CHAMANDO | id={event_id} "
                            f"| handler={handler.__name__}"
                        )
                        try:
                            await handler(data)
                        except Exception as error:
                            failed_handlers += 1
                            self._log(
                                f"ERRO NO HANDLER | id={event_id} "
                                f"| handler={handler.__name__} "
                                f"| {type(error).__name__}: {error}"
                            )
                        else:
                            self._log(
                                f"HANDLER FINALIZADO | id={event_id} "
                                f"| handler={handler.__name__}"
                            )

                status = "COM ERROS" if failed_handlers else "OK"
                self._log(
                    f"EVENTO FINALIZADO | id={event_id} "
                    f"| evento={event_name} | status={status}"
                )
            finally:
                self._queue.task_done()

    async def join(self) -> None:
        await self._queue.join()
