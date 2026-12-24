# Membaca lima draf yang diperluas

**22 Desember 2026 · Edisi Pertama · TINJAU**  
Dasar perbandingan adalah salinan yang memuat Bab 1, 2, 4, 10 dan 11 setelah Bab 11 ditambahkan ke Astra 06. Angka berikut berlaku untuk draf Markdown aktif. PDF di arsip hanya memuat bahan lama.

| Bab | Subbab | Kata uraian sebelumnya | Sekarang | Tambahan | Gambar sekarang | Soal berkunci |
|---|---:|---:|---:|---:|---:|---:|
| 1 • Sistem dan pengukuran | 7 | 6.660 | 8.277 | 1.617 | 5 | 58 |
| 2 • Gas ideal | 7 | 4.824 | 7.185 | 2.361 | 5 | 45 |
| 4 • Gas nyata | 9 | 6.401 | 9.430 | 3.029 | 7 | 81 |
| 10 • Kesetimbangan fase | 8 | 11.042 | 12.769 | 1.727 | 12 | 87 |
| 11 • Campuran | 9 | 9.599 | 11.448 | 1.849 | 14 | 93 |
| **Jumlah** | **40** | **38.526** | **49.109** | **10.583** | **43** | **364** |

Seluruh subbab bertambah. Median berubah dari sekitar 840 menjadi 1.088 kata. Sebelumnya 15 subbab memiliki kurang dari 700 kata menurut hitungan ini. Sekarang yang terpendek sekitar 808. Pembahasan kasus di tengah uraian tidak diberi nomor Contoh baru. Masih ada 84 contoh bernomor dan 50 pembahasan pilihan dalam rangkaian lima bab.

**Cara menghitung.** Cek cek-07/subbab.csv untuk tiap subbab. Perbandingan menghitung deret huruf dalam bagian bernomor utama dari berkas a–y. Rumus bertanda dolar, baris judul, tabel, keterangan gambar, penanda kotak, baris judul contoh dan kuis, pembuka umum serta akhir bab tidak dihitung. Kata dalam kotak penjelas dan uraian contoh turut terhitung. Angka ini adalah perkiraan volume penjelasan. Gerbang dan periksa menggunakan batas teks lain sehingga hasilnya berbeda.

## Lima tempat untuk mulai membaca

- Di **1.7**, coba putuskan koreksi alat hanya dari satu baris tabel sebelum membaca dua baris berikut. Gambar 1.5 memperlihatkan perbedaan kesalahan tetap dan kesalahan skala.
- Di **2.2**, ikuti dua grafik Gambar 2.3 pada 360 K. Coba baca balik keadaan 378 K. Di **2.1**, periksa apakah ruang yang tidak terlihat bisa menjelaskan arah penyimpangan yang teramati.
- Di **4.3**, baca energi dan gaya pada satu posisi yang sama di Gambar 4.3. Lanjut ke **4.8** untuk membandingkan dua persamaan terhadap acuan pada tiga suhu.
- Di **10.2**, ikuti tetes terakhir saat piston bergerak. Lihat **10.5** untuk keadaan yang berimpit pada peta dan **10.6** untuk membedakan dua penyebab meniskus menghilang. Gambar 10.12 memperlihatkan dua puncak dengan luas sama.
- Di **11.3, 11.5 dan 11.6**, ikuti model yang sama dari penambahan sangat kecil ke satu mol penuh. Di **11.4**, jejak zat di dua wadah menjelaskan acuan energi. Di **11.9**, Gambar 11.14 menunjukkan pembalikan arah perpindahan ion.

## Pemeriksaan dan tindak lanjut

1. Lima gerbang struktur lulus. Berkas soal menghasilkan akhir bab yang sinkron. Rujukan dan urutan 43 gambar telah diperiksa. Untuk Gambar 2.3 lama gunakan 2.4 dan untuk 2.4 lama gunakan 2.5. Gambar 4.3–4.6 lama bergeser menjadi 4.4–4.7.
2. Alat perhitungan bawaan untuk kelima bab dan soal dijalankan ulang, termasuk acuan Bab 4. Log di cek-07/ memuat hasil perhitungan, bukan jaminan kebenaran seluruh kunci. Nilai False pada S33 suhu 330 K di Bab 4 berarti bagian kurva yang naik sudah hilang, sesuai dengan kunci.
3. Alat uji_pendalaman07.py memeriksa 58 keluaran numerik terpilih. Tabel tiga suhu diperiksa lagi lewat uji_CO2_07.py. Generator lima grafik baru berada di alat/gambar/pendalaman07.py. Gambar diperiksa pada pratinjau bersama. Tata letak PDF baru belum diuji.
4. Asal data tambahan dan bacaan pembanding ada di sumber/ASTRA-07.md. Verifikasi sumber primer yang tertunda, pemeriksaan independen atas uraian dan kunci, serta uji pembaca tetap diperlukan. Lihat serah tiap bab sebelum menandai tuntas.
5. **Bab 3** menjadi tugas berikut. Kartu berisi rancangan rinci 3.1–3.8 dan catatan serah berisi usulan pembuka. Naskah baru Bab 3 belum dimasukkan dalam hitungan.
