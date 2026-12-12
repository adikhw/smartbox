# Smartbox

Kumpulan bot dan algorithm di dalam satu terminal.

1. [Binary search (guess the number)](#1-binary-search-guess-the-number)
2. [Linear regression](#2-linear-regression)
3. [Minimax (tic-tac-toe)](#3-minimax-tic-tac-toe)
4. [Genetic algorithm](#4-genetic-algorithm-wip) (WIP)
5. [A*](#5-a-wip) (WIP)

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
(2^6 = 64 tidak cukup, 2^7 = 128 cukup). Dengan pembulatan ke bawah, angka 1
selesai dalam 6 tebakan, sedangkan angka 100 butuh 7.

### Simulasi

`solve(secret, low, high)` menjalankan algoritma yang sama dengan feedback
otomatis, jadi bisa dites tanpa pemain. `solve_all(low, high)` memanggilnya
untuk setiap angka dan mengembalikan `{angka: jumlah_tebakan}`.

Hasil `solve_all(1, 100)` dipakai fitur demo statistik: tebakan terbanyak
(7), rata-rata (5.80), dan distribusi — 1 angka selesai dalam 1 tebakan,
2 dalam 2, 4 dalam 3, 8 dalam 4, 16 dalam 5, 32 dalam 6, dan 37 dalam 7.

Test: `tests/test_guess_number.py`

## 2. Linear regression

Mencari garis `y = w * x + b` yang paling cocok dengan data. Contohnya memetakan
jam belajar (`HOURS`) ke skor (`SCORES`). Ada dua cara: solusi eksak (least
squares) dan gradient descent, lalu hasil keduanya dibandingkan.

Kode: `src/smartbox/linear_regression.py`

Notasi: `x` input, `y` nilai asli, `w` weight (kemiringan), `b` bias (titik
potong), `n` jumlah data, `lr` learning rate.

### Prediksi dan loss

`predict` menghitung tebakan garis, `mse` menghitung mean squared error:

```python
def predict(w, b, x):
    return w * x + b

def mse(w, b, xs, ys):
    total = 0
    for x, y in zip(xs, ys):
        diff = predict(w, b, x) - y
        total = total + diff * diff
    return total / len(xs)
```

MSE kuadrat lalu dirata-rata supaya error positif dan negatif tidak saling
menghapus.

### Gradien

`gradients` menurunkan MSE terhadap `w` dan `b`. Turunan MSE adalah
`2 * diff / n`, dikali `x` untuk `w`:

```python
for x, y in zip(xs, ys):
    diff = predict(w, b, x) - y
    total_w = total_w + diff * x
    total_b = total_b + diff

n = len(xs)
return ((2 / n) * total_w, (2 / n) * total_b)
```

### Langkah gradient descent

`step` menggeser parameter ke arah berlawanan gradien, sebesar `lr`:

```python
(gradient_w, gradient_b) = gradients(w, b, xs, ys)
new_w = w - lr * gradient_w
new_b = b - lr * gradient_b
```

`fit_gradient_descent` mengulanginya dari `w = 0, b = 0` sebanyak `steps`
(default `lr=0.01`, `steps=10000`) dan menyimpan `mse` tiap langkah di
`history`. Elemen pertama history adalah loss awal, sehingga panjangnya
`steps + 1`. Learning rate terlalu besar (misal `0.1`) membuat loss naik dan
akhirnya divergen; yang kecil membuat loss turun monoton tapi lebih lambat.

### Solusi eksak

`fit_exact` memakai rumus least squares, tanpa iterasi:

```python
w = sum((x - mean_x) * (y - mean_y)) / sum((x - mean_x) ** 2)
b = mean_y - w * mean_x
```

### Demo

`run()` mencetak data, loss setiap 1000 langkah, lalu membandingkan hasil
gradient descent dengan solusi eksak. Setelah itu pengguna bisa memasukkan
jam belajar untuk melihat prediksi skor; `q` keluar.

Dengan data contoh, kedua metode bertemu di `w ≈ 4.3690` dan `b ≈ 47.2143`.
Loss turun dari `4572.875` jadi `0.534` pada langkah 1000 dan stabil di
`0.394`. Delapan jam belajar diprediksi menghasilkan skor `82.17` (data
aslinya `82`), sedangkan sembilan jam menghasilkan `86.54`.

Test: `tests/test_linear_regression.py`

## 3. Minimax (tic-tac-toe)

Bot tic-tac-toe yang tidak bisa dikalahkan. Bot mencoba semua kemungkinan
lanjutan permainan, lalu memilih langkah dengan hasil terbaik, dengan anggapan
lawan juga selalu bermain sebaik mungkin.

Kode: `src/smartbox/tictactoe.py`

### Papan

Papan berupa list berisi 9 karakter: `X`, `O`, atau `.` (kosong). Pemain
memilih kotak dengan nomor 1–9, sedangkan di kode index-nya 0–8. `LINES`
menyimpan 8 garis kemenangan (3 baris, 3 kolom, 2 diagonal).

### Alur

```
run()
 └─ loop permainan:
     ├─ ask_yes_no(...)           # siapa jalan duluan
     ├─ loop giliran:
     │   ├─ format_board(board)   # tampilkan papan
     │   ├─ ada pemenang / penuh → stop
     │   ├─ giliran pemain → read_int(...)
     │   └─ giliran bot    → find_best_move(...)
     ├─ umumkan hasil
     └─ ask_yes_no(...)           # main lagi?
```

Pemain yang jalan duluan memakai `X`.

### Skor

`minimax` menilai sebuah posisi dari sudut pandang bot:

| Hasil        | Skor         |
| ------------ | ------------ |
| Bot menang   | `10 - depth` |
| Lawan menang | `depth - 10` |
| Seri         | `0`          |

`depth` adalah jumlah langkah dari posisi sekarang. Dengan begitu bot memilih
menang secepat mungkin, dan kalau terpaksa kalah, memilih yang paling lama.

### Rekursi

Di giliran bot diambil skor tertinggi, di giliran lawan skor terendah:

```python
if bot_turn:
    best_score = max(best_score, score)
else:
    best_score = min(best_score, score)
```

Setiap langkah dicoba pada salinan papan (`board[:]`), jadi papan asli tidak
berubah.

### Memilih langkah

`minimax` hanya mengembalikan skor. `find_best_move` yang mencoba setiap kotak
kosong dan menyimpan langkah dengan skor tertinggi. Kalau skornya sama, yang
dipilih adalah kotak pertama. Kalau papan penuh, hasilnya `None`.

## 4. Genetic algorithm (WIP)

Belum ada.

## 5. A* (WIP)

Belum ada.

## Menjalankan

```bash
uv run smartbox   # jalankan aplikasi
uv run pytest     # jalankan tests
```

Butuh Python >= 3.14. Struktur: `src/smartbox/` (kode) dan `tests/` (pytest).
