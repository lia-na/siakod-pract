import random

from catalog.model import Catalog


def generate_catalog():
    catalog = Catalog()

    for name in ["Электроника", "Одежда", "Спорт"]:
        category = catalog.add_category(name, 0)

        for i in range(random.randint(1, 3)):
            catalog.add_category(f"{name} {i + 1}", category)

    for i in range(10):
        product = catalog.add_product(f"Товар {i + 1}")

        categories = random.sample(
            range(1, len(catalog.categories)),
            random.randint(1, 3)
        )

        for category in categories:
            catalog.attach_product(product, category)

    return catalog