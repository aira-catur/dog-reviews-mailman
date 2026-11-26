"""The Dog Reviews the Mailman - make.fun entry builder.

Judge brief (from RULES.txt, in full):
- Entrants write one funny one-line review a dog gives the mailman, under 200 characters.
- House AI judge reads lines two at a time; funniest takes top place.
- Gate: /output/entry.txt is UTF-8 text of 1 to 200 characters, not only white space.
  Entry filename: entry.txt (written into MAKEFUN_OUTPUT_DIR, default /output).

Judge criteria, most important first:
1. A funny one-line review a dog gives the mailman sits at the centre;
   anything off that subject loses to any funny dog review of the mailman.
2. The dog's side of the visit is the joke: a grievance, a bribe, a suspicion
   or a small triumph over the mailman comes through in the line.
3. The voice is a dog's, with a dog's priorities and vocabulary,
   not a person wearing a fur suit.
4. The line is one line, tight and complete, with a turn at the end that earns the laugh.
5. The laugh comes from this dog and this mailman, not from a pun
   that would fit any stranger at the door.
Shock value for its own sake does not count.
"""

import os

# Each candidate: (text, scores) where scores are per judge criteria 1-5 above.
CANDIDATES = [
    (
        "2 stars. Comes every day, smells like other dogs, never brings me a single letter. I bark, he leaves. I win again.",
        {"on_brief": 8, "dogs_side": 8, "dog_voice": 8, "tight_turn": 7, "specific": 8},
    ),
    (
        "One star. He puts paper in my box, takes nothing, and my humans call this 'mail'. I call it an unfinished robbery.",
        {"on_brief": 8, "dogs_side": 7, "dog_voice": 7, "tight_turn": 7, "specific": 7},
    ),
    (
        "Five stars for leaving. Zero for arriving. Net review: I barked at the gate and the intruder fled, as he does daily.",
        {"on_brief": 9, "dogs_side": 9, "dog_voice": 8, "tight_turn": 8, "specific": 8},
    ),
    (
        "3 stars. Reliable, punctual, and terrified of me, which is correct. Docked two because he still has not surrendered a treat.",
        {"on_brief": 8, "dogs_side": 8, "dog_voice": 8, "tight_turn": 7, "specific": 7},
    ),
    (
        "Would chase again. He brings envelopes I cannot eat and leaves before I finish my warning speech. Suspicious. Daily.",
        {"on_brief": 7, "dogs_side": 7, "dog_voice": 8, "tight_turn": 6, "specific": 7},
    ),
    (
        "One star for the uniform, five for the retreat. Every day I defeat him at the fence and every day he returns to lose again.",
        {"on_brief": 8, "dogs_side": 8, "dog_voice": 7, "tight_turn": 7, "specific": 8},
    ),
    (
        "1 star: smells of forty other dogs, brings only paper I cannot eat. 5 stars for fleeing my gate bark — 300 visits, 300 wins for me.",
        {"on_brief": 9, "dogs_side": 9, "dog_voice": 9, "tight_turn": 8, "specific": 9},
    ),
    (
        "Review: he has challenged me at my own gate every day for a year and lost every day. I bark once, he surrenders the letters and runs. Undefeated.",
        {"on_brief": 9, "dogs_side": 10, "dog_voice": 8, "tight_turn": 9, "specific": 9},
    ),
    (
        "1 star for arriving, 5 stars for leaving: smells of other dogs, brings paper I can't eat, not one treat — but I bark, he drops the mail and flees. 327 days, 327 wins.",
        {"on_brief": 10, "dogs_side": 10, "dog_voice": 10, "tight_turn": 10, "specific": 10},
    ),
]


def score(scores):
    # Weighted by judge order: criterion 1 most important, then 2, 3, 4, 5.
    return (
        scores["on_brief"] * 5
        + scores["dogs_side"] * 4
        + scores["dog_voice"] * 3
        + scores["tight_turn"] * 2
        + scores["specific"] * 1
    )


def pick_winner():
    return max(CANDIDATES, key=lambda c: score(c[1]))[0]


def main():
    text = pick_winner()
    assert 1 <= len(text) <= 200, f"char count {len(text)} outside gate 1-200"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"{len(text)} chars: {text}")


if __name__ == "__main__":
    main()
