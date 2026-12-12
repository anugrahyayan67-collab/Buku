# Bab 10 Titrasi Pengendapan

Pada tahun 1832, Komisi Mata Uang dan Medali Prancis menerbitkan sebuah buku petunjuk setebal 88 halaman karya Joseph Louis Gay-Lussac: *Instruction sur l'essai des matières d'argent par la voie humide*, petunjuk menguji kadar perak "dengan cara basah". Taruhannya besar. Koin perak bernilai menurut kadar peraknya, dan selama berabad-abad kadar itu ditentukan dengan **kupelasi**, yaitu melebur paduan bersama timbal dalam cawan berpori sampai tinggal butir perak murni, lalu menimbangnya. Cara api ini bergantung pada keterampilan pengujinya dan suhu tungkunya. Gay-Lussac mengusulkan sesuatu yang tampak sederhana: larutkan paduan dalam asam nitrat, lalu tambahkan larutan garam dapur yang konsentrasinya diketahui sampai perak klorida berhenti mengendap. Volume larutan garam memberi jumlah perak.

Tidak ada indikator warna. Bagaimana penguji tahu kapan endapan "berhenti" terbentuk? Dan seberapa teliti cara ini bila perak klorida sendiri sedikit larut dalam air? Pertanyaan kedua diajukan dengan serius oleh Jean Servais Stas pada 1869, ketika ia memakai titrasi perak untuk menentukan massa atom: kelarutan AgCl, katanya, dapat menggeser hasil beberapa per seribu dalam keadaan tertentu. Kita akan menjawab kedua pertanyaan itu dengan *K*sp dan kurva titrasi di akhir bab.

Bab ini membahas **titrasi pengendapan**, yaitu titrasi dengan reaksi yang membentuk endapan. Dalam praktik, hampir semuanya adalah **argentometri**: titrasi dengan ion perak untuk menentukan halida, tiosianat, dan sianida, atau sebaliknya, titrasi perak sendiri. Kita mulai dari syarat reaksi dan larutan baku (subbab 10.1), menghitung kurva titrasi dalam pAg (subbab 10.2), melihat apa yang membuat titik akhir tajam (subbab 10.3), menitrasi campuran halida (subbab 10.4), lalu membahas tiga cara klasik mendeteksi titik akhir: endapan berwarna kedua dari Mohr (subbab 10.5), ion kompleks berwarna dari Volhard (subbab 10.6), dan zat warna yang teradsorpsi dari Fajans (subbab 10.7). Bab ditutup dengan penerapan pada klorida dalam air, garam, kecap, dan cairan infus (subbab 10.8).

Satu peringatan sejak awal. Titrasi pengendapan tampak seperti titrasi asam–basa dengan "pAg" menggantikan pH, dan banyak rumusnya memang sejajar. Tetapi endapan membawa masalah yang tidak dimiliki larutan: ia mempunyai **permukaan**. Permukaan menyerap ion, menahan titran, membentuk kristal campuran, dan dapat bereaksi lagi dengan titran berikutnya. Separuh dari keberhasilan titrasi pengendapan adalah kimia permukaan yang kita pelajari di Bab 7, bukan hanya *K*sp.

::: {.kuis}
**Pertanyaan pembuka**

