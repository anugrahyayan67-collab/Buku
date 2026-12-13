# Bab 3 Sampling, Kalibrasi, dan Jaminan Mutu

Sebuah tongkang membawa 5000 ton bijih tembaga ke pelabuhan. Harga muatan itu ditentukan oleh satu angka: kadar tembaganya. Bila kadar sebenarnya 1,20 % tetapi laboratorium melaporkan 1,15 %, penjual kehilangan sekitar 2,5 ton tembaga, cukup untuk membeli sebuah rumah. Laboratorium pembeli dan laboratorium penjual masing-masing memakai alat yang bagus dan analis yang terlatih. Namun alat paling canggih di dunia hanya menganalisis beberapa gram bijih. Bagaimana beberapa gram itu bisa mewakili 5000 ton batu yang butirannya beragam, dari debu sampai bongkah sebesar kepala?

Bab 2 mengajarkan cara menilai ketidakpastian **pengukuran**. Bab ini melangkah ke dua sisi pengukuran yang sering lebih menentukan. Di depan pengukuran ada **sampel**: dari mana ia diambil, seberapa banyak, dan bagaimana ia diubah menjadi larutan yang siap diukur. Di belakang pengukuran ada **kalibrasi**: bagaimana sinyal alat (absorbansi, arus, luas puncak) diterjemahkan menjadi konsentrasi. Kedua sisi itu dijaga oleh sistem **jaminan mutu**, yaitu kebiasaan dan catatan yang membuat laboratorium dapat membuktikan bahwa hasilnya layak dipercaya hari ini, bukan hanya pada hari metode itu dikembangkan.

Ilmuwan analitik yang baik memandang seluruh rantai ini sebagai satu kesatuan. Rantai sekuat mata rantai terlemahnya. Neraca yang membaca 0,1 mg tidak ada gunanya bila sampel yang ditimbang tidak mewakili bahan aslinya, dan kurva kalibrasi yang sempurna tidak menolong bila setengah analit hilang ketika sampel diabukan.

Bab ini dimulai dengan sampel: galat sampling dan cara menghitungnya, berapa banyak dan berapa besar sampel yang diperlukan, rencana sampling, dan cara mengubah padatan menjadi larutan (subbab 3.1–3.4). Lalu standar dan blangko (subbab 3.5). Bagian tengah membahas kalibrasi: metode kuadrat terkecil dan ketidakpastiannya, adisi standar, dan standar internal (subbab 3.6–3.9). Bagian terakhir membahas cara menilai dan menjaga mutu: ciri kinerja metode, validasi, kartu kendali, dan uji banding antarlaboratorium (subbab 3.10–3.12).

::: {.kuis}
**Pertanyaan pembuka**

1. Kamu ingin tahu kadar gula rata-rata seluruh mangga dalam satu truk. Berapa mangga yang kamu analisis? Mangga yang mana?
2. Analisis di laboratorium mempunyai simpangan baku relatif 1 %, tetapi hasil dari dua sampel tanah yang diambil berdampingan berbeda 15 %. Apa yang salah?
3. Kurva kalibrasi dengan *r* = 0,9999. Apakah itu bukti bahwa hubungan sinyal dan konsentrasi benar-benar lurus?
4. Sampel air laut memberi sinyal yang lebih kecil daripada larutan baku dalam air murni yang konsentrasinya sama. Bagaimana kamu bisa tetap mendapatkan hasil yang benar?
5. Berapa konsentrasi terkecil yang masih dapat dikatakan "ada"? Apakah sama dengan konsentrasi terkecil yang dapat diukur dengan cukup teliti?
6. Sampel kontrol mutu yang sama dianalisis setiap hari. Selama sepuluh hari berturut-turut hasilnya sedikit di atas nilai yang diharapkan, tetapi semuanya masih dalam batas. Perlukah kamu khawatir?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. memisahkan variansi sampling dan variansi pengukuran, dan memutuskan mana yang perlu diperbaiki;
2. menghitung jumlah sampel yang diperlukan dan ukuran sampel minimum dari konstanta sampling atau dari jumlah partikel;
3. merancang rencana sampling (acak, sistematik, berlapis, komposit) dan menjelaskan cara mengecilkan, mengawetkan, dan menyimpan sampel;
4. memilih cara pelarutan sampel (asam, destruksi basah atau kering, peleburan) dan mengenali risiko kehilangan analit dan kontaminasi;
5. menjelaskan syarat baku primer dan peran berbagai jenis blangko;
6. menurunkan dan menghitung garis kuadrat terkecil, ketidakpastian kemiringan dan titik potong, dan ketidakpastian konsentrasi yang dibaca dari kurva kalibrasi;
7. memakai adisi standar dan standar internal, serta memilih di antara kalibrasi eksternal, adisi standar, dan standar internal;
8. menghitung kepekaan, batas deteksi, dan batas kuantitasi, serta menilai rentang linear;
9. merencanakan validasi metode, termasuk uji perolehan kembali;
10. membaca kartu kendali dan menilai hasil uji profisiensi dengan skor *z*.
:::

::: {.mat}
**Prasyarat**

Bab 2, terutama rambatan galat (subbab 2.6), simpangan baku dan derajat kebebasan (2.7), selang kepercayaan dan *t* (2.8), serta uji *t* (2.9). Konsentrasi dan pengenceran (subbab 1.8–1.9). Nilai *t* ada di Tabel 2.1 dan Lampiran F.
:::

::: {.strategi}
**Jalur baca · 3.1, 3.6, 3.11**

Satu angka di laporan berawal dari segenggam bahan di lapangan, dan setiap langkah di antaranya dapat menambah galat. Subbab 3.1 membahas mengapa sampel yang diambil belum tentu mewakili populasinya, subbab 3.6 mengubah sinyal alat menjadi kadar lewat kurva kalibrasi, dan subbab 3.11 menguji apakah seluruh rangkaian itu memberi hasil yang benar. Ikuti satu sampel dari tempat pengambilan sampai menjadi titik pada kurva kalibrasi, maka bab ini akan terasa sebagai satu cerita.

**Cek setelah contoh.** Tanyakan langkah mana yang ikut diuji oleh pengulanganmu: mengukur ulang larutan yang sama hanya menguji alat, sedangkan mengambil ulang sampel dari lokasi asal menguji seluruh rantai, termasuk sampling.
:::

## 3.1 Sampel dan populasi; galat sampling

