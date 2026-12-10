# Smartbox

Kumpulan bot dan algorithm di dalam satu terminal.

1. [Binary search (guess the number)](#1-binary-search-guess-the-number)
2. [Linear progression](#2-linear-progression-wip) (WIP)
3. [Regression](#3-regression-wip) (WIP)
4. [Minimax](#4-minimax-wip) (WIP)
5. [Genetic algorithm](#5-genetic-algorithm-wip) (WIP)
6. [A*](#6-a-wip) (WIP)

## 1. Binary search (guess the number)

Bot penebak angka. Pemain memikirkan angka 1–100, bot menebak titik tengah,
dan jawaban pemain (`h` / `l` / `c`) memotong separuh kemungkinan setiap
giliran.

Kode: `src/smartbox/guess_number.py`

### Alur

```
run()
 ├─ input()                     # tunggu pemain siap
 └─ loop:
     ├─ is_range_empty?         # jawaban kontradiktif → stop
     ├─ next_guess(low, high)   # titik tengah range
     ├─ ask_choice(...)         # baca h / l / c
     ├─ "c" → selesai
     └─ narrow_range(...)       # potong range, ulangi
```

Range kandidat disimpan di `low` dan `high`, awalnya `LOW = 1` dan
`HIGH = 100`, lalu menyempit tiap giliran.

### Titik tengah

`next_guess` memakai pembagian bulat ke bawah:

```python
def next_guess(low, high):
    return (low + high) // 2
```

### Memotong range

`narrow_range` membuang separuh kandidat. Batas digeser satu langkah karena
tebakan itu sendiri sudah dicek, jadi tidak perlu diulang:

```python
if feedback == "h":      # angka rahasia lebih besar
    return (guess + 1, high)
if feedback == "l":      # angka rahasia lebih kecil
    return (low, guess - 1)
```

Feedback selain `h`/`l` dianggap error (`ValueError`); `run()` hanya
meneruskan nilai yang sudah divalidasi `ask_choice`.

### Berhenti

Ada dua kondisi berhenti:

1. **Ketemu** — tebakan sama dengan angka rahasia.
2. **Range kosong** — jawaban yang tidak konsisten (misal selalu `h`) bisa
   membuat `low` melewati `high`. `is_range_empty` mengecek `low > high` dan
   program berhenti dengan pesan "Something doesn't add up" daripada menebak
   angka yang mustahil.

Karena range selalu terbagi dua, 100 kandidat habis dalam maksimal 7 langkah
(2^6 = 64 tidak cukup, 2^7 = 128 cukup). Dengan pembulatan ke bawah, angka
kecil butuh lebih banyak tebakan daripada angka besar.

### Simulasi

`solve(secret, low, high)` menjalankan algoritma yang sama dengan feedback
otomatis, jadi bisa dites tanpa pemain. `solve_all(low, high)` memanggilnya
untuk setiap angka dan mengembalikan `{angka: jumlah_tebakan}`.

Hasil `solve_all(1, 100)` dipakai fitur demo statistik: tebakan terbanyak
(7), rata-rata (5.80), dan distribusi — 1 angka selesai dalam 1 tebakan,
2 dalam 2, 4 dalam 3, 8 dalam 4, 16 dalam 5, 32 dalam 6, dan 37 dalam 7.

Test: `tests/test_guess_number.py`

## 2. Linear progression (WIP)

Belum ada.

## 3. Regression (WIP)

Belum ada.

## 4. Minimax (WIP)

Belum ada.

## 5. Genetic algorithm (WIP)

Belum ada.

## 6. A* (WIP)

Belum ada.

## Menjalankan

```bash
uv run smartbox   # jalankan aplikasi
uv run pytest     # jalankan tests
```

Butuh Python >= 3.14. Struktur: `src/smartbox/` (kode) dan `tests/` (pytest).
