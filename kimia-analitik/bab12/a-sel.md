# Bab 12 Sel Elektrokimia dan Potensial Elektrode

Setetes indikator yang kita tambahkan ke dalam sari lemon seharusnya memberi warna tertentu. Sekarang bayangkan warna itu memudar karena indikator bereaksi dengan bahan pengawet. Jika kita menambahkan lebih banyak indikator, warna mungkin tampak lagi untuk sementara, tetapi kita tetap belum tahu berapa pH sari lemon itu.

Kesulitan semacam ini dihadapi Glenn Joseph, kimiawan yang bekerja untuk para petani jeruk di California. Sari lemon diolah menjadi pektin dan asam sitrat, dan belerang dioksida (SO₂) yang ditambahkan untuk mengawetkannya mengganggu indikator warna. Elektrode hidrogen yang biasa dipakai untuk mengukur keasaman juga tidak cocok, karena SO₂ dapat bereaksi di permukaan platina dan mengacaukan potensialnya.

Pada 1934 Joseph meminta bantuan Arnold Beckman, yang ketika itu mengajar di California Institute of Technology. Elektrode kaca sudah dikenal: bila ujung kaca dicelupkan ke dalam larutan, beda potensial yang terukur terhadap elektrode pembanding berubah mengikuti pH. Kesulitannya muncul saat alat ukur dihubungkan. Hambatan listrik kaca begitu besar sehingga arus kecil yang ditarik alat pun dapat mengubah tegangan yang hendak dibaca.

Beckman memakai penguat tabung hampa yang hanya mengambil arus sangat kecil dari elektrode. Alat yang mula-mula ia sebut *acidimeter* itu kemudian berkembang menjadi pH meter komersial. Di laboratorium sekarang, kita tinggal mencelupkan elektrode dan membaca pH pada layar. Di antara kedua langkah itu, alat sebenarnya mengukur tegangan lalu mengubahnya menjadi pH berdasarkan hasil kalibrasi. Bab ini menjelaskan apa yang terjadi di antara kedua langkah itu.

Kita akan menelusuri hubungan antara reaksi kimia dan tegangan mulai dari sel yang perubahan kimianya dapat kita lihat: seng berangsur larut pada satu elektrode dan tembaga mengendap pada elektrode lain. Dengan mengikuti elektron yang dilepas dan diterima di kedua tempat itu (subbab 12.1–12.3), kita dapat menjelaskan mengapa mengubah komposisi larutan turut mengubah tegangan sel (subbab 12.4–12.6). Bekal ini akan kita pakai untuk memahami elektrode pembanding, pH meter, dan elektrode selektif ion (subbab 12.7–12.9).

Bayangkan kita menghubungkan sebuah voltmeter ke sel seng–tembaga. Walaupun arus yang melewati alat ukur sangat kecil, layar voltmeter tetap menunjukkan beda potensial. Justru keadaan inilah yang kita usahakan dalam **potensiometri**: makin sedikit muatan yang mengalir selama pengukuran, makin kecil pula perubahan komposisi larutan akibat pengukuran itu sendiri.

Untuk memahami mengapa tegangan masih terbaca, perhatikan dahulu permukaan seng. Di sana atom Zn dapat melepaskan elektron dan masuk ke larutan sebagai Zn²⁺, dan sebaliknya ion Zn²⁺ dapat menerima elektron dan kembali menjadi logam. Ketika kedua proses berlangsung sama cepat, jumlah seng yang larut secara bersih menjadi nol. Kesetimbangan serupa dapat tercapai pada permukaan tembaga.

Masing-masing elektrode kini setimbang dengan larutan di dekatnya. Namun, pasangan Zn²⁺/Zn dan Cu²⁺/Cu dapat memiliki potensial yang berbeda karena jenis zat dan keadaan kimia di kedua sisi sel berbeda. Selama rangkaian luar hampir tidak melewatkan elektron, reaksi yang menghubungkan kedua sisi itu praktis tidak berjalan, meskipun masih ada kecenderungan bagi seng untuk mereduksi Cu²⁺.

Di sinilah kita perlu membedakan **kesetimbangan pada setiap permukaan elektrode** dari **kesetimbangan reaksi sel secara keseluruhan**. Pada keadaan pertama, voltmeter masih dapat menunjukkan tegangan. Barulah ketika reaksi sel secara keseluruhan mencapai kesetimbangan, misalnya setelah baterai "habis", dorongan bersih bagi reaksi itu menghilang dan tegangan reversibel sel menjadi nol.

Pada dua metode di akhir bab, kita justru memanfaatkan perubahan yang terjadi ketika arus mengalir. Jika ion Cu²⁺ menerima elektron dan mengendap sebagai tembaga, kita dapat menentukan jumlah tembaga dengan menimbang logam yang terbentuk (**elektrogravimetri**, subbab 12.10) atau dengan mengukur muatan yang diperlukan untuk membentuknya (**kulometri**, subbab 12.11). Kedua cara ini akan lebih mudah dibandingkan setelah kita memahami hubungan antara jumlah ion yang bereaksi dan jumlah elektron yang berpindah.

Kecuali bila disebutkan sumbernya, data percobaan dalam contoh dan latihan merupakan ilustrasi. Potensial dinyatakan terhadap elektrode hidrogen baku pada 25 °C kecuali jika dinyatakan lain.

::: {.kuis}
**Pertanyaan pembuka**

1. Pada sel galvani, elektron mengalir di kawat dari anode ke katode. Apa yang membawa muatan di dalam larutan, dan mengapa sel memerlukan jembatan garam?
2. Potensial elektrode hidrogen baku ditetapkan nol. Apakah ini berarti potensial elektrode yang lain dapat diukur secara mutlak?
3. Jika hasil bagi reaksi berubah sepuluh kali pada 25 °C, mengapa besar perubahan potensial bergantung pada jumlah elektron dalam reaksi?
4. Potensial baku Fe³⁺/Fe²⁺ adalah 0,771 V, tetapi dalam HCl 1 M terukur 0,70 V dan dalam asam fosfat 0,44 V. Apa yang berubah?
5. Mengapa dua bufer dipakai untuk kalibrasi, dan apakah layar yang menampilkan tiga angka desimal menjamin ketelitian sampai 0,001 satuan pH?
6. Elektrogravimetri tembaga dikerjakan dengan mengatur potensial katode, bukan tegangan sel. Mengapa?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. menuliskan dan menyetarakan setengah reaksi dan reaksi redoks;
2. menjelaskan sel galvani dan sel elektrolisis, notasi sel, dan hubungan *E* dengan Δ*G*;
3. memakai potensial elektrode baku dan menggabungkan setengah reaksi;
4. memakai persamaan Nernst untuk setengah reaksi dan sel, termasuk pengaruh pH;
5. menjelaskan dan memakai potensial formal, serta hubungannya dengan aktivitas, kompleks, dan endapan;
6. menghitung tetapan kesetimbangan dari potensial baku dan menilai kelengkapan reaksi redoks;
7. menjelaskan elektrode pembanding dan indikator serta mengubah potensial antara skala;
8. menjelaskan cara kerja elektrode kaca, mengalibrasi pH meter, dan menilai galatnya;
9. memakai elektrode selektif ion, kurva kalibrasi, adisi standar, dan koefisien selektivitas;
10. merancang pemisahan elektrogravimetri dan menghitung hasil kulometri dengan hukum Faraday.
:::

::: {.mat}
**Prasyarat**

