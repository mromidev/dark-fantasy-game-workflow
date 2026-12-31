"""Walks through every way of a story file and says where a player could get stuck.
Run:  python check_flow.py            (checks story/flow.json next to this file)
      python check_flow.py my.json"""
import json
import pathlib
import sys

TYPES = {"walk", "talk", "choice", "fight", "cut", "fail", "end"}


def exits(step):
    """All steps that can come after this one."""
    if step["type"] == "end":
        return []
    if step["type"] == "choice":
        return [option.get("next") for option in step.get("options", [])]
    if step["type"] == "fight":
        return [step.get("win"), step.get("lose")]
    return [step.get("next")]


def check(flow):
    steps = {}
    problems = []
    for step in flow["steps"]:
        if step["id"] in steps:
            problems.append(f"{step['id']}: this name is used twice")
        if step["type"] not in TYPES:
            problems.append(f"{step['id']}: unknown type {step['type']}")
        if step["type"] == "choice" and len(step.get("options", [])) < 2:
            problems.append(f"{step['id']}: a choice needs at least two options")
        steps[step["id"]] = step

    for name, step in steps.items():
        for target in exits(step):
            if target not in steps:
                problems.append(f"{name}: goes to {target}, which does not exist")

    if flow["start"] not in steps:
        return problems + [f"start: {flow['start']} does not exist"], 0

    reached, todo = set(), [flow["start"]]
    while todo:
        name = todo.pop()
        if name in reached or name not in steps:
            continue
        reached.add(name)
        todo += exits(steps[name])
    problems += [f"{name}: no way leads here" for name in steps if name not in reached]

    # Walk backwards from the ends: whoever is left over can never finish the game.
    finish = {name for name, step in steps.items() if step["type"] == "end"}
    while True:
        more = {name for name in steps if name not in finish and any(t in finish for t in exits(steps[name]))}
        if not more:
            break
        finish |= more
    problems += [f"{name}: the player can never reach an end from here" for name in reached - finish]

    def ways(name, seen):
        if steps[name]["type"] == "end":
            return 1
        return sum(ways(t, seen | {t}) for t in exits(steps[name]) if t in steps and t not in seen)

    return problems, ways(flow["start"], {flow["start"]})


if __name__ == "__main__":
    file = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).parent / "story" / "flow.json"
    found, count = check(json.loads(file.read_text(encoding="utf-8")))
    print("\n".join(found) if found else f"OK. {count} ways from the start to an end, nobody gets stuck.")
    sys.exit(bool(found))