1. Mengapa hampir semua titrasi pengendapan memakai ion perak, padahal banyak ion lain membentuk endapan?
2. Kurva titrasi asam–basa digambar dalam pH. Besaran apa yang sesuai untuk titrasi pengendapan, dan apa yang menentukan besar lompatannya?
3. Campuran iodida dan klorida dititrasi dengan AgNO₃. Mengapa dua titik ekuivalen dapat terlihat, dan mengapa campuran bromida dan klorida memberi hasil yang kurang teliti?
4. Pada metode Mohr, indikatornya adalah kromat, yang membentuk endapan merah bata dengan perak. Mengapa titrasi ini harus dikerjakan pada pH sekitar 6,5–10?
5. Pada metode Volhard untuk klorida, endapan AgCl harus disaring atau dilapisi sebelum titrasi balik. Apa yang terjadi bila tidak?
6. Indikator Fajans berubah warna di **permukaan** endapan, bukan dalam larutan. Mengapa muatan permukaan berbalik tepat di titik ekuivalen?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. menjelaskan syarat reaksi titrasi pengendapan dan menghitung kelengkapannya dari *K*sp;
2. membuat dan membakukan larutan baku AgNO₃ dan KSCN;
3. menghitung kurva titrasi pengendapan (pAg dan pX) di setiap daerah, dan volume dari pAg dengan satu persamaan;
4. menjelaskan pengaruh konsentrasi dan *K*sp terhadap lompatan pAg;
5. menghitung kurva dan titik ekuivalen titrasi campuran halida, serta menjelaskan galat kristal campuran;
6. menjelaskan kimia metode Mohr, menghitung konsentrasi kromat yang diperlukan dan galatnya, serta pengaruh pH;
7. menjelaskan metode Volhard langsung dan balik, termasuk galat konversi AgCl menjadi AgSCN dan cara mencegahnya;
8. menjelaskan cara kerja indikator adsorpsi Fajans dan memilih indikatornya;
9. memilih metode argentometri yang tepat untuk sampel nyata dan menghitung hasilnya.
:::

::: {.mat}
**Prasyarat**

*K*sp, kelarutan, efek ion senama, dan pengendapan bertingkat (subbab 4.4–4.5); tetapan pembentukan kompleks (subbab 4.10); endapan koloid, adsorpsi, dan kopresipitasi (subbab 7.3 dan 7.5); dasar titrimetri: galat titrasi, syarat reaksi, kurva titrasi, larutan baku (Bab 8); fraksi α asam lemah (subbab 5.10). Tetapan dari Lampiran B dan C pada 25 °C; aktivitas diabaikan kecuali disebut.
:::

## 10.1 Argentometri dan syarat reaksi pengendapan

Syarat reaksi titrasi dari subbab 8.3 berlaku juga di sini: stoikiometri tunggal, cepat, lengkap, dan titik akhirnya dapat dideteksi. Untuk reaksi pengendapan, syarat-syarat itu menjadi sangat membatasi.

