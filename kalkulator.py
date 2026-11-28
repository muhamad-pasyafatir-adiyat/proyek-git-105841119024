# kalkulator.py - Kalkulator interaktif
import math


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        return "Error: pembagian dengan nol"
    return a / b


def minta_angka(pesan):
    while True:
        teks = input(pesan).strip()
        try:
            angka = float(teks)
        except ValueError:
            print("Input harus berupa angka, coba lagi.")
            continue
        if not math.isfinite(angka):
            print("Angka tidak boleh nan atau inf, coba lagi.")
            continue
        return angka


def hitung(simbol, fungsi, riwayat):
    a = minta_angka("Angka pertama: ")
    b = minta_angka("Angka kedua: ")
    hasil = fungsi(a, b)
    if isinstance(hasil, str):
        print(hasil)
        return
    baris = f"{a} {simbol} {b} = {hasil}"
    print(baris)
    riwayat.append(baris)


def tampilkan_riwayat(riwayat):
    if not riwayat:
        print("Belum ada perhitungan.")
        return
    print("--- Riwayat Perhitungan ---")
    for nomor, baris in enumerate(riwayat, start=1):
        print(f"{nomor}. {baris}")


def tampilkan_menu():
    print()
    print("=== KALKULATOR INTERAKTIF ===")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    print("5. Lihat riwayat")
    print("0. Keluar")


def main():
    riwayat = []
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Terima kasih, sampai jumpa!")
            break
        elif pilihan == "1":
            hitung("+", tambah, riwayat)
        elif pilihan == "2":
            hitung("-", kurang, riwayat)
        elif pilihan == "3":
            hitung("x", kali, riwayat)
        elif pilihan == "4":
            hitung(":", bagi, riwayat)
        elif pilihan == "5":
            tampilkan_riwayat(riwayat)
        else:
            print("Pilihan tidak tersedia, coba lagi.")


if __name__ == "__main__":
    main()
