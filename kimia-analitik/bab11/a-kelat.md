# Bab 11 Titrasi Kompleksometri

Pada tahun 1841 seorang profesor kimia di Aberdeen, Thomas Clark, mematenkan cara melunakkan air dengan kapur dan sekaligus memperkenalkan cara mengukur kesadahannya. Alatnya hanyalah sebuah botol bertutup dan larutan sabun yang dibakukan. Sabun ditambahkan sedikit demi sedikit ke contoh air sambil dikocok; selama air masih mengandung kalsium dan magnesium, sabun diendapkan sebagai "kerak sabun" dan tidak berbusa. Titik akhirnya adalah saat busa bertahan lima menit. Volume larutan sabun dibaca sebagai **derajat Clark**: satu derajat adalah kesadahan yang setara dengan satu *grain* kapur dalam satu galon air. Uji sabun Clark dipakai di Inggris selama lebih dari seratus tahun untuk menilai air kota.

Uji ini bekerja, tetapi semua orang tahu kelemahannya. Busa adalah titik akhir yang kabur; magnesium mengendapkan sabun dengan cara yang berbeda dari kalsium; dan larutan sabun sendiri tidak stabil. Pada tahun 1948, W. Biedermann dan Gerold Schwarzenbach di Zürich menerbitkan cara baru: titrasi air dengan larutan garam natrium dari asam etilendiamintetraasetat (EDTA) pada pH 10, dengan zat warna Eriochrome Black T yang berubah dari merah anggur menjadi biru tepat ketika kalsium dan magnesium habis. Mereka melaporkan bahwa kesadahan total dapat ditentukan sampai sekitar 0,2 derajat Prancis. Dalam beberapa tahun, uji sabun ditinggalkan.

Mengapa satu molekul organik bisa menggantikan sabun dengan begitu telak? Mengapa titrasinya harus dikerjakan pada pH 10, dan mengapa pada pH 12 hasilnya berubah menjadi kalsium saja? Mengapa zat warnanya berubah warna tepat di titik ekuivalen, dan mengapa Schwarzenbach sengaja menambahkan sedikit magnesium ke larutan EDTA-nya? Kita akan menjawab semua itu sebelum bab ini selesai.

Bab ini membahas **titrasi kompleksometri**, yaitu titrasi yang reaksinya membentuk kompleks larut. Kita mulai dari kompleks dan kelat, dan mengapa ligan bergigi banyak membuat titrasi menjadi mungkin (subbab 11.1). Kita melihat satu titrasi kompleksometri klasik dengan ligan anorganik, sianida dengan perak (subbab 11.2). Lalu kita mengenal EDTA (subbab 11.3), membangun alat terpenting bab ini, tetapan pembentukan bersyarat (subbab 11.4), dan memakainya untuk kurva titrasi (subbab 11.5), pengaruh pH dan ligan bantu (subbab 11.6), dan indikator logam (subbab 11.7). Bagian akhir membahas cara titrasi (subbab 11.8), cara membuat EDTA yang "rakus" menjadi selektif (subbab 11.9), dan penerapannya, terutama kesadahan air (subbab 11.10).

Satu peringatan sejak awal. EDTA bereaksi dengan hampir semua ion logam bermuatan dua atau lebih, selalu dengan perbandingan 1 : 1. Ini membuat perhitungannya sederhana, tetapi juga membuat EDTA tidak memilih: ia menitrasi semua logam yang ada. Hampir semua kecerdikan titrasi EDTA adalah kecerdikan **mengendalikan reaksi samping**: proton yang bersaing dengan logam untuk EDTA, ligan lain yang bersaing dengan EDTA untuk logam, dan indikator yang bersaing dengan keduanya. Kalau kamu menguasai cara menghitung persaingan itu, kamu menguasai bab ini.

::: {.kuis}
**Pertanyaan pembuka**

1. Amonia membentuk kompleks yang stabil dengan Cu²⁺, tetapi titrasi Cu²⁺ dengan amonia tidak dipakai. Mengapa?
2. Mengapa ligan yang "menggigit" logam di beberapa tempat sekaligus membentuk kompleks yang jauh lebih stabil dari beberapa ligan bergigi satu dengan atom donor yang sama?
3. Kompleks Ca–EDTA memiliki *K*f sekitar 10¹⁰·⁶⁵. Mengapa kalsium tidak dapat dititrasi dengan EDTA pada pH 5?
4. Seng dititrasi dengan EDTA dalam bufer amonia. Amonia membentuk kompleks dengan Zn²⁺ dan melemahkan reaksi titrasi. Mengapa amonia tetap ditambahkan, dan apa yang terjadi bila terlalu banyak?
5. Indikator logam adalah zat warna yang membentuk kompleks dengan logam. Seberapa kuat kompleks itu harus terbentuk dibandingkan kompleks logam–EDTA?
6. Bagaimana kamu menitrasi seng dalam larutan yang juga mengandung magnesium, padahal EDTA bereaksi dengan keduanya?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. menjelaskan kompleks, kelat, dan efek kelat dari segi entalpi dan entropi, serta mengapa titrasi memerlukan ligan bergigi banyak;
2. menghitung hasil titrasi sianida dengan perak (metode Liebig) dan menjelaskan titik akhirnya;
3. menjelaskan struktur EDTA, spesies asam–basanya, dan sifat kompleks logam–EDTA;
4. menghitung fraksi αY⁴⁻ dan tetapan pembentukan bersyarat, serta pH minimum untuk titrasi suatu logam;
5. menghitung kurva titrasi EDTA di setiap daerah dan volume dari pM dengan satu persamaan;
6. menghitung pengaruh ligan bantu dengan koefisien αM dan tetapan bersyarat ganda;
7. menjelaskan cara kerja indikator logam, menghitung pM transisinya, dan memilih indikator;
8. memilih cara titrasi langsung, balik, penggantian, atau tidak langsung dan menghitung hasilnya;
9. merancang titrasi selektif dengan pengaturan pH, penopengan, dan pembukaan topeng;
10. menentukan kesadahan total, kesadahan kalsium, dan magnesium dalam air dan menyatakannya dalam berbagai satuan.
:::

::: {.mat}
**Prasyarat**

