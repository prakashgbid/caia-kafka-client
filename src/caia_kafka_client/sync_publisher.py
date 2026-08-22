from __future__ import annotations
import json
import logging
from typing import Any

log = logging.getLogger("caia_kafka_client.sync")

try:
    from confluent_kafka import Producer as _CKProducer  # type: ignore
    _BACKEND = "confluent"
except Exception:
    _CKProducer = None
    try:
        from kafka import KafkaProducer as _KProducer  # type: ignore
        _BACKEND = "kafka-python"
    except Exception:
        _KProducer = None
        _BACKEND = "none"


class SyncKafkaPublisher:
    def __init__(self, bootstrap: str) -> None:
        self._bootstrap = bootstrap
        self._prod = None
        self.backend = _BACKEND

    def _ensure(self):
        if self._prod is not None:
            return self._prod
        if _BACKEND == "confluent":
            try:
                self._prod = _CKProducer({"bootstrap.servers": self._bootstrap})
            except Exception as e:
                log.warning("confluent-kafka init failed: %s", e)
                self._prod = None
        elif _BACKEND == "kafka-python":
            try:
                self._prod = _KProducer(
                    bootstrap_servers=self._bootstrap,
                    value_serializer=lambda v: json.dumps(v, default=str).encode(),
                    request_timeout_ms=5000,
                    max_block_ms=5000,
                )
            except Exception as e:
                log.warning("kafka-python init failed: %s", e)
                self._prod = None
        return self._prod

    def publish(self, topic: str, payload: dict[str, Any]) -> bool:
        p = self._ensure()
        if p is None:
            return False
        try:
            if _BACKEND == "confluent":
                p.produce(topic, json.dumps(payload, default=str).encode())
                p.poll(0)
            else:
                p.send(topic, payload)
            return True
        except Exception as e:
            log.warning("kafka sync publish fail topic=%s err=%s", topic, e)
            return False
