import unittest

from catalog.random_data import generate_catalog


class TestRandomData(unittest.TestCase):
    def test_generation(self):
        catalog = generate_catalog()

        self.assertEqual(len(catalog.products), 10)
        self.assertEqual(len(catalog.children[0]), 3)
        self.assertTrue(7 <= len(catalog.categories) <= 13)

    def test_attachments(self):
        catalog = generate_catalog()

        for categories in catalog.product_categories:
            self.assertTrue(1 <= len(categories) <= 3)

            for category in categories:
                self.assertTrue(
                    1 <= category < len(catalog.categories)
                )


if __name__ == "__main__":
    unittest.main()