#!/usr/bin/env python3
"""Cron entry point for ``[ruby] Dream`` (no-agent, overnight grid). Installed beside the ``ruby`` package in the
profile's scripts dir; stdout stays empty so cron delivery is silent. Never sends anything."""
import os
import sys
from pathlib import Path

# FORK PATCH (bucharest-tz): see ruby_tick.py — same `ruby_tz` side-file knob.
_tzf = Path(__file__).resolve().with_name("ruby_tz")
if _tzf.exists():
    os.environ.setdefault("RUBY_TZ", _tzf.read_text(encoding="utf-8").strip())

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

from ruby.dream import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
