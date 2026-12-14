# Bab 3 Sampling, Kalibrasi, dan Jaminan Mutu

Di pelabuhan, sebuah tongkang menurunkan 5.000 ton bijih tembaga. Laboratorium penjual melaporkan kadar tembaga 1,20 %, sedangkan laboratorium pembeli memperoleh 1,15 %. Selisihnya hanya 0,05 poin persentase. Namun, untuk setiap seratus ton bijih, selisih itu setara dengan 50 kg tembaga. Untuk seluruh muatan, perbedaan taksiran massa tembaga mencapai 2,5 ton.

Kedua laboratorium lalu mengukur kembali larutan masing-masing. Hasilnya hampir persis seperti semula. Sebelum meminta pengukuran ketiga, ada baiknya kita melihat apa yang terjadi di pelabuhan. Mungkin satu petugas mengambil lebih banyak butiran halus, sementara petugas lain mendapat lebih banyak pecahan batu yang besar. Jika kadar tembaga dalam kedua bagian itu berbeda, kedua laboratorium sejak awal sudah menerima bahan yang berbeda komposisinya.

Di Bab 2 kita belajar membaca sebaran hasil pengukuran. Sekarang kita akan menelusuri sebaran itu sampai ke tempat bahan diambil. Pemilihan sebagian bahan untuk mewakili keseluruhan disebut **sampling** atau pengambilan sampel. Setibanya di laboratorium, sampel masih harus disiapkan agar tembaganya dapat diukur.

Misalkan alat yang kita gunakan mengukur banyaknya cahaya yang diserap larutan. Untuk mengubah pembacaan alat menjadi kadar tembaga, kita membandingkannya dengan pembacaan larutan yang kadar tembaganya sudah diketahui. Proses membangun hubungan antara sinyal dan kadar ini disebut **kalibrasi**.

Kita akan mengikuti perjalanan bahan dari lokasi pengambilan sampai menjadi larutan (subbab 3.1–3.4), lalu memeriksa apa yang ikut masuk bersama pereaksi (subbab 3.5). Sesudah itu kita mempelajari cara memilih dan menggunakan kalibrasi (subbab 3.6–3.9). Bagian terakhir membahas **jaminan mutu**. Di sana kita melihat bukti yang perlu dikumpulkan agar hasil hari ini maupun bulan depan tetap dapat dipertanggungjawabkan (subbab 3.10–3.12).

::: {.kuis}
**Pertanyaan dan pengamatan pembuka**

1. Untuk menaksir kadar gula rata-rata satu truk mangga, kita perlu menentukan banyaknya buah sekaligus cara memilihnya.
2. Dua sampel tanah yang letaknya berdekatan dapat berbeda kadar sampai 15 % meskipun simpangan baku relatif analisis hanya 1 %. Dari mana selisih sebesar itu bisa muncul?
3. Saat membaca kurva kalibrasi dengan *r* = 0,9999, perhatikan juga letak tiap titik terhadap garis.
4. Air laut dapat memberi sinyal lebih kecil daripada standar dalam air murni pada kadar analit yang sama. Bagaimana kita dapat mengukur kadar analit dalam lingkungan yang menyerupai sampel?
5. Pada kadar rendah, bedakan kemampuan mendeteksi keberadaan analit dari kemampuan menentukan kadarnya dengan cukup teliti.
6. Sepuluh hasil kontrol berturut-turut sedikit di atas rerata dapat memberi petunjuk penting meskipun semuanya masih di dalam batas tindakan.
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

Segenggam pupuk yang diambil dari permukaan karung mungkin berbeda komposisinya dari pupuk di bagian bawah. Sekalipun alat memberikan hasil yang hampir sama setiap kali larutan diukur, kita masih perlu memastikan bahwa pupuk yang masuk ke laboratorium mewakili seluruh kiriman. Persoalan ini kita bahas di subbab 3.1. Setelah memperoleh sampel yang mewakili bahan, kita menggunakan larutan standar untuk menghubungkan sinyal alat dengan kadar di subbab 3.6. Di subbab 3.11 kita menilai apakah metode itu cukup andal untuk tujuan pengukuran kita.

**Cek setelah contoh.** Perhatikan dari tahap mana pekerjaan diulang. Mengukur kembali larutan yang sama memberi informasi tentang variasi pengukuran, sedangkan mengambil sampel baru dan mengulangi seluruh prosedur juga mencakup variasi pengambilan dan penyiapan sampel.
:::

## 3.1 Sampel dan populasi; galat sampling

Untuk menaksir kadar tembaga rata-rata dalam satu pengiriman, kita harus memperhitungkan semua bijih yang diangkut tongkang tadi. Seluruh bahan yang menjadi sasaran kesimpulan kita disebut **populasi**. Dalam perdagangan, satu kelompok bahan yang diperlakukan sebagai satu kesatuan disebut *lot*. Bagian yang benar-benar kita ambil dari populasi disebut **sampel**.

Arti **mewakili** bergantung pada tujuan. Campuran bijih dari banyak bagian muatan dapat membantu kita menaksir kadar rata-rata. Namun, jika pembeli ingin mengetahui bagian muatan mana yang paling kaya tembaga, kita perlu menyimpan identitas dan hasil tiap bagian. Begitu semuanya dicampur, informasi itu hilang.

Dalam statistika, kata "sampel" berarti kumpulan hasil pengukuran, seperti di Bab 2. Dalam kimia, kata itu berarti bahan fisik. Bila perlu dibedakan, bahan yang diambil dari lapangan disebut **sampel bruto** (*gross sample*), bagian yang dibawa ke laboratorium setelah diperkecil disebut **sampel laboratorium**, dan bagian yang benar-benar ditimbang atau dipipet untuk satu kali analisis disebut **alikuot** atau **porsi uji** (*test portion*). Dari sampel bruto berukuran ratusan kilogram sampai alikuot 0,2500 g, setiap langkah pengecilan dapat menimbulkan galat.

### Mengapa sampel bisa tidak mewakili

