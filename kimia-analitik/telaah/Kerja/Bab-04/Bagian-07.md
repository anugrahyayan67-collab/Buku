# Kelompok 07 · §4.13 · KL-T03-R1 · 04–08 r01

Pemeriksa g7. Cakupan berdasarkan Kontrol/Bab-04.md, termasuk transisi dari §4.12 dan kaitan dengan §§4.6, 4.8, 12.8. Pembacaan ulang lokal dan regenerasi dilakukan pada salinan. Nomor tetap. Pembanding lama audit/putaran2/Bab-04.csv 63–67 selaras dengan angka acuan. Angka tambahan diuji dari persamaan pada 25 °C, tanpa pasangan ion atau reaksi samping. Ini pemeriksaan model, bukan validasi pengukuran.

| ID, lokasi | Masalah dan perubahan | Hasil uji ulang |
|---|---|---|
| 413-01 · Jejak ilmuwan | Riwayat singkat belum menjelaskan percobaan. Masukkan perbandingan data empat elektrolit pada prediksi ideal sama. | Debye dan Hückel, 1923, hlm. 200–201, Gbr. 2–3. Pengukuran larutan tidak memberi koefisien ion tunggal yang unik. |
| 413-02 · (4.22)–(4.24), konsep 26 | Bedakan γ dari log γ, jelaskan pengaruh muatan dan ukuran dengan mengendalikan faktor lain. | Untuk α, μ tetap, pelipatan dua muatan membuat log γ empat kali semula. Pada muatan tetap, α bertambah membuat log γ kurang negatif. Semua bentuk menuju γ = 1 saat μ → 0. |
| 413-03 · Tabel 4.1 | Nilai tunggal 450 pm menyembunyikan rentang. | Cocokkan setiap entri dengan Tabel II Kielland, 1 Å = 100 pm. Na⁺, HCO₃⁻, H₂PO₄⁻ memakai ujung rentang. Parameter ukuran tidak sama dengan jari-jari telanjang. |
| 413-04 · Gbr. 4.9 | Sembilan kurva dalam satu panel sulit dilacak. Pisahkan tiga muatan, pertahankan corak model, beri titik acuan. | μ = 0,010 M memberi γ diperluas 0,903, 0,675, 0,442. Kini μ paling tinggi 0,10 M. Garis pembatas diteruskan untuk memperlihatkan penyimpangan. |
| 413-05 · Contoh 4.21 dan Gbr. 4.10 | Perbandingan ideal semula belum menguji γ di air. Ulangi perhitungan dengan μ latar + 4s. Tambahkan pembacaan dua titik, label, penanda, dan corak berbeda. | Air ideal 1,04881 × 10⁻⁵ M, air terkoreksi 1,08139 × 10⁻⁵ M. KNO₃ 0,050 M memberi 2,31183 × 10⁻⁵ M, terkoreksi 2,31310 × 10⁻⁵ M. Rasio menurut gambar (latar saja terhadap ideal) 2,204 dan 1,244 untuk BaSO₄ dan AgCl. Jika kedua sisi dikoreksi, rasio BaSO₄ sekitar 2,14. |
| 413-06 · Aktivitas dan pH, Awas | Singkirkan klaim umum ketelitian alat, kembangkan penurunan Kc relatif terhadap c° dan peran kalibrasi. Pertahankan peringatan tentang interaksi aditif. | HCl pada 0,10 dan 0,010 M memberi pH model 1,08343 dan 2,03938. §12.8 memuat elektrode kaca. |
| 413-07 · Kuis dan jawaban 4.13 | Hindari kewajiban memilih satu model terbaik tanpa pembanding. | Ca²⁺ pada 0,010 M memberi 0,62517, 0,67536, 0,66171. Terima pembanding koefisien rata-rata garam atau besaran termodinamik terukur yang sesuai. |
| 413-08 · Soal 63 | Nyatakan batas model dan alasan menolak hukum pembatas. | μ = 0,10 M, hasil berturut-turut 0,22641, 0,40022, 0,37246. |
| 413-09 · Soal 64 | Tentukan persamaan yang digunakan dan pembanding ideal. | γ = 0,85368, pH 1,36974, selisih 0,06871. |
| 413-10 · Soal 65 | Nyatakan acuan ideal dan periksa μ. | s = 1,66941 × 10⁻⁵ M, tambahan μ sebesar s hanya 0,0334 % dari latar. |
| 413-11 · Soal 66 | Tetapkan μ dan acuan, munculkan pangkat dua pada γ fluorida. | s = 3,13163 × 10⁻⁴ M terhadap ideal 2,13633 × 10⁻⁴ M, naik 46,59 %. Tambahan 3s setara 1,879 % latar. |
| 413-12 · Soal 67, kunci dan [P] | Pembulatan dini dan perbandingan yang mencampur efek medium dan model. Perlihatkan neraca, akar, koreksi μ serta pembanding. | Kc = 2,73171 × 10⁻⁵, pKc 4,56357. [H⁺] = 0,00163919 M terhadap ideal 0,00131415 M, naik 24,73 %. Rasio aktivitas terhadap acuan ideal 1,029, selisih pH −0,01255. Uji μ = 0,101639 M memberi perubahan [H⁺] 0,11 %. |

Kriteria hitungan mengikuti pembulatan wajar dari angka penuh. Untuk soal dengan perbandingan, nilai pembagi, asumsi dan arah perubahan dinilai terpisah. Kedua PNG diperiksa dalam skala abu-abu pada lebar 700 piksel setelah regenerasi. Tabel data pendukung memuat grid perhitungan dan titik penanda. Sumber grafik tetap alat/gambar/bab04.py. Uji lokal menjalankan alat/hitung_bab04.py, alat/hitung_soal04.py, alat/gambar/bab04.py dan alat/soal.py bab04.

## Sumber dan batas

- [Debye dan Hückel, 1923](https://gilles.montambaux.com/files/histoire-physique/Debye-Huckel.pdf), hlm. 185–186, 193, 200–201, dibaca melalui teks pindai terutama uraian tentang Gbr. 2 dan 3. [Arrhenius, kuliah Nobel 1903](https://www.nobelprize.org/uploads/2018/06/arrhenius-lecture.pdf), judul dan tanggal.
- [Kielland, 1937](https://www.elch.chem.msu.ru/rus/spec/Vvedenie_v_spetsialnost_1/Kielland.pdf#page=3), Tabel II hlm. 1677, DOI 10.1021/ja01288a032. Kolom konsentrasi total ion Γ = 2μ dalam artikel. Yang diambil ialah parameter ukuran.
- [LibreTexts, Activities and their Effects on Equilibria](https://chem.libretexts.org/%40api/deki/pages/44345/pdf/Activities%2Band%2Btheir%2BEffects%2Bon%2BEquilibria.pdf#page=6), cuplikan persamaan diperluas. [Levine, Physical Chemistry ed. 6](https://vulms.vu.edu.pk/Courses/CHE201/Downloads/PCHEM%20-%20Ira%20N.%20Levine%20-%20Physical%20Chemistry%20-%206ed.pdf#page=333), cuplikan bentuk Davies untuk koefisien rata-rata pada skala molal, hanya pembanding bentuk fungsi.
- Terbuka untuk audit sumber primer terpisah. Batas 0,001, 0,1 dan 0,5 M adalah pedoman kerja. Perlu data medium tertentu untuk menguji ketepatan dan pemetaan ke skala molar, termasuk konvensi ion tunggal dan parameter Davies. Asal pengukuran tetapan lampiran belum divalidasi ulang. Tidak ada uji PDF cetak.
