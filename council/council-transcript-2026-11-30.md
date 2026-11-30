# LLM Council Transcript: Teen Microeconomics Plan v1
Date: 2026-11-30

## Original user request
"Make a version of this presentation on microeconomics and associated topics, in the same general flow, for teenagers. Think hard, create a plan, review it with the LLM council and then update the plan again. Teenagers will need a more variety of examples, more explanations and simpler English overall to ensure they imbibe the information."

## Framed question
Critique and improve PLAN.md (v1): a 9-unit, ~130-slide teen (13-17) version of Vishy Pingali's 114-slide IIMA MBA microeconomics deck. Same general flow; simpler English; more examples and explanations. India-rooted plus global examples; teacher-led; pptx from markdown via python-pptx; handouts, teacher guide, glossary. Critique pedagogy, scope, examples, sequencing, sensitivity, deliverables and build approach.

## Anonymization mapping (revealed)
A = The Outsider, B = The Executor, C = The Contrarian, D = The Expansionist, E = The First Principles Thinker

## Advisor responses (anonymized letters as reviewed)

**Response A:**
The plan assumes knowledge that the builder, the teacher and the students don't have.
1. It isn't self-contained. It rests on "memory files micro_00 to micro_08". Rows like "Burkina Faso story", "PNG regression", "Ram Bhai", "LoJack", "Coase pond", "Spence", "widow bird", "Prius vs Civic Hybrid", "delta algebra" and "grade game" mean nothing without those files. Fix: appendix with each original story in 2-3 sentences, its numbers, and the one lesson.
2. Some teen puzzles aren't puzzles to a teen. "Why does your phone come with apps you cannot delete" only feels strange if you know the Microsoft antitrust case. Every puzzle must break something the student already expects. Write the student's likely guess and the real answer next to each puzzle.
3. Counter-intuitive ideas get no warning. "Price = cost of one more cup" and "profits vanish" will sound wrong; "Then why does Ram Bhai stay open?" is never answered. "Short run vs long run" will be heard as clock time. Add a "what students will wrongly think" line per concept in the plan.
4. Two names per idea doubles the load ("bargain feeling" then "consumer surplus"). Pick one main term, use it consistently.
5. Hidden jargon remains: MSP, scalpers, matinee, surge pricing, tariff, cartel, Rs. Note on currency for global readers.
6. Unit 1 is too full. Split it in two.
7. Non-economist teachers need a one-sentence takeaway per slide.
Test the pilot by having a real 13-year-old read Unit 1 and explain it back.

