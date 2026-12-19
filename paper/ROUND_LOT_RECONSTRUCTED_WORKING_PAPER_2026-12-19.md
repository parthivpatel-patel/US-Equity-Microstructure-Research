# Hidden-order execution around the 2025 U.S. equity round-lot reform: measurement and identification sensitivity

**Independent exploratory working paper — reconstructed empirical checkpoint, December 19, 2026. Not peer reviewed. No causal effect established.**

## Abstract

This study examines the November 3, 2025 round-lot reform using recovered U.S. Securities and Exchange Commission market-activity files and historical listing-market round-lot reports. We reproduce the historical Nasdaq-only panel of 2,262 securities, including 68 provisional reductions, to floating-point precision and extend it to a stable-listing assignment sample. We also recover the distinct historical 580,715-row exchange panel and exact 68+204 matched cohort, reconcile every source row and outcome to the recovered raw archives, and reproduce the archived 14,416 matched daily gaps. The expanded balanced daily sample contains 3,560 stocks observed on 63 sessions from September 2 to November 28, 2025; 181 are inferred round-lot reductions. A within-listing optimal 1:3 comparison uses 543 unique controls and 45,612 security-day observations; eligible venue observations total 622,998 across 14 exchanges. The unrestricted comparison yields November-minus-October contrasts of −2.534 and −1.345 percentage points (pp) in equal-security daily hidden trade and volume rates, while corresponding pooled ratio contrasts are −1.683 and −0.751 pp. Material pre-event movements and poor baseline balance caution against causal attribution. A stricter 0.25-distance match retains 71 pairs, substantially improves balance, reduces the November contrasts to −0.997 and −0.326 pp, and produces near-zero October midmonth differentials. A two-dimension resampling sensitivity interval includes zero for hidden volume in the stricter cohort. The evidence emphasizes measurement, common support, venue heterogeneity and falsification rather than an identified reform effect.

## 1. Introduction

The rule changed the share quantities used in round-lot definitions from November 3, 2025. The assignment depends on September mean closing prices on the primary listing market. It may change order display, quoting and execution behavior, but hidden executions measure trades against undisplayed resting orders rather than the quantity of undisplayed resting liquidity. The research question is how sensitive observed changes in hidden execution are to the choice of outcome, weighting, comparison construction, and time window.

The October 1 publication of forward assignments is a potential anticipation channel. In particular, October is not an information-free month. We therefore contrast September halves (before publication), October halves (before implementation but after potential announcement), October versus September, and November versus October.

The SEC's DERA study on round-lot reduction (2026) and NYSE's 2026 analysis investigate spread/depth and execution-quality measures. The contribution here is narrower: descriptive hidden-order execution in public aggregated data, explicit estimand contrasts, and sensitivity to balance and pre-event movements. No first-study or causal novelty claim is made.

## 2. Inputs and treatment reconciliation

Four quarterly archives were recovered from the author's saved files, with SHA-256 fingerprints and complete ZIP CRC checks. The SEC catalog lists matching quarterly file sizes and member schemas. These checks establish recovered-file integrity, not independent byte-for-byte comparison to fresh SEC downloads. Nasdaq and NYSE archival listing files were recovered locally; their original URLs and acquisition timestamps have not independently been authenticated. Do not redistribute these files without reviewing data-use terms.

The Nasdaq snapshots contain 5,158 and 5,221 rows with permitted lot sizes and nonmissing symbols; 5,110 symbols intersect and none have different recorded sizes. This is consistent with forward assignments having been published ahead of implementation, not evidence that no actual regulatory change occurred. The historical algorithm retained stable recorded lot categories. Reproduction recreates all 2,262 aggregate rows and 68 provisional treatment labels, with maximum ratio discrepancy 1.11e-16, and exact trades and observation counts.