Bila populasinya homogen sempurna, misalnya larutan garam yang sudah diaduk rata, setiap tetes mewakili seluruh larutan, dan sampling tidak menimbulkan masalah. Masalah muncul karena kebanyakan bahan di alam dan di industri **heterogen**:

- **Heterogen dalam skala besar**: kadar polutan di sungai berbeda antara tepi dan tengah, antara permukaan dan dasar, antara pagi dan siang. Bijih di bagian atas tumpukan sudah tersortir oleh angin dan hujan. Tablet yang dibuat di awal produksi mungkin berbeda dengan yang dibuat di akhir.
- **Heterogen dalam skala butir**: bahan padat tersusun atas partikel-partikel yang komposisinya berbeda. Dalam bijih emas, emas terkumpul dalam butir-butir kecil yang jarang. Sejumput bijih yang kebetulan memuat satu butir emas akan memberi kadar jauh lebih besar daripada sejumput yang tidak memuatnya.
- **Segregasi**: partikel yang berbeda ukuran atau kerapatan cenderung memisah ketika bahan dipindahkan, digoyang, atau dituang. Partikel besar naik ke atas wadah yang digoyang (efek "kacang Brasil"), partikel berat tenggelam.

Akibatnya, dua sampel dari populasi yang sama akan memberi hasil yang berbeda bahkan bila analisisnya sempurna. Perbedaan itu disebut **galat sampling**. Ia bersifat acak bila sampel diambil secara acak; ia menjadi sistematik bila cara pengambilannya condong ke satu bagian populasi, misalnya selalu mengambil air dari tepi sungai karena lebih mudah dijangkau.

### Variansi sampling dan variansi analisis dijumlahkan

Ambil satu sampel tanah dari masing-masing titik yang dipilih secara independen. Lakukan satu analisis lengkap pada tiap sampel. Hasilnya dapat berbeda karena kadar tanah memang beragam dan karena analisis mempunyai variasi acak. Kita nyatakan kedua sumber variasi itu dengan simpangan baku sampling $s_\mathrm{s}$ dan simpangan baku satu analisis $s_\mathrm{m}$.

Untuk menaksir simpangan baku keseluruhan $s_\mathrm{o}$, gunakan prinsip rambatan galat dari subbab 2.6. Jika kedua sumber independen dan dinyatakan pada skala yang sama, kita jumlahkan kuadrat simpangan bakunya. Hasil penjumlahan ini masih berupa variansi.

$$s_\text{o}^2 = s_\text{s}^2 + s_\text{m}^2 \qquad \text{(3.1)}$$

Bila kedua simpangan baku dinyatakan dalam mg/kg, ruas kanan bersatuan (mg/kg)². Setelah kita menarik akar, satuannya kembali menjadi mg/kg. Kita juga dapat melakukan perhitungan dengan simpangan baku relatif selama keduanya mengacu pada rerata yang sama. Pada Gambar 3.1, ikuti kurva atas ke kiri. Sekalipun variasi analisis mendekati nol, keragaman antarsampel masih tersisa.

![Gambar 3.1 Simpangan baku keseluruhan $s_\text{o}$ sebagai fungsi simpangan baku metode analisis $s_\text{m}$, untuk simpangan baku sampling $s_\text{s}$ = 6 % (atas) dan 3 % (bawah). Bila $s_\text{m}$ sudah kurang dari sepertiga $s_\text{s}$ (titik bulat), memperbaiki analisis hampir tidak mengubah $s_\text{o}$; yang perlu diperbaiki adalah sampling.](fig/sampling-analisis.png)

::: {.contoh}
**Contoh 3.1 · Memperbaiki analisis atau sampling?**

Kadar tembaga dalam tanah sawah di sekitar suatu pabrik ditentukan dengan mengambil beberapa sampel dari petak yang sama. Metode analisisnya mempunyai simpangan baku relatif 2,0 %, dan dari pengalaman sebelumnya simpangan baku sampling sekitar 6,0 %. (a) Berapa simpangan baku keseluruhan? (b) Laboratorium menawarkan metode baru yang dua kali lebih presisi ($s_\text{m}$ = 1,0 %) tetapi tiga kali lebih mahal. Apakah layak? (c) Bagaimana bila, alih-alih itu, sampling diperbaiki sehingga $s_\text{s}$ = 3,0 %?

**Perkiraan.** Simpangan baku relatif akibat pengambilan sampel tiga kali simpangan baku analisis, yaitu 6 % dibandingkan dengan 2 %. Karena yang dijumlahkan adalah kuadrat keduanya, sumbangan pengambilan sampel pada variansi total sembilan kali sumbangan analisis. Jadi, simpangan baku relatif keseluruhan hanya sedikit di atas 6 %.

**Penyelesaian.** (a) Kontribusi sampling pada variansi relatif sebesar 6,0² = 36, sedangkan kontribusi analisis 2,0² = 4. Dengan persamaan (3.1) kita memperoleh $s_\mathrm{o}=\sqrt{36+4}\,\%=6{,}3\,\%$. Jadi, 36 dari 40 bagian variansi, atau 90 %, berasal dari sampling.

(b) $s_\text{o} = \sqrt{6{,}0^2 + 1{,}0^2} = 6{,}1\,\%$. Ketidakpastian keseluruhan turun dari 6,3 % menjadi 6,1 %, praktis tidak berubah.

(c) Bila yang kita perbaiki adalah sampling, kontribusinya turun dari 36 menjadi 9. Metode lama tetap menyumbang 4, sehingga $s_\mathrm{o}=\sqrt{9+4}\,\%=3{,}6\,\%$.

**Memahami hasil.** Dengan metode baru yang tiga kali lebih mahal, simpangan baku keseluruhan turun sekitar 0,2 poin persentase. Perbaikan sampling memberi penurunan sekitar 2,7 poin persentase. Jika tujuan kita memperkecil sebaran hasil, masuk akal untuk menyelidiki lebih dahulu sumber variasi di lapangan.

