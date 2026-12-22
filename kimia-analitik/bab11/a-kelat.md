# Bab 11 Titrasi Kompleksometri

Bayangkan dua botol. Botol pertama berisi air sumur, botol kedua berisi air suling dengan volume yang sama. Setelah kedua botol diberi larutan sabun dalam jumlah yang sama lalu dikocok, busa pada air suling bertahan lebih lama. Di dalam air sumur, sebagian sabun lebih dahulu bereaksi dengan ion kalsium dan magnesium membentuk endapan ("daki sabun"), sehingga kita harus menambahkan lebih banyak sabun sebelum busa dapat bertahan. Banyaknya sabun tambahan itu sudah merupakan ukuran kasar kandungan kalsium dan magnesium.

Pada 1841 Thomas Clark, profesor kimia di Aberdeen, memperkenalkan uji kesadahan air dengan larutan sabun baku bersamaan dengan patennya untuk melunakkan air dengan kapur. Dalam salah satu tata cara uji ini, pengamat menambahkan sabun sedikit demi sedikit sampai busa bertahan lima menit, lalu volume sabun yang terpakai dikaitkan dengan **derajat Clark**. Satu derajat menyatakan kesadahan yang setara dengan satu *grain* CaCO₃ per galon Inggris.

Cara ini mudah, tetapi titik akhirnya subjektif. Dua pengamat dapat berbeda pendapat tentang kapan busa sudah menutupi permukaan. Cara mengocok, perubahan larutan sabun selama penyimpanan, dan perbedaan respons kalsium dan magnesium juga memengaruhi pembacaan. Pada 1948 W. Biedermann dan Gerold Schwarzenbach di Universitas Zürich melaporkan cara mengikuti titrasi lewat warna. Mereka menggunakan garam natrium asam etilendiamintetraasetat (EDTA) sebagai titran dan Eriochrome Black T (EBT) sebagai indikator. Menjelang akhir titrasi, warna merah anggur berangsur berubah menjadi biru, dan perubahan warna ini jauh lebih mudah disepakati daripada "busa yang bertahan". Mereka melaporkan ketelitian sekitar 0,2 derajat Prancis untuk kesadahan total.

Pada pH 10, titrasi dengan EDTA memberi informasi tentang kalsium dan magnesium dalam air. Ketika pH dinaikkan menjadi 12, titrasi yang serupa dapat dipakai untuk menentukan kalsium saja. Apa yang berubah di dalam larutan sehingga kedua logam itu kini dapat dibedakan?

Untuk menjawabnya, kita akan mengikuti cara EDTA mengikat ion logam dan melihat bagaimana pH memengaruhi ikatan itu. Kita juga akan menelusuri peran magnesium dalam perubahan warna indikator, dan dari situ memahami mengapa Schwarzenbach justru sengaja menambahkan sedikit magnesium ke dalam larutan EDTA.

Bab ini membahas **titrasi kompleksometri**, yaitu titrasi yang reaksinya membentuk kompleks larut. Kita mulai dari kompleks dan kelat, serta alasan ligan bergigi banyak membuat titrasi menjadi mungkin (subbab 11.1). Setelah itu kita melihat satu titrasi kompleksometri klasik dengan ligan anorganik, yaitu sianida dengan perak (subbab 11.2). Lalu kita mengenal EDTA (subbab 11.3), membangun alat terpenting bab ini, tetapan pembentukan bersyarat (subbab 11.4), dan memakainya untuk kurva titrasi (subbab 11.5), pengaruh pH dan ligan bantu (subbab 11.6), dan indikator logam (subbab 11.7). Bagian akhir membahas cara titrasi (subbab 11.8), cara membuat EDTA yang "rakus" menjadi selektif (subbab 11.9), dan penerapannya, terutama kesadahan air (subbab 11.10).

Dalam kompleks yang kita hitung, satu ion logam berikatan dengan satu molekul atau ion EDTA. Perbandingan **1 : 1** itu memberi tahu kita berapa mol titran yang diperlukan secara stoikiometri. Untuk membaca buret dengan benar, kita juga perlu tahu seberapa dekat perubahan warna dengan volume tersebut. Di sinilah persaingan muncul: proton dapat mengikat EDTA, ligan lain dapat mengikat logam, dan sebagian logam terikat pada indikator. Kita akan menilai pengaruh setiap persaingan itu dengan mengubah satu kondisi pada satu waktu. Kecuali jika disebutkan sumber pengukuran, data sampel dan titrasi dalam contoh serta latihan bab ini merupakan ilustrasi.

::: {.kuis}
**Pertanyaan pembuka**

1. Amonia membentuk kompleks yang stabil dengan Cu²⁺, tetapi titrasi Cu²⁺ dengan amonia tidak dipakai. Mengapa?
2. Mengapa ligan yang "menggigit" logam di beberapa tempat sekaligus membentuk kompleks yang jauh lebih stabil daripada kompleks dengan beberapa ligan bergigi satu dengan atom donor yang sama?
3. Kompleks Ca–EDTA memiliki *K*f sekitar 10¹⁰·⁶⁵. Mengapa kalsium tidak dapat dititrasi dengan EDTA pada pH 5?
4. Seng dititrasi dengan EDTA dalam bufer amonia. Amonia membentuk kompleks dengan Zn²⁺ dan melemahkan reaksi titrasi. Mengapa amonia tetap ditambahkan, dan apa yang terjadi bila terlalu banyak?
5. Indikator logam adalah zat warna yang membentuk kompleks dengan logam. Seberapa kuat kompleks itu harus terbentuk dibandingkan kompleks logam–EDTA?
6. Bagaimana kamu menitrasi seng dalam larutan yang juga mengandung magnesium, padahal EDTA bereaksi dengan keduanya?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. menjelaskan kompleks, kelat, dan efek kelat dari segi entalpi dan entropi, serta mengapa ligan bergigi banyak sering memudahkan titrasi;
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

Dasar terpenting bab ini adalah tetapan pembentukan bertahap dan keseluruhan serta fraksi spesies kompleks (subbab 4.10–4.11). Fraksi α asam poliprotik (subbab 5.10) dan bufer (Bab 5) diperlukan untuk memahami pengaruh pH. Untuk titrasinya, tinjau dasar titrimetri, titrasi balik, dan galat titrasi (Bab 8) serta neraca massa kurva titrasi (Bab 10). Tetapan diambil dari Lampiran C dan D pada 25 °C. Untuk EDTA dipakai tetapan pada kekuatan ion 0,1 M (Tabel D.2), sesuai kondisi titrasi yang lazim.
:::

::: {.strategi}
**Jalur baca · 11.3, 11.4, 11.5**

Dua larutan yang mengandung jumlah logam sama dapat memberi perubahan warna yang berbeda ketajamannya bila dititrasi dengan EDTA pada pH berbeda. Penyebabnya, sebagian EDTA bebas mengikat proton, dan banyaknya proton yang terikat bergantung pada pH. Kita mengenali bentuk-bentuk EDTA ini di subbab 11.3. Subbab 11.4 kemudian memperhitungkan fraksi EDTA bebas yang berupa Y⁴⁻ dalam tetapan pembentukan bersyarat. Dengan tetapan itu kita dapat mengikuti penurunan konsentrasi ion logam bebas sepanjang titrasi di subbab 11.5.

**Cek setelah contoh.** Dalam model yang hanya memperhitungkan protonasi EDTA sebagai reaksi samping, penurunan pH memperkecil fraksi Y⁴⁻. Periksa apakah tetapan pembentukan bersyarat yang kamu hitung juga mengecil.
:::

## 11.1 Kompleks, kelat, dan efek kelat

Ketika kita menulis Ca²⁺ dalam larutan, ada bagian dari lingkungan ion itu yang tidak tampak dalam rumusnya: di sekeliling Ca²⁺ terdapat enam sampai delapan molekul air. Pada Cu²⁺, empat molekul air berada lebih dekat ke ion tembaga dan dua lainnya agak lebih jauh. Molekul air ini terikat pada ion logam melalui pasangan elektron bebas pada atom oksigen.

