#!/usr/bin/env python3
"""Read-only audit of extracted Honkai: Star Rail Story/Mission and Discussion/Mission JSON.

Input files are local, user-obtained game-data extracts. The tool does not download
game assets, reproduce lines, or establish official provenance or gameplay outcomes.

Example:
  python tools/audit_hsr_story_choice_graph.py \
      turnbasedgamedata/Story/Discussion/Mission/1043703/DS104370301.json \
      turnbasedgamedata/Story/Mission/1043707/Story104370701.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def kind(step: dict) -> str:
    return str(step.get("$type", "")).rsplit(".", 1)[-1]


def inspect(path: Path) -> dict:
    raw = path.read_bytes()
    doc = json.loads(raw.decode("utf-8-sig"))
    sequences = doc.get("OnStartSequece", [])
    if not isinstance(sequences, list):
        raise ValueError(f"{path}: OnStartSequece must be a list")
    result = {
        "path": str(path),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "performance_type": doc.get("Type"),
        "sequence_count": len(sequences),
        "characters": [],
        "choice_groups": [],
        "events": [],
    }
    character_set = set()
    for sequence_id, sequence in enumerate(sequences):
        for task_index, task in enumerate(sequence.get("TaskList", [])):
            operation = kind(task)
            if operation == "LevelPerformanceInitialize":
                for character in task.get("CreateCharacterList", []):
                    name = character.get("CharacterUniqueName")
                    if name and name not in character_set:
                        character_set.add(name)
                        result["characters"].append(name)
            if operation == "PlayOptionTalk":
                options = [
                    {
                        "talk_sentence_id": opt.get("TalkSentenceID"),
                        "trigger": opt.get("TriggerCustomString"),
                    }
                    for opt in task.get("OptionList", [])
                ]
                triggers = {str(opt["trigger"]) for opt in options}
                result["choice_groups"].append(
                    {
                        "sequence": sequence_id,
                        "task": task_index,
                        "is_loop": bool(sequence.get("IsLoop", False)),
                        "hide_selected": bool(task.get("HideSelected", False)),
                        "options": options,
                        "immediate_common_trigger": len(triggers) == 1,
                    }
                )
            if operation in {"WaitCustomString", "TriggerCustomString", "PlayTimeline"}:
                value = (
                    task.get("CustomString", {}).get("Value")
                    if operation != "PlayTimeline"
                    else task.get("TimelineName")
                )
                result["events"].append(
                    {
                        "sequence": sequence_id,
                        "task": task_index,
                        "operation": operation,
                        "value": value,
                    }
                )
    result["choice_group_count"] = len(result["choice_groups"])
    result["choice_entry_count"] = sum(
        len(group["options"]) for group in result["choice_groups"]
    )
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path, help="Extracted JSON paths")
    parser.add_argument("--compact", action="store_true", help="Condensed one-line JSON")
    args = parser.parse_args()
    result = [inspect(path) for path in args.paths]
    print(json.dumps(
        result,
        ensure_ascii=False,
        indent=None if args.compact else 2,
    ))


if __name__ == "__main__":
    main()
