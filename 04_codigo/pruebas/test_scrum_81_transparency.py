"""SCRUM-81: source-page transparency and temporal separation guardrails."""
import ast
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "06_dashboard/paginas/contexto.py"


class SourcesTransparencyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.code = PAGE.read_text(encoding="utf-8")
        cls.tree = ast.parse(cls.code)
        cls.source_fn = next(
            n for n in cls.tree.body
            if isinstance(n, ast.FunctionDef) and n.name == "sources"
        )
        cls.source_code = ast.get_source_segment(cls.code, cls.source_fn)

    def test_existing_pages_preserved(self):
        names = {node.name for node in self.tree.body if isinstance(node, ast.FunctionDef)}
        self.assertTrue({"home", "sources", "roadmap"}.issubset(names))

    def test_explicit_temporal_contracts(self):
        for phrase in ("septiembre–agosto", "enero–diciembre",
                       "no son equivalentes", "2019–2024", "2015-16 a 2024-25"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.source_code)

    def test_scope_and_anomalies_are_visible(self):
        for phrase in ("kWh/matrícula", "no necesariamente una persona única",
                       "energía total", "electricidad de red",
                       "Vera 2025", "Gandía 2020", "7,3 kWh/m²",
                       "58,8 kWh/m²", "fuera del análisis comparativo",
                       "no se corrigen ni imputan"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.lower(), self.source_code.lower())

    def test_links_refer_to_separate_existing_artifacts(self):
        for fragment in ("SCRUM-58_comparacion_absoluta_normalizada.csv",
                         "SCRUM-59_superficie_2019_2024.csv",
                         "SCRUM-59_revision_2025.csv",
                         "SCRUM-61_hallazgos_consolidados.md"):
            self.assertIn(fragment, self.source_code)

    def test_final_dashboard_describes_academic_reader(self):
        self.assertIn("curso_academico", self.source_code)
        self.assertIn("dataset_upv_por_curso_academico.csv", self.source_code)
        self.assertIn("están integradas en la web", self.source_code)
        self.assertNotIn("todavía no incorporan necesariamente esas tablas", self.source_code)


if __name__ == "__main__":
    unittest.main()
