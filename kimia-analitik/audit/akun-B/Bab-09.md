# Bab 9 · Titrasi Asam–Basa
## Serah terima penyuntingan akun B

Revisi mencakup sebelas subbab, dua puluh contoh, sebelas kuis cepat, tiga Otak-atik, dua Jejak ilmuwan, tiga puluh pertanyaan konsep, 67 soal dan sembilan pembahasan terpilih. Dua gambar semula dihitung dan digambar ulang. Dua gambar tambahan memperlihatkan amonia dan karbonat. Ilustrasi pembuka berasal dari proyek induk. Versi Word menyertakannya.

Jumlah kata pendekatan naik dari 15 247 menjadi 20 442. Penghitungan memakai unsur yang dipisahkan spasi dan memuat huruf atau angka dalam a, b, c, d dan z. Tabel dan rumus ikut terhitung. Sumber pembentuk z tidak dihitung lagi.

## Perubahan dan dasar pemeriksaan

- Kasus pembuka berlanjut ke Contoh 9.15 dan penutup. Volume bersih 14,70 mL berasal dari 14,85 mL dikurangi blanko 0,15 mL. Pada HCl 0,1000 M hasilnya 1,470 mmol N dan 26,27 % protein kasar dengan faktor 6,38. Jangkauan hasil dipisahkan dari identifikasi melamin.
- Setiap bagian mengaitkan perubahan di labu, jumlah zat yang bersisa, persamaan yang sesuai dan cara memeriksa jawabannya. Pembahasan terpilih 6, 18, 29, 34, 41, 44, 53, 57 dan 63 menunjukkan langkah antara serta arti hasil.
- Periksa persamaan (9.3) dengan konsentrasi formal pada volume akhir. Jika memakai konsentrasi pada ekuivalen, penyebut koreksinya 1 − q/C titran. Untuk basa dengan HCl balik tanda q dan gunakan fraksi basa bebas. Uji silang pada ekuivalen menghasilkan galat nol sekalipun sebagian analit bebas. Soal 62 memisahkan dua kriteria ini.
- Soal 9 memakai pKw 13,28 pada 50 °C menurut Lampiran C edisi kerja. Soal 18 menyebut ambang pengamatan pH 8,30. Untuk konsentrasi terendah 0,00100 M, galat +0,3702 % melampaui batas. Soal 25 dan 28 menghasilkan +0,4002 % pada ujung basa dan asam yang berpadanan.
- Pada soal 29, batas volume relatif 0,999 dan 1,001 memberi pH 7,750849 dan 9,703627. Rentang 8,0–9,6 milik peralihan kedua biru timol. Fenolftalein pada pH 8,30 memenuhi batas, tetapi pada 10,00 galat +0,1996 %. Rentang empiris dapat berbeda antaracuan.
- Persamaan (9.4) hingga (9.6) memakai neraca muatan, fraksi dan pengenceran. Untuk campuran, masukkan ion pendamping. Volume formal campuran HCl dan asetat tidak selalu memberi dua titik akhir yang dapat dibedakan. Ketajaman tahap ketiga fosfat diperiksa pada tambahan volume yang sama seperti dua tahap pertama.
- Pada Warder kedua volume kumulatif dibedakan dari selisihnya. Komposisi formal berbeda dari spesiasi setimbang. Tabel kurva karbonat mengasumsikan sistem tertutup. Sesudah pelepasan CO₂ perlu neraca baru. Model alkalinitas sederhana tidak memisahkan kontribusi fosfat, silikat dan basa organik dalam air nyata.
- Pada Kjeldahl, reaksi dengan borat bersifat setimbang. Hasil bergantung pada perolehan nitrogen, koreksi blanko dan faktor matriks. Pada titrasi bukan air, tetapan air tidak dipindahkan ke pelarut lain. Soal 64 memakai basa bebas. Soal 65 menguji data yang diperlukan untuk mengurutkan kekuatan asam dalam medium tertentu.

## Berkas dan uji untuk penggabungan

Salin menurut jalur dari akar ZIP. Folder bab09 berisi a-indikator.md, b-lemah.md, c-poliprotik.md, d-terapan.md, _akhir.md, _soal.txt, z-akhir.md dan fig dengan empat PNG. Di luar folder itu hanya ada dua skrip khusus Bab 9 di alat serta Bab-09.md, Bab-09.csv dan hitung09.py di audit/akun-B. Panduan, skrip bersama, lampiran, status umum dan bab lain tetap utuh.

Dari Buku/kimia-analitik jalankan perintah berikut bila diperlukan.

```sh
python3 alat/hitung_soal09.py --hitung
python3 alat/soal.py bab09
python3 audit/periksa_proyek.py
python3 alat/gambar/bab09.py
```

