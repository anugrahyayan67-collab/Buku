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

::: {.strategi}
**Jalur baca · 10.1, 10.2, 10.5**

Titrasi pengendapan mengikuti dua ion yang saling menangkap menjadi endapan, misalnya perak dan klorida. Subbab 10.1 menyebut syarat reaksi yang layak dipakai, subbab 10.2 menghitung kurvanya, dan subbab 10.5 menunjukkan cara cerdik Mohr menandai titik akhir dengan endapan berwarna kedua. Sebelum titik ekuivalen, ion analit yang berlebih; sesudahnya, ion titran yang berlebih, dan pergantian itulah yang membuat kurva melompat.

**Cek setelah contoh.** Selama endapan ada dan kesetimbangan tercapai, hasil kali kedua ion harus sama dengan *K*sp; bila hitunganmu melanggarnya, ada langkah yang keliru.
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

**Kelarutan yang sebenarnya: aktivitas dan kompleks.** Rumus *f* = √*K*sp/*C* memakai dua penyederhanaan, dan seorang analis perlu tahu kapan keduanya mulai menipu. Yang pertama: *K*sp termodinamika ditulis dengan **aktivitas** (subbab 4.12 dan 4.13). Larutan di titik ekuivalen bukan air murni. Titrasi NaCl dengan AgNO₃ menghasilkan NaNO₃ dalam jumlah setara dengan analit, dan metode Volhard bekerja dalam HNO₃ sekitar 0,5–1 M. Dalam larutan seperti itu koefisien aktivitas Ag⁺ dan Cl⁻ lebih kecil dari satu, sehingga hasil kali **konsentrasi** yang setimbang dengan endapan lebih besar dari *K*sp: [Ag⁺][Cl⁻] = *K*sp/(γ_Ag γ_Cl). Yang kedua: perak dalam larutan tidak hanya berada sebagai Ag⁺. Dengan klorida ia membentuk serangkaian kompleks, dengan tetapan bertahap kira-kira

$$\begin{aligned}
\text{Ag}^+ + \text{Cl}^- &\rightleftharpoons \text{AgCl(aq)} & \log K_1 &= 3{,}31\\
\text{AgCl(aq)} + \text{Cl}^- &\rightleftharpoons \text{AgCl}_2^- & \log K_2 &= 2{,}00\\
\text{AgCl}_2^- + \text{Cl}^- &\rightleftharpoons \text{AgCl}_3^{2-} & \log K_3 &= 0{,}04
\end{aligned}$$

Kelarutan total perak adalah jumlah semua spesies itu, persis seperti gagasan umum di subbab 5.5. Setiap suku dapat ditulis dengan *K*sp dan tetapan keseluruhan β (subbab 4.10), karena [Ag⁺] = *K*sp/[Cl⁻]:

$$s = \frac{K_\text{sp}}{[\text{Cl}^-]} + K_\text{sp}\beta_1 + K_\text{sp}\beta_2[\text{Cl}^-] + K_\text{sp}\beta_3[\text{Cl}^-]^2 \qquad \text{(10.1)}$$

Suku pertama turun ketika klorida bertambah (efek ion senama), suku kedua tetap (AgCl(aq) adalah "molekul" netral yang konsentrasinya tidak bergantung pada [Cl⁻] selama ada endapan), dan suku ketiga dan keempat naik. Akibatnya kelarutan punya **minimum**. Dua contoh berikut menghitung seberapa besar kedua koreksi itu.

::: {.contoh}
**Contoh 10.2 · AgCl dalam larutan bergaram**

Hitung kelarutan AgCl (*s* = [Ag⁺] = [Cl⁻], abaikan kompleks) dalam air murni dan dalam larutan berkekuatan ion 0,010; 0,10; dan 0,50 M (misalnya NaNO₃ atau HNO₃). Pakai persamaan Davies, log γ = −0,51*z*²[√μ/(1 + √μ) − 0,3μ], untuk kedua ion. Apa artinya bagi titik ekuivalen titrasi klorida?

**Perkiraan.** Pada μ = 0,1, γ ion bermuatan satu sekitar 0,8. Maka *s* = √*K*sp/γ naik sekitar 1/0,8, yaitu sekitar 25 %.

**Penyelesaian.** Karena γ_Ag = γ_Cl = γ, *s*² γ² = *K*sp, sehingga *s* = √*K*sp/γ.

| μ (M) | 0 | 0,010 | 0,10 | 0,50 |
|---|---|---|---|---|
| γ (Davies) | 1 | 0,902 | 0,781 | 0,733 |
| *s* (M) | 1,34 × 10⁻⁵ | 1,49 × 10⁻⁵ | 1,72 × 10⁻⁵ | 1,83 × 10⁻⁵ |
| kenaikan | | 11 % | 28 % | 36 % |

**Memahami hasil.** Kenaikan sepertiga dari kelarutan terdengar besar, tetapi lihat ukuran yang penting bagi analis: fraksi yang tidak mengendap. Pada 0,05 M, *f* naik dari 0,027 % menjadi sekitar 0,034 % (μ 0,1). Masih jauh di bawah 0,1 %. Jadi untuk titrasi pada konsentrasi biasa, mengabaikan aktivitas menggeser pAg titik ekuivalen hanya sekitar 0,1 satuan (dari 4,87 ke sekitar 4,76) dan tidak mengubah kesimpulan. Koreksi aktivitas menjadi penting pada dua keadaan: larutan yang sangat encer (karena *f* sudah dekat batas) dan pengukuran pAg dengan elektrode, yang menanggapi **aktivitas** Ag⁺, bukan konsentrasinya (Bab 12).
:::

::: {.contoh}
**Contoh 10.3 · Mengapa klorida berlebih justru melarutkan AgCl**

Dengan (10.1) dan tetapan di atas (*K*sp 1,8 × 10⁻¹⁰), hitung kelarutan total perak dalam larutan yang setimbang dengan AgCl padat bila [Cl⁻] = 1,0 × 10⁻⁴; 1,0 × 10⁻³; 1,0 × 10⁻²; 0,10; dan 1,0 M. Pada [Cl⁻] berapa kelarutannya minimum? Bandingkan dengan kelarutan dalam air murni.

**Rencana.** Hitung β₁ = 10³·³¹, β₂ = 10⁵·³¹, β₃ = 10⁵·³⁵, lalu jumlahkan keempat suku. Minimum terjadi ketika turunan *s* terhadap [Cl⁻] nol; bila suku β₃ diabaikan, −*K*sp/[Cl⁻]² + *K*sp β₂ = 0, sehingga [Cl⁻]min = 1/√β₂.

**Perkiraan.** 1/√β₂ = 10⁻²·⁶⁶ ≈ 2 × 10⁻³ M. Suku AgCl(aq) tetap *K*sp β₁ ≈ 1,8 × 10⁻¹⁰ × 2000 ≈ 4 × 10⁻⁷ M, jadi kelarutan minimum tidak mungkin di bawah itu.

**Penyelesaian.**

| [Cl⁻] (M) | [Ag⁺] | [AgCl(aq)] | [AgCl₂⁻] | [AgCl₃²⁻] | *s* total |
|---|---|---|---|---|---|
| 1,0 × 10⁻⁴ | 1,8 × 10⁻⁶ | 3,7 × 10⁻⁷ | 3,7 × 10⁻⁹ | 4 × 10⁻¹³ | 2,2 × 10⁻⁶ |
| 1,0 × 10⁻³ | 1,8 × 10⁻⁷ | 3,7 × 10⁻⁷ | 3,7 × 10⁻⁸ | 4 × 10⁻¹¹ | 5,8 × 10⁻⁷ |
| 1,0 × 10⁻² | 1,8 × 10⁻⁸ | 3,7 × 10⁻⁷ | 3,7 × 10⁻⁷ | 4,0 × 10⁻⁹ | 7,6 × 10⁻⁷ |
| 0,10 | 1,8 × 10⁻⁹ | 3,7 × 10⁻⁷ | 3,7 × 10⁻⁶ | 4,0 × 10⁻⁷ | 4,4 × 10⁻⁶ |
| 1,0 | 1,8 × 10⁻¹⁰ | 3,7 × 10⁻⁷ | 3,7 × 10⁻⁵ | 4,0 × 10⁻⁵ | 7,7 × 10⁻⁵ |

Minimum berada pada [Cl⁻] = 2,2 × 10⁻³ M dengan *s* = 5,3 × 10⁻⁷ M, sekitar 25 kali lebih kecil dari kelarutan dalam air murni (1,34 × 10⁻⁵ M). Dalam NaCl 1 M, kelarutannya 7,7 × 10⁻⁵ M, hampir **enam kali lebih besar** dari dalam air murni.

**Memahami hasil.** Grafik log *s* terhadap log [Cl⁻] berbentuk huruf V yang lebar: sisi kiri turun dengan kemiringan −1 (Ag⁺ bebas), dasar datar ditentukan oleh AgCl(aq), dan sisi kanan naik dengan kemiringan +1 lalu +2 (kompleks anion). Ada tiga pelajaran praktis. (1) Pada gravimetri klorida, perak ditambahkan **sedikit** berlebih; pada gravimetri perak, klorida juga hanya sedikit berlebih (sekitar 10⁻³ M), karena kelebihan besar melarutkan endapan kembali. (2) Larutan AgCl dalam HCl pekat atau air laut tidak bisa dihitung dengan *K*sp saja; perak di air laut hampir seluruhnya berupa kompleks klorida. (3) Pada titrasi, sebelum titik ekuivalen klorida berlebih, sehingga sedikit perak tersembunyi sebagai AgCl(aq) dan AgCl₂⁻. Jumlahnya, sekitar 4 × 10⁻⁷ M, kecil terhadap 1,34 × 10⁻⁵ M di titik ekuivalen, sehingga kurva subbab 10.2 tetap sah. Tetapan kompleks ini berbeda beberapa persepuluh satuan log antara sumber yang satu dan yang lain, tetapi bentuk huruf V dan letak minimumnya tidak berubah.
:::

::: {.contoh}
**Contoh 10.4 · Membakukan perak nitrat dengan natrium klorida**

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

$$\frac{C_\text{Ag}V - C_\text{X}V_\text{X}}{V + V_\text{X}} = [\text{Ag}^+] - [\text{X}^-] \qquad \text{(10.2)}$$

Seperti persamaan induk Bab 9, persamaan ini paling mudah dipakai dengan pAg sebagai masukan. Bila *d* = [Ag⁺] − *K*sp/[Ag⁺],

$$V = V_\text{X}\,\frac{C_\text{X} + d}{C_\text{Ag} - d} \qquad \text{(10.3)}$$

::: {.contoh}
**Contoh 10.5 · Kurva titrasi klorida dengan perak nitrat**

Sebanyak 50,00 mL NaCl 0,0500 M dititrasi dengan AgNO₃ 0,1000 M. Hitung pAg dan pCl pada 5,00; 10,00; 20,00; 24,00; 24,90; 25,00; 25,10; 26,00; dan 30,00 mL.

**Perkiraan.** Titik ekuivalen di 25,00 mL, pAg = ½ × 9,74 = 4,87. Pada 20 mL tersisa 0,5 mmol Cl⁻ dalam 70 mL, [Cl⁻] ≈ 0,007, pCl ≈ 2,15, pAg ≈ 9,74 − 2,15 = 7,6. Pada 30 mL kelebihan 0,5 mmol Ag⁺ dalam 80 mL, pAg ≈ 2,2.

**Penyelesaian.** p*K*sp AgCl = 9,74. Dengan pendekatan per daerah (dan diperiksa dengan (10.3)):

| *V* AgNO₃ (mL) | 5,00 | 10,00 | 20,00 | 24,00 | 24,90 | 25,00 | 25,10 | 26,00 | 30,00 |
|---|---|---|---|---|---|---|---|---|---|
| pAg | 8,31 | 8,14 | 7,60 | 6,88 | 5,87 | 4,87 | 3,87 | 2,88 | 2,20 |
| pCl | 1,44 | 1,60 | 2,15 | 2,87 | 3,87 | 4,87 | 5,87 | 6,86 | 7,54 |

Contoh satu titik: pada 24,90 mL, Cl⁻ sisa = 2,500 − 2,490 = 0,010 mmol dalam 74,90 mL, [Cl⁻] = 1,34 × 10⁻⁴ M, pCl = 3,87, pAg = 9,74 − 3,87 = 5,87.

**Memahami hasil.** pAg turun 2,0 satuan antara 24,90 dan 25,10 mL (±0,4 %), lompatan yang cukup untuk dideteksi tetapi jauh lebih kecil dari titrasi HCl 0,1 M (sekitar 6 satuan pH pada rentang yang sama). Alasannya: titrasi asam–basa memakai "endapan" yang luar biasa tidak larut, yaitu air, dengan *K*w = 10⁻¹⁴, sedangkan AgCl hanya 10⁻⁹·⁷⁴. Lompatan ditentukan oleh seberapa jauh kesetimbangan berada di pihak produk.
:::

::: {.contoh}
**Contoh 10.6 · Volume dari pAg**

Untuk titrasi Contoh 10.5, hitung dengan (10.3) volume AgNO₃ yang memberi pAg 6,00; 5,00; 4,87; 4,50; dan 3,00.

**Perkiraan.** pAg 4,87 adalah titik ekuivalen, 25,00 mL. pAg 3,00 berarti kelebihan Ag⁺ 10⁻³ M dalam sekitar 75 mL, yaitu 0,075 mmol = 0,75 mL lewat titik ekuivalen.

**Penyelesaian.** Pada pAg 6,00: [Ag⁺] = 1,0 × 10⁻⁶, [Cl⁻] = 1,8 × 10⁻⁴, *d* = −1,79 × 10⁻⁴; *V* = 50,00 × (0,0500 − 0,000179)/(0,1000 + 0,000179) = 24,87 mL. Dengan cara yang sama: pAg 5,00 → 24,99 mL; 4,87 → 25,00 mL; 4,50 → 25,02 mL; 3,00 → 25,76 mL.

**Memahami hasil.** Antara pAg 6 dan pAg 4,5 hanya ada 0,15 mL. Bila sebuah indikator mengubah warna di mana pun dalam rentang pAg itu, galatnya tidak lebih dari 0,5 %; bila di rentang 5,0–4,5, galatnya tidak lebih dari 0,1 %. Inilah cara memilih indikator untuk argentometri: cari pAg tempat indikator bekerja, lalu baca volumenya. Pada subbab 10.5–10.7 kita akan melihat bahwa ketiga indikator klasik masing-masing "mengukur" pAg dengan cara yang berbeda.
:::

**Mengukur pAg secara langsung.** Kurva di atas bukan hanya hasil hitungan. Kawat perak yang dicelupkan ke larutan adalah elektrode yang potensialnya mengikuti persamaan Nernst untuk Ag⁺ + e⁻ ⇌ Ag(s) (Bab 12). Terhadap elektrode pembanding kalomel jenuh, potensial sel pada 25 °C adalah

$$E = E^{\circ\prime} + 0{,}05916 \log [\text{Ag}^+] = E^{\circ\prime} - 0{,}05916\,\text{pAg} \qquad \text{(10.4)}$$

dengan *E*°′ sekitar 0,558 V (0,799 V untuk Ag⁺/Ag dikurangi 0,241 V untuk kalomel jenuh, ditambah koreksi aktivitas dan potensial sambungan cair yang tidak kita ketahui dengan tepat). Setiap penurunan pAg satu satuan menaikkan *E* sebesar 59,16 mV, sehingga lompatan 2 satuan pAg pada Contoh 10.5 terbaca sebagai lompatan sekitar 120 mV. Karena itu titrasi potensiometri dengan elektrode perak menjadi cara utama argentometri modern: elektrode tidak peduli warna sampel, bekerja pada sampel keruh, dan memperlihatkan semua titik ekuivalen pada campuran halida.

Titik ekuivalen dicari dengan dua cara yang sudah kita kenal dari subbab 8.8: titik belok (turunan) dan plot Gran. Untuk pengendapan, fungsi Gran diperoleh dari neraca massa (10.2). Sesudah titik ekuivalen, [Cl⁻] dapat diabaikan terhadap [Ag⁺], sehingga (*V*X + *V*)[Ag⁺] = *C*Ag(*V* − *V*e). Mengganti [Ag⁺] dengan potensial dari (10.4) memberi

$$G = (V_\text{X} + V)\,10^{E/S} = 10^{E^{\circ\prime}/S}\,C_\text{Ag}\,(V - V_\text{e}) \qquad \text{(10.5)}$$

dengan *S* = 0,05916 V. Alur *G* terhadap *V* adalah garis lurus yang memotong sumbu *V* tepat di *V*e. Perhatikan bahwa *E*°′ hanya muncul dalam kemiringan. **Kita tidak perlu mengetahuinya** untuk menemukan *V*e, dan itu kebetulan yang sangat menguntungkan, karena *E*°′ elektrode perak yang nyata memang tidak pernah diketahui dengan tepat. Sebelum titik ekuivalen, cara yang sama dengan $(V_\text{X} + V)\cdot 10^{-E/S}$ memberi garis lain yang memotong sumbu di *V*e yang sama.

::: {.contoh}
**Contoh 10.7 · Titik ekuivalen argentometri dari turunan dan dari plot Gran**

Sebanyak 50,00 mL larutan klorida dititrasi dengan AgNO₃ 0,1000 M memakai elektrode perak dan elektrode kalomel jenuh. Data di sekitar titik ekuivalen dan sesudahnya:

| *V* (mL) | 24,40 | 24,50 | 24,60 | 24,70 | 24,80 | 26,00 | 27,00 | 28,00 | 29,00 |
|---|---|---|---|---|---|---|---|---|---|
| *E* (mV) | 190,2 | 205,7 | 247,1 | 323,5 | 344,0 | 395,8 | 409,5 | 418,2 | 424,5 |

(a) Tentukan *V*e dari turunan kedua memakai lima titik pertama. (b) Tentukan *V*e dengan plot Gran dari empat titik terakhir. Untuk memudahkan angka, pakai $G = (50{,}00 + V)\cdot 10^{(E - 400\ \text{mV})/59{,}16\ \text{mV}}$; geseran 400 mV hanya mengalikan *G* dengan tetapan. (c) Hitung konsentrasi klorida.

**Perkiraan.** Lompatan terbesar terjadi antara 24,60 dan 24,70 mL (76 mV), jadi *V*e sekitar 24,65 mL dan [Cl⁻] sekitar 24,6 × 0,1/50 ≈ 0,049 M.

**Penyelesaian.** (a) Turunan pertama Δ*E*/Δ*V* pada titik tengah 24,45; 24,55; 24,65; 24,75 mL adalah 155; 414; 764; 205 mV/mL. Turunan kedua pada 24,50; 24,60; 24,70 mL adalah +2590; +3500; −5590 mV/mL². Tanda berubah antara 24,60 dan 24,70; interpolasi linear: *V*e = 24,60 + 0,10 × 3500/(3500 + 5590) = **24,64 mL**. (b) Nilai *G*:

| *V* (mL) | 26,00 | 27,00 | 28,00 | 29,00 |
|---|---|---|---|---|
| *G* | 64,54 | 111,45 | 158,39 | 205,00 |

Regresi linear memberi kemiringan 46,83 per mL dan perpotongan sumbu *V* di **24,62 mL**. (c) [Cl⁻] = 24,62 × 0,1000/50,00 = 0,04924 M.

**Memahami hasil.** Kedua cara berselisih 0,02 mL, sekitar satu tetes kecil. Data ini dibuat dari *V*e sebenarnya 24,62 mL; turunan kedua meleset karena data diambil tiap 0,10 mL dan potensial di sekitar titik ekuivalen berubah sangat tajam sehingga interpolasi linear kasar. Plot Gran tidak memakai satu titik pun di dekat titik ekuivalen, tempat elektrode paling lambat mantap, dan tetap tepat. Uji yang menarik: bila kita salah menganggap *E*°′ 10 mV lebih besar, nilai *G* semua berubah dengan faktor yang sama, kemiringan berubah, tetapi perpotongannya tetap 24,62 mL. Kemiringan sendiri berguna sebagai pemeriksaan: kemiringan harus sebanding dengan *C*Ag menurut (10.5), sehingga garis yang melengkung menandakan masalah, misalnya kelebihan Ag⁺ yang teradsorpsi pada endapan atau elektrode yang belum mantap.
:::

