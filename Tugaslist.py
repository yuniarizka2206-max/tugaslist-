# ============================================
#   APLIKASI MANAJEMEN NILAI MAHASISWA
#   Menggunakan konsep List dalam Python
# ============================================

# Data awal mahasiswa (menggunakan list)
data_mahasiswa = [
    ["Ahmad", 85],
    ["Budi", 78],
    ["Citra", 90],
    ["Dewi", 72],
    ["Eko", 88]
]


def tampilkan_header():
    print("\n" + "=" * 44)
    print("    APLIKASI MANAJEMEN NILAI MAHASISWA")
    print("=" * 44)


def tampilkan_menu():
    tampilkan_header()
    print("  1. Tampilkan Data")
    print("  2. Tambah Data")
    print("  3. Ubah Data")
    print("  4. Hapus Data")
    print("  5. Cari Data")
    print("  6. Urutkan Data Berdasarkan Nilai")
    print("  7. Hitung Rata-rata Nilai")
    print("  8. Keluar")
    print("=" * 44)


def tampilkan_data():
    """Menampilkan seluruh data mahasiswa dalam tabel."""
    tampilkan_header()
    print("  DATA MAHASISWA")
    print("-" * 44)

    if len(data_mahasiswa) == 0:
        print("  [!] Belum ada data mahasiswa.")
    else:
        print(f"  {'No':<5} {'Nama Mahasiswa':<25} {'Nilai':>5}")
        print("-" * 44)
        for i, mahasiswa in enumerate(data_mahasiswa):
            print(f"  {i + 1:<5} {mahasiswa[0]:<25} {mahasiswa[1]:>5}")
        print("-" * 44)
        print(f"  Total mahasiswa: {len(data_mahasiswa)} orang")

    print()
    input("  Tekan Enter untuk kembali ke menu...")


def tambah_data():
    """Menambahkan data mahasiswa baru ke dalam list."""
    tampilkan_header()
    print("  TAMBAH DATA MAHASISWA")
    print("-" * 44)

    nama = input("  Masukkan nama mahasiswa : ").strip()
    if nama == "":
        print("  [!] Nama tidak boleh kosong!")
        input("  Tekan Enter untuk kembali...")
        return

    # Cek duplikasi nama (tidak case-sensitive)
    for mhs in data_mahasiswa:
        if mhs[0].lower() == nama.lower():
            print(f"  [!] Mahasiswa '{nama}' sudah ada dalam daftar!")
            input("  Tekan Enter untuk kembali...")
            return

    try:
        nilai = int(input("  Masukkan nilai mahasiswa (0-100) : "))
        if nilai < 0 or nilai > 100:
            print("  [!] Nilai harus berada di antara 0 hingga 100!")
            input("  Tekan Enter untuk kembali...")
            return
    except ValueError:
        print("  [!] Nilai harus berupa angka!")
        input("  Tekan Enter untuk kembali...")
        return

    data_mahasiswa.append([nama, nilai])
    print(f"\n  [✓] Data '{nama}' berhasil ditambahkan!")
    input("  Tekan Enter untuk kembali ke menu...")