Pada keadaan awal, 2,0 % tepat sepertiga dari 6,0 %. Di titik ini, bahkan bila variasi analisis bisa dihilangkan seluruhnya, simpangan baku keseluruhan hanya turun dari sekitar 6,3 % menjadi 6,0 %. Itulah dasar pedoman praktis sepertiga yang ditandai pada Gambar 3.1. Kecukupan hasil akhirnya tetap bergantung pada sasaran pengukuran.
:::

### Bila tiap sampel dianalisis beberapa kali

Misalkan setiap sampel tanah tadi dibagi menjadi tiga porsi. Kita menyiapkan dan menganalisis setiap porsi secara independen, lalu melaporkan satu rerata untuk tiap titik. Ketiga porsi berasal dari titik yang sama. Mengambil reratanya memperkecil variasi analisis, sedangkan perbedaan kadar antartitik tetap ada.

Jika ada *k* ulangan independen pada setiap sampel dengan variansi analisis yang sama, simpangan baku akibat analisis pada satu rerata menjadi $s_\mathrm{m}/\sqrt{k}$. Jadi, dari variansi antarrerata sampel, yang kita kurangkan hanyalah $s_\mathrm{m}^2/k$.

$$s_\mathrm{s}^2\approx s_\mathrm{antarrerata}^2-\frac{s_\mathrm{m}^2}{k}$$

Sebagai contoh, jika simpangan baku satu analisis 0,90 mg/kg, kontribusi tiga ulangan pada variansi rerata ialah 0,90²/3 = 0,27 (mg/kg)². Untuk satu analisis, *k* = 1 dan kita memperoleh kembali persamaan (3.1). Dalam rancangan seperti ini, variasi di dalam sampel dapat dipisahkan dari variasi antarsampel dengan **analisis variansi** (ANOVA). Jika yang diulang hanya pembacaan satu larutan, variasi penyiapan larutan belum ikut terukur.

::: {.kuis}
**Kuis cepat 3.1**

Enam tablet dianalisis satu per satu. Simpangan baku relatif keenam hasilnya 2,5 %. Pengulangan seluruh prosedur analisis pada bahan homogen yang sebanding memberi simpangan baku relatif 0,8 %. Anggap kedua sumber variasi independen dan reratanya sebanding. Berapa simpangan baku relatif yang dapat dikaitkan dengan perbedaan antartablet?
:::

## 3.2 Berapa banyak sampel dan berapa besar: teori sampling sederhana

Dua pertanyaan perencanaan muncul dalam setiap pekerjaan sampling: **berapa banyak** sampel yang harus diambil, dan **berapa besar** setiap sampel. Keduanya dapat dijawab secara kuantitatif.

### Jumlah sampel

Jika kadar tanah sangat bervariasi, kebetulan memilih satu titik yang kaya tembaga dapat menggeser rerata cukup jauh. Pengaruh satu titik mengecil ketika kita menyertakan lebih banyak titik independen. Kita ingin menentukan jumlah titik terkecil agar setengah lebar selang kepercayaan rerata tidak melebihi sasaran *e*.

Anggap variasi sampling jauh lebih besar daripada variasi analisis. Untuk sampel acak independen dari populasi yang mendekati normal, kita memperkirakan setengah lebar selang dengan $t s_\mathrm{s}/\sqrt{n}$. Pada batas sasaran, $\sqrt{n}=t s_\mathrm{s}/e$. Dengan menguadratkan kedua ruas kita memperoleh hubungan perencanaan berikut.

$$n = \frac{t^2 s_\text{s}^2}{e^2} \qquad \text{(3.2)}$$

dengan $s_\text{s}$ dan *e* dinyatakan dalam satuan yang sama (keduanya relatif, atau keduanya absolut). Ada satu kesulitan: *t* bergantung pada *n*, yang belum diketahui. Dalam perencanaan ini kita memakai taksiran variasi terdahulu sebagai perkiraan *s* yang akan dihitung dari sampel baru. Mulailah dengan *z* = 1,96 untuk tingkat kepercayaan 95 %, bulatkan *n* ke atas, lalu periksa apakah $t_{0{,}975,\,n-1}s_\text{s}/\sqrt{n} \leq e$. Naikkan *n* satu per satu sampai syarat terpenuhi. Periksa juga bahwa satu sampel lebih sedikit belum cukup. Jika langsung mengganti *n* dengan hasil perhitungan yang dibulatkan setiap kali, dua nilai bisa muncul bergantian. Jika σ populasi memang diketahui, gunakan *z* langsung. Hasil perencanaan ini tidak menjamin bahwa *s* pada data baru akan tepat sama.

::: {.contoh}
**Contoh 3.2 · Berapa titik sampling?**

Pengalaman dengan tanah sawah dari Contoh 3.1 memberi $s_\text{s}$ = 6,0 % (relatif). Berapa sampel yang harus diambil dan dirata-ratakan agar rerata berada dalam ±4,0 % (relatif) dari kadar sebenarnya pada tingkat kepercayaan 95 %? Abaikan galat analisis.

**Perkiraan.** Untuk selang 95 %, pengali normal mendekati dua. Agar 2 × 6,0 % turun menjadi 4,0 %, kita harus membaginya dengan tiga. Karena pembaginya √*n*, perkiraan awalnya 3² = 9 titik. Dengan sedikit titik, pengali *t* lebih besar sehingga kita perlu menambah beberapa titik.

**Penyelesaian.** Dengan pengali 1,96, jumlah awalnya $(1{,}96\times 6{,}0/4{,}0)^2=8{,}64$. Kita mulai dari sembilan titik dan menghitung langsung setengah lebar selang untuk tiap calon jumlah titik.

| Titik (*n*) | Derajat kebebasan | Pengali *t* | Setengah lebar relatif |
|---:|---:|---:|---:|
| 9 | 8 | 2,306 | 2,306 × 6,0 % / √9 = 4,61 % |
| 10 | 9 | 2,262 | 4,29 % |
| 11 | 10 | 2,228 | 4,03 % |
| 12 | 11 | 2,201 | 3,81 % |

Sebelas titik masih memberi 4,03 %, sedikit di atas sasaran. Dengan **12 titik** kita pertama kali memperoleh nilai di bawah 4,0 %.


