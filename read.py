from data_manager import *

def tampil():
    data = load_data()

    print("\n=== DATA SPAREPART ===")
    for k,v in data.items():
        print(k, v["nama"], v["kategori"], v["stok"], v["lokasi"])