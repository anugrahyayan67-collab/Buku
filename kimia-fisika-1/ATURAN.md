# Aturan kerja Kimia Fisika 1 · Astra 11

Mulai di 00-MULAI.txt. PETA-ATURAN.md menjelaskan urutan kewenangan dan padanan nama berkas lama. Ikuti arahan terbaru Septian dan gunakan standar/PANDUAN-SEPTIAN.md beserta standar/ASTRA-06.md, standar/ASTRA-07.md dan standar/ASTRA-08.md untuk keputusan isi dan bahasa. Semua penulis memakai sumber, notasi dan ukuran mutu yang sama.

## Pekerjaannya
Buku **Kimia Fisika 1: Termodinamika Kimia, Edisi Pertama** untuk mahasiswa S1 kimia tahun pertama yang membaca sendiri. Naskah lamanya 15 bab. Kita menyusunnya ulang menjadi 18 bab yang urut, tersambung, lengkap, dan benar.

- Naskah lama adalah titik awal. Yang benar dan jelas dipindahkan lalu disunting supaya menyambung.
- **Kartu dan rancangan adalah batas bawah** (arahan Septian, 22 Desember 2026). Lengkapi dan perdalam melebihi kartu bila topiknya memang termasuk bab itu. Sebelum menulis, bandingkan cakupan bab dengan sedikitnya dua buku ajar kimia fisika, lalu tutup celahnya. Tulis baru untuk celah, sambungan, perbaikan, contoh terapan, dan penjelasan yang masih terlalu cepat.
- **Tidak ada yang hilang.** Setiap butir lama punya baris di `kerja/babNN.csv` dan harus jelas nasibnya. Butir boleh digabung atau dikeluarkan hanya dengan alasan ilmiah atau pengulangan nyata, dan alasannya ditulis.
- Tambahan ditaruh sebagai sub-subbab `###`, kotak Lebih dalam, atau contoh di dalam subbab yang sesuai. Nomor subbab tidak diubah supaya rujukan antarbab tetap benar. Topik milik bab lain (lihat `KESEPAKATAN.md`) cukup dirujuk.
- Tulisan "edisi kedua" di rancangan tidak berlaku.

"Menyusun ulang" bukan alasan untuk meringkas. Bab yang lebih tipis daripada bahannya hampir selalu berarti ada penalaran yang terpotong.

## Yang dibaca sebelum menulis

Untuk tugas penulisan atau penyuntingan, baca berurutan. Pertahankan catatan bacaan yang masih berlaku bila meneruskan pekerjaan dalam konteks yang sama.

1. Buka LANJUT.md, catatan serah, laporan terbaru dan temuan yang belum selesai untuk bab tujuan. Lihat berkas yang benar-benar sudah ada.
2. Baca standar/PANDUAN-SEPTIAN.md sampai penanda *Akhir arahan Septian*, termasuk kedua lampiran, lalu standar/ASTRA-06.md, ATURAN.md, PETA-ATURAN.md dan KESEPAKATAN.md. Baca PEMBAGIAN.md untuk alih tugas dan kerja antarpenulis.
3. Pelajari RANCANGAN-Rev04.txt, RANCANGAN-ASTRA-05.md serta PDF Astra 05 secara utuh. PDF menyimpan alasan, contoh dan rujukan di luar daftar subbab. Jika alat pembaca gambar PDF terbatas, gunakan juga teks bantu di laporan/bahan-rancangan05.txt dan sebutkan yang belum dapat dilihat.
4. Baca standar/gaya-bahasa.md, standar/narasi.md, standar/cara-mengajar.md, standar/visual.md, standar/audit.md, panduan seri standar/PANDUAN-BUKU.md dan standar/PROMPT-BUKU.md. Ambil contoh di CONTOH-GAYA.md serta ketiga versi 4.12 yang juga tersimpan di standar/contoh-kedalaman.md. Isi yang merupakan salinan identik cukup dibaca sekali. Pakai notasi buku ini.
5. Baca Bab 1 Astra 08 dan Bab 2 Astra 09 sebagai contoh alur dan kedalaman. Baru kemudian telaah kartu/babNN.md, kerja/babNN.csv, seluruh bahan/babNN/ beserta gambar dan akhir bab, serta versi baru bab tujuan bila sudah ada. Tinjau sumber dan catatan yang relevan. Untuk sambungan, baca akhir bab sebelumnya dan awal bab berikutnya. Bila belum ditulis, gunakan kartu tetangganya sambil menandai rujukan yang masih perlu diperiksa.

