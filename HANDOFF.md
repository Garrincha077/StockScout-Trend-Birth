## 2026-11-30 — Verified November EOD recovery

- Working branch `feature/verified-eod-recovery-20261130`, based on production `daf9cfe77f762623b85bccbc5bad365dfff7f70a`. Verified locally at 10:43 Europe/Zagreb. Production was still on November 20; the November 25 publisher built November 24 but stopped at the missing November 23 close-session gate. Later GITHUB_TOKEN trigger pushes did not start the publisher.
- All four exact original Unified Pages ZIPs for November 23/24/25/27 were read offline after checking their recorded sizes and SHA-256 digests. The recovered source-only quote files contain 2,595 / 2,605 / 2,615 / 2,623 prices, each with 100% original Unified-union coverage. Their full bytes, artifact identities and root-manifest hashes are pinned. See `docs/NOVEMBER_EOD_RECOVERY.md` for the provenance and reproducible extraction command.
- Only independently verified past source quotes can satisfy the operational session-gap check. The current day still needs its own actual Review snapshot, owner-watchlist sync, stage/close parity, exact source/content hashes, freshness, >=99% current coverage and aligned research. The recovered files are not input to statistics and never create observed stages, historical watchlist membership or completed outcome observations. Missing historical dates remain visible and calibration remains ineligible where evidence is missing.
- The recovery topic runs the full existing builder without production publication or owner sync. A new unconditional pre-publication gate uses the checked-out previous pointer; production retains its final post-fetch validation and race guard. The trial uses the committed watchlist placeholder and cannot establish actual production owner coverage. The production run must perform its existing current-owner sync before final activation.
- Independent consumer review confirmed action-aware forward outcomes skip transitions across missing exchange sessions, Early/Weekly entry inference keeps the gaps, and the change feed uses baseline-only when the preceding session is absent. Stability/Composite retain their documented saved-observation semantics. The no-send alert wording now uses the same qualifier.
- Local evidence extraction, strict loader/gate regressions and real publication-shell scenarios pass. Remote full-build validation and exact production/live publication checks remain the release gates. Main controller repair is tracked in PR #78; no manual Telegram send is part of recovery. Existing independent scheduled senders can later evaluate a successfully activated fresh bundle through their own guards.
- Companion PR browser CI exposed an existing Weekly Base fixture whose current-publication signal retained a hard-coded earlier entry date. The fixture now derives its dates from the versioned exchange calendar, with deterministic November 20/27 and December 7 regressions. Production chronology validation and every checksum/retry/UI assertion remain. The original invalid fixture is rejected and the corrected fixture is accepted by the unchanged production validator; exact-head remote browser CI is required after this test-only fix.

## 2026-11-18 — Android and production release candidate