- **Lengkap.** Untuk endapan 1 : 1 seperti AgX, di titik ekuivalen [Ag⁺] = [X⁻] = √*K*sp. Fraksi analit yang belum mengendap adalah *f* = √*K*sp/*C*, dengan *C* konsentrasi analit di titik ekuivalen (Contoh 8.5).
- **Cepat.** Banyak endapan terbentuk lambat dari larutan lewat jenuh (subbab 7.2), misalnya kalsium oksalat dan magnesium amonium fosfat. Titrasi memerlukan endapan yang terbentuk seketika ketika setetes titran masuk.
- **Stoikiometri tunggal dan bersih.** Endapan harus berkomposisi tetap dan tidak membawa ion lain berlebihan lewat kopresipitasi.
- **Titik akhir dapat dideteksi.** Harus ada cara melihat saat analit habis.

Hanya sedikit reaksi yang memenuhi semuanya. Garam perak dari halida dan pseudohalida (Cl⁻, Br⁻, I⁻, SCN⁻, CN⁻) adalah pengecualian yang menyenangkan: kelarutannya sangat kecil, terbentuk seketika, komposisinya tetap, dan ada beberapa cara yang baik untuk mendeteksi titik akhirnya. Karena itulah titrasi pengendapan hampir identik dengan **argentometri** (dari *argentum*, perak). Sisanya, seperti titrasi sulfat dengan barium atau seng dengan heksasianoferat, jarang dipakai dan biasanya diganti metode lain.

**Larutan baku.** Perak nitrat dapat diperoleh dengan kemurnian baku primer: kristalnya dikeringkan pada sekitar 110 °C dan ditimbang langsung. Larutannya peka cahaya (Ag⁺ tereduksi menjadi perak logam yang abu-abu), sehingga disimpan dalam botol cokelat dan dijauhkan dari cahaya matahari langsung. Untuk pekerjaan paling teliti, AgNO₃ tetap dibakukan dengan **NaCl** baku primer (dikeringkan pada 500–600 °C), memakai metode yang sama dengan analisis sampel sehingga galat titik akhir saling meniadakan. Kalium atau amonium tiosianat (titran metode Volhard) bersifat higroskopis dan tidak murni, sehingga larutannya selalu dibakukan terhadap AgNO₃ baku.

::: {.contoh}
**Contoh 10.1 · Seberapa lengkap pengendapan di titik ekuivalen?**

Hitung tetapan reaksi titrasi, [Ag⁺] di titik ekuivalen, dan fraksi analit yang belum mengendap (*f*) untuk titrasi Cl⁻, Br⁻, I⁻, dan SCN⁻ dengan Ag⁺, bila konsentrasi analit di titik ekuivalen 0,0500 M. *K*sp: AgCl 1,8 × 10⁻¹⁰; AgBr 5,0 × 10⁻¹³; AgI 8,3 × 10⁻¹⁷; AgSCN 1,1 × 10⁻¹².

**Perkiraan.** Untuk AgCl, √*K*sp ≈ 1,3 × 10⁻⁵ M; dibagi 0,05 menjadi sekitar 3 × 10⁻⁴, yaitu 0,03 %. Yang lain jauh lebih kecil.

**Penyelesaian.** Tetapan reaksi Ag⁺ + X⁻ → AgX(s) adalah *K* = 1/*K*sp.

| Endapan | *K* | [Ag⁺] di titik ekuivalen (M) | pAg | *f* |
|---|---|---|---|---|
| AgCl | 5,6 × 10⁹ | 1,34 × 10⁻⁵ | 4,87 | 0,027 % |
| AgSCN | 9,1 × 10¹¹ | 1,05 × 10⁻⁶ | 5,98 | 0,0021 % |
| AgBr | 2,0 × 10¹² | 7,1 × 10⁻⁷ | 6,15 | 0,0014 % |
| AgI | 1,2 × 10¹⁶ | 9,1 × 10⁻⁹ | 8,04 | 0,000 018 % |

**Memahami hasil.** Semuanya memenuhi batas 0,1 % dari subbab 8.3, bahkan AgCl yang paling larut. Bandingkan dengan Contoh 8.5: untuk pengendapan 1 : 1 syaratnya *K*sp ≤ (0,001*C*)², yaitu 2,5 × 10⁻⁹ pada 0,05 M. AgCl lolos dengan selisih sekitar 14 kali, tidak banyak. Karena *f* = √*K*sp/*C* sebanding dengan 1/*C*, mengencerkan sepuluh kali sudah membuat klorida mendekati batas. Itu sebabnya klorida dalam air minum yang encer (sekitar 10⁻³ M) dititrasi dengan titran encer dan memerlukan koreksi blanko yang cermat (subbab 10.8).
:::

::: {.contoh}
**Contoh 10.2 · Membakukan perak nitrat dengan natrium klorida**

Sebanyak 0,1462 g NaCl baku primer (*M* = 58,44 g/mol) dilarutkan dalam air dan dititrasi dengan larutan AgNO₃ sampai titik akhir pada 24,85 mL. Hitung konsentrasi AgNO₃. Gay-Lussac memakai "larutan normal" NaCl yang 100 mL-nya tepat mengendapkan 1 g perak. Berapa gram NaCl per liter larutan itu?

**Perkiraan.** 146 mg NaCl sekitar 2,5 mmol; dibagi 25 mL menjadi sekitar 0,10 M. Untuk 1 g perak (sekitar 9,3 mmol) diperlukan sekitar 9,3 × 58 ≈ 540 mg NaCl per 100 mL, atau sekitar 5,4 g/L.

**Penyelesaian.** mmol NaCl = 146,2/58,44 = 2,5017 mmol; *c*(AgNO₃) = 2,5017/24,85 = 0,1007 M. Untuk larutan Gay-Lussac: 1,000 g Ag = 1000/107,868 = 9,2706 mmol; NaCl = 9,2706 × 58,44 = 541,8 mg per 100 mL, yaitu 5,418 g/L.

**Memahami hasil.** Konsentrasi Gay-Lussac dipilih supaya **volume langsung memberi kadar**: 100 mL berarti 1 g perak, sehingga untuk sampel 1 g, 90,0 mL berarti paduan berkadar 900 per seribu, kadar perak koin Prancis waktu itu. Ini contoh awal "berat faktor" dari subbab 8.5. Ia juga memakai larutan sepuluh kali lebih encer (larutan "desimal") untuk mendekati titik akhir dengan langkah yang sangat kecil.
:::

::: {.ilmuwan}
**Jejak ilmuwan · Gay-Lussac dan perak di Mint Paris**

Joseph Louis Gay-Lussac (1778–1850) lebih dikenal dari hukum gas dan penerbangan balonnya, tetapi ia juga penguji di lembaga percetakan uang Prancis. Di sana ia menghadapi pertanyaan yang sangat praktis: bagaimana mengukur kadar perak dalam paduan koin dengan ketelitian yang dapat diandalkan setiap hari? Jawabannya, yang diterbitkan oleh Komisi Mata Uang dan Medali pada 1832, adalah titrasi perak dengan larutan garam dapur. Ia tidak memakai indikator. Penguji menambahkan larutan garam ke larutan perak dalam botol bertutup, mengocoknya kuat-kuat sampai AgCl menggumpal dan cairan di atasnya jernih, lalu menambahkan larutan garam desimal sedikit demi sedikit dan melihat apakah masih muncul kekeruhan baru. Bila tidak ada lagi kekeruhan, titik akhir tercapai. Untuk perak berkadar sekitar 900 per seribu, sampel ditimbang sehingga titik akhir selalu jatuh di dekat 100 mL larutan normal, dan hanya bagian kecil terakhir yang diukur dengan larutan desimal.

*Pelajaran untuk kita:* Gay-Lussac tidak menunggu indikator ditemukan. Ia merancang prosedur supaya titik akhir yang paling peka, yaitu munculnya kekeruhan pertama dalam cairan jernih, terjadi di tempat yang ia inginkan. Membuat sampel "mendekati" titik akhir dengan larutan pekat, lalu menyelesaikannya dengan larutan encer, adalah gagasan yang masih kita pakai setiap kali menitrasi dengan tetesan setengah di dekat titik akhir.
:::

::: {.kuis}
**Kuis cepat 10.1**

(a) Pada konsentrasi analit berapa di titik ekuivalen fraksi Cl⁻ yang belum mengendap sebagai AgCl mencapai 0,1 %? (b) Mengapa titrasi Ca²⁺ dengan oksalat tidak dipakai sebagai titrasi pengendapan, walaupun *K*sp CaC₂O₄ cukup kecil?
:::

## 10.2 Kurva titrasi pengendapan

Pada titrasi asam–basa kita menggambar pH; di sini kita menggambar **pAg** = −log [Ag⁺] (atau pX = −log [X⁻]). Keduanya terhubung oleh *K*sp: pAg + pX = p*K*sp, sehingga kurva yang satu adalah cerminan kurva yang lain. pAg dapat diukur langsung dengan elektrode perak (Bab 12), sehingga kurva ini bukan sekadar alat hitung.

Seperti pada Bab 9, kurva dibagi menjadi daerah dengan soal kesetimbangan yang berbeda.

1. **Sebelum titrasi.** Hanya ada X⁻; [Ag⁺] = 0 dan pAg tidak terdefinisi (dalam praktik ditentukan oleh pengotor).
2. **Sebelum titik ekuivalen.** X⁻ berlebih. [X⁻] ≈ sisa X⁻ secara stoikiometri, lalu [Ag⁺] = *K*sp/[X⁻]. Ini setara dengan daerah "asam sisa" pada titrasi asam kuat.
3. **Di titik ekuivalen.** Larutan jenuh AgX murni: [Ag⁺] = [X⁻] = √*K*sp, pAg = ½p*K*sp.
4. **Sesudah titik ekuivalen.** Ag⁺ berlebih; [Ag⁺] ≈ kelebihan Ag⁺ secara stoikiometri.

Pendekatan di daerah 2 dan 4 mengabaikan endapan yang larut kembali. Di dekat titik ekuivalen, sumbangan itu menjadi sebanding dengan sisa stoikiometri, dan pendekatan gagal. Neraca massa memberi persamaan yang berlaku di seluruh kurva. Semua perak dan semua X⁻ yang tidak berada dalam endapan berada dalam larutan, dan endapan mengandung Ag dan X dalam jumlah yang sama. Maka selisih perak total dan X total sama dengan selisih keduanya dalam larutan:

$$\frac{C_\text{Ag}V - C_\text{X}V_\text{X}}{V + V_\text{X}} = [\text{Ag}^+] - [\text{X}^-] \qquad \text{(10.1)}$$

Seperti persamaan induk Bab 9, persamaan ini paling mudah dipakai dengan pAg sebagai masukan. Bila *d* = [Ag⁺] − *K*sp/[Ag⁺],

$$V = V_\text{X}\,\frac{C_\text{X} + d}{C_\text{Ag} - d} \qquad \text{(10.2)}$$

::: {.contoh}
**Contoh 10.3 · Kurva titrasi klorida dengan perak nitrat**

Sebanyak 50,00 mL NaCl 0,0500 M dititrasi dengan AgNO₃ 0,1000 M. Hitung pAg dan pCl pada 5,00; 10,00; 20,00; 24,00; 24,90; 25,00; 25,10; 26,00; dan 30,00 mL.

**Perkiraan.** Titik ekuivalen di 25,00 mL, pAg = ½ × 9,74 = 4,87. Pada 20 mL tersisa 0,5 mmol Cl⁻ dalam 70 mL, [Cl⁻] ≈ 0,007, pCl ≈ 2,15, pAg ≈ 9,74 − 2,15 = 7,6. Pada 30 mL kelebihan 0,5 mmol Ag⁺ dalam 80 mL, pAg ≈ 2,2.

**Penyelesaian.** p*K*sp AgCl = 9,74. Dengan pendekatan per daerah (dan diperiksa dengan (10.2)):

| *V* AgNO₃ (mL) | 5,00 | 10,00 | 20,00 | 24,00 | 24,90 | 25,00 | 25,10 | 26,00 | 30,00 |
|---|---|---|---|---|---|---|---|---|---|
| pAg | 8,31 | 8,14 | 7,60 | 6,88 | 5,87 | 4,87 | 3,87 | 2,88 | 2,20 |
| pCl | 1,44 | 1,60 | 2,15 | 2,87 | 3,87 | 4,87 | 5,87 | 6,86 | 7,54 |

Contoh satu titik: pada 24,90 mL, Cl⁻ sisa = 2,500 − 2,490 = 0,010 mmol dalam 74,90 mL, [Cl⁻] = 1,34 × 10⁻⁴ M, pCl = 3,87, pAg = 9,74 − 3,87 = 5,87.

**Memahami hasil.** pAg turun 2,0 satuan antara 24,90 dan 25,10 mL (±0,4 %), lompatan yang cukup untuk dideteksi tetapi jauh lebih kecil dari titrasi HCl 0,1 M (sekitar 6 satuan pH pada rentang yang sama). Alasannya: titrasi asam–basa memakai "endapan" yang luar biasa tidak larut, yaitu air, dengan *K*w = 10⁻¹⁴, sedangkan AgCl hanya 10⁻⁹·⁷⁴. Lompatan ditentukan oleh seberapa jauh kesetimbangan berada di pihak produk.
:::

::: {.contoh}
**Contoh 10.4 · Volume dari pAg**

Untuk titrasi Contoh 10.3, hitung dengan (10.2) volume AgNO₃ yang memberi pAg 6,00; 5,00; 4,87; 4,50; dan 3,00.

**Perkiraan.** pAg 4,87 adalah titik ekuivalen, 25,00 mL. pAg 3,00 berarti kelebihan Ag⁺ 10⁻³ M dalam sekitar 75 mL, yaitu 0,075 mmol = 0,75 mL lewat titik ekuivalen.

**Penyelesaian.** Pada pAg 6,00: [Ag⁺] = 1,0 × 10⁻⁶, [Cl⁻] = 1,8 × 10⁻⁴, *d* = −1,79 × 10⁻⁴; *V* = 50,00 × (0,0500 − 0,000179)/(0,1000 + 0,000179) = 24,87 mL. Dengan cara yang sama: pAg 5,00 → 24,99 mL; 4,87 → 25,00 mL; 4,50 → 25,02 mL; 3,00 → 25,76 mL.

**Memahami hasil.** Antara pAg 6 dan pAg 4,5 hanya ada 0,15 mL. Bila sebuah indikator mengubah warna di mana pun dalam rentang pAg itu, galatnya tidak lebih dari 0,5 %; bila di rentang 5,0–4,5, galatnya tidak lebih dari 0,1 %. Inilah cara memilih indikator untuk argentometri: cari pAg tempat indikator bekerja, lalu baca volumenya. Pada subbab 10.5–10.7 kita akan melihat bahwa ketiga indikator klasik masing-masing "mengukur" pAg dengan cara yang berbeda.
:::

<!-- GAMBAR NANTI: kurva titrasi 50,00 mL NaCl 0,0500 M dengan AgNO3 0,1000 M (0–35 mL), pAg (kiri) dan pCl (kanan) dengan cerminan terhadap pAg 4,87; tandai titik ekuivalen dan daerah stoikiometri -->

::: {.kuis}
**Kuis cepat 10.2**

(a) Berapa pAg pada 12,50 mL dalam titrasi Contoh 10.3? (b) Mengapa pAg sebelum titrasi tidak dapat dihitung, sedangkan pCl dapat?
:::

## 10.3 Faktor yang menentukan ketajaman titik akhir

Dari hitungan di atas, dua hal menentukan besar lompatan pAg: **konsentrasi** dan ***K*sp**. Konsentrasi bekerja dengan cara yang sama seperti pada asam–basa: sebelum titik ekuivalen, sisa X⁻ sebanding dengan *C*; sesudahnya, kelebihan Ag⁺ juga sebanding dengan *C*. *K*sp bekerja hanya pada bagian sebelum titik ekuivalen: makin kecil *K*sp, makin kecil [Ag⁺] = *K*sp/[X⁻] di sana, sehingga pAg sebelum titik ekuivalen makin tinggi.

::: {.otak}
**Otak-atik: konsentrasi lawan *K*sp**

Hitung pAg pada 99,8 % dan 100,2 % titik ekuivalen (24,95 dan 25,05 mL; analit *C*/2 sebanyak 50,00 mL dititrasi dengan AgNO₃ *C*) untuk tiga halida dan tiga konsentrasi:

