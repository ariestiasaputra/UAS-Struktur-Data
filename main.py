import csv

# 1. INITIALIZATION (Penampung Data di RAM)
data_member = {}
antrian_gym = []
FILE_MEMBER = 'member_gym.csv'


# 2. FUNGSI LOAD DATA (CSV -> HASH MAP)
def load_data_ke_hashmap():
    global data_member
    try:
        with open(FILE_MEMBER, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                id_m = row['ID_Member']
                data_member[id_m] = {
                    'Nama': row['Nama'],
                    'Umur': row['Umur'],
                    'Program': row['Program_Fokus']
                }
        print("Done: Data berhasil dimuat ke Hash Map.")
    except FileNotFoundError:
        print("Info: Database belum ada, memulai dengan data kosong.")


# 3. FUNGSI SIMPAN DATA (HASH MAP -> CSV)
def simpan_ke_csv():
    with open(FILE_MEMBER, mode='w', newline='') as file:
        fieldnames = ['ID_Member', 'Nama', 'Umur', 'Program_Fokus']
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        for id_m, detail in data_member.items():
            writer.writerow({
                'ID_Member': id_m,
                'Nama': detail['Nama'],
                'Umur': detail['Umur'],
                'Program_Fokus': detail['Program']
            })
    print("Done: Perubahan disimpan ke database CSV.")


# 4. FUNGSI CREATE (TAMBAH MEMBER)
def tambah_member():
    print("\n=== TAMBAH MEMBER BARU ===")
    id_m = input("Masukkan ID Member : ").upper()

    if id_m in data_member:
        print("Gagal: ID Member sudah terdaftar di sistem!")
        return

    nama = input("Masukkan Nama: ")
    umur = input("Masukkan Umur: ")
    program = input("Masukkan Program Fokus (misal: Bulking/Cutting): ")

    data_member[id_m] = {
        'Nama': nama,
        'Umur': umur,
        'Program': program
    }
    simpan_ke_csv()
    print(f"Sukses: Data {nama} berhasil didaftarkan!")


# 5. FUNGSI READ (LIHAT MEMBER)
def lihat_member():
    print("\n=== DAFTAR MEMBER GYM ===")
    if not data_member:
        print("Belum ada data member yang terdaftar.")
        return

    for id_m, detail in data_member.items():
        print(f"ID: {id_m} | Nama: {detail['Nama']} | Umur: {detail['Umur']} | Fokus: {detail['Program']}")
    print("=========================")


# 6. FUNGSI UPDATE (UBAH MEMBER)
def update_member():
    print("\n=== UBAH DATA MEMBER ===")
    id_m = input("Masukkan ID Member yang ingin diubah : ").upper()

    if id_m not in data_member:
        print("Gagal: ID Member tidak ditemukan di sistem!")
        return

    print(f"Data saat ini -> Nama: {data_member[id_m]['Nama']} | Fokus: {data_member[id_m]['Program']}")
    print("*Tips: Kosongkan isian dan langsung tekan Enter jika tidak ingin mengubah data tertentu.*")

    nama_baru = input("Masukkan Nama baru: ")
    umur_baru = input("Masukkan Umur baru: ")
    program_baru = input("Masukkan Program Fokus baru: ")

    if nama_baru != "":
        data_member[id_m]['Nama'] = nama_baru
    if umur_baru != "":
        data_member[id_m]['Umur'] = umur_baru
    if program_baru != "":
        data_member[id_m]['Program'] = program_baru

    simpan_ke_csv()
    print(f"Sukses: Data ID {id_m} berhasil diperbarui!")


# 7. FUNGSI DELETE (HAPUS MEMBER)
def hapus_member():
    print("\n=== HAPUS DATA MEMBER ===")
    id_m = input("Masukkan ID Member yang ingin dihapus: ").upper()

    if id_m in data_member:
        nama_dihapus = data_member[id_m]['Nama']
        del data_member[id_m]
        simpan_ke_csv()
        print(f"Sukses: Data member atas nama {nama_dihapus} berhasil dihapus permanen!")
    else:
        print("Gagal: ID Member tidak ditemukan!")


# 8. FUNGSI ENQUEUE (TAMBAH ANTRIAN GYM)
def tambah_antrian():
    print("\n=== TAMBAH ANTRIAN ALAT/PT ===")
    id_m = input("Masukkan ID Member yang mau antri: ").upper()

    # Validasi: Hanya member terdaftar yang bisa ikut antrian
    if id_m not in data_member:
        print("Gagal: ID Member tidak ditemukan! Silakan daftar dulu.")
        return

    antrian_gym.append(id_m)  # Masuk dari belakang antrian (Enqueue)
    print(f"Sukses: {data_member[id_m]['Nama']} berhasil masuk ke dalam antrian.")


# 9. FUNGSI DEQUEUE (PANGGIL ANTRIAN)
def panggil_antrian():
    print("\n=== PANGGIL ANTRIAN ===")
    if len(antrian_gym) == 0:
        print("Antrian saat ini sedang kosong.")
    else:
        id_terpanggil = antrian_gym.pop(0)  # Keluar dari depan antrian (Dequeue)
        print(f"📣 PENGUMUMAN: Member atas nama {data_member[id_terpanggil]['Nama']} silakan menuju area latihan!")


# 10. FUNGSI LIHAT ANTRIAN
def lihat_antrian():
    print("\n=== DAFTAR ANTRIAN SAAT INI ===")
    if len(antrian_gym) == 0:
        print("Antrian kosong.")
    else:
        for i, id_m in enumerate(antrian_gym):
            print(f"{i + 1}. {data_member[id_m]['Nama']} (ID: {id_m})")
    print("================================")


# 11. FUNGSI SORTING (BUBBLE SORT BERDASARKAN NAMA)
def urutkan_member():
    print("\n=== DAFTAR MEMBER TERURUT (A-Z) ===")
    if not data_member:
        print("Belum ada data member.")
        return

    # Pindahkan data dari Hash Map ke List agar bisa disortir
    list_member = []
    for id_m, detail in data_member.items():
        list_member.append({
            'ID': id_m,
            'Nama': detail['Nama'],
            'Umur': detail['Umur'],
            'Program': detail['Program']
        })

    # Algoritma Bubble Sort
    n = len(list_member)
    for i in range(n):
        for j in range(0, n - i - 1):
            # Membandingkan huruf (diubah ke huruf kecil semua agar akurat)
            if list_member[j]['Nama'].lower() > list_member[j + 1]['Nama'].lower():
                # Tukar posisi (Swap)
                list_member[j], list_member[j + 1] = list_member[j + 1], list_member[j]

    # Tampilkan hasil setelah diurutkan
    for member in list_member:
        print(f"Nama: {member['Nama']} | ID: {member['ID']} | Umur: {member['Umur']} | Fokus: {member['Program']}")
    print("===================================")


# 12. FUNGSI SEARCHING (BINARY SEARCH BERDASARKAN ID)
def cari_member():
    print("\n=== CARI MEMBER (BINARY SEARCH) ===")
    if not data_member:
        print("Belum ada data member.")
        return

    target_id = input("Masukkan ID Member yang dicari (misal: M001): ").upper()

    # Binary Search mengharuskan data terurut. Kita ambil semua ID dan urutkan dulu.
    list_id = list(data_member.keys())

    # Bubble Sort khusus untuk ID
    n = len(list_id)
    for i in range(n):
        for j in range(0, n - i - 1):
            if list_id[j] > list_id[j + 1]:
                list_id[j], list_id[j + 1] = list_id[j + 1], list_id[j]

    # Algoritma Binary Search
    kiri = 0
    kanan = len(list_id) - 1
    ditemukan = False

    while kiri <= kanan:
        tengah = (kiri + kanan) // 2

        if list_id[tengah] == target_id:
            ditemukan = True
            break
        elif list_id[tengah] < target_id:
            kiri = tengah + 1
        else:
            kanan = tengah - 1

    if ditemukan:
        detail = data_member[target_id]
        print(
            f"\n✅ [Data Ditemukan!] ID: {target_id} | Nama: {detail['Nama']} | Umur: {detail['Umur']} | Fokus: {detail['Program']}")
    else:
        print(f"\n❌ Gagal: Member dengan ID '{target_id}' tidak ditemukan.")
    print("===================================")

# ==========================================
# ANTARMUKA PROGRAM (MENU UTAMA)
# ==========================================

def jalankan_aplikasi():
    load_data_ke_hashmap()

    while True:
        print("\n" + "=" * 40)
        print("🏋️‍♂️ SISTEM MANAJEMEN GYM & ANTRIAN 🏋️‍♂️")
        print("=" * 40)
        print("1. Tambah Member Baru")
        print("2. Lihat Daftar Member")
        print("3. Ubah Data Member")
        print("4. Hapus Data Member")
        print("-" * 40)
        print("5. Masukkan Member ke Antrian")
        print("6. Panggil Antrian Selanjutnya")
        print("7. Lihat Daftar Antrian")
        print("-" * 40)
        print("8. Urutkan Member (A-Z)")
        print("9. Cari Member (Berdasarkan ID)")
        print("-" * 40)
        print("0. Keluar Aplikasi")
        print("=" * 40)

        pilihan = input("Pilih menu (0-9): ")

        if pilihan == '1':
            tambah_member()
        elif pilihan == '2':
            lihat_member()
        elif pilihan == '3':
            update_member()
        elif pilihan == '4':
            hapus_member()
        elif pilihan == '5':
            tambah_antrian()
        elif pilihan == '6':
            panggil_antrian()
        elif pilihan == '7':
            lihat_antrian()
        elif pilihan == '8':
            urutkan_member()
        elif pilihan == '9':
            cari_member()
        elif pilihan == '0':
            print("\nTerima kasih telah menggunakan aplikasi Manajemen Gym. Sampai jumpa! 💪")
            break
        else:
            print("Pilihan tidak valid! Silakan masukkan angka 0 sampai 9.")


if __name__ == "__main__":
    jalankan_aplikasi()