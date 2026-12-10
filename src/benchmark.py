import gc
import math
import random
import time

from src.merge_sort import mergeSortIteratif, mergeSortRekursif

KONDISI = ["asli", "acak", "terbalik"]


#menjalankan merge sort sesuai nama algoritma yang dipilih
def urutkan(nama_algoritma, arr, key):
    if nama_algoritma == "Iteratif":
        mergeSortIteratif(arr, key)
    elif nama_algoritma == "Rekursif":
        mergeSortRekursif(arr, key)
    else:
        raise ValueError(f"Algoritma tidak dikenal: {nama_algoritma}")


#menyusun ulang data sesuai kondisi awal yang diuji
def siapkan_data(data, kondisi):
    data_baru = list(data)

    if kondisi == "asli":
        pass                                   
    elif kondisi == "acak":
        random.Random(42).shuffle(data_baru)  
    elif kondisi == "terbalik":
        data_baru.reverse()
    else:
        raise ValueError(f"Kondisi tidak dikenal: {kondisi}")

    return data_baru


#mengukur rata-rata waktu sorting (dalam milidetik)
def ukur_waktu(nama_algoritma, data, key=lambda x: x, ulang=5):
    jawaban_benar = sorted(data, key=key)
    total_detik = 0

    for _ in range(ulang):
        arr = list(data)          

        gc.disable() 
        mulai = time.perf_counter()       
        urutkan(nama_algoritma, arr, key)
        selesai = time.perf_counter()
        gc.enable()

        if arr != jawaban_benar:
            raise AssertionError(f"Hasil {nama_algoritma} salah untuk n = {len(data)}")

        total_detik += selesai - mulai

    rata_rata_detik = total_detik / ulang
    return rata_rata_detik * 1000


#mmbandingkan iteratif dan rekursif untuk setiap kondisi dan setiap n
def jalankan_eksperimen(data, daftar_n, daftar_kondisi=KONDISI, key=lambda x: x, ulang=5):
    hasil = []

    for kondisi in daftar_kondisi:
        data_kondisi = siapkan_data(data, kondisi)

        for n in daftar_n:
            sampel = data_kondisi[:n]
            waktu_iteratif = ukur_waktu("Iteratif", sampel, key, ulang)
            waktu_rekursif = ukur_waktu("Rekursif", sampel, key, ulang)

            if waktu_iteratif < waktu_rekursif:
                pemenang = "Iteratif"
            else:
                pemenang = "Rekursif"

            hasil.append({
                "kondisi": kondisi,
                "n": len(sampel),
                "iteratif_ms": round(waktu_iteratif, 4),
                "rekursif_ms": round(waktu_rekursif, 4),
                "selisih_ms": round(waktu_rekursif - waktu_iteratif, 4),
                "lebih_cepat": pemenang,
            })

    return hasil


#membuat garis teori c * n log2(n) sebagai pembanding di grafik
def kurva_nlogn(daftar_n, waktu_acuan, n_acuan):
    c = waktu_acuan / (n_acuan * math.log2(n_acuan))

    kurva = []
    for n in daftar_n:
        kurva.append(c * n * math.log2(n))
    return kurva