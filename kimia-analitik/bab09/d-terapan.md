## 9.10 Penerapan: nitrogen, asam makanan, dan alkalinitas air

Sebagian besar titrasi asam–basa di laboratorium industri, pangan, dan lingkungan bukan titrasi "asam X dengan basa Y" yang bersih. Analit sering harus **diubah** dulu menjadi asam atau basa yang dapat dititrasi, atau hasil titrasinya dinyatakan sebagai besaran gabungan yang disepakati. Tiga contoh berikut memperlihatkan pola itu.

### Nitrogen Kjeldahl

Metode Kjeldahl menentukan nitrogen organik dalam tiga tahap.

1. **Destruksi.** Sampel dipanaskan dengan H₂SO₄ pekat, ditambah K₂SO₄ (menaikkan titik didih sehingga destruksi lebih cepat) dan katalis (dulu raksa atau selenium, kini umumnya tembaga). Karbon dan hidrogen teroksidasi menjadi CO₂ dan H₂O, sedangkan nitrogen amina dan amida berubah menjadi NH₄⁺, yang tertahan dalam asam sebagai (NH₄)HSO₄.
2. **Distilasi.** Larutan dibasakan dengan NaOH pekat berlebih: NH₄⁺ + OH⁻ → NH₃ + H₂O. Amonia didistilasi dengan uap ke dalam larutan penangkap.
3. **Titrasi.** Ada dua cara. (a) Amonia ditangkap oleh HCl baku **berlebih** yang jumlahnya diketahui, lalu sisa HCl dititrasi balik dengan NaOH baku. (b) Amonia ditangkap oleh **asam borat** (NH₃ + H₃BO₃ → NH₄⁺ + H₂BO₃⁻), lalu borat yang terbentuk dititrasi langsung dengan HCl baku.

Cara asam borat lebih populer, dan alasannya cerdik. Asam borat terlalu lemah (p*K*a 9,24) untuk dititrasi oleh HCl, sehingga ia tidak ikut terhitung; yang dititrasi hanya H₂BO₃⁻, yang jumlahnya sama dengan NH₃ yang tertangkap. Akibatnya **jumlah asam borat tidak perlu diketahui teliti**, cukup berlebih, dan hanya satu larutan baku yang diperlukan. Titik ekuivalennya berada di pH sekitar 5 (larutan NH₄⁺ dalam asam borat), sehingga dipakai indikator campuran merah metil–hijau bromkresol, yang berubah tajam dari hijau ke merah muda di sekitar pH 5.

::: {.contoh}
**Contoh 9.15 · Protein dalam susu bubuk**

Sebanyak 0,5000 g susu bubuk didestruksi, amonianya didistilasi ke dalam asam borat, lalu dititrasi dengan HCl 0,1000 M sampai 14,85 mL. Blanko pereaksi (destruksi dan distilasi tanpa sampel) memerlukan 0,15 mL. Hitung % N dan % protein (faktor 6,38 untuk protein susu).

**Perkiraan.** Sekitar 15 mL × 0,1 M = 1,5 mmol N = 21 mg N dalam 500 mg, sekitar 4 % N. Protein sekitar 4 × 6,4 ≈ 26 %.

**Penyelesaian.** mmol N = (14,85 − 0,15) × 0,1000 = 1,470 mmol; massa N = 1,470 × 14,007 = 20,59 mg; % N = 20,59/500,0 × 100 = 4,118 %. Protein = 4,118 × 6,38 = 26,27 %.

**Memahami hasil.** Nilai ini wajar untuk susu bubuk penuh. Ada dua hal yang perlu dipahami. Blanko di sini bukan blanko indikator (subbab 8.2), tetapi **blanko pereaksi**: H₂SO₄ dan katalis selalu mengandung sedikit nitrogen, dan blanko mengukurnya. Yang lebih penting, angka 26,27 % adalah **"protein kasar"**. Yang diukur hanya nitrogen, dan angka protein bergantung pada anggapan bahwa semua nitrogen berasal dari protein dengan 15,7 % nitrogen (1/6,38).
:::

