# kalkulator.py - Kalkulator interaktif


def tampilkan_menu():
    print()
    print("=== KALKULATOR INTERAKTIF ===")
    print("0. Keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Terima kasih, sampai jumpa!")
            break
        else:
            print("Pilihan tidak tersedia, coba lagi.")


if __name__ == "__main__":
    main()
