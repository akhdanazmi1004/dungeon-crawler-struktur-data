from services.dungeon_service import DungeonService

def print_header():
    print("=" * 60)
    print("       DUNGEON CRAWLER MAP EXPLORER (MODE CLI)")
    print("=" * 60)

def main():
    service = DungeonService()

    while True:
        print_header()
        curr_id, room, neighbors = service.get_current_info()
        print(f"Posisi Saat Ini : [{curr_id}] {room['name']} (Tujuan: {service.goal_room})")
        print(f"Deskripsi       : {room['desc']}")
        print(f"Kondisi/Bahaya  : {room['event']}")
        print(f"Item di Ruangan : {room['item'] if room['item'] else 'Kosong'}")
        print(f"Tetangga (Akses): {', '.join(neighbors) if neighbors else 'Tidak ada'}")
        print("-" * 60)
        print("Menu:")
        print("1. Pindah ke Ruangan Tetangga")
        print("2. Ambil Item / Harta")
        print("3. Mundur ke Ruangan Sebelumnya (Stack Backtrack)")
        print("4. Cari Jalur Terpendek ke Tujuan (BFS - Queue)")
        print("5. Simulasi Eksplorasi Cabang (DFS - Stack)")
        print("6. Lihat Peta & Status Kunjungan Semua Ruangan")
        print("7. Lihat Inventaris & Riwayat Perjalanan (Linked List)")
        print("0. Keluar")
        print("-" * 60)

        choice = input("Pilih menu (0-7): ").strip()

        if choice == "1":
            target = input("Masukkan ID ruangan tujuan (misal R2): ").strip().upper()
            ok, msg = service.explorer.move(target, service.graph)
            print(f"\n>> {msg}")
            if ok and target == service.goal_room:
                print("🎉 SELAMAT! Kamu berhasil mencapai Treasure Vault!")

        elif choice == "2":
            _, msg = service.explorer.collect_item(service.graph)
            print(f"\n>> {msg}")

        elif choice == "3":
            _, msg = service.explorer.backtrack(service.graph)
            print(f"\n>> {msg}")

        elif choice == "4":
            goal = input(f"Masukkan ID tujuan (Enter untuk default {service.goal_room}): ").strip().upper()
            if not goal:
                goal = service.goal_room
            path = service.graph.bfs_path(curr_id, goal)
            if path:
                print(f"\n>> [BFS] Jalur terpendek ({len(path)-1} lorong): {' -> '.join(path)}")
                print("   (Catatan: Ini hanya hasil pencarian, tidak mengubah riwayat perjalanan aktual)")
            else:
                print(f"\n>> [BFS] Tidak ditemukan jalur dari {curr_id} ke {goal} (Terisolasi/Tidak valid).")

        elif choice == "5":
            order, logs = service.graph.dfs_traversal(curr_id)
            print(f"\n>> [DFS] Urutan Kunjungan dari {curr_id}: {' -> '.join(order)}")
            print("   Log Eksplorasi & Backtracking:")
            for log in logs:
                print(f"   - {log}")

        elif choice == "6":
            print("\n--- DAFTAR RUANGAN DUNGEON ---")
            for r_id, data in service.graph.rooms.items():
                status = "Sudah Dikunjungi" if data["visited"] else "Belum"
                conn = ", ".join(service.graph.neighbors(r_id)) or "Terisolasi"
                print(f"[{r_id}] {data['name']:<18} | Status: {status:<16} | Tetangga: {conn}")

        elif choice == "7":
            inv = ", ".join(service.explorer.inventory) if service.explorer.inventory else "Kosong"
            print(f"\n>> Inventaris (List)       : {inv}")
            print(f">> Riwayat (Linked List) : {service.explorer.history.display()}")

        elif choice == "0":
            print("Terima kasih telah bermain Dungeon Crawler Map Explorer!")
            break
        else:
            print("\n>> Input tidak valid! Masukkan angka 0 - 7.")

        input("\nTekan Enter untuk melanjutkan...")

if __name__ == "__main__":
    main()