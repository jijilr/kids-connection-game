"""The text simulation: are the facts behind the sets right, and can the sets be solved?

The owner, 29 Nov 2026: "Can we run it without images (some lite version) such that we can test the
underlying assumptions like peacock among domestic animals etc... let the current ai (deepseek)
generate all the combinations and later let another ai check and see how many sets contain these
sort of non sensical or incorrect ones... later lets change the prompt (or let the ai fix the data
we have so far), and re-run to see how accurate the second iteration compared to the first". His
cap: "go with openai, cap Rs 50 per round". No pictures are made or bought anywhere here.

The game never asks an AI for a set; it builds each one by code from facts about things (Peacock:
pet, farm or wild? -> "farm"). So a wrong set is always a wrong fact, and the facts are checked
once each, not set by set:

  deal     the game's own code deals sets in text (tools/sim/deal_test.dart). Free.
  facts    OpenAI answers every fact again WITHOUT seeing the stored answer; where it differs, it
           is asked once more, with both answers in random order, which is right. Paid.
  solve    OpenAI's small model plays a sample of the sets from the names alone, as a player would:
           a set it sorts another way is ambiguous even when every fact is right. Paid.
  report   facts wrong, sets with a wrong member (as often as the game deals them), sets solved;
           written to tools/sim/rounds/<round>/. Free.

    python tools/sim/sim.py all --round 0          deal, facts, solve, report
    python tools/sim/sim.py report --round 0

The cap is hard and covers the whole round, across runs: before each call the most it could cost
is set aside (tools/research/reslib.py), and the money spent is kept in the round's spend.json.
Keys are read from the environment and never printed or written.
"""
import argparse
import concurrent.futures as futures
import json
import pathlib
import random
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "tools/research"))
import reslib  # noqa: E402  the hard cap and the clients, as the job uses them

CATALOGUE = ROOT / "tools/catalogue/catalogue.json"
DICTIONARY = ROOT / "Assets/data/dictionary.json"
INR_PER_USD = json.loads((ROOT / "tools/research/config.json").read_text(encoding="utf-8"))["inr_per_usd"]
CAP_INR = 50.0            # the owner's cap for one round, 29 Nov 2026

# Prices set a little above OpenAI's list as last known ($2 / $8 and $0.40 / $1.60 a million
# tokens), so the money counted here is the most it can have been.
# The checkers that can be chosen (--checker). The owner asked on 29 Nov 2026 to see how many DeepSeek v4 pro
# catches compared to OpenAI; with its long thinking a full run was over the cap, and he chose "Now, without
# thinking". DeepSeek's prices are those of tools/research/config.json, at peak.
CHECKERS = {
    "gpt-4.1": {"provider": "openai", "model": "gpt-4.1",
                "usd_per_million_tokens": {"input_cache_hit": 2.5, "input_cache_miss": 2.5, "output": 10.0}},
    "deepseek-pro": {"provider": "deepseek", "model": "deepseek-v4-pro", "thinking": "disabled",
                     "usd_per_million_tokens": {"input_cache_hit": 0.044, "input_cache_miss": 1.32, "output": 3.96}},
}
CHECKER = CHECKERS["gpt-4.1"]
SOLVER = {"provider": "openai", "model": "gpt-4.1-mini", "usd_per_million_tokens": {"input_cache_hit": 0.5, "input_cache_miss": 0.5, "output": 2.0}}

CHECKED_STATUSES = {"in the game", "held by the rules", "kept for later"}
BATCH = 30
SOLVE_PER_QUESTION = int(__import__("os").environ.get("SIM_SOLVE_PER_QUESTION", "12"))


def read(path, default=None):
    path = pathlib.Path(path)
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def write(path, data):
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def out_dir(rnd: str) -> pathlib.Path:
    return HERE / "out" / f"round_{rnd}"


def report_dir(rnd: str) -> pathlib.Path:
    return HERE / "rounds" / f"round_{rnd}"


# ------------------------------------------------------------------ money

