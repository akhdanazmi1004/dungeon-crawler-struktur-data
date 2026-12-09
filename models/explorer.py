from structures.linked_list import VisitHistory
from structures.stack import Stack

class Explorer:
    """Merepresentasikan pemain, inventaris (List), riwayat (Linked List), dan jejak balik (Stack)."""
    def __init__(self, start_room, start_room_name):
        self.current_room = start_room
        self.inventory = []  # Array List Python
        self.discovered_rooms = [start_room]
        self.history = VisitHistory()  # Single Linked List
        self.backtrack_stack = Stack()  # Stack untuk undo/backtrack manual

        self.history.append(start_room, start_room_name)

    def move(self, target_room, graph):
        if target_room not in graph.rooms:
            return False, "ID ruangan tidak ditemukan di peta."

        if target_room not in graph.neighbors(self.current_room):
            return False, f"Tidak ada lorong langsung dari {self.current_room} ke {target_room}!"

        # Simpan posisi lama ke Stack untuk fitur backtrack
        self.backtrack_stack.push(self.current_room)
        self.current_room = target_room

        room_data = graph.rooms[target_room]
        room_data["visited"] = True
        if target_room not in self.discovered_rooms:
            self.discovered_rooms.append(target_room)

        self.history.append(target_room, room_data["name"])
        return True, f"Berhasil berpindah ke {target_room} - {room_data['name']}."

    def backtrack(self, graph):
        if self.backtrack_stack.is_empty():
            return False, "Tidak bisa mundur lagi, kamu sudah di titik awal!"

        prev_room = self.backtrack_stack.pop()
        self.current_room = prev_room
        room_data = graph.rooms[prev_room]
        self.history.append(prev_room, f"{room_data['name']} [Backtrack]")
        return True, f"Mundur (Backtrack) kembali ke {prev_room} - {room_data['name']}."

    def collect_item(self, graph):
        room_data = graph.rooms[self.current_room]
        item = room_data.get("item")
        if not item:
            return False, "Tidak ada item/harta di ruangan ini."

        self.inventory.append(item)
        room_data["item"] = None
        return True, f"Item '{item}' berhasil diambil ke inventaris!"