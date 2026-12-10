from pathlib import Path

import matplotlib
matplotlib.use("Agg")                # grafik langsung disimpan ke file, tanpa membuka jendela
import matplotlib.pyplot as plt
import pandas as pd

from src.benchmark import KONDISI, jalankan_eksperimen, kurva_nlogn
from src.data_loader import load_close_prices

FOLDER_HASIL = Path("results")
DAFTAR_N = [100, 500, 1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 9909]
ULANG = 10
JUDUL_KONDISI = {
    "asli": "Urutan asli (urut tanggal)",
    "acak": "Diacak (kasus rata-rata)",
    "terbalik": "Urutan terbalik",
}

#mengambil baris tabel yang kondisinya sesuai
def ambil_kondisi(tabel, kondisi):
    return tabel[tabel["kondisi"] == kondisi]

#menampilkan tabel hasil di terminal dan dipisah per kondisi
def tampilkan_tabel(tabel):
    for kondisi in KONDISI:
        print("==", JUDUL_KONDISI[kondisi], "==")
        bagian = ambil_kondisi(tabel, kondisi)
        print(bagian.to_string(index=False))
        print()


#grafik 1 --> tiga kondisi ditampilkan berdampingan
def buat_grafik_perbandingan(tabel):
    fig, daftar_kotak = plt.subplots(1, 3, figsize=(15, 4.5), sharey=True)

    for i in range(len(KONDISI)):
        kondisi = KONDISI[i]
        kotak = daftar_kotak[i]
        bagian = ambil_kondisi(tabel, kondisi)

        kotak.plot(bagian["n"], bagian["iteratif_ms"], marker="o", label="Iteratif (bottom-up)")
        kotak.plot(bagian["n"], bagian["rekursif_ms"], marker="s", label="Rekursif (top-down)")
        kotak.set_title(JUDUL_KONDISI[kondisi])
        kotak.set_xlabel("Jumlah data (n)")
        kotak.grid(alpha=0.3)

    daftar_kotak[0].set_ylabel("Running time (ms)")
    daftar_kotak[0].legend()
    fig.suptitle("Running time Merge Sort iteratif vs rekursif (close price AAPL)")
    fig.tight_layout()
    fig.savefig(FOLDER_HASIL / "grafik_running_time.png", dpi=150)


#grafik 2 --> data diacak dibandingkan dengan garis teori n log n
def buat_grafik_teori(tabel):
    bagian = ambil_kondisi(tabel, "acak")
    daftar_n = list(bagian["n"])
    waktu_iteratif = list(bagian["iteratif_ms"])
    waktu_rekursif = list(bagian["rekursif_ms"])

    teori = kurva_nlogn(daftar_n, waktu_rekursif[-1], daftar_n[-1])

    fig, kotak = plt.subplots(figsize=(8, 4.5))
    kotak.plot(daftar_n, waktu_iteratif, marker="o", label="Iteratif (bottom-up)")
    kotak.plot(daftar_n, waktu_rekursif, marker="s", label="Rekursif (top-down)")
    kotak.plot(daftar_n, teori, linestyle="--", color="gray", label="Teori c·n log n")
    kotak.set_title("Data diacak vs kurva teori O(n log n)")
    kotak.set_xlabel("Jumlah data (n)")
    kotak.set_ylabel("Running time (ms)")
    kotak.grid(alpha=0.3)
    kotak.legend()
    fig.tight_layout()
    fig.savefig(FOLDER_HASIL / "grafik_nlogn.png", dpi=150)


def main():
    FOLDER_HASIL.mkdir(exist_ok=True)

    # 1. ambil data close price AAPL
    harga = load_close_prices()
    print("Jumlah data:", len(harga), "| ulang:", ULANG, "kali\n")

    # 2. jalankan eksperimen, hasilnya dijadikan tabel
    hasil = jalankan_eksperimen(harga, DAFTAR_N, KONDISI, ulang=ULANG)
    tabel = pd.DataFrame(hasil)

    # 3. simpan dan tampilkan tabel
    tabel.to_csv(FOLDER_HASIL / "hasil_eksperimen.csv", index=False)
    tampilkan_tabel(tabel)

    # 4. buat dua grafik untuk laporan
    buat_grafik_perbandingan(tabel)
    buat_grafik_teori(tabel)

    print("Selesai. Tabel dan grafik tersimpan di folder results/")

main()