Kamu perlu dapat menentukan bilangan oksidasi dan menyetarakan reaksi redoks. Dari bab sebelumnya kita memakai hubungan Δ*G*° = −*RT* ln *K* dan aktivitas (subbab 4.2 dan 4.13), pH dan bufer (Bab 5), kurva titrasi pengendapan dan pAg (Bab 10), serta kompleks dan koefisien α (Bab 11). Potensial baku dan formal diambil dari Lampiran E pada 25 °C, dengan *F* = 96 485 C/mol dan *R* = 8,314 J/(mol·K). Pada 25 °C, (*RT* ln 10)/*F* = 0,05916 V.
:::

::: {.strategi}
**Jalur baca · 12.2, 12.4, 12.8**

Ketika elektrode kaca dicelupkan ke dalam larutan, alat ukur menerima sinyal listrik, sedangkan angka yang muncul di layar menyatakan pH. Untuk memahami hubungan keduanya, kita mulai dengan membedakan aliran elektron pada rangkaian luar dan perpindahan ion dalam larutan di subbab 12.2. Di subbab 12.4 persamaan Nernst menunjukkan bagaimana perubahan aktivitas zat memengaruhi potensial elektrode. Kita kembali ke pH meter di subbab 12.8 untuk melihat peran membran kaca dan larutan penyangga acuan dalam pengukuran itu.

**Cek setelah contoh.** Jika arah reaksi sel dibalik, tanda potensial sel ikut berbalik. Jika semua koefisien reaksi hanya digandakan, potensial tetap karena jumlah elektron dan perubahan energi bebas sama-sama menjadi dua kali semula.
:::

## 12.1 Reaksi redoks dan setengah reaksi

Ketika sepotong seng dicelupkan ke dalam larutan tembaga(II) sulfat, lapisan kemerahan muncul pada seng, dan bila reaksi berlangsung cukup lama warna biru larutan berkurang. Kedua pengamatan itu berkaitan. Ion Cu²⁺ yang memberi warna biru pada larutan menerima dua elektron dan menjadi tembaga logam. Elektronnya berasal dari atom Zn yang berubah menjadi Zn²⁺ dan masuk ke larutan.

Kita dapat mencatat perubahan pada seng sebagai Zn → Zn²⁺ + 2e⁻ dan perubahan pada tembaga sebagai Cu²⁺ + 2e⁻ → Cu. Masing-masing catatan disebut **setengah reaksi**. Ketika keduanya dijumlahkan, dua elektron yang dilepaskan seng tepat sama dengan dua elektron yang diterima ion tembaga.

Pada **reaksi redoks**, zat yang melepaskan elektron mengalami **oksidasi**. Seng disebut **reduktor** karena elektron yang dilepaskannya memungkinkan Cu²⁺ mengalami **reduksi**. Sebaliknya, Cu²⁺ disebut **oksidator** karena penerimaan elektron oleh Cu²⁺ memungkinkan seng teroksidasi. Perhatikan bahwa nama peran berkebalikan dengan perubahan yang dialami zat itu sendiri: reduktor teroksidasi, oksidator tereduksi.

Kita juga dapat memisahkan kedua proses itu. Misalnya, Fe²⁺ dapat melepaskan elektron pada permukaan platina dalam satu gelas, sedangkan Ce⁴⁺ menerimanya pada permukaan platina dalam gelas lain. Jika tersedia kawat penghubung dan jalur perpindahan ion di antara larutan, elektron berpindah lewat kawat dan kita dapat mengukur arusnya. Fungsi kedua jalur itu kita periksa di subbab 12.2.

Agar potensial berbagai pasangan dapat dibandingkan, Lampiran E menuliskan setiap setengah reaksi dalam arah **reduksi**, dengan elektron di kiri. Tanda ⇌ mengingatkan kita bahwa arah yang terjadi dalam suatu sel bergantung pada pasangan dan kondisi larutannya. Perhatikan dua baris yang kita perlukan untuk titrasi besi(II) dengan permanganat dalam asam.

$$\text{MnO}_4^- + 8\,\text{H}^+ + 5e^- \rightleftharpoons \text{Mn}^{2+} + 4\,\text{H}_2\text{O}$$

$$\text{Fe}^{3+} + e^- \rightleftharpoons \text{Fe}^{2+}$$

::: {.contoh}
**Contoh 12.1 · Menyetarakan reaksi permanganat dengan besi(II)**

Tuliskan reaksi lengkap permanganat dengan Fe²⁺ dalam asam, lalu periksa neraca muatannya.

**Perkiraan.** Dalam MnO₄⁻, empat atom O menyumbang bilangan oksidasi total −8. Agar muatan ion −1, bilangan oksidasi Mn harus +7, sehingga perubahan menjadi Mn²⁺ memerlukan lima elektron. Setiap Fe²⁺ yang menjadi Fe³⁺ hanya melepas satu elektron, sehingga kita memperkirakan lima Fe²⁺ diperlukan untuk satu MnO₄⁻.

**Penyelesaian.** Di dalam sampel tersedia Fe²⁺. Agar Fe²⁺ muncul di ruas pereaksi, kita balik setengah reaksi besi yang tercantum di atas, lalu kalikan semua koefisiennya dengan lima: 5Fe²⁺ → 5Fe³⁺ + 5e⁻. Lima elektron ini tepat memenuhi kebutuhan permanganat, sehingga ketika kedua setengah reaksi dijumlahkan, elektron hilang dari persamaan keseluruhan.

$$\text{MnO}_4^- + 5\,\text{Fe}^{2+} + 8\,\text{H}^+ \longrightarrow \text{Mn}^{2+} + 5\,\text{Fe}^{3+} + 4\,\text{H}_2\text{O}$$

Di ruas kiri, satu permanganat, lima ion besi(II) dan delapan proton menyumbang muatan −1 + 5 × 2 + 8 = +17. Di ruas kanan, Mn²⁺ dan lima Fe³⁺ menyumbang +2 + 5 × 3 = +17. Empat molekul air juga menampung tepat empat atom O dan delapan atom H dari ruas kiri.

**Memahami hasil.** Delapan proton dikonsumsi untuk setiap permanganat, sehingga reaksi ini memerlukan asam yang cukup dan, seperti akan kita lihat di subbab 12.4, potensialnya sangat bergantung pada pH. Perbandingan 1 : 5 adalah dasar perhitungan titrasi permanganometri di Bab 13.
:::

**Menyusun setengah reaksi dari rumus zat.** Kita tadi memakai delapan H⁺ dan empat H₂O yang sudah tercantum dalam tabel. Untuk menemukan sendiri kedua koefisien itu, mulailah dengan MnO₄⁻ → Mn²⁺, yang jumlah atom Mn-nya sudah sama. Keempat atom O di kiri memerlukan empat H₂O di kanan. Kini ada delapan atom H di kanan, sehingga kita tambahkan delapan H⁺ di kiri. Muatan kiri menjadi +7 dan muatan kanan +2, sehingga menambahkan lima elektron di kiri menyamakan muatan kedua ruas. Jumlah elektron ini sesuai dengan dugaan dari bilangan oksidasi, dan kecocokan itu menjadi cek yang berguna.

Urutan ini juga berlaku bila ada lebih dari satu atom pusat. Setarakan dahulu atom selain O dan H. Sesudah O, H, dan muatan setara pada masing-masing setengah reaksi, samakan jumlah elektron lalu jumlahkan kedua reaksi.

Dalam larutan **basa**, kita dapat memakai H⁺ sebagai langkah sementara di atas kertas. Setelah itu, untuk setiap H⁺ yang tersisa tambahkan satu OH⁻ pada kedua ruas, gabungkan H⁺ dan OH⁻ menjadi air, lalu kurangkan air yang muncul di kedua ruas. Produk reaksi harus sesuai dengan medium yang dinyatakan dalam soal.

::: {.contoh}
**Contoh 12.2 · Reaksi dalam basa dan reaksi alat uji napas**

(a) Setarakan oksidasi sianida oleh permanganat dalam larutan basa, yang menghasilkan MnO₂ dan sianat (CNO⁻). (b) Setarakan oksidasi etanol menjadi asam asetat oleh dikromat dalam asam, reaksi yang dipakai pada sebagian alat uji napas generasi awal. (c) Sebanyak 5,00 mL anggur didistilasi dan distilatnya diencerkan menjadi 500,0 mL. Alikuot 10,00 mL dipanaskan dengan 25,00 mL K₂Cr₂O₇ 0,01667 M dalam H₂SO₄, lalu sisa dikromat dititrasi dengan Fe²⁺ 0,1000 M sampai 16,85 mL. Hitung kadar etanol dalam % v/v (massa jenis etanol 0,789 g/mL).

**Rencana.** Untuk bagian (a) dan (b) kita cari banyaknya elektron yang dipindahkan setiap pereaksi. Di bagian (c), Fe²⁺ hanya mengukur dikromat yang tersisa, jadi jumlah itu harus dikurangkan dari dikromat awal sebelum kita memakai perbandingan dikromat terhadap etanol. Anggap distilasi memindahkan seluruh etanol dan hanya etanol yang mengonsumsi dikromat dalam distilat.

**Perkiraan.** Pada bagian (a), Mn berubah dari +7 menjadi +4, sedangkan C berubah dari +2 menjadi +4. Dua permanganat dapat menerima enam elektron yang dilepas tiga sianida. Pada bagian (b), dua atom Cr dalam satu dikromat masing-masing menerima tiga elektron. Bilangan oksidasi rata-rata kedua atom C dalam etanol naik dari −2 menjadi 0, sehingga satu molekul etanol melepas empat elektron. Rasio dikromat terhadap etanol juga 2 : 3, walaupun jumlah elektron yang dipertukarkan berbeda.

Kita menambahkan sekitar 0,42 mmol dikromat. Sebanyak 1,7 mmol Fe²⁺ menunjukkan masih ada sekitar 1,7/6 atau 0,28 mmol dikromat, jadi sekitar 0,14 mmol dikromat telah bereaksi dengan 0,21 mmol etanol, yang massanya hampir 10 mg dalam satu alikuot. Seluruh distilat memuat 50 alikuot, sehingga kita mengharapkan sekitar 0,5 g atau 0,6 mL etanol dalam 5 mL anggur, atau sekitar 12 % v/v.

**Penyelesaian.** (a) Walaupun reaksi berlangsung dalam larutan basa, kita dapat memakai H⁺ untuk sementara agar penyetaraan atom H dan muatan mengikuti cara yang sama seperti pada Contoh 12.1. H⁺ yang masih muncul setelah kedua setengah reaksi dijumlahkan akan kita netralkan di akhir. Mula-mula kita peroleh MnO₄⁻ + 4H⁺ + 3e⁻ → MnO₂ + 2H₂O dan CN⁻ + H₂O → CNO⁻ + 2H⁺ + 2e⁻. Permanganat menerima tiga elektron, sedangkan sianida melepaskan dua elektron. Agar jumlah elektron yang berpindah sama, kita kalikan reaksi pertama dengan dua dan reaksi kedua dengan tiga. Sesudah enam elektron dicoret, tersisa 2MnO₄⁻ + 3CN⁻ + 2H⁺ → 2MnO₂ + 3CNO⁻ + H₂O. Untuk menghilangkan dua H⁺ di kiri, tambahkan dua OH⁻ pada kedua ruas. Dua molekul air terbentuk di kiri sedangkan satu sudah ada di kanan, sehingga setelah disederhanakan kita peroleh

$$2\,\text{MnO}_4^- + 3\,\text{CN}^- + \text{H}_2\text{O} \longrightarrow 2\,\text{MnO}_2 + 3\,\text{CNO}^- + 2\,\text{OH}^-$$

Kedua ruas bermuatan −5. Di kiri terdapat sembilan atom O, sama dengan empat pada MnO₂, tiga pada CNO⁻ dan dua pada OH⁻ di kanan.

(b) Dalam suasana asam, setengah reaksi dikromat adalah Cr₂O₇²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H₂O. Untuk etanol kita peroleh C₂H₅OH + H₂O → CH₃COOH + 4H⁺ + 4e⁻. Agar keduanya mempertukarkan dua belas elektron, kalikan reaksi pertama dengan dua dan yang kedua dengan tiga.

$$2\,\text{Cr}_2\text{O}_7^{2-} + 3\,\text{C}_2\text{H}_5\text{OH} + 16\,\text{H}^+ \longrightarrow 4\,\text{Cr}^{3+} + 3\,\text{CH}_3\text{COOH} + 11\,\text{H}_2\text{O}$$

Kedua ruas bermuatan +12. Persamaan ini menegaskan bahwa setiap dua mol dikromat yang dikonsumsi setara dengan tiga mol etanol.

(c) Larutan dikromat yang ditambahkan membawa 25,00 mL × 0,01667 mmol/mL = 0,41675 mmol. Pada titrasi balik, Fe²⁺ yang terpakai berjumlah 16,85 mL × 0,1000 mmol/mL = 1,685 mmol. Enam Fe²⁺ diperlukan untuk mereduksi satu dikromat, sehingga dikromat yang tersisa berjumlah 1,685/6 = 0,280833 mmol.

Kita simpan angka tambahan karena kedua jumlah ini akan dikurangkan, dan pengurangan dua bilangan yang berdekatan memperbesar galat relatif pembulatan. Selisihnya 0,135917 mmol dikromat. Dari bagian (b), jumlah etanol dalam alikuot adalah 3/2 × 0,135917 = 0,203875 mmol. Dengan massa molar 46,069 mg/mmol, massanya 9,3923 mg.

Alikuot 10,00 mL mewakili 10,00/500,0 bagian distilat, sehingga seluruh distilat memuat 9,3923 × 50,00 = 469,6 mg etanol. Dibagi dengan 789 mg/mL, massa ini setara dengan 0,5952 mL etanol. Kita bandingkan volume tersebut dengan 5,00 mL anggur semula, sehingga kadarnya (0,5952/5,00) × 100 % = **11,9 % v/v**.

**Memahami hasil.** Hasil ini dekat dengan dugaan 12 %. Perhatikan bahwa 500,0 mL hanya dipakai untuk menghitung berapa kali isi alikuot harus dikalikan. Jika kita memakainya pula sebagai penyebut persen volume, hasilnya seratus kali terlalu kecil.

Perbandingan 2 : 3 pada kedua reaksi mudah membuat kita mengira permanganat dan dikromat menerima jumlah elektron yang sama. Periksa produknya: pembentukan MnO₂ di bagian (a) memerlukan tiga elektron per Mn, sedangkan pembentukan Mn²⁺ pada Contoh 12.1 memerlukan lima. Inilah alasan kita perlu mengenali produk sebelum menghitung kadar.

Pada sebagian alat uji napas generasi awal, oksidasi etanol diikuti melalui perubahan warna dikromat jingga menjadi larutan Cr³⁺ yang kehijauan. Alat berbasis sel bahan bakar mengikuti oksidasi etanol melalui sinyal listrik. Di subbab 12.11 kita akan melihat hubungan antara muatan yang mengalir dan jumlah zat yang bereaksi.
:::

::: {.kuis}
**Kuis cepat 12.1**

(a) Setarakan reaksi dikromat dengan Fe²⁺ dalam asam. (b) Mengapa setengah reaksi ditulis sebagai reduksi dan dengan "⇌", bukan "→"?
:::

## 12.2 Sel galvani dan sel elektrolisis

Pada percobaan pertama, tembaga mengendap langsung pada seng dan elektron berpindah di tempat tanpa dapat kita ukur. Sekarang kita tempatkan seng dalam larutan ZnSO₄ dan lempeng tembaga dalam larutan CuSO₄ di wadah terpisah. Agar tembaga mengendap pada lempeng Cu, elektron dari seng harus menempuh jalur yang dapat kita hubungkan ke alat ukur. Susunan pada Gambar 12.1 dinamakan sel Daniell.

**Sel elektrokimia** ini terdiri atas dua penghantar elektron yang masing-masing bersentuhan dengan larutan penghantar ion. Penghantar elektron, biasanya logam atau grafit, disebut **elektrode**, sedangkan larutan yang menghantarkan listrik melalui gerak ion disebut **elektrolit**. Di luar sel, kawat menghubungkan kedua elektrode.

Pada sel Daniell yang menghasilkan arus, Cu²⁺ menerima elektron di permukaan tembaga. Elektrode tempat berlangsungnya reduksi ini disebut **katode**. Seng melepaskan elektron di sisi lain, sehingga elektrode seng menjadi **anode**, tempat berlangsungnya oksidasi. Pada jenis sel apa pun, letak katode dan anode ditentukan oleh reaksi di tiap elektrode, bukan oleh tanda kutubnya.

- **Sel galvani** (sel volta) menghasilkan energi listrik dari reaksi yang berlangsung spontan. Baterai adalah sel galvani.
- **Sel elektrolisis** memerlukan sumber listrik dari luar untuk menjalankan reaksi yang tidak spontan, misalnya penyepuhan logam atau penguraian air.

Setiap kali satu atom Zn melepaskan dua elektron ke kawat, satu Zn²⁺ masuk ke larutan kiri, dan pada saat yang sama satu Cu²⁺ meninggalkan larutan kanan untuk mengendap sebagai logam. Larutan kiri menjadi kelebihan muatan positif dan larutan kanan kekurangan. Jika hanya ada kawat, pemisahan muatan yang sangat kecil pun segera menghambat aliran elektron berikutnya.

Di dalam larutan, yang membawa muatan adalah **ion**. Kita hubungkan kedua larutan dengan **jembatan garam**, misalnya tabung berisi elektrolit pekat yang tidak mengganggu reaksi. Anion dari jembatan bergerak menuju ruang seng dan kation menuju ruang tembaga, sehingga kedua larutan tetap hampir netral secara listrik sementara pencampuran langsung dibatasi. KCl dan KNO₃ sering dipakai, tetapi Cl⁻ perlu dihindari jika dapat mengendapkan analit seperti Ag⁺.

Untuk menuliskan **notasi sel**, kita ikuti susunan alat dari kiri ke kanan. Satu garis tegak menandai batas fase dan garis ganda menyatakan sambungan melalui jembatan garam. Pada sel Daniell yang menghasilkan arus, kita letakkan anode di kiri dan katode di kanan.

$$\text{Zn(s)}\,|\,\text{ZnSO}_4(aq)\,\|\,\text{CuSO}_4(aq)\,|\,\text{Cu(s)}$$

![Gambar 12.1 Sel Daniell saat menghasilkan arus. Elektron mengalir melalui kawat dan beban dari Zn ke Cu. Anion jembatan garam bergerak ke ruang Zn untuk mengimbangi Zn²⁺ yang terbentuk. Kation bergerak ke ruang Cu saat Cu²⁺ dikonsumsi.](fig/daniell.png)

Saat mengukur tegangan, kita hubungkan terminal positif voltmeter ke elektrode kanan dan terminal lainnya ke elektrode kiri. Alat dengan hambatan masukan sangat besar hanya menarik arus yang dapat diabaikan, sehingga bacaannya mendekati selisih dua potensial reduksi bila pengaruh sambungan cair kita abaikan. Kesepakatannya: elektrode kanan diperlakukan sebagai tempat reduksi.

$$E_\text{sel} = E_\text{kanan} - E_\text{kiri} = E_\text{katode} - E_\text{anode} \qquad \text{(12.1)}$$

Jika *E*sel positif, reaksi dengan reduksi di kanan dapat berlangsung spontan pada komposisi itu; jika negatif, yang spontan adalah reaksi sebaliknya. Untuk memahami tandanya, ingat bahwa satu volt sama dengan satu joule per coulomb. Bila setiap mol reaksi memindahkan *n* mol elektron, muatan yang berpindah per mol reaksi adalah *nF*, dengan *F* = 96 485 C/mol elektron. Perkalian *nF* dengan tegangan reversibel memberi kerja listrik maksimum yang dapat diserahkan sel per mol reaksi pada suhu dan tekanan tetap. Energi bebas Gibbs sistem berkurang ketika sel menyerahkan kerja itu.

$$\Delta G = -nFE_\text{sel} \qquad \text{(12.2)}$$

Jika tegangan dinyatakan dalam volt, Δ*G* pada persamaan ini dinyatakan dalam joule per mol reaksi. Tegangan pada saat sel memasok arus besar dapat berbeda dari tegangan reversibel karena hambatan larutan dan proses di permukaan elektrode.

::: {.contoh}
**Contoh 12.3 · Sel Daniell**

Hitung *E*° sel Daniell dan Δ*G*° reaksinya. *E*° Cu²⁺/Cu = 0,3419 V; Zn²⁺/Zn = −0,762 V.

**Perkiraan.** Potensial reduksi tembaga sekitar 0,34 V dan seng sekitar −0,76 V. Selisihnya memberi potensial sel Daniell sekitar 1,1 V. Karena dua mol elektron berpindah untuk setiap mol reaksi sel, perubahan energi bebasnya diperkirakan −2 × 96 500 × 1,1 J/mol, atau sekitar −210 kJ/mol.

**Penyelesaian.** Zn melepaskan dua elektron dan Cu²⁺ menerimanya. Untuk reaksi Zn + Cu²⁺ → Zn²⁺ + Cu, kita gunakan *n* = 2. Kedua angka dalam soal adalah potensial reduksi. Sesuai (12.1), kita kurangkan potensial reduksi Zn dari potensial reduksi Cu.

$$E^\circ_{\text{sel}}=0{,}3419\ \text{V}-(-0{,}762\ \text{V})=1{,}1039\ \text{V}\approx\mathbf{1{,}104\ \text{V}}.$$

Dua tanda minus berturut-turut muncul karena kita mengurangkan potensial yang bernilai negatif. Dengan menyimpan 1,1039 V untuk persamaan (12.2), kita memperoleh Δ*G*° = −2 × 96 485 × 1,1039 J/mol = **−213 kJ/mol**.

**Memahami hasil.** Potensial adalah besaran **intensif**: menggandakan semua koefisien reaksi menggandakan Δ*G* dan *n*, tetapi *E* tetap 1,104 V. Itulah sebabnya baterai kecil dan baterai besar dari kimia yang sama memiliki tegangan yang sama; yang berbeda adalah jumlah muatan yang dapat dialirkannya.
:::

**Mengukur perubahan entropi dari perubahan tegangan.** Bayangkan kita mengukur sel yang sama pada tiga suhu. Beda potensialnya mungkin hanya berubah beberapa milivolt, tetapi perubahan kecil itu membawa informasi termodinamika: kemiringan grafik potensial terhadap suhu, dalam V/K, langsung memberi perubahan entropi.

Pada tekanan tetap, kemiringan Δ*G* terhadap suhu adalah −Δ*S*. Karena Δ*G* = −*nFE* dan *nF* tetap, kemiringan *E* terhadap suhu adalah Δ*S*/(*nF*). Entalpi kemudian diperoleh dengan menyusun ulang Δ*G* = Δ*H* − *T*Δ*S*, dengan suhu *T* dalam kelvin. Bila yang dicari Δ*S*° dan Δ*H*°, gunakan data potensial baku pada setiap suhu.