Kimiawan analitik memakai dua kata yang sering dicampuradukkan. **Populasi** (atau *lot*, *bahan ruahan*) adalah seluruh bahan yang ingin kita ketahui komposisinya: 5000 ton bijih, satu danau, semua tablet dalam satu kali produksi, darah seorang pasien. **Sampel** adalah bagian kecil yang benar-benar diambil dan dianalisis. Seluruh tujuan sampling adalah memperoleh sampel yang **mewakili** (representatif): komposisinya sama dengan komposisi rata-rata populasi, sejauh yang dapat dicapai.

Dalam statistika, kata "sampel" berarti kumpulan hasil pengukuran, seperti di Bab 2. Dalam kimia, kata itu berarti bahan fisik. Bila perlu dibedakan, bahan yang diambil dari lapangan disebut **sampel bruto** (*gross sample*), bagian yang dibawa ke laboratorium setelah diperkecil disebut **sampel laboratorium**, dan bagian yang benar-benar ditimbang atau dipipet untuk satu kali analisis disebut **alikuot** atau **porsi uji** (*test portion*). Dari sampel bruto berukuran ratusan kilogram sampai alikuot 0,2500 g, setiap langkah pengecilan dapat menimbulkan galat.

### Mengapa sampel bisa tidak mewakili

Bila populasinya homogen sempurna, misalnya larutan garam yang sudah diaduk rata, setiap tetes mewakili seluruh larutan, dan sampling tidak menimbulkan masalah. Masalah muncul karena kebanyakan bahan di alam dan di industri **heterogen**:

- **Heterogen dalam skala besar**: kadar polutan di sungai berbeda antara tepi dan tengah, antara permukaan dan dasar, antara pagi dan siang. Bijih di bagian atas tumpukan sudah tersortir oleh angin dan hujan. Tablet yang dibuat di awal produksi mungkin berbeda dengan yang dibuat di akhir.
- **Heterogen dalam skala butir**: bahan padat tersusun atas partikel-partikel yang komposisinya berbeda. Dalam bijih emas, emas terkumpul dalam butir-butir kecil yang jarang. Sejumput bijih yang kebetulan memuat satu butir emas akan memberi kadar jauh lebih besar daripada sejumput yang tidak memuatnya.
- **Segregasi**: partikel yang berbeda ukuran atau kerapatan cenderung memisah ketika bahan dipindahkan, digoyang, atau dituang. Partikel besar naik ke atas wadah yang digoyang (efek "kacang Brasil"), partikel berat tenggelam.

Akibatnya, dua sampel dari populasi yang sama akan memberi hasil yang berbeda bahkan bila analisisnya sempurna. Perbedaan itu disebut **galat sampling**. Ia bersifat acak bila sampel diambil secara acak; ia menjadi sistematik bila cara pengambilannya condong ke satu bagian populasi, misalnya selalu mengambil air dari tepi sungai karena lebih mudah dijangkau.

### Variansi sampling dan variansi analisis dijumlahkan

Bayangkan kita mengambil beberapa sampel dari populasi yang sama dan menganalisis masing-masing sekali. Sebaran hasilnya, dengan simpangan baku keseluruhan $s_\text{o}$, datang dari dua sumber yang bebas satu sama lain: sampel-sampel itu memang berbeda komposisinya (simpangan baku sampling $s_\text{s}$), dan setiap analisis mempunyai galat acak (simpangan baku metode $s_\text{m}$). Karena kedua sumber itu bebas, **variansinya** yang dijumlahkan, persis seperti rambatan galat pada penjumlahan (subbab 2.6):

$$s_\text{o}^2 = s_\text{s}^2 + s_\text{m}^2 \qquad \text{(3.1)}$$

Persamaan sederhana ini membawa pelajaran yang sangat praktis. Karena yang dijumlahkan adalah kuadratnya, sumber yang lebih besar mendominasi dengan cepat. Gambar 3.1 memperlihatkannya.

![Gambar 3.1 Simpangan baku keseluruhan $s_\text{o}$ sebagai fungsi simpangan baku metode analisis $s_\text{m}$, untuk simpangan baku sampling $s_\text{s}$ = 6 % (atas) dan 3 % (bawah). Bila $s_\text{m}$ sudah kurang dari sepertiga $s_\text{s}$ (titik bulat), memperbaiki analisis hampir tidak mengubah $s_\text{o}$; yang perlu diperbaiki adalah sampling.](fig/sampling-analisis.png)

::: {.contoh}
**Contoh 3.1 · Memperbaiki analisis atau sampling?**

Kadar tembaga dalam tanah sawah di sekitar suatu pabrik ditentukan dengan mengambil beberapa sampel dari petak yang sama. Metode analisisnya mempunyai simpangan baku relatif 2,0 %, dan dari pengalaman sebelumnya simpangan baku sampling sekitar 6,0 %. (a) Berapa simpangan baku keseluruhan? (b) Laboratorium menawarkan metode baru yang dua kali lebih presisi ($s_\text{m}$ = 1,0 %) tetapi tiga kali lebih mahal. Apakah layak? (c) Bagaimana bila, alih-alih itu, sampling diperbaiki sehingga $s_\text{s}$ = 3,0 %?

**Perkiraan.** Karena 6 jauh lebih besar daripada 2, totalnya hanya sedikit di atas 6 %.

**Penyelesaian.** (a) $s_\text{o} = \sqrt{6{,}0^2 + 2{,}0^2} = \sqrt{40} = 6{,}3\,\%$.

(b) $s_\text{o} = \sqrt{6{,}0^2 + 1{,}0^2} = 6{,}1\,\%$. Ketidakpastian keseluruhan turun dari 6,3 % menjadi 6,1 %, praktis tidak berubah.

(c) $s_\text{o} = \sqrt{3{,}0^2 + 2{,}0^2} = 3{,}6\,\%$, hampir separuhnya.

**Memahami hasil.** Uang dan tenaga lebih bermanfaat bila dipakai untuk memperbaiki sampling: mengambil lebih banyak titik, mencampur sampel dengan lebih baik, atau menggiling lebih halus. Pedoman praktis yang sering dipakai: bila $s_\text{m}$ sudah kurang dari sepertiga $s_\text{s}$, metode analisis sudah cukup baik untuk masalah itu. Pada kasus (a), $s_\text{m}$ = 2,0 sedikit di atas sepertiga dari 6,0; metode yang sekarang sudah memadai.
:::

