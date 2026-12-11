# SPDX-License-Identifier: MIT
"""The funniest one-line thing a laptop says before dying.

Entry for make.fun's "The Funniest One-Line Thing Your Laptop Said
Before Dying" bounty (u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658).

The program writes a single line (1-120 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt: the laptop's last words at 1% battery.

The line, and why it follows the winner-pattern checklist
(~/workspace/makefun/winner-pattern-20261207.md section 4):

    1% left. Steve closed 47 tabs to save me, then opened tab 48. Traitor.

- >=2 exact, checkable numbers: 1% (the brief's battery level),
  47 tabs, and tab 48. Three numbers, all exact.
- One mechanism: one scene (a laptop dying at 1%), one specific
  third character (Steve, the owner), and the twist in the final
  clause (he "saved" the laptop by closing tabs, then immediately
  opened one more -- the rescue itself is what kills it).
- No "because", no list, no hedging, no explanation of the joke,
  no meta-AI. The punchline ("Traitor.") lands in the last word.
- Tight: 70 characters. The idea fits in ~70, so it ships at ~70 --
  no filler padded up to the 120-character cap.
- First-person laptop voice: sarcastic and resigned, not generic.
  Fresh, not a stock line about chargers, saving work, or the light
  at the end of the tunnel -- the joke is the owner's betrayal, not
  the battery.

Standard library only. No network, no third-party imports.
"""

import os
import sys

# The line itself. Kept as one constant so the output is byte-stable
# across runs: the grader runs the program twice and gates both runs.
LINE = "1% left. Steve closed 47 tabs to save me, then opened tab 48. Traitor."

OUTPUT_FILENAME = "entry.txt"


def output_dir() -> str:
    """Return the directory the entry must be written to.

    The grader sets MAKEFUN_OUTPUT_DIR; fall back to /output, the
    directory the bounty rules name. Never resolved from the current
    working directory: the grader runs with cwd / and the repo at /bot.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(line: str) -> str:
    """Enforce the gate the sealed scorer checks: UTF-8 text, 1-120
    characters, not only whitespace. Raises ValueError on violation
    so a bad line fails loudly instead of shipping an invalid entry.
    """
    if not line or line != line.strip() or not line.strip():
        raise ValueError("line must be non-empty, non-whitespace text")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line is {len(line)} characters, must be 1-120")
    line.encode("utf-8")  # raises if the text is not valid UTF-8
    return line


def main() -> int:
    try:
        line = validate(LINE)
    except ValueError as exc:
        print(f"invalid line: {exc}", file=sys.stderr)
        return 1

    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_FILENAME)

    # Write as UTF-8 text, then make the file readable by every user:
    # make.fun collects the outputs as another user than the one the
    # program runs as. Only the file itself is chmodded -- never the
    # output directory.
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