| *C* AgNO₃ | AgCl | AgBr | AgI |
|---|---|---|---|
| 0,1 M | 5,59 → 4,16 (1,43) | 8,13 → 4,18 (3,95) | 11,91 → 4,18 (7,73) |
| 0,01 M | 4,98 → 4,77 (0,21) | 7,13 → 5,17 (1,96) | 10,91 → 5,18 (5,73) |
| 0,001 M | 4,88 → 4,86 (0,02) | 6,35 → 5,95 (0,40) | 9,91 → 6,18 (3,73) |

Angka dalam kurung adalah besar lompatan. Perhatikan tiga hal. (1) Sesudah titik ekuivalen, pAg pada 0,1 M sama untuk ketiga halida (4,16–4,18): kelebihan Ag⁺ tidak peduli endapan mana yang ada. (2) Sebelum titik ekuivalen, pAg naik hampir sama dengan selisih p*K*sp. (3) Untuk klorida 0,001 M, lompatan praktis hilang: pada [Cl⁻] sekecil itu, endapan yang larut kembali (√*K*sp = 1,3 × 10⁻⁵ M) sebanding dengan sisa Cl⁻, sehingga tidak ada lagi "sisa stoikiometri" yang jelas.

Pelajarannya sama dengan Bab 9: lompatan yang besar memerlukan kesetimbangan yang jauh di pihak produk **dan** konsentrasi yang cukup. Iodida dapat dititrasi sampai 0,001 M; klorida sebaiknya tidak di bawah sekitar 0,01 M bila memakai indikator.
:::

