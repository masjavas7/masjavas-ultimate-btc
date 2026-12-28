#!/usr/bin/env python3
"""Statistik jurnal paper dari CSV/JSONL (kolom hasil_r, patuh_aturan, setup).
Paper only. <30 trade = anekdot, dinyatakan apa adanya."""
import argparse, csv, json, sys
from collections import defaultdict

def baca(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        if path.endswith(".jsonl"):
            rows = [json.loads(x) for x in f if x.strip()]
        else:
            rows = list(csv.DictReader(f))
    out = []
    for r in rows:
        try: r["_r"] = float(r["hasil_r"])
        except (KeyError, TypeError, ValueError): continue
        out.append(r)
    return out

def ringkas(rows):
    rs = [r["_r"] for r in rows]; n = len(rs)
    if n == 0: return {"trade": 0, "catatan": "tidak ada hasil_r valid"}
    menang = [x for x in rs if x > 0]; kalah = [x for x in rs if x < 0]
    pf = (sum(menang) / abs(sum(kalah))) if kalah and sum(kalah) != 0 else None
    puncak = dd = kumulatif = 0.0
    for x in rs:
        kumulatif += x; puncak = max(puncak, kumulatif); dd = max(dd, puncak - kumulatif)
    patuh = sum(1 for r in rows if str(r.get("patuh_aturan","")).lower() in ("ya","true","1"))
    return {
        "trade": n, "expectancy_r": round(sum(rs)/n, 4),
        "win_rate_pct": round(100*len(menang)/n, 1),
        "profit_factor": round(pf, 3) if pf else None,
        "total_r": round(sum(rs), 3), "max_drawdown_r": round(dd, 3),
        "rata_r_menang": round(sum(menang)/len(menang), 3) if menang else None,
        "rata_r_kalah": round(sum(kalah)/len(kalah), 3) if kalah else None,
        "kepatuhan_pct": round(100*patuh/n, 1),
        "catatan": "anekdot (<30 trade)" if n < 30 else ("petunjuk lemah (30-100)" if n <= 100 else "sampel layak review"),
    }

if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("jurnal"); a = p.parse_args()
    rows = baca(a.jurnal); hasil = {"semua": ringkas(rows), "per_setup": {}}
    grup = defaultdict(list)
    for r in rows: grup[str(r.get("setup") or "tanpa-setup")].append(r)
    for k, v in sorted(grup.items()): hasil["per_setup"][k] = ringkas(v)
    print(json.dumps(hasil, ensure_ascii=False, indent=2))
