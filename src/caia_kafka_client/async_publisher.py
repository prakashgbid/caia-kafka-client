from __future__ import annotations
import asyncio
import json
import logging
import time
from typing import Any

log = logging.getLogger("caia_kafka_client.async")

try:
    from aiokafka import AIOKafkaProducer
except Exception:
    AIOKafkaProducer = None  # type: ignore


class AsyncKafkaPublisher:
    def __init__(self, bootstrap: str, *, acks: int | str = 1, request_timeout_ms: int = 5000) -> None:
        if AIOKafkaProducer is None:
            raise RuntimeError("aiokafka is not installed")
        self._bootstrap = bootstrap
        self._acks = acks
        self._timeout_ms = request_timeout_ms
        self._prod: AIOKafkaProducer | None = None
        self._lock = asyncio.Lock()

    async def start(self) -> None:
        async with self._lock:
            if self._prod is None:
                self._prod = AIOKafkaProducer(
                    bootstrap_servers=self._bootstrap,
                    value_serializer=lambda v: json.dumps(v, default=str).encode(),
                    acks=self._acks,
                    request_timeout_ms=self._timeout_ms,
                )
                try:
                    await self._prod.start()
                except Exception as e:
                    log.warning("kafka start failed: %s", e)
                    self._prod = None

    async def stop(self) -> None:
        if self._prod is not None:
            try:
                await self._prod.stop()
            finally:
                self._prod = None

    async def publish(self, topic: str, payload: dict[str, Any], *, key: str | None = None, timeout: float = 5.0) -> bool:
        if self._prod is None:
            await self.start()
        if self._prod is None:
            return False
        payload.setdefault("emitted_at", time.time())
        try:
            k = key.encode() if key else None
            await asyncio.wait_for(self._prod.send_and_wait(topic, payload, key=k), timeout=timeout)
            return True
        except Exception as e:
            log.warning("kafka publish fail topic=%s err=%s", topic, e)
            return False
