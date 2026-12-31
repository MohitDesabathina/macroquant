> **Historical development log.** Checkpoints, pending tasks and artifact paths refer to the local builds described below. Files mentioned here may be absent from this checkout. See the [README](README.md) for usage instructions and notes on reconstructed dates.

# 19 · Building

Read the portfolio and approval row, verified the app was planned and completed the initial design self-review. Using an isolated environment with pinned runtime manifests.

Initial requirements generation exited 1 due to an argument mix-up. Corrected the lock input and bootstrap and installed Python 3.13.18 successfully. Six initial tests passed. First full dashboard test exited 1 (six passed, one failed). Changed the decision-date selector from a pandas method to the actual asof column.

## Integrated verification

verify.bat full exited 0 with 7 tests, including tests/test_engine.py for the numerical model, tests/test_settings.py for SQLite failure handling and tests/test_ui.py for settings reload. scripts/browser.py launched run.bat twice, saved by keyboard and reopened the stored revision. Visually inspected light, dark and mobile screenshots from browser-ef30mhbr. First full correction passed seven tests. Rechecked after updating labels. Metadata audit exited 1 on Pillow.

First release export rejected data.csv at its source allowlist. Included the reviewed agency dataset explicitly.

## Next action

Run scripts/release.ps1 -Online -StageBase ../../.. and verify all source hashes. Queue an independent review after clean checks.
