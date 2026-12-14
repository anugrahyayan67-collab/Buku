# Catatan penyunting akun B · Bab 12

## Ruang lingkup dan inventaris

Bab 12 ditulis ulang di sumber dengan alur dari pengamatan ke model, hitungan dan pemeriksaan hasil. Pembuka sari lemon kembali pada akhir bab. Sel Daniell menjembatani reaksi pada satu permukaan dengan pengukuran dua elektrode. Fraksi bebas dari Bab 11 dipakai lagi untuk menjelaskan potensial formal. Contoh perhitungan memuat asumsi, perkiraan, langkah penting, satuan dan penafsiran. Kalimat dan kotak yang masih sesuai dipertahankan.

| Unsur | Awal | Revisi |
|---|---:|---:|
| Subbab | 11 | 11 |
| Contoh | 28 | 28 |
| Persamaan bernomor | 15 | 15 |
| Kuis cepat | 11 | 11 |
| Pertanyaan akhir | 40 | 40 |
| Soal dan kunci | 63 | 63 |
| Pembahasan terpilih | 17 | 17 |
| Gambar isi | 1 | 1 |
| Otak-atik | 2 | 2 |
| Jejak ilmuwan | 3 | 3 |

Berkas di bab12 yang disunting meliputi a-sel.md, b-formal.md, c-ise.md, _akhir.md, _soal.txt dan fig/daniell.png. z-akhir.md dihasilkan kembali. Empat berkas pendamping di audit/akun-B ialah Bab-12.md, Bab-12.csv, hitung12.py dan gambar12.py. Kedua skrip dapat dijalankan dari akar proyek dengan Python 3. Skrip gambar memakai Matplotlib dan hanya menulis gambar Bab 12. Sumber ini mengadaptasi bagian Daniell di alat/gambar/telaah.py. Saat menyusun edisi induk, salin perubahan bagian ini sebelum menjalankan kembali skrip bersama supaya gambar revisi tidak tertimpa.

## Pemeriksaan isi

- **12.1–12.3.** Periksa atom dan muatan sesudah mencoret elektron. Contoh 12.1 memberi muatan +17 di kedua ruas. Pada 12.2 muatan −5 dan +12, kemudian 0,203875 mmol etanol per alikuot memberi 11,9 % v/v. Periksa kalor dari sisi sistem pada 12.4. Data suhu adalah ilustrasi terpisah dari tabel. Pada 12.5 dua potensial satu elektron menghasilkan rerata 0,337 V. Data 0,3419 dan 0,153 V menghasilkan 0,5308 V untuk langkah kedua. Selisih dari 0,521 V melampaui pembulatan. Soal 16 menyebutkan pasangan angka yang dipakai.
- **12.4–12.6.** Saat Fe³⁺/Fe²⁺ turun dari 100 ke 0,01, potensial turun dari 0,889 ke 0,653 V. Untuk oksidasi air oleh permanganat, log K sebesar 93,98 berlaku untuk 5 O₂, atau 18,80 per O₂. Pada (12.6) kedua koefisien log dibagi n. Contoh 12.9 hanya menentukan rasio hasil kali γα. Di 12.11 neraca eksak memberikan fraksi 1/(1 + √K′). Soal 23–24 memisahkan K termodinamika dari K′ saat pH dijaga. Hitungan balik AgCl memberi 1,745 × 10⁻¹⁰, sekitar 3,1 % di bawah data 1,8 × 10⁻¹⁰.
- **12.7–12.8.** Jembatan luar nitrat mengurangi kontaminasi klorida pada titrasi perak. Data pAg mengikuti Contoh 10.5 dan pemilihan cara mendeteksi titik akhir di 10.8. Besar potensial sambungan dari daya hantar batas hanya perkiraan. Perubahan setelah kalibrasi menentukan galat. Kemiringan pH bertanda negatif dan efisiensi positif. Ekstrapolasi tidak memberikan jaminan ketidakpastian. Aktivitas natrium pada 12.17 diberikan secara terpisah dari pH.
- **12.9.** Konsentrasi baku sebelum pencampuran TISAB menjadi acuan di 12.19. Regresi memberi −58,86 mV per dekade dan kadar 1,07 mg/L. Neraca adisi diuji dengan substitusi balik. Pada 12.22 dipakai tiga konsentrasi terbesar, batas sekitar 2,03 μM dan galat +61 % serta +17 %. Belum ada bukti bahwa data tepat mengikuti satu model lengkung. Tekanan CO₂ yang berlipat dua memberi ΔpH −0,301 dan ΔE +18,5 mV.
- **12.10–12.11.** Katode relatif terhadap anode memberi tegangan negatif untuk contoh elektrolisis. Potensial +0,100 V terhadap SHE berada di antara batas Cu dan Pb. Gravimetri merujuk Bab 7. Lapisan PbO₂ harus murni dan kering. Pada peluruhan arus, uji latar dan kelurusan log arus diperlukan sebelum ekstrapolasi. As₂O₃ setara empat elektron per satuan rumus. Air pada reaksi Karl Fischer dalam metanol setara dua elektron per molekul. Hasil minyak hanya data latihan.
- Gambar 12.1 diperiksa setelah dirender. Beban berada di jalur elektron dari Zn ke Cu. NO₃⁻ menuju anode dan K⁺ menuju katode. Label larutan, tanda elektrode dan reaksi telah dicocokkan. Gambar pembuka bersama b12.png tetap asli. Panahnya menandai arah elektron bila sel menghasilkan arus. Pada pengukuran tegangan rangkaian terbuka, arus praktis nol. Usul keterangan ini untuk penyusun edisi.