Tetapan pembentukan bertahap dan keseluruhan, fraksi spesies kompleks (subbab 4.10–4.11); fraksi α asam poliprotik (subbab 5.10 dan 6.4); bufer (Bab 5); dasar titrimetri, titrasi balik, dan galat titrasi (Bab 8); titrasi pengendapan dan neraca massa kurva titrasi (Bab 10). Tetapan dari Lampiran C dan D pada 25 °C; untuk EDTA dipakai tetapan pada kekuatan ion 0,1 M (Tabel D.2), sesuai kondisi titrasi yang lazim.
:::

::: {.strategi}
**Jalur baca · 11.3, 11.4, 11.5**

EDTA dapat menitrasi hampir semua ion logam karena ia memegang logam dengan enam atom donor sekaligus, tetapi kekuatan pegangannya bergantung pada pH. Subbab 11.3 memperkenalkan bentuk-bentuk EDTA yang membawa jumlah proton berbeda, subbab 11.4 merangkum pengaruh pH itu dalam fraksi αY⁴⁻ dan tetapan pembentukan bersyarat, dan subbab 11.5 memakai tetapan bersyarat untuk menghitung kurva titrasi. Tetapan bersyarat itulah alat utama bab ini.

**Cek setelah contoh.** Turunkan pH pada modelmu: fraksi EDTA yang aktif dan tetapan bersyarat seharusnya turun, sehingga lompatan pLogam di sekitar titik ekuivalen mengecil; bila tidak, periksa kembali faktor αY⁴⁻ yang kamu pakai.
:::

## 11.1 Kompleks, kelat, dan efek kelat

Ion logam dalam air tidak pernah "telanjang". Ca²⁺ dikelilingi enam sampai delapan molekul air; Cu²⁺ membawa empat air dekat dan dua lebih jauh. Pembentukan kompleks adalah **pertukaran ligan**: molekul air diganti oleh ligan lain yang mempunyai pasangan elektron bebas. Ion logam adalah asam Lewis, ligan adalah basa Lewis, dan jumlah ikatan logam–ligan disebut **bilangan koordinasi** (umumnya 2, 4, atau 6).

Ligan yang berikatan lewat satu atom donor disebut **monodentat** (bergigi satu): NH₃, Cl⁻, CN⁻, H₂O. Ligan yang berikatan lewat dua atom donor atau lebih disebut **multidentat**; ligan ini membentuk cincin dengan ion logam, dan kompleksnya disebut **kelat** (dari bahasa Yunani *chele*, capit kepiting). Etilendiamina (en, H₂NCH₂CH₂NH₂) bergigi dua; trietilentetramina bergigi empat; EDTA bergigi enam.

**Efek kelat.** Bandingkan dua reaksi dengan atom donor yang hampir sama, yaitu nitrogen amina, pada ion kadmium:

$$\text{Cd}^{2+} + 4\,\text{CH}_3\text{NH}_2 \rightleftharpoons \text{Cd(CH}_3\text{NH}_2)_4^{2+} \qquad \log\beta_4 = 6{,}55$$

$$\text{Cd}^{2+} + 2\,\text{en} \rightleftharpoons \text{Cd(en)}_2^{2+} \qquad \log\beta_2 = 10{,}62$$

Keduanya membentuk empat ikatan Cd–N. Kompleks kelat lebih stabil sekitar 10⁴ kali. Gejala ini, kelat lebih stabil dari kompleks ligan monodentat yang setara, disebut **efek kelat**.

::: {.contoh}
**Contoh 11.1 · Dari mana efek kelat datang?**

Perubahan entalpi kedua reaksi di atas hampir sama: −57,3 kJ/mol untuk metilamina dan −56,5 kJ/mol untuk etilendiamina. Hitung Δ*G*° dan Δ*S*° keduanya pada 25 °C, dan jelaskan sumber efek kelat.

**Perkiraan.** Kalau entalpinya hampir sama, selisih kestabilan 10⁴ kali harus datang dari entropi. Faktor 10⁴ setara dengan *RT* ln 10⁴ ≈ 23 kJ/mol, jadi *T*Δ*S*° kedua reaksi harus berbeda sekitar 23 kJ/mol.

**Penyelesaian.** Dengan Δ*G*° = −*RT* ln β dan *RT* = 2,479 kJ/mol:

- metilamina: Δ*G*° = −2,479 × 2,303 × 6,55 = −37,4 kJ/mol; *T*Δ*S*° = Δ*H*° − Δ*G*° = −57,3 + 37,4 = −19,9 kJ/mol; Δ*S*° = −67 J/(mol·K);
- etilendiamina: Δ*G*° = −60,6 kJ/mol; *T*Δ*S*° = −56,5 + 60,6 = +4,1 kJ/mol; Δ*S*° = +14 J/(mol·K).

Selisih *T*Δ*S*° adalah 24,0 kJ/mol, sesuai perkiraan.

**Memahami hasil.** Ikatan Cd–N sama kuat pada kedua kompleks, sehingga entalpinya sama. Bedanya ada pada hitungan partikel: reaksi metilamina menggabungkan lima partikel menjadi satu (dan melepas empat air), sedangkan reaksi en menggabungkan tiga partikel menjadi satu (dan juga melepas empat air). Reaksi kedua kehilangan lebih sedikit kebebasan translasi. Ada cara kedua melihatnya: setelah satu ujung en terikat, ujung lainnya sudah "berada di dekat" logam, sehingga peluang ia ikut terikat jauh lebih besar dari peluang molekul metilamina kedua datang dari larutan. Efek kelat terutama efek entropi.
:::

Efek kelat menjadi jauh lebih penting dalam larutan encer, dan ini alasan utama mengapa titrasi memerlukan kelat.

::: {.otak}
**Otak-atik: encerkan, dan lihat siapa yang bertahan**

Hitung fraksi kadmium yang **tidak** berkompleks, 1/(1 + β[L]ⁿ), bila larutan mengandung en dengan konsentrasi *c* dan, sebagai pembanding, metilamina 2*c* (jumlah atom N sama). Abaikan spesies antara.

| *c* en (M) | Cd bebas dengan metilamina 2*c* | Cd bebas dengan en *c* | rasio |
|---|---|---|---|
| 1 | 1,8 × 10⁻⁸ | 2,4 × 10⁻¹¹ | 730 |
| 0,1 | 1,8 × 10⁻⁴ | 2,4 × 10⁻⁹ | 7,3 × 10⁴ |
| 0,01 | 0,64 | 2,4 × 10⁻⁷ | 2,7 × 10⁶ |
| 0,001 | 1,00 | 2,4 × 10⁻⁵ | 4,2 × 10⁴ |

