# Kimia Fisika 1 (Edisi Pertama, susun ulang 18 bab): pembagian kerja tiga akun ChatGPT

Dibuat 22 Desember 2026 dari *Rancangan Kimia Fisika 1 Rev04*. Naskah lama 15 bab tetap utuh di `termodinamika-kimia/`, dan susunan barunya dibangun di folder ini.

**Keputusan Septian (22 Desember 2026): labelnya tetap Edisi Pertama, dan pekerjaannya adalah menyusun ulang dengan sempurna.** Tulisan "edisi kedua" di `RANCANGAN-Rev04.txt` tidak berlaku lagi, sedangkan urutan bab dan perbaikannya tetap dipakai. Isi lama dipindahkan dan disambungkan. Tulisan baru hanya untuk subbab yang belum punya bahan, sambungan, dan perbaikan di kartu.

## Yang sudah disiapkan
Lima belas bab lama (134 subbab) sudah dipecah otomatis menjadi bahan untuk 18 bab baru, lengkap dengan contoh, soal, kunci, pembahasan, dan gambarnya. Setiap bab baru punya satu kartu tugas. Tidak ada akun yang perlu membaca buku lama atau rancangan utuh.

## Pembagian

| Akun | Bab baru | Tema | Tugas tambahan |
|---|---|---|---|
| 1 | 1–6 | pengukuran, gas, energi, termokimia | menetapkan pola di Bab 1 |
| 2 | 7–12 | entropi, energi bebas, fase, potensial kimia, larutan ideal | Lampiran C: cek data termodinamika ke sumber |
| 3 | 13–18 | larutan nyata, diagram fase, kesetimbangan, sel, statistik, permukaan | Lampiran A: alat matematika |
| Claude | semua | memeriksa hitungan, menyatukan, menyunting sambungan, indeks, desain, cetak | Lampiran B, D, E |

Bab 1–3 dan 13 bahan lamanya paling sedikit (sekitar 2200–2900 kata), jadi di sanalah sebagian besar pengisian celah terjadi. Bab lain sudah punya sekitar 5800–9100 kata dan terutama perlu ditata, disambungkan, dan diperiksa.

## Urutan
1. **Putaran 1, pola.** Akun 1 mengerjakan Bab 1 sampai utuh. Pada saat yang sama Akun 2 mengecek Lampiran C dan Akun 3 menulis Lampiran A. Ketiganya tidak saling menunggu.
2. **Pemeriksaan pola.** Bab 1 dikirim ke Claude, diperbaiki, lalu dibaca Septian. Setelah disetujui, Bab 1 ikut di semua paket sebagai contoh jadi.
3. **Putaran 2.** Akun 1 Bab 2–3, Akun 2 Bab 7–8, Akun 3 Bab 13–14. Hasil digabung dan diperiksa.
4. **Putaran 3.** Akun 1 Bab 4–5, Akun 2 Bab 9–10, Akun 3 Bab 15–16.
5. **Putaran 4.** Akun 1 Bab 6, Akun 2 Bab 11–12, Akun 3 Bab 17–18.
6. **Penutup oleh Claude.** Baca berurutan 1–18, cek peta migrasi, lampiran, indeks, desain, dan cetak.

## Supaya hemat tanpa menurunkan mutu
- **Dua chat per bab.** Chat pertama menulis materi, contoh, dan gambar. Chat kedua, yang masih segar, menulis akhir bab dan menguji ulang semua contoh. Chat pendek lebih murah, dan pemeriksanya tidak terpengaruh oleh penulisnya.
- **Menyusun ulang, tidak menulis ulang.** Penjelasan, hitungan, soal, dan gambar yang sudah benar dipindahkan. Batasnya tertulis di `BACA-DULU.md`.
- **Paket hanya berisi milik akun itu,** dan yang dikirim balik hanya berkas baru atau berubah.
- **Kesepakatan simbol dan istilah ditetapkan sekali** di `KESEPAKATAN.md`, sehingga tidak perlu diselaraskan belakangan.
- **Tanpa subagen.** Pencarian web hanya untuk data ukur dan sejarah.

Yang tidak dihemat: membaca bahan bab sampai habis, menghitung ulang setiap angka, melihat setiap gambar, dan membaca bab jadi dari awal sampai akhir.

## Alat
- `alat/siapkan.py` memecah naskah lama (sudah dijalankan; menjalankannya lagi menulis ulang `bahan/`, `kartu/`, dan peta).
- `alat/paket.py <folder>` membuat ZIP tiap akun dari keadaan terbaru.
- `alat/terima.py <akun> <hasil.zip> [--terapkan]` memeriksa hasil, menolak berkas di luar wilayah, lalu menyalin ke naskah. Baca skrip `.py` yang masuk sebelum dijalankan.
- `alat/soal.py babNN` menyusun akhir bab. `alat/periksa.py N` memeriksa rujukan dan kelengkapan.
- Sesudah satu bab diterima, isi kolom status dan lokasi akhir di `PETA-MIGRASI.csv`.