Bagaimana kita mengetahui $s_\text{s}$? Caranya adalah memisahkan kedua sumber dengan rancangan percobaan. Analisis setiap sampel beberapa kali. Sebaran di antara ulangan dari *satu* sampel memberi $s_\text{m}$. Sebaran rerata antarsampel memberi $s_\text{o}$, dan $s_\text{s}^2 = s_\text{o}^2 - s_\text{m}^2$. Teknik statistik yang memisahkan sumber variansi seperti ini secara lengkap disebut analisis variansi (ANOVA); ia dibahas di buku *Statistika untuk Kimia*.

::: {.kuis}
**Kuis cepat 3.1**

Sebaran hasil dari enam sampel tablet yang masing-masing dianalisis sekali mempunyai simpangan baku relatif 2,5 %. Analisis berulang dari satu larutan tablet mempunyai simpangan baku relatif 0,8 %. Berapa simpangan baku relatif yang berasal dari keragaman antartablet?
:::

## 3.2 Berapa banyak sampel dan berapa besar: teori sampling sederhana

Dua pertanyaan perencanaan muncul dalam setiap pekerjaan sampling: **berapa banyak** sampel yang harus diambil, dan **berapa besar** setiap sampel. Keduanya dapat dijawab secara kuantitatif.

### Jumlah sampel

Bila setiap sampel dianalisis dan hasilnya dirata-ratakan, ketidakpastian rerata turun dengan akar jumlah sampel, sama seperti rerata ulangan pengukuran (subbab 2.7). Misalkan sampling mendominasi ketidakpastian, dan kita ingin rerata *n* sampel berada dalam ±*e* dari nilai sebenarnya pada tingkat kepercayaan tertentu. Dari selang kepercayaan $\pm t s_\text{s}/\sqrt{n} = \pm e$:

$$n = \frac{t^2 s_\text{s}^2}{e^2} \qquad \text{(3.2)}$$

dengan $s_\text{s}$ dan *e* dinyatakan dalam satuan yang sama (keduanya relatif, atau keduanya absolut). Ada satu kesulitan: *t* bergantung pada *n*, yang belum diketahui. Dalam perencanaan ini kita memakai taksiran variasi terdahulu sebagai perkiraan *s* yang akan dihitung dari sampel baru. Mulailah dengan *z* = 1,96 untuk tingkat kepercayaan 95 %, bulatkan *n* ke atas, lalu periksa apakah $t_{0{,}975,\,n-1}s_\text{s}/\sqrt{n} \leq e$. Naikkan *n* satu per satu sampai syarat terpenuhi. Periksa juga bahwa satu sampel lebih sedikit belum cukup. Jika langsung mengganti *n* dengan hasil perhitungan yang dibulatkan setiap kali, dua nilai bisa muncul bergantian. Jika σ populasi memang diketahui, gunakan *z* langsung. Hasil perencanaan ini tidak menjamin bahwa *s* pada data baru akan tepat sama.

::: {.contoh}
**Contoh 3.2 · Berapa titik sampling?**

Pengalaman dengan tanah sawah dari Contoh 3.1 memberi $s_\text{s}$ = 6,0 % (relatif). Berapa sampel yang harus diambil dan dirata-ratakan agar rerata berada dalam ±4,0 % (relatif) dari kadar sebenarnya pada tingkat kepercayaan 95 %? Abaikan galat analisis.

**Perkiraan.** Dengan *z* ≈ 2: $n \approx (2 \times 6/4)^2 = 9$. Karena *t* untuk sampel sedikit lebih besar daripada 2, hasilnya sedikit lebih banyak.

**Penyelesaian.** Tebakan pertama dengan *z* = 1,96: $n = (1{,}96 \times 6{,}0/4{,}0)^2 = 8{,}6$, dibulatkan ke atas menjadi 9.

Iterasi kedua: untuk *n* = 9, ν = 8, *t* = 2,306: $n = (2{,}306 \times 1{,}5)^2 = 12{,}0$, jadi 12.

Iterasi ketiga: untuk *n* = 12, ν = 11, *t* = 2,201: $n = (2{,}201 \times 1{,}5)^2 = 10{,}9$, dibulatkan 11.

Periksa *n* = 11: ν = 10, *t* = 2,228, $n = (2{,}228 \times 1{,}5)^2 = 11{,}2$; ini sedikit lebih dari 11, jadi 11 belum cukup. Dengan 12 sampel syaratnya terpenuhi (10,9 ≤ 12). Diperlukan **12 sampel**.

**Memahami hasil.** Tebakan dengan *z* (9 sampel) terlalu optimistis karena tidak memperhitungkan bahwa $s_\text{s}$ sendiri diperkirakan dari data. Perhatikan juga betapa mahalnya ketelitian: untuk ±2 % alih-alih ±4 %, *n* meningkat dari 12 menjadi 38 sampel (untuk 37 sampel, 2,028 × 6/√37 ≈ 2,0005 %, sedikit di atas target). Itulah sebabnya tujuan ketelitian harus ditetapkan sesuai keperluan, bukan "seteliti mungkin".
:::

### Ukuran sampel: konstanta sampling Ingamells

Pertanyaan kedua lebih halus. Pada bahan padat yang heterogen dalam skala butir, sejumput kecil bahan memuat sedikit partikel, sehingga komposisinya sangat dipengaruhi kebetulan partikel mana yang ikut terambil. Sampel yang lebih besar memuat lebih banyak partikel, dan kebetulan itu saling meratakan. Untuk bahan yang tercampur rata, pengamatan menunjukkan bahwa simpangan baku relatif sampling *R* (dalam persen) dan massa sampel *m* memenuhi

$$m R^2 = K_\text{s} \qquad \text{(3.3)}$$

**Konstanta sampling** $K_\text{s}$ (diperkenalkan C. O. Ingamells pada 1970-an) adalah massa sampel yang memberi simpangan baku sampling 1 %. Ia ditentukan dari percobaan: ambil beberapa porsi dengan massa yang sama, analisis, hitung *R*, lalu $K_\text{s} = mR^2$. Setelah $K_\text{s}$ diketahui, massa yang diperlukan untuk *R* berapa pun dapat dihitung.

::: {.contoh}
**Contoh 3.3 · Berapa gram yang harus ditimbang?**