Bagi bacaan panjang ke beberapa bagian bila perlu. Tulis apa yang sungguh dibaca dan apa yang masih kurang. Jangan mengganti rancangan lengkap dengan kartu. Saat menelaah kunci secara mandiri, pisahkan dulu soal dari kunci agar keputusan awal tidak dipengaruhi jawabannya.

Kerjakan **satu bab sampai selesai**. Jika dua bab ditugaskan, tuntaskan dan simpan bab pertama sebelum memasuki yang kedua.

## Langkah 0 · Catat hasil membaca
Tulis di awal `laporan/babNN.md`: sumber dan versinya, status tiap sumber (dibaca utuh, sebagian, belum, tidak tersedia), satu keputusan dari rancangan yang tidak terlihat di kartu, satu penerapan dari contoh 4.12, dan lokasi penerapannya.

## Langkah 1 · Materi
1. Dari `kerja/babNN.csv`, tentukan tempat baru setiap butir lama. Catat celahnya, yaitu subbab di kartu yang tidak punya bahan.
2. Hitung semua angka di `alat/hitung_babNN.py`. Skrip itu disimpan dan harus bisa dijalankan ulang.
3. Tulis satu berkas per kelompok subbab di `babNN/a-….md`, `b-….md`, dan seterusnya. Kerjakan **per kelompok dua atau tiga subbab**: tulis, baca ulang memakai rubrik di `standar/cara-mengajar.md`, betulkan, baru lanjut. Bila ruang chat menipis, simpan dan tulis titik lanjut. Jangan memendekkan sisanya.
4. Buat atau perbaiki gambar, lalu lihat pada ukuran baca dan hitam putih.
5. Isi `kerja/babNN.csv` untuk butir materi, tulis `sumber/babNN.md` dan `laporan/babNN.md`.
6. Jalankan `python3 alat/gerbang.py N materi`. Perbaiki sampai lolos.

## Langkah 2 · Akhir bab dan uji ulang
1. Baca bab hasil Langkah 1 sebagai pembaca baru. Hitung ulang setiap contoh dari datanya sebelum melihat jawabannya.
2. Cari loncatan alasan, klaim yang terlalu mutlak, dan butir lama yang terlewat. Betulkan langsung di naskah.
3. Tulis `_akhir.md` dan `_soal.txt`. Kunci dihitung di `alat/hitung_soalNN.py`.
4. Lengkapi `kerja/babNN.csv` sampai tidak ada BELUM.
5. Jalankan `python3 alat/soal.py babNN`, `python3 alat/periksa.py N`, dan `python3 alat/gerbang.py N`.
6. Baca bab gabungan dari judul sampai bacaan sekali lagi. Lolos skrip berarti lengkap, belum tentu benar dan enak dibaca.

Sebut pemeriksaan ini "uji ulang mandiri". Pisahkan dari telaah independen oleh pembaca lain. Catat identitas peran, versi dan lingkupnya.

