from data_manager import *

def tambah():
    data = load_data()

    idb = input("ID: ")
    nama = input("Nama: ")
    kategori = input("Kategori: ")
    stok = int(input("Stok: "))
    lokasi = input("Lokasi: ")

    data[idb] = {
        "nama": nama,
        "kategori": kategori,
        "stok": stok,
        "lokasi": lokasi
    }

    save_data(data)
    print("Berhasil ditambah")