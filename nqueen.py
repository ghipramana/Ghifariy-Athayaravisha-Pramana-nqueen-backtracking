import time

N = 4  # ukuran papan

# Membuat papan kosong
board = [["." for _ in range(N)] for _ in range(N)]

# Menampilkan papan
def print_board():
    for row in board:
        print(" ".join(row))
    print("\n" + "-"*20 + "\n")
    time.sleep(0.5)

# Mengecek apakah aman
def is_safe(row, col):

    # cek kolom atas
    for i in range(row):
        if board[i][col] == "Q":
            return False

    # diagonal kiri atas
    i, j = row-1, col-1
    while i >= 0 and j >= 0:
        if board[i][j] == "Q":
            return False
        i -= 1
        j -= 1

    # diagonal kanan atas
    i, j = row-1, col+1
    while i >= 0 and j < N:
        if board[i][j] == "Q":
            return False
        i -= 1
        j += 1

    return True

# Fungsi utama backtracking
def solve(row):

    # kalau semua baris sudah terisi
    if row == N:
        print("🎉 Solusi ditemukan!\n")
        print_board()
        return True

    # coba semua kolom
    for col in range(N):

        if is_safe(row, col):
            board[row][col] = "Q"
            print(f"➡️ Taruh Q di ({row},{col})")
            print_board()

            # lanjut ke baris berikutnya
            if solve(row + 1):
                return True

            # BACKTRACK (mundur)
            board[row][col] = "."
            print(f"⬅️ Backtrack dari ({row},{col})")
            print_board()

    return False

# Menjalankan program
if not solve(0):
    print("❌ Tidak ada solusi")
    