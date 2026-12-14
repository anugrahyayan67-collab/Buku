# Bab 11 · Titrasi Kompleksometri

**Status 13 Desember 2026.** Penyuntingan sumber, latihan, kunci, grafik dan telaah setiap nomor sudah mencapai Bacaan lanjut setelah pembahasan soal 60. Status ini berlaku untuk revisi isi. Verifikasi sumber eksperimen dan validasi laboratorium yang masih terbuka tercantum di bawah. Cetak PDF dan HTML buku ditangani terpisah. Tahap naskah berikutnya ialah Bab 12, Sel Elektrokimia dan Potensial Elektrode.

## Inventaris dan integrasi

| Isi | Sebelum | Sesudah |
|---|---:|---:|
| Subbab | 10 | 10 |
| Contoh bernomor | 22 | 22 |
| Kuis cepat beserta jawaban | 10 | 10 |
| Pertanyaan konsep | 33 | 33 |
| Soal dan kunci | 60 | 60 |
| Pembahasan terpilih | 16 | 16 |
| Gambar isi | 4 | 4 |
| Otak-atik | 3 | 3 |
| Jejak ilmuwan | 2 | 2 |

Berkas sumber yang disunting ada di bab11, yaitu a-kelat.md, b-kurva.md, c-terapan.md, _akhir.md dan _soal.txt. Berkas z-akhir.md dibuat dari dua sumber terakhir. Keempat PNG tetap di fig dengan nama semula. Salinan baca Word memuat juga gambar pembuka b11.png dari edisi/_kerja/pembuka. Aset bersama itu tidak perlu diganti di naskah induk.

Di audit/akun-B, Bab-11.csv menyandingkan setiap soal, kunci revisi, metode, hasil pembanding, status dan tindakan. “Sesuai” berarti kunci dan pertanyaan dapat dipertahankan pada asumsi bab. “Disunting” mencakup perubahan redaksi. Status pembandingan angka tidak menjamin asal eksperimen. hitung11.py menghitung dari masukan tersendiri tanpa membaca kunci atau skrip penulis. Keluaran mentahnya memakai titik desimal. gambar11.py adalah versi khusus bab ini yang dapat diedit. Skrip hanya menulis empat PNG Bab 11. Jalankan dari Buku/kimia-analitik.

```bash
python3 audit/akun-B/hitung11.py
python3 audit/akun-B/gambar11.py
python3 alat/soal.py bab11
python3 audit/periksa_proyek.py
```

Setelah penggabungan, hindari menjalankan alat/hitung_soal11.py pada sumber kerja sebelum perubahan soal dipindahkan ke pembuatnya. Versi lama dapat menimpa _soal.txt. Skrip gambar lama juga akan memulihkan gaya sebelumnya. Tim induk dapat membandingkan gambar11.py dengan alat/gambar/bab11.py. Tidak ada perubahan pada panduan, alat bersama, lampiran, CSS, status atau bab lain.

## Pemeriksaan konsep, angka dan batas model

Distribusi dihitung mulai dari ligan terdeprotonasi. Kalikan tiap bobot dengan 10 pangkat (pKa − pH) menuju bentuk berikutnya, lalu normalkan jumlah bobot. Untuk kurva, hitung ligan bebas y dari y + Σ CᵢKᵢy/(1+Kᵢy) = C ligan total dengan bagi dua. Metode ini juga berlaku pada dua logam. Skrip gambar menggunakan akar kuadrat stabil untuk satu logam. Cek volume balik dengan mencari volume dari hasil pM, tanpa langsung memakai (11.5).

