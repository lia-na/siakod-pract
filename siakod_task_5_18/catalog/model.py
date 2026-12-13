from algorithms.traversal import dfs_intervals


class Catalog:
    def __init__(self):
        self.categories = ["Каталог"]
        self.children = [[]]
        self.parents = [-1]

        self.products = []
        self.product_categories = []

        self.update_intervals()

    def update_intervals(self):
        self.tin, self.tout = dfs_intervals(
            0, lambda v: self.children[v], len(self.categories)
        )

    def add_category(self, name, parent):
        if not 0 <= parent < len(self.categories):
            raise IndexError("Invalid category")

        category = len(self.categories)

        self.categories.append(name)
        self.children.append([])
        self.parents.append(parent)
        self.children[parent].append(category)

        self.update_intervals()

        return category

    def add_product(self, name):
        product = len(self.products)

        self.products.append(name)
        self.product_categories.append([])

        return product

    def attach_product(self, product, category):
        if not 0 <= product < len(self.products):
            raise IndexError("Invalid product")

        if not 0 <= category < len(self.categories):
            raise IndexError("Invalid category")

        if category not in self.product_categories[product]:
            self.product_categories[product].append(category)