The NYSE Group snapshots explicitly identify measurement month 202509. There are 5,649 and 5,666 rows, 5,603 stable matches across symbol, Refsym, listing MIC and lot. The reconstruction applies a conservative single-letter class suffix mapping (space to dot) to match the SEC convention; for example, BRK A becomes BRK.A. No ticker appears in both retained listing groups. Nasdaq test issues are excluded. Combined stable records total 10,704, including 251 inferred actual reductions before restriction to SEC Stock observations and complete dates; this broader listing-file count is not the number of affected stocks in the SEC panel.

The pre-rule default is 100 shares, with BRK.A, SEB and BH assigned historical exceptions of 1, 1 and 10 respectively, as documented by the SEC. In the recovered forward files BRK.A remains 1; BH and SEB appear as increases, excluded from the reduction-versus-unchanged comparison. Define a provisional reduction as forward lot strictly below historical lot, and the comparison as unchanged. Stable snapshot matching is an eligibility control, not an inference that old and new effective lots are the same. The classification is still provisional pending independent official file provenance and actual November production records.

## 3. Data construction and empirical design

The two individual-security quarterly files contain 516,864 and 533,076 total rows; the September–November Stock subset contains 231,939 rows. We remove 368 rows that fail positive denominators, nonnegative finite numerators or numerator-at-most-denominator validation, followed by 15 exact duplicates of analyzed columns. No conflicting retained security-date keys remain. The historical panel reproduction uses the original aggregation rules (including original duplicates if present) separately from the corrected analysis.

The complete observed archive calendar is 21 September sessions, 23 October sessions and 19 November sessions through November 28 (63 total). Requiring coverage on all 63 dates yields 3,560 stocks, 181 provisional reductions, and 224,280 security-date observations. In this balanced panel the 181 provisional reductions include 68 Nasdaq, 112 XNYS, and one XASE listing. Completeness conditions on post-event availability and can therefore select on outcomes.

For stock i and day t, the hidden trade rate is H_it / D_it, where H is hidden trade count and D is the count eligible for hidden measurement. The volume ratio uses the corresponding hidden share volume and eligible share-volume denominator. Both are ratios, not measures of undisplayed book depth.

Within the primary listing group, we minimize Euclidean distance on four covariates measured in September: mean daily hidden-trade ratio, hidden-volume ratio, log(1 + mean hidden-eligible trade count), and average SEC PriceRank. The latter is a rank, not a closing price. Covariates are standardized over the balanced universe. All matched stocks and controls are unique without replacement. One design matches three controls to every treated stock; alternative one-to-one designs maximize feasible match count then minimize distance with calipers 0.25, 0.50 and 0.75 in standardized space. Calipers and all analyses are post hoc exploratory choices. The tight caliper yields a different target cohort, so comparing its estimate with the broad one is not a pure balance effect.

For each matched set a daily contrast is the treated ratio minus the mean of the control ratios. Equal-security daily contrasts average these set contrasts over sets, then compare daily means across periods. The pooled alternative first sums numerators and denominators across each group for each day, forms group ratios, then averages daily differences over periods. Pooled weighting is endogenous to contemporaneous execution activity and answers a different descriptive question.

Uncertainty: HAC (three lag Bartlett-kernel, uncorrected sandwich) standard errors for time-series regression of the daily mean gap on a period indicator. Additionally 1,000 joint matched-set/date resamples, with replacement over complete matched sets and five-session circular moving blocks independently within each period, estimate sensitivity intervals at the 2.5th and 97.5th percentiles. Matching is held fixed; resampling is not a fully identified sampling model and does not account for assignment error or arbitrary regime dependence. No multiplicity-adjusted p-values or calibrated causal intervals are asserted.

## 4. Results

### 4.0 Reconciliation of the original historical study (July–November)

