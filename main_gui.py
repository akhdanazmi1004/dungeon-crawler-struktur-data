import tkinter as tk
from tkinter import messagebox, scrolledtext
import math
import time
from services.dungeon_service import DungeonService

class DungeonGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Dungeon Crawler Map Explorer - Animated Edition")
        self.root.geometry("1100x680")
        self.root.configure(bg="#11111b")

        self.service = DungeonService()

        # Koordinat 2D untuk 10 Ruangan di Canvas (x, y) agar membentuk layout peta natural
        self.room_coords = {
            "R1": (80, 260),    # Entrance Gate
            "R2": (220, 160),   # Grand Hall
            "R3": (200, 380),   # Dark Cave (Buntu)
            "R4": (380, 80),    # Armory
            "R5": (380, 240),   # Underground River
            "R6": (540, 80),    # Goblin Guardpost
            "R7": (540, 240),   # Cursed Library
            "R8": (680, 160),   # Altar Room
            "R9": (820, 160),   # Treasure Vault (Goal)
            "R10": (820, 350),  # Secret Chamber (Isolasi)
        }

        # Posisi aktual avatar animasi (x, y)
        start_x, start_y = self.room_coords["R1"]
        self.player_x = start_x
        self.player_y = start_y
        self.is_animating = False

        self._setup_ui()
        self.draw_map()
        self.refresh_ui()

    def _setup_ui(self):
        # Header
        header = tk.Label(
            self.root, text="🏰 DUNGEON CRAWLER - ANIMATED MAP EXPLORER 🏰",
            font=("Consolas", 16, "bold"), bg="#11111b", fg="#f9e2af", pady=10
        )
        header.pack(fill=tk.X)

        # Kontainer utama
        main_frame = tk.Frame(self.root, bg="#11111b", padx=10, pady=5)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Panel Kiri: Kontrol & Status
        left_frame = tk.Frame(main_frame, bg="#1e1e2e", padx=12, pady=12, relief=tk.RIDGE, bd=2, width=320)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 8))
        left_frame.pack_propagate(False)

        # Panel Kanan: Canvas Peta & Log
        right_frame = tk.Frame(main_frame, bg="#11111b")
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # --- ISI PANEL KIRI ---
        self.lbl_room = tk.Label(left_frame, text="", font=("Consolas", 13, "bold"), bg="#1e1e2e", fg="#a6e3a1", anchor="w")
        self.lbl_room.pack(fill=tk.X)

        self.lbl_desc = tk.Label(left_frame, text="", font=("Arial", 9), bg="#1e1e2e", fg="#cdd6f4", wraplength=290, justify="left", anchor="w", height=3)
        self.lbl_desc.pack(fill=tk.X, pady=3)

        self.lbl_status = tk.Label(left_frame, text="", font=("Consolas", 9), bg="#1e1e2e", fg="#fab387", justify="left", anchor="w")
        self.lbl_status.pack(fill=tk.X, pady=5)

        tk.Label(left_frame, text="Pintu / Lorong Tersedia:", font=("Arial", 9, "bold"), bg="#1e1e2e", fg="#89b4fa").pack(anchor="w", pady=(8, 2))
        self.neighbor_frame = tk.Frame(left_frame, bg="#1e1e2e")
        self.neighbor_frame.pack(fill=tk.X, pady=2)

        btn_style = {"font": ("Arial", 9, "bold"), "pady": 5, "cursor": "hand2", "bd": 1}
        self.btn_collect = tk.Button(left_frame, text="💎 Ambil Item di Ruangan", bg="#a6e3a1", fg="#11111b", command=self.action_collect, **btn_style)
        self.btn_collect.pack(fill=tk.X, pady=3)

        self.btn_back = tk.Button(left_frame, text="↩️ Mundur / Backtrack (Stack)", bg="#f38ba8", fg="#11111b", command=self.action_backtrack, **btn_style)
        self.btn_back.pack(fill=tk.X, pady=3)

        # BFS Control
        bfs_frame = tk.Frame(left_frame, bg="#1e1e2e")
        bfs_frame.pack(fill=tk.X, pady=(8, 2))
        tk.Label(bfs_frame, text="Ke:", bg="#1e1e2e", fg="#cdd6f4", font=("Arial", 9)).pack(side=tk.LEFT)
        self.entry_goal = tk.Entry(bfs_frame, width=5, font=("Consolas", 10), bg="#313244", fg="#ffffff", insertbackground="white")
        self.entry_goal.insert(0, "R9")
        self.entry_goal.pack(side=tk.LEFT, padx=5)
        self.btn_bfs = tk.Button(bfs_frame, text="🔍 Animasi Jalur BFS (Queue)", bg="#89b4fa", fg="#11111b", font=("Arial", 9, "bold"), command=self.action_bfs)
        self.btn_bfs.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # DFS Control
        self.btn_dfs = tk.Button(left_frame, text="⚡ Animasi Eksplorasi DFS (Stack)", bg="#cba6f7", fg="#11111b", command=self.action_dfs, **btn_style)
        self.btn_dfs.pack(fill=tk.X, pady=3)

        # Riwayat perjalanan
        tk.Label(left_frame, text="Riwayat (Linked List):", font=("Arial", 9, "bold"), bg="#1e1e2e", fg="#94e2d5").pack(anchor="w", pady=(8, 1))
        self.lbl_history = tk.Label(left_frame, text="", font=("Consolas", 8), bg="#181825", fg="#94e2d5", wraplength=290, justify="left", anchor="nw", height=4, bd=1, relief=tk.SUNKEN)
        self.lbl_history.pack(fill=tk.X)

        # --- PANEL KANAN ---
        # Canvas Peta
        self.canvas = tk.Canvas(right_frame, bg="#181825", height=380, highlightthickness=1, highlightbackground="#313244")
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # Log Box di bagian bawah kanan
        tk.Label(right_frame, text="📜 Log Petualangan & Komparasi Algoritma:", font=("Arial", 9, "bold"), bg="#11111b", fg="#f9e2af").pack(anchor="w", pady=(5, 2))
        self.log_box = scrolledtext.ScrolledText(right_frame, height=9, font=("Consolas", 9), bg="#1e1e2e", fg="#cdd6f4", bd=1)
        self.log_box.pack(fill=tk.X)

    def log(self, text):
        self.log_box.insert(tk.END, text + "\n")
        self.log_box.see(tk.END)

    def draw_map(self, highlight_edges=None, highlight_nodes=None, animated_node=None):
        """Menggambar ulang seluruh graph dungeon pada canvas."""
        self.canvas.delete("all")
        highlight_edges = highlight_edges or []
        highlight_nodes = highlight_nodes or []

        # 1. Gambar Lorong / Edges
        for room_a, neighbors in self.service.graph.adj_list.items():
            x1, y1 = self.room_coords[room_a]
            for room_b in neighbors:
                x2, y2 = self.room_coords[room_b]
                # Cek apakah edge ini masuk daftar highlight
                if (room_a, room_b) in highlight_edges or (room_b, room_a) in highlight_edges:
                    self.canvas.create_line(x1, y1, x2, y2, fill="#f9e2af", width=4, tags="edge")
                else:
                    self.canvas.create_line(x1, y1, x2, y2, fill="#45475a", width=2, tags="edge")

        # 2. Gambar Ruangan / Nodes
        for r_id, coords in self.room_coords.items():
            x, y = coords
            r_data = self.service.graph.rooms[r_id]
            r = 18

            # Warna dasar berdasarkan status
            if r_id == "R9":  # Goal
                color = "#f9e2af" if r_data["visited"] else "#fab387"
                outline = "#f38ba8"
                outline_w = 3
            elif r_id == animated_node:
                color = "#f5c2e7"
                outline = "#ffffff"
                outline_w = 4
            elif r_id in highlight_nodes:
                color = "#89b4fa"
                outline = "#ffffff"
                outline_w = 3
            elif r_data["visited"]:
                color = "#a6e3a1"
                outline = "#585b70"
                outline_w = 2
            elif r_id == "R10":  # Terisolasi
                color = "#313244"
                outline = "#f38ba8"
                outline_w = 1
            else:
                color = "#313244"
                outline = "#7f849c"
                outline_w = 2

            self.canvas.create_oval(x-r, y-r, x+r, y+r, fill=color, outline=outline, width=outline_w, tags=f"room_{r_id}")

            # Text Label ID & Nama Singkat
            self.canvas.create_text(x, y-2, text=r_id, fill="#11111b" if color != "#313244" else "#cdd6f4", font=("Consolas", 9, "bold"))
            name_short = r_data["name"].split()[0]
            self.canvas.create_text(x, y+27, text=name_short, fill="#cdd6f4", font=("Arial", 8))

            # Indikator Item
            if r_data["item"]:
                self.canvas.create_text(x, y-26, text="💎", fill="#f9e2af", font=("Arial", 8))

        # 3. Gambar Player Avatar (Bulatan Berpijar)
        px, py = self.player_x, self.player_y
        self.canvas.create_oval(px-11, py-11, px+11, py+11, fill="#f38ba8", outline="#ffffff", width=2, tags="player_glow")
        self.canvas.create_oval(px-6, py-6, px+6, py+6, fill="#ffffff", tags="player")

    def animate_player_movement(self, from_room, to_room, callback=None):
        """Animasi meluncur (sliding animation) avatar dari dari satu node ke node lain."""
        self.is_animating = True
        x1, y1 = self.room_coords[from_room]
        x2, y2 = self.room_coords[to_room]

        steps = 15
        delay = 20  # ms per frame

        for i in range(1, steps + 1):
            t = i / steps
            # Smooth interpolation (ease-out)
            t_smooth = t * (2 - t)
            self.player_x = x1 + (x2 - x1) * t_smooth
            self.player_y = y1 + (y2 - y1) * t_smooth

            self.draw_map()
            self.root.update()
            time.sleep(delay / 1000)

        self.player_x, self.player_y = x2, y2
        self.draw_map()
        self.is_animating = False
        if callback:
            callback()

    def refresh_ui(self):
        curr_id, room, neighbors = self.service.get_current_info()
        self.lbl_room.config(text=f"📍 Posisi: [{curr_id}] {room['name']}")
        self.lbl_desc.config(text=room['desc'])

        item_txt = room['item'] if room['item'] else "(Sudah diambil/Kosong)"
        inv_txt = ", ".join(self.service.explorer.inventory) if self.service.explorer.inventory else "(Kosong)"
        self.lbl_status.config(text=f"⚠️ Bahaya: {room['event']}\n📦 Item  : {item_txt}\n🎒 Tas   : {inv_txt}")

        # Tombol Tetangga
        for widget in self.neighbor_frame.winfo_children():
            widget.destroy()

        for n_id in neighbors:
            n_name = self.service.graph.rooms[n_id]["name"]
            btn = tk.Button(
                self.neighbor_frame, text=f"🚪 Ke {n_id} ({n_name})",
                bg="#313244", fg="#cdd6f4", font=("Arial", 8, "bold"), anchor="w", padx=10,
                command=lambda target=n_id: self.action_move(target)
            )
            btn.pack(fill=tk.X, pady=1)

        self.lbl_history.config(text=self.service.explorer.history.display())

    def action_move(self, target):
        if self.is_animating:
            return

        curr = self.service.explorer.current_room
        ok, msg = self.service.explorer.move(target, self.service.graph)

        if ok:
            self.log(f"👟 {msg}")
            self.animate_player_movement(curr, target, callback=self.refresh_ui)
            if target == self.service.goal_room:
                messagebox.showinfo("Kemenangan!", "🎉 Selamat! Kamu berhasil mencapai Treasure Vault (R9)!")
        else:
            self.log(f"❌ {msg}")

    def action_collect(self):
        curr = self.service.explorer.current_room
        item = self.service.graph.rooms[curr].get("item")
        ok, msg = self.service.explorer.collect_item(self.service.graph)
        self.log(f"📥 {msg}")
        if ok and item:
            # Animasi teks mengapung di canvas
            cx, cy = self.room_coords[curr]
            for step in range(12):
                self.draw_map()
                self.canvas.create_text(cx, cy - 25 - step * 2, text=f"+ {item} ✨", fill="#f9e2af", font=("Arial", 10, "bold"))
                self.root.update()
                time.sleep(0.03)
        self.refresh_ui()

    def action_backtrack(self):
        if self.is_animating:
            return

        curr = self.service.explorer.current_room
        stack_top = self.service.explorer.backtrack_stack.peek()

        if stack_top:
            ok, msg = self.service.explorer.backtrack(self.service.graph)
            if ok:
                self.log(f"↩️ {msg}")
                self.animate_player_movement(curr, stack_top, callback=self.refresh_ui)
        else:
            self.log("⚠️ Tidak bisa mundur lagi, Stack Backtrack kosong!")

    def action_bfs(self):
        """Animasi visualisasi pencarian jalur terpendek BFS (Queue)."""
        if self.is_animating:
            return

        curr_id = self.service.explorer.current_room
        goal = self.entry_goal.get().strip().upper()

        if goal not in self.service.graph.rooms:
            self.log(f"❌ Ruangan {goal} tidak ditemukan!")
            return

        path = self.service.graph.bfs_path(curr_id, goal)
        self.log(f"🔍 [BFS] Memulai pencarian jalur dari {curr_id} ke {goal}...")

        # Animasi langkah eksplorasi BFS
        # Mengikuti prinsip Queue: scan layer demi layer
        from structures.queue import Queue
        q = Queue()
        q.enqueue([curr_id])
        visited = {curr_id}

        edges_scanned = []
        nodes_scanned = []

        while not q.is_empty():
            current_path = q.dequeue()
            curr = current_path[-1]
            nodes_scanned.append(curr)

            self.draw_map(highlight_edges=edges_scanned, highlight_nodes=nodes_scanned, animated_node=curr)
            self.root.update()
            time.sleep(0.3)  # Jeda visual animasi

            if curr == goal:
                break

            for nxt in self.service.graph.neighbors(curr):
                if nxt not in visited:
                    visited.add(nxt)
                    edges_scanned.append((curr, nxt))
                    q.enqueue(current_path + [nxt])

        if path:
            self.log(f"✅ [BFS] Jalur ditemukan: {' -> '.join(path)}")
            # Animasi jalur akhir berkedip emas
            path_edges = [(path[i], path[i+1]) for i in range(len(path)-1)]
            for _ in range(4):
                self.draw_map(highlight_edges=path_edges, highlight_nodes=path)
                self.root.update()
                time.sleep(0.2)
                self.draw_map()
                self.root.update()
                time.sleep(0.1)
            self.draw_map(highlight_edges=path_edges, highlight_nodes=path)
        else:
            self.log(f"❌ [BFS] Tidak ada jalur dari {curr_id} ke {goal} (Ruangan Terisolasi!).")
            self.draw_map()

    def action_dfs(self):
        """Animasi visualisasi DFS (Stack) & Backtracking."""
        if self.is_animating:
            return

        curr_id = self.service.explorer.current_room
        self.log(f"⚡ [DFS] Memulai simulasi eksplorasi cabang dari {curr_id}...")

        order, logs = self.service.graph.dfs_traversal(curr_id)

        visited_nodes = []
        path_edges = []

        for log in logs:
            self.log(f"  {log}")
            # Ekstrak node dari log
            words = log.split()
            if "Masuk" in log:
                node = words[2]
                visited_nodes.append(node)
                if len(visited_nodes) > 1:
                    prev = visited_nodes[-2]
                    if node in self.service.graph.neighbors(prev):
                        path_edges.append((prev, node))
                self.draw_map(highlight_edges=path_edges, highlight_nodes=visited_nodes, animated_node=node)
            elif "Backtracking" in log:
                node = words[1]
                # Efek flash merah/buntu
                self.draw_map(highlight_edges=path_edges, highlight_nodes=visited_nodes, animated_node=node)
                time.sleep(0.15)

            self.root.update()
            time.sleep(0.35)

        self.log(f"✅ [DFS] Selesai menjelajahi cabang: {' -> '.join(order)}")
        time.sleep(1)
        self.draw_map()

if __name__ == "__main__":
    root = tk.Tk()
    app = DungeonGUI(root)
    root.mainloop()