class Purse:
    """The round's money, kept across runs: one reslib.Spend per model, under one cap."""

    def __init__(self, rnd: str):
        self.file = out_dir(rnd) / "spend.json"
        self.before = read(self.file, {"inr": 0.0, "by_step": {}})
        self.spends = {}

    def spend_for(self, who: dict) -> reslib.Spend:
        if who["model"] not in self.spends:
            left_usd = max(0.0, CAP_INR - self.total_inr()) / INR_PER_USD
            self.spends[who["model"]] = reslib.Spend({"inr_per_usd": INR_PER_USD}, left_usd,
                                                     prices=who["usd_per_million_tokens"])
        return self.spends[who["model"]]

    def total_inr(self) -> float:
        return self.before["inr"] + sum(s.usd for s in self.spends.values()) * INR_PER_USD

    def save(self, step: str):
        now = sum(s.usd for s in self.spends.values()) * INR_PER_USD
        self.before["by_step"][step] = round(self.before["by_step"].get(step, 0.0) + now, 2)
        self.before["inr"] = round(self.before["inr"] + now, 2)
        self.spends = {}
        write(self.file, self.before)


def client_for(who: dict):
    return reslib.deepseek() if who["provider"] == "deepseek" else reslib.openai_client()


def ask(client, purse: Purse, who: dict, system: str, user: str, most_written: int, schema: dict, shape: str = "") -> dict:
    """One call, answered in a strict shape. In plain JSON mode the checker sometimes fell into a loop
    (writing "1.1" over and over to its length limit: round 0, 29 Nov 2026), which cost money and broke
    the answer; a strict schema cannot loop like that, and each answer can only be one it allows.
    DeepSeek has no strict shape: it is told the shape in words ([shape]), its answer is held to a short
    length, and the caller checks every answer is one the question allows."""
    spend = purse.spend_for(who)
    # every call is held to what is left of the whole round's cap
    spend.cap = max(0.0, CAP_INR - (purse.total_inr() - spend.usd * INR_PER_USD)) / INR_PER_USD
    if who["provider"] == "deepseek":
        system = system + "\n" + shape
    worst = spend.reserve(len(system) + len(user), most_written)
    messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    try:
        if who["provider"] == "deepseek":
            reply = client.chat.completions.create(
                model=who["model"], temperature=0, max_tokens=most_written, response_format={"type": "json_object"},
                extra_body={"thinking": {"type": who["thinking"]}}, messages=messages)
        else:
            reply = client.chat.completions.create(
                model=who["model"], temperature=0, max_completion_tokens=most_written,
                response_format={"type": "json_schema", "json_schema": {"name": "reply", "strict": True, "schema": schema}},
                messages=messages)
    except Exception:
        spend.add(None, worst)
        raise
    spend.add(reply.usage, worst)
    try:
        return json.loads(reply.choices[0].message.content)
    except (json.JSONDecodeError, TypeError):
        return {}


# ------------------------------------------------------------------ deal

def deal(rnd: str, data: str):
    out = out_dir(rnd)
    cmd = ["flutter", "test", "tools/sim/deal_test.dart", f"--dart-define=SIM_DATA={data}",
           f"--dart-define=SIM_OUT={out.relative_to(ROOT).as_posix()}"]
    run = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, shell=sys.platform == "win32")
    said = [line for line in run.stdout.splitlines() if line.startswith("dealt")]
    if run.returncode != 0 or not said:
        sys.exit("dealing failed:\n" + run.stdout[-3000:] + run.stderr[-2000:])
    print(said[-1])


# ------------------------------------------------------------------ facts

def code(value) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, list):
        return "several"
    return "several" if value == "depends" else str(value)


def facts_to_check(catalogue: dict, dictionary: dict) -> dict:
    """field -> [(thing key, name, stored code)], for the things the game holds or may hold."""
    by_field = {}
    for key, thing in sorted(catalogue["things"].items()):
        if thing.get("status") not in CHECKED_STATUSES:
            continue
        for field, value in (thing.get("fields") or {}).items():
            definition = dictionary["fields"].get(field)
            if definition is None or definition.get("withdrawn"):
                continue
            by_field.setdefault(field, []).append((key, thing["name"], code(value)))
    return by_field


