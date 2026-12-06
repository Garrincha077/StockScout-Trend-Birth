# December 2026 Trend Birth continuity recovery

On December 2 the Unified EOD guard returned a successful no-op before the NYSE
close. On December 3 the same-day scan reached the Next 16:30 ET publication
guard too early. Neither run yielded an original Unified Pages package.

The December 4 production Unified Pages artifact (run 47470569306, artifact
15914291595) retains earlier dated daily chart closes. Extraction verifies
the entire original ZIP and root manifest digests, the three mode manifests and
core assets, exchange session labels, ordered unique chart dates, positive
prices and complete coverage of the frozen December 4 cohort. No network
fallback was used. All 2,618 tickers in that cohort have a close on both dates.
This is **not the original December 2 or 3 universe or published output**.

The pinned evidence is used only for the historical continuity gate for these
two dates. The original source-quote gate and all current-session validation
remain in place, and missing observations, stages, historical membership,
watchlist, and derived statistics/outcomes remain missing. Other gaps still
fail publication.

Reproduce with:
```sh
python scripts/extract_december_gap_evidence.py ORIGINAL_GITHUB_PAGES.zip /tmp/december-gap-evidence.json
cmp /tmp/december-gap-evidence.json scripts/data/december-gap-evidence.json
python -m unittest discover -s tests -p 'test_december_gap_evidence.py'
```
