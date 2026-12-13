# Smartbox

Kumpulan bot dan algorithm di dalam satu terminal.

1. [Binary search (guess the number)](#1-binary-search-guess-the-number)
2. [Linear regression](#2-linear-regression)
3. [Minimax (tic-tac-toe)](#3-minimax-tic-tac-toe)
4. [Genetic algorithm](#4-genetic-algorithm)
5. [A*](#5-a)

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

## 4. Genetic algorithm

Populasi tebakan acak yang berevolusi sampai menemukan kalimat target. Setiap
individu berupa string sepanjang target; seleksi, crossover, dan mutasi
menghasilkan generasi baru sampai ada individu yang fitness-nya penuh.

Kode: `src/smartbox/genetic.py`

Notasi: `target` kalimat tujuan, `fitness` jumlah huruf yang sama, `population`
kumpulan individu, `rate` peluang satu huruf bermutasi.

### Alfabet dan fitness

Alfabet berisi 27 karakter: A–Z dan spasi. Fitness adalah jumlah posisi yang
hurufnya sama persis dengan target; panjang yang berbeda ditolak.

```python
ALPHABET = string.ascii_uppercase + " "

def fitness(candidate, target):
    if len(candidate) != len(target):
        raise ValueError
    score = 0
    for x, y in zip(candidate, target):
        if x == y:
            score = score + 1
    return score
```

`random_individual` membuat satu tebakan acak, lalu `make_population`
mengulanginya sebanyak ukuran populasi.

### Seleksi

`select_parent` memakai tournament selection: ambil `tournament_size` individu
acak (boleh berulang), lalu pilih yang fitness-nya paling tinggi. Individu bagus
lebih sering menang, tetapi yang jelek masih punya peluang.

```python
def select_parent(population, target, tournament_size):
    contestants = random.choices(population, k=tournament_size)
    return max(contestants, key=lambda candidate: fitness(candidate, target))
```

### Crossover dan mutasi

`crossover` memilih satu titik potong acak, lalu menggabungkan bagian depan
orang tua pertama dengan bagian belakang orang tua kedua. Panjang yang berbeda
ditolak; panjang kurang dari 2 dikembalikan apa adanya karena tidak ada titik
potong yang valid.

`mutate` mengganti setiap huruf dengan peluang `rate`. Mutasi adalah sumber ide
baru: tanpa mutasi, huruf yang tidak pernah muncul di populasi awal tidak akan
pernah muncul.

```python
def mutate(individual, rate):
    result = ""
    for char in individual:
        if random.random() < rate:
            result = result + random.choice(ALPHABET)
        else:
            result = result + char
    return result
```

### Generasi baru

`next_generation` mengurutkan populasi dari fitness tertinggi, menyalin
`ELITE_COUNT = 2` individu terbaik apa adanya, lalu mengisi sisanya dengan anak
hasil seleksi, crossover, dan mutasi. Elitisme menjaga kemajuan tidak hilang
karena nasib buruk.

`evolve` menjalankan proses itu dari populasi awal (default 200 individu,
mutasi 0.01, maksimal 2000 generasi) dan berhenti kalau fitness sudah sama
dengan panjang target. Hasilnya `(best, generation, history)`; `history` berisi
fitness terbaik tiap generasi, termasuk generasi 0.

### Demo

`run()` meminta target (default `HELLO WORLD`), mengubahnya ke huruf besar, dan
menolak karakter di luar alfabet. Untuk memperlihatkan progres, `run` mencetak
individu terbaik setiap 10 generasi dan sekali lagi saat selesai.

```
Target sentence [HELLO WORLD]:
Generation    0 | best: KEZTP BJOAD | fitness  3/11
Generation   10 | best: HQZLM WJRLD | fitness  7/11
...
Done in 41 generations.
```

Angka dan huruf tengah berbeda tiap jalan karena acak; yang penting fitness
mulai rendah lalu naik sampai penuh.

Test: `tests/test_genetic.py`

## 5. A*

Pencari jalan di peta teks. Peta berisi tembok `#`, lantai `.`, start `S`, dan
goal `G`. A* selalu memproses sel dengan nilai `f = g + h` terkecil, sehingga
rute yang ditemukan adalah yang terpendek tanpa harus mencoba semua jalan.

Kode: `src/smartbox/pathfinder.py`

Notasi: `grid` daftar baris peta, `cell` posisi `(baris, kolom)`, `g` biaya
nyata dari start, `h` perkiraan jarak ke goal, `f = g + h`.

### Peta

`MAPS` menyimpan tiga peta: "Wall in the middle", "Blocked", dan "Straight
line". `parse_map` memvalidasi bahwa setiap baris sama panjang, hanya berisi
`# . S G`, dan ada tepat satu `S` serta satu `G`. Hasilnya
`(grid, start, goal)`.

### Heuristik dan tetangga

`manhattan` memakai jarak Manhattan: selisih baris ditambah selisih kolom.
Karena gerakan hanya atas, bawah, kiri, kanan, nilai ini tidak pernah
melebih-lebihkan jarak asli.

```python
def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])
```

`neighbors` mengembalikan sel atas, bawah, kiri, dan kanan yang masih di dalam
peta dan bukan tembok. `S` dan `G` boleh dilalui.

### A*

`find_path` memakai priority queue dari `heapq`. Antrian berisi pasangan
`(prioritas, sel)`, sehingga `heappop` selalu mengeluarkan prioritas terkecil.
`best_g` menyimpan biaya terbaik yang diketahui ke tiap sel, `came_from`
mencatat asal tiap sel, dan `closed` menandai sel yang sudah diproses.

```python
queue = [(manhattan(start, goal), start)]
best_g = {start: 0}
came_from = {}
closed = set()

while queue:
    (_, cell) = heapq.heappop(queue)
    if cell in closed:
        continue
    closed.add(cell)
    if cell == goal:
        return reconstruct_path(came_from, start, goal)
    for neighbor in neighbors(grid, cell):
        new_g = best_g[cell] + 1
        if neighbor not in best_g or new_g < best_g[neighbor]:
            best_g[neighbor] = new_g
            came_from[neighbor] = cell
            heapq.heappush(
                queue,
                (new_g + manhattan(neighbor, goal), neighbor),
            )
```

Kalau sebuah sel ditemukan lagi dengan biaya lebih murah, sel itu dimasukkan
lagi ke antrian dengan prioritas baru. Duplikat yang sudah pernah diproses
dilewati lewat `closed`. Kalau antrian habis tanpa mencapai goal, hasilnya
`None`.

`reconstruct_path` berjalan mundur dari goal lewat `came_from` sampai start,
lalu membalik urutannya supaya rute dimulai dari start.

### Menggambar rute

`draw_path` mengembalikan salinan baris peta dengan sel rute berisi `*`.
`S` dan `G` tetap, tembok tetap, dan peta asli tidak diubah.

### Demo

`run()` menampilkan daftar peta, membaca pilihan lewat `read_int`, mencetak
peta, lalu memanggil `find_path`. Kalau ada rute, program mencetak jumlah
langkah dan peta yang sudah digambari `*`; kalau tidak, program mencetak
"No path found."

```
Maps:
1. Wall in the middle
2. Blocked
3. Straight line
Choose a map: 1

S..#....G
...#.....
...
Path found: 18 steps.
S..#....G
*..#....*
...
```

Peta pertama punya jarak Manhattan 8, tetapi tembok di tengah memaksa rute
memutar sehingga jalur terpendeknya 18 langkah. Peta "Blocked" tidak punya
rute, sedangkan "Straight line" selesai dalam 4 langkah.

Test: `tests/test_pathfinder.py`

## Menjalankan

```bash
uv run smartbox   # jalankan aplikasi
uv run pytest     # jalankan tests
```

Butuh Python >= 3.14. Struktur: `src/smartbox/` (kode) dan `tests/` (pytest).
