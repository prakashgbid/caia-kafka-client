# caia-kafka-client

[![CI](https://github.com/prakashgbid/caia-kafka-client/actions/workflows/ci.yml/badge.svg)](https://github.com/prakashgbid/caia-kafka-client/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](https://www.apache.org/licenses/LICENSE-2.0)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/downloads/)

> **⚠️ Alpha (pre-1.0.0).** This library is under active development and the
> public API may change without notice. External contributions are currently
> limited to the core team until the **Stable v1.0.0** milestone is reached. See
> [CONTRIBUTING.md](CONTRIBUTING.md) for the stability bar and governance model.

`caia-kafka-client` ships best-effort async (`aiokafka`) and sync
(`confluent-kafka` / `kafka-python`) Kafka publisher helpers for CAIA services.
It is extracted from the Kafka publishing code previously duplicated across
`caia-jira-bridge/app/kafka_client.py`, `caia-orchestrator/app/kafka_pub.py`,
`caia-scheduler/app/kafka_client.py`, and `caia-self-healer/app/audit.py`. The
core contract is that `publish()` **must never raise into the caller**: a Kafka
broker outage must never fail a business operation. On failure, the error is
logged and `publish()` returns `False`; on success it returns `True`.

## Install

Install a tagged release directly from GitHub:

```bash
pip install "caia-kafka-client @ git+https://github.com/prakashgbid/caia-kafka-client@v0.1.0"
```

Optional extras select the Kafka backend(s) you want installed:

- `[async]` — installs `aiokafka` for the async publisher.
- `[sync]` — installs `confluent-kafka` for the sync publisher.
- `[sync-pure]` — installs `kafka-python` for the pure-Python sync publisher.

For example:

```bash
pip install "caia-kafka-client[async,sync] @ git+https://github.com/prakashgbid/caia-kafka-client@v0.1.0"
```

## Quickstart

### Async publisher (`aiokafka`)

```python
import asyncio
from caia_kafka_client import AsyncKafkaPublisher

async def main() -> None:
    publisher = AsyncKafkaPublisher(
        bootstrap_servers="localhost:9092",
        topic="caia.events",
    )
    await publisher.start()

    ok = await publisher.publish(
        key="issue-42",
        value=b'{"event":"issue.updated"}',
    )
    # ok is True on success, False on failure.
    # publish() never raises into the caller.

    await publisher.stop()

asyncio.run(main())
```

### Sync publisher (`confluent-kafka`)

```python
from caia_kafka_client import SyncKafkaPublisher

publisher = SyncKafkaPublisher(
    bootstrap_servers="localhost:9092",
    topic="caia.events",
)

ok = publisher.publish(
    key="issue-42",
    value=b'{"event":"issue.updated"}',
)
# ok is True on success, False on failure.
# publish() never raises into the caller.
```

## Development

```bash
git clone https://github.com/prakashgbid/caia-kafka-client.git
cd caia-kafka-client
pip install -e ".[dev]"
pytest --cov=caia_kafka_client
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the governance model and the
Stable v1.0.0 stability bar.

## License

Licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE).
