class Queue:
    def __init__(self):
        self._items = []
        self._head = 0

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Empty queue")

        item = self._items[self._head]
        self._head += 1
        return item

    def is_empty(self):
        return self._head >= len(self._items)