$$\left(\frac{\partial E}{\partial T}\right)_p = \frac{\Delta S}{nF}, \qquad \Delta H = -nF\left[E - T\left(\frac{\partial E}{\partial T}\right)_p\right] \qquad \text{(12.3)}$$

Mengukur potensial sel pada beberapa suhu adalah salah satu cara paling teliti untuk memperoleh data termodinamika ion dalam larutan. Banyak nilai entropi dan entalpi pembentukan ion dalam tabel berasal dari pengukuran semacam ini.

::: {.contoh}
**Contoh 12.4 · Sel Daniell yang sedikit melemah ketika dipanaskan**

Misalkan potensial baku sel Daniell terukur 1,1011 V pada 15 °C, 1,1000 V pada 25 °C, dan 1,0989 V pada 35 °C (data ilustrasi tersendiri, terpisah dari angka Tabel E.1 pada Contoh 12.3). Hitung Δ*S*°, Δ*G*°, dan Δ*H*° reaksi Zn + Cu²⁺ → Zn²⁺ + Cu pada 25 °C. Berapa kalor yang dilepaskan sel ke lingkungan bila bekerja secara reversibel (arus sangat kecil), dan berapa bila Zn dimasukkan langsung ke larutan Cu²⁺?

**Perkiraan.** Ketika suhu naik 20 K, tegangan turun 2,2 mV, sehingga kemiringannya sekitar −0,00011 V/K. Dengan dua mol elektron per mol reaksi, kita memperkirakan Δ*S*° sekitar −21 J/(mol·K). Pada suhu sekitar 300 K, sumbangan *T*Δ*S*° kira-kira −6 kJ/mol, jauh lebih kecil daripada Δ*G*° yang kita peroleh pada Contoh 12.3.

