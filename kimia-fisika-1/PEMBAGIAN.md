# Kimia Fisika 1 (Edisi Pertama, susun ulang 18 bab): pembagian kerja tiga akun ChatGPT

Dibuat 22 Desember 2026 dari *Rancangan Kimia Fisika 1 Rev04*. Naskah lama 15 bab tetap utuh di `termodinamika-kimia/`, dan susunan barunya dibangun di folder ini.

**Keputusan Septian (22 Desember 2026): labelnya tetap Edisi Pertama, dan pekerjaannya adalah menyusun ulang dengan sempurna.** Tulisan "edisi kedua" di `RANCANGAN-Rev04.txt` tidak berlaku lagi, sedangkan urutan bab dan perbaikannya tetap dipakai. Isi lama dipindahkan dan disambungkan. Tulisan baru hanya untuk subbab yang belum punya bahan, sambungan, dan perbaikan di kartu.

## Yang sudah disiapkan
Lima belas bab lama (134 subbab) sudah dipecah otomatis menjadi bahan untuk 18 bab baru, lengkap dengan contoh, soal, kunci, pembahasan, dan gambarnya. Setiap bab baru punya satu kartu tugas. Tidak ada akun yang perlu membaca buku lama atau rancangan utuh.

## Pembagian

| Akun | Bab baru | Tema | Tugas tambahan |
|---|---|---|---|
| 1 | 1–6 | pengukuran, gas, energi, termokimia | menetapkan pola di Bab 1 |
| 2 | 7–9 | entropi dan energi bebas | Lampiran C: cek data termodinamika ke sumber |
| 3 | 13–18 | larutan nyata, diagram fase, kesetimbangan, sel, statistik, permukaan | Lampiran A: alat matematika |
| Claude | 10–12, lalu semua | menulis fase, potensial kimia, dan larutan ideal; memeriksa hitungan, menyatukan, menyunting sambungan, indeks, desain, cetak | Lampiran B, D, E |

Bab 1–3 dan 13 bahan lamanya paling sedikit (sekitar 2200–2900 kata), jadi di sanalah sebagian besar pengisian celah terjadi. Bab lain sudah punya sekitar 5800–9100 kata dan terutama perlu ditata, disambungkan, dan diperiksa.

## Urutan
1. **Putaran 1, pola.** Akun 1 mengerjakan Bab 1 sampai utuh. Pada saat yang sama Akun 2 mengecek Lampiran C dan Akun 3 menulis Lampiran A. Ketiganya tidak saling menunggu.
2. **Pemeriksaan pola.** Bab 1 dikirim ke Claude, diperbaiki, lalu dibaca Septian. Setelah disetujui, Bab 1 menjadi patokan di Induk berikutnya.
3. **Putaran 2.** Akun 1 Bab 2–3, Akun 2 Bab 7–8, Akun 3 Bab 13–14. Hasil digabung dan diperiksa.
4. **Putaran 3.** Akun 1 Bab 4–5, Akun 2 Bab 9, Akun 3 Bab 15–16.
5. **Putaran 4.** Akun 1 Bab 6, Akun 3 Bab 17–18.
6. **Penutup oleh Claude.** Baca berurutan 1–18, cek peta migrasi, lampiran, indeks, desain, dan cetak.

## Sistem kerja
- **Satu Induk yang sama untuk semua akun.** Isinya aturan, rancangan, standar, seluruh bahan, dan naskah terbaru. Chat baru memahami konteksnya dari `LANJUT.md` dan `ATURAN.md`.
- **Yang dibaca hanya yang diperlukan.** Aturan dan standar dibaca utuh, sedangkan bahan cukup untuk satu bab.
- **Dua chat per bab.** Chat pertama menulis materi. Chat kedua, yang masih segar, menguji ulang dan menulis akhir bab.
- **Bab dinyatakan selesai oleh `alat/gerbang.py`,** bukan oleh perasaan penulisnya. Setiap butir lama dilacak di `kerja/babNN.csv`.
- **Sesudah lolos gerbang, Claude tetap membaca,** menghitung ulang, dan melihat gambarnya. Gerbang hanya memeriksa kelengkapan bentuk.
- **Per bab cukup simpan progres** (permintaan Septian, 22 Desember 2026). Jangan membuat atau mengirim PDF setiap satu bab selesai. PDF buku dibuat sekali, sesudah 18 bab dan lampirannya lengkap. `alat/pratinjau.py` hanya untuk pemeriksaan tata letak oleh Claude.
- Kecepatan tidak dijadikan ukuran. Bab yang selesai cepat tetapi belum lolos harus dilanjutkan.

## Alat untuk Claude
- `alat/paket.py <folder> <versi>` membuat Induk baru dan `DASAR.json`.
- `alat/terima.py <akun> <hasil.zip> [--terapkan]` menolak berkas di luar wilayah akun, lalu menyalin. Baca skrip `.py` yang masuk sebelum dijalankan.
- `alat/inventaris.py` membuat `kerja/` (tidak menimpa). `alat/siapkan.py` memecah naskah lama; menjalankannya lagi menulis ulang `bahan/`, `kartu/`, dan peta.
- Sesudah satu bab diterima: isi `PETA-MIGRASI.csv`, perbarui `LANJUT.md`, buat Induk berikutnya.
