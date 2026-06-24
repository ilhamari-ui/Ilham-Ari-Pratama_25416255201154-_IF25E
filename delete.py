from data_manager import *

def hapus():
    data = load_data()

    idb = input("ID: ")

    if idb in data:
        del data[idb]
        save_data(data)
        print("Dihapus")