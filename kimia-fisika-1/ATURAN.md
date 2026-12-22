# Aturan kerja Kimia Fisika 1

Pedoman utama isi dan cara mengajar adalah `PANDUAN-SEPTIAN.md` (di repo: folder akar; di paket Induk: folder `standar/`). Baca utuh sebelum menulis. Berkas ini mengatur cara kerjanya untuk Kimia Fisika 1. Arahan terbaru Septian di chat mengalahkannya. Bila berkas lain berbeda, urutannya: PANDUAN-SEPTIAN.md, ATURAN.md, `KESEPAKATAN.md`, kartu bab, `RANCANGAN-Rev04.txt`, `standar/`, lalu `standar/PANDUAN-BUKU.md` dan `standar/PROMPT-BUKU.md`. Kedua panduan itu dipakai seluruh seri, jadi abaikan bagiannya tentang model, cetak, commit, dan warna. Yang disebutnya `kimia-analitik/PROMPT-GAYA-GPT.md` ada di `standar/gaya-bahasa.md`.

## Pekerjaannya
Buku **Kimia Fisika 1: Termodinamika Kimia, Edisi Pertama** untuk mahasiswa S1 kimia tahun pertama yang membaca sendiri. Naskah lamanya 15 bab. Kita menyusunnya ulang menjadi 18 bab yang urut, tersambung, lengkap, dan benar.

- Naskah lama adalah titik awal. Yang benar dan jelas dipindahkan lalu disunting supaya menyambung.
- **Kartu dan rancangan adalah batas bawah** (arahan Septian, 22 Desember 2026). Lengkapi dan perdalam melebihi kartu bila topiknya memang termasuk bab itu. Sebelum menulis, bandingkan cakupan bab dengan sedikitnya dua buku ajar kimia fisika, lalu tutup celahnya. Tulis baru untuk celah, sambungan, perbaikan, contoh terapan, dan penjelasan yang masih terlalu cepat.
- **Tidak ada yang hilang.** Setiap butir lama punya baris di `kerja/babNN.csv` dan harus jelas nasibnya. Butir boleh digabung atau dikeluarkan hanya dengan alasan ilmiah atau pengulangan nyata, dan alasannya ditulis.
- Tambahan ditaruh sebagai sub-subbab `###`, kotak Lebih dalam, atau contoh di dalam subbab yang sesuai. Nomor subbab tidak diubah supaya rujukan antarbab tetap benar. Topik milik bab lain (lihat `KESEPAKATAN.md`) cukup dirujuk.
- Tulisan "edisi kedua" di rancangan tidak berlaku.

"Menyusun ulang" bukan alasan untuk meringkas. Bab yang lebih tipis daripada bahannya hampir selalu berarti ada penalaran yang terpotong.

## Yang dibaca sebelum menulis
Baca sampai habis, dengan urutan ini:
1. `LANJUT.md`, `PANDUAN-SEPTIAN.md` sampai penanda akhirnya, ATURAN.md, `KESEPAKATAN.md`, dan **`RANCANGAN-Rev04.txt` utuh** sebelum kartu.
2. `standar/gaya-bahasa.md`, `standar/narasi.md`, `standar/cara-mengajar.md`, `CONTOH-GAYA.md`, dan `standar/contoh-kedalaman.md` (satu subbab yang ditulis dengan beberapa cara; tiru kesabaran penalarannya).
3. `kartu/babNN.md`, `kerja/babNN.csv`, dan seluruh `bahan/babNN/` termasuk gambarnya.
4. Akhir bab sebelumnya dan awal bab berikutnya. Bila versi barunya belum ada, pakai kartunya.

Baca `standar/visual.md` sebelum membuat gambar atau soal, dan `standar/audit.md` sebelum memeriksa. Bab lain dan kedua panduan seri cukup dibuka saat diperlukan. Tidak perlu membaca 18 bab.

Kerjakan **satu bab sampai selesai**. Jangan memulai bab lain untuk mengisi sisa sesi.

## Langkah 0: catat hasil membaca
Tulis di awal `laporan/babNN.md`: sumber dan versinya, status tiap sumber (dibaca utuh, sebagian, belum, tidak tersedia), satu keputusan dari rancangan yang tidak terlihat di kartu, satu penerapan dari contoh 4.12, dan lokasi penerapannya.

## Langkah 1: materi
1. Dari `kerja/babNN.csv`, tentukan tempat baru setiap butir lama. Catat celahnya, yaitu subbab di kartu yang tidak punya bahan.
2. Hitung semua angka di `alat/hitung_babNN.py`. Skrip itu disimpan dan harus bisa dijalankan ulang.
3. Tulis satu berkas per kelompok subbab di `babNN/a-….md`, `b-….md`, dan seterusnya. Kerjakan **per kelompok dua atau tiga subbab**: tulis, baca ulang memakai rubrik di `standar/cara-mengajar.md`, betulkan, baru lanjut. Bila ruang chat menipis, simpan dan tulis titik lanjut. Jangan memendekkan sisanya.
4. Buat atau perbaiki gambar, lalu lihat pada ukuran baca dan hitam putih.
5. Isi `kerja/babNN.csv` untuk butir materi, tulis `sumber/babNN.md` dan `laporan/babNN.md`.
6. Jalankan `python3 alat/gerbang.py N materi`. Perbaiki sampai lolos.