::: {.awas}
**Awas: Kjeldahl mengukur nitrogen, bukan protein**

Faktor konversi bukan tetapan alam. Ia adalah anggapan tentang komposisi protein dalam bahan tertentu: 6,25 untuk pangan umum (protein dianggap 16 % N), 6,38 untuk susu dan produk susu, 5,70 untuk gandum dan tepung terigu. Bila sampel mengandung nitrogen bukan protein, misalnya urea, garam amonium, atau asam amino bebas, semuanya ikut dihitung sebagai protein. Ada juga senyawa yang **tidak** terhitung: nitrogen nitrat, nitrit, azo, dan sebagian senyawa heterosiklik tidak menjadi NH₄⁺ dalam destruksi biasa tanpa perlakuan tambahan. Dua kesalahan pikir yang berbahaya adalah "angka protein = protein" dan "metode yang tervalidasi tidak dapat ditipu".
:::

::: {.contoh}
**Contoh 9.16 · Berapa melamin untuk menipu Kjeldahl?**

Melamin, C₃H₆N₆ (*M* = 126,12 g/mol), ditambahkan ke susu bubuk. Berapa "protein" tambahan yang terbaca untuk setiap 1 % melamin? Berapa melamin yang diperlukan untuk menaikkan protein terbaca sebanyak 1 %? Gunakan faktor 6,38.

**Perkiraan.** Melamin sekitar dua pertiga nitrogen. Satu persen melamin memberi sekitar 0,67 % N, dikali 6,4 menjadi sekitar 4 % protein.

**Penyelesaian.** Kadar N melamin = 6 × 14,007/126,12 = 66,63 %. Setiap 1 % melamin menambah 0,6663 % N, atau 0,6663 × 6,38 = 4,25 % protein terbaca. Untuk menambah 1 % protein terbaca diperlukan 1/4,25 = 0,235 % melamin. Contoh lain: 0,1 % melamin menambah 0,43 % protein; 0,5 % menambah 2,13 %.

**Memahami hasil.** Menurut massa, melamin sekitar empat kali lebih "efektif" daripada protein susu sendiri (yang hanya 15,7 % N). Itu sebabnya sedikit melamin dapat menutupi susu yang diencerkan cukup banyak, dan mengapa pemalsu memilih senyawa ini, bukan tepung atau gula. Titrasinya tidak salah sama sekali: nitrogennya benar-benar ada, dan angkanya presisi. Yang salah adalah **anggapan** yang mengubah nitrogen menjadi protein. Pelajarannya berlaku untuk semua metode yang mengukur besaran pengganti: pelajari apa yang benar-benar diukur, lalu tanyakan apa lagi yang dapat menghasilkan sinyal yang sama.
:::

::: {.ilmuwan}
**Jejak ilmuwan · Johan Kjeldahl dan bir yang lebih baik**

Johan Kjeldahl (1849–1900) adalah kepala bagian kimia Laboratorium Carlsberg di Kopenhagen dari 1876 sampai wafatnya. Laboratorium itu didirikan oleh pabrik bir, dan pertanyaan yang dihadapinya praktis: bagaimana protein dalam biji jelai dan malt berubah selama pembuatan bir, karena protein memengaruhi mutu bir. Untuk menjawabnya, Kjeldahl memerlukan cara mengukur nitrogen yang jauh lebih cepat dan sederhana daripada metode pembakaran Dumas yang ada. Hasilnya ia paparkan kepada Perhimpunan Kimia Denmark pada 7 Maret 1883 dan terbitkan tahun itu juga dalam *Zeitschrift für analytische Chemie* dengan judul "Neue Methode zur Bestimmung des Stickstoffs in organischen Körpern": sampel didestruksi dengan asam sulfat panas, nitrogennya berubah menjadi amonium, lalu amonia didistilasi dan dititrasi. Metode itu menyebar dengan cepat, dan banyak perbaikan menyusul, misalnya penambahan kalium sulfat oleh Gunning dan penangkapan dalam asam borat oleh Winkler, tetapi gagasan dasarnya tetap milik Kjeldahl.

