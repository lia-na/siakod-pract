import unittest

from algorithms.simple_queue import Queue


class TestQueue(unittest.TestCase):
    def test_empty(self):
        queue = Queue()
        self.assertTrue(queue.is_empty())

    def test_fifo(self):
        queue = Queue()
        queue.push(10)
        queue.push(20)
        queue.push(30)

        self.assertEqual(queue.pop(), 10)
        self.assertEqual(queue.pop(), 20)
        self.assertEqual(queue.pop(), 30)
        self.assertTrue(queue.is_empty())

    def test_pop_empty(self):
        queue = Queue()

        with self.assertRaises(IndexError):
            queue.pop()

    def test_reuse(self):
        queue = Queue()
        queue.push(10)
        queue.pop()
        queue.push(20)

        self.assertEqual(queue.pop(), 20)
        self.assertTrue(queue.is_empty())


if __name__ == "__main__":
    unittest.main()