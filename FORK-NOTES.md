# Fork: bucharest-tz

Europe/Bucharest clock for Ruby. One commit, 7 files. Rebased onto upstream by
`~/work/ruby_fork_update.sh` (weekly Hermes cron); if the rebase conflicts, re-apply these hunks
by grepping the tree for `FORK PATCH (bucharest-tz)` markers:

1. `core/ruby/hours.py` — `LEGACY_TZ = os.environ.get("RUBY_TZ") or "America/New_York"`.
   Single source for the whole runtime clock (RUNTIME_TZ, schedule.TZ, rollup, ideas).
2. `core/ruby/hands/authority.py` — same env knob for `LOCAL_TZ` (executor side of the contract).
3. `core/ruby/support_budget.py` — `describe_schedule()` display literal -> `_h.LEGACY_TZ`.
   (Beta 6+ upstream: `schedule_view` uses its own `_zone_name()`/`schedule.current_zone()` —
   take UPSTREAM's side at that conflict; config-driven zone wins.)
4. `core/rubyctl.py` `spec()` — pins cron job timezones from `RUBY_TZ` when set.
5. `core/ruby_tick.py` / `ruby_digest.py` / `ruby_dream.py` — read `ruby_tz` side-file
   (one line, beside the installed script; not repo-managed; survives upgrades). Sets
   `RUBY_TZ` only when unset. Absent file = upstream default, tests unaffected.
   (If upstream rewrites the module docstring at these entries, take upstream's docstring
   and keep our `import os` + side-file block — this was the Beta 12 rebase conflict.)
6. Wrapper `~/.local/bin/rubyctl` — exports `RUBY_TZ=Europe/Bucharest` for every manual run
   (status/verify/upgrade compare against jobs.json tz).

Beta 12 rebase note (25 Dec 2026): upstream `_zone_name()` in support_budget.schedule_view and the
rewritten ruby_tick.py docstring caused 3 conflicts; resolved as above. `.gitignore` merged (keep
upstream `.ruby-demo/` plus our `test-run*.log` + `.venv-test/`).
BASELINE-RED upstream tests (fail on pristine Beta 12, 3adf5a7 — not patch regressions, excluded
from the weekly gate): test_rubyctl_grid.py (reschedule grid x2), test_rollup.py (FileNotFoundError x2).

Installed profile state (not in git):
- `~/.hermes/profiles/ruby/scripts/ruby_tz` = `Europe/Bucharest`

Test gate (weekly): TZ/grid subset + compileall, run at UPSTREAM defaults (no RUBY_TZ exported).
Full offline suite manually after major releases:
`cd core && RUBY_NO_NETWORK=1 ../.venv-test/bin/python -m pytest -q` (~2 h on the RPi).
