# Bab 15 Distilasi

Pada bulan September 2008 rumah sakit di beberapa provinsi Tiongkok menerima bayi dengan batu ginjal. Batu ginjal pada bayi hampir tidak pernah terjadi, dan semua bayi itu minum susu formula dari merek yang sama. Penyelidikan menemukan penyebabnya: di sepanjang rantai pasok, susu segar diencerkan dengan air, lalu ditambah **melamin**, senyawa industri untuk membuat plastik dan lem. Sekitar 300 000 anak sakit dan sedikitnya enam bayi meninggal.

Mengapa melamin? Karena pabrik dan pengepul susu menilai mutu susu dari kadar proteinnya, dan kadar protein diukur dengan metode yang hampir berumur 125 tahun: **metode Kjeldahl**. Metode ini tidak mengukur protein. Ia mengubah semua nitrogen dalam sampel menjadi amonium, **mendistilasi** amonia ke dalam larutan penangkap, lalu menitrasinya. Kadar nitrogen dikalikan sebuah faktor, dan hasilnya disebut "protein". Melamin mengandung dua pertiga nitrogen. Sedikit melamin membuat susu encer terlihat seperti susu bermutu.

Ada dua pelajaran di balik peristiwa ini. Pertama, distilasi adalah salah satu pemisahan analitis tertua dan paling banyak dipakai, sampai sekarang, karena satu sifat sederhana: amonia menguap dan matriksnya tidak. Kedua, setiap pemisahan hanya memisahkan **menurut sifat yang dimanfaatkannya**. Distilasi Kjeldahl memisahkan zat yang dapat menghasilkan amonia, bukan protein. Berapa melamin yang diperlukan untuk menipu analisis, dan bagaimana analis seharusnya berpikir? Kita akan menjawabnya di akhir bab.

Bab ini dimulai dari tekanan uap zat murni (subbab 15.1), lalu campuran ideal dan diagram suhu–komposisi (subbab 15.2). Satu angka, **volatilitas relatif**, ternyata menentukan seberapa mudah dua zat dipisahkan (subbab 15.3). Dengan angka itu kita menganalisis distilasi sederhana (subbab 15.4), distilasi fraksional dan pelat teoretis (subbab 15.5), serta jumlah pelat minimum dan refluks (subbab 15.6). Lalu kita melihat batas-batasnya: azeotrop (subbab 15.7), zat yang terurai sebelum mendidih (distilasi vakum, subbab 15.8), dan zat yang tidak larut dalam air (distilasi uap, subbab 15.9). Bab ditutup dengan distilasi sebagai alat analisis: Kjeldahl, sianida, fluorida, dan minyak atsiri (subbab 15.10).

Satu peringatan sejak awal. Distilasi sering dibayangkan sebagai "zat yang titik didihnya lebih rendah keluar lebih dulu, murni". Itu tidak benar. Uap di atas campuran yang mendidih **selalu** mengandung kedua komponen; ia hanya lebih kaya komponen yang lebih atsiri. Setiap distilasi adalah pengayaan, bukan pemurnian sekali jadi, persis seperti satu tahap kesetimbangan di Bab 14.

::: {.kuis}
**Pertanyaan pembuka**

