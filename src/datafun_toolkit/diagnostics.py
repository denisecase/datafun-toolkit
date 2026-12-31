"""diagnostics.py - Compatibility interface for privacy_logger.diagnostics.

Preserves the datafun_toolkit import path.
The implementation is maintained in privacy-logger.

OBS.EXECUTE:
  Open a terminal in the root project directory and run:
  uv run src/datafun_toolkit/diagnostics.py
"""

from privacy_logger.diagnostics import detect_os, detect_python, detect_shell, main

# REQ: Keep every name in this list. Existing projects import them.
__all__ = ["detect_os", "detect_python", "detect_shell"]


if __name__ == "__main__":
    main()
