#!/usr/bin/env python3
"""timing_read.py - measured running time from a Fountain screenplay.

Reads a Fountain file whose scene headings carry stable end markers
(`INT. ROOM - DAY #S001#`), measures every scene from the words on the page,
and writes a per-scene CSV plus a printed summary.

The method is documented in THE_GIRL_WHO_LEFT_timing_method.pdf. Rates live in
a JSON file so the measurement is data, not code:

    python3 timing_read.py --fountain THE_GIRL_WHO_LEFT.fountain \
        --rates timing_rates.json --out timing_baseline.csv

Nothing is guessed from page count. The same source and the same rates always
produce the same number.
"""
import argparse, csv, json, re, sys

HEADING = re.compile(r'^(INT\./EXT\.|I/E\.|INT\.|EXT\.)\s+(.*?)\s*#(S\d{3}|N\d{3}[A-Z])#\s*$')
MARKER = re.compile(r'^\[\[DIALOGUE\s+(\S+)\]\]$')
SPEAKER = re.compile(r'^@([A-Z][A-Z0-9 _\-]*)$')
WORD = re.compile(r"[A-Za-z0-9]+(?:['\u2019][A-Za-z]+)*")
PAUSE_MARK = re.compile(r'(\.\.\.|\u2026|--|\u2014)')
TRANSITIONS = ("FADE IN:", "FADE OUT.", "CUT TO:", "DISSOLVE TO:", "SMASH CUT TO:",
               "MATCH CUT TO:", "JUMP CUT TO:", "FADE TO BLACK.", "FADE TO WHITE.",
               "TIME CUT:", "HARD CUT TO:")

DEFAULT_RATES = {
    "dialogue_wpm": {"SERA": 135, "ADA": 128, "ORIN": 130, "LIN": 125,
                     "ILA": 140, "TESS": 150, "DEFAULT": 132},
    "action_wpm": 200,
    "dialogue_block_beat_seconds": 0.6,
    "pause_mark_seconds": 0.8,
    "parenthetical_seconds": 1.0,
    "parenthetical_beat_seconds": 1.5,
    "transition_seconds": 0.5,
    "scene_transition_seconds": 1.0,
}


def words(text):
    return WORD.findall(text)


def parse(path):
    """Return a list of scenes: id, heading, elements."""
    lines = open(path, encoding="utf-8").read().split("\n")
    scenes, cur = [], None
    i = 0
    while i < len(lines):
        raw = lines[i].rstrip()
        s = raw.strip()
        m = HEADING.match(s)
        if m:
            cur = {"id": m.group(3), "heading": s, "dialogue": [], "action": [],
                   "parentheticals": [], "transitions": []}
            scenes.append(cur)
            i += 1
            continue
        if cur is None or not s:
            i += 1
            continue
        mk = MARKER.match(s)
        if mk:
            line_id = mk.group(1)
            j = i + 1
            speaker = None
            while j < len(lines) and not lines[j].strip():
                j += 1
            sm = SPEAKER.match(lines[j].strip()) if j < len(lines) else None
            if sm:
                speaker = sm.group(1).split()[0]
                j += 1
            body = []
            while j < len(lines) and lines[j].strip():
                t = lines[j].strip()
                if t.startswith("[[") or HEADING.match(t):
                    break
                if t.startswith("(") and t.endswith(")"):
                    cur["parentheticals"].append(t)
                else:
                    body.append(t)
                j += 1
            cur["dialogue"].append({"id": line_id, "speaker": speaker, "text": " ".join(body)})
            i = j
            continue
        if s.upper() in TRANSITIONS:
            cur["transitions"].append(s.upper())
        elif not s.startswith("Title:") and not s.startswith("Draft date:") \
                and not s.startswith("Notes:"):
            cur["action"].append(s)
        i += 1
    return scenes


def measure(scenes, rates):
    out = []
    for sc in scenes:
        d_words = 0
        d_secs = 0.0
        for blk in sc["dialogue"]:
            n = len(words(blk["text"]))
            wpm = rates["dialogue_wpm"].get(blk["speaker"], rates["dialogue_wpm"]["DEFAULT"])
            d_words += n
            d_secs += 60.0 * n / wpm
            d_secs += rates["dialogue_block_beat_seconds"]
            d_secs += rates["pause_mark_seconds"] * len(PAUSE_MARK.findall(blk["text"]))
        a_words = sum(len(words(a)) for a in sc["action"])
        a_secs = 60.0 * a_words / rates["action_wpm"]
        p_secs = 0.0
        for p in sc["parentheticals"]:
            low = p.lower()
            p_secs += rates["parenthetical_beat_seconds"] if ("beat" in low or "pause" in low) \
                else rates["parenthetical_seconds"]
        t_secs = rates["transition_seconds"] * len(sc["transitions"]) \
            + rates["scene_transition_seconds"]
        total = d_secs + a_secs + p_secs + t_secs
        out.append({
            "scene_id": sc["id"],
            "heading": sc["heading"],
            "dialogue_blocks": len(sc["dialogue"]),
            "dialogue_words": d_words,
            "dialogue_seconds": round(d_secs, 1),
            "parentheticals": len(sc["parentheticals"]),
            "pause_seconds": round(p_secs, 1),
            "action_paragraphs": len(sc["action"]),
            "action_words": a_words,
            "action_seconds": round(a_secs, 1),
            "transition_seconds": round(t_secs, 1),
            "total_seconds": round(total, 1),
        })
    return out


def mmss(sec):
    sec = int(round(sec))
    return "%d:%02d" % (sec // 60, sec % 60)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fountain", required=True)
    ap.add_argument("--rates", default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--acts", default=None,
                    help="optional CSV with scene_id,act to report act totals")
    a = ap.parse_args()

    rates = json.loads(json.dumps(DEFAULT_RATES))
    if a.rates:
        rates.update(json.load(open(a.rates)))

    scenes = parse(a.fountain)
    rows = measure(scenes, rates)

    act_of = {}
    if a.acts:
        for r in csv.DictReader(open(a.acts)):
            act_of[r["scene_id"]] = r.get("act", "")
    for r in rows:
        r["act"] = act_of.get(r["scene_id"], "")

    if a.out:
        cols = ["scene_id", "act", "heading", "dialogue_blocks", "dialogue_words",
                "dialogue_seconds", "parentheticals", "pause_seconds",
                "action_paragraphs", "action_words", "action_seconds",
                "transition_seconds", "total_seconds"]
        with open(a.out, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols + ["duration"])
            w.writeheader()
            for r in rows:
                r = dict(r)
                r["duration"] = mmss(r["total_seconds"])
                w.writerow({k: r[k] for k in cols + ["duration"]})

    total = sum(r["total_seconds"] for r in rows)
    d_tot = sum(r["dialogue_seconds"] for r in rows)
    a_tot = sum(r["action_seconds"] for r in rows)
    print("scenes: %d" % len(rows))
    print("dialogue: %s   action: %s   pauses+transitions: %s" % (
        mmss(d_tot), mmss(a_tot), mmss(total - d_tot - a_tot)))
    print("measured total: %s" % mmss(total))
    if act_of:
        for act in sorted({v for v in act_of.values() if v}):
            s = sum(r["total_seconds"] for r in rows if r["act"] == act)
            n = sum(1 for r in rows if r["act"] == act)
            print("  act %s: %s over %d scenes" % (act, mmss(s), n))
    longest = sorted(rows, key=lambda r: -r["total_seconds"])[:5]
    print("longest scenes: " + ", ".join("%s %s" % (r["scene_id"], mmss(r["total_seconds"]))
                                         for r in longest))


if __name__ == "__main__":
    main()