**Penyelesaian.** Suhu 25 °C berada tepat di tengah dua suhu lainnya. Jika perubahan potensial hampir linear dalam selang ini, selisih kedua tegangan dibagi selang suhunya menaksir kemiringan di 25 °C (selisih suhu 20 °C sama dengan 20 K).

Dari (1,0989 − 1,1011) V dibagi 20 K kita memperoleh −1,10 × 10⁻⁴ V/K. Kalikan dengan 2 × 96 485 C/mol untuk memperoleh Δ*S*° = **−21,2 J/(mol·K)**. Kita memakai nilai potensial tengah untuk menghitung Δ*G*° = −2 × 96 485 × 1,1000 J/mol = **−212,3 kJ/mol**.

Sebelum menjumlahkan energi, ubah satuan entropi menjadi kJ/(mol·K). Dengan angka penjaga, Δ*H*° = −212,267 + 298,15 × (−0,021227) = **−218,6 kJ/mol**.

Untuk sistem yang bekerja reversibel pada suhu tetap, kalor yang diterima sistem adalah *T*Δ*S*° = −6,33 kJ/mol; tanda negatif berarti lingkungan menerima 6,33 kJ per mol reaksi. Jika seng langsung bereaksi dalam larutan pada tekanan tetap tanpa menghasilkan kerja selain kerja pemuaian, kalor yang diterima lingkungan untuk perubahan keadaan yang sama adalah 218,6 kJ/mol.

