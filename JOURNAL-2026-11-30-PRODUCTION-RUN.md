# JOURNAL-2026-11-30-PRODUCTION-RUN

Program: Ward 44 map lane — production run v1 (first formal charge execution).
Session of 2026-11-30 (America/Chicago). Companions:
PROGRESS-2026-11-30-PRODUCTION-RUN.md (state of record) and
CLOSE-PRODUCTION-MAP-RUN-v1.md (charge close, terminal marker). History
lives in ledger.md and dated closes — not here.

## What this session was

The first end-to-end execution of a ratified charge in the roof's history:
CHARGE-PRODUCTION-MAP-RUN-v1 (panel-folded sha b7bbdd7d) went from
principal dispatch order to terminal marker in one session, four phases,
eleven seat sessions, $0.3288 DB-truth. The build itself — tokens,
validator, ETL, tiles, 27 plates, the Public Ledger web app — was largely
covered in the closes; what belongs here are the session-level lessons.

## Outcomes + decisions (defects general, blast radius stated)

1. GATED SEQUENCE WORKED. P0 → 1(A∥B) → 2 ran exactly as authored, with
   two principal gates honored mid-flight (Seat-1B model selection;
   P2-R1 fix authorization). The charge's turn/token/dollar caps shaped
   behavior correctly even when seats died inside them.
2. TURN-DEATHS ARE CHEAP WHEN STATE IS ON DISK (twice). Two seats (P0,
   1A) hit rc=8 with real artifacts landed; both were rescued by scoped
   micro-continuations that verified-and-finished rather than rebuilt.
   Lesson: write deliverables incrementally BEFORE the close; the close
   is the only expendable leg.
3. EXTERNAL PROCESS KILLER (OPEN THREAD, unresolved). Three seats were
   killed by SIGTERM from outside the session tree (2× mimo lane, 1× cmd
   continuation). The 1B build survived because the artifacts predated
   the kill. Mitigation: detached launch (start_new_session) + one-shot
   cron watchdog; root cause suspect is gateway/service restart events.
   NOT root-caused — next session should check gateway restart timestamps
   against kill times.
4. MIMO LANE: TWO MECHANICAL RULES CONFIRMED. (a) `mimo run` without
   `--yolo` permission-walls silently and exits 0 with NO artifact —
   a worse failure shape than rc=8 because nothing flags it; always
   dispatch with `--yolo --dir`. (b) mimo's own session continuity
   (`-s <session>`) works for resume, but cross-LANE continuation works
   too and dodged the lane's instability entirely (1B finish was cmd).
5. THE PANEL'S DEFECTS WERE REAL (falsifier discipline paid again).
   P2's independent re-run caught a genuine integration bug (tiles
   written GZIP-compressed, MapLibre expecting raw MVT — "Unimplemented
   type: 4") AND a spec-compliance bug (pct_breaks step-2 candidate
   producing non-multiple-of-5 breaks on tight domains — Harris
   [84,86,88,90,92]). Both fixed at source, not patched around. Neither
   would have been caught without the QA seat re-running everything
   from scratch with no trust in prior seats.
6. PUBLISHING PATH (principal-owned decision): GitHub Pages on free
   plan requires public repo; Cloudflare OAuth was attempted and
   abandoned (callback timeout). Repo flipped PUBLIC. The 1.09 GB
   names-register (donor/owner PII) was caught by the push rejection
   hook, removed from the commit, and gitignored — never pushed. The
   repo still carries the 444 MB FOIA-derived attribution corpus; the
   principal accepted that exposure knowingly.
7. COST REALITY CHECK: the full multi-seat production run + QA + fix
   cycle cost $0.3288 in cmd-lane dollars, with 1B's build on the
   Xiaomi yearly plan at zero incremental. Cheap seats did the work;
   no expensive model was required anywhere in the chain.

## How this session ended

Charge closed (DONE-PRODUCTION-MAP-RUN-v1), pushed, and LIVE at
https://dk514506-jpg.github.io/ward44-precinct-model/ — site built, data
and tokens serving, HTTP 200. Repo public. Master pushed through 99c6b24.