Dalam ikatan itu, ion logam menerima pasangan elektron sehingga berperan sebagai asam Lewis. Molekul air yang menyumbangkan pasangan elektron berperan sebagai basa Lewis dan kita sebut ligan. Ketika ligan lain menggantikan molekul air di sekitar logam, terjadi **pertukaran ligan**. Jadi, membentuk kompleks dalam air selalu berarti mengusir air, bukan sekadar menempelkan ligan pada ion yang "telanjang". Banyaknya atom donor yang terikat langsung pada satu ion logam disebut **bilangan koordinasi**; nilai yang sering kita jumpai adalah 2, 4, atau 6.

Molekul H₂O menyumbangkan pasangan elektron melalui satu atom donor. Ligan seperti ini disebut **monodentat** (bergigi satu); contoh lainnya adalah NH₃, Cl⁻ dan CN⁻. Sekarang perhatikan etilendiamina (en, H₂NCH₂CH₂NH₂), yang kedua atom nitrogennya dapat berikatan dengan ion logam yang sama. Jika kita menelusuri ikatan dari logam ke salah satu atom nitrogen, lalu menyusuri rantai karbon hingga mencapai nitrogen yang satu lagi, ikatan terakhir membawa kita kembali ke logam.

Kompleks dengan cincin yang terbentuk dengan cara ini disebut **kelat** (dari bahasa Yunani *chele*, capit kepiting). Ligan yang dapat berikatan melalui dua atom donor atau lebih disebut **multidentat**. Etilendiamina bergigi dua, trietilentetramina bergigi empat, dan EDTA bergigi enam.

<!-- CEK: Telusuri sumber primer pasangan data beta dan entalpi Cd pada medium yang sama. -->

**Efek kelat.** Bandingkan dua reaksi dengan atom donor yang hampir sama, yaitu nitrogen amina, pada ion kadmium:

$$\text{Cd}^{2+} + 4\,\text{CH}_3\text{NH}_2 \rightleftharpoons \text{Cd(CH}_3\text{NH}_2)_4^{2+} \qquad \log\beta_4 = 6{,}55$$

$$\text{Cd}^{2+} + 2\,\text{en} \rightleftharpoons \text{Cd(en)}_2^{2+} \qquad \log\beta_2 = 10{,}62$$

Keduanya membentuk empat ikatan Cd–N, tetapi β₂ untuk en sekitar 10⁴ kali β₄ untuk metilamina (10¹⁰·⁶² ÷ 10⁶·⁵⁵ = 10⁴·⁰⁷). Gejala ini, yaitu kelat lebih stabil daripada kompleks ligan monodentat yang setara, disebut **efek kelat**. Perbandingan kedua β hanya bermakna bila keduanya memakai keadaan standar yang sama, karena β₄ dan β₂ mempunyai pangkat konsentrasi yang berbeda. Untuk mengetahui fraksi logam yang benar-benar terikat dalam suatu larutan, kita masih memerlukan konsentrasi ligan bebas, seperti yang akan kita lihat di Otak-atik sesudah contoh berikut.

::: {.contoh}
**Contoh 11.1 · Dari mana efek kelat datang?**

Untuk latihan ini gunakan data entalpi yang hampir sama bagi kedua reaksi, yaitu −57,3 kJ/mol untuk metilamina dan −56,5 kJ/mol untuk etilendiamina. Hitung Δ*G*° dan Δ*S*° keduanya pada 25 °C, dan jelaskan sumber efek kelat.

**Perkiraan.** Kedua reaksi melepaskan kalor dalam jumlah yang hampir sama, padahal perbedaan tetapan pembentukan sebesar faktor 10⁴ menunjukkan selisih energi bebas sekitar *RT* ln 10⁴, atau 23 kJ/mol. Karena selisih entalpinya kecil, hampir seluruh selisih energi bebas itu harus berasal dari suku entropi *T*Δ*S*°.

**Penyelesaian.** Kita perlakukan β yang diberikan sebagai tetapan tanpa dimensi untuk latihan ini. Pada suhu *T* = 298,15 K, hasil kali tetapan gas *R* dengan *T* adalah 2,479 kJ/mol. Karena tabel memberikan logaritma berbasis sepuluh, kita pakai ln β = 2,303 log β dalam hubungan Δ*G*° = −*RT* ln β. Selanjutnya kita cari *T*Δ*S*° dari selisih Δ*H*° dan Δ*G*°, lalu bagi dengan suhu mutlak. Untuk menyatakan entropi dalam J/(mol·K), kita kalikan hasil dalam kJ/(mol·K) dengan 1 000.

- metilamina: Δ*G*° = −2,479 × 2,303 × 6,55 = −37,4 kJ/mol; *T*Δ*S*° = Δ*H*° − Δ*G*° = −57,3 + 37,4 = −19,9 kJ/mol; Δ*S*° = −67 J/(mol·K);
- etilendiamina: Δ*G*° = −60,6 kJ/mol; *T*Δ*S*° = −56,5 + 60,6 = +4,1 kJ/mol; Δ*S*° = +14 J/(mol·K).

Selisih *T*Δ*S*° adalah 24,0 kJ/mol, sesuai perkiraan.

**Memahami hasil.** Nilai entalpi kedua reaksi hampir sama, dan masing-masing sudah mencakup perubahan interaksi dengan pelarut. Jadi, kunci untuk memahami selisihnya terletak pada entropi, dan petunjuk pertamanya adalah jumlah partikel yang bergabung. Dalam gambaran sederhana dengan empat molekul air tergantikan, reaksi metilamina menggabungkan lima partikel menjadi satu (dan melepas empat air), sedangkan reaksi en menggabungkan tiga partikel menjadi satu (dan juga melepas empat air). Reaksi kedua kehilangan lebih sedikit kebebasan translasi. Ada cara kedua melihatnya: setelah satu ujung en terikat, ujung lainnya sudah "berada di dekat" logam, sehingga peluang ujung itu ikut terikat jauh lebih besar daripada peluang molekul metilamina kedua datang dari larutan. Pada pasangan ini, sumbangan entropi menjelaskan hampir seluruh keunggulan kelat. Kalau kamu menjumpai kelat lain yang jauh lebih stabil, periksa dulu suku entropinya sebelum mencari "ikatan yang lebih kuat".
:::

Besar tetapan saja belum menunjukkan apa yang terjadi ketika larutan kita encerkan, padahal titrasi selalu berlangsung dalam larutan encer. Kita dapat mengujinya dengan membandingkan dua larutan yang menyediakan jumlah atom donor nitrogen yang sama per liter.

::: {.otak}
**Otak-atik: encerkan, dan lihat siapa yang bertahan**

Coba duga kompleks mana yang lebih banyak terurai bila konsentrasi ligan bebas turun sepuluh kali. Hitung fraksi kadmium yang **tidak** berkompleks, 1/(1 + β[L]ⁿ), bila larutan mengandung en dengan konsentrasi *c* dan, sebagai pembanding, metilamina 2*c* (jumlah atom N sama). Di sini *c* dan 2*c* adalah konsentrasi ligan bebas. Abaikan spesies antara dan protonasi ligan. Kolom terakhir membagi fraksi Cd bebas dalam metilamina dengan fraksi Cd bebas dalam en.

| *c* en (M) | Cd bebas dengan metilamina 2*c* | Cd bebas dengan en *c* | rasio |
|---|---|---|---|
| 1 | 1,8 × 10⁻⁸ | 2,4 × 10⁻¹¹ | 730 |
| 0,1 | 1,8 × 10⁻⁴ | 2,4 × 10⁻⁹ | 7,3 × 10⁴ |
| 0,01 | 0,64 | 2,4 × 10⁻⁷ | 2,7 × 10⁶ |
| 0,001 | 1,00 | 2,4 × 10⁻⁵ | 4,2 × 10⁴ |