The recovered Phase 64 package contains the previously missing 580,715-row, 408-stock, 106-date, 14-venue inherited exchange panel and its exact 68 treated/204 unique control assignments. Internal input hashes match the package manifest. Independently reading the five monthly files (July–November) and filtering to the historical membership and calendar, positive hidden-trade denominators, valid keys and nonmissing outcomes produced 580,764 eligible rows before removing 49 identical copies. No conflicting keys remained. The 580,715 reconstructed rows match the archived panel by all keys and all four numeric fields with **zero absolute difference**, no missing or extra rows. This verifies lineage conditional on the recovered historical ticker-membership list, not the original selection procedure or independent fresh official bytes. All 68 matched treated securities are below 100 in stable archived Nasdaq forward assignments and all 204 controls equal 100; no missing assignments. Refsym or true primary listing price histories still need independent verification.

The Phase 131 archive contains 14,416 group-date-outcome gaps (68 groups × 106 dates × two outcomes). Reconstructing the group gaps from the raw-reconciled historical panel using security-level ratios and equally weighted controls reproduced every gap to within 1.78e-14 pp, and all ten archived window-sensitivity rows reproduced within numerical tolerance. Rerunning archived code also produced byte-identical output. Phase 63 and 64 frozen CSV outputs were replayed byte-identically (six tables; 9,270 rows), with 16/16 and 15/15 archived unit tests passing respectively. Source and output manifests are recorded in the accompanying reconciliation and replay-verification JSON. A separately recovered Nasdaq report expressly covers September 2026, not September 2025, and is excluded.

The following original-cohort estimates use the same fixed 68 original matched sets; the two dimensions of resampling are matched-set draws and circular trading-session blocks, separately within periods (2,000 draws, 5-session blocks; 3- and 7-session sensitivities in JSON). The HAC3 standard errors apply to daily cross-set mean gaps; the intervals are descriptive sensitivity ranges, not causal confidence intervals.

| Comparison | Hidden trades (pp) | HAC SE | Joint range | Hidden volume (pp) | HAC SE | Joint range |
|---|---:|---:|---|---:|---:|---|


| September midmonth | 0.443 | 0.326 | [-0.725, 1.670] | 0.409 | 0.418 | [-0.934, 1.723] |
| October midmonth | -1.682 | 0.356 | [-2.743, -0.642] | -1.802 | 0.536 | [-3.073, -0.535] |
| October vs September | -1.963 | 0.424 | [-3.091, -0.955] | -1.821 | 0.505 | [-3.218, -0.492] |
| November vs October | -2.840 | 0.506 | [-4.115, -1.613] | -2.022 | 0.552 | [-3.265, -0.671] |

In the original matched cohort, October midmonth differences are substantial before implementation and both joint resampling ranges exclude zero. The earlier Phase 131 history yields two positive or near-zero hidden-volume effects in shorter November event windows; the seven-day volume contrast is +0.089 pp even as hidden trades are −1.040 pp. The historical 10-day October 6 count step (−1.481 pp) is more negative than the November count step (−1.143 pp), and 21 of 68 overlapping pre-event windows are at least as extreme in absolute value. These are falsification diagnostics, not calibrated probabilities. The expanded alternative cohort in Sections 4.1–4.3 has different membership and is reported separately.

### 4.1 Balance and cohort composition

| Specification | Treated sets | Trade-rate SMD | Volume-rate SMD | Log-activity SMD | Price-rank SMD |
|---|---:|---:|---:|---:|---:|
| Broad 1:3 | 181 | 1.072 | 1.334 | 0.622 | 1.489 |
| 1:1 caliper 0.25 | 71 | 0.106 | 0.126 | 0.087 | 0.367 |
| 1:1 caliper 0.5 | 130 | 0.443 | 0.351 | 0.233 | 0.704 |
| 1:1 caliper 0.75 | 170 | 0.756 | 0.663 | 0.326 | 0.914 |

The unrestricted 1:3 design remains materially imbalanced. Even the most restrictive match has residual price-rank imbalance (0.367), and therefore none qualifies as an identified causal sample.

### 4.2 Temporal falsification and estimand sensitivity

All estimates, standard errors and resampling ranges in the table are in percentage points. Resampling ranges correspond to equal-security daily contrasts.

