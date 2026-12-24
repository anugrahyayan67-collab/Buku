# Kelompok 03 · KL-T03-R1 · pemeriksa g3

Subbab 4.5–4.6, cetak coba. Sumber dibaca kembali bersama batas §4.4 dan §4.7. Tabel lama audit/putaran2/Bab-04.csv 23–33 dipakai sebagai pembanding. Uji ulang memakai alat/hitung_bab04.py, alat/hitung_contoh04b.py dan substitusi Python terpisah, termasuk rumus baru. Kecocokan numerik berlaku untuk model latihan. Titik desimal tambahan di bawah menjadi angka penjaga.

## Temuan dan uji ulang

- G3-01 · §4.5, Contoh 4.8. Kejernihan sebelumnya tidak disertai cara menguji dugaan. Tambahan kristal sejenis dan pembandingan pertumbuhan memperjelas hambatan pembentukan inti. Hasil kali ion 2,5 × 10⁻⁷ tidak mengukur persen pengendapan. Pada kesetimbangan sisa sulfat 100√(1,1 × 10⁻¹⁰)/(5 × 10⁻⁴) = 2,0976 %. Alasan pengadukan sesuai Harvey, *Analytical Chemistry 2.1*, §8.2, sekitar persamaan 8.12 (RSS di sana memakai konsentrasi, berbeda dari Qsp di sini).
- G3-02 · Contoh 4.9 dan Gambar 4.3. Skala linear lama menyamarkan keputusan pada 0,1 %. Sumbu persen logaritmik, garis bercorak, penanda dan label langsung menampilkan dua campuran secara bersamaan. Fungsi persen = 100 min(1, Ksp/([Ag⁺] × 0,010)). Ambang AgI, AgBr, AgCl berturut-turut 8,3 × 10⁻¹⁵, 5 × 10⁻¹¹, 1,8 × 10⁻⁸ M. Pada ambang terakhir, sisa iodida 0,00004611 % dan bromida 0,27778 %. Rasio kedua persamaan kejenuhan kini diturunkan. Hasil gambar baru dan lama dilihat dalam skala abu-abu. Titik sisa dan garis 0,1 % dapat dibedakan.
- G3-03 · Contoh 4.10 dan soal 26. Sebelumnya syarat awal dan arti ketelitian ambang kurang jelas. Tegaskan model ideal tanpa hidrolisis, pH awal cukup rendah dan volume tetap. Ambang Fe 1,76701, Mg 9,42563, sasaran Fe 3,10034. pH 4 memenuhi syarat. Dua desimal untuk membandingkan model. Kuis 4.5 kini membedakan dua percobaan. Ambang F⁻ 2,79285 × 10⁻⁵ M, Q setelah pengenceran 2,5 × 10⁻¹⁰ melampaui 3,9 × 10⁻¹¹.
- G3-04 · §4.6, persamaan 4.8–4.9, Contoh 4.11. Definisi aktivitas didahulukan, rasio tak berdimensi dan perbedaan skala didampingi alasan pendekatan. Rasio 1995,26 sesuai 10^3,30. pOH 2,49485 memberi pH 11,50515 dan 11,12515. Konsentrasi H⁺ 3,125 dan 7,496 × 10⁻¹² M. Tambahan pembeda pemanasan sampel dan dua larutan berkadar OH⁻ sama mengantar ke §12.8. Kuis 4.6 beserta kunci memberi 5,0119 × 10⁻⁵ M dan 1,9953 × 10⁻¹⁰ M, rasio aktivitas 15,136 bila aktivitas air mendekati satu.
- G3-05 · Gambar 4.4. Skrip hitung lama menginterpolasi 37 °C (13,6278), grafik dan latihan menggunakan 13,62. Samakan pada data latihan. Hapus interpolasi visual 50–100 °C yang dapat menyesatkan pembaca pada 60 °C. Kedua skrip menyimpan tabel suhu dan pKw. Cek ulang pH netral 7,47, 7,00, 6,81, 6,64 dan 6,13 pada 0, 25, 37, 50 dan 100 °C. Titik dan penanda diperiksa dalam abu-abu. Tambahkan pembanding IAPWS dengan kejelasan kondisi.
- G3-06 · Kotak ilmuwan menggunakan contoh eksponen 2 dan 7,07 dari makalah asli untuk menggantikan spekulasi huruf p. Otak-atik mengubah volume dahulu, lalu pH. Nilai ilustratif 3,01 × 10¹², 60,2 dan 15,12 ion adalah rerata ideal. Klaim tentang penghitungan ion langsung dari pH sel diganti dengan batas model.

