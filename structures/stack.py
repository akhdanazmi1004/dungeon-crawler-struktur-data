from models.node import Node

class Stack:
    """Implementasi Stack (LIFO) manual untuk DFS dan Backtracking."""
    def __init__(self):
        self.top = None
        self._size = 0

    def is_empty(self):
        return self.top is None

    def push(self, item):
        new_node = Node(item)
        new_node.next = self.top
        self.top = new_node
        self._size += 1

    def pop(self):
        if self.is_empty():
            return None
        popped_data = self.top.data
        self.top = self.top.next
        self._size -= 1
        return popped_data

    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    def to_list(self):
        items = []
        curr = self.top
        while curr:
            items.append(curr.data)
            curr = curr.next
        return items[::-1]  # Urut dari bawah ke atas