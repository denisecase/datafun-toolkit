# Changelog

<!-- markdownlint-disable MD013 (long line) -->
<!-- markdownlint-disable MD024 (repeated sections) -->

All notable changes to this project will be documented in this file.

The format is based on **[Keep a Changelog](https://keepachangelog.com/en/1.1.0/)**
and this project adheres to **[Semantic Versioning](https://semver.org/spec/v2.0.0.html)**.

---

## [Unreleased]

---

## [1.1.0] - 2026-12-31

### Added

- Compatibility tests for all eight public functions.

### Changed

- Made this a compatibility package.
  `privacy-logger` now provides the implementation.
  All public import paths, function names, and arguments are unchanged.
- An unknown log level now logs a warning and still uses INFO.
- A home directory is now logged as `~` instead of its folder name,
  which is usually the username.
- Updated pyproject.toml to the standard order and comments.
- Moved Ruff and pytest settings to `.ruff.toml` and `.pytest.toml`.
- Replaced Pyright with ty for type checking.
- Updated README.md; developer commands are now in CONTRIBUTING.md.
- Updated shared files with pup-up.
- Updated the release procedure in CHANGELOG.md to the standard steps.
- Replaced `release.yml` with the standard `release-pypi.yml`.

### Fixed

- Updated the CI workflow to install dependency groups.

---

## [1.0.0] - 2026-03-06

### Updated

- Declared stable public API
- Updated documentation and examples
- Standardized privacy-safe path logging with `log_path()`

---

## [0.9.6] - 2026-03-06

### Updated

- Documentation system migrated from MkDocs to Zensical
- Default logging behavior uses sanitized relative paths

---

## [0.9.5] - 2026-01-11

### Updated

- Updated with improved configs

---

## [0.9.4] - 2026-01-08

### Updated

- Updated with improved ci/cd

---

## [0.9.3] - 2026-01-02

### Updated

- Minor revisions

---

## [0.9.2] - 2026-01-02

### Updated

- Minor revisions

---

## [0.9.1] - 2026-01-02

### Added

- Initial public release
- Docs site scaffolding (MkDocs Material, i18n)
- Testing: Ruff lint; pre-commit hooks
- Packaging
- Privacy-first design
- CI/CD: GitHub Actions for checks, docs, and automated releases

---

## Notes on Versioning and Releases

- We use **SemVer**:
  - **MAJOR** - breaking changes
  - **MINOR** - backward-compatible
  - **PATCH** - fixes, documentation, tooling
- Versions are driven by git tags.
- Push `vX.Y.Z` to start the release workflow.
- Documentation deploys to GitHub Pages on pushes to `main`
  and can also be deployed manually.
- PyPI receives the wheel and source distribution through Trusted Publishing.
  The publishing action generates and uploads a PEP 740 attestation for each
  distribution file by default.

## Release Procedure

Follow these steps when creating a new release.

### Task 1. Update release metadata

1. Update `CITATION.cff`: change `version` and `date-released`
2. Update `CHANGELOG.md`: move from unreleased, add entry, update links
3. Update `pyproject.toml`: update `[tool.hatch.version] fallback-version`

### Task 2. Set Up & Validate

NOTE: These commands will update key project support
files to those maintained by the PUP pack projects
and get the project situated for pushing or releasing.
Informational and suppressed security findings are fine.
To run steps one at a time,
see [CONTRIBUTING.md](./CONTRIBUTING.md).

```shell
# Optional - helps with frequent uvx calls.
$env:GITHUB_TOKEN = gh auth token

# Update supporting files.
uvx pup-up@latest --write

# Get project situated for pushing.
uvx pup-sit@latest

# Test the CUSTOM built package.
uv run --isolated --no-project --with (Get-Item dist/*.whl).FullName python -c "import datafun_toolkit; print(datafun_toolkit.__file__)"
```

If `pup-sit` stops, fix the problem it shows and run it again.
Optional: Check the docs (CTRL+C to quit).

```shell
uv run python -m zensical serve
```

### Task 3. Commit, push, tag

```shell
git add .
git commit -m "Prepare X.Y.Z"
git push -u origin main
```

Verify actions run on GitHub. After success
the following commands are the equivalent of:

```shell
# git tag vX.Y.Z -m "X.Y.Z"
# git push origin vX.Y.Z
```

```shell
uvx pup-check@latest
if ($LASTEXITCODE -ne 0) { throw "Repository validation failed" }

$version = uv run --no-sync python -c "import tomllib; print(tomllib.load(open('pyproject.toml', 'rb'))['tool']['hatch']['version']['fallback-version'])"
if ($LASTEXITCODE -ne 0 -or -not $version) { throw "Cannot read project version" }

$tag = "v$version"

git tag -a $tag -m $version
if ($LASTEXITCODE -ne 0) { throw "Tag creation failed" }

git push origin $tag
```

### Task 4. Verify Publication

Verify that the GitHub Release and PyPI publication succeeded.

## Delete an Incorrect Tag (Only As Needed)

Use only to correct an erroneous tag, not to retry a failed workflow.
Do not reuse versions already published to PyPI or archived by Zenodo.
Do not delete a tag after its version is on PyPI.
Release a new version instead.

```shell
git tag -d vX.Y.Z
git push origin :refs/tags/vX.Y.Z
```

## Links

[Unreleased]: https://github.com/denisecase/datafun-toolkit/compare/v1.1.0...HEAD
[1.1.0]: https://github.com/denisecase/datafun-toolkit/releases/tag/v1.1.0
[1.0.0]: https://github.com/denisecase/datafun-toolkit/releases/tag/v1.0.0
[0.9.6]: https://github.com/denisecase/datafun-toolkit/releases/tag/v0.9.6
[0.9.5]: https://github.com/denisecase/datafun-toolkit/releases/tag/v0.9.5
[0.9.4]: https://github.com/denisecase/datafun-toolkit/releases/tag/v0.9.4
[0.9.3]: https://github.com/denisecase/datafun-toolkit/releases/tag/v0.9.3
[0.9.2]: https://github.com/denisecase/datafun-toolkit/releases/tag/v0.9.2
[0.9.1]: https://github.com/denisecase/datafun-toolkit/releases/tag/v0.9.1

<!-- markdownlint-enable MD013 (long line) -->
<!-- markdownlint-enable MD024 (repeated sections) -->
