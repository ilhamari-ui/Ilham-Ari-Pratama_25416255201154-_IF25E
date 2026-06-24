from data_manager import *

def cari():
    data = load_data()

    idb = input("Cari ID: ")

    if idb in data:
        print(data[idb])
    else:
        print("Tidak ada")