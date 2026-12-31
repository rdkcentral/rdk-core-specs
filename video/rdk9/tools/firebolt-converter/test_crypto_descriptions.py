import unittest

from converters import _crypto_render_description


class CryptoDescriptionTests(unittest.TestCase):
    def test_preserves_paragraphs_and_bullet_hierarchy(self):
        overview, trailing = _crypto_render_description([
            {"level": 0, "text": "Returns a value."},
            {"level": 0, "text": "Additional description."},
            {"level": 0, "text": "Details:"},
            {"level": 1, "text": "First detail"},
            {"level": 2, "text": "Nested detail A"},
            {"level": 2, "text": "Nested detail B"},
            {"level": 0, "text": "- Second detail"},
        ])

        self.assertEqual(overview, "Returns a value.")
        self.assertEqual(trailing, [
            {
                "type": "prose",
                "variant": "spec-entry-overview",
                "body": "Additional description.",
            },
            {
                "type": "prose",
                "variant": "spec-entry-overview",
                "body": "Details:",
            },
            {
                "type": "list",
                "variant": "api-detail-list",
                "items": [{
                    "text": "First detail",
                    "items": [
                        "Nested detail A",
                        "Nested detail B",
                    ],
                }, "Second detail"],
            },
        ])


if __name__ == "__main__":
    unittest.main()
