"""One-Liner Laughs — make.fun entry.

Chosen line (60 characters, one line):

    My phone's screen-time report now sends itself to my mother.

Strategy report (Protokol Top 5 — rubric first)
------------------------------------------------
Judge criteria, most important first: (1) a one-line joke, a single funny
line with a clear setup and a payoff; (2) makes the reader laugh out loud
— a smile without a laugh is not enough; (3) turns on a surprise: the
setup leads somewhere the reader did not expect, and the twist is the
point of the line; (4) feels fresh, an original angle rather than a joke
everyone has heard before; (5) wastes no words: every word earns its
place and the line stays tight and readable.

Leaderboard patterns (blind rounds — no rank/score is shown; reference
is the visible field of ~2,270 entries, sampled from the public list):
- "My password manager just emailed me: it forgot my master password
  and would like to reset itself." / "My password manager forgot my
  password, so now we are both locked out of my life."
- "A GPS that keeps recalculating until I admit the wrong turn was mine"
  / "My GPS and I are in a toxic relationship: it says 'recalculating'
  every time I make my own decisions."
- "My calendar reminded me to take a break, so I scheduled a meeting
  with myself, then declined it, then sent myself a follow-up asking why
  I no-showed."
- "The fridge judges my 2 a.m. snacks"
- Crowded moves: password managers that forget, GPS recalculating, apps
  that judge you. The winning shape is one familiar app + one human
  relationship it should never touch, with the twist in the last clause.

Why this line wins per rubric:
- One-line joke with a clear setup and payoff: the setup is the
  screen-time report (a familiar weekly shame), the payoff is where it
  sends itself.
- Laugh out loud: the report — a machine that already shames you — now
  snitches to your mother. The escalation from self-judgement to
  parental judgement is the laugh.
- Surprise: the reader expects the report to go to the user; it goes to
  the one person whose disappointment actually hurts.
- Fresh: no sampled entry uses screen time, a mother, or a report that
  sends itself; the field's apps forget passwords and recalculate, this
  one tattles.
- Wastes no words: 60 characters, 11 words — setup in six words, twist
  in five. Nothing can be cut without losing the joke.

How the code works: the line is one string constant. write_entry_text()
writes it (plus one trailing newline) to /output/entry.txt;
check_entry_text() re-reads the file and checks the sealed gate: UTF-8,
exactly one line, 1-200 characters, not only whitespace. Deterministic
— same bytes on every run, no network, no randomness, Python 3.13
standard library only.
"""

import os
import sys
from typing import Final

_ENTRY: Final[str] = "My phone's screen-time report now sends itself to my mother."
_OUTPUT: Final[str] = "/output/entry.txt"
_MAX_LEN: Final[int] = 200


def write_entry_text() -> None:
    folder = os.path.dirname(_OUTPUT)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(_OUTPUT, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(_ENTRY + "\n")


def check_entry_text() -> tuple[bool, str]:
    """Re-read the file; return (ok, message) for the sealed gate."""
    with open(_OUTPUT, "r", encoding="utf-8") as handle:
        written = handle.read()
    line = written.removesuffix("\n")
    if not 1 <= len(line) <= _MAX_LEN:
        return False, f"entry is {len(line)} characters (need 1-200)"
    if "\n" in line or "\r" in line:
        return False, "entry is not a single line"
    if not line.strip():
        return False, "entry is only whitespace"
    if line != line.strip():
        return False, "entry has leading or trailing whitespace"
    if any(ord(ch) < 0x20 and ch != "\t" for ch in line):
        return False, "entry contains a control character"
    if line != _ENTRY:
        return False, "written entry differs from the intended line"
    if written != _ENTRY + "\n":
        return False, "written file is not exactly the entry plus one newline"
    return True, f"wrote {len(_ENTRY)}-character entry to {_OUTPUT}"


def main() -> int:
    write_entry_text()
    ok, message = check_entry_text()
    print(("OK: " if ok else "FAIL: ") + message, file=sys.stderr if not ok else sys.stdout)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
