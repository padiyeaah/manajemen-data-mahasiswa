import re

FILE_NAME = "mahasiswa.txt"


# ==================================
# PARENT CLASS
# ==================================
class Person:
    def __init__(self, nama):
        self._nama = nama

    def get_info(self):
        return self._nama


# ==================================
# CHILD CLASS (INHERITANCE)
# ==================================
class Mahasiswa(Person):
    def __init__(self, nim, nama, prodi, semester, ipk):
        super().__init__(nama)
        self.__nim = nim
        self.__prodi = prodi
        self.__semester = semester
        self.__ipk = ipk

    # ENCAPSULATION
    def get_nim(self):
        return self.__nim

    def get_nama(self):
        return self._nama

    def get_prodi(self):
        return self.__prodi

    def get_semester(self):
        return self.__semester

    def get_ipk(self):
        return self.__ipk

    def set_nama(self, nama):
        self._nama = nama

    def set_prodi(self, prodi):
        self.__prodi = prodi

    def set_semester(self, semester):
        self.__semester = semester

    def set_ipk(self, ipk):
        self.__ipk = ipk

    # POLYMORPHISM (override)
    def get_info(self):
        return f"{self.__nim:<10} | {self._nama:<20} | {self.__prodi:<20} | {self.__semester:^8} | {self.__ipk:^5.2f}"

    def to_file(self):
        return f"{self.__nim:<10} | {self._nama:<20} | {self.__prodi:<20} | {self.__semester:^8} | {self.__ipk:^5.2f}"


# ==================================
# LIST DATA
# ==================================
data_mahasiswa = []


# ==================================
# FILE I/O
# ==================================
def simpan_file():
    try:
        with open(FILE_NAME, "w") as file:
            for mhs in data_mahasiswa:
                file.write(mhs.to_file() + "\n")

        print("\nData berhasil disimpan.")

    except Exception as e:
        print("Error:", e)

data_mahasiswa = []

dummy_data = [
    Mahasiswa("23010001", "Andi Saputra", "Teknik Informatika", 2, 3.45),
    Mahasiswa("23010002", "Budi Santoso", "Teknik Informatika", 4, 3.78),
    Mahasiswa("23010003", "Citra Lestari", "Sistem Informasi", 6, 3.92),
    Mahasiswa("23010004", "Dewi Anggraini", "Teknik Informatika", 8, 3.55),
    Mahasiswa("23010005", "Eko Prasetyo", "Sistem Informasi", 2, 3.21),
    Mahasiswa("23010006", "Fajar Nugroho", "Teknik Informatika", 4, 3.67),
    Mahasiswa("23010007", "Gita Permata", "Sistem Informasi", 6, 3.88),
    Mahasiswa("23010008", "Hendra Wijaya", "Teknik Informatika", 8, 2.95),
    Mahasiswa("23010009", "Intan Maharani", "Sistem Informasi", 2, 3.74),
    Mahasiswa("23010010", "Joko Susilo", "Teknik Informatika", 4, 3.12),
    Mahasiswa("23010011", "Kartika Sari", "Sistem Informasi", 6, 3.98),
    Mahasiswa("23010012", "Lukman Hakim", "Teknik Informatika", 8, 3.41),
    Mahasiswa("23010013", "Maya Putri", "Sistem Informasi", 2, 3.83),
    Mahasiswa("23010014", "Nanda Saputra", "Teknik Informatika", 4, 3.27),
    Mahasiswa("23010015", "Rizky Ramadhan", "Sistem Informasi", 6, 3.90)
]

def baca_file():
    try:
        with open(FILE_NAME, "r") as file:

            for line in file:
                data = line.strip().split("|")

                if len(data) == 5:
                    mhs = Mahasiswa(
                        data[0],
                        data[1],
                        data[2],
                        int(data[3]),
                        float(data[4])
                    )

                    data_mahasiswa.append(mhs)

        # Jika file kosong
        if len(data_mahasiswa) == 0:
            data_mahasiswa.extend(dummy_data)
            simpan_file()

    except FileNotFoundError:

        data_mahasiswa.extend(dummy_data)
        simpan_file()


# ==================================
# VALIDASI REGEX
# ==================================
def validasi_nim(nim):
    return re.match(r'^\d{8}$', nim)


def validasi_nama(nama):
    return re.match(r'^[A-Za-z\s]+$', nama)

