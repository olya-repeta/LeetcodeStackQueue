class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class Queue:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def push_to_back(self, x):
        new_node = Node(x)
        if self.tail:
            self.tail.next = new_node
        self.tail = new_node
        if not self.head:
            self.head = new_node
        self._size += 1

    def pop_from_front(self):
        if self.is_empty():
            return None
        val = self.head.value
        self.head = self.head.next
        if not self.head:
            self.tail = None
        self._size -= 1
        return val

    def peek_front(self):
        return self.head.value if self.head else None

    def size(self):
        return self._size

    def is_empty(self):
        return self._size == 0

class MyStack:
    def __init__(self):
        self.queue = Queue()

    def push(self, x: int) -> None:
        self.queue.push_to_back(x)
        for _ in range(self.queue.size() - 1):
            rotated_item = self.queue.pop_from_front()
            self.queue.push_to_back(rotated_item)

    def pop(self) -> int:
        return self.queue.pop_from_front()

    def top(self) -> int:
        return self.queue.peek_front()

    def empty(self) -> bool:
        return self.queue.is_empty()
