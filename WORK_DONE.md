# What has been done

A running record of the work on the learning game, kept in the project so it can be read without any chat.
It is updated after each piece of work. The fuller story, with the reasons, is in the Claude Doc
"The Learning Engine" (https://claude.ai/code/artifact/c3f3f0d3-5f91-4df4-8786-d894ef1d12df).

Last updated: 24 Nov 2026. Branch: `fresh-start`. The live site (branch `main`) has not been touched.

---

## 1. Where things stand

| | |
|---|---|
| Things in the game | 276 on the night of 24 Nov (273 at noon), each with a drawn picture and a spoken name. The helper adds more as the game is played |
| Things recorded in all | 368 (79 held by the rules, 23 taken out and kept, 5 kept for later by the owner, 3 ruled out) |
| Sets a child can open | 15 |
| Dictionary | version 12, 21 fields (two withdrawn) |
| Field library | 32 questions, 2 retired, 3 three-way splits parked |
| Groups with words | 61, each with a ladder of clues; 59 have an explanation |
| Tests | 114 in the game, 46 for the job, 6 for the helper, 12 for the catalogue, 10 for the pictures. All pass |

**The fifteen sets:** Everything, Animals, Mammals, Wild animals on land and Make music with it (both
made on 24 Nov by the helper, the second while the owner played), Birds, Dinosaurs, Plants, Vegetable
plants, Things in nature that are not alive, Things people make, Vehicles, Toys, Things in the house,
Buildings.

**Not yet seen by the first child.** The owner has played it. Nothing is deployed.

---

## 2. What was built

### The data: fields, not questions
- A fresh start on 6 Oct 2026. Everything before it is saved under the tag `before-fresh-start-2026-10-06`.
- Every thing carries fields with values from one dictionary (`Assets/data/dictionary.json`). A field that
  does not apply is left out. An everyday field sorts boards; an `_academic` twin records what a scientist
  says and never sorts a board.
- Three hard rules: one clean solution for every board; no board that re-sorts the same sixteen; values only
  from the dictionary.
- A guard (`tools/content/guard.py`) refuses unknown fields, values outside the dictionary, missing or
  misplaced fields, and things not stamped against the current dictionary.

### The catalogue: one master record
- `tools/catalogue/catalogue.json` is the master record of every thing: fields, sources, picture, voice,
  status, and the circles and boards it belongs to. `tools/catalogue/catalogue.py` is the only code that
  reads or writes it.
- `Assets/data/things.json` is the game's copy, written from the catalogue. Nobody edits it.
- The catalogue works out which circles can open and what each closed one needs. "Dig deeper" is never
  decided by hand.
- Statuses: in the game, waiting for the owner, held by the rules, kept for later, not in the game yet,
  excluded, taken out of the game. Nothing is ever deleted.

### Pictures
- Drawn by the OpenAI image model in sheets of nine, cut into tiles, checked by a vision model, and
  published as small WebP files in `Assets/pictures/`. Scripts are in `tools/pictures/`.
- Prehistoric animals are checked against features taken from museum and encyclopedia pages.
- Original sheets and full-size tiles are in Git LFS. Only the small game versions are in the project.
- 54 sheets and 329 tiles so far. A tile that is replaced is set aside and kept.

### Research without a chat assistant
- `tools/research/`: scripts fetch Wikipedia (English and Simple), the Natural History Museum and others.
  DeepSeek reads only the fetched text. Every value carries a sentence found word for word in the saved
  page, and a second reading must agree.
- An everyday field that no page states is judged twice in different words. Agreement is kept as
  "judged, not sourced".
- Benchmarked against hand research on 28 prehistoric animals. The everyday DeepSeek model is the judge.
- Every spending cap is a hard cap: the most a call could cost is set aside before the call is made.

### The one-command job
- `python tools/prepare_next.py` prepares the next level: plan, field, names, facts, boards, pictures,
  checks, words, digest. One commit for each run. It never pushes and never deploys.
- Default hard cap: 200 rupees a run. `--dry-run` shows the plan and spends nothing.
- `--undo RUN` takes a run back. `--withdraw-field FIELD` takes one field back.
  `python tools/catalogue/catalogue.py take-out NAME --why "..."` takes one thing back.

### The system runs itself (7 Oct)
- Nobody approves a circle or a field. The expansion engine (`tools/content/expand.py`) gives the order,
  with its balance rules. A digest after each run says what was done.
- A field must pass four tests (`tools/job/fields.py`): four familiar things in at least four of its
  values; one value for each thing, by two checks that agree; one clean solution on sample boards; not an
  existing field in other words.
- One thing in eight may truly fit two groups. It lists both and stays off that board.
- A suggested name counts only if it belongs to the circle, a four-year-old knows it, and it is a thing of
  its own, not another name for something already there.
- The owner is brought only: a change to a hard rule, a thing unsuitable for a young child, and what two
  checks could not settle about a thing already in the game.

### The field library (7 Oct)
- `tools/content/field_library.json`: real, teachable sorting questions from biology, geography and
  everyday life. The model chooses from it and does not invent. "Mostly" wording settles overlaps.
- A field may have more than four values. A board uses any four with enough familiar things.
- Never colour and never size. The colour and size questions are retired and kept in the file.
- Fields that came from the library: Mammals and Birds (pet, farm or wild), Toys (how we play with it),
  Buildings (what people do there), Places on land (what the land is like).

### Two functions (7 Oct, night)
- `make_board`: sixteen things, four groups, exactly one solution, from what exists. In the game it is
  `BoardAssembler.makeBoard`; for the worker it is `boards.make_board`. Never a padded group, never a
  shallower sorting.
- `fetch_nodes`: the only way new things are made. It is inside `tools/prepare_next.py`. An order is one
  group for one board. Until the game is online the worker treats every open board as solved.

### The game (Flutter, `lib/`)
- Starts at the four-group seed. Tiles are pictures. Tapping a tile says its name.
- A solved group becomes a coloured bar with its four pictures, centred and sized to the screen.
- **Less height spent** (23 Nov, the owner asked "Can you save some vertical space?"). The title bar is
  lower, the button that reads the question aloud sits beside the question, the pictures in a found
  group are at most 120 (never below 68 on a phone, larger than the first 64), the card "You did it!"
  has its stars and words on one line, and on a large screen the game's frame reaches nearer the top and
  foot of the window. At 1400 by 960 a finished board, its card and the explanation now stand on one
  screen; before, the last group was cut off and the card was below the edge.
- After a solved board one button takes the child on (the owner's ruling of 23 Nov, which replaced "the
  branch he has visited least"): **four boards in five go deeper where he has shown mastery, one in five
  to a set he has not mastered.** A group is mastered when he has found it cleanly (no wrong guess took in
  its things, no clue was asked for it) on two different days. Deeper first means a board inside a group
  just found, then the one he has solved least; the one in five goes to the board he has opened least,
  inside a group just found first. Until he has mastered anything, the button keeps the old balance: the
  least visited first. With nothing to choose, a parallel board at once. The share (0.8) and the days (2)
  are in `Assets/data/settings.json` under `next_board`. Stars are unchanged; a clue still costs no star.
  Code: `EngineProvider._chooseNext`; tests: `test/mastery_test.dart`.
- A fresh board is never the same sixteen again, where another is possible.
- **Clue button:** one step up a ladder of three clues for the group he is working on. A clue never names
  a tile and never costs a star.
- **Explanation:** when a group is found, the game shows and speaks why its things belong together, with
  one true fact.
- **The card that ends a board comes onto the screen by itself** (8 Oct). Under four solved groups it
  stood below the edge of a phone or small tablet, and the button that leads on had to be found by
  scrolling. Found while filming the game; tested at three screen sizes.
- **Saved progress:** boards opened and solved are kept on the device, and since 23 Nov each group he
  found, how often cleanly, and on which days (file version 2; a version 1 file still loads). A long press on the title opens a
  panel for the grown-up, which saves the record as a file. Put it at `tools/job/progress.json` and the job
  prepares one step ahead of where the child is.

### Voices
- Every name, clue and explanation is spoken with the owner's Kokoro at `D:\Projects\Kokoro`, in one
  British voice (`bf_emma`), a little slower than talk. Nothing of Kokoro was downloaded, installed or
  copied.
- `python tools/voice/record_names.py` records what is missing. Clips are cached in `tools/voice/clips/`.
  Those the game plays are in `Assets/audio/names/` and `Assets/audio/groups/`.
- The browser's own voice is only a fallback.
- No clip has been checked by ear. Fourteen names are flagged as unsure in `tools/voice/pronunciation.json`.

### Clues and explanations (7 Oct)
- Written for a group (a field and one of its values), not for a board, by `tools/content/group_words.py`.
- Checks: no clue holds the name of a thing of the group; the sentence quoted for the fact is in the saved
  page word for word; two or three sentences; a second reading agrees.
- The catalogue's `groups` section is the master record. `Assets/data/groups.json` is the game's copy.

### Every thing drawn from its sources (24 Nov)
The owner's ruling: no kind of thing is special. Until then the job refused anything under Dinosaurs
or marked extinct, because only a fixed list of prehistoric animals had been researched before drawing.
Now every thing the job draws goes through the same step, `tools/research/looks.py`:
- the whole Wikipedia articles of the pages already chosen for it (the job had kept only their
  openings), and any museum or Kew page already saved;
- DeepSeek lists what a picture of it would show, the mistakes pictures make, and what is uncertain,
  each with a sentence a script finds word for word in the page; a second reading keeps only what the
  sentence supports and a picture can show. Pages about something else of the same name (Glass the
  material) give nothing. Only what is true of every ordinary one counts: no variant, nothing "often";
- the judge picks the two to four features that tell it from the other things of its group;
- the painter's line is written from those, and the stricter picture check (`check_features.py`,
  begun for dinosaurs) compares the tile with them. A thing whose pages say nothing of its look is
  drawn from its typical look, as before. The owner's own `draw_as` still wins.
- A guard in the job's self-test fails if a kind of thing is ever named in the job's code again.
- Trial on 24 Nov, about Rs 4: Triceratops, Stegosaurus, Ankylosaurus, Cup, Spoon and Glass. The
  dinosaurs came out with frill, horns and beak; plates and tail spikes; tail club. Glass was found to be
  filed under the article about the material.
- It adds about Rs 2 a thing to a run (the reading, and the stricter check of two tiles).

### One game, dynamic data (24 Nov)
The owner's design, in his words in section 3. Built the same day, in five steps:
1. **The game ranks the groups of each set** by how well he did them: fewest wrong guesses that took in
   its things, then no clue, and a tie goes to the group he attempted earliest. The groups he did well
   become **lines to follow**, kept in his saved progress (file version 3), the newest set's first. A set
   played is used up as a line. Four times in five the button follows the first line whose set is ready;
   once in five it leads to a set he has not proven. This replaces the two-day rule of 23 Nov.
   (`EngineProvider.ranked`, `_chooseNext`; `test/lines_test.dart`.)
2. **The helper on this PC** (`tools/live/helper.py`) serves the built game and, live from the project,
   its data, pictures and sounds. It keeps his best three lines ready, best first: a missing set is made
   by the job while he plays others. At most Rs 200 a day and Rs 90 a set, as hard caps. It never pushes
   or deploys. Its log and ledger are in `tools/live/out/` (not in git).
3. **The game takes up a new set with no rebuild** (`lib/services/live_link.dart`): on the web it reads its
   data through the helper, tells it his lines when a set is finished, and re-reads the data when the
   helper says it has changed. With no helper there it plays from what it ships with.
4. **The clever-kid check** (his `PRD.md` IV.2 of June, never built until now): before a set's pictures are
   paid for, a model is shown sample sets of sixteen and asked for any other way to sort all of them; a
   script counts only a real second sorting. A set that can always be sorted another way is held.
5. **New sets are drawn twelve to a sheet**, and the job takes `--only CIRCLE` (one named set) and
   `--new-to-him` (the best-known things of the group, not only those a four-year-old already knows).

**The first real sets, and what they showed** (runs 2026-11-24-01 to -05, Rs 70.5 in all):
- *Land grazers* (the owner's own example, dinosaurs), three tries, Rs 19: no set. A question passed and
  three new dinosaurs were made (Torosaurus, Styracosaurus, Pentaceratops), but not four groups of four
  well-known ones: the armoured and the bone-headed dinosaurs run out. It is held by the rules. The tries
  found and fixed four general faults: the proposer offered only things a small child knows; a question
  could have only four groups (now four to six, any four that fill make a set); "extinct" needed the word
  itself (now a sentence that places a living thing in the far past shows it); names held by an earlier
  run could not be offered again.
- *Wild animals on land* (under Mammals): **made, Rs 51.5 over two runs, about ten minutes in all.** The
  job chose "What does this animal mostly eat?" (only plants, only meat, plants and meat, mostly insects),
  settled twelve new animals from their pages, drew them on one sheet of twelve, checked them, recorded
  their names, and the helper reported the set ready. The game's own set maker makes it in pictures, and
  the helper serves the new pictures, which are not in the build. Two more faults fixed on the way: the
  money set aside for the stricter picture check was five times its real cost and stopped the run; and
  a trait no picture can show (the shape of a chimpanzee's hips) failed three good pictures, where it
  should only be reported.
- The clever-kid check, tried on existing sets: nothing for the first set and Dinosaurs; one sample in
  three of Animals, Mammals' new set and Vehicles could also be sorted by number of legs or wheels.
- Not seen with my own eyes: the new set on the game's screen. It is behind four other lines in the test
  browser's progress, and I did not play through them.

### Automate, and the web of what he has found (24 Nov)
- **Automate** (the owner: "dig deeper is not a choice for the user. this is a test feature... the dig
  deeper is done by the app... keep an 'automate' button on the top. automate is what the app is designed
  for"). A switch at the top left, on by default and kept on the device. On ("Auto"): a found group is not
  a door, there is no Back and no new-set button, and a finished set shows one button, Next, which goes
  where the app chose. Off ("Test"): the test features show, as before: "Dig deeper" on each group, Back,
  a new set at will, and the button says where it leads. One tap on Next is kept in Auto, so that the
  explanation can be heard out. (`EngineProvider.automate`; `test/automate_and_web_test.dart`.)
- **The web of what he has found** (the owner: "an interface to see the web diagram of mastery so far";
  the mastery web of his June design). The button at the top right. The first set is in the middle; every
  group he has found is a picture joined to the set it was found in. A picture is larger the more often he
  found the group; its ring is whole when every find was clean; a small arrow marks the lines the app
  follows next. Only what he has met is shown, so it only grows. It opens whole and can be zoomed and
  moved. It draws groups, not yet single things: the game does not record which things he has met.
  (`lib/screens/web_screen.dart`, `EngineProvider.web`.)

- **Breadth and depth** (the owner's two measures, 24 Nov). He saw the difficulty himself: if the first
  four groups are called the branches, "we assume we are the authorities to define that epistemological
  decision", and "one branch might share elements with another". So both are counted on his own web, not
  on any list of subjects of ours. An end is a knot with nothing found beyond it. **Breadth** is the
  number of ends. **Depth** is the number of steps from the middle to an end: the average, and the
  deepest beside it, because an average hides one long arm among short ones. Sets are counted, never
  things, so a thing that sits in two arms does no harm. A step is one of this game's own questions, and
  the screen says so: the numbers show how his web grows, not how much he knows. Faint rings on the web
  count the steps. (`measureWeb` in `lib/providers/engine_provider.dart`.)
- **"Your web grew."** The knots he has not been shown before spring in one by one when the web opens,
  under a line that says how many are new; the web button carries a mark while something is new. After
  four sets in one sitting the web opens by itself before the next set, with one button, Next, that
  leads on (`web.after_sets` in `Assets/data/settings.json`; 0 for never). What he has been shown is kept
  in his saved progress (`web_seen`). There is no sound or spoken line for it yet.
  (`test/web_grew_test.dart`.)

- **The web, made to look its best** (the owner: "web is so good... but can you make a good quality
  one"). Threads of light: each thread curves toward its knot, glows in its branch's colour and carries a
  small spark; a soft glow breathes under every knot; pictures stand on white discs, larger nearer the
  middle; names sit on white labels; a ring lies far enough out that its knots do not crowd; the page takes
  the colour of the picture's rim. Hover a knot for how often it was found. **The button at the top right
  saves the web as one large picture** (about 3,000 dots across, with the date and the two measures at
  its foot), to print for the wall. Saving was not tried in the browser by the assistant: a download needs
  the owner's own click.

- **The child's own way into the web** (the owner: "how does the user access to the web"). The button at
  the top is small and its sign means nothing to a four-year-old. So the card that ends every set shows,
  beside Next, a small round picture of his own web as it stands, drawn from the same places as the web
  itself, with a mark when something is new. A touch opens the web; the arrow at the top goes back to the
  card. The web also still opens by itself after four sets. (`WebMiniature` in
  `lib/screens/web_screen.dart`.) The web screen's legend now wraps on a narrow phone.

### More kinds than four, the end of a branch, and "in between" (24 Nov, evening)
The owner named three limits he foresaw, and said to build for general use, not for one child of four.
The rules and their reasons are written down in `DESIGN.md`, a new file at the root, as he asked
("document them... as my june md helped"). Built in the game:
- **More kinds than four at a place.** A set shows four kinds; a place may hold more. They are covered
  in the fewest sets: untested kinds first, and the places left over are filled with the kinds he did
  worst, shown with other things where they have them. Five kinds take two sets, six take two. The
  place stays a line, at the front, until every kind is tested. When a four cannot make a set with one
  clean solution, another used-again kind is tried, and only then does it cost one more set. Animals
  (six kinds that can be shown) now comes twice before the game goes into one of its kinds.
- **The end of a branch.** A kind marked as an end in the dictionary (`"ends"` on its question) is never
  a line to follow, and the web shows a leaf on it.
- **In between.** "Things resist binary classification" (virus, Pluto). A thing that lists two answers
  to a question, or is marked "depends", was kept off every set. Now four such things at a place are
  the group "In between" on a set sorted by that question. It waits until he knows the kinds on both
  sides, and it never makes up the number of kinds a set needs. On the web it is tied by dotted threads
  to the kinds it lies between. Nothing in the game changes yet: today only Rain and Pigeon are such
  things, one at each of two places.
- Saved progress now also keeps, for each group, the wrong guesses that took in its things and the four
  things it was last shown with.
- Tests: `test/more_than_four_test.dart` (17), on small made-up games, so they do not depend on what
  the real game holds.

Built in the job, the same evening: **how an end is found.** Before a question is looked for, the job
counts what the world holds of the group: the model lists the things with an article of their own, a
second strict call keeps only true members, and a script asks for each article and counts it once.
Fewer than sixteen, with what the game holds: the group is marked as the end of its branch in the
dictionary, the engine's tree gives it the status "end", and the helper never tries to make it
(`tools/job/ends.py`). An end can be taken back; the mark is kept. Tried for real for Rs 0.3 on groups
the game does not have: the planets (8) and the continents (7) are ends; the things in the sky (34),
the land grazers (59) and the variants of the COVID-19 virus (21) are not. The first trial counted
sixteen "continents" and thirty "oceans", because one call pads a short list; that is why there is a
second, strict call.

**Widening a place** (`python tools/prepare_next.py --widen CIRCLE --cap N`, `tools/job/widen.py`).
The job could only make a whole new set under a group; now it can add to a place that has its set. It
fills the kinds a question has but cannot show, and adds at most one kind the question lacks, if two
separate sortings put four of its things in it, take nothing that is already there, and find no place
for its things among the old kinds. Trials (Rs 0.8): Arachnids and Crustaceans pass for Animals;
"In space" is refused for Vehicles because Rocket is already "In the air"; "Clothing" passed at the
first place, wrongly, which is why the third test was added. **The first real run** (2026-11-24-23,
Rs 27.8): Animals gained the kind "Arachnids", with Scorpion, Tick and Tarantula. Spider and Mite were
refused by the picture check (taken for the tarantula and the tick), so the kind has three things and
is not shown yet.

**The two keys for "in between"** are written and tested in the same file, and tried for real
(Rs 2.2): of fifteen things the model offered at the first place, only the virus passed. No run uses
them yet. One rule is open (a kind that is itself in between); see `DESIGN.md`, section 7.

### Circles that cross: the small proof (24 Nov, night)
The owner: "we still assume concentric circles paradigm. but knowledge is never that"; then "yes, build
the small proof." The whole of it is in `DESIGN.md`, section 8a. In short:
- **One question, asked across.** "Is it mostly a pet, a farm animal or a wild animal?" was a field for
  mammals and a second field for birds. It is one field now, asked of every animal it fits
  (`python tools/job/cross.py pet_farm_or_wild --of animal`, Rs 0.16). The birds' answers were taken
  over; two checks placed 28 more animals; Goldfish lists two groups; and the question does not fit the
  29 dinosaurs and two extinct snakes, which carry no answer. The old second field is kept, marked
  `merged_into`, and the game does not see it.
- **The game.** A place may ask more than one question. A place is named by the circles it lies in,
  not by the road to it, so the same things reached two ways are one place with one knot on the web,
  tied to both circles. A question is asked where every thing answers it, or at its home: the smallest
  place that holds all that do. Animals now asks two questions; "Wild animals on land" is a place of its
  own, sorted by kind of animal. Every old name stands, so saved progress is untouched.
- **An end is now marked on the place**, not on an answer to a question: the pets among the mammals
  are not the pets among the birds.
- **Words that are no longer true are set aside.** The clues of "Wild animals on land" and "Wild animals
  in water" were written for mammals ("comes up to breathe air"). The keep-fit step now also reads the
  explanation again, and sets aside what is no longer true when nothing better passes. Both groups have
  no clues now, and one has no explanation; "Farm animals" was written again. Clue work: Rs 1.5.
- Not covered: the job and the helper still know only the old single road, so they cannot make a set
  for a place that exists only by crossing.
- Tests: `test/crossing_circles_test.dart` (12, four of them on the real game), three more in the
  job's self-test.
- The helper now also serves the Wi-Fi (`--lan` in `.claude/launch.json`), so the game opens on a phone
  at `http://<this PC's address>:8200`.

### The map of places, step 1 (24 Nov, night)
The owner: "don't we have some kind of json with meta data of each node?... that is the nerve system of
the whole thing." Until now the game, the job and the helper each worked the places out by their own
copy of the rules, and had drifted apart. Step 1 of five is built (`DESIGN.md`, section 8b):
- **One builder**, `tools/catalogue/places.py`, writes **one map**, `Assets/data/places.json`: a record
  for each place with the circles it lies in, the places one circle wider, the roads that lead to it,
  the questions asked there and each kind with its count, its state and the reason, and its history.
  It is built again whenever the catalogue is saved or the engine's tree is rebuilt. Nobody edits it.
- First built, it holds 82 places: 16 ready, 52 held, 5 that can be made, 9 that are a group only.
- **The map and the game agree on every place.** `test/places_map_test.dart` (5) checks, on the real
  data: which places can make a set, each place's name and things, its questions, the kinds that can
  be shown, and where each kind leads. Two more checks in the catalogue's self-test, one of which
  fails if the file on disk is not what the builder makes now.
- **Step 2, the same night: the game reads the map.** Its own copy of the rules is gone
  (`questionsAt`, `circlesBelow`, `canon`, `kindsReady`, `hasPictureBoard` and the walk that turned a
  name back into circles). `lib/models/places_map.dart` holds what it reads; the set maker now makes
  sets and nothing else. The rules of what a place is are written once, in the builder. The game's
  tests on made-up games ask the builder for their maps, so they need Python. Nothing changes for the
  player: all 110 game tests pass with their meaning unchanged.
- **Step 3: the helper and the job read the map.** The helper now knows every place the game knows,
  takes what can open and what is never to be tried from the map, with the map's own reasons, and no
  longer reads a run's printed words to guess why it failed. A place that cannot make a set says on the
  map what it would take ("Wild animals in water": two more reptiles, to be sorted by kind of animal),
  and the job can make it: `--only animal/wild_water` plans it from the map. Decisions about such a place
  are kept in the catalogue under `places`. Left of step 3: for old-road places the job still plans
  through its own tree. Only dry runs and self-tests have exercised the making of a crossing place.
- **Step 4: the owner's page of the whole map**, at `http://localhost:8200/map` (`tools/live/map.html`,
  served by the helper). Every place under the place it lies in, with its state, its questions and
  kinds, and the reason where it cannot be played; the lines the game means to follow; a touch opens a
  place's circles, roads and history. Looked at in the browser at desktop and phone width.
- **Step 5: things stored by place.** Each place that can make a set has a small file of its own
  (`Assets/data/places/`, sixteen files): the twelve best-known things of each kind that can be shown
  there, and its "in between" things. The game starts with the first place's file (48 things, 13 KB,
  where it loaded 276 in 95 KB), takes up a place's file when it goes there, and fetches the next place
  ahead while he looks at the set he has finished. The map and every file carry one stamp, and a file
  from another moment is refused. `things.json` is still written, for the job and as the fallback.
  Tests: `test/things_by_place_test.dart` (4): the real app's loading; the fetch ahead; a stale file
  refused; and that each place's file is enough by itself for every set the map says can be made there.

### Clues live with the kinds, in the dictionary (24 Nov, night)
The owner: "it is a bad habit to have to deal with this - when we create it... add clues parallel to the
particular metadata (for classification)... if we don't have this, can you add them yourself?" The whole
of it is in `DESIGN.md`, section 8c.
- Each question in the dictionary now carries a `clues` entry: for each kind, a ladder of three made
  from what defines the kind. All 71 kinds have one: 58 taken over as they stood, 13 written by the
  assistant by hand (the eleven that had none, and two that were no longer true).
- Every group a player can meet takes its clues from the dictionary on every save. The pass that used
  to write clues afterwards no longer writes or replaces them; it writes explanations, and is now told
  what defines the kind and may say no more than that.
- A kind is made with its clues from now on: the job asks for them when it proposes or chooses a
  question, and when it adds a kind.
- "Wild animals on land" and "Wild animals in water" have true clues again, and an explanation each,
  written by hand with the fact checked word for word against its saved page.
- The group "in between" at the first question is named "Hard to place".
- **"Which part of the plant do we eat?" is asked of every plant it fits** (Rs 0.2): the mango tree and
  the banana plant join the tomato under "the fruit".
- The helper now runs in the owner's Terminal panel, where the app does not stop it.

### Musical instruments are not toys (29 Nov)
The owner: "musical instruments are not toys"; asked about the toy versions: "They stay toys".
`tools/content/rule_instruments.py`, through the catalogue's guard; dictionary version 14.
- A new kind under Things people make, "Musical instruments": Banjo, Cymbals, Harmonica, Harp, Kazoo, Lute,
  Pan pipes, Recorder, Tambourine, Triangle, Ukulele (in the game), and Organ, Sitar, Trumpet, Violin (held).
  Each keeps a note of what it was. The toy versions (toy piano, toy drum, toy flute, toy guitar, toy organ,
  toy accordion, toy synthesizer, toy xylophone) and the Whistle stay toys.
- "How does this toy make its sound?" became "How does it make its sound?", asked of any made thing it fits:
  real and toy instruments keep their answers, and the set by it now plays at Things people make, across
  both. "Musical instruments" can be made: five more real ones would give it a set of its own.
- Words: the new group's clues and explanation written; a re-check rewrote "Build" and "Pluck strings"; one
  clue no longer true ("touch the toy") mended by hand to "touch it"; a rewrite that had dropped two
  explanations was undone; "Make music with it" (the toys) has no explanation for now, its old one no longer
  true and two new ones refused. Spoken again with Kokoro. Rs 2.5 in all.
- The ruling is in tools/content/rulings.json for every check. Two tests that named the old toys' music set
  were brought up to date; all tests pass. Committed, not pushed: a push now puts it live, and waits for his yes.

### Two of the fixes put back: they were the owner's own decisions (29 Nov)
Found while switching on the weekly job: two of the 23 facts fixed that day had been the owner's own
decisions, which no checker overturns. Maize is a vegetable plant whose seeds we eat (his ruling of 6 Oct;
the scientist's "a grass" kept in its own question), and Spinosaurus a land hunter (his own list). Both put
back; both written into tools/content/rulings.json, so every check follows them; and the audit now never
changes a fact of a thing he listed or approved, only reports it. Vegetable plants plays again; Birds stays
closed until a fourth farm bird is made. The tests were put back to match. The weekly job was switched on
(Sundays at 11:00; next run 6 Dec 2026).

### Every fact gets a second opinion: the loop in the job (29 Nov)
The owner: "yes, build the loop into the job". `tools/job/second_opinion.py`; `DESIGN.md` section 8e.
- Wherever the job writes a fact (a new thing, a new question filled in on things there, a question widened
  to more things), DeepSeek v4 pro answers it again without seeing the draft; where they differ, OpenAI is
  shown both and names the right one; two of three decide; the unsettled are held, as before.
- Every check is told the game's meaning of each answer, the thing's page title and other facts, and the
  rulings in `tools/content/rulings.json` (new: the dictionary's rules, the game's own meanings, and the two
  questions not yet ruled, saying how the game counts them until he rules).
- One hard cap holds every model at its own prices (`reslib.Spend.absorb`). Four new self-tests; all 50 pass.
- Tried live on the ten cases that had fooled both checkers: all ten right (Peacock and Maize overturned;
  Crane, Stork, Gumbo, Subway, Sponge, Sitar and Mosasaurus judged as the game means them). Rs 0.72.
- The weekly audit (`tools/sim/audit.py`), run by the weekly job before it makes anything: every fact
  checked the same way, answers kept so a week pays only for what is new. Its first dry run found that the
  tie-break, picking by letter, once gave a reason for one answer and the letter of the other (Kronosaurus),
  and that a fact with no page can still be misread (Gumbo): so the tie-break now names the answer it picks,
  and the audit changes only a plain swap of one answer for another, reporting the rest for a look.
- The first audit: 1,307 of 1,320 facts agreed; 11 differed and were upheld; Broom would become a tool;
  the coconut palm, "a true tree to a scientist", is reported, not changed. Rs 26.9 in all.
- The weekly job itself is still switched off in Windows, as it was; it waits for the owner to switch it on.

### The facts both checkers found wrong, fixed (29 Nov)
The owner: "use both and fix the 37 they agree on". Read one by one, 23 were fixed and 14 held
(`tools/sim/fix_agreed.py`, which lists each held one with its reason). Every change went through the
catalogue's guard, and each fact keeps a note of what it was and why it changed.
- Fixed: Peacock is a wild animal on land, not a farm animal (both questions); Goldfish a pet; Coconut's
  fruit is what we eat; Khus grass's root; Maize a grass and grain (its scientist's answer, now the same,
  taken away); Spinosaurus a swimmer; Bay, Backwater, Waterfall, Runoff and Sewage are water; eleven trees
  and flowers nobody eats no longer say "we eat the leaves".
- Held: the four sea reptiles (the owner's open ruling, and the Dinosaurs set would lose its Swimmers);
  Crane, Stork and Ibis (the game's own meaning of "wild animals in water" includes animals right beside
  water); Organ, Pan pipes and Sitar (the checkers disagree on what is right; the instruments ruling is
  open); Gumbo and Subway (both checkers misread the name); Paddy field (they disagree on what is right).
- What it cost the game: Birds and Vegetable plants can no longer make a set. Peacock was one of four farm
  birds, and Maize the fourth vegetable whose seeds we eat. The map calls both "can be made": the job can
  add a fourth when the helper runs. Six tests that named them were brought up to date.
- Measured again for free, by dealing from the fixed data: sets holding a thing both checkers flag went from
  18% to 3%; by DeepSeek pro's flags from 20% to 5%; by OpenAI's from 31% to 23% (mostly the instruments).

### The text simulation, round 0 (29 Nov)
The owner: "Can we run it without images (some lite version) such that we can test the underlying assumptions
like peacock among domestic animals etc... let another ai check... re-run to see how accurate the second
iteration compared to the first". Cap: "go with openai, cap Rs 50 per round". `tools/sim/` (see its README):
the game's own code deals sets in text (free); OpenAI answers each of the 1,332 facts again without seeing the
stored answer and settles where they differ; its small model plays a sample of sets from the names alone.
- Round 0: 57 facts flagged wrong (4.3%), 17 unclear; 31% of dealt sets hold a flagged member (small groups
  carry their one wrong member into every set); the solver sorted 32 of 49. Report:
  `tools/sim/rounds/round_0/report.md`.
- Read by hand, the flags are of three kinds: plain data mistakes (inedible trees stored as "we eat the
  leaves", Peacock a farm animal, Maize a vegetable plant, Bay a place on land); choices that are the owner's
  (instruments as toys, sea reptiles as everyday "dinosaurs"); and the checker's own mistakes (Gumbo read as
  the stew; Crane and Stork judged without the game's meaning of "wild animals in water").
- Spent Rs 48.0 at the prices counted (about Rs 39 at list), Rs 20 of it lost to the checker looping in plain
  JSON mode before answers were made strict. Fifty facts wait for the owner to mark
  (`tools/sim/rounds/round_0/to_mark_by_hand.md`). Nothing in the game was changed.

### One voice: the sound overlap fixed (26 Nov)
The owner: "fix the sound overlap please... when a set moves on nothing from that set must be playing...
when a new audio starts playing all the previous one must shut up and go away.... you can add more".
What was wrong: a name touched while another was playing waited its turn, so quick touches were said late,
one after another; the device's voice (for words with no recording) and the recorded clips did not know of
each other and spoke over one another; nothing stopped when a set moved on or a page opened; a clip still
loading when it was stopped could start anyway.
- `lib/services/sound_service.dart` is now the game's one voice, for clips and the device's voice alike: the
  newest wins; the only chain is "right" then its explanation; `hush()` stops everything, and nothing hushed
  comes back (a count that goes up at each hush, and calls to the player that never interleave).
- The game hushes when a set is left (`onLeaveSet` on the provider, wired in `main.dart`), when a page opens
  or closes (`HushOnPageChange`), and when the page is hidden or the app put away.
- `speaker_web.dart` can now stop the device's voice and tell when it has finished.
- `DESIGN.md` section 8d holds the rules. Tests: `test/one_voice_test.dart` (8); all 122 tests pass.
- Seen in the browser (the built game on a plain local server, not the helper): four quick touches, each name
  cut off by the next and only the last heard to the end; the question's speaker cut off a name; a new set and
  opening the web both hushed. The "right, then why" chain is shown by the tests only: the browser pane went
  hidden between my steps, which (rightly) hushed it each time.

### An Instagram reel of the game (26 Nov)
The owner: "make an insta video of the game that way", the way his Glym promos were made (read in
`vocabulary_swipe_app`, never changed). `tools/insta/` (see its README): the real game films itself on a
phone-shaped screen (`insta_game_test.dart`, Automate on, the explanation kept small as on a phone); Blender
lays that film on a phone on a desk with a camera that follows the story (`insta_scene.py`, CC0 light and wood
from Poly Haven); the words go over the top, the narrator (Kokoro `af_heart`) and the game's own clips are laid
at their moments, and the frames are streamed into the encoder (`insta_make.py`). About 45 seconds, upright:
the hook, touch and hear, "Yes! Animals", a wrong guess answered with "one away", a clue, the web growing, the
deeper set, the name. Output `docs/insta_connections.mp4`, not in git. Nothing spent. Open: where to get the
game, music, and the post's caption.

The second cut, the same day, after the owner played it: the narrator is ElevenLabs Bella with the calm
settings of his Glym films (279 characters; Kokoro had said "Stuck?" as "Stock?"); the reel has two halves,
the second at five times speed through ten sets, so the web at the end holds 35 ends, 2.5 steps deep on
average and 4 at the deepest; it opens on the sixteen pictures, close. The sound was checked: the narrator
and the game never overlapped, and the make script now stops if two voices ever would. About 51 seconds.

The third cut, the same day. The owner: "this is bad... supress the voice from the app and you tell what is
that you are clicking", and "the vocabulary app's details I had given was not for you to replicate (the wooden
background) but to be inspired and make better than that". So: one voice, the narrator, saying each picture as
the finger touches it (timed by Whisper), with quiet sounds made here under her; and a new set of the game's
own, no desk: a deep violet studio in the game's colours, the phone standing in the light, the sixteen real
pictures flying into it in the opening, and his web growing at the close as a 3D constellation of his own
pictures joined by threads of light (`tools/insta/insta_scene.py`, `insta_web.py`). About 43 seconds.

The fourth cut, the same day, after a review of the third pasted by the owner ("the clue frame is mostly hidden
behind the 'Stuck?' caption. Let it show for a beat longer so people can read..."): once the clue appears, the
words over the top, the dark band and the small name all lift, the camera goes close on the clue, and the
narrator reads it aloud (one new line, about 60 characters of ElevenLabs; the film checks it is the clue the
game shows). About five seconds on the clue alone. Also fixed: a new film of the game now replaces the phone's
screen track whole (the old frames had been kept where the numbers matched). About 46 seconds.

### Room for the set on a phone (24 Nov, night)
The owner played on his phone and sent two pictures: the explanation "takes away too much vertical space
and make it less fun to play", and the line "Yes! Plants" used room that "can be used better".
- **The explanation can be kept small.** A small arrow on it puts it away; a small book then stands in
  the question bar, and a touch on it brings the words back. The choice is remembered on the device. The
  explanation is still spoken either way.
- **The answer to a guess** ("Yes! Plants", "So close", "Not quite") no longer has a line of its own. It
  appears over the middle of the set, stays a moment and fades. It never stands in the way of a touch.
- Tests: `test/room_on_a_phone_test.dart` (2), at 360 by 640.

Seen in that run and not fixed: "Wolf spider" was turned away as "Wolf again, or a part of it". The
rule that stops "Pumpkin seeds" when Pumpkin plant is there reads any name that begins with a name in
the game as the same thing.

### The Vegetable plants set, after the owner was caught by it (24 Nov)
He played it and could not tell the last two groups apart ("you help me. haha").
- Ladies finger is with the fruit now: his word, kept in the catalogue with the reason (new command
  `catalogue.py set NAME FIELD VALUE --why`).
- The job found a plant for the other group: Cowpea, drawn with long pods, one open. No fourth one that
  a four-year-old already knows passed, so a well-known one that may be new to him was allowed. Cluster
  bean was refused: its picture could not be told from Cowpea's.
- **The group "The seeds or pods" is now named "The seeds".** With pods in its name no clue could tell it
  from the fruit, since a ladies finger is a pod too. This changes a wording the owner approved on 6 Oct;
  it is in the dictionary's history and is his to reverse.
- Clue writing, for every group from now on: the writer and the checker see the things of the other
  groups, and a second or third clue that would fit one of them is refused. Three tries. Both groups have
  new clues ("You can see the little seeds inside when you cut it open" against "We take these out and
  cook them, not the soft juicy part around them"), recorded with Kokoro. The other 59 groups keep their
  old clues until they are written again (`python tools/content/group_words.py --again`, about Rs 10).

### Clues for every group under the new rule, and kept fit from now on (24 Nov)
The owner asked for the other groups' clues to be written again, and whether clues for what is added
later are made in a solid way.
- **Written again** (Rs 13.05, 63 groups): 37 groups have new clues (27 with a new explanation too). **25
  keep their old clues**, because three tries at new ones were all refused by the stricter check; they are
  marked in the catalogue (`new_clues_refused`, with the reason). These include the four first groups and
  most kinds of animal. Not yet looked into: whether the check is too strict for such broad groups or the
  writer too weak. One group (wild land birds) has no explanation.
- **For what is added later:** after every run of the job the words of new groups are written by the same
  rule (writer and checker see the neighbours' things; a later clue that fits a neighbour is refused;
  three tries) and spoken with Kokoro. And words are now **kept fit**: each group's words carry a mark of
  the things they were written for; when the group's own things or a neighbour's change, the clues are
  checked against the things as they stand and written again only if one no longer holds. New clues that
  are refused never push out old ones that were kept. (`written_for`, `still_fit` in
  `tools/content/group_words.py`.)

### A group left one short is tried once more (24 Nov)
While the owner played, the helper made "Make music with it" (question: "How does this toy make its
sound?", 13 instruments, Rs 39.7) and it ended one thing short: the toy synthesizer's picture failed, and
the set waited. Now, in the same run, a group left short only because a picture failed gets more names,
their facts and their pictures, once. The set was then finished by hand (Rs 6.4): fifteen sets.
Still true: while the helper is making a set, the data on disk is mid-change for a few minutes (a new
clue may have no recording yet; the game then uses the device's voice).

### Twelve pictures on one sheet (24 Nov)
The owner asked for a grid of 3 by 4 to save cost. The picture tools now draw and cut a sheet that is
not square (`rows` and `cols` in `tools/pictures/plan.json`; `layout_rows` in its style). One trial,
Rs 17: twelve animals already in the game, drawn by their own lines. All twelve cut cleanly and the
vision check named each one. A tile comes out about 700 to 900 pixels across (900 to 1,050 from a sheet
of nine); the game shows 384. Rs 1.4 a picture in place of Rs 1.9. The comparison is
`tools/pictures/preview/trial_3x4_compare.png`. The trial tiles are set aside, not in the game. The job
does not use sheets of twelve yet.

### A picture of what the game holds (8 Oct)
- `docs/game_map.png`: a map of the game, made in Blender. The seed is in the middle, the four kinds of
  thing around it, and the circles inside each kind on the outer ring. A board a child can open is a
  coloured platform with four tiles, one from each of four of its groups. A group with no board inside it
  yet is a small grey pad with one tile. Each carries its name and how many things it holds.
- `docs/game_map.blend` is the Blender scene, for opening and changing by hand. The tiles on it are the
  game's own pictures in `Assets/pictures/`, linked, not copied.
- The picture is made from the game's own data, so it can be made again as the game grows:
  `tools/illustration/game_map_data.py` asks the board maker what can open and writes `game_map.json`;
  `tools/illustration/game_map_blender.py` builds the scene and renders it. It costs nothing.
- It shows the game as it stood on 8 Oct: 243 things, 13 boards. It does not update itself.

### A film of how the game is played (8 Oct)
- `docs/how_the_game_is_played.mp4`: 1920 x 1080, 2 min 48. The owner asked for it,
  with his Glym film as the thing to be parallel to. The film file is not in git; what makes it is.
- **The game in it is the game.** `tools/film/film_game_test.dart` starts the game's own screen with the
  things, pictures, clues and explanations as shipped, on a screen the size of a small tablet, plays it by
  presses a finger would make, and saves every frame. The boards are dealt from a fixed seed, so it can be
  made again. Every sound of the game in it is the clip the game asked for, at the moment it asked.
- **Drawn by the film:** the tablet's frame, the dot where the finger is, the narrator's line, a box with
  the words the game is saying (for a viewer with the sound off), the rings on the map, the two cards.
- **The narrator** is Kokoro's `bm_george`, a different voice from the game's own, from the owner's
  installation, used where it stands. His lines are in `tools/film/how_it_is_played.voice.json`.
- **What it shows:** a touch says a name; four that belong become a bar and the game says why; a wrong
  guess; two clues; the board done; Dig deeper into Animals, then Mammals; Next board where nothing is
  deeper; the map of the whole game with the path just played ringed.
- Four stretches of play are left out, each with a dissolve. It was made without hearing it.
- `tools/film/README.md` says what is real and what is drawn, what to check by ear, and how to change it.
- `tools/illustration/game_map_blender.py` now also writes where each circle stands in the picture
  (`game_map_points.json`), which the film reads.

---

## 3. The owner's rulings, in order

**6 Oct 2026**
- Realistic pictures on plain white. Originals kept out of the main project.
- Research and drafting must be scripts, not chat sessions. Sources: Wikipedia, the Natural History
  Museum, the American Museum of Natural History, Kew for plants. No fan wikis, film or toy sites.
- The catalogue is the master record. Which groups offer "Dig deeper" is never hand-decided.
- A cap he approves is a hard cap. With none named: 10 rupees a step, hard, and the spend is reported.
- Everyday things suitable for a four-year-old go in without asking. Religious places are not sensitive.
- Shop, Bridge and Tower count as buildings. Maize counts as a vegetable plant; the scientist's answer is
  kept in an academic field.
- Vegetable plants, Vehicles and Things in the house approved. Trees held: one tree gives several things.

**7 Oct 2026**
- Stop asking for routine decisions. Rules decide; report with a digest; he can undo anything.
- Fields come from a library of real questions. The model chooses and does not invent.
- Real, teachable distinctions only. Never colour or size.
- Birds a child in India sees often come first.
- Two functions: `make_board` and `fetch_nodes`. Never a shallow board, no filler, no surface fields.
- Kokoro for voices, from his own folder only.
- The four-group rule stays. The three-way splits of Reptiles, Fish and Water are parked for the
  odd-one-out and true-or-false games.
- A group must not be spotted by a word its labels share: the music toys are shown and spoken as Drum,
  Flute, Piano, Xylophone and Guitar.
- Port drawn again as a harbour with docks and cranes.
- Clues and explanations, for each group.

**23 Nov 2026**
- "Can you save some vertical space?": done (see section 2).
- Breadth and depth by mastery, like a recommender: four boards in five go deeper where he has shown
  mastery, one in five to a set he has not. This replaces "a well-rounded child, not a specialist: the
  branch he has visited least" of 6 Oct, which now lives on only in the one in five. The job follows the
  same rule, and the engine's depth gap no longer holds back a circle inside what he has mastered.
- His results reach this machine as the file a grown-up saves from the game, as before.
- The job runs by itself once a week, at most 200 rupees a week, and nothing goes to the live site without
  his yes.

**24 Nov 2026**
- "No one does it for prehistoric animals... that is hard coding. What I want is dynamically reaching all
  that. I gave you prehistoric as just an example." Nothing is special-cased by kind. Asked whether every
  thing should be drawn from what its sources say it looks like: "yes, build it for everything". His
  picture rule widens from "prehistoric animals are checked against sources" to every thing.
- **The direction, in his words: "there is a one game... data is dynamic."** The start and the sets under
  its four groups are shipped. After each set, the group "solved with most mastery and confidence" decides
  the next. A set that is not there is fetched (DeepSeek for facts, the image model for pictures) while
  he plays others. A buffer of "max 3 to 4 sets at any time"; "as one is used up... we prepare (either from
  the existing data or made from api calls)... just like how chess branches are assessed by engines". It
  is "as deep as wikipedia itself", "till virus to even covid and ebola in some line's end".
- Ties go to the group "the user attempted earliest". New things are "extension of what he has seen".
  The helper runs on this PC first. Rs 200 a day while it is a demo. Twelve pictures on a sheet.
- At least four sub-divisions; with six, "we can do combinations of that level". A set that could also be
  solved another way (by era, by eating habits) "must not be allowed".
- "dig deeper is not a choice for the user. this is a test feature." Automate is what the app is designed
  for; a button for it at the top. And a way to see "the web diagram of mastery so far". Both built.
- He pointed to his June documents for these exceptions. Found there and not built: the check where a
  model lists every grouping a sharp child might try (`PRD.md` IV.2), the ranking of groups by fewest
  wrong guesses, then earliest, then fastest (III.4), and preparing the likeliest next sets while he
  plays (VI.0). This replaces the weekly job and the two-day mastery rule of 23 Nov. Built on 24 Nov:
  see "One game, dynamic data" in section 2. The Sunday task is switched off (it can be switched on again
  in Windows Task Scheduler).

---

## 4. Job runs and what they cost

| Run | What it did | Rupees |
|---|---|---|
| 6 Oct, 01 to 04 | Building and testing the job on Buildings; Shop, Bridge and Tower added | 30.6 |
| 6 Oct, 05 to 09 | Vegetable plants: thirteen plants | 59.7 |
| 6 Oct, 10 to 12 | Maize, fifteen vehicles, twelve things in the house; three redraws | 76.2 |
| 7 Oct, 01 | Broom, Mop, Sponge drawn; every proposed field refused by a test that was too strict | 22.4 |
| 7 Oct, 02 | One field passed on padded groups and was withdrawn | 38.5 |
| 7 Oct, 03 | First run with the library: four fields; Mammals opened; 35 things | 115.6 |
| 7 Oct, 04 | Stopped by hand before it drew anything | 0.5 |
| 7 Oct, 05 | Birds opened | 12.0 |
| 7 Oct, 06 | Toys and Buildings opened; 19 things | 54.8 |
| 7 Oct, 07 and 08 | Top-ups; Places on land could not be filled | 17.5 |
| 7 Oct, 09 | Port drawn again | 5.2 |
| | **All job runs** | **433.0** |

Other spending, approximate: pictures before the job about 352; research and benchmarks about 90; clues
and explanations about 13.5; probes about 7. **About 900 rupees in all.** Kokoro costs nothing.

---

## 5. Taken out after looking, and why

All are kept in the catalogue, marked, with their pictures.

| Thing | Why |
|---|---|
| Pumpkin seeds | A part of Pumpkin plant, already in the game |
| Lady finger plant | Ladies finger plant again, under another spelling |
| Wet soil, Muck, Wet dirt | Other names for mud |
| Shrine | Its picture is a prayer cabinet in a house, not a building |
| Health centre | Its picture cannot be told from Clinic |
| Plain | Its picture cannot be told from Meadow |
| Ground | Its picture is a patch of soil |
| Cockatiel | Failed the familiarity check when asked again |
| Taxi stand | Its picture is a row of vehicles, not a building |
| Skipping rope, Hula hoop | Filed with toys we throw, kick or bat, and neither is |

Withdrawn field: "What happens when it gets wet?" for Rocks and soil. It had passed on groups padded with
other names for mud.

- **24 Nov, evening.** Three limits he foresaw, and general use. (1) "we can have more than 4. and we
  will have to have combinations of them to cover testing each"; with five, "to test 5th item, we might
  reuse 3 which are already used"; with six, "I prefer getting it done in 2 rounds". (2) Some branches
  end: "delta varient... there is no more below that". (3) "Virus, Pluto, Schrödinger's cat, Centaur,
  Photon... things resist binary classification"; "we will have to force this in everything node...
  without this we will lose real richness in the long run". And: "don't worry about my son now... we
  are departing to the general use now. so proceed with whatever is needed... also document them."
  See `DESIGN.md`.

---

## 6. Open

**Waiting for the owner**
- The playtest fixes for Peacock, Mustard, Horse and Rabbit, and the weak toys. They did not reach the
  assistant, so nothing was changed for them.
- His own test of the end-of-board button, the clue button, the explanations and the clips in a browser.
- Listening to the fourteen flagged names, the five renamed toys, and the 200 clue and explanation clips.
- A glance at the picture review sheets in `tools/pictures/preview/`.
- Watching the film with the sound on. It was made without hearing it: `tools/film/README.md` lists what
  to listen for.
- A decision the film brought up: the explanation of the last group found stays at the foot of the screen
  until the next group is found. With a clue showing too, the lowest row of pictures is partly under them
  on a small tablet. Nothing was changed. One way: let the explanation leave when he touches the next
  picture.

- **Glass is filed under the article about glass the material** (since 6 Oct), so the pages it was
  settled from are not about a drinking glass. Its look is now drawn from its typical look; its fields
  could be settled again from the right page.
- The weekly run uses the progress file a grown-up last saved into `tools/job/progress.json`. None has
  been saved yet, so until one is, the job treats every open board as solved and knows nothing of his
  mastery.

- **Land grazers has no set** (see section 2): there are not four groups of four well-known plant-eating
  dinosaurs by any question tried. The bar for "well-known" is 0.4 (`WELL_KNOWN_ENOUGH` in
  `tools/prepare_next.py`); lowering it lets lesser-known dinosaurs in. The owner's to say.
- A sharp child could sort one sample in three of Animals and of Vehicles by number of legs or wheels
  (the clever-kid check). The game's own test cannot see this, because legs and wheels are not stored.
- The helper's choice of the next set to make has only been driven by test progress, not by a child.

**Closed for a reason**
- Places on land: only Beach, Island and River bank are familiar land beside water. No filler was added.
- No field passes for: Rocks and soil, Things in the sky, Water, Reptiles, Insects, Fish, Trees, Flowers,
  Grasses and grains, Tools.
- No clues yet for: Insects, Land grazers, Trees, Grasses and grains, Buildings. No explanation yet for
  those and eight more. Running `python tools/content/group_words.py` tries them again.
- Deeper circles wait behind the depth rule. Amphibians has three things and stays off the board.

**Agreed, not built**
- The odd-one-out and true-or-false games.
- An AI review of every board's groupings as text, with corrections applied, logged and undoable. The
  owner said later, not now.
- The spoken question, naming another real grouping, greeting a returning thing.
- Sending saved progress from the device by itself. Today a grown-up saves the file.
- A timetable for the job. Each run is still one command.
- Circles of prehistoric animals, which need the feature research first.

**Known flaws, accepted**
- Tylosaurus has a pale knob on its snout tip. Brontosaurus has a short tail.
- On plain white nothing shows size: Titanoboa looks like an anaconda, Vasuki indicus like a python.
- The Star tile stays on its dark patch, by the owner's choice.
- `PRD.md` is out of date. The old data (`Assets/data/animals/`) and old scripts (`tools/generate/`) stay
  until the first child has played the new version.

---

## 7. Commands

| To do this | Run this |
|---|---|
| Start the game | `flutter run -d web-server --web-port 8123 --web-hostname 127.0.0.1`, then open http://localhost:8123 |
| See what the job would do, spending nothing | `python tools/prepare_next.py --dry-run` |
| Prepare the next level | `python tools/prepare_next.py` |
| The weekly run (Sundays 11:00, at most 200 rupees a week) | runs by itself; its digest is in `tools/job/weekly/LATEST.md`. By hand: `python tools/job/weekly.py`; plan only: `--dry-run`; register again: `--install` |
| Take a run back | `python tools/prepare_next.py --undo RUN` |
| Take one field back | `python tools/prepare_next.py --withdraw-field FIELD --why "..."` |
| Take one thing out | `python tools/catalogue/catalogue.py take-out "NAME" --why "..."` |
| Check the data | `python tools/content/guard.py` |
| See which circles can open | `python tools/catalogue/catalogue.py circles` |
| What waits for the owner; what the rules hold | `python tools/catalogue/catalogue.py queue` ; `... held` |
| How a thing looks, from its sources | `python tools/research/looks.py NAME ... --group "Animals > Birds" --cap-inr 5` (the job runs it by itself) |
| Serve the game with sets made ahead of the child | `flutter build web --pwa-strategy=none` once (and after the game's code changes), then `python tools/live/helper.py` and open http://localhost:8200 (`--lan` for a tablet on the same Wi-Fi; `--no-making` to spend nothing) |
| The owner's word on one value of one thing | `python tools/catalogue/catalogue.py set "NAME" FIELD VALUE --why "..."` |
| Make one named set by hand | `python tools/prepare_next.py --only CIRCLE --new-to-him --cap 90` |
| Write missing clues and explanations | `python tools/content/group_words.py` |
| Record missing voices | `python tools/voice/record_names.py` |
| Make the film again | `python tools/film/film_voice.py`, then `flutter test tools/film/film_game_test.dart --dart-define=SEED=40`, then `python tools/film/film_make.py` |
| Make the picture of the game again | `python tools/illustration/game_map_data.py`, then `blender --background --python tools/illustration/game_map_blender.py -- docs/game_map.png` |
| Run the tests | `flutter test` ; `python tools/job/selftest.py` ; `python tools/catalogue/selftest.py` ; `python tools/pictures/selftest.py` |

---

## 8. Day by day

**6 Oct 2026**
- Fresh start: dictionary version 1 and 105 things; the game switched to the new data.
- One style for each board, the one-clean-solution test, the expansion engine.
- Dictionary version 2: kinds of plant, nature and made thing.
- Picture pipeline, trial sheets, then a drawn tile for every thing. Originals moved to Git LFS.
- Solved groups show pictures.
- Research as scripts; the benchmark; grounded facts; hard caps.
- The catalogue.
- The one-command job, rehearsed on Buildings.
- Vegetable plants (version 3), then Vehicles and Things in the house (version 4).

**7 Oct 2026**
- Saved progress on the device.
- The system runs itself: the four tests, the digest, undo.
- The field library. Mammals and Birds opened by the rules.
- The library strengthened; Toys and Buildings opened.
- `make_board` and `fetch_nodes`; the end-of-board button; the parallel board; orders.
- Every name recorded with Kokoro.
- The owner's rulings: four groups stay; Port redrawn; the music toys renamed.
- Clues and explanations.

**8 Oct 2026**
- This record started.
- A picture of what the game holds, made in Blender: `docs/game_map.png`.
- A film of how the game is played: `docs/how_the_game_is_played.mp4`. The card that ends a board now
  comes onto the screen by itself.

**23 Nov 2026**
- Less height spent on the game's screen: the title bar, the question, the found groups, the card
  that ends a board.
- Mastery on the device; the button after a board goes deeper where he has shown mastery four times in
  five; the job orders its work the same way; a weekly run of the job, 200 rupees a week at most.
- Fixed: `prepare_next.py --progress FILE` stopped with an error for any file named on the command line.

**24 Nov 2026**
- No hard-coding: the job no longer names any kind of thing; every thing is drawn from what its sources
  say it looks like, and checked against them. Deeper dinosaur circles are planned like any other.
- The owner restated the direction: one game, dynamic data, a buffer of prepared sets (see section 3).
- A trial sheet of twelve pictures: it works, at Rs 1.4 a picture.
- One game, dynamic data: the ranking and the lines, the helper, the live link, the clever-kid check;
  the first set made while "playing" (Wild animals on land).
- The owner played it and was caught by Vegetable plants: the set, its clues and the clue writer fixed.
- Automate at the top, on by default; the web of what he has found. Spent on the day: about Rs 110.
- Breadth and depth, counted on his own web; faint rings; "your web grew".
- A small picture of his web beside Next, as the child's way in.
- The web made to look its best, and saved as a picture; a group left one short is tried once more;
  "Make music with it" finished. Spent on the day by the helper's ledger: Rs 136 of 200.
- A small picture of his web beside Next; clues for every group under the new rule (Rs 13).
- Evening: more kinds than four in the fewest sets, the end of a branch, and "in between", in the game;
  `DESIGN.md` written. The job now finds the end of a branch by counting (trials: Rs 0.3).
- Night: the job can widen a place; Animals gained "Arachnids" (three things so far, Rs 27.8); the two
  keys for "in between" tried (Rs 3). The owner raised the concentric-circles paradigm itself.
- Late night: the small proof of circles that cross, built: one question asked of every animal it fits,
  a place named by its circles, more than one question at a place (about Rs 3.5 with the clue work).
  The game on the phone over Wi-Fi. Spent on the day by the helper's ledger: Rs 165 of 200.
- After his first play on the phone: the explanation can be kept small, and the answer to a guess fades
  over the middle of the set.
- The map of places, step 1: one builder, one file, and a test that it agrees with the game. Nothing spent.
- Step 2: the game reads the map and has no rule of its own about places.
- Steps 3 to 5, while the owner was away for an hour: the helper and the job read the map; the page of
  the whole map at `/map`; things stored by place. Nothing spent beyond the helper's own few paise.