def question_text(field: str, definition: dict) -> str:
    values = "\n".join(f'  "{k}": {v}' for k, v in definition["values"].items())
    if definition.get("meaning") == "academic":
        lens = "Answer as a scientist would today."
    else:
        lens = ("Answer in the everyday meaning, as most people in India would: what it MOSTLY is. A peacock "
                "seen on a farm is still not a farm animal if it mostly lives wild.")
    return (f'The question: "{definition.get("wording", field)}"\n{lens}\nThe answers it allows (code: meaning):\n'
            f"{values}\n")


CHECK_SYSTEM = """You check facts for a picture-sorting game used by children and families.
For each thing (by its number), give the code of the one answer that is right. Use "several" only if the
thing truly fits two or more answers about equally, and "n/a" if the question does not apply to it at all.
Use a code ending in "?" when you are not sure (e.g. "farm?")."""


def numbered(n: int, each: dict) -> dict:
    """A strict shape with one slot per item, "1" to "n": the answer can be neither longer nor shorter."""
    keys = [str(i + 1) for i in range(n)]
    return {"type": "object", "properties": {k: each for k in keys}, "required": keys, "additionalProperties": False}

JUDGE_SYSTEM = """You settle disagreements about facts for a picture-sorting game used by children and families.
For each item (by its number), two answers were given to the same question about the same thing. Say which
is right: "A", "B", "both" (each is fair; the thing truly fits both), or "neither". Give the reason in at
most fifteen words."""
VERDICT = {"type": "object", "properties": {"pick": {"type": "string", "enum": ["A", "B", "both", "neither"]},
                                            "why": {"type": "string"}},
           "required": ["pick", "why"], "additionalProperties": False}


def check_facts(rnd: str):
    out = out_dir(rnd)
    catalogue, dictionary = read(CATALOGUE), read(DICTIONARY)
    by_field = facts_to_check(catalogue, dictionary)
    saved = read(out / "facts.json", {"facts": {}})
    facts = saved["facts"]
    client, purse = client_for(CHECKER), Purse(rnd)

    # 1. every fact answered again, blind
    jobs = []
    for field, items in by_field.items():
        todo = [it for it in items if f"{it[0]}|{field}" not in facts]
        for i in range(0, len(todo), BATCH):
            jobs.append((field, todo[i:i + BATCH]))

    def blind(job):
        field, items = job
        definition = dictionary["fields"][field]
        names = "\n".join(f"{n + 1}. {name}" for n, (_, name, _) in enumerate(items))
        codes = list(definition["values"]) + ["several", "n/a"]
        each = {"type": "string", "enum": codes + [c + "?" for c in codes]}
        shape = ('Reply as JSON with one key per thing, by its number: {"1": code, "2": code, ...}. The codes '
                 "allowed: " + ", ".join(codes) + ' (each may end in "?").')
        got = ask(client, purse, CHECKER, CHECK_SYSTEM, question_text(field, definition) + "\nThe things:\n" + names,
                  most_written=14 * len(items) + 40, schema=numbered(len(items), each), shape=shape)
        answers = [got.get(str(i + 1)) for i in range(len(items))]
        ok = all(isinstance(a, str) and a in each["enum"] for a in answers)
        return field, items, answers if ok else None

    try:
        with futures.ThreadPoolExecutor(8) as pool:
            for field, items, answers in pool.map(blind, jobs):
                if answers is None:
                    print(f"  {field}: an answer of the wrong length; asked again next run")
                    continue
                for (key, name, stored), answer in zip(items, answers):
                    answer = str(answer).strip().lower()
                    sure = not answer.endswith("?")
                    answer = answer.rstrip("?").strip()
                    facts[f"{key}|{field}"] = {"thing": key, "name": name, "field": field, "stored": stored,
                                              "checker": answer, "sure": sure,
                                              "agree": answer == stored}
    finally:
        purse.save("facts: blind")
        write(out / "facts.json", {"checker": CHECKER["model"], "facts": facts})
    print(f"facts answered blind: {len(facts)}; differ: {sum(1 for f in facts.values() if not f['agree'])}; "
          f"spent so far Rs {purse.total_inr():.1f}")

    # 2. where the two differ, which is right (both answers shown, in random order)
    differ = [f for f in facts.values() if not f["agree"] and "verdict" not in f]
    rng = random.Random(0)
    batches = [differ[i:i + 12] for i in range(0, len(differ), 12)]

    def settle(batch):
        lines, order = [], []
        for n, f in enumerate(batch):
            definition = dictionary["fields"][f["field"]]
            label = lambda c: definition["values"].get(c, {"several": "fits more than one", "n/a": "does not apply"}.get(c, c))
            pair = [("stored", f["stored"]), ("checker", f["checker"])]
            rng.shuffle(pair)
            order.append(pair)
            lens = "scientist's answer" if definition.get("meaning") == "academic" else "everyday answer, what it MOSTLY is"
            lines.append(f'{n + 1}. {f["name"]}. Question: "{definition.get("wording", f["field"])}" ({lens}).\n'
                         f'   A: {label(pair[0][1])}   B: {label(pair[1][1])}')
        shape = ('Reply as JSON with one key per item, by its number: {"1": {"pick": "A"|"B"|"both"|"neither", '
                 '"why": "..."}, ...}.')
        got = ask(client, purse, CHECKER, JUDGE_SYSTEM, "\n".join(lines), most_written=45 * len(batch) + 40,
                  schema=numbered(len(batch), VERDICT), shape=shape)
        verdicts = [got.get(str(i + 1)) for i in range(len(batch))]
        ok = all(isinstance(v, dict) and v.get("pick") in ("A", "B", "both", "neither") for v in verdicts)
        return batch, order, verdicts if ok else None

    try:
        with futures.ThreadPoolExecutor(8) as pool:
            for batch, order, verdicts in pool.map(settle, batches):
                if verdicts is None:
                    continue
                for f, pair, v in zip(batch, order, verdicts):
                    pick = str(v.get("pick", "")).strip().upper()
                    chosen = {"A": pair[0][0], "B": pair[1][0]}.get(pick, pick.lower())
                    f["verdict"] = {"stored": "stored right", "checker": "stored wrong"}.get(chosen, chosen)
                    f["why"] = v.get("why", "")
    finally:
        purse.save("facts: settle")
        write(out / "facts.json", {"checker": CHECKER["model"], "facts": facts})
    print(f"spent so far Rs {purse.total_inr():.1f}")