Saat *c* = 0,01 M, hanya sekitar 36 % kadmium yang masih terikat metilamina, sedangkan en mengikat lebih dari 99,99 %. Setiap kali konsentrasi ligan bebas turun sepuluh kali, nisbah [CdLₙ]/[Cd²⁺] = β[L]ⁿ turun 10⁴ kali untuk metilamina tetapi hanya 10² kali untuk en, walaupun nilai β sendiri tidak berubah. Makin banyak ligan yang harus berkumpul, makin peka kompleks terhadap pengenceran. Pada pengenceran yang sangat besar kedua fraksi bebas akhirnya mendekati satu, dan itulah sebabnya rasio di kolom terakhir mulai turun lagi. Untuk kompleks EDTA 1 : 1, konsentrasi ligan bebas hanya berpangkat satu, sehingga pengenceran paling sedikit merugikannya.
:::

Ada alasan kedua, dan alasan inilah yang menentukan bagi titrasi. Ligan monodentat terikat **bertahap**, dan tetapan bertahapnya biasanya tidak jauh berbeda. Akibatnya, pada perbandingan stoikiometri larutan berisi campuran beberapa kompleks, bukan satu kompleks yang jelas, sehingga tidak ada satu volume yang menandai "reaksi selesai".

::: {.contoh}
**Contoh 11.2 · Mengapa Cu²⁺ tidak dititrasi dengan amonia**

Larutan Cu²⁺ 0,0100 M diberi amonia sampai konsentrasi total NH₃ 0,0400 M (perbandingan 1 : 4). Dengan log *K*₁…*K*₄ = 4,04; 3,43; 2,80; 1,48 (Lampiran D), hitung NH₃ bebas, fraksi tiap spesies Cu(NH₃)ₙ²⁺, dan pCu. Dalam model volume tetap ini abaikan protonasi amonia, hidrolisis dan pengendapan. Bandingkan dengan pCu pada NH₃ total 0,0300 M dan 0,0500 M.

**Perkiraan.** *K*₄ hanya 10¹·⁴⁸ = 30. Supaya ligan keempat terikat separuhnya, NH₃ bebas harus sekitar 1/30 = 0,03 M, padahal amonia total hanya 0,04 M dan sebagian besar dipakai tiga ligan pertama. Kompleks Cu(NH₃)₄²⁺ tidak mungkin dominan.

**Penyelesaian.** Amonia yang kita tambahkan terbagi menjadi amonia bebas dan amonia yang terikat pada Cu. Satu ion CuL₃ menyumbang tiga ligan pada neraca amonia. Bila fraksi Cu dalam CuLₙ kita tulis $f_n$, jumlah rata-rata ligan per ion tembaga adalah $\bar n=\sum_{n=0}^4 n f_n$. Untuk konsentrasi amonia bebas *L* dalam mol/L, subbab 4.10 memberi

$$f_n=\frac{\beta_n L^n}{\sum_{j=0}^4\beta_j L^j},\qquad \beta_0=1,\qquad L+0{,}0100\,\bar n=0{,}0400.$$

Persamaan ini tidak dapat diselesaikan langsung untuk *L*, jadi kita mencoba-coba nilai *L* antara nol dan 0,0400 M. Jika jumlah amonia bebas dan terikat yang dihasilkan melebihi 0,0400 M, perkecil *L*; jika kurang, perbesar. Pengulangan memberi *L* = 0,009328 M dan $\bar n$ = 3,067. Sebagai cek, 0,00933 + 0,0100 × 3,067 ≈ 0,0400 M. Fraksi Cu²⁺, CuL, CuL₂, CuL₃, dan CuL₄ berturut-turut 4,54 × 10⁻⁵, 0,00464, 0,1165, 0,6857, dan 0,1931. Jadi [Cu²⁺] = 0,0100 × 4,54 × 10⁻⁵ M dan pCu = **6,34**. Pada amonia total 0,0300 dan 0,0500 M, cara yang sama memberi pCu 4,99 dan 7,20.

**Memahami hasil.** Pada perbandingan total NH₃ terhadap Cu sebesar 4 : 1, hanya 19 % tembaga berada sebagai Cu(NH₃)₄²⁺, dan dari 0,0300 ke 0,0500 M (dari 75 % ke 125 % stoikiometri) pCu naik bertahap 2,2 satuan tanpa lompatan. Kenaikan setara 50 % titran itu tersebar rata, sehingga kita sulit memilih satu volume sebagai titik akhir. Pada kurva EDTA di Gambar 11.1, pembentukan satu kompleks 1 : 1 yang cukup kuat menghasilkan bagian curam di sekitar volume stoikiometri.
:::

Kedua alasan itu membawa kita ke ligan yang bergigi banyak dan sekaligus terikat dengan perbandingan 1 : 1. Sebelum sampai ke sana, ada satu pengecualian lama yang menarik: titrasi kompleksometri dengan ligan monodentat yang tetap berhasil, karena satu kompleks sangat dominan dan kelebihan titran menghasilkan kekeruhan yang mudah dilihat.

![Gambar 11.1 Di kiri, L menyatakan NH₃. Garis putus-putus menandai empat mol amonia total per mol Cu. CuL₃ masih dominan. Di kanan, angka 1 menandai empat mol NH₃ atau satu mol EDTA per mol Cu. Model NH₃ memakai volume tetap. Model EDTA memakai volume titrasi yang berubah, pH 10 dan tanpa reaksi samping logam. Bandingkan bentuk kurvanya.](fig/cu-amonia.png)

::: {.kuis}
**Kuis cepat 11.1**

(a) Hitung rasio β Cd(en)₂²⁺/β Cd(CH₃NH₂)₄²⁺ dan nyatakan sebagai selisih Δ*G*°. (b) Sebutkan dua alasan mengapa titrasi dengan ligan monodentat umumnya tidak memberi titik akhir yang tajam.
:::

## 11.2 Titrasi dengan ligan anorganik: metode Liebig

Ketika setetes larutan perak nitrat masuk ke larutan sianida, endapan yang sempat terlihat di tempat tetesan jatuh dapat hilang kembali setelah diaduk. Yang kita tunggu adalah saat kekeruhan tidak lagi hilang. Pada tahun 1851 Justus von Liebig mengusulkan titrasi sianida dengan perak nitrat. Reaksinya membentuk kompleks larut:

$$2\,\text{CN}^- + \text{Ag}^+ \rightleftharpoons \text{Ag(CN)}_2^- \qquad \log\beta_2 \approx 20{,}5$$

Selama sianida masih berlebih, setiap tetes Ag⁺ langsung diikat sebagai Ag(CN)₂⁻ yang larut dan larutan tetap jernih. Begitu semua sianida telah menjadi Ag(CN)₂⁻, tetes Ag⁺ berikutnya bereaksi dengan kompleks itu sendiri dan membentuk endapan putih perak disianoargentat:

$$\text{Ag}^+ + \text{Ag(CN)}_2^- \rightleftharpoons \text{Ag[Ag(CN)}_2]\,(s)$$

Kekeruhan pertama yang menetap menandai titik akhir. Walaupun yang kita amati adalah endapan, hampir semua perak yang masuk sebelum titik akhir berada dalam kompleks terlarut. Karena itu perhitungan memakai perbandingan dalam reaksi pembentukan kompleks, yaitu **satu Ag⁺ untuk dua CN⁻**, berbeda dengan argentometri klorida di Bab 10 yang perbandingan Ag⁺ dan Cl⁻-nya 1 : 1.

Metode Liebig berhasil walaupun sianida monodentat. Ada dua alasannya. Pertama, *K*₂ sangat besar sehingga kompleks antara AgCN hampir tidak ada di larutan bersianida berlebih. Kedua, titik akhirnya tidak bergantung pada lompatan pAg yang tajam, tetapi pada munculnya fase baru. Titik akhir kekeruhan sering datang sedikit terlambat dan sulit dilihat. Perbaikan Denigès menambahkan amonia dan sedikit kalium iodida. Amonia mengikat sedikit Ag⁺ sehingga Ag[Ag(CN)₂] tidak mengendap terlalu dini, sedangkan AgI yang *K*sp-nya sangat kecil tetap mengendap begitu ada Ag⁺ bebas berlebih. Titik akhirnya menjadi kekeruhan kuning AgI yang lebih jelas. Suasana basa menekan pembentukan HCN, asam lemah (p*K*a 9,2) yang mudah menguap dan sangat beracun. **Keselamatan.** Contoh sianida dan raksa di bab ini adalah latihan penalaran dari data. Penanganannya memerlukan fasilitas khusus, personel terlatih, dan prosedur keselamatan serta pengelolaan limbah yang disetujui laboratorium. Jangan mengasamkan larutan sianida.

