# Kimia Analitik 1 · Catatan pemeriksaan Bab 1–4

**13 Desember 2026 · Titik berhenti atas permintaan Septian**

Proyek tetap lengkap dengan 18 bab dan enam lampiran. Gunakan ZIP ini sebagai salinan kerja terbaru. Pemeriksaan mendalam soal berhenti setelah Bab 4. Nomor berikutnya ialah Bab 5 soal 1. Jangan menandai buku sebagai edisi final.

| Bab | Soal ditelaah | Dengan hitungan pembanding | Contoh perbaikan |
|---|---:|---:|---|
| 1 | 92 | 66 | Skala sampel, angka penting, kalibrasi pipet dan labu, syarat selektivitas |
| 2 | 91 | 61 | Arah uji F dan uji t, korelasi pengenceran, pembulatan, keputusan statistik |
| 3 | 68 | 35 | Perencanaan sampling, residu, grafik deteksi, peluang pola pada kartu kendali |
| 4 | 67 | 52 | Aktivitas, kelarutan PbCl₂, konversi gram ke miligram, fraksi kompleks |
| Total | 318 | 214 | 884 soal tersisa untuk pemeriksaan per nomor |

## Apa yang sudah berubah

- **Bab 1, subbab 1.5 dan soal 27.** Satu gram air masuk skala makro. Contoh pembanding 50 µL memperlihatkan kadar tetap saat massa sampel berubah. Koefisien 0,0032 menghasilkan galat 1,002 % sehingga tidak memenuhi syarat di bawah 1 %.
- **Bab 1, soal 81–82.** Menyimpan angka penjaga menghasilkan 25,016 mL dan 249,46 mL. Keputusan tentang toleransi tetap sama dalam model latihan.
- **Bab 2, subbab 2.11 dan soal 79.** Untuk uji satu sisi, tentukan pembilang dari hipotesis sebelum melihat hasil. Contoh tandingan dan petunjuk Lampiran F kini selaras. Soal 41 membandingkan 0,36 % untuk galat independen dengan 0,62 % jika setiap alat mengulangi penyimpangan yang sama.
- **Bab 3, Contoh 3.2.** Sebanyak 37 sampel masih memberi setengah lebar 2,0005 %. Target 2 % memerlukan 38 dalam model ini. Gambar 3.8 yang baru memperlihatkan dua luas negatif palsu ketika ambang tetap. Soal 66 membedakan satu sisi tertentu dari kedua kemungkinan sisi.
- **Bab 4, soal 20.** Pembahasan baru menguji tebakan 0,0017 M dengan memasukkannya kembali ke hasil kali ion. Dengan tambahan klorida dari pelarutan, diperoleh 0,0015964 M atau sekitar 0,44 g/L. Jumlah pembahasan terpilih seluruh buku kini 228.
- **Pemeriksaan lintas bab.** Perbaikan terbatas mencakup asumsi sulfida pada 6.3, penguraian bertahap pada Contoh 7.9 serta ringkasan reaksi Bab 6, 7, 10, 11 dan 13. Setiap langkah penguraian pada termogram sekarang menunjukkan padatan yang tersisa dan gas yang lepas.

## Bukti dan batas pemeriksaan

Buka folder kimia-analitik/audit/putaran2. Berkas Bab-01.csv sampai Bab-04.csv memuat pertanyaan, kunci terbaru, nilai pembanding bila relevan dan dasar pemeriksaan. Angka pembanding dapat mencakup besaran antara atau hasil model yang lebih teliti. Tanda pisah menunjukkan telaah tanpa keluaran angka. Skrip angka.py menghitung dari data yang ditulis ulang secara independen. Kecocokan makna dan pembulatan dinilai secara editorial, tidak diuji otomatis pada setiap kata kunci.

Lampiran.csv memuat 626 pemeriksaan yang sesuai pada ketelitian cetak. Ada 29 massa molar, 49 konversi Ksp, 46 konversi Ka, delapan penjumlahan log tetapan pembentukan, serta 494 nilai statistik. Untuk 24 angka Dixon digunakan Tabel I Rorabacher. Ini menguji hubungan antarangka dan pembulatan. Asal eksperimental setiap tetapan dan kesesuaian semua medium masih perlu ditinjau.

Reaksi.csv mencatat hasil pembacaan panah di seluruh naskah. Sebanyak 262 segmen lolos uji simbol atom dan muatan, termasuk 48 setengah reaksi Tabel E.1. Ada pengulangan. Panah urutan, pertanyaan yang memang belum setara, lambang umum, dan rumus yang terpotong saat dibaca mesin dapat menghasilkan selisih atau catatan di luar pola. Angka potensial belum semuanya diverifikasi terhadap sumber primer.

Pemeriksaan struktur terakhir menemukan 198 subbab, 378 contoh, 1.202 soal, 228 pembahasan terpilih dan 88 gambar isi. Pemeriksa desimal menandai 200.8 yang merupakan nomor metode EPA. Pada versi terakhir setelah Bab 4, pengujian struktur dijalankan tanpa regenerasi penuh seluruh skrip. Naskah ini belum mencakup verifikasi baris demi baris semua uraian, sejarah, ilustrasi, prosedur keselamatan dan soal Bab 5–18. Catatan TELAAH.md adalah rekaman putaran sebelumnya.

## Rujukan yang dipakai pada putaran ini

- [NIST, uji F](https://www.itl.nist.gov/div898/handbook/eda/section3/eda359.htm) dan [uji Grubbs](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/grubtest.htm).
- [Rorabacher, 1991, Tabel I](https://doi.org/10.1021/ac00002a010) untuk Dixon dua sisi.
- [EPA 200.8 §8](https://www.epa.gov/sites/default/files/2015-06/documents/epa-200.8.pdf), [EPA 1631E](https://www.epa.gov/sites/default/files/2015-08/documents/method_1631e_2002.pdf) dan [40 CFR 136.3 Tabel II](https://www.law.cornell.edu/cfr/text/40/136.3) sebagai contoh metode untuk air. Ikuti metode dan prosedur laboratorium yang berlaku setempat.
- [VIM 5.14](https://jcgm.bipm.org/vim/en/5.14.html) untuk CRM. [IUPAC](https://goldbook.iupac.org/terms/view/S05909) untuk konsentrasi standar dan [pH](https://goldbook.iupac.org/terms/view/P04524).
- [May dkk., 2018](https://doi.org/10.1039/C8CC00187A) untuk batas penafsiran sulfida bebas dalam air.