![Gambar 10.1 Titrasi 50,00 mL NaCl 0,0500 M dengan AgNO₃ 0,1000 M. Kurva pAg (biru) dan pCl (hijau) adalah cerminan satu sama lain terhadap garis pAg = pCl = 4,87, karena pAg + pCl = p*K*sp = 9,74 di setiap titik. Sebelum titik ekuivalen [Cl⁻] diatur oleh stoikiometri, sesudahnya [Ag⁺] diatur oleh kelebihan titran.](fig/pag-pcl.png)

::: {.kuis}
**Kuis cepat 10.2**

(a) Berapa pAg pada 12,50 mL dalam titrasi Contoh 10.5? (b) Mengapa pAg sebelum titrasi tidak dapat dihitung, sedangkan pCl dapat?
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
**Contoh 10.8 · Seberapa kecil klorida yang masih dapat dititrasi?**

Gunakan aturan bahwa titrasi dengan indikator memerlukan lompatan pAg sekitar 1 satuan antara 99,8 % dan 100,2 % titik ekuivalen. Dari tabel Otak-atik, perkirakan konsentrasi AgNO₃ terendah untuk klorida dan untuk iodida.

**Perkiraan.** Klorida: 1,43 satuan pada 0,1 M, 0,21 pada 0,01 M. Batasnya di antara keduanya, lebih dekat ke 0,1 M. Iodida: masih 3,7 satuan pada 0,001 M, jadi jauh di bawahnya.

