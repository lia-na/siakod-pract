from algorithms.traversal import dfs_intervals, is_nested, bfs_path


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



    def get_branch_products(self, category):
        if not 0 <= category < len(self.categories):
            raise IndexError("Invalid category")

        result = []

        for product in range(len(self.products)):
            for attached in self.product_categories[product]:
                if is_nested(attached, category, self.tin, self.tout):
                    result.append(product)
                    break

        return result

    def move_category(self, category, new_parent):
        if not 0 <= category < len(self.categories):
            raise IndexError("Invalid category")

        if not 0 <= new_parent < len(self.categories):
            raise IndexError("Invalid parent")

        if category == 0:
            return False

        if is_nested(new_parent, category, self.tin, self.tout):
            return False

        old_parent = self.parents[category]

        if old_parent == new_parent:
            return True

        self.children[old_parent].remove(category)
        self.children[new_parent].append(category)
        self.parents[category] = new_parent

        self.update_intervals()

        return True


    def nearest_attached_category(self, product, start):
        if not 0 <= product < len(self.products):
            raise IndexError("Invalid product")

        if not 0 <= start < len(self.categories):
            raise IndexError("Invalid category")

        return bfs_path(
            start,
            lambda v: self.children[v],
            lambda v: v in self.product_categories[product],
            len(self.categories)
        )   
    
            