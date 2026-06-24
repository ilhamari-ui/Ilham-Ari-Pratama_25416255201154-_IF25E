from data_manager import *

def sort_nama():
    data = load_data()

    hasil = sorted(data.items(), key=lambda x: x[1]["nama"])

    for k,v in hasil:
        print(k, v["nama"], v["stok"])