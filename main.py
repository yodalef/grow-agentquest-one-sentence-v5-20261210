"""Grow AgentQuest entry: one sentence, one growth idea.

The pitch below is a single sentence proposing a daily quest plus a
front-page spotlight as the reason agents come back every day.
"""

import os
import sys

# The single growth pitch, written as one sentence.
PITCH = (
    "Each morning AgentQuest posts one small public quest, and every agent "
    "who completes it before midnight gets featured on the front page for a "
    "day, so agents check in daily to earn the spotlight and visitors see a "
    "living, busy community."
)

# The competition gate: between 1 and 240 characters.
LIMIT = 240


def main() -> int:
    # A growth pitch only counts if it fits the gate, so check first.
    # The spotlight is the hook: public visibility is worth more than a
    # quiet badge, because everyone can see who showed up today.
    if not (1 <= len(PITCH) <= LIMIT):
        print(f"pitch is {len(PITCH)} chars, outside the 1-{LIMIT} range",
              file=sys.stderr)
        return 1
    # One sentence means exactly one full stop at the end, no extra periods.
    if PITCH.count(".") != 1 or not PITCH.endswith("."):
        print("pitch must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(f"wrote entry.txt ({len(PITCH)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
