import unittest

from catalog.model import Catalog


class TestCatalog(unittest.TestCase):
    def test_root(self):
        catalog = Catalog()

        self.assertEqual(catalog.categories, ["Каталог"])
        self.assertEqual(catalog.parents, [-1])
        self.assertEqual(catalog.children, [[]])

    def test_add_category(self):
        catalog = Catalog()

        category = catalog.add_category("A", 0)

        self.assertEqual(category, 1)
        self.assertEqual(catalog.categories, ["Каталог", "A"])
        self.assertEqual(catalog.children, [[1], []])
        self.assertEqual(catalog.parents, [-1, 0])

    def test_intervals(self):
        catalog = Catalog()

        catalog.add_category("A", 0)
        catalog.add_category("B", 1)

        self.assertEqual(catalog.tin, [0, 1, 2])
        self.assertEqual(catalog.tout, [5, 4, 3])

    def test_add_product(self):
        catalog = Catalog()

        product = catalog.add_product("P")

        self.assertEqual(product, 0)
        self.assertEqual(catalog.products, ["P"])
        self.assertEqual(catalog.product_categories, [[]])

    def test_attach_product(self):
        catalog = Catalog()

        category = catalog.add_category("A", 0)
        product = catalog.add_product("P")

        catalog.attach_product(product, category)

        self.assertEqual(catalog.product_categories, [[1]])

    def test_duplicate_attachment(self):
        catalog = Catalog()

        product = catalog.add_product("P")

        catalog.attach_product(product, 0)
        catalog.attach_product(product, 0)

        self.assertEqual(catalog.product_categories, [[0]])

    def test_invalid_parent(self):
        catalog = Catalog()

        with self.assertRaises(IndexError):
            catalog.add_category("A", 10)

    def test_invalid_product(self):
        catalog = Catalog()

        with self.assertRaises(IndexError):
            catalog.attach_product(10, 0)

    def test_invalid_category(self):
        catalog = Catalog()
        product = catalog.add_product("P")

        with self.assertRaises(IndexError):
            catalog.attach_product(product, 10)


if __name__ == "__main__":
    unittest.main()