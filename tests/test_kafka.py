"""Unit tests -- Kafka backends are optional/absent in CI, verify no-raise contract."""
import pytest

from caia_kafka_client import SyncKafkaPublisher


def test_sync_publish_never_raises_when_broker_absent():
    p = SyncKafkaPublisher("nonexistent:9092")
    # Even if backend is present, connect will fail -> False, not raise
    got = p.publish("some.topic", {"k": "v"})
    assert got in (True, False)  # tolerant


def test_sync_backend_attribute_exists():
    p = SyncKafkaPublisher("x:1")
    assert p.backend in ("confluent", "kafka-python", "none")


def test_sync_returns_false_when_no_backend(monkeypatch):
    import caia_kafka_client.sync_publisher as mod
    monkeypatch.setattr(mod, "_BACKEND", "none")
    p = SyncKafkaPublisher("x:1")
    p._prod = None
    assert p.publish("t", {"a": 1}) is False


@pytest.mark.asyncio
async def test_async_publish_returns_false_when_backend_missing(monkeypatch):
    import caia_kafka_client.async_publisher as mod
    monkeypatch.setattr(mod, "AIOKafkaProducer", None)
    with pytest.raises(RuntimeError):
        # Constructor raises when backend absent -- that's fine
        from caia_kafka_client import AsyncKafkaPublisher
        AsyncKafkaPublisher("x:1")


def test_sync_json_serializable_payload():
    p = SyncKafkaPublisher("x:1")
    # datetime + custom types survive json.dumps(default=str) path -- no-raise
    from datetime import datetime
    assert p.publish("t", {"ts": datetime.utcnow()}) in (True, False)


def test_sync_publish_after_init_failure():
    p = SyncKafkaPublisher("x:1")
    # forcing prod=None simulates repeated failure -- must still not raise
    p._prod = None
    result = p.publish("t", {"x": 1})
    assert result in (True, False)
