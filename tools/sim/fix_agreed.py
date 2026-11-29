"""Fix the facts both checkers found wrong, where it is safe (the owner, 29 Nov 2026: "use both and fix the 37
they agree on").

Round 0 of the text simulation was checked twice: by OpenAI (gpt-4.1, round 0) and by DeepSeek v4 pro
(round 0-pro). 37 facts were found wrong by both. Read one by one, 23 are fixed here; 14 are held, because
applying them would make the data wrong or break a set for reasons the checkers could not see (HELD below,
each with its reason). Every change goes through the catalogue's own `changing()`, so the guard runs and the
game's copy is written again; each fact keeps a note of why it changed and what it was.

    python tools/sim/fix_agreed.py            show what would change
    python tools/sim/fix_agreed.py --apply    change it
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "tools/catalogue"))
import catalogue  # noqa: E402

REMOVE = "(remove: the question does not apply)"

# thing, field -> the value both checkers gave (REMOVE where both said the question does not apply)
FIX = {
    ("peacock", "pet_farm_or_wild"): "wild_land",
    ("peacock", "pet_farm_or_wild_of_bird"): "wild_land",
    ("goldfish", "pet_farm_or_wild"): "pet",
    ("coconut_tree", "part_we_eat"): "fruit",
    ("khus_grass", "part_we_eat"): "under_the_ground",
    ("maize_plant", "kind_of_plant"): "grass_grain",
    ("spinosaurus", "kind_of_dinosaur"): "swimmer",
    ("bay", "kind_of_nature"): "water",
    ("backwater", "kind_of_nature"): "water",
    ("waterfall", "kind_of_nature"): "water",
    ("runoff", "kind_of_nature"): "water",
    ("sewage", "kind_of_nature"): "water",
}
for tree in ("ashoka_tree", "banyan_tree", "bougainvillea_plant", "dahlia_plant", "gulmohar_tree", "hibiscus_plant",
             "marigold_plant", "peepal_tree", "reed", "silk_cotton_tree", "teak_tree"):
    FIX[(tree, "part_we_eat")] = REMOVE

HELD = {
    "mosasaurus, kronosaurus, mixosaurus, tylosaurus (Dinosaurs -> Reptiles)":
        "The game counts them as everyday 'dinosaurs' on purpose and already records that science disagrees "
        "(dinosaur_academic: false). Moving them is the owner's open ruling on prehistoric reptiles, and it would "
        "leave the Dinosaurs set without its Swimmers kind.",
    "crane (twice), stork, ibis (wild in water -> wild on land)":
        "The game's own meaning of 'wild animals in water' includes animals that live right beside water "
        "(its clues say so). The checkers saw only the question, not that meaning.",
    "organ, pan pipes, sitar (Toys -> ?)":
        "The checkers agree it is wrong but not on what is right (OpenAI: things in the house; pro: does not "
        "apply), and instruments as toys is the owner's open ruling.",
    "gumbo (nature -> things people make)": "Both read it as the stew. In the game it is the sticky clay soil.",
    "subway (Buildings -> Vehicles)": "Both read it as the metro. In the game it is the walkway under a road "
                                      "(what people do there: cross).",
    "paddy field (nature -> ?)": "The checkers disagree on what is right (OpenAI: plants; pro: things people make).",
}


def remember(entry: dict, text: str):
    """A note on a fact that was taken away: notes on a field need the field, so it goes on the general note."""
    notes = entry.setdefault("notes", {})
    notes["general"] = (notes["general"] + " " if notes.get("general") else "") + text


def main():
    apply = "--apply" in sys.argv
    dictionary = catalogue.read_json(catalogue.DICTIONARY)["fields"]
    o = json.loads((HERE / "out/round_0/facts.json").read_text(encoding="utf-8"))["facts"]
    p = json.loads((HERE / "out/round_0-pro/facts.json").read_text(encoding="utf-8"))["facts"]
    both = {k for k in o if o[k].get("verdict") == "stored wrong" and p.get(k, {}).get("verdict") == "stored wrong"}
    covered = {f"{t}|{f}" for t, f in FIX}
    print(f"found wrong by both: {len(both)}; fixed here: {len(covered & both)}; held: {len(both - covered)}")
    assert covered <= both, covered - both

    def change(entries: dict):
        for (thing, field), value in FIX.items():
            entry = entries[thing]
            before = entry["fields"].get(field)
            definition = dictionary[field]
            spelled = lambda v: definition["values"].get(str(v), str(v)) if not isinstance(v, list) else " or ".join(
                definition["values"].get(str(x), str(x)) for x in v)
            if value == REMOVE:
                entry["fields"].pop(field, None)
                now = "does not apply"
            else:
                assert value in definition["values"], (field, value)
                entry["fields"][field] = value
                now = definition["values"][value]
            note = (
                f"Fixed on 29 Nov 2026: both checkers of the text simulation (OpenAI gpt-4.1 and DeepSeek v4 pro) "
                f"found '{spelled(before)}' wrong and gave '{now}'; the owner said to fix the facts both agree on. "
                f"(tools/sim, round 0)")
            if value == REMOVE:
                remember(entry, f"'{definition.get('wording')}': {note}")
            else:
                entry.setdefault("notes", {})[field] = note
            print(f"  {entry['name']}: {definition.get('wording')} {spelled(before)} -> {now}")
            # a scientist's answer is kept only where it differs from the everyday one (the dictionary's rule)
            academic = f"{field}_academic"
            if academic in entry["fields"] and entry["fields"][academic] == entry["fields"].get(field):
                entry["fields"].pop(academic)
                older = entry.get("notes", {}).pop(academic, None)
                if older:
                    remember(entry, f"(Its earlier note on the scientist's answer: {older})")
                remember(entry, f"'{dictionary[academic].get('wording')}': taken away on 29 Nov 2026, as the everyday "
                                "answer now agrees with the scientist's, which is kept only where the two differ.")
                print(f"    and its scientist's answer, now the same as the everyday one, is taken away")

    if apply:
        with catalogue.changing("tools/sim/fix_agreed.py") as cat:
            change(cat["things"])
        print("applied; the game's copy was written again")
    else:
        change(json.loads(json.dumps(catalogue.load()["things"])))
        print("(not applied: run with --apply)")
    print("\nheld:")
    for what, why in HELD.items():
        print(f"  {what}: {why}")


if __name__ == "__main__":
    main()