::: {.contoh}
**Contoh 11.3 · Sianida dalam larutan penyepuhan**

Larutan penyepuhan perak mengandung NaCN bebas. Sebanyak 10,00 mL larutan diencerkan, dibasakan, diberi amonia dan KI, lalu dititrasi dengan AgNO₃ 0,1000 M sampai kekeruhan kuning pertama pada 18,42 mL. Hitung NaCN dalam g/L.

**Perkiraan.** Sekitar 1,8 mmol Ag⁺, jadi sekitar 3,7 mmol CN⁻ dalam 10 mL, sekitar 0,37 M; dikali 49 g/mol, sekitar 18 g/L.

**Penyelesaian.** Setiap mL titran membawa 0,1000 mmol Ag⁺. Jadi, 18,42 mL mengandung 1,842 mmol Ag⁺ yang mengikat 2 × 1,842 = 3,684 mmol CN⁻. Dengan massa molar NaCN 49,008 mg/mmol, massanya 180,545 mg dalam alikuot asal. Pengenceran tidak mengubah jumlah sianida, jadi kita membagi dengan volume alikuot asal, 10,00 mL. Hasilnya **18,05 g/L**, karena 1 mg/mL = 1 g/L.

**Memahami hasil.** Kesalahan paling umum di sini adalah memakai perbandingan 1 : 1, yang memberi separuh jawaban. Satu hal lagi: yang diukur adalah sianida **bebas**. Sianida yang sudah terikat pada perak dalam larutan penyepuhan sebagai Ag(CN)₂⁻ tidak ikut terhitung, dan justru itu yang diinginkan operator, karena sianida bebaslah yang menjaga mutu lapisan.
:::

Contoh lain dari golongan ini adalah **merkurimetri**: klorida dititrasi dengan Hg(NO₃)₂ membentuk HgCl₂ yang larut tetapi hampir tidak terion (log *K*₁ dan log *K*₂ sekitar 6,7 dan 6,5, sedangkan *K*₃ dan *K*₄ jauh lebih kecil, Lampiran D). Titik akhirnya ditandai difenilkarbazon yang membentuk kompleks ungu dengan Hg²⁺ berlebih. Karena merkuri sangat beracun, metode ini kini jarang dipakai. Kedua contoh ini menunjukkan syarat yang sama: titrasi dengan ligan sederhana dapat berhasil bila pembentukan kompleks pada perbandingan tertentu jauh lebih menguntungkan daripada pengikatan ligan berikutnya, sehingga larutan berperilaku seolah-olah satu kompleks mendominasi.

::: {.kuis}
**Kuis cepat 11.2**

(a) Sebanyak 0,5012 g KCN teknis memerlukan 37,85 mL AgNO₃ 0,1000 M (metode Liebig). Hitung kemurniannya. (b) Apakah adanya klorida sudah cukup untuk menyimpulkan bahwa AgCl akan menyebabkan kekeruhan terlalu dini? Jelaskan dengan hasil kali ion.
:::

## 11.3 EDTA: struktur, spesies, dan kompleks logam

Asam etilendiamintetraasetat pertama kali dibuat oleh Ferdinand Münz di Jerman pada pertengahan 1930-an untuk keperluan industri tekstil. Dengan mengikat kalsium dalam air sadah, zat ini mencegah kalsium mengganggu proses pewarnaan. Kemampuan yang sama memberi kita cara untuk mengukur jumlah kalsium dalam air, asalkan kita dapat mengetahui kapan pengikatan hampir lengkap.

::: {.ilmuwan}
**Jejak ilmuwan · Schwarzenbach dan "kompleksona"**

Gerold Schwarzenbach (1904–1978), yang saat itu bekerja di Universitas Zürich dan kemudian pindah ke ETH Zürich pada 1955, mulai 1945 menerbitkan serangkaian makalah tentang golongan senyawa yang ia sebut **kompleksona**: asam aminopolikarboksilat seperti asam nitrilotriasetat dan EDTA. Ia tidak berhenti pada pengamatan bahwa zat-zat ini mengikat kalsium. Ia mengukur tetapan pembentukannya satu per satu, dengan titrasi pH yang teliti, dan menunjukkan bahwa ion logam yang membentuk kompleks melepaskan proton dari EDTA sehingga pH larutan turun. Dari situ lahir gagasan bahwa pembentukan kompleks dapat **diikuti** dan **dipakai untuk menitrasi**. Pada 1946 terbit penelitian tentang penentuan kesadahan air. Salah satu indikator yang digunakan untuk kalsium adalah murexida. Pada 1948, bersama Biedermann, ia memakai zat warna azo Eriochrome Black T untuk kalsium dan magnesium. Hampir semua yang kita pelajari di bab ini, tetapan bersyarat, indikator logam, titrasi balik dan penggantian, sudah ada dalam bukunya *Die komplexometrische Titration* (1955).

*Pelajaran untuk kita:* Schwarzenbach mengubah reagen industri menjadi metode analitik dengan satu langkah yang sering dilewati: mengukur tetapan kesetimbangan dengan sungguh-sungguh. Setelah angkanya ada, pertanyaan "pada pH berapa kalsium dapat dititrasi?" tidak perlu dijawab dengan coba-coba, tetapi dihitung.
:::

**Struktur dan spesies.** EDTA mempunyai empat gugus karboksil dan dua nitrogen amina. Dalam larutan, kedua nitrogen dapat menerima proton, sehingga bentuk paling asam adalah H₆Y²⁺, asam heksaprotik. Lambang Y⁴⁻ dipakai untuk anion yang telah melepas semua proton. Kita memakai data pada 25 °C dari D. C. Harris, *Quantitative Chemical Analysis*, ed. 8, bagian EDTA. Kekuatan ion acuan 0,1 M, kecuali p*K*a₁ pada 1 M. Karena itu, terutama dalam larutan sangat asam, hasil dari gabungan data ini merupakan perkiraan.

| | p*K*a₁ | p*K*a₂ | p*K*a₃ | p*K*a₄ | p*K*a₅ | p*K*a₆ |
|---|---|---|---|---|---|---|
| proton dari | COOH | COOH | COOH | COOH | NH⁺ | NH⁺ |
| nilai | 0,0 | 1,5 | 2,00 | 2,69 | 6,13 | 10,37 |

Keempat tahap pertama terutama menyangkut gugus karboksil, sehingga pada pH 3 masih ada sebagian molekul dengan gugus COOH. Dua proton terakhir milik nitrogen amina yang terprotonasi. Karena p*K*a₆ = 10,37, bentuk Y⁴⁻ baru dominan di atas pH 10,4, dan inilah sebabnya banyak titrasi EDTA dilakukan dalam larutan basa.

::: {.contoh}
**Contoh 11.4 · Siapa yang ada dalam larutan EDTA pada pH 10 dan pH 5?**

Hitung fraksi spesies EDTA pada pH 10,00 dan pH 5,00.

**Perkiraan.** pH 10 berada di antara p*K*a₅ (6,13) dan p*K*a₆ (10,37), lebih dekat ke p*K*a₆: dominan HY³⁻ dengan Y⁴⁻ sekitar 10⁻⁰·³⁷/(1 + 10⁻⁰·³⁷) ≈ 0,3. pH 5 berada di antara p*K*a₄ dan p*K*a₅: dominan H₂Y²⁻.

**Penyelesaian.** Bayangkan kita mengelompokkan semua molekul dan ion EDTA yang belum terikat logam menurut jumlah protonnya. Setiap partikel masuk satu kelompok. Untuk mencari bagian yang berupa Y⁴⁻, kita membagi [Y⁴⁻] dengan jumlah konsentrasi ketujuh kelompok itu. Satuan mol/L saling meniadakan. Jika ada kompleks CaY²⁻, EDTA di dalamnya sudah terikat sehingga tidak masuk penyebut.

