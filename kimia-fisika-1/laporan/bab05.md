# Bab 5 · Energi, kalor, dan kerja · Astra 12

## Bacaan dan keputusan

Dasar kerja adalah Kimia-Fisika-1-Astra-11-Poles-Bab-01-04.zip, hasil unduhan dari keluaran Claude yang ditandai sebagai proyek terbaru. Nama versi di dalam paket lama masih Astra 11. Perbandingan dengan Astra 11 sebelum poles memperlihatkan perubahan nyata pada naskah 1–4, dua gambar Bab 4, latihan, serta laporan. Semua perubahan itu dipertahankan.

- Dibaca utuh untuk tugas ini atau sepanjang penyusunan panduan dalam proyek yang sama, dengan pengecekan ulang bagian aktif di sini, yaitu kartu Bab 5, urutan kerja 00-MULAI, standar Astra 07–08 dan sembilan bagian rancangan Bab 5. Daftar kerja dibaca secara terstruktur dan dipetakan kembali.
- Diperiksa pada bagian terkait, yaitu LANJUT, aturan proyek dan kesepakatan lambang, arahan Septian dan contoh 4.12, standar Astra 06, gaya, visual, naskah serta laporan terdahulu, bahan isi dan akhir Bab 3 lama, soal beserta kunci, rancangan Astra 05 dan kartu Bab 6. Sambungan digunakan dari penutup Bab 4 yang sudah dipoles.
- Tidak ada pembacaan ulang menyeluruh atas semua panduan seri, setiap bab pembanding, Rev04, PDF rancangan maupun arsip buku. Sebagian bahan lama diperiksa melalui inventaris dan petikan. Bukti sumber dibatasi pada bagian yang disebut dalam sumber/bab05.md. Tidak ada klaim seluruh daftar bacaan editorial selesai dalam putaran ini.
- Rancangan lengkap pada bagian Bab 5 memberi petunjuk dua foto dan dua riwayat. Foto yang sama dihubungkan dengan rekaman pada 12 L, tambahan kerja sebelum 15 L, serta pengukuran energi pemanas bak. Di 5.7 dan 5.9 matematika lanjut dapat dilewati. Pola contoh 4.12 versi C diterapkan dengan menahan kondisi lain ketika satu perubahan dilakukan, membedakan keadaan sesudah gangguan dari keadaan setelah menunggu, lalu memeriksa ramalan memakai pengamatan kedua. Lihat 5.2, 5.4, 5.6 dan 5.8.

## Keputusan ilmiah dan penyuntingan

1. Perubahan energi kinetik piston dicantumkan untuk rekaman yang terpotong saat gerak. Beban luar setiap tahap dipakai dari diam ke diam. Garis kesetimbangan dibedakan dari tekanan luar. Kerja maksimum dibatasi pada keluarga proses yang diperbandingkan.
2. Kalibrasi listrik memakai batas sistem yang jelas. Kerja listrik masuk ke penerima lengkap, kalor menyeberang dari hambatan ke air. Hukum pertama dimulai dengan energi total. Tanda kimia diterjemahkan lewat contoh 40 J dan 15 J.
3. Tiga lintasan untuk gas monoatomik, uji siklus dan satu bentuk eksak diperiksa. Logaritma memakai perbandingan terhadap acuan, termasuk pada jawaban soal 61. Rumus adiabat reversibel tidak dipakai untuk satu lompatan beban.
4. Contoh argon lama keliru menyebut 119 K jauh di bawah titik didih nitrogen serta menyamakan rasio tekanan dengan rasio volume. Hasil sekarang diuji memakai volume akhir kedua lintasan. Taksiran diesel diperiksa kepekaannya tanpa memberi ambang penyalaan atau petunjuk operasi. Untuk udara di lereng, syarat belum mengembun dijelaskan.
5. Daftar data kapasitas kalor yang asalnya tak jelas diganti empat pembanding NIST yang dapat dihitung ulang. Selisih rata-rata dan perubahan galat klorin serta nitrogen dibahas. Pada hidrogen, skema ambang suhu kasar diganti pembahasan kualitatif dengan syarat populasi rotasi serta kurva model satu mode.
6. Seluruh 225 baris lama punya lokasi dan alasan di kerja/bab05.csv. Soal 1–91 memuat keturunan 77 latihan lama. Beberapa diperluas dengan syarat berbeda. Dua kode lama adb dipisah menjadi adb dan dua. Kunci kerja bertahap menggunakan 298 K persis sesuai soal. Jawaban alasan konsep terpisah dari pembahasan hitungan.

## Gambar dan pemeriksaan

Sumber gambar asli ada di alat/gambar/bab05.py. Tiap keterangan di naskah memuat fungsi dan fokus baca. Sketsa 5.1–5.4, 5.8, 5.10, 5.12 dan 5.14 disusun untuk membandingkan beban, arah gerak dan batas. Data 5.5–5.6 serta 5.9 memakai 1 mol, 300 K, 10–20 L. Gambar 5.7 memakai 100 dan 200 g air dengan 4,184 J g⁻¹ K⁻¹. Titik 5.11 diberikan di Contoh 5.17. Kurva 5.13 dan 5.15 dihitung dari (5.16) dan (5.18). Label, penanda dan keterbacaan diperiksa lewat pratinjau warna serta abu-abu. Garis tangga tekanan luar diperjelas. Tampilan baca Word diperiksa lewat render internal. Tidak ada PDF Bab 5 dalam proyek.

Pemeriksaan dilakukan satu penulis. Skrip menguji angka terpilih, kecocokan rujukan, nomor dan unsur naskah. Skrip tidak menilai seluruh isi setiap jawaban. Lihat laporan/cek-12 untuk keluaran terpisah. Uji baca mahasiswa, telaah pakar independen, pemeriksaan lintas bab setelah Bab 6 dan 17 tersedia serta persetujuan cetak masih terpisah.

**Status kerja SELESAI DITULIS · UJI MANDIRI.** Sembilan subbab, 27 contoh, 18 persamaan bernomor, 15 gambar, sembilan kuis beserta jawaban, 21 pertanyaan konsep beserta penilaian alasan, 91 soal berkunci, 19 pembahasan terpilih. Kelanjutan berurutan mulai di Bab 6.

## Telaah Claude sebelum digabung · 24 Desember 2026

Seluruh naskah, soal, kunci, pembahasan dan kelima belas gambar dibaca di repo induk. Kedua skrip hitung dijalankan ulang tanpa selisih. Tidak ditemukan kesalahan fisika atau angka. Yang diubah: "usaha mekanis" menjadi "kerja mekanis" (5.6), satu kalimat tentang penguraian energi total (5.1), dan pemisah ribuan pada label gambar neraca, tangga, pasir serta kapasitas. Rujukan ke Bab 5 dari Bab 1, 7, 8 dan 9 cocok dengan nomor subbab baru. `alat/periksa.py` di induk dipertahankan karena memuat perbaikan nomor tabel. Telaah ini dilakukan oleh satu pembaca dan belum menggantikan pembaca independen dari kalangan pengguna buku.
