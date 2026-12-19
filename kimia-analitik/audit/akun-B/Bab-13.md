# Catatan penyunting akun B · Bab 13 Titrasi Redoks

## Arahan Septian untuk penyuntingan berikutnya

Perhatikan kelancaran **dari satu kalimat ke kalimat berikutnya di dalam paragraf**, termasuk saat penjelasan memasuki perhitungan. Baca paragraf dengan suara wajar. Bila pembaca harus menebak sendiri hubungan dua kalimat, kembalikan penjelasan yang hilang. Gunakan hasil pengamatan atau hitungan yang baru diperoleh untuk menjelaskan mengapa kita perlu mengambil langkah berikutnya. Menambahkan kata sambung saja belum tentu menyelesaikan masalah.

Pada pembuka, ruang kecil di atas air dalam botol menjadi alasan membahas pertukaran gas. Dari kemungkinan berubahnya kadar oksigen, pembaca sampai pada alasan fiksasi. Pada Contoh 13.6, volume titran untuk alikuot Walden menjelaskan sebagian dari volume yang diperlukan untuk alikuot Jones. Selisih keduanya baru dihubungkan dengan titanium setelah asal Fe²⁺ tambahan dijelaskan. Pada 13.7, dua labu yang warna birunya muncul dan menghilang pada tahap berbeda memperkenalkan iodimetri dan iodometri.

## Inventaris sebelum dan sesudah

| Unsur | Awal | Hasil |
|---|---:|---:|
| Subbab | 9 | 9 |
| Contoh | 20 | 20 |
| Persamaan bernomor | 3 | 3 |
| Kuis cepat | 9 | 9 |
| Pertanyaan konsep | 33 | 33 |
| Soal dan kunci | 52 | 52 |
| Pembahasan terpilih | 14 | 14 |
| Gambar isi | 2 | 2 |
| Otak-atik | 2 | 2 |
| Jejak ilmuwan | 2 | 2 |

Berkas yang disunting di bab13 meliputi a-kurva.md, b-pereaksi.md, c-iodo.md, _akhir.md, _soal.txt dan fig/ce-fe.png. z-akhir.md dihasilkan kembali. fig/bias-tetap.png ikut dalam paket tanpa perubahan. Berkas pendamping di audit/akun-B terdiri atas Bab-13.md, Bab-13.csv, hitung13.py dan gambar13.py. Panduan, status, lampiran, CSS, gambar pembuka bersama, alat pembuat gambar bersama dan bab lain tetap utuh.

## Pemeriksaan ilmiah

Bab-13.csv memuat satu baris per soal termasuk dasar penilaian, pembanding, status, tindakan, soal dan kunci akhir. Dari akar buku jalankan python3 audit/akun-B/hitung13.py untuk mereproduksi hasil numeriknya. Angka pertama pada tiap baris menyatakan nomor soal. C adalah contoh, O adalah Otak-atik dan K adalah kuis. Keluaran menyimpan angka tambahan, bertitik desimal. Nilai s adalah 0,05916 V pada 25 °C. Massa dalam mg, jumlah dalam mmol, volume dalam mL, molaritas dalam mol/L kecuali jika dicantumkan lain. Data latihan tidak dimaksudkan sebagai hasil pengujian sampel nyata.

### Kurva, kesetimbangan dan titik akhir