def ubah_data():
    """Mengubah data mahasiswa berdasarkan nomor urut."""
    tampilkan_header()
    print("  UBAH DATA MAHASISWA")
    print("-" * 44)

    if len(data_mahasiswa) == 0:
        print("  [!] Belum ada data mahasiswa.")
        input("  Tekan Enter untuk kembali...")
        return

    # Tampilkan data terlebih dahulu
    print(f"  {'No':<5} {'Nama Mahasiswa':<25} {'Nilai':>5}")
    print("-" * 44)
    for i, mhs in enumerate(data_mahasiswa):
        print(f"  {i + 1:<5} {mhs[0]:<25} {mhs[1]:>5}")
    print("-" * 44)

    try:
        nomor = int(input("\n  Masukkan nomor data yang ingin diubah : "))
        if nomor < 1 or nomor > len(data_mahasiswa):
            print("  [!] Nomor data tidak valid!")
            input("  Tekan Enter untuk kembali...")
            return
    except ValueError:
        print("  [!] Input harus berupa angka!")
        input("  Tekan Enter untuk kembali...")
        return

    index = nomor - 1
    print(f"\n  Data saat ini  : {data_mahasiswa[index][0]}, Nilai: {data_mahasiswa[index][1]}")

    nama_baru = input("  Nama baru (kosongkan jika tidak diubah)  : ").strip()
    nilai_input = input("  Nilai baru (kosongkan jika tidak diubah) : ").strip()

    if nama_baru != "":
        # Cek duplikasi nama (kecuali nama dirinya sendiri)
        for i, mhs in enumerate(data_mahasiswa):
            if i != index and mhs[0].lower() == nama_baru.lower():
                print(f"  [!] Nama '{nama_baru}' sudah digunakan mahasiswa lain!")
                input("  Tekan Enter untuk kembali...")
                return
        data_mahasiswa[index][0] = nama_baru

    if nilai_input != "":
        try:
            nilai_baru = int(nilai_input)
            if nilai_baru < 0 or nilai_baru > 100:
                print("  [!] Nilai harus berada di antara 0 hingga 100!")
                input("  Tekan Enter untuk kembali...")
                return
            data_mahasiswa[index][1] = nilai_baru
        except ValueError:
            print("  [!] Nilai harus berupa angka!")
            input("  Tekan Enter untuk kembali...")
            return

    print(f"\n  [✓] Data berhasil diubah menjadi: {data_mahasiswa[index][0]}, Nilai: {data_mahasiswa[index][1]}")
    input("  Tekan Enter untuk kembali ke menu...")


def hapus_data():
    """Menghapus data mahasiswa berdasarkan nomor urut."""
    tampilkan_header()
    print("  HAPUS DATA MAHASISWA")
    print("-" * 44)

    if len(data_mahasiswa) == 0:
        print("  [!] Belum ada data mahasiswa.")
        input("  Tekan Enter untuk kembali...")
        return

    # Tampilkan data terlebih dahulu
    print(f"  {'No':<5} {'Nama Mahasiswa':<25} {'Nilai':>5}")
    print("-" * 44)
    for i, mhs in enumerate(data_mahasiswa):
        print(f"  {i + 1:<5} {mhs[0]:<25} {mhs[1]:>5}")
    print("-" * 44)

    try:
        nomor = int(input("\n  Masukkan nomor data yang ingin dihapus : "))
        if nomor < 1 or nomor > len(data_mahasiswa):
            print("  [!] Nomor data tidak valid!")
            input("  Tekan Enter untuk kembali...")
            return
    except ValueError:
        print("  [!] Input harus berupa angka!")
        input("  Tekan Enter untuk kembali...")
        return

    index = nomor - 1
    nama_dihapus = data_mahasiswa[index][0]

    konfirmasi = input(f"\n  Yakin ingin menghapus data '{nama_dihapus}'? (y/n) : ").lower()
    if konfirmasi == 'y':
        data_mahasiswa.pop(index)
        print(f"\n  [✓] Data '{nama_dihapus}' berhasil dihapus!")
    else:
        print("  [!] Penghapusan dibatalkan.")

    input("  Tekan Enter untuk kembali ke menu...")


def cari_data():
    """Mencari data mahasiswa berdasarkan nama (partial search)."""
    tampilkan_header()
    print("  CARI DATA MAHASISWA")
    print("-" * 44)

    keyword = input("  Masukkan nama yang dicari : ").strip()
    if keyword == "":
        print("  [!] Keyword pencarian tidak boleh kosong!")
        input("  Tekan Enter untuk kembali...")
        return

    hasil = []
    for i, mhs in enumerate(data_mahasiswa):
        if keyword.lower() in mhs[0].lower():
            hasil.append((i + 1, mhs))

    print(f"\n  Hasil pencarian untuk '{keyword}':")
    print("-" * 44)

    if len(hasil) == 0:
        print(f"  [!] Tidak ditemukan data dengan nama '{keyword}'.")
    else:
        print(f"  {'No':<5} {'Nama Mahasiswa':<25} {'Nilai':>5}")
        print("-" * 44)
        for nomor, mhs in hasil:
            print(f"  {nomor:<5} {mhs[0]:<25} {mhs[1]:>5}")
        print("-" * 44)
        print(f"  Ditemukan {len(hasil)} data.")

    print()
    input("  Tekan Enter untuk kembali ke menu...")


