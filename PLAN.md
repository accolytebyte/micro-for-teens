# Plan v2: "Money, Choices and Markets" - Microeconomics for Teenagers

This version revises v1 (`PLAN_v1.md`) after the LLM Council review (`council/`).
Source: Vishy Pingali's IIM Ahmedabad MBA microeconomics deck (114 slides). The deck is summarised in `source/micro_00` to `micro_08`.
Goal: a teen version that follows the **same general flow** but uses **simpler English**, **more explanation** and **more varied examples**, so the ideas really stick.

---

## 0. What changed from v1 (council outcomes)
| Council finding | Change in v2 |
|---|---|
| v1 counted slides, not minutes; Unit 1 was about 95 minutes of content in a 50-minute slot | Every unit now has a minute budget. Unit 1 is split in two. The course is 12 sessions of 50 minutes and about 100 slides (v1: 9 sessions, 130 slides) |
| "Three examples per concept" clashed with "three bullets per slide" | One **anchor example** goes on the slide. At least 2 more go in a "More examples" box in the speaker notes and the handout. Variety stays, and slides stay clean |
| No learning outcomes | Each unit has 3 "I can" statements. A slide that serves none of them is cut |
| Misconceptions were not planned | Each unit lists the wrong ideas students are likely to hold, and a slide or note answers each one |
| The plan depended on memory files | The source notes are committed in `source/`. Section 9 maps every original slide to its teen unit |
| Graph reading was assumed | A new "How to read an economics graph" lesson comes before the first curve |
| Simplified wording can become false | An accuracy check on every slide against the original, plus a script that recomputes every number table |
| Classroom reality: second-language English, classes of 40 to 60, no projector | Every activity has a paper-and-chalk version. A key-terms list includes a Hindi gloss. Wording is easy to read aloud |
| Self-study learners | Each unit's handout has student-facing explanations and worked answers |
| 13 and 17 year olds are different audiences | A core path for everyone, plus optional "Level up" slides for older or exam-track students |
| Sensitivity | Rules added in Section 6 |
| Scope creep (a new unit, translations, syllabus mapping, web deck) | Rejected for now. Phone-economy items are used only as extra examples |
| One name per idea | Each concept has one main term. A plain-language explanation sits beside it, never a second name |

## 1. Decisions (defaults; the user can change them)
- Audience: ages 13 to 15 (confirmed by the user). Core path aimed at age 14. "Level up" slides are optional challenges for keen students.
- Examples: India first (Rs, local foods, cricket, Indian Railways), with global examples alongside. Currency note on the first slide: "Rs = Indian rupees. Rs 100 is about the price of a cheap meal."
- Format: .pptx with speaker notes, plus a handout (.docx) per unit. Teacher-led first, usable for self-study.
- Time: 12 sessions of 50 minutes.
- Attribution: title slide and README credit "Adapted, with permission, from the microeconomics course by Prof. Vishy Pingali, IIM Ahmedabad". Permission confirmed by the user.

## 2. Design rules
1. **Simple English.** Grade 7 reading level or lower. Sentences under 20 words. Active voice. Easy to read aloud.
2. **One idea per slide.** A title phrased as a question or claim. At most 3 bullets of 15 words or fewer. One visual.
3. **One main term per idea.** Introduced in a "Key word" box with a plain definition and a Hindi gloss in the glossary.
4. **Story first, term second.** Show the situation. Ask students to guess. Then name the idea.
5. **Anchor plus more.** One anchor example on the slide. At least 2 contrast examples from other areas of life (food, phones/apps, sport/games, fashion, school, family, travel) in the notes and handout.
6. **Small round numbers.** Only + - x /. Any algebra goes on "Level up" slides.
7. **Activity at least every 15 minutes.** Each activity has a paper version.
8. **Every unit ends with:**
   - a recap of 3 points;
   - 3 quick-check questions that use a **new situation** (testing transfer, not recall), plus 1 question that revisits an earlier unit;
   - "Spot it this week".
9. **Speaker notes on every slide**, containing:
   - a one-line **Takeaway** a non-economist teacher can say with confidence;
   - what to say;
   - likely wrong answers;
   - More examples;
   - timing.
10. **Tone.** Respect the reader: no baby talk. Friendly labels are used once, as a bridge to the real term. Example: "Economists call this *utility*, think of it as satisfaction points."

