#!/usr/bin/env python3
"""Sizing paper Bitcoin fail-closed. Paper only; bukan nasihat keuangan.
Contoh: risk_calc.py --modal 10000 --risiko-pct 1 --entry 50000 --stop 49000 --target 52000"""
import argparse, json, sys

def hitung(modal, risiko_pct, entry, stop, target, fee_pct=0.04, spread_slippage_pct=0.02,
           sisa_rugi_harian_r=2.0, sisa_rugi_mingguan_r=4.0):
    if modal <= 0 or entry <= 0 or stop <= 0 or target <= 0:
        return {"keputusan": "LEWATI", "alasan": "input tidak valid/basi: ukuran nol"}
    if not (0 < risiko_pct <= 2.0):
        return {"keputusan": "LEWATI", "alasan": "risiko% di luar cap 0-2%"}
    jarak_stop = abs(entry - stop); jarak_target = abs(target - entry)
    if jarak_stop == 0 or jarak_target == 0:
        return {"keputusan": "LEWATI", "alasan": "jarak stop/target nol"}
    if target <= entry or stop >= entry:
        return {"keputusan": "LEWATI", "alasan": "long-only: stop harus < entry < target"}
    biaya_unit = entry * (2 * fee_pct + spread_slippage_pct) / 100.0
    rr_bersih = (jarak_target - biaya_unit) / (jarak_stop + biaya_unit)
    risiko_uang = modal * risiko_pct / 100.0
    # Sisa batas rugi dinyatakan dalam R rencana ini: 1R = risiko_uang.
    cap_r = min(1.0, max(sisa_rugi_harian_r, 0.0), max(sisa_rugi_mingguan_r, 0.0))
    risiko_efektif = risiko_uang * cap_r
    ukuran = risiko_efektif / (jarak_stop + biaya_unit)
    ukuran = min(ukuran, modal / entry)  # cap notional <= modal
    hasil = {
        "keputusan": "PAPER-PLAN" if rr_bersih >= 1.5 and ukuran > 0 else "LEWATI",
        "risiko_uang": round(risiko_efektif, 2), "ukuran_btc": round(ukuran, 8),
        "notional": round(ukuran * entry, 2), "rr_bersih": round(rr_bersih, 3),
        "biaya_per_unit": round(biaya_unit, 2),
        "tangga_1_3_btc": round(ukuran / 3, 8),
    }
    if rr_bersih < 1.5:
        hasil["alasan"] = "R:R bersih < 1,5 ke target pertama"
    if ukuran <= 0:
        hasil["alasan"] = "sisa batas rugi habis: ukuran nol"
    return hasil

if __name__ == "__main__":
    p = argparse.ArgumentParser(); 
    for a in ("modal","risiko-pct","entry","stop","target"): p.add_argument(f"--{a}", type=float, required=True)
    p.add_argument("--fee-pct", type=float, default=0.04)
    p.add_argument("--spread-slippage-pct", type=float, default=0.02)
    p.add_argument("--sisa-rugi-harian-r", type=float, default=2.0)
    p.add_argument("--sisa-rugi-mingguan-r", type=float, default=4.0)
    a = p.parse_args()
    print(json.dumps(hitung(a.modal, a.risiko_pct, a.entry, a.stop, a.target,
          a.fee_pct, a.spread_slippage_pct, a.sisa_rugi_harian_r, a.sisa_rugi_mingguan_r),
          ensure_ascii=False, indent=2))
