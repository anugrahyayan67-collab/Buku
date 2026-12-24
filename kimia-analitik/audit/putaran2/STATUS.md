# Kimia Analitik 1 · Catatan pemeriksaan Bab 1–18

**14 Desember 2026 · Draf induk gabungan**

Semua bab sudah tergabung. Bab 11–18 pada kiriman terakhir identik dengan sumber kiriman sebelumnya. Paket terakhir menambahkan Bab 9–10. Seluruh 1.202 pasangan soal dan kunci cocok dengan berkas pemeriksaan setelah penanda dan ID rujukan diselesaikan. Pencocokan teks ini tidak menguji ulang setiap kesimpulan ilmiah.

| Bab | Soal ditelaah | Dengan hitungan pembanding | Contoh perbaikan |
|---|---:|---:|---|
| 1 | 92 | 66 | Skala sampel, angka penting, kalibrasi pipet dan labu, syarat selektivitas |
| 2 | 91 | 61 | Arah uji F dan uji t, korelasi pengenceran, pembulatan, keputusan statistik |
| 3 | 68 | 35 | Perencanaan sampling, residu, grafik deteksi, peluang pola pada kartu kendali |
| 4 | 67 | 52 | Aktivitas, kelarutan PbCl₂, konversi gram ke miligram, fraksi kompleks |
| 5 | 71 | 58 | Kelarutan bersyarat, ligan, kapasitas penyangga, fraksi dan diagram log |
| 6 | 73 | 37 | Neraca kromat, kelarutan perak halida campuran, pH akhir magnesium, blanko |
| 7 | 69 | 52 | Koloid, kelarutan, neraca pengotor, faktor gravimetri dan batas galat |
| 8 | 62 | 53 | Galat titik akhir, pembakuan, regresi, volume indikator dan basis massa |
| Subtotal 1–8 | 593 | 414 | Catatan di audit/putaran2 |
| 9–18 | 609 | Lihat CSV tiap bab | Catatan di audit/akun-B |
| Total 1–18 | 1.202 | — | 228 pembahasan terpilih |

## Apa yang sudah berubah

- **Bab 1, subbab 1.5 dan soal 27.** Satu gram air masuk skala makro. Contoh pembanding 50 µL memperlihatkan kadar tetap saat massa sampel berubah. Koefisien 0,0032 menghasilkan galat 1,002 % sehingga tidak memenuhi syarat di bawah 1 %.
- **Bab 1, soal 81–82.** Menyimpan angka penjaga menghasilkan 25,016 mL dan 249,46 mL. Keputusan tentang toleransi tetap sama dalam model latihan.
- **Bab 2, subbab 2.11 dan soal 79.** Untuk uji satu sisi, tentukan pembilang dari hipotesis sebelum melihat hasil. Contoh tandingan dan petunjuk Lampiran F kini selaras. Soal 41 membandingkan 0,36 % untuk galat independen dengan 0,62 % jika setiap alat mengulangi penyimpangan yang sama.
- **Bab 3, Contoh 3.2.** Sebanyak 37 sampel masih memberi setengah lebar 2,0005 %. Target 2 % memerlukan 38 dalam model ini. Gambar 3.8 yang baru memperlihatkan dua luas negatif palsu ketika ambang tetap. Soal 66 membedakan satu sisi tertentu dari kedua kemungkinan sisi.
- **Bab 4, soal 20.** Pembahasan baru menguji tebakan 0,0017 M dengan memasukkannya kembali ke hasil kali ion. Dengan tambahan klorida dari pelarutan, diperoleh 0,0015964 M atau sekitar 0,44 g/L. Jumlah pembahasan terpilih seluruh buku kini 228.
- **Bab 5.** Soal 17 membedakan ambang hitungan dari pilihan pH dua desimal. Soal 25 memisahkan pengikatan ligan dari pengaruh spesies minor. Soal 68 membedakan batas galat titik tengah dari lebar selang. Angka audit menggunakan model ideal dan konstanta dalam naskah. Jalankan python audit/putaran2/bab05.py dengan NumPy dan SciPy untuk membangun ulang CSV.
- **Bab 6.** Soal 12 menghitung Cl⁻ dari pelarutan PbCl₂. Soal 45 dan 49 menghitung Cr yang tersisa setelah pengendapan. Soal 64 memakai neraca perak bersama. Contoh 6.7 meninjau perubahan pH saat Mg(OH)₂ mengendap. Nilai pada model ideal bukan hasil validasi percobaan.
- **Bab 7.** Soal 19 memakai lapisan luar kubus. Soal 48 dan 63 memakai massa molar tanpa pembulatan antara. Soal 68 memerlukan 5 kg sampel. Soal 69 memisahkan batas galat dari ketidakpastian baku.
- **Bab 8.** Soal 12 memisahkan konsumsi blanko dan bias pH. Soal 49–52 membedakan lebar transisi, batas volume dan perubahan kemiringan. Soal 57–58 menggunakan massa larutan. Istilah galat titrasi dan molalitas diperiksa melalui IUPAC Gold Book T06389 dan M03970.
- **Pemeriksaan lintas bab.** Perbaikan terbatas mencakup asumsi sulfida pada 6.3, penguraian bertahap pada Contoh 7.9 serta ringkasan reaksi Bab 6, 7, 10, 11 dan 13. Setiap langkah penguraian pada termogram sekarang menunjukkan padatan yang tersisa dan gas yang lepas.

