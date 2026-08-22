# Security Policy

## Supported versions

`caia-kafka-client` is currently **Alpha, pre-1.0.0**. Only the **latest**
released version is supported with security fixes. There are no long-term
support (LTS) branches during the alpha phase.

| Version | Supported          |
| ------- | ------------------ |
| latest  | :white_check_mark: |
| older   | :x:                |

## Reporting a vulnerability

**Please do not report security vulnerabilities through public GitHub issues,
discussions, or pull requests.**

Report vulnerabilities privately using one of the following:

1. **Email**: prakashmailid@gmail.com
2. **GitHub Private Security Advisory**: open a private security advisory at
   https://github.com/prakashgbid/caia-kafka-client/security/advisories/new

When reporting, please include:

- A description of the issue and its potential impact.
- Steps to reproduce, including a minimal proof of concept if available.
- Affected versions / commits.
- Any suggested remediation.

## Disclosure handling

- We acknowledge receipt of reports as soon as practical.
- We investigate and coordinate fixes privately.
- We publish a GitHub Security Advisory and credit reporters (unless they prefer
  to remain anonymous) once a fix is available.
- Because this is an alpha-stage library, fixes will be shipped in a new release
  on the latest line only; older versions will not be patched.

## Security considerations for users

`caia-kafka-client` is a best-effort Kafka publisher helper. By design, `publish()`
must never raise into the caller: a broker outage must never fail a business
operation. Failures are logged and `publish()` returns `False`. Do not rely on
`publish()` exceptions for control flow, because there will not be any.
