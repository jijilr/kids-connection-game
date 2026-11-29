"""The weekly audit: every fact in the base data answered again, blind, as the job checks a new one.

The owner, 29 Nov 2026, on the loop built into the job: "as we won't have these kind of opportunity to sit
and fix in the future". The job now checks every fact it writes (tools/job/second_opinion.py). This looks
over everything already there, once a week, the same way: DeepSeek v4 pro answers each fact without seeing
it, and where the two differ OpenAI is shown both and says which is right. Two answers of three decide.

What it does with what it finds (the owner's rule: the system runs itself and reports):
  - a fact two of three say is wrong is changed, through the catalogue's guard, with a note of what it was,
    but only a plain change of one answer for another. Taking a fact away ("does not apply"), or replacing
    a "fits more than one" that was set on purpose, is reported for a look and never done by machine: the
    first dry run (29 Nov 2026) would have taken Gumbo, the clay, for a food, and made the coconut palm a
    true tree to a scientist;
  - a fact the owner set himself, or of a thing he listed or approved, is never changed: a disagreement with
    it is only reported;
  - what cannot be settled is reported, and left as it is;
  - the report goes to tools/sim/rounds/audit_<date>/, and one commit holds it all. Never a push.

Answers are kept (out/audit/cache.json), keyed by everything the checker was shown about a fact, so a week
pays only for facts that are new or whose question, meaning, rulings or thing changed. A hard cap holds the
whole audit: the owner's Rs 50 a round, and never more than what is left of the week's money.

    python tools/sim/audit.py                 audit, fix, report, commit
    python tools/sim/audit.py --dry-run       audit and report what it would change; change nothing
    python tools/sim/audit.py --cap 20        under another hard cap, in rupees
"""
import argparse
import datetime
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for folder in ("tools/research", "tools/job", "tools/catalogue", "tools/content"):
    sys.path.insert(0, str(ROOT / folder))
import reslib  # noqa: E402
import second_opinion as so  # noqa: E402
import catalogue as cat  # noqa: E402

OUT = HERE / "out/audit"
CACHE = OUT / "cache.json"
CAP_INR = 50.0
CHECKED = {"in the game", "held by the rules", "kept for later"}
OWNER_SAID = "The owner's word"


def facts_now(catalogue: dict, dictionary: dict) -> list:
    out = []
    for key, entry in sorted(catalogue["things"].items()):
        if entry.get("status") not in CHECKED:
            continue
        fields = {f: v for f, v in (entry.get("fields") or {}).items()
                  if f in dictionary["fields"] and not dictionary["fields"][f].get("withdrawn")}
        titles = [p.get("title") for p in (entry.get("sources") or {}).get("pages", [])]
        # the owner's own word on a fact, or a thing he listed or approved himself: a disagreement is reported,
        # never acted on (the fix of 29 Nov 2026 changed his ruling on maize, and his list's Spinosaurus)
        his = "owner" in str(entry.get("source", ""))
        for f in so.facts_of_thing(key, entry["name"], fields, titles):
            f["owner_set"] = his or str((entry.get("notes") or {}).get(f["field"], "")).startswith(OWNER_SAID)
            out.append(f)
    return out


def shown(f: dict, dictionary: dict, rules: dict, model: str) -> str:
    """Everything the checker is shown about one fact: its key in the cache."""
    text = "|".join([model, so.SYSTEM, json.dumps(rules, sort_keys=True),
                     so.question_block(f["field"], dictionary["fields"][f["field"]], rules), so.thing_line(f, dictionary)])
    return hashlib.sha1(text.encode("utf-8")).hexdigest()