**Penyelesaian.** Hitungan dengan (10.3) yang sama memberi lompatan 1,0 satuan untuk klorida pada AgNO₃ sekitar 0,057 M (analit sekitar 0,029 M); pada 0,05 M lompatannya 0,91. Untuk iodida, lompatan 1 satuan baru tercapai pada titran sekitar 4 × 10⁻⁵ M, konsentrasi yang begitu kecil sehingga masalah lain (adsorpsi, blanko, pengotor) lebih membatasi.

**Memahami hasil.** Untuk klorida, "aturan praktis" titran sekitar 0,1 M bukan kebiasaan, tetapi akibat langsung *K*sp AgCl. Bila sampel lebih encer, analis punya tiga pilihan: memekatkan sampel (menguapkan), menurunkan kelarutan AgCl (menambahkan etanol), atau memakai deteksi potensiometri yang dapat menemukan titik belok kurva walaupun lompatannya kecil.
:::

**Dari pAg titik akhir ke galat titrasi.** Contoh 10.6 membaca volume dari pAg. Untuk memilih indikator, lebih berguna membalik pertanyaannya: bila titik akhir terjadi pada pAg tertentu, berapa galatnya? Neraca massa (10.2) menjawabnya langsung. Selisih Ag dan X total di titik akhir dibagi X yang dititrasi adalah galat relatif:

$$E_\text{t} = \frac{([\text{Ag}^+] - [\text{X}^-])_\text{akhir}\,(V_\text{X} + V_\text{akhir})}{C_\text{X}V_\text{X}} \qquad \text{(10.6)}$$

Galat positif berarti titik akhir **sesudah** titik ekuivalen (perak berlebih), negatif berarti sebelumnya. Gagasannya sama dengan galat indikator asam–basa di subbab 9.5: zat yang "salah tempat" di titik akhir dibagi jumlah analit. Di sana yang salah tempat adalah H⁺ atau OH⁻ berlebih; di sini Ag⁺ atau X⁻ yang masih dalam larutan.

::: {.contoh}
**Contoh 10.9 · Jendela pAg untuk galat 0,1 %**

Untuk titrasi Contoh 10.5 (2,500 mmol Cl⁻, volume di titik akhir sekitar 75 mL), hitung galat titik akhir bila indikator berubah pada pAg 3,5; 4,0; 4,5; 5,0; 5,5; dan 6,0. Pada rentang pAg berapa galatnya tidak lebih dari ±0,1 %? Ulangi untuk klorida sepuluh kali lebih encer (0,2500 mmol dalam volume yang sama).

**Perkiraan.** Galat 0,1 % berarti selisih 0,0025 mmol dalam 75 mL, yaitu 3,3 × 10⁻⁵ M. [Ag⁺] sebesar itu berarti pAg sekitar 4,5; [Cl⁻] sebesar itu berarti pCl 4,5 atau pAg sekitar 5,3. Jendelanya kira-kira pAg 4,5–5,3.