Serangkaian porsi 1,0 g dari bijih yang sudah digiling dan dicampur memberi simpangan baku relatif 5,0 % untuk kadar tembaganya, jauh lebih besar daripada simpangan baku metode. (a) Hitung $K_\text{s}$. (b) Berapa massa porsi agar *R* = 2,0 %? (c) Seorang analis ingin memakai porsi 0,25 g untuk menghemat pereaksi. Berapa *R* yang ia dapat?

**Perkiraan.** Dari 5 % menuju 2 % berarti simpangan relatif perlu diperkecil 2,5 kali. Bila bervariasi menurut kebalikan akar massa, porsi perlu diperbesar lebih dari enam kali.

**Penyelesaian.** (a) $K_\text{s} = 1{,}0 \times 5{,}0^2 = 25$ g.

(b) $m = 25/2{,}0^2 = 6{,}3$ g.

(c) $R = \sqrt{25/0{,}25} = 10\,\%$.

**Memahami hasil.** Untuk menurunkan *R* menjadi setengahnya, massa harus empat kali lipat. Sebaliknya, memperkecil porsi empat kali menggandakan galat sampling. Bila 6,3 g terlalu banyak untuk satu analisis, ada dua jalan keluar: giling bahan lebih halus (yang menurunkan $K_\text{s}$, lihat contoh berikut), atau larutkan porsi besar lalu ambil alikuot dari larutannya, karena larutan homogen dan alikuotnya tidak menimbulkan galat sampling lagi.
:::

### Mengapa menggiling begitu menolong: menghitung partikel

Hubungan persamaan (3.3) dapat dipahami dari model paling sederhana. Andaikan bahan terdiri atas dua jenis partikel yang ukurannya sama: sebagian kecil *p* adalah partikel "kaya" yang mengandung analit, sisanya partikel "kosong". Mengambil *n* partikel secara acak seperti mengundi *n* kali dengan peluang *p*. Banyaknya partikel kaya mengikuti sebaran binomial, dengan simpangan baku $\sqrt{np(1-p)}$. Dibagi dengan banyaknya rata-rata *np*, simpangan baku relatifnya

$$\sigma_\text{r} = \sqrt{\frac{1-p}{np}} \qquad\Longrightarrow\qquad n = \frac{1-p}{p\,\sigma_\text{r}^2} \qquad \text{(3.4)}$$

Massa sampel sebanding dengan *n* kali massa satu partikel, dan massa satu partikel sebanding dengan pangkat tiga diameternya. Itulah kuncinya: menggiling sampai diameter partikel setengahnya mengurangi massa yang diperlukan **delapan kali**.

::: {.contoh}
**Contoh 3.4 · Menggiling atau menimbang lebih banyak?**

Sebuah bijih mengandung mineral berharga sebagai partikel tersendiri yang jumlahnya 1 % dari semua partikel (*p* = 0,01). Kerapatan bijih 2,6 g/cm³. Berapa massa sampel yang diperlukan agar simpangan baku relatif sampling 1 % bila bijih digiling sampai diameter partikel (a) 0,1 mm; (b) 0,05 mm; (c) 0,02 mm? Anggap partikel berbentuk bola.

**Perkiraan.** Dengan *p* kecil, *n* ≈ 1/(*p*σ_r²) = 1/(0,01 × 10⁻⁴) = 10⁶ partikel. Sejuta partikel kecil masih bisa ringan.

**Penyelesaian.** $n = (1 - 0{,}01)/(0{,}01 \times 0{,}01^2) = 9{,}9 \times 10^5$ partikel.

(a) Massa satu partikel: $\frac{\pi}{6}d^3\rho = 0{,}5236 \times (0{,}010\ \text{cm})^3 \times 2{,}6\ \text{g cm}^{-3} = 1{,}36 \times 10^{-6}$ g. Massa sampel $= 9{,}9 \times 10^5 \times 1{,}36 \times 10^{-6} = 1{,}35$ g.

(b) Diameter setengahnya, massa partikel seperdelapannya: $1{,}70 \times 10^{-7}$ g; massa sampel 0,17 g.

(c) $1{,}09 \times 10^{-8}$ g per partikel; massa sampel 0,011 g = 11 mg.

**Memahami hasil.** Penggilingan dari 0,1 mm menjadi 0,02 mm (lima kali lebih halus) mengurangi massa yang diperlukan 125 kali. Itulah sebabnya hampir setiap prosedur analisis bahan padat dimulai dengan menggiling dan mengayak. Model dua jenis partikel memang sederhana, tetapi ia menangkap inti persoalan: galat sampling ditentukan oleh **jumlah partikel** yang memuat analit, bukan oleh massa itu sendiri. Analit yang jarang (*p* kecil) memerlukan sampel jauh lebih besar; itulah sebabnya penentuan emas dalam bijih memakai porsi puluhan gram, sedangkan penentuan silikon dalam bijih yang sama cukup dengan sepersekiannya.
:::

![Gambar 3.2 Simpangan baku relatif sampling sebagai fungsi massa sampel (skala logaritma), dari model partikel pada Contoh 3.4, untuk tiga ukuran partikel. Setiap garis mempunyai kemiringan −1/2 (*R* ∝ 1/√*m*, persamaan (3.3)); menggiling menggeser garis ke kiri sebanding dengan pangkat tiga diameter.](fig/ukuran-sampel.png)

::: {.otak}
**Otak-atik: sampel yang benar-benar sudah homogen**

Pada larutan, "partikel"-nya adalah molekul atau ion. Satu mikroliter larutan 1 µM mengandung $10^{-6}\ \text{L} \times 10^{-6}\ \text{mol L}^{-1} \times 6{,}02 \times 10^{23} = 6 \times 10^{11}$ molekul analit. Dengan persamaan (3.4) dan *p* sangat kecil, $\sigma_\text{r} \approx 1/\sqrt{np} = 1/\sqrt{6 \times 10^{11}} \approx 10^{-6}$, yaitu satu per sejuta. Galat sampling pada larutan sama sekali tidak berarti, kecuali pada skala yang luar biasa kecil. Misalnya, satu femtoliter (10⁻¹⁵ L, kira-kira volume satu bakteri) larutan 1 nM hanya memuat rata-rata 0,6 molekul! Pada skala seperti itu, kimia analitik sel tunggal berhadapan dengan galat sampling yang sama dengan penambang emas, hanya saja "butirnya" molekul.
:::

::: {.kuis}
**Kuis cepat 3.2**

