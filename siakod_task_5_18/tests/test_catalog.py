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


    def test_branch_products(self):
        catalog = Catalog()

        a = catalog.add_category("A", 0)
        b = catalog.add_category("B", a)
        c = catalog.add_category("C", 0)

        p1 = catalog.add_product("P1")
        p2 = catalog.add_product("P2")
        p3 = catalog.add_product("P3")

        catalog.attach_product(p1, a)
        catalog.attach_product(p2, b)
        catalog.attach_product(p3, c)

        self.assertEqual(catalog.get_branch_products(a), [p1, p2])

    def test_empty_branch(self):
        catalog = Catalog()

        self.assertEqual(catalog.get_branch_products(0), [])

    def test_branch_without_duplicates(self):
        catalog = Catalog()

        a = catalog.add_category("A", 0)
        product = catalog.add_product("P")

        catalog.attach_product(product, 0)
        catalog.attach_product(product, a)

        self.assertEqual(catalog.get_branch_products(0), [product])

    def test_move_category(self):
        catalog = Catalog()

        a = catalog.add_category("A", 0)
        b = catalog.add_category("B", 0)
        c = catalog.add_category("C", a)

        self.assertTrue(catalog.move_category(c, b))

        self.assertEqual(catalog.parents[c], b)
        self.assertNotIn(c, catalog.children[a])
        self.assertIn(c, catalog.children[b])

        self.assertEqual(catalog.tin, [0, 1, 3, 4])
        self.assertEqual(catalog.tout, [7, 2, 6, 5])

    def test_move_into_descendant(self):
        catalog = Catalog()

        a = catalog.add_category("A", 0)
        b = catalog.add_category("B", a)

        self.assertFalse(catalog.move_category(a, b))
        self.assertEqual(catalog.parents[a], 0)

    def test_move_into_self(self):
        catalog = Catalog()

        a = catalog.add_category("A", 0)

        self.assertFalse(catalog.move_category(a, a))

    def test_move_root(self):
        catalog = Catalog()

        a = catalog.add_category("A", 0)

        self.assertFalse(catalog.move_category(0, a))

    def test_products_after_move(self):
        catalog = Catalog()

        a = catalog.add_category("A", 0)
        b = catalog.add_category("B", 0)
        c = catalog.add_category("C", a)

        product = catalog.add_product("P")
        catalog.attach_product(product, c)

        catalog.move_category(c, b)

        self.assertEqual(catalog.get_branch_products(a), [])
        self.assertEqual(catalog.get_branch_products(b), [product])




    def test_nearest_category(self):
        catalog = Catalog()

        a = catalog.add_category("A", 0)
        b = catalog.add_category("B", 0)
        c = catalog.add_category("C", a)

        product = catalog.add_product("P")

        catalog.attach_product(product, c)
        catalog.attach_product(product, b)

        self.assertEqual(
            catalog.nearest_attached_category(product, 0),
            [0, b]
        )

    def test_category_path(self):
        catalog = Catalog()

        a = catalog.add_category("A", 0)
        b = catalog.add_category("B", a)

        product = catalog.add_product("P")
        catalog.attach_product(product, b)

        self.assertEqual(
            catalog.nearest_attached_category(product, 0),
            [0, a, b]
        )

    def test_category_not_found(self):
        catalog = Catalog()

        a = catalog.add_category("A", 0)
        b = catalog.add_category("B", 0)

        product = catalog.add_product("P")
        catalog.attach_product(product, b)

        self.assertIsNone(
            catalog.nearest_attached_category(product, a)
        )

    def test_start_is_target(self):
        catalog = Catalog()

        product = catalog.add_product("P")
        catalog.attach_product(product, 0)

        self.assertEqual(
            catalog.nearest_attached_category(product, 0),
            [0]
        )

    def test_invalid_search_product(self):
        catalog = Catalog()

        with self.assertRaises(IndexError):
            catalog.nearest_attached_category(10, 0)

    def test_invalid_search_category(self):
        catalog = Catalog()
        product = catalog.add_product("P")

        with self.assertRaises(IndexError):
            catalog.nearest_attached_category(product, 10)


if __name__ == "__main__":
    unittest.main()