**Memahami hasil.** Tebakan dengan *z* (9 sampel) terlalu optimistis karena tidak memperhitungkan bahwa $s_\text{s}$ sendiri diperkirakan dari data. Perhatikan juga betapa mahalnya ketelitian: untuk ±2 % alih-alih ±4 %, *n* meningkat dari 12 menjadi 38 sampel (untuk 37 sampel, 2,028 × 6/√37 ≈ 2,0005 %, sedikit di atas target). Itulah sebabnya tujuan ketelitian harus ditetapkan sesuai keperluan, bukan "seteliti mungkin".
:::

### Ukuran sampel: konstanta sampling Ingamells

Pertanyaan kedua lebih halus. Pada bahan padat yang heterogen dalam skala butir, sejumput kecil bahan memuat sedikit partikel, sehingga komposisinya sangat dipengaruhi kebetulan partikel mana yang ikut terambil. Sampel yang lebih besar memuat lebih banyak partikel, dan kebetulan itu saling meratakan. Untuk bahan yang tercampur rata, pengamatan menunjukkan bahwa simpangan baku relatif sampling *R* (dalam persen) dan massa sampel *m* memenuhi

$$m R^2 = K_\text{s} \qquad \text{(3.3)}$$

Dalam hubungan empiris Ingamells ini, masukkan *R* sebagai angka persen. Untuk 5 %, misalnya, kita memasukkan 5. Ketika *R* = 1, nilai massa dalam gram sama dengan nilai **konstanta sampling** $K_\mathrm{s}$ dalam gram. Untuk menaksirnya, analisis beberapa porsi bermassa sama dan pisahkan kontribusi variasi analisis jika cukup besar. Gunakan konstanta tersebut untuk bahan, analit, dan kondisi penggilingan yang sebanding.

::: {.contoh}
**Contoh 3.3 · Berapa gram yang harus ditimbang?**

Serangkaian porsi 1,0 g dari bijih yang sudah digiling dan dicampur memberi simpangan baku relatif 5,0 % untuk kadar tembaganya, jauh lebih besar daripada simpangan baku metode. (a) Hitung $K_\text{s}$. (b) Berapa massa porsi agar *R* = 2,0 %? (c) Seorang analis ingin memakai porsi 0,25 g untuk menghemat pereaksi. Berapa *R* yang ia dapat?

**Perkiraan.** Dari 5 % menuju 2 % berarti simpangan relatif perlu diperkecil 2,5 kali. Bila bervariasi menurut kebalikan akar massa, porsi perlu diperbesar lebih dari enam kali.

**Penyelesaian.** (a) $K_\text{s} = 1{,}0 \times 5{,}0^2 = 25$ g.

(b) Karena *R* dikuadratkan, kita membagi konstanta dengan 2,0². Diperoleh $m=25/4=6{,}25$ g. Untuk memenuhi sasaran dengan penimbangan sampai persepuluhan gram, ambil sedikitnya **6,3 g**.

(c) Untuk porsi 0,25 g, yang dicari kini *R*. Dari $R^2=25/0{,}25=100$ diperoleh $R=10\,\%$. Porsi itu hanya seperempat massa awal, sehingga simpangan baku relatifnya menjadi dua kali semula.

**Memahami hasil.** Untuk menurunkan *R* menjadi setengahnya, massa harus empat kali lipat. Sebaliknya, memperkecil porsi empat kali menggandakan galat sampling. Bila 6,3 g terlalu banyak untuk satu analisis, ada dua jalan keluar: giling bahan lebih halus (yang menurunkan $K_\text{s}$, lihat contoh berikut), atau larutkan porsi besar lalu ambil alikuot dari larutannya, karena larutan homogen dan alikuotnya tidak menimbulkan galat sampling lagi.
:::

### Mengapa menggiling begitu menolong: menghitung partikel

Hubungan persamaan (3.3) dapat dipahami dari model paling sederhana. Andaikan bahan terdiri atas dua jenis partikel yang ukurannya sama: sebagian kecil *p* adalah partikel "kaya" yang mengandung analit, sisanya partikel "kosong". Mengambil *n* partikel secara acak seperti mengundi *n* kali dengan peluang *p*. Banyaknya partikel kaya mengikuti sebaran binomial, dengan simpangan baku $\sqrt{np(1-p)}$. Dibagi dengan banyaknya rata-rata *np*, simpangan baku relatifnya

$$\sigma_\text{r} = \sqrt{\frac{1-p}{np}} \qquad\Longrightarrow\qquad n = \frac{1-p}{p\,\sigma_\text{r}^2} \qquad \text{(3.4)}$$

Massa sampel sebanding dengan *n* kali massa satu partikel, dan massa satu partikel sebanding dengan pangkat tiga diameternya. Itulah kuncinya: menggiling sampai diameter partikel setengahnya mengurangi massa yang diperlukan **delapan kali**.

::: {.contoh}
**Contoh 3.4 · Menggiling atau menimbang lebih banyak?**

Sebuah bijih mengandung mineral berharga sebagai partikel tersendiri yang jumlahnya 1 % dari semua partikel (*p* = 0,01). Kerapatan bijih 2,6 g/cm³. Berapa massa sampel yang diperlukan agar simpangan baku relatif sampling 1 % bila bijih digiling sampai diameter partikel (a) 0,1 mm; (b) 0,05 mm; (c) 0,02 mm? Anggap semua partikel berbentuk bola dengan diameter dan kerapatan yang sama pada setiap kondisi penggilingan.

**Perkiraan.** Untuk mencapai variasi relatif satu persen, kita memerlukan sekitar 10.000 partikel kaya karena 1/√10.000 = 0,01. Hanya satu dari seratus partikel yang kaya, jadi satu porsi perlu memuat sekitar sejuta partikel. Menggiling lebih halus memungkinkan kita memperoleh jumlah itu dengan massa yang lebih kecil.

**Penyelesaian.** Pada persamaan (3.4), peluang *p* dan simpangan baku relatif dimasukkan sebagai pecahan. Keduanya bernilai 0,01 dalam contoh ini. Kita peroleh $n=(1-0{,}01)/(0{,}01\times0{,}01^2)=990\,000$ partikel.