(a) Bila $K_\text{s}$ = 40 g, berapa *R* untuk porsi 0,50 g? (b) Sampling acak dengan $s_\text{s}$ = 10 % dan target ±5 % (95 %): berapa sampel yang diperlukan?
:::

## 3.3 Rencana sampling dan penanganan sampel

Rumus di subbab 3.2 menganggap sampel diambil **secara acak**: setiap bagian populasi mempunyai peluang yang sama untuk terambil. Di lapangan, keacakan itu tidak terjadi dengan sendirinya. Ia harus direncanakan. **Rencana sampling** menjawab di mana, kapan, berapa banyak, dengan alat apa, dan oleh siapa sampel diambil, dan rencana itu ditulis sebelum berangkat ke lapangan.

### Jenis-jenis rancangan sampling

- **Sampling acak** (*random sampling*): titik sampling dipilih dengan bilangan acak, misalnya koordinat pada peta petak tanah atau nomor kemasan dalam satu gudang. Sampling acak tidak bias, tetapi dapat secara kebetulan melewatkan bagian populasi yang penting.
- **Sampling sistematik**: sampel diambil pada selang yang teratur, misalnya setiap 10 m pada kisi, atau setiap jam dari aliran limbah. Mudah dilakukan dan meliput seluruh populasi secara merata. Bahayanya, bila populasi mempunyai pola yang berulang dengan periode yang sama dengan selang sampling (pabrik yang membuang limbah setiap jam tepat pada menit ke-30), hasilnya bias.
- **Sampling berlapis** (*stratified*): populasi dibagi menjadi lapisan yang diketahui berbeda (kedalaman tanah 0–20 cm dan 20–40 cm, shift pagi dan malam, hulu dan hilir), lalu sampel diambil secara acak dari setiap lapisan. Cara ini memberi informasi tentang setiap lapisan dan, bila jumlah sampel tiap lapisan sebanding dengan ukurannya, rerata seluruh populasi yang lebih presisi daripada sampling acak murni.
- **Sampling berdasarkan pertimbangan** (*judgmental*): analis memilih titik yang dianggap paling penting, misalnya tepat di bawah pipa pembuangan. Berguna untuk mencari sumber pencemaran, tetapi hasilnya tidak mewakili rata-rata populasi dan tidak boleh dipakai untuk itu.

Sampel yang diambil dari banyak titik dapat dianalisis satu per satu, atau dicampur menjadi satu **sampel komposit** yang dianalisis sekali. Sampel komposit menghemat biaya analisis dan memberi rerata yang baik, tetapi menghapus informasi tentang keragaman: kita tidak tahu lagi apakah ada satu titik dengan kadar sangat tinggi. Untuk memeriksa apakah tanah memenuhi batas rata-rata, komposit memadai. Untuk mencari titik panas pencemaran, sampel harus dianalisis terpisah.

![Gambar 3.3 Empat rancangan sampling pada petak berbentuk persegi panjang yang sama. Sampling acak, sistematik (kisi), berlapis (petak dibagi menjadi tiga lapisan yang diketahui berbeda, misalnya jarak dari sumber), dan berdasarkan pertimbangan (titik dipilih dekat saluran pembuangan).](fig/rancangan.png)

### Mengecilkan sampel bruto

Sampel bruto bahan padat bisa berupa puluhan kilogram. Untuk mengecilkannya tanpa kehilangan sifat mewakili, bahan digiling (mengurangi ukuran partikel), dicampur, lalu dibagi. Pembagian dilakukan dengan cara yang tidak memberi peluang pada analis untuk memilih:

- **Pengerucutan dan pemerempatan** (*coning and quartering*): bahan ditumpuk menjadi kerucut, diratakan menjadi cakram, dibagi empat, dan dua perempat yang berseberangan dibuang. Langkah diulang sampai massanya cukup kecil.
- **Pembagi riffle**: kotak bersekat-sekat sempit yang selang-seling mengalirkan bahan ke dua penampung. Bahan yang dituang dibagi dua secara otomatis, dan cara ini lebih cepat dan lebih tidak bias daripada pemerempatan.

Setiap kali bahan dibagi, ukuran partikel harus cukup kecil untuk massa yang tersisa, sesuai persamaan (3.3). Membagi bahan yang masih berbutir kasar menjadi porsi kecil adalah sumber galat sampling yang paling sering.

### Mengawetkan dan menyimpan sampel

Sampel mulai berubah sejak diambil. Air sungai berisi bakteri yang memakan nitrat dan fosfat. Logam dalam air menempel pada dinding wadah atau mengendap sebagai hidroksida. Senyawa organik yang mudah menguap lolos ke ruang udara di atas cairan. Sayuran kehilangan vitamin C karena oksidasi. Karena itu prosedur baku menetapkan wadah, cara pengawetan, dan waktu simpan maksimum. Beberapa contoh yang umum:

- Untuk banyak logam dalam air, contoh metode EPA 200.8 membedakan fraksi terlarut dan yang dapat diperoleh kembali dari sampel utuh. Untuk fraksi terlarut, penyaringan 0,45 µm mendahului pengawetan filtrat dengan HNO₃ hingga pH < 2. Ikuti syarat wadah khusus metode. Raksa pada kadar sangat rendah memerlukan perhatian tersendiri.
- Bentuk nutrien yang diukur menentukan pengawetan. Pendinginan memperlambat perubahan biologis, tetapi persyaratan penyaringan, keasaman dan lama simpan untuk ortofosfat, fosfor total dan amonia berbeda.
- Senyawa organik mudah menguap: botol kaca diisi penuh tanpa ruang udara, ditutup septum, didinginkan.
- Oksigen terlarut: diikat langsung di lapangan (cara Winkler, Bab 13) karena kadarnya berubah begitu wadah dibuka.

Wadah, alat sampling, dan pereaksi pengawet sendiri dapat menjadi sumber **kontaminasi**. Kisah Clair Patterson di Bab 1 memperlihatkan betapa ekstremnya hal ini pada analisis kelumit: timbal dari debu laboratorium jauh lebih banyak daripada timbal dalam sampel. Sampel yang diambil untuk analisis kelumit memerlukan **blangko lapangan** (subbab 3.5) yang ikut menjalani seluruh perjalanan sampel.

