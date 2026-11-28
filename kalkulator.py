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


def tampilkan_menu():
    print()
    print("=== KALKULATOR INTERAKTIF ===")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    print("0. Keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Terima kasih, sampai jumpa!")
            break
        elif pilihan == "1":
            a = minta_angka("Angka pertama: ")
            b = minta_angka("Angka kedua: ")
            print(f"{a} + {b} = {tambah(a, b)}")
        elif pilihan == "2":
            a = minta_angka("Angka pertama: ")
            b = minta_angka("Angka kedua: ")
            print(f"{a} - {b} = {kurang(a, b)}")
        elif pilihan == "3":
            a = minta_angka("Angka pertama: ")
            b = minta_angka("Angka kedua: ")
            print(f"{a} x {b} = {kali(a, b)}")
        elif pilihan == "4":
            a = minta_angka("Angka pertama: ")
            b = minta_angka("Angka kedua: ")
            hasil = bagi(a, b)
            if isinstance(hasil, str):
                print(hasil)
            else:
                print(f"{a} : {b} = {hasil}")
        else:
            print("Pilihan tidak tersedia, coba lagi.")


if __name__ == "__main__":
    main()