Seperti pada subbab 5.10, kita dapat membandingkan dua bentuk yang berurutan. Pada pH 10,00, [HY³⁻]/[Y⁴⁻] = $10^{10{,}37-10{,}00}$ = 2,34. Jadi, dari setiap 1 + 2,34 bagian EDTA bebas, kira-kira satu bagian berupa Y⁴⁻. Pada pH 5,00, kita perlu memperhitungkan pula H₂Y²⁻ dan H₃Y⁻. Untuk memasukkan semua bentuk, tuliskan *h* sebagai nilai konsentrasi H⁺ dalam M pada pendekatan bab ini dan *K*₁ sampai *K*₆ sebagai tetapan disosiasi berurutan. Setelah semua suku dinyatakan dengan penyebut yang sama, kita memperoleh

$$D=h^6+h^5K_1+h^4K_1K_2+\cdots+K_1K_2K_3K_4K_5K_6,\qquad
\alpha_{\mathrm{Y}^{4-}}=\frac{K_1K_2K_3K_4K_5K_6}{D}.$$

Setiap suku dalam *D* dibagi *D* memberi satu fraksi, berurutan dari H₆Y²⁺ hingga Y⁴⁻. Jumlah ketujuh fraksi harus satu. Berikut fraksi yang kita perlukan, dengan pembulatan.

- pH 10,00: H₂Y²⁻ 9,5 × 10⁻⁵; HY³⁻ 0,701; Y⁴⁻ 0,299; lainnya diabaikan.
- pH 5,00: H₃Y⁻ 0,0045; H₂Y²⁻ 0,927; HY³⁻ 0,069; Y⁴⁻ 2,9 × 10⁻⁷.

**Memahami hasil.** Pada pH 10 kira-kira 30 % EDTA bebas siap mengikat logam sebagai Y⁴⁻. Pada pH 5 hanya tiga dari sepuluh juta. Kompleks logam terbentuk dengan Y⁴⁻ (atau, setara, dengan HₙY yang melepas proton saat terikat), sehingga di pH rendah proton bersaing dengan logam. Ketika sebagian Y⁴⁻ terikat, HY³⁻ dapat melepaskan proton dan memasok Y⁴⁻ lagi. Jadi, fraksi 0,299 tidak membatasi jumlah EDTA yang akhirnya dapat bereaksi menjadi 29,9 %.
:::

**Kompleks logam–EDTA.** Dalam cara pengikatan heksadentat, Y⁴⁻ membungkus ion logam dengan dua nitrogen dan empat oksigen karboksilat, membentuk lima cincin beranggota lima sekaligus. Kompleks yang terbentuk memiliki tiga sifat yang membuat EDTA menjadi titran yang hampir ideal:

- **Perbandingannya 1 : 1 dalam model ini**, apa pun muatan logamnya. Contohnya Ca²⁺ + Y⁴⁻ → CaY²⁻, Al³⁺ + Y⁴⁻ → AlY⁻, dan Zr⁴⁺ + Y⁴⁻ → ZrY. Satu mol logam selalu memerlukan satu mol EDTA.
- **Kompleksnya stabil.** Nilai log *K*f berkisar dari sekitar 8–11 untuk logam alkali tanah sampai 25 untuk Fe³⁺ (Tabel D.2).
- **Kompleksnya larut dan umumnya tidak berwarna**, kecuali untuk logam yang ionnya memang berwarna (Cu, Ni, Co, Cr).

Tetapan pembentukan membandingkan konsentrasi kompleks MY dengan hasil kali konsentrasi kedua pereaksi bebas. Karena reaksinya 1 : 1, penyebutnya hanya memuat satu faktor ion logam bebas dan satu faktor Y⁴⁻. Seperti di Bab 4, tetapan termodinamika memakai aktivitas; di sini kita memakai tetapan konsentrasi pada medium tertentu, dengan konsentrasi dalam mol/L, dan logaritmanya mengacu pada nilai numerik terhadap acuan 1 mol/L.

$$\text{M}^{n+} + \text{Y}^{4-} \rightleftharpoons \text{MY}^{n-4} \qquad K_\text{f} = \frac{[\text{MY}^{n-4}]}{[\text{M}^{n+}][\text{Y}^{4-}]} \qquad \text{(11.1)}$$

**Membaca Tabel D.2 seperti ahli kimia anorganik.** Tetapan pembentukan bukan sekadar angka untuk dihafal; urutannya punya alasan. Untuk ion logam transisi bervalensi dua, kestabilan kompleks dengan hampir semua ligan mengikuti **deret Irving–Williams** (1953): Mn²⁺ < Fe²⁺ < Co²⁺ < Ni²⁺ < Cu²⁺ > Zn²⁺. Dua hal bekerja bersama. Jari-jari ion umumnya mengecil dari Mn ke Ni, sehingga tarikan elektrostatik ke ligan makin kuat. Selain itu, elektron d pada Fe²⁺ sampai Cu²⁺ mendapat tambahan energi stabilisasi dari medan ligan, yang nol untuk Mn²⁺ (d⁵ spin tinggi) dan Zn²⁺ (d¹⁰). Pada Cu²⁺, distorsi Jahn–Teller juga memengaruhi panjang dan kekuatan ikatan. Untuk logam golongan utama berlaku pertimbangan lain: makin kecil dan makin tinggi muatan ion, makin kuat ia **juga** terikat pada air, sehingga yang menentukan adalah selisih antara ikatan dengan ligan dan ikatan dengan air yang harus dilepas.

::: {.contoh}
**Contoh 11.5 · Mengapa Cu di puncak dan Ca di atas Mg?**

(a) Nyatakan log *K*f EDTA untuk Mn²⁺, Fe²⁺, Co²⁺, Ni²⁺, Cu²⁺, dan Zn²⁺ (Tabel D.2) sebagai Δ*G*° pembentukan pada 25 °C, dan periksa apakah urutannya mengikuti deret Irving–Williams. (b) Mg²⁺ (jari-jari 72 pm) lebih kecil daripada Ca²⁺ (100 pm), tetapi log *K*f MgY²⁻ (8,79) lebih kecil daripada CaY²⁻ (10,65). Berapa selisih Δ*G*°-nya, dan bagaimana kamu menjelaskannya?

**Perkiraan.** (a) Δ*G*° = −5,71 log *K* kJ/mol; log *K* 14–19 berarti −80 sampai −107 kJ/mol. (b) Selisih 1,9 satuan log ≈ 11 kJ/mol.

**Penyelesaian.** (a) Kita menaksir Δ*G*° dengan mengabaikan koreksi aktivitas pada data D.2. Hasil ini berlaku untuk perbandingan dalam model yang sama. Untuk Mn²⁺, misalnya, −5,708 × 13,89 = −79,3 kJ/mol. Dengan cara yang sama kita memperoleh Δ*G*° (kJ/mol): Mn **−79,3**; Fe **−81,6**; Co **−93,9**; Ni **−105,0**; Cu **−107,2**; Zn **−94,2**. Makin negatif Δ*G*°, makin besar tetapan pembentukannya. Urutan *K*f adalah Mn < Fe < Co < Ni < Cu > Zn. (b) Δ(Δ*G*°) = 5,71 × (10,65 − 8,79) = **10,6 kJ/mol** lebih menguntungkan untuk Ca²⁺.

**Memahami hasil.** (a) Penurunan tajam dari Cu ke Zn adalah tanda bahwa bukan hanya ukuran ion yang bekerja: Zn²⁺ hanya sedikit lebih besar daripada Cu²⁺, tetapi kehilangan seluruh stabilisasi medan ligan. Deret ini berguna secara praktis. Bila sebuah ligan baru diketahui mengikat Ni²⁺ kuat, Cu²⁺ patut diuji sebagai pengganggu. (b) Mg²⁺ yang kecil memegang enam molekul airnya jauh lebih erat daripada Ca²⁺, sehingga "harga" melepas air lebih mahal. Selain itu, rongga yang dibentuk enam atom donor EDTA lebih cocok untuk ion sebesar Ca²⁺. Selisih kecil ini, hanya 11 kJ/mol, adalah dasar trik magnesium (subbab 11.7) dan juga alasan EDTA mengikat kalsium dalam air sadah lebih dahulu daripada magnesium. Ligan yang dirancang dengan rongga lebih besar, seperti EGTA, memperbesar selisih itu (subbab 11.10).
:::