## Bukti dan batas pemeriksaan

Untuk Bab 9–18, buka audit/akun-B/Bab-XX.csv dan Bab-XX.md. Indeks gabungan audit/Indeks-1202.csv dibuat dengan python3 audit/cocokkan_soal.py. Nomor subbab pada pengantar Bab 13 dan 16 diberi keterangan agar tidak dianggap nomor persamaan. Ilustrasi pembuka 14 mempertahankan semua partikel.

Setiap lampiran memperoleh contoh pemakaian. Data AgCl, AgBr, AgI, AgSCN, Ag₂CrO₄, AgIO₃, NH₄⁺, HCrO₄⁻, Ag–NH₃ dan Fe–SCN dicocokkan dengan catatan Bab 10. Angka 9,25 pada model amonia adalah pendekatan yang dinyatakan dalam soal.

Buka folder kimia-analitik/audit/putaran2. Berkas Bab-01.csv sampai Bab-08.csv memuat pertanyaan, kunci terbaru, nilai pembanding bila relevan dan dasar pemeriksaan. Angka pembanding dapat mencakup besaran antara atau hasil model yang lebih teliti. Tanda pisah menunjukkan telaah tanpa keluaran angka. Skrip angka.py (Bab 1–4), bab05.py (Bab 5) bab06.py (Bab 6), bab07.py (Bab 7) dan bab08.py (Bab 8) menghitung dari data yang ditulis ulang secara independen. Kecocokan makna dan pembulatan dinilai secara editorial, tidak diuji otomatis pada setiap kata kunci.

Lampiran.csv memuat 626 pemeriksaan yang sesuai pada ketelitian cetak. Ada 29 massa molar, 49 konversi Ksp, 46 konversi Ka, delapan penjumlahan log tetapan pembentukan, serta 494 nilai statistik. Untuk 24 angka Dixon digunakan Tabel I Rorabacher. Ini menguji hubungan antarangka dan pembulatan. Asal eksperimental setiap tetapan dan kesesuaian semua medium masih perlu ditinjau.

Reaksi.csv memuat 461 segmen. Sebanyak 285 lolos uji simbol atom dan muatan. Segmen lain mencakup penggalan reaksi dan panah narasi sehingga perlu dibaca dalam konteks. Uji ini tidak menentukan nilai potensial elektrode.

Uji struktur dan regenerasi mencakup 198 subbab, 378 contoh, 1.202 soal, 228 pembahasan dan 96 gambar isi. Semua 38 skrip hitung berjalan. Penanda desimal bertitik pada pemeriksaan ejaan mencakup pemisah ribuan dan nomor metode EPA 200.8. Sebelum penerbitan, tinjau kembali sumber primer tetapan, kondisi penggunaan, rujukan sejarah, prosedur keselamatan dan hasil tata letak PDF.

## Rujukan yang dipakai pada putaran ini

- [NIST, uji F](https://www.itl.nist.gov/div898/handbook/eda/section3/eda359.htm) dan [uji Grubbs](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/grubtest.htm).
- [Rorabacher, 1991, Tabel I](https://doi.org/10.1021/ac00002a010) untuk Dixon dua sisi.
- [EPA 200.8 §8](https://www.epa.gov/sites/default/files/2015-06/documents/epa-200.8.pdf), [EPA 1631E](https://www.epa.gov/sites/default/files/2015-08/documents/method_1631e_2002.pdf) dan [40 CFR 136.3 Tabel II](https://www.law.cornell.edu/cfr/text/40/136.3) sebagai contoh metode untuk air. Ikuti metode dan prosedur laboratorium yang berlaku setempat.
- [VIM 5.14](https://jcgm.bipm.org/vim/en/5.14.html) untuk CRM. [IUPAC](https://goldbook.iupac.org/terms/view/S05909) untuk konsentrasi standar dan [pH](https://goldbook.iupac.org/terms/view/P04524).
- [May dkk., 2018](https://doi.org/10.1039/C8CC00187A) untuk batas penafsiran sulfida bebas dalam air.
