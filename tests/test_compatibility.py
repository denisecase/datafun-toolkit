# FILE: tests/test_compatibility.py
"""Protect the datafun-toolkit 1.0.0 public API for existing projects."""

from collections.abc import Callable
import importlib
import inspect
from pathlib import Path
from typing import Any
import warnings

import pytest

import datafun_toolkit
from datafun_toolkit import diagnostics, logger, paths

POSITIONAL = inspect.Parameter.POSITIONAL_OR_KEYWORD
KEYWORD = inspect.Parameter.KEYWORD_ONLY
REQUIRED = inspect.Parameter.empty

# REQ: These are the 1.0.0 signatures. Do not change them to make a test pass.
# WHY: Existing projects call these functions by position and by keyword.
SIGNATURES_1_0_0: list[tuple[Callable[..., Any], list[tuple[str, Any, Any]]]] = [
    (diagnostics.detect_os, []),
    (diagnostics.detect_python, []),
    (diagnostics.detect_shell, []),
    (paths.find_project_root, [("start", POSITIONAL, None)]),
    (
        paths.safe_relpath_str,
        [("path", POSITIONAL, REQUIRED), ("root", POSITIONAL, REQUIRED)],
    ),
    (
        logger.get_logger,
        [
            ("project_name", POSITIONAL, REQUIRED),
            ("level", KEYWORD, "INFO"),
            ("log_file_name", KEYWORD, "project.log"),
        ],
    ),
    (
        logger.log_header,
        [("logger", POSITIONAL, REQUIRED), ("project_name", POSITIONAL, REQUIRED)],
    ),
    (
        logger.log_path,
        [
            ("logger", POSITIONAL, REQUIRED),
            ("label", POSITIONAL, REQUIRED),
            ("path", POSITIONAL, REQUIRED),
        ],
    ),
]


@pytest.mark.parametrize(
    ("function", "expected"), SIGNATURES_1_0_0, ids=lambda v: getattr(v, "__name__", "")
)
def test_signature_is_preserved(
    function: Callable[..., Any], expected: list[tuple[str, Any, Any]]
) -> None:
    """REQ.TEST.COMPAT: names, order, kinds, and defaults match 1.0.0."""
    parameters = inspect.signature(function).parameters.values()
    assert [(p.name, p.kind, p.default) for p in parameters] == expected


def test_public_names_are_preserved() -> None:
    """REQ.TEST.COMPAT: every 1.0.0 public name is still exported."""
    assert set(datafun_toolkit.__all__) == {
        "find_project_root",
        "get_logger",
        "log_header",
    }
    assert set(diagnostics.__all__) == {"detect_os", "detect_python", "detect_shell"}
    assert set(logger.__all__) == {"get_logger", "log_header", "log_path"}
    assert set(paths.__all__) == {"find_project_root", "safe_relpath_str"}


def test_log_messages_match_1_0_0(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """REQ.TEST.COMPAT: header lines and path lines keep the 1.0.0 text."""
    (tmp_path / "pyproject.toml").write_text('[project]\nname="x"\n', encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)

    log = logger.get_logger("datafun-compat")
    logger.log_header(log, "P01")
    logger.log_path(log, "ROOT_PATH", tmp_path)
    logger.log_path(log, "DATA_PATH", tmp_path / "data")

    # WHY: project.log is the default file name that course projects expect.
    lines = (tmp_path / "project.log").read_text(encoding="utf-8").splitlines()
    assert all(" | INFO | datafun-compat | " in line for line in lines)
    assert [line.split(" | ", 3)[3] for line in lines] == [
        "=== RUN START ===",
        "project=P01",
        f"repo_dir={tmp_path.name}",
        f"python={diagnostics.detect_python()}",
        f"os={diagnostics.detect_os()}",
        f"shell={diagnostics.detect_shell()}",
        "cwd=.",
        "github_actions=False",
        "ROOT_PATH = .",
        "DATA_PATH = data",
    ]


def test_import_is_silent() -> None:
    """REQ.TEST.COMPAT: importing the package gives no deprecation warning."""
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        for module in (diagnostics, paths, logger, datafun_toolkit):
            importlib.reload(module)
