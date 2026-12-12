import unittest

from algorithms.traversal import dfs_intervals, is_nested, bfs_path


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


class TestNested(unittest.TestCase):
    def test_nested(self):
        tree = [[1, 2], [3], [], []]

        tin, tout = dfs_intervals(0, lambda v: tree[v], 4)

        self.assertTrue(is_nested(3, 1, tin, tout))
        self.assertFalse(is_nested(2, 1, tin, tout))
        self.assertTrue(is_nested(1, 1, tin, tout))


class TestBFS(unittest.TestCase):
    def test_path(self):
        tree = [[1, 2], [3], [], []]

        path = bfs_path(0, lambda v: tree[v],
                        lambda v: v == 3, 4)

        self.assertEqual(path, [0, 1, 3])

    def test_nearest(self):
        tree = [[1, 2], [3], [], []]

        path = bfs_path(0, lambda v: tree[v],
                        lambda v: v in [2, 3], 4)

        self.assertEqual(path, [0, 2])

    def test_no_path(self):
        tree = [[1], [], []]

        path = bfs_path(0, lambda v: tree[v],
                        lambda v: v == 2, 3)

        self.assertIsNone(path)

    def test_start_is_target(self):
        tree = [[]]

        path = bfs_path(0, lambda v: tree[v],
                        lambda v: v == 0, 1)

        self.assertEqual(path, [0])

    def test_cycle(self):
        graph = [[1], [0, 2], [1]]

        path = bfs_path(0, lambda v: graph[v],
                        lambda v: v == 2, 3)

        self.assertEqual(path, [0, 1, 2])


if __name__ == "__main__":
    unittest.main()