**Response B:**
The plan describes the content well, but an agent could not start from it on Monday.
1. The source is not in the build. Commit source/notes_by_slide.md mapping each original slide's idea to its teen unit.
2. Open questions stall the start. Answer with defaults now (13-17, India first + global, .pptx, 9 x 50 min). Replace "pilot for your review" with a self-check gate: build Unit 1, render, check, carry on.
3. Define the markdown schema (## Slide, Title:, max 3 bullets, Diagram:, Notes:) with one complete example before content.
4. Runnable quality checks: textstat grade <= 7, max 3 bullets, bullets <= 20 words, non-empty notes, render pptx to PNG via LibreOffice to catch overflow.
5. One source generates per-unit decks, combined deck, handouts, glossary (auto-collected "Word of the day").
6. List ~15 named diagrams; build them first in diagrams/make_all.py.
7. Commit and push after each unit.
First action: schema, source map and build.py, then Unit 1.

**Response C:**
Fatal flaw: the plan counts slides when it should count minutes. Unit 1 crams utility, demand, survey, supply, equilibrium, shifts, elasticity, substitutes, network effects and a game into one session, plus an activity every 10 minutes. The grade game alone takes 20 minutes. Fix: minute estimate per slide; split Unit 1; expect 12-14 sessions, not 9.
The rules contradict: "three examples per concept" and "more explanation" vs "one idea, three bullets" at 130 slides. Fix: one anchor example on the slide, others in notes or handout.
13-17 is two audiences. Core path plus marked "Level up" slides.
Pilot is set up to fail: most overloaded unit, reviewed by the user not teens. Test on 3-5 real teens.
Sensitivity: "real cost of college" and "an instrument you dislike" pit teens against parents' choices; grade game must never touch real marks; MSP, minimum wage, rent control, tariffs are politically loaded: fixed format of one claim per side with evidence, no verdict; poorer teens excluded by paid apps, concerts, gyms.
Missing: permission/attribution from Pingali and IIMA; image sources and licensing; misconception list per unit; spaced review of earlier units; answer Section 7 before build.
Build risk: default python-pptx/matplotlib looks like a spreadsheet; design a polished template and diagram styles first.

**Response D:**
The plan treats this as a conversion job; it could be a whole course product.
1. Make Our Pizza Stall the backbone of every unit: monopoly supplier (U4), price war with the stall next door (U5), smoke annoys neighbours (U6), customers doubt "fresh daily" (U7). Run a real stall at the school fest priced with students' own demand data.
2. Reuse the class survey data in every unit (price sensitivity, surplus, student-discount pricing).
3. Add the teen economy: loot boxes, free-to-play, subscriptions hard to cancel, influencer sponsorships as signals, "if it's free, you are the product", attention as scarce resource. A unit "The Economics of Your Phone".
4. Build once, publish to many: pptx, web deck with sliders, handouts, Hindi/regional versions. Keep text and numbers separate from layout.
5. Map to CBSE 11/12, IGCSE, IB, AP Micro.
6. 10-question pre-test and post-test.
7. "Ask an AI tutor" prompts for self-study.

**Response E:**
The plan answers "how do we shrink an MBA deck?" The real question is "what should a 15-year-old be able to do differently after nine hours?" No learning outcomes.
1. Write 3 "I can" statements per unit plus 2-3 real misconceptions; every slide serves an outcome or is cut.
2. The original flow is a manager's flow. Keep idea order but tell each unit from the teen's seat: buyer, stall owner, citizen. Cut Unit 4 to ~14 slides; price discrimination as "how companies sort you".
3. "Three examples per concept" is a trap: each new setting adds load. One anchor (Pizza Stall through all units) plus one contrast case; spend saved time on practice.
4. Activities are the course; slides are props. Plan around the grade game, survey, stall, fest pricing first.
5. Maths doesn't fit: 130 slides + activity every 10 min in 9 x 50 min gives under 4 min per slide. Aim for ~90 slides.
6. Test transfer, not recall: quick checks use new situations.
7. Pilot with real teens. Markdown-to-pptx is fine.

## Peer reviews
**Reviewer 1 (build feasibility angle):** Strongest B (only directly actionable: defaults, schema, runnable checks, single source). Biggest blind spot D (scope explosion, never asks what can be finished). All missed: a script that recomputes every numeric table (pizza MU, MR, bundling, payoff matrices, Coase pond) to confirm the lesson still holds after teen rewrites; realistic finish line per session (pipeline plus Units 0-1 first).

**Reviewer 2 (teacher angle):** Strongest C (plans in minutes; rule clash; two audiences; classroom risks). Blind spot D (adds scope to an overloaded plan). All missed: English as a second language (bilingual key-terms list, read-aloud wording); class sizes of 40-60 and no projector or devices (paper versions of polls); graph-reading lesson before first demand curve; teacher prep time per unit.

**Reviewer 3 (user-requirement angle):** Strongest C (one anchor on slide, other examples in notes/handouts preserves the requested variety). E's one-anchor-plus-one-contrast and "teen's seat" reframe risk violating "more variety" and "same flow". Blind spot D (breaks same flow); B lesser (build only). All missed: graph literacy; correctness of simplified wording checked slide by slide against the original.

**Reviewer 4 (accuracy angle):** Strongest C (arithmetic, contradiction, risk list); E second. Blind spot D; B narrow. All missed: accuracy after simplification ("price = cost of one more cup" only in perfect competition; "profits vanish" means economic profit; cheap data was a competition shock); real firm claims (Domino's, Amazon, telecoms, cement cartel) need sources or should be hypothetical.

**Reviewer 5 (15-year-old learner angle):** Strongest E (outcomes, transfer, teen's seat). Blind spot B (readability score is not understanding). All missed: graph reading (price on vertical axis feels backwards; shift vs movement); self-study needs a student-facing explainer layer and answer feedback, not teacher notes; tone across ages ("happiness points" may feel childish to 17-year-olds).

## Chairman synthesis

### Where the Council Agrees
- The plan is overloaded: 130 slides plus an activity every 10 minutes in 9 x 50 min leaves under 4 minutes per slide. Unit 1 (utility, demand, survey, supply, equilibrium, shifts, elasticity, substitutes, network effects, game) is the worst case. Split it.
- Misconceptions must be planned per concept ("short run" as clock time; "profits vanish" while Ram Bhai stays open).
- The plan is not self-contained; commit a source map of the original slides to the repo.
- Pilot with real teens, not only the user.
- D's expansion is a trap (every reviewer flagged it).

### Where the Council Clashes
- Number of examples: E wants one anchor plus one contrast; the user asked for more variety. Adopt C: one anchor on the slide, two or more in notes and handouts.
- Same flow vs teen's seat: use teen framing, but the order of ideas is fixed.
- Session count: plan in minutes and let the count follow; expect about 11-12 sessions.
- Build first vs teach first: outcomes and minute budget go into the plan first, then schema and build.

### Blind Spots the Council Caught
- Accuracy after simplification; check each slide against the original.
- Number-check script recomputing every table.
- Graph-reading lesson before the first demand curve.
- ESL learners, classes of 40-60, no projector: paper versions and bilingual key terms.
- Self-study layer with student explanations and answer feedback.
- Tone for 17-year-olds; optional Level up slides.
- Sensitive topics: one claim per side with evidence; grade game never touches real marks; real company claims sourced or labelled hypothetical.
- Attribution to Pingali and IIMA; permission if shared.

### The Recommendation
Rewrite as v2. Keep the original order of ideas, the four puzzles and the peacock thread. Split Unit 1 into "Wants and Demand" and "Supply and Price". Each unit: minute budget, 3 "I can" statements, likely wrong ideas. One anchor example on slide, two or more in notes/handout. Pizza Stall as the thread from Unit 2 to 4, returning lightly in 5-7. Use D's phone-economy items as extra examples only. Drop curriculum mapping, translations and web deck for now. Default the open questions. Adopt B's pipeline (source map, schema, readability and layout checks, number-check script, PNG render, single source, designed template first). Build and self-check Units 0 and 1, then hand to the user to test with 3-5 real teens.

### The One Thing to Do First
Write the minute-by-minute budget for Unit 1 as it stands; it proves the overload, forces the split, and becomes the template.
