from data_manager import *

def part_out():
    data = load_data()

    idb = input("ID: ")
    jml = int(input("Jumlah keluar: "))

    if idb in data:

        if data[idb]["stok"] >= jml:
            data[idb]["stok"] -= jml
            save_data(data)
            print("Part out sukses")
        else:
            print("Stok kurang")