1. Mengapa air mendidih di bawah 100 °C di dataran tinggi, dan berapa kira-kira titik didihnya pada 600 mmHg?
2. Bila campuran benzena dan toluena 1 : 1 dididihkan, apakah uap pertama berupa benzena murni?
3. Mengapa alkohol 96 % tidak dapat dijadikan alkohol mutlak dengan distilasi biasa, berapa pun tinggi kolomnya?
4. Bagaimana minyak atsiri yang titik didihnya di atas 200 °C dapat didistilasi bersama air pada suhu di bawah 100 °C?
5. Mengapa metode Kjeldahl tertipu oleh melamin, sedangkan uji protein lain belum tentu?
6. Apa persamaan antara satu pelat dalam kolom distilasi dan satu ekstraksi dalam corong pisah?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. menghitung tekanan uap dan titik didih pada tekanan lain dengan persamaan Clausius–Clapeyron atau Antoine;
2. memakai hukum Raoult dan Dalton untuk menghitung titik didih dan komposisi uap campuran ideal;
3. menghitung volatilitas relatif dan memakainya untuk meramalkan pengayaan satu tahap;
4. menghitung komposisi distilat dan residu pada distilasi sederhana dengan persamaan Rayleigh;
5. menghitung jumlah pelat teoretis minimum (Fenske), perbandingan refluks minimum, dan HETP;
6. menjelaskan azeotrop dan cara melampauinya;
7. memperkirakan titik didih pada tekanan rendah dan komposisi distilat pada distilasi uap;
8. menghitung kadar nitrogen dan protein dari distilasi Kjeldahl, dan menilai keterbatasannya.
:::

::: {.mat}
**Prasyarat**

Kesetimbangan dan tetapan kesetimbangan (Bab 4); titrasi asam basa dan indikator (Bab 9); faktor perolehan kembali dan satu tahap kesetimbangan antara dua fase (subbab 14.2 dan 14.9); hukum gas ideal, tekanan parsial, dan energi Gibbs dari kimia dasar. Logaritma natural dan persamaan dengan eksponen.
:::

## 15.1 Tekanan uap dan titik didih

Dalam wadah tertutup, sebagian molekul cairan selalu cukup berenergi untuk lepas ke fase gas, dan sebagian molekul gas kembali ke cairan. Ketika kedua laju sama, tekanan gas di atas cairan tetap: itulah **tekanan uap** *p*\*. Ia hanya bergantung pada zat dan suhu, tidak pada berapa banyak cairan atau besar wadah. Cairan **mendidih** ketika tekanan uapnya sama dengan tekanan luar; **titik didih normal** adalah suhu ketika *p*\* = 1 atm = 760 mmHg.

