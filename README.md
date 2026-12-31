# MacroQuant

Replay a short panel of U.S. economic releases in publication order. A two-state Gaussian hidden Markov model updates the estimated probability of stress as data arrives. The model parameters are fixed for the exercise.

[Implementation](engine.py) · [Tests](tests/test_engine.py) · [Specification](SPEC.md) · [Data sources](SOURCES.md) · [Screenshot](docs/light.png) · [CI runs](https://github.com/MohitDesabathina/macroquant/actions/workflows/ci.yml)

[Regression test](https://github.com/MohitDesabathina/macroquant/blob/1b91729e523ccd5220da4b91cb2d0ee9f58d7b9f/tests/test_engine.py#L31) · Change a later release and check whether the earlier economic estimate stays unchanged.

> **Project history.** Published on GitHub in December 2026. The commit history includes reconstructed milestones. [Development notes](STATUS.md) explain the dates and the scope of the tests.

Pick a month to audit the releases and stress log odds exported with the replay. Each input contributes its Gaussian log likelihood in stress less its log likelihood in the normal state. The prior comes from the previous filtered state and transition probabilities. Only canonical ISO dates are accepted for chronology. Labels and GDP never enter these contributions.

## Local installation

On Windows x64 run setup.bat online then run.bat. Open http://127.0.0.1:8819/ and stop with Ctrl+C. Run verify.bat fast or verify.bat full. For macOS use sh setup.sh online, sh run.sh and sh verify.sh full. Both macOS targets are unverified and depend on compatible wheels. Full checks require Chrome and Node 24.22.3 on PATH for the DevTools pipe. No Node package installation is needed.

For offline setup copy .tools/cache/runtime and .tools/cache/wheels from a verified installation on the same platform into matching paths in a fresh extraction and pass offline to setup. Setup verifies the archive before extraction, builds a virtual environment and installs from a hash-locked wheel cache. Run the PowerShell 7 release script from the project directory with -Online for clean source checks. It retains fresh installations, stage logs and hashes under .runtime.

Only save synthetic settings. Settings live in .runtime/scenario.db. Keep the loopback server private. Anyone with local access can modify settings. If a save conflicts, reload before retrying. Preserve a damaged settings file and use a fresh directory for recovery.

## Experiment

Move the observation cutoff through 2020. Each record uses the tenth of the following month. See SOURCES.md. The growth bridge uses 2 + 1.5 times the 10Y–2Y spread deviation from 0.5 points minus six times the monthly unemployment change, set to zero at the first observation. Compare quarter-end bridge values only with advance releases known by the selected cutoff. December's advance arrives after the last scenario. Earlier signals remain frozen. The recession labels are retrospective. Default scenario flags one of two contraction months with three false alarms.

Risk weight is cap times one minus filtered stress probability. Remaining weight is reserve. No asset returns, execution costs or profitability inference. This is an educational historical case.
