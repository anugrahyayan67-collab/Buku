# Catatan penyunting akun B · Bab 14 Dasar-dasar Pemisahan

## Cara membaca dan kesinambungan

Arahan Septian untuk bab berikutnya tetap berlaku. Baca setiap paragraf sebagai uraian lisan yang wajar. Pastikan pembaca dapat memahami hubungan kalimat kedua dengan kalimat pertama, khususnya sewaktu berpindah dari contoh konkret ke rumus. Jika hubungan itu masih harus ditebak, jelaskan alasan yang hilang sebelum menambahkan kata penghubung.

Pembuka mengikuti dua kemungkinan dalam Contoh 13.20, lalu menelusuri perbedaan antara analit yang hilang dan pengganggu yang disisihkan. Penutup kembali ke dua fraksi Curie dan memakai pengembunan ulang untuk mengantar Bab 15. Ke-18 contoh memiliki Rencana, Perkiraan, Penyelesaian, dan Memahami hasil. Pada Contoh 14.16, pembaca dapat menelusuri mengapa ekstrak kedua memuat A dan B hampir sama banyak walaupun D sangat berbeda.

## Inventaris yang dipertahankan

| Unsur | Sebelum | Sesudah |
|---|---:|---:|
| Subbab | 9 | 9 |
| Contoh | 18 | 18 |
| Persamaan bernomor | 11 | 11 |
| Kuis cepat | 9 | 9 |
| Pertanyaan pembuka | 6 | 6 |
| Pertanyaan konsep | 43 | 43 |
| Soal dan kunci | 55 | 55 |
| Pembahasan terpilih | 17 | 17 |
| Gambar isi | 1 | 1 |
| Otak-atik | 3 | 3 |
| Jejak ilmuwan | 1 | 1 |

Dalam bab14, a-dasar.md, b-endap.md, c-pekat.md, _akhir.md dan _soal.txt disunting. z-akhir.md dibuat kembali dan fig/terambil.png dipertahankan. Di audit/akun-B terdapat Bab-14.csv, Bab-14.md, hitung14.py serta usulan gambar pembuka berupa gambar14.py, b14.png dan b14.txt. DOCX hanya salinan baca terpisah. Tidak ada perubahan pada panduan, status, lampiran, CSS, edisi, alat bersama maupun bab lain.

## Pemeriksaan kimia dan hitungan

Bab-14.csv memuat cara, pembanding, status, tindakan, soal dan kunci untuk setiap nomor. Jalankan python3 audit/akun-B/hitung14.py dari akar buku untuk memperoleh angka penjaga secara independen dari generator soal. Baris bernomor mengacu pada latihan. C menunjukkan contoh, K kuis, O Otak-atik, OH dan S tabel ambang. Urutan angka latihan dan satuan terdapat pada kolom cara memeriksa. Dalam keluaran sedimentasi contoh, setelah diameter bila ada, urutannya kecepatan (m/s), waktu (s), waktu dengan rotor (s), tinggi skala (m). C5 diawali RCF. C16 dalam persen dan C18 dalam fraksi. Tetapan latihan berlaku dalam model, bukan pengukuran baru.

