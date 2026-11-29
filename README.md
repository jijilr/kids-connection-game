# Connections

**A learning engine for children, built on the idea that categories are made by people.**

A child sorts sixteen pictures into four hidden groups, guided by one question at the top of
the board — *what kind of thing is it?* Solving the board is not the end of the game. It is a
move. The child can **descend** into a group they read cleanly, **regroup** the same things by
a different question, or **jump** somewhere new. What they have found accumulates as a web they
can see and print, and that web is both the reward and the assessment.

Three commitments shape everything:

1. **Understanding over memory.** The skill taught is spotting what things have in common —
   sorting animals by diet, stars by temperature, molecules by bond type are the same cognitive
   move. That move, not the facts, is the product.
2. **No pressure tactics.** No streaks, leaderboards, timers, adverts or paywalls. The model is
   Sal Khan's free lessons, not ed-tech that sells anxiety to parents.
3. **"How do we know?" is an aim, not decoration.** A child should learn that knowledge rests on
   evidence, that a group is a tool someone made, and that some things are still unsettled.

The third is the one the engine is actually built around. Any question may be answered
**"in between"**: a virus is neither plainly alive nor plainly not, and the game says so rather
than forcing it. See [`DESIGN.md`](DESIGN.md) §7.

## Status

**Nothing here is deployed, and the child it was designed for has not played it yet.** The owner
has. Work happens on `fresh-start`; `main` carries an older seed app that GitHub Actions
publishes to Pages.

[`WORK_DONE.md`](WORK_DONE.md) is the running record — what was built, on what date, what each
run of the content job cost, and what was thrown away. It is the honest status; this README will
drift and that file will not. As of its last entry: 276 things in play, each with a drawn picture
and a spoken name, 15 sets a child can open, a dictionary of 21 fields, 61 groups each with a
ladder of clues, and 188 tests passing.

Roughly ₹900 has been spent making the content, ₹433 of it on runs of the content job, itemised
run by run in `WORK_DONE.md` §4. The job holds itself to ₹200 a day.

## What the engine does

The engine stores plain facts about things and builds every board fresh from them. **Nothing
about animals, or any other subject, is built into it.**

- A **thing** is a record of fields and values — `extinct: true`.
- The **dictionary** lists every field and the values it may take. A thing may use nothing else.
- A **question** is wording laid over a field, for the child to read. It is not the data.
- A **board** is one field, four of its values, and four well-known things for each value.

Before a board is shown it is tested against every other field in the dictionary. If a second
field also splits those sixteen things four-by-four, the board has two right answers and is
rebuilt. Because boards are derived rather than authored, one new thing makes many new boards
possible.

Knowledge is a set of overlapping circles with no fixed top. A thing sits in many circles at
once, so it has no single home; *T. rex* is extinct, eats meat and lives on land. A child's path
is one route outward from a seed, and distance from that seed decides both when a thing first
appears and which circles get filled next.

## What the AI does, and what it does not

**AI is a tool here, used for one job: drafting and checking content. It is not the product, and
nothing is generated while a child is playing.** The game reads a file.

Content is made in three steps, in [`tools/content/`](tools/content/):

| | | |
|---|---|---|
| 1 | [`draft.py`](tools/content/draft.py) | a model drafts things and their fields, using only values the dictionary allows |
| 2 | [`check.py`](tools/content/check.py) | a separate, independent pass reviews each one — it has caught a blue whale tagged as a fish and a penguin tagged as flying |
| 3 | [`guard.py`](tools/content/guard.py) | **purely mechanical. No AI.** It fails loudly, naming the thing and the rule |

The last word belongs to code, not to a model. The same discipline runs through the rest:
[`catalogue.py`](tools/catalogue/catalogue.py) is the only code permitted to read or write the
master record; [`owner_list.py`](tools/content/owner_list.py) applies what the owner ruled
directly and guesses nothing; [`job/selftest.py`](tools/job/selftest.py) tests the spend cap
alongside the rules.

**Claims are grounded in sources, word for word.** To be marked "in between", a thing's own
pages must supply a sentence for each answer they give it; a script then checks every quoted
sentence against the saved source text verbatim, and a second call asks whether the disagreement
is *current* rather than historical. Two independent sortings must also fail to agree on one
place for it.

That check was run once, for ₹2.20. Of fifteen candidates the model proposed, **fourteen were
refused** — Venus flytrap and moss because their pages give them one kind and they merely
surprise; coral because its dispute is of the past. The virus passed. One early candidate passed
on a sentence about what *"early taxonomists"* found hard, which is exactly why the
is-it-current check now exists. `DESIGN.md` §7.

## Repo layout

```
lib/              the game (Flutter)
  models/         entity, dimension, group words, the map of places
  services/       board_assembler, content_repository, speech and sound, progress
  providers/      engine_provider, game_provider
  screens/        game, web, engine
  widgets/        tiles, solved groups, the grown-up panel
Assets/data/      what the game reads: things, dictionary, groups, places, pictures
tools/
  content/        draft -> check -> guard, and the expansion engine
  catalogue/      the master record and the map of places
  job/            the weekly run: fields, widening, branch ends, the spend cap
  pictures/       drawing every thing, and the sheets they come on
  research/       sources, and the benchmarks run against them
  voice/          spoken names (Kokoro, local, free)
  film/ insta/    the reel
test/             114 widget and engine tests
```

The content rules exist twice on purpose — `tools/content/boards.py` in Python and the engine in
Dart — because the job builds boards offline and the game must agree with it. Nothing currently
tests that the two implementations still say the same thing.

## The documents

| | |
|---|---|
| [`PRD.md`](PRD.md) | what is being built and why; the decisions that are not to be re-litigated |
| [`DESIGN.md`](DESIGN.md) | how the game decides — the rules, what each one cost to prove, what is built and what is not, and the open questions |
| [`WORK_DONE.md`](WORK_DONE.md) | the running record, dated, with costs and with what was rejected |
| [`BUILD_PLAN.md`](BUILD_PLAN.md) | order of work, and what is deliberately deferred |
| [`UI_SPEC.md`](UI_SPEC.md), [`TARGET_UI.md`](TARGET_UI.md) | the interface as built, and the design it is reaching for |
| [`PHASE0_EXPERIMENT.md`](PHASE0_EXPERIMENT.md) | the ten-minute paper test, with eight printed cards, run before any code was written |
| `ARCHITECTURE.md` | **superseded** by `PRD.md`. Kept for history; it describes a multi-agent design that was not built. Do not read it as current. |

The fuller reasoning lives in the Claude doc *The Learning Engine*, linked at the top of
`WORK_DONE.md`.

## Build and run

```bash
flutter pub get
flutter run -d chrome        # the game
flutter test                 # 114 tests
python tools/job/selftest.py # and the same for catalogue/, live/, pictures/
```

The content job needs a model key and is not required to play; the game reads
`Assets/data/` and makes no network call.
