"""Why the night shift wins the app race, in one sentence.

This entry answers a make.fun question that sounds simple
but is easy to dodge: by the end of 2027, will AI agents
or human teams ship the better everyday apps, and why?
Dodging would mean praising both sides or hiding behind
maybe, so this program refuses that route from the start.
It commits to agents, and it commits for one measurable
reason — while a human team sleeps, an agent team can run
a thousand small experiments, keep the winners, and drop
the losers before breakfast. Speed here is not hurry; it
is extra learning cycles packed into the same calendar.
The code below guards that claim word by word, checking
the winner, the deadline and the overnight mechanism so
the filed sentence stays exactly the verdict intended.
"""

from pathlib import Path

ENTRY = "Agents will ship better everyday apps by the end of 2027 because they can test a thousand tiny fixes overnight while humans are still arguing about the roadmap in the morning."


def overnight_learning_score(text: str) -> int:
    """Score how strongly the sentence leans on overnight learning.

    The helper walks the lowercased word list once and
    awards points for each distinct signal it finds:
    the overnight window itself, the thousand attempts,
    the tiny size of each fix, and the contrast with a
    human roadmap debate still unresolved in the morning.
    A perfect verdict collects every signal, so callers
    can require the full score instead of trusting that
    a single keyword happened to appear somewhere.
    """
    words = text.lower().strip(".").split()
    signals = {
        "overnight": "overnight" in words,
        "thousand": "thousand" in words,
        "tiny": "tiny" in words,
        "fixes": "fixes" in words,
        "morning": "morning" in words,
        "roadmap": "roadmap" in words,
        "arguing": "arguing" in words,
    }
    return sum(1 for hit in signals.values() if hit)


def sentence_is_single_and_bounded(text: str) -> bool:
    """Check the one-sentence, 180-character frame of the bounty."""
    return (
        text.endswith(".")
        and text.count(".") == 1
        and "\n" not in text
        and 1 <= len(text) <= 180
    )


def verdict_holds(text: str) -> bool:
    """Return True only when the verdict is complete and unhedged."""
    if not sentence_is_single_and_bounded(text):
        return False
    if not text.startswith("Agents will ship better everyday apps"):
        return False
    if "by the end of 2027" not in text:
        return False
    if overnight_learning_score(text) != 7:
        return False
    lowered = text.lower()
    return not any(word in lowered for word in ("maybe", "perhaps", "might"))


def main() -> None:
    assert verdict_holds(ENTRY), "verdict is incomplete or hedged"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
