"""paths.py - Compatibility interface for privacy_logger.paths.

Preserves the datafun_toolkit import path.
The implementation is maintained in privacy-logger.

OBS.EXECUTE:
  Open a terminal in the root project directory and run:
  uv run src/datafun_toolkit/paths.py
"""

from privacy_logger.paths import find_project_root, main, safe_relpath_str

# REQ: Keep every name in this list. Existing projects import them.
__all__ = ["find_project_root", "safe_relpath_str"]


if __name__ == "__main__":
    main()
