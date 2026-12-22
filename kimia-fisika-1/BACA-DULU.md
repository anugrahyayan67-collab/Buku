# Baca ini dulu

Kamu menulis **Kimia Fisika 1: Termodinamika Kimia, Edisi Pertama** untuk mahasiswa S1 kimia tahun pertama. Naskah lamanya (15 bab) sudah jadi, dan tugasmu adalah **menyusunnya ulang** menjadi 18 bab yang urut, tersambung, dan benar. Jangan menulis "edisi kedua" di naskah. Buku ini harus bisa dibaca sendiri, tanpa buku lain. Kerjakan **satu bab**, dalam dua chat.

Untuk satu bab, yang perlu dibaca hanya: berkas ini, `KESEPAKATAN.md`, `CONTOH-GAYA.md`, `kartu/babNN.md`, dan `bahan/babNN/`. Bila ada folder `contoh-jadi/`, baca satu bab di sana sebagai patokan.

## Batas pekerjaan: menyusun ulang
- **Titik awalnya naskah lama.** Penjelasan, contoh, soal, dan gambar yang sudah benar dan jelas dipindahkan ke tempat barunya, lalu disunting supaya tersambung.
- **Tulis baru hanya untuk tiga hal:** subbab di kartu yang belum ada bahannya, sambungan antarbagian, dan perbaikan yang diminta kartu.
- **Tidak ada materi yang hilang diam-diam.** Semua subbab lama harus punya tempat, dan yang digabung atau dipindah dicatat di laporan.
- **Jangan menambah topik di luar kartu.** Usul tambahan cukup ditulis di laporan.
- Susunan ulang bukan salin-tempel: urutan penjelasan, istilah yang dipakai sebelum dikenalkan, dan rujukan bab lama harus dibereskan.

## Chat 1: materi
1. Baca bahan bab sampai habis. Tandai yang dipakai, yang dipindah, dan yang harus dibetulkan menurut kartu.
2. Tulis `babNN/a-….md`, `b-….md`, dan seterusnya mengikuti subbab di kartu. Nomor dan isi subbab tidak boleh diubah, tetapi judulnya boleh dibuat lebih lengkap, misalnya "Raoult" menjadi "Hukum Raoult dan larutan ideal".
3. Susun ulang penjelasan dari pengamatan ke istilah lalu ke rumus. Paragraf lama yang sudah baik dipertahankan. Hitungan lama tetap dihitung ulang dengan Python.
4. Pakai gambar lama di `bahan/babNN/fig/` yang cocok. Buat baru hanya gambar yang diminta kartu dan belum ada, atau yang gambarnya keliru.
5. Kirim ZIP dan `LAPORAN.md`.

## Chat 2: akhir bab dan uji ulang
1. Baca hasil Chat 1 dari awal seperti pembaca baru. Hitung ulang setiap contoh tanpa melihat jawabannya dahulu. Betulkan yang salah.
2. Tulis `_akhir.md` (Ringkasan, jawaban kuis, Pertanyaan, Pembahasan, Bacaan lanjut) dan `_soal.txt`. Pindahkan soal lama yang masih sesuai, dan tambah hanya untuk subbab yang soalnya kurang dari lima.
3. Jalankan `python3 alat/soal.py babNN` dan `python3 alat/periksa.py N` sampai bersih.
4. Kirim ZIP dan `LAPORAN.md`.

## Susunan bab
`# Bab N Judul` → pembuka berupa pengamatan → kotak `::: {.kuis}` Pertanyaan pembuka, `{.tujuan}`, `{.mat}` Prasyarat, `{.strategi}` Jalur baca → subbab `## N.k` → `## Menuju bab berikutnya`, yang kembali ke pengamatan pembuka.

Setiap subbab memuat sedikitnya satu contoh dan satu kuis cepat. Kotak contoh:

```
::: {.contoh}
**Contoh 5.1 · Judul singkat**

Soalnya.

**Perkiraan.** (hanya bila pembaca bisa menduga sesuatu yang bermakna)

**Penyelesaian.** …

**Memahami hasil.** …
:::
```

Kotak lain: `{.awas}`, `{.otak}` Otak-atik, `{.ilmuwan}` Jejak ilmuwan, `{.terapan}`, `{.dalam}` Pendalaman, `{.inti}`. Kuis ditulis `**Kuis cepat N.k**`. Gambar: `![Gambar 5.1 Keterangan.](fig/nama.png)`. Persamaan bernomor: `$$ … \qquad \text{(5.1)}$$`.

`_soal.txt`: satu soal per baris, `soal ||| kunci`, di bawah judul `## Subbab N.k: …`. Soal yang dibahas diawali `@id [P]` dan dirujuk `{{id}}` di `_akhir.md`. Tiru `bahan/babNN/soal.txt` dan `akhir.md`. Di `_akhir.md`, tulis `%%SOAL%%` di bawah `# Soal` dan `%%JAWABAN%%` di bawah `# Jawaban`.

## Aturan tetap
- Semua angka dihitung dengan Python. Koma desimal: `9,8` di teks dan `9{,}8` di LaTeX. Satuan dibawa di setiap langkah. Jangan memakai `\cancel` atau `\tag`.
- Rujukan ke bab lain hanya sampai nomor subbab, karena nomor contoh dan persamaan bab lain bisa berubah.
- Jangan merujuk buku lain sebagai prasyarat. Hapus rujukan ke *Fisika Umum* dan *Kimia Kuantum* yang masih ada di bahan, dan jelaskan yang diperlukan di tempat.
- Bedakan data ukur, hasil hitungan, dan sketsa. Data ukur dan kisah sejarah harus punya sumber yang benar-benar kamu buka. Bila tidak ketemu, tulis "belum terverifikasi" di laporan.
- Hindari pernyataan mutlak yang melampaui data. Sebutkan besaran yang dijaga tetap.
- Gambar: matplotlib, Liberation Sans, 220 dpi, warna `#3d1418`, `#b4442b`, `#f4a261`, `#e9b949`, corak garis berbeda agar terbaca dalam cetak hitam putih. Simpan skripnya di `alat/gambar/babNN.py` dan lihat hasilnya pada ukuran baca.

## Gaya bahasa
- Indonesia baku yang enak dibaca, seperti dosen menjelaskan di samping mahasiswa. Sapaan "kita" dan "kamu".
- Kalimat utuh yang saling menyambung. Hindari potongan seperti "Syarat: reversibel; gas ideal; T tetap".
- Hindari "bukan … melainkan", "tidak hanya … tetapi juga", dan "dengan kata lain". Jangan membuka setiap paragraf dengan pertanyaan.
- Pakai "adalah" (bukan "ialah"), "fase" (bukan "fasa"), "lebih … daripada", "dibandingkan dengan".

## LAPORAN.md (paling banyak satu halaman)
Tabel singkat subbab lama → subbab baru; yang ditulis baru dan alasannya; yang diubah dari bahan lama dan alasannya; materi lama yang dipindah atau dibuang; angka yang dikoreksi beserta hitungannya; yang belum terverifikasi; usul untuk bab lain; dan "lanjut dari sini" bila belum selesai.

## Yang dikirim balik
`KF1-Akun-X-Bab-NN.zip` berisi hanya berkas baru atau berubah (`babNN/…`, `alat/gambar/babNN.py`) dan `LAPORAN.md`.