Setiap sampel juga memerlukan **rantai pengawasan** (*chain of custody*): catatan tentang siapa mengambil, kapan, di mana, dengan cara apa, siapa memegangnya kemudian, dan bagaimana ia disimpan. Bagi sampel yang hasilnya dapat menjadi bukti hukum (sengketa pencemaran, kasus forensik, sengketa dagang), catatan ini sama pentingnya dengan hasil analisisnya.

::: {.contoh}
**Contoh 3.5 · Rerata lahan dari sampling berlapis**

Lahan 4,0 ha dibagi dua lapis: lapis A (1,0 ha, berbatasan dengan jalan) dan lapis B (3,0 ha, sisanya). Dari setiap lapis diambil 4 sampel tanah secara acak. Rerata kadar kadmium lapis A 2,6 mg/kg dan lapis B 0,8 mg/kg. (a) Berapa rerata kadar seluruh lahan? (b) Seorang teknisi mencampur kedelapan sampel dengan massa sama menjadi satu komposit. Kadar berapa yang akan ia dapat, dan apa salahnya? (c) Sampel bruto lapis B seberat 25 kg akan dikecilkan dengan pemerempatan sampai kurang dari 1 kg. Berapa kali pemerempatan diperlukan?

**Perkiraan.** Lapis B tiga kali lebih luas, jadi rerata lahan harus lebih dekat ke 0,8 daripada ke 2,6.

**Penyelesaian.** (a) Rerata dibobot menurut luas lapis:

$$\bar{x} = \frac{1{,}0 \times 2{,}6 + 3{,}0 \times 0{,}8}{4{,}0} = 1{,}25\ \text{mg/kg}$$

(b) Komposit dengan massa sama dari 4 + 4 sampel memberi rerata tak berbobot $(2{,}6 + 0{,}8)/2 = 1{,}7$ mg/kg. Hasil ini terlalu tinggi 36 %, karena lapis A, yang hanya seperempat lahan, menyumbang separuh massa komposit. Komposit yang benar mengambil massa sebanding dengan luas: setiap sampel lapis A menyumbang 1 bagian massa dan setiap sampel lapis B 3 bagian.

(c) Setiap pemerempatan membuang setengah bahan: 25 → 12,5 → 6,25 → 3,1 → 1,6 → 0,78 kg. Diperlukan 5 kali, dengan bahan digiling lebih halus sebelum langkah-langkah terakhir agar ukuran partikel sesuai dengan massa yang tersisa (persamaan (3.3)).

**Memahami hasil.** Sampling berlapis sengaja mengambil lebih banyak sampel dari bagian yang menarik (dekat jalan), dan itu sah selama perhitungan rerata memberi setiap lapis bobot yang benar. Kesalahan (b) tidak dapat ditemukan dari hasil analisis komposit itu sendiri, seteliti apa pun analisisnya; ia hanya dapat dicegah oleh rencana yang ditulis sebelum sampel dicampur. Bila batas kadmium tanah misalnya 1,5 mg/kg, komposit yang salah membuat lahan "gagal", padahal rerata sebenarnya di bawah batas, sedangkan lapis A sendiri memang perlu ditangani.
:::

::: {.awas}
**Awas: sampel yang paling mudah diambil jarang mewakili**

Bagian atas karung, tepi sungai yang dangkal, tablet di bagian atas botol: sampel seperti ini menggoda karena mudah dijangkau. Namun kemudahan bukan keacakan. Bahan di atas karung telah tersegregasi, air di tepi sungai mengalir lebih lambat dan menerima limpasan, tablet di atas botol mungkin mengalami kelembapan lebih banyak. Galat sampling sistematik semacam ini tidak dapat dideteksi dari data hasil analisis, sebanyak apa pun ulangannya. Ia hanya dapat dicegah oleh rencana sampling.
:::

::: {.kuis}
**Kuis cepat 3.3**

Kamu diminta memeriksa apakah rata-rata kadar kadmium tanah di sebuah lahan pertanian seluas 4 hektare melampaui batas. Lahan itu berbatasan dengan jalan raya di sisi utara. Rancangan sampling apa yang kamu pilih? Apakah sampel boleh dikompositkan?
:::

## 3.4 Menyiapkan sampel: pelarutan, destruksi basah dan kering, peleburan

Kebanyakan metode analisis (titrasi, spektrofotometri, AAS, ICP, kromatografi cair) memerlukan analit dalam **larutan**. Bahan padat seperti tanah, batuan, paduan logam, jaringan tumbuhan, makanan, dan plastik harus dilarutkan lebih dahulu. Langkah ini sering yang paling lama, paling berbahaya, dan paling banyak menimbulkan galat dalam seluruh prosedur. Tujuannya ada tiga, dan ketiganya sering bertentangan:

1. **Lengkap**: seluruh analit harus masuk ke larutan.
2. **Tanpa kehilangan**: analit tidak boleh menguap, mengendap, atau tertinggal di wadah.
3. **Tanpa kontaminasi**: pereaksi dan wadah tidak boleh menambah analit.

### Pelarutan dengan asam

Banyak logam, paduan, karbonat, dan oksida larut dalam asam mineral:

- **HCl**: melarutkan logam yang potensialnya lebih negatif daripada hidrogen (Fe, Zn, Al) serta karbonat dan banyak oksida. Klorida yang mudah menguap (misalnya GeCl₄, AsCl₃, SnCl₄) dapat hilang bila dipanaskan.
- **HNO₃**: asam pengoksidasi yang melarutkan logam yang tidak larut dalam HCl (Cu, Ag, Pb) dan mengoksidasi bahan organik. Beberapa logam (Al, Cr) menjadi pasif dalam HNO₃ pekat.
- **Air raja** (HCl : HNO₃ = 3 : 1): melarutkan emas dan platina karena gabungan daya oksidasi dan pembentukan kompleks klorido.
- **H₂SO₄ pekat panas**: pengering dan pengoksidasi yang kuat; titik didihnya tinggi (sekitar 340 °C) sehingga dipakai untuk menghancurkan bahan organik (cara Kjeldahl untuk nitrogen, Bab 9).
- **HClO₄ pekat panas**: pengoksidasi yang sangat kuat. Bila panas dan pekat, ia dapat **meledak** dengan bahan organik. Bahan organik selalu dioksidasi dulu dengan HNO₃, dan HClO₄ hanya dipakai dalam lemari asam khusus.
- **HF**: satu-satunya asam yang melarutkan silikat, karena membentuk SiF₄ yang menguap atau ion SiF₆²⁻. HF sangat beracun dan menembus kulit; ia merusak tulang tanpa terasa sakit pada awalnya. Pekerjaan dengan HF memerlukan wadah teflon atau platina dan gel kalsium glukonat sebagai penawar di dekat tempat kerja.