- **14.1–14.2.** Hasil tanpa koreksi ialah RA QA° + kI RI QI°. Setelah dikurangi QA° dan dibagi QA°, kontribusi gangguan memakai RI = RA S, bukan S saja. Konvensi S = RI/RA tetap dipertahankan. Pada Soal 6, selisih (9,854 − 10,00) mg menghasilkan −1,46 %. Pada Soal 11, 0,90288 − 1 + 0,001 × 50 menghasilkan −0,04712 atau −4,712 %. Angka lama −4,2 % mencampurkan basis awal dengan basis sesudah pemisahan. Uji penambahan tidak memberi batas atas mutlak perolehan analit asli. Soal 8 memakai ketaksamaan ketat. Soal 12 adalah kriteria hipotetis, tidak dinisbatkan kepada AOAC.
- **14.3–14.4.** Penyaringan dipisahkan dari proses pembentukan padatan. Pada penetapan amonia, perubahan urea menjadi amonia dapat mengubah besaran yang diukur. Laju sedimentasi diuji dari berat efektif dibagi koefisien hambatan. RCF adalah nisbah percepatan. Waktu dan H dalam rotor memakai pendekatan medan lokal tetap. Untuk bola 100 nm pada Contoh 14.6, H sekitar 0,286 mm dan waktu 3 cm sekitar 20,2 hari. H kecil tidak berarti cepat. Filtrasi mendefinisikan fraksi operasional. Pencucian memperhitungkan volume tertahan dan hanya pengotor terlarut yang dapat bertukar.
- **14.5.** Tabel dihitung dari Lampiran B, 25 °C, aktivitas didekati oleh nilai konsentrasi molar. Fe(OH)₂ memberi 7,4488 dan 9,4488, dibulatkan langsung menjadi 7,4 dan 9,4. pKa NH₄⁺ 9,244 dari Lampiran C dibulatkan 9,24. Komposisi bufer dianggap komposisi bebas akhir. Ksp Ni(OH)₂ dari soal. Batas amfoter Soal 29 dicek dengan akar numerik dari jumlah kedua suku. Untuk reaksi M³⁺ + 4H₂O ⇌ M(OH)₄⁻ + 4H⁺, log β₄ = log K hidrolisis + 4 pKw. Dengan pKw = 14,00, angka −23,0 dan −21,6 menghasilkan 33,0 dan 34,4. Muatan kedua ruas +3. Perbandingan K₄ Al/Fe sekitar 5972. Batas larut total tetap dibatasi neraca Al awal. Minimum hanya untuk dua spesies, bukan prediksi spesiasi lengkap pada semua bentuk padatan.
- **14.6.** Hasil kali Ka konsisten dengan konvensi 6.3 dan Lampiran B–C. Untuk MS, pH batas = 0,5 log[Ksp/(1,24 × 10⁻²² [M²⁺])]. MnS merah muda memakai 2,5 × 10⁻¹⁰ sehingga batasnya 7,15 dan 9,15. Angka lama 5,7 dan 7,7 cocok untuk bentuk hijau. Nilai sangat asam dan sangat basa merupakan ekstrapolasi. Pada pH 0,5, Q/Ksp ZnS segar = 0,0496, jadi temuan Zn saja tidak membuktikan pengendapan susulan. Soal 35 diselaraskan. Contoh 14.10 juga memberi [Cu²⁺] pada pH 1. Neraca muatan kompleks dan pangkat Cu⁺ pada Cu₂S diperiksa. Persamaan oksidasi Cr(III) setara di CSV nomor 26.
- **14.7–14.8.** Hcc didefinisikan sebagai konsentrasi gas dibagi konsentrasi air. Dengan konstanta berbentuk tekanan dibagi konsentrasi, bagi nilainya dengan RT ≈ 0,02447 atm m³/mol pada 298,15 K. Diperoleh sekitar 0,00098 untuk nitrobenzena, 0,274 untuk toluena, 0,163 untuk kloroform. Untuk data latihan dipertahankan 0,15 bagi kloroform dan 0,024 bagi MTBE. Jangan mengutip keduanya sebagai nilai persis tabel EPA. Waktu pelucutan ideal memperkirakan jumlah keluar, tanpa rugi perangkap. Selisih massa silika mengandaikan bentuk timbang pengotor tetap. Kadar abu mengikuti kondisi pemijaran. Batas alat/F adalah taksiran, 3s blangko adalah pendekatan pedagogis. Uji kepatuhan tak bisa disimpulkan dari deteksi saja. Batas 10 μg/L diperlakukan sebagai skenario. Minimum 526,3158 mL membutuhkan 527 mL jika volume utuh.
- **14.9.** Soal 50 membandingkan persen mol zat terlarut. α dalam Contoh 14.17 membandingkan hasil dengan umpan. Perbandingan dengan larutan induk saja tidak menentukan jumlah tahap tanpa data fraksi yang mengkristal. Soal 54 memerlukan 189 dan 51 tahap utuh. Pada Contoh 14.18, model homogen memberi 93,7 % dan 67,3 % untuk kedua fraksi pembawa pada bagian (b). Anggapan ion di bagian dalam tidak bertukar dibedakan dari pembentukan pereaksi secara homogen. Pelat teoretis tidak diidentikkan dengan butir silika.

## Sumber dan batas pemeriksaan

SUMBER.md bagian Bab 14 digunakan sebagai daftar awal. Pemeriksaan berikut terbatas pada bagian, tabel, abstrak, atau cuplikan relevan yang dapat diakses, bukan pembacaan penuh seluruh buku dan artikel.

