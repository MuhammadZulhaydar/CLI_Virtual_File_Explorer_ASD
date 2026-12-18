# CLI_Virtual_File_Explorer_ASD

Repo ini adalah publikasi dari tugas studi kasus CLI Virtual File Explorer mata kuliah Algoritma dan Struktur Data.

Program ini simulasi file system in-memory berbasis CLI dengan empat struktur data buatan sendiri: Hash Table, BST, B-Tree, dan Directed Graph.

## Struktur Folder

```text
src/
├── class_node.py   # node dir, file, symlink
├── hash_table.py   # lookup path
├── bst.py          # isi folder (urut nama)
├── btree.py        # indeks ukuran file
├── graph.py        # relasi folder & symlink
├── filesystem.py   # logika utama VFS
└── main.py         # CLI

Experiments/        # skrip eksperimen BST & B-Tree
Notebooks/          # notebook + grafik hasil
Report/             # laporan PDF
AI_DISCLOSURE.md
README.md
```

## Cara Menjalankan

Program utama dan eksperimen cuma pakai Python bawaan. Library `matplotlib` hanya perlu diinstal kalau mau menampilkan grafik di notebook.

```bash
python src/main.py
python src/main.py --btree-order 32
python src/main.py --verify
```

Jalankan eksperimen:

```bash
python Experiments/experiment_bst.py
python Experiments/experiment_btree.py
```

File notebook ada di folder `Notebooks/`, tinggal buka lalu jalankan **Run All**.

## Perintah CLI

- `mkdir <name>`: buat folder
- `touch <name> --size <n>`: buat file berukuran `n` byte
- `cd [path]`: pindah folder (tanpa argumen balik ke `/`)
- `ls`: tampilkan isi folder terurut berdasarkan nama
- `stat <path>`: lihat detail node
- `ln <target> <name>`: buat symlink
- `tree [--follow-links]`: tampilkan struktur folder dan deteksi cycle
- `find --size <min>..<max>`: cari file berdasarkan rentang ukuran
- `rm <name>`: hapus file, symlink, atau folder kosong
- `check`: cek konsistensi antar struktur data
- `help`: daftar perintah
- `exit`: keluar dari program

## Hasil Eksperimen (1.000 file, seed 2026)

BST (insert terurut vs acak):
- Terurut: tinggi `1000`, node dikunjungi `499501`
- Acak: tinggi `22`, node dikunjungi `10763`

B-Tree (`find 20000..40000`, ukuran acak `1..100000`, ketemu `187` file):
- Order `3`: `153` node dikunjungi
- Order `16`: `20` node dikunjungi
- Order `128`: `4` node dikunjungi

## Tim

- Muhammad Zulhaydar Omar Rafiq
- Zaidan Alfaiz Sofyan

## Lainnya

Laporan ada di folder `Report/` dan catatan penggunaan AI ada di `AI_DISCLOSURE.md`.
