# Money, Choices and Markets: Microeconomics for Teenagers (ages 13 to 15)

A 12-session course (about 50 minutes each), adapted, with permission, from the microeconomics course by Prof. Vishy Pingali, IIM Ahmedabad. It follows the same flow as the original MBA deck, in simpler English, with more examples and explanations.

## What to use (in `dist/`)
| File | For |
|---|---|
| `decks/S01_...pptx` to `S12_...pptx` | One deck per session, with speaker notes on every slide |
| `slideshows/*.ppsx` | The same decks, set to open straight into slide show (double-click to present) |
| `pdf/*.pdf` | Every deck as PDF, for viewing on phones, tablets or any computer |
| `Money_Choices_Markets_View_Pack.zip` | All of the above in one download |
| `Money_Choices_Markets_ALL_SESSIONS.pptx` | All 145 slides in one file |
| `handouts/S01_handout.docx` to `S12_handout.docx` | Student handouts: goals, key words (with Hindi), ideas, examples, common mistakes, practice questions and answers |
| `Teacher_Guide.docx` | Minute-by-minute plans, wrong ideas to expect, paper versions of activities, answer keys |
| `Glossary.docx` / `Glossary.md` | 64 terms in plain English, with Hindi words |
| `IGCSE_Bridge.docx` / `.md` | Links each session to Cambridge IGCSE 0455 / O Level 2281, with the extra topics and exam-style questions |

## Sessions
1. Welcome to Economics (and how to read a graph)
2. Wants and Demand
3. Supply, Market Price and Price Sensitivity
4. Let's Start a Business: Our Pizza Stall
5. Costs and Smart Decisions
6. Markets and Fairness
7. The Only Shop in Town (monopoly)
8. How Companies Sort You: Clever Pricing
9. Games People Play: Strategy
10. Side Effects: When Others Pay or Gain
11. Who Knows More? Hidden Information
12. Think Like an Economist

## Speaker-note fields
TAKEAWAY (one line to say with confidence), SAY (script), WATCH FOR (common wrong ideas), MORE EXAMPLES, PAPER VERSION (no projector needed), ANSWERS.

## How it is built
- `content/sNN.md`: the single source of truth for each session (format described in `build/parse.py`). `content/glossary.md` holds the Hindi words and extra glossary terms.
- `diagrams/make_all.py`: draws all diagrams.
- `build/build.py`: makes decks, handouts, teacher guide and glossary.
- `checks/check_numbers.py`: recomputes every number table and checks the lesson still holds.
- `checks/check_text.py`: reading level, at most 3 bullets per slide, bullet length, notes present, 45 to 50 minutes per session.
- `checks/render.sh`: renders decks to PNG with LibreOffice for visual review.

Run everything with `./make.sh` (add `--render` for PNGs). Requires `python-pptx`, `python-docx`, `matplotlib`, and LibreOffice for rendering.

## Project history
- `source/`: analysis notes on the original 114-slide deck
- `PLAN_v1.md`, `PLAN.md`: first plan and the plan revised after review
- `council/`: the LLM Council review (HTML report and transcript)

## Review (November 2026)
- `review/`: reviews by a 13-year-old student persona, a microeconomics professor and a Cambridge IGCSE teacher, the council brief, and `EDIT_LOG.md` (what changed)
- `reports/Teen economics deck resonance.md`: research report on Cambridge expectations, teen pedagogy and current examples, with `research_notes/`
- `council/review2/`: council transcript and verdict on which edits to make