Untuk mengubah jumlah itu menjadi massa, kita kalikan volume satu bola, $\pi d^3/6$, dengan kerapatan dan jumlah partikel. Karena kerapatan dinyatakan dalam g/cm³, diameter 0,1 mm kita tulis sebagai 0,010 cm sebelum dipangkatkan tiga.

(a) Massa satu partikel: $\frac{\pi}{6}d^3\rho = 0{,}5236 \times (0{,}010\ \text{cm})^3 \times 2{,}6\ \text{g cm}^{-3} = 1{,}36 \times 10^{-6}$ g. Massa sampel $= 9{,}9 \times 10^5 \times 1{,}36 \times 10^{-6} = 1{,}35$ g.

(b) Diameter setengahnya, massa partikel seperdelapannya: $1{,}70 \times 10^{-7}$ g; massa sampel 0,17 g.

(c) $1{,}09 \times 10^{-8}$ g per partikel; massa sampel 0,011 g = 11 mg.

**Memahami hasil.** Penggilingan dari 0,1 mm menjadi 0,02 mm (lima kali lebih halus) mengurangi massa yang diperlukan 125 kali. Itulah sebabnya hampir setiap prosedur analisis bahan padat dimulai dengan menggiling dan mengayak. Model dua jenis partikel memang sederhana, tetapi ia menangkap inti persoalan: galat sampling ditentukan oleh **jumlah partikel** yang memuat analit, bukan oleh massa itu sendiri. Analit yang jarang (*p* kecil) memerlukan sampel jauh lebih besar; itulah sebabnya penentuan emas dalam bijih memakai porsi puluhan gram, sedangkan penentuan silikon dalam bijih yang sama cukup dengan sepersekiannya.
:::

![Gambar 3.2 Simpangan baku relatif sampling sebagai fungsi massa sampel (skala logaritma), dari model partikel pada Contoh 3.4, untuk tiga ukuran partikel. Setiap garis mempunyai kemiringan −1/2 (*R* ∝ 1/√*m*, persamaan (3.3)); menggiling menggeser garis ke kiri sebanding dengan pangkat tiga diameter.](fig/ukuran-sampel.png)

::: {.otak}
**Otak-atik: sampel yang benar-benar sudah homogen**

Pada larutan, "partikel"-nya adalah molekul atau ion. Satu mikroliter larutan 1 µM mengandung $10^{-6}\ \text{L} \times 10^{-6}\ \text{mol L}^{-1} \times 6{,}02 \times 10^{23} = 6 \times 10^{11}$ molekul analit. Dengan persamaan (3.4) dan *p* sangat kecil, $\sigma_\text{r} \approx 1/\sqrt{np} = 1/\sqrt{6 \times 10^{11}} \approx 10^{-6}$, yaitu satu per sejuta. Pada larutan homogen ini, fluktuasi akibat jumlah molekul yang terambil sangat kecil dibandingkan dengan variasi pengukuran biasa. Gradien konsentrasi atau pencampuran yang kurang baik tetap dapat memengaruhi keterwakilan sampel. Misalnya, satu femtoliter (10⁻¹⁵ L, kira-kira volume satu bakteri) larutan 1 nM hanya memuat rata-rata 0,6 molekul! Pada skala seperti itu, kimia analitik sel tunggal berhadapan dengan galat sampling yang sama dengan penambang emas, hanya saja "butirnya" molekul.
:::

::: {.kuis}
**Kuis cepat 3.2**

(a) Bila $K_\text{s}$ = 40 g, berapa *R* untuk porsi 0,50 g? (b) Sampling acak dengan $s_\text{s}$ = 10 % dan target ±5 % (95 %): berapa sampel yang diperlukan?
:::

## 3.3 Rencana sampling dan penanganan sampel

Dua belas titik di sepanjang pematang mudah dijangkau, tetapi bagian tengah sawah sama sekali tidak terwakili. Perhitungan jumlah sampel di subbab 3.2 baru berguna jika cara memilih titik sesuai dengan asumsi perhitungannya. Dalam sampling acak sederhana, setiap satuan populasi memiliki peluang yang sama untuk terpilih. **Rencana sampling** mencatat cara memilih titik, waktu, jumlah dan ukuran sampel, peralatan, serta petugas yang bertanggung jawab.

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

**Penyelesaian.** (a) Kita mencari rerata menurut luas. Bayangkan lahan terbagi menjadi empat petak seluas satu hektare. Satu petak berada di lapis A dan tiga di lapis B. Jadi bobot A adalah 1/4 dan bobot B adalah 3/4, meskipun jumlah sampel dari setiap lapis sama. Jika yang dicari kadar rata-rata berdasarkan massa tanah, pembobotan ini memerlukan massa tanah per hektare yang sama pada kedalaman yang ditinjau.

$$\bar{x} = \frac{1{,}0 \times 2{,}6 + 3{,}0 \times 0{,}8}{4{,}0} = 1{,}25\ \text{mg/kg}$$

(b) Komposit dengan massa sama dari 4 + 4 sampel memberi rerata tak berbobot $(2{,}6 + 0{,}8)/2 = 1{,}7$ mg/kg. Hasil ini terlalu tinggi 36 %, karena lapis A, yang hanya seperempat lahan, menyumbang separuh massa komposit. Komposit yang benar mengambil massa sebanding dengan luas: setiap sampel lapis A menyumbang 1 bagian massa dan setiap sampel lapis B 3 bagian.

(c) Setiap pemerempatan membuang setengah bahan: 25 → 12,5 → 6,25 → 3,1 → 1,6 → 0,78 kg. Diperlukan 5 kali, dengan bahan digiling lebih halus sebelum langkah-langkah terakhir agar ukuran partikel sesuai dengan massa yang tersisa (persamaan (3.3)).

