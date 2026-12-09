from models.node import Node

class VisitHistory:
    """Single Linked List untuk mencatat urutan ruangan yang benar-benar dilewati pemain."""
    def __init__(self):
        self.head = None
        self.tail = None
        self.count = 0

    def append(self, room_id, room_name):
        record = f"{room_id} ({room_name})"
        new_node = Node(record)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.count += 1

    def get_history_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def display(self):
        history = self.get_history_list()
        if not history:
            return "Belum ada riwayat perjalanan."
        return " -> ".join(history)