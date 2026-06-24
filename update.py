from data_manager import *

def update():
    data = load_data()

    idb = input("ID: ")

    if idb in data:
        data[idb]["nama"] = input("Nama: ")
        data[idb]["kategori"] = input("Kategori: ")
        data[idb]["stok"] = int(input("Stok: "))
        data[idb]["lokasi"] = input("Lokasi: ")

        save_data(data)
        print("Update sukses")