def urutkan_data():
    """Mengurutkan dan menampilkan data berdasarkan nilai tertinggi."""
    tampilkan_header()
    print("  DATA DIURUTKAN BERDASARKAN NILAI TERTINGGI")
    print("-" * 44)

    if len(data_mahasiswa) == 0:
        print("  [!] Belum ada data mahasiswa.")
        input("  Tekan Enter untuk kembali...")
        return

    # Urutkan menggunakan bubble sort manual (tanpa sorted/sort bawaan)
    data_urut = [mhs[:] for mhs in data_mahasiswa]  # Salin list agar data asli tidak berubah

    n = len(data_urut)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if data_urut[j][1] < data_urut[j + 1][1]:
                data_urut[j], data_urut[j + 1] = data_urut[j + 1], data_urut[j]

    print(f"  {'Peringkat':<10} {'Nama Mahasiswa':<25} {'Nilai':>5}")
    print("-" * 44)
    for i, mhs in enumerate(data_urut):
        medal = ""
        if i == 0:
            medal = " 🥇"
        elif i == 1:
            medal = " 🥈"
        elif i == 2:
            medal = " 🥉"
        print(f"  {i + 1:<10} {mhs[0]:<25} {mhs[1]:>5}{medal}")
    print("-" * 44)
    print("  (Data asli tidak diubah, hanya tampilan yang diurutkan)")

    print()
    input("  Tekan Enter untuk kembali ke menu...")


def hitung_rata_rata():
    """Menghitung dan menampilkan rata-rata nilai seluruh mahasiswa."""
    tampilkan_header()
    print("  RATA-RATA NILAI MAHASISWA")
    print("-" * 44)

    if len(data_mahasiswa) == 0:
        print("  [!] Belum ada data mahasiswa.")
        input("  Tekan Enter untuk kembali...")
        return

    total_nilai = 0
    nilai_tertinggi = data_mahasiswa[0][1]
    nilai_terendah  = data_mahasiswa[0][1]
    nama_tertinggi  = data_mahasiswa[0][0]
    nama_terendah   = data_mahasiswa[0][0]

    for mhs in data_mahasiswa:
        total_nilai += mhs[1]
        if mhs[1] > nilai_tertinggi:
            nilai_tertinggi = mhs[1]
            nama_tertinggi  = mhs[0]
        if mhs[1] < nilai_terendah:
            nilai_terendah = mhs[1]
            nama_terendah  = mhs[0]

    rata_rata = total_nilai / len(data_mahasiswa)

    print(f"  Jumlah mahasiswa  : {len(data_mahasiswa)} orang")
    print(f"  Total nilai       : {total_nilai}")
    print(f"  Rata-rata nilai   : {rata_rata:.2f}")
    print(f"  Nilai tertinggi   : {nilai_tertinggi} ({nama_tertinggi})")
    print(f"  Nilai terendah    : {nilai_terendah} ({nama_terendah})")
    print("-" * 44)

    # Kategorisasi rata-rata
    if rata_rata >= 85:
        predikat = "Sangat Baik ⭐"
    elif rata_rata >= 70:
        predikat = "Baik"
    elif rata_rata >= 55:
        predikat = "Cukup"
    else:
        predikat = "Perlu Peningkatan"

    print(f"  Predikat kelas    : {predikat}")

    print()
    input("  Tekan Enter untuk kembali ke menu...")


def main():
    """Fungsi utama yang menjalankan loop menu program."""
    while True:
        tampilkan_menu()
        pilihan = input("  Pilih menu 1-8 : ").strip()

        if pilihan == "1":
            tampilkan_data()
        elif pilihan == "2":
            tambah_data()
        elif pilihan == "3":
            ubah_data()
        elif pilihan == "4":
            hapus_data()
        elif pilihan == "5":
            cari_data()
        elif pilihan == "6":
            urutkan_data()
        elif pilihan == "7":
            hitung_rata_rata()
        elif pilihan == "8":
            print("\n  Terima kasih telah menggunakan program ini!")
            print("  Program selesai. Sampai jumpa! 👋\n")
            break
        else:
            print("\n  [!] Pilihan tidak valid! Masukkan angka 1-8.")
            input("  Tekan Enter untuk melanjutkan...")


# ── Entry point ──
if __name__ == "__main__":
    main()