- Untuk 13.1–13.2 dan soal 1, 2, 5, 7, 8, 12, pemeriksaan numerik menyamakan fraksi analit teroksidasi dengan volume relatif titran dikalikan fraksi titran tereduksi. Persamaan diselesaikan dengan metode bagi dua. Cara ini tetap berlaku dekat ekuivalen saat pendekatan pereaksi habis mulai kurang baik. Gambar 13.1 memakai hubungan balik V(E) dengan 6 000 titik, bukan interpolasi melintasi daerah ekuivalen. Uji monoton dan tiga titik 12,50, 25,00 dan 50,00 mL ada di gambar13.py. Periksa pita feroin 1,00084–1,11916 V, label mL dan arah potensial naik. Skrip hanya menulis ce-fe.png. Jalankan python3 audit/akun-B/gambar13.py dengan NumPy dan Matplotlib. Saat menggabungkan proyek, selaraskan bagian kurva alat/gambar/bab13.py agar pembuatan ulang edisi tidak mengembalikan versi awal.
- Pada 13.1, rentang 24,90–25,10 mL memberi kenaikan 0,47638 V. Otak-atik pertama dengan potensial titran 1,00 V memberi perubahan sekitar 0,04586 V. Selisih 0,355 V menyatakan syarat fraksi sisa untuk model yang diberikan, bukan batas universal bagi semua indikator. Volume dalam perhitungan konsentrasi hanya saling menghapus untuk rasio dan medium yang sesuai. Istilah simetris di sini merujuk pada posisi potensial dalam lonjakan seperti dijelaskan pada 13.2.
- Pada 13.3, −log 0,300 = 0,52288 dan E ekuivalen 1,32792 V. Untuk dikromat, volume perhitungan 50,020 mL dan koreksi potensial positif karena 2[Cr³⁺]/(1 M) lebih kecil daripada satu pada pH nol. Perhitungan ini mengisolasi pengaruh proton, dengan acuan Fe ditahan tetap sesuai data latihan. Potensial formal dalam larutan nyata memerlukan medium yang sesuai.
- Pada 13.4, 0,84 V dipakai sebagai titik tengah indikator. Rasio besi sekitar 506,44. Pada 13.5, definisi galat ialah 100 kali (volume akhir/volume ekuivalen − 1). Kedua arah memerlukan titran berlebih sehingga tanda keduanya positif. Hasil eksak model +0,0003736 % mengabaikan konsumsi indikator, ukuran tetes dan galat alat. Di soal 15, potensial warna justru di bawah potensial ekuivalen dan hasilnya negatif. Soal 8 dan 15 menyatakan asumsi lintas medium secara eksplisit.

### Perlakuan awal dan titran

- 13.6 semula menyatakan 0,5000 g dibagi menjadi dua bagian yang masing-masing mewakili 0,5000 g. Massanya diperbaiki menjadi 1,0000 g sebelum pembagian untuk mempertahankan basis kedua titrasi beserta hasilnya. Asumsi pengendalian klorida ditambahkan. Soal 17 memakai dua bagian 0,2000 g. Ce(IV) menerima elektron. 13.7 menggunakan dua sumber permanganat yang dibedakan melalui neraca FAS.
- Pada 13.8, 35,62 mL ditafsirkan sebagai volume bersih karena naskah awal tidak menyebut apakah blangko sampel telah diperhitungkan. Hasilnya 40,05 % sebagai CaO. Jika 35,62 mL merupakan volume mentah dan blangko sampel sama dengan 0,03 mL, hasil alternatif ialah 40,02 %. Kedua skenario dicetak skrip. Otak-atik warna memberi 0,125 % dan 2,5 %. Di 13.9 neraca elektron memeriksa kembali perhitungan berurutan.
- 13.10–13.11 membedakan massa unsur, bentuk oksida dan garam. Kadar setara Fe₂O₃ bukan identifikasi mineral. Contoh tablet merupakan latihan yang disederhanakan. Pembanding farmakope adalah bahan besi(II) fumarat dan memakai serium(IV) amonium sulfat. Contoh tablet dengan Ce(SO₄)₂ tidak dimaksudkan sebagai salinan monografi atau keputusan penerimaan produk.
- 13.12 membedakan larutan tiosulfat 0,02500 dan 0,1000 M. Ksp CuI dari Lampiran B dan potensial satu elektron dari Lampiran E memberi 0,86292 V untuk Cu²⁺ + I⁻ + e⁻ ⇌ CuI. Pada 13.13 dan soal 41, log K = −0,811 untuk reaksi yang tertulis, sedangkan log K′ = log K + 2 pH bila kedua asam dianggap tak terdisosiasi. Nilai pada pH tinggi tidak berlaku langsung untuk arsen total. Di soal 40 dipakai konsentrasi iodida bebas.
- Pada 13.14 tiga Br₂ dibentuk per bromat dan tiga Br₂ dikonsumsi per fenol. Soal 42 memerlukan enam Br₂ per Al. Pada 13.15, 150,0 mg × 0,1566 = 23,49 mg air. Titer 4,97669 mg/mL memberikan 1,25413 % sebelum pembulatan. Soal 44 menilai kecukupan volume terhadap sasaran yang dinyatakan, tanpa menganggap kulometri selalu lebih teliti.

### Analisis air dan vitamin C

