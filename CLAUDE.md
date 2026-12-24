# Pedoman kerja repo Buku

Repo ini berisi naskah buku sains berbahasa Indonesia untuk mahasiswa kimia, dibaca penyusun di iPad.

## Aturan tetap
- Bahasa buku: Indonesia baku tetapi enak dibaca. Bahasa percakapan dengan penyusun: santai.
- Kerjakan sendiri, **tanpa subagen** (hemat kuota).
- **Semua angka dihitung dengan Python dulu** sebelum ditulis. Koma desimal: `9{,}8` di LaTeX, `9,8` di teks.
- Tanpa `\cancel` dan `\tag` di LaTeX. Penomoran contoh/gambar/persamaan memakai label sementara lalu `alat/nomor.py`.
- Akhir bab: Ringkasan, Pertanyaan, Soal (dikelompokkan per subbab), Jawaban semua soal, Pembahasan soal terpilih. Tanpa proyek.
- Label contoh soal: **Gambaran fisis** (opsional), **Rencana** (opsional), **Penyelesaian**, **Memahami hasil**.
- Gambar: matplotlib, Liberation Sans, 220 dpi, palet biru tua `#0e2748`, biru `#1b75bc`, biru muda `#7fc0f0`, jingga `#f0a060`/`#b5541c`, hijau `#1a8a6a`; label sumbu memakai koma desimal.
- Hasil PDF dikirim ke penyusun lewat SendUserFile. PDF hasil akhir disimpan di folder `pdf/` (salin dari fisika-umum/ dan kimia-kuantum/ setelah cetak ulang); PDF lain tidak di-commit.
- Jangan memasukkan data pribadi penyusun selain nama (tanpa tanggal lahir, tanpa surel) ke berkas mana pun.

## Pedoman utama penyusun (wajib dibaca utuh)
**`PANDUAN-SEPTIAN.md`** adalah arahan Septian untuk seluruh seri kimia. Sebelum menulis atau menyunting bab mana pun, baca sampai penanda "Akhir arahan Septian", termasuk kedua lampirannya. Jangan diubah atau diringkas; berkas itu salinan persis dari Septian. Untuk mutu isi dan cara mengajar, panduan ini mendahului `PANDUAN-BUKU.md` dan `PROMPT-BUKU.md`. Perintah terbaru Septian di chat tetap di atas semuanya. Sebelum menulis prosa, catat hasil membaca di laporan bab (judul sumber, bagian yang benar-benar dibaca, keputusan, lokasi penerapannya).

**Astra 06** (dikirim Septian 22-12-2026) menjabarkan panduan itu untuk semua buku kimia: `panduan-astra-06/` (mulai dari `00-MULAI.txt`, lalu `ATURAN.md` dan `standar/ASTRA-06.md`). Nomor bab, palet, dan syarat kotak tetap mengikuti buku masing-masing.

## Kimia Fisika 1 (susun ulang, Edisi Pertama)
Folder `kimia-fisika-1/`, versi Astra 11 (Bab 1–4 dirombak; `standar/ASTRA-07.md` dan `ASTRA-08.md` ikut berlaku). Mulai dari `00-MULAI.txt`, `LANJUT.md`, dan `serah/babNN.md`; bab Claude 10–12. Kemas ZIP: `cd kimia-fisika-1 && python3 -B alat/oper.py --kemas <ZIP baru di luar folder>`; bandingkan hasil akun lain dengan `--banding`. Alat khusus repo (pratinjau, alat Induk lama) di `alat-kf1/`. Per bab cukup simpan kemajuan; PDF buku dibuat sekali di akhir.

## Awal setiap sesi
Jalankan `python3 status.py`, lalu baca `PROMPT-AKUN-LAIN.md` (prompt induk: konteks, daftar pekerjaan berikutnya, cara mengambil keputusan, alat, plugin). Bila penyusun hanya bilang "lanjut" atau tidak memberi perintah khusus, kerjakan butir ☐ pertama di bagian 3 berkas itu sampai tuntas, centang, commit, lalu lanjut.

## Panduan susunan dan desain
Semua buku mengikuti `PANDUAN-BUKU.md` (susunan bab, kotak, aturan penulisan, desain, alat cetak, langkah memulai buku baru) dan `PROMPT-BUKU.md` (standar kelengkapan dan gaya penjelasan yang diinginkan penyusun; wajib dibaca sebelum menulis atau merevisi).

## Model
Lihat `PEMETAAN-MODEL.md`. Ringkas: **isi ditulis dengan Opus 5.5 (effort high, xhigh untuk bab tersulit); pekerjaan mesin dengan Sonnet 5.5.** Fable dan Haiku tidak dipakai.

