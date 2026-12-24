**Astra 07 · TINJAU.** Angka dan nomor gambar terbaru tersedia di laporan/ASTRA-07.md, log di laporan/cek-07/. Acuan komposisi dan potensial kimia, model yang berlanjut dari garis singgung ke Euler dan Gibbs–Duhem, fugasitas, kalor, arah perpindahan ion.

## Laporan terdahulu

# Laporan Bab 11 · Potensial kimia dan komposisi

Astra 06, Claude, 22 Desember 2026. Status **TINJAU**.

## Hasil membaca

| Sumber | Status |
|---|---|
| `standar/PANDUAN-SEPTIAN.md` dengan kedua lampiran | dibaca utuh (salinan Markdown) |
| `standar/ASTRA-06.md`, gaya bahasa, narasi, cara mengajar, visual, audit | dibaca utuh |
| `RANCANGAN-Rev04.txt` | dibaca utuh |
| `RANCANGAN-ASTRA-05.md` | dibaca Bab 1–6 dan 10–13; Bab 7–9 dan 14–18 tidak dibaca utuh. PDF-nya lewat teks, sebagian |
| Bahan lama Bab 11: isi, akhir, soal | dibaca utuh; ketujuh gambarnya dilihat |
| Bab 1 Astra 06 | 1.1, 1.3, sebagian 1.4 dan 1.7; bagian lain belum |
| Bab 10 | bagian yang disambung (10.2, 10.8, penutup) |
| Bab 9 dan Bab 12 | hanya kartu dan rancangan |
| Dua buku ajar pembanding | tidak tersedia di ruang kerja. Cakupan dibandingkan dari ingatan terhadap susunan umum, jadi langkah ini belum terpenuhi |

**Keputusan dari rancangan yang tidak terlihat di kartu.** Rancangan Astra 05 meminta dua bejana berkomposisi berbeda sebagai pembuka dan satu set angka yang sengaja tidak konsisten. Penerapannya di pembuka, Gambar 11.1, dan Contoh 11.13.

**Penerapan contoh 4.12.** Versi B menunjukkan sampai di mana sebuah kesimpulan berlaku. Di 11.2, hasil penambahan 2 mol etanol diperiksa lebih dahulu sebagai rata-rata sepanjang perubahan komposisi. Baru sesudah itu tambahannya diperkecil dan kemiringan diperkenalkan.

## Keputusan isi
- Titik potong garis singgung diturunkan langsung dari penambahan sedikit zat (11.3), sebelum Euler dan Gibbs–Duhem. Penurunan lama lewat Gibbs–Duhem menjadi pembahasan soal.
- Kesulitan pembaca yang ditangani: kemiringan pada sumbu mol disamakan dengan kemiringan pada sumbu fraksi mol (11.3), rata-rata disamakan dengan potensial kimia (Contoh 11.8), nilai *Z* yang dekat satu disamakan dengan gas ideal (Contoh 11.21), dan kalor integral disamakan dengan diferensial (11.8).
- Uji perubahan syarat: menambah semua komponen dibandingkan dengan menambah satu (Otak-atik 11.2, sesuai kartu).
- Contoh kalor asam sulfat dibatasi sebagai penjelasan sebab, tanpa petunjuk operasional.

## Koreksi terhadap naskah lama
1. Kurva volume etanol–air lama tidak memuat nilai terendah etanol dan nilai tertinggi air di dekat x = 0,06, padahal sebuah soal menanyakannya. Kini dihitung dari tabel massa jenis. Campuran 50 + 50 mL menjadi 96,5 cm³, semula 97,5.
2. MgSO₄ −7,4 menggantikan −1,4 cm³/mol.
3. Van der Waals memberi φ N₂ 0,93 pada 200 bar, sedangkan acuannya 1,01. Gambar lama menyajikan modelnya tanpa pembanding. φ CO₂ pada 45 bar menjadi 0,79 dari 0,81.
4. Kenaikan suhu pengenceran 10 mL asam sulfat menjadi 27 K. Nilai lama 37 K adalah batas atas dari pengenceran tak hingga.

## Yang diperiksa
Uji ulang mandiri. Angka contoh dari `alat/hitung_bab11.py`, kunci dari `alat/hitung_soal11.py`. Ketiga belas gambar dilihat, kemudian tata letak materi dilihat sampai subbab 11.9 bagian sentrifugasi. Penghalusan kurva volume menyisakan simpangan paling besar 0,003 cm³/mol terhadap tabel.

## Yang masih terbuka
1. Data yang bertanda belum terverifikasi atau ringkasan di `sumber/bab11.md`, terutama tabel asal etanol–air, kalor asam sulfat, dan iodin 85.
2. Kunci belum dikerjakan ulang oleh orang yang belum melihat jawabannya. Kunci konsep hanya dibaca penulis.
3. Rujukan ke 9.2, 9.3, 9.4, 9.6, 9.8, 9.9, 8.3, 12.2, 13, 14.1, dan 18.1 dicek setelah bab itu ada.
4. Perbandingan cakupan dengan dua buku ajar.
5. Belum ada uji dengan pembaca.

**Untuk Bab 12.** Soal tekanan osmotik sukrosa 0,10 mol/L dipindahkan ke 12.7. Bentuk μ zat terlarut encer sudah dipakai sekali di 11.9 dengan janji penjelasan di Bab 12 dan 13.
