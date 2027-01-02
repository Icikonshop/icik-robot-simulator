"""A deterministic, offline, fictional grid simulator. No device I/O."""
import argparse
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator

SCHEMA = Path(__file__).resolve().parent / "schema/simulation-scenario.schema.json"
OFFSETS = {"north": (0, 1), "south": (0, -1), "east": (1, 0), "west": (-1, 0)}

def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result

def reject_constant(value):
    raise ValueError(f"invalid JSON number: {value}")

def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"),
                      object_pairs_hook=unique_object, parse_constant=reject_constant)

def simulate(scenario):
    validator = Draft202012Validator(load_json(SCHEMA))
    violations = sorted(validator.iter_errors(scenario), key=lambda x: str(list(x.path)))
    if violations:
        raise ValueError(violations[0].message)
    width, height = (scenario["grid"][k] for k in ("width", "height"))
    def pos(record):
        return (int(record["x"]), int(record["y"]))
    def inside(p):
        return 0 <= p[0] < width and 0 <= p[1] < height
    current = pos(scenario["start"])
    obstacles = {pos(record) for record in scenario["obstacles"]}
    if not inside(current) or any(not inside(p) for p in obstacles):
        raise ValueError("start or obstacle outside grid")
    if current in obstacles:
        raise ValueError("start overlaps obstacle")
    stopped = False
    events = []
    for index, command in enumerate(scenario["commands"]):
        if stopped:
            status = "ignored-after-stop"
        elif command == "stop":
            stopped = True
            status = "stopped"
        else:
            dx, dy = OFFSETS[command]
            proposed = (current[0] + dx, current[1] + dy)
            if not inside(proposed):
                status = "blocked-boundary"
            elif proposed in obstacles:
                status = "blocked-obstacle"
            else:
                current = proposed
                status = "moved"
        events.append({"index": index, "command": command, "status": status,
                       "position": {"x": current[0], "y": current[1]}})
    return {"scenario_id": scenario["id"], "mode": "simulation-only",
            "final_position": {"x": current[0], "y": current[1]},
            "stopped": stopped, "events": events}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", type=Path)
    args = parser.parse_args()
    try:
        result = simulate(load_json(args.scenario))
    except (OSError, ValueError) as exc:
        print(f"Invalid scenario: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