1. Skrip hitung_soal09.py memvalidasi dan mempertahankan _soal.txt yang ada. Jika hilang, berkas dibuat secara eksklusif dari salinan revisi dalam skrip. Dua kali dijalankan menghasilkan isi identik. Uji di direktori terpisah memulihkan berkas yang hilang secara identik dan mempertahankan suntingan tambahan. Jika kelak angka diubah, selaraskan juga salinan pemulihan dan hitung09.py. Opsi --hitung menampilkan pembanding edisi ini, bukan pengurai bebas soal baru.
2. Skrip bersama soal.py memerlukan proyek induk. Sunting _akhir.md dan _soal.txt, kemudian bangun z-akhir.md. Hasil pembuatan ulang identik. Seluruh 67 teks dan kunci cocok dengan sumber, ID sama dan sembilan penanda pembahasan cocok. Pemeriksa proyek meloloskan struktur dan tautan gambar. Word dapat dibuka dan dirender menjadi 55 halaman pada lingkungan uji. Versi baca memecah tabel lebar menjadi dua bagian.
3. Bab-09.csv memuat 51 nomor dengan pembanding numerik dan 16 telaah konsep. Kolom pembanding memakai koma desimal dan garis miring sebagai pemisah hasil. Digit tambahan dipertahankan untuk audit. Jalankan python3 audit/akun-B/hitung09.py untuk keluaran titik desimal tanpa dependensi luar. Nomor C menunjukkan contoh, K kuis dan T tabel. Titik pH maupun volume dicari dengan membagi dua selang akar neraca muatan. Konsentrasi dalam mol/L, volume mL, jumlah mmol. Model ideal memakai 25 °C, pKw 14 dan volume aditif kecuali disebut lain.
4. Skrip gambar memerlukan NumPy, SciPy dan Matplotlib. Akar dicari dengan metode Brent, dengan pemeriksaan residu di bawah 10⁻¹¹ dan titik tambahan dekat ekuivalen. Periksa kenaikan asam asetat, penurunan amonia, dua lonjakan fosfat dan dua tahap karbonat. Gambar fosfat kini 9.3. Sumber gambar hanya menulis empat PNG yang dituju.

## Batas verifikasi dan catatan untuk akun A

- Selaraskan penutup Bab 8 dengan Bab 9. NH₄⁺ sebagai asam lemah yang dititrasi NaOH berbeda dari NH₃ sebagai basa yang dititrasi HCl. Cocokkan juga pembakuan KHP, titrasi balik, istilah volume ekuivalen dan angka Lampiran C ketika naskah induk berubah. Bab 10 melanjutkan pembahasan AgCl. Bab 15 membahas azeotrop.
- Angka HCl 20,222 % pada soal 53 diperlakukan sebagai data sertifikat ilustratif. Nilai persisnya pada 760 mmHg belum dikonfirmasi dari tabel primer. Demikian juga koefisien muai 0,0011 per °C merupakan data latihan. Nilai aktual bergantung pada larutan dan suhu.
- Pemeriksaan ini bersifat hitungan dan telaah naskah. Tidak dilakukan pengujian laboratorium, validasi warna untuk matriks nyata atau pemeriksaan lengkap semua edisi buku rujukan dan prosedur sejarah. Angka Codex dalam bab adalah konteks 2010. Ikuti SOP laboratorium yang berlaku untuk pekerjaan nyata. Skrip lama alat/hitung_bab09.py bukan sumber kunci revisi. Gunakan hitung09.py untuk audit.
- PDF dan HTML final, nomor halaman, tampilan persamaan pada mesin penerbitan serta penggabungan lintas akun tetap diperiksa pada proyek induk.

## Rujukan yang ditelusuri menurut bagian

Daftar ini menunjukkan ruang lingkup bagian atau cuplikan yang diperiksa.

- [Harvey, Analytical Chemistry 2.1 §9.2, kurva dan deteksi titik akhir](https://chem.libretexts.org/Bookshelves/Analytical_Chemistry/Analytical_Chemistry_2.1_by_David_Harvey/Analytical_Chemistry_2.1_%28Harvey%29/09%3A_Titrimetric_Methods/9.02%3A_AcidBase_Titrations)
- [LibreTexts, tabel rentang pH indikator. Dipakai untuk batas pH, bukan seluruh warna atau tetapan](https://chem.libretexts.org/%40api/deki/pages/438342/pdf/8.2.8%253A%2BpH%2BCalculations%2Bfor%2BAcid%25E2%2580%2593Base%2BTitrations.pdf#page=17)
- [Harvey, pembentukan kompleks asam borat dengan manitol](https://chem.libretexts.org/Courses/Northeastern_University/CHEM_1000%3A_General_Chemistry/09%3A_Titrimetric_Methods/9.2%3A_AcidBase_Titrations)
- [WHO, laporan 29 September 2008 dan jumlah orang yang mencari pertolongan medis](https://www.who.int/emergencies/disease-outbreak-news/item/2008_09_29a-en)
- [WHO, pengumuman historis Codex 2010 tentang dua batas melamin](https://www.who.int/news/item/11-12-2010-international-experts-limit-melamine-levels-in-food)
- [National Academy of Sciences, Kolthoff, indikator dan penyangga](https://www.nasonline.org/wp-content/uploads/2024/06/kolthoff-i-m.pdf#page=8)
- [Carlsberg, konteks penelitian Kjeldahl](https://www.carlsberggroup.com/pursuit-of-better/groundbreaking-research)
- [OpenAlex, identitas publikasi Kjeldahl tahun 1883](https://openalex.org/W2883575878)
- [FAO, tabel faktor konversi nitrogen ke protein](https://www.fao.org/4/ap810e/ap810e.pdf#page=41)
- [Kjeldahl Knowledge Base, pengumpulan amonia dan titrasi penangkap borat](https://d3pcsg2wjq9izr.cloudfront.net/files/11510/download/800997/11595478_Kjeldahl_Knowledge_Base_Guide_en.pdf#page=46)
- [USGS, keterbatasan perhitungan spesiasi alkalinitas sederhana](https://or.water.usgs.gov/alk/faq.html)
- [Xylem Analytics, kepekaan titran dalam asam asetat terhadap suhu](https://www.xylemanalytics.com/de/file%20library/resource%20library/sia/09%20application%20papers/uk/bases--non-aqueous--with-perchloric-acid_en.pdf#page=2)
- [Lembar data keselamatan anhidrida asetat, ketidakcocokan dengan asam perklorat](https://isolab.ess.washington.edu/laboratory/safety/sds/acetic-anhydride.pdf#page=7)
