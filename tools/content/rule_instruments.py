"""The owner's ruling of 29 Nov 2026: "musical instruments are not toys".

Asked how, he chose: the real instruments become their own kind under Things people make, "Musical
instruments", beside Vehicles, Tools and Buildings; the toy versions (toy piano, toy drum, toy flute...) stay
toys, under "Make music with it". The question "How does it make its sound?" (it was "How does this toy make
its sound?") is asked of any made thing it fits, so the real instruments and the toy ones both keep their
answers. Nothing is deleted: each thing that moves keeps a note of what it was.

Done once, through the catalogue's guard (the dictionary goes up a version, and every thing is stamped
against it). The new group's clues and explanation are then written by tools/content/group_words.py.

    python tools/content/rule_instruments.py            show what would change
    python tools/content/rule_instruments.py --apply    change it
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "tools/catalogue"))
import catalogue as cat  # noqa: E402

RULED = "2026-11-29"
WORDS = "musical instruments are not toys"
# the real instruments; the toy versions, and the whistle (in everyday use a signal more than an instrument),
# stay toys
INSTRUMENTS = ["banjo", "cymbals", "harmonica", "harp", "kazoo", "lute", "pan_pipes", "recorder", "tambourine",
               "triangle", "ukulele", "organ", "sitar", "trumpet", "violin"]


def new_dictionary(d: dict) -> dict:
    d = json.loads(json.dumps(d))
    d["version"] += 1
    made = d["fields"]["kind_of_made_thing"]
    made["values"]["instrument"] = "Musical instruments"
    made.setdefault("ruled", []).append({"on": RULED, "by": "the owner", "words": WORDS,
                                         "what": "a value of its own, 'Musical instruments'; toy versions stay toys"})
    sound = d["fields"]["how_it_makes_sound"]
    sound["crossed"] = sound.get("crossed", []) + [{
        "on": RULED, "now_asked_of": {"kind_of_thing": "made_by_people"}, "was_asked_of": dict(sound["expected_on"]),
        "why": f"the owner, {RULED}: \"{WORDS}\"; the real instruments left Toys, the toy versions stayed, and both "
               "keep their answer"}]
    sound["wording"] = "How does it make its sound?"
    sound["expected_on"] = {"kind_of_thing": "made_by_people"}
    sound["where_it_fits"] = True
    d["status"] = (f"version {d['version']}. Versions 1 to 4 were approved by the owner. Since 7 Oct 2026 a field is "
                   "added by the rules when it passes the four tests, and the digest of the run that added it says so. "
                   f"Version {d['version']}: the owner's ruling of {RULED}, \"{WORDS}\". The game reads this file.")
    return d


def change(entries: dict, version: int, dictionary: dict):
    labels = dictionary["fields"]["how_we_play_with_it"]["values"]
    for key in INSTRUMENTS:
        entry = entries[key]
        fields = entry["fields"]
        assert fields.get("kind_of_made_thing") == "toy", key
        was = fields.pop("how_we_play_with_it", None)
        fields["kind_of_made_thing"] = "instrument"
        notes = entry.setdefault("notes", {})
        notes.pop("how_we_play_with_it", None)
        notes["kind_of_made_thing"] = (f"The owner's word of {RULED}: \"{WORDS}\". It was 'Toys'"
                                       + (f", played with by '{labels.get(was, was)}'" if was else "") + ".")
        print(f"  {entry['name']}: Toys -> Musical instruments")
    for entry in entries.values():
        if entry.get("reviewed") == version - 1:
            entry["reviewed"] = version       # read against the new version: only these changed, and the sound question widened


def main():
    apply = "--apply" in sys.argv
    before = cat.read_json(cat.DICTIONARY)
    after = new_dictionary(before)
    print(f"dictionary {before['version']} -> {after['version']}: 'Musical instruments' added; "
          f"\"{after['fields']['how_it_makes_sound']['wording']}\" asked of any made thing it fits")
    if not apply:
        change(json.loads(json.dumps(cat.load()["things"])), after["version"], before)
        print("(not applied: run with --apply)")
        return
    saved = cat.DICTIONARY.read_text(encoding="utf-8")
    cat.write_json(cat.DICTIONARY, after)
    try:
        with cat.changing(f"the owner's ruling of {RULED}: {WORDS}") as catalogue:
            change(catalogue["things"], after["version"], before)
            catalogue["dictionary_version"] = after["version"]
    except SystemExit:
        cat.DICTIONARY.write_text(saved, encoding="utf-8")       # the guard refused: the dictionary as it was
        raise
    print("applied")


if __name__ == "__main__":
    main()
