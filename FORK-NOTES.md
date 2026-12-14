# Fork: bucharest-tz

Europe/Bucharest clock for Ruby. One commit, 8 files, ~34 lines. Rebased onto upstream by
`~/work/ruby_fork_update.sh` (weekly Hermes cron); if the rebase conflicts, re-apply these hunks
by grepping the tree for `FORK PATCH (bucharest-tz)` markers:

1. `core/ruby/hours.py` — `LEGACY_TZ = os.environ.get("RUBY_TZ") or "America/New_York"`.
   Single source for the whole runtime clock (RUNTIME_TZ, schedule.TZ, controls, rollup, ideas).
2. `core/ruby/hands/authority.py` — same env knob for `LOCAL_TZ` (executor side of the contract).
3. `core/ruby/support_budget.py` — two display literals -> `_h.LEGACY_TZ`.
4. `core/rubyctl.py` `spec()` — pins cron job timezones from `RUBY_TZ` when set.
5. `core/ruby_tick.py` / `ruby_digest.py` / `ruby_dream.py` — read `ruby_tz` side-file
   (one line, beside the installed script; not repo-managed; survives upgrades). Sets
   `RUBY_TZ` only when unset. Absent file = upstream default, tests unaffected.
6. Wrapper `~/.local/bin/rubyctl` — exports `RUBY_TZ=Europe/Bucharest` for every manual run
   (status/verify/upgrade compare against jobs.json tz).

Installed profile state (not in git):
- `~/.hermes/profiles/ruby/scripts/ruby_tz` = `Europe/Bucharest`

Test gate (weekly): TZ/grid subset + compileall, run at UPSTREAM defaults (no RUBY_TZ exported).
Full offline suite manually after major releases:
`cd core && RUBY_NO_NETWORK=1 ../.venv-test/bin/python -m pytest -q` (~2 h on the RPi).