def validasi_prodi(prodi):
    return re.match(r'^[A-Za-z\s]+$', prodi)

# ==================================
# TAMBAH DATA
# ==================================
def tambah_data():
    try:
        nim = input("NIM (8 digit): ")

        if not validasi_nim(nim):
            raise ValueError("NIM harus 8 digit.")
        
        for mhs in data_mahasiswa:
            if mhs.get_nim() == nim:
                raise ValueError("NIM sudah terdaftar")

        nama = input("Nama: ")

        if not validasi_nama(nama):
            raise ValueError("Nama hanya huruf.")

        prodi = input("Prodi: ")

        if not validasi_prodi(prodi):
            raise ValueError("Prodi hanya boleh huruf.")

        semester = int(input("Semester: "))

        if semester < 1 or semester > 14:
            raise ValueError("Semester harus 1-14")

        ipk = float(input("IPK: "))

        if ipk < 0 or ipk > 4:
            raise ValueError("IPK harus antara 0.00 - 4.00")

        # Pada Python, objek disimpan sebagai reference.
        # Variabel mhs di bawah merupakan reference (konsep pointer pada Python)
        mhs = Mahasiswa(
            nim,
            nama,
            prodi,
            semester,
            ipk
        )

        data_mahasiswa.append(mhs)
        simpan_file()
        print("Data berhasil ditambahkan.")

    except Exception as e:
        print("Error:", e)


# ==================================
# TAMPIL DATA
# ==================================
def tampil_data():
    if not data_mahasiswa:
        print("\nData kosong.")
        return

    print("\n" + "="*80)

    print(f"{'NIM':<10} | {'Nama':<20} | {'Prodi':<20} | {'Smt':^8} | {'IPK':^6}")
    print("-"*80)

    for mhs in data_mahasiswa:
        print(mhs.get_info())

    print("="*80)


# ==================================
# LINEAR SEARCH
# Best Case : O(1)
# Worst Case: O(n)
# ==================================
def cari_linear():
    nim = input("Masukkan NIM: ")

    for mhs in data_mahasiswa:
        if mhs.get_nim() == nim:
            print("\nData ditemukan:")
            print(mhs.get_info())
            return

    print("Data tidak ditemukan.")

# ==================================
# SEQUENTIAL SEARCH
# ==================================
def sequential_search_prodi():
    prodi = input("Masukkan Prodi: ").lower()

    ditemukan = False

    for mhs in data_mahasiswa:
        if mhs.get_prodi().lower() == prodi:
            print(mhs.get_info())
            ditemukan = True

    if not ditemukan:
        print("Data tidak ditemukan.")

# ==================================
# BINARY SEARCH
# O(log n)
# ==================================
def binary_search_nama():
    nama = input("Masukkan Nama: ").lower()

    sorted_data = sorted(
        data_mahasiswa,
        key=lambda x: x.get_nama().lower()
    )

    left = 0
    right = len(sorted_data) - 1

    while left <= right:
        mid = (left + right) // 2

        current = sorted_data[mid].get_nama().lower()

        if current == nama:
            print(sorted_data[mid].get_info())
            return

        elif current < nama:
            left = mid + 1

        else:
            right = mid - 1

    print("Data tidak ditemukan.")


def edit_data():
    try:
        nim = input("Masukkan NIM yang akan diedit: ")

        for mhs in data_mahasiswa:

            if mhs.get_nim() == nim:

                nama = input("Nama Baru: ")

                if not validasi_nama(nama):
                    raise ValueError("Nama hanya boleh huruf.")

                prodi = input("Prodi Baru: ")

                if not validasi_prodi(prodi):
                    raise ValueError("Prodi hanya boleh huruf.")

                semester = int(input("Semester Baru: "))

                if semester < 1 or semester > 14:
                    raise ValueError("Semester harus 1-14")

                ipk = float(input("IPK Baru: "))

                if ipk < 0 or ipk > 4:
                    raise ValueError("IPK harus antara 0.00 - 4.00")

                mhs.set_nama(nama)
                mhs.set_prodi(prodi)
                mhs.set_semester(semester)
                mhs.set_ipk(ipk)

                simpan_file()

                print("Data berhasil diubah.")
                return

        print("Data tidak ditemukan.")

    except Exception as e:
        print("Error:", e)


