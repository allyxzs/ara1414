import json, pathlib, re, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from mars_notebook.core import DEMO, assess_entry, convert, grafico_svg, notebook, season_for_ls
from mars_notebook.web import PAGE
ROOT = pathlib.Path(__file__).resolve().parents[1]
class Core(unittest.TestCase):
    def test_msd_known_epoch(self):
        # 2000-01-06 ~ MSD 44796 (Mars Pathfinder era reference range)
        r = convert("2000-01-06T00:00:00Z")
        self.assertTrue(44790 < r["msd"] < 44802)
    def test_sol_advances(self):
        a = convert("2026-12-18T00:00:00Z"); b = convert("2026-12-19T00:39:35Z")
        self.assertAlmostEqual(b["msd"] - a["msd"], 1.0, delta=0.01)
    def test_mtc_format(self):
        self.assertRegex(convert("2026-12-18T12:00:00Z")["mtc"], r"^\d{2}:\d{2}:\d{2}$")
    def test_seasons(self):
        self.assertEqual(season_for_ls(10), "Northern spring")
        self.assertEqual(season_for_ls(100), "Northern summer")
        self.assertEqual(season_for_ls(200), "Northern autumn")
        self.assertEqual(season_for_ls(300), "Northern winter")
    def test_entry_notes(self):
        e = assess_entry({"temp_min_c": -70, "temp_max_c": 2, "pressure_pa": 450, "wind_ms": 25})
        self.assertEqual(e["temp_range_c"], 72)
        self.assertTrue(any("dust" in x for x in e["notes"]))
    def test_entry_rejects_inverted(self):
        with self.assertRaises(ValueError):
            assess_entry({"temp_min_c": 0, "temp_max_c": -10})
    def test_notebook_demo(self):
        r = notebook(DEMO)
        self.assertEqual(r["entries"], 4); self.assertEqual(r["peak_wind_ms"], 22)
        self.assertEqual(r["coldest_c"], -82)
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("<svg", grafico_svg())
class I18n(unittest.TestCase):
    def keys(self, lang):
        block = re.search(lang + r": \{(.*?)\n\},", PAGE, re.S).group(1)
        return set(re.findall(r'"(\w+)":', block))
    def test_three_dicts_same_keys(self):
        self.assertEqual(self.keys("en"), self.keys("pt"))
        self.assertEqual(self.keys("en"), self.keys("es"))
    def test_selector_and_storage(self):
        for token in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage", "ara1414-lang"):
            self.assertIn(token, PAGE)
    def test_readmes_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            text = (ROOT / name).read_text(encoding="utf-8")
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)
if __name__ == "__main__":
    unittest.main()
