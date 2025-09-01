def menu():
    print("     SELAMAT DATANG DI PROGRAM PERDIG")
    print("Pilih daftar menu untuk mengakses program :\n")
    print("[1] Lihat Daftar Buku")
    print("[2] Cari Buku")
    print("[3] Tambah Data Buku")
    print("[4] Ubah Data Buku")
    print("[5] Hapus Data Buku")
    print("[6] Lihat Daftar Peminjam Buku")
    print("[7] Tambah Peminjam Buku")
    print("[8] Hapus Data Peminjam Buku")
    print("[9] Keluar")
    kode = int(input("\nMasukkan kode menu yang ingin diakses : "))
    pilihmenu(kode)


def pilihmenu(p):
    if p == 1:
        daftarbuku()
    elif p == 2:
        caridata()
    elif p == 3:
        tambahdata()
    elif p == 4:
        ubahdata()
    elif p == 5:
        hapusdata()
    elif p == 6:
        daftarpeminjam()
    elif p == 7:
        tambahpeminjam()
    elif p == 8:
        hapuspeminjam()
    elif p == 9:
        print("\n[Anda telah keluar dari program]")
    else:
        print("\n[Kode yang anda masukkan tidak valid!]")


list_buku = [
    {"judul": "Buku Bumi manusia", "penulis": "Penulis Pramoedya ananta toer", "tahun": "2000"},
    {"judul": "Buku Saman", "penulis": "Penulis Ayu utami", "tahun": "2005"},
    {"judul": "Buku Sumur", "penulis": "Penulis Eka kurniawan", "tahun": "2010"},
    {"judul": "Buku Laskar pelangi", "penulis": "Penulis Andrea hirata", "tahun": "2015"},
    {"judul": "Buku Laut bercerita", "penulis": "Penulis Leila", "tahun": "2020"}
]


list_peminjam = []


def daftarbuku():
    print("\nDaftar buku yang tersedia : ")
    if len(list_buku) == 0:
        print("\n[Data tidak tersedia]")
    else:
        for i, buku in enumerate(list_buku, start=1):
            print(f"\n{i}. {buku['judul']}, {buku['penulis']}, {buku['tahun']}")
    input("\nTekan [ENTER] untuk kembali ke menu.")
    menu()


def caridata():
    print("\n   - Pencarian Buku -")
    cari = input("\nMasukkan judul buku yang ingin dicari : ")
    found = False
    for buku in list_buku:
        if buku['judul'] == cari:
            print(f"\n{buku['judul']}, {buku['penulis']}, {buku['tahun']}")
            found = True
    if not found:
        print("\nBuku tidak ditemukan.")
    input("\nTekan [ENTER] untuk kembali ke menu.")
    menu()


def tambahdata():
    print("\n   - Tambah Buku -")
    judul = input("Judul Buku : ")
    penulis = input("Penulis Buku : ")
    tahun = input("Tahun Terbit : ")
    list_buku.append({"judul": judul, "penulis": penulis, "tahun": tahun})
    print("\n[Data Buku Berhasil Ditambahkan]")
    input("\nTekan [ENTER] untuk kembali ke menu")
    menu()


def ubahdata():
    print("\n   - Ubah Data Buku -")
    judul_lama = input("\nMasukkan judul buku yang ingin diperbarui : ")
    for buku in list_buku:
        if buku['judul'] == judul_lama:
            print("\nMasukkan data baru")
            judul_baru = input("Judul Buku : ")
            penulis_baru = input("Penulis Buku : ")
            tahun_baru = input("Tahun Terbit : ")
            buku.update({"judul": judul_baru, "penulis": penulis_baru, "tahun": tahun_baru})
            print("\n[Data Buku Berhasil Diubah]")
            input("\nTekan [ENTER] untuk kembali ke menu")
            menu()
    print("\nBuku tidak ditemukan.")
    input("\nTekan [ENTER] untuk kembali ke menu")
    menu()


def hapusdata():
    print("\n   - Hapus Data Buku -")
    judul_hapus = input("\nMasukkan judul buku yang ingin dihapus : ")
    for buku in list_buku:
        if buku['judul'] == judul_hapus:
            list_buku.remove(buku)
            print("\n[Data Buku Telah Terhapus]")
            input("\nTekan [ENTER] untuk kembali ke menu")
            menu()
    print("\nBuku tidak ditemukan.")
    input("\nTekan [ENTER] untuk kembali ke menu")
    menu()


def daftarpeminjam():
    print("\n\t- Daftar Peminjam Buku -")
    if len(list_peminjam) == 0:
        print("\n[01. Afifah rahmawati Buku Bumi manusia  11febuari]")
        print("\n[02. Fadhilatun nisa' azzahro Buku Sumur 27maret]")
        print("\n[03. Salma lutfya hermalia Buku Laskar pelangi 26april]")

    else:
        print("\n==========================================")
        print("NO | NAMA | JUDUL BUKU | TGL. PEMINJAMAN |")
        print("==========================================")
        for i, peminjam in enumerate(list_peminjam, start=1):
            print(f"\n{i}. {peminjam['nama']} | {peminjam['judul']} | {peminjam['tanggal']}")
    input("\nTekan [ENTER] untuk kembali ke menu")
    menu()


def tambahpeminjam():
    print("\n   - Tambah Peminjam Buku -")
    nama = input("Nama        : ")
    judul = input("Judul Buku  : ")
    tanggal = input("Tanggal Peminjaman : ")
    list_peminjam.append({"nama": nama, "judul": judul, "tanggal": tanggal})
    print("\n[Data Buku Berhasil Ditambahkan]")
    input("\nTekan [ENTER] untuk kembali ke menu")
    menu()

def hapuspeminjam():
    print("\n   - Hapus Data Peminjam Buku -")
    nama_hapus = input("\nMasukkan Nama Peminjam yang Ingin Dihapus : ")
    found = False
    for peminjam in list_peminjam:
        if peminjam['nama'] == nama_hapus:
            list_peminjam.remove(peminjam)
            print("\n[Data Peminjam Telah Terhapus]")
            found = True
            break
    if not found:
        print("\nPeminjam tidak ditemukan.")
    input("\nTekan [ENTER] untuk kembali ke menu")
    menu()


menu()  # Memulai program dengan memanggil fungsi menu()