Pada 1 M, keduanya mengikat kadmium hampir sempurna. Pada 0,01 M, metilamina hampir tidak berarti lagi (64 % kadmium bebas), sedangkan en masih mengikat lebih dari 99,99 %. Alasannya terlihat dari pangkat: kompleks metilamina sebanding dengan [L]⁴, kompleks en dengan [L]². Setiap pengenceran sepuluh kali melemahkan kompleks monodentat 10⁴ kali, tetapi kompleks en hanya 10² kali. Ligan EDTA, yang bergigi enam tetapi hanya satu partikel, sebanding dengan [L]¹. Titrasi dikerjakan pada 10⁻²–10⁻³ M, dan di sana hanya kelat yang bertahan.
:::

Ada alasan kedua, dan ini yang menentukan bagi titrasi. Ligan monodentat terikat **bertahap**, dan tetapan bertahapnya biasanya tidak jauh berbeda. Akibatnya, pada perbandingan stoikiometri, larutan berisi campuran beberapa kompleks, bukan satu.

::: {.contoh}
**Contoh 11.2 · Mengapa Cu²⁺ tidak dititrasi dengan amonia**

Larutan Cu²⁺ 0,0100 M diberi amonia sampai konsentrasi total NH₃ 0,0400 M (perbandingan 1 : 4). Dengan log *K*₁…*K*₄ = 4,04; 3,43; 2,80; 1,48 (Lampiran D), hitung NH₃ bebas, fraksi tiap spesies Cu(NH₃)ₙ²⁺, dan pCu. Abaikan protonasi amonia. Bandingkan dengan pCu pada NH₃ total 0,0300 M dan 0,0500 M.

**Perkiraan.** *K*₄ hanya 10¹·⁴⁸ = 30. Supaya ligan keempat terikat separuhnya, NH₃ bebas harus sekitar 1/30 = 0,03 M, padahal amonia total hanya 0,04 M dan sebagian besar dipakai tiga ligan pertama. Kompleks Cu(NH₃)₄²⁺ tidak mungkin dominan.

**Penyelesaian.** Neraca massa ligan: [NH₃] + *C*Cu·*n̄* = 0,0400, dengan *n̄* = Σ*n*β*ₙ*[NH₃]ⁿ/Σβ*ₙ*[NH₃]ⁿ jumlah ligan rata-rata. Diselesaikan secara numerik, [NH₃] = 9,3 × 10⁻³ M, dan fraksi Cu²⁺, CuL, CuL₂, CuL₃, CuL₄ = 0,000; 0,005; 0,117; 0,686; 0,193 (*n̄* = 3,07); pCu = 6,34. Dengan cara yang sama, pada NH₃ total 0,0300 M pCu = 4,99 dan pada 0,0500 M pCu = 7,20.

**Memahami hasil.** Di "titik ekuivalen" hanya 19 % tembaga berada sebagai Cu(NH₃)₄²⁺, dan dari 0,0300 ke 0,0500 M (dari 75 % ke 125 % stoikiometri) pCu naik bertahap 2,2 satuan tanpa lompatan. Tidak ada titik di kurva yang dapat ditandai sebagai titik akhir. Ligan multidentat yang terikat dalam satu langkah 1 : 1 menghapus masalah ini: hanya ada satu kompleks, dan seluruh perubahan pM terjadi di satu tempat.
:::

Kedua alasan itu membawa kita ke ligan yang bergigi banyak sekaligus terikat dengan perbandingan 1 : 1. Sebelum sampai ke sana, ada satu pengecualian lama yang menarik: titrasi kompleksometri dengan ligan monodentat yang berhasil, karena kompleksnya terbentuk dalam satu langkah yang sangat kuat.

![Gambar 11.1 Di kiri, L menyatakan NH₃. Garis putus-putus menandai empat mol amonia total per mol Cu. CuL₃ masih dominan. Di kanan, angka 1 menandai empat ekuivalen NH₃ atau satu ekuivalen EDTA per Cu. Model NH₃ memakai volume tetap. Model EDTA memakai volume titrasi yang berubah, pH 10 dan tanpa reaksi samping logam. Bandingkan bentuk kurvanya.](fig/cu-amonia.png)

::: {.kuis}
**Kuis cepat 11.1**

(a) Hitung rasio β Cd(en)₂²⁺/β Cd(CH₃NH₂)₄²⁺ dan nyatakan sebagai selisih Δ*G*°. (b) Sebutkan dua alasan mengapa titrasi dengan ligan monodentat umumnya tidak memberi titik akhir yang tajam.
:::

## 11.2 Titrasi dengan ligan anorganik: metode Liebig

Pada tahun 1851 Justus von Liebig mengusulkan titrasi sianida dengan perak nitrat. Reaksinya membentuk kompleks larut:

$$2\,\text{CN}^- + \text{Ag}^+ \rightleftharpoons \text{Ag(CN)}_2^- \qquad \log\beta_2 \approx 20{,}5$$

Selama sianida masih berlebih, setiap tetes Ag⁺ langsung diikat sebagai Ag(CN)₂⁻ yang larut dan larutan tetap jernih. Begitu semua sianida telah menjadi Ag(CN)₂⁻, tetes Ag⁺ berikutnya bereaksi dengan kompleks itu sendiri dan membentuk endapan putih perak disianoargentat:

$$\text{Ag}^+ + \text{Ag(CN)}_2^- \rightleftharpoons \text{Ag[Ag(CN)}_2]\,(s)$$

Kekeruhan pertama yang menetap adalah titik akhir. Perhatikan stoikiometrinya: **satu Ag⁺ untuk dua CN⁻**, bukan satu. Inilah titrasi kompleksometri; argentometri pengendapan biasa (Bab 10) akan memberi 1 : 1.