| Specification | Sets | Comparison | Trades equal | Trades pooled | Trades HAC SE | Trades resampling range | Volume equal | Volume pooled | Volume HAC SE | Volume resampling range |
|---|---:|---|---:|---:|---:|---|---:|---:|---:|---|
| Broad 1:3 | 181 | September midmonth | 0.180 | -0.699 | 0.302 | [-0.503, 0.865] | -0.140 | -1.287 | 0.268 | [-0.879, 0.644] |
| Broad 1:3 | 181 | October vs September | -1.546 | -1.203 | 0.455 | [-2.469, -0.602] | -1.160 | -1.166 | 0.355 | [-2.084, -0.307] |
| Broad 1:3 | 181 | October midmonth | -1.942 | -1.232 | 0.470 | [-2.800, -1.053] | -1.270 | 0.014 | 0.431 | [-2.148, -0.338] |
| Broad 1:3 | 181 | November vs October | -2.534 | -1.683 | 0.459 | [-3.601, -1.534] | -1.345 | -0.751 | 0.381 | [-2.311, -0.382] |
| 1:1 caliper 0.25 | 71 | September midmonth | -0.096 | 0.004 | 0.229 | [-1.170, 0.937] | 0.077 | 0.607 | 0.522 | [-1.254, 1.477] |
| 1:1 caliper 0.25 | 71 | October vs September | -0.243 | -0.120 | 0.136 | [-1.166, 0.624] | 0.278 | 0.300 | 0.303 | [-0.846, 1.460] |
| 1:1 caliper 0.25 | 71 | October midmonth | 0.080 | 0.194 | 0.176 | [-0.856, 1.068] | 0.175 | 0.032 | 0.285 | [-1.067, 1.385] |
| 1:1 caliper 0.25 | 71 | November vs October | -0.997 | -1.444 | 0.151 | [-1.917, -0.104] | -0.326 | -2.130 | 0.215 | [-1.512, 0.813] |
| 1:1 caliper 0.5 | 130 | September midmonth | -0.014 | 0.299 | 0.123 | [-0.870, 0.816] | 0.093 | 0.288 | 0.218 | [-0.827, 1.058] |
| 1:1 caliper 0.5 | 130 | October vs September | -0.784 | -0.450 | 0.152 | [-1.431, -0.140] | -0.211 | -0.099 | 0.186 | [-1.085, 0.673] |
| 1:1 caliper 0.5 | 130 | October midmonth | -0.417 | -0.327 | 0.218 | [-1.185, 0.418] | 0.270 | 0.727 | 0.298 | [-0.685, 1.321] |
| 1:1 caliper 0.5 | 130 | November vs October | -1.054 | -1.257 | 0.168 | [-1.825, -0.314] | -0.171 | -1.501 | 0.183 | [-1.069, 0.788] |
| 1:1 caliper 0.75 | 170 | September midmonth | 0.235 | 0.136 | 0.100 | [-0.459, 0.956] | 0.204 | -0.444 | 0.175 | [-0.632, 1.012] |
| 1:1 caliper 0.75 | 170 | October vs September | -0.891 | -0.387 | 0.234 | [-1.614, -0.225] | -0.304 | 0.090 | 0.171 | [-1.034, 0.433] |
| 1:1 caliper 0.75 | 170 | October midmonth | -0.965 | -0.988 | 0.259 | [-1.692, -0.244] | -0.319 | -0.018 | 0.286 | [-1.166, 0.529] |
| 1:1 caliper 0.75 | 170 | November vs October | -1.655 | -2.048 | 0.238 | [-2.377, -0.972] | -0.604 | -1.926 | 0.252 | [-1.482, 0.226] |