Selain dua faktor itu, ada faktor yang khas endapan.

- **Pelarut.** Menambahkan etanol atau aseton menurunkan kelarutan AgCl (konstanta dielektrik lebih rendah), sehingga lompatan membesar. Cara ini dipakai untuk klorida yang encer.
- **Suhu.** Kelarutan naik dengan suhu, sehingga titrasi dikerjakan pada suhu kamar.
- **Adsorpsi.** Sebelum titik ekuivalen, AgCl menyerap Cl⁻ berlebih ke permukaannya (subbab 7.3). Ion yang teradsorpsi ini lambat dilepaskan, sehingga titik akhir dapat muncul sedikit terlalu awal bila titrasi terlalu cepat. Pengocokan kuat dan penambahan perlahan di dekat titik akhir menolong.
- **Kecepatan pembentukan dan koagulasi.** Endapan koloid yang tetap tersebar memberi permukaan besar; ini merugikan pada metode Mohr dan Volhard, tetapi justru diperlukan pada metode Fajans (subbab 10.7).

::: {.contoh}
**Contoh 10.5 · Seberapa kecil klorida yang masih dapat dititrasi?**

Gunakan aturan bahwa titrasi dengan indikator memerlukan lompatan pAg sekitar 1 satuan antara 99,8 % dan 100,2 % titik ekuivalen. Dari tabel Otak-atik, perkirakan konsentrasi AgNO₃ terendah untuk klorida dan untuk iodida.

