#!/usr/bin/env python3
"""Read-only, evidence-conservative probe for StarRail_Dialogue_Browser SQLite data.

The database is built separately by M1k0t0/StarRail_Dialogue_Browser from
DimbreathBot/TurnBasedGameData. This script DOES NOT download game content or
claim to have verified any 3.7 mission. It reports text-hash-linked candidate
lines, option triggers and apparent convergence hints.

Usage:
    python tools/hsr_choice_branch_probe.py --db dialogue_all.db \
       --phrase "感叹号" --lang CHS
    python tools/hsr_choice_branch_probe.py --db dialogue_all.db \
       --phrase "Logical negation" --lang EN
Optional: --mission 1234567, --limit 20, --max-text 120, --json-out probe.json
"""
import argparse
import json
import sqlite3
from pathlib import Path


TABLES = {"text_map", "talk_sentence", "dialogue_line", "dialogue_group",
          "group_triggers"}


def inspect_schema(conn):
    existing = {r[0] for r in conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table'")}
    absent = sorted(TABLES - existing)
    if absent:
        raise ValueError("Unsupported SQLite schema; missing: " + ", ".join(absent))


def find_lines(conn, phrase, lang, mission, limit):
    sql = """
    SELECT tm.hash AS text_hash, tm.text AS text, tm.lang,
           ts.talk_sentence_id, g.group_id, g.mission_id,
           g.act_file, g.sequence_index, g.wait_custom_string,
           dl.sort_order, dl.talk_type, dl.option_group_index,
           dl.trigger_custom_string
      FROM text_map tm
 LEFT JOIN talk_sentence ts ON ts.text_hash = tm.hash
 LEFT JOIN dialogue_line dl ON dl.talk_sentence_id = ts.talk_sentence_id
 LEFT JOIN dialogue_group g ON g.group_id = dl.group_id
     WHERE tm.lang = ? AND instr(tm.text, ?) > 0
    """
    args = [lang, phrase]
    if mission:
        sql += " AND g.mission_id = ?"
        args.append(mission)
    sql += " ORDER BY (g.group_id IS NULL), g.act_file, g.sequence_index, dl.sort_order LIMIT ?"
    args.append(limit)
    return [dict(r) for r in conn.execute(sql, args)]


def group_evidence(conn, group_id, lang, max_text):
    rows = conn.execute("""
      SELECT dl.talk_sentence_id, dl.talk_type, dl.option_group_index,
             dl.trigger_custom_string, dl.sort_order,
             COALESCE(tm.text, '') AS text, dl.text_hash
        FROM dialogue_line dl
   LEFT JOIN text_map tm ON tm.hash = dl.text_hash AND tm.lang = ?
       WHERE dl.group_id = ?
    ORDER BY dl.sort_order
    """, (lang, group_id)).fetchall()
    triggers = conn.execute(
        "SELECT trigger FROM group_triggers WHERE group_id = ? ORDER BY trigger",
        (group_id,)).fetchall()
    options = [{
        "sentence_id": r["talk_sentence_id"],
        "text_hash": r["text_hash"],
        "text_preview": r["text"][:max_text],
        "option_group_index": r["option_group_index"],
        "trigger_custom_string": r["trigger_custom_string"],
    } for r in rows if r["talk_type"] == "option_talk"]
    return {
        "group_id": group_id,
        "option_lines": options,
        "convergence_trigger_candidates": [x[0] for x in triggers],
        "note": "Same trigger or neighboring script hints at convergence; "
                "it does not prove the game reaches the same audiovisual outcome."
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--db", required=True, type=Path)
    ap.add_argument("--phrase", required=True)
    ap.add_argument("--lang", choices=("CHS", "EN"), default="CHS")
    ap.add_argument("--mission", help="Exact mission folder ID (optional)")
    ap.add_argument("--limit", type=int, default=15)
    ap.add_argument("--max-text", type=int, default=140)
    ap.add_argument("--json-out", type=Path)
    args = ap.parse_args()
    if not args.db.is_file():
        ap.error("Database file does not exist; first build with StarRail_Dialogue_Browser.")
    if args.limit < 1 or args.max_text < 1:
        ap.error("--limit and --max-text must be positive")
    conn = sqlite3.connect("file:" + str(args.db.resolve()) + "?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        inspect_schema(conn)
        hits = find_lines(conn, args.phrase, args.lang, args.mission, args.limit)
        for hit in hits:
            hit["text_preview"] = hit.pop("text")[:args.max_text]
        gids = sorted({h["group_id"] for h in hits if h["group_id"] is not None})
        result = {
            "source_database": str(args.db),
            "source_commit": "UNRECORDED: pin upstream commit before citing",
            "query": {"phrase": args.phrase, "lang": args.lang,
                      "mission": args.mission, "limit": args.limit},
            "hits": hits,
            "groups": [group_evidence(conn, g, args.lang, args.max_text) for g in gids],
            "evidence_status": "G1 candidate extract, NOT G0 original game/client validation",
            "requirements": [
                "Identify source repository commit, game release version and locale",
                "Validate TalkSentence/Story path and option successor edges in raw files",
                "Compare at least two real gameplay paths and on-screen speaker labels",
                "Do not infer author or character intent from trigger strings alone",
            ],
        }
    finally:
        conn.close()
    rendered = json.dumps(result, ensure_ascii=False, indent=2)
    if args.json_out:
        args.json_out.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
