# Data Analytics Fundamentals: Toolkit

[![PyPI](https://img.shields.io/pypi/v/datafun-toolkit?logo=pypi&label=pypi)](https://pypi.org/project/datafun-toolkit/)
[![Docs Site](https://img.shields.io/badge/docs-site-blue?logo=github)](https://denisecase.github.io/datafun-toolkit/)
[![Repo](https://img.shields.io/badge/repo-GitHub-black?logo=github)](https://github.com/denisecase/datafun-toolkit)
[![Python 3.14](https://img.shields.io/badge/python-3.14%2B-blue?logo=python)](https://github.com/denisecase/datafun-toolkit/blob/main/pyproject.toml)
[![uv managed](https://img.shields.io/badge/uv-managed-DE5FE9)](https://docs.astral.sh/uv/)
[![ty type checked](https://img.shields.io/badge/ty-type_checked-2F80ED)](https://docs.astral.sh/ty/)
[![Zensical docs](https://img.shields.io/badge/Zensical-docs-purple)](https://zensical.org/)
[![MIT](https://img.shields.io/badge/license-MIT-yellow.svg)](https://github.com/denisecase/datafun-toolkit/blob/main/LICENSE)

[![CI](https://github.com/denisecase/datafun-toolkit/actions/workflows/ci-python-zensical.yml/badge.svg?branch=main)](https://github.com/denisecase/datafun-toolkit/actions/workflows/ci-python-zensical.yml)
[![Docs-Deploy](https://github.com/denisecase/datafun-toolkit/actions/workflows/deploy-zensical.yml/badge.svg?branch=main)](https://github.com/denisecase/datafun-toolkit/actions/workflows/deploy-zensical.yml)
[![Release](https://github.com/denisecase/datafun-toolkit/actions/workflows/release-pypi.yml/badge.svg)](https://github.com/denisecase/datafun-toolkit/actions/workflows/release-pypi.yml)
[![Links](https://github.com/denisecase/datafun-toolkit/actions/workflows/links.yml/badge.svg?branch=main)](https://github.com/denisecase/datafun-toolkit/actions/workflows/links.yml)
[![Dependabot](https://img.shields.io/badge/Dependabot-enabled-brightgreen.svg)](https://github.com/denisecase/datafun-toolkit/security)

> Privacy-safe diagnostics, paths, and logging helpers for analytics projects.

## Status

**Compatibility package.**
This package keeps its existing public API and uses
[privacy-logger](https://github.com/analytics-toolworks/privacy-logger)
for the implementation.
New projects should use `privacy-logger` directly.
Existing projects need no changes and can move when convenient.

## Provides

- `get_logger()` for consistent console and file logging
- `log_header()` for a standardized run header
- `log_path()` for privacy-safe path logging
- environment helpers: `detect_shell()`, `detect_os()`, `detect_python()`

This toolkit is designed for reuse.
It works the same locally and in GitHub Actions.

## Installation

With uv:

```shell
uv add datafun-toolkit
uv sync
```

Or with pip:

```shell
pip install datafun-toolkit
```

## Dependencies

[privacy-logger](https://github.com/analytics-toolworks/privacy-logger),
which uses only the Python standard library.
The toolkit runs locally and makes no network calls.

## Example

```python
import logging
from pathlib import Path
from datafun_toolkit.logger import get_logger, log_header, log_path

LOG: logging.Logger = get_logger("P01", level="DEBUG")

ROOT_PATH: Path = Path.cwd()
DATA_PATH: Path = ROOT_PATH / "data"


def main() -> None:
    """Start the main logic."""
    log_header(LOG, "P01 Pipeline")

    LOG.info("START main()")
    log_path(LOG, "ROOT_PATH", ROOT_PATH)
    log_path(LOG, "DATA_PATH", DATA_PATH)
    LOG.info("Working....")
    LOG.info("END main()")


if __name__ == "__main__":
    main()
```

## Annotations

[.annotations/annotations.md](https://github.com/denisecase/datafun-toolkit/blob/main/.annotations/annotations.md)

## Changelog

[CHANGELOG.md](https://github.com/denisecase/datafun-toolkit/blob/main/CHANGELOG.md)

## Citation

[CITATION.cff](https://github.com/denisecase/datafun-toolkit/blob/main/CITATION.cff)

## Contributing

[CONTRIBUTING.md](https://github.com/denisecase/datafun-toolkit/blob/main/CONTRIBUTING.md)

## Documentation

[Documentation](https://denisecase.github.io/datafun-toolkit/)

## License

[MIT](https://github.com/denisecase/datafun-toolkit/blob/main/LICENSE)