- Release target is the existing [production app](https://stockscout-trend-birth-review-lab.vercel.app/) on `feature/unified-review-grid-lab`, via PR #76. At 18:47 Europe/Zagreb the release assets passed the full EOD and Research checks for November 17, Unified run `2026-11-17-eod-44227241477-1`, with 2,592 of 2,592 close observations and 2,126 of 2,126 Kell charts.
- The manifest keeps a complete v1 startup asset for the installed app and also lists the compact v2 asset for the new client. Cache v4 advances the service worker with the same PWA identity and origin. A simulated release in 390 px Chromium used the original production client, activated the update button, loaded v2 and retained its browser-local Watchlist. The current full snapshot and latest fallback use lossless gzip and the original November 17 dated archive is preserved.
- The release uses the existing signed-in Watchlist and browser-local plan storage. Cross-device plan sync requires deployment of its separate Supabase migration. Verify the production alias and the startup, Statistics and service-worker update after the exact release commit deploys.

## 2026-11-18 — Inspect individual Weekly Base outcomes

- Verified at 18:17 Europe/Zagreb on the [isolated Statistics preview](https://stockscout-trend-birth-review-git-e4c10f-garrincha077s-projects.vercel.app/statistics#siWeeklyBase), preview commit `70d35c1` and READY deployment `dpl_4d8atw59Nae7mKok526G7qbLE2Lx`. Expand **Pojedinačni slučajevi** and choose a signal date. The selected phase and horizon apply to both the case list and the aggregate above.
- The November 17 research bundle includes a separate checksum-verified case file with 29 cases on six dates. It loads on expansion. It records entry and exit dates, quoted closes, gross returns, matched controls and unavailable reasons. Future exit dates are labeled planned and derive from the published exchange calendar.
- Verified at 390 px. November 6 shows four measured pairs and +3.56 pp for that date. The four October 9 entries expose the missing October 19 exit EOD, and the November 13 cases expose pending outcomes. The report still reconciles to +4.261 pp across the three measured 5-session dates. Passed 131 Node and 26 Chromium tests, focused Python and aligned EOD bundle checks. The previous [CI 44353365455](https://github.com/Garrincha077/StockScout-Trend-Birth/actions/runs/44353365455) passed. Draft [PR #76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76) contains the source.

## 2026-11-18 — Weekly Base outcomes and matched comparison

- Verified at 17:56 Europe/Zagreb on the [isolated Statistics preview](https://stockscout-trend-birth-review-git-e4c10f-garrincha077s-projects.vercel.app/statistics#siWeeklyBase), preview commit `0b6a315` and READY deployment `dpl_9AWq34H5EwTJVXqrgbioT1chcnhP`. The Weekly Base tab links directly to the panel. Tested the actual archived data, report hash, 5/20/63-session views and mobile navigation at 390 px.
- As of the November 17 EOD, 36 verified shadow sessions from September 25 provide 29 first appearances across six comparable signal dates. October 15 and 19 are missing. The 5-session view has 19 observed of 23 matured, four missing and six pending. The matched view has 13 observed pairs across three dates, 2.683% versus −1.578% and +4.261 pp. At 20 sessions, nine unpaired outcomes have prices across two dates and the matched outcomes are pending. All longer outcomes are pending.
- Passed 263 Python, 131 Node and 26 Chromium tests, plus the exact research and EOD bundle checks. The [previous PR run 44349731391](https://github.com/Garrincha077/StockScout-Trend-Birth/actions/runs/44349731391) passed the immediate-range test and exposed a viewport-dependent sync fixture. The fixture now scrolls the relevant lazy chart into view while waiting for its status. Draft [PR #76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76) remains the source branch.

## 2026-11-18 — Owner account plan sync and chart navigation fix

- Verified at 17:38 Europe/Zagreb on draft [PR #76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76). The [isolated preview](https://stockscout-trend-birth-review-git-e4c10f-garrincha077s-projects.vercel.app/?view=watchlist) is READY on `2ca7762`, deployment `dpl_5fUBSKcSyb7VqFdABoPj8JfYvx4W`, with the November 17 EOD bundle. The shared Supabase database has no plan sync migration applied and no development branch was available. Preview operates in browser-local mode until a configured database provides the relation.
- Apply only after approval and test a signed-in account on two actual clients. The migration is `supabase/migrations/20261118162607_trend_birth_plan_books.sql` for the existing `stockscout_unified_api` schema. Local import is explicit, keeps device copies, preserves independent strategies, and keeps a competing active copy on its device. Account updates retry on a version conflict. Stored checkpoints move with the plan and remain available when a later device lacks history.
- Passed 131 Node and 25 Chromium cases. Two simulated mobile contexts moved a plan, synced the verified pivot event, and archived on a device with missing bars. Local PostgreSQL via PGlite verified the actual migration, stale-write protection, account isolation and denial for anonymous sessions. The earlier [CI 44345742770](https://github.com/Garrincha077/StockScout-Trend-Birth/actions/runs/44345742770) exposed a range-selection race. The revised same-frame regression and Back/Forward flow pass locally.

## 2026-11-18 — Archive Watchlist plan journals

- Verified at 17:17 Europe/Zagreb on the [isolated Watchlist preview](https://stockscout-trend-birth-review-git-e4c10f-garrincha077s-projects.vercel.app/?view=watchlist), preview commit `732a6f4` and READY deployment `dpl_7iufJo2bJpMJYmRrar8euZD8cMcx`. Archiving and reloading an actual November 17 CAKE plan at 390 px kept its original pivot, stop, maximum entry and the link to its exact Kell archive. The record showed that no later review was saved.
- The archive shows the last verified post-origin status and closing price, dated milestones, and links for the original and last checked EOD. A missing later session cannot overwrite the verified checkpoint. Older local archives remain readable and indicate missing follow-up evidence.
- Passed 128 Node and 24 Chromium cases. The mobile fixture reloads a later EOD with a missing session, archives the plan, reloads again and checks that both milestones and the exact prior assessment snapshot remain. Work continues in draft [PR #76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76). Test the first later comparable actual EOD, then assess syncing personal plans across devices through the existing owner workflow.

## 2026-11-18 — Saved plan levels and daily candle jumps

- Verified at 17:07 Europe/Zagreb on the [isolated Watchlist preview](https://stockscout-trend-birth-review-git-e4c10f-garrincha077s-projects.vercel.app/?view=watchlist), preview commit `271ffe2` and READY deployment `dpl_BkXkUCP7EXo6PNLMUpkPpK8kjsgp`. Mobile Chromium at 390 px rendered actual November 17 saved levels for CAKE Kell Swing and KLAR Early Trend Birth. The chart selector can return to the displayed EOD levels.
- A journal row selects its original saved plan and focuses the exact daily candle, extending the daily period when needed. If the source close basis or later daily coverage is unavailable, the saved overlay requires a verified series before drawing. The Kell zone starts at the plan date.
- Passed 126 Node and 24 Chromium cases, including card and dialog jumps, a weekly-to-daily switch and a later scan with a changed pivot. The earlier journal head `ca4efab` passed [CI 44341431100](https://github.com/Garrincha077/StockScout-Trend-Birth/actions/runs/44341431100). Source changes are in draft [PR #76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76). Test the first later comparable actual EOD and evaluate keeping journal milestones after archiving.

## 2026-11-18 — Watchlist plan journal

- Verified on the [isolated preview](https://stockscout-trend-birth-review-git-e4c10f-garrincha077s-projects.vercel.app/?view=watchlist) at 16:55 Europe/Zagreb, preview commit `d849968` and READY deployment `dpl_DKVUk8ptCqgTpRMBqPQ3GUxE1z3e`. Saved actual November 17 Early plan KLAR and Kell plan CAKE in a disposable mobile Chromium context. Both correctly awaited the first later close. The CAKE link opened its ticker in the exact November 17 archive.
- After later sessions, the active plan exposes the first qualifying closes against its original levels. An original stop breach remains final after a rebound. The app withholds milestones when price coverage, calendar or starting basis cannot be verified. Archiving retains the original plan and source link. The browser holds plan records locally.
- Passed 126 Node cases and 24 Chromium cases, including the synthetic three-publication Early journey and Kell entry-band, extension and stop boundaries. Prior source head `84ea011` passed [CI 44338907575](https://github.com/Garrincha077/StockScout-Trend-Birth/actions/runs/44338907575). Work continues on draft [PR #76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76). Next priorities include the original plan levels on the price chart and verification on the first later comparable real EOD.

## 2026-11-18 — Mobile navigation, ticker links and PWA shortcuts

- Verified on the [isolated mobile preview](https://stockscout-trend-birth-review-git-e4c10f-garrincha077s-projects.vercel.app/) at 16:42 Europe/Zagreb, preview commit `7a3e23e`, deployment `dpl_H55Z1boMsCmz1X4Dp7v5NSDyV2t2`. CAKE opens from the Kell shortcut, Back dismisses its detail, Forward restores the selected chart range and the Statistics return link restores Kell. The offline screen retains the exact URL and retry restores the same ticker and range.
- Ticker links include view and chart range plus existing archive identity when present. Sharing strips authentication and unrelated URL values. A public off-list ticker uses the active lookup bucket without editing personal Watchlist membership. The updated PWA manifest has Early, Kell, Watchlist and Statistics shortcuts.
- Passed 124 Node tests and 24 Chromium tests. Verified in mobile Chromium at 390 px. Native Android launcher behavior awaits device testing. Prior SPY and Watchlist change passed [CI 44336219169](https://github.com/Garrincha077/StockScout-Trend-Birth/actions/runs/44336219169). Working branch remains draft [PR #76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76).

## 2026-11-18 — Date-aligned SPY reference and Watchlist chart hydration

- Verified on the [isolated mobile preview](https://stockscout-trend-birth-review-git-e4c10f-garrincha077s-projects.vercel.app/) at 16:28 Europe/Zagreb, preview commit `9943de4`, deployment `dpl_51vPfYPt1ZixgGFKcqdfAfyTevHW`. The November 17 activation includes 1,257 SPY reference dates from November 2021. Current shortlist coverage is 15/15 Early, 12/12 Kell and 15/15 Weekly. The browser loads the shared reference only for an incomplete chart.
- Verified the earlier-missing KLAR daily and TXNM floor-week values in Chromium at 390 px. Held the Watchlist bucket while opening CAKE and confirmed that the modal stayed open, hydrated the original ticker and reused the same SPY request. Failed chart loads expose a retry button.
- Passed 260 Python cases, 121 Node cases and 22 Chromium cases. The aligned November 17 EOD gate passed. Prior Kell cohort change passed [CI 44331645327](https://github.com/Garrincha077/StockScout-Trend-Birth/actions/runs/44331645327). Source branch is draft [PR #76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76). Next: cohesive mobile/PWA workflow pass and validation on the first later comparable EOD.

## 2026-11-18 — Kell Swing execution by setup and radar breadth

- Verified on the [isolated Statistics preview](https://stockscout-trend-birth-review-git-e4c10f-garrincha077s-projects.vercel.app/statistics#siKellCohorts) at 16:04 Europe/Zagreb, preview commit `7a520fe`, deployment `dpl_HMvFg1dCKRUSTBm6AzDppdNQ9dgk`. Archived and reconstructed plans have separate group views, with the same 5/10/20-session and 20/50 bp controls. Breadth is the matched-ticker change in 3+/4 at the signal EOD with a 0.5 percentage point threshold.
- The November 17 bundle has five archived plans awaiting maturity. The historical 5-session sample has 190 selections, 170 evaluable plans and 117 fills across 33 fill dates. Net R is 0.102–0.217 at 20 bp and −0.036 to 0.079 at 50 bp. Group results are descriptive and mix different setup composition across breadth states.
- Actual archives and the aligned EOD publication gate passed. Passed 258 Python cases, 120 Node tests and 20 Chromium tests. The preceding matched-cohort PR head passed [CI 44328752307](https://github.com/Garrincha077/StockScout-Trend-Birth/actions/runs/44328752307). Draft [PR #76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76) remains the working branch. Next: extend date-aligned SPY history and run a cohesive Android/mobile workflow audit.

## 2026-11-18 — Trend Birth outcomes against same-session controls

- Verified on the [isolated Statistics preview](https://stockscout-trend-birth-review-git-e4c10f-garrincha077s-projects.vercel.app/statistics) at 15:49 Europe/Zagreb, Vercel deployment `dpl_5huzbjt4fz49j7RojQ74GZLksYuk`, preview commit `b5a6f5e`, November 17 EOD. Controls match the previous radar phase, prior price and 20-session return. Selection is fixed before outcomes and uses the same-date evaluated universe. Archived sectors and liquidity are unavailable.
- Early Trend Birth has one observed session and no measured comparison yet. The independent daily 4/4 reference has 757 new entries across archived history, 264 matched, and 210 matched 5-session outcomes across 12 dates. Average daily gross spread is −1.826 percentage points with seven missing pair outcomes and 47 pending. This is an observed sample with overlapping holds and limited coverage.
- Local EOD publication gate passed with 2,592 aligned prices. Passed 256 Python cases, 120 Node cases and 20 Chromium cases. The preceding chart change passed [CI 44325828037](https://github.com/Garrincha077/StockScout-Trend-Birth/actions/runs/44325828037). Draft [PR #76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76) remains the working branch. Next: segment verified Kell plan outcomes by setup and market context alongside the aggregate.

## 2026-11-18 — Candle inspection and Weekly Base decision levels

- Verified on the [isolated preview](https://stockscout-trend-birth-review-git-e4c10f-garrincha077s-projects.vercel.app/) at 15:34 Europe/Zagreb on November 17 EOD data, preview commit `1606a9f`, deployment `dpl_C9A6HZc2wcXRovqXA2e7wCBP7Uvq`. A tap, slider or arrow selects one bar across price, volume and SPY relative strength. Price shows the selected close, OHLC and change from the prior close. The range selection resets to the latest bar.
- Weekly Base shows percent distance from the last completed weekly close to the pivot and first detected resistance. The floor link selects the latest bar that touched the model's pre-launch window low. Volume and RS show unavailable states for unmatched dates.
- Passed 120 Node cases and 20 Chromium cases. The EOD change feed head passed [GitHub CI 44323799663](https://github.com/Garrincha077/StockScout-Trend-Birth/actions/runs/44323799663). Active branch is `codex/review-lab-rebuild`, draft [PR #76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76). Next priorities are outcome cohorts with matched controls and wider date-aligned RS coverage.

## 2026-11-18 — Strategy changes since the previous exchange session

- Verified the [isolated preview](https://stockscout-trend-birth-review-git-e4c10f-garrincha077s-projects.vercel.app/) on November 17 EOD data at 15:21 Europe/Zagreb, preview commit `58602b6`, Vercel deployment `dpl_FakbPaFKvaZY8RD4Qren8ZodZq47`. Opening the mobile panel fetches one 2.9 KB feed. A ticker outside the loaded shortlist opens through its checksum-verified ticker bucket and chart shard.
- The feed compares Early Trend Birth and Kell Swing independently on the intersection with verified closes, including tickers outside the shortlists. The November 16 canonical archive lacks both strategy contracts. The November 17 preview shows the baseline limitation and the day's actual selections.
- The draft implementation is [PR #76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76). Production requires owner approval. The previous ticker chart change passed [GitHub CI 44320163598](https://github.com/Garrincha077/StockScout-Trend-Birth/actions/runs/44320163598). Next: verify the first pair of actual comparable sessions and continue chart evidence and outcome-cohort improvements.

## 2026-11-18 — Ticker chart evidence

- Verified locally at 15:00 Europe/Zagreb on draft PR [#76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76). The ticker dialog pairs price with aligned volume and SPY relative strength and has its own daily/weekly selector. Weekly Base opens on the model range. Kell opens on three months and Early Trend Birth on six months.
- Volume compares the latest bar with the preceding 20 daily or 10 weekly bars. The relative series starts at 100 on the first available point and ends on the latest matched date. Compact and Bottom-only charts may lack this source series. The display marks missing coverage.
- Passed 119 Node and 19 Chromium cases. Verified the [isolated preview](https://stockscout-trend-birth-review-git-e4c10f-garrincha077s-projects.vercel.app/) at 15:03 Europe/Zagreb on November 17 EOD data, preview commit `0e8c2b8`, deployment `dpl_MBB5iPuejMm6ktghHVwX66QHXS33`. Next priorities are a dated EOD change feed, stronger benchmark coverage and outcome cohorts with matched controls.

## 2026-11-18 — Kell Swing statistics enter the signed research bundle

- Verified locally at 14:43 Europe/Zagreb on draft PR [#76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76). The Statistics page separates archived plan execution from reconstructed selection results and lets readers choose horizon and cost. The Kell tab links directly to the report.
- Preview fixture uses the November 17 activation. Five archived plans await outcomes. The reconstructed 5-session comparison uses 34 complete EOD pairs and 170 selections per strategy. Data source/cutoff validation passed against the exact staged publication.
- Verified with 238 local Python cases excluding the Linux shell fixture, 116 Node tests and 19 Chromium tests. The previous saved-plan change also passed [remote CI 44314215530](https://github.com/Garrincha077/StockScout-Trend-Birth/actions/runs/44314215530). Preview smoke for the new panel follows.

## 2026-11-18 — Saved plans and readable Early Trend Birth outcomes

- Verified locally at 14:27 Europe/Zagreb on draft PR [#76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76). Early Trend Birth and Kell can save the original close and levels against the exact snapshot. Active plans appear in Watchlist and can move to a local archive. Plans use account-scoped browser storage.
- Watchlist compares the saved prices with completed closes from a continuous XNYS window. A first invalidation remains visible after a rebound. Missing sessions and origin-price revisions produce explicit unavailable states. Research access and source ranks are preserved.
- Early Trend Birth Statistics now selects one horizon at a time, shows pending or missing outcomes explicitly and distinguishes positive and negative median lead. Local checks passed 116 Node and 18 Chromium cases. Preview refresh and remote smoke follow.

## 2026-11-18 — Weekly Base chart focused on the analyzed consolidation

- Verified locally at 14:02 Europe/Zagreb on draft PR [#76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76). The Weekly Base card and detail now open on the model window, shade the pre-launch range and mark the pivot and detected overhead level. The card shows the completed weekly close and its distance from the pivot.
- Weekly charts use the model cutoff. For the November 17 EOD preview, the latest completed bar is November 13. The five-year option remains selectable. Local Node and mobile Chromium checks passed, including the focused chart and detail opening.
- The previous rebuild's finished report, verified CI, migration steps and installable preview are linked in draft PR #76. Production requires owner approval.

## 2026-11-18 — Demand-loaded Weekly and Kell chart views

- Verified locally 2026-11-18 13:39 Europe/Zagreb on `codex/review-lab-rebuild`, draft PR [#76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76). The earlier chart head passed [CI 44304479874](https://github.com/Garrincha077/StockScout-Trend-Birth/actions/runs/44304479874).
- The initial manifest resolves early Trend Birth. Weekly Base and Kell shortlists load with their charts in checksummed files on selection. Foreground refresh verifies the visible list before replacing it. The date archive uses the existing full snapshot.
- Verified locally with 236 Python excluding the Linux fixture, 113 Node and 16 Chromium regressions. Ran the full staged EOD gate with actual November 17 data. Vercel preview deployment and direct network measurement are in progress.

## 2026-11-18 — Strategy levels plotted on mobile

- EOD chart cards and ticker details mark the current strategy's support, pivot and invalidation, or Kell pivot, maximum entry and stop. Level labels and values are available in the canvas description. The same prices are retained in the cards when a level is beyond the plotted range.
- Previous feature CI [44302473539](https://github.com/Garrincha077/StockScout-Trend-Birth/actions/runs/44302473539) passed all GitHub Python, Node, Chromium and real-source checks. The isolated full EOD replay passed 2,592/2,592 close and 2,126/2,126 Kell chart checks. Staged preview uses November 17 data.

## 2026-11-18 — Watchlist ticker lookups and PWA update

- Last verified locally 2026-11-18 13:16 Europe/Zagreb on `codex/review-lab-rebuild` (draft PR [#76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76)). The previous head's Linux, browser and real-source build checks passed in [run 44300636976](https://github.com/Garrincha077/StockScout-Trend-Birth/actions/runs/44300636976).
- New EOD publications attach exactly 64 bounded, hashed ticker lookup buckets. The current Watchlist only requests buckets for saved tickers and visible chart shards pinned to the same Review snapshot. A failed refresh keeps the prior published rows. Older archives and older publication manifests use their existing snapshot format.
- Local checks passed 235 Python outside the Linux shell fixture, 113 Node and 15 Chromium. Cases include failed ticker lookup and retry, missing symbol, no full current archive download, and additive PWA worker cache migration.
- Next: stage an isolated installable Vercel preview using rebuilt data, compare current mobile transfers to the baseline, and record the approval and rollback procedure.

## 2026-11-18 — Early Trend Birth and outcome cohorts

- Last verified locally 2026-11-18 13:04 Europe/Zagreb on `codex/review-lab-rebuild`, draft PR [#76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76).
- Separate Early Trend Birth shortlist exposes evidence of base repair, relative strength, support, invalidation and reclaim pivot. New daily stage shards preserve the roster. The corrected report automatically matures 20/63/126/252-session outcomes alongside dated daily 4/4 and Weekly Base comparisons.
- Archive replay with 36 observed dates shows a median six-session early lead among 38 matched daily names. Only 10 of 122 observed early 20D alerts reached the top decile. Data and reconstruction limits are recorded in [the validation report](docs/REVIEW_REBUILD_VALIDATION.md).
- Local tests passed: 234 Python outside Linux shell fixture, 113 Node and 14 Chromium. Prior feature and controller PR CI passed. Next: ticker- and view-scoped Watchlist, installable preview, and rollout evidence.

## 2026-11-18 — Same-session corrections and Kell Swing

- Last verified locally 2026-11-18 12:49 Europe/Zagreb on `codex/review-lab-rebuild`, draft PR [#76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76). [Previous head CI](https://github.com/Garrincha077/StockScout-Trend-Birth/actions/runs/44296002903) passed the unit, Linux publication shell, Chromium and verified read-only snapshot steps.
- Same-day correction switches the latest stage, price and corrected outcome artifacts. Dated Review links keep their initial bytes. The latest quality reading can show a revision without modifying the date history. A rollback to an older attempt is rejected. Kell graph shards are addressed by bytes so different chart contents under one Unified run are preserved separately.
- Kell Swing is a separate shortlist with price pivot, stop, maximum entry, gap and explicit watch/confirmed/extended/invalidated state. Existing shortlist fields remain for older archive readers. The replay in [the validation report](docs/REVIEW_REBUILD_VALIDATION.md) measures matched rank selection and costs on the pinned EOD archives.
- Local verification includes 231 Python tests outside the Linux fixture, 113 Node and 13 mobile Chromium tests. The next PR CI must cover the exact new head. Development work on the production controller uses a separate topic based on `main`.
- Next: independent early Trend Birth scanner, maturing long-horizon results and before/after cohort comparison, followed by per-ticker watchlist loading, installable preview and release verification.

## 2026-11-18 — Snapshot-bound research and mobile freshness

- Verified locally 2026-11-18 12:32 Europe/Zagreb on `codex/review-lab-rebuild`, draft PR [#76](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/76).
- The proposed EOD publisher computes corrected Trend Birth outcomes, Kell forward validation and Gold Set before activation. The publication binds these and the alert payload to one content-addressed research file, with a validation gate after the workflow's Git restore. Former outcome shards are retained for comparison.
- In mobile Chromium, displayed session labels remain tied to the data on screen. Foregrounding swaps to a fully loadable new snapshot and preserves the old dataset on an incomplete update. Archived links remain pinned and an empty watchlist does not load the full archive. Nonempty watchlist demand loading remains next.
- Local verification: 221 Python tests outside the Linux publication-shell fixture, 113 Node tests and 12 Chromium tests. First PR CI found a missing module in the miniature checkout, corrected in this change. Re-run the same Linux tests on the new head.
- Next: support corrected same-session activations across existing histories, finish Kell and early Trend Birth as distinct views, add per-ticker watchlist and release preview with before/after evidence. Production approval remains with the owner.

## 2026-11-18 — Review Lab rebuild, data baseline

- Last verification 2026-11-18 12:18 Europe/Zagreb. Work in `codex/review-lab-rebuild`, based on active Review Lab source `82b12be`. Production remains on the existing branch. Last observed public source session was 2026-11-17 with 81 bootstrap candidates and charts.
- Kell validation now canonicalizes daily sessions, uses the committed XNYS calendar, measures from the first subsequent open and excludes incomplete windows. The real 48-session replay produced 75,756 of 90,120 expected 5D observations (84.06%, up from 67.39%). The 99% calibration threshold is still unmet.
- Tracked fallback can supply 156 completed weeks. The staged scanner marks an off-session last bar unavailable for Daily and Weekly Birth and keeps the historical chart visible. New quote extraction checks the date when the originating analysis exposes it.
- A side-by-side corporate-action replay uses the permanent as-published archive and a source-verified ledger. It produces 10,019 confirmed transitions (34 event dates) and 7,169 observed 5D outcomes as of 2026-11-17. EMBJ 3→4 on 2026-11-09 is −8.3636%, originally −77.0909%. The staged action ledger has partial coverage and should not imply an exhaustive market feed.
- Verified locally with 218 Python tests and 110 Node tests. Six Linux shell publication integration tests require CI or an equivalent Linux Git environment. The corrected stage reports are produced separately from the legacy archive for migration comparison.
- Next: integrate versioned reports and point-in-time publication validation, then implement the Kell swing view and the independent early Trend Birth model, measure both, and verify mobile preview. Production rollout requires review and authorization.

## 2026-10-30 — Chart coverage tolerance ACTIVE

- Verified 2026-10-30 10:41 UTC: PR #73 merged into `feature/unified-review-grid-lab` at `9ec843ae5d7b69a48eb594eea90786c4f1810149`; reviewed head `060deb4d2bc73a17a800fe613dd8f4d858257adb`. Vercel production `dpl_3t7zULr7evFxzdrmQpCa4Wejps9g` independently READY and assigned to the public alias. Public HTML loads `app.js?v=chart-coverage-20261030`; served JS SHA256 exactly matches the reviewed source.
- Active chart-only gate: >=99% of matched Kell candidates must have complete usable daily/weekly charts. Missing tickers are disclosed, remain in the candidate list with unchanged scores/order and get an unavailable-chart notice. Wrong source/date/hash, missing whole shards and the separate evaluated-price/freshness gate remain blocking.
- Validation: 212 Python / 109 Node tests; final-head CI `41040578661` SUCCESS including 9 real browser cases and immutable publication validation; Vercel preview succeeded. The exact production compact-validation code and bundle validator pass an OFFLINE COPY of Oct29 with 2,264/2,265 charts (99.9558%) and reject 2,242/2,265. Public data was not deliberately damaged.
- Public source remains verified Oct29 with 80 Review candidates/charts. New automatic publisher `41041775102` was still building stage history at this checkpoint; this is not a claim that its entire publication/research workflow has completed. The prior verified publication remains available.
- No scanner/ranking/model weights, notification sender, schedule or historical archive policy changed. The browser stale-publication test now pins its source date along with its clock; production freshness logic is unchanged. Existing research/quote gaps and V3 restrictions remain as documented below.

## 2026-10-30 — Chart coverage tolerance prepared

- Last verification: 2026-10-30 UTC; implementation topic `fix/partial-chart-coverage-20261030`, based on `e7e5d12a319a39c3fc1d8d1552092f5b67137902`. PR #73 is not yet deployed. Remote model tests passed; browser CI needs the stale-publication fixture pinned alongside its frozen clock after the moving dataset advanced to Oct29. Rerun/rollout remain next.
- Existing production recovery is verified: Oct29 session, 80 Review candidates/charts, 2,265 Kell candidates/charts, matching public bootstrap, immutable Kell/chart source, market internals and Composite. Production branch remains `feature/unified-review-grid-lab`. A separate historical-calibration job was still running when the production recovery was verified.
- Prepared change: permit >=99% complete daily/weekly Kell chart coverage, preserve all candidates/scores and explicitly list/label unavailable charts. Wrong source/date/hash, missing entire shards and the independent 99% evaluated-price gate still fail. No new scanner, schedule, notification send or historical rewrite.
- Local checks: 212 Python, 109 Node, JS syntax/diff checks pass; actual-source offline one-chart/below-threshold replays cover the recovery failure. Full details: latest PROJECT_LOG entry.
- Next: PR validation, merge to the existing production branch, confirm the new UI script and publisher job. Previously documented research/quote gaps and V3 restrictions remain unchanged.

## 2026-10-26 — V3 comparison and EOD publication guard live

- **Final verification 2026-10-26 18:44 UTC:** PR #71 merged as `2008e445e466cf6f450243fa32c2effd51ceda67`; production Vercel `dpl_4EZvE9XHcUeMMYwdNXJHjUjAMSis` independently READY. Active branch `feature/unified-review-grid-lab`. Final-head CI `40377938425` SUCCESS: 206 Python, 107 Node, 9 real Chromium cases.
- **Live UI:** public `/statistics` and Review verified at 390/1440px with real network data, no local fixtures, no observed JS/HTTP errors or document overflow. Frozen Oct23 V2/V3 comparison loads on opening, shows 74.52%/97.67% matured 5D coverage and honest immature 20/60D values; live V2 remains default. Home has 15 Weekly/5 Kell and real details. Phone coverage summary fits all three columns.
- **Production gate verified:** workflow `40378983041`, build job `121769737954` SUCCESS; atomic publication step SUCCESS. Actual gate output at `2026-10-26T18:43:02.744177+00:00`: session/expected session Oct23, source run `2026-10-23-eod-40042215150-1`, 2,614/2,614 evaluated prices, >=99% policy. Dataset unchanged, so no new data commit was created. Separate existing historical-calibration job `121774418518` was still running; this is not a claim that the entire research workflow completed.
- **Freshness:** Review/Statistics read the shared XNYS close calendar (2025–2030, four-hour grace). Calendar and V3 comparison production HTTP200 bytes match Git SHA256. No Oct26 EOD is claimed before actual source publication. Last-good remote data remains served on gate failure; integration regressions verify refusal before commit/push.
- **Method and evidence:** `docs/review/STATISTICS_V3_EOD_GUARD_20261026.md`; local `/workspace/scratch/tb-v3-visual/live.json`, screenshots and `/workspace/scratch/tb-v3-production-verification.log`. V2 and reconstructed V3 historical JSON, scoring, calibration flags and selected sources unchanged.
- **Remaining:** 109 missing matured V3 outcomes, uncertain intervening historical owner membership, corporate actions/delistings and independent holdout; physical-phone real-owner login still awaits user confirmation. Do not activate V3 or calibrate Composite based on coverage alone. Calendar regeneration required for exchange rule changes or before 2031.

## 2026-10-26 — PR #71 validation and mobile comparison follow-up

- **Checkpoint 18:28 UTC:** PR https://github.com/Garrincha077/StockScout-Trend-Birth/pull/71; implementation `32f71c1` passed CI `40376953720` and preview `dpl_5ZadHYRhWTb5YQKgD9FLxob7M1zm` READY. Main production remains baseline `340b8c6` until merge.
- Preview 390/1440px browser flow passed; calendar fulfilled locally because preview rewrites use production data. Visual follow-up makes V2/V3 coverage columns fit a phone, styles the selector and explains detailed-table horizontal scrolling. Focused mobile fit regression added. Final head CI and real production calendar/UI verification remain next.

## 2026-10-26 — V3 comparison UI and EOD guard prepared

- **Checkpoint 18:20 UTC:** topic `feature/statistics-v3-eod-guard-20261026`, based on production data `340b8c6`. Last independently checked production deployment `dpl_8FnhRHcwnSrH2dnsMey7jCMRxRc2` READY for that baseline; this new implementation is not yet deployed.
- **Statistics:** lazy expandable V2/V3 comparison pinned to common Oct23 date, coverage and per-stage 5/20/60D tables, explicit membership/reconstruction limitations. Live V2 remains the default; no calibration or history migration.
- **Publication:** local XNYS close calendar 2025–2030 (64,891 bytes), four-hour grace after scheduled close; pre-commit gate checks freshness, source/digest alignment, current stage/quote identity, >=99% evaluated quote coverage and no newly skipped sessions. Review/Statistics display stale or unconfirmed freshness honestly. Last valid remote publication is retained on failure.
- **Validation:** 203 Python +107 Node +9 Chromium tests pass; three further publication cases cover skipped sessions, wrong run and insufficient matching quotes. Real current Oct23 bundle passes with 2,614/2,614 evaluated quotes. Static build/syntax/diff checks pass. Details and reproduction: `docs/review/STATISTICS_V3_EOD_GUARD_20261026.md`.
- **Next:** run PR CI, publish and verify production UI/data; actual next EOD cannot yet be claimed. Physical-phone owner login remains user confirmation; remaining 109 V3 quote gaps and corporate-action/holdout work remain open.

## 2026-10-26 — Completed production verification and persisted separate V3

- **Final checkpoint 2026-10-26 15:07 UTC:** PR #69 deployed and its post-merge build/publication succeeded. Last independently verified UI/data deployment `82b652f` / `dpl_9FGLTCkgM8txqEacvaaWYCAsmQ46` READY. Desktop/mobile/Statistics and real full Research/detail/Ready-filter flow succeeded with matching pinned source identity, no observed app errors and no extra Kell download. Initial bootstrap ~693 KB decoded /245 KB encoded. Physical-phone owner sign-in remains awaiting user confirmation.
- **PR #70 merged** as `4c6d94e977aff1e38d5a49325f4053fd4a93a276` after green GitHub CI and Vercel preview. The two reconstructed inputs and comparison are now available under `/data/recovery-v3/`; all three live HTTP responses are 200 and match committed SHA256 exactly. V3 remains separate: active V2 Statistics/pointers/archives and all calibration weights are unchanged.
- **Result:** V3 22/22 sessions, 5D outcomes 4,567/4,676 (97.67%) versus V2 3,255/4,368 (74.52%); 109 ticker-quote gaps remain. +803/−375 event identities, 298 predecessor changes; no 20D/60D maturity. Last-observed prior owner membership is explicit, never claimed exact for missing days. No invented prices or current-history fallback.
- **Evidence/tests:** 198 Python tests pass, including 7 recovery tests; PR #70 CI reran all Python/Node/browser checks successfully. Original ZIP evidence remains in draft release 423075292; no raw source binaries added to Git. `docs/review/EOD_RECOVERY_V3_20261026.md` and `lab/data/recovery-v3/comparison.json` contain the method, hashes and rollback. A separate ~697 KB ZIP holds full V3 monthly outputs locally.
- **Next:** keep #62 open; review remaining quote coverage, corporate actions, exact historical owner-state limitation and holdout before any V3 activation or Composite calibration. Next genuine source EOD after Oct23 cannot be verified before it is published; the existing-source publication refresh has been verified.

## 2026-10-26 — Review fixes live; missing-session V3 comparison prepared

- **Verified 2026-10-26 14:50 UTC:** PR #69 merged as `d1711e4`; post-merge production publication `82b652f6f2aef13d5617dfcee48ff3aae1d38d7a`, Vercel `dpl_9FGLTCkgM8txqEacvaaWYCAsmQ46` READY. Workflow `40339525673` build/publish job SUCCESS, including reset-preserved compact pointer, Review/Kell identity and EOD publication; separate historical calibration was still running. Data source remains the valid 2026-10-23 EOD, not an invented Oct26 close.
- **Live verification:** desktop/390px/Statistics load without observed JS/HTTP errors; 15 Weekly/5 Kell, detail/navigation work, initial requests use ~690–693 KB decoded / 244–245 KB encoded bootstrap and no full Review/Kell payload. Physical-phone real-owner login is not verified; simulated auth regression remains explicit.
- **Active topic:** `fix/trendbirth-eod-recovery-20261026`, implementation `0e0ec1a3aa9edc260379cc9f3b82112b4956ba50`, draft PR #70 (https://github.com/Garrincha077/StockScout-Trend-Birth/pull/70), based on the post-publication branch. Remote validation is pending. Two original draft-release ZIPs reverified by size/SHA/CRC/run/date; frozen radar bytes also verified at the pre-session Sept24 commit. Recovered Oct15/19 contain 2,646/2,602 evaluable close/stage rows. Stale/missing QRVO/TJGC (Oct15), HNST/QRVO (Oct19) remain unavailable.
- **V3 is isolated, not activated:** `lab/data/recovery-v3`; comparison recreates the published V2 first and verifies seven V2 input files unchanged. V3 22/22 sessions, 58,199 evaluated quotes; 5D outcomes 4,567/4,676 (97.67%) versus V2 3,255/4,368 (74.52%). Remaining 109 missing outcomes are ticker quote gaps. Event diff +803/−375, 298 predecessor changes, 1,014 shared outcome-record changes. 20D/60D remain immature; calibration and migration are false.
- **Membership caveat:** checked-in CLOV-only watchlist was not the full OIDC runtime list. V3 uses identical 16-name lists from verified Oct14/16 prior snapshots, with `trackedMembershipExactOnRecoveredSession:false`. No future owner state or current Yahoo data is borrowed. This caveat prevents calling the full historical owner scope exact or silently replacing V2.
- **Tests/artifacts:** 198 Python tests pass; source recovery/data contract and baseline immutability covered. PR #69 had 104 Node +6 Chromium passing and live Vercel/production verification. Full method, limitations, commands and rollback: `docs/review/EOD_RECOVERY_V3_20261026.md`; machine-readable comparison and two compact reconstructed inputs retained, original ZIPs stay in their existing draft release. Offline scripts add no schedule/API/Telegram behavior.
- **Next:** review the additive V3 comparison PR and tracked-membership policy. Keep #62 open and production V2 unchanged; resolve quote/corporate-action/holdout requirements before migration or Composite recalibration.

## 2026-10-26 — Application review corrections (topic branch; not production)

- **Verification checkpoint: 2026-10-26 13:44 UTC.** Active implementation branch `fix/trendbirth-review-20261026`, based on `168fc51bfc207e134d29e6b30201e7c087c3c1d8`. Implementation `800af98cb5fc15a84fc4934b618f75e81204d990`; draft PR https://github.com/Garrincha077/StockScout-Trend-Birth/pull/69. Local verification complete. GitHub validation run `40333107938` and Vercel preview are in progress; no production rollout.
- **Live baseline rechecked:** production remains `feature/unified-review-grid-lab` / `168fc51`, Vercel `dpl_9D9QbegVHSDyQPiPoaoJf1k6DsiV` READY. That is the existing baseline, not this topic implementation. Data EOD 2026-10-23; Weekly/Kell lists 15/5; the known 20/22 EOD coverage and Oct15/19 gaps remain.
- **Startup:** immutable compact Review companion and additive publication pointer reduce the measured initial JSON from 99,125,717 to 689,992 bytes (242,095 gzip); full Research/Watchlist loads on demand. Existing exact archives and legacy mode keep their source identity. No eager Kell download; publication shell preserves the compact files across reset.
- **Correctness:** strict Kell source/schema checks; missing-number display; remote-authoritative account watchlists with explicit local import and user-scoped caches; chart MAs computed before viewport cropping; offline versioned XNYS holiday-week completion; resistance boundary highs and honest observed-window labels. Collapsible summary and direct Watchlist navigation.
- **Model audit:** `docs/review/weekly-definition-comparison-20261026.json`; 2,176 retained chart histories of 2,615 tickers, 2,174 archived/replay matches. Before/after replay top-15 unchanged; 36 resistance records change, including 6 score/stage/eligibility records. Coverage-limited definition audit, not return validation. Future weekly output is versioned v2.1; historical records are not rewritten. Composite/Kell weights and sender settings are unchanged; no extra scanner/API/cron.
- **Validation:** 191 Python + 104 Node tests pass. All 6 Chromium cases pass; the 2 new Review cases were rerun successfully after the final auth/legacy guards. Build, YAML and diff checks pass; 390/1440px screenshots verified. Auth is simulated locally, without real email/DB writes. See `docs/review/IMPLEMENTATION_20261026.md` for reproduction and rollout boundaries.
- **Next:** inspect PR #69 CI and preview after the final documentation checkpoint. Vercel previews still rewrite data to the production branch, so compact-source behavior needs a post-merge live check. Verify the next real EOD's compact pointer survives publication. Separate remaining work: versioned missing-session recovery, corporate-action/delisting audit, Weekly outcome validation and safe archive migration.

## 2026-10-25 — Statistics review fixes (topic branch; not deployed)

- **Verified 25.10.2026. 12:50 Europe/Zagreb (11:50 UTC):** branch `fix/statistika-review-20261025`, implementation `12af4569385243607b44b6306237c6f33286a5ec`, based on production `67335b953cef64ba57bbf3ae4f8e03f9db4dedbf`. These fixes await PR CI and review; they are not a production deployment.
- **Publication:** retain/restore the refreshed Composite JSON across the publisher's Git reset and assert its date/last score against the aligned EOD bundle. Regression executes the actual publication shell in a tiny local Git repository, including reset, checkout, commit and push to a local temporary remote; stale Composite must stop before commit.
- **Mobile / loading:** both charts reveal the selected marker within their own horizontal scroll area, without scrolling the document. Selection/source synchronization also handles the calendar arriving after Composite.
- **Calendar:** use actual exchange-session dates already computed by stage-forward, exported as additive `exchangeSessions`. Older V2 reports reconstruct the verified coverage window from observed dates plus their explicit missing-session list. Without an aligned calendar, continuity stays unknown; weekends/holidays are never guessed. No added data provider, scanner or schedule.
- **Validation:** reject missing/non-numeric market percentages and inconsistent paired flow; evidence release verification requires both exact pinned source identities, ZIP names, sizes and digests. The real draft release was read-only reverified successfully with the stricter verifier; ZIPs were not reuploaded.
- **Checks:** 188 Python + 98 Node + 4 real Chromium tests pass; static build, workflow YAML and shell syntax pass. All 20 actual heat histories (scores, factors, ranks, momentum and labels) exactly match the reviewed production baseline. Existing raw/derived data archives, Composite formula/weights, rankings and Telegram behavior are unchanged. Browser regressions run only in the existing PR validation workflow.
- **Last live data verification:** 25.10.2026. 12:29 Europe/Zagreb; production JS/compact data matched `67335b9`, latest EOD 23.10., 20/22 archived sessions and gaps 15/19 October. Review and merge this fix PR after green checks, then verify the next actual EOD publishes a matching Composite date. Versioned V3 recovery of the two missing sessions, split handling and return calibration remain separate follow-up work.

## 2026-10-25 — Market Thermometer: pet jednakih temperaturnih zona (prva verzija)

- **UI:** kartice Quality breadth, pressure, 4/4 i trajnosti dobivaju semantičku nijansu po **povijesnom temperaturnom percentilu**; 0–<20 tamno zeleno (vrlo hladno), 20–<40 svijetlo zeleno, 40–<60 žuto, 60–<80 narančasto, 80–100 crveno (pregrijano). Za preostale dinamičke kartice boje ne predstavljaju temperaturu.
- **Formule:** Market Thermometer 0–100 = aktivno ponderirani PIT percentili breadth (40), pressure (30), 4/4 (20), 10-EOD persistence (10), s midrankom i najviše 252 **prethodne** stvarne EOD točke. Svaki faktor zahtijeva ≥12 ranijih valjanih podataka; sva tri core faktora su obvezna, nespremna persistence se izostavlja i težine se normaliziraju. To je opis relativnog stanja StockScout setupa, ne tržišna valuacija, vjerojatnost rasta ili trading signal.
- **Dinamika odvojena:** 5-EOD velocity (45), dvije nepoklopljene 5-EOD brzine za acceleration (30) i matched-quality delta (25) daju normaliziranu skalu −100…+100, uz ±30 za promjenu i potvrdu 2 susjedna EOD-a; usporedni flow ne sudjeluje pri preklapanju <95%.
- **Povijest:** zaseban termalni SVG 0–100 s pet zona, datumska kontrola i tablica sirovo/PIT percentil/aktivna težina/doprinos. Odabrani stvarni EOD datum i raspon sinkronizirani su s Composite grafom; za ETF proxy sinkronizacija je onemogućena i objašnjena. Prazni trgovački dani nisu interpolirani. Komponenta čita postojeći kompaktni JSON, bez novih skenova, troškova ili promjene Composite formule.
- **Zasad:** arhiva ima 20 stvarnih EOD dana (2026-09-24…2026-10-23), samo osam preliminarnih temperaturnih opažanja (od 2026-10-12); 2026-10-23 iznosi približno 33,92/100 (hladno), bez dovoljno povijesti za persistence percentil. Srednja pouzdanost tek nakon ≥60, duža nakon ≥120 prethodnih opažanja. Nedostaju 15. i 19. 10., nema backfilla.
- **Provjera:** Node unit/regression tests/trend-birth-heat.test.cjs; PR CI i live Vercel vizualni pregled obavezni prije proglašenja isporučenim.

## 2026-10-25 — Prevent stale Composite EOD JSON through Vercel external rewrites

- **Fix:** Set `x-vercel-enable-rewrite-caching: 0` only on `/data/(.*)` in `lab/vercel.json`, retaining `Cache-Control: no-store, max-age=0`. After PR #65, GitHub Raw served the refreshed 205 KB Composite trace while Vercel external rewrite still returned the previous 7.9 KB JSON. This disables caching of those proxied daily files, not the static site.
- **Validation:** added a Node regression assertion to `tests/trend-birth-composite-history.test.cjs`; verify production `/statistics` renders 20 actual EOD records and 466 ETF OOS points after deployment.

## 2026-10-25 — Composite Score history and transparent point-in-time breakdown (topic branch)

- **Requested feature:** Statistika will show switchable chronological Composite lines: real StockScout daily EOD scores from the immutable market-internals history (initially 20 observed sessions), and 466 ETF-proxy out-of-sample observations across 2008–2026. Chart date selection and slider drive a six-factor score table including raw value, prior-only percentile, reversed direction, frozen weight and exact contribution to 0–100.
- **Method safeguard:** the real series replays today's frozen ETF-derived profile against archived past EOD inputs. It is **not** proof of historical stock-level predictive power or a backtest of actual stock entries. The ETF series uses yearwise profiles selected strictly from earlier fully completed labeled years. Delayed SPY H20 labels appear only in research inspection, never as score features. All market dates are from source archives, no interpolation. A per-factor warm-up marker discloses neutral 50-percentile substitutions when fewer than 12 previous valid observations exist (or a raw feature is unavailable). No changes to the formula, selected profile, ticker ranking, source scanners, Telegram or scheduled cadence.
- **Files:** `scripts/backtest_market_internals.py`, `lab/statistics.html`, `lab/trend-birth-stats.js`, `lab/trend-birth-stats.css`, unit tests and a branch-only sparse-checkout one-shot historical JSON regeneration workflow. The compact data file will be re-generated from the original pinned 14-ETF source; original 466 OOS n, +0.883 pp result, source digest, recovery weights and latest real EOD score are immutable regression checks.
- **Baseline verified:** production `feature/unified-review-grid-lab` Vercel READY for evidence-preservation commit `9f27be3`; subsequent EOD publisher job `40150448631` main build SUCCESS, data commit `6dbaf61d`; separate historical_calibration still queued. PR #63 main validation `40149864007` SUCCESS. The historical chart feature is a **new topic branch pending CI/merge/deployment**, and must not be called live yet.
- **Next:** run one-shot pinned-data rebuild with sparse checkout, Python/Node regressions; compare unchanged historical aggregate and last actual score; review Vercel branch preview; merge after green checks and verify production. Maintain future V3 stock-level replay as independent task #62 and storage safety #64.

---

## 2026-10-25 — Verified preserved source EOD evidence; migration still not applied

- **Two authoritative original Unified Pages ZIPs are now durably saved:** Trend Birth **draft release ID 423075292** holds Oct15 (162,020,086 B; SHA256 `b8595b0e05da8d41cf8523b94b5d799a7e911efa697206cf84c97ed4e4f25e7a`) and Oct19 (159,822,532 B; SHA256 `5e7041b976d902d12f6f5e84d84591d230ed9ee9e10df805e198cca41c9cf103`), plus provenance JSON. An independent draft backup exists at source Unified release ID 423075968 with the same sizes and ZIP digests. GitHub Release API verification confirmed all assets present; the first job verified CRC and four internal run/date manifests but failed only on the drafts-by-tag API lookup (since corrected). The one-shot re-verification workflows are queued as of this entry; do not confuse that CI state with already verified stored bytes.
- **Live lab status:** `feature/unified-review-grid-lab`, Vercel production READY; 2026-10-25 GH Actions `40147700778` main build success, actual V2 report has 20/22 archived sessions, missing Oct15/19, and 52,951/52,951 quotes for available dates. Missing 5D outcomes dominated by absent sessions; no Composite recalibration. Source recovery issue #62 remains open solely for versioned historical replay/migration, not preservation.
- **Real storage diagnosis:** current active branch tree `ed9588cc...` = 1,332 blobs, **9,452.5 MiB / ~9.23 GiB** checkout; dominant `lab/data/snapshots` 4,964 MiB and `lab/data/history` 1,937 MiB. Static Vercel output already excludes `lab/data`; main cost is cloning/worktree and history maintenance, not the deployed static output. P2 storage plan #64 requires data integrity and side-by-side backtest before removals. Preservation job is being changed to sparse checkout only two files; no scheduled extra scanner.
- **Next:** confirm final verification workflow green and merge PR #63; preserve original stage/outcome archives and construct isolated V3 replay using exact original source plus historical tracked-watchlist identity, then compare before/after 5/20/60D event count with rollback. No alert/ranking changes.

---

## 2026-10-25 — Source evidence rescue (P1; one-shot archival PR in progress)

- **Production verified:** PR #60 merged into active `feature/unified-review-grid-lab` as `d842be64`; Vercel production deployment `dpl_FEuP4b7hyKvRYrV7PgpsEv1R2Swz` READY; 2026-10-25 GitHub Actions run `40147700778` main `build` job SUCCESS and compact V2 data-quality JSON published. Chart page's missing-cause column was confirmed in the live UI. Its `dataQuality` confirms 20/22 available exchange sessions, dates 2026-10-15/19 missing, and 52,951/52,951 extracted source quotes for existing EOD dates. Auxiliary historical_calibration may finish later.
- **Urgent preservation:** original Unified Pages artifact ZIPs for 2026-10-15 (`12016667723`, 162,020,086 B, expires Oct 30 UTC) and 2026-10-19 (`12235521722`, 159,822,532 B, expires Nov 3 UTC) were found and directly retrieved. Topic branch `feature/tb-eod-artifact-preservation-20261025` adds pinned artifact SHA256, metadata, complete source/session/manifests verification, and a **one-shot GitHub Actions workflow** to retain both exact ZIPs in a **draft GitHub Release**, not in the expensive Git/Vercel code tree. CI/run and durable release upload must be verified before marking evidence saved; no EOD backfill is undertaken in this rescue phase.
- **Immutable history safeguard:** Do not inject missing 15/19 date rows directly into published stage or outcome archives: intermediate dates alter stage transitions and already recorded entries. Next deliverable after source preservation is a versioned side-by-side reconciliation of historical membership, stage transitions and 5/20/60D returns, with an explicit migration plan and rollback.
- **No ranking/scoring modification:** Composite ETF-proxy weights, current ticker ranking and Telegram alerts remain unchanged. No extra scheduled scan/API/provider introduced.

---

## 2026-10-25 — Outcome coverage audit (topic branch, awaiting CI)

- **Source verified:** GitHub Actions #403 on active `feature/unified-review-grid-lab` completed successfully, and the published V2 report is dated 2026-10-23. All **20 archived EOD sessions** have **100% prices** for evaluated tickers; consensus exchange calendar has **22 sessions** since 2026-09-24, with entire EOD gaps **2026-10-15 and 2026-10-19**. This is a major reason the matured 5D outcomes only cover ~71.55–78.38%; the observed 5D means must not recalibrate Composite.
- **Development:** `feature/tb-forward-coverage-audit-20261025` partitions missing matured outcomes into **missing whole market session**, **ticker price absent in an archived session**, and **unclassified**; all buckets reconcile to `missingMatured`. The report exposes archived/expected market sessions, missing dates, and source-quote coverage. The Statistika tab shows the cause breakdown instead of silently collapsing all missingness.
- **Integrity:** forward calculations now reject any EOD-price shard whose `runId` or evaluated universe count differs from immutable stage history. A full-market-session gap disables calibration eligibility even if an individual stage/horizon has 99% coverage. No scores, rankings, alerts, scanners, or existing stored outcomes are changed.
- **Tests / deployment:** Python and Node regression tests added; **topic branch awaiting PR CI**. Do not call this production READY before merge, successful EOD publication, and live UI check. Old V2 reports remain UI-compatible until the next refresh.
- **Next:** merge only after passing CI; inspect 5D missing-cause counts and ensure 20/60D samples mature. Recover missing entire market sessions only from authentic point-in-time EOD sources, without manufacturing quotes; later test split/delisting quality and independent chronological holdout before altering Composite.

---

## 2026-10-25 — Stage forward V2: actual full-universe EOD close archive

- **Why:** production run #402 completed and published stage-forward V1, but **5D outcome coverage was only 43 / 4,368 matured stage entries (about 0.98%)**. The historical prices inside today's rolling Unified chart bars failed to align for most tickers; those averages are not representative and must not calibrate Composite.
- **V2:** use immutable EOD Review snapshots to extract exactly one `metrics.price` per *evaluated ticker per actual day*, preserving `runId` and session-date identity. New script `scripts/archive_trend_birth_closes.py` backfills only missing historical sessions once from existing `lab/data/history`, then processes the new EOD daily. Compact monthly `lab/data/trend-birth-price-history/YYYY-MM.json` keeps every date permanently, without new APIs/services/scans.
- Compute next-EOD-close entry +5/20/60 fully elapsed **exchange-session** closes from the price archives, not from the rolling charts (those now supply **dates only**). New immutable `lab/data/trend-birth-forward-eod-history/YYYY-MM.json` uses schema V2, so 43 prior V1 chart-only results remain available for audit in legacy `trend-birth-forward-history` but cannot contaminate V2 samples. Report `lab/data/trend-birth-stage-forward.json` now schema V2, UI validator updated.
- New snapshot price-contract unit tests; existing stage-entry, chart calendar, pending/missing, immutable archive tests updated. Workflow: price extraction and stage forward after existing stage archive, both monthly archives and compact report included in existing atomic publication. App stays static on GitHub/Vercel.
- **Guardrails:** `metrics.price` is the recorded EOD source quote, not necessarily dividend/split-adjusted; percentages remain descriptive only. Incomplete source-session snapshots are not filled, and missing EOD dates do not become artificial trading sessions. When stock splits/delistings occur, later add corporate-action checks and delisted-outcome review before statistical weight calibration.
- **Next:** inspect real 5D n/coverage from new GH Actions publication. Hold Composite ETF proxy weights unchanged; after 20D/60D maturity and robust sample, use chronological holdout with controls before recalibration.

---

## 2026-10-25 — EOD chart input format hardening

- Source inspection after run #400 established that Unified charts frequently use `[timestamp,open,high,low,close,volume]` arrays and Unix-second/millisecond timestamps, not only `{time,close}` objects. Original new function handled only dicts, yielding false “no reference chart” in CI. Hotfix `_bars()` now normalizes all original source shapes; consensus calendar fix remains as protection for rotating universe. Added regression test for array, seconds, milliseconds, ISO and future-date rejection.
- Need fresh EOD publication workflow to verify both changes and report.

---

## 2026-10-25 — Ispravak nakon realnog GitHub Actions runa #400

- Prvi produkcijski workflow proveo je sve Python i Node testove, potom je novi stage-forward korak javio da AAPL ne postoji u rotirajućem današnjem kandidatskom skupu. Namjenski ispravak: burzovni kalendar se utvrđuje kvorumom >50% svih dostupnih ažurnih Unified grafova s >=10 EOD podataka. Nema dodatnog izvora, nema ovisnosti o stalnom članstvu jednog tickera. Dodan regresijski test bez AAPL-a.
- Objava podataka u workflowu #400 **nije** uspjela, jer se fail-closed pipeline prekinuo prije publication. Nakon hotfix mergea potrebno provjeriti sljedeći run i prve stvarne 5D ishode.

---

## 2026-10-25 — Stvarni ishodi ulaska u Trend Birth faze (5/20/60 EOD)

- Implementacija: `scripts/trend_birth_stage_forward.py`, `tests/test_trend_birth_stage_forward.py`, kompaktne mjesečne arhive `lab/data/trend-birth-forward-history/YYYY-MM.json` te sažetak `lab/data/trend-birth-stage-forward.json`. Jedini ulaz su **već arhivirane** point-in-time ticker faze i `trendBirthCandidateIndex.chartBars` iz postojećeg `latest.json`, bez novih skenova, servisa ili rasporeda.
- Event definicija: isti ticker mora biti valjano evaluiran u dvije uzastopne zabilježene EOD sesije te promijeniti fazu 0–4. Prvi zapis tickera nikad nije automatski ulazak. Jedan event po tickeru/prijelazu; isti ticker može imati više vremenski razdvojenih događaja, koji nisu statistički neovisni.
- Cijene: signal poznat na EOD zatvaranju; **ulaz na idućem sljedećem zabilježenom burzovnom zatvaranju (kalendar iz većine aktualnih Unified grafova)**, potom izlaz za 5, 20 ili 60 cijelih burzovnih sesija. Koristi close-to-close promjenu bez dividendi, slippagea i troškova; rezultat je promatranje, ne izvršen nalog. Nedospjeli eventi ostaju pending; dospjeli bez oba closea broje se u missing, nisu nule. Kalendar je konsenzus datuma preko većine svježih Unified grafova, nema fiksnog tickera koji može nestati iz skupa. Calendar/price freshness fail-closed.
- Svaki dovršen outcome ostaje u malom mjesečnom shardu i kad 260D chart prozor kasnije istekne. Ranije arhivirane faze se ne prepisuju; konflikt događaja/runId za isti dan izaziva fail. Sažetak: za svaku fazu × horizont broj, prosjek, medijan, win-rate, P10/P90, očekivana/dobivena pokrivenost, pending i missing. Prikaz u `lab/statistics.html` zasebno od **ETF proxy Composite**.
- CI workflow: postojeći dnevni job izvršava skriptu nakon arhiviranja faza, čuva i objavljuje mjesečne sharde + sićušan JSON; bez nove Action minute iz zasebnog joba i bez novih Vercel funkcija. Testovi: čista Python sintaksa+core, Node sintaksa, CI unittests.
- **Važna ograničenja:** nedostupne/delistane dionice mogu imati missing outcome (coverage guard); cijene su iz Unified charts i mogu imati split-ali nisu nužno dividend-adjusted; višestruki prijelazi istog tickera i preklapanje 5/20/60 ishoda → nisu nezavisne oklade. `eligibleForCalibration` tek ako pojedina kombinacija faza/horizont ima >=250 dospjelih opažanja, >=20 različitih signalnih dana i >=99% pokrivenosti, ali **ni tada nije automatska promjena Composite težina** bez neovisnog holdouta.
- **Dalje:** provjeriti da CI/GitHub publication i Vercel `statistics.html` u produkciji daju report nakon sljedećeg EOD; dodati benchmark-relative SPY (ako stabilan izvor), survivorship/delisting review, klasterirane intervale pouzdanosti i odvojeni kalibracijski vs budući holdout na većem uzorku.

---

## 2026-10-24 — Walk-forward Composite Score / 14 ETF proxy (eksperimentalno)

- Novi `scripts/backtest_market_internals.py`, `tests/test_trend_birth_composite.py`, te `lab/data/trend-birth-composite-backtest.json`. Pinani izvor je `manisahni/marketdata` commit `65a079329e379e104495f459e12e76a8f995585a` (dividend-adjusted closes od 2004., 14 equity ETF-ova, 9 sektorskih + QQQ/IWM/EFA/EEM/VNQ); bez pohrane velike CSV kopije. Iz izvora se uklanjaju iskljucivo redci bez svih equity cijena (primjer 2026-05-25 i prazni kraj 2026-08-11), a broj takvih redaka cuva se u JSON-u.
- Backtest: walk-forward godisnji, H20 SPY total-return proxy, sljedeci adjusted CLOSE kao ulaz, 10-session stride, 11 predeklariranih modelskih profila, 2008–2026 OOS, obavezni kriza/rast/režim VIX izvjestaji; **nije replay stvarnih povijesnih StockScout setupa**.
- Sest komponenti s historijskim percentilima na vlastitom izvoru; aktualni Composite iz stvarne EOD arhive 2026-09-24 nadalje. Profil ETF proxy prenesen je indikativno, bez dokazane stock-level prediktivnosti.
- Tab `lab/statistics.html` prikazuje score 0–100, sve periode pozitivne/negativne validacije i metodoloske napomene. GitHub workflow lokalno osvjezava aktualni score bez dodatnog network backtesta ili crona.
- Inkrementalni EOD graf `lab/data/trend-birth-market-internals.json` ostaje samo stvarni feed (D/W/M, 1M/3M/1Y/5Y/All), nikakve sinteticke sesije.
- **Sljedece:** kvaliteta cijena/OHLC i dinamicni universe/delistings, neovisni kalibracijski i finalni holdout, provjera metodoloskog rizika te nakon 120+ stvarnih EOD sesija validirati score na punom StockScout univerzumu. Negativni rezimi ukljuceni su u izvjestaj.

---

# HANDOFF — StockScout Trend Birth Review Lab

> **Ažurirano / provjereno:** 24. 10. 2026. (Europe/Zagreb). Ovo je **trenutačni operativni status**, a `docs/PROJECT_LOG.md` je kronološka evidencija promjena. Statuse u nastavku ponovno provjeriti pri idućem radu.

## PRODUKCIJA VERIFIED — Market Internals / Statistika (24. 10. 2026., Europe/Zagreb)

- **PR #53:** https://github.com/Garrincha077/StockScout-Trend-Birth/pull/53 — uspješno spojen squash commmit `1eb8ebe55435d33241cee5914968a73e07bc7905` u aktivnu granu `feature/unified-review-grid-lab`.
- **GitHub CI:** https://github.com/Garrincha077/StockScout-Trend-Birth/actions/runs/40127378812 — **success** (Node i Python testovi uključuju novo računanje, stvarnu arhivu i validaciju cijele publikacije).
- **Vercel production:** deployment `dpl_YYrCvvQChjC8DkENgRGbNsngGo9m` — **READY**; browser uživo učitao https://stockscout-trend-birth-review-lab.vercel.app/statistics i uspješno prikazao graf te 5×5 matricu. Testirani D→M i Acceleration u previewu, browser pristup produkcijskoj strani i podaci provjereni.
- **Source-of-truth podaci:** 20 stvarnih EOD točaka 24.9.–23.10.2026., nema budućeg truncation; posljednje očitanje 23.10. s 163/2614 3+/4 = 6,2357%; pressure 8,3206, vel 5 EOD ~+0,0507 pp/EOD, acceleration ~+0,3426 pp/EOD; flow +61/−38, net +23; matched 2602; percentil 36,84% od 19 prethodnih dana. Kompaktni JSON ~11 KB.
- **Noćni pipeline:** ažurira isti sažetak kroz postojeći EOD workflow i trajne mjesečne arhive; idući **novi EOD refresh nije još viđen uživo**. Prvi sljedeći EOD provjeriti: sessionDate/runId `trend-birth-market-internals.json` = `trend-birth-intelligence.json` = `latest.json`, povijest raste na 21+ (ne resetira se), Telegram nema regresiju.
- **Izvor metodologije / roadmape:** `docs/MARKET_INTERNALS_ROADMAP.md`. Faza 2: preživljavanje kohorti (stvarna ispadanja vs cenzurirani). Faza 3: forward returns i placebo/kontrolni testovi; nema novih trading signala bez tih provjera.

## NOVO: Market Internals — zaseban tab Statistika (rad 24. 10. 2026.)

**Status u ovom prijedlogu:** implementacija i testovi pripremljeni na topic grani `feature/tb-market-internals-20261024`; **produkciju ne proglašavati READY dok PR CI i stvarni Vercel deploy ne prođu**. Polazni commit aktivne grane nakon EOD autopublikacije bio je `3db166a1301d7ba6186f71874cc54769bfe2d825` (GitHub provjeren 24. 10. 2026.).

- Odvojeni `lab/statistics.html`, `lab/trend-birth-stats.js`, `lab/trend-birth-stats.css` i vidljivi tab na postojećem `lab/index.html`. Postojeće kartice kandidata, graf 0/4–4/4 i Telegram format nisu dirani.
- Mali `lab/data/trend-birth-market-internals.json` inicijalno iz **20 stvarnih EOD** točaka 24.9.–23.10.2026., veličine približno **11 KB**. Zadnja sjednica **23.10.2026.**: 2.614 evaluiranih, 3+/4=163 (6,2357%), setup pressure=8,3206/100; zadnji EOD 61 ulaz u 3+/4, 38 izlaza, neto +23 na 2.602 zajednička evaluirana tickera; pokrivenost 99,0861%. Sve vrijednosti dobivene iz kumulativnih mjesečnih arhiva, ne iz procjena.
- `scripts/trend_birth_intelligence.py` sada generira market internals u istom postojećem nightly EOD procesu; dodatni CLI arg `--internals` (opcionalan radi kompatibilnosti), workflow sprema/publikira novi mali JSON istom atomskom logikom.
- D/W/M i rasponi 1M/3M/1Y/5Y/All, zoom 25/50/75/100; povijesni percentil *samo naspram ranijih istovrsnih dnevnih očitanja*, velocity i acceleration odabrani prozor 3/5/10/20 EOD; 5×5 parna matrica prijelaza, net flow i zaštita pokrivenosti.
- **Metodologija / faze 2 i 3:** `docs/MARKET_INTERNALS_ROADMAP.md`. Povijest mora ostati trajna, append-only, nikada samo zadnjih 20. Jedinice, točne definicije, ograničenja kratke povijesti i budući cohort survival te forward testovi su ondje.
- **Testovi:** `tests/test_trend_birth_market_internals.py` i `tests/trend-birth-market-internals.test.cjs`; CI puni unittest discover i node --test. Prije remote commita odrađena Python sintaksa/sintetički test i JS provjera izvornog stvarnog 20-EOD sažetka; GitHub CI i produkcijski UI trebaju zasebnu provjeru.
- **Sljedeće:** dovršiti topic PR, pratiti puni CI, spojiti u `feature/unified-review-grid-lab` samo ako je zelen, provjeriti Vercel stranicu `/statistics.html` i sljedeći EOD refresh bez novih jobova; zatim faza 2 cohort survival i provjera prediktivnosti tek nakon više povijesti.

---

## Trenutačni dodatak — EOD Telegram grupiranje i trajnost setupa (24. 10. 2026.)

**Produkcijski verificirano 24. 10. 2026. (Europe/Zagreb):** PR [#52](https://github.com/Garrincha077/StockScout-Trend-Birth/pull/52) merged u aktivnu granu kao `e1c83658d62a0bc78b7c71f3fe65ff2c3bd29d8f`. GitHub CI run `40123181558` prošao je svih 8 JS i Python provjera te puni read-only snapshot/build/objavu (**success**). Vercel produkcija `dpl_3pgnTFURvWN29TVpiSyVwA9hoHSo` je **READY**. Stvarna stranica prikazuje stabilnost 69/21, ispadanja 38/39, nazivnike 2494/3576 i 1177/2069 te osobne nizove (npr. TRGP 3+/4=12 EOD, 4/4=1 EOD). Telegram format vrijedi **za idući novi EOD generirani payload**, dok arhivirani 23.10. JSON još ima 65 starih poruka; zakazana dostava novog formata u Telegram još nije potvrđena.

- `scripts/trend_birth_intelligence.py`: iz postojećih kumulativnih mjeseci računa `stability` za 3+/4 i 4/4: sadašnji broj; niz najmanje 3 i 5 uzastopnih *zabilježenih EOD* sesija; jednodnevni niz; ispadanja na zadnjem paru; povijesna stopa ostanka sljedećeg EOD-a uz nazivnik samo kada je ticker evaluiran oba dana. Izostanak/nedostupnost prekida niz. Osobni `qualityStreak` i `fourStreak` dodani su samo u deset `topOpportunities` zapisa, ne za svih 2.614 u malom sažetku.
- `scripts/build_trend_birth_alerts.py`: ako postoji važeći EOD intelligence i prethodni radar, svi dotadašnji pojedinačni `trigger` i grupirani `ready`/`invalidated` za istu sesiju postaju **jedna `intelligence-eod` poruka** s imenima i ukupnim brojevima, konzervativno skraćenim popisima i istim dashboard linkom. Stare vrste poruka ostaju kao kompatibilan fallback samo bez intelligence podataka; zasebni hitni/hourly kanali, `v2.weekly` i `v2.kell-daily` nisu izmijenjeni. Ne treba novi Telegram bot ni Unified receiver izmjena jer #112 već prihvaća `intelligence-eod`.
- `lab`: odvojeni blok trajnosti pod Today (3+/4 i 4/4 ≥3 EOD, zadnji padovi, uvjetne stope ostanka) i točan trenutačni niz za top tickere/otvorenu putanju. Ažuriran je samo mali `lab/data/trend-birth-intelligence.json` prema stvarnih 20 mjesečnih točaka kako bi prikaz radio odmah. D/W/M, 1M/3M/1Y/5Y/All, 25/50/75/100 zoom, arhive i stage 0–4 ostaju netaknuti.
- **Izvorni broj 23. 10. na 20 EOD sesija:** 3+/4 =163 ukupno, ≥3 EOD=69, ≥5 EOD=28, ostanak=2.494/3.576=69,7%; 4/4=105 ukupno, ≥3 EOD=21, ≥5 EOD=3, ostanak=1.177/2.069=56,9%. Povijesni postotak nije probabilistička prognoza prinosa. Konačnu verziju i testove provjeriti u PR-u.

## 0. StockScout Intelligence v1 — najnoviji razvoj (24. 10. 2026.)

Implementacija u ovoj radnoj promjeni cilja sljedeće, nadogradnjom postojećeg skenera bez promjene njegovih pravila:

1. **Puna povijest po tickeru i razini 0/4–4/4**: `scripts/trend_birth_intelligence.py` izvlači točne stupnjeve iz `trendBirthCandidateIndex` za sav `unified-plus-tracked-watchlist` univerzum. Sprema dnevne zapise u kumulativne, kalendarski mjesečne `lab/data/trend-birth-ticker-history/YYYY-MM.json` datoteke. Svaki zapis nosi `sessionDate`, `runId`, `stages`, `unavailable`, potpune brojeve i bitmasku deset provjerenih checklist kriterija. Novi datum se pridodaje, stariji mjesečni zapisi se **ne režu prema 20 sesija**. Stariji datumi mogu se učitati samo ako stvarni arhiv sadrži potpun indeks i validan radar; nema interpolacije.
2. **Dnevne prilike**: kompaktni `lab/data/trend-birth-intelligence.json` s brojevima novih 4/4, prelazaka u 3/4, poboljšanja, nazadovanja i najviše deset transparentno prikazanih kandidata. Prijelazi koriste **presjek dvaju evaluiranih univerzuma**, bez lažnih promocija novoobuhvaćenih ili ranije nedostupnih tickera. Nema novog skenera ni neprozirne dodatne ocjene.
3. **UI**: Today's Opportunities se učitava prije višemegabajtnog Review/Kell snimka i naknadno validira prema izvornom datumu, `runId` i stage brojevima. Klik na dnevni/tjedni/mjesečni složeni stupac otvara **točan popis tickera** za odabranu razinu, uz provjeru da zbroj ticker-dana odgovara stupcu. Iz popisa i Today kartica može se otvoriti povijesna putanja tickera; mjesečne datoteke se učitavaju na zahtjev. W/M ostaju ponderirani dnevnim očitanjima, ne broj jedinstvenih dionica.
4. **Automatika i troškovi**: nadograđuje se *postojeći* `.github/workflows/unified-review-grid-lab.yml` bez nove Actions satnice, dodatnog servera ili baze. Mjesečne arhive i sažetak kopiraju se kroz postojeći reset/push blok, čuvaju u GitHubu i serviraju postojećim Vercel Raw rewriteom. U privremeni Actions artefakt ne ulazi arhiva tickera. `build_trend_birth_alerts.py` može dodati jednu dnevnu `intelligence-eod` poruku postojećem **no-send payloadu**; vanjski sender je zaseban repozitorij `StockScout-Unified`; njegov kompatibilni PR **#112** dodaje `intelligence-eod` u strogo odobrene vrste za oba načina slanja (`legacy` i `weekly-v2`). Merge **PR #112 prije ovog PR #51** kako objavljeni JSON ne bi bio odbačen. Ovaj repozitorij **ne šalje** Telegram poruke izravno; početni dan bez valjanog prethodnog Kell podskupa ostaje bez stage-change poruke.
5. **Konzistentnost**: Python provjerava svaki datum, točan nazivnik, 0–4 stage, nedostupne tickere i sukob postojećih sesija; JS zatvara historical drill ako popis nije potpun. Testovi u `tests/test_trend_birth_intelligence.py`, `tests/test_intelligence_telegram.py`, `tests/trend-birth-intelligence.test.cjs`.

**Pri sljedećem chatu:** PR #52 i Unified sender #112 jesu merged; provjeriti prvi sljedeći **novi** EOD s trajno pridodanim ticker sessionom, jednim `intelligence-eod` payloadom i stvarnom Telegram dostavom/ledgerom. Potvrditi ponovljivost postojećih D/W/M zbrojeva, svježinu Vercel Raw rewritea i korisnički prikaz na mobitelu. Ne poistovjećivati programsku kompatibilnost s provjerenom dostavom; ne slati ručno bez potrebe. Raniji status PR #48/#50 niže je povijesni kontekst.

### Produkcijska provjera nakon implementacije (24. 10. 2026., Europe/Zagreb)

- **Merged:** Review Lab PR #51 → `3bcfc2bb7822009b2f238ed8d445d5095bbbc3f5`; Unified Telegram PR #112 → `c3bfbe93810cb5295c56b462d7b0a0350dce3b70`. Nijedan zamrznuti LEGACY skener, ranking niti provider prag nisu mijenjani.
- **Produkcijska objava:** Vercel deployment `dpl_5cv2GGU3faH2s2i5MmtiGae5PRkn` status **READY** i `https://stockscout-trend-birth-review-lab.vercel.app/` HTML status HTTP 200, s novim Today panelom. GitHub EOD run `40119600553` završio je obvezni `build` job **success** i atomskom objavom proizveo commit `2261cdf6885a958e129ffef782e25bff3c579f5f`; pomoćni `historical_calibration` job provjeriti posebno ako je još u tijeku.
- **Povijest stvarno objavljena:** 20 sesija 24. 9. – 23. 10. 2026. u `lab/data/trend-birth-ticker-history/2026-09.json` (5 sesija) i `2026-10.json` (15 sesija). Za svaki dan svih 5 stage brojeva **točno je usklađeno** s `lab/data/trend-birth-quality-history.json`; testiranim D/W/M segmentima to znači **135 uspješnih provjera** (D=100, W=25, M=10).
- **Posljednji EOD 23.10.:** 2.614 evaluiranih, 1 nedostupan; 0/4=2.222, 1/4=182, 2/4=47, 3/4=58, 4/4=105; 3/4+4/4=6,24% / približno P37 na samo 20 sesija. Među 2.602 usporediva tickera: 144 napredovala, 93 nazadovala; 60 novih 4/4 i 16 prelazaka u 3/4. To je **promjena klasifikacije**, ne signal da treba odmah trgovati.
- **Browser proof:** produkcijska stranica prikazuje Today sa stvarnim brojevima, povijesni D i W složeni graf, klik na 23.10. prikazuje točno **105** tickera za 4/4, klik na tjedan 19.–25.10. prikazuje **218 jedinstvenih tickera = 417 ticker-dana** u 4/4. AZTA putanja pokazala je 20 zabilježenih stupnjeva; produkcijski `/data/trend-birth-intelligence.json` vraća HTTP 200.
- **Telegram:** `lab/data/trend-birth-alerts.json` sada sadržava `intelligence-eod` s validiranim podacima i linkom; Unified sender podržava novi tip. **Stvarna isporuka u Telegram nije još potvrđena**; prvi sljedeći zakazani prolaz treba provjeriti u sender ledgers/logovima. Ne pokretati ručno `--send` bez potrebe.
- **Rizik izbjegnut nakon PR #52:** izvještaj 23.10. ostaje nepovratno izvoran sa 65 poruka (62 individualna `trigger` zapisa), ali novi EOD generator uz važeći intelligence automatski spaja te vrste u jedan `intelligence-eod`. Prva stvarna Telegram dostava novog formata i idempotentni sender ledger još nisu potvrđeni; proveriti nakon idućeg EOD-a. Hourly hitne i v2 weekly/kell poruke ostaju odvojene.
- **Idući koraci:** provjeriti prvi novi EOD dan (bez prepisivanja starih mjeseci), stvarnu Telegram dostavu, mobilni UI s arhivom kroz godinu i vremensku/cjenovnu cijenu Vercel/GitHub clone; tek nakon mjerenja odlučivati o daljnjoj optimizaciji velikih raw arhiva.

## 1. Što pročitati prije nastavka

1. `AGENTS.md` — obvezna pravila i ograničenja projekta.
2. Ovaj `HANDOFF.md` — trenutačno stanje, prioriteti i otvorena pitanja.
3. `docs/PROJECT_LOG.md` — povijest izmjena, testova i metodologije.
4. Relevantan izvorni kod i `README.md`, `docs/ROADMAP.md`, `docs/STAGE1_ACCUMULATION_MODEL.md`, `docs/ARCHITECTURE.md` kada započinje veći rad.

**Pravilo za svaki sljedeći AI chat / Codex agent:** najprije pročitati navedene datoteke, potvrditi aktualni GitHub/Vercel status i posljednji EOD datum. Ne pretpostavljati da je zadnji zapisani status još aktualan.

## 2. Repozitorij, objava i integracije

- Repozitorij: https://github.com/Garrincha077/StockScout-Trend-Birth
- **Aktivna produkcijska grana:** `feature/unified-review-grid-lab` (ne `main`).
- Dashboard: https://stockscout-trend-birth-review-lab.vercel.app/
- Vercel projekt: `stockscout-trend-birth-review-lab`, Root Directory `lab`, Git produkcijska grana kao gore.
- Radarski izvor: potvrđeni `trendBirthRadar` iz dnevnog Unified + praćena watchlista pregleda; nije tržišni indeks svih listanih dionica.
- Telegram: postojeća EOD poruka s brojevima 0/4–4/4 i linkom; uže hourly Kell/watchlist poruke ne treba pogrešno predstavljati kao puni dnevni univerzum. Ne uvoditi drugog Telegram pošiljatelja.
- Broker/IBKR i skenerski pragovi nisu izmijenjeni ovim radom.

**Potvrđeno 24. 10. 2026.:**
- PR #48 `https://github.com/Garrincha077/StockScout-Trend-Birth/pull/48` — merged, implementacijski produkcijski commit `777c5a2f503105efce527a1260cfe58ea3d92277`.
- GitHub workflow `40106259332`: `build` i `historical_calibration` = **success**.
- Vercel deployment prethodnog koda `777c5a2` = **READY**. Noviji EOD/data commit `853c193346f7c51bfd99d8fcdedc56a6cf8d7ceb` također je bio **READY** i aktivan na produkcijskoj grani. Pri idućem radu provjeriti stvarnu trenutačnu objavu.
- Potvrđeni kompaktni skup `lab/data/trend-birth-quality-history.json`: **20 stvarnih dnevnih sesija, 24. 9. – 23. 10. 2026.**, ukupno 4.572 bajta. Ne interpolirati datume prije prvog radarskog podatka.
- Zadnje potvrđeno dnevno očitanje 23. 10.: 2.614 ocijenjenih dionica; 3/4 = 58, 4/4 = 105, kombinirano **163 / 2.614 = 6,24 %**, približno **P37** prema 19 prethodnih dnevnih sesija. P je opisni rang uz vrlo mali uzorak.

## 3. Trenutačni povijesni graf: kako mora raditi

- Jedan **100%-složeni stupac** za svako vidljivo razdoblje: 4/4 zeleno dolje, zatim 3/4, 2/4, 1/4, 0/4 crveno gore.
- Odabrane razine ostaju u boji; neodabrane sive, **bez promjene nazivnika**.
- Vertikalni zoom: 0–25%, 0–50%, 0–75%, 0–100%.
- Agregacija: **D / W / M** (dnevno, ISO ponedjeljak–nedjelja, kalendarski mjesec).
- Horizontalni povijesni raspon: **1M / 3M / 1Y / 5Y / All**; `All` doista znači sva arhivirana očitanja, **nema starog ograničenja na 45 stupaca**.
- W/M se računaju **u pregledniku iz svih dnevnih sažetaka**, ponderirano `sum(stageCount) / sum(evaluatedCount)`. W/M brojevi predstavljaju *dionica-dane*, a ne jedinstvene dionice. Pokazati broj pokrivenih sesija i upozorenje za djelomično razdoblje.
- Povijesni percentil koristi ranije usporedive **D s D, W s W, M s M**, svih arhiviranih razdoblja, ne samo trenutačno vidljivih. M percentil zasad nije smislen zbog kratke povijesti.
- Ključni izvori: `lab/app.js`, `lab/index.html`, `lab/styles.css`, `lab/trend-birth-quality.js`. Testovi: `tests/trend-birth-quality.test.cjs`.
- PR #47 uveo je složene stupce/boje/zoom; PR #48 D/W/M i trajni sažetak. Ne vraćati linijski graf.

## 4. Politika trajne povijesti i besplatnih planova

- **Izvor istine za graf:** `lab/data/trend-birth-quality-history.json`. **Čuvati sve stvarne dnevne sažetke trajno**, ne brisati starije od N dana.
- `scripts/trend_birth_quality_history.py` sad spaja novi EOD arhiv s prethodnim provjerenim JSON-om: stariji sažeci ostaju i ako se velike sirove datoteke jednog dana sigurno arhiviraju drugdje. Sukobljen zapis istog dana ili različit univerzum izaziva grešku radi zaštite točnosti.
- Nema dodatnog W/M JSON-a, baze, cron posla ni nove Telegram poruke zbog grafova.
- **Odvojeni problem skladištenja:** pri inventuri 24. 10. `lab/data/history/` imao je 25 velikih JSON-a (~1,89 GiB), a `lab/data/snapshots/` 61 (~4,85 GiB); približno **6,7 GiB nominalne nekomprimirane veličine**, ne isto što i stvarna Git pack veličina. Pojedine datoteke blizu su GitHubova limita od 100 MB.
- **Audit 24. 10.:** `history/` 25 datoteka (~1,89 GiB), `snapshots/` 61 (~4,85 GiB), `kell-history/` 21 (~0,38 GiB), `kell-snapshots/` 53 (~0,82 GiB). Među njima 23/25 Review `history` blobova točno su duplicirani u `snapshots`, a svih 21 Kell `kell-history` blobova u `kell-snapshots`. Git već deduplicira iste SHA blobove; zbroj veličina putanja **nije** stvarna veličina packa.
- **Vercel je već lagan:** `lab/build-vercel.mjs` gradi `dist` bez velikih `lab/data` datoteka; `vercel.json` ih čita putem GitHub Raw rewrites. Nema potrebe za novim Vercel skladištem ni dodatnim buildom.
- **Actions artefakt je bio usko grlo:** uspješni run `40106259332` učitao je `trend-birth-review-grid-lab` artefakt od **2.919.486.005 B** (~2,72 GiB, sa zadanih 7 dana čuvanja). Workflow sada iz tog *privremenog dijagnostičkog artefakta* izuzima stare `history/`, `snapshots/`, `kell-history/`, `kell-snapshots/`, `kell-chart-runs/` i `kell-chart-snapshots/`; **svi izvori ostaju u Git repozitoriju**. Artefakt zadržava isti naziv, trenutačni `latest.json`, `kell-latest.json`, aktualne chart sharde i skripte. Izmjeriti stvarnu manju veličinu nakon sljedećeg uspješnog EOD runa; stari artefakt ne nestaje retroaktivno.
- **Integrity guard:** oba postojeća poziva `trend_birth_quality_history.py` koriste `--latest lab/data/latest.json`. Provjera odbija nedostajući radar, nevaljan zadnji session i nesklad s najnovijim trajno spremljenim očitanjem. Ne dodaje novu akciju, workflow, bazu ni trošak.
- Neki sirovi snapshoti služe point-in-time backtestu/Gold Set istraživanju i nepromjenjivim permalinkovima (`snapshot-loader.js`, `kell_gold_set.py`). **Ništa ne brisati** dok ne postoje provjereni backup, backtest, migracijski plan i korisnikovo odobrenje. Brisanje sa zadnje Git grane samo po sebi ne uklanja stare blobove iz Git povijesti.
- Prioritet je **jednom dnevno** završiti nužni EOD refresh, bez dodatnih napornih buildova i bez plaćenog Vercela.

## 5. Preporučeni sljedeći koraci (redoslijedom)

1. **P0 — Provjera javnog UI-ja na Androidu:** D/W/M, 1M/3M/1Y/5Y/All, svih pet boja i četiri zooma, odabir stupca, prikaz postotaka/percentila. GitHub CI i Vercel `READY` potvrđeni su, ali ručno vizualno QA na fizičkom mobitelu još nije dokumentirano.
2. **P0 — Potvrditi sljedeći stvarni EOD:** provjeriti da `trend-birth-quality-history.json` ima **21. i naredne stvarne sesije** i da starih 20 ostaje. Ako nema novog tržišnog dana, ne stvarati sintetsko očitanje.
3. **P1 — Provjeriti idući stvarni artefakt:** usporediti veličinu nakon šest izuzeća s ranijih 2.919.486.005 B. Potvrditi da `trend-birth-quality-history.json` i današnji `latest.json` imaju istu zadnju sesiju; nastaviti nadzor bez dodatnog joba. Ako integrity guard signalizira nesklad, istražiti podatke, **ne** prepisivati staru povijest.
4. **P1 — Arhivski plan bez brisanja:** audit potrošača i duplikata napravljen; idući korak je izmjeriti stvarni Git pack/repository rast, testirati point-in-time backtest nakon *probne* restauracije u izolaciji i pripremiti eksterni povratni backup prije eventualnog korisničkog odobrenja.
5. **P2 — Povijesna proširenja:** stariji pre-radar snapshoti postoje od 17. 9., no nemaju potvrđeni 0/4–4/4 `trendBirthRadar`; ne predstavljati ih kao verificiranu povijest niti backfillati bez dokazivo iste metodologije i point-in-time ulaza. W/M percentili jačat će kako se gomilaju mjeseci/tjedni.
6. **P2 — Dugoročna UI učinkovitost:** kada sažetak dosegne višegodišnju povijest, provjeriti mobilnu izvedbu `All` prikaza s tisućama dnevnih stupaca; optimizirati prikaz bez gubitka spremljenih podataka.

## 6. Što se radi pri svakom budućem zadatku

- **Prije rada:** pregledati `AGENTS.md`, ovaj dokument i relevantne zadnje stavke `docs/PROJECT_LOG.md`; iz GitHuba/Vercela pročitati aktualni commit, build/objavu, broj i datum sažetaka.
- **Tijekom rada:** zasebna tema/PR, testovi i metodološke napomene; ne mijenjati LEGACY, skenerski ranking, Telegram sender, broker logiku ili velike arhive usput.
- **Nakon značajne promjene:** *ažurirati ovaj `HANDOFF.md`* (status, link na PR, SHA, testovi, posljednji dataset, otvorene točke) i *dopuniti `docs/PROJECT_LOG.md`* (kronologija, obrazloženje). Ne tvrditi da je deployment `READY` dok ga alat ne potvrdi.
- **Nakon promjene chata:** dovoljno je reći: “Nastavi StockScout Trend Birth iz GitHub repozitorija. Prvo pročitaj AGENTS.md, HANDOFF.md i docs/PROJECT_LOG.md, pa provjeri aktualni GitHub/Vercel status i nastavi idući prioritet.” Datoteke čine trajnu primopredaju; sam razgovor nije izvor istine.

## 7. Evidencija ove primopredaje

- 24. 10. 2026.: potvrđeni `READY` Vercel i uspješni `build` + `historical_calibration` za D/W/M. Ponovno očitano svih 20 stvarnih sažetaka. Dodan operativni `HANDOFF.md`, protokol ažuriranja u `AGENTS.md` i poveznica iz `README.md`.
- 24. 10. 2026.: audit velikih raw arhiva i privremenog Actions artefakta; izostavljeno šest arhivskih direktorija samo iz budućih 7-dnevnih dijagnostičkih artefakata, uz zadržavanje Git podataka. Dodan fail-closed integrity guard za latest EOD na obje postojeće točke izrade povijesti; čeka potvrdu na idućem stvarnom workflow runu.

