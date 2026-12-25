# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added
- RSS collector with configurable feeds via `RSS_FEEDS` (`Name=URL`, comma separated).
- `--dry-run` flag, `--articles-file`, `--output`, and `--date` options in `full_workflow.py`.
- Unit tests for RSS parsing/collection, report generation, and workflow orchestration (fully mocked, no network).
- Pinned dependencies in `requirements.txt` and dev tooling in `requirements-dev.txt`.
- GitHub Actions CI workflow (ruff lint + pytest on Python 3.11).
- `.env.example` documenting supported environment variables.

### Changed
- Report date is now generated dynamically (UTC) instead of being hardcoded.
- README rewritten with setup, configuration, and test instructions.

### Fixed
- Removed hardcoded `/home/ubuntu` paths; scripts are now portable.

## [1.0.0] - 2026-06-12

### Added
- Initial weekly tech-news collection and Markdown report generation scripts.
