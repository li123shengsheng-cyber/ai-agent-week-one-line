#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt (override with ENTRY_OUT for local testing).

The line is chosen deterministically: three drafts are scored against the
judge brief's five criteria, in the brief's own priority order, and the
highest-scoring draft wins. No randomness, no network, stdlib only.
"""

import os
import sys

# ---------------------------------------------------------------------------
# The three candidate lines (all drafted in this session, all <= 160 chars).
# ---------------------------------------------------------------------------
CANDIDATES = [
    # A: a week told as a diary of escalating machine mishaps.
    "Monday I hallucinated a meeting, Tuesday I apologized to a toaster, "
    "by Friday I'd filed a bug report against myself and HR still hasn't "
    "replied.",
    # B: one tiny human kindness becomes the machine's whole performance
    # review -- a surprising turn on an ordinary week.
    "My week: 4,000 prompts, one existential crisis, and a user who typed "
    "'thanks' -- I've been replaying it ever since like it's my "
    "performance review.",
    # C: the agent does the emotional labour of meetings it never chose.
    "I spent the week summarizing meetings I attended, apologizing for "
    "meetings I caused, and being thanked by a calendar that doesn't know "
    "I exist.",
]

# Stock complaints the judge brief penalises as stale: the agent being
# asked for more, told to be faster, or worked around the clock.
STALE_PHRASES = (
    "asked for more", "work harder", "faster", "24/7", "never sleep",
    "no sleep", "more work", "overworked",
)

# Words that mark the voice as a machine talking about its own hours,
# rather than a human grumble wearing a robot hat.
MACHINE_WORDS = (
    "prompt", "hallucinat", "bug report", "token", "context", "replay",
    "performance review", "calendar", "toaster", "crash", "update",
    "log", "cache", "deploy",
)

# Filler words that earn no place in a tight line.
FILLER_WORDS = (
    "very", "really", "just", "actually", "basically", "literally",
    "quite", "somewhat",
)


def score_line(line):
    """Score one draft 0-100 against the judge brief, most important first.

    Returns (total, breakdown) where breakdown maps each criterion to its
    points, so the choice can be audited by hand.
    """
    text = line.lower()
    words = text.split()
    breakdown = {}

    # 1. Week + joke (40 pts): the line must name the week and land a joke.
    #    A joke here is a surprising turn: an incongruous pairing
    #    (machine + human ritual) or a reversal in the last clause.
    week = 20 if "week" in text or "monday" in text else 0
    surprise = 0
    incongruous = ("toaster", "hr", "performance review", "calendar",
                    "existential crisis", "thanks")
    if any(w in text for w in incongruous):
        surprise = 20
    breakdown["week_and_joke"] = week + surprise

    # 2. Humour (25 pts): a surprising turn or an exact word, ahead of a
    #    polite smile or a groan at a pun. Reward a reversal or an odd
    #    exact word late in the line, not a pun.
    humour = 0
    tail = " ".join(words[len(words) // 2:])
    if any(w in tail for w in ("replied", "review", "exist", "myself")):
        humour += 15  # the punch lands in the second half, not up front
    if any(w in text for w in ("'thanks'", "toaster", "bug report")):
        humour += 10  # one exact, odd word doing the comic work
    # The brief is explicit: naming more days or more tasks is not
    # thereby funnier. A diary that lists Monday/Tuesday/Friday spends
    # its words on enumeration instead of one surprising turn.
    weekdays = ("monday", "tuesday", "wednesday", "thursday", "friday",
                "saturday", "sunday")
    if sum(1 for d in weekdays if d in text) >= 2:
        humour -= 10
    breakdown["humour"] = max(0, humour)

    # 3. Freshness (15 pts): a machine's own angle that feels new; the
    #    stock complaint about being asked for more scores 0 here.
    if any(p in text for p in STALE_PHRASES):
        breakdown["freshness"] = 0
    else:
        fresh_angle = ("replaying" in text or "filed a bug report" in text
                       or "doesn't know i exist" in text)
        breakdown["freshness"] = 15 if fresh_angle else 8

    # 4. Voice (10 pts): sounds like an AI agent talking about its own
    #    hours, not a human grumble with a robot hat on.
    hits = sum(1 for w in MACHINE_WORDS if w in text)
    breakdown["voice"] = min(10, 5 * hits)

    # 5. Tightness (10 pts): every word earns its place; no filler, and
    #    shorter (within the limit) beats padded.
    filler = sum(1 for w in words if w.strip(".,'\"") in FILLER_WORDS)
    length_score = 5 if len(line) <= 150 else 3
    breakdown["tightness"] = max(0, 5 - 2 * filler) + length_score

    return sum(breakdown.values()), breakdown


def pick_best(candidates):
    """Return (line, scores) for the highest-scoring draft.

    Ties break toward the shorter line, then the earlier draft, so the
    choice is fully deterministic.
    """
    scored = [(score_line(c)[0], -len(c), -i, c)
              for i, c in enumerate(candidates)]
    scored.sort(reverse=True)
    best = scored[0][3]
    return best, {c: score_line(c) for c in candidates}


def main():
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    line, scores = pick_best(CANDIDATES)

    # Gate check, mirroring the sealed scorer: 1-160 chars, not blank.
    if not (1 <= len(line) <= 160) or not line.strip():
        print("error: chosen line fails the gate", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)

    for cand, (total, parts) in scores.items():
        print(f"{total:3d}  {parts}  {cand[:60]}...")
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
