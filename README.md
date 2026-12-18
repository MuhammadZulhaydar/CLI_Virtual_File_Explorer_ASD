# CLI_Virtual_File_Explorer_ASD

Repo ini adalah publikasi dari tugas studi kasus CLI Virtual File Explorer mata kuliah Algoritma dan Struktur Data.

Simulasi file system di memori lewat terminal. Empat struktur datanya ditulis manual: **Hash Table**, **BST**, **B-Tree**, dan **Directed Graph**.

## Struktur Folder

```text
CLI_Virtual_File_Explorer_ASD/
├── src/
│   ├── bst.py              # FolderBST (isi folder terurut berdasarkan nama)
│   ├── btree.py            # SizeBTree (pencarian rentang ukuran file)
│   ├── class_node.py       # FSNode (dir, file, symlink)
│   ├── filesystem.py       # Integrasi operasi file system
│   ├── graph.py            # Relasi folder & symlink + deteksi cycle
│   ├── hash_table.py       # Lookup path absolut
│   └── main.py             # Entry point CLI
├── Experiments/
│   ├── experiment_bst.py
│   └── experiment_btree.py
├── Notebooks/
│   ├── experiment_bst.ipynb
│   └── experiment_btree.ipynb
├── Report/
├── AI_DISCLOSURE.md
└── README.md
```

## Cara Menjalankan

CLI dan skrip eksperimen cuma memakai library bawaan Python (`matplotlib` hanya perlu kalau mau menampilkan grafik di notebook).

```bash
python src/main.py                   # default B-Tree order 16
python src/main.py --btree-order 32  # ganti order (minimal 3)
python src/main.py --verify          # cek konsistensi tiap selesai perintah
```

Menjalankan eksperimen:

```bash
python Experiments/experiment_bst.py
python Experiments/experiment_btree.py
```

Versi dengan grafik bisa dibuka di `Notebooks/experiment_bst.ipynb` dan `Notebooks/experiment_btree.ipynb` lalu jalankan **Run All**.

## Perintah CLI

* `mkdir <name>` — buat folder baru
* `touch <name> --size <n>` — buat file baru (byte)
* `cd [path]` — pindah folder (default ke `/`)
* `ls` — tampilkan isi folder secara terurut
* `stat <path>` — lihat info node
* `ln <target> <name>` — buat symlink (`[BROKEN]` kalau target tidak ada/terhapus)
* `tree [--follow-links]` — tampilkan pohon folder (deteksi cycle jika pakai `--follow-links`)
* `find --size <min>..<max>` — cari file dalam rentang ukuran
* `rm <name>` — hapus file, symlink, atau folder kosong
* `check` — cek konsistensi antar struktur data
* `help` / `exit` — daftar perintah / keluar

## Hasil Eksperimen (`seed = 2026`, 1.000 file)

**BST (insert terurut vs acak)**

| Input | Tinggi | Node Dikunjungi |
| :--- | :---: | :---: |
| Terurut | 1000 | 499501 |
| Acak | 22 | 10763 |

**B-Tree (`find --size 20000..40000`, ukuran acak `1..100000`)**

| Order | Ditemukan | Node Dikunjungi |
| :---: | :---: | :---: |
| 3 | 187 | 153 |
| 16 | 187 | 20 |
| 128 | 187 | 4 |

## Dokumentasi

* Laporan: folder `Report/`
* Penggunaan AI: `AI_DISCLOSURE.md`

## Tim

* Muhammad Zulhaydar Omar Rafiq
* Zaidan Alfaiz Sofyan