**Reagen.** EDTA sebagai asam bebas H₄Y sukar larut dalam air, sehingga yang dipakai adalah garam dinatrium dihidrat, Na₂H₂Y·2H₂O (*M* = 372,24 g/mol), yang tersedia dalam mutu baku primer. Kadar air kristal menentukan massa molarnya, sehingga perlakuan bahan harus mengikuti sertifikat baku. Dalam praktik, larutan EDTA sering tetap dibakukan terhadap CaCO₃ baku primer atau logam seng murni, karena air suling dan wadah kaca dapat melepas sedikit ion logam. Larutan EDTA sebaiknya disimpan dalam botol polietilena, bukan kaca, karena EDTA perlahan melarutkan ion logam dari kaca dan dengan itu menurunkan konsentrasi EDTA yang masih bebas.

::: {.contoh}
**Contoh 11.6 · Membuat dan membakukan EDTA 0,01 M**

(a) Berapa gram Na₂H₂Y·2H₂O diperlukan untuk 1,000 L larutan 0,01000 M? (b) Sebanyak 0,1001 g CaCO₃ baku primer dilarutkan dalam HCl encer dan diencerkan menjadi 100,0 mL. Alikuot 25,00 mL, pada pH 10, memerlukan 24,85 mL larutan EDTA. Hitung konsentrasi EDTA.

**Perkiraan.** (a) 0,01 mol × 372 g/mol ≈ 3,72 g. (b) 0,1 g CaCO₃ ≈ 1,00 mmol dalam 100 mL; seperempatnya 0,25 mmol dalam 25 mL titran, sekitar 0,010 M.

**Penyelesaian.** (a) Untuk 1,000 L kita perlu 0,01000 mol garam dihidrat. Massanya 0,01000 mol × 372,24 g/mol = **3,722 g**. (b) Seluruh 100,1 mg CaCO₃ menghasilkan 100,1 mg ÷ 100,09 mg/mmol = 1,0001 mmol Ca²⁺. Alikuot memuat 25,00/100,0 bagian, yaitu 0,25002 mmol. Karena satu mol Ca²⁺ mengikat satu mol EDTA, konsentrasi titran adalah 0,25002 mmol ÷ 24,85 mL = **0,01006 M**.

**Memahami hasil.** Volume titran sedikit lebih kecil daripada perkiraan 25 mL, sesuai dengan konsentrasi hasil pembakuan yang 0,6 % lebih tinggi daripada sasaran. Penyebabnya bukan ion logam dari kaca, karena Ca²⁺ atau Mg²⁺ yang sudah mengikat EDTA dalam botol justru menurunkan konsentrasi efektifnya. Satu hasil ini belum menunjukkan penyebab selisih yang sebenarnya. Kita dapat memeriksa volume pengenceran, blangko dan keterulangan titik akhir sebelum memakai hasil pembakuan.
:::

**Proton yang dilepaskan.** Larutan Na₂H₂Y bersifat agak asam (pH sekitar ½(p*K*a₄ + p*K*a₅) = 4,4), dan setiap ion logam yang terikat melepaskan proton yang tadinya terikat pada EDTA:

$$\text{M}^{2+} + \text{H}_2\text{Y}^{2-} \longrightarrow \text{MY}^{2-} + 2\,\text{H}^+$$

Setiap mol logam melepaskan dua mol H⁺. Inilah pengamatan Schwarzenbach yang membuka jalan bagi titrasi EDTA, dan sekaligus alasan titrasi EDTA umumnya memerlukan bufer yang berkapasitas cukup. Bufer yang terlalu sedikit akan "habis" di tengah titrasi, pH turun, *K*′f turun, dan lompatan kurva menyusut tepat ketika kita memerlukannya.

::: {.contoh}
**Contoh 11.7 · Berapa banyak bufer amonia?**

Sebanyak 50,00 mL Ca²⁺ 0,0100 M dititrasi dengan Na₂H₂Y 0,0200 M. Sebelumnya ditambahkan bufer pH 10,00 yang berisi NH₃ 1,00 M dan NH₄Cl 0,175 M (p*K*a NH₄⁺ 9,24). Hitung pH di titik ekuivalen bila bufer yang ditambahkan 2,0 mL dan 10,0 mL, dan hitung log *K*′f CaY²⁻ dan MgY²⁻ pada pH itu.

**Perkiraan.** Ketika 0,500 mmol Ca²⁺ membentuk kompleks dengan H₂Y²⁻, setiap ion H₂Y²⁻ melepaskan dua proton, sehingga bufer perlu menetralkan 1,0 mmol H⁺. Dalam 2,0 mL bufer hanya ada 2 mmol NH₃, sehingga separuhnya akan berubah menjadi NH₄⁺. Perbandingan NH₃/NH₄⁺ pun turun dari 5,7 menjadi sekitar 0,7 dan pH turun hampir satu satuan. Dalam 10 mL bufer tersedia 10 mmol NH₃, sehingga bagian yang terpakai jauh lebih kecil dan pH diperkirakan hanya turun sekitar 0,25 satuan.

**Penyelesaian.** Dalam model bufer ini 0,500 mmol Ca²⁺ mengikat 0,500 mmol H₂Y²⁻. Setiap mmol H⁺ yang dilepas mengubah satu mmol NH₃ menjadi NH₄⁺. Karena keduanya menempati volume yang sama, perbandingan jumlahnya dapat langsung dipakai pada persamaan Henderson–Hasselbalch (Bab 5). Untuk menghitung log *K*′f, kita tambahkan log fraksi Y⁴⁻ dari Contoh 11.4 ke log *K*f. Alasannya kita bahas di subbab 11.4.

Dalam 2,0 mL bufer mula-mula terdapat 2,00 mmol NH₃ dan 0,35 mmol NH₄⁺. Sesudah bufer menetralkan 1,00 mmol H⁺, jumlah NH₃ berkurang menjadi 1,00 mmol dan jumlah NH₄⁺ bertambah menjadi 1,35 mmol. Dengan demikian, pH = 9,24 + log (1,00/1,35) = **9,11**. Pada pH ini, log αY⁴⁻ = −1,28 sehingga log *K*′CaY = **9,37** dan log *K*′MgY = **7,51**.

Jika kita memakai 10,0 mL bufer, jumlah proton yang harus dinetralkan tetap sama. Sesudah reaksi, masih ada 9,00 mmol NH₃ bersama 2,75 mmol NH₄⁺. Perbandingan keduanya memberi pH = **9,75**. Pada pH ini kita memperoleh log *K*′CaY = **9,94** dan log *K*′MgY = **8,08**.

**Memahami hasil.** Untuk kalsium, kedua jumlah bufer masih memberi tetapan yang cukup. Untuk magnesium, 2 mL bufer menurunkan log *K*′ ke 7,5, hampir empat kali lebih kecil daripada dengan 10 mL bufer dan di bawah syarat titrasi tajam (subbab 11.4), sehingga perubahan warna EBT dapat mencakup rentang volume yang lebih lebar. Aturan praktisnya: jumlah basa bufer harus beberapa kali lebih besar daripada dua kali jumlah logam yang dititrasi. Bila larutan sampel asam (misalnya sampel yang dilarutkan dalam HCl), asam itu juga harus dinetralkan lebih dahulu; kalau tidak, sebagian besar bufer sudah habis sebelum titrasi dimulai.
:::

::: {.kuis}
**Kuis cepat 11.3**

