# Contributing to caia-kafka-client

> **Status: Alpha (pre-1.0.0).** External contributions are currently limited to
> the core team. We are not accepting pull requests from outside contributors
> until the **Stable v1.0.0** milestone is reached. The public issue tracker may
> be opened for visibility, but merge access remains restricted to the core team
> during the alpha phase.

Thank you for your interest in `caia-kafka-client`. This document describes how
the project is governed, what the stability bar is for a 1.0.0 release, and how
core-team members set up a local development environment.

## Governance model

`caia-kafka-client` is an Apache-2.0 licensed, standalone Python library that
ships best-effort async (`aiokafka`) and sync (`confluent-kafka` /
`kafka-python`) Kafka publisher helpers for CAIA services. It is extracted from
the following upstream sources:

- `caia-jira-bridge/app/kafka_client.py`
- `caia-orchestrator/app/kafka_pub.py`
- `caia-scheduler/app/kafka_client.py`
- `caia-self-healer/app/audit.py`

During the alpha phase, the project follows a **core-team-only contribution
model**. Only members of the core team may push commits, review changes, and
cut releases. Once the **Stable v1.0.0** milestone below is satisfied, the
project will transition to accepting external pull requests under this same
`CONTRIBUTING.md` (updated at that time).

## Stability bar for Stable v1.0.0

The project will be declared **Stable v1.0.0** and open to external
contributions only when **all** of the following are true:

1. **No breaking changes for 30 days** on the `main` branch.
2. **Test coverage > 80%**, enforced in CI.
3. **At least one confirmed external consumer** depending on
   `caia-kafka-client` in production or staging.
4. **Clean SAST scan** (e.g. CodeQL / Bandit) with no open high or critical
   findings.
5. **Documentation reviewed** by the core team (README, CONTRIBUTING,
   SECURITY, and API reference).
6. **Public issue tracker open for >= 14 days** with triage process documented.

Until all six conditions are met, the library remains alpha and external
contributions are not accepted.

## Core-team local development

Core-team members should set up a local environment as follows:

```bash
# Clone
git clone https://github.com/prakashgbid/caia-kafka-client.git
cd caia-kafka-client

# Editable install with dev extras
pip install -e ".[dev]"

# Run the test suite
pytest
```

### Recommended checks before pushing

```bash
# Format / lint (adjust to the project's configured tools)
ruff check .
ruff format --check .

# Tests with coverage
pytest --cov=caia_kafka_client
```

## Commit and PR conventions (core team)

- Keep commits focused and atomic.
- Use conventional-commit-style summaries, e.g.
  `feat(publisher): add retry budget to AsyncKafkaPublisher`.
- Ensure `pytest --cov=caia_kafka_client` passes and coverage remains above the
  agreed threshold before merging.
- Never introduce a change that allows `publish()` to raise into the caller.
  This is the core contract of the library (see `README.md`).

## Release process (core team)

Releases are cut by the core team only, via signed `v*` tags. Tagging triggers
the `.github/workflows/release.yml` workflow, which builds the wheel and sdist,
creates a GitHub Release with generated notes, and (when the
`PYPI_TRUSTED_PUBLISHER` repository variable is set to `enabled`) publishes to
PyPI using OIDC trusted publishing.

```bash
# Example: cut an alpha release
git tag v0.1.0
git push origin v0.1.0
```

## Contact

- Security reports: see `SECURITY.md` (private disclosure only).
- Conduct issues: see `CODE_OF_CONDUCT.md`.
- General project discussion: GitHub issues (core-team triaged).
