import csv, os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from risk_calc import hitung
from journal_stats import baca, ringkas

class TestRisk(unittest.TestCase):
    def test_sizing_dan_rr(self):
        h = hitung(10000, 1, 50000, 49000, 52000)
        self.assertEqual(h["keputusan"], "PAPER-PLAN")
        self.assertAlmostEqual(h["risiko_uang"], 100.0)
        self.assertGreater(h["rr_bersih"], 1.5); self.assertLess(h["rr_bersih"], 2.0)
        self.assertLessEqual(h["notional"], 10000)
    def test_cap_risiko_dan_long_only(self):
        self.assertEqual(hitung(10000, 3, 50000, 49000, 52000)["keputusan"], "LEWATI")
        self.assertEqual(hitung(10000, 1, 50000, 51000, 52000)["keputusan"], "LEWATI")
    def test_rr_kecil_dan_batas_habis(self):
        self.assertEqual(hitung(10000, 1, 50000, 49000, 50500)["keputusan"], "LEWATI")
        self.assertEqual(hitung(10000, 1, 50000, 49000, 52000, sisa_rugi_harian_r=0)["keputusan"], "LEWATI")
    def test_input_basi(self):
        self.assertEqual(hitung(0, 1, 50000, 49000, 52000)["keputusan"], "LEWATI")

class TestJurnal(unittest.TestCase):
    def test_expectancy(self):
        rows = [{"hasil_r": "2", "patuh_aturan": "ya", "setup": "retest"},
                {"hasil_r": "-1", "patuh_aturan": "ya", "setup": "retest"},
                {"hasil_r": "-1", "patuh_aturan": "tidak", "setup": "sweep"},
                {"hasil_r": "", "patuh_aturan": "ya", "setup": "gugur"}]
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows); path = f.name
        s = ringkas(baca(path)); os.unlink(path)
        self.assertEqual(s["trade"], 3); self.assertAlmostEqual(s["expectancy_r"], 0.0)
        self.assertAlmostEqual(s["profit_factor"], 1.0); self.assertIn("anekdot", s["catatan"])

if __name__ == "__main__":
    unittest.main()