- 13.16 membedakan tiga volume dan menjelaskan faktor 8 000 dari 8 mg O₂ per mmol elektron. 13.17 membedakan volume sampel semula dari alikuot hasil fiksasi. Oksida terhidrasi Mn(IV) ialah model neraca. Bentuk Mn(III) juga digunakan dalam uraian metode lain. Satu O₂ setara empat elektron dan empat tiosulfat selama oksidasi serta pelepasan iodin kuantitatif.
- 13.18 dan soal 49 serta 52 menggunakan model tanpa koreksi benih. Tidak ada petunjuk kerja untuk menumbuhkan organisme. Dua kriteria DO tidak menggantikan pengendalian mutu metode. Rasio BOD₅/COD tidak menentukan fraksi massa zat yang terurai atau kecukupan rancangan pengolahan. Tidak ditarik kesimpulan kepatuhan baku mutu.
- 13.19 memberi 376,0162 mg per tablet. Pada 13.20 dan Gambar 13.2, A berisi 376 mg askorbat, B 352 mg dan 24 mg ekuivalen pengganggu. Keduanya naik menjadi 416 mg setelah penambahan 40 mg. Label, warna, legenda dan arah batang sudah dicocokkan. Sumber asli gambar ini tetap pada bagian bias-tetap di alat/gambar/telaah.py. Perolehan kembali 100 % tidak meniadakan bias +6,82 % pada B.

## Kriteria pemeriksaan pertanyaan konsep

| Nomor | Dasar jawaban |
|---|---|
| 1–4 | Pertukaran elektron pada Pt, acuan pengukuran, pasangan yang jumlahnya diketahui, perubahan rasio, respons permukaan dan laju reaksi di larutan. |
| 5–7 | Kalikan persamaan Nernst dengan n masing-masing. Uji rasio berbalikan pada ekuivalen, pengaruh proton dan faktor stoikiometri. Bedakan titik belok dari ekuivalen dan syarat pemisahan dua lonjakan. |
| 8–10 | Hubungkan rasio warna 10 dan 0,1 dengan rentang potensial. Fosfat mengurangi fraksi Fe(III) bebas sehingga indikator berubah ketika sisa Fe(II) lebih kecil. |
| 11–13 | Nilai ketuntasan reduksi dan hilangnya pereaksi sisa secara terpisah. Periksa peran blangko, bahan acuan dan reoksidasi oleh udara. |
| 14–18 | Bedakan konsentrasi ambang warna dari galat relatif volume. Periksa MnO₂, pembakuan, kemurnian endapan CaC₂O₄, autokatalisis dan oksidasi klorida terinduksi. |
| 19–21 | Toleransi klorida bersyarat, kompleksasi Ce(IV) relatif terhadap Ce(III), serta selektivitas kinetik terhadap fumarat. |
| 22–25 | Telusuri sumber iodin dan titik akhir. Ksp CuI mengubah kecenderungan reduksi. Periksa pertukaran dengan udara, penguapan, adsorpsi, hidrolisis dan reaksi samping pada pH ekstrem. |
| 26–28 | Telusuri brom sisa sampai ke tiosulfat. Uji titer dan jumlah air dalam KF. Pembentukan air dan konsumsi iodin memberi bias positif, pembentukan iodin oleh oksidator dapat memberi bias negatif. |
| 29–33 | Bedakan katalis, penopeng dan blangko. Periksa neraca empat elektron, keterbatasan selektivitas askorbat, perbedaan DO, BOD dan COD serta suhu, salinitas dan tekanan untuk kejenuhan. |

## Rujukan dan batas pemeriksaan

Acuan internal meliputi SUMBER.md bagian Bab 13, Lampiran A, B dan E, pembahasan blangko di Bab 2, gravimetri di Bab 7, titrasi Bab 8–11, potensial formal, tetapan bersyarat, skala pembanding dan kulometri di Bab 12, serta pengantar pemisahan di Bab 14. Bacaan lanjut dipertahankan. Daftar berikut menyatakan bagian yang ditelusuri, termasuk cuplikan terindeks dan metadata, tanpa menyiratkan pembacaan penuh semua buku atau standar.

