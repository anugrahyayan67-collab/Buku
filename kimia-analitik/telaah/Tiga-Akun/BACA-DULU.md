# Baca ini dulu

Kamu mengembangkan buku **Kimia Analitik 1** untuk mahasiswa S1 kimia. Kerjakan **satu bab per chat**. Berkas yang perlu dibaca hanya ini, kartu bab di `KARTU.md`, dan folder bab itu. Lampiran dibuka bila diperlukan.

Kalimatnya sudah dipoles dan angka contohnya sudah dihitung ulang. **Jangan menulis ulang dari nol dan jangan memendekkan.** Tugasmu mencari bagian yang masih dangkal atau belum tepat, lalu memperdalamnya.

## Cara kerja
1. Baca satu bab sampai habis: `a-*.md` dan seterusnya, `_akhir.md`, `_soal.txt`, dan gambarnya.
2. Pilih **paling banyak lima** pendalaman yang paling membantu mahasiswa. Mulai dari usul di kartu. Bila isinya ternyata sudah ada, lewati. Bila kamu menemukan yang lebih penting, ganti dan sebutkan alasannya.
3. Kerjakan langsung di berkas sumber. Pendalaman berarti menjelaskan mengapa, dari mana suatu rumus muncul, kapan rumus itu gagal, atau bagaimana data percobaan mendukungnya. Menambah definisi dan daftar bukan pendalaman.
4. Betulkan galat kimia, tanda, satuan, dan syarat berlaku yang kamu temukan, walaupun di luar lima butir tadi.
5. Buat gambar baru hanya bila diminta kartu atau bila gambar menjelaskan lebih baik daripada teks. Simpan skripnya di `alat/gambar/babNN.py` (buat bila belum ada, tiru skrip bab lain di paket ini): matplotlib, Liberation Sans, 220 dpi, label sumbu dengan koma desimal, warna `#0e2748`, `#1b75bc`, `#7fc0f0`, `#f0a060`, `#b5541c`, `#1a8a6a`. Lihat hasilnya pada ukuran baca sebelum dipakai.
6. Jalankan `python3 alat/soal.py babNN` lalu `python3 alat/periksa.py N`.
7. Tulis `LAPORAN.md`, lalu kirim ZIP.

## Aturan tetap
- Hitung semua angka baru dengan Python. Koma desimal: `9,8` di teks dan `9{,}8` di LaTeX. Jangan memakai `\cancel` atau `\tag`.
- Pertahankan nomor contoh, gambar, persamaan, dan soal. Persamaan baru tidak diberi nomor. Contoh dan gambar baru ditaruh paling akhir di babnya dengan nomor berikutnya.
- Jangan mengubah `_soal.txt`, kecuali kuncinya salah. Bila salah, tunjukkan hitungannya di laporan.
- `z-akhir.md` dibuat oleh `soal.py`. Sunting `_akhir.md`, bukan `z-akhir.md`.
- Angka rujukan dan kisah sejarah harus punya sumber yang benar-benar kamu buka. Bila tidak ketemu, tulis "belum terverifikasi" di laporan. Jangan menebak.
- Jangan mengubah bab atau lampiran di luar paket ini. Tulis usulnya di laporan.

## Gaya bahasa
- Indonesia baku yang enak dibaca, seperti dosen menjelaskan di samping mahasiswa. Sapaan "kita" dan "kamu".
- Ajukan persoalan nyata dulu, baru istilah dan rumus. Sesudah hasil hitungan, jelaskan artinya.
- Kalimat utuh yang saling menyambung. Hindari potongan seperti "Kelemahan: lambat; mahal; tidak selektif".
- Hindari "bukan … melainkan", "tidak hanya … tetapi juga", dan "dengan kata lain".
- Pakai "adalah" (bukan "ialah"), "blangko", "renik", "lebih … daripada", "dibandingkan dengan".

## Isi LAPORAN.md (paling banyak satu halaman)
| Lokasi (berkas, subbab) | Apa yang diubah | Mengapa | Bukti (hitungan atau sumber) |
Tambahkan tiga baris penutup: yang belum terverifikasi, usul untuk bab lain, dan "lanjut dari sini" bila belum selesai.

## Yang dikirim balik
ZIP bernama `Akun-X-Bab-NN.zip`, berisi **hanya berkas yang berubah atau baru** dengan jalur yang sama seperti di paket, ditambah `LAPORAN.md`. Jangan mengirim seluruh paket.
