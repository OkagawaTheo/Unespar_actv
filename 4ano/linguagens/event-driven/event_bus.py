import asyncio
from collections.abc import Awaitable, Callable
from contextvars import ContextVar
from datetime import datetime
from typing import Any

EventData = dict[str, Any]
Handler = Callable[[EventData], Awaitable[None]]
QueuedEvent = tuple[int, str, EventData, str]


class EventBus:
    def __init__(self) -> None:
        self._handlers: dict[str, list[Handler]] = {}
        self._queue: asyncio.Queue[QueuedEvent] = asyncio.Queue()
        self._next_event_id = 0
        self._active_event_id: ContextVar[int | None] = ContextVar(
            f"active_event_id_{id(self)}",
            default=None,
        )

    @staticmethod
    def _write_log(message: str) -> None:
        if not message:
            print(flush=True)
            return
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] {message}", flush=True)

    @staticmethod
    def _handler_name(handler: Handler) -> str:
        return handler.__name__

    def trace(self, message: str) -> None:
        event_id = self._active_event_id.get()
        prefix = f"EVENTO {event_id:04d} |" if event_id is not None else "BUS |"
        self._write_log(f"{prefix} {message}")

    def subscribe(self, event_name: str, handler: Handler) -> None:
        self._handlers.setdefault(event_name, []).append(handler)
        self._write_log(
            f"BUS | SUBSCRIBE | evento={event_name} "
            f"| handler={self._handler_name(handler)}"
        )

    async def publish(
        self,
        event_name: str,
        data: EventData,
        source: str = "origem não informada",
    ) -> None:
        self._next_event_id += 1
        event_id = self._next_event_id
        self._write_log("")
        self._write_log(
            f"EVENTO {event_id:04d} | PUBLICAÇÃO "
            f"| evento={event_name} | origem={source}"
        )
        await self._queue.put((event_id, event_name, data, source))
        self._write_log(
            f"EVENTO {event_id:04d} | FILA "
            f"| asyncio.Queue.put | aguardando={self._queue.qsize()}"
        )

    async def dispatch_forever(self) -> None:
        while True:
            event_id, event_name, data, source = await self._queue.get()
            failed_handlers = 0
            token = self._active_event_id.set(event_id)

            try:
                self.trace(
                    f"DISPATCH | evento={event_name} "
                    f"| origem={source} | aguardando={self._queue.qsize()}"
                )
                handlers = self._handlers.get(event_name, [])

                if not handlers:
                    self.trace("SEM HANDLERS")
                else:
                    self.trace(f"HANDLERS | quantidade={len(handlers)}")
                    for position, handler in enumerate(handlers, start=1):
                        handler_name = self._handler_name(handler)
                        self.trace(
                            f"HANDLER {position}/{len(handlers)} "
                            f"| nome={handler_name}"
                        )
                        try:
                            await handler(data)
                        except Exception as error:
                            failed_handlers += 1
                            self.trace(
                                f"ERRO | handler={handler_name} "
                                f"| {type(error).__name__}: {error}"
                            )
                        else:
                            self.trace(f"HANDLER CONCLUÍDO | nome={handler_name}")

                status = "COM ERROS" if failed_handlers else "OK"
                self.trace(f"FIM | status={status}")
                self._write_log("")
            finally:
                self._active_event_id.reset(token)
                self._queue.task_done()

    async def join(self) -> None:
        await self._queue.join()
