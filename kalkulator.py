# kalkulator.py - Kalkulator interaktif


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def tampilkan_menu():
    print()
    print("=== KALKULATOR INTERAKTIF ===")
    print("1. Tambah")
    print("2. Kurang")
    print("0. Keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Terima kasih, sampai jumpa!")
            break
        elif pilihan == "1":
            a = float(input("Angka pertama: "))
            b = float(input("Angka kedua: "))
            print(f"{a} + {b} = {tambah(a, b)}")
        elif pilihan == "2":
            a = float(input("Angka pertama: "))
            b = float(input("Angka kedua: "))
            print(f"{a} - {b} = {kurang(a, b)}")
        else:
            print("Pilihan tidak tersedia, coba lagi.")


if __name__ == "__main__":
    main()
