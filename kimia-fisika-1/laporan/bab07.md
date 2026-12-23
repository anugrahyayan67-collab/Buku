# Bab 7 · Arah proses dan entropi

**23 Desember 2026 · Selesai ditulis dan diuji mandiri.** Dikerjakan Claude atas penugasan langsung Septian.

## Hasil membaca

| Sumber | Status |
|---|---|
| bahan/bab07 (isi, akhir, soal) dan kartu | Dibaca utuh |
| ATURAN, KESEPAKATAN, ASTRA-08 | Dibaca utuh |
| RANCANGAN-ASTRA-05 | Bagian Bab 5 sampai 7 |
| Bab 8 dan serah/bab08.md | Dibaca utuh, untuk pembagian isi |
| Sumber sejarah | Bagian yang tercatat di sumber/bab07.md |

Keputusan: subbab 7.8 tentang entropi yang dihasilkan ditulis baru. Pemuaian tak reversibel, pencampuran, aturan Trouton, dan entropi residu diserahkan kepada Bab 8.

## Alur

Dua balok tembaga 400 K dan 300 K disentuhkan di dalam kotak terisolasi, lalu filmnya diputar mundur. Hukum pertama tidak dapat membedakan kedua film (7.1). Entropi kedua balok dihitung di 7.6, tandanya dibaca di 7.7, kerja yang hilang ditemukan di 7.8, dan peluang film mundur dihitung di 7.9. Celah suhu 20 K pada Contoh 7.18 kembali di Contoh 7.44 dengan kerugian 192 J yang sama, dihitung dengan cara lain.

## Isi

9 subbab, 56 contoh, 21 gambar, 16 persamaan bernomor, 116 soal berkunci, 17 pembahasan, dan 31 pertanyaan konsep dengan alasan jawabannya. Naskah lama memuat 18 contoh, 7 gambar, dan 81 soal. Semua 232 butir lama mempunyai status di kerja/bab07.csv.

## Pendalaman tahap kedua

Dikerjakan pada hari yang sama atas permintaan Septian supaya kedalamannya setara dengan Bab 9. PANDUAN-SEPTIAN dibaca utuh sebelum menulis. Cara menyambung penalaran pada lampiran 4.12 dipakai di Contoh 7.3, yang mempertahankan satu ruangan dan mengubah hanya suhu permukaannya.

Yang ditambahkan: arah yang berbalik bersama keadaan, mesin bertingkat dan listrik bersama kalor, burung minum, siklus persegi, siklus Stirling, mesin mundur, daya terbesar, jalan ketiga dari A ke C, suhu rata-rata pemasukan kalor, kerja pengaduk, tubuh, rangkaian bak, audit AC, tiga balok, balok beratom seratus, goyahan, asal faktor Boltzmann, bentuk butana, dan setan Maxwell.

## Koreksi terhadap naskah lama

- Kenaikan batas efisiensi dari 800 K ke 1 400 K dengan reservoir dingin 300 K adalah 16 poin persen, bukan 15.
- Kolom entropi pada tabel siklus Carnot ditunda sampai entropi didefinisikan.
- Data mesin nyata diganti dengan satu tabel yang asalnya dapat dilacak.

## Pemeriksaan

alat/hitung_bab07.py menghitung angka contoh dan alat/hitung_soal07.py menghitung kunci. Gambar dilihat satu per satu. gerbang.py dan periksa.py dijalankan. Pembacaan ulang dilakukan oleh penulis yang sama. Telaah independen dan uji pembaca belum ada.
