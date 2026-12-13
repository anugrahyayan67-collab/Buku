# Bab 13 Titrasi Redoks

Pada tahun 1888 seorang kimiawan muda di Budapest, Lajos Winkler, menghadapi soal yang tampak mustahil untuk titrasi: menentukan oksigen yang terlarut dalam air. Oksigen adalah gas. Begitu botol sampel dibuka, dikocok, atau dituang ke labu titrasi, oksigen dari udara ikut larut atau oksigen dari sampel lepas. Kadarnya pun kecil, hanya sekitar delapan miligram per liter pada suhu kamar, dan tidak ada titran yang bereaksi cepat dan bersih dengan O₂ terlarut. Ikan di sungai, ketel uap pabrik, dan pengolahan air limbah semuanya bergantung pada angka itu, tetapi angka itu tidak dapat dipegang.

Jawaban Winkler, yang ia terbitkan dalam *Berichte der Deutschen Chemischen Gesellschaft* sebagai bagian disertasinya, begitu cerdik sehingga masih menjadi metode baku internasional hingga hari ini. Ia tidak menitrasi oksigen sama sekali. Ia "mengikat" oksigen di dalam botol tertutup menjadi padatan, lalu mengubahnya berturut-turut menjadi zat lain, sampai tersisa sesuatu yang mudah dititrasi dan tidak dapat lagi lepas ke udara. Bagaimana caranya, dan mengapa setiap langkah dalam rantai itu harus berlangsung tuntas? Jawabannya memerlukan semua yang kita pelajari di Bab 12, ditambah satu gagasan baru: titrasi yang dibaca dengan **potensial**.

Bab ini dimulai dengan kurva titrasi redoks (subbab 13.1), titik ekuivalennya (subbab 13.2), dan indikatornya (subbab 13.3). Sebelum menitrasi, analit sering harus dibawa ke satu bilangan oksidasi, dengan reduktor dan oksidator bantu (subbab 13.4). Lalu kita mengenal titran-titran utama: kalium permanganat (subbab 13.5), kalium dikromat dan serium(IV) (subbab 13.6), iodin dan tiosulfat (subbab 13.7), serta bromat dan pereaksi Karl Fischer (subbab 13.8). Bab ditutup dengan tiga penerapan yang ditemukan di setiap laboratorium lingkungan dan pangan: kebutuhan oksigen kimiawi, oksigen terlarut menurut Winkler, dan vitamin C (subbab 13.9).

Satu peringatan sejak awal. Pada titrasi asam–basa, pengendapan, dan kompleksometri, satu mol titran selalu bereaksi dengan sejumlah mol analit yang sederhana. Pada titrasi redoks, perbandingan itu ditentukan oleh **jumlah elektron**: satu MnO₄⁻ menerima lima elektron, satu Cr₂O₇²⁻ enam, satu I₂ dua, satu Ce⁴⁺ hanya satu. Hampir semua galat hitung di bab ini berasal dari lupa menghitung elektron. Biasakan menulis kedua setengah reaksi sebelum menulis satu angka pun.

::: {.kuis}
**Pertanyaan pembuka**

1. Pada titrasi asam–basa, yang dicatat sepanjang titrasi adalah pH. Besaran apa yang memainkan peran itu pada titrasi redoks, dan mengapa?
2. Mengapa titik ekuivalen titrasi Fe²⁺ dengan Ce⁴⁺ terletak tepat di tengah lompatan potensial, sedangkan titik ekuivalen Fe²⁺ dengan MnO₄⁻ tidak?
3. Kalium permanganat berwarna ungu pekat. Mengapa ia dapat menjadi indikator untuk dirinya sendiri?
4. Mengapa larutan KMnO₄ harus dibakukan, sedangkan K₂Cr₂O₇ dapat ditimbang langsung sebagai baku primer?
5. Apa beda iodimetri dan iodometri? Mengapa amilum ditambahkan menjelang titik akhir, bukan di awal?
6. Oksigen terlarut adalah gas yang mudah lepas. Bagaimana mungkin ia ditentukan dengan titrasi?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. menghitung kurva titrasi redoks sebelum, pada, dan sesudah titik ekuivalen;
2. menghitung potensial titik ekuivalen untuk titrasi simetris dan tak simetris;
3. memilih indikator redoks dari rentang perubahannya dan menilai galat titrasinya;
4. memilih reduktor atau oksidator bantu untuk pra-perlakuan analit;
5. membakukan dan memakai KMnO₄, K₂Cr₂O₇, dan Ce(IV) beserta perhitungannya;
6. membedakan iodimetri dan iodometri, membakukan tiosulfat, dan mengenali sumber galatnya;
7. memakai bromatometri dan titrasi Karl Fischer volumetri;
8. menghitung COD, oksigen terlarut metode Winkler, dan kadar vitamin C.
:::

