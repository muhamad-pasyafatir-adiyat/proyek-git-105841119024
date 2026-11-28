# Kalkulator Interaktif

Kalkulator interaktif berbasis menu di terminal yang ditulis dengan Python.
Pengguna memilih operasi (tambah, kurang, kali, bagi) lalu memasukkan angka.
Program memvalidasi input dan menyimpan riwayat perhitungan. Proyek ini
dikembangkan dengan alur GitHub Flow sebagai proyek akhir Praktikum Git & GitHub.

## Cara Menjalankan

Pastikan Python 3 sudah terpasang, lalu jalankan:

    python3 kalkulator.py

## Panduan Penggunaan

Setelah program dijalankan, menu berikut tampil berulang sampai Anda memilih 0:

| Menu | Fungsi |
|------|--------|
| 1 | Penjumlahan dua angka |
| 2 | Pengurangan dua angka |
| 3 | Perkalian dua angka |
| 4 | Pembagian dua angka (jika pembagi 0, tampil "Error: pembagian dengan nol") |
| 5 | Menampilkan riwayat perhitungan selama program berjalan |
| 0 | Keluar dari program |

Input selain angka, serta `nan` dan `inf`, ditolak dan Anda diminta memasukkan ulang.

Contoh penggunaan:

    === KALKULATOR INTERAKTIF ===
    ...
    Pilih menu: 1
    Angka pertama: 2
    Angka kedua: 3
    2.0 + 3.0 = 5.0
    Pilih menu: 5
    --- Riwayat Perhitungan ---
    1. 2.0 + 3.0 = 5.0
    Pilih menu: 0
    Terima kasih, sampai jumpa!

## Penulis

- Nama: Muhamad Pasyafatir Adiyat
- NIM: 105841119024
- Program Studi Informatika, Universitas Muhammadiyah Makassar
