#!/usr/bin/env python3
"""Keep the temporary alert's day counter and end date current.

Only the block between the m9:alert markers is rewritten. The copy is fixed.
Exits with code 0 whether or not anything changed.
"""
from __future__ import annotations

import datetime as dt
import pathlib
import re

START = dt.date(2026, 11, 26)          # inclusive convention: 2026-11-26 = Day 001
README = pathlib.Path(__file__).resolve().parents[1] / 'README.md'
START_MARK = '<!-- m9:alert:start -->'
END_MARK = '<!-- m9:alert:end -->'

BLOCK = """{start}
> ☾⋆ **Day {day:03d}.** My agents are orchestrating a Gypsy curse until GitHub gives me my damn contributions back.
>
> `{begin} — {end} · 3,000+ missing contributions`
{stop}"""


def madrid_today() -> dt.date:
    """Today in Europe/Madrid without external deps (CET/CEST handled by zoneinfo)."""
    try:
        from zoneinfo import ZoneInfo
        return dt.datetime.now(ZoneInfo('Europe/Madrid')).date()
    except Exception:                      # pragma: no cover - fallback
        return dt.datetime.utcnow().date()


def render(today: dt.date) -> str:
    return BLOCK.format(
        start=START_MARK,
        day=(today - START).days + 1,
        begin=START.strftime('%Y.%m.%d'),
        end=today.strftime('%Y.%m.%d'),
        stop=END_MARK,
    )


def main() -> int:
    text = README.read_text(encoding='utf-8')
    if START_MARK not in text or END_MARK not in text:
        print('alert markers not found; nothing to do')
        return 0

    updated = re.sub(
        re.escape(START_MARK) + r'.*?' + re.escape(END_MARK),
        lambda _: render(madrid_today()),
        text,
        count=1,
        flags=re.S,
    )
    if updated != text:
        README.write_text(updated, encoding='utf-8')
        print('updated')
    else:
        print('unchanged')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
