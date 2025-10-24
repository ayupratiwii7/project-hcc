# Program CRUD Sederhana dengan List di Python

data_wisata = []

def tampilkan_list():
    if not data_wisata:
        print("Data wisata kosong.")
    else:
        print("\nDaftar Objek Wisata:")
        for i, wisata in enumerate(data_wisata, start=1):
            print(f"{i}. Nama: {wisata['nama']}, Lokasi: {wisata['lokasi']}")

def tambah_data():
    nama = input("Masukkan nama objek wisata: ")
    lokasi = input("Masukkan lokasi objek wisata: ")
    deskripsi = input("Masukkan deskripsi: ")
    data_wisata.append({"nama": nama, "lokasi": lokasi, "deskripsi": deskripsi})
    print("Data berhasil ditambahkan.")

def ubah_data():
    tampilkan_list()
    if not data_wisata:
        return
    pilihan = int(input("Pilih nomor data yang akan diubah: "))
    if 1 <= pilihan <= len(data_wisata):
        nama = input(f"Nama baru ({data_wisata[pilihan-1]['nama']}): ") or data_wisata[pilihan-1]['nama']
        lokasi = input(f"Lokasi baru ({data_wisata[pilihan-1]['lokasi']}): ") or data_wisata[pilihan-1]['lokasi']
        deskripsi = input(f"Deskripsi baru ({data_wisata[pilihan-1]['deskripsi']}): ") or data_wisata[pilihan-1]['deskripsi']
        data_wisata[pilihan-1] = {"nama": nama, "lokasi": lokasi, "deskripsi": deskripsi}
        print("Data berhasil diubah.")
    else:
        print("Pilihan tidak valid.")

def hapus_data():
    tampilkan_list()
    if not data_wisata:
        return
    pilihan = int(input("Pilih nomor data yang akan dihapus: "))
    if 1 <= pilihan <= len(data_wisata):
        removed = data_wisata.pop(pilihan-1)
        print(f"Data '{removed['nama']}' berhasil dihapus.")
    else:
        print("Pilihan tidak valid.")

def menu():
    while True:
        print("\nMenu CRUD Wisata:")
        print("1. Tampilkan list wisata")
        print("2. Tambah data wisata")
        print("3. Ubah data wisata")
        print("4. Hapus data wisata")
        print("5. Keluar")
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            tampilkan_list()
        elif pilihan == "2":
            tambah_data()
        elif pilihan == "3":
            ubah_data()
        elif pilihan == "4":
            hapus_data()
        elif pilihan == "5":
            print("Terima kasih. Program selesai.")
            break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    menu()