*Pelajaran untuk kita:* metode yang paling berpengaruh sering lahir dari pertanyaan praktis yang tidak dapat dijawab dengan alat yang ada. Kjeldahl tidak mencari "metode protein"; ia mencari nitrogen, dan ia tahu bedanya. Hampir 125 tahun kemudian, para pemalsu susu juga tahu bedanya, dan memanfaatkannya.
:::

### Asam dalam makanan

Keasaman cuka, sari buah, anggur, susu, dan minuman ringan ditentukan dengan titrasi NaOH memakai fenolftalein, karena asam organiknya lemah (p*K*a 3–6) dan titik ekuivalennya di pH sekitar 8. Asam poliprotik dalam makanan, seperti sitrat dan tartrat, dititrasi sekaligus sampai proton terakhir (Contoh 9.11). Hasilnya dinyatakan sebagai asam yang dominan: asam asetat untuk cuka, asam laktat untuk susu (Bab 8), asam sitrat untuk sari jeruk, asam tartrat untuk anggur.

::: {.contoh}
**Contoh 9.17 · Asam sitrat dalam sari jeruk**

Sebanyak 10,00 mL sari jeruk yang disaring dititrasi dengan NaOH 0,1000 M memakai fenolftalein dan memerlukan 12,40 mL. Nyatakan keasaman sebagai asam sitrat (H₃C₆H₅O₇, *M* = 192,12 g/mol) dalam % b/v.

**Perkiraan.** Sekitar 1,2 mmol OH⁻ untuk asam triprotik, jadi sekitar 0,4 mmol asam sitrat, sekitar 80 mg dalam 10 mL, kira-kira 0,8 %.

**Penyelesaian.** mmol asam sitrat = 12,40 × 0,1000/3 = 0,4133 mmol; massa = 0,4133 × 192,12 = 79,41 mg; kadar = 79,41 mg/10,00 mL = 0,794 % b/v.

**Memahami hasil.** Faktor 3 berasal dari kenyataan bahwa fenolftalein berubah warna setelah ketiga proton sitrat dititrasi (titik ekuivalen ketiga di pH sekitar 8–9). Bila analis memakai jingga metil, titik akhirnya akan jatuh di tengah daerah penyangga sitrat yang panjang dan tidak bermakna. Sari buah berwarna kuat dapat menutupi warna fenolftalein; untuk sampel seperti itu titrasi dilakukan secara potensiometri sampai pH 8,1 atau 8,2, nilai titik akhir yang disepakati dalam metode baku. Perhatikan juga bahwa hasil ini adalah **keasaman total**, termasuk asam malat dan asam askorbat yang ada; menyebutnya "asam sitrat" adalah kesepakatan cara melapor.
:::

### Alkalinitas air

**Alkalinitas** adalah kemampuan air untuk menetralkan asam, yaitu jumlah semua basa yang dapat dititrasi: terutama HCO₃⁻, CO₃²⁻, dan OH⁻, ditambah sedikit borat, fosfat, dan silikat. Alkalinitas menentukan seberapa kuat air menyangga pH, sehingga penting bagi pengolahan air minum (koagulasi), boiler, kolam ikan, dan ekologi danau yang terkena hujan asam. Alkalinitas ditentukan dengan titrasi asam baku sampai dua titik akhir yang disepakati: **alkalinitas fenolftalein (P)** sampai pH 8,3, dan **alkalinitas total (T)** sampai pH sekitar 4,5 (titik akhir pastinya bergantung pada alkalinitas sampel dalam metode baku). Hasilnya dilaporkan sebagai **mg CaCO₃ per liter**, satuan kesepakatan yang memudahkan perbandingan dengan kesadahan.