Metode Liebig berhasil walaupun sianida monodentat, karena dua hal. Pertama, *K*₂ sangat besar sehingga kompleks antara AgCN hampir tidak ada di larutan bersianida berlebih. Kedua, titik akhirnya tidak bergantung pada lompatan pAg yang tajam, tetapi pada munculnya fase baru. Titik akhir kekeruhan sering datang sedikit terlambat dan sulit dilihat. Perbaikan Denigès menambahkan amonia dan sedikit kalium iodida: amonia mencegah Ag[Ag(CN)₂] mengendap terlalu dini, dan titik akhir menjadi kekeruhan kuning AgI yang lebih jelas. Titrasi dikerjakan dalam larutan basa (pH > 11), karena HCN adalah asam lemah (p*K*a 9,2) yang mudah menguap dan sangat beracun.

::: {.contoh}
**Contoh 11.3 · Sianida dalam larutan penyepuhan**

Larutan penyepuhan perak mengandung NaCN bebas. Sebanyak 10,00 mL larutan diencerkan, dibasakan, diberi amonia dan KI, lalu dititrasi dengan AgNO₃ 0,1000 M sampai kekeruhan kuning pertama pada 18,42 mL. Hitung NaCN dalam g/L.

**Perkiraan.** Sekitar 1,8 mmol Ag⁺, jadi sekitar 3,7 mmol CN⁻ dalam 10 mL, sekitar 0,37 M; dikali 49 g/mol, sekitar 18 g/L.

**Penyelesaian.** mol Ag⁺ = 18,42 × 0,1000 = 1,842 mmol; mol CN⁻ = 2 × 1,842 = 3,684 mmol; massa NaCN = 3,684 × 49,01 = 180,5 mg dalam 10,00 mL, yaitu **18,05 g/L**.

**Memahami hasil.** Kesalahan paling umum di sini adalah memakai perbandingan 1 : 1, yang memberi separuh jawaban. Satu hal lagi: yang diukur adalah sianida **bebas**. Sianida yang sudah terikat kuat pada perak dalam larutan penyepuhan, sebagai Ag(CN)₂⁻, tidak ikut terhitung, dan itulah yang diinginkan operator, karena sianida bebaslah yang menjaga mutu lapisan.
:::

Contoh lain dari golongan ini adalah **merkurimetri**: klorida dititrasi dengan Hg(NO₃)₂ membentuk HgCl₂ yang larut tetapi hampir tidak terion (log *K*₁ dan log *K*₂ sekitar 6,7 dan 6,5, sedangkan *K*₃ dan *K*₄ jauh lebih kecil, Lampiran D). Titik akhirnya ditandai difenilkarbazon yang membentuk kompleks ungu dengan Hg²⁺ berlebih. Karena merkuri sangat beracun, metode ini kini jarang dipakai. Kedua contoh menunjukkan syarat yang sama: titrasi dengan ligan sederhana berhasil hanya bila ada satu langkah pembentukan yang jauh lebih kuat dari langkah berikutnya, sehingga larutan berperilaku seolah-olah hanya ada satu kompleks.

::: {.kuis}
**Kuis cepat 11.2**

(a) Sebanyak 0,5012 g KCN teknis memerlukan 37,85 mL AgNO₃ 0,1000 M (metode Liebig). Hitung kemurniannya. (b) Mengapa titik akhir metode Liebig akan datang terlalu awal bila titrasi dikerjakan dalam larutan yang mengandung banyak klorida?
:::

## 11.3 EDTA: struktur, spesies, dan kompleks logam

Asam etilendiamintetraasetat pertama kali dibuat oleh Ferdinand Münz di Jerman pada pertengahan 1930-an, untuk keperluan industri tekstil: zat ini mengikat kalsium dalam air sadah sehingga tidak mengganggu pewarnaan. Bagi kimia analitik, ia baru "ditemukan" sepuluh tahun kemudian.

::: {.ilmuwan}
**Jejak ilmuwan · Schwarzenbach dan "kompleksona"**

Gerold Schwarzenbach (1904–1978), profesor kimia anorganik di ETH Zürich, mulai 1945 menerbitkan serangkaian makalah tentang golongan senyawa yang ia sebut **kompleksona**: asam aminopolikarboksilat seperti asam nitrilotriasetat dan EDTA. Ia tidak berhenti pada pengamatan bahwa zat-zat ini mengikat kalsium. Ia mengukur tetapan pembentukannya satu per satu, dengan titrasi pH yang teliti, dan menunjukkan bahwa ion logam yang membentuk kompleks melepaskan proton dari EDTA sehingga pH larutan turun. Dari situ lahir gagasan bahwa pembentukan kompleks dapat **diikuti** dan **dipakai untuk menitrasi**. Tahun 1946 ia memakai murexida sebagai indikator kalsium, dan tahun 1948 bersama Biedermann ia memakai zat warna azo Eriochrome Black T untuk kalsium dan magnesium. Hampir semua yang kita pelajari di bab ini, tetapan bersyarat, indikator logam, titrasi balik dan penggantian, sudah ada dalam bukunya *Die komplexometrische Titration* (1955).

*Pelajaran untuk kita:* Schwarzenbach mengubah reagen industri menjadi metode analitik dengan satu langkah yang sering dilewati: mengukur tetapan kesetimbangan dengan sungguh-sungguh. Setelah angkanya ada, pertanyaan "pada pH berapa kalsium dapat dititrasi?" tidak perlu dijawab dengan coba-coba, tetapi dihitung.
:::

**Struktur dan spesies.** EDTA mempunyai empat gugus karboksil dan dua nitrogen amina. Dalam larutan, kedua nitrogen dapat menerima proton, sehingga bentuk paling asam adalah H₆Y²⁺, asam heksaprotik. Lambang Y⁴⁻ dipakai untuk anion yang telah melepas semua proton. Tetapan penguraiannya pada 25 °C dan kekuatan ion 0,1 M:

| | p*K*a₁ | p*K*a₂ | p*K*a₃ | p*K*a₄ | p*K*a₅ | p*K*a₆ |
|---|---|---|---|---|---|---|
| proton dari | COOH | COOH | COOH | COOH | NH⁺ | NH⁺ |
| nilai | 0,0 | 1,5 | 2,00 | 2,69 | 6,13 | 10,37 |

Empat proton pertama milik gugus karboksil dan lepas di bawah pH 3. Dua proton terakhir milik nitrogen amina yang terprotonasi; p*K*a₆ = 10,37 berarti bentuk Y⁴⁻ baru dominan di atas pH 10,4.