(a) Spesies EDTA apa yang dominan pada pH 3, pH 8, dan pH 12? (b) Mengapa ion logam bermuatan +1 seperti Na⁺ dan Ag⁺ sulit dititrasi dengan EDTA menurut patokan log *K*′f ≥ 8?
:::

## 11.4 Fraksi αY⁴⁻ dan tetapan pembentukan bersyarat

Bayangkan kita membagi larutan kalsium ke dalam dua labu dengan porsi yang sama, lalu menambahkan EDTA ke masing-masing labu sehingga setiap labu mengandung 1,00 mmol Ca dan 1,00 mmol EDTA dalam 100,0 mL. Labu pertama dibufer pada pH 10,00 dan labu kedua pada pH 5,00. Di kedua labu jumlah EDTA tepat menurut perbandingan 1 : 1. Namun, jika kita dapat mengukur Ca²⁺ bebas, pembacaannya akan sangat berbeda.

Untuk menelusuri pengaruh pH saja, kita pertahankan suhu dan medium acuan yang sama serta menganggap bufer tidak mengikat logam. Jika hidrolisis, pengendapan, logam pengganggu dan kompleks lain dapat diabaikan, satu-satunya reaksi samping yang perlu kita perhitungkan adalah protonasi EDTA.

Di setiap labu, konsentrasi analitik EDTA sebesar 0,0100 M terbagi menjadi [CaY²⁻] dan **EDTA bebas total**, [Y′]. Tanda aksen mengingatkan kita untuk menjumlahkan semua bentuk EDTA yang belum mengikat logam.

$$[\text{Y}'] = [\text{H}_6\text{Y}^{2+}] + [\text{H}_5\text{Y}^+] + \cdots + [\text{HY}^{3-}] + [\text{Y}^{4-}], \qquad [\text{Y}^{4-}] = \alpha_{\text{Y}^{4-}}[\text{Y}']$$

Pembagian [Y⁴⁻] dengan [Y′] memberi fraksi αY⁴⁻ yang kita hitung pada Contoh 11.4. Fraksi ini hanya bergantung pada pH: jika [Y′] tinggal sepersepuluh konsentrasi semula pada pH tetap, [Y⁴⁻] juga tinggal sepersepuluhnya. Kita dapat memakai [Y′] dalam neraca massa dengan mengganti [Y⁴⁻] pada persamaan (11.1) dan mengalikan kedua ruas dengan αY⁴⁻. Muatan M dan MY kita singkat agar hubungan antarbesaran terlihat.