## Pertanyaan dan soal

Pertanyaan 11 membandingkan ambang Ag⁺ bebas pada konsentrasi awal tiap anion. Nomor 12 diperjelas, fraksi tersisa menjadi dua kali lipat pada urutan tetap. Nomor 13 membedakan akar pangkat tiga (5,848 × 10⁻¹³ M) dari akar kuadrat (2,665 × 10⁻⁵ M). Nomor 14 memberi faktor 100. Nomor 15 netral karena kedua ion tetap sama banyak dalam model.

| Soal | Bukti uji ulang dan kriteria |
|---|---|
| 23 | Pembagian dua kedua kadar dan kuadrat klorida memberi 4 × 10⁻⁹, belum jenuh. |
| 24 | Setelah pengenceran 2,5 × 10⁻⁸. Tegaskan tidak ada pengikatan maupun protonasi dan simpulkan lewat jenuh. |
| 25 [P] | Ambang 1,8 × 10⁻⁹ dan 1,54919 × 10⁻⁵ M. Sisa klorida 0,011619 %. Tambahkan alasan akar dan uji balik Ksp, bedakan warna dari kejenuhan. |
| 26 | Ambang 3,10034 dan 5,34062. Terima pH di dalam batas dengan substitusi, hindari 3,10 sebagai pilihan tepat. |
| 27 | Rasio 1,1 × 10⁻¹⁰ terhadap 3,2 × 10⁻⁷ memberi 0,034375 % tersisa, lolos batas eksplisit. |
| 28 | Terima alasan hambatan kinetik pembentukan inti. Hapus kesan batas universal. |
| 29 | 14 − 3,20 = 10,80 dan 1,58489 × 10⁻¹¹ M. |
| 30 | 1,77828 × 10⁻¹⁰ dan 5,62341 × 10⁻⁵ M. Hasil kali 10⁻¹⁴. |
| 31 | 10³ untuk aktivitas, koreksi γ pada rasio konsentrasi dijelaskan. |
| 32 | 13,28/2 = 6,64. pH 6,8 di sisi basa menurut data yang ditentukan. |
| 33 | Tegangan, pH penyangga dan kemiringan respons dihubungkan dengan kalibrasi. |

## Sumber dan batas

- [Sørensen, 1909, Enzymstudien II](https://knowledge.electrochem.org/estir/hist/hist-55-Sorensen-1.pdf), hlm. 131 dan 134–135, serta [Science History Institute](https://www.sciencehistory.org/education/scientific-biographies/soren-sorensen/), bagian At the Carlsberg Laboratory.
- [IUPAC P04524](https://goldbook.iupac.org/terms/view/P04524), rumus terlihat di cuplikan penelusuran, sesuai catatan SUMBER.md. [IAPWS R11-24](https://iapws.org/public/documents/5pjeC/Kw-2024.pdf), hlm. 6 Tabel 3 baris tekanan jenuh. Pada 50 °C nilai 13,26 berbeda dari data latihan 13,28. Tabel IAPWS bukan sumber deret angka latihan.
- Terbuka untuk koordinator umum, asal primer seluruh deret pKw lama 0–100 °C di dua skrip dan kondisi tetapan Lampiran B belum terverifikasi secara menyeluruh. Tinjau konsistensi lintas jilid sebelum mengubah seluruh deret. Bukti uji grafik mencakup PNG pada ukuran baca, belum cetak akhir.
