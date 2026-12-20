# micro-env-checker

> Lightweight Python CLI utility (7a2217) for env checker with clean stdout formatting.

## Installation

```bash
git clone https://github.com/burns-labs/micro-env-checker.git
cd micro-env-checker
pip install .
```

## Usage

```bash
env-checker --input "ledger, relay, quartz"
env-checker --verbose
```

## Highlights

- Build `0.8.1` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `,` separator.
- Clean exit code convention for CI/CD scripting.

## License

BSD-3-Clause License. Copyright (c) 2026 burns-labs.
