"""logger.py - Compatibility interface for privacy_logger.logger.

Preserves the datafun_toolkit import path.
The implementation is maintained in privacy-logger.

OBS.EXECUTE:
  Open a terminal in the root project directory and run:
  uv run src/datafun_toolkit/logger.py
"""

from privacy_logger.logger import get_logger, log_header, log_path, main

# REQ: Keep every name in this list. Existing projects import them.
__all__ = ["get_logger", "log_header", "log_path"]


if __name__ == "__main__":
    main()