def audit(cap_inr: float, dry: bool) -> dict:
    config = reslib.read_json(reslib.CONFIG)
    dictionary = cat.read_json(cat.DICTIONARY)
    catalogue = cat.load()
    rules = so.rulings()
    facts = facts_now(catalogue, dictionary)
    cache = reslib.read_json(CACHE, {"blind": {}, "tie": {}})
    spend = reslib.Spend(config, cap_inr / config["inr_per_usd"])
    blind_model = config["second_opinion"]["blind"]["model"]
    keys = {f["id"]: shown(f, dictionary, rules, blind_model) for f in facts}

    # 1. the blind answers, for what has not been answered as it now stands
    todo = [f for f in facts if keys[f["id"]] not in cache["blind"]]
    stopped = ""
    try:
        for i in range(0, len(todo), 200):          # saved as it goes: a stop at the cap keeps what was paid for
            got = so.blind_answers(todo[i:i + 200], dictionary, rules, spend, config)
            for f in todo[i:i + 200]:
                if f["id"] in got:
                    cache["blind"][keys[f["id"]]] = got[f["id"]]
            OUT.mkdir(parents=True, exist_ok=True)
            reslib.write_json(CACHE, cache)
    except SystemExit as stop:
        stopped = str(stop).split(". What was")[0]

    # 2. where the blind answer differs from what is stored: the tie-break, once for each such pair
    differ = []
    for f in facts:
        second = cache["blind"].get(keys[f["id"]])
        if second is not None and second != f["draft"]:
            differ.append(dict(f, second=second, tie_key=f'{keys[f["id"]]}|{f["draft"]}|{second}'))
    asked = [f for f in differ if f["tie_key"] not in cache["tie"]]
    if asked and not stopped:
        try:
            got = so.tie_breaks(asked, dictionary, rules, spend, config)
            for f in asked:
                if f["id"] in got:
                    cache["tie"][f["tie_key"]] = list(got[f["id"]])
            reslib.write_json(CACHE, cache)
        except SystemExit as stop:
            stopped = str(stop).split(". What was")[0]

    answered = sum(1 for f in facts if keys[f["id"]] in cache["blind"])
    result = {"date": datetime.date.today().isoformat(), "facts": len(facts), "answered": answered,
              "asked_now": len(todo), "agree": answered - len(differ), "change": [], "owner_set": [], "unsettled": [],
              "to_look_at": [],
              "draft_kept": 0, "spent_inr": round(spend.usd * config["inr_per_usd"], 2), "cap_inr": cap_inr,
              "stopped": stopped}
    for f in differ:
        pick, why = cache["tie"].get(f["tie_key"], (None, "the tie-break could not be had"))
        row = {"id": f["id"], "name": f["name"], "field": f["field"], "stored": f["draft"], "second": f["second"], "why": why}
        if pick == "draft":
            result["draft_kept"] += 1
        elif pick == "second" and f["owner_set"]:
            result["owner_set"].append(row)
        elif pick == "second" and "several" not in (f["draft"], f["second"]) and f["second"] != "n/a":
            result["change"].append(row)
        elif pick == "second":
            result["to_look_at"].append(row)
        else:
            result["unsettled"].append(dict(row, pick=pick))
    return result


def apply(changes: list) -> tuple:
    """Change what two answers of three say, through the catalogue's guard. A change the guard refuses is
    tried alone, and left out if it is still refused. Returns (made, refused)."""
    dictionary = cat.read_json(cat.DICTIONARY)["fields"]

    def change(entries: dict, row: dict):
        key, field = row["id"].split("|", 1)
        entry, definition = entries[key], dictionary[field]
        label = lambda c: definition["values"].get(c, so.OTHER.get(c, c))
        note = (f"Changed by the weekly audit of {datetime.date.today().isoformat()}: it was '{label(row['stored'])}'; "
                f"DeepSeek v4 pro, answering blind, said '{label(row['second'])}', and OpenAI agreed: {row['why']}")
        value = so.stored(row["second"])
        notes = entry.setdefault("notes", {})
        if value is None:
            entry["fields"].pop(field, None)
            notes.pop(field, None)
            notes["general"] = (notes.get("general", "") + " " if notes.get("general") else "") + \
                f"'{definition.get('wording')}' taken away: " + note
        else:
            entry["fields"][field] = value
            notes[field] = note
        twin = f"{field}_academic"      # a scientist's answer is kept only where it differs
        if twin in entry["fields"] and entry["fields"][twin] == entry["fields"].get(field):
            entry["fields"].pop(twin)
            older = notes.pop(twin, None)
            notes["general"] = (notes.get("general", "") + " " if notes.get("general") else "") + \
                f"Its scientist's answer, now the same as the everyday one, was taken away by the audit." + \
                (f" (Its note: {older})" if older else "")

    def attempt(rows) -> bool:
        try:
            with cat.changing("tools/sim/audit.py") as catalogue:
                for row in rows:
                    change(catalogue["things"], row)
            return True
        except SystemExit:
            return False

    if not changes or attempt(changes):
        return list(changes), []
    made, refused = [], []
    for row in changes:
        (made if attempt([row]) else refused).append(row)
    return made, refused