**Memahami hasil.** Rerata 1,25 mg/kg memang lebih dekat ke kadar lapis B. Untuk melihat akibat kesalahan pembobotan, gunakan batas ilustratif 1,5 mg/kg bagi rerata lahan. Komposit bermassa sama memberi 1,7 mg/kg dan akan mengubah kesimpulan. Hasil per lapis juga memperlihatkan bahwa kadar rata-rata di tepi jalan mencapai 2,6 mg/kg. Informasi lokasi ini penting jika kita perlu menelusuri sumber kadmium. Setelah semua sampel dicampur, pengukuran ulang komposit tidak akan mengembalikan informasi itu.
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

Misalkan kita hendak menentukan timbal dalam tanah dengan spektrometri serapan atom (AAS) menggunakan larutan. Alat akan mengukur timbal yang sampai ke dalam larutan ukur. Jika sebagian timbal tertinggal dalam butir mineral, pembacaan yang sangat presisi sekalipun akan memberi taksiran terlalu rendah untuk kadar total. Karena itu, sejak awal kita perlu membedakan kadar total dari kadar yang dapat diekstraksi dengan prosedur tertentu.

Banyak metode titrasi, spektrofotometri, ICP dan kromatografi cair juga memakai sampel dalam bentuk larutan. Bila sasarannya kadar total, ada tiga hal yang perlu dijaga selama penyiapan.

1. **Lengkap**: seluruh analit harus masuk ke larutan.
2. **Tanpa kehilangan**: analit tidak boleh menguap, mengendap, atau tertinggal di wadah.
3. **Tanpa kontaminasi**: pereaksi dan wadah tidak boleh menambah analit.

### Pelarutan dengan asam

Banyak logam, paduan, karbonat, dan oksida larut dalam asam mineral:

- **HCl**: melarutkan logam yang potensialnya lebih negatif daripada hidrogen (Fe, Zn, Al) serta karbonat dan banyak oksida. Klorida yang mudah menguap (misalnya GeCl₄, AsCl₃, SnCl₄) dapat hilang bila dipanaskan.
- **HNO₃**: asam pengoksidasi yang melarutkan logam yang tidak larut dalam HCl (Cu, Ag, Pb) dan mengoksidasi bahan organik. Beberapa logam (Al, Cr) menjadi pasif dalam HNO₃ pekat.
- **Air raja** (HCl : HNO₃ = 3 : 1): melarutkan emas dan platina karena gabungan daya oksidasi dan pembentukan kompleks klorido.
- **H₂SO₄ pekat panas**: pengering dan pengoksidasi yang kuat; titik didihnya tinggi (sekitar 340 °C) sehingga dipakai untuk menghancurkan bahan organik (cara Kjeldahl untuk nitrogen, Bab 9).
- **HClO₄ pekat panas** merupakan pengoksidasi kuat yang dapat bereaksi eksplosif dengan bahan organik. Penggunaannya memerlukan prosedur khusus, petugas terlatih, dan lemari asam khusus untuk asam perklorat.
- **HF** dapat menguraikan banyak silikat melalui pembentukan spesies fluorida seperti SiF₄ dan SiF₆²⁻. Jika silikon yang hendak diukur, hilangnya SiF₄ sebagai gas akan menurunkan hasil. HF dapat menyebabkan cedera berat meskipun nyeri baru terasa kemudian. Penggunaannya memerlukan fasilitas, pelatihan dan prosedur darurat khusus. Setiap dugaan paparan memerlukan penanganan medis segera.

### Destruksi basah dan destruksi kering

Pada analisis logam total dalam daun, ikan, darah atau makanan, salah satu cara melepaskan logam dari jaringan ialah menguraikan matriks organiknya. Pilihan cara bergantung pada bentuk kimia analit dan kemudahannya menguap.

**Destruksi basah** menguraikan matriks dengan pereaksi pengoksidasi seperti HNO₃, kadang bersama H₂O₂ atau asam lain sesuai metode. Pada **destruksi gelombang mikro**, bejana khusus yang tertutup dan tahan tekanan memungkinkan suhu melampaui titik didih normal larutan. Proses ini dapat mempercepat penguraian, mengurangi konsumsi pereaksi, dan membatasi kehilangan unsur yang mudah menguap. Larutan yang jernih belum membuktikan bahwa seluruh analit telah berpindah. Salah satu cara memeriksanya ialah menganalisis bahan acuan dengan matriks serupa melalui prosedur yang sama.

**Destruksi kering** (pengabuan) memanaskan sampel dalam cawan porselen atau platina di tanur pada 450–550 °C sampai bahan organik terbakar, lalu abunya dilarutkan dalam asam. Cara ini sederhana dan dapat menangani sampel besar, tetapi unsur-unsur yang mudah menguap atau membentuk senyawa mudah menguap dapat **hilang**: raksa hampir pasti hilang, dan arsen, selenium, kadmium, dan timbal dapat hilang sebagian bergantung pada suhu dan matriks. Sebagian analit juga dapat terikat pada dinding cawan atau pada silikat dalam abu.

### Peleburan

Bahan yang tidak larut dalam asam (silikat, banyak oksida logam seperti Al₂O₃, TiO₂, Cr₂O₃, mineral seperti kromit dan kasiterit) dilarutkan dengan **peleburan**: sampel dicampur dengan garam (fluks) berlebih 5–20 kali, lalu dipanaskan sampai fluks meleleh pada 300–1100 °C. Lelehan garam pada suhu setinggi itu adalah pelarut yang sangat agresif. Setelah dingin, leburan larut dalam air atau asam encer. Fluks yang umum: Na₂CO₃ untuk silikat (fluks basa); K₂S₂O₇ (kalium pirosulfat) untuk oksida logam (fluks asam); litium metaborat LiBO₂ untuk silikat yang akan dianalisis dengan ICP atau fluoresensi sinar-X; Na₂O₂ untuk mineral yang sukar dioksidasi seperti kromit. Kerugian peleburan: fluks dalam jumlah besar membawa kontaminasi dan menghasilkan larutan dengan kadar garam tinggi, yang dapat mengganggu pengukuran (efek matriks, subbab 3.8).

::: {.contoh}
**Contoh 3.6 · Dari larutan destruksi kembali ke sampel**

