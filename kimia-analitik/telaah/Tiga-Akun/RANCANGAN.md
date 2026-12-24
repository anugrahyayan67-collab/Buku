# Pendalaman Bab 5–18 dengan tiga akun ChatGPT

Dibuat 22 Desember 2026. Menggantikan pola lama "setiap akun mengirim balik proyek lengkap".

## Keadaan awal
Kalimat Bab 1–18 sudah dipoles dan angka contoh Bab 5–18 sudah dihitung ulang. Bab 1–4 sudah ditelaah mendalam. Jadi putaran ini **bukan** menulis atau memoles dari nol. Yang dicari adalah isi yang masih dangkal, syarat berlaku yang belum disebut, gambar yang kurang, dan angka rujukan yang belum bersumber.

## Pembagian

| Akun | Bab | Tema | Lampiran yang dicek ke sumber | Kata naskah |
|---|---|---|---|---:|
| 1 | 5–9 | kesetimbangan, kualitatif, gravimetri, titrasi asam–basa | B (Ksp) dan C (Ka), termasuk usul 04-B | ±107.000 |
| 2 | 10–13 | titrasi pengendapan, EDTA, elektrokimia, redoks | D (kompleks) dan E (potensial) | ±98.000 |
| 3 | 14–18 | pemisahan, distilasi, ekstraksi, membran, kromatografi | tidak ada | ±121.000 |
| Claude | 1–4 dan lintas bab | menggabungkan, memeriksa, indeks, cetak | A dan F, usul 04-A | |

Bab yang saling bergantung berada di satu akun: 5 dengan 9, 12 dengan 13, dan 14 dengan 16–18. Akun 3 mendapat bab terbanyak, sehingga tidak diberi lampiran.

## Agar hemat tanpa menurunkan mutu
1. **Satu chat = satu bab.** Chat panjang membaca ulang seluruh percakapan setiap kali menjawab. Setelah satu bab selesai, buka chat baru dan unggah paket akun yang sama.
2. **Paket kecil.** Setiap akun hanya menerima bab dan lampirannya sendiri, satu halaman aturan, dan satu kartu per bab.
3. **Yang kembali hanya berkas yang berubah** dan satu `LAPORAN.md`. Tidak perlu mengirim proyek lengkap.
4. **Ada batas perubahan.** Paling banyak lima pendalaman per bab. Paragraf yang sudah baik tidak disentuh.
5. **Tanpa subagen.** Satu chat membaca satu bab penuh. Subagen membaca bahan yang sama berkali-kali.
6. **Hitungan dengan Python, pencarian web hanya untuk angka rujukan dan sejarah.**
7. **Pemeriksaan silang hanya pada yang berisiko.** Claude menghitung ulang angka yang berubah dan membaca seluruh perubahan. Bab yang tidak berubah tidak dibaca ulang.

Yang tidak dihemat: membaca satu bab sampai habis, menghitung ulang angka baru, dan melihat setiap gambar baru.

## Urutan kerja
- **Putaran 1 (uji coba):** Akun 1 mengerjakan Bab 5, Akun 2 Bab 12, Akun 3 Bab 14. Kirim ketiga hasilnya ke Claude. Claude menilai dan memperbaiki aturan bila perlu.
- **Putaran 2:** Akun 1 Bab 6, 7; Akun 2 Bab 13, 11; Akun 3 Bab 15, 16.
- **Putaran 3:** Akun 1 Bab 8, 9; Akun 2 Bab 10; Akun 3 Bab 17, 18.
- **Penutup oleh Claude:** pemeriksaan lintas bab, Lampiran A dan F, indeks, cetak ulang. Label "cetak coba" dilepas bila semua tetapan sudah bersumber.

Bila kuota satu akun habis, akun itu berhenti di akhir satu berkas dan menulis "lanjut dari sini" di `LAPORAN.md`. Akun lain tidak perlu menunggu.

## Alat untuk Claude
- `python3 telaah/Tiga-Akun/paket.py <folder keluaran>` membuat tiga ZIP dari naskah terbaru.
- `python3 telaah/Tiga-Akun/terima.py <akun> <hasil.zip>` memeriksa hasil. Alat ini menolak berkas di luar wilayah akun dan bentrokan versi, lalu menampilkan ringkasan perubahan. Tambahkan `--terapkan` untuk menyalin ke naskah. Baca semua skrip `.py` baru sebelum dijalankan.
- Sesudah menerapkan: `soal.py babNN`, `audit/cocokkan_soal.py`, `audit/periksa_proyek.py --ulang`. Bila soal berubah dengan sengaja, perbarui juga tabel auditnya.
