# U.S. Equity Market Microstructure Research

**Independent exploratory research** into the November 3, 2025 U.S. equity round-lot reform and exchange-reported hidden-order execution.

> **Research status:** Working paper in progress. Results are preliminary and **do not establish a causal effect** of the reform. Recovered archival Nasdaq/NYSE forward assignments and source-level reconstruction are now available; independent original-source authentication, production lot assignments, and actual September closing prices remain outstanding.

## December 19, 2026 reconstructed checkpoint

- [Exploratory working paper](paper/ROUND_LOT_RECONSTRUCTED_WORKING_PAPER_2026-12-19.md) — original cohort, expanded reconstruction, matching, calendar, falsification, and limitations.
- [Historical panel reconciliation code](src/reconcile_historical_panel_2026-12-19.py) and [results](results/historical_panel_reconciliation_2026-12-19.json) — 580,715 keys exactly reconciled, original 68+204 matches verified against recovered forward snapshots, 14,416 Phase 131 gaps reproduced, 10 historical window estimates verified, joint matched-set/date-block sensitivity.
- [Expanded daily reconstruction code](src/reconstruct_daily_2026-12-19.py) and [results](results/reconstructed_daily_2026-12-19.json) — 3,560 balanced stocks, 181 provisional reductions, 543 matched controls, 63 common dates; 622,998 eligible matched venue observations. The alternative 71-pair matched sample improves but does not eliminate baseline imbalance.
- [Daily gap figure](figures/reconstructed_daily_gaps_2026-12-19.svg) — actual computed daily series.
- [Historical replay verification](results/historical_phase_replay_verification_2026-12-19.json) — Phase 63/64 tests 31/31; six CSVs byte-identical; Phase 131 rerun byte-identical; expanded results deterministic.

All source files remain external; no restricted raw data are republished. The reconstructed manuscript is a working paper, not a causal or peer-reviewed result. Unrecovered Phases 430/436/472 are not prerequisites for reproducing the specific estimates presented in this working paper and are not cited as evidence.

## Research question

How much do measured changes in hidden-order execution depend on outcome definitions, matched-security cohorts, exchange composition, weighting, event windows, historical placebo dates, and inference procedures?

## Scope

The inherited processed SEC-derived research panel has been reported as containing **580,715 security-date-exchange observations**, **408 securities**, **14 exchanges**, and **106 trading dates**. Provisional assignments contain **68 treated securities and 204 matched controls**. A complete-case subset has **52 treated securities and 156 controls**. As of the December 19 checkpoint, these counts and all 580,715 rows are independently reconciled to recovered quarterly archive bytes, with zero mismatched keys or values across the four execution measures. This is internal lineage verification, not a fresh SEC download authentication.

## Main identification and reproducibility warnings

- Large September/October pre-reform movements challenge a simple reform-date causal interpretation.
- October 1 was an announced publication date for future round-lot assignments; it is not a pure no-information placebo.
- Hidden execution measured by trade count and by share volume can yield different signs.
- Venue weighting, eligibility thresholds, matching, time-trend modeling, and selection of event windows materially change estimates.
- Historical placebo windows overlap, and post hoc selection/multiple tests prevent treating their empirical ranks as calibrated p-values.
- Earlier complete-case filters disproportionately exclude matched-control observations at thin venues.
- A public repository does **not** establish that the manuscript, treatment assignments, or complete raw-data lineage are verified.

## Public contents and replication status

- `paper/PHASE130_REPORT.md` — historical pseudo-event results and limitations.
- `src/phase130_analysis.py` — original recovered Phase 130 analysis code. It expects `daily_group_contrasts.csv` **beside the script**, along with pandas and numpy; a validated processed input must be supplied separately.
- `results/phase130_summary.csv` and `results/phase130_group_sensitivity.csv` — frozen reported Phase 130 outputs.
- `provenance/ARCHIVE_STATUS.md` — inventory of recovered archival packages and materials **not yet present on GitHub**.

**Important:** This initial published checkpoint is only a *subset* of recovered work. Do not claim all prior phase ZIPs, research figures, or raw source datasets are uploaded until they are independently verified in the repository.

## Data and licensing

Review the SEC, Nasdaq, NYSE and third-party data-use terms before redistributing any original archives. Source files may be documented by hashes and acquisition instructions rather than republished. Code and manuscript remain without an explicit reuse license until their rights and attribution are reviewed.