## 3. Running threads (keep the course connected)
- **Our Pizza Stall** (based on Pingali's Pizzeria): the core example in Units 2 to 4. It returns lightly in later units:
  - Unit 5: a price war with the stall next door;
  - Unit 6: smoke from the oven bothers the neighbours;
  - Unit 7: customers doubt the "fresh every day" claim.
- **The class price survey** (Unit 1A): students' own demand data. It is reused for price sensitivity (1B), surplus (3) and student-discount pricing (4B).
- **The peacock mystery:** a teaser in Unit 0, solved in Unit 7, and a callback in Unit 8.
- **The four puzzles:** introduced in Unit 0 and solved in Unit 8.

## 4. The four opening puzzles (teen versions of the original four)
Each puzzle states what students expect and what really happens.
| Original | Teen puzzle | Likely student guess | Real answer (Unit) |
|---|---|---|---|
| Airfare fell from Rs 8,500 to Rs 3,000 | Why is the same seat on the same flight or train cheaper if you book early and dearer at the last minute? | "Prices just go up over time" | Charging by time and how much people care about price; low extra cost per seat (2, 4B) |
| Rs 7/min call rates | Why did mobile data in India go from costly to among the cheapest in the world within a few years? | "Technology got cheaper" | Partly true. The big push was a new competitor entering and a price war (3, 5). Use a sourced fact or label the example general |
| Famotidine Rs 10 to < Rs 3/strip vs Rs 500 tablets | Why can one medicine cost Rs 3 and another Rs 500, when both are small pills? | "The expensive one is better" | Patents give a time-limited monopoly. Generics compete the price down (4A) |
| Microsoft bundling IE | Why do companies sell things as a pack (combo meals, app bundles, phone + apps already loaded), and when is that unfair? | "Packs are always a deal" | Bundling evens out what people are willing to pay. Tying can lock out rivals (4B) |

## 5. Session plan, outcomes, misconceptions
About 100 slides in total. Minutes include activities.

**Session 1: Unit 0, Welcome + How to Read a Graph (8 slides)**
- **I can:**
  - say what economics studies (choices when things are scarce);
  - name the two golden rules;
  - read a graph with price on the vertical axis.
- **Wrong ideas:**
  - "Economics is about money only."
  - "Graphs go left to right in time."
- **Content:**
  - scarcity: time, money, things (anchor: a Saturday with 5 free hours);
  - the four puzzles;
  - the peacock teaser;
  - golden rules: (1) change one thing at a time, (2) compare what you give up with what you get;
  - graph lesson: plot 4 points from a mango price table; moving along the line vs moving the whole line.

**Session 2: Unit 1A, Wants and Demand (14 slides, budget below)**
- **I can:**
  - explain why the 5th serving is worth less than the 1st;
  - use the golden rule to decide how many to buy;
  - draw a demand curve from survey data.
- **Wrong ideas:**
  - "If I like something, I always want more."
  - "Demand means how much people want, with no price involved."

**Session 3: Unit 1B, Supply, Market Price and Price Sensitivity (14 slides)**
- **I can:**
  - explain why sellers offer more at higher prices;
  - find the market price and spot a shortage or surplus;
  - say whether a product's buyers are price-sensitive and why.
- **Wrong ideas:**
  - "Sellers just pick any price they like."
  - "Price change means demand changed" (a move along the curve vs a shift of the curve).
- **Anchors:**
  - supply: mango season;
  - shortage: new console launch;
  - price sensitivity: salt vs sneakers;
  - substitutes and complements: tea and biscuits;
  - network effects: WhatsApp.
- **Level up:** the elasticity formula; the Rs 50 bag that must be fake.

**Session 4: Unit 2A, Let's Start a Business (9 slides)**
- **I can:**
  - tell short run from long run by what is fixed (not by clock time);
  - compare average and extra output (cricket run rate);
  - explain "too many cooks".
- **Anchor:** Our Pizza Stall.
- **More examples:** football goals per match, class test average.

**Session 5: Unit 2B, Costs and Smart Decisions (10 slides)**
- **I can:**
  - sort costs into fixed and variable;
  - decide if the stall should open on a rainy day;
  - ignore sunk costs and count opportunity costs;
  - explain why big firms can be cheaper.
- **Wrong ideas:**
  - "I paid already, so I must finish it."
  - "Free time costs nothing."
- **Sensitivity:** opportunity cost uses the student's own Saturday, not family choices.
- **Level up:** natural monopoly (one water pipe network).

**Session 6: Unit 3, Markets and Fairness (10 slides)**
- **I can:**
  - explain consumer surplus and producer surplus using our survey;
  - say why, in a market with many sellers, price ends up near the cost of one more unit;
  - list who gains and who loses from a price cap or price floor.
- **Wrong ideas:**
  - "Price = cost + whatever profit the seller wants."
  - "If profits fall to zero, Ram Bhai is unpaid." (Answer: normal pay for his time is already counted as a cost. "Zero profit" means no extra profit.)
- **Policy topics** (ticket caps, rent control, minimum wage, MSP, tariffs) use a fixed format: what it does, one argument for, one against, no verdict.

**Session 7: Unit 4A, The Only Shop in Town (8 slides)**
- **I can:**
  - say where monopolies come from;
  - show with a table why a monopoly sells less at a higher price;
  - argue both sides of medicine patents.
- **Wrong idea:** "A monopoly can charge any price." (Raise it too far and nobody buys.)

**Session 8: Unit 4B, How Companies Sort You: Clever Pricing (10 slides)**
- **I can:**
  - spot student discounts, early-bird pricing and buy-more-save-more as ways of charging people differently;
  - explain entry fee + ride price;
  - use a table to show when a bundle earns more.
- **Anchors:** student discount; amusement park; music + video app bundle; burger-fries combo.
- **More examples (phone economy):** free-to-play games, subscriptions, "if it's free, you may be the product".

**Session 9: Unit 5, Games People Play (9 slides)**
- **I can:**
  - explain a prisoners' dilemma;
  - explain why people cooperate when they will meet again;
  - list what keeps a cartel together.
- **Activity:** the grade game, played with paper slips. Pretend points only; **never real marks**. 20 minutes.
- **Anchors:** cola advertising (labelled hypothetical); cigarette ad ban (real, sourced); console price war (simplified).
- **Level up:** the "future matters" inequality.

**Session 10: Unit 6, Side Effects (8 slides)**
- **I can:**
  - give examples of good and bad side effects;
  - explain why the market gets the amount wrong;
  - compare a tax, a limit and a deal.
- **Activities:**
  - Warm-up: siblings sharing a room (music vs study), as a Coase bargain.
  - The pond table with the original numbers.
- **Anchors:** vaccines; smoke; London charge vs Singapore limit; plastic bag fee.

**Session 11: Unit 7, Who Knows More? (9 slides)**
- **I can:**
  - explain why a second-hand phone market can fill with bad phones;
  - say what makes a signal believable;
  - solve the peacock mystery.
- **Wrong idea:** "Any claim is a signal." (Only claims that are costly to fake count.)
- **Anchors:** used phones; certificates and sports trials; warranties; Prius vs Civic Hybrid.
- **Level up:** the education-signal numbers (2.5 < y < 5).

**Session 12: Unit 8, Think Like an Economist (6 slides + project)**
- The seven big ideas.
- Solve the four puzzles.
- Mixed review quiz across all units.
- Project: an "Economics around me" poster or a 1-minute video.

### Unit 1A minute budget (the council's first action; the template for all units)
| Min | Slide(s) | What happens | Example (anchor / more) |
|---|---|---|---|
| 0-3 | 1 | Hook: "Is the 5th pani puri as good as the 1st?" Hands up | pani puri / pizza slices, ice-cream scoops |
| 3-6 | 2 | Key word: utility (satisfaction points) | - |
| 6-11 | 3 | Build the pizza table together (100, 90, 70, 60...) | pizza / chocolates, game levels |
| 11-17 | - | Activity: students fill a table for their own favourite snack (paper) | own snack |
| 17-21 | 4-5 | Can the 9th slice make you sadder? Willingness to pay falls | 9th slice / 10th episode in a row, 6th hour of gaming |
| 21-25 | 6-7 | Golden rule: buy while it is worth more than the price (Rs 50 example) | coconuts / bus vs auto ride |
| 25-35 | 8-9 | Activity: class price survey (hands up at Rs 20/40/60/80). Tally on the board, plot the demand curve | school-fest pizza slice |
| 35-38 | 10 | Why demand slopes down: buy more + new buyers join | mangoes in season / sale days |
| 38-42 | 11-12 | Change one thing at a time; the rabbit hole story | cement-to-Burkina-Faso story / weather vs price of umbrellas |
| 42-44 | 13 | Exception (Level up): a Rs 600 "designer" bag | fake luxury / too-cheap medicine |
| 44-48 | 14 | Quick check: 3 new-situation questions | - |
| 48-50 | 14 | Recap + Spot it this week | - |
The v1 Unit 1 content added supply, equilibrium, shifts, price sensitivity, substitutes, network effects and a sorting game. That was about 45 more minutes, which confirms the split.

## 6. Sensitivity and accuracy rules
- **Grade game:** pretend points only.
- **Family choices:** no examples that criticise family choices (college, instruments).
- **Affordability:** a free or low-cost example sits beside every paid one (park vs concert, cricket in the street vs a gym).
- **Policy topics:** one claim per side, no verdict.
- **Real companies:**
  - a cited fact in the notes, or the example is clearly labelled "imagine";
  - no brand logos;
  - images from free-licence sources or drawn by us, each with its source recorded in `assets/CREDITS.md`.
- **Health:** smoking appears only as the ad-ban case.
- **Accuracy:** each slide's claim is checked against the matching original idea (`source/`). Simplifications must stay true. Example: "In a market with many sellers, price ends up near the cost of one more unit."

## 7. Deliverables
1. 12 session decks (.pptx) with speaker notes, plus one combined deck.
2. 12 student handouts (.docx), each with:
   - key words;
   - explanations;
   - more examples;
   - practice questions and worked answers (for self-study).
3. Teacher guide: session timings, paper versions of activities, answer keys, misconceptions.
4. Glossary of about 50 terms with plain definitions and a Hindi gloss, generated from the "Key word" boxes.

## 8. Build pipeline (AI agent, in the repo)
```
source/        original deck notes (committed)
content/       one markdown file per session (single source of truth)
diagrams/      make_all.py -> PNG diagrams (one consistent style)
assets/        images + CREDITS.md
build/         build.py -> decks, handouts, glossary
checks/        check_text.py (reading level, bullet/word limits, notes present)
               check_numbers.py (recomputes every table; asserts the lesson holds)
               render.sh (pptx -> PDF -> PNG via LibreOffice; overflow review)
dist/          generated outputs
```
**Slide schema (markdown):**
```
## Slide 1A-08
Title: What would you pay for one slice?
Type: activity            # concept | activity | check | recap | levelup
Minutes: 5
Bullets:
- Raise your hand if you would pay Rs 80.
- Now Rs 60, Rs 40, Rs 20.
- We count hands on the board.
Visual: diagram:demand_from_survey
KeyWord: Demand | How much people will buy at each price
Notes:
Takeaway: Lower price, more buyers.
Say: ...
Wrong answers: ...
More examples: cinema tickets at different prices; bus vs auto
Paper version: tally on the board
```
**Diagrams (about 16):**
- graph-reading basics
- happiness-points table chart
- demand from survey
- supply
- market price, shortage and surplus
- shift vs move
- price-sensitive vs not
- average vs extra output
- cost table chart
- consumer and producer surplus
- price cap and price floor
- monopoly vs competition
- price-discrimination segments
- payoff grids (styled tables)
- side-effect gap
- lemons spiral

**Checks that must pass before a commit:**
- reading level at or below grade 7 for core slides;
- at most 3 bullets per slide, each 15 words or fewer;
- notes present, including a Takeaway;
- minutes per session between 45 and 50;
- number checks pass;
- no text overflow in the rendered PNGs.

**Order of work:**
1. Design one slide template and the diagram style, and show samples.
2. Build the pipeline: schema, `build.py`, checks.
3. Build Sessions 1 and 2 (Unit 0, Unit 1A) and self-check them.
4. **Pause for the user to try them with 3 to 5 real teens.** Feedback goes into the template.
5. Build the remaining sessions. Commit and push after each one.
6. Write the teacher guide, the glossary and the combined deck.

## 9. Original-to-teen slide map
| Original slides | Teen session |
|---|---|
| 1-2 (title, four puzzles) | S1 |
| 3-8 (utility, coconut table, demand, PNG regression) | S2 (the survey replaces the regression) |
| 9-18 (supply, market, shifts, elasticity, cross/income elasticity, network effects) | S3 |
| 19-24 (pizzeria, production, AP/MP, cricket) | S4 |
| 25-37 (costs, shutdown, sunk/fixed/opportunity, scale, scope, natural monopoly) | S5 |
| 38-51 (surplus, market types, Ram Bhai, floors/ceilings, trade, MSP) | S6 |
| 52-59 (monopoly, MR, DWL, patents) | S7 |
| 60-74 (price discrimination, two-part tariff, bundling, Microsoft/App Store) | S8 |
| 75-83 (game theory, ad ban, repeated games, Sony/Xbox, cartels, collusion) | S9 |
| 84-94 (externalities, LoJack, fixes, Coase) | S10 |
| 95-111 (peacocks, lemons, adverse selection, signalling, Prius) | S11 |
| 112-114 (why MBA, logo) | S12 (replaced by "why economics", project) |

## 10. Open items for the user
- Create the GitHub repo and attach it to the session. Creating repos is blocked from this session.
- Confirm or change the defaults in Section 1.
- Confirm whether permission from Prof. Pingali / IIMA is needed for your intended use.
