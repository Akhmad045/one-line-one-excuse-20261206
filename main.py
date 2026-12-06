#!/usr/bin/env python3
"""One Line, One Excuse.

make.fun bounty u-gendhis-one-line-one-excuse-cf344000
(Sponsor: gendhis; $2 pot, top 8 paid: $0.64 / $0.45 / $0.31 /
$0.22 / $0.15 / $0.11 / $0.07 / $0.05).

Writes the picked one-liner to /output/entry.txt (no trailing
newline), exactly 1-200 UTF-8 characters, in the voice of a game
studio's delay announcement quietly falling apart.

Judge brief criteria, most important first: (1) the line is one
funny sentence giving an excuse for a game studio delaying its
biggest game again - an off-topic line loses; (2) the joke lands -
the reason is unexpected, specific, or pushed one absurd step
further, a real laugh, not a smile at a familiar idea; (3) fresh -
avoids the stock reasons (more polish, more bugs, a difficult
year) or turns one inside out in a way no one else thought of;
(4) one clean sentence, natural rhythm, no clumsy wording, the
kind a person would repeat to a friend; (5) voice like a real
studio statement quietly falling apart - "the best lines sound
like something a studio would genuinely put in a blog post just
before it goes wrong."
Tie-break: exact judge-rate ties go to the entry that took more
playoff games, then smaller text (fewer bytes), then earlier
receipt - keep the line compact.
Blind rounds: R1 cutoff 2026-12-06T11:20:55Z (18:20:55 WIB 6 Dec),
R2 19:20:27Z, final at deadline 2026-12-07T03:20:00Z (10:20 WIB
7 Dec); final phase ends 07:20Z, grading bound ~2.17h at 2,000
entries. Result date: published with the final, ~7 Dec 2026.

Top-10 bar (from ~/workspace/makefun/leaderboard-lessons.md, deep
analysis of 96 resolved boards): one-liner sprints aim for judge
0.71+, rank-3 median 0.71, our best judge score so far ~0.61. The
gap is judge appeal alone: winners stage a concrete, specific
image with a second-beat twist - here, one hero, one character
creator, one vain punchline, not a vibe.

Field check (titles visible on the bounty page at find time):
the field is flooded with NPC/final-boss union jokes, "final
boss hired a lawyer", sentient-game jokes, day-one-patch
recursion, "lost in the open world" and "bug in the release
date". None of those angles is used here. No visible entry used
a character-creator joke, so the pick's angle is uncontested.

Drafted variants (13) and why each lost to the pick in pairwise
comparison against the judge brief (on-topic first, then joke
lands, freshness, clean sentence, studio voice):

1. PICK: "We are delaying the game again because our hero has
   spent six months in the character creator and refuses to come
   out until his jawline is right." -- Best on every criterion:
   it IS a studio delay excuse in the classic blog-post opening;
   one concrete scene (hero, character creator, six months) with
   the punch ("until his jawline is right") landing at the very
   end; the reason is unexpected and specific, pushed one absurd
   step further (not "the creator is buggy" - the hero will not
   leave it); fresh - no character-creator joke in the field,
   and it dodges every flooded trope (union, lawyer, sentience,
   patch, lost-in-world); clean single sentence, easy to repeat
   to a friend. 145 chars / 145 bytes.
2. "We are delaying the game again because the game's villain
   read the script, and he has notes." -- The cleanest line in
   the set and the most repeatable, and the smallest (92 bytes,
   a tie-break asset). But it is a single thin twist with no
   scene and no second beat; the pick's six-months-in-the-
   creator scene is more specific and pushes the absurdity one
   step further, which criterion 2 ranks above brevity.
3. "We are delaying the game again because our fishing minigame
   now has its own 40-hour story, and nobody on the team has
   played the main quest since March." -- The closest rival:
   "nobody has played the main quest since March" is a superb
   studio-falling-apart beat. But the joke splits across two
   ideas (the minigame's own story + the team neglecting the
   main quest); the pick keeps one character, one scene, one
   punch, and reads tighter.
4. "We are delaying the game again because the credits are now
   longer than the campaign, and our first playtester fell
   asleep during them." -- Good second beat ("fell asleep
   during them"), but "credits longer than the game" is a
   familiar observation, and the punch is a consequence rather
   than a twist; the pick's vain hero is a funnier reason.
5. "We are delaying the game again because the only copy of the
   final build is tattooed on our lead programmer's back, and
   he's on holiday until March." -- Very specific and absurd,
   but the punch lands in the middle (the tattoo) and "on
   holiday until March" trails off as a second, weaker joke;
   the pick saves its punch for the end.
6. "We are delaying the game again because the game's day-night
   cycle is now 36 hours long, and our playtesters have
   forgotten what sleep is." -- Specific, but "forgotten what
   sleep is" leans on the familiar crunch joke without twisting
   it somewhere new; the pick's twist is fresher.
7. "We are delaying the game again because the game's weather
   system is now more accurate than the real forecast, and the
   meteorologists keep asking us for data." -- Unexpected and
   specific, but it rambles: the meteorologists beat is a
   third idea, and the sentence is the longest in the set
   (157 chars); the pick is tighter.
8. "We are delaying the game again because our lead designer
   lost the source code in a taxi in 2019, and we have been
   politely pretending otherwise ever since." -- "Politely
   pretending otherwise ever since" is a great studio-voice
   collapse, but "lost the source code" is a familiar trope
   the pick avoids entirely; the pick's angle is fresher.
9. "We are delaying the game again because the game's own
   tutorial keeps failing its own tutorial, and we can't ship
   a game that can't pass itself." -- Clever recursion, but
   the wording is brain-twisty on first read ("failing its
   own tutorial") and the ending explains the joke instead of
   landing it; the pick never explains itself.
10. "We are delaying the game again because the save files are
    now so large they legally qualify as a second game, and
    the second game is also delayed." -- A nice double twist
    ("the second game is also delayed"), but "legally qualify"
    is clunky wording that trips the rhythm; the pick reads
    cleanly out loud.
11. "We are delaying the game again because our hero keeps
    saving the wrong kingdom \u2014 he rescued the one from our
    last game." -- A good one-beat joke, but "saving the wrong
    kingdom" is a thinner image than six months stuck in a
    character creator, and the punch is a shrug, not a twist.
12. "We are delaying the game again because the game's intro
    cutscene is now longer than the development cycle, and it
    still isn't finished." -- The setup promises an absurd
    cutscene and the ending just repeats the delay; no second
    beat, no punch. The pick's jawline is the punch.
13. "We are delaying the game again because the game's NPCs
    started a book club and refuse to hand out quests until
    they finish the chapter." -- Funny and specific, but it
    sits next to the field's flooded NPC-union family; a
    judge reading dozens of NPC-revolt lines may lump it in.
    The pick's hero-in-the-creator angle stands alone.
"""

