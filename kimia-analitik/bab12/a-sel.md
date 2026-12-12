# Bab 12 Sel Elektrokimia dan Potensial Elektrode

Pada tahun 1934 Glen Joseph, kimiawan di organisasi petani jeruk California, datang ke kantor teman sekelasnya dulu, Arnold Beckman, yang saat itu mengajar di California Institute of Technology. Joseph punya masalah dengan lemon. Sari lemon yang tidak laku dijual sebagai buah diolah menjadi asam sitrat dan pektin, dan untuk mengawetkannya ditambahkan belerang dioksida. Pabrik perlu mengukur keasaman sari itu, tetapi SO₂ memucatkan zat warna indikator, sehingga cara Bab 9 gagal. Elektrode hidrogen, cara listrik yang paling dipercaya saat itu, juga rusak oleh SO₂. Tersisa satu kemungkinan: elektrode kaca, yang sudah dikenal sejak 1909 tetapi memberi sinyal yang begitu lemah sehingga hampir tidak dapat diukur dengan alat biasa.

Beckman memecahkan masalahnya dengan rangkaian penguat tabung hampa, membungkus semuanya dalam kotak kayu, dan menyebutnya *acidimeter*. Joseph segera meminta satu lagi. Dalam beberapa tahun alat itu menjadi pH meter komersial pertama, dan hari ini hampir setiap laboratorium kimia di dunia memilikinya. Tetapi pertanyaan fisiknya tetap menarik: mengapa sebuah membran kaca tipis menghasilkan beda potensial yang sebanding dengan pH? Mengapa sinyalnya hanya sekitar 59 mV per satuan pH, dan mengapa alat sebaik apa pun masih harus dikalibrasi setiap hari dengan bufer?

Bab ini membangun jawabannya dari dasar. Kita mulai dari reaksi redoks dan setengah reaksi (subbab 12.1), sel galvani dan sel elektrolisis (subbab 12.2), lalu potensial elektrode baku (subbab 12.3) dan persamaan Nernst (subbab 12.4), yang menjadi poros seluruh bab. Kita melihat mengapa potensial "baku" jarang berlaku dalam larutan nyata dan menggantinya dengan potensial formal (subbab 12.5), lalu memakai potensial untuk menghitung tetapan kesetimbangan (subbab 12.6). Bagian kedua adalah alat ukurnya: elektrode pembanding dan indikator (subbab 12.7), elektrode kaca (subbab 12.8), dan elektrode selektif ion (subbab 12.9). Bab ditutup dengan dua cara yang memakai arus listrik itu sendiri sebagai pereaksi: elektrogravimetri (subbab 12.10) dan kulometri (subbab 12.11).

Satu peringatan sejak awal. Ada dua jenis pengukuran listrik di bab ini yang sering tercampur. Dalam **potensiometri**, kita mengukur beda potensial sel **tanpa** arus yang berarti; sel berada dalam kesetimbangan, dan persamaan Nernst berlaku. Dalam **elektrogravimetri** dan **kulometri**, kita sengaja mengalirkan arus untuk mengubah analit; di sana muncul hambatan, polarisasi, dan lewat-tegangan yang tidak dikenal oleh persamaan Nernst. Selalu tanyakan: apakah ada arus yang mengalir?

::: {.kuis}
**Pertanyaan pembuka**

1. Pada sel galvani, elektron mengalir di kawat dari anode ke katode. Apa yang membawa muatan di dalam larutan, dan mengapa sel memerlukan jembatan garam?
2. Potensial elektrode hidrogen baku ditetapkan nol. Apakah ini berarti potensial elektrode yang lain dapat diukur secara mutlak?
3. Mengapa potensial elektrode berubah 59 mV untuk setiap perubahan aktivitas sepuluh kali pada 25 °C, dan mengapa angka itu dibagi *n*?
4. Potensial baku Fe³⁺/Fe²⁺ adalah 0,771 V, tetapi dalam HCl 1 M terukur 0,70 V dan dalam asam fosfat 0,44 V. Apa yang berubah?
5. Mengapa pH meter harus dikalibrasi dengan dua bufer, dan mengapa pH meter yang baik pun hanya dapat dipercaya sampai sekitar 0,02 satuan pH?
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
8. menjelaskan cara kerja elektrode kaca, mengkalibrasi pH meter, dan menilai galatnya;
9. memakai elektrode selektif ion, kurva kalibrasi, adisi standar, dan koefisien selektivitas;
10. merancang pemisahan elektrogravimetri dan menghitung hasil kulometri dengan hukum Faraday.
:::