## Langkah 2: akhir bab dan uji ulang (chat baru)
1. Baca bab hasil Langkah 1 sebagai pembaca baru. Hitung ulang setiap contoh dari datanya sebelum melihat jawabannya.
2. Cari loncatan alasan, klaim yang terlalu mutlak, dan butir lama yang terlewat. Betulkan langsung di naskah.
3. Tulis `_akhir.md` dan `_soal.txt`. Kunci dihitung di `alat/hitung_soalNN.py`.
4. Lengkapi `kerja/babNN.csv` sampai tidak ada BELUM.
5. Jalankan `python3 alat/soal.py babNN`, `python3 alat/periksa.py N`, dan `python3 alat/gerbang.py N`.
6. Baca bab gabungan dari judul sampai bacaan sekali lagi. Lolos skrip berarti lengkap, belum tentu benar dan enak dibaca.

Sebut pemeriksaan ini "uji ulang mandiri". Pemeriksaan independen dilakukan Claude sesudah naskah diterima.

## Unsur wajib setiap bab
| Unsur | Ukuran |
|---|---|
| Pembuka berupa pengamatan dari kartu, gagasan pokok, dan peta isi | terjawab lagi di "Menuju bab berikutnya" |
| `{.kuis}` Pertanyaan pembuka | 5–6 pertanyaan |
| `{.tujuan}` Tujuan belajar | 7–9 butir bernomor, "Setelah mempelajari bab ini, kamu mampu:" |
| `{.mat}` Prasyarat | menunjuk bab dan subbab buku ini, dan mengingatkan isinya |
| `{.strategi}` Jalur baca | menghubungkan persoalan bab ke subbab, dengan **Cek setelah contoh.** |
| Setiap subbab | gambaran → istilah → rumus → contoh → batas berlaku, sedikitnya satu contoh dan satu kuis cepat |
| Contoh hitungan | **Perkiraan.** (dengan dasar dugaannya), **Rencana.** bila ada pilihan cara, **Penyelesaian.**, **Memahami hasil.** |
| `{.otak}` Otak-atik | sedikitnya dua: ubah satu syarat, minta dugaan, lalu tunjukkan hitungannya |
| `{.ilmuwan}` Jejak ilmuwan · Nama, tahun | satu sampai tiga: masalah, kesulitan, cara berpikir, ditutup *Pelajaran untuk kita:* |
| `{.awas}` | sedikitnya dua salah paham yang benar-benar umum |
| `{.terapan}` | sedikitnya satu kaitan laboratorium, industri, lingkungan, atau tubuh |
| `{.inti}` | hasil terpenting saja |
| `{.dalam}` | penurunan panjang yang boleh dilewati |
| Gambar | semua yang diminta kartu, dan tidak kurang dari bahan lama |
| Setiap pendekatan | diuji, dengan galat dalam persen |
| Ringkasan | tabel gagasan, rumus, subbab; lalu jawaban semua kuis cepat |
| Pertanyaan konsep | sekitar dua atau tiga per subbab |
| Soal | semua soal lama yang sesuai, sedikitnya lima per subbab, sasaran sekitar delapan, tanpa label tingkat |
| Jawaban | semua soal |
| Pembahasan `[P]` | sedikitnya satu per subbab, ditutup *Cara berpikir:* |
| Bacaan lanjut | paling banyak enam judul yang benar-benar ada, dengan satu kalimat keterangan |

Kotak Jalur baca memuat tiga jalur: pembacaan pertama, pendalaman, dan pencarian kembali. Bagian yang boleh dilewati disebutkan, dan pembahasan inti tidak boleh diam-diam memerlukannya. Penutup bab juga menyebut apa yang belum dapat dijawab dan data apa yang masih diperlukan. Jangan membuat petunjuk keselamatan operasional dari model sederhana.

Panjang mengikuti kebutuhan penalaran. Jangan menebalkan dengan kalimat kosong atau contoh yang hanya berganti angka.

## Bentuk naskah
```
::: {.contoh}
**Contoh 5.1 · Judul singkat**

Soalnya.

**Perkiraan.** …

**Penyelesaian.** …

**Memahami hasil.** …
:::
```
Kuis: `**Kuis cepat N.k**`. Gambar: `![Gambar 5.1 Keterangan.](fig/nama.png)`. Persamaan bernomor: `$$ … \qquad \text{(5.1)}$$`. Nomor dan urutan subbab mengikuti kartu, judulnya boleh dilengkapi.