**Penyelesaian.** Dengan (10.6), [Cl⁻] = 1,8 × 10⁻¹⁰/[Ag⁺]:

| pAg akhir | 3,5 | 4,0 | 4,5 | 5,0 | 5,5 | 6,0 |
|---|---|---|---|---|---|---|
| galat (%) | +0,95 | +0,29 | +0,08 | −0,02 | −0,16 | −0,54 |

Menyelesaikan *E*t = ±0,1 % memberi pAg **4,42 sampai 5,33**. Untuk 0,2500 mmol, selisih yang sama hanya boleh sepersepuluhnya, dan jendelanya menyempit menjadi pAg **4,82 sampai 4,93**, hampir hanya titik ekuivalen itu sendiri.

**Memahami hasil.** Jendela 0,9 satuan pAg untuk larutan 0,05 M cukup lebar untuk ditemukan indikator; jendela 0,1 satuan untuk larutan 0,005 M praktis mustahil. Inilah cara kuantitatif mengatakan apa yang terlihat pada tabel Otak-atik dan Contoh 10.8. Sekarang kita punya ukuran untuk menilai setiap indikator: metode Mohr akan kita periksa dengan [Ag⁺] saat Ag₂CrO₄ mulai mengendap, metode Volhard dengan [SCN⁻] saat FeSCN²⁺ terlihat, dan keduanya diubah menjadi galat dengan persamaan yang sama ini.
:::

::: {.kuis}
**Kuis cepat 10.3**

(a) Mengapa pAg sesudah titik ekuivalen pada 0,1 M hampir sama untuk AgCl, AgBr, dan AgI? (b) Sebutkan dua cara memperbesar lompatan pada titrasi klorida yang encer.
:::

