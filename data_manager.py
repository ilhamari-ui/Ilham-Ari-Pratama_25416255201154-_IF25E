import csv

FILE = "sparepart.csv"
FILE_REQ = "permintaan.csv"

def load_data():
    data = {}

    with open(FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for r in reader:
            data[r["id_sparepart"]] = {
                "nama": r["nama_sparepart"],
                "kategori": r["kategori"],
                "stok": int(r["stok"]),
                "lokasi": r["lokasi"]
            }

    return data


def save_data(data):

    with open(FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        writer.writerow(["id_sparepart","nama_sparepart","kategori","stok","lokasi"])

        for k,v in data.items():
            writer.writerow([k,v["nama"],v["kategori"],v["stok"],v["lokasi"]])


def load_permintaan():
    data = []

    try:
        with open(FILE_REQ, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for r in reader:
                data.append(r)
    except:
        pass

    return data


def save_permintaan(data):

    with open(FILE_REQ, "w", newline="", encoding="utf-8") as f:

        fieldnames = ["id_permintaan","id_sparepart","jumlah","keperluan","status"]

        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for r in data:
            writer.writerow(r)