### Destruksi basah dan destruksi kering

Untuk menentukan logam dalam bahan organik (daun, ikan, darah, makanan), bahan organiknya harus dihancurkan lebih dahulu.

**Destruksi basah** memakai asam pengoksidasi (biasanya HNO₃, kadang dengan H₂O₂, H₂SO₄, atau HClO₄) yang dipanaskan bersama sampel sampai larutan jernih. **Destruksi gelombang mikro** dalam bejana tertutup kini menjadi cara baku: bejana teflon yang tahan tekanan memungkinkan asam dipanaskan jauh di atas titik didih normalnya, misalnya 200–250 °C untuk HNO₃. Reaksinya selesai dalam beberapa puluh menit, asam yang diperlukan sedikit (lebih sedikit kontaminasi), dan unsur mudah menguap tetap terkurung di dalam bejana.

**Destruksi kering** (pengabuan) memanaskan sampel dalam cawan porselen atau platina di tanur pada 450–550 °C sampai bahan organik terbakar, lalu abunya dilarutkan dalam asam. Cara ini sederhana dan dapat menangani sampel besar, tetapi unsur-unsur yang mudah menguap atau membentuk senyawa mudah menguap dapat **hilang**: raksa hampir pasti hilang, dan arsen, selenium, kadmium, dan timbal dapat hilang sebagian bergantung pada suhu dan matriks. Sebagian analit juga dapat terikat pada dinding cawan atau pada silikat dalam abu.

### Peleburan

Bahan yang tidak larut dalam asam (silikat, banyak oksida logam seperti Al₂O₃, TiO₂, Cr₂O₃, mineral seperti kromit dan kasiterit) dilarutkan dengan **peleburan**: sampel dicampur dengan garam (fluks) berlebih 5–20 kali, lalu dipanaskan sampai fluks meleleh pada 300–1100 °C. Lelehan garam pada suhu setinggi itu adalah pelarut yang sangat agresif. Setelah dingin, leburan larut dalam air atau asam encer. Fluks yang umum: Na₂CO₃ untuk silikat (fluks basa); K₂S₂O₇ (kalium pirosulfat) untuk oksida logam (fluks asam); litium metaborat LiBO₂ untuk silikat yang akan dianalisis dengan ICP atau fluoresensi sinar-X; Na₂O₂ untuk mineral yang sukar dioksidasi seperti kromit. Kerugian peleburan: fluks dalam jumlah besar membawa kontaminasi dan menghasilkan larutan dengan kadar garam tinggi, yang dapat mengganggu pengukuran (efek matriks, subbab 3.8).

::: {.contoh}
**Contoh 3.6 · Dari larutan destruksi kembali ke sampel**

Sebanyak 0,5012 g tanah kering didestruksi dengan asam dalam gelombang mikro, lalu diencerkan sampai 50,00 mL. Pengukuran AAS memberi kadar timbal 0,842 mg/L dalam larutan itu. Blangko metode (seluruh prosedur tanpa sampel) memberi 0,012 mg/L. Hitung kadar timbal dalam tanah dalam mg/kg.

**Perkiraan.** 0,84 mg/L × 0,05 L ≈ 0,042 mg dalam 0,5 g, yaitu sekitar 84 mg per kg.

**Penyelesaian.** Konsentrasi bersih dalam larutan: 0,842 − 0,012 = 0,830 mg/L.
$$w_\text{Pb} = \frac{0{,}830\ \text{mg L}^{-1} \times 0{,}05000\ \text{L}}{0{,}5012 \times 10^{-3}\ \text{kg}} = 82{,}8\ \text{mg/kg}$$

**Memahami hasil.** Tanpa koreksi blangko hasilnya 84,0 mg/kg, sekitar 1,4 % terlalu tinggi. Koreksi blangko kecil pada contoh ini, tetapi pada kadar yang lebih rendah ia bisa menjadi sebagian besar sinyal. Perhatikan juga bahwa kadar dinyatakan per kilogram tanah **kering**; tanah yang ditimbang dalam keadaan lembap harus dikoreksi dengan kadar airnya, dan basis yang dipakai harus disebut dalam laporan (subbab 2.13).
:::

::: {.kuis}
**Kuis cepat 3.4**

Untuk setiap analisis, pilih cara penyiapan sampel dan sebutkan satu bahaya galatnya: (a) raksa dalam ikan; (b) silikon dalam semen; (c) besi dalam tablet suplemen; (d) tembaga dalam kawat kuningan.
:::

## 3.5 Standar: baku primer, bahan acuan baku, blangko

Setiap hasil analisis kuantitatif, pada akhirnya, adalah perbandingan dengan sesuatu yang jumlahnya diketahui. Pada titrasi, pembanding itu adalah larutan baku yang konsentrasinya ditetapkan dengan menimbang zat murni. Pada metode instrumental, pembanding itu adalah larutan standar yang dipakai untuk membuat kurva kalibrasi. Karena itu **mutu standar membatasi mutu hasil**: tidak ada hasil yang lebih akurat daripada standar yang dipakai untuk membandingkannya.

### Baku primer

**Baku primer** adalah zat yang cukup murni dan stabil sehingga larutan dengan konsentrasi yang diketahui dapat dibuat langsung dengan menimbangnya. Syaratnya:

1. **Kemurnian tinggi** (umumnya ≥ 99,9 %) dan diketahui, dengan cara yang mapan untuk memastikannya.
2. **Stabil di udara**: tidak menyerap air (tidak higroskopis), tidak bereaksi dengan CO₂ atau O₂, tidak kehilangan air kristal, sehingga massanya tetap selama ditimbang.
3. **Dapat dikeringkan** tanpa terurai, untuk menghilangkan air permukaan (subbab 1.14).
4. **Massa molar yang besar**, sehingga massa yang ditimbang untuk sejumlah mol tertentu besar dan galat relatif penimbangan kecil.
5. **Bereaksi secara stoikiometris, cepat, dan lengkap** dengan zat yang dibakukan.
6. Murah dan mudah diperoleh.

