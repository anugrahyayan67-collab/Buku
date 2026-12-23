# Bab 8 · Menghitung entropi dan membaca data

**23 Desember 2026 · Selesai ditulis dan diuji mandiri.** Dikerjakan Claude atas penugasan langsung Septian.

## Hasil membaca

| Sumber | Status |
|---|---|
| bahan/bab08 (isi, akhir, soal) dan kartu | Dibaca utuh |
| bahan/bab07 bagian 5.6–5.8 | Dibaca, untuk sambungan |
| ATURAN, KESEPAKATAN, ASTRA-08 | Dibaca utuh |
| RANCANGAN-ASTRA-05 | Bagian Bab 8, 9, dan 10 |
| Bab 1–4 Astra 11 | Dibaca utuh pada hari yang sama, sebagai contoh alur dan kedalaman |
| Bab 10 | Bagian yang memakai hasil Bab 8 (10.1, 10.4, 10.8) |

Keputusan dari rancangan yang tidak terlihat di kartu: tabel kapasitas kalor pendek dengan satu transisi fase. Diterapkan dengan data belerang (Contoh 8.23 dan 8.25).

## Alur

Dua mahasiswa memuaikan argon dari keadaan yang sama ke keadaan yang sama, tetapi menulis perubahan entropi yang berbeda. Penyebabnya diperbaiki di 8.1 dan pembagian tugas antara lintasan hitung dan kalor sebenarnya dipakai sampai 8.8. Argon kembali di 8.2, 8.3, 8.6, dan penutup. Bab berakhir pada besaran yang akan diberi nama di Bab 9.

## Isi

8 subbab, 59 contoh, 23 gambar, 13 persamaan bernomor, 119 soal berkunci, 18 pembahasan, 32 pertanyaan konsep dengan alasan jawabannya. Semua 203 butir lama mempunyai status di kerja/bab08.csv.

## Pendalaman tahap kedua

Dikerjakan pada hari yang sama atas permintaan Septian supaya setara dengan Bab 9. PANDUAN-SEPTIAN dan ASTRA-08 dibaca utuh sebelumnya. Yang ditambahkan: pemuaian bertahap, regulator, udara yang naik, letak piston sebagai puncak entropi, ongkos memurnikan, isotop neon, penghitungan susunan, pulsa berulang, taksiran suhu tengah, dua tungku, puncak kapasitas kalor, es kering, Trouton pada volume gas yang sama, entropi peleburan, uji hukum *T*³, elektron pada logam, suhu Debye, isotop klorin, cairan yang mengejar kristal, garam gadolinium, massa atom dan entropi, deret alkana, CO dari grafit, PbSO₄, pengaruh tekanan pada amonia, ozon, dan reaksi di dalam termos.

## Koreksi terhadap naskah lama

- Kunci soal van der Waals untuk CO₂ dari 0,100 ke 1,00 L mol⁻¹ tertulis 21,0. Nilai yang benar 23,4 J K⁻¹ mol⁻¹.
- Entropi argon dulu dijumlahkan dengan model Debye dan meleset 5%. Sekarang dihitung mundur dari nilai tabel dan data acuan, sehingga menjadi ramalan yang dapat diuji.
- Entropi penguapan metana yang rendah kini dijelaskan lewat volume molar gas pada titik didihnya.
- Data reaksi memakai CODATA. Lihat sumber/bab08.md.

## Pemeriksaan

alat/hitung_bab08.py menghitung semua angka contoh dan alat/hitung_soal08.py menghitung kunci. Gambar dilihat satu per satu. gerbang.py dan periksa.py dijalankan. Pembacaan ulang dilakukan oleh penulis yang sama. Telaah independen dan uji pembaca belum ada.
