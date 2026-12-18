# CLI_Virtual_File_Explorer_ASD

Repo ini adalah publikasi dari tugas studi kasus CLI Virtual File Explorer mata kuliah Algoritma dan Struktur Data.

Program ini mensimulasikan sistem file di dalam memori (in-memory) lewat antarmuka baris perintah menggunakan empat struktur data yang ditulis sendiri dari nol tanpa library struktur data bawaan: **Hash Table**, **Binary Search Tree (BST)**, **B-Tree**, dan **Directed Graph**.

## Struktur Folder

```text
CLI_Virtual_File_Explorer_ASD/
├── src/
│   ├── bst.py              # FolderBST (indeks nama item per folder)
│   ├── btree.py            # SizeBTree (indeks ukuran file & range search)
│   ├── class_node.py       # FSNode (dir, file, symlink) & get_full_path()
│   ├── filesystem.py       # VirtualFileSystem (integrasi operasi utama)
│   ├── graph.py            # DirectedGraph (relasi CONTAINS & SYMLINK)
│   ├── hash_table.py       # HashTable (lookup path O(1) rata-rata)
│   └── main.py             # Entry point & parser perintah CLI
├── Experiments/
│   ├── experiment_bst.py   # Pengujian BST: insert terurut vs acak
│   └── experiment_btree.py # Pengujian B-Tree: order 3, 16, dan 128
├── Notebooks/
│   ├── experiment_bst.ipynb
│   └── experiment_btree.ipynb
├── Report/                 # Laporan tugas (PDF)
├── AI_DISCLOSURE.md
└── README.md
```

## Struktur Data yang Digunakan

| Struktur Data | File | Peran di Sistem |
| :--- | :--- | :--- |
| Hash Table | `src/hash_table.py` | Menyimpan pemetaan path absolut ke `FSNode` untuk lookup cepat (`cd`, `stat`, `ln`) |
| BST | `src/bst.py` | Menyimpan isi tiap direktori agar `ls` selalu terurut berdasarkan nama |
| B-Tree | `src/btree.py` | Mengindeks file berdasarkan kunci `(size, node_id)` untuk pencarian rentang (`find`) dan mendukung *lazy delete* |
| Directed Graph | `src/graph.py` | Mencatat relasi `CONTAINS` (folder ke isi) dan `SYMLINK` (link ke target), sekaligus mendeteksi *cycle* |

## Cara Menjalankan

Program utama dan skrip eksperimen hanya memakai Python standard library. Tambahan `matplotlib` hanya dibutuhkan kalau ingin menampilkan grafik di notebook.

```bash
# Jalankan CLI dengan pengaturan default (B-Tree order 16)
python src/main.py

# Ubah order B-Tree (minimal 3)
python src/main.py --btree-order 32

# Jalankan dengan pengecekan konsistensi otomatis setiap selesai perintah
python src/main.py --verify
```

Menjalankan skrip eksperimen:

```bash
python Experiments/experiment_bst.py
python Experiments/experiment_btree.py
```

Untuk melihat analisis beserta grafiknya, buka `Notebooks/experiment_bst.ipynb` dan `Notebooks/experiment_btree.ipynb` di VS Code atau Jupyter lalu jalankan **Run All**.

## Daftar Perintah CLI

| Perintah | Fungsi |
| :--- | :--- |
| `mkdir <name>` | Membuat folder baru di direktori saat ini |
| `touch <name> --size <n>` | Membuat file baru berukuran `n` byte (bilangan bulat non-negatif) |
| `cd [path]` | Pindah direktori; tanpa argumen kembali ke `/`, mengikuti symlink valid ke folder |
| `ls` | Menampilkan isi direktori saat ini secara terurut (inorder BST) |
| `stat <path>` | Menampilkan metadata node berdasarkan lookup Hash Table |
| `ln <target> <name>` | Membuat symbolic link; ditandai `[BROKEN]` jika target tidak ada atau sudah terhapus |
| `tree [--follow-links]` | Menampilkan pohon direktori dari folder aktif; mendeteksi *cycle* jika `--follow-links` dipakai |
| `find --size <min>..<max>` | Mencari file dalam rentang ukuran inklusif via B-Tree beserta jumlah node yang dikunjungi |
| `rm <name>` | Menghapus file, symlink, atau folder kosong dan memperbarui indeks terkait |
| `check` | Memeriksa konsistensi data antar Hash Table, BST, B-Tree, dan Graph |
| `help` | Menampilkan daftar perintah |
| `exit` | Keluar dari program |

## Ringkasan Hasil Eksperimen

Kedua eksperimen menggunakan `random.Random(2026)` dan dataset berisi 1.000 file agar hasilnya bisa direproduksi.

**1. BST — Insert 1.000 nama terurut vs acak**

| Urutan Input | Tinggi Pohon | Node Dikunjungi |
| :--- | :---: | :---: |
| Terurut | 1000 | 499501 |
| Acak | 22 | 10763 |

**2. B-Tree — Range search `20000..40000` (ukuran acak `1..100000`)**

| Order | Ditemukan | Node Dikunjungi |
| :---: | :---: | :---: |
| 3 | 187 | 153 |
| 16 | 187 | 20 |
| 128 | 187 | 4 |

## Dokumentasi

* Laporan lengkap tersedia di folder `Report/`.
* Keterbukaan penggunaan AI dicatat di `AI_DISCLOSURE.md`.

## Tim

* M. Ravi Shultan
* Zaidan Alfaiz