Contoh baku primer yang dipakai dalam buku ini: kalium hidrogen ftalat (KHP) dan asam benzoat untuk membakukan basa; natrium karbonat dan tris(hidroksimetil)aminometana (Tris) untuk membakukan asam; natrium oksalat untuk kalium permanganat; kalium dikromat dan kalium iodat sebagai pengoksidasi; natrium klorida dan perak nitrat untuk argentometri. Zat yang tidak memenuhi syarat, misalnya NaOH (higroskopis dan menyerap CO₂), KMnO₄ (mengandung MnO₂ dan terurai pelan), dan HCl (konsentrasinya tidak tetap), dibuat sebagai larutan dengan konsentrasi kira-kira lalu **dibakukan** terhadap baku primer. Larutan yang sudah dibakukan seperti itu disebut **baku sekunder**.

::: {.contoh}
**Contoh 3.7 · Mengapa massa molar yang besar menguntungkan**

Larutan NaOH sekitar 0,1 M akan dibakukan dengan titrasi yang memerlukan sekitar 25 mL, yaitu 2,5 mmol NaOH. Dua baku primer yang dapat dipakai: KHP (*M* = 204,22 g/mol, satu proton asam) dan asam oksalat dihidrat H₂C₂O₄·2H₂O (*M* = 126,07 g/mol, dua proton). Neraca analitik mempunyai ketidakpastian pembacaan ±0,0001 g, dan setiap penimbangan memerlukan dua pembacaan. Bandingkan ketidakpastian relatif penimbangan.

**Perkiraan.** Untuk jumlah ekuivalen yang sama, massa yang ditimbang bertambah sebanding dengan massa per ekuivalen. Galat penimbangan yang sama dalam miligram menjadi lebih kecil secara relatif.

**Penyelesaian.** Massa yang ditimbang:
$$m_\text{KHP} = 2{,}5 \times 10^{-3}\ \text{mol} \times 204{,}22\ \text{g/mol} = 0{,}5106\ \text{g}$$
$$m_\text{oksalat} = \tfrac{1}{2} \times 2{,}5 \times 10^{-3}\ \text{mol} \times 126{,}07\ \text{g/mol} = 0{,}1576\ \text{g}$$

Ketidakpastian massa dari dua pembacaan: $0{,}0001\sqrt{2} = 0{,}000\,14$ g. Ketidakpastian relatif: KHP 0,028 %; asam oksalat 0,090 %.

**Memahami hasil.** Untuk jumlah mol proton yang sama, KHP ditimbang lebih dari tiga kali lebih banyak, sehingga galat relatif penimbangannya tiga kali lebih kecil. Asam oksalat dihidrat juga mempunyai kelemahan lain: air kristalnya dapat sedikit hilang atau bertambah bergantung pada kelembapan, sehingga komposisinya tidak setetap KHP. Inilah alasan KHP menjadi baku primer favorit untuk basa.
:::

### Bahan acuan baku

Bayangkan dua laboratorium menguji seng dalam daun. Larutan seng murni dapat menguji respons alat. Serbuk daun yang nilai kadar sengnya sudah ditetapkan dapat sekaligus menguji apakah seng berhasil dilepaskan dari jaringan daun. Pilih pembanding sesuai bagian prosedur yang ingin diperiksa.

**Bahan acuan** (RM) cukup homogen dan stabil untuk sifat serta kegunaan yang ditentukan. Pada **bahan acuan bersertifikat** (CRM), dokumen dari badan berwenang juga menyatakan nilai sifat tertentu, ketidakpastian dan ketertelusurannya berdasarkan prosedur yang sah. Periksa sifat mana yang benar-benar disertifikasi. CRM dapat digunakan untuk kalibrasi atau pemeriksaan kebenaran sesuai tujuan pada sertifikat. Untuk menilai kebenaran kalibrasi secara independen, gunakan pembanding terpisah.

**Ketertelusuran metrologis** ialah sifat hasil ukur yang memungkinkan kita menghubungkannya dengan acuan melalui rantai kalibrasi terdokumentasi yang tidak terputus. Setiap langkah turut menyumbang ketidakpastian.

### Blangko

**Blangko** adalah sampel yang tidak mengandung analit (atau mengandungnya dalam jumlah yang dapat diabaikan) yang menjalani sebagian atau seluruh prosedur, untuk mengukur sinyal yang tidak berasal dari analit dalam sampel. Jenis blangko dibedakan menurut langkah yang dijalaninya:

- **Blangko pereaksi** atau **blangko kalibrasi**: pelarut dan pereaksi yang dipakai untuk membuat larutan standar. Ia menetapkan titik nol kurva kalibrasi.
- **Blangko metode** (blangko prosedur): menjalani **seluruh** prosedur penyiapan sampel (destruksi, pengenceran, ekstraksi) dengan pereaksi yang sama, tetapi tanpa sampel. Ia mengukur analit yang masuk dari pereaksi, wadah, dan udara laboratorium, seperti pada Contoh 3.6.
- **Blangko lapangan**: wadah berisi air murni atau bahan bebas analit yang dibawa ke lapangan, dibuka di lokasi sampling, diawetkan, diangkut, dan disimpan bersama sampel. Ia mengukur kontaminasi selama sampling dan transportasi.

Blangko tidak hanya dikurangkan. **Variasinya** sama pentingnya, karena ia menentukan konsentrasi terkecil yang dapat dibedakan dari nol (batas deteksi, subbab 3.10). Blangko yang besar tetapi tetap masih dapat dikoreksi; blangko yang berfluktuasi besar membuat analisis kelumit tidak mungkin.

::: {.inti}
**Inti**

Sampel yang mewakili adalah prasyarat untuk hasil yang bermakna. Variansi sampling dan variansi analisis dijumlahkan, sehingga sumber yang lebih besar menentukan, dan sampling sering kali yang lebih besar. Jumlah sampel mengikuti $n = t^2 s_\text{s}^2/e^2$; massa sampel mengikuti $mR^2 = K_\text{s}$, dan menggiling mengurangi massa yang diperlukan sebanding pangkat tiga ukuran partikel. Penyiapan sampel harus lengkap, tanpa kehilangan, dan tanpa kontaminasi. Mutu hasil dibatasi oleh mutu standar; blangko mengukur apa yang bukan berasal dari sampel.
:::

::: {.kuis}
**Kuis cepat 3.5**

Pada analisis raksa dalam air sungai, blangko metode memberi 0,05 µg/L, sedangkan blangko lapangan memberi 0,32 µg/L. Apa yang dapat kamu simpulkan? Apa yang harus dilakukan?
:::
