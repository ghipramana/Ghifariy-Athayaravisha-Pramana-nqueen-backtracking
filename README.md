N-Queen Problem (Backtracking)

## Identitas

Nama  : Ghifariy Athayaravisha Pramana
NIM   : 21120124130059

---

## Deskripsi

Program ini merupakan implementasi algoritma **Backtracking** untuk menyelesaikan masalah **N-Queen Problem** menggunakan bahasa Python.

Backtracking adalah metode untuk mencari solusi dengan mencoba semua kemungkinan secara bertahap. Jika suatu langkah tidak memenuhi aturan (constraint), maka program akan kembali ke langkah sebelumnya (backtrack) dan mencoba kemungkinan lain.

---

## Tujuan

Menempatkan N buah ratu pada papan catur berukuran NxN dengan aturan:

* Tidak boleh ada dua ratu dalam satu baris
* Tidak boleh ada dua ratu dalam satu kolom
* Tidak boleh ada dua ratu dalam satu diagonal

---

## Cara Menjalankan Program

1. Pastikan Python sudah terinstall
2. Jalankan perintah berikut di terminal:

```
python nqueen.py
```

---

## Cara Kerja Program

1. Program mencoba menempatkan ratu pada setiap baris
2. Setiap posisi dicek menggunakan fungsi `is_safe`
3. Jika posisi aman, ratu ditempatkan
4. Program lanjut ke baris berikutnya (rekursif)
5. Jika tidak ada posisi yang valid, program akan kembali (backtracking)
6. Proses diulang sampai semua ratu berhasil ditempatkan

---

## Penjelasan Kode

### 1. Inisialisasi Papan

Program membuat papan catur kosong berukuran NxN menggunakan list 2 dimensi.

### 2. Fungsi `is_safe`

Digunakan untuk mengecek apakah posisi aman:

* Cek kolom
* Cek diagonal kiri atas
* Cek diagonal kanan atas

### 3. Fungsi `solve`

Merupakan inti algoritma backtracking:

* Menempatkan ratu satu per satu
* Jika gagal, akan melakukan backtracking
* Menggunakan rekursi untuk mencoba semua kemungkinan

---

## 🔁 Pseudocode

```
function solve(row):
    if row == N:
        return true

    for setiap kolom:
        if posisi aman:
            letakkan ratu
            solve(row + 1)

            jika gagal:
                hapus ratu (backtrack)
```

---

## Contoh Output

```
➡️ Taruh Q di (0,0)
Q . . .
. . . .
. . . .
. . . .

⬅️ Backtrack dari (0,0)

➡️ Taruh Q di (0,1)
. Q . .
. . . .
. . . .
. . . .

🎉 Solusi ditemukan!
```

---

##  Kesimpulan

Algoritma backtracking bekerja dengan mencoba semua kemungkinan solusi dan kembali ke langkah sebelumnya jika menemukan kondisi yang tidak valid.

Metode ini sangat cocok digunakan untuk masalah yang memiliki banyak kemungkinan seperti N-Queen, Sudoku, dan lainnya.

---
