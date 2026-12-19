# Pemeriksaan ulang arsip Bab 1–3

Laporan terpisah cocok byte demi byte dengan laporan di dalam arsip. Pemeriksaan dijalankan pada salinan sehingga berkas asli tetap utuh.

| Bab | Soal dan kunci | Baris dengan angka pembanding | Kunci yang dilacak sampai z-akhir.md |
|---|---:|---:|---|
| 1 | 92 | 66 | 20, 68 |
| 2 | 91 | 61 | 18, 57, 85 |
| 3 | 68 | 35 | 27, 47, 49 |
| Jumlah | 251 | 162 | 8 kunci |

- Delapan kunci dan soal 3 nomor 68 terbaca konsisten pada sumber, naskah akhir, tabel audit dan indeks. Pembanding 1.20 menghasilkan 3 µg, 20 ng dan 0,40 mg, sehingga tambahan massa yang sama relatif paling berdampak pada sampel kedua. Rujukan pada kunci 3.47 cocok dengan suku kedua di bawah akar persamaan (3.12).
- Hitungan terpisah untuk Contoh 1.13 memberi 100 ÷ (440,3 ÷ 36,46) = 8,2807 mL dan 100 ÷ 12,1 = 8,2645 mL. Keduanya menjadi 8,3 mL sesuai ketelitian kerja yang disebutkan.
- Menjalankan ulang audit/putaran2/angka.py menghasilkan tabel Bab 1–4 yang identik menurut SHA-256 dengan isi arsip. Pemeriksaan angka di atas hanya menghitung cakupan Bab 1–3. Skrip itu juga menulis ulang tabel Bab 4. Jalankan di salinan khusus dan jangan gabungkan berkas lintas wilayah kerja secara otomatis.
- Menjalankan kembali audit/cocokkan_soal.py mengonfirmasi kesesuaian teks 1.202 pasangan soal dan kunci dengan audit per bab. Indeks hasil regenerasi identik menurut SHA-256 dengan indeks dalam arsip. Pembuatan indeks gabungan sebaiknya dilakukan koordinator.

**Batas bukti.** Sebagian dari 162 pembanding adalah nilai antara. Skrip angka menyalin pertanyaan dan kunci dari sumber lalu menambahkan hitungan pembanding. Tidak ada pengujian otomatis bahwa tiap jawaban akhir setara dengan angka pembanding. Pemeriksaan ini menunjukkan reproduksibilitas dan konsistensi berkas. Validasi keseluruhan materi, sumber primer, dan tata letak masih terbuka.
