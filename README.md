# Fundamentals — Portofolio Kode Dasar Informatika

Repositori ini berisi implementasi konsep fundamental Teknik Informatika
(algoritma, struktur data, dan pemrograman berorientasi objek) dalam bahasa
**Python**. Dibuat sebagai bukti pendukung penguasaan kompetensi untuk pengajuan
**Rekognisi Pembelajaran Lampau (RPL)** Program Studi S1 Teknik Informatika.

Source code produk komersial yang saya kembangkan merupakan kekayaan intelektual
perusahaan/klien dan terikat kerahasiaan (NDA), sehingga tidak dapat dipublikasikan.
Sebagai gantinya, repositori ini menyediakan implementasi mandiri yang dapat diperiksa
secara publik untuk mendemonstrasikan penguasaan konsep di balik pekerjaan tersebut.

Apabila asesor memerlukan verifikasi langsung atas proyek milik perusahaan/klien,
saya bersedia menampilkannya dalam sesi daring terbatas (berbagi layar) pada saat
asesmen, tanpa memublikasikan kode ke ranah publik, dengan tetap mematuhi ketentuan
kerahasiaan yang berlaku.

## Cara menjalankan

Setiap file bersifat mandiri dan memuat contoh penggunaan. Jalankan dengan:

```bash
python3 algoritma/sorting.py
python3 struktur-data/linked_list.py
# dst.
```

Tidak memerlukan dependensi eksternal (hanya pustaka standar Python 3).

## Struktur & pemetaan ke mata kuliah

| Folder / File | Konsep | Mendukung mata kuliah (CPMK) |
|---|---|---|
| `algoritma/sorting.py` | Bubble, selection, insertion, merge, quick sort + analisis Big-O | Algoritma dan Pemrograman; Kompleksitas Algoritma |
| `algoritma/searching.py` | Linear & binary search + Big-O | Algoritma dan Pemrograman; Kompleksitas Algoritma |
| `algoritma/rekursi.py` | Faktorial, Fibonacci, GCD, Tower of Hanoi | Algoritma dan Pemrograman |
| `struktur-data/linked_list.py` | Singly linked list (insert, delete, reverse) | Struktur Data |
| `struktur-data/stack_queue.py` | Stack (LIFO) & Queue (FIFO) | Struktur Data |
| `struktur-data/binary_search_tree.py` | BST: insert, search, traversal | Struktur Data |
| `struktur-data/graph.py` | Graph (adjacency list), BFS, DFS | Struktur Data |
| `struktur-data/hash_table.py` | Hash table dengan chaining | Struktur Data |
| `oop-dasar/oop_dasar.py` | Encapsulation, inheritance, polymorphism, abstraction | Pemrograman Berorientasi Objek 1 |
| `oop-lanjutan/design_patterns.py` | Factory, Strategy, Observer, Repository pattern | Pemrograman Berorientasi Objek 2 |
| `oop-lanjutan/solid.py` | Lima prinsip SOLID | Pemrograman Berorientasi Objek 2 |

## Catatan

Implementasi ini ditulis untuk menunjukkan pemahaman konsep secara jelas dan
terdokumentasi, bukan untuk optimasi produksi. Setiap berkas menyertakan
anotasi kompleksitas waktu/ruang dan contoh eksekusi.