$$K_\text{f} = \frac{[\text{MY}]}{[\text{M}]\,\alpha_{\text{Y}^{4-}}[\text{Y}']} \quad\Longrightarrow\quad K'_\text{f} = \alpha_{\text{Y}^{4-}}K_\text{f} = \frac{[\text{MY}]}{[\text{M}][\text{Y}']} \qquad \text{(11.2)}$$

*K*′f disebut **tetapan pembentukan bersyarat** (*conditional*): tetap pada satu pH, dan berubah bila pH berubah. Gunanya sangat praktis. Dalam bufer, [Y′] adalah besaran yang dapat kita hitung dari neraca massa (EDTA yang ditambahkan dikurangi yang terikat), sehingga dengan *K*′f titrasi EDTA dihitung persis seperti reaksi 1 : 1 sederhana, tanpa memikirkan tujuh spesies EDTA satu per satu.

| pH | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| log αY⁴⁻ | −13,59 | −10,69 | −8,52 | −6,53 | −4,74 | −3,43 | −2,38 | −1,39 | −0,52 | −0,09 | −0,01 | 0,00 |

Di bawah pH 10, log αY⁴⁻ turun sekitar satu satuan per satuan pH (karena satu proton menempel pada N), lalu sekitar dua satuan per satuan pH di bawah pH 6 (proton kedua), dan seterusnya makin curam. Karena itu, dampak penurunan satu satuan pH bergantung pada pH awal: dari pH 10 ke 9, *K*′ turun sekitar 7 kali, sedangkan dari pH 5 ke 4 turun hampir 100 kali.

::: {.contoh}
**Contoh 11.8 · Ca²⁺ pada pH 10 dan pH 5**

Kembali ke kedua labu di awal subbab. Hitung *K*′f CaY²⁻ dan persentase kalsium bebas di setiap labu setelah tercapai kesetimbangan.

**Perkiraan.** Pada pH 10, log *K*′ ≈ 10,65 − 0,5 ≈ 10,1. Pada pH 5, log *K*′ ≈ 10,65 − 6,5 ≈ 4,1. Jadi tetapan bersyarat turun sekitar sejuta kali. Kita menduga jauh lebih banyak Ca²⁺ tersisa pada pH 5.

**Penyelesaian.** Tetapan pembentukan CaY²⁻ mengacu pada Y⁴⁻, sedangkan dalam kedua labu kita mengetahui jumlah seluruh bentuk EDTA yang ditambahkan. Untuk memakai konsentrasi EDTA bebas total, kita kalikan tetapan pembentukan dengan fraksi EDTA bebas yang berupa Y⁴⁻. Dalam bentuk logaritma, perkalian itu menjadi penjumlahan, yaitu log *K*′f = 10,65 + log αY⁴⁻. Nilai αY⁴⁻ kita ambil sesuai dengan pH masing-masing labu.

- pH 10,00: log *K*′f = 10,65 − 0,52 = **10,13** (*K*′f = 1,3 × 10¹⁰).
- pH 5,00: log *K*′f = 10,65 − 6,53 = **4,12**.

Kedua labu mempunyai konsentrasi analitik kalsium dan EDTA yang sama, *C* = 0,0100 M. Setiap ion CaY²⁻ menyumbang satu Ca dan satu EDTA. Jika kita mengurangkan [CaY²⁻] dari kedua konsentrasi analitik, sisanya pun sama. Jadi [Ca²⁺] = [Y′] = *x* dan [CaY²⁻] = *C* − *x*. Persamaan (11.2) memberi

$$K'_\text{f}=\frac{C-x}{x^2},\qquad K'_\text{f}x^2+x-C=0,\qquad x=\frac{2C}{1+\sqrt{1+4K'_\text{f}C}}.$$

Kita pakai akar positif karena konsentrasi tidak mungkin negatif. Dengan fraksi sebelum pembulatan, pada pH 10,00 kita memperoleh *x* = 8,65 × 10⁻⁷ M. Persentase kalsium bebas adalah 100*x*/*C* = **0,00865 %**. Pada pH 5,00, *x* = 8,37 × 10⁻⁴ M atau **8,37 %**. Di labu kedua, konsentrasi kompleks masih 0,00916 M. Bila ditambah dengan konsentrasi kalsium bebas, hasilnya kembali ke 0,0100 M dalam batas pembulatan.

**Memahami hasil.** Kedua labu sudah menerima EDTA dalam jumlah stoikiometris. Pada pH 5 masih ada hampir seribu kali lebih banyak Ca²⁺ bebas daripada pada pH 10, dan lebih dari 8 % kalsium belum terikat walaupun EDTA sudah cukup. Di sekitar titik ekuivalen pada pH 10, sedikit tambahan EDTA sudah cukup untuk menurunkan [Ca²⁺] beberapa kali lipat. Pada pH 5, tambahan yang sama hanya mengikat sebagian kecil Ca²⁺ yang tersisa. Akibatnya perubahan warna indikator yang merespons Ca²⁺ dapat tersebar sepanjang rentang volume yang lebih lebar. Di subbab 11.5 kita akan melihat perbedaan ini pada kemiringan kurva.
:::

Berapa besar *K*′f yang cukup? Dengan alasan yang sama seperti titrasi asam–basa dan pengendapan (subbab 8.3), untuk titrasi dengan galat sekitar 0,1 % dan konsentrasi sekitar 0,01 M diperlukan **log *K*′f ≳ 8**. Dari syarat ini kita dapat menghitung **pH minimum** untuk setiap logam.

**Dari mana angka 8? Galat titrasi menurut Ringbom.** Misalkan titik akhir jatuh pada pM yang berbeda Δ*p*M = pM(titik akhir) − pM(titik ekuivalen) dari titik ekuivalen. Tanpa ligan bantu, [M′] = [M]. Di titik ekuivalen, jika sebagian besar logam terikat, [M′] = [Y′] ≈ √(*C*/*K*′), dengan *C* konsentrasi formal MY di titik ekuivalen. Kita abaikan perubahan volume yang kecil antara titik ekuivalen dan titik akhir. Di titik akhir, [M′] = [M′]ek·10^−Δ*p*M^ dan, karena [MY] praktis tetap, [Y′] = [M′]ek·10^Δ*p*M^. Galat relatif *E*t, dalam bentuk pecahan, adalah kelebihan EDTA bebas dikurangi logam yang belum terikat, dibagi *C*:

$$E_t = \frac{10^{\Delta p\text{M}} - 10^{-\Delta p\text{M}}}{\sqrt{K'_\text{f}\,C}} \qquad \text{(11.3)}$$

Untuk menilai ketajaman kurva, misalkan titik akhir berada dalam rentang Δ*p*M = ±0,2 terhadap titik ekuivalen. Ini asumsi latihan. Indikator yang tidak sesuai dapat memberi selisih jauh lebih besar. Supaya galatnya tidak lebih dari 0,1 %, √(*K*′*C*) harus paling sedikit (10^0,2^ − 10^−0,2^)/0,001 = 954. Kuadratnya sekitar 9,10 × 10⁵, dengan logaritma 5,96. Kita bulatkan ke atas dan memakai patokan berikut secara konsisten.

$$\log\left(K'_\text{f}\,C\right) \geq 6 \qquad \text{(11.4)}$$

Pada *C* sekitar 0,01 M, syarat ini menjadi log *K*′ ≳ 8, angka yang kita pakai. Bentuk (11.4) lebih lengkap karena menunjukkan bahwa larutan yang lebih encer memerlukan tetapan yang lebih besar: setiap pengenceran sepuluh kali menaikkan syarat log *K*′ satu satuan.

::: {.contoh}
**Contoh 11.9 · pH minimum kalsium bergantung pada konsentrasi**

(a) Dengan syarat (11.4), hitung pH minimum titrasi kalsium bila konsentrasi CaY²⁻ di titik ekuivalen 5,0 × 10⁻³ M dan bila 1,0 × 10⁻⁴ M (misalnya air hujan atau air yang sangat lunak). (b) Untuk *C* = 5,0 × 10⁻³ M, hitung galat titrasi pada pH 8,0 dan pH 10,0 bila titik akhir terlambat Δ*p*M = +0,5.

**Perkiraan.** (a) *C* = 5 × 10⁻³: log *K*′ ≥ 6 + 2,3 = 8,3, dan log *K*f Ca 10,65, jadi log αY⁴⁻ ≥ −2,35: sekitar pH 8. *C* = 10⁻⁴: log *K*′ ≥ 10, log αY⁴⁻ ≥ −0,65: sekitar pH 10. (b) 10^0,5^ − 10^−0,5^ ≈ 2,8; di pH 10, √(10¹⁰·¹³ × 0,005) ≈ 8000, galat ≈ 0,035 %.

**Penyelesaian.** (a) *C* = 5,0 × 10⁻³ M: log *K*′ ≥ 6 − log (0,0050) = 8,301. Kita cari log αY⁴⁻ = 8,301 − 10,65 = −2,349. Pada pH 8,00 nilainya −2,378, jadi pH harus sedikit dinaikkan. Dengan rumus Contoh 11.4, batasnya sekitar **8,03**. Untuk *C* = 1,0 × 10⁻⁴ M, log *K*′ ≥ 10,00, sehingga log αY⁴⁻ ≥ −0,65 dan batas pH sekitar **9,83**. (b) pH 8,0 (log *K*′ = 8,27): *E*t = 2,846/√(10⁸·²⁷ × 0,005) = **+0,29 %**. pH 10,0 (log *K*′ = 10,13): *E*t = **+0,035 %**.

**Memahami hasil.** Menurunkan konsentrasi lima puluh kali menaikkan pH minimum hampir dua satuan (dari 8,03 ke 9,83). Untuk air yang sangat lunak, alikuot lebih besar membantu memperbesar volume titran yang terbaca. Titran lebih encer juga memperbesar volume bacaan, tetapi sekaligus memperkecil *C* di titik ekuivalen. Periksa kembali syarat (11.4) setelah memilih titran. Persamaan (11.3) juga menjelaskan mengapa titik akhir yang terlambat 0,5 satuan pM hampir tidak berarti pada pH 10, tetapi mulai terasa pada pH 8: galat titrasi berbanding terbalik dengan √(*K*′*C*), jadi setiap satuan log *K*′ yang hilang memperbesar galat sekitar tiga kali.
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
| Ba²⁺ | 7,88 | — | 3,14 | 7,36 | tidak tercapai (7,88 pada pH 13) |

Ada tiga pelajaran dari tabel ini. Pertama, ion dengan *K*f besar seperti Fe³⁺, Bi³⁺ dan Th⁴⁺ dapat dititrasi dalam larutan asam, pH 1–2, ketika hampir semua logam lain belum bereaksi; ini dasar titrasi selektif di subbab 11.9. Kedua, logam alkali tanah memerlukan larutan basa: Ca dari pH sekitar 8, Mg dari pH sekitar 10. Ketiga, tabel ini hanya memperhitungkan persaingan dengan proton. Di larutan basa muncul persaingan sebaliknya: ion logam diambil OH⁻ dan mengendap sebagai hidroksida (Fe(OH)₃, Al(OH)₃, Zn(OH)₂, bahkan Mg(OH)₂ bila [Mg²⁺][OH⁻]² melampaui *K*sp). Batas atas pH inilah yang membuat kita memerlukan ligan bantu (subbab 11.6). Barium bahkan tidak mencapai log *K*′ = 8 pada pH berapa pun, sehingga titrasinya memerlukan larutan yang lebih pekat atau cara lain.
:::

![Gambar 11.2 Potongan dengan garis log K′ = 8 memberi batas perkiraan bila hanya protonasi EDTA yang bersaing. Kurva Zn dan Al hampir berimpit. Panel kanan menunjukkan perubahan fraksi EDTA aktif.](fig/logk-ph.png)

::: {.ilmuwan}
**Jejak ilmuwan · Ringbom dan "tetapan yang tidak tetap"**

Anders Ringbom, ahli kimia analitik dari Åbo Akademi di Turku, Finlandia, membahas kesulitan yang baru saja kita jumpai. Tetapan pembentukan yang sama dapat memberi hasil titrasi yang sangat berbeda ketika kondisi larutan berubah. Pada 1958 ia menulis artikel di *Journal of Chemical Education* dengan judul yang jenaka, "The analyst and the inconstant constants". Usulnya sederhana: kumpulkan semua reaksi samping analit dan titran ke dalam **koefisien reaksi samping** α (untuk proton, ligan bantu, hidroksida), lalu gabungkan dengan tetapan termodinamika menjadi tetapan bersyarat yang berlaku pada kondisi percobaan. Bukunya *Complexation in Analytical Chemistry* (1963) menjadikan cara ini bahasa baku kimia analitik.

*Pelajaran untuk kita:* Ringbom tidak menemukan kesetimbangan baru. Ia menemukan cara **menyusun** kesetimbangan yang sudah dikenal sehingga pertanyaan analitik dapat dijawab dengan satu angka. Setiap kali kamu menulis *K*′ = α*K*, kamu menerapkan gagasan itu. Periksa definisi α saat membaca sumber lain. Di buku ini α adalah fraksi antara nol dan satu. Jika koefisien didefinisikan sebagai kebalikannya, tetapan harus dibagi dengan koefisien tersebut.
:::

::: {.kuis}
**Kuis cepat 11.4**

(a) Hitung log *K*′f MgY²⁻ pada pH 9 dan pH 10. Pada pH mana magnesium dapat dititrasi? (b) Mengapa log αY⁴⁻ turun sekitar satu satuan per satuan pH antara pH 7 dan 10, tetapi lebih curam di bawah pH 6?
:::