**Perkiraan.** Klorida: 1,43 satuan pada 0,1 M, 0,21 pada 0,01 M. Batasnya di antara keduanya, lebih dekat ke 0,1 M. Iodida: masih 3,7 satuan pada 0,001 M, jadi jauh di bawahnya.

**Penyelesaian.** Hitungan dengan (10.2) yang sama memberi lompatan 1,0 satuan untuk klorida pada AgNO₃ sekitar 0,057 M (analit sekitar 0,029 M); pada 0,05 M lompatannya 0,91. Untuk iodida, lompatan 1 satuan baru tercapai pada titran sekitar 4 × 10⁻⁵ M, konsentrasi yang begitu kecil sehingga masalah lain (adsorpsi, blanko, pengotor) lebih membatasi.

**Memahami hasil.** Untuk klorida, "aturan praktis" titran sekitar 0,1 M bukan kebiasaan, tetapi akibat langsung *K*sp AgCl. Bila sampel lebih encer, analis punya tiga pilihan: memekatkan sampel (menguapkan), menurunkan kelarutan AgCl (menambahkan etanol), atau memakai deteksi potensiometri yang dapat menemukan titik belok kurva walaupun lompatannya kecil.
:::

::: {.kuis}
**Kuis cepat 10.3**

(a) Mengapa pAg sesudah titik ekuivalen pada 0,1 M hampir sama untuk AgCl, AgBr, dan AgI? (b) Sebutkan dua cara memperbesar lompatan pada titrasi klorida yang encer.
:::