## Kriteria pertanyaan akhir

| Nomor | Hal yang harus tampak dalam penalaran |
|---|---|
| 1–4 | Oksidator menerima elektron. Periksa atom dan muatan. Produk Mn menentukan tiga atau lima elektron. Selisih kecil dua jumlah besar memperbesar ketidakpastian relatif. |
| 5–9 | Jembatan menutup lintasan ion. Pengukuran memerlukan dua terminal. Gunakan ΔG, jumlah elektron dan turunan suhu pada tekanan serta komposisi tetap. ΔH saja tidak menentukan E. |
| 10–11 | Nol SHE merupakan konvensi. Pertimbangkan aktivitas, medium, laju dan pasivasi setelah membandingkan potensial reduksi. |
| 12–16 | Turunkan dari ΔG, periksa urutan rasio, pangkat proton dan perubahan produk. Jendela air tidak menentukan laju. |
| 17–20 | Jelaskan fraksi bebas, γ, kelarutan AgCl dan hubungan logaritmik. Nomor 20 memberi K = (0,999/0,001)² dan ΔE° = 0,35491 V. |
| 21–24 | Bandingkan acuan dan larutan pengisi. Hubungkan perbedaan mobilitas dengan pemisahan muatan dan perubahan potensial sambungan. |
| 25–29 | Bedakan pertukaran di permukaan dan hantaran di kaca. Bahas bufer, asimetri, galat asam dan alkali, jarak dari titik isopotensial serta pH sampel pada suhu ukur. |
| 30–34 | Nyatakan bentuk analit yang diukur, kondisi matriks, peran membran dan batas rentang linear. Bedakan aktivitas bebas dari kadar total setelah preparasi. |
| 35–36 | Tetapkan urutan terminal, kehilangan ohmik, lewat-tegangan dan peran elektrode pembanding tanpa arus berarti. |
| 37–40 | Telusuri jumlah zat dari muatan analit, efisiensi dan stoikiometri. Turunkan k dari perpindahan massa dan uji model sebelum memakai I₀/k. |

Bab-12.csv memuat satu baris per soal beserta teks final. Baris angka pada keluaran hitung12.py mengikuti nomor latihan. C menandai contoh, K kuis dan P20 pertanyaan 20. Urutan angka mengikuti langkah pada kunci atau label keluaran. Kuis 12.4 melaporkan besar penurunan. Pada soal 23 dua angka awal adalah batas atas air, sedangkan batas bawah juga dihitung di nomor 21. Pada soal 47 urutannya Mg, Na dan total. Pada soal 48 urutannya galat negatif dan positif untuk besar muatan satu lalu dua. Angka tambahan disimpan untuk memeriksa pembulatan.

## Rujukan yang ditelusuri

Berangkat dari SUMBER.md bagian Bab 12, Lampiran A, B, D dan E serta prasyarat di Bab 4, 5, 7, 10 dan 11. Daftar bacaan di naskah merupakan bacaan lanjut. Penelusuran berikut terbatas pada bagian yang disebut.