# ------------------------------------------------------------------ solve

SOLVE_SYSTEM = """You play a picture-sorting game. You are shown 16 things and one question. Sort the 16 into
four groups of four, so that the things in each group give the same answer to the question. Each thing is
used once. Name each group by its answer, and list its four things by their numbers."""
GROUPS = {"type": "object", "properties": {"groups": {"type": "array", "items": {
    "type": "object", "properties": {"answer": {"type": "string"}, "things": {"type": "array", "items": {"type": "integer"}}},
    "required": ["answer", "things"], "additionalProperties": False}}},
    "required": ["groups"], "additionalProperties": False}


def solve(rnd: str):
    out = out_dir(rnd)
    dealt = read(out / "sets.json")
    names = {k: v["name"] for k, v in dealt["things"].items()}
    rng = random.Random(1)
    by_question = {}
    for s in dealt["sets"]:
        by_question.setdefault((s["place"], s["question"]), []).append(s)
    chosen = []
    for key in sorted(by_question):
        sets = by_question[key]
        chosen += rng.sample(sets, min(SOLVE_PER_QUESTION, len(sets)))
    saved = read(out / "solved.json", {"solved": []})
    done = {json.dumps(x["set"]["groups"]) for x in saved["solved"]}
    todo = [s for s in chosen if json.dumps(s["groups"]) not in done]
    client, purse = client_for(SOLVER), Purse(rnd)

    def play(s):
        tiles = [t for g in s["groups"] for t in g["things"]]
        shown = tiles[:]
        random.Random(len(tiles) + hash(tuple(tiles)) % 997).shuffle(shown)
        listing = "\n".join(f"{n + 1}. {names[t]}" for n, t in enumerate(shown))
        got = ask(client, purse, SOLVER, SOLVE_SYSTEM, f'The question: "{s["wording"]}"\nThe things:\n{listing}',
                  most_written=300, schema=GROUPS)
        truth = [frozenset(g["things"]) for g in s["groups"]]
        found = []
        for g in got.get("groups") or []:
            try:
                found.append(frozenset(shown[int(n) - 1] for n in g.get("things", [])))
            except (ValueError, IndexError, TypeError):
                pass
        right = sum(1 for g in truth if g in found)
        return {"set": s, "groups_right": right, "solved": right == 4,
                "answer": [{"answer": g.get("answer"), "things": [names.get(shown[int(n) - 1], "?") for n in g.get("things", [])
                                                                if str(n).isdigit() and 0 < int(n) <= 16]}
                           for g in got.get("groups") or []]}

    try:
        with futures.ThreadPoolExecutor(8) as pool:
            for result in pool.map(play, todo):
                saved["solved"].append(result)
    finally:
        purse.save("solve")
        write(out / "solved.json", {"solver": SOLVER["model"], "solved": saved["solved"]})
    n = len(saved["solved"])
    print(f"sets played by the solver: {n}; solved: {sum(1 for x in saved['solved'] if x['solved'])}; "
          f"spent so far Rs {purse.total_inr():.1f}")


