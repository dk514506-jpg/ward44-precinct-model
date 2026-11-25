# HANDOFF MEMO — away-from-desktop setup (cron suspend + Termius remote)
**For:** any future session resuming while the principal is away 4 days
**Date:** 2026-11-25 evening

## State
- **Suspend cron: NOT YET INSTALLED.** Approved design, awaiting principal's
  sudo paste (Hermes terminal has no passwordless sudo). When principal says
  "done", verify with `sudo crontab -l` containing the `30 0 * * *` line and
  `/usr/local/sbin/nightly-suspend.sh` existing with mode 0755.
- **Hardware confirm: NOT YET DONE.** Principal must run while physically
  present: `sudo rtcwake -m mem -s 60`. If it doesn't self-wake → BIOS needs
  RTC-wake enabled / ErP disabled. This is the only remotely-unfixable step.
- **Termius: principal downloading.** Needs desktop's Tailscale IP
  (`tailscale ip -4` on the desktop) + one test SSH from phone.
- Verified prerequisites (already confirmed): Tailscale active; RTC alarm
  writable; S3 (`mem`) suspend available (`/sys/power/state`).

## The approved install (principal pastes this one command)
```bash
sudo install -m 0755 /tmp/nightly-suspend.sh /usr/local/sbin/nightly-suspend.sh && (crontab -l 2>/dev/null; echo "30 0 * * * /usr/local/sbin/nightly-suspend.sh") | crontab -
```
`/tmp/nightly-suspend.sh` must exist first (script body in session history and
below). If /tmp was cleaned, recreate it:
```bash
cat > /tmp/nightly-suspend.sh <<'EOF'
#!/bin/bash
if pgrep -f "cmd -p |opencode run" >/dev/null 2>&1; then
  logger -t nightly-suspend "SKIP: active seat process running"
  exit 0
fi
rtcwake -m mem -t "$(date -d '08:30' +%s)"
logger -t nightly-suspend "suspended; wake scheduled"
EOF
chmod 0755 /tmp/nightly-suspend.sh
```
Behavior: suspend 00:30 America/Chicago, RTC alarm self-wake 08:30. Seat-guard
skips suspension when a cmd/opencode seat is mid-run (log check:
`journalctl -t nightly-suspend`).

## Ward-44 work state (unaffected by the away setup)
- ALL charges gated: E16–E22 + LINKAGE-GRAPH (43,767 nodes / 100,985 edges)
  + NAMES-REGISTER (1,863,421 rows; register.csv DISK-ONLY 1,037MB, sha
  `attribution/analysis/names-register/register.csv.sha256`) + GRAPH-AUDIT
  (overturned by adjudication, 7d20956).
- No dispatches pending. Deferred: evidence-standards note
  (NOTE-STANDARDS-OF-EVIDENCE-TRUST-OWNERSHIP.md), 22u3-xenr polygon scope,
  D3 target sheet.

## iOS apps for the principal
1. **Termius** — SSH over Tailscale: manual `sudo systemctl suspend`,
   `sudo rtcwake -m mem -s <seconds>`, check jobs, git status.
2. **RustDesk** — full GUI control (desktop side NOT yet installed; offer to
   install stands). iOS is controller-only, which fits.
3. **Tailscale** — already active.

## Suspension caveat recorded
Suspend freezes processes (they resume on wake). Never shutdown — nothing
survives it. If a long seat is in flight at 00:30, the guard skips that
night's suspension.