**Memahami hasil.** Kedua cara itu melepaskan energi yang sama, tetapi dalam bentuk berbeda. Dari setiap 218,6 kJ yang dilepaskan per mol reaksi pada tekanan tetap, sel reversibel menyerahkan sekitar 212,3 kJ sebagai kerja listrik dan hanya 6,3 kJ sebagai kalor, sedangkan reaksi langsung mengubah seluruhnya menjadi kalor. Sebagai pembanding, jika dipakai entalpi pembentukan Zn²⁺ dan Cu²⁺ masing-masing −153,9 dan +64,8 kJ/mol, selisihnya −218,7 kJ/mol.

Pada contoh ini kenaikan suhu 10 K mengubah potensial baku sekitar 1,1 mV. Nanti kita akan menemui besaran lain yang juga bergantung pada suhu, yaitu perubahan potensial untuk setiap satuan pH, dan kedua pengaruh ini perlu dibedakan ketika mengalibrasi pH meter.
:::

Jika sel Daniell dihubungkan ke sumber tegangan dengan arah yang menentang reaksi spontan, arus dapat berbalik. Dalam model ideal pada keadaan baku Contoh 12.3, tegangan lawan harus melampaui 1,104 V; untuk menghasilkan arus tertentu, kita masih perlu memperhitungkan hambatan, lewat-tegangan dan reaksi samping. Sel itu kini menjadi sel elektrolisis: tembaga larut dan seng mengendap, sehingga elektrode seng menjadi katode. Sekali lagi, fungsi elektrode kita kenali dari reaksinya.

::: {.kuis}
**Kuis cepat 12.2**

(a) Tuliskan notasi sel untuk reaksi 2Ag⁺ + Cu → 2Ag + Cu²⁺ dan hitung *E*°sel. (b) Dalam sel galvani, ke arah mana anion bergerak di jembatan garam?
:::

## 12.3 Potensial elektrode baku dan elektrode hidrogen baku

Misalkan kita menukar sambungan kedua kabel voltmeter pada sel Daniell. Bacaan +1,104 V berubah menjadi −1,104 V walaupun komposisi kedua larutan tetap; yang berubah hanya urutan pengurangan. Dari satu bacaan saja kita belum dapat menetapkan angka untuk tiap elektrode secara terpisah.

Voltmeter hanya mengukur **beda** potensial antara dua elektrode. Jika kita menambahkan angka yang sama pada potensial kedua elektrode, selisihnya tetap, seperti ketinggian dua tempat yang dapat diukur dari permukaan laut atau dari dasar lembah tanpa mengubah selisihnya. Agar hasil pengukuran di berbagai laboratorium dapat dibandingkan, kita perlu menyepakati letak angka nol pada skala potensial.

Sebagai acuan, potensial **elektrode hidrogen baku** (SHE, *standard hydrogen electrode*) **ditetapkan** sama dengan nol. Elektrode ini berupa lempeng platina berlapis hitam platina (serbuk platina halus yang memperluas permukaan dan mempercepat reaksi) yang dicelupkan ke dalam larutan dengan aktivitas H⁺ satu dan dialiri gas H₂ bertekanan 1 bar. Di permukaannya berlangsung kesetimbangan berikut.

$$2\,\text{H}^+(aq, a = 1) + 2e^- \rightleftharpoons \text{H}_2(g, 1\ \text{bar}) \qquad E^\circ = 0 \ \text{V}$$

**Potensial elektrode** suatu setengah reaksi adalah potensial sel bila elektrode itu berada di kanan dan SHE di kiri. Bila semua pereaksi dan hasilnya berada pada aktivitas satu (zat padat murni, cairan murni, gas 1 bar), potensial itu disebut **potensial elektrode baku** *E*°. Lampiran E memuat daftarnya, diurutkan dari oksidator terkuat (F₂, *E*° = 2,866 V) sampai reduktor terkuat (Li, *E*° = −3,040 V).