## Menyiapkan lingkungan (sesi baru)
Skrip Fisika Umum memakai jalur `~/fisika-umum`:
```bash
ln -sfn /home/user/buku/fisika-umum ~/fisika-umum
pip install reportlab pypdf matplotlib 2>/dev/null   # bila belum ada; pandoc dan Playwright sudah terpasang
apt-get install -y fonts-stix   # STIX Math: kurung matriks MathML merentang (Kimia Anorganik, ka.css)
```
- Bangun satu bab: `cd fisika-umum && ./build.sh babNN "Bab N"`
- Cetak buku utuh (versi digital, tanpa halaman kosong; gaya sama dengan Kimia Kuantum: edisi2/fu.css, pembuka2.py, sampul.py): `python3 fisika-umum/edisi2/cetak.py` (`--lewati-bab` bila isi bab tidak berubah, `--cetak` untuk versi cetak bolak-balik).
- Catatan teknis lengkap: `fisika-umum/CATATAN.md`.

## Kimia Kuantum
- Rencana bab dan subbab beserta status: `kimia-kuantum/RENCANA.md` (perbarui status setiap bab selesai).
- Pedoman isi, notasi, dan gaya: `kimia-kuantum/PEDOMAN.md`. Baca keduanya sebelum menulis.
- Satu sesi = satu bab (paling banyak dua). Materi dulu, desain belakangan.
- Commit setiap bab selesai, dorong ke cabang kerja, lalu perbarui RENCANA.md.
- Cetak buku utuh Edisi 1 (sampul, pembuka bab bergambar, daftar isi bertaut, indeks): `python3 kimia-kuantum/edisi/cetak.py` (`--lewati-bab` bila isi bab tidak berubah). Gambar pembuka (gaya terang, sesuai isi bab): `kimia-kuantum/edisi/pembuka2.py`; sampul: `edisi/sampul.py`; palet: `edisi/kk.css`.

## Kimia Analitik 1
- Rencana bab dan subbab beserta status: `kimia-analitik/RENCANA.md`; pedoman khusus (cara mengajar seperti ilmuwan, kotak Jejak ilmuwan dan Otak-atik, langkah Perkiraan, pelajaran Bab 1–4): `kimia-analitik/PEDOMAN.md`; sumber fakta sejarah: `kimia-analitik/SUMBER.md`.
- Satu sesi = satu atau dua bab. Setiap subbab minimal satu kotak contoh. Angka di `alat/hitung_babNN.py` dan `alat/hitung_soal0N.py`; tetapan di Lampiran B–D (`alat/lampiran_bcd.py`).
- Sistem telaah lanjutan (Induk 03, dikerjakan ChatGPT per rentang bab): mulai dari `kimia-analitik/telaah/LANJUT.md`; kartu periksa per bab di `telaah/Kerja/Bab-NN/Pemeriksaan.csv`, usul lintas bab di `telaah/Kerja/Lintas.md`, bukti di `telaah/Bukti/`. Status narasi: `kimia-analitik/TAHAP-NARASI.md`; telaah Bab 1–3: `Telaah-Bab-01-03.md`. Label buku tetap "Edisi Pertama (cetak coba)" sampai telaah mendalam Bab 4–18 dan cek sumber primer selesai.
- Cetak: `python3 kimia-analitik/edisi/cetak.py` (± 10 menit) lalu `--cetak --lewati-bab`; salin ke `pdf/` (`git add -f`), perbarui `pdf/README.md`.

## Bila penyusun mengirim hasil telaah AI lain (mis. ChatGPT)
1. Ekstrak zip ke folder scratchpad tersendiri; baca diff skrip (`cetak.py`, `render.cjs`, dll.) sebelum menjalankan apa pun.
2. Bandingkan dengan repo: `diff -rq`, lalu diff kata per bab. Jalankan `alat/periksa.py` di semua bab.
3. Lihat **setiap** gambar baru dan cek fisikanya. Gambar yang bagus dipakai apa adanya; yang lemah (mis. pembuka berupa grafik polos) dibuat ulang dalam gaya buku.
4. Salin isi ke repo, tetapi jangan menimpa `CLAUDE.md`/`PANDUAN-BUKU.md`/`PROMPT-BUKU.md` di root tanpa alasan.
5. Bila diminta "jadikan buku": label sampul "Edisi Pertama", halaman keterangan jujur (siapa menelaah, bab mana yang sudah diaudit per soal), cetak digital + `--cetak --lewati-bab`, salin ke `pdf/`, commit, push, kirim PDF.
6. Laporan ke penyusun: apa yang berubah, koreksi yang disetujui (akui bila itu kesalahan sendiri), apa yang tidak disetujui beserta alasannya, dan catatan yang masih terbuka.
