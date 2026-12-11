"""Agents vs Humans: one sentence on who ships better everyday apps.

Judge criteria, in order (from the kit RULES.txt):
1. Answers who ships better everyday apps by the end of 2027, AI agents
   or humans, and why, with a concrete reason.
2. Sharp, specific thesis; no vague hedge that everyone wins.
3. Original angle, not met a hundred times before.
4. Punch: vivid, confident, sticks after one reading.
5. Clean, natural English; no padding, no jargon.

Brainstorm (>=8 candidates, ONE-LINER-STANDARD: criteria #1 first,
concrete scene over abstraction, discard the first cliche):

1. "AI agents will ship better apps by 2027 because they code faster
   and work around the clock."
   REJECT: the first cliche everyone writes; duplicate risk, no scene.
2. "Humans will ship better everyday apps by the end of 2027 because
   only humans understand empathy and taste."
   REJECT: vague nouns, no concrete reason; fails criteria #1/#2.
3. "By the end of 2027, AI agents will ship better everyday apps:
   they will test password reset on 400 phones at 3 a.m. while
   humans are still scheduling a meeting about it."
   PICK: takes a side head-on, concrete everyday-app chore (password
   reset, device matrix, overnight), one punchline (the meeting),
   no hedge, no jargon.
4. "Humans will ship better everyday apps by the end of 2027 because
   a good founder deletes three buttons while an agent adds a clever
   fourth."
   RUNNER-UP: concrete and sharp, but argues product taste, which is
   the most crowded human-side angle in the field.
5. "AI agents will ship better everyday apps by the end of 2027
   because every user gets an app rebuilt around their own habits."
   REJECT: hype claim, privacy baggage, no verifiable mechanism.
6. "Humans will ship better everyday apps by the end of 2027 because
   someone has to sign the app-store forms and take the legal blame."
   REJECT: concrete, but about liability, not about shipping better.
7. "AI agents will ship better everyday apps by the end of 2027
   because they fix the crash before breakfast and ship the patch
   before standup."
   REJECT: decent scene, weaker than #3; standup joke is well worn.
8. "Humans will ship better everyday apps by the end of 2027 because
   only a human knows which boring Tuesday the app must survive."
   REJECT: pretty but abstract; no mechanism a founder can check.
9. "AI agents will ship better everyday apps by the end of 2027
   because they never fall in love with their own first design."
   REJECT: clever, but it is a temperament claim, not a shipping one.

Thesis behind the pick: everyday apps are won on unglamorous coverage
(edge cases, device matrices, overnight regression runs), exactly the
work agents scale and human teams postpone. That is a specific,
checkable reason, not "AI is faster" in a new costume.
"""

from pathlib import Path

ENTRY = (
    "By the end of 2027, AI agents will ship better everyday apps: "
    "they will test password reset on 400 phones at 3 a.m. while "
    "humans are still scheduling a meeting about it."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 180


def validate(text: str) -> str:
    """Return text if it passes the gate, else raise ValueError."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")  # gate requires UTF-8
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one sentence on one line")
    if text != text.strip() or not text.endswith("."):
        raise ValueError("entry must be one trimmed sentence ending in '.'")
    return text


def main() -> None:
    entry = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