def report(result: dict, made: list, refused: list, dry: bool) -> pathlib.Path:
    dictionary = cat.read_json(cat.DICTIONARY)["fields"]
    label = lambda field, c: dictionary[field]["values"].get(c, so.OTHER.get(c, c)) if c else "nothing"
    folder = HERE / "rounds" / f"audit_{result['date']}"
    folder.mkdir(parents=True, exist_ok=True)
    found = len(result["change"]) + len(result["owner_set"]) + len(result["to_look_at"])
    rate = found / max(1, result["answered"])
    lines = [f"# Weekly audit, {result['date']}" + (" (a dry run: nothing changed)" if dry else ""), "",
             "Every fact answered again, blind, by DeepSeek v4 pro; where it differs from what is stored, OpenAI "
             "says which is right; two answers of three decide (`tools/sim/audit.py`).", "",
             "| | |", "|---|---|",
             f"| Facts | {result['facts']} ({result['answered']} answered; {result['asked_now']} asked this time, the rest kept from before) |",
             f"| Answered the same | {result['agree']} |",
             f"| Differed, and the stored answer was upheld | {result['draft_kept']} |",
             f"| **Found wrong** (two of three) | **{found}** ({rate:.1%}) |",
             f"| Changed | {len(made)}" + (f" ({len(refused)} refused by the catalogue's guard)" if refused else "") + " |",
             f"| To look at: a fact to take away, or a 'fits more than one' set on purpose (not changed) | {len(result['to_look_at'])} |",
             f"| The owner's own word, disagreed with (not changed) | {len(result['owner_set'])} |",
             f"| Not settled (left as it is) | {len(result['unsettled'])} |",
             f"| Spent | Rs {result['spent_inr']:.1f} of a hard cap of Rs {result['cap_inr']:.0f} |"]
    if result["stopped"]:
        lines += ["", f"Stopped early: {result['stopped']}. What was paid for is kept; the next audit goes on from there."]
    for title, rows in (("Changed" if not dry else "Would change", made if not dry else result["change"]),
                        ("Refused by the guard (not changed)", refused),
                        ("To look at (not changed by machine)", result["to_look_at"]),
                        ("The owner's own word, disagreed with (for him to look at)", result["owner_set"]),
                        ("Not settled", result["unsettled"])):
        if rows:
            lines += ["", f"## {title}", "", "| Thing | Question | Stored | Blind answer | Why |", "|---|---|---|---|---|"]
            for r in rows:
                q = dictionary[r["field"]].get("wording", r["field"])
                lines.append(f"| {r['name']} | {q} | {label(r['field'], r['stored'])} | {label(r['field'], r['second'])} | {r['why']} |")
    (folder / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    reslib.write_json(folder / "summary.json", {k: v for k, v in result.items() if k not in ("change", "owner_set", "unsettled")}
                      | {"found_wrong": len(result["change"]) + len(result["owner_set"]) + len(result["to_look_at"]),
                         "to_look_at": len(result["to_look_at"]), "changed": len(made),
                         "refused": len(refused), "owner_set": len(result["owner_set"]), "unsettled": len(result["unsettled"])})
    return folder


def commit(folder: pathlib.Path, made: list) -> str:
    """One commit, as the job makes: never a push; refused if a changed file holds anything like a key."""
    paths = ["tools/catalogue", "tools/content/review_queue.json", "Assets/data/things.json", "Assets/data/places.json",
             "Assets/data/places", "tools/sim/rounds"]
    git = lambda *args: subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True,
                                       encoding="utf-8", errors="replace")
    git("add", "--", *paths)
    staged = git("diff", "--cached").stdout
    secrets = [os.environ.get(k, "") for k in ("OPENAI_API_KEY", "DEEPSEEK_API_KEY", "ELEVENLABS_API_KEY")]
    if re.search(r"sk-[A-Za-z0-9_\-]{20,}", staged) or any(s and s in staged for s in secrets):
        git("reset", "-q")
        return "a changed file holds something shaped like a key: nothing was committed"
    if not git("diff", "--cached", "--name-only").stdout.strip():
        return "nothing to commit"
    done = git("commit", "-q", "-m", f"Weekly audit {folder.name[6:]}: {len(made)} fact(s) changed by two answers of three")
    return "committed" if done.returncode == 0 else f"the commit failed: {done.stderr.strip()[-200:]}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--cap", type=float, default=CAP_INR, help="a hard cap in rupees (at most the owner's Rs 50)")
    ap.add_argument("--no-commit", action="store_true")
    args = ap.parse_args()
    cap = min(args.cap, CAP_INR)
    result = audit(cap, args.dry_run)
    made, refused = ([], []) if args.dry_run else apply(result["change"])
    folder = report(result, made, refused, args.dry_run)
    print(f"audit: {result['answered']} facts answered ({result['asked_now']} asked now); "
          f"found wrong {len(result['change']) + len(result['owner_set']) + len(result['to_look_at'])}; changed {len(made)}; "
          f"to look at {len(result['to_look_at'])}; "
          f"refused {len(refused)}; owner's own word {len(result['owner_set'])}; unsettled {len(result['unsettled'])}; "
          f"spent Rs {result['spent_inr']:.1f}" + (f"; STOPPED: {result['stopped']}" if result["stopped"] else ""))
    print(f"report: {(folder / 'report.md').relative_to(ROOT)}")
    if not args.dry_run and not args.no_commit:
        print(commit(folder, made))


if __name__ == "__main__":
    main()
