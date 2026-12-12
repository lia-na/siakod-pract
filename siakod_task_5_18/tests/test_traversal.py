import unittest

from algorithms.traversal import dfs_intervals


class TestDFS(unittest.TestCase):
    def test_single_node(self):
        tree = [[]]

        tin, tout = dfs_intervals(0, lambda v: tree[v], 1)

        self.assertEqual(tin, [0])
        self.assertEqual(tout, [1])

    def test_tree(self):
        tree = [[1, 2], [3, 4], [], [], []]

        tin, tout = dfs_intervals(0, lambda v: tree[v], 5)

        self.assertEqual(tin, [0, 1, 7, 2, 4])
        self.assertEqual(tout, [9, 6, 8, 3, 5])

    def test_chain(self):
        tree = [[1], [2], []]

        tin, tout = dfs_intervals(0, lambda v: tree[v], 3)

        self.assertEqual(tin, [0, 1, 2])
        self.assertEqual(tout, [5, 4, 3])


if __name__ == "__main__":
    unittest.main()