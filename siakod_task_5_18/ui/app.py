import tkinter as tk
from tkinter import ttk, messagebox

from catalog.random_data import generate_catalog


class App:
    def __init__(self, root):
        self.catalog = generate_catalog()

        root.title("Каталог товаров")
        root.geometry("850x500")

        ttk.Style().theme_use("clam")

        self.tree = ttk.Treeview(root)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        panel = ttk.Frame(root, padding=10)
        panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        ttk.Label(panel, text="Товары категории").pack()

        self.products = tk.Listbox(panel, exportselection=False)
        self.products.pack(fill=tk.BOTH, expand=True)

        ttk.Button(
            panel,
            text="Найти путь к товару",
            command=self.find_path
        ).pack(fill=tk.X)

        ttk.Label(panel, text="Новый родитель (ID)").pack()

        self.parent_entry = ttk.Entry(panel)
        self.parent_entry.pack(fill=tk.X)

        ttk.Button(
            panel,
            text="Перенести категорию",
            command=self.move_category
        ).pack(fill=tk.X)

        self.tree.tag_configure(
            "path", background="lightgreen", foreground="black"
        )

        self.tree.bind("<<TreeviewSelect>>", self.show_products)

        self.product_ids = []
        self.refresh_tree()

    def refresh_tree(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        self.insert_category(0, "")

    def insert_category(self, category, parent):
        name = self.catalog.categories[category]
        tin = self.catalog.tin[category]
        tout = self.catalog.tout[category]

        self.tree.insert(
            parent,
            "end",
            iid=str(category),
            text=f"{category}: {name} [{tin}, {tout}]",
            open=True
        )

        for child in self.catalog.children[category]:
            self.insert_category(child, str(category))

    def show_products(self, event=None):
        selection = self.tree.selection()

        if not selection:
            return

        self.products.delete(0, tk.END)

        category = int(selection[0])
        self.product_ids = self.catalog.get_branch_products(category)

        for product in self.product_ids:
            self.products.insert(
                tk.END, self.catalog.products[product]
            )

    def find_path(self):
        category = self.tree.selection()
        product = self.products.curselection()

        if not category or not product:
            messagebox.showwarning(
                "Внимание", "Выберите категорию и товар"
            )
            return

        for i in range(len(self.catalog.categories)):
            self.tree.item(str(i), tags=())

        path = self.catalog.nearest_attached_category(
            self.product_ids[product[0]],
            int(category[0])
        )

        if path is None:
            messagebox.showinfo("Поиск", "Путь не найден")
            return

        self.tree.selection_remove(*category)

        for node in path:
            self.tree.item(str(node), tags=("path",), open=True)

    def move_category(self):
        selection = self.tree.selection()

        if not selection:
            return

        category = int(selection[0])

        try:
            parent = int(self.parent_entry.get())
            moved = self.catalog.move_category(category, parent)
        except (ValueError, IndexError):
            messagebox.showerror("Ошибка", "Некорректный ID")
            return

        if not moved:
            messagebox.showerror("Ошибка", "Перенос невозможен")
            return

        self.refresh_tree()
        self.tree.selection_set(str(category))
        self.show_products()