## 10.4 Titrasi campuran halida

Bila larutan mengandung dua halida, Ag⁺ mengendapkan lebih dulu halida yang membentuk endapan **paling tidak larut** (dalam ukuran [Ag⁺] yang diperlukan), persis seperti pengendapan bertingkat di subbab 4.5. Endapan kedua baru mulai terbentuk ketika [Ag⁺] cukup besar untuk melampaui *K*sp-nya. Bila *K*sp berbeda cukup jauh, kurva memperlihatkan dua lompatan dan kedua halida dapat ditentukan dari satu titrasi, biasanya secara potensiometri dengan elektrode perak.

::: {.contoh}
**Contoh 10.6 · Iodida dan klorida dalam satu titrasi**

Sebanyak 50,00 mL larutan berisi I⁻ 0,0500 M dan Cl⁻ 0,0800 M dititrasi dengan AgNO₃ 0,1000 M. (a) Pada volume berapa AgCl mulai mengendap, dan berapa fraksi iodida yang masih tersisa saat itu? (b) Hitung pAg pada 15,00; 24,90; 25,00; 40,00; 64,90; 65,00; dan 65,10 mL.

**Perkiraan.** Iodida 2,50 mmol habis di 25 mL; klorida 4,00 mmol habis 40 mL kemudian, di 65 mL. AgCl mulai mengendap ketika [Ag⁺] = *K*sp(AgCl)/[Cl⁻], dengan [Cl⁻] ≈ 4,00/75 = 0,053 M: [Ag⁺] ≈ 3 × 10⁻⁹. Pada [Ag⁺] itu, [I⁻] = 8,3 × 10⁻¹⁷/3 × 10⁻⁹ ≈ 2 × 10⁻⁸ M, sangat kecil.