## Unsur wajib setiap bab
| Unsur | Ukuran |
|---|---|
| Pembuka berupa pengamatan dari kartu, gagasan pokok, dan peta isi | terjawab lagi di "Menuju bab berikutnya" |
| `{.kuis}` Pertanyaan pembuka | 5–6 penunjuk arah yang tidak perlu dijawab saat membuka bab. Hindari mengulangnya di prosa. |
| `{.tujuan}` Tujuan belajar | 7–9 butir bernomor, "Setelah mempelajari bab ini, kamu mampu:" |
| `{.mat}` Prasyarat | menunjuk bab dan subbab buku ini, dan mengingatkan isinya |
| `{.strategi}` Jalur baca | menghubungkan persoalan bab ke subbab, dengan **Cek setelah contoh.** |
| Setiap subbab | pengamatan dan alasan sebelum istilah, syarat dan satuan sebelum substitusi, setidaknya satu contoh terurai sebelum kuis cepat |
| Contoh hitungan | **Perkiraan.** (dengan dasar dugaannya), **Rencana.** bila ada pilihan cara, **Penyelesaian.**, **Memahami hasil.** |
| `{.otak}` Otak-atik | sedikitnya dua: ubah satu syarat, minta dugaan, lalu tunjukkan hitungannya |
| `{.ilmuwan}` Jejak ilmuwan · Nama, tahun | satu sampai tiga: masalah, kesulitan, cara berpikir, ditutup *Pelajaran untuk kita* |
| `{.awas}` | sedikitnya dua salah paham yang benar-benar umum |
| `{.terapan}` | sedikitnya satu kaitan laboratorium, industri, lingkungan, atau tubuh |
| `{.inti}` | hasil terpenting saja |
| `{.dalam}` | penurunan panjang yang boleh dilewati |
| Gambar | semua yang diminta kartu, dan tidak kurang dari bahan lama |
| Setiap pendekatan | uji terhadap pembanding bila ada. Laporkan besar galat relatif untuk acuan yang bermakna dan tak nol. Gunakan selisih absolut atau uji batas untuk kasus lain. |
| Ringkasan | tabel gagasan, rumus, subbab; lalu jawaban semua kuis cepat |
| Pertanyaan konsep | sekitar dua atau tiga per subbab. Sertakan alasan jawaban setelah kunci, terpisah dari pembahasan soal hitungan. |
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
- Indonesia baku yang enak dibaca, seperti ilmuwan yang mengajak mahasiswa memeriksa bukti bersama. "Kita" untuk menalar bersama, "kamu" untuk mengajak mencoba.
- Kalimat utuh yang saling menyambung. Hindari gaya telegram seperti "Syarat: reversibel; gas ideal; T tetap".
- Hindari "bukan … melainkan", "tidak hanya … tetapi juga", "dengan kata lain", dan deretan pertanyaan retoris.
- Pakai "adalah" (bukan "ialah"), "fase" (bukan "fasa"), "lebih … daripada", "dibandingkan dengan".

## Gambar
Palet buku ini `#3d1418`, `#b4442b`, `#f4a261`, `#e9b949`, bukan palet biru di panduan seri. Matplotlib, Liberation Sans, 220 dpi, koma desimal pada sumbu, corak garis atau penanda yang berbeda. Skrip di `alat/gambar/babNN.py`. Skrip lama ada di `lama/gambar/`. Keterangan menyebut apa yang perlu dilihat dan apakah gambar itu sketsa, hitungan, atau data.

## Subagen
Bawaannya bekerja sendiri. Hanya bila Septian memintanya, pakai paling banyak dua subagen untuk bab biasa dan tiga untuk bab 14, 15, 16, atau 17. Tiap subagen memegang kelompok subbab utuh, membaca aturan yang sama, dan AI utama tetap menulis bagiannya, menyatukan, serta membaca bab utuh.

## Hasil kerja dan penyerahan

Pembagian bab, lokasi yang dapat disunting, serta penggabungan dijelaskan di PEMBAGIAN.md. Tulis temuan dan keputusan di laporan/babNN.md. Simpan bukti klaim di sumber/babNN.md dan titik lanjut pendek di serah/babNN.md. Pertahankan riwayat yang masih berguna.

Semua perubahan masuk dalam satu ZIP lengkap bernama baru, misalnya KF1-A06-Bab03-PROSES-01.zip atau KF1-A06-Bab03-TINJAU-02.zip. Periksa setelah dibuka ulang. Kembalikan sebagai satu berkas yang bisa diunduh. Dalam chat sebutkan hasil penting, batas pemeriksaan dan letak kelanjutan. Jangan menganggap keberhasilan skrip sebagai persetujuan ilmiah atau bukti bahwa setiap pembaca memahami naskah.