Cara membaca tabel:

- Makin positif *E*°, makin kuat zat di **kiri** setengah reaksi sebagai oksidator.
- Oksidator dapat mengoksidasi reduktor dari setengah reaksi yang *E*°-nya lebih rendah. Ce⁴⁺ (1,72 V) mengoksidasi Fe²⁺ (0,771 V); pada keadaan baku, arah sebaliknya tidak spontan. Komposisi larutan dan laju reaksi perlu diperiksa sebelum menerapkan ramalan ini pada sampel.
- *E*° tidak berubah bila setengah reaksi dikalikan suatu bilangan (besaran intensif).

**Menggabungkan setengah reaksi.** Dua setengah reaksi dapat dijumlahkan menjadi setengah reaksi ketiga, tetapi potensialnya **tidak** dijumlahkan langsung. Yang dijumlahkan adalah Δ*G*° = −*nFE*°, karena energi bebas bersifat aditif.

::: {.contoh}
**Contoh 12.5 · *E*° Cu⁺/Cu dari dua setengah reaksi lain**

Dari Cu²⁺ + 2e⁻ ⇌ Cu (*E*° = 0,3419 V) dan Cu²⁺ + e⁻ ⇌ Cu⁺ (*E*° = 0,153 V), hitung *E*° untuk Cu⁺ + e⁻ ⇌ Cu.

**Perkiraan.** Bayangkan Cu²⁺ menerima dua elektron satu demi satu. Karena kedua tahap masing-masing memindahkan satu elektron, rerata potensial keduanya harus 0,342 V. Tahap pertama hanya 0,153 V, sekitar 0,19 V di bawah rerata, sehingga tahap kedua seharusnya sekitar 0,19 V di atas rerata, yakni 0,53 V.

**Penyelesaian.** Kita ingin Cu⁺ menjadi pereaksi, jadi kita balik reaksi Cu²⁺ + e⁻ → Cu⁺ lalu menjumlahkannya dengan Cu²⁺ + 2e⁻ → Cu. Setelah Cu²⁺ serta satu elektron di kedua ruas dicoret, hasilnya Cu⁺ + e⁻ → Cu.

Kita dapat mencapai keadaan akhir yang sama dengan mereduksi Cu²⁺ langsung menjadi Cu atau melalui Cu⁺. Karena perubahan energi Gibbs hanya bergantung pada keadaan awal dan akhir, jumlah Δ*G*° kedua tahap harus sama dengan Δ*G*° reduksi langsung. Dalam hubungan Δ*G*° = −*nFE*°, reduksi langsung melibatkan dua elektron, sedangkan tiap tahap hanya melibatkan satu elektron. Jika potensial tahap kedua kita tulis *E*°₂, kita peroleh

$$-2F(0{,}3419)=-F(0{,}153)-FE^\circ_2.$$

Setelah kedua ruas dibagi −*F*, diperoleh *E*°₂ = 2 × 0,3419 − 0,153 = **0,5308 V**, atau **0,531 V**.

**Memahami hasil.** Nilai ini sesuai dengan perkiraan. Namun, Tabel E.1 mencantumkan 0,521 V untuk Cu⁺/Cu. Kita dapat memeriksa kesesuaian ketiga data dengan menghitung kembali rerata (0,153 + 0,521)/2 = 0,337 V. Selisihnya dari 0,3419 V (5 mV) lebih besar daripada yang dapat dijelaskan oleh pembulatan angka tercetak; tabel yang dikompilasi dari sumber berbeda tidak selalu konsisten secara termodinamika. Untuk contoh ini kita memakai kedua data soal. Pada soal 16 kita akan memakai langsung kedua nilai satu elektron di Tabel E.1.

Kedua pilihan data memberi kesimpulan kimia yang sama. Karena potensial reduksi Cu⁺ menjadi Cu lebih besar daripada potensial reduksi Cu²⁺ menjadi Cu⁺, Cu⁺ adalah oksidator yang lebih kuat daripada Cu²⁺ sekaligus reduktor yang cukup kuat, sehingga satu Cu⁺ dapat menerima elektron dari Cu⁺ yang lain. Reaksi 2Cu⁺ → Cu²⁺ + Cu ini disebut **disproporsionasi**. Pengikatan oleh ligan atau pengendapan sebagai CuI dapat mengubah perilaku Cu(I), seperti pada iodometri tembaga di Bab 13.
:::

::: {.kuis}
**Kuis cepat 12.3**

(a) Dari Lampiran E, susun Ce⁴⁺, Fe³⁺, I₃⁻, dan Sn⁴⁺ menurut kekuatan oksidatornya. (b) Mengapa potensial setengah reaksi tidak boleh dijumlahkan langsung bila jumlah elektronnya berbeda?
:::

## 12.4 Persamaan Nernst

Pada sel Daniell, larutan Cu²⁺ yang biru makin pucat selama sel menghasilkan arus: Cu²⁺ yang masih dapat menerima elektron berkurang dan Zn²⁺ hasil oksidasi bertambah. Jika kita membuka rangkaian dan membiarkan tiap elektrode mencapai kesetimbangan dengan larutan di dekatnya, berapa tegangan yang akan terbaca? Untuk menjawabnya, kita perlu mengetahui sejauh mana perubahan komposisi kedua larutan memengaruhi tegangan sel.

Di subbab 4.2 kita membandingkan keadaan campuran dengan keadaan baku melalui hasil bagi reaksi *Q*: aktivitas produk di pembilang, aktivitas pereaksi di penyebut, masing-masing berpangkat koefisiennya. Elektron tidak dimasukkan ke *Q* karena pengaruhnya sudah dinyatakan melalui potensial elektrode. Perhatikan setengah reaksi umum berikut.

$$a\,\text{A} + b\,\text{B} + \cdots + ne^- \rightleftharpoons c\,\text{C} + d\,\text{D} + \cdots$$

Huruf kecil *a*, *b*, *c*, dan *d* di depan zat menyatakan koefisien reaksi, sedangkan lambang *a* dengan indeks zat pada persamaan berikut menyatakan aktivitas tanpa dimensi. Kita mulai dari Δ*G* = Δ*G*° + *RT* ln *Q* dan membagi kedua ruas dengan −*nF* (persamaan 12.2) untuk mengubah energi per mol reaksi menjadi energi per coulomb. Dengan *R* dalam J/(mol·K), *T* dalam kelvin dan *F* dalam C/mol, hasilnya dalam volt. Hubungan ini disebut **persamaan Nernst**.

$$E = E^\circ - \frac{RT}{nF}\ln\frac{a_\text{C}^c\,a_\text{D}^d\cdots}{a_\text{A}^a\,a_\text{B}^b\cdots} = E^\circ - \frac{0{,}05916}{n}\log Q \quad (25\ ^\circ\text{C}) \qquad \text{(12.4)}$$