September 5-session linear pretrend slopes in the unrestricted matched sample were +0.157 pp (HAC SE 0.115) for hidden trades and −0.066 pp (HAC SE 0.089) for volume. This is not a proof of parallel trends. October-vs-September and mid-October differentials are large in the broad match. In the 71-pair restriction the October midmonth differential is small, but these estimates are uncertain and the target cohort changes. The equal-security November hidden-volume resampling range includes zero under each 1:1 caliper. The pooled volume estimate can be considerably more negative.

![Observed daily gaps in 181 matched sets](../figures/reconstructed_daily_gaps_2026-12-19.svg)

Figure 1. Daily hidden-execution gaps calculated from actual recovered data. Vertical lines indicate forward-assignment publication and implementation. The cohort is the less balanced 1:3 sample, not the tight match. Positive numbers indicate higher rates in provisional reduction securities.

### 4.3 Exchange-level common-calendar sensitivity

We processed 6,878,778 total source rows across the three monthly exchange files; 65 selected-column duplicate rows were removed after validity filtering. The matched panel has 622,998 positive-denominator observations across 14 venues. For each venue, retain only matched sets in which every security has valid observations on all 63 dates at that venue; no absent observation is imputed as a zero.

| Venue | Complete matched sets | November minus October trades (pp) | Volume (pp) |
|---|---:|---:|---:|
| Amex | 74 | 1.369 | -0.490 |
| Arca | 177 | -2.133 | 0.319 |
| Bats-Y | 173 | -3.326 | -1.792 |
| Bats-Z | 176 | -3.512 | -2.449 |
| Boston | 161 | -2.003 | -0.072 |
| CHX | 0 | — | — |
| Edge-A | 148 | -1.649 | 2.222 |
| Edge-X | 177 | -1.642 | -0.440 |
| MEMX | 162 | -2.647 | -2.392 |
| MIAX | 129 | -2.109 | -0.729 |
| NSX | 111 | -2.094 | 0.924 |
| NYSE | 179 | -2.311 | -1.336 |
| Nasdaq | 179 | -2.753 | -1.837 |
| Phlx | 125 | -3.104 | -4.734 |

Estimates vary by venue and use different complete-set subsets; they are not comparable causal venue treatment effects. The volume contrast is positive at several venues even where the trade-count contrast is negative. CHX supplies no fully complete matched sets under this restriction.

## 5. Discussion and limitations

The expanded study shows why negative full-cohort averages are insufficient for attributing hidden execution behavior to reform. Substantial changes occur before the compliance date, particularly among poorly balanced securities. Narrower comparisons reduce historical differentials but also omit many high-price securities and materially change the target estimand. The trade-count and share-volume measures can disagree because of trade-size composition, and pooling can concentrate influence on larger activity denominators.

The results do not establish a structural change in hidden order submission, book depth, spreads or welfare. Data aggregate across executions; security identities are ticker based; corporate actions, listing transfers and eligibility require more complete verification. We lack independently authenticated raw price histories and production SIP lot assignments. Rank-based matching leaves residual imbalance; a threshold-based design would require actual September prices. Availability screening on all dates can induce selection. The original 580,715-row inherited panel and historical 68-plus-204 matched exchange cohort are now reconciled to recovered raw archive bytes and analyzed separately from the expanded reconstruction. Phase 430/436/472 are still unavailable; their claims are not relied on in this paper. The recovered 63/64/131 phase packages support the specific historical results presented. Multiple post hoc evaluations, short windows, common shocks, and conditional resampling prevent causal claims.

## 6. Conclusion

The recovered inputs support a reproducible exploratory study and a clear negative identification result: estimated differentials depend on how securities, dates, venues and denominators are combined, and broad-cohort pre-implementation movements threaten attribution. A more balanced but narrower cohort shows smaller hidden-execution differentials, with particularly fragile volume estimates. Further independent source-provenance verification, actual-price-based assignment validation and identification work are required before final publication.

## 7. Reproducibility and provenance

