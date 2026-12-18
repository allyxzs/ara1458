import json, re, unittest
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"src"))
from solar_flare_watch.core import analyze_event, classify, demo, grafico_svg, summarize
from solar_flare_watch.web import PAGE
ROOT=Path(__file__).resolve().parent.parent
class TestFlare(unittest.TestCase):
    def test_classes(self):
        self.assertEqual(classify(5e-8)["label"],"A5.0")
        self.assertEqual(classify(2.3e-5)["label"],"M2.3")
        self.assertEqual(classify(1.4e-4)["label"],"X1.4")
        self.assertEqual(classify(2e-3)["label"],"X20.0")
    def test_invalid(self):
        with self.assertRaises(ValueError): classify(0)
        with self.assertRaises(ValueError): analyze_event({"flux":1e-5,"longitude":120})
    def test_risk_and_summary(self):
        self.assertEqual(analyze_event({"flux":2e-5,"duration_min":30,"longitude":-10})["risk"],"higher")
        d=demo(); self.assertEqual(d["count"],6); self.assertEqual(d["strongest"],"X1.4"); self.assertEqual(d["mx_events"],2)
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(),grafico_svg()); self.assertIn("X1.4",grafico_svg())
    def test_i18n_keys_equal(self):
        m=re.search(r"const I18N=(\{.*?\});let lang",PAGE,re.S); self.assertIsNotNone(m)
        i18n=json.loads(m.group(1)); self.assertEqual(set(i18n),{"en","pt","es"})
        keys=[set(v) for v in i18n.values()]; self.assertTrue(all(k==keys[0] for k in keys))
        for lang in ("en","pt","es"): self.assertIn(f'data-lang="{lang}"',PAGE)
        self.assertIn("localStorage",PAGE)
    def test_readmes_link(self):
        for fn in ("README.md","README.pt-BR.md","README.es.md"):
            txt=(ROOT/fn).read_text()
            for other in ("README.md","README.pt-BR.md","README.es.md"): self.assertIn(other,txt)
            self.assertIn("assets/demo.gif",txt)
if __name__=="__main__": unittest.main()
