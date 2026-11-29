"""The second opinion: every fact the job writes is answered again, blind, by another model.

The owner, 29 Nov 2026, after the text simulation found Peacock a farm animal and eleven trees nobody eats
stored as "we eat the leaves": "do you think a nested loop of deepseek flash generating the data (as it is
now), and deepseek v4 pro approving, alone can mitigate the situation, as we won't have these kind of
opportunity to sit and fix in the future?" ... "yes, build the loop into the job".

What the simulation taught, and how it is built in:

  1. A checker that sees the draft agrees with it: DeepSeek checking its own drafts let Peacock through.
     So the second model is never shown the draft. It answers on its own (BLIND), and only then are the
     two compared.
  2. Both checkers failed the same way where they lacked the game's context (Gumbo read as the stew,
     Subway as the metro, Crane judged without the game's meaning of "wild animals in water"). So every
     question goes with what the game means by each answer (the clues of each kind, in the dictionary),
     what the thing is in the game (its page's title and its other facts), and the owner's rulings
     (tools/content/rulings.json). The same prompt serves the job and the weekly audit (tools/sim).
  3. The two DeepSeek models may share blind spots. So where the draft and the blind answer differ, a
     model of another maker (OpenAI) is shown both, in random order, and says which is right.

Two answers out of three decide:
    agree         the blind answer is the draft's                       the draft stands
    draft kept    they differ; the tie-break picks the draft             the draft stands
    second        they differ; the tie-break picks the blind answer      the blind answer is taken
    unsettled     the tie-break says both or neither, or an answer       the thing is held by the rules
                  could not be had                                       with the reason, as before

The money: the blind answers are DeepSeek v4 pro with its thinking off (the owner's choice of 29 Nov 2026:
with it on a full check was over his cap) and the tie-breaks OpenAI; each is counted at its own prices
(tools/research/config.json, "second_opinion") against the run's one hard cap.
"""
import concurrent.futures as futures
import json
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/research"))
import reslib  # noqa: E402

RULINGS = ROOT / "tools/content/rulings.json"
BATCH = 20
OTHER = {"several": "it truly fits more than one answer", "n/a": "the question does not apply to it"}


# ------------------------------------------------------------------ the facts and their answers

def code(value) -> str:
    """A stored value as an answer code: true/false for yes-no fields, 'several' for a thing that fits more
    than one (a list, or 'depends')."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, list) or value == "depends":
        return "several"
    return str(value)


def stored(answer: str):
    """An answer code as a value to store; None for 'does not apply'."""
    if answer == "n/a":
        return None
    return {"true": True, "false": False}.get(answer, answer)


def fact(fid: str, name: str, field: str, value, known: dict, titles=()) -> dict:
    """One fact to check: `known` is the thing's other facts (they tell the checker what it is in the
    game: Gumbo, a thing in nature of the ground, is the clay), `titles` its pages' titles."""
    return {"id": fid, "name": name, "field": field, "draft": code(value), "known": dict(known),
            "titles": [t for t in titles if t]}


def facts_of_thing(fid_prefix: str, name: str, fields: dict, titles=(), only=None) -> list:
    """Every fact of one thing, each with the thing's other facts as its context."""
    out = []
    for field, value in fields.items():
        if only is not None and field not in only:
            continue
        known = {f: v for f, v in fields.items() if f != field and not f.startswith(field) and not field.startswith(f + "_")}
        out.append(fact(f"{fid_prefix}|{field}", name, field, value, known, titles))
    return out


# ------------------------------------------------------------------ what the checker is told

def rulings() -> dict:
    return reslib.read_json(RULINGS, {"general": [], "fields": {}})


def allowed(definition: dict) -> list:
    return list(definition["values"]) + ["several", "n/a"]


def question_block(field: str, definition: dict, rules: dict) -> str:
    """One question as the game means it: its wording, which reading, each answer with the game's own
    words for it (the clues of its kind), and the owner's rulings on it."""
    if definition.get("meaning") == "academic":
        lens = "Answer as a scientist would today."
    else:
        lens = "Answer in the everyday meaning, as most families in India would: what it MOSTLY is."
    lines = [f'Question `{field}`: "{definition.get("wording", field)}" {lens}', "  The answers (code: meaning):"]
    for value, label in definition["values"].items():
        clues = (definition.get("clues") or {}).get(value) or []
        lines.append(f'    {value}: {label}' + (f'. In this game: {" ".join(clues)}' if clues else ""))
    for rule in rules.get("fields", {}).get(field, []):
        lines.append(f"  The owner's ruling: {rule}")
    return "\n".join(lines)