- [Winkler 1888](https://doi.org/10.1002/cber.188802102122), nama penulis, tahun dan judul. [ISO 5813:1983](https://www.iso.org/standard/11959.html), judul dan lingkup iodometri. [University of Rhode Island](https://web.uri.edu/wp-content/uploads/sites/1667/Field-SOPs.pdf#page=28), reaksi modifikasi azida.
- [Harvey 9.4](https://chem.libretexts.org/%40api/deki/pages/165348/pdf/9.4%253A%2BRedox%2BTitrations.pdf#page=17), tabel reduktor Jones dan Walden, khususnya VO₂⁺ dan VO²⁺. [Tabel 9.16](https://agora.cs.wcu.edu/~huffman/include/Chapter9.pdf#page=79), indikator termasuk metilena biru. Data warna dan potensial feroin dibandingkan dengan Lampiran E.2. Nilai indikator merupakan angka acuan yang dipengaruhi medium.
- [Fowler dan Bright](https://nvlpubs.nist.gov/nistpubs/jres/15/jresv15n5p493_A1b.pdf#page=1), ringkasan prosedur 90–95 %, 25–30 °C dan 55–60 °C. [Kajian mekanisme permanganat–oksalat](https://pubmed.ncbi.nlm.nih.gov/23676000/), abstrak mengenai kompleksitas autokatalisis. [Selected Methods of Analysis, 38H](https://sites.usm.edu/electrochem/Analytical%20Chemistry/Chapt%2038-experiemnts/Chapter%2038%20slected%20Methods%20of%20Analysis.pdf#page=40), adsorpsi iodin pada CuI.
- [The International Pharmacopoeia, edisi 12](https://digicollections.net/phint/pdf/b/6.1.152.Ferrous-fumarate-%28Ferrosi-fumaras%29.pdf#page=2), bagian Assay, 16,99 mg per mL larutan Ce(IV) 0,1 M. [OSHA](https://www.osha.gov/hexavalent-chromium/health-effects), bahaya Cr(VI).
- [Fischer 1935](https://doi.org/10.1002/ange.19350482605), data bibliografis ditelusuri lewat sitasi sekunder [ChemistrySelect](https://doi.org/10.1002/slct.202505906). [Metrohm](https://www.metrohm.com/content/dam/metrohm/shared/documents/monographs/81085089EN.pdf#page=5), metil sulfit dan pengaruh keasaman. [Tanya jawab KF](https://www.metrohm.com/en_us/service/metrohm-training/karl-fischer-titration/faqs---karl-fischer-titration.html), gangguan metanol.
- [EPA 410.3](https://www.epa.gov/sites/production/files/2015-08/documents/method_410-3_1978.pdf#page=3), bagian 6–7 mengenai feroin, klorida dan refluks dua jam. Metode ini khusus air berkadar garam tinggi, digunakan hanya untuk pembandingan tahapan. [USGS bab 7](https://pubs.usgs.gov/twri/twri9a7/twri9a7_NFMChap7.pdf#page=23), §7.0.3 dan perhitungan di hlm. 31 untuk syarat DO dan fraksi pengenceran. [California Water Boards](https://www.waterboards.ca.gov/water_issues/programs/swamp/docs/cwt/guidance/3110en.pdf#page=2), tabel kejenuhan terhadap suhu.

Belum diverifikasi penuh terhadap dokumen primer ialah rincian biografi kedua ilmuwan, mekanisme rinci Zimmermann–Reinhardt, nilai kelarutan I₂ dan tetapan I₃⁻ pada tiap kekuatan ion, serta spesiasi lengkap padatan Winkler. Nilai 700 dan 1,3 × 10⁻³ M dipertahankan sebagai pendekatan sesuai data proyek. Standar lengkap dan prosedur tiap matriks tidak divalidasi melalui percobaan. Untuk penyusun induk, bedakan monografi bahan dan tablet pada catatan sumber. Pertahankan K′ untuk besaran bersyarat di Bab 12–13. Tidak ada perubahan pada lampiran induk.

## Pengujian akhir

Dari Buku/kimia-analitik dijalankan python3 alat/soal.py bab13 dan python3 audit/periksa_proyek.py. Terbentuk 52 soal. Struktur proyek dan tautan gambar lolos. Pemeriksaan tambahan membandingkan penanda kotak, judul subbab, persamaan bernomor, jalur gambar dan ID sumber sebelum serta sesudah. Semua 52 pasangan pertanyaan latihan dan jawaban diperiksa terhadap CSV dan z-akhir.md. Semua 14 penanda [P] memiliki pembahasan sesuai nomor dan diurutkan kembali. Salinan Word dibuka dengan python-docx dan dirender melalui LibreOffice menjadi 57 halaman pada lingkungan pemeriksaan. Terdapat 8 tabel, 3 gambar termasuk pembuka dan 31 objek matematika. Halaman sampel ditinjau secara visual dan tanda pemformatan yang sempat terbawa pada keterangan grafik sudah dihilangkan. Tata letak akhir PDF dan HTML tetap ditangani saat penggabungan edisi.
