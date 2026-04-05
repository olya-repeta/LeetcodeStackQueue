class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class MyStack:
    def __init__(self):
        self.top_node = None
        self._size = 0

    def push(self, val):
        new_node = Node(val)
        new_node.next = self.top_node
        self.top_node = new_node
        self._size += 1

    def pop(self):
        if self.is_empty():
            return None
        val = self.top_node.val
        self.top_node = self.top_node.next
        self._size -= 1
        return val

    def is_empty(self):
        return self._size == 0

class FreqStack:

    def __init__(self):
        self.freq = {}
        self.group = {}
        self.max_freq = 0

    def push(self, val: int) -> None:
        f = self.freq.get(val, 0) + 1
        self.freq[val] = f
        if f > self.max_freq:
            self.max_freq = f
        if f not in self.group:
            self.group[f] = MyStack()
        self.group[f].push(val)

    def pop(self) -> int:
        target_stack = self.group[self.max_freq]
        val = target_stack.pop()
        self.freq[val] -= 1
        if target_stack.is_empty():
            self.max_freq -= 1
        return val
