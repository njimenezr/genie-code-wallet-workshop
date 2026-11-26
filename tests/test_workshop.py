import json
import unittest
from pathlib import Path


ROOT = Path(__file__).parents[1]
DATA_PATH = ROOT / "data" / "tracks.json"
STATIC_PATH = ROOT / "frontend" / "index_static.html"
REQUIRED_TOKENS = {
    "{{dev_workspace_host}}",
    "{{prod_workspace_host}}",
    "{{profile}}",
    "{{prod_profile}}",
    "{{catalog}}",
    "{{schema}}",
    "{{warehouse_id}}",
    "{{prod_catalog}}",
    "{{prod_schema}}",
    "{{prod_warehouse_id}}",
}


class WorkshopContentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))

    def test_single_connected_track_has_fourteen_steps(self):
        tracks = self.payload["tracks"]
        self.assertEqual(len(tracks), 1)
        self.assertEqual(len(tracks[0]["steps"]), 14)

    def test_step_numbers_and_ids_are_unique(self):
        steps = self.payload["tracks"][0]["steps"]
        self.assertEqual([step["stepNumber"] for step in steps], list(range(1, 15)))
        self.assertEqual(len({step["id"] for step in steps}), len(steps))

    def test_every_step_has_a_copiable_prompt(self):
        for step in self.payload["tracks"][0]["steps"]:
            self.assertGreater(len(step["prompt"]), 250, step["id"])
            self.assertTrue(step["expectedOutput"], step["id"])

    def test_configuration_tokens_are_used(self):
        prompts = "\n".join(
            step["prompt"] for step in self.payload["tracks"][0]["steps"]
        )
        for token in REQUIRED_TOKENS:
            self.assertIn(token, prompts)

    def test_workshop_uses_required_products(self):
        prompts = "\n".join(
            step["prompt"] for step in self.payload["tracks"][0]["steps"]
        ).lower()
        for product_term in (
            "genie ontology",
            "metric view",
            "appkit",
            "genie agent",
            "spark declarative pipeline",
            "bundle",
        ):
            self.assertIn(product_term, prompts)

    def test_static_workaround_embeds_complete_workshop(self):
        static_html = STATIC_PATH.read_text(encoding="utf-8")
        self.assertIn("window.__WORKSHOP_DATA__", static_html)
        self.assertIn('"id": "wallet-step-12"', static_html)
        self.assertIn('"id": "wallet-step-promote-prod"', static_html)
        self.assertIn("function downloadPrompts()", static_html)
        self.assertNotIn('src="http', static_html)


if __name__ == "__main__":
    unittest.main()

