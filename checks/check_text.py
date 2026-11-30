"""Text quality gates. Exit code 1 on any failure.

- Core slides (not level-up) per session: Flesch-Kincaid grade of slide text <= 7
- Max 3 bullets per slide, max 16 words per bullet
- Every slide has a Takeaway note; every check slide has an Answer
- Session minutes between 45 and 50
"""
import sys
from pathlib import Path

import re

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "build"))
from parse import load_all  # noqa: E402



def syllables(word):
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    groups = re.findall(r"[aeiouy]+", w)
    n = len(groups)
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1:
        n -= 1
    return max(1, n)


def fk_grade(text):
    """Flesch-Kincaid grade level with a simple vowel-group syllable counter (no downloads needed)."""
    sentences = max(1, len(re.findall(r"[.!?]+", text)))
    words = re.findall(r"[A-Za-z][A-Za-z'-]*|\d[\d,]*", text)
    syl = sum(syllables(w) if w[0].isalpha() else 1 for w in words)
    return 0.39 * len(words) / sentences + 11.8 * syl / max(1, len(words)) - 15.59


MAX_BULLETS, MAX_WORDS, MAX_GRADE = 3, 16, 7.0
fails, report = [], []
for sess in load_all(Path(__file__).resolve().parent.parent / "content"):
    code = sess["code"]
    mins = sum(s["minutes"] for s in sess["slides"])
    if not 45 <= mins <= 50:
        fails.append(f"{code}: {mins:g} minutes (want 45-50)")
    core_text = []
    for i, s in enumerate(sess["slides"], 1):
        where = f"{code} slide {i} '{s.get('title', '')}'"
        if len(s["bullets"]) > MAX_BULLETS:
            fails.append(f"{where}: {len(s['bullets'])} bullets")
        for b in s["bullets"]:
            n = len(b.split())
            if n > MAX_WORDS and s["type"] not in ("check", "activity"):
                fails.append(f"{where}: bullet has {n} words: {b[:50]}...")
        if not s["notes"].get("Takeaway"):
            fails.append(f"{where}: no Takeaway")
        if s["type"] == "check" and not s["notes"].get("Answer"):
            fails.append(f"{where}: check slide without Answer")
        if s["type"] not in ("levelup", "title"):
            core_text += [s.get("title", "")] + s["bullets"]
    text = ". ".join(t.rstrip(".!?") for t in core_text) + "."
    grade = fk_grade(text)
    report.append(f"{code}: {mins:g} min, {len(sess['slides'])} slides, slide-text grade {grade:.1f}")
    if grade > MAX_GRADE:
        fails.append(f"{code}: reading grade {grade:.1f} > {MAX_GRADE}")

# Content-wide rules from the deck review
BANNED = ["original course", "loot box", "fantasy", "betting", "teacher who wrote", "\u2014",
          "furthermore", "moreover", "delve", "crucial", "game-changer"]
root = Path(__file__).resolve().parent.parent / "content"
gloss = (root / "glossary.md").read_text(encoding="utf-8").lower()
for f in sorted(root.glob("s*.md")):
    txt = f.read_text(encoding="utf-8")
    low = txt.lower()
    for w in BANNED:
        if w in low:
            fails.append(f"{f.name}: banned term '{w}'")
    for line in txt.splitlines():
        if line.startswith("KeyWord:"):
            term = line.split(":", 1)[1].split("|")[0].strip().lower()
            if f"| {term} |" not in gloss:
                fails.append(f"{f.name}: KeyWord '{term}' has no Hindi row in glossary.md")
        if line.startswith(("Title:", "- ")) and line.count("!") > 0:
            report.append(f"note {f.name}: exclamation on slide: {line[:60]}")

print("\n".join(report))
if fails:
    print("\nFAILURES:")
    print("\n".join(fails))
    sys.exit(1)
print("\nAll text checks passed.")