## 10.4 Titrasi campuran halida

Bila larutan mengandung dua halida, Ag⁺ mengendapkan lebih dulu halida yang membentuk endapan **paling tidak larut** (dalam ukuran [Ag⁺] yang diperlukan), persis seperti pengendapan bertingkat di subbab 4.5. Endapan kedua baru mulai terbentuk ketika [Ag⁺] cukup besar untuk melampaui *K*sp-nya. Bila *K*sp berbeda cukup jauh, kurva memperlihatkan dua lompatan dan kedua halida dapat ditentukan dari satu titrasi, biasanya secara potensiometri dengan elektrode perak.

::: {.contoh}
**Contoh 10.10 · Iodida dan klorida dalam satu titrasi**

Sebanyak 50,00 mL larutan berisi I⁻ 0,0500 M dan Cl⁻ 0,0800 M dititrasi dengan AgNO₃ 0,1000 M. (a) Pada volume berapa AgCl mulai mengendap, dan berapa fraksi iodida yang masih tersisa saat itu? (b) Hitung pAg pada 15,00; 24,90; 25,00; 40,00; 64,90; 65,00; dan 65,10 mL.

**Perkiraan.** Iodida 2,50 mmol habis di 25 mL; klorida 4,00 mmol habis 40 mL kemudian, di 65 mL. AgCl mulai mengendap ketika [Ag⁺] = *K*sp(AgCl)/[Cl⁻], dengan [Cl⁻] ≈ 4,00/75 = 0,053 M: [Ag⁺] ≈ 3 × 10⁻⁹. Pada [Ag⁺] itu, [I⁻] = 8,3 × 10⁻¹⁷/3 × 10⁻⁹ ≈ 2 × 10⁻⁸ M, sangat kecil.

**Penyelesaian.** (a) Di dekat 25,00 mL, [Cl⁻] = 4,000/75,00 = 0,05333 M, sehingga AgCl mulai mengendap pada [Ag⁺] = 1,8 × 10⁻¹⁰/0,05333 = 3,37 × 10⁻⁹ M (pAg 8,47). Pada saat itu [I⁻] = 8,3 × 10⁻¹⁷/3,37 × 10⁻⁹ = 2,46 × 10⁻⁸ M, yaitu 7,4 × 10⁻⁷ dari iodida semula, atau 0,000 07 %. (b) Dengan neraca massa untuk kedua halida:

| *V* AgNO₃ (mL) | 15,00 | 24,90 | 25,00 | 40,00 | 64,90 | 65,00 | 65,10 |
|---|---|---|---|---|---|---|---|
| pAg | 14,27 | 12,21 | 8,47 | 8,19 | 5,69 | 4,87 | 4,05 |

**Memahami hasil.** Titik ekuivalen iodida tampak sebagai lompatan pAg dari sekitar 12 ke 8,5, lalu pAg **berhenti** di 8,47 karena AgCl mulai mengendap dan menyangga [Ag⁺], sama seperti penyangga pada titrasi asam poliprotik. Lompatan kedua di 65 mL adalah titik ekuivalen klorida. Secara teori, pemisahannya nyaris sempurna. Dalam praktik, titik ekuivalen pertama sedikit terlambat karena endapan AgI yang baru terbentuk menyerap Cl⁻ dan Ag⁺, dan sebagian AgCl terbentuk di daerah yang konsentrasi Ag⁺-nya setempat tinggi dekat ujung buret. Hasilnya tetap cukup baik untuk banyak keperluan.
:::

![Gambar 10.2 Titrasi 50,00 mL campuran I⁻ 0,0500 M dan Cl⁻ 0,0800 M dengan AgNO₃ 0,1000 M. AgI mengendap lebih dulu; lompatan pertama berhenti di dataran pAg 8,47, tempat AgCl mulai mengendap, praktis tepat di 25,00 mL. Lompatan kedua menandai titik ekuivalen total di 65,00 mL.](fig/campuran-halida.png)

**Bila titrasi tidak dapat memisahkan: analisis tidak langsung.** Bila dua halida tidak terpisah pada kurva (misalnya Br⁻ dan Cl⁻ karena kristal campuran, lihat kotak Awas berikut), kita masih dapat menentukan keduanya dengan **dua pengukuran yang bergantung pada keduanya secara berbeda**. Cara klasik: satu porsi sampel dititrasi untuk mendapatkan jumlah mol halida total, porsi lain diendapkan dan endapan campuran AgCl + AgBr ditimbang. Mol menghitung setiap halida sama; massa memberi bobot berbeda karena massa molar AgBr lebih besar 44,45 g/mol. Dua persamaan, dua yang tidak diketahui. Gagasan ini adalah pola umum analisis tidak langsung (subbab 7.7), dan kelemahannya juga umum: hasilnya bergantung pada **selisih** kecil, sehingga galat pengukuran diperbesar.

