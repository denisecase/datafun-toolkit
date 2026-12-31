# DataFun Toolkit

> **Status: Compatibility package.**
> This package keeps its existing public API and uses
> [privacy-logger](https://github.com/analytics-toolworks/privacy-logger)
> for the implementation.
> New projects should use `privacy-logger` directly.
> Existing projects need no changes and can move when convenient.

The **DataFun Toolkit** provides privacy-safe utilities for Python projects.

It includes helpers to:

- Locate the project root
- Log paths safely (without exposing full machine paths)
- Detect runtime environment details (OS, shell, Python)
- Emit a standardized logging header

The toolkit is lightweight and works the same locally and in CI environments.

## Installation

```shell
pip install datafun-toolkit
```

Or with uv:

```shell
uv add datafun-toolkit
uv sync
```

## Documentation

- API Reference
- Examples
- Troubleshooting
