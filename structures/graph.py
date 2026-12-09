from structures.queue import Queue
from structures.stack import Stack

class DungeonGraph:
    """Graph tak berbobot menggunakan Adjacency List & Dictionary detail ruangan."""
    def __init__(self):
        self.adj_list = {}  # {room_id: [neighbor_id, ...]}
        self.rooms = {}     # {room_id: {name, desc, item, event, visited}}

    def add_room(self, room_id, name, desc, item=None, event="Aman"):
        if room_id not in self.adj_list:
            self.adj_list[room_id] = []
            self.rooms[room_id] = {
                "name": name,
                "desc": desc,
                "item": item,
                "event": event,
                "visited": False
            }

    def add_corridor(self, room_a, room_b, bidirectional=True):
        if room_a in self.adj_list and room_b in self.adj_list:
            if room_b not in self.adj_list[room_a]:
                self.adj_list[room_a].append(room_b)
            if bidirectional and room_a not in self.adj_list[room_b]:
                self.adj_list[room_b].append(room_a)

    def neighbors(self, room_id):
        return self.adj_list.get(room_id, [])

    def bfs_path(self, start, goal):
        """Mencari jalur dengan jumlah lorong (edge) paling sedikit menggunakan Queue."""
        if start not in self.adj_list or goal not in self.adj_list:
            return None

        visited = set([start])
        queue = Queue()
        queue.enqueue([start])  # Menyimpan path sejauh ini

        while not queue.is_empty():
            path = queue.dequeue()
            current_room = path[-1]

            if current_room == goal:
                return path

            for neighbor in self.neighbors(current_room):
                if neighbor not in visited:
                    visited.add(neighbor)
                    new_path = list(path)
                    new_path.append(neighbor)
                    queue.enqueue(new_path)

        return None  # Tidak ada jalur (ruangan terisolasi)

    def dfs_traversal(self, start):
        """Eksplorasi cabang menggunakan Stack (LIFO) & mencatat langkah backtracking."""
        if start not in self.adj_list:
            return [], []

        visited = set()
        stack = Stack()
        stack.push(start)
        visit_order = []
        trace_log = []

        while not stack.is_empty():
            current = stack.pop()
            if current not in visited:
                visited.add(current)
                visit_order.append(current)
                trace_log.append(f"Masuk ke {current} ({self.rooms[current]['name']})")

                # Masukkan tetangga secara terbalik agar urutan eksplorasi natural
                unvisited_neighbors = [n for n in self.neighbors(current) if n not in visited]
                if not unvisited_neighbors:
                    trace_log.append(f"  [!] {current} buntu/habis cabang -> Backtracking via Stack...")
                for neighbor in reversed(unvisited_neighbors):
                    stack.push(neighbor)

        return visit_order, trace_log