Hubungan P dan T persis metode dua indikator subbab 9.8: dari kedua angka itu, analis memperkirakan sumbangan OH⁻, CO₃²⁻, dan HCO₃⁻.

::: {.contoh}
**Contoh 9.18 · Alkalinitas air sumur**

Sebanyak 100,0 mL air sumur dititrasi dengan H₂SO₄ 0,0200 M. Volume sampai pH 8,3 adalah 0,60 mL, dan sampai pH 4,5 (total, dari awal) 5,80 mL. Hitung alkalinitas P dan T dalam mg CaCO₃/L, dan perkirakan bentuk alkalinitasnya.

**Perkiraan.** 5,8 mL × 0,02 M × 2 ≈ 0,23 mmol H⁺. Setengahnya, 0,12 mmol CaCO₃, sekitar 12 mg dalam 100 mL, jadi T sekitar 120 mg/L.

**Penyelesaian.** H₂SO₄ memberi 2 H⁺, dan CaCO₃ menerima 2 H⁺, sehingga mmol CaCO₃ setara = volume × 0,0200. Alkalinitas T = 5,80 × 0,0200 × 100,09/0,1000 L = 116,1 mg CaCO₃/L. Alkalinitas P = 0,60 × 0,0200 × 100,09/0,1000 = 12,0 mg CaCO₃/L. Karena P < T/2, sampel berisi CO₃²⁻ dan HCO₃⁻ tanpa OH⁻ (baris kelima tabel subbab 9.8): alkalinitas karbonat = 2P = 24,0 mg/L, alkalinitas hidrogen karbonat = T − 2P = 92,1 mg/L (keduanya dalam CaCO₃).

**Memahami hasil.** Sebagian besar air alami memang didominasi HCO₃⁻, dengan pH 7–8,5. Mengapa titik akhir total dipilih di sekitar pH 4,5 dan bukan pH titik ekuivalen yang "benar"? Karena pH titik ekuivalen bergantung pada jumlah CO₂ yang terbentuk, sehingga pada alkalinitas rendah ia lebih tinggi daripada pada alkalinitas tinggi. Metode baku memilih titik akhir yang disepakati supaya semua laboratorium melaporkan besaran yang sama. Ini contoh yang baik tentang **besaran yang didefinisikan oleh prosedur**: alkalinitas bukan konsentrasi satu spesies, tetapi hasil titrasi dengan aturan tertentu.
:::

::: {.terapan}
**Terapan: titrasi asam–basa yang masih dipakai setiap hari**

Di banyak laboratorium mutu, titrasi asam–basa masih menjadi metode rutin karena murah, cepat, dan tertelusur ke baku primer yang ditimbang. Contohnya: kadar protein kasar pangan dan pakan (Kjeldahl, kini dengan unit destruksi dan distilasi otomatis), bilangan asam minyak goreng dan biodiesel (asam lemak bebas dititrasi dengan KOH dalam campuran pelarut), keasaman susu segar, cuka, dan sari buah, alkalinitas air dan air boiler, kadar asam asetilsalisilat dan banyak bahan obat lain dalam farmakope, serta kemurnian asam dan basa industri. Instrumen modern seperti kromatografi cair memberi informasi tentang setiap spesies, tetapi untuk pertanyaan "berapa total asam" atau "berapa total nitrogen", titrasi sering tetap paling teliti dan paling murah.
:::

::: {.kuis}
**Kuis cepat 9.10**

(a) Sebanyak 1,000 g tepung terigu dianalisis dengan Kjeldahl (penangkap asam borat), menghabiskan 13,20 mL HCl 0,1000 M; blanko 0,10 mL. Hitung % N dan % protein (faktor 5,70). Berapa protein bila analis keliru memakai faktor 6,25? (b) Pada cara penangkap HCl berlebih, amonia ditangkap oleh 50,00 mL HCl 0,1000 M, dan sisa asam memerlukan 32,40 mL NaOH 0,1000 M. Berapa mg nitrogen dalam sampel?
:::

