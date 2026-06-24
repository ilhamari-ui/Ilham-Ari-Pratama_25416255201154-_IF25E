from data_manager import *

def tambah_permintaan():
    data = load_permintaan()

    idp = input("ID Permintaan: ")
    idb = input("ID Sparepart: ")
    jml = input("Jumlah: ")
    ket = input("Keperluan: ")

    data.append({
        "id_permintaan": idp,
        "id_sparepart": idb,
        "jumlah": jml,
        "keperluan": ket,
        "status": "Menunggu"
    })

    save_permintaan(data)
    print("Permintaan ditambah")


def lihat_permintaan():
    data = load_permintaan()

    print("\n=== PERMINTAAN ===")
    for r in data:
        print(r)


def hapus_permintaan():
    data = load_permintaan()

    idp = input("ID Permintaan: ")

    data = [x for x in data if x["id_permintaan"] != idp]

    save_permintaan(data)
    print("Dihapus")