# ------------------------------------------------------------------ report

def report(rnd: str):
    out, rep = out_dir(rnd), report_dir(rnd)
    dealt, facts, solved = read(out / "sets.json"), read(out / "facts.json")["facts"], read(out / "solved.json", {"solved": []})["solved"]
    spend = read(out / "spend.json", {"inr": 0.0})
    dictionary, catalogue = read(DICTIONARY), read(CATALOGUE)
    wrong = {k for k, f in facts.items() if f.get("verdict") == "stored wrong"}
    unclear = {k for k, f in facts.items() if not f["agree"] and f.get("verdict") in ("both", "neither")}

    # sets, as often as the game deals them
    total = sum(s["dealt"] for s in dealt["sets"])
    bad_sets, by_place = [], {}
    for s in dealt["sets"]:
        bad = [(t, g["label"]) for g in s["groups"] for t in g["things"] if f"{t}|{s['question']}" in wrong]
        row = by_place.setdefault((s["place_name"], s["wording"]), [0, 0])
        row[0] += s["dealt"]
        if bad:
            row[1] += s["dealt"]
            bad_sets.append((s, bad))
    bad_total = sum(s["dealt"] for s, _ in bad_sets)

    by_field, by_source = {}, {}
    for f in facts.values():
        source = catalogue["things"].get(f["thing"], {}).get("source") or "not recorded"
        for table, key in ((by_field, f["field"]), (by_source, source)):
            row = table.setdefault(key, [0, 0])
            row[0] += 1
            row[1] += f"{f['thing']}|{f['field']}" in wrong
    solved_n = sum(1 for x in solved if x["solved"])

    summary = {
        "round": rnd, "checker": CHECKER["model"], "solver": SOLVER["model"],
        "facts_checked": len(facts), "facts_agreed_blind": sum(1 for f in facts.values() if f["agree"]),
        "facts_wrong": len(wrong), "facts_unclear": len(unclear),
        "facts_wrong_share": round(len(wrong) / max(1, len(facts)), 4),
        "sets_dealt": total, "sets_different": len(dealt["sets"]),
        "sets_with_a_wrong_member": bad_total, "sets_with_a_wrong_member_share": round(bad_total / max(1, total), 4),
        "sets_played_by_solver": len(solved), "sets_solved": solved_n,
        "sets_solved_share": round(solved_n / max(1, len(solved)), 4),
        "spent_inr_at_most": spend["inr"], "cap_inr": CAP_INR,
    }
    rep.mkdir(parents=True, exist_ok=True)
    write(rep / "summary.json", summary)

    label = lambda field, c: dictionary["fields"][field]["values"].get(c, {"several": "more than one", "n/a": "does not apply"}.get(c, c))
    lines = [f"# The text simulation, round {rnd}", "",
             "No pictures. The game's own code dealt the sets; OpenAI checked the facts behind them and played a "
             "sample of the sets from the names alone. See `tools/sim/README.md`.", "",
             "| | |", "|---|---|",
             f"| Facts checked | {len(facts)} |",
             f"| Answered the same, blind | {summary['facts_agreed_blind']} |",
             f"| **Stored answer wrong** (the checker kept its own when shown both) | **{len(wrong)}** ({summary['facts_wrong_share']:.1%}) |",
             f"| Unclear (both fair, or neither) | {len(unclear)} |",
             f"| Sets dealt (as the game deals them) | {total} ({len(dealt['sets'])} different) |",
             f"| **Sets with at least one wrong member** | **{bad_total}** ({summary['sets_with_a_wrong_member_share']:.1%}) |",
             f"| Sets the solver sorted exactly | {solved_n} of {len(solved)} ({summary['sets_solved_share']:.1%}) |",
             f"| Spent (at most) | Rs {spend['inr']:.1f} of Rs {CAP_INR:.0f} |", "",
             "## Where the wrong sets are", "", "| Place | Question | Sets dealt | With a wrong member |", "|---|---|---|---|"]
    for (place, wording), (n, b) in sorted(by_place.items(), key=lambda x: -x[1][1] / max(1, x[1][0])):
        lines.append(f"| {place} | {wording} | {n} | {b} ({b / max(1, n):.0%}) |")
    lines += ["", "## Wrong facts", "", "| Thing | Question | Stored | Checker | Why |", "|---|---|---|---|---|"]
    for f in sorted((facts[k] for k in wrong), key=lambda f: (f["field"], f["name"])):
        q = dictionary["fields"][f["field"]].get("wording", f["field"])
        lines.append(f"| {f['name']} | {q} | {label(f['field'], f['stored'])} | {label(f['field'], f['checker'])} | {f.get('why', '')} |")
    lines += ["", "## Unclear facts (both fair, or neither)", "", "| Thing | Question | Stored | Checker | Why |", "|---|---|---|---|---|"]
    for f in sorted((facts[k] for k in unclear), key=lambda f: (f["field"], f["name"])):
        q = dictionary["fields"][f["field"]].get("wording", f["field"])
        lines.append(f"| {f['name']} | {q} | {label(f['field'], f['stored'])} | {label(f['field'], f['checker'])} | {f.get('verdict')}: {f.get('why', '')} |")
    lines += ["", "## By question", "", "| Question | Facts | Wrong |", "|---|---|---|"]
    for field, (n, w) in sorted(by_field.items(), key=lambda x: -x[1][1]):
        lines.append(f"| {dictionary['fields'][field].get('wording', field)} (`{field}`) | {n} | {w} ({w / max(1, n):.0%}) |")
    lines += ["", "## By where the facts came from", "", "| Source | Facts | Wrong |", "|---|---|---|"]
    for source, (n, w) in sorted(by_source.items(), key=lambda x: -x[1][0]):
        lines.append(f"| {source} | {n} | {w} ({w / max(1, n):.0%}) |")
    lines += ["", "## Sets the solver sorted another way (a sample)", ""]
    for x in [x for x in solved if not x["solved"]][:15]:
        s = x["set"]
        lines.append(f"- **{s['place_name']}**, \"{s['wording']}\": the game's groups "
                     + "; ".join(f"{g['label']}: " + ", ".join(dealt['things'][t]['name'] for t in g['things']) for g in s["groups"])
                     + ". The solver: " + "; ".join(f"{g['answer']}: " + ", ".join(g["things"]) for g in x["answer"]))
    (rep / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    write(rep / "wrong_facts.json", sorted((facts[k] for k in wrong), key=lambda f: (f["field"], f["name"])))
    print(json.dumps(summary, indent=1))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["deal", "facts", "solve", "report", "all"])
    ap.add_argument("--round", default="0")
    ap.add_argument("--data", default="Assets/data", help="where the round's things, dictionary and places are")
    ap.add_argument("--checker", default="gpt-4.1", choices=sorted(CHECKERS), help="the model that checks the facts")
    args = ap.parse_args()
    global CHECKER
    CHECKER = CHECKERS[args.checker]
    if args.step in ("deal", "all"):
        deal(args.round, args.data)
    if args.step in ("facts", "all"):
        check_facts(args.round)
    if args.step in ("solve", "all"):
        solve(args.round)
    if args.step in ("report", "all"):
        report(args.round)


if __name__ == "__main__":
    main()