## 9.11 Titrasi dalam pelarut bukan air

Banyak senyawa penting terlalu lemah sebagai asam atau basa untuk dititrasi dalam air: amina aromatik, garam alkaloid, asam amino, fenol, dan banyak bahan obat. Masalahnya bukan pada senyawa itu sendiri, tetapi pada air. Air adalah asam lemah sekaligus basa lemah, dan ia **bersaing** dengan analit.

::: {.contoh}
**Contoh 9.19 · Mengapa piridin sulit dititrasi dalam air?**

Piridin (p*K*a asam konjugatnya 5,23) 0,0500 M (konsentrasi di titik ekuivalen) dititrasi dengan HCl. Hitung *K* reaksi titrasi, fraksi piridin yang belum bereaksi di titik ekuivalen, dan pH titik ekuivalen.

**Perkiraan.** *K* = 1/*K*a = 10⁵·²³ ≈ 2 × 10⁵, jauh di bawah syarat sekitar 2 × 10⁷ (Contoh 8.5). Fraksi yang belum bereaksi sekitar 1/√(*KC*) ≈ 1/√(10⁴) = 1 %.

**Penyelesaian.** *K* = 1/10⁻⁵·²³ = 1,70 × 10⁵. Di titik ekuivalen larutan berisi piridinium 0,0500 M: [H⁺] = [Py] = *x*, dengan *x*²/(0,0500 − *x*) = 10⁻⁵·²³, sehingga *x* = 5,40 × 10⁻⁴ M. Fraksi yang belum bereaksi = 1,08 %, pH = 3,27.

**Memahami hasil.** Satu persen analit masih belum bereaksi di titik ekuivalen, sepuluh kali di atas batas 0,1 %. Kurvanya hampir tanpa lompatan, karena di sekitar pH 3,3 HCl berlebih sudah menentukan pH. Akar masalahnya: dalam air, asam terkuat yang dapat ada adalah H₃O⁺. HCl tidak dapat bekerja lebih kuat dari H₃O⁺, padahal H₃O⁺ tidak cukup kuat untuk memprotonkan basa selemah piridin secara lengkap.
:::

**Efek perataan dan efek pembeda.** Dalam air, HClO₄, HCl, HNO₃, dan H₂SO₄ (proton pertama) semuanya terion sempurna menjadi H₃O⁺, sehingga tampak sama kuat. Air **meratakan** kekuatan mereka ke tingkat H₃O⁺; inilah **efek perataan**. Asam yang lebih lemah dari H₃O⁺ tetap dapat dibedakan. Dalam pelarut yang basanya lebih lemah dari air, misalnya asam asetat glasial, asam-asam kuat itu tidak lagi terion sempurna, dan urutan kekuatannya menjadi terlihat: HClO₄ > HBr > H₂SO₄ > HCl > HNO₃. Pelarut ini menjadi pelarut **pembeda**. Hal yang sama berlaku untuk basa: dalam air, basa terkuat adalah OH⁻; dalam pelarut yang lebih basa, seperti etilenadiamina atau dimetilformamida, basa yang lebih kuat dari OH⁻ dapat bekerja.

**Basa lemah dalam asam asetat glasial.** Dari gagasan ini lahir titrasi yang dipakai luas dalam farmakope. Basa lemah dilarutkan dalam asam asetat glasial dan dititrasi dengan **HClO₄ dalam asam asetat glasial**. Spesies asam dalam larutan itu adalah CH₃COOH₂⁺, asam yang jauh lebih kuat dari H₃O⁺, karena asam asetat adalah basa yang jauh lebih lemah dari air. Basa yang dalam air hanya "setengah bereaksi" kini terprotonkan lengkap. Titik akhir dideteksi dengan **kristal violet** (ungu → biru → hijau kekuningan) atau secara potensiometri dengan elektrode kaca. Ada beberapa hal praktis yang mengikuti dari kimianya:

- HClO₄ dijual sebagai larutan sekitar 70 % dalam air. Air bersaing sebagai basa dan menumpulkan titik akhir, sehingga ditambahkan **anhidrida asetat** secukupnya untuk mengubah air menjadi asam asetat. Anhidrida yang terlalu banyak dihindari, karena dapat mengasetilasi amina primer dan sekunder dalam sampel.
- Garam halida dari basa (misalnya hidroklorida obat) tidak dapat dititrasi langsung, karena ion halida terlalu lemah sebagai basa dalam asam asetat. Dahulu ditambahkan raksa(II) asetat untuk mengikat halida; metode baru menghindari raksa dan memakai cara lain.
- Koefisien muai asam asetat sekitar 0,1 % per °C, kira-kira lima kali air. Volume titran berubah nyata dengan suhu, sehingga konsentrasi harus dikoreksi bila suhu pemakaian berbeda dari suhu pembakuan.

**Asam lemah dalam pelarut basa.** Kebalikannya, asam yang sangat lemah seperti fenol, imida, dan sulfonamida dititrasi dalam dimetilformamida, piridin, atau etilenadiamina dengan basa kuat bukan air, biasanya **tetrabutilamonium hidroksida** dalam campuran toluena–metanol. Kation besar tetrabutilamonium memberi garam yang larut dalam pelarut organik, dan titik akhirnya dideteksi secara potensiometri.

::: {.contoh}
**Contoh 9.20 · Membakukan HClO₄ dalam asam asetat**

Sebanyak 408,5 mg KHP (*M* = 204,22 g/mol) dilarutkan dalam asam asetat glasial dan dititrasi dengan HClO₄ dalam asam asetat glasial (indikator kristal violet) sampai 20,15 mL, pada 20 °C. Hitung konsentrasi HClO₄. Bila larutan itu dipakai pada 25 °C, berapa konsentrasinya, dengan koefisien muai volume 0,0011 per °C?

**Perkiraan.** 408,5/204,2 ≈ 2,0 mmol dalam 20 mL, sekitar 0,099 M. Kenaikan 5 °C memuaikan larutan sekitar 0,55 %, sehingga konsentrasinya turun sekitar 0,0005 M.

**Penyelesaian.** mmol KHP = 408,5/204,22 = 2,0003 mmol. Dalam asam asetat, ion hidrogen ftalat berperan sebagai **basa**, menerima satu proton: HP⁻ + H⁺ → H₂P. Maka *c* = 2,0003/20,15 = 0,09927 M pada 20 °C. Pada 25 °C, volume larutan menjadi 1 + 0,0011 × 5 = 1,0055 kali, sehingga *c* = 0,09927/1,0055 = 0,09873 M.

**Memahami hasil.** KHP yang kita kenal sebagai baku primer **asam** untuk NaOH (subbab 8.4) di sini menjadi baku primer **basa**. Peran asam atau basa bukan sifat tetap suatu zat, tetapi bergantung pada lawan dan pelarutnya; ini gagasan Brønsted yang paling murni. Koreksi suhu 0,55 % jauh lebih besar dari galat baca buret, sehingga dalam titrasi bukan air suhu pembakuan dan pemakaian selalu dicatat. Dalam air, perubahan 5 °C hanya mengubah volume sekitar 0,1 %.
:::

::: {.kuis}
**Kuis cepat 9.11**

(a) Sebanyak 300,0 mg KHP memerlukan 14,50 mL HClO₄ dalam asam asetat glasial pada 20 °C. Hitung konsentrasinya, lalu konsentrasinya bila dipakai pada 28 °C. (b) Mengapa HCl dan HClO₄ tampak sama kuat dalam air tetapi berbeda dalam asam asetat glasial?
:::

::: {.inti}
**Inti Bab 9**

- Indikator adalah asam lemah yang warnanya berubah dalam rentang sekitar p*K*In ± 1; jumlahnya kecil sehingga tidak mengganggu, tetapi pemilihannya menentukan galat.
- Setiap daerah kurva titrasi adalah soal kesetimbangan yang sudah dikenal: asam awal, penyangga (pH = p*K*a di setengah titik ekuivalen), garam di titik ekuivalen, titran berlebih sesudahnya.
- Asam lemah memberi titik ekuivalen di pH > 7 dan basa lemah di pH < 7; lompatan mengecil bila *K*a atau konsentrasi turun. Galat indikator = basa berlebih untuk mencapai pH titik akhir dikurangi asam yang belum bereaksi.
- Persamaan induk dari neraca muatan memberi volume dari pH untuk asam apa pun, poliprotik, atau campuran, tanpa memilih pendekatan.
- Tahap-tahap asam poliprotik terlihat terpisah bila selisih p*K*a sekitar 4 atau lebih dan setiap tahap cukup lengkap. Dua titik akhir memberi dua persamaan untuk dua komponen.
- Metode dua indikator membedakan OH⁻, CO₃²⁻, dan HCO₃⁻ dari hubungan *V*F dan *V*J; OH⁻ dan HCO₃⁻ tidak dapat berada bersama.
- Karbonat dalam NaOH baku menimbulkan galat bila indikator pembakuan dan pemakaian berbeda; larutan bebas karbonat menghilangkannya.
- Kjeldahl mengukur nitrogen, bukan protein; banyak besaran (protein kasar, keasaman, alkalinitas) didefinisikan oleh prosedurnya.
- Pelarut meratakan atau membedakan kekuatan asam dan basa; basa lemah dititrasi dengan HClO₄ dalam asam asetat glasial, asam lemah dengan tetrabutilamonium hidroksida dalam pelarut basa.
:::

## Menuju bab berikutnya

Kembali ke susu formula tahun 2008. Sekarang kita dapat menghitung skema pemalsuan itu sendiri. Susu yang diencerkan sehingga proteinnya turun, misalnya, 2 % di bawah standar dapat "dipulihkan" di mata Kjeldahl dengan hanya sekitar 0,47 % melamin (2 × 0,235 %), jumlah yang tidak mengubah rasa atau rupa susu. Titrasinya bekerja sempurna: nitrogen itu benar-benar ada, dan angkanya presisi. Yang gagal adalah **anggapan** bahwa semua nitrogen berasal dari protein, ditambah tidak adanya pertanyaan "apa lagi yang dapat menghasilkan angka yang sama?". Setelah krisis itu, badan standar pangan internasional Codex Alimentarius (2010) menetapkan batas melamin 1 mg/kg untuk susu formula bubuk bayi dan 2,5 mg/kg untuk pangan lain, dan laboratorium menambahkan metode yang **spesifik** untuk melamin, seperti kromatografi cair dengan spektrometri massa. Kjeldahl tetap dipakai, karena ia murah, teliti, dan tertelusur, tetapi kini ia berdampingan dengan metode yang mengenali molekulnya. Pelajaran ini akan muncul lagi di setiap bab: setiap metode menjawab pertanyaan tertentu, dan analis yang baik tahu persis pertanyaan apa itu.

Bab 9 membahas reaksi pertukaran proton. Tetapi titrasi dapat dibangun di atas reaksi apa pun yang memenuhi syarat subbab 8.3, dan reaksi berikutnya yang paling tua adalah **pengendapan**. Bagaimana menitrasi klorida dalam garam dapur, air laut, atau cairan infus dengan perak nitrat? Bagaimana mengetahui titik akhir bila tidak ada perubahan pH sama sekali? Tiga jawaban klasik, dari Mohr, Volhard, dan Fajans, masing-masing memakai gagasan kimia yang berbeda: endapan kedua yang berwarna, ion kompleks berwarna, dan zat warna yang teradsorpsi pada permukaan endapan. Bab 10 menghitung kurva titrasi pengendapan dengan alat yang sama seperti bab ini, dan memperlihatkan bahwa *K*sp memainkan peran yang dimainkan *K*a di sini.