::: {.mat}
**Prasyarat**

Bilangan oksidasi dan penyetaraan reaksi; Δ*G*° = −*RT* ln *K* dan aktivitas (subbab 4.2 dan 4.13); pH dan bufer (Bab 5); kurva titrasi pengendapan dan pAg (Bab 10); kompleks dan koefisien α (Bab 11). Potensial baku dan formal dari Lampiran E pada 25 °C. Konstanta: *F* = 96 485 C/mol, *R* = 8,314 J/(mol·K); pada 25 °C (*RT* ln 10)/*F* = 0,05916 V.
:::

## 12.1 Reaksi redoks dan setengah reaksi

**Reaksi redoks** adalah reaksi pemindahan elektron. Zat yang menerima elektron **tereduksi** dan disebut **oksidator** (pengoksidasi); zat yang melepas elektron **teroksidasi** dan disebut **reduktor**. Karena elektron tidak hilang ke mana-mana, setiap reaksi redoks dapat dipecah menjadi dua **setengah reaksi**, satu reduksi dan satu oksidasi, yang jumlah elektronnya sama.

Pemecahan ini bukan sekadar trik penyetaraan. Ia mencerminkan kemungkinan fisik yang membuat seluruh bab ini ada: kedua setengah reaksi dapat dikerjakan di **tempat yang berbeda**, dihubungkan oleh kawat yang membawa elektron. Bila Ce⁴⁺ dan Fe²⁺ dicampur dalam satu gelas, elektron berpindah langsung dan kita tidak dapat mengukurnya. Bila Ce⁴⁺ berada di satu gelas dan Fe²⁺ di gelas lain, elektron harus lewat kawat, dan kita dapat mengukur arus serta "dorongan" listriknya.

Setengah reaksi dalam buku ini selalu ditulis sebagai **reduksi**, dengan elektron di ruas kiri, mengikuti konvensi IUPAC:

$$\text{MnO}_4^- + 8\,\text{H}^+ + 5e^- \rightleftharpoons \text{Mn}^{2+} + 4\,\text{H}_2\text{O}$$

$$\text{Fe}^{3+} + e^- \rightleftharpoons \text{Fe}^{2+}$$

::: {.contoh}
**Contoh 12.1 · Menyetarakan reaksi permanganat dengan besi(II)**

Tuliskan reaksi lengkap permanganat dengan Fe²⁺ dalam asam, lalu periksa neraca muatannya.

**Perkiraan.** Permanganat menerima lima elektron, Fe²⁺ melepas satu. Perlu lima Fe²⁺ untuk setiap MnO₄⁻.

**Penyelesaian.** Kalikan setengah reaksi besi dengan lima dan balik arahnya (oksidasi): 5Fe²⁺ → 5Fe³⁺ + 5e⁻. Jumlahkan dengan setengah reaksi permanganat; elektron saling menghapus:

$$\text{MnO}_4^- + 5\,\text{Fe}^{2+} + 8\,\text{H}^+ \longrightarrow \text{Mn}^{2+} + 5\,\text{Fe}^{3+} + 4\,\text{H}_2\text{O}$$

Muatan kiri: −1 + 10 + 8 = +17. Muatan kanan: +2 + 15 = +17. Setara.

**Memahami hasil.** Delapan proton dikonsumsi untuk setiap permanganat. Reaksi ini memerlukan asam yang cukup dan, seperti akan kita lihat di subbab 12.4, potensialnya sangat bergantung pada pH. Perbandingan 1 : 5 adalah dasar perhitungan titrasi permanganometri di Bab 13.
:::

::: {.kuis}
**Kuis cepat 12.1**

(a) Setarakan reaksi dikromat dengan Fe²⁺ dalam asam. (b) Mengapa setengah reaksi ditulis sebagai reduksi dan dengan "⇌", bukan "→"?
:::

## 12.2 Sel galvani dan sel elektrolisis

**Sel elektrokimia** terdiri atas dua **elektrode** (penghantar elektron, biasanya logam atau grafit) yang tercelup dalam **elektrolit** (penghantar ion), dihubungkan dari luar oleh kawat. Elektrode tempat reduksi terjadi disebut **katode**; tempat oksidasi, **anode**. Definisi ini berlaku untuk semua sel, apa pun tandanya.

- **Sel galvani** (sel volta) menghasilkan energi listrik dari reaksi yang berlangsung spontan. Baterai adalah sel galvani.
- **Sel elektrolisis** memerlukan sumber listrik dari luar untuk menjalankan reaksi yang tidak spontan, misalnya penyepuhan logam atau penguraian air.

Di dalam larutan, muatan dibawa **ion**, bukan elektron. Bila kedua elektrode berada dalam larutan yang berbeda, kedua larutan dihubungkan oleh **jembatan garam**: tabung berisi elektrolit pekat (biasanya KCl atau KNO₃) yang membiarkan ion lewat tetapi mencegah kedua larutan bercampur. Tanpa jembatan, larutan di sekitar anode segera bermuatan positif dan di sekitar katode negatif, dan aliran elektron berhenti.

**Notasi sel** menuliskan anode di kiri dan katode di kanan; garis tegak "|" menandai batas fase, dan garis ganda "‖" menandai jembatan garam. Sel Daniell, misalnya:

$$\text{Zn(s)}\,|\,\text{ZnSO}_4(aq)\,\|\,\text{CuSO}_4(aq)\,|\,\text{Cu(s)}$$

**Potensial sel** didefinisikan sebagai potensial elektrode kanan dikurangi elektrode kiri:

$$E_\text{sel} = E_\text{kanan} - E_\text{kiri} = E_\text{katode} - E_\text{anode} \qquad \text{(12.1)}$$

Bila *E*sel positif, reaksi sel seperti tertulis (reduksi di kanan) berlangsung spontan, dan sel adalah sel galvani. Hubungannya dengan energi bebas:

$$\Delta G = -nFE_\text{sel} \qquad \text{(12.2)}$$

dengan *n* jumlah mol elektron yang dipindahkan per mol reaksi dan *F* tetapan Faraday, 96 485 C/mol. Sel adalah cara mengukur Δ*G* reaksi kimia secara langsung, dengan voltmeter.

::: {.contoh}
**Contoh 12.2 · Sel Daniell**

Hitung *E*° sel Daniell dan Δ*G*° reaksinya. *E*° Cu²⁺/Cu = 0,3419 V; Zn²⁺/Zn = −0,762 V.

**Perkiraan.** Sekitar 0,34 + 0,76 = 1,1 V; Δ*G* ≈ −2 × 96 500 × 1,1 ≈ −210 kJ/mol.

**Penyelesaian.** *E*°sel = 0,3419 − (−0,762) = **1,104 V**. Δ*G*° = −2 × 96 485 × 1,104 = **−213 kJ/mol** (reaksi Zn + Cu²⁺ → Zn²⁺ + Cu).

**Memahami hasil.** Potensial adalah besaran **intensif**: menggandakan semua koefisien reaksi menggandakan Δ*G* dan *n*, tetapi *E* tetap 1,104 V. Itulah mengapa sebuah baterai kecil dan besar dari kimia yang sama memiliki tegangan yang sama; yang berbeda adalah jumlah muatan yang dapat dialirkannya.
:::

Bila sel Daniell dihubungkan ke sumber listrik yang tegangannya lebih besar dari 1,104 V dengan arah berlawanan, reaksinya berbalik: tembaga larut dan seng mengendap. Sel yang sama menjadi sel elektrolisis. Elektrode tempat seng mengendap sekarang adalah katode.

::: {.kuis}
**Kuis cepat 12.2**

(a) Tuliskan notasi sel untuk reaksi 2Ag⁺ + Cu → 2Ag + Cu²⁺ dan hitung *E*°sel. (b) Dalam sel galvani, ke arah mana anion bergerak di jembatan garam?
:::

## 12.3 Potensial elektrode baku dan elektrode hidrogen baku

Kita hanya dapat mengukur **beda** potensial antara dua elektrode; potensial satu elektrode secara mutlak tidak dapat diukur. Karena itu dipilih satu elektrode acuan yang potensialnya **ditetapkan** nol: **elektrode hidrogen baku** (SHE, *standard hydrogen electrode*), yaitu lempeng platina berlapis hitam platina yang dicelupkan ke larutan dengan aktivitas H⁺ satu dan dialiri gas H₂ bertekanan 1 bar:

$$2\,\text{H}^+(aq, a = 1) + 2e^- \rightleftharpoons \text{H}_2(g, 1\ \text{bar}) \qquad E^\circ = 0 \ \text{V}$$

**Potensial elektrode** suatu setengah reaksi adalah potensial sel bila elektrode itu berada di kanan dan SHE di kiri. Bila semua pereaksi dan hasilnya berada pada aktivitas satu (zat padat murni, cairan murni, gas 1 bar), potensial itu disebut **potensial elektrode baku** *E*°. Lampiran E memuat daftarnya, diurutkan dari oksidator terkuat (F₂, *E*° = 2,866 V) sampai reduktor terkuat (Li, *E*° = −3,040 V).

Cara membaca tabel:

- Makin positif *E*°, makin kuat zat di **kiri** setengah reaksi sebagai oksidator.
- Oksidator dapat mengoksidasi reduktor dari setengah reaksi yang *E*°-nya lebih rendah. Ce⁴⁺ (1,72 V) mengoksidasi Fe²⁺ (0,771 V); Fe³⁺ tidak dapat mengoksidasi Ce³⁺.
- *E*° tidak berubah bila setengah reaksi dikalikan suatu bilangan (besaran intensif).

**Menggabungkan setengah reaksi.** Dua setengah reaksi dapat dijumlahkan menjadi setengah reaksi ketiga, tetapi potensialnya **tidak** dijumlahkan langsung. Yang dijumlahkan adalah Δ*G*° = −*nFE*°, karena energi bebas bersifat aditif.

::: {.contoh}
**Contoh 12.3 · *E*° Cu⁺/Cu dari dua setengah reaksi lain**

Dari Cu²⁺ + 2e⁻ ⇌ Cu (*E*° = 0,3419 V) dan Cu²⁺ + e⁻ ⇌ Cu⁺ (*E*° = 0,153 V), hitung *E*° untuk Cu⁺ + e⁻ ⇌ Cu.

**Perkiraan.** Kesalahan yang menggoda adalah 0,3419 − 0,153 = 0,19 V. Karena *n* berbeda, hasil sebenarnya harus lebih besar: bobot setengah reaksi dua elektron lebih besar.

**Penyelesaian.** Kurangkan reaksi kedua dari yang pertama: (Cu²⁺ + 2e⁻ → Cu) − (Cu²⁺ + e⁻ → Cu⁺) = Cu⁺ + e⁻ → Cu. Dalam energi bebas: Δ*G*°₃ = Δ*G*°₁ − Δ*G*°₂, atau −1·*FE*°₃ = −2*F*(0,3419) + 1·*F*(0,153). Jadi *E*°₃ = 2 × 0,3419 − 0,153 = **0,531 V** (tabel: 0,521 V; selisihnya berasal dari pembulatan kompilasi yang berbeda).

**Memahami hasil.** Karena *E*°(Cu⁺/Cu) = 0,53 V lebih besar dari *E*°(Cu²⁺/Cu⁺) = 0,15 V, ion Cu⁺ adalah oksidator yang lebih kuat terhadap dirinya sendiri: dua Cu⁺ bereaksi menjadi Cu dan Cu²⁺ (disproporsionasi). Itulah sebabnya Cu⁺ tidak stabil dalam air kecuali distabilkan oleh ligan atau endapan, seperti CuI pada iodometri tembaga di Bab 13.
:::

::: {.kuis}
**Kuis cepat 12.3**

(a) Dari Lampiran E, susun Ce⁴⁺, Fe³⁺, I₃⁻, dan Sn⁴⁺ menurut kekuatan oksidatornya. (b) Mengapa potensial setengah reaksi tidak boleh dijumlahkan langsung bila jumlah elektronnya berbeda?
:::

## 12.4 Persamaan Nernst

Potensial baku hanya berlaku bila semua aktivitas satu. Untuk setengah reaksi umum

$$a\,\text{A} + b\,\text{B} + \cdots + ne^- \rightleftharpoons c\,\text{C} + d\,\text{D} + \cdots$$

potensialnya pada keadaan sembarang diberikan oleh **persamaan Nernst**:

$$E = E^\circ - \frac{RT}{nF}\ln\frac{a_\text{C}^c\,a_\text{D}^d\cdots}{a_\text{A}^a\,a_\text{B}^b\cdots} = E^\circ - \frac{0{,}05916}{n}\log Q \quad (25\ ^\circ\text{C}) \qquad \text{(12.3)}$$

Persamaan ini tidak memerlukan postulat baru. Ia hanyalah Δ*G* = Δ*G*° + *RT* ln *Q* (subbab 4.2) yang dibagi −*nF*. Seluruh potensiometri adalah termodinamika yang diukur dengan voltmeter.

Tiga hal yang harus diperhatikan dalam memakainya:

- *Q* memakai aktivitas; dalam praktik kita memakai konsentrasi molar untuk zat terlarut dan tekanan (bar) untuk gas, dan memasukkan perbedaannya ke potensial formal (subbab 12.5). Zat padat murni, cairan murni, dan pelarut beraktivitas satu.
- Faktor 0,05916 V berlaku pada 25 °C; ia sebanding dengan suhu mutlak (54,2 mV pada 0 °C, 61,5 mV pada 37 °C).
- Proton dan hidroksida yang muncul dalam setengah reaksi **ikut** masuk ke *Q*. Banyak potensial redoks sangat bergantung pada pH.

::: {.ilmuwan}
**Jejak ilmuwan · Nernst dan "tekanan larut"**

Walther Nernst (1864–1941) baru berusia 25 tahun ketika pada 1889 ia menerbitkan, dari laboratorium Wilhelm Ostwald di Leipzig, teori potensial elektrode yang kini memakai namanya. Gambarannya masih mekanis: logam mempunyai "tekanan larut" yang mendorong ion masuk ke larutan, dan ion dalam larutan mempunyai tekanan osmotik yang mendorong balik; potensial muncul ketika kedua tekanan setimbang. Gambar fisis itu kemudian ditinggalkan, tetapi persamaannya bertahan karena ia sebenarnya hanyalah bentuk listrik dari hukum kesetimbangan. Nernst kemudian memberi kimia hukum ketiga termodinamika dan menerima Hadiah Nobel Kimia 1920.

*Pelajaran untuk kita:* model fisis yang salah dapat menghasilkan persamaan yang benar, bila persamaan itu sebenarnya memaksakan sesuatu yang lebih dalam, di sini termodinamika. Ketika kamu memakai persamaan Nernst, kamu tidak sedang mempercayai "tekanan larut"; kamu sedang memakai Δ*G* = Δ*G*° + *RT* ln *Q*.
:::

::: {.contoh}
**Contoh 12.4 · Permanganat bergantung pada pH**

Hitung potensial elektrode platina dalam larutan yang mengandung MnO₄⁻ 0,010 M dan Mn²⁺ 0,0010 M pada pH 0, 1, 2, 3, dan 5.

**Perkiraan.** *Q* = [Mn²⁺]/([MnO₄⁻][H⁺]⁸). Setiap kenaikan satu satuan pH mengalikan *Q* dengan 10⁸, sehingga *E* turun 8 × 0,05916/5 = 0,095 V per satuan pH.

**Penyelesaian.** *E* = 1,507 − (0,05916/5) log(0,0010/(0,010 × [H⁺]⁸)):

| pH | 0 | 1 | 2 | 3 | 5 |
|---|---|---|---|---|---|
| *E* (V) | 1,519 | 1,424 | 1,330 | 1,235 | 1,046 |

**Memahami hasil.** Dari pH 0 ke pH 5 permanganat kehilangan hampir 0,5 V daya oksidasinya: pada pH 5 ia lebih lemah dari dikromat dalam asam kuat. Karena itu titrasi permanganometri selalu dikerjakan dalam asam sulfat sekitar 1 M. Perhatikan juga bahwa perbandingan [MnO₄⁻]/[Mn²⁺] sepuluh kali hanya menggeser *E* sebesar 0,012 V; pH jauh lebih menentukan.
:::

**Potensial sel dari persamaan Nernst.** Untuk sel, hitung *E* setiap elektrode dengan persamaan Nernst sebagai reduksi, lalu pakai persamaan (12.1). Cara ini lebih aman dari menuliskan satu persamaan Nernst untuk reaksi sel, karena setiap elektrode diperlakukan dengan setengah reaksinya sendiri.

::: {.contoh}
**Contoh 12.5 · Sel dengan konsentrasi tidak baku**

Hitung potensial sel Zn | Zn²⁺ (0,10 M) ‖ Cu²⁺ (0,0010 M) | Cu.

**Perkiraan.** Perbandingan [Zn²⁺]/[Cu²⁺] = 100 mendorong reaksi balik, sehingga *E* turun dari 1,104 V sebesar (0,05916/2) × 2 ≈ 0,06 V.

**Penyelesaian.** *E*kanan = 0,3419 − (0,05916/2) log(1/0,0010) = 0,3419 − 0,0887 = 0,2532 V. *E*kiri = −0,762 − (0,05916/2) log(1/0,10) = −0,762 − 0,0296 = −0,7916 V. *E*sel = 0,2532 − (−0,7916) = **1,045 V**.

**Memahami hasil.** Konsentrasi yang berubah seratus kali hanya mengubah potensial sel 0,059 V. Ini sisi lain dari kepekaan logaritma: potensiometri dapat mengukur aktivitas pada rentang sepuluh pangkat lebih, tetapi setiap milivolt galat pengukuran berarti galat konsentrasi sekitar 4 % untuk *n* = 1 dan 8 % untuk *n* = 2 (subbab 12.9).
:::

::: {.otak}
**Otak-atik: 59 milivolt, dibagi *n***

Hitung pergeseran potensial elektrode Fe³⁺/Fe²⁺ bila [Fe³⁺]/[Fe²⁺] = 100; 10; 1; 0,1; 0,01. Hasilnya: 0,653; 0,712; 0,771; 0,830; 0,889 V. Setiap perubahan sepuluh kali menggeser 59,2 mV. Untuk Cu²⁺/Cu (*n* = 2), pergeseran per dekade hanya 29,6 mV; untuk ion bermuatan tiga yang diukur dengan elektrode selektif, 19,7 mV.

Mengapa dibagi *n*? Karena *RT* ln *Q* adalah energi per mol reaksi, sedangkan potensial adalah energi per coulomb. Bila setiap reaksi memindahkan dua elektron, energi yang sama terbagi pada dua kali lebih banyak muatan. Akibat praktisnya besar: elektrode untuk ion bermuatan dua (Ca²⁺, Cu²⁺) dua kali kurang peka dari elektrode untuk ion bermuatan satu (H⁺, Na⁺, F⁻). Potensiometri ion bervalensi tinggi selalu lebih sulit.
:::

::: {.kuis}
**Kuis cepat 12.4**

(a) Hitung potensial elektrode perak dalam AgNO₃ 0,0050 M. (b) Tuliskan persamaan Nernst untuk Cr₂O₇²⁻/Cr³⁺ dan hitung berapa volt *E* berubah per satuan pH.
:::
