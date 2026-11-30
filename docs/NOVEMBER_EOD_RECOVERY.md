# November 2026 publication recovery

## Incident and recovery boundary

The application remained on the November 20 EOD while Unified completed November
23, 24, 25 and 27. Trend Birth run `45581493269` generated November 24 but failed
the final atomic gate with `New EOD session gap: 2026-11-23`. Its artifact-upload
step did not run. Later recovery markers did not start a publisher because a
push authenticated with GITHUB_TOKEN does not start a new push workflow.

The original Unified Pages artifacts are authoritative point-in-time inputs.
The failed Trend Birth runs did not preserve historical owner-watchlist
membership. The November 20 snapshot records 16 tracked symbols and the failed
November 24 build logs a count of 16; equal counts do not establish equal
membership. No observed phase archive or owner membership is reconstructed here.

This repair preserves raw source quotes separately and allows their verified
existence to satisfy only the operational continuity check for past missing
sessions. It does not label those sessions as observed Trend Birth scans or
feed their quotes into statistics. The current publication is built normally.

## Exact original evidence

Source repository: `Garrincha077/StockScout-Unified`. All four original workflow
runs completed successfully on `main`, attempt 1, source commit
`79281c5178837075e6938fd83146782de924b48b`. The source asset name is `github-pages`.
The originals were also preserved in Trend Birth draft release `461428215`, tag
`tb-eod-source-evidence-2026-11-28`, by preservation commit
`ee21594617330d14e8886ce83ae12f7a45ad5e6e`.

| Session | Workflow run | Artifact ID | ZIP bytes | Prices / source union |
| --- | ---: | ---: | ---: | ---: |
| 2026-11-23 | 45361079072 | 14908740778 | 160438581 | 2595 / 2595 |
| 2026-11-24 | 45546702411 | 14993531122 | 161210718 | 2605 / 2605 |
| 2026-11-25 | 45750493320 | 15088275288 | 162090568 | 2615 / 2615 |
| 2026-11-27 | 46102672662 | 15247577878 | 162430824 | 2623 / 2623 |

All four extractions have no excluded tickers, 264 archive read paths each, and
zero network fallbacks. Exact original ZIP digests, root-manifest digests and
complete recovered-JSON digests are in
`scripts/data/recovered-eod-quote-sources.json`. The source ZIP digests are also
fixed in the extraction utility. These reviewed pins are the loader's trust
anchor; the daily publication validator does not download the ZIPs again.

## Reproduce extraction

Download the exact artifacts above, or their hash-matching preserved release
assets, into a local directory named with `unified-eod-YYYY-MM-DD.zip`. Do not
substitute current prices, rebuilt artifacts or another workflow attempt.

```bash
python scripts/recover_unified_eod_quotes.py --source-zip-dir /path/to/original-zips
python -m unittest discover -s tests -p 'test_recover_unified_eod_quotes.py' -v
python -m unittest discover -s tests -p 'test_recovered_eod_quotes.py' -v
```

The utility checks ZIP size, SHA-256, CRC and unambiguous archive members, then
checks the healthy root session/run and all three mode manifests and core asset
hashes. All source reads resolve to files inside that ZIP; even a failed request
caught by the ordinary chart loader aborts recovery. Quotes use the production
merged scalar price/close precedence and Next/Ryan/Bottom chart priority. Every
loaded chart must have unique ordered dates no later than the source session,
and must end on that session before its ticker can count. No phase evaluator or
tracked-only provider fallback is called.

Output is deterministic. Regeneration may reuse identical files but refuses
to overwrite conflicting evidence. The emitted scope is `unified-as-published`,
with `observedByTrendBirthOnSession: false`. The schema excludes stages,
evaluated counts and owner membership. All complete JSON bytes are SHA-256
pinned. At least 99% of the original union must have valid quotes, independently
of the unchanged current evaluated-ticker coverage gate.

## Publication and statistical integrity

For a current November 27 publication with the actual previous November 20
pointer, only the November 23/24/25 recovered records can satisfy past gaps.
The November 27 recovered record is retained as evidence but cannot replace
the current observed stage or quote record. The final gate reports the recovered
source dates and `historicalStageGapsUnchanged: true` explicitly.

The current snapshot still passes source freshness and completed-session
checks, exact run/manifest identity, snapshot digest, current stage extraction,
current quote extraction and >=99% coverage, Review/Kell/internals/Composite
alignment and signed research validation. The race-safe final gate rechecks
against the latest production pointer immediately before publishing.

Observed month shards retain the November 23/24/25 gaps. Action-aware forward
outcomes skip transitions across missing exchange sessions and keep missing
outcomes and calibration limits. Early and Weekly entry inference requires
adjacent exchange observations. The change feed remains baseline-only without
the actual prior session. Stability, retention and Composite continue comparing
consecutive stored observations, as documented in the UI; alert-payload wording
now makes that same scope explicit.

The topic-branch full build exercises the same generation and pre-publication
gates but skips production-only owner sync and Git publication. A production
build performs the real owner sync and both gates. No manual Telegram delivery
is part of this repair. The independent upstream sender may later consider a
fresh activated bundle under its existing verification and scheduling rules.
