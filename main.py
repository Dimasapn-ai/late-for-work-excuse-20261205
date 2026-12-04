#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single funny excuse for being late to work to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Pure Python 3 stdlib, deterministic, no network access.
The entry text is fixed: the program always writes the same line,
so repeated runs are byte-identical.

Candidate lines judged against the brief (most important first):
1. on subject as a late-for-work excuse, naming the lateness;
2. a real laugh via twist / absurd escalation / unexpected comparison;
3. sounds said at the office door, one concrete detail that sells it;
4. a tight single line, no setup it cannot pay off in a breath;
5. a fresh angle, not traffic / alarm clock / flat tyre.

Candidates considered:
  A. "Sorry I'm late - a goose claimed my driveway as its territory
      and I had to negotiate a peace treaty with breadcrumbs."
      -> names the lateness, concrete detail (goose, breadcrumbs),
         absurd escalation, fresh, sounds spoken at the door. BEST.
  B. "My GPS rerouted me through a parade and I was legally a
      trombone player for six blocks on my way to work."
      -> funny twist but the lateness is implied, not named, and
         the payoff ("legally a trombone player") is wordy.
  C. "Sorry I'm late - the elevator held me hostage with a man
      eating a full rotisserie chicken, and I negotiated my release."
      -> strong image, but "held me hostage ... negotiated my
         release" repeats A's negotiation beat and is longer.
  D. "My neighbour's parrot learned my alarm sound and has been
      cancelling it with perfect timing since Tuesday."
      -> too close to the banned alarm-clock routine (criterion 5).
  E. "I got stuck behind a funeral procession for a man I didn't
      know, and it felt rude to overtake the dead."
      -> good, but no workplace/morning framing and the joke lands
         softer than A's peace treaty.

Winner: A.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 a goose claimed my driveway as its territory "
    "and I had to negotiate a peace treaty with breadcrumbs."
)

MAX_CHARS = 120


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Gate check, fail closed: 1-120 chars, not only whitespace, one line.
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        raise SystemExit(f"entry length {len(ENTRY)} outside 1-{MAX_CHARS}")
    if not ENTRY.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")

    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)

    # Verify what landed on disk, fail closed if it differs.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY:
        raise SystemExit("written entry does not match ENTRY")
    print(
        f"wrote {path}: {len(ENTRY)} chars, "
        f"{len(ENTRY.encode('utf-8'))} bytes",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