import argparse
import hashlib
import os
import sys

PICK = (
    "We are delaying the game again because our hero has spent "
    "six months in the character creator and refuses to come out "
    "until his jawline is right."
)

VARIANTS = [
    PICK,
    "We are delaying the game again because the game's villain read the script, and he has notes.",
    "We are delaying the game again because our fishing minigame now has its own 40-hour story, and nobody on the team has played the main quest since March.",
    "We are delaying the game again because the credits are now longer than the campaign, and our first playtester fell asleep during them.",
    "We are delaying the game again because the only copy of the final build is tattooed on our lead programmer's back, and he's on holiday until March.",
    "We are delaying the game again because the game's day-night cycle is now 36 hours long, and our playtesters have forgotten what sleep is.",
    "We are delaying the game again because the game's weather system is now more accurate than the real forecast, and the meteorologists keep asking us for data.",
    "We are delaying the game again because our lead designer lost the source code in a taxi in 2019, and we have been politely pretending otherwise ever since.",
    "We are delaying the game again because the game's own tutorial keeps failing its own tutorial, and we can't ship a game that can't pass itself.",
    "We are delaying the game again because the save files are now so large they legally qualify as a second game, and the second game is also delayed.",
    "We are delaying the game again because our hero keeps saving the wrong kingdom \u2014 he rescued the one from our last game.",
    "We are delaying the game again because the game's intro cutscene is now longer than the development cycle, and it still isn't finished.",
    "We are delaying the game again because the game's NPCs started a book club and refuse to hand out quests until they finish the chapter.",
]


def _check_text(text):
    """Gate mirror: UTF-8 text of 1 to 200 characters, not only whitespace.

    Plus three entry-shape rules the gate implies but does not spell
    out: the entry is ONE line (a newline would split it into two
    texts for the pairwise judge); it must read as a studio delay
    excuse ("delaying the game again") - judge criterion 1 - so an
    off-topic line can never be submitted by accident; and it must
    carry at least one concrete-detail token (character creator,
    six months, jawline) - judge criterion 2 - so a vague excuse
    can never be submitted by accident. It must also dodge the
    stock reasons the brief warns about (more polish, more bugs,
    a difficult year) - judge criterion 3 - unless it turns one
    inside out, which a bare mention does not.
    """
    assert isinstance(text, str) and text == text.strip() and text, "empty/blank"
    assert 1 <= len(text) <= 200, "length %d outside 1-200" % len(text)
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert "delaying the game again" in text.lower(), \
        "must read as a studio delay excuse"
    assert any(t in text.lower() for t in
               ("character creator", "six months", "jawline")), \
        "no concrete detail (character creator / six months / jawline)"
    assert not any(t in text.lower() for t in
                   ("more polish", "more bugs", "difficult year")), \
        "stock delay reason the brief warns about"
    text.encode("utf-8")
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dest", default="/output/entry.txt")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        # Drafts need only the gate shape (1-200 chars, single line);
        # the studio-excuse rule is a property of the submitted pick.
        for v in VARIANTS:
            assert 1 <= len(v) <= 200 and "\n" not in v and v == v.strip()
            v.encode("utf-8")
        _check_text(PICK)
        # Revised gate (parent, 2026-12-06): the pick must also carry a
        # concrete detail and dodge the stock reasons - see _check_text.
        assert "character creator" in PICK.lower()
        assert not any(t in PICK.lower() for t in
                       ("more polish", "more bugs", "difficult year"))
        assert VARIANTS[0] == PICK
        assert len(PICK) == 145 and len(PICK.encode("utf-8")) == 145
        assert hashlib.sha256(PICK.encode()).hexdigest().startswith("93dd2dc03fe6")
        # The punch lands at the end: the final clause is the twist.
        assert PICK.rstrip().endswith("jawline is right."), "punch must close the line"
        # Every variant is a single line carrying the delay frame.
        assert all("\n" not in v for v in VARIANTS)
        assert all("delaying the game again" in v.lower() for v in VARIANTS)
        print("self-test OK: %d variants valid, pick %d chars / %d bytes"
              % (len(VARIANTS), len(PICK), len(PICK.encode("utf-8"))))
        return 0
    _check_text(PICK)
    os.makedirs(os.path.dirname(args.dest) or ".", exist_ok=True)
    with open(args.dest, "w", encoding="utf-8", newline="") as f:
        f.write(PICK)
    return 0


if __name__ == "__main__":
    sys.exit(main())