Run `python src/reconstruct_daily_2026-12-19.py --data-dir /path/to/input-directory --output results/reconstructed_daily_2026-12-19.json` using Python, NumPy, pandas, and SciPy. All input fingerprints are embedded in the script; any mismatch fails explicitly. Four ZIP CRC tests validate their member integrity. The output includes complete observed dates, source counts, integrity checks, historical panel reproduction, balance metrics, alternative contrasts, and anonymous group-level daily gaps. Exact historical raw files and assignment records are not redistributed, and the project does not claim permission to redistribute them.

| Input | Bytes | SHA-256 |
|---|---:|---|
| `individual_security_2025_q3.zip` | 22,591,996 | `466ff7e8e94673181c445aaf8a4a7a3754d5224d25a2b50fc863f61924e17e10` |
| `individual_security_2025_q4.zip` | 23,484,360 | `b2914b5b798bd0b9d049f788d5615678c5c9516aa9bc59a0593e009ee38e8a51` |
| `individual_security_exchange_2025_q3.zip` | 190,308,016 | `c41f8ac7befaf45c5065061145997329b1166a9057bc8785d698a72f16c7b2aa` |
| `individual_security_exchange_2025_q4.zip` | 196,531,396 | `5f7b515f1804f10d6365a0d071d43a30f100453aee7eaa8929ac58400cea2188` |
| `nasdaq_october_2025.csv` | 459,420 | `5f7a2fabdbffb591cda2e834b6feb91ac86d04a26319552c914e1a19be745348` |
| `nasdaq_november_2025.csv(1).csv` | 465,963 | `467978743130661d088b5441854eb9e6b87ddf41d510ce3fad6b2536cf282966` |
| `NYSEGroupRLSymbolUpdates_20251001.txt` | 200,724 | `5c8b1def584da6943946800575c6397a78cfb9836180ae809f244de840a89b29` |
| `NYSEGroupRLSymbolUpdates_20251031.txt` | 201,335 | `40af12d8ddf73166330d54a96c2094f2f244c208e5bda0203567894a1f6822f4` |
| `roundlot_phase2_security_panel.csv` | 345,329 | `2ccb80427a765ca3858f11f2874d6f87a79a559ec1fdeafc34420e82840e5bbb` |

For historical reconciliation run `python src/reconcile_historical_panel_2026-12-19.py --data-dir /path/to/input-directory --output results/historical_panel_reconciliation_2026-12-19.json`, supplying the Phase 64 and Phase 131 archives in addition to the raw files. See the accompanying replay-verification JSON for executed historical regression tests and byte comparisons.

The author used AI-assisted coding, analysis and drafting. Results were computed on recovered files and must be independently reviewed; calculations, assumptions and decisions remain the author's responsibility. The manuscript is an exploratory working draft and not a completed or peer-reviewed paper.

## References and official data documentation

- U.S. SEC, [Metrics by Individual Security](https://www.sec.gov/data-research/sec-markets-data/marketstructuredata-security), 2025 Q3/Q4.
- U.S. SEC, [Metrics by Individual Security and Exchange](https://www.sec.gov/data-research/sec-markets-data/market-structure-data-security-exchange), 2025 Q3/Q4.
- U.S. SEC, [Market Activity Report Methodology](https://www.sec.gov/featured-topics/market-structure-analytics/market-activity-report-methodology).
- Nasdaq, [Equity Trader Alert 2025-76](https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2025-76), September 30, 2025.
- CTA, [Reg NMS Round Lots Enhancements FAQ](https://www.ctaplan.com/publicdocs/ctaplan/CTA_Round_Lot_Changes_FAQ.pdf), October 28, 2025.
- SEC DERA, [Shrinking the Market-Inside-the-Market: The Effects of Reducing the Round Lot](https://www.sec.gov/files/dera-srk-mkt-red-rnd-lot-2610.pdf), 2026.
- NYSE, [Smaller round lots: tighter spreads, but thinner liquidity](https://www.nyse.com/research/insights/smaller-round-lots-tighter-spreads-but-thinner-liquidity), February 2, 2026.