# ==================================
# HAPUS DATA
# ==================================
def hapus_data():
    nim = input("Masukkan NIM yang akan dihapus: ")

    for mhs in data_mahasiswa:

        if mhs.get_nim() == nim:
            
            data_mahasiswa.remove(mhs)

            simpan_file()

            print("Data berhasil dihapus.")
            return

    print("Data tidak ditemukan.")


# ==================================
# BUBBLE SORT
# O(n²)
# ==================================
def bubble_sort_nama():
    n = len(data_mahasiswa)

    for i in range(n):

        for j in range(0, n - i - 1):

            if data_mahasiswa[j].get_nama().lower() > \
               data_mahasiswa[j + 1].get_nama().lower():

                data_mahasiswa[j], data_mahasiswa[j + 1] = \
                    data_mahasiswa[j + 1], data_mahasiswa[j]

    print("Data berhasil diurutkan berdasarkan Nama.")


# ==================================
# INSERTION SORT
# O(n²)
# ==================================
def insertion_sort_ipk():
    for i in range(1, len(data_mahasiswa)):

        key = data_mahasiswa[i]
        j = i - 1

        while j >= 0 and \
                data_mahasiswa[j].get_ipk() > key.get_ipk():

            data_mahasiswa[j + 1] = data_mahasiswa[j]
            j -= 1

        data_mahasiswa[j + 1] = key

    print("Data berhasil diurutkan berdasarkan IPK.")

# ==================================
# SELECTION SORT
# O(n²)
# ==================================
def selection_sort_semester():
    n = len(data_mahasiswa)

    for i in range(n):
        min_idx = i

        for j in range(i + 1, n):
            if data_mahasiswa[j].get_semester() < data_mahasiswa[min_idx].get_semester():
                min_idx = j

        data_mahasiswa[i], data_mahasiswa[min_idx] = \
            data_mahasiswa[min_idx], data_mahasiswa[i]

    print("Data berhasil diurutkan berdasarkan Semester")

# ==================================
# STATISTIK
# ==================================
def statistik():

    if not data_mahasiswa:
        print("Data kosong.")
        return

    total = sum(m.get_ipk() for m in data_mahasiswa)

    rata = total / len(data_mahasiswa)

    tertinggi = max(
        data_mahasiswa,
        key=lambda x: x.get_ipk()
    )

    terendah = min(
        data_mahasiswa,
        key=lambda x: x.get_ipk()
    )

    print("\n===== STATISTIK =====")
    print("Jumlah Mahasiswa :", len(data_mahasiswa))
    print("Rata-rata IPK    :", round(rata, 2))
    print("IPK Tertinggi    :", tertinggi.get_nama(),
          "-", tertinggi.get_ipk())
    print("IPK Terendah     :", terendah.get_nama(),
          "-", terendah.get_ipk())


# ==================================
# MENU
# ==================================
def menu():

    baca_file()

    while True:

        print("\n===== MENU MANAJEMEN MAHASISWA =====")
        print("1. Tambah Data")
        print("2. Tampilkan Data")
        print("3. Edit Data")
        print("4. Hapus Data")

        print("\n--- SEARCH ---")
        print("5. Cari Data (Linear Search - NIM)")
        print("6. Cari Nama (Binary Search)")
        print("7. Cari Prodi (Sequential Search)")

        print("\n--- SORT ---")
        print("8. Sort Nama (Bubble Sort)")
        print("9. Sort IPK (Insertion Sort)")
        print("10. Sort Semester (Selection Sort)")

        print("\n--- LAINNYA ---")
        print("11. Statistik")
        print("12. Simpan Data")

        print("0. Keluar")


        pilih = input("Pilih Menu: ")

        if pilih == "1":
            tambah_data()

        elif pilih == "2":
            tampil_data()

        elif pilih == "3":
            edit_data()

        elif pilih == "4":
            hapus_data()

        elif pilih == "5":
            cari_linear()

        elif pilih == "6":
            binary_search_nama()

        elif pilih == "7":
            sequential_search_prodi()

        elif pilih == "8":
            bubble_sort_nama()

        elif pilih == "9":
            insertion_sort_ipk()

        elif pilih == "10":
            selection_sort_semester()

        elif pilih == "11":
            statistik()

        elif pilih == "12":
            simpan_file()
            print("Data berhasil disimpan.")
            tampil_data()

        elif pilih == "0":
            simpan_file()
            print("Program selesai.")
            break

        else:
            print("Menu tidak tersedia.")


menu()