def thing_line(f: dict, dictionary: dict) -> str:
    said = []
    for field, value in f["known"].items():
        definition = dictionary["fields"].get(field)
        if definition is None or definition.get("withdrawn"):
            continue
        labels = [definition["values"].get(code(v), str(v)) for v in (value if isinstance(value, list) else [value])]
        said.append(" or ".join(labels))
    about = []
    if f["titles"]:
        about.append("its page: " + "; ".join(sorted(set(f["titles"]))))
    if said:
        about.append("in the game it is one of: " + ", ".join(said))
    return f["name"] + (f" ({'; '.join(about)})" if about else "")


SYSTEM = """You check facts for a picture-sorting game used by children and families. For each item, give the
code of the one answer that is right for that thing, as the game means its answers. Each thing is meant as
the game means it: read its page title and what else the game says of it (a "Crane (bird)" is the bird, not
the machine). Use "several" only if the thing truly fits two or more answers about equally, and "n/a" if
the question does not apply to it at all. Never answer with anything but a code of that item's question."""

TIE_SYSTEM = """You settle disagreements about facts for a picture-sorting game used by children and families.
For each item, two answers were given to the same question about the same thing. First give your reason in at
most fifteen words; then pick the answer that is right, as the game means its answers, by its code: one of the
two codes offered, "both" (each is fair; the thing truly fits both), or "neither". Your pick must say what your
reason says."""


def prompt(items: list, dictionary: dict, rules: dict, extra=None) -> str:
    fields = sorted({f["field"] for f in items})
    parts = ["The owner's general rulings:"] + [f"- {r}" for r in rules.get("general", [])]
    parts += ["", "The questions:"] + [question_block(field, dictionary["fields"][field], rules) for field in fields]
    parts += ["", "The items:"]
    for n, f in enumerate(items, 1):
        parts.append(f"{n}. {thing_line(f, dictionary)}. Question `{f['field']}`." + (extra(n, f) if extra else ""))
    return "\n".join(parts)


# ------------------------------------------------------------------ the models

def settings(config: dict) -> dict:
    return config["second_opinion"]


def blind_answers(items: list, dictionary: dict, rules: dict, spend: reslib.Spend, config: dict) -> dict:
    """DeepSeek v4 pro, never shown the draft: id -> code, for the items it answered with a code their
    question allows. Asked again once where an answer was missing or not allowed."""
    who = settings(config)["blind"]
    client = reslib.deepseek()
    out = {}

    def one(batch):
        shape = 'Reply as JSON with one key per item, by its number: {"1": "code", "2": "code", ...}.'
        own = reslib.Spend(config, spend.left(), prices=who["usd_per_million_tokens"])
        try:
            got = reslib.ask(client, config, own, SYSTEM + "\n" + shape, prompt(batch, dictionary, rules),
                             dict(who, most_written=20 * len(batch) + 40))
        finally:
            spend.absorb(own)
        return {f["id"]: str(got.get(str(n), "")).strip().lower() for n, f in enumerate(batch, 1)}

    todo = list(items)
    for _ in range(2):
        batches = [todo[i:i + BATCH] for i in range(0, len(todo), BATCH)]
        with futures.ThreadPoolExecutor(4) as pool:
            for answers in pool.map(one, batches):
                out.update(answers)
        todo = [f for f in todo if out.get(f["id"]) not in allowed(dictionary["fields"][f["field"]])]
        if not todo:
            break
    field_of = {f["id"]: f["field"] for f in items}
    return {k: v for k, v in out.items() if k in field_of and v in allowed(dictionary["fields"][field_of[k]])}