- [Science History Institute](https://digital.sciencehistory.org/works/k643b1207), metadata surat Joseph tahun 1934 untuk ejaan Glenn, serta [Caltech, Fifty](https://calteches.library.caltech.edu/3493/1/Fifty.pdf#page=3), kisah sari lemon dan SO₂. [Glass Electrodes](https://pmc.ncbi.nlm.nih.gov/articles/PMC3291948/), bagian sejarah Cremer, Haber dan Klemensiewicz.
- [ACS, sejarah Nernst](https://pubs.acs.org/doi/10.1021/bk-1989-0390.ch008), abstrak untuk Leipzig dan Ostwald. [Ceramah Nobel Nernst](https://www.nobelprize.org/uploads/2018/06/nernst-lecture.pdf), teorema panas. [Korespondensi Faraday](https://stwww1.weizmann.ac.il/wp-content/uploads/2016/08/Faradays-Earlier-Experiments-on-the-Laws-of-Electromagnetic-Induction..pdf#page=61), surat Whewell 5 Mei 1834 untuk anion dan kation.
- IUPAC Gold Book, entri [Nernst](https://goldbook.iupac.org/terms/view/09068) dan [potensial formal](https://goldbook.iupac.org/terms/view/09065). Rekomendasi [ISE 1994](https://publications.iupac.org/pac/1995/pdf/6703x0507.pdf#page=2), definisi batas deteksi praktis. [Pengukuran pH 2002](https://publications.iupac.org/publications/pac/2002/pdf/7411x2169.pdf#page=30), contoh nilai bufer. Nilai contoh dalam rekomendasi tidak seluruhnya sama dengan data latihan, sehingga nilai latihan tidak dilabeli sebagai sertifikat NIST.
- Harvey, Analytical Chemistry 2.1, [11.2](https://chem.libretexts.org/Courses/BethuneCookman_University/B-CU%253A_CH-345_Quantitative_Analysis/Book%253A_Analytical_Chemistry_2.1_%28Harvey%29/11%253A_Electrochemical_Methods/11.02%253A_Potentiometric_Methods) tentang sambungan dan pembanding serta [11.3](https://chem.libretexts.org/Bookshelves/Analytical_Chemistry/Analytical_Chemistry_2.1_by_David_Harvey/Analytical_Chemistry_2.1_%28Harvey%29/11%3A_Electrochemical_Methods/11.03%3A_Coulometric_Methods) tentang arus dan waktu. Brett & Brett §2.11, cuplikan tentang sambungan cair Lewis–Sargent.
- [EPA §1.6.6](https://www.epa.gov/system/files/documents/2026-07/section-3.9-80ot083s.pdf#page=23), TISAB dengan CDTA dan pH 5,3. Analytica Chimica Acta 166 (1984) 93–101, hlm. 94, lapisan tipis sensor CO₂. [Buffalo State Lab 7](https://staff.buffalostate.edu/nazareay/che301/lab7.pdf), kemungkinan pengendapan timbal sebagai PbO₂. [Metrohm AB-137](https://www.metrohm.com/content/dam/metrohm/shared/documents/application-bulletins/AB-137_6.pdf), pembangkitan iodin dalam Karl Fischer.

## Batas verifikasi dan usulan lintas bab

- Mohon penyusun induk menyelaraskan tiga potensial Cu di Lampiran E.1 dengan satu himpunan data termodinamika dan meninjau kembali pembulatan log β₂ perak–amonia di Lampiran D (7,22) terhadap soal 27 (7,23) dan 31 (7,21 dari data potensial). Masing-masing soal menetapkan datanya. Belum ditetapkan angka pengganti untuk lampiran.
- Perbarui ejaan Glenn di SUMBER.md saat integrasi. Rincian kotak pertama Beckman, pekerjaan di Western Electric, artikel asli Nernst 1889 dan riwayat alat uji napas belum seluruhnya diperiksa terhadap dokumen primer.
- Data suhu, koefisien selektivitas, daya hantar batas, parameter lapisan sensor, nilai difusi, angka termokimia ilustratif dan respons instrumen merupakan masukan hitungan. Konsistensi hasil sudah diperiksa, tetapi belum semua angka masukan dicocokkan ke pengukuran primer atau sertifikat tertentu. Belum ada pengujian laboratorium atas matriks contoh. Tidak ada penilaian mutu klinis, air minum atau kelayakan operasi transformator.
- Bab 13 sebaiknya mempertahankan pembedaan aktivitas ion bebas, konsentrasi analitik, K dan K′. Naskah di luar Bab 12, panduan, status, CSS, skrip bersama dan lampiran tidak disunting dalam tahap ini.

## Uji

Dari Buku/kimia-analitik, jalankan python3 alat/soal.py bab12 dan python3 audit/periksa_proyek.py. Hasilnya 63 soal, struktur dan tautan gambar lolos. Pemeriksaan tambahan mencocokkan ID, urutan subbab, pembatas kotak, nomor persamaan, 63 pasangan soal–kunci dan 17 penanda pembahasan dengan keluaran. Pembahasan diurutkan menurut nomor soal. Tabel ringkasan kini memiliki tiga kolom utuh. DOCX dibuka ulang dan dirender dengan LibreOffice, menghasilkan 52 halaman pada lingkungan pemeriksaan, 8 tabel, 2 gambar termasuk pembuka dan 48 objek matematika. Pemeriksaan visual dilakukan pada halaman sampel, termasuk persamaan (12.6), adisi standar dan kunci. Tata letak akhir PDF dan HTML tetap menjadi bagian integrasi.