- Kuliah Nobel Pierre Curie, hlm. 74, pemisahan fraksi bijih dan aktivitas garam barium. [Sumber](https://www.nobelprize.org/uploads/2018/06/pierre-curie-lecture.pdf#page=2)
- Arsip UNT, hlm. 4, peran Gustave Bémont dan pengumuman bersama pada Desember 1898. [Sumber](https://digital.library.unt.edu/ark%3A/67531/metadc111245/m2/1/high_res_d/metadc111245.pdf#page=4)
- Royal Society of Chemistry, Four Curie centennial elements, pembahasan rekristalisasi RaCl₂–BaCl₂, 0,1 g pada 1902 dan nilai 225. [Sumber](https://edu.rsc.org/feature/four-curie-centennial-elements/2020149.article)
- IUPAC Gold Book 08039, terutama catatan 6 tentang selisih pengukuran sesudah penambahan. [Sumber](https://goldbook.iupac.org/terms/view/08039)
- Cytiva, Whatman Filtration Product Guide, tabel kertas bebas abu 40, 41, 42. Retensi tipikal 8, 20 dan 2,5 μm. Salinan katalog. [Sumber](https://www.laborindo.com/uploads/content/162563225359248205Whatman-Qualitative-Quantitative-grade.pdf#page=12)
- USGS, The effect of membrane filtration on dissolved trace element concentrations, abstrak mengenai koloid dan filtrasi 0,45 μm. [Sumber](https://www.usgs.gov/publications/effect-membrane-filtration-dissolved-trace-element-concentrations)
- Eppendorf, rotor R3S, persamaan RCF, R dalam cm dan N dalam rpm. [Sumber](https://www.eppendorf.com/product-media/doc/en/5952420/Centrifugation_Operating-manual_Rotor-R3S.pdf#page=7)
- COST NECTAR, Aluminium hydrolysis constants, baris Al³⁺ + 4H₂O, nilai log K −23,0 dan −22,91. [Sumber](https://www.cost-nectar.eu/docs/wg1_pt/Al.pdf#page=1)
- COST NECTAR, Iron (III), baris Fe³⁺ + 4H₂O, log K −21,6 ± 0,2. [Sumber](https://www.cost-nectar.eu/docs/wg1_pt/FeIII.pdf#page=2)
- Malik, bagian 5.2, oksidasi Cr(III) menjadi kromat dan pemisahan Fe(OH)₃. [Sumber](https://chem.libretexts.org/Bookshelves/Analytical_Chemistry/Qualitative_Analysis_of_Common_Cations_in_Water_%28Malik%29/5%3A_Group_III_cations/5.2%3A_Separation_and_confirmation_if_individual_ions_in_group_III_precipitates)
- Vogel, Qualitative Inorganic Analysis edisi 5, III.11, perbedaan stabilitas kompleks sianida Cd dan Cu, pembentukan CdS. [Sumber](https://www.emgywomenscollege.ac.in/templateEditor/kcfinder/upload/files/Vogel%27s%20Textbook%20Of%20Macro%20And%20SemiMicro%20Qualitative%20Inorganic%20Analysis%205th%20ed%20-%20G.Svehla.pdf#page=233)
- CDC/NIOSH, Pocket Guide, entri H₂S tentang risiko paparan. [Sumber](https://www.cdc.gov/NIOSH/npg/npgd0337.html)
- Penn EHRS, Fact Sheet Perchloric Acid, risiko oksidasi dan kebutuhan lemari khusus. [Sumber](https://ehrs.upenn.edu/health-safety/lab-safety/chemical-hygiene-plan/fact-sheets/fact-sheet-perchloric-acid)
- LibreTexts, Volatilization Gravimetry 8.3, contoh silika, krus platina dan pembentukan SiF₄. [Sumber](https://chem.libretexts.org/Courses/Northeastern_University/CHEM_1000%253A_General_Chemistry/08%253A_Gravimetric_Methods/8.3%253A_Volatilization_Gravimetry)
- Wheat and Flour Testing Methods, bagian ash content, residu dan kaitannya dengan dedak serta penggilingan. [Sumber](https://www.grains.k-state.edu/igp/wheat-flour-testing/wheatflourbook/fb/wheatflourbook_opf_files/pdfs/wheatflourbook__.pdf#page=33)
- EPA 524.2 bagian 11.1–11.2, opsi sampel 5 mL, aliran helium 40 mL/menit dan pelucutan 11 menit. Contoh hanya mengambil parameter untuk model ideal. [Sumber](https://semspub.epa.gov/work/03/23491.pdf#page=19)
- EPA 600/R-04/101, Tabel 19, benzena 0,227 atau 0,214 dan MTBE 0,0262 pada 25 °C, pengaruh suhu. [Sumber](https://www3.epa.gov/ceampubl/learn2model/part-two/onsite/doc/EPA600R04-101OnlineTools.pdf#page=65)
- EPA Appendix A, Henry’s Law Constants Expressed in Alternate Units, baris kloroform dan toluena, 0,004 dan 0,0067 atm m³/mol. [Sumber](https://www.epa.gov/sites/default/files/documents/Append041103.pdf#page=44)
- EPA IWAIR Appendix B, Nitrobenzene CAS 98-95-3, HLC 2,4 × 10⁻⁵ atm m³/mol. [Sumber](https://www.epa.gov/sites/default/files/2016-03/documents/iwair_technical_background.pdf#page=181)
- EPA, Definition and Procedure for the Determination of the Method Detection Limit, rev. 2, perhitungan MDL dari penambahan kadar rendah dan blangko. Kriteria 3s latihan tidak diklaim sebagai prosedur EPA. [Sumber](https://www.epa.gov/sites/default/files/2016-12/documents/mdl-procedure_rev2_12-13-2016.pdf#page=3)
- IUPAC Gold Book L03487, laws of distribution, perbedaan distribusi homogen dan logaritmik dalam kristal campuran. [Sumber](https://goldbook.iupac.org/terms/view/L03487)
- Kuliah Nobel A. J. P. Martin, hlm. 363 dan bagian lanjut tentang mesin lawan arus, wol, kapas dan air yang ditahan silika. [Sumber](https://www.nobelprize.org/uploads/2018/06/martin-lecture.pdf#page=5)
- PubMed 16747422, data bibliografi Martin dan Synge, Biochem. J. 35(12), 1358–1368, DOI 10.1042/bj0351358. [Sumber](https://pubmed.ncbi.nlm.nih.gov/16747422/)
- PT Obi Nickel Cobalt, uraian produk MHP dari limonit, mengandung nikel dan kobalt. [Sumber](https://obinickelcobalt.com/en)
- ALTA 2017, uraian HPAL dan netralisasi sekunder untuk mengurangi Fe dan Al. Pembanding umum, bukan diagram alir khusus pabrik di Obi. [Sumber](https://d3e2i5nuh73s15.cloudfront.net/wp-content/uploads/2017/05/ALTA-2017-NCC-SNC-Lavalin.pdf#page=8)

Angka Henry tepat untuk seluruh zat pada satu kondisi eksperimen yang identik belum dikonfirmasi. Rincian historis ribuan pengulangan mengikuti ringkasan sejarah pada SUMBER.md, bukan rekonstruksi catatan laboratorium Curie. Usul fase gerak gas dalam artikel 1941 mengikuti catatan sumber proyek, teks lengkap halaman yang memuat usul itu belum diperiksa langsung. Koefisien pengayaan dan distribusi pada 14.17–14.18 bersifat ilustratif. Belum ada verifikasi prosedur primer untuk titik perubahan metil merah pada gravimetri Al, perubahan fase terperinci pada penuaan NiS/CoS, atau kondisi tanur untuk setiap jenis sampel. Penjelasan HPAL merupakan gambaran umum dan tidak menetapkan kondisi operasi pabrik tertentu. Rujukan buku pada Bacaan lanjut dipertahankan sebagai bacaan. Tidak dilakukan validasi laboratorium.

## Gambar, integrasi, dan uji akhir

Gambar 14.1 diperiksa pada sumbu rasio volume 0 hingga 200 dan fraksi terambil 0 hingga 100 %. Ketiga kurva naik dengan kemiringan makin kecil. Pada rasio 88, Hcc 0,001, 0,009 dan 0,024 memberi 8,424 %, 54,706 % dan 87,900 %. Keterangan membedakan H di legenda dari tinggi skala sedimentasi dan 0,001 dari 0,00098. Gambar isi asli tidak perlu diganti.

Pada edisi/pembuka3.py bagian Bab 14, gambar bersama memulai dengan 6 partikel analit dan 12 pengganggu tetapi hanya menampilkan 6 pengganggu pada keluaran. Usulan gambar14.py mempertahankan gaya dan semua partikel. Jalankan python3 audit/akun-B/gambar14.py untuk membuat b14.png dan b14.txt di direktori audit saja. Salinan Word memakai usulan itu. Untuk edisi induk, integrasikan hanya bagian Bab 14 dari usulan ke pembuat gambar bersama. Hindari menjalankan alat/hitung_soal14.py karena akan menimpa sumber soal hasil suntingan. Gunakan alat/soal.py untuk merakit ulang bab.

Tautan materi diperiksa terhadap 6.3, 11.9, 12.9, Contoh 13.20 serta 15.1, 15.2 dan 15.6. Jalankan python3 alat/soal.py bab14 lalu python3 audit/periksa_proyek.py. Hasil 55 soal, struktur dan jalur gambar lolos. Pemeriksaan tambahan mencocokkan semua judul, penanda kotak, nomor persamaan, ID, jalur gambar dan penanda pembahasan. Setiap soal dan kunci dibandingkan dengan z-akhir.md dan CSV. Pembahasan disusun menurut nomor soal. Salinan DOCX dibuka kembali serta dirender dengan LibreOffice, 52 halaman dalam lingkungan uji, 13 tabel, 2 gambar termasuk pembuka dan 59 objek matematika. Halaman contoh diperiksa secara visual, termasuk pembuka, judul 14.4, grafik dan tabel jawaban. Tata letak PDF dan HTML edisi induk tetap untuk tahap penggabungan.

Titik lanjut akun B adalah Bab 15 Distilasi. Gunakan jembatan dari pengayaan berulang ke perbedaan komposisi uap dan cairan. Pertahankan kelancaran antarkalimat sampai ke penyelesaian dan kunci.
