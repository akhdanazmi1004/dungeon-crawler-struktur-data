# 🏰 Dungeon Crawler Map Explorer

Proyek Mini Praktikum Struktur Data berbasis Python dengan antarmuka **Command Line Interface (CLI)** dan tambahan antarmuka grafis interaktif berbasis **Tkinter (GUI)** lengkap dengan animasi visualisasi *Graph*, *BFS*, dan *DFS*.

---

## 📖 Deskripsi Proyek
**Dungeon Crawler Map Explorer** adalah simulasi permainan eksplorasi ruang bawah tanah (*dungeon*) yang terdiri dari 10 ruangan yang saling terhubung melalui lorong. Pemain memulai petualangan dari gerbang masuk (`R1`) dan harus mencapai ruang harta karun utama (`R9`) sambil mengumpulkan item, menghindari jalan buntu, serta memanfaatkan algoritma pencarian jalur terpendek (**BFS**) dan eksplorasi cabang (**DFS**).

---

## 🗂️ Struktur Folder Proyek

```text
dungeon_crawler/
├── main_cli.py              # Program utama berbasis Terminal / CLI (Wajib)
├── main_gui.py              # Program tambahan berbasis Tkinter GUI + Animasi
├── models/
│   ├── __init__.py
│   ├── node.py              # Class Node dasar untuk Linked List, Stack, & Queue
│   └── explorer.py          # Class Explorer (Pemain, Inventaris, & Navigasi)
├── structures/
│   ├── __init__.py
│   ├── linked_list.py       # Single Linked List (VisitHistory)
│   ├── stack.py             # Stack LIFO manual (DFS & Backtracking)
│   ├── queue.py             # Queue FIFO manual (BFS)
│   └── graph.py             # Graph Adjacency List, algoritma BFS & DFS
├── services/
│   ├── __init__.py
│   └── dungeon_service.py   # Pengelola logika permainan & inisialisasi 10 ruangan
└── README.md                # Dokumentasi proyek
```

---

## 🧠 Rancangan Struktur Data & Alasan Pemilihan

Seluruh struktur data inti diimplementasikan secara mandiri menggunakan *class* dan *node* tanpa menggunakan library struktur data instan:

| Struktur Data | Penerapan dalam Proyek | Alasan Pemilihan |
| :--- | :--- | :--- |
| **Graph (Adjacency List)** | Merepresentasikan ruangan sebagai *vertex* dan lorong sebagai *edge* (`DungeonGraph`). | Efisien untuk peta *dungeon* yang jumlah koneksinya jarang (*sparse graph*). |
| **Dictionary** | Menyimpan detail atribut tiap ruangan berdasarkan `room_id` (`name`, `desc`, `item`, `event`, `visited`). | Pencarian detail ruangan berdasarkan ID berjalan dalam waktu konstan $O(1)$. |
| **Array List (`list`)** | Menyimpan koleksi item pada inventaris pemain (`inventory`) dan daftar ruangan ditemukan. | Memudahkan penambahan, penghapusan, dan penampilan daftar koleksi. |
| **Single Linked List** | Mencatat urutan riwayat ruangan yang benar-benar dilewati pemain (`VisitHistory`). | Memisahkan riwayat perjalanan aktual dengan jalur simulasi pencarian BFS/DFS. |
| **Stack (LIFO)** | Mendukung penelusuran cabang pada DFS iteratif serta fitur *Backtracking* (mundur ke ruangan sebelumnya). | Prinsip *Last-In, First-Out* sangat cocok untuk kembali ke titik persimpangan terakhir. |
| **Queue (FIFO)** | Mendukung algoritma pencarian jalur terpendek BFS (`bfs_path`). | Prinsip *First-In, First-Out* memastikan ruangan diproses berdasarkan lapisan jarak terdekat lebih dulu. |

---

## ⚙️ Cara Menjalankan Program

Pastikan **Python 3.x** sudah terinstal di komputer Anda. Buka terminal/CMD di dalam folder `dungeon_crawler`, lalu jalankan perintah berikut:

### 1. Menjalankan Mode CLI (Terminal)
```bash
py main_cli.py
```
*(Atau gunakan `python main_cli.py` jika PATH Python sudah terdaftar secara global).*

### 2. Menjalankan Mode GUI (Tkinter + Animasi)
```bash
py main_gui.py
```

---

## 🎮 Fitur & Menu Utama

1. **Pindah ke Ruangan Tetangga:** Validasi lorong agar pemain hanya bisa berpindah ke ruangan yang bertetangga langsung.
2. **Ambil Item / Harta:** Mengambil item yang tersedia di ruangan ke dalam inventaris pemain.
3. **Mundur / Backtrack (Stack):** Mengembalikan posisi pemain ke ruangan sebelumnya menggunakan operasi `pop()` pada Stack.
4. **Pencarian Jalur Terpendek (BFS - Queue):** Menampilkan rute dengan jumlah lorong paling sedikit menuju ruangan target tanpa mengubah riwayat perjalanan aktual.
5. **Simulasi Eksplorasi & Backtracking (DFS - Stack):** Menampilkan urutan penelusuran cabang terdalam beserta catatan saat menemui jalan buntu.
6. **Status Peta & Riwayat Perjalanan:** Menampilkan daftar seluruh ruangan, status kunjungan, isi tas, dan jejak perjalanan (*Single Linked List*).

---

## 🧪 Skenario Pengujian Minimal

| No | Skenario Pengujian | Input / Aksi | Output yang Diharapkan | Status |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **BFS Jalur Valid** | Cari jalur BFS dari `R1` ke `R9` | Menampilkan jalur terpendek: `R1 -> R2 -> R4 -> R6 -> R8 -> R9` (5 lorong). | ✅ Berhasil |
| 2 | **BFS Ruangan Terisolasi** | Cari jalur BFS dari `R1` ke `R10` | Menampilkan pesan bahwa tidak ada jalur karena `R10` terisolasi. | ✅ Berhasil |
| 3 | **Kontrol Visited pada DFS** | Jalankan simulasi DFS dari `R1` | Seluruh ruangan terhubung dikunjungi tepat satu kali tanpa *infinite loop*. | ✅ Berhasil |
| 4 | **Validasi Perpindahan** | Pindah langsung dari `R1` ke `R4` | Perpindahan ditolak karena `R4` bukan tetangga langsung `R1`. | ✅ Berhasil |
| 5 | **Pemisahan Riwayat Aktual** | Jalankan BFS ke `R9`, lalu cek Riwayat | Riwayat (*Linked List*) tetap hanya mencatat posisi aktual pemain (`R1`). | ✅ Berhasil |

---

## 👥 Pembagian Tugas Kelompok

* **Anggota 1:** Membangun data 10 ruangan (`Dictionary`), sistem item & inventaris (`List`), validasi perpindahan, serta antarmuka menu eksplorasi.
* **Anggota 2:** Membangun struktur data `Node`, `Single Linked List` (`VisitHistory`), `Stack`, fitur *backtracking*, dan logika algoritma **DFS**.
* **Anggota 3:** Membangun `Queue`, `Graph` (*Adjacency List*), algoritma pencarian jalur terpendek **BFS**, serta integrasi antarmuka **GUI Tkinter**.