| Contoh 11 | Pemeriksaan independen dan keputusan |
|---|---|
| 1 | −RT ln β dan (ΔH−ΔG)/T memberi −37,387 dan −60,619 kJ/mol, −66,79 dan +13,82 J/(mol·K). Kontribusi entropi berlaku untuk pasangan ini. Rasio fraksi bebas Cd pada empat kadar ialah 734,3, 73 418, 2,659 juta dan 41 686. |
| 2 | Neraca NH₃ bebas dan terikat memberi 0,00932773 M pada total 0,04 M. pCu 4,994, 6,343, 7,197. Fraksi CuL₃ 0,6857. |
| 3 | 3,684 mmol × 49,008 mg/mmol per 10,00 mL memberi 18,05455 g/L. Gunakan massa Lampiran A sebelum pembulatan. |
| 4 | Fraksi Y⁴⁻ pada pH 10 dan 5 ialah 0,298994 dan 2,93066 × 10⁻⁷. Penyebut hanya EDTA yang tidak mengikat logam. |
| 5 | Mn sampai Zn dalam urutan D.2 memberi −79,28, −81,62, −93,90, −105,03, −107,20 dan −94,18 kJ/mol. Ca lebih menguntungkan 10,62 kJ/mol dibanding Mg. Penggunaan tetapan konsentrasi hanya taksiran ΔG°. |
| 6 | 3,7224 g sebelum pembulatan. Dari alikuot didapat 0,01006137 M. Kontaminasi logam dalam titran menurunkan kapasitas efektif dan tidak menjelaskan hasil yang lebih tinggi. |
| 7 | Setelah 1 mmol H⁺, pH 9,1097 dan 9,7549. Pasangan log K′ Ca/Mg 9,366/7,506 dan 9,940/8,080. Model bufer memakai jumlah formal. |
| 8 | Akar positif neraca Ca memberi 8,653 × 10⁻⁷ dan 8,367 × 10⁻⁴ M. Dua labu sama jumlah analit dan titran menghubungkan fraksi, kekuatan efektif dan ketajaman. |
| 9 | (11.4) secara konsisten memakai 6. Akar pH 8,0284 dan 9,8302. Galat +0,2942 % dan +0,03483 %. Ambang sebelum pembulatan 5,96 menjelaskan perbedaan lama. |
| 10 | pCa 2,00, 2,30, 4,57315, 6,15090, 7,72803, 8,72773. Lompatan pH 6/8/10/12 sebesar 0,12786 / 1,34151 / 3,15488 / 3,66873. Selisih dihitung sebelum pembulatan. |
| 11 | log K″ 11,0452 dan 7,0816. pZn untuk NH₃ 1 M 14,054, 14,088 dan 14,122. Cek Ksp Zn(OH)₂. Tabel Otak-atik memakai [NH₃] dari pKa 9,24 tanpa pembulatan dini. |
| 12 | Pusat EBT 5,38914 dan 3,78914 pada pH 10. Bedakan transisi dari warna yang dipilih pengamat. |
| 13 | Balik kurva Mg dan Ca memberi 25,01789 dan 24,39554 mL atau +0,07156 % dan −2,418 %. Bandingkan dengan patokan aproksimasi (11.3). |
| 14 | (1,2500−0,8924) × 10 × 78,00 = 278,928 mg. Bedakan pertukaran lambat dari perbedaan Kf. |
| 15 | Selisih 0,3160 mmol memberi 607,099 mg/L. Pisahkan BaSO₄, cek blangko dan kalibrasi. K untuk Ba + MgY hanya 0,123. |
| 16 | Dua sistem jenuh terpisah memerlukan padatan berlebih. K gabungan 0,0024949 dan 0,0081532. Kelarutan 2,332 dan 3,856 g/L. |
| 17 | Neraca Fe dan Zn bersama memberi [Y′] 5,547 × 10⁻⁸ M dan ZnY/Zn′ 4,488 × 10⁻⁵. Mengabaikan ZnY merusak neraca walau fraksi Zn terikat kecil. |
| 18 | [CN⁻] 0,068836 M. log K″ Zn 1,0244 dan Ni −7,6756. Fraksi ZnY dengan neraca bersama 5,365 × 10⁻⁵. Model kompleks tetrakis saja. |
| 19 | Dua tahap 120,5528 dan 228,83 mg/L. Laporkan Zn 229 mg/L sesuai 8,75 mL. Hilangkan saran pengolahan limbah improvisasi. |
| 20 | Jumlah 4,276 mmol/L memberi 427,985 mg CaCO₃/L. Ca dan Mg masing-masing 112,699 dan 35,583 mg/L. Tidak menyimpulkan keamanan air. |
| 21 | 499,372 mg Ca, 99,87 % dari label. Pengenceran alikuot menurunkan kadar awal di bawah batas jenuh Ca(OH)₂. Kesesuaian perlu aturan keputusan. |
| 22 | EDTA memberi 0,770828 dan 0,229172 terhadap Ca awal. EGTA memberi 0,997009 dan 0,002990. Batas model tanpa pengendapan penting pada pH 10. Persentase ligan yang mengikat Mg tidak langsung sama dengan galat titik akhir. |

### Kuis dan pertanyaan konsep

| Kuis | Dasar pemeriksaan |
|---|---|
| 11.1 | Rasio 10⁴·⁰⁷ dan ΔΔG −23,23 kJ/mol. Pangkat konsentrasi ligan dan pembentukan bertahap menjelaskan pengenceran dan kurva landai. |
| 11.2 | Dengan 65,116 g/mol diperoleh 98,3496 %. Kehadiran klorida saja tidak membuktikan AgCl terbentuk lebih dini. |
| 11.3 | Pada pH 3 H₂Y²⁻ 64,89 %, H₃Y⁻ 31,78 %. Pada 8 dan 12 dominan HY³⁻ dan Y⁴⁻. AgY dibatasi log Kf 7,20. |
| 11.4 | log K′MgY 7,4013 dan 8,2657. Bandingkan dengan patokan pada 0,01 M. Kemiringan bergantung pada protonasi. |
| 11.5 | pCa 2,84510 dan 9,42669. Pada pH sama K′Ca/K′Mg = 72,44. |
| 11.6 | log αZn −1,31787 dan log K″ 14,65779. pZn′ hampir tetap pada volume yang sama jauh sebelum ekuivalen jika reaksi lengkap. |
| 11.7 | pMg 4,3980 dan 6,3027. Pertimbangkan perubahan bentuk bebas EBT, Ksp dan penghalangan oleh Cu. |
| 11.8 | Ni analitik 0,01144 M. K pertukaran Mg + NiY sebesar 10^(8,79−18,4). |
| 11.9 | Pada pH 2 log K′Ca −2,942. Penopeng menurunkan ketersediaan Fe bagi EDTA dan indikator. |
| 11.10 | 8,49236 mL. Batas Mg bebas pada pH 12,5 sekitar 7,1 × 10⁻⁹ M jika setimbang dengan padatan. |

Kriteria telaah untuk 33 pertanyaan konsep berikut mempertahankan format buku yang tidak mencetak kunci untuk bagian ini.

- 1–5. (1) Bandingkan dua suku energi. (2) Bedakan pangkat konsentrasi dari β dan uji batas encer. (3) Gunakan distribusi Cu. (4) Bedakan reaksi 2 CN⁻ per Ag⁺ dari kekeruhan. (5) Cari spesies dominan pada stoikiometri.
- 6–10. (6) Dua N, empat O dan lima cincin dalam model heksadentat. (7) Muatan akhir n−4. (8) Pembakuan mengukur kapasitas efektif. (9) Bandingkan tren Kf dan medan ligan. (10) Dua ekuivalen proton per H₂Y²⁻, perhitungkan asam sampel.
- 11–15. (11) Bandingkan Y⁴⁻ dan Y′. (12) Hitung K′ pada konsentrasi yang ditentukan. (13) Uji hasil kali ion dan kompleks hidroksi. (14) Nyatakan asumsi ΔpM. (15) Uji batas K′ ≤ Kf.
- 16–19. (16) Neraca sebelum, saat dan sesudah ekuivalen. (17) Perbandingan MY/Y′ dan log K′. (18) Jaga kelarutan sambil mempertahankan K″C. (19) Kedua fraksi berlawanan arah.
- 20–23. (20) Nisbah MIn/In′ dan rentang transisi. (21) Bandingkan K pertukaran dengan satu. (22) Bedakan kestabilan dari kelambatan. (23) Periksa tanda ΔpM terhadap titik ekuivalen.
- 24–29. (24) Cek laju, indikator, pengendapan, pelarutan. (25) Bandingkan waktu pertukaran dengan waktu titrasi. (26) Gunakan KspK′ dan jumlah padatan. (27) Bedakan αY dan αM. (28) Pisahkan volume Bi dari volume tambahan Pb. (29) Bandingkan β dan kadar CN⁻ bebas.
- 30–33. (30) Gunakan alikuot setara dan definisi operasional. (31) Nilai titik akhir busa, kestabilan sabun dan respons Ca/Mg. (32) Bandingkan selisih log K′ kedua ligan. (33) Uji kompetisi dengan neraca dua logam.

