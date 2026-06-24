from create import *
from read import *
from update import *
from delete import *
from search import *
from sorting import *
from part_out import *
from permintaan import *

while True:

    print("\n=== GUDANG SPAREPART MAINTENANCE ===")
    print("1. Lihat Data")
    print("2. Tambah")
    print("3. Update")
    print("4. Hapus")
    print("5. Cari")
    print("6. Part Out")
    print("7. Sorting")
    print("8. Tambah Permintaan")
    print("9. Lihat Permintaan")
    print("10. Hapus Permintaan")
    print("0. Keluar")

    pilihan = input("Pilih: ")

    if pilihan == "1":
        tampil()
    elif pilihan == "2":
        tambah()
    elif pilihan == "3":
        update()
    elif pilihan == "4":
        hapus()
    elif pilihan == "5":
        cari()
    elif pilihan == "6":
        part_out()
    elif pilihan == "7":
        sort_nama()
    elif pilihan == "8":
        tambah_permintaan()
    elif pilihan == "9":
        lihat_permintaan()
    elif pilihan == "10":
        hapus_permintaan()
    elif pilihan == "0":
        break