::: {.contoh}
**Contoh 11.4 · Siapa yang ada dalam larutan EDTA pada pH 10 dan pH 5?**

Hitung fraksi spesies EDTA pada pH 10,00 dan pH 5,00.

**Perkiraan.** pH 10 berada di antara p*K*a₅ (6,13) dan p*K*a₆ (10,37), lebih dekat ke p*K*a₆: dominan HY³⁻ dengan Y⁴⁻ sekitar 10⁻⁰·³⁷/(1 + 10⁻⁰·³⁷) ≈ 0,3. pH 5 berada di antara p*K*a₄ dan p*K*a₅: dominan H₂Y²⁻.

**Penyelesaian.** Fraksi tiap spesies HₙY dihitung seperti subbab 6.4, dengan penyebut *D* = [H⁺]⁶ + [H⁺]⁵*K*₁ + … + *K*₁*K*₂*K*₃*K*₄*K*₅*K*₆:

- pH 10,00: H₂Y²⁻ 9,5 × 10⁻⁵; HY³⁻ 0,701; Y⁴⁻ 0,299; lainnya diabaikan.
- pH 5,00: H₃Y⁻ 0,0045; H₂Y²⁻ 0,927; HY³⁻ 0,069; Y⁴⁻ 2,9 × 10⁻⁷.

**Memahami hasil.** Pada pH 10 kira-kira 30 % EDTA siap mengikat logam sebagai Y⁴⁻. Pada pH 5 hanya tiga dari sepuluh juta. Kompleks logam terbentuk dengan Y⁴⁻ (atau, setara, dengan HₙY yang melepas proton saat terikat), sehingga di pH rendah proton bersaing dengan logam. Angka 2,9 × 10⁻⁷ ini akan membuat kalsium tidak dapat dititrasi pada pH 5.
:::

**Kompleks logam–EDTA.** Y⁴⁻ membungkus ion logam dengan dua nitrogen dan empat oksigen karboksilat, membentuk lima cincin beranggota lima sekaligus. Hasilnya memiliki tiga sifat yang membuat EDTA menjadi titran yang hampir ideal:

- **Selalu 1 : 1**, apa pun muatan logamnya: Ca²⁺ + Y⁴⁻ → CaY²⁻; Al³⁺ + Y⁴⁻ → AlY⁻; Zr⁴⁺ + Y⁴⁻ → ZrY. Satu mol EDTA untuk satu mol logam.
- **Stabil**: log *K*f berkisar dari 7–9 untuk logam alkali tanah sampai 25 untuk Fe³⁺ (Tabel D.2).
- **Larut dan umumnya tidak berwarna**, kecuali kompleks logam yang memang berwarna (Cu, Ni, Co, Cr).

Tetapan pembentukannya didefinisikan terhadap Y⁴⁻:

$$\text{M}^{n+} + \text{Y}^{4-} \rightleftharpoons \text{MY}^{n-4} \qquad K_\text{f} = \frac{[\text{MY}^{n-4}]}{[\text{M}^{n+}][\text{Y}^{4-}]} \qquad \text{(11.1)}$$

**Membaca Tabel D.2 seperti ahli kimia anorganik.** Tetapan pembentukan bukan sekadar angka untuk dihafal; urutannya punya alasan. Untuk ion logam transisi bervalensi dua, kestabilan kompleks dengan hampir semua ligan mengikuti **deret Irving–Williams** (1953): Mn²⁺ < Fe²⁺ < Co²⁺ < Ni²⁺ < Cu²⁺ > Zn²⁺. Dua hal bekerja bersama. Jari-jari ion mengecil dari Mn ke Cu, sehingga tarikan elektrostatik ke ligan makin kuat. Selain itu, elektron d pada Fe²⁺ sampai Cu²⁺ mendapat tambahan energi stabilisasi dari medan ligan, yang nol untuk Mn²⁺ (d⁵ spin tinggi) dan Zn²⁺ (d¹⁰). Cu²⁺ mendapat bonus tambahan dari distorsi Jahn–Teller. Untuk logam golongan utama berlaku pertimbangan lain: makin kecil dan makin tinggi muatan ion, makin kuat ia **juga** terikat pada air, sehingga yang menentukan adalah selisih antara ikatan dengan ligan dan ikatan dengan air yang harus dilepas.

::: {.contoh}
**Contoh 11.5 · Mengapa Cu di puncak dan Ca di atas Mg?**

(a) Nyatakan log *K*f EDTA untuk Mn²⁺, Fe²⁺, Co²⁺, Ni²⁺, Cu²⁺, dan Zn²⁺ (Tabel D.2) sebagai Δ*G*° pembentukan pada 25 °C, dan periksa apakah urutannya mengikuti deret Irving–Williams. (b) Mg²⁺ (jari-jari 72 pm) lebih kecil dari Ca²⁺ (100 pm), tetapi log *K*f MgY²⁻ 8,79 lebih kecil dari CaY²⁻ 10,65. Berapa selisih Δ*G*°-nya, dan bagaimana kamu menjelaskannya?

**Perkiraan.** (a) Δ*G*° = −5,71 log *K* kJ/mol; log *K* 14–19 berarti −80 sampai −107 kJ/mol. (b) Selisih 1,9 satuan log ≈ 11 kJ/mol.

**Penyelesaian.** (a) Δ*G*° (kJ/mol): Mn **−79,3**; Fe **−81,6**; Co **−93,9**; Ni **−105,0**; Cu **−107,2**; Zn **−94,2**. Urutannya persis Mn < Fe < Co < Ni < Cu > Zn. (b) Δ(Δ*G*°) = 5,71 × (10,65 − 8,79) = **10,6 kJ/mol** lebih menguntungkan untuk Ca²⁺.

**Memahami hasil.** (a) Penurunan tajam dari Cu ke Zn adalah tanda bahwa bukan hanya ukuran ion yang bekerja: Zn²⁺ sedikit lebih besar dari Cu²⁺, tetapi kehilangan seluruh stabilisasi medan ligan. Deret ini berguna secara praktis. Bila sebuah ligan baru diketahui mengikat Ni²⁺ kuat, hampir pasti ia mengikat Cu²⁺ lebih kuat lagi, dan Cu²⁺ akan menjadi pengganggu utama. (b) Mg²⁺ yang kecil memegang enam molekul airnya jauh lebih erat dari Ca²⁺ (entalpi hidrasi Mg²⁺ sekitar 340 kJ/mol lebih negatif), sehingga "harga" melepas air lebih mahal. Selain itu, rongga yang dibentuk enam atom donor EDTA lebih cocok untuk ion sebesar Ca²⁺. Selisih kecil ini, hanya 11 kJ/mol, adalah dasar trik magnesium (subbab 11.7) dan dasar kalsium dapat digeser dari air sadah oleh EDTA lebih dahulu dari magnesium. Ligan yang dirancang dengan rongga lebih besar, seperti EGTA, memperbesar selisih itu (subbab 11.10).
:::

**Reagen.** EDTA sebagai asam bebas H₄Y sukar larut. Yang dipakai adalah garam dinatrium dihidrat, Na₂H₂Y·2H₂O (*M* = 372,24 g/mol), yang dapat diperoleh dengan kemurnian baku primer bila dikeringkan pada 80 °C (dihidratnya tetap utuh). Dalam praktik, larutan EDTA sering tetap dibakukan terhadap CaCO₃ baku primer atau logam seng murni, karena air suling dan wadah kaca dapat melepas sedikit ion logam. Larutan EDTA sebaiknya disimpan dalam botol polietilena, bukan kaca: EDTA perlahan melarutkan ion logam dari kaca.

::: {.contoh}
**Contoh 11.6 · Membuat dan membakukan EDTA 0,01 M**

(a) Berapa gram Na₂H₂Y·2H₂O diperlukan untuk 1,000 L larutan 0,01000 M? (b) Sebanyak 0,1001 g CaCO₃ baku primer dilarutkan dalam HCl encer dan diencerkan menjadi 100,0 mL. Alikuot 25,00 mL, pada pH 10, memerlukan 24,85 mL larutan EDTA. Hitung konsentrasi EDTA.

**Perkiraan.** (a) 0,01 mol × 372 g/mol ≈ 3,72 g. (b) 0,1 g CaCO₃ ≈ 1,00 mmol dalam 100 mL; seperempatnya 0,25 mmol dalam 25 mL titran, sekitar 0,010 M.

**Penyelesaian.** (a) 0,01000 × 372,24 = **3,722 g**. (b) mol CaCO₃ dalam alikuot = 0,1001/100,09 × 25,00/100,0 = 0,2500 mmol; *C*EDTA = 0,2500/24,85 = **0,01006 M**.

**Memahami hasil.** Konsentrasi hasil pembakuan 0,6 % lebih tinggi dari nilai timbangan. Selisih semacam ini biasa, dan sebagian berasal dari air yang sudah mengandung sedikit Ca²⁺ dan Mg²⁺. Karena alasan inilah larutan EDTA dibuat dengan air yang sangat murni dan dibakukan dengan cara yang sama dengan analisis sampel.
:::

**Proton yang dilepaskan.** Larutan Na₂H₂Y bersifat agak asam (pH sekitar ½(p*K*a₄ + p*K*a₅) = 4,4), dan setiap ion logam yang terikat melepaskan proton yang tadinya terikat pada EDTA:

$$\text{M}^{2+} + \text{H}_2\text{Y}^{2-} \longrightarrow \text{MY}^{2-} + 2\,\text{H}^+$$

Dua mol H⁺ untuk setiap mol logam. Inilah pengamatan Schwarzenbach yang membuka jalan bagi titrasi EDTA, dan sekaligus alasan mengapa titrasi EDTA **selalu** memerlukan bufer yang berkapasitas cukup. Bufer yang terlalu sedikit akan "habis" di tengah titrasi, pH turun, *K*′f turun, dan lompatan kurva menyusut tepat ketika kita memerlukannya.

::: {.contoh}
**Contoh 11.7 · Berapa banyak bufer amonia?**

Sebanyak 50,00 mL Ca²⁺ 0,0100 M dititrasi dengan Na₂H₂Y 0,0200 M. Sebelumnya ditambahkan bufer pH 10,00 yang berisi NH₃ 1,00 M dan NH₄Cl 0,175 M (p*K*a NH₄⁺ 9,24). Hitung pH di titik ekuivalen bila bufer yang ditambahkan 2,0 mL dan 10,0 mL, dan hitung log *K*′f CaY²⁻ dan MgY²⁻ pada pH itu.

**Perkiraan.** Kalsium 0,500 mmol melepaskan 1,0 mmol H⁺. Bufer 2,0 mL hanya berisi 2 mmol NH₃; perbandingan NH₃/NH₄⁺ turun dari 5,7 menjadi sekitar 0,7: pH turun hampir satu satuan. Bufer 10 mL berisi 10 mmol NH₃; pH turun hanya sekitar 0,25.

**Penyelesaian.** Bufer 2,0 mL: NH₃ 2,00 mmol, NH₄⁺ 0,35 mmol. Sesudah menetralkan 1,00 mmol H⁺: NH₃ 1,00, NH₄⁺ 1,35 mmol; pH = 9,24 + log (1,00/1,35) = **9,11**; log αY⁴⁻ = −1,28; log *K*′CaY = **9,37**; log *K*′MgY = **7,51**. Bufer 10,0 mL: NH₃ 9,00, NH₄⁺ 2,75 mmol; pH = **9,75**; log *K*′CaY = **9,94**; log *K*′MgY = **8,08**.

**Memahami hasil.** Untuk kalsium, kedua jumlah bufer masih memberi tetapan yang cukup. Untuk magnesium, 2 mL bufer menurunkan log *K*′ ke 7,5, di bawah syarat titrasi tajam (subbab 11.4), dan perubahan warna EBT menjadi lambat. Aturan praktisnya: jumlah basa bufer harus beberapa kali lebih besar dari dua kali jumlah logam yang dititrasi. Bila larutan sampel asam (misalnya sampel yang dilarutkan dalam HCl), asam itu juga harus dinetralkan lebih dahulu, kalau tidak seluruh bufer habis sebelum titrasi dimulai.
:::

::: {.kuis}
**Kuis cepat 11.3**

(a) Spesies EDTA apa yang dominan pada pH 3, pH 8, dan pH 12? (b) Mengapa ion logam bermuatan +1 seperti Na⁺ dan Ag⁺ tidak dititrasi dengan EDTA, padahal semua logam lain dapat?
:::

## 11.4 Fraksi αY⁴⁻ dan tetapan pembentukan bersyarat

Tetapan *K*f pada persamaan (11.1) adalah tetapan termodinamika terhadap Y⁴⁻. Tetapi dalam larutan bufer, EDTA yang belum terikat logam tersebar di tujuh spesies. Konsentrasi totalnya kita tulis [Y′] ("EDTA bebas"):

$$[\text{Y}'] = [\text{H}_6\text{Y}^{2+}] + [\text{H}_5\text{Y}^+] + \cdots + [\text{HY}^{3-}] + [\text{Y}^{4-}], \qquad [\text{Y}^{4-}] = \alpha_{\text{Y}^{4-}}[\text{Y}']$$

Fraksi αY⁴⁻ hanya bergantung pada pH (dan suhu serta kekuatan ion). Masukkan ke persamaan (11.1):

$$K_\text{f} = \frac{[\text{MY}]}{[\text{M}]\,\alpha_{\text{Y}^{4-}}[\text{Y}']} \quad\Longrightarrow\quad K'_\text{f} = \alpha_{\text{Y}^{4-}}K_\text{f} = \frac{[\text{MY}]}{[\text{M}][\text{Y}']} \qquad \text{(11.2)}$$

*K*′f disebut **tetapan pembentukan bersyarat** (*conditional*): tetap pada satu pH, dan berubah bila pH berubah. Gunanya sangat praktis. Dalam bufer, [Y′] adalah besaran yang kita ketahui dari neraca massa (EDTA yang ditambahkan dikurangi yang terikat), sehingga dengan *K*′f titrasi EDTA dihitung persis seperti reaksi 1 : 1 sederhana, tanpa memikirkan tujuh spesies EDTA satu per satu.

| pH | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| log αY⁴⁻ | −13,59 | −10,69 | −8,52 | −6,53 | −4,74 | −3,43 | −2,38 | −1,39 | −0,52 | −0,09 | −0,01 | 0,00 |

Di bawah pH 10, log αY⁴⁻ turun sekitar satu satuan per satuan pH (karena satu proton menempel pada N), lalu sekitar dua satuan per satuan pH di bawah pH 6 (proton kedua), dan seterusnya makin curam. Setiap penurunan pH membayar mahal.

::: {.contoh}
**Contoh 11.8 · Ca²⁺ pada pH 10 dan pH 5**

Hitung *K*′f CaY²⁻ pada pH 10,00 dan pH 5,00, lalu hitung fraksi kalsium yang tidak terikat bila larutan mengandung CaY²⁻ 0,0100 M tanpa EDTA atau Ca berlebih.

**Perkiraan.** pH 10: log *K*′ ≈ 10,65 − 0,5 ≈ 10,1. pH 5: log *K*′ ≈ 10,65 − 6,5 ≈ 4,1, terlalu kecil.

**Penyelesaian.** log *K*′f = 10,65 + log αY⁴⁻:

- pH 10,00: log *K*′f = 10,65 − 0,52 = **10,13** (*K*′f = 1,3 × 10¹⁰).
- pH 5,00: log *K*′f = 10,65 − 6,53 = **4,12**.

Untuk CaY²⁻ yang terdisosiasi sendiri, [Ca²⁺] = [Y′] = *x* dan *x*²/(0,0100 − *x*) = 1/*K*′f. Pada pH 10: *x* = √(0,0100/1,3 × 10¹⁰) = 8,6 × 10⁻⁷ M, yaitu **0,0086 %** kalsium bebas. Pada pH 5: *x*² + *x*/*K*′ − 0,0100/*K*′ = 0 memberi *x* = 8,3 × 10⁻⁴ M, yaitu **8,3 %**.

**Memahami hasil.** Kompleks yang sama, CaY²⁻, hampir sempurna pada pH 10 tetapi tidak cukup lengkap untuk titrasi pada pH 5. Proton tidak "merusak" kompleks; ia hanya bersaing untuk Y⁴⁻, dan persaingan itu dimenangkan proton bila [H⁺] cukup besar.
:::

Berapa besar *K*′f yang cukup? Dengan alasan yang sama seperti titrasi asam–basa dan pengendapan (subbab 8.3), untuk titrasi dengan galat sekitar 0,1 % dan konsentrasi sekitar 0,01 M diperlukan **log *K*′f ≳ 8**. Dari syarat ini kita dapat menghitung **pH minimum** untuk setiap logam.

**Dari mana angka 8? Galat titrasi menurut Ringbom.** Misalkan titik akhir jatuh pada pM yang berbeda Δ*p*M = pM(titik akhir) − pM(titik ekuivalen) dari titik ekuivalen. Di titik ekuivalen [M′] = [Y′] = √(*C*/*K*′), dengan *C* konsentrasi formal MY di titik ekuivalen. Di titik akhir, [M′] = [M′]ek·10^−Δ*p*M^ dan, karena [MY] praktis tetap, [Y′] = [M′]ek·10^Δ*p*M^. Galat relatif adalah kelebihan EDTA bebas dikurangi logam yang belum terikat, dibagi *C*:

$$E_t = \frac{10^{\Delta p\text{M}} - 10^{-\Delta p\text{M}}}{\sqrt{K'_\text{f}\,C}} \qquad \text{(11.3)}$$

Mata manusia biasanya meleset sekitar Δ*p*M = ±0,2 dari titik perubahan warna yang sebenarnya. Supaya galatnya tidak lebih dari 0,1 %, √(*K*′*C*) harus paling sedikit (10^0,2^ − 10^−0,2^)/0,001 = 954, yaitu

$$\log\left(K'_\text{f}\,C\right) \geq 6 \qquad \text{(11.4)}$$

Pada *C* sekitar 0,01 M, syarat ini menjadi log *K*′ ≳ 8, angka yang kita pakai. Bentuk (11.4) lebih jujur: ia menunjukkan bahwa larutan yang lebih encer memerlukan tetapan yang lebih besar.

::: {.contoh}
**Contoh 11.9 · pH minimum kalsium bergantung pada konsentrasi**

(a) Dengan syarat (11.4), hitung pH minimum titrasi kalsium bila konsentrasi CaY²⁻ di titik ekuivalen 5,0 × 10⁻³ M dan bila 1,0 × 10⁻⁴ M (misalnya air hujan atau air yang sangat lunak). (b) Untuk *C* = 5,0 × 10⁻³ M, hitung galat titrasi pada pH 8,0 dan pH 10,0 bila titik akhir terlambat Δ*p*M = +0,5.

**Perkiraan.** (a) *C* = 5 × 10⁻³: log *K*′ ≥ 6 + 2,3 = 8,3, dan log *K*f Ca 10,65, jadi log αY⁴⁻ ≥ −2,35: sekitar pH 8. *C* = 10⁻⁴: log *K*′ ≥ 10, log αY⁴⁻ ≥ −0,65: sekitar pH 10. (b) 10^0,5^ − 10^−0,5^ ≈ 2,8; di pH 10, √(10¹⁰·¹³ × 0,005) ≈ 8000, galat ≈ 0,035 %.

**Penyelesaian.** (a) *C* = 5,0 × 10⁻³ M: log *K*′ ≥ 8,26, pH minimum **8,0**. *C* = 1,0 × 10⁻⁴ M: log *K*′ ≥ 9,96, pH minimum **9,8**. (b) pH 8,0 (log *K*′ = 8,27): *E*t = 2,846/√(10⁸·²⁷ × 0,005) = **+0,29 %**. pH 10,0 (log *K*′ = 10,13): *E*t = **+0,035 %**.

**Memahami hasil.** Mengencerkan sampel lima puluh kali menaikkan pH minimum hampir dua satuan. Itulah sebabnya air yang sangat lunak dititrasi dengan EDTA yang lebih encer, volume sampel yang lebih besar, dan pada pH 10 yang ketat. Persamaan (11.3) juga menjelaskan mengapa titik akhir yang terlambat 0,5 satuan pM hampir tidak berarti pada pH 10, tetapi mulai terasa pada pH 8: galat titrasi berbanding terbalik dengan √(*K*′*C*), jadi setiap satuan log *K*′ yang hilang memperbesar galat sekitar tiga kali.
:::

::: {.otak}
**Otak-atik: pH minimum titrasi setiap logam**

Cari pH yang membuat log *K*f + log αY⁴⁻ = 8. Hasilnya (dari tetapan Tabel D.2):

| Logam | log *K*f | log *K*′f pada pH 4 | pada pH 6 | pada pH 10 | pH minimum |
|---|---|---|---|---|---|
| Fe³⁺ | 25,1 | 16,58 | 20,36 | 24,58 | 1,2 |
| Cu²⁺ | 18,78 | 10,26 | 14,04 | 18,26 | 3,0 |
| Ni²⁺ | 18,4 | 9,88 | 13,66 | 17,88 | 3,1 |
| Pb²⁺ | 18,0 | 9,48 | 13,26 | 17,48 | 3,3 |
| Zn²⁺ | 16,5 | 7,98 | 11,76 | 15,98 | 4,0 |
| Al³⁺ | 16,4 | 7,88 | 11,66 | 15,88 | 4,1 |
| Ca²⁺ | 10,65 | 2,13 | 5,91 | 10,13 | 7,7 |
| Mg²⁺ | 8,79 | 0,27 | 4,05 | 8,27 | 9,7 |
| Ba²⁺ | 7,88 | — | 3,14 | 7,36 | tidak tercapai (7,87 pada pH 13) |

Tiga pelajaran. Pertama, logam bermuatan tiga dengan *K*f besar (Fe³⁺, juga Bi³⁺, Th⁴⁺) dapat dititrasi dalam larutan asam, pH 1–2, ketika hampir semua logam lain belum bereaksi; ini dasar titrasi selektif di subbab 11.9. Kedua, logam alkali tanah memerlukan larutan basa: Ca dari pH sekitar 8, Mg dari pH sekitar 10. Ketiga, tabel ini hanya memperhitungkan persaingan dengan proton. Di larutan basa muncul persaingan sebaliknya: ion logam diambil OH⁻ dan mengendap sebagai hidroksida (Fe(OH)₃, Al(OH)₃, Zn(OH)₂, bahkan Mg(OH)₂ di atas pH sekitar 11). Batas atas pH ini yang membuat kita memerlukan ligan bantu (subbab 11.6).
:::

![Gambar 11.2 Potongan dengan garis log K′ = 8 memberi batas perkiraan bila hanya protonasi EDTA yang bersaing. Kurva Zn dan Al hampir berimpit. Panel kanan menunjukkan perubahan fraksi EDTA aktif.](fig/logk-ph.png)

::: {.ilmuwan}
**Jejak ilmuwan · Ringbom dan "tetapan yang tidak tetap"**

Anders Ringbom (1903–1971), ahli kimia analitik dari Åbo Akademi di Turku, Finlandia, merasa terganggu oleh cara buku teks pada zamannya menyajikan kesetimbangan kompleks: tetapan termodinamika ditulis rapi, lalu diabaikan begitu masuk ke laboratorium, karena larutan nyata penuh reaksi samping. Pada 1958 ia menulis artikel di *Journal of Chemical Education* dengan judul yang jenaka, "The analyst and the inconstant constants". Usulnya sederhana: kumpulkan semua reaksi samping analit dan titran ke dalam **koefisien reaksi samping** α (untuk proton, ligan bantu, hidroksida), lalu gabungkan dengan tetapan termodinamika menjadi tetapan bersyarat yang berlaku pada kondisi percobaan. Bukunya *Complexation in Analytical Chemistry* (1963) menjadikan cara ini bahasa baku kimia analitik.

*Pelajaran untuk kita:* Ringbom tidak menemukan kesetimbangan baru. Ia menemukan cara **menyusun** kesetimbangan yang sudah dikenal sehingga pertanyaan analitik dapat dijawab dengan satu angka. Setiap kali kamu menulis *K*′ = α*K*, kamu memakai pembukuan Ringbom.
:::

::: {.kuis}
**Kuis cepat 11.4**

(a) Hitung log *K*′f MgY²⁻ pada pH 9 dan pH 10. Pada pH mana magnesium dapat dititrasi? (b) Mengapa log αY⁴⁻ turun sekitar satu satuan per satuan pH antara pH 7 dan 10, tetapi lebih curam di bawah pH 6?
:::
