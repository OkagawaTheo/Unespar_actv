import asyncio
import unittest

from event_bus import EventBus


class EventBusTests(unittest.IsolatedAsyncioTestCase):
    async def test_events_are_processed_fifo_and_handlers_in_subscription_order(self) -> None:
        bus = EventBus()
        handled: list[str] = []

        async def first_handler(data: dict) -> None:
            handled.append(f"first:{data['value']}")

        async def second_handler(data: dict) -> None:
            handled.append(f"second:{data['value']}")

        bus.subscribe("sample", first_handler)
        bus.subscribe("sample", second_handler)
        dispatcher = asyncio.create_task(bus.dispatch_forever())

        try:
            await bus.publish("sample", {"value": "A"})
            await bus.publish("sample", {"value": "B"})
            await asyncio.wait_for(bus.join(), timeout=1)

            self.assertEqual(
                handled,
                ["first:A", "second:A", "first:B", "second:B"],
            )
        finally:
            dispatcher.cancel()
            await asyncio.gather(dispatcher, return_exceptions=True)


if __name__ == "__main__":
    unittest.main()
