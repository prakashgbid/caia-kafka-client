"""caia-kafka-client: best-effort async + sync Kafka publishers.

Extracted from caia-jira-bridge/app/kafka_client.py,
caia-orchestrator/app/kafka_pub.py, caia-scheduler/app/kafka_client.py,
caia-self-healer/app/audit.py.

Contract: publish MUST NOT raise into the caller; a broker outage
must never fail a business operation. Failures are logged + return False.
"""
from .async_publisher import AsyncKafkaPublisher
from .sync_publisher import SyncKafkaPublisher

__all__ = ["AsyncKafkaPublisher", "SyncKafkaPublisher"]
__version__ = "0.1.0"
