# The text simulation

Asked for by the owner on 29 Nov 2026: "Can we run it without images (some lite version) such that we can
test the underlying assumptions like peacock among domestic animals etc... let another ai check and see how
many sets contain these sort of non sensical or incorrect ones... later lets change the prompt (or let the ai
fix the data we have so far), and re-run to see how accurate the second iteration compared to the first". His
cap: "go with openai, cap Rs 50 per round". No picture is made or bought here.

## The idea

The game never asks an AI for a set. It builds each set by code (`BoardAssembler`) from facts about things
(Peacock: "Is it mostly a pet, a farm animal or a wild animal?" -> farm). So a wrong set is always a wrong
fact underneath, and each fact turns up in many sets. The facts are checked once each, and the sets are
judged through them, as often as the game deals each one.

| Step | What | Cost |
|---|---|---|
| deal | The game's own code deals 40 sets for every question of every place that makes a set (`deal_test.dart`) | free |
| facts | OpenAI (`gpt-4.1`) answers every fact again without seeing the stored answer. Where the two differ it is shown both, in random order, and says which is right, with a reason | most of the money |
| solve | OpenAI's small model (`gpt-4.1-mini`) plays a sample of the sets from the 16 names and the question alone. A set it sorts another way is hard or ambiguous even when every fact is right | a little |
| report | Wrong facts, sets with a wrong member, sets solved, by place, question and source | free |

Answers come back in a strict shape (one numbered slot per thing, holding only an answer the question
allows). In plain JSON mode the checker once fell into a loop that wrote "1.1" to its length limit, which
cost about Rs 20 of round 0 and gave nothing.

    python tools/sim/sim.py all --round 1                 deal, facts, solve, report
    python tools/sim/sim.py report --round 0              the report again
    SIM_SOLVE_PER_QUESTION=3 python tools/sim/sim.py solve --round 0

The cap is hard across the whole round, across runs: before each call the most it could cost is set aside,
and the round's spend is kept in `out/round_N/spend.json`. Prices are counted a little above OpenAI's list
(gpt-4.1 at $2.5 / $10 a million tokens, gpt-4.1-mini at $0.5 / $2), so the real spend is about a fifth
lower than the one reported. Keys come from the environment only.

## What is kept

- `rounds/round_N/report.md`, `summary.json`, `wrong_facts.json`: in git, to compare rounds.
- `rounds/round_0/to_mark_by_hand.md`: fifty facts for the owner to mark; `to_mark_by_hand.key.json` holds
  what the checker said of each, so his marks score the checker.
- `out/round_N/`: the dealt sets, every answer, the spend. Not in git.

## What round 0 showed (29 Nov 2026)

See `rounds/round_0/report.md`. 1,332 facts checked; 57 flagged wrong (4.3%) and 17 unclear; but 31% of the
dealt sets hold at least one flagged member, because a small group (Trees has four things; "Fly it in the
wind" has four) puts its one wrong member into every set. The solver sorted 32 of 49 sets exactly. Spent
Rs 48.0 at the prices counted here (about Rs 39 at the list price), Rs 20 of it on the loop above.

Not every flag is a wrong fact. Read by hand, they fall into three kinds:

1. **Plain mistakes in the data.** Trees and flowers nobody eats stored as "we eat the leaves" (Banyan,
   Peepal, Teak, Jasmine, Marigold...); Peacock a farm animal; Maize a vegetable plant; Bay, Waterfall and
   Backwater "places on land"; Sewage and Runoff "rocks and soil"; Finch a pet.
2. **Choices the owner makes, not facts.** Sitar, violin and drum stored as Toys (the game has "Make music
   with it" as a kind of toy); Mosasaurus and Pteranodon stored as Dinosaurs in the everyday meaning (the
   game keeps the scientist's answer in its own field). The checker called these wrong; they are rulings.
3. **The checker's own mistakes.** It read "Gumbo" as the stew, not the clay soil; it called Crane, Stork
   and Ibis wild land animals, while the game's own meaning of "wild animals in water" includes animals that
   live right beside water. It was shown the names and the question, not the game's meaning of each answer.

## DeepSeek v4 pro as the checker (29 Nov 2026)

The owner: "can you do that with deepseek v4 pro? i want to see how many that will catch compared to
OpenAi". With its thinking on, one call took a minute and Rs 1.44 for 22 facts (3,442 tokens of thinking),
so all 1,332 would have cost about Rs 80-90; he chose to run it without thinking (`--checker deepseek-pro`,
round `0-pro`, report in `rounds/round_0-pro/`). Rs 9.2 in all, the test call included.

- OpenAI flagged 57 facts; pro 51; **37 by both**: Peacock, the trees nobody eats, Bay, Waterfall, Sewage,
  Maize, the sea reptiles, Crane, Stork, Ibis. These are the surest to fix.
- Only pro (14): broom, mop and dustpan as tools; marsh, mire and slush as water; curry leaf and drumstick
  as trees; pigeon and heron wild on land.
- Only OpenAI (20): the musical instruments (pro kept them as toys, as the game means them), Elasmosaurus
  and Pteranodon (pro kept them as everyday dinosaurs), Banana plant, Finch, Balloon.
- Both misread names the same way (Gumbo as the stew; Sponge as the animal), so a checker needs to know
  what each name means in the game.
- Sets with a flagged member: 20% by pro's flags, 31% by OpenAI's; the difference is mostly the toys.

## The 37 both found wrong, fixed (29 Nov 2026)

The owner: "use both and fix the 37 they agree on". `fix_agreed.py` fixed 23 and holds 14, each with its
reason. Dealt again from the fixed data (round 1, free), the sets holding a thing both checkers flag went
from 18% to 3%. Birds and Vegetable plants closed: each lost the fourth thing of a kind.

## The weekly audit (29 Nov 2026)

`audit.py`: every fact checked as the job now checks a new one (`tools/job/second_opinion.py`): DeepSeek v4
pro answers blind, OpenAI breaks ties, two of three decide; told the game's meanings, each thing's page and
other facts, and `tools/content/rulings.json`. Answers are kept in `out/audit/cache.json`, so a week pays only
for what is new. It changes only a plain swap of one answer for another; taking a fact away, a deliberate
"fits more than one", and the owner's own word are reported for a look. Reports in `rounds/audit_<date>/`.
The weekly job runs it first, under Rs 50 and inside the week's Rs 200.

## Next

- The owner marks the fifty facts: how far the checker can be trusted.
- The checker is given what the game means by each answer (the clues already written for each kind), and a
  word on what each name means where a name could mislead (Gumbo, the clay; Organ, the instrument).
- The owner rules on the choices (instruments as toys; sea reptiles and pterosaurs as "dinosaurs").
- Then the fixes, each measured against round 0 with the same checker and the same questions: the drafting
  prompt changed and every fact drafted again by DeepSeek, or DeepSeek shown only the flagged facts with the
  checker's reason and the saved page. Nothing changes in the game until the owner has seen the numbers.