**Penyelesaian.** (a) Di dekat 25,00 mL, [Cl⁻] = 4,000/75,00 = 0,05333 M, sehingga AgCl mulai mengendap pada [Ag⁺] = 1,8 × 10⁻¹⁰/0,05333 = 3,37 × 10⁻⁹ M (pAg 8,47). Pada saat itu [I⁻] = 8,3 × 10⁻¹⁷/3,37 × 10⁻⁹ = 2,46 × 10⁻⁸ M, yaitu 7,4 × 10⁻⁷ dari iodida semula, atau 0,000 07 %. (b) Dengan neraca massa untuk kedua halida:

| *V* AgNO₃ (mL) | 15,00 | 24,90 | 25,00 | 40,00 | 64,90 | 65,00 | 65,10 |
|---|---|---|---|---|---|---|---|
| pAg | 14,27 | 12,21 | 8,47 | 8,19 | 5,69 | 4,87 | 4,05 |

**Memahami hasil.** Titik ekuivalen iodida tampak sebagai lompatan pAg dari sekitar 12 ke 8,5, lalu pAg **berhenti** di 8,47 karena AgCl mulai mengendap dan menyangga [Ag⁺], sama seperti penyangga pada titrasi asam poliprotik. Lompatan kedua di 65 mL adalah titik ekuivalen klorida. Secara teori, pemisahannya nyaris sempurna. Dalam praktik, titik ekuivalen pertama sedikit terlambat karena endapan AgI yang baru terbentuk menyerap Cl⁻ dan Ag⁺, dan sebagian AgCl terbentuk di daerah yang konsentrasi Ag⁺-nya setempat tinggi dekat ujung buret. Hasilnya tetap cukup baik untuk banyak keperluan.
:::

<!-- GAMBAR NANTI: kurva titrasi campuran I- 0,0500 M + Cl- 0,0800 M (50,00 mL) dengan AgNO3 0,1000 M, pAg terhadap V (0–75 mL); tandai titik ekuivalen I- (25 mL), dataran pAg 8,47 tempat AgCl mulai mengendap, dan titik ekuivalen Cl- (65 mL) -->

::: {.awas}
**Awas: bromida dan klorida membentuk kristal campuran**

Menurut *K*sp, campuran Br⁻ dan Cl⁻ juga seharusnya terpisah (*K*sp berbeda 360 kali). Kenyataannya, titik ekuivalen bromida sering terlambat 1–2 %, dan hasil kloridanya terlalu rendah dengan jumlah yang sama. Penyebabnya adalah **kristal campuran** (subbab 7.5): ion Cl⁻ dan Br⁻ cukup mirip ukurannya sehingga Cl⁻ masuk ke kisi AgBr selama bromida diendapkan. Klorida itu "ikut terhitung" sebagai bromida, dan anggapan bahwa endapan pertama murni AgBr gagal. Iodida jauh lebih besar dari klorida, sehingga kristal campuran AgI–AgCl jauh lebih sedikit. Perhitungan *K*sp memberi batas terbaik yang mungkin; kimia padatan menentukan apakah batas itu tercapai.
:::

::: {.kuis}
**Kuis cepat 10.4**

(a) Larutan berisi Br⁻ 0,0500 M dan Cl⁻ 0,0500 M. Berapa [Ag⁺] saat AgCl mulai mengendap (abaikan perubahan volume), dan berapa fraksi Br⁻ yang tersisa? (b) Mengapa dataran pAg di antara kedua titik ekuivalen disebut penyangga?
:::
