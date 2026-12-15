"""Penghitung kata, karakter, dan kalimat dari teks.

Jalankan: python penghitung_kata.py
Lalu ketik atau tempel teks, dan akhiri dengan baris kosong.
"""

import re


def hitung_teks(teks):
    kata = teks.split()
    karakter = len(teks)
    karakter_tanpa_spasi = len(teks.replace(" ", "").replace("\n", ""))
    kalimat = [bagian for bagian in re.split(r"[.!?]+", teks) if bagian.strip()]
    paragraf = [bagian for bagian in teks.split("\n\n") if bagian.strip()]
    return {
        "kata": len(kata),
        "karakter": karakter,
        "karakter_tanpa_spasi": karakter_tanpa_spasi,
        "kalimat": len(kalimat),
        "paragraf": len(paragraf),
    }


def main():
    print("Penghitung Kata")
    print("Ketik atau tempel teks kamu. Akhiri dengan baris kosong (Enter dua kali).")
    baris = []
    while True:
        try:
            baris_baru = input()
        except EOFError:
            break
        if baris_baru == "" and baris:
            break
        baris.append(baris_baru)

    teks = "\n".join(baris).strip()
    if not teks:
        print("Tidak ada teks yang dimasukkan.")
        return

    hasil = hitung_teks(teks)
    print()
    print("Hasil hitungan:")
    print(f"- Kata                 : {hasil['kata']}")
    print(f"- Karakter             : {hasil['karakter']}")
    print(f"- Karakter tanpa spasi : {hasil['karakter_tanpa_spasi']}")
    print(f"- Kalimat              : {hasil['kalimat']}")
    print(f"- Paragraf             : {hasil['paragraf']}")


if __name__ == "__main__":
    main()
