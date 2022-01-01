# MacroQuant

Replay a limited historical US panel with actual release dates. Bundle twelve BLS employment vintages and Treasury month-end yields and four BEA advance real GDP releases. Describe provenance, historical limitations and policy separately. No FRED downloads. Use a local NumPy two-state Gaussian HMM, hmmlearn reference and Streamlit.

## Acceptance

* Distinguish observation periods and availability dates. Use as-of filtering with explicit revision tests and no smoothed future states. Expose each decision date, lagged data, nowcast and hypothetical risk allocation. Sort release rows and reject missing data and duplicate vintages. Test prefixes and future perturbations.
* Estimate HMM states with a normalized forward pass. Validate against hmmlearn prefix probabilities and log likelihood. Use explicit fixed priors and economically motivated parameters to avoid fitting a tiny crisis sample. Compare recession signals with historical dates only after filtering. Compute an illustrative quarterly growth bridge using current and previously available data. Score against advance releases only after availability. No investment guidance.
* Save integer controls in local SQLite and protect against stale writers, interruption, locks and corruption. Check offline restart by keyboard, responsive browser, themes, clean online and offline verification with SHA-256, 60 s fast checks, dependency metadata and timing samples. Pin Python 3.13.18 for reference library support. macOS runtime remains unverified.

## Self-review

A twelve-month crisis case study cannot establish investment performance. No claim of historically pre-registered model parameters. Treasury end-of-day observations enter with a one-day conservative lag and do not constitute an archived revision database.