::: {.contoh}
**Contoh 10.11 · Klorida dan bromida dari mol dan massa**

Sebanyak 0,4000 g sampel yang mengandung NaCl, NaBr, dan zat lembam dilarutkan. Satu porsi yang sama besarnya memerlukan 40,00 mL AgNO₃ 0,1000 M sampai titik ekuivalen (potensiometri); porsi lain diendapkan dengan AgNO₃ berlebih dan menghasilkan 626,6 mg endapan AgCl + AgBr kering. Hitung % NaCl dan % NaBr. Seberapa peka hasil bromida terhadap galat penimbangan 0,1 mg dan galat buret 0,02 mL?

**Rencana.** Misalkan *x* mmol Cl⁻ dan *y* mmol Br⁻. Titrasi: *x* + *y* = 4,000. Massa: 143,32*x* + 187,77*y* = 626,6. Kurangkan 143,32 × (persamaan pertama): 44,45*y* = 626,6 − 573,3.

**Perkiraan.** Seandainya semuanya AgCl, endapan 4,000 × 143,3 ≈ 573 mg. Kelebihan 53 mg dibagi 44,5 mg/mmol ≈ 1,2 mmol Br⁻; sisanya 2,8 mmol Cl⁻.

**Penyelesaian.** *y* = (626,6 − 4,000 × 143,318)/44,454 = 1,1996 mmol Br⁻; *x* = 4,000 − 1,1996 = 2,8004 mmol Cl⁻. NaCl = 2,8004 × 58,44 = 163,7 mg (**40,9 %**); NaBr = 1,1996 × 102,89 = 123,4 mg (**30,9 %**). Kepekaan: galat 0,1 mg pada massa endapan mengubah *y* sebesar 0,1/44,45 = 0,0022 mmol (0,19 % dari *y*). Galat 0,02 mL pada titrasi mengubah mol total 0,0020 mmol, dan karena dikalikan 143,32/44,45, mengubah *y* sebesar 0,0064 mmol (**0,54 %**).

**Memahami hasil.** Penimbangan dan titrasi masing-masing teliti sampai sekitar 0,05 %, tetapi bromida yang dihitung hanya teliti sampai sekitar 0,6 %: faktor pembesar 143,32/44,45 ≈ 3,2 muncul karena kita mencari perbedaan kecil antara dua bilangan besar. Makin kecil bagian bromida, makin buruk ketelitiannya; untuk bromida 1 % dari halida total, cara ini hampir tidak bermakna. Seorang analis yang berpikir sebelum mengukur akan menghitung faktor pembesar ini dulu, lalu memutuskan apakah metode tidak langsung layak dipakai atau perlu metode yang mengukur bromida secara langsung (misalnya oksidasi selektif bromida, atau kromatografi ion, Bab 17).
:::

::: {.awas}
**Awas: bromida dan klorida membentuk kristal campuran**

Menurut *K*sp, campuran Br⁻ dan Cl⁻ juga seharusnya terpisah (*K*sp berbeda 360 kali). Kenyataannya, titik ekuivalen bromida sering terlambat 1–2 %, dan hasil kloridanya terlalu rendah dengan jumlah yang sama. Penyebabnya adalah **kristal campuran** (subbab 7.5): ion Cl⁻ dan Br⁻ cukup mirip ukurannya sehingga Cl⁻ masuk ke kisi AgBr selama bromida diendapkan. Klorida itu "ikut terhitung" sebagai bromida, dan anggapan bahwa endapan pertama murni AgBr gagal. Iodida jauh lebih besar dari klorida, sehingga kristal campuran AgI–AgCl jauh lebih sedikit. Perhitungan *K*sp memberi batas terbaik yang mungkin; kimia padatan menentukan apakah batas itu tercapai.
:::

::: {.kuis}
**Kuis cepat 10.4**

(a) Larutan berisi Br⁻ 0,0500 M dan Cl⁻ 0,0500 M. Berapa [Ag⁺] saat AgCl mulai mengendap (abaikan perubahan volume), dan berapa fraksi Br⁻ yang tersisa? (b) Mengapa dataran pAg di antara kedua titik ekuivalen disebut penyangga?
:::