def tie_breaks(items: list, dictionary: dict, rules: dict, spend: reslib.Spend, config: dict, seed: int = 0) -> dict:
    """OpenAI, of another maker, shown the draft and the blind answer in random order: id -> (pick, why),
    pick being 'draft', 'second', 'both' or 'neither'. Its answer has a strict shape, so it cannot run on."""
    who = settings(config)["tie_break"]
    client = reslib.openai_client()
    rng = random.Random(seed)
    label = lambda field, c: dictionary["fields"][field]["values"].get(c, OTHER.get(c, c))
    out = {}
    for i in range(0, len(items), BATCH):
        batch = items[i:i + BATCH]
        order = []
        for f in batch:
            pair = [("draft", f["draft"]), ("second", f["second"])]
            rng.shuffle(pair)
            order.append(pair)
        # the answers are offered by their codes, and the pick is one of them: with letters (A, B) the
        # tie-break once gave a reason for one answer and the letter of the other (Kronosaurus, 29 Nov 2026)
        extra = lambda n, f: ("\n   The two answers: " + " or ".join(
            f"`{c}` ({label(f['field'], c)})" for _, c in order[n - 1]))
        keys = [str(n) for n in range(1, len(batch) + 1)]
        each = lambda n: {"type": "object", "properties": {
            "why": {"type": "string"},
            "pick": {"type": "string", "enum": [c for _, c in order[n - 1]] + ["both", "neither"]}},
            "required": ["why", "pick"], "additionalProperties": False}
        schema = {"type": "object", "properties": {k: each(int(k)) for k in keys}, "required": keys,
                  "additionalProperties": False}
        own = reslib.Spend(config, spend.left(), prices=who["usd_per_million_tokens"])
        most = 45 * len(batch) + 40
        user = prompt(batch, dictionary, rules, extra)
        try:
            # the schema is read as well: counted generously with the prompt
            worst = own.reserve(len(TIE_SYSTEM) + len(user) + 200 * len(batch), most)
            try:
                reply = client.chat.completions.create(
                    model=who["model"], temperature=0, max_completion_tokens=most,
                    response_format={"type": "json_schema", "json_schema": {"name": "verdicts", "strict": True, "schema": schema}},
                    messages=[{"role": "system", "content": TIE_SYSTEM}, {"role": "user", "content": user}])
            except Exception:
                own.add(None, worst)
                continue
            own.add(reply.usage, worst)
        finally:
            spend.absorb(own)
        try:
            got = json.loads(reply.choices[0].message.content)
        except (json.JSONDecodeError, TypeError):
            continue
        for n, (f, pair) in enumerate(zip(batch, order), 1):
            v = got.get(str(n)) or {}
            pick = {f["draft"]: "draft", f["second"]: "second"}.get(v.get("pick"), v.get("pick"))
            if pick in ("draft", "second", "both", "neither"):
                out[f["id"]] = (pick, str(v.get("why", "")))
    return out


# ------------------------------------------------------------------ the review

def review(items: list, dictionary: dict, spend: reslib.Spend, config: dict, blind=None, tie=None) -> dict:
    """id -> {"verdict", "value", "second", "why"}. `value` is what to keep (a value as stored; None for
    'does not apply'; the draft as it was where the draft stands). `blind` and `tie` stand in for the
    models in the self-test."""
    blind = blind or blind_answers
    tie = tie or tie_breaks
    rules = rulings()
    if not items:
        return {}
    second = blind(items, dictionary, rules, spend, config)
    out, differ = {}, []
    for f in items:
        answer = second.get(f["id"])
        if answer is None:
            out[f["id"]] = {"verdict": "unsettled", "second": None,
                            "why": "the second opinion could not be had"}
        elif answer == f["draft"]:
            out[f["id"]] = {"verdict": "agree", "second": answer, "why": ""}
        else:
            differ.append(dict(f, second=answer))
    picks = tie(differ, dictionary, rules, spend, config) if differ else {}
    for f in differ:
        pick, why = picks.get(f["id"], (None, "the tie-break could not be had"))
        verdict = {"draft": "draft kept", "second": "second"}.get(pick, "unsettled")
        out[f["id"]] = {"verdict": verdict, "second": f["second"], "why": why, "pick": pick}
    for f in items:
        out[f["id"]]["draft"] = f["draft"]
    return out


def summary(results: dict) -> dict:
    counts = {}
    for r in results.values():
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
    return counts


def note(r: dict, dictionary: dict, field: str) -> str:
    """The line kept with a fact the second opinion changed or upheld against a disagreement."""
    label = lambda c: dictionary["fields"][field]["values"].get(c, OTHER.get(c, c))
    if r["verdict"] == "second":
        return (f"The draft said '{label(r['draft'])}'; the second opinion (answered blind) said '{label(r['second'])}', "
                f"and the tie-break agreed: {r['why']}")
    if r["verdict"] == "draft kept":
        return (f"The second opinion (answered blind) said '{label(r['second'])}'; the tie-break kept the draft: {r['why']}")
    return ""
