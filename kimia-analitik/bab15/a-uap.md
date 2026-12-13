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

::: {.strategi}
**Jalur baca · 15.1, 15.2, 15.3**

Distilasi memisahkan cairan berdasarkan kemudahan menguap, dan seluruh bab ini bertumpu pada satu kenyataan: uap di atas cairan yang mendidih lebih kaya akan komponen yang mudah menguap. Subbab 15.1 membahas tekanan uap dan titik didih, subbab 15.2 memakai hukum Raoult untuk menghitung komposisi cairan dan uap pada diagram suhu–komposisi, dan subbab 15.3 meringkas mudah-sukarnya pemisahan dalam satu angka, volatilitas relatif. Selalu bedakan komposisi cairan yang sedang mendidih dari komposisi uap yang baru terbentuk.

**Cek setelah contoh.** Pada diagram suhu–komposisi, ikuti satu garis suhu tetap dari kurva cairan ke kurva uap; uap harus lebih kaya akan komponen yang titik didihnya lebih rendah, kecuali pada azeotrop, tempat kedua komposisi sama.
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

Persamaan (15.1) juga dapat dibaca terbalik. Bila tekanan uap suatu zat diukur pada dua suhu, kemiringan garis ln *p*\* terhadap 1/*T* langsung memberi Δ*H*uap. Begitulah sebagian besar entalpi penguapan dalam tabel diperoleh: bukan dengan kalorimeter, tetapi dengan manometer dan termometer.

::: {.contoh}
**Contoh 15.2 · Entalpi penguapan dari dua pengukuran tekanan uap**

Tekanan uap benzena terukur 271 mmHg pada 50,0 °C dan 758 mmHg pada 80,0 °C. Hitung Δ*H*uap rata-rata dalam rentang ini, lalu periksa aturan Trouton dengan titik didih normal 80,1 °C.

**Perkiraan.** Tekanan naik hampir tiga kali dalam 30 °C. Untuk air, kenaikan serupa (dari 60 ke 95 °C, empat kali) memerlukan Δ*H*uap sekitar 40 kJ/mol; benzena tidak berikatan hidrogen, jadi Δ*H*uap-nya mungkin sekitar 30 kJ/mol.

**Penyelesaian.** Dari persamaan (15.1):

$$\Delta H_\text{uap} = \frac{R\ln(p_2/p_1)}{1/T_1 - 1/T_2} = \frac{8{,}314 \times \ln(758/271)}{1/323{,}15 - 1/353{,}15} = \frac{8{,}55}{2{,}63\times10^{-4}} = 32{,}5\ \text{kJ/mol}$$

Perbandingan Trouton: 32 500/353,25 = **92 J mol⁻¹ K⁻¹**, dekat dengan 88.

**Memahami hasil.** Nilai tabel pada titik didih adalah 30,7 kJ/mol, sedikit lebih kecil, karena Δ*H*uap berkurang ketika suhu naik (pada suhu kritis ia menjadi nol, sebab cairan dan uap tidak lagi berbeda). Garis "lurus" Clausius–Clapeyron sebenarnya sedikit melengkung; kemiringan rata-rata dari dua titik memberi Δ*H*uap rata-rata di rentang itu. Dengan cara yang sama, data air pada 60 dan 95 °C memberi 42,2 kJ/mol dan perbandingan Trouton 113, jauh di atas 88.
:::

Mengapa aturan Trouton berlaku untuk begitu banyak cairan? Perbandingan Δ*H*uap/*T*b adalah **entropi penguapan** pada titik didih. Ketika satu mol cairan berubah menjadi gas pada 1 atm, volumenya membesar sekitar seribu kali, dan pertambahan "kebebasan" molekul ini hampir sama untuk cairan apa pun yang molekulnya tidak saling mengikat secara khusus. Penyimpangan memberi informasi struktur. Cairan berikatan hidrogen (air, etanol) lebih teratur daripada cairan biasa, sehingga penguapannya membebaskan lebih banyak keteraturan: entropinya lebih besar (air sekitar 109–113, etanol sekitar 110–117). Sebaliknya, asam asetat menguap sebagian sebagai dimer berikatan hidrogen; ikatan itu tidak putus saat menguap, sehingga entropi penguapannya jauh di bawah 88. Jadi angka Trouton bukan sekadar jalan pintas: ia adalah alat diagnosis.

Satu catatan praktis. Cairan dapat dipanaskan di atas titik didihnya tanpa mendidih (**lewat-didih**, *superheating*), karena gelembung uap memerlukan inti untuk mulai terbentuk. Ketika akhirnya gelembung muncul, cairan mendidih tiba-tiba dan dapat menyembur (*bumping*). **Batu didih** berpori menyediakan inti gelembung itu. Dua aturannya: masukkan sebelum pemanasan (batu didih yang dimasukkan ke cairan panas dapat memicu didih mendadak), dan ganti setelah cairan pernah dingin, karena pori-porinya sudah terisi cairan.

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

![Gambar 15.1 Diagram suhu–komposisi benzena–toluena pada 760 mmHg, dihitung dari persamaan Antoine dengan anggapan larutan ideal. Garis hubung pada 92,1 °C menghubungkan cairan *x*B = 0,50 dengan uap pertamanya *y*B = 0,714; mengembunkan uap itu lalu menguapkannya lagi (anak tangga kedua, 86,4 °C) memberi uap *y*B = 0,864. Setiap anak tangga adalah satu "pelat teoretis".](fig/txy.png)

Bacalah diagram ini seperti peta. Campuran *x*B = 0,50 mulai mendidih pada 92,1 °C, dan uap pertamanya *y*B = 0,714. Bila uap itu diembunkan, kita mendapat cairan *x*B = 0,714, yang mendidih pada suhu lebih rendah dan menghasilkan uap yang lebih kaya lagi. Setiap pasangan "uapkan lalu embunkan" adalah satu anak tangga pada diagram, satu **tahap kesetimbangan**. Distilasi fraksional (subbab 15.5) hanyalah cara mengulang anak tangga ini secara otomatis di dalam satu kolom.

::: {.contoh}
**Contoh 15.3 · Titik gelembung dan uap pertama**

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

Diagram suhu–komposisi juga menjawab pertanyaan sebaliknya: bila kita mulai dari **uap** dan mendinginkannya, kapan tetes pertama muncul? Untuk uap berkomposisi *y*, tetes pertama terbentuk ketika jumlah *y*ᵢ*P*/*p*ᵢ\*(*T*) sama dengan 1 (jumlah fraksi mol di cairan yang setimbang harus 1). Suhu itu adalah **titik embun**. Di antara titik gelembung dan titik embun, sistem terdiri atas dua fase. Bila komposisi keseluruhan *z* dan pada suhu *T* cairan berkomposisi *x* serta uap berkomposisi *y*, neraca massa memberi fraksi mol yang berada di fase uap:

$$\frac{V}{F} = \frac{z - x}{y - x} \qquad \text{(15.4)}$$

Ini **aturan tuas**: pada garis horizontal di diagram, titik *z* membagi garis antara *x* dan *y* seperti titik tumpu tuas, dan jumlah setiap fase berbanding terbalik dengan jaraknya ke titik tumpu.

::: {.contoh}
**Contoh 15.4 · Titik embun dan aturan tuas**

(a) Uap benzena–toluena dengan *y*B = 0,50 didinginkan pada 1 atm. Pada 98,8 °C, *p*\*B = 1306 mmHg dan *p*\*T = 536 mmHg. Tunjukkan bahwa suhu ini titik embun, dan hitung komposisi tetes pertama. (b) Campuran *z*B = 0,50 dipanaskan sampai 95,0 °C, ketika cairan setimbang berkomposisi *x*B = 0,404 dan uapnya *y*B = 0,626. Berapa bagian campuran yang sudah menjadi uap?

**Perkiraan.** (a) Titik embun harus di atas titik gelembung campuran 1 : 1 (92,1 °C), karena uap 50 % benzena setimbang dengan cairan yang lebih miskin benzena. (b) 95 °C hanya sedikit di atas titik gelembung, jadi kurang dari separuh yang menguap.

**Penyelesaian.** (a) *x*B = 0,50 × 760/1306 = 0,291 dan *x*T = 0,50 × 760/536 = 0,709; jumlahnya **1,000**, jadi 98,8 °C memang titik embun. Tetes pertama berkomposisi *x*B = **0,29**. (b) *V*/*F* = (0,50 − 0,404)/(0,626 − 0,404) = **0,43**: 43 % mol campuran berada di uap.

**Memahami hasil.** Campuran 1 : 1 tidak mendidih pada satu suhu, tetapi dalam rentang 92,1–98,8 °C. Di dalam rentang itu, komposisi kedua fase ditentukan oleh suhu, sedangkan **jumlah** masing-masing ditentukan oleh aturan tuas. Pada 98 °C, 87 % sudah menjadi uap, dan cairan sisanya (*x*B = 0,31) sudah jauh lebih miskin benzena. Penguapan sebagian dalam satu langkah seperti ini (*flash*) adalah dasar kolom distilasi industri dan juga dasar analisis ruang-atas (*headspace*) pada kromatografi gas.
:::

::: {.kuis}
**Kuis cepat 15.2**

(a) Pada 25 °C, berapa fraksi mol benzena dalam uap di atas campuran *x*B = 0,20? Pakai *p*\*B = 95,2 dan *p*\*T = 28,4 mmHg. (b) Mengapa suhu cairan naik perlahan selama distilasi campuran?
:::

## 15.3 Volatilitas relatif

Perbandingan dua zat dalam uap dibagi perbandingannya dalam cairan disebut **volatilitas relatif**:

$$\alpha_\text{AB} = \frac{y_\text{A}/y_\text{B}}{x_\text{A}/x_\text{B}} = \frac{p_\text{A}^*}{p_\text{B}^*}\ \ \text{(larutan ideal)} \qquad \text{(15.5)}$$

Bandingkan dengan Bab 14: α adalah faktor pengayaan satu tahap, sama perannya dengan *D*A/*D*B pada ekstraksi. Untuk larutan ideal, α hanyalah perbandingan tekanan uap murni, yang berubah sedikit dengan suhu. Untuk benzena–toluena, α = 2,35 pada 110 °C dan 2,60 pada 80 °C; nilai rata-rata ≈ 2,5 cukup untuk perhitungan biasa.

Untuk campuran biner, persamaan (15.5) dapat ditulis ulang menjadi hubungan langsung antara uap dan cairan:

$$y = \frac{\alpha x}{1 + (\alpha - 1)x} \qquad \text{(15.6)}$$

dengan *x* dan *y* fraksi mol komponen yang lebih atsiri. Bila α = 1, *y* = *x* dan distilasi tidak memisahkan apa pun. Makin besar α, makin besar lompatan dari *x* ke *y* pada setiap tahap.

::: {.contoh}
**Contoh 15.5 · Seberapa besar satu tahap memperkaya?**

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

Dari mana penyimpangan itu berasal secara molekuler? Bayangkan menukar satu molekul A di cairan A murni dengan satu molekul B. Bila interaksi A–B **lebih lemah** dari rata-rata interaksi A–A dan B–B, molekul lebih mudah lepas dari campuran daripada dari cairan murninya: tekanan parsial di atas garis Raoult, γ > 1, penyimpangan positif. Ini terjadi pada etanol–air, dan lebih kuat lagi pada pasangan polar–nonpolar seperti heksana–etanol. Bila interaksi A–B **lebih kuat**, misalnya ikatan hidrogen C–H···O antara kloroform dan aseton yang tidak ada di masing-masing cairan murni, molekul tertahan: γ < 1, penyimpangan negatif. Campuran aseton–kloroform bahkan mendidih di atas titik didih kedua komponennya (aseton 56 °C, kloroform 61 °C).

Untuk zat yang sangat encer, ada hukum lain yang lebih tepat. Molekul terlarut yang jarang dikelilingi sepenuhnya oleh pelarut, sehingga tekanan parsialnya tetap sebanding fraksi molnya, tetapi dengan tetapan yang bukan *p*\* murninya: *p*ᵢ = *K*H*x*ᵢ, **hukum Henry**. Pelarut mengikuti Raoult, zat terlarut mengikuti Henry. Hukum Henry inilah yang menentukan seberapa banyak analit atsiri (pelarut organik dalam darah, senyawa aroma dalam minuman) berpindah ke ruang-atas botol sampel pada kromatografi gas ruang-atas, dan seberapa mudah NH₃ atau HCN keluar dari larutan berair (subbab 15.10).

Lalu bagaimana α diukur untuk campuran yang tidak ideal? Campuran dididihkan dalam **alat kesetimbangan** (misalnya alat Othmer) yang mengembunkan uap dan mengembalikannya terus-menerus ke labu sampai komposisi uap dan cairan tidak berubah lagi; keduanya lalu dicuplik dan dianalisis, biasanya dengan kromatografi gas atau indeks bias. Data *x*–*y* hasil pengukuran ini, bukan tekanan uap murni, yang dipakai untuk merancang kolom.

::: {.kuis}
**Kuis cepat 15.3**

(a) Dari tabel subbab 15.2, hitung α benzena/toluena pada *x*B = 0,20 (*y*B = 0,376). (b) Dengan α = 1,05, berapa kali perbandingan A/B berlipat setelah 10 tahap kesetimbangan?
:::
