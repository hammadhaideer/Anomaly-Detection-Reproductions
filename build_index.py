"""Rebuilds results.csv and the tables of README.md from the results tables of the reproduction repositories; no number is typed by hand.
usage: python build_index.py <folder that contains the cloned *-Reproduced repositories>"""
import csv, os, re, sys

# folder, name, venue, headline shots, extra filter, status
M = [("AdaptCLIP-Reproduced", "AdaptCLIP", "AAAI 2026", "1", {}, "complete"),
     ("AFCLIP-Reproduced", "AF-CLIP", "ACM MM 2025", "0", {}, "complete"),
     ("RareCLIP-Reproduced", "RareCLIP", "ICCV 2025", "0", {}, "complete"),
     ("BayesPFL-Reproduced", "Bayes-PFL", "CVPR 2025", "0", {}, "complete"),
     ("INPFormer-Reproduced", "INP-Former", "CVPR 2025", "4", {}, "complete"),
     ("UniVAD-Reproduced", "UniVAD", "CVPR 2025", "1", {}, "complete; VisA image AUROC 0.95 below the paper"),
     ("AnomalyDINO-Reproduced", "AnomalyDINO", "WACV 2025", "1", {"resolution": "448"}, "6 of 12 settings finished"),
     ("MuSc-Reproduced", "MuSc", "ICLR 2024", "0", {}, "code and tests ready, results open")]
PLANNED = "AnomalyCLIP (ICLR 2024), AdaCLIP (ECCV 2024), InCTRL (CVPR 2024)"
URL = "https://github.com/hammadhaideer/"
base = sys.argv[1]; rows = []; status = []; entry = []
for folder, name, venue, shots, flt, st in M:
    d = os.path.join(base, folder)
    f = os.path.join(d, "reproduction", "tables", "summary.csv")
    got = {}
    for r in csv.DictReader(open(f, encoding="utf-8")) if os.path.exists(f) else []:
        s = r.get("shots") or r["setting"].split("-")[0]
        if s == shots and r["metric"] in ("I-AUROC", "P-AUROC") and r["dataset"] in ("mvtec", "visa") and all(r[k] == v for k, v in flt.items()):
            got[r["dataset"], r["metric"]] = (r["paper"], r["mine"])
    for (ds, m), (p, x) in sorted(got.items()):
        rows.append(dict(method=name, venue=venue, shots=shots, dataset=ds, metric=m, paper=p, reproduced=x))
    cell = lambda ds, m: "{} / {}".format(*got[ds, m]) if (ds, m) in got else "-"
    setting = f"{shots}-shot" + (f", {flt['resolution']} px" if "resolution" in flt else "")
    status.append(f"| [{name}]({URL}{folder}) ({'reproduced' if got else 'reproduction in progress'}) | {venue} | {setting} | {cell('mvtec', 'I-AUROC')} | {cell('mvtec', 'P-AUROC')} | {cell('visa', 'I-AUROC')} | {cell('visa', 'P-AUROC')} | {st} |")
    log = os.path.join(d, "logs", "smoke_test.log")
    ok = os.path.exists(log) and "SMOKE TEST PASSED" in open(log, encoding="utf-8").read()
    maps = ok and "PASS one map per query" in open(log, encoding="utf-8").read()
    entry.append(f"| {name} | {venue} | [{folder}]({URL}{folder}) | {'yes' if ok else 'no'} | {'yes' if maps else 'no'} | {'-' if not os.path.exists(os.path.join(d, 'NOT_RUN.md')) else 'see NOT_RUN.md'} |")
with open("results.csv", "w", newline="") as h:
    w = csv.DictWriter(h, fieldnames=list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
s = open("README.md", encoding="utf-8").read()
for key, head, body in (("RESULTS", "| Method | Venue | Setting | MVTec AD image AUROC | MVTec AD pixel AUROC | VisA image AUROC | VisA pixel AUROC | Status |\n|---|---|---|---|---|---|---|---|\n", status),
                        ("ENTRY", "| Method | Venue | Repository | Entry point tested | Pixel maps | NOT_RUN reason |\n|---|---|---|---|---|---|\n", entry)):
    s, n = re.subn(f"(<!-- {key} -->\n).*?(<!-- /{key} -->)", lambda m: m[1] + head + "\n".join(body) + "\n" + m[2], s, flags=re.S); assert n == 1
s, n = re.subn(r"Not started yet: .*", f"Not started yet: {PLANNED}.", s); assert n == 1
open("README.md", "w", encoding="utf-8", newline="\n").write(s)
print("\n".join(status + entry))
