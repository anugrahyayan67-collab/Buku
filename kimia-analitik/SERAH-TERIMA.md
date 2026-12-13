# Serah terima revisi isi dan gambar

Masuk ke direktori kimia-analitik. Semua jalur di bawah relatif terhadap direktori itu. Lingkungan pengujian isi memakai Python 3.12, NumPy, SciPy, Pillow dan Matplotlib. Untuk tahap cetak diperlukan Pandoc, pypdf, reportlab, Node.js dengan Playwright dan Chromium, serta font yang digunakan CSS, terutama Inter, Caladea, Liberation Sans dan font matematika yang mendukung MathML.

## Status

- 18 bab, 198 subbab, 378 contoh, 1.202 soal dengan jawaban, 227 pembahasan soal bertanda [P], 46 Otak-atik, 37 Jejak ilmuwan, lampiran A–F. Semua contoh memiliki Perkiraan, Penyelesaian dan Memahami hasil.
- 88 gambar isi bernomor dan 18 gambar pembuka. Gambar sudah ada. Teks, data, dan diagram dapat diubah lewat berkas sumber. Tidak ada penanda gambar tertunda di isi. Setiap subbab memiliki contoh sebelum kuis cepat.
- Penelaahan angka dilakukan dengan menjalankan 38 skrip dan menguji sampel terpisah lintas bab. Keberhasilan skrip menunjukkan keterulangan, bukan jaminan kebenaran. Lihat audit/TELAAH.md dan SUMBER.md.
- PDF belum dibuat. Di lingkungan pemeriksaan isi, program Chromium lokal tidak tersedia secara utuh. Uji cetak di lingkungan penerima dengan Chromium milik Playwright. Gunakan label draf sampai pemeriksaan isi serta hasil cetak selesai.

## Pemeriksaan dan pencetakan

Jalankan dari folder kimia-analitik.

```bash
python3 alat/periksa.py
python3 audit/uji.py
python3 audit/periksa_proyek.py --ulang
python3 edisi/cetak.py
# Jika versi cetak bolak-balik juga diminta
python3 edisi/cetak.py --cetak --lewati-bab
```

Uji --ulang berjalan pada salinan sementara. Opsi --lewati-bab hanya sesudah pembuatan versi digital berhasil dari naskah yang sama. Jangan menyalin indeks, halaman atau daftar isi dari draf lama. Jika Chromium dipasang secara terpisah, edisi/render.cjs menerima variabel lingkungan CHROMIUM_PATH untuk menunjuk berkas program yang berfungsi. Jangan ubah angka demi tata letak. Cek pesan “tidak ketemu” karena dapat membuat tautan daftar isi salah sasaran.

## Jika gambar perlu dibuat ulang

- Gambar pembuka 1–18 dihasilkan oleh **python3 edisi/pembuka2.py**. Simpan PNG dan TXT di edisi/_kerja/pembuka. Folder itu berisi aset yang diperlukan.
- Gambar bawaan Bab 1–5, 7–11, 13, 15 dan 16 memakai **python3 alat/gambar/babNN.py** sesuai nomor. Skrip Bab 11 sudah diperbaiki.
- Jalankan **python3 alat/gambar/telaah.py** sesudah skrip gambar per bab. Ini menghasilkan semua gambar tambahan selain empat di Bab 11 dan pembuka. Jangan mengganti folder fig dengan keluaran satu skrip saja.
- Setelah mengubah angka, cocokkan teks, nilai pada skrip dan keterangan gambar. Gambar pengantar tidak bernomor dan tidak ikut hitungan gambar isi.

## Jika naskah diubah

Sumber isi ialah babNN/a-*.md sampai subbab terakhir, diikuti z-akhir.md. Sunting _akhir.md dan _soal.txt sebagai sumber bagian akhir. Beberapa pembuat soal menulis ulang _soal.txt, terutama Bab 7–18. Periksa perbedaan pada salinan sebelum menimpa perubahan manual. Pertahankan soal Bab 5 yang disunting tangan. Misalnya untuk Bab 11, jalankan perintah berikut setelah memperbarui sumber perubahan.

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
