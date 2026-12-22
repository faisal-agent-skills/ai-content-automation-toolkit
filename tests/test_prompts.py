import unittest

from ai_content_toolkit.prompts import build_prompt, offline_template


class PromptTests(unittest.TestCase):
    def test_product_prompt_mentions_name(self):
        prompt = build_prompt("product", name="Leather Jacket", audience="young men")
        self.assertIn("Leather Jacket", prompt)

    def test_offline_whatsapp_mentions_price(self):
        text = offline_template("whatsapp", customer_message="price?", price="Rs 2,999")
        self.assertIn("Rs 2,999", text)

    def test_unknown_kind_raises(self):
        with self.assertRaises(ValueError):
            build_prompt("nope")


if __name__ == "__main__":
    unittest.main()