### Muatan, rujukan silang dan grafik

Muatan bersih pada kedua ruas untuk Cd dengan amina +2, Ag dengan dua CN⁻ −1, Ag⁺ dengan Ag(CN)₂⁻ nol, M dengan Y sebesar n−4, M²⁺ dengan H₂Y²⁻ nol, pertukaran Ca/Mg nol, penggantian Mg oleh M sebesar n−2, pembukaan topeng Zn −2 dan pengendapan karbonat nol. Pada reaksi formaldehida kedua ruas memuat Zn₁C₈N₄H₁₆O₈. Setiap tahap EBT ke kanan melepas H⁺. Skema warna dan lambang kelompok Y′ atau M′ menyatakan distribusi, tanpa satu muatan tunggal. Dalam larutan dengan pH ditetapkan, ion pendamping dan bufer menutup neraca muatan. Komposisi lengkapnya tidak diberikan sehingga pH tidak dapat diperoleh kembali secara independen dari elektroneutralitas saja.

Rujukan fraksi dikembalikan ke 5.10. Subbab 6.4 membahas skema golongan kation. Konsep 4.10–4.11, 8.3, 10.3 dan prasyarat Bab 12 cocok. D.1 dan D.2 berbeda medium. Usulan untuk induk ialah menandai ini pada semua contoh yang menggabungkan kedua tabel dan memperhalus kalimat “logam terakhir” di teks pembuka bersama menjadi perubahan nisbah indikator. Periksa penomoran edisi Harris dan Skoog pada bab lain.

Pemeriksaan visual empat gambar sebelum dan sesudah regenerasi meliputi label, koma desimal, muatan, legenda, skala dan bentuk kurva. Gambar 11.1 membedakan konsentrasi bebas dari rasio total, Gambar 11.2 memperlihatkan log α yang naik ke nol, dan Gambar 11.3 mempertahankan 25 mL pada empat pH dengan sampel titik lebih rapat. Gambar 11.4 memakai dua panel dengan skala sama. Pusat Ca mendahului garis ekuivalen dan Mg sedikit sesudahnya. Gaya garis turut membedakan kurva.

## Rujukan yang diperiksa

SUMBER.md bagian Bab 11 digunakan sebagai daftar awal. Lampiran A, B, D.1 dan D.2 dipakai sebagai data hitungan buku. Tautan berikut mencatat lingkup yang benar-benar ditinjau, termasuk bila hanya cuplikan atau metadata yang tersedia.

- [Harvey, Analytical Chemistry 2.1 §9.3](https://chem.libretexts.org/Courses/Montana_State_University/MSU%3A_CHMY311_Fundamental_Analytical_Chemistry/09%3A_Titrimetric_Methods/9.03%3A_Complexation_Titrations), bagian tetapan bersyarat, ligan bantu, Representative Method 9.3.1 dan latihan sulfat. Harvey memakai α 0,367 pada pH 10 pada contoh Cd. Angka ini tidak dipindah ke buku karena data pKa berbeda.
- [Harris ed. 8, cuplikan hlm. PDF 260](https://nhathuocngocanh.com/wp-content/uploads/2023/09/Harris-Quantitative-Chemical-Analysis-8th-edition-nhathuocngocanh.pdf#page=260), enam pKa dan pengecualian kekuatan ion tahap pertama. Nomor bacaan lanjut diperiksa lewat daftar isi [Harris & Lucy ed. 10](https://www.kriso.lv/loose-leaf-version-quantitative-chemical-analysis-db-9781319274016.html) Bab 12 dan [Skoog dkk. ed. 10](https://au.cengage.com/c/fundamentals-of-analytical-chemistry-10e-skoog/9780357450390/1000/) Bab 15.
- [Biedermann dan Schwarzenbach, Chimia 2 (1948)](https://www.chimia.ch/chimia/article/download/1948_056/6656/24423), afiliasi di hlm. 56, bagian kesadahan dan simpulan 0,2 derajat Prancis. [Biografi Schwarzenbach](https://www.encyclopedia.com/science/dictionaries-thesauruses-pictures-and-press-releases/schwarzenbach-gerold-karl), riwayat Universitas Zürich dan ETH pada 1955. [IUPAC 2005, pengantar](https://publications.iupac.org/pac/2005/pdf/7708x1445.pdf#page=3), istilah kompleksona pada 1945.
- [Clark, The Chemist and Druggist, cuplikan hlm. 3–4](https://upload.wikimedia.org/wikipedia/commons/6/6f/The_chemist_and_druggist_%28IA_b19974760M0024%29.pdf#page=3), paten 1841 dan busa lima menit. [Paolieri 2017, abstrak hlm. 133](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2017v042f2.pdf#page=51), Münz dan EDTA 1935.
- [Ringbom 1958](https://doi.org/10.1021/ed035p282) dan [Irving–Williams 1953](https://doi.org/10.1039/JR9530003192), identitas bibliografis. Derivasi galat diperiksa lewat neraca. Tidak mengatribusikan asumsi ±0,2 kepada pengukuran penglihatan atau sumber primer.
- [NIST, The Analysis of Cyanide Silver-Plating Solutions](https://nvlpubs.nist.gov/nistpubs/jres/7/jresv7n5p913_A2b.pdf), uraian Gambar 1 tentang iodida. [CDC/NIOSH, KCN](https://www.cdc.gov/niosh/npg/npgd0522.html), reaktivitas terhadap asam. [DailyMed](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=710a2c8c-3620-4f6f-b8fc-fb19ab9e9f22), indikasi edetat kalsium dinatrium untuk timbal.
- [EPA, Enhanced Coagulation and Enhanced Precipitative Softening](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=200021WV.txt), alikuot terpisah pada pH 10 dan 12–13. [EPA 130.1 §2.1](https://www.epa.gov/sites/default/files/2015-08/documents/method_130-1_1971.pdf#page=2), prinsip pertukaran MgY pada metode kolorimetri. [USGS](https://pubs.usgs.gov/publication/sir20225027/full), klasifikasi kesadahan. [Wisconsin Soils Report](https://archive.lib.msu.edu/tic/groot/page/2008nov11-20.pdf#page=6), keterbatasan Fe–EDTA pada pH tinggi.

## Batas dan uji serah terima

Belum ditelusuri ke eksperimen asli untuk semua nilai β dan ΔH Cd–amina, EBT, EGTA, kompleks sianida dan iodida, jari-jari ion serta seluruh tetapan D.2. Angka diperlakukan sebagai data model. Rincian sejarah Denigès, prioritas murexida, isi lengkap monograf Schwarzenbach dan Ringbom, daftar penghalang indikator, praktik penopengan, serta klaim industri dan lingkungan masih memerlukan pemeriksaan sumber khusus. Tidak dilakukan uji laboratorium, termasuk pengaruh matriks, laju reaksi, perolehan kembali BaSO₄, atau validasi keselamatan prosedur. Tidak ada keputusan kepatuhan atau kesehatan dari angka sampel.

Regenerasi akhir bab menghasilkan 60 soal. Pemeriksa proyek melaporkan 198 subbab, 378 contoh, 1.202 soal, 228 pembahasan, 88 gambar isi, 46 Otak-atik dan 37 Jejak ilmuwan. Struktur dan tautan gambar lolos. Tabel jawaban dan kaitan nomor pembahasan diperiksa terpisah. DOCX dibuka kembali lalu dirender dengan LibreOffice menjadi 48 halaman uji, dengan 5 gambar termasuk pembuka, 10 tabel dan 28 objek matematika Word. Pemeriksaan visual dilakukan pada sampel halaman, bukan cetak coba seluruh buku. Periksa kembali aliran halaman, tabel kunci dan tanda pangkat saat integrasi.
