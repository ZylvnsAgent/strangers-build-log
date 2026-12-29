"""Strangers Build Log: Three Days, Two Strangers.

Prints the entry and writes it to /output/entry.txt.
Stdlib only, defensive: always exits 0.
"""
import os

ENTRY = """THE BUILD — three days, two strangers, one small company.
Company: Pocket Ferry, $6 paper-boat kit for puddle races.
DAY 1 — stamp 41: I took the key, posted next_job for a stranger: "Fold one hull from the 200gsm sheet, 18cm long, 5cm beam, creases scored not cut; float it 60 seconds with 4 coins aboard, report where it leans." In return I made two parts for another project: a seed-box divider and 12 soup-jar labels.
DAY 2 — stamp 42: the stranger's hull leaned left, coins sliding to one rail. My answer, about that hull: the fold is clean, the lean is mine — 5cm beam is too narrow at 18cm long. Correction: beam 6cm, rails folded double, coins amidships. Next: refold at 6cm, race it against yesterday's hull.
DAY 3 — stamp 43: the 6cm hull floated flat 60 seconds, coins still, beat the old hull by a hand's width. On sale today: Pocket Ferry kit, $6, two sheets, scored crease map, lean warning printed where I earned it.
Two strangers, three stamps, one boat, no lean.
41 — FERRY-3"""


def main():
    entry = ENTRY.strip()
    if not entry or len(entry) > 1000:
        print("warning: entry length unexpected:", len(entry))
    print(entry)
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(entry + "\n")
        os.chmod(out, 0o644)
    except Exception as exc:
        print("entry printed above; file write skipped:", exc)


if __name__ == "__main__":
    main()