Bentuk pertama memakai logaritma alami. Pada 25 °C, pengubahan ln menjadi log berbasis sepuluh memberi faktor *RT* ln 10/*F* = 0,05916 V. Jika *Q* = 1, log *Q* sama dengan nol sehingga *E* = *E*°. Keadaan ini juga dapat terjadi ketika masing-masing aktivitas berbeda dari satu asalkan hasil baginya satu, misalnya [Fe³⁺] = [Fe²⁺] = 0,01 M.

Ada tiga hal yang perlu diperhatikan dalam memakainya:

- Untuk larutan cukup encer, kita dapat menaksir aktivitas dengan nilai konsentrasi dibagi 1 mol/L. Untuk gas ideal gunakan tekanan parsial dibagi 1 bar. Aktivitas padatan dan cairan murni adalah satu. Dalam larutan encer kita juga menganggap aktivitas air mendekati satu.
- Faktor 0,05916 V berlaku pada 25 °C; ia sebanding dengan suhu mutlak (54,2 mV pada 0 °C, 61,5 mV pada 37 °C).
- Proton dan hidroksida yang muncul dalam setengah reaksi **ikut** masuk ke *Q*, sehingga banyak potensial redoks sangat bergantung pada pH.

::: {.ilmuwan}
**Jejak ilmuwan · Nernst dan "tekanan larut"**

Walther Nernst (1864–1941) baru berusia 25 tahun ketika pada 1889 ia menerbitkan, dari laboratorium Wilhelm Ostwald di Leipzig, teori potensial elektrode yang kini memakai namanya. Gambarannya masih mekanis: logam mempunyai "tekanan larut" yang mendorong ion masuk ke larutan, dan ion dalam larutan mempunyai tekanan osmotik yang mendorong balik; potensial muncul ketika kedua tekanan setimbang. Gambar fisis itu kemudian ditinggalkan, tetapi persamaannya bertahan karena ia sebenarnya hanyalah bentuk listrik dari hukum kesetimbangan. Nernst kemudian memberi kimia hukum ketiga termodinamika dan menerima Hadiah Nobel Kimia 1920.

*Pelajaran untuk kita:* model fisis yang salah dapat menghasilkan persamaan yang benar, bila persamaan itu sebenarnya memaksakan sesuatu yang lebih dalam, di sini termodinamika. Ketika kamu memakai persamaan Nernst, kamu tidak sedang mempercayai "tekanan larut"; kamu sedang memakai Δ*G* = Δ*G*° + *RT* ln *Q*.
:::

::: {.contoh}
**Contoh 12.6 · Permanganat bergantung pada pH**

Anggap hanya pasangan MnO₄⁻/Mn²⁺ yang menentukan potensial dan abaikan koreksi aktivitas ion mangan. Hitung potensial kesetimbangan model untuk elektrode platina dalam larutan yang mengandung MnO₄⁻ 0,010 M dan Mn²⁺ 0,0010 M pada pH 0, 1, 2, 3, dan 5.

**Perkiraan.** Pada Contoh 12.1 kita memerlukan delapan proton untuk setiap permanganat. Jika pH naik satu satuan, aktivitas H⁺ turun sepuluh kali, dan karena aktivitas itu berpangkat delapan di penyebut, *Q* membesar 10⁸ kali. Untuk lima elektron, kita mengharapkan penurunan potensial sekitar 8 × 0,059/5 atau 0,095 V setiap kenaikan satu satuan pH.

**Penyelesaian.** Dalam reaksi reduksi, Mn²⁺ muncul di kanan, sedangkan MnO₄⁻ dan H⁺ di kiri. Koefisien H⁺ delapan, sehingga aktivitas H⁺ masuk ke penyebut dengan pangkat delapan. Setelah aktivitas air dianggap satu, kita peroleh *Q* = 0,0010/(0,010 × *a*H⁸). Karena log *a*H = −pH, log *Q* = −1 + 8 pH.

Pada pH 0, log *Q* = −1, jadi *E* = 1,507 − (0,05916/5) × (−1) = 1,518832 V. Pada pH 1, log *Q* menjadi 7 dan *E* turun menjadi 1,424176 V. Dengan cara yang sama kita memperoleh tabel berikut.

| pH | 0 | 1 | 2 | 3 | 5 |
|---|---|---|---|---|---|
| *E* (V) | 1,519 | 1,424 | 1,330 | 1,235 | 1,046 |

**Memahami hasil.** Penurunan dari pH 0 ke pH 5 sebesar 0,473 V, hampir tepat lima kali dugaan kita. Sebagai pembanding, mengubah rasio aktivitas kedua ion mangan sepuluh kali pada pH tetap hanya menggeser potensial 0,0118 V. Jadi pH jauh lebih menentukan daripada perbandingan konsentrasi. Karena itu, pada permanganometri dengan produk Mn²⁺, keasaman larutan dijaga cukup tinggi, lazimnya dengan asam sulfat. Pada pH yang lebih tinggi MnO₂ dapat terbentuk, sehingga angka pada tabel untuk pH 5 hanya menunjukkan akibat matematis bila pasangan redoks tetap sama. Apabila produknya berubah, setengah reaksi dan *Q* harus ditulis ulang terlebih dahulu.
:::

**Potensial sel dari persamaan Nernst.** Untuk sel, hitung *E* setiap elektrode dengan persamaan Nernst sebagai reduksi, lalu pakai persamaan (12.1). Cara ini lebih aman daripada menuliskan satu persamaan Nernst untuk reaksi sel, karena setiap elektrode diperlakukan dengan setengah reaksinya sendiri dan kesalahan tanda lebih mudah terlihat.

::: {.contoh}
**Contoh 12.7 · Sel dengan konsentrasi tidak baku**

Hitung potensial sel Zn | Zn²⁺ (0,10 M) ‖ Cu²⁺ (0,0010 M) | Cu.

**Perkiraan.** Reaksi sel menghasilkan Zn²⁺ dan mengonsumsi Cu²⁺, jadi hasil bagi reaksinya 0,10/0,0010 = 100. Karena log 100 = 2 dan dua elektron berpindah, tegangan seharusnya turun sekitar 0,06 V dari 1,104 V, menjadi kira-kira 1,04 V.

**Penyelesaian.** Untuk kedua elektrode, reaksi reduksi menghasilkan logam murni dengan aktivitas satu. Dengan pendekatan konsentrasi, *Q* di kanan sama dengan 1/0,0010 = 1 000 dan di kiri 1/0,10 = 10. Kedua reaksi melibatkan dua elektron, sehingga faktor pengali log *Q* adalah 0,05916/2 = 0,02958 V. Karena log 1 000 = 3 dan log 10 = 1, pada sisi Cu potensial baku dikurangi tiga kali 0,02958 V, sedangkan pada sisi Zn hanya satu kali.

- Elektrode kanan memberi *E*Cu = 0,3419 − 3 × 0,02958 = 0,25316 V.
- Elektrode kiri memberi *E*Zn = −0,762 − 0,02958 = −0,79158 V.

Selisihnya 0,25316 − (−0,79158) = 1,04474 V, atau **1,045 V**. Jika kita langsung memakai reaksi sel, hasilnya juga 1,1039 − 0,02958 × log 100 = 1,04474 V.

**Memahami hasil.** Rasio konsentrasi berubah seratus kali, tetapi potensial sel hanya bergeser sekitar 0,059 V dari nilai baku. Hubungan logaritma ini bermata dua: potensial tidak peka terhadap perubahan konsentrasi, dan sebaliknya, ketika kita memakai beda potensial untuk mencari rasio, selisih 1 mV saja sudah mengubah rasio hasil hitung sekitar 8 %. Kita akan melihat pengaruh galat kecil ini pada pengukuran konsentrasi di subbab 12.9.
:::

::: {.otak}
**Otak-atik: 59 milivolt, dibagi *n***

Misalkan kita menyiapkan lima larutan dengan perbandingan [Fe³⁺]/[Fe²⁺] yang berbeda. Kita pertahankan suhu pada 25 °C dan abaikan pembentukan kompleks serta koreksi aktivitas. Mulailah dari larutan dengan jumlah Fe³⁺ dan Fe²⁺ sama. Jika kita memperbesar bagian Fe³⁺, apakah potensial platina akan naik atau turun?

Untuk Fe³⁺ + e⁻ ⇌ Fe²⁺, hasil bagi reaksi adalah [Fe²⁺]/[Fe³⁺], berkebalikan dengan rasio yang kita ubah. Saat [Fe³⁺]/[Fe²⁺] menjadi 10, nilai *Q* menjadi 0,1, sehingga −0,05916 log *Q* bernilai positif dan potensial naik. Makin banyak oksidator, makin positif potensialnya.

| [Fe³⁺]/[Fe²⁺] | 100 | 10 | 1 | 0,1 | 0,01 |
|---|---|---|---|---|---|
| *E* terhadap SHE (V) | 0,889 | 0,830 | 0,771 | 0,712 | 0,653 |

Dua larutan yang rasionya saling berkebalikan memberi simpangan sama besar dan berlawanan tanda dari 0,771 V; itulah cara cepat memeriksa letak pembilang. Setiap faktor sepuluh dalam rasio ini menggeser potensial 59,16 mV. Untuk Cu²⁺/Cu, perubahan aktivitas Cu²⁺ sepuluh kali hanya menggeser potensial 29,58 mV, karena energi *RT* ln 10 per mol reaksi terbagi pada muatan dua kali lebih besar. Di subbab 12.9 kita akan menemukan angka serupa untuk membran selektif ion. Pada membran, pembaginya ditentukan oleh muatan ion, misalnya tiga untuk ion trivalen sehingga kemiringannya hanya 19,72 mV per dekade.
:::

**Jendela kestabilan air.** Air sendiri adalah zat redoks: ia dapat dioksidasi menjadi O₂ dan direduksi menjadi H₂. Pada reduksi O₂ + 4H⁺ + 4e⁻ ⇌ 2H₂O, empat proton menyertai empat elektron, dan pada 2H⁺ + 2e⁻ ⇌ H₂, dua proton menyertai dua elektron. Rasio proton terhadap elektron sama dengan satu pada kedua reaksi, sehingga pada 25 °C dan tekanan parsial masing-masing gas 1 bar, kedua potensial turun 0,05916 V untuk tiap kenaikan satu satuan pH.

$$E(\text{O}_2/\text{H}_2\text{O}) = 1{,}229 - 0{,}05916\,\text{pH}, \qquad E(\text{H}^+/\text{H}_2) = -0{,}05916\,\text{pH} \qquad \text{(12.5)}$$

Di antara kedua garis, air stabil secara termodinamika. Oksidator dengan potensial di atas garis atas dapat mengoksidasi air; reduktor dengan potensial di bawah garis bawah dapat mereduksinya. Inilah batas yang harus diingat setiap kali kita memilih titran redoks atau menyimpan larutannya.

::: {.contoh}
**Contoh 12.8 · Titran mana yang seharusnya menguraikan air?**

(a) Hitung kedua batas kestabilan air pada pH 0, 7, dan 14. (b) Bandingkan kecenderungan empat oksidator mengoksidasi air pada pH 0. Gunakan Ce⁴⁺ dalam H₂SO₄ 1 M (*E*°′ 1,44 V), Ce⁴⁺ dalam HClO₄ 1 M (*E*°′ 1,70 V), MnO₄⁻/Mn²⁺ (*E*° 1,507 V), dan Co³⁺/Co²⁺ (*E*° 1,92 V). Nyatakan log tetapan untuk pembentukan satu mol O₂. (c) Mengapa sebagian oksidator ini masih dapat kita pakai sebagai titran dalam air?

**Rencana.** Kita balik setengah reaksi O₂/H₂O karena air mengalami oksidasi; setiap satu O₂ yang dihasilkan melepaskan empat elektron. Hubungan log *K* = *nE*°sel/0,05916 baru akan kita turunkan di subbab 12.6, tetapi di sini kita memakainya lebih dahulu untuk membandingkan empat reaksi pada dasar empat elektron. Dengan potensial formal, hasilnya merupakan taksiran bersyarat untuk medium yang disebutkan. Kita abaikan perubahan aktivitas air dan pengaruh medium pada pasangan O₂/H₂O.

**Perkiraan.** Pada pH 7, kedua batas bergeser turun sekitar 7 × 0,059 V atau 0,41 V. Bahkan oksidator dengan potensial terendah dalam daftar masih sekitar 0,21 V di atas batas 1,229 V pada pH 0, sehingga log tetapannya diperkirakan sekitar 4 × 0,21/0,059 atau 14.

**Penyelesaian.** (a) Pada pH 0 kedua batas adalah 1,229 dan 0,000 V. Pada pH 7, kurangkan 0,41412 V dari masing-masing nilai untuk memperoleh **0,815 dan −0,414 V**. Pada pH 14 kedua batas menjadi 0,401 dan −0,828 V. Selisihnya tetap 1,229 V.

(b) Untuk ion yang menerima satu elektron, empat ion diperlukan per O₂. Contohnya 4Ce⁴⁺ + 2H₂O → 4Ce³⁺ + O₂ + 4H⁺. Untuk serium dalam sulfat, 4 × (1,44 − 1,229)/0,05916 = 14,27. Dalam perklorat hasilnya 31,85. Untuk kobalt kita peroleh 46,72.

Permanganat menerima lima elektron per ion, dan kelipatan persekutuan terkecil dari empat dan lima adalah dua puluh. Penjumlahan setengah reaksi memberi 4MnO₄⁻ + 12H⁺ → 4Mn²⁺ + 5O₂ + 6H₂O. Untuk reaksi ini log *K* = 20 × (1,507 − 1,229)/0,05916 = **93,98**. Agar setara dengan pembentukan satu mol O₂, bagi seluruh koefisien dan log *K* dengan lima. Hasilnya **18,80**. Jadi pada dasar yang sama, keempat nilai log tetapan berturut-turut sekitar **14, 32, 19 dan 47**.

**Memahami hasil.** (c) Semua tetapan sangat besar, jadi secara termodinamika keempat oksidator seharusnya menguraikan air. Namun, tetapan tidak memberi tahu berapa banyak oksidator yang akan terurai selama satu titrasi. Pembentukan oksigen melibatkan pembentukan ikatan O–O dan beberapa langkah perpindahan elektron, sehingga laju keseluruhannya dapat sangat kecil. Larutan Ce(IV) dalam sulfat dan larutan permanganat dapat digunakan bila kadarnya cukup stabil selama analisis. Cahaya dan keberadaan MnO₂ dapat mempercepat penguraian permanganat. Co(III) tanpa ligan penstabil jauh lebih sulit dipertahankan dalam air.

Untuk menguji kestabilan suatu titran, bandingkan hasil pembakuannya pada waktu yang berbeda; percobaan itu memberi informasi yang tidak tersedia dari *E*° saja. Di permukaan elektrode pun, pembentukan gas belum tentu segera terlihat saat kita melampaui batas termodinamika. Di subbab 12.10 kita akan memperhitungkan tambahan tegangan yang diperlukan agar arus mencapai nilai tertentu.
:::

::: {.kuis}
**Kuis cepat 12.4**

(a) Hitung potensial elektrode perak dalam AgNO₃ 0,0050 M. (b) Tuliskan persamaan Nernst untuk Cr₂O₇²⁻/Cr³⁺ dan hitung berapa volt *E* berubah per satuan pH.
:::
