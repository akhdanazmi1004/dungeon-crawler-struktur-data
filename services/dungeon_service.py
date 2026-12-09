from structures.graph import DungeonGraph
from models.explorer import Explorer

class DungeonService:
    def __init__(self):
        self.graph = DungeonGraph()
        self._build_map()
        start_name = self.graph.rooms["R1"]["name"]
        self.graph.rooms["R1"]["visited"] = True
        self.explorer = Explorer("R1", start_name)
        self.goal_room = "R9"

    def _build_map(self):
        # 10 Ruangan (Memenuhi batasan 8-12 ruangan di panduan)
        self.graph.add_room("R1", "Entrance Gate", "Gerbang masuk dungeon yang dingin.", "Obor Tua", "Aman")
        self.graph.add_room("R2", "Grand Hall", "Aula besar dengan pilar batu kuno.", None, "Aman")
        self.graph.add_room("R3", "Dark Cave", "Gua gelap dan lembap. Jalan buntu!", "Koin Emas", "Jebakan Batu")
        self.graph.add_room("R4", "Armory", "Ruang senjata terbengkalai.", "Pedang Besi", "Aman")
        self.graph.add_room("R5", "Underground River", "Aliran sungai bawah tanah deras.", "Ramuan HP", "Aman")
        self.graph.add_room("R6", "Goblin Guardpost", "Pos penjagaan monster kecil.", "Kunci Perak", "Monster Goblin")
        self.graph.add_room("R7", "Cursed Library", "Perpustakaan penuh gulungan sihir.", "Peta Kuno", "Jebakan Racun")
        self.graph.add_room("R8", "Altar Room", "Ruang altar bercahaya biru.", "Kristal Mana", "Aman")
        self.graph.add_room("R9", "Treasure Vault", "Ruang harta karun utama (TUJUAN AKHIR)!", "Mahkota Raja", "Boss Penjaga")
        self.graph.add_room("R10", "Secret Chamber", "Ruangan rahasia terkunci tanpa lorong (Isolasi).", "Relik Naga", "Terkunci")

        # Koneksi lorong (Edges)
        self.graph.add_corridor("R1", "R2")
        self.graph.add_corridor("R1", "R3")  # R3 jalan buntu
        self.graph.add_corridor("R2", "R4")
        self.graph.add_corridor("R2", "R5")
        self.graph.add_corridor("R4", "R6")
        self.graph.add_corridor("R5", "R7")
        self.graph.add_corridor("R6", "R8")
        self.graph.add_corridor("R7", "R8")
        self.graph.add_corridor("R8", "R9")  # R9 adalah tujuan
        # R10 sengaja tidak dihubungkan untuk menguji skenario node terisolasi pada BFS

    def get_current_info(self):
        curr = self.explorer.current_room
        return curr, self.graph.rooms[curr], self.graph.neighbors(curr)