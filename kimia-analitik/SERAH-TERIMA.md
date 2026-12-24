# Serah terima revisi isi dan gambar

**Tahap terbaru · Bab 1–3.** Lihat [laporan telaah lengkap](Telaah-Bab-01-03.md) untuk hasil dan catatan per subbab. Informasi di bawah ini mencatat putaran sebelumnya.

**Pembaruan 19 Desember 2026.** Baca [catatan penyelarasan narasi](TAHAP-NARASI.md) untuk cakupan suntingan Bab 1–18, Lampiran A–F dan daftar pemeriksaan berikutnya. Informasi putaran sebelumnya di bawah ini disimpan sebagai riwayat.

**Kimia Analitik 1 · Edisi Pertama (cetak coba).** Untuk bahasa dan alur penjelasan, dahulukan [panduan narasi jilid ini](PROMPT-GAYA-GPT.md). Contoh yang disetujui penyusun dikembangkan pada uraian potensiometri Bab 12 dan pembahasan resolusi Bab 18. Terapkan prinsipnya secara selektif di semua bab.

**Untuk Claude.** Gunakan sumber Markdown dalam paket ini. Pertahankan alasan di antara dua langkah hitung saat mengatur halaman. Jika contoh melewati satu halaman, pisahkan setelah satu tahap penalaran selesai dan pertahankan rumus bersama penjelasannya. Periksa label cetak coba pada sampul, halaman judul, keterangan edisi dan metadata. Hindari pemadatan otomatis demi mengejar jumlah halaman sebelumnya.

Masuk ke direktori kimia-analitik. Semua jalur di bawah relatif terhadap direktori itu. Lingkungan pengujian isi memakai Python 3.12, NumPy, SciPy, Pillow dan Matplotlib. Untuk tahap cetak diperlukan Pandoc, pypdf, reportlab, Node.js dengan Playwright dan Chromium, serta font yang digunakan CSS, terutama Inter, Caladea, Liberation Sans dan font matematika yang mendukung MathML.

## Naskah gabungan

Gunakan versi ini sebagai sumber induk. Revisi Bab 9–18 dan gambar pembuka Bab 14 sudah diterapkan. Baca audit/putaran2/STATUS.md untuk hasil penggabungan dan audit/akun-B/Bab-XX.md untuk riwayat tiap bab. Petunjuk lama mengenai pembagian akun dan penyalinan folder sudah selesai dijalankan.

## Status

- 18 bab, 198 subbab, 378 contoh, 1.202 soal dengan jawaban, 228 pembahasan soal bertanda [P], 46 Otak-atik, 37 Jejak ilmuwan, lampiran A–F. Semua contoh memiliki Perkiraan, Penyelesaian dan Memahami hasil.
- 96 gambar isi bernomor dan 18 gambar pembuka. Periksa Gambar 8.1, 9.1–9.4 dan 10.1–10.6. Pastikan gambar pembuka Bab 14 menampilkan enam partikel analit dan dua belas pengganggu sebelum dan sesudah pemisahan.
- 1.202 pasangan soal dan kunci telah dicocokkan dengan catatan per nomor. Sebanyak 38 skrip hitung telah dijalankan. Uji terpisah lampiran mencakup 626 angka. Tinjau batas pemeriksaan dalam audit/putaran2/STATUS.md.
- Claude menangani tata letak dan PDF. Gunakan label draf sampai pemeriksaan akhir isi dan cetak coba selesai.

## Pemeriksaan dan pencetakan

Jalankan dari folder kimia-analitik.

```bash
python3 alat/periksa.py
python3 audit/uji.py
python3 audit/cocokkan_soal.py
python3 audit/putaran2/lampiran.py
python3 audit/periksa_proyek.py --ulang
python3 edisi/cetak.py
# Jika versi cetak bolak-balik juga diminta
python3 edisi/cetak.py --cetak --lewati-bab
```

Uji --ulang berjalan pada salinan sementara. Opsi --lewati-bab hanya sesudah pembuatan versi digital berhasil dari naskah yang sama. Jangan menyalin indeks, halaman atau daftar isi dari draf lama. Jika Chromium dipasang secara terpisah, edisi/render.cjs menerima variabel lingkungan CHROMIUM_PATH untuk menunjuk berkas program yang berfungsi. Jangan ubah angka demi tata letak. Cek pesan “tidak ketemu” karena dapat membuat tautan daftar isi salah sasaran.

## Jika gambar perlu dibuat ulang

- Untuk membuat ulang pembuka Bab 1–4 jalankan **python3 edisi/pembuka2.py**, lalu gunakan **python3 edisi/pembuka3.py** untuk Bab 5–18. Simpan PNG dan TXT di edisi/_kerja/pembuka. Folder itu berisi aset yang diperlukan.
- Pakai gambar yang sudah terpasang. Jika perlu membuat ulang, gunakan alat/gambar/babNN.py untuk Bab 1–10 bila tersedia. Untuk revisi Bab 11–18 gunakan audit/akun-B/gambarNN.py dan catatan Bab-XX.md. Beberapa skrip hanya membuat gambar yang disunting. Pembuka 14 sudah terpasang pada edisi/pembuka3.py.
- Skrip lama alat/gambar/telaah.py dan pembuat grafik lama Bab 11–18 dapat menimpa visual revisi. Jalankan hanya pada salinan terpisah dan bandingkan hasil sebelum mengadopsinya.
- Setelah mengubah angka, cocokkan teks, nilai pada skrip dan keterangan gambar. Gambar pengantar tidak bernomor dan tidak ikut hitungan gambar isi.

## Jika naskah diubah

Sunting babNN/_soal.txt dan babNN/_akhir.md sebagai sumber akhir bab. Bab 9–10 mempertahankan bank soal yang ada. Skrip hitung_soal11.py hingga hitung_soal18.py memeriksa kesesuaian kunci dan menjalankan hitungan pembanding tanpa menulis ulang bank soal. Bila soal berubah, perbarui juga audit bersangkutan dan jalankan audit/cocokkan_soal.py untuk menyegarkan indeks. Contoh untuk Bab 11 berikut dapat dijalankan dari akar proyek.

```bash
python3 alat/hitung_bab11.py
python3 alat/hitung_soal11.py
python3 alat/nomor.py bab11 11
python3 alat/soal.py bab11
python3 alat/periksa.py
python3 audit/periksa_proyek.py --ulang
```

Nomor baru dapat mengubah rujukan bab lain. Bangun ulang z-akhir.md untuk semua bab yang sumber akhirnya berubah. Jika menyisipkan contoh sebelum nomor lama, cocokkan juga angka di alat/hitung_soalNN.py dan setiap narasi gambar. Istilah “berhasil” pada pemeriksa hanya mencakup pemeriksaan yang tertulis dalam kode.

## Cek visual di cetak coba

1. Telusuri daftar isi dan tautan balik untuk bab awal, tengah dan akhir, termasuk Lampiran F. Pastikan gambar pembuka serta uraian subbab panjang muat di halaman pembuka.
2. Perbesar 2.13, 6.1–6.6, 11.1–11.4, 12.1, 17.3–17.5 dan 18.2–18.7. Periksa garis tipis, superskrip, tanda minus, warna dan keterangan gambar. Tinjau Bab 11 pada ukuran tablet karena label dua panel cukup rapat.
3. Cek teks baru Perkiraan tidak terpisah dari contoh. Kotak yang lebih panjang dari satu halaman harus bisa terpotong secara wajar. Periksa tabel jawaban yang berisi teks panjang, persamaan bernomor, dan tabel titrasi Bab 8.
4. Setelah cetak coba, laporkan halaman yang berubah atau bermasalah. Pertahankan draf isi yang dapat disunting.