Sebanyak 0,5012 g tanah kering didestruksi dengan asam dalam gelombang mikro, lalu diencerkan sampai 50,00 mL. Pengukuran AAS memberi kadar timbal 0,842 mg/L dalam larutan itu. Blangko metode (seluruh prosedur tanpa sampel) memberi 0,012 mg/L. Hitung kadar timbal dalam tanah dalam mg/kg.

**Perkiraan.** Satu liter larutan mengandung sekitar 0,84 mg timbal sebelum koreksi blangko. Larutan yang kita buat hanya 50 mL, sehingga jumlah timbalnya sekitar 0,042 mg. Jumlah itu berasal dari setengah gram tanah, jadi kadarnya sekitar 84 mg/kg dan akan sedikit turun setelah koreksi blangko.

**Penyelesaian.** Kita ingin mengetahui massa timbal per kilogram tanah kering. Mula-mula pisahkan kontribusi pereaksi dan wadah yang telah diukur melalui blangko metode. Konsentrasi bersihnya 0,842 − 0,012 = 0,830 mg/L.

Satu liter larutan mengandung 0,830 mg timbal, sedangkan volume yang tersedia hanya 50,00 mL atau 0,05000 L. Jadi seluruh larutan mengandung 0,830 × 0,05000 = 0,0415 mg timbal. Massa tanah asalnya 0,5012 g atau 0,0005012 kg. Dengan asumsi semua timbal berpindah ke larutan, kita peroleh
$$w_\text{Pb} = \frac{0{,}830\ \text{mg L}^{-1} \times 0{,}05000\ \text{L}}{0{,}5012 \times 10^{-3}\ \text{kg}} = 82{,}8\ \text{mg/kg}$$

**Memahami hasil.** Tanpa koreksi blangko hasilnya 84,0 mg/kg, sekitar 1,4 % terlalu tinggi. Koreksi blangko kecil pada contoh ini, tetapi pada kadar yang lebih rendah ia bisa menjadi sebagian besar sinyal. Perhatikan juga bahwa kadar dinyatakan per kilogram tanah **kering**; tanah yang ditimbang dalam keadaan lembap harus dikoreksi dengan kadar airnya, dan basis yang dipakai harus disebut dalam laporan (subbab 2.13).
:::

::: {.kuis}
**Kuis cepat 3.4**

Untuk setiap analisis, pilih cara penyiapan sampel dan sebutkan satu bahaya galatnya: (a) raksa dalam ikan; (b) silikon dalam semen; (c) besi dalam tablet suplemen; (d) tembaga dalam kawat kuningan.
:::

## 3.5 Standar: baku primer, bahan acuan baku, blangko

Dua laboratorium dapat membaca absorbansi yang sama dan tetap melaporkan kadar berbeda jika larutan pembandingnya berbeda. Misalnya, larutan yang diberi label 10,0 mg/L ternyata hanya mengandung 9,0 mg/L. Saat sampel memberi sinyal yang sama dengan larutan itu dalam kondisi identik, analis akan mencatat 10,0 mg/L untuk kadar yang sebenarnya 9,0 mg/L. Kesalahan pada **standar** dapat terbawa ke setiap hasil yang menggunakan standar tersebut.

### Baku primer

**Baku primer** adalah zat yang cukup murni dan stabil sehingga larutan dengan konsentrasi yang diketahui dapat dibuat langsung dengan menimbangnya. Syaratnya:

1. **Kemurnian tinggi** (umumnya ≥ 99,9 %) dan diketahui, dengan cara yang mapan untuk memastikannya.
2. **Stabil di udara**: tidak menyerap air (tidak higroskopis), tidak bereaksi dengan CO₂ atau O₂, tidak kehilangan air kristal, sehingga massanya tetap selama ditimbang.
3. **Dapat dikeringkan** tanpa terurai, untuk menghilangkan air permukaan (subbab 1.14).
4. **Massa per ekuivalen yang besar** menguntungkan karena memperkecil ketidakpastian relatif penimbangan untuk jumlah zat yang bereaksi sama.
5. **Bereaksi secara stoikiometris, cepat, dan lengkap** dengan zat yang dibakukan.
6. Harga yang terjangkau dan ketersediaan yang baik memudahkan pemakaian rutin. Keduanya merupakan pertimbangan praktis.

Contoh baku primer yang dipakai dalam buku ini: kalium hidrogen ftalat (KHP) dan asam benzoat untuk membakukan basa; natrium karbonat dan tris(hidroksimetil)aminometana (Tris) untuk membakukan asam; natrium oksalat untuk kalium permanganat; kalium dikromat dan kalium iodat sebagai pengoksidasi; natrium klorida dan perak nitrat untuk argentometri. Zat yang tidak memenuhi syarat, misalnya NaOH (higroskopis dan menyerap CO₂), KMnO₄ (mengandung MnO₂ dan terurai pelan), dan HCl (konsentrasinya tidak tetap), dibuat sebagai larutan dengan konsentrasi kira-kira lalu **dibakukan** terhadap baku primer. Larutan yang sudah dibakukan seperti itu disebut **baku sekunder**.

::: {.contoh}
**Contoh 3.7 · Pengaruh massa per ekuivalen pada penimbangan**

Larutan NaOH sekitar 0,1 M akan dibakukan dengan titrasi yang memerlukan sekitar 25 mL, yaitu 2,5 mmol NaOH. Dua baku primer yang dapat dipakai: KHP (*M* = 204,22 g/mol, satu proton asam) dan asam oksalat dihidrat H₂C₂O₄·2H₂O (*M* = 126,07 g/mol, dua proton). Neraca analitik mempunyai ketidakpastian baku 0,0001 g per pembacaan, dan setiap penimbangan memerlukan dua pembacaan. Bandingkan ketidakpastian relatif penimbangan.

**Perkiraan.** Untuk jumlah ekuivalen yang sama, massa yang ditimbang bertambah sebanding dengan massa per ekuivalen. Galat penimbangan yang sama dalam miligram menjadi lebih kecil secara relatif.