`_soal.txt`: satu soal per baris, `soal ||| kunci`, di bawah `## Subbab N.k: Judul`. Soal yang dibahas ditulis `@id [P] soal ||| kunci` dan dirujuk `**Soal {{id}}.**` di `_akhir.md`. Judul `_akhir.md` berurutan: `# Ringkasan Bab N`, `# Pertanyaan`, `# Soal` dengan `%%SOAL%%`, `# Jawaban` dengan `%%JAWABAN%%`, `# Pembahasan soal terpilih`, `# Bacaan lanjut`.

## Ilmu dan angka
- Koma desimal: `9,8` di teks, `9{,}8` di LaTeX. Satuan dibawa di setiap langkah. Jangan memakai `\cancel` atau `\tag`.
- Tentukan batas sistem, tanda kalor dan kerja, serta besaran yang dijaga tetap. Uji dimensi, argumen logaritma, dan satu keadaan batas.
- Data ukur, tetapan, dan kisah sejarah memerlukan sumber yang benar-benar dibuka. Catat di `sumber/babNN.md`: klaim, lokasi di naskah, sumber dan tautan, status. Bila belum ketemu, tulis "belum terverifikasi" di sana dan jangan masukkan klaimnya sebagai fakta. Jangan mengarang kutipan.
- Bedakan data ukur, hasil hitungan, sketsa, dan angka rekaan untuk latihan.
- Buku ini berdiri sendiri. Rujukan prasyarat ke *Fisika Umum* dan *Kimia Kuantum* di bahan lama diganti penjelasan di tempat.
- Rujukan ke bab lain cukup sampai nomor subbab, karena nomor contoh dan persamaan bab lain masih bisa berubah.
- Jangan menyalin teks atau soal dari buku acuan. Jangan mencantumkan data pribadi selain nama penyusun.

## Bahasa
- Indonesia baku yang enak dibaca, seperti dosen menjelaskan di samping mahasiswa. "Kita" untuk menalar bersama, "kamu" untuk mengajak mencoba.
- Kalimat utuh yang saling menyambung. Hindari gaya telegram seperti "Syarat: reversibel; gas ideal; T tetap".
- Hindari "bukan … melainkan", "tidak hanya … tetapi juga", "dengan kata lain", dan deretan pertanyaan retoris.
- Pakai "adalah" (bukan "ialah"), "fase" (bukan "fasa"), "lebih … daripada", "dibandingkan dengan".

## Gambar
Palet buku ini `#3d1418`, `#b4442b`, `#f4a261`, `#e9b949`, bukan palet biru di panduan seri. Matplotlib, Liberation Sans, 220 dpi, koma desimal pada sumbu, corak garis atau penanda yang berbeda. Skrip di `alat/gambar/babNN.py`. Skrip lama ada di `lama/gambar/`. Keterangan menyebut apa yang perlu dilihat dan apakah gambar itu sketsa, hitungan, atau data.

## Subagen
Bawaannya bekerja sendiri. Hanya bila Septian memintanya, pakai paling banyak dua subagen untuk bab biasa dan tiga untuk bab 14, 15, 16, atau 17. Tiap subagen memegang kelompok subbab utuh, membaca aturan yang sama, dan AI utama tetap menulis bagiannya, menyatukan, serta membaca bab utuh.

## Wilayah
Akun 1 memegang Bab 1–6, Akun 2 Bab 7–9 dan Lampiran C, Claude Bab 10–12, Akun 3 Bab 13–18 dan Lampiran A. Berkas yang boleh diubah hanya: `babNN/`, `alat/gambar/babNN.py`, `alat/hitung_babNN.py`, `alat/hitung_soalNN.py`, `kerja/babNN.csv`, `sumber/babNN.md`, `laporan/babNN.md`, dan untuk lampiran `lampiran/`, `alat/gambar/lampiran-….py`, `sumber/lampiran-….md`, `laporan/lampiran-….md`. Telaah atas bab akun lain ditulis di `laporan/babNN-telaah.md` dan boleh dibuat siapa pun; naskahnya tidak ikut diubah. Usul untuk aturan atau bab lain ditulis di laporan.

## Laporan dan penyerahan
`laporan/babNN.md`, sekitar satu halaman: apa yang ditulis baru dan alasannya, angka yang dikoreksi, butir yang digabung atau dikeluarkan, yang belum terverifikasi, usul untuk bab lain, keluaran `gerbang.py`, dan "Lanjut dari sini".

Kirim **satu ZIP proyek lengkap** bernama `KF1-Bab-NN-materi.zip` atau `KF1-Bab-NN-selesai.zip`. Sebut bab "selesai" hanya bila `gerbang.py N` lolos dan bab sudah dibaca utuh. Di chat, cukup tulis ringkasan pendek beserta apa yang belum beres.
