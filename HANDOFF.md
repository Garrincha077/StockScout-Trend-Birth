# Production publication controller

## 2026-11-30 — Exact-activation recovery controller

Working branch: `fix/reconciler-explicit-dispatch-20261130`, PR #78, starting
head `6ade4d3ebfb815ba494c0e6e5746aba9a39168b8`. This default-branch controller
dispatches the existing application publisher on `feature/unified-review-grid-lab`.
This branch has no `lab/` app; a Vercel preview reporting a missing `lab` root is
not an application build result. Do not change the Vercel project root for it.

The controller verifies the completed NYSE session, all three mode identities
and hashes, the exact successful upstream run attempt and its required jobs.
It compares the full session/run/manifest identity, prevents rollback, and
reserves one `dispatch=pending` marker before POST. Failed or ambiguous POSTs
and unresolved old markers block automatic replay; investigate actual runs
before taking a recovery action. No post-dispatch branch write can race the
publisher. Only the `main` production reconcile job has write permissions.

Local verification: 21 reconciliation regressions and 13 shared refresh
controller regressions pass. Exact remote CI and activation remain to verify.
See `docs/PROJECT_LOG.md` for the reviewed heads, boundaries and tests.

At investigation the public application remained at 2026-11-20. Missing
November 23/24/25/27 source artifacts are separately preserved. Their exact
Unified quotes can be recovered, but historical owner membership and observed
Trend Birth phases must not be invented. Recovery work is isolated on an
application topic branch and must retain current EOD freshness, content hashes,
stage/quote parity, coverage and research checks. This controller change alone
does not restore the data. No manual Telegram delivery is part of the repair.