**Penyelesaian.** Sebanyak 25 mL NaOH 0,1 mol/L mengandung sekitar 0,0025 mol ion OH⁻. Setiap mol KHP menetralkan satu mol OH⁻, sedangkan setiap mol asam oksalat menetralkan dua mol OH⁻ sampai netralisasi lengkap. Karena itu, jumlah mol asam oksalat yang diperlukan hanya separuh jumlah mol KHP. Kita gunakan 2,5 mmol sebagai sasaran perbandingan dan simpan angka tambahan agar pengaruh penimbangan terlihat.
$$m_\text{KHP} = 2{,}5 \times 10^{-3}\ \text{mol} \times 204{,}22\ \text{g/mol} = 0{,}5106\ \text{g}$$
$$m_\text{oksalat} = \tfrac{1}{2} \times 2{,}5 \times 10^{-3}\ \text{mol} \times 126{,}07\ \text{g/mol} = 0{,}1576\ \text{g}$$

Massa diperoleh dari selisih dua pembacaan independen, masing-masing dengan ketidakpastian baku 0,0001 g. Ketidakpastian baku selisihnya $\sqrt{2}\times0{,}0001=0{,}0001414$ g. Untuk menyatakan nilai itu sebagai persentase, bagi dengan massa yang benar-benar ditimbang dan kalikan dengan 100 %. Hasilnya 0,028 % untuk KHP dan 0,090 % untuk asam oksalat dihidrat.

**Memahami hasil.** Massa KHP sekitar 3,24 kali massa asam oksalat dihidrat. Dengan neraca yang sama, ketidakpastian relatif penimbangan KHP menjadi sekitar sepertiganya. Perbandingan ini menjelaskan keuntungan KHP pada tahap penimbangan. Untuk menilai seluruh titrasi, kita masih harus mempertimbangkan kemurnian dan kestabilan baku, volume titran serta penentuan titik akhir.
:::

### Bahan acuan baku

Bayangkan dua laboratorium menguji seng dalam daun. Larutan seng murni dapat menguji respons alat. Serbuk daun yang nilai kadar sengnya sudah ditetapkan dapat sekaligus menguji apakah seng berhasil dilepaskan dari jaringan daun. Pilih pembanding sesuai bagian prosedur yang ingin diperiksa.

**Bahan acuan** (RM) cukup homogen dan stabil untuk sifat serta kegunaan yang ditentukan. Pada **bahan acuan bersertifikat** (CRM), dokumen dari badan berwenang juga menyatakan nilai sifat tertentu, ketidakpastian dan ketertelusurannya berdasarkan prosedur yang sah. Periksa sifat mana yang benar-benar disertifikasi. CRM dapat digunakan untuk kalibrasi atau pemeriksaan kebenaran sesuai tujuan pada sertifikat. Untuk menilai kebenaran kalibrasi secara independen, gunakan pembanding terpisah.

**Ketertelusuran metrologis** ialah sifat hasil ukur yang memungkinkan kita menghubungkannya dengan acuan melalui rantai kalibrasi terdokumentasi yang tidak terputus. Setiap langkah turut menyumbang ketidakpastian.

### Blangko

**Blangko** adalah sampel yang tidak mengandung analit (atau mengandungnya dalam jumlah yang dapat diabaikan) yang menjalani sebagian atau seluruh prosedur, untuk mengukur sinyal yang tidak berasal dari analit dalam sampel. Jenis blangko dibedakan menurut langkah yang dijalaninya:

- **Blangko kalibrasi** mengandung pelarut dan komponen lain yang sama dengan larutan standar tanpa tambahan analit. Ia menunjukkan respons pada kadar tambahan nol. Garis kalibrasi masih dapat memiliki intersep yang berbeda dari nol. **Blangko pereaksi** digunakan untuk menilai kontribusi pereaksi. Keduanya dapat memiliki komposisi sama apabila rancangan metode memang demikian.
- **Blangko metode** (blangko prosedur): menjalani **seluruh** prosedur penyiapan sampel (destruksi, pengenceran, ekstraksi) dengan pereaksi yang sama, tetapi tanpa sampel. Ia mengukur analit yang masuk dari pereaksi, wadah, dan udara laboratorium, seperti pada Contoh 3.6.
- **Blangko lapangan**: wadah berisi air murni atau bahan bebas analit yang dibawa ke lapangan, dibuka di lokasi sampling, diawetkan, diangkut, dan disimpan bersama sampel. Ia mengukur kontaminasi selama sampling dan transportasi.

Misalkan blangko metode tinggi, sedangkan blangko kalibrasi rendah. Perbedaan itu mengarahkan perhatian kita pada tahap tambahan yang hanya dilalui blangko metode, misalnya pemanasan dalam bejana destruksi. Sebelum mengoreksi hasil, telusuri penyebabnya dan periksa apakah metode mengizinkan koreksi tersebut. Pastikan kontribusi yang sudah dikoreksi melalui kalibrasi tidak dikurangkan dua kali.

Ukur pula beberapa blangko. Jika hasilnya berubah-ubah sebesar sinyal yang ingin kita ukur, pengurangan satu angka rerata masih menyisakan variasi yang besar. Pengaruh variasi ini terhadap batas deteksi akan kita hitung di subbab 3.10.

::: {.inti}
**Inti**

Sampel yang mewakili adalah prasyarat untuk hasil yang bermakna. Variansi sampling dan variansi analisis dijumlahkan, sehingga sumber yang lebih besar menentukan, dan sampling sering kali yang lebih besar. Jumlah sampel mengikuti $n = t^2 s_\text{s}^2/e^2$; massa sampel mengikuti $mR^2 = K_\text{s}$, dan menggiling mengurangi massa yang diperlukan sebanding pangkat tiga ukuran partikel. Penyiapan sampel harus lengkap, tanpa kehilangan, dan tanpa kontaminasi. Mutu hasil dibatasi oleh mutu standar; blangko mengukur apa yang bukan berasal dari sampel.
:::

::: {.kuis}
**Kuis cepat 3.5**

Pada analisis raksa dalam air sungai, blangko metode memberi 0,05 µg/L, sedangkan blangko lapangan memberi 0,32 µg/L. Apa yang dapat kamu simpulkan? Apa yang harus dilakukan?
:::