::: {.mat}
**Prasyarat**

Setengah reaksi, persamaan Nernst, potensial formal, dan log *K* dari potensial (subbab 12.1–12.6); elektrode indikator platina dan elektrode pembanding (subbab 12.7); stoikiometri dan pembakuan titrasi (Bab 8); bentuk umum kurva titrasi (Bab 9–11). Potensial baku dan formal dari Lampiran E pada 25 °C; 0,05916 V = (*RT* ln 10)/*F*.
:::

::: {.strategi}
**Jalur baca · 13.1, 13.2, 13.5**

Titrasi redoks memindahkan elektron dari analit ke titran, dan potensial larutan memberi tahu seberapa jauh pemindahan itu sudah berjalan. Subbab 13.1 menghitung kurva titrasinya dengan persamaan Nernst, subbab 13.2 menentukan letak titik ekuivalen untuk reaksi yang jumlah elektronnya sama maupun berbeda, dan subbab 13.5 menerapkannya pada permanganometri, titrasi redoks yang paling banyak dipakai. Mulailah setiap soal dengan menentukan pasangan yang menyerahkan elektron dan pasangan yang menerimanya.

**Cek setelah contoh.** Samakan jumlah elektron kedua setengah reaksi, gabungkan, lalu periksa jumlah setiap atom dan muatan di kedua sisi sebelum memakai perbandingan mol.
:::

## 13.1 Kurva titrasi redoks

Pada titrasi redoks, besaran yang berubah tajam di sekitar titik ekuivalen adalah perbandingan bentuk teroksidasi dan tereduksi dari analit atau titran. Perbandingan itu terbaca sebagai **potensial** sebuah elektrode inert (kawat platina) terhadap elektrode pembanding. Kurva titrasi redoks adalah grafik *E* terhadap volume titran, mirip grafik pH pada Bab 9 atau pAg pada Bab 10.

Ambil titrasi baku: Fe²⁺ dititrasi dengan Ce⁴⁺ dalam H₂SO₄ 1 M,

$$\text{Ce}^{4+} + \text{Fe}^{2+} \rightarrow \text{Ce}^{3+} + \text{Fe}^{3+}$$

Kuncinya adalah satu fakta dari Bab 12: setelah setiap penambahan titran, reaksi mencapai kesetimbangan, sehingga **kedua pasangan mempunyai potensial yang sama**, dan potensial itulah yang dibaca kawat platina. Kita boleh menghitungnya dengan pasangan mana saja; pilihlah yang konsentrasinya mudah diketahui.

- **Sebelum titik ekuivalen**: Ce⁴⁺ yang ditambahkan habis bereaksi; yang diketahui adalah [Fe³⁺] (sama dengan Ce yang ditambahkan) dan [Fe²⁺] (sisanya). Pakai pasangan besi.
- **Sesudah titik ekuivalen**: besi(II) praktis habis; yang diketahui adalah [Ce³⁺] (sama dengan besi semula) dan [Ce⁴⁺] (kelebihan). Pakai pasangan serium.
- **Di titik ekuivalen**: kedua pasangan sama-sama tidak diketahui sendiri-sendiri, tetapi stoikiometri mengikatnya; subbab 13.2 membahasnya.

Karena yang masuk ke persamaan Nernst adalah **perbandingan** dua bentuk pasangan yang sama, volume larutan saling meniadakan: kurva titrasi redoks tidak bergantung pada pengenceran, berbeda dengan titrasi pengendapan dan kompleksometri.

**Apa yang sebenarnya dibaca kawat platina?** Platina tidak ikut bereaksi. Ia hanya menjadi tempat elektron berpindah antara logam dan ion di larutan, sehingga ia mengambil potensial pasangan redoks di sekitarnya. Bacaan itu bermakna bila dua syarat dipenuhi. Pertama, **kedua bentuk pasangan harus ada**. Sebelum tetes titran pertama, larutan hanya berisi Fe²⁺ dan sedikit Fe³⁺ dari oksidasi udara yang jumlahnya tidak diketahui; potensial awal tidak dapat dihitung, dan dalam praktik bacaannya melayang. Itulah sebabnya kurva tidak pernah dihitung tepat pada *V* = 0. Kedua, **pertukaran elektron di permukaan platina harus cepat**; pasangan seperti ini disebut *reversibel*. Fe³⁺/Fe²⁺ dan Ce⁴⁺/Ce³⁺ memenuhinya. Cr₂O₇²⁻/Cr³⁺ dan MnO₄⁻/Mn²⁺ tidak: setengah reaksinya memutus ikatan logam–oksigen dan memindahkan banyak elektron, sehingga elektrode lambat mencapai potensial Nernst. Pada titrasi dengan dikromat, cabang kurva sesudah titik ekuivalen terbaca lebih rendah dan lebih lambat stabil daripada hitungan. Titik ekuivalennya tetap terlihat jelas, karena sebagian besar lompatan dibentuk oleh cabang besi yang reversibel.

**Apakah reaksinya cukup cepat?** Seluruh perhitungan di atas menganggap setiap tetes titran langsung bereaksi sampai kesetimbangan. Pada titrasi asam–basa anggapan ini hampir selalu benar, karena perpindahan proton berlangsung sangat cepat. Pada titrasi redoks anggapan ini harus diperiksa: *K* yang besar hanya menjamin ke mana reaksi berakhir, bukan seberapa cepat ia sampai ke sana. Reaksi Ce⁴⁺ dengan As(III) mempunyai log *K* hampir 30, tetapi tanpa katalis (sedikit OsO₄ atau ICl) reaksinya praktis tidak berjalan pada suhu kamar. Reaksi MnO₄⁻ dengan oksalat memerlukan pemanasan dan ion Mn²⁺ (subbab 13.5), dan dikromat bereaksi lambat dengan banyak zat organik sehingga uji COD memerlukan refluks dua jam (subbab 13.9). Aturan kasarnya: reaksi satu elektron antara ion yang tidak perlu mengubah banyak ikatan (Fe³⁺/Fe²⁺, Ce⁴⁺/Ce³⁺, I₃⁻/I⁻) cepat; reaksi yang memindahkan banyak elektron atau memutus ikatan dengan oksigen cenderung lambat. Bila warna titik akhir memudar atau potensial terus bergeser setelah beberapa detik, curigai kinetika lebih dahulu, bukan stoikiometri.

::: {.contoh}
**Contoh 13.1 · Kurva titrasi Fe²⁺ dengan Ce⁴⁺**

Sebanyak 50,00 mL Fe²⁺ 0,0500 M dititrasi dengan Ce⁴⁺ 0,1000 M dalam H₂SO₄ 1 M (*E*°′ Fe³⁺/Fe²⁺ = 0,68 V, Ce⁴⁺/Ce³⁺ = 1,44 V). Hitung *E* terhadap SHE pada 5,00; 12,50; 24,90; 25,00; 25,10; dan 30,00 mL.

**Perkiraan.** Titik ekuivalen pada 2,500 mmol/0,1000 M = 25,00 mL. Di tengah jalan (12,50 mL) [Fe³⁺] = [Fe²⁺], jadi *E* = *E*°′Fe = 0,68 V. Pada dua kali volume ekuivalen *E* = *E*°′Ce = 1,44 V. Lompatan terjadi di antara keduanya.

**Penyelesaian.** Sebelum titik ekuivalen, *E* = 0,68 + 0,05916 log ([Fe³⁺]/[Fe²⁺]):

- 5,00 mL: 0,500/2,000 → *E* = 0,68 − 0,036 = **0,644 V**;
- 12,50 mL: 1,250/1,250 → **0,680 V**;
- 24,90 mL: 2,490/0,010 → *E* = 0,68 + 0,142 = **0,822 V**.

Di titik ekuivalen (subbab 13.2) *E* = (0,68 + 1,44)/2 = **1,060 V**. Sesudahnya, *E* = 1,44 + 0,05916 log ([Ce⁴⁺]/[Ce³⁺]):

- 25,10 mL: 0,010/2,500 → *E* = 1,44 − 0,142 = **1,298 V**;
- 30,00 mL: 0,500/2,500 → **1,399 V**.

**Memahami hasil.** Antara 24,90 dan 25,10 mL (±0,4 % dari titik ekuivalen) potensial naik 0,48 V. Lompatan ini sangat besar karena *E*°′ kedua pasangan berselisih 0,76 V, yang setara dengan log *K* = 0,76/0,05916 = 12,85. Bagian kurva sebelum titik ekuivalen mirip daerah bufer pada titrasi asam–basa: "titik setengah" memberi *E*°′ analit, seperti titik setengah netralisasi memberi p*K*a. Terhadap SCE semua angka berkurang 0,241 V; bentuk kurvanya sama.
:::

![Gambar 13.1 Titrasi 50,00 mL Fe²⁺ 0,0500 M dengan Ce⁴⁺ 0,1000 M dalam H₂SO₄ 1 M. Pada setengah volume ekuivalen *E* sama dengan *E*°′ pasangan besi (0,68 V), di titik ekuivalen 1,06 V, dan pada dua kali volume ekuivalen sama dengan *E*°′ pasangan serium (1,44 V). Pita biru menandai rentang perubahan warna feroin, yang jatuh tepat di tengah lompatan.](fig/ce-fe.png)

::: {.contoh}
**Contoh 13.2 · Kurva tak simetris: Fe²⁺ dengan permanganat**

Sebanyak 50,00 mL Fe²⁺ 0,0500 M dititrasi dengan KMnO₄ 0,0100 M dalam asam dengan [H⁺] = 1 M (anggap tetap). Hitung *E* pada 10,00; 25,00; 49,90; 50,00; 50,10; dan 60,00 mL, lalu bandingkan bentuk kurvanya dengan Contoh 13.1.

**Perkiraan.** Fe²⁺ 2,500 mmol memerlukan 2,500/5 = 0,500 mmol MnO₄⁻, yaitu 50,00 mL. Sebelum titik ekuivalen, kurva sama dengan Contoh 13.1, karena dihitung dari pasangan besi. Sesudahnya, setiap kenaikan sepuluh kali perbandingan [MnO₄⁻]/[Mn²⁺] hanya menaikkan *E* sebanyak 59/5 ≈ 12 mV. Cabang permanganat karena itu jauh lebih datar dan cepat mendekati 1,51 V.

**Penyelesaian.** Sebelum titik ekuivalen, setiap mmol MnO₄⁻ menghasilkan 5 mmol Fe³⁺:

- 10,00 mL: Fe³⁺ = 5 × 10,00 × 0,0100 = 0,500 mmol, Fe²⁺ = 2,000 mmol, *E* = 0,68 + 0,05916 log (0,500/2,000) = **0,644 V**;
- 25,00 mL: 1,250/1,250 → **0,680 V**;
- 49,90 mL: 2,495/0,005 → *E* = 0,68 + 0,160 = **0,840 V**.

Di titik ekuivalen pada pH 0 (Contoh 13.3): **1,369 V**. Sesudahnya, dengan Mn²⁺ = 0,500 mmol dan [H⁺] = 1,

$$E = 1{,}507 - \frac{0{,}05916}{5}\log\frac{[\text{Mn}^{2+}]}{[\text{MnO}_4^-]}$$

- 50,10 mL: MnO₄⁻ berlebih 0,001 mmol → *E* = 1,507 − 0,0118 × 2,699 = **1,475 V**;
- 60,00 mL: berlebih 0,100 mmol → **1,499 V**.

**Memahami hasil.** Lompatan dari 49,90 ke 50,10 mL sangat besar (0,64 V), tetapi tidak simetris. Dari titik ekuivalen kurva hanya naik 0,11 V ke 50,10 mL, sedangkan ke 49,90 mL ia turun 0,53 V. Titik tengah lompatan (1,16 V) berada jauh di bawah titik ekuivalen (1,37 V). Akibatnya, pada kurva tak simetris titik belok tidak tepat jatuh di titik ekuivalen. Untuk lompatan sebesar ini selisihnya jauh lebih kecil dari satu tetes, sehingga titik belok tetap aman dipakai; kehati-hatian baru diperlukan bila lompatannya kecil. Perhatikan juga apa yang terjadi bila indikator dengan *E*°′ sekitar 1,1 V dipakai: warnanya berubah ketika larutan masih di cabang besi, tetapi karena cabang itu sangat curam di 0,84–1,37 V, sisa Fe²⁺ pada 1,1 V hanya sekitar 10⁻⁷ bagian.
:::

::: {.otak}
**Otak-atik: apa yang membuat lompatan besar?**

Ganti titran dengan oksidator yang *E*°′-nya lebih rendah, misalnya 1,00 V. Titik setengah tetap 0,68 V, tetapi titik ekuivalen turun ke (0,68 + 1,00)/2 = 0,84 V, dan potensial pada 25,10 mL menjadi 1,00 − 0,142 = 0,86 V. Lompatan dari 24,90 sampai 25,10 mL menyusut dari 0,48 V menjadi 0,86 − 0,82 = 0,04 V: hampir hilang. Sekarang balik pertanyaannya: berapa selisih *E*°′ minimum agar ±0,1 % di sekitar titik ekuivalen memberi lompatan yang jelas? Setiap pasangan menyumbang 3 × 0,05916 ≈ 0,18 V dari ujungnya sampai 0,1 % sisa. Bila selisih *E*°′ kurang dari sekitar 0,35 V, kedua cabang saling tumpang-tindih, dan tidak ada indikator yang dapat menolong. Ini setara dengan syarat log *K* ≳ 6 untuk reaksi satu elektron, sama seperti syarat *K* pada titrasi asam–basa dan kompleksometri.
:::

::: {.kuis}
**Kuis cepat 13.1**

(a) Pada titrasi Contoh 13.1, berapa *E* pada 20,00 mL dan 26,00 mL? (b) Mengapa kurva titrasi redoks tidak berubah bila larutan analit diencerkan dua kali (asalkan titran juga diencerkan dua kali)?
:::

## 13.2 Titik ekuivalen pada titrasi simetris dan tak simetris

Di titik ekuivalen, tidak satu pun pasangan diketahui sendiri-sendiri. Triknya adalah menuliskan persamaan Nernst untuk **kedua** pasangan, mengalikan masing-masing dengan jumlah elektronnya, lalu menjumlahkan. Untuk Ce–Fe:

$$E_\text{ek} = 0{,}68 - 0{,}05916\log\frac{[\text{Fe}^{2+}]}{[\text{Fe}^{3+}]}, \qquad E_\text{ek} = 1{,}44 - 0{,}05916\log\frac{[\text{Ce}^{3+}]}{[\text{Ce}^{4+}]}$$

Penjumlahan memberi 2*E*ek = 2,12 − 0,05916 log ([Fe²⁺][Ce³⁺]/([Fe³⁺][Ce⁴⁺])). Stoikiometri titik ekuivalen menyatakan [Fe³⁺] = [Ce³⁺] (yang terbentuk) dan [Fe²⁺] = [Ce⁴⁺] (sisa kesetimbangan), sehingga suku logaritma nol. Secara umum, untuk reaksi yang **simetris** (koefisien setiap bentuk dalam setengah reaksinya sama dan tidak ada H⁺):

$$E_\text{ek} = \frac{n_1E_1^{\circ\prime} + n_2E_2^{\circ\prime}}{n_1 + n_2} \qquad \text{(13.1)}$$

dengan *n*₁ dan *n*₂ elektron masing-masing setengah reaksi. Titik ekuivalen berada di **rata-rata berbobot** kedua potensial, dekat ke pasangan yang memindahkan lebih banyak elektron.

Bila H⁺ ikut dalam setengah reaksi, potensial titik ekuivalen bergantung pada pH. Bila koefisien bentuk teroksidasi dan tereduksi tidak sama (seperti Cr₂O₇²⁻ → 2Cr³⁺), ia juga bergantung pada konsentrasi. Titrasi seperti ini disebut **tak simetris**, dan titik ekuivalennya tidak berada di titik belok kurva, tetapi sedikit bergeser.

**Dua reduktor dalam satu larutan.** Bila sampel berisi dua reduktor, titran lebih dahulu menghabiskan reduktor yang lebih kuat (yang *E*°′-nya lebih rendah), baru kemudian yang lebih lemah. Ini persis seperti basa yang menitrasi asam lebih kuat lebih dahulu pada campuran dua asam (Bab 9). Kurva menunjukkan dua lompatan, dan selisih volume antara keduanya memberi jumlah reduktor kedua. Syaratnya juga serupa: *E*°′ kedua reduktor harus cukup berjauhan agar reduktor kedua belum ikut teroksidasi ketika yang pertama habis. Untuk dua pasangan satu elektron dan ketelitian sekitar 1 %, *K* reaksi silangnya harus minimal sekitar 10⁴, yaitu selisih *E*°′ minimal 4 × 0,059 ≈ 0,24 V. Contoh klasiknya adalah Sn²⁺ (*E*°′ 0,14 V) dan Fe²⁺ (0,70 V) dalam HCl yang dititrasi dengan Ce⁴⁺: lompatan pertama muncul setelah semua timah menjadi Sn⁴⁺, lompatan kedua setelah semua besi menjadi Fe³⁺. Indikator warna hanya dapat menangkap satu lompatan; potensiometri menangkap keduanya.

::: {.contoh}
**Contoh 13.3 · Titik ekuivalen permanganat dan dikromat**

(a) Hitung *E*ek untuk titrasi Fe²⁺ dengan MnO₄⁻ (*E*° 1,507 V; Fe 0,68 V dalam H₂SO₄) pada [H⁺] = 1, 0,3, dan 0,1 M. (b) Untuk titrasi 50,00 mL Fe²⁺ 0,0500 M dengan Cr₂O₇²⁻ 0,00833 M, hitung *E*ek pada [H⁺] = 1 M (*E*° 1,33 V).

**Perkiraan.** (a) MnO₄⁻ memindahkan lima elektron, jadi *E*ek lebih dekat ke 1,507 dari ke 0,68: sekitar (5 × 1,5 + 0,7)/6 ≈ 1,37 V. (b) Dengan enam elektron dan koreksi kecil untuk [Cr³⁺], sekitar (6 × 1,33 + 0,68)/7 ≈ 1,24 V.

**Penyelesaian.** (a) Penjumlahan 5 × Nernst Mn + 1 × Nernst Fe dengan [Fe³⁺] = 5[Mn²⁺] dan [Fe²⁺] = 5[MnO₄⁻] memberi

$$E_\text{ek} = \frac{5(1{,}507) + 0{,}68}{6} - \frac{8(0{,}05916)}{6}\,\text{pH}$$

pH 0: **1,369 V**; pH 0,5: **1,330 V**; pH 1: **1,290 V**. (b) Dengan [Fe²⁺] = 6[Cr₂O₇²⁻] dan [Fe³⁺] = 3[Cr³⁺], penjumlahan 6 × Nernst Cr + Nernst Fe memberi

$$E_\text{ek} = \frac{6(1{,}33) + 0{,}68}{7} - \frac{0{,}05916}{7}\log\frac{2[\text{Cr}^{3+}]}{[\text{H}^+]^{14}}$$

Volume ekuivalen 50,00 mL, sehingga [Cr³⁺] = 2 × 0,4167 mmol/100,0 mL = 0,00833 M; *E*ek = 1,237 + 0,015 = **1,252 V**.

**Memahami hasil.** Pada titrasi permanganat, *E*ek turun 79 mV per satuan pH: titrasi ini harus dikerjakan dalam asam kuat yang cukup pekat agar titik ekuivalen tetap tinggi dan lompatannya besar. Pada dikromat, konsentrasi hanya menggeser *E*ek beberapa milivolt (pengenceran sepuluh kali menaikkannya 8 mV), jauh lebih kecil dari lebar lompatan. Untuk memilih indikator, ketelitian sekitar 0,05 V sudah cukup.
:::

::: {.kuis}
**Kuis cepat 13.2**

(a) Hitung *E*ek untuk titrasi Sn²⁺ dengan Fe³⁺ dalam HCl 1 M (*E*°′ Sn⁴⁺/Sn²⁺ 0,14 V, Fe³⁺/Fe²⁺ 0,70 V). (b) Mengapa *E*ek titrasi Fe²⁺ dengan MnO₄⁻ bergantung pada pH, padahal Fe³⁺/Fe²⁺ tidak melibatkan H⁺?
:::

## 13.3 Indikator redoks dan titik akhir potensiometri

**Indikator redoks** adalah zat yang bentuk teroksidasi dan tereduksinya berbeda warna, dan yang berubah bentuk mengikuti potensial larutan:

$$\text{In}_\text{oks} + ne^- \rightleftharpoons \text{In}_\text{red}, \qquad E = E^{\circ\prime}_\text{In} - \frac{0{,}05916}{n}\log\frac{[\text{In}_\text{red}]}{[\text{In}_\text{oks}]}$$

Mata kita melihat warna bentuk teroksidasi bila [Inoks]/[Inred] ≳ 10, dan warna bentuk tereduksi bila perbandingan itu ≲ 1/10. Rentang perubahannya:

$$E = E^{\circ\prime}_\text{In} \pm \frac{0{,}05916}{n} \qquad \text{(13.2)}$$

Persis seperti indikator asam–basa yang berubah pada p*K*a ± 1, indikator redoks berubah pada *E*°′In ± 59/*n* mV. Syarat pemilihannya juga sama: rentang itu harus jatuh di dalam lompatan potensial.

Beberapa indikator penting:

| Indikator | *E*°′ (V) | Teroksidasi | Tereduksi | Dipakai untuk |
|---|---|---|---|---|
| Feroin, Fe(fen)₃²⁺ (H₂SO₄ 1 M) | 1,06 | biru pucat | merah | Ce(IV), dikromat (dengan COD) |
| Asam difenilaminasulfonat | 0,84 | ungu | tak berwarna | dikromat (dengan H₃PO₄) |
| Difenilamina | 0,76 | ungu | tak berwarna | dikromat |
| Metilena biru | 0,53 | biru | tak berwarna | reduktor kuat |

Indikator lain bukan indikator redoks sejati. **Amilum** membentuk kompleks biru tua dengan I₃⁻ (subbab 13.7); warnanya bergantung pada keberadaan iodin, bukan langsung pada potensial. **Permanganat** berwarna sendiri. Untuk larutan berwarna, keruh, atau titrasi yang lompatannya kecil, titik akhir ditentukan secara **potensiometri**: elektrode platina dan pembanding dibaca sepanjang titrasi, lalu titik ekuivalen diambil dari titik belok kurva (turunan pertama atau kedua), seperti pada Bab 9 dan 10.

**Seberapa besar galat indikator?** Galat titrasi dihitung seperti pada indikator asam–basa. Tentukan potensial ketika warna terlihat berubah, lalu hitung dengan cabang kurva yang sesuai berapa analit yang masih tersisa atau berapa titran yang sudah berlebih pada potensial itu. Dua hal sering terlupa. Pertama, indikator sendiri adalah oksidator atau reduktor, sehingga ia ikut memakai titran. Jumlahnya kecil bila indikator encer, tetapi untuk titran encer perlu titrasi blanko indikator. Kedua, beberapa indikator berubah secara **tak terbalikkan**. Metil jingga dan metil merah, misalnya, dihancurkan oleh brom pada bromatometri: warnanya hilang begitu ada brom berlebih dan tidak kembali. Indikator seperti ini hanya dapat dipakai sekali, dan titran harus ditambahkan perlahan menjelang akhir, karena brom yang menumpuk di tempat tetes jatuh dapat menghancurkan indikator sebelum titik ekuivalen.

::: {.contoh}
**Contoh 13.4 · Mengapa asam fosfat ditambahkan pada titrasi dikromat**

Fe²⁺ dititrasi dengan dikromat memakai asam difenilaminasulfonat (*E*°′ 0,84 V). Hitung fraksi Fe²⁺ yang belum tertitrasi ketika indikator mulai berubah warna (*E* = 0,84 V), (a) dalam H₂SO₄ 1 M (*E*°′Fe 0,68 V), dan (b) bila H₃PO₄ ditambahkan (*E*°′Fe 0,44 V).

**Perkiraan.** (a) Potensial indikator hanya 0,16 V di atas *E*°′Fe, kira-kira tiga dekade: sisa Fe²⁺ sekitar 10⁻²·⁷ ≈ 0,2 %. (b) 0,40 V di atas: hampir tujuh dekade, praktis nol.

**Penyelesaian.** [Fe³⁺]/[Fe²⁺] = 10^((0,84 − *E*°′)/0,05916). (a) 10^(0,16/0,05916) = 503; fraksi Fe²⁺ sisa = 1/504 = **0,20 %**: titik akhir terlalu awal, galat −0,2 %. (b) 10^(0,40/0,05916) = 5,8 × 10⁶; sisa **1,7 × 10⁻⁵ %**.

**Memahami hasil.** Kita tidak memindahkan indikator; kita memindahkan **kurvanya**. Fosfat mengikat Fe³⁺ lebih kuat dari Fe²⁺, sehingga *E*°′Fe turun dan seluruh cabang kurva sebelum titik ekuivalen bergeser ke bawah, menjauhi titik perubahan indikator. Bonus: kompleks besi(III) fosfat tidak berwarna, sehingga warna kuning FeCl₄⁻ tidak mengganggu pengamatan ungu. Feroin pada titrasi Ce–Fe tidak memerlukan trik ini: *E*°′-nya (1,06 V) tepat sama dengan *E*ek (Contoh 13.1).
:::

::: {.contoh}
**Contoh 13.5 · Galat feroin pada titrasi Fe²⁺ dengan Ce⁴⁺**

Pada titrasi Contoh 13.1, feroin (*E*°′ 1,06 V, *n* = 1) berubah dari merah ke biru pucat. Anggap warna biru baru terlihat bila [Inoks]/[Inred] = 10. Hitung galat titrasinya. Hitung juga galatnya bila titrasi dibalik (Fe²⁺ ditambahkan ke Ce⁴⁺), sehingga warna yang ditunggu adalah merah, yang terlihat bila [Inred]/[Inoks] = 10.

**Perkiraan.** Warna biru muncul pada 1,06 + 0,06 ≈ 1,12 V. Itu sudah di cabang serium, 0,32 V di bawah *E*°′Ce: lebih dari lima dekade, sehingga Ce⁴⁺ berlebih hanya sekitar 10⁻⁵·⁵ bagian.

**Penyelesaian.** Warna biru: *E* = 1,06 + 0,05916 = 1,119 V. Pada cabang serium, [Ce⁴⁺]/[Ce³⁺] = 10^((1,119 − 1,44)/0,05916) = 3,8 × 10⁻⁶. Karena [Ce³⁺] sama dengan besi semula, kelebihan titran adalah **+3,8 × 10⁻⁴ %**. Pada titrasi terbalik, warna merah muncul pada 1,06 − 0,05916 = 1,001 V; pada cabang besi, [Fe²⁺]/[Fe³⁺] = 10^((0,68 − 1,001)/0,05916) = 3,8 × 10⁻⁶, sehingga galatnya **−3,8 × 10⁻⁴ %**.

**Memahami hasil.** Kedua galat ratusan kali lebih kecil dari ketelitian buret (sekitar 0,02 mL dari 25 mL, atau 0,08 %). Feroin sempurna untuk titrasi ini karena dua hal: *E*°′-nya tepat sama dengan *E*ek, dan lompatannya sangat lebar. Bandingkan dengan Contoh 13.4, ketika indikator berada di tepi lompatan dan galatnya 0,2 %. Pada titrasi simetris dengan *n* = 1, galat kedua arah sama besar; pada titrasi tak simetris (Contoh 13.2) tidak.
:::

::: {.kuis}
**Kuis cepat 13.3**

(a) Berapa rentang perubahan warna feroin, dan apakah ia jatuh di dalam lompatan titrasi Contoh 13.1 (±0,1 % di sekitar titik ekuivalen)? (b) Mengapa amilum tidak dapat disebut indikator redoks sejati?
:::