Mengapa tekanan uap naik tajam dengan suhu? Fraksi molekul yang energinya cukup untuk lepas mengikuti faktor Boltzmann exp(−Δ*H*uap/*RT*). Bila entalpi penguapan dianggap tetap, hasilnya adalah persamaan **Clausius–Clapeyron**:

$$\ln \frac{p_2^*}{p_1^*} = -\frac{\Delta H_\text{uap}}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right) \qquad \text{(15.1)}$$

Grafik ln *p*\* terhadap 1/*T* adalah garis lurus dengan kemiringan −Δ*H*uap/*R*. Untuk ketelitian lebih tinggi dalam rentang suhu terbatas, para insinyur memakai persamaan empiris **Antoine**, log *p*\* = *A* − *B*/(*C* + *t*), dengan tetapan *A*, *B*, *C* yang ditabelkan untuk ribuan zat. Dengan tetapan Antoine baku, titik didih normal yang dihitung adalah 100,00 °C untuk air, 78,3 °C untuk etanol, 80,1 °C untuk benzena, dan 110,6 °C untuk toluena; pada 25 °C, tekanan uap air 23,7 mmHg dan pada 95 °C 634 mmHg.

Ada satu aturan kasar yang sangat berguna, **aturan Trouton**: untuk banyak cairan yang tidak membentuk ikatan hidrogen, Δ*H*uap/*T*b ≈ 88 J mol⁻¹ K⁻¹. Artinya, dari titik didih normal saja kita dapat memperkirakan Δ*H*uap, lalu memakai persamaan (15.1) untuk tekanan lain. Kita akan memakai jalan pintas ini di subbab 15.8 dan 15.9.

::: {.contoh}
**Contoh 15.1 · Mendidihkan air di dataran tinggi**

Di dataran tinggi Dieng, tekanan udara sekitar 600 mmHg. Dengan Δ*H*uap air 40,7 kJ/mol, perkirakan titik didih air di sana. Bandingkan dengan hasil persamaan Antoine (93,5 °C).

**Perkiraan.** Pada 95 °C tekanan uap air 634 mmHg, sedikit di atas 600 mmHg. Jadi titik didihnya sedikit di bawah 95 °C, kira-kira 93 °C.

**Penyelesaian.** Dari persamaan (15.1) dengan *T*₁ = 373,15 K, *p*₁ = 760 mmHg, *p*₂ = 600 mmHg:

$$\frac{1}{T_2} = \frac{1}{373{,}15} - \frac{8{,}314}{40\,700}\ln\frac{600}{760} = 2{,}6799\times10^{-3} + 4{,}83\times10^{-5}$$

sehingga *T*₂ = 366,55 K = **93,4 °C**, hanya 0,1 °C dari hasil Antoine.

**Memahami hasil.** Penurunan tekanan 21 % hanya menurunkan titik didih 6,6 °C, karena tekanan uap naik secara eksponensial dengan suhu. Sebaliknya, menurunkan tekanan menjadi seperseratus dapat menurunkan titik didih lebih dari 100 °C (subbab 15.8). Clausius–Clapeyron dengan Δ*H*uap tetap cukup teliti untuk rentang beberapa puluh derajat; untuk rentang lebar, Δ*H*uap sendiri berubah dengan suhu.
:::

::: {.kuis}
**Kuis cepat 15.1**

(a) Dengan Δ*H*uap air 40,7 kJ/mol, berapa titik didih air pada 380 mmHg (setengah atmosfer)? (b) Mengapa air dan etanol menyimpang dari aturan Trouton, sedangkan benzena dan toluena tidak?
:::

## 15.2 Hukum Raoult dan diagram suhu–komposisi

Sekarang campurkan dua cairan yang molekulnya mirip, misalnya benzena (B) dan toluena (T). Bila interaksi B–T sama dengan interaksi B–B dan T–T, setiap molekul "tidak peduli" siapa tetangganya, dan kecenderungan setiap komponen untuk lepas ke uap hanya berkurang sebanding fraksi molnya di cairan. Itulah **hukum Raoult** untuk larutan ideal:

$$p_i = x_i\, p_i^* \qquad \text{(15.2)}$$

dengan *x*ᵢ fraksi mol komponen *i* dalam cairan. Tekanan total adalah jumlah tekanan parsial, dan menurut **hukum Dalton**, fraksi mol di dalam uap adalah

$$y_i = \frac{p_i}{P} = \frac{x_i\, p_i^*}{P} \qquad \text{(15.3)}$$

Inilah inti distilasi: karena *p*\*B > *p*\*T, uap lebih kaya benzena daripada cairannya. Pada 25 °C, campuran *x*B = 0,500 memiliki tekanan uap total 0,500 × 95,2 + 0,500 × 28,4 = 61,8 mmHg, dan uapnya mengandung *y*B = 47,6/61,8 = 0,770. Satu kali penguapan menaikkan fraksi benzena dari 0,50 menjadi 0,77, tetapi tidak menjadikannya murni.

Distilasi biasanya dilakukan pada tekanan tetap (1 atm), bukan pada suhu tetap. Maka yang berguna adalah **diagram suhu–komposisi** (diagram *T*–*x*–*y*). Untuk setiap *x*, cari suhu ketika *x*B*p*\*B(*T*) + (1 − *x*B)*p*\*T(*T*) = 760 mmHg: itulah **titik gelembung** (suhu mulai mendidih). Komposisi uap pada suhu itu dari persamaan (15.3) memberi kurva kedua, **kurva titik embun**. Untuk benzena–toluena pada 1 atm:

| *x*B (cairan) | 0 | 0,20 | 0,40 | 0,50 | 0,60 | 0,80 | 1 |
|---|---|---|---|---|---|---|---|
| *T* (°C) | 110,6 | 102,1 | 95,1 | 92,1 | 89,3 | 84,4 | 80,1 |
| *y*B (uap) | 0 | 0,376 | 0,622 | 0,714 | 0,791 | 0,911 | 1 |

<!-- GAMBAR NANTI: diagram T–x–y benzena–toluena pada 760 mmHg dari tabel di atas; kurva titik gelembung (bawah) dan titik embun (atas), daerah cair, dua fase, uap; garis horizontal (tie line) pada 92,1 °C dari x = 0,50 ke y = 0,714; anak tangga dua kali penguapan–pengembunan menuju benzena. -->

Bacalah diagram ini seperti peta. Campuran *x*B = 0,50 mulai mendidih pada 92,1 °C, dan uap pertamanya *y*B = 0,714. Bila uap itu diembunkan, kita mendapat cairan *x*B = 0,714, yang mendidih pada suhu lebih rendah dan menghasilkan uap yang lebih kaya lagi. Setiap pasangan "uapkan lalu embunkan" adalah satu anak tangga pada diagram, satu **tahap kesetimbangan**. Distilasi fraksional (subbab 15.5) hanyalah cara mengulang anak tangga ini secara otomatis di dalam satu kolom.

::: {.contoh}
**Contoh 15.2 · Titik gelembung dan uap pertama**

Campuran benzena–toluena dengan *x*B = 0,50 dipanaskan pada 1 atm. Tunjukkan bahwa titik gelembungnya 92,1 °C bila pada suhu itu *p*\*B = 1085 mmHg dan *p*\*T = 435 mmHg, lalu hitung komposisi uap pertama.

**Perkiraan.** Titik gelembung harus di antara titik didih kedua zat murni (80 dan 111 °C), lebih dekat ke benzena karena benzena lebih atsiri. Uap pertama harus lebih kaya benzena dari 0,50.

**Penyelesaian.** Tekanan total = 0,50 × 1085 + 0,50 × 435 = 542 + 218 = **760 mmHg**, jadi 92,1 °C memang titik gelembung. Uap pertama: *y*B = 542/760 = **0,714**, *y*T = 0,286.

**Memahami hasil.** Pada titik gelembung, tekanan uap benzena murni jauh di atas 1 atm, tetapi karena fraksi molnya hanya setengah, sumbangannya pas. Perhatikan juga bahwa suhu cairan naik selama distilasi: begitu benzena pergi lebih cepat, cairan menjadi lebih kaya toluena dan titik gelembungnya naik. Termometer yang perlahan naik adalah tanda campuran, bukan tanda alat rusak.
:::

::: {.otak}
**Otak-atik · Mengapa uap tidak pernah murni dalam satu langkah?**

Coba kerjakan dengan persamaan (15.3). Agar uap benzena murni (*y*B = 1), tekanan parsial toluena harus nol, artinya *x*T = 0: cairannya sendiri harus sudah benzena murni. Selama toluena ada di cairan, ia ikut menguap sebanding *x*T*p*\*T.

Sekarang ubah pertanyaannya: bagaimana bila *p*\*T sangat kecil, misalnya zat padat terlarut yang praktis tidak menguap (garam dalam air)? Maka *y*air ≈ 1 dan satu kali distilasi sudah memberi air hampir murni. Inilah alasan distilasi air, distilasi amonia dari larutan Kjeldahl, dan distilasi HCN dari limbah bekerja dalam satu tahap: komponen lainnya **tidak atsiri sama sekali**. Distilasi sulit hanya ketika kedua komponen sama-sama atsiri. Subbab berikutnya memberi ukuran "seberapa sama".
:::

::: {.kuis}
**Kuis cepat 15.2**

(a) Pada 25 °C, berapa fraksi mol benzena dalam uap di atas campuran *x*B = 0,20? Pakai *p*\*B = 95,2 dan *p*\*T = 28,4 mmHg. (b) Mengapa suhu cairan naik perlahan selama distilasi campuran?
:::

## 15.3 Volatilitas relatif

Perbandingan dua zat dalam uap dibagi perbandingannya dalam cairan disebut **volatilitas relatif**:

$$\alpha_\text{AB} = \frac{y_\text{A}/y_\text{B}}{x_\text{A}/x_\text{B}} = \frac{p_\text{A}^*}{p_\text{B}^*}\ \ \text{(larutan ideal)} \qquad \text{(15.4)}$$

Bandingkan dengan Bab 14: α adalah faktor pengayaan satu tahap, sama perannya dengan *D*A/*D*B pada ekstraksi. Untuk larutan ideal, α hanyalah perbandingan tekanan uap murni, yang berubah sedikit dengan suhu. Untuk benzena–toluena, α = 2,35 pada 110 °C dan 2,60 pada 80 °C; nilai rata-rata ≈ 2,5 cukup untuk perhitungan biasa.

Untuk campuran biner, persamaan (15.4) dapat ditulis ulang menjadi hubungan langsung antara uap dan cairan:

$$y = \frac{\alpha x}{1 + (\alpha - 1)x} \qquad \text{(15.5)}$$

dengan *x* dan *y* fraksi mol komponen yang lebih atsiri. Bila α = 1, *y* = *x* dan distilasi tidak memisahkan apa pun. Makin besar α, makin besar lompatan dari *x* ke *y* pada setiap tahap.

::: {.contoh}
**Contoh 15.3 · Seberapa besar satu tahap memperkaya?**

Dengan α = 2,5, hitung *y* untuk *x* = 0,10; 0,50; dan 0,90. Lalu jelaskan mengapa memurnikan dari 0,90 ke 0,99 jauh lebih sulit dari menaikkan 0,10 ke 0,50.

**Perkiraan.** Pada *x* kecil, penyebut ≈ 1, jadi *y* ≈ α*x* = 0,25. Pada *x* mendekati 1, *y* tidak dapat melebihi 1, jadi lompatannya pasti kecil.

**Penyelesaian.**

| *x* | 0,10 | 0,50 | 0,90 |
|---|---|---|---|
| *y* = 2,5*x*/(1 + 1,5*x*) | 0,217 | 0,714 | 0,957 |
| perbandingan A/B di cairan | 0,111 | 1,00 | 9,00 |
| perbandingan A/B di uap | 0,278 | 2,50 | 22,5 |

**Memahami hasil.** Dalam bentuk fraksi mol, lompatan terbesar terjadi di tengah (0,50 → 0,71) dan terkecil di ujung (0,90 → 0,96). Tetapi dalam bentuk **perbandingan**, setiap tahap selalu mengalikan A/B dengan 2,5, di mana pun posisinya. Inilah cara berpikir yang benar: untuk pergi dari A/B = 9 (90 %) ke A/B = 99 (99 %) diperlukan faktor 11, yaitu log 11/log 2,5 ≈ 2,6 tahap, sama banyaknya dengan pergi dari 0,10 ke 0,50 (faktor 9, ≈ 2,4 tahap). Kemurnian tinggi "mahal" karena setiap angka 9 tambahan di belakang koma meminta faktor sepuluh lagi.
:::

Bila larutan tidak ideal, α tidak sama dengan *p*\*A/*p*\*B, karena tekanan parsial menyimpang dari Raoult. Penyimpangan itu dinyatakan dengan **koefisien keaktifan** γ: *p*ᵢ = γᵢ*x*ᵢ*p*ᵢ\*, sehingga α = γA*p*\*A/(γB*p*\*B). Untuk etanol–air, γ etanol dalam air encer dapat lebih dari 5, karena molekul air lebih suka berikatan hidrogen satu sama lain daripada dengan gugus etil. Akibat paling dramatis dari penyimpangan ini adalah azeotrop (subbab 15.7).

::: {.kuis}
**Kuis cepat 15.3**

(a) Dari tabel subbab 15.2, hitung α benzena/toluena pada *x*B = 0,20 (*y*B = 0,376). (b) Dengan α = 1,05, berapa kali perbandingan A/B berlipat setelah 10 tahap kesetimbangan?
:::
