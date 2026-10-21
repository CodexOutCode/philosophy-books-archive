#!/usr/bin/env python3
"""Read-only audit of Nous Q0-Q4: TalkSentenceID -> text/speaker hash -> CHS/EN.

Requires locally obtained files from ONE PINNED TurnBasedGameData snapshot.
Does not download or publish copyrighted dialogue; excerpts are OFF by default.

Example:
 python tools/hsr_nous_localized_evidence_probe.py --game-data ./turnbasedgamedata \
   --source-commit 4b3374ad412ddafa108ddc47f7ba3160d8c93f1d \
   --lang CHS --lang EN --out private-audit.json
 python tools/hsr_nous_localized_evidence_probe.py --self-test
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

SCENE = Path("Story/Discussion/Mission/1043708/DS104370851.json")
EXPECTED_GROUPS = [2, 5, 5, 2, 2]


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path: Path):
    with path.open("r", encoding="utf-8-sig") as f:
        return json.load(f)


def get_groups(scene: dict) -> list[list[dict]]:
    groups: list[list[dict]] = []
    for seq in scene.get("OnStartSequece", []):
        for step in seq.get("TaskList", []):
            if step.get("$type") == "RPG.GameCore.PlayOptionTalk":
                groups.append([
                    {"id": int(o["TalkSentenceID"]), "trigger": o.get("TriggerCustomString")}
                    for o in step.get("OptionList", [])
                ])
    return groups


def get_hashes(config, ids: set[int]) -> dict[int, dict]:
    found: dict[int, dict] = {}
    for row in config:
        if not isinstance(row, dict):
            continue
        ident = row.get("TalkSentenceID")
        if ident not in ids:
            continue
        t = row.get("TalkSentenceText")
        n = row.get("TextmapTalkSentenceName")
        found[int(ident)] = {
            "text_hash": str(t["Hash"]) if isinstance(t, dict) and "Hash" in t else None,
            "name_hash": str(n["Hash"]) if isinstance(n, dict) and "Hash" in n else None,
        }
    return found


def resolve(scene, config, textmaps, include_text=False):
    groups = get_groups(scene)
    ids = {item["id"] for g in groups for item in g}
    mapping = get_hashes(config, ids)
    output = []
    for gi, group in enumerate(groups):
        lines = []
        for item in group:
            data = mapping.get(item["id"], {})
            row = {
                "talk_sentence_id": item["id"],
                "trigger": item["trigger"],
                "text_hash": data.get("text_hash"),
                "name_hash": data.get("name_hash"),
                "languages": {},
            }
            for language, texts in textmaps.items():
                t = texts.get(data.get("text_hash")) if data.get("text_hash") else None
                n = texts.get(data.get("name_hash")) if data.get("name_hash") else None
                flags = {"text_found": t is not None, "speaker_name_found": n is not None}
                if include_text:
                    flags.update({"text": t, "speaker": n})
                row["languages"][language] = flags
            lines.append(row)
        output.append({"group": gi, "options": lines})
    return {
        "option_counts": [len(g) for g in groups],
        "total_options": sum(map(len, groups)),
        "groups": output,
        "missing_config_ids": sorted(ids - set(mapping)),
        "caveat": "Third-party extracted resource matching only; NOT original client, audio, playable, or 2025 release proof.",
    }


def textmap_for(root: Path, language: str, needed: set[str]):
    output, sources = {}, []
    folder = root / "TextMap"
    candidates = [folder / f"TextMap{language}.json"]
    candidates.extend(folder / f"TextMap{language}_{i}.json" for i in range(10))
    candidates.append(folder / f"TextMapMain{language}.json")
    for file in candidates:
        if file.is_file():
            data = load_json(file)
            for key in needed:
                if key in data:
                    output[key] = data[key]
            del data
            sources.append({"path": str(file), "sha256": digest(file)})
    if not sources:
        raise FileNotFoundError(f"No TextMap for {language} in {folder}")
    return output, sources


def test_synthetic():
    scene = {"OnStartSequece": [{"TaskList": [{"$type": "RPG.GameCore.PlayOptionTalk",
              "OptionList": [{"TalkSentenceID": 5, "TriggerCustomString": "X"},
                             {"TalkSentenceID": 6, "TriggerCustomString": "X"}]}]}]}
    cfg = [{"TalkSentenceID": 5, "TalkSentenceText": {"Hash": 105},
            "TextmapTalkSentenceName": {"Hash": 106}},
           {"TalkSentenceID": 6, "TalkSentenceText": {"Hash": 107}}]
    maps = {"CHS": {"105": "合成测试一", "106": "合成角色", "107": "合成测试二"}}
    result = resolve(scene, cfg, maps)
    assert result["option_counts"] == [2]
    assert result["total_options"] == 2
    assert result["groups"][0]["options"][0]["languages"]["CHS"]["speaker_name_found"]
    assert not result["groups"][0]["options"][1]["languages"]["CHS"]["speaker_name_found"]
    assert "text" not in result["groups"][0]["options"][0]["languages"]["CHS"]
    assert not result["missing_config_ids"]
    print("PASS: synthetic fixtures only; NO real dialogue validated.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--game-data", type=Path)
    p.add_argument("--source-commit", default="UNRECORDED")
    p.add_argument("--lang", action="append", default=[], choices=["CHS", "EN", "CHT", "JP"])
    p.add_argument("--out", type=Path)
    p.add_argument("--show-text", action="store_true",
                   help="Print/record dialogue locally only, never commit verbatim game scripts.")
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    if args.self_test:
        test_synthetic()
        return
    if args.game_data is None:
        p.error("Provide --game-data or --self-test")
    root = args.game_data
    scene_path, config_path = root / SCENE, root / "ExcelOutput/TalkSentenceConfig.json"
    scene, config = load_json(scene_path), load_json(config_path)
    groups = get_groups(scene)
    counts = [len(g) for g in groups]
    if counts != EXPECTED_GROUPS:
        raise ValueError(f"Unexpected mission option groups {counts}, expected {EXPECTED_GROUPS}. "
                         "Wrong version or source? Investigate before citing.")
    ids = {row["id"] for g in groups for row in g}
    hashes = get_hashes(config, ids)
    needed = {h for obj in hashes.values() for h in obj.values() if h}
    languages, provenance = {}, []
    provenance += [{"path": str(scene_path), "sha256": digest(scene_path)},
                   {"path": str(config_path), "sha256": digest(config_path)}]
    for lang in args.lang or ["CHS", "EN"]:
        languages[lang], sources = textmap_for(root, lang, needed)
        provenance.extend(sources)
    report = resolve(scene, config, languages, include_text=args.show_text)
    report["source_commit_unverified_annotation"] = args.source_commit
    report["provenance"] = provenance
    report["hash_text_note"] = "Local file SHA256 proves repeatability, not that commit annotation is truthful."
    content = json.dumps(report, ensure_ascii=False, indent=2)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(content + "\n", encoding="utf-8")
    else:
        print(content)


if __name__ == "__main__":
    main()
