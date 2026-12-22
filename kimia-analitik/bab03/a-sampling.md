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

Untuk memisahkan variasi yang timbul di lapangan dari variasi di laboratorium, tinjau kembali rambatan galat (subbab 2.6), simpangan baku dan derajat kebebasan (2.7). Saat merencanakan jumlah sampel dan menilai hasil kalibrasi, kita akan menggunakan selang kepercayaan (2.8) dan uji *t* (2.9). Nilai *t* ada di Tabel 2.1 dan Lampiran F. Untuk mengikuti perhitungan kadar, ingat kembali hubungan antara konsentrasi dan volume pada pengenceran (subbab 1.8–1.9).
:::

::: {.strategi}
**Jalur baca · 3.1, 3.6, 3.11**

Segenggam pupuk yang diambil dari permukaan karung mungkin berbeda komposisinya dari pupuk di bagian bawah. Sekalipun alat memberikan hasil yang hampir sama setiap kali larutan diukur, kita masih perlu memastikan bahwa pupuk yang masuk ke laboratorium mewakili seluruh kiriman. Persoalan ini kita bahas di subbab 3.1. Setelah memperoleh sampel yang mewakili bahan, kita menggunakan larutan standar untuk menghubungkan sinyal alat dengan kadar di subbab 3.6. Di subbab 3.11 kita menilai apakah metode itu cukup andal untuk tujuan pengukuran kita.

**Cek setelah contoh.** Perhatikan dari tahap mana pekerjaan diulang. Mengukur kembali larutan yang sama memberi informasi tentang variasi pengukuran, sedangkan mengambil sampel baru dan mengulangi seluruh prosedur juga mencakup variasi pengambilan dan penyiapan sampel.
:::

## 3.1 Sampel dan populasi; galat sampling

Untuk menaksir kadar tembaga rata-rata dalam satu pengiriman, kita harus memperhitungkan semua bijih yang diangkut tongkang tadi. Seluruh bahan yang menjadi sasaran kesimpulan kita disebut **populasi**. Dalam perdagangan, satu kelompok bahan yang diperlakukan sebagai satu kesatuan disebut *lot*. Bagian yang benar-benar kita ambil dari populasi disebut **sampel**.

Arti **mewakili** bergantung pada tujuan. Campuran bijih dari banyak bagian muatan dapat membantu kita menaksir kadar rata-rata. Namun, jika pembeli ingin mengetahui bagian muatan mana yang paling kaya tembaga, kita perlu menyimpan identitas dan hasil tiap bagian. Begitu semuanya dicampur, informasi itu hilang.

Di Bab 2 kita memakai kata “sampel” untuk kumpulan hasil pengukuran. Di sini kita perlu mengikuti pula bahan fisik yang menghasilkan angka-angka itu. Seluruh bahan yang dikumpulkan di lapangan membentuk **sampel bruto** (*gross sample*). Setelah massanya diperkecil, bagian yang dikirim untuk diperiksa disebut **sampel laboratorium**. Dari bahan inilah kita menimbang atau memipet **porsi uji** (*test portion*) untuk satu analisis. Bagian terukur yang diambil dari bahan homogen, misalnya larutan yang sudah tercampur merata, disebut **alikuot**. Setiap kali kita mengurangi jumlah bahan, dari sampel bruto ratusan kilogram hingga porsi uji 0,2500 g, ada kemungkinan komposisi bagian yang terambil berbeda dari komposisi bahan semula.

### Mengapa sampel bisa tidak mewakili

Jika garam sudah tersebar merata dalam segelas air, dua porsi masing-masing 10 mL yang diambil dari kedalaman berbeda akan memiliki konsentrasi yang sama dalam batas ketelitian pengukuran biasa. Kita tetap perlu menjaga agar wadah tidak mencemari sampel dan agar air tidak menguap selama penyimpanan.

Pada bijih tembaga di dalam tongkang, kesulitan sudah muncul sebelum sampel menyentuh alat pengambilnya. Kadar tembaga dapat berbeda dari satu bagian muatan ke bagian lain. Untuk memilih cara pengambilan sampel yang tepat, kita perlu mengenali skala variasi dalam bahan **heterogen** dan bagaimana bahan itu dapat terpisah selama penanganan.

- Bahan dapat **heterogen dalam skala besar**, artinya kadarnya berbeda dari satu lokasi atau waktu ke yang lain. Kadar polutan di sungai, misalnya, berbeda antara tepi dan tengah, antara permukaan dan dasar, serta antara pagi dan siang. Bijih di bagian atas tumpukan sudah tersortir oleh angin dan hujan. Tablet yang dibuat di awal produksi pun mungkin berbeda dari yang dibuat di akhir.
- Bahan juga dapat **heterogen dalam skala butir** karena tersusun atas partikel yang komposisinya berbeda. Dalam bijih emas, emas terkumpul dalam butir-butir kecil yang jarang. Sejumput bijih yang kebetulan memuat satu butir emas akan memberi kadar jauh lebih besar daripada sejumput yang tidak memuatnya.
- **Segregasi** terjadi ketika partikel yang semula tercampur mulai memisah akibat perbedaan ukuran atau kerapatan sewaktu bahan dipindahkan, digoyang, atau dituang. Misalnya, butiran besar dapat terkumpul di permukaan wadah yang digoyang (efek “kacang Brasil”). Akibatnya, mengambil bahan dari permukaan saja dapat membuat butiran besar terwakili secara berlebihan.

Andaikan kita dapat menentukan kadar dalam setiap sampel tanpa galat analisis. Kadar dalam sampel itu masih mungkin berbeda dari kadar rata-rata populasi yang hendak kita taksir. Selisih inilah yang disebut **galat sampling**. Kita jarang mengetahui kadar sebenarnya dalam seluruh populasi, tetapi dengan mengambil beberapa sampel secara independen kita dapat menaksir seberapa besar hasilnya bervariasi.

Ada pula galat yang sulit dikenali dari sebaran hasil. Jika kita selalu mengambil air di tepi sungai dan kadar di sana cenderung lebih tinggi daripada di tengah, hasilnya dapat berdekatan satu sama lain sekaligus terlalu tinggi untuk mewakili sungai itu. Inilah contoh bias akibat cara pengambilan sampel.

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

(b) Metode baru memperkecil variasi hasil pengukuran di laboratorium. Namun, metode ini tidak mengubah perbedaan kadar tembaga di antara sampel tanah yang sampai ke laboratorium. Jadi, hanya suku kedua di bawah tanda akar yang berubah. Kita memperoleh $s_\text{o} = \sqrt{6{,}0^2 + 1{,}0^2} = 6{,}1\,\%$. Ketidakpastian keseluruhan turun dari 6,3 % menjadi 6,1 %, praktis tidak berubah.

(c) Bila yang kita perbaiki adalah sampling, kontribusinya turun dari 36 menjadi 9. Metode lama tetap menyumbang 4, sehingga $s_\mathrm{o}=\sqrt{9+4}\,\%=3{,}6\,\%$.

**Memahami hasil.** Dengan metode baru yang tiga kali lebih mahal, simpangan baku keseluruhan turun sekitar 0,2 poin persentase. Perbaikan sampling memberi penurunan sekitar 2,7 poin persentase. Jika tujuan kita memperkecil sebaran hasil, masuk akal untuk menyelidiki lebih dahulu sumber variasi di lapangan.

Pada keadaan awal, 2,0 % tepat sepertiga dari 6,0 %. Di titik ini, bahkan bila variasi analisis bisa dihilangkan seluruhnya, simpangan baku keseluruhan hanya turun dari sekitar 6,3 % menjadi 6,0 %. Itulah dasar pedoman praktis sepertiga yang ditandai pada Gambar 3.1. Kecukupan hasil akhirnya tetap bergantung pada sasaran pengukuran.
:::

### Bila tiap sampel dianalisis beberapa kali

Misalkan setiap sampel tanah tadi dibagi menjadi tiga porsi. Kita menyiapkan dan menganalisis setiap porsi secara independen, lalu melaporkan satu rerata untuk tiap titik. Ketiga porsi berasal dari titik yang sama. Mengambil reratanya memperkecil variasi analisis, sedangkan perbedaan kadar antartitik tetap ada.

Jika ada *k* ulangan independen pada setiap sampel dengan variansi analisis yang sama, simpangan baku akibat analisis pada satu rerata menjadi $s_\mathrm{m}/\sqrt{k}$. Rerata dari satu titik ke titik lain masih berbeda karena dua hal, yaitu perbedaan kadar tanah dan variasi yang tersisa setelah hasil analisis dirata-ratakan. Untuk menaksir variansi sampling, kita kurangkan sumbangan analisis pada **rerata** itu, yakni $s_\mathrm{m}^2/k$, dari variansi antarrerata sampel.

$$s_\mathrm{s}^2\approx s_\mathrm{antarrerata}^2-\frac{s_\mathrm{m}^2}{k}$$

Sebagai contoh, jika simpangan baku satu analisis 0,90 mg/kg, kontribusi tiga ulangan pada variansi rerata adalah 0,90²/3 = 0,27 (mg/kg)². Untuk satu analisis, *k* = 1 dan kita memperoleh kembali persamaan (3.1). Dalam rancangan seperti ini, variasi di dalam sampel dapat dipisahkan dari variasi antarsampel dengan **analisis variansi** (ANOVA). Jika yang diulang hanya pembacaan satu larutan, variasi penyiapan larutan belum ikut terukur.

::: {.kuis}
**Kuis cepat 3.1**

Enam tablet dianalisis satu per satu. Simpangan baku relatif keenam hasilnya 2,5 %. Pengulangan seluruh prosedur analisis pada bahan homogen yang sebanding memberi simpangan baku relatif 0,8 %. Anggap kedua sumber variasi independen dan reratanya sebanding. Berapa simpangan baku relatif yang dapat dikaitkan dengan perbedaan antartablet?
:::

## 3.2 Berapa banyak sampel dan berapa besar: teori sampling sederhana

Jika kita membawa lebih banyak tanah dari satu titik, kita memperoleh gambaran yang lebih baik tentang tanah di titik itu. Namun, kita belum mengetahui apakah kadar di ujung sawah yang lain juga sama. Karena itu, kita perlu memutuskan **berapa banyak** titik yang harus dikunjungi dan **berapa besar** sampel yang perlu kita ambil dari setiap titik.

### Jumlah sampel

Jika kadar tanah sangat bervariasi, kebetulan memilih satu titik yang kaya tembaga dapat menggeser rerata cukup jauh. Pengaruh satu titik mengecil ketika kita menyertakan lebih banyak titik independen. Kita ingin menentukan jumlah titik terkecil agar setengah lebar selang kepercayaan rerata tidak melebihi sasaran *e*.

Anggap variasi sampling jauh lebih besar daripada variasi analisis. Untuk sampel acak independen dari populasi yang mendekati normal, kita memperkirakan setengah lebar selang dengan $t s_\mathrm{s}/\sqrt{n}$. Pada batas sasaran, $\sqrt{n}=t s_\mathrm{s}/e$. Dengan menguadratkan kedua ruas kita memperoleh hubungan perencanaan berikut.

$$n = \frac{t^2 s_\text{s}^2}{e^2} \qquad \text{(3.2)}$$

Dalam persamaan ini, $s_\text{s}$ dan *e* dinyatakan dalam satuan yang sama (keduanya relatif, atau keduanya absolut). Ada satu kesulitan: *t* bergantung pada *n*, yang belum diketahui. Dalam perencanaan ini kita memakai taksiran variasi terdahulu sebagai perkiraan *s* yang akan dihitung dari sampel baru. Mulailah dengan *z* = 1,96 untuk tingkat kepercayaan 95 %, bulatkan *n* ke atas, lalu periksa apakah $t_{0{,}975,\,n-1}s_\text{s}/\sqrt{n} \leq e$. Naikkan *n* satu per satu sampai syarat terpenuhi. Periksa juga bahwa satu sampel lebih sedikit belum cukup. Jika langsung mengganti *n* dengan hasil perhitungan yang dibulatkan setiap kali, dua nilai bisa muncul bergantian. Jika σ populasi memang diketahui, gunakan *z* langsung. Hasil perencanaan ini tidak menjamin bahwa *s* pada data baru akan tepat sama.

::: {.contoh}
**Contoh 3.2 · Berapa titik sampling?**

Pengalaman dengan tanah sawah dari Contoh 3.1 memberi $s_\text{s}$ = 6,0 % (relatif). Berapa sampel yang harus diambil dan dirata-ratakan agar rerata berada dalam ±4,0 % (relatif) dari kadar sebenarnya pada tingkat kepercayaan 95 %? Abaikan galat analisis.

**Perkiraan.** Untuk selang 95 %, pengali normal mendekati dua. Agar 2 × 6,0 % turun menjadi 4,0 %, kita harus membaginya dengan tiga. Karena pembaginya √*n*, perkiraan awalnya 3² = 9 titik. Dengan sedikit titik, pengali *t* lebih besar sehingga kita perlu menambah beberapa titik.

**Penyelesaian.** Dengan pengali 1,96, jumlah awalnya $(1{,}96\times 6{,}0/4{,}0)^2=8{,}64$. Kita bulatkan ke atas menjadi sembilan titik. Untuk memeriksa apakah jumlah ini memadai, kita perlu menggunakan pengali *t* yang sesuai dengan derajat kebebasan. Setiap kali kita menambah satu titik, derajat kebebasan ikut bertambah. Karena itu, pada setiap baris tabel kita pilih kembali nilai *t* sebelum menghitung setengah lebar selangnya.

| Titik (*n*) | Derajat kebebasan | Pengali *t* | Setengah lebar relatif |
|---:|---:|---:|---:|
| 9 | 8 | 2,306 | 2,306 × 6,0 % / √9 = 4,61 % |
| 10 | 9 | 2,262 | 4,29 % |
| 11 | 10 | 2,228 | 4,03 % |
| 12 | 11 | 2,201 | 3,81 % |

Sebelas titik masih memberi 4,03 %, sedikit di atas sasaran. Dengan **12 titik** kita pertama kali memperoleh nilai di bawah 4,0 %.


**Memahami hasil.** Taksiran awal dengan *z* (9 sampel) terlalu kecil karena kita masih harus menaksir $s_\text{s}$ dari data. Sekarang bayangkan kita menginginkan setengah lebar selang ±2 %, separuh dari sasaran semula, ±4 %. Jumlah sampel yang diperlukan naik dari 12 menjadi 38. Mengapa kita perlu mengambil sampel terakhir itu? Dengan 37 sampel, kita memperoleh 2,028 × 6/√37 ≈ 2,0005 %, yang masih sedikit di atas sasaran. Sebelum menambah pekerjaan di lapangan, pertimbangkan apakah kenaikan ketelitian itu akan memengaruhi keputusan yang hendak diambil.
:::

### Ukuran sampel: konstanta sampling Ingamells

Setelah menentukan berapa banyak titik yang akan kita datangi, kita masih perlu memutuskan berapa banyak bahan yang akan kita timbang. Bayangkan bijih yang sebagian besar tembaganya terkumpul dalam beberapa butir mineral. Dalam sejumput bijih, terambilnya satu butir kaya tembaga saja dapat mengubah kadar yang kita ukur secara mencolok. Makin banyak butir yang kita ambil, makin kecil pengaruh satu butir terhadap kadar seluruh porsi. Untuk bahan yang tercampur rata, pengamatan menunjukkan bahwa simpangan baku relatif sampling *R* (dalam persen) dan massa sampel *m* memenuhi

$$m R^2 = K_\text{s} \qquad \text{(3.3)}$$

Dalam hubungan empiris Ingamells ini, masukkan *R* sebagai angka persen. Untuk 5 %, misalnya, kita memasukkan 5. Ketika *R* = 1, nilai massa dalam gram sama dengan nilai **konstanta sampling** $K_\mathrm{s}$ dalam gram. Untuk menaksirnya, analisis beberapa porsi bermassa sama dan pisahkan kontribusi variasi analisis jika cukup besar. Gunakan konstanta tersebut untuk bahan, analit, dan kondisi penggilingan yang sebanding.

::: {.contoh}
**Contoh 3.3 · Berapa gram yang harus ditimbang?**

Serangkaian porsi 1,0 g dari bijih yang sudah digiling dan dicampur memberi simpangan baku relatif 5,0 % untuk kadar tembaganya, jauh lebih besar daripada simpangan baku metode. (a) Hitung $K_\text{s}$. (b) Berapa massa porsi agar *R* = 2,0 %? (c) Seorang analis ingin memakai porsi 0,25 g untuk menghemat pereaksi. Berapa *R* yang ia dapat?

**Perkiraan.** Agar simpangan baku relatif turun dari 5 % menjadi 2 %, kita perlu memperkecilnya dengan faktor 2,5. Karena hasil kali massa dan kuadrat simpangan baku relatif tetap, massa harus bertambah dengan faktor sebesar kuadrat perbandingan tadi. Jadi, kita perlu menimbang sedikit lebih dari enam kali massa semula.

**Penyelesaian.** (a) Sebaran hasil antarbagian bijih jauh lebih besar daripada sebaran akibat pengukuran. Kita dapat memakai simpangan baku relatif yang diamati sebagai taksiran variasi sampling. Dengan memasukkan massa dalam gram dan simpangan baku relatif sebagai angka persen, kita memperoleh $K_\text{s} = 1{,}0 \times 5{,}0^2 = 25$ g.

(b) Karena *R* dikuadratkan, kita membagi konstanta dengan 2,0². Diperoleh $m=25/4=6{,}25$ g. Untuk memenuhi sasaran dengan penimbangan sampai persepuluhan gram, ambil sedikitnya **6,3 g**.

(c) Untuk porsi 0,25 g, yang dicari kini *R*. Dari $R^2=25/0{,}25=100$ diperoleh $R=10\,\%$. Porsi itu hanya seperempat massa awal, sehingga simpangan baku relatifnya menjadi dua kali semula.

**Memahami hasil.** Untuk menurunkan *R* menjadi setengahnya, kita harus menimbang empat kali lebih banyak bijih. Sebaliknya, bila kita hanya mengambil seperempat porsi semula, simpangan baku relatif sampling menjadi dua kali lebih besar.

Bagaimana jika 6,3 g bijih terlalu banyak untuk satu analisis? Kita dapat menggiling bijih lebih halus agar porsi kecil pun memuat lebih banyak partikel. Pada contoh berikut kita akan melihat bagaimana cara ini dapat menurunkan $K_\text{s}$. Jika seluruh analit dapat dilarutkan, kita juga dapat mengolah porsi besar sekaligus, mencampur larutannya hingga homogen, lalu mengambil alikuot. Dengan demikian, kadar dalam alikuot tidak lagi bergantung pada butir bijih mana yang kebetulan terambil.
:::

### Mengapa menggiling begitu menolong: menghitung partikel

Untuk melihat mengapa persamaan (3.3) memuat kuadrat simpangan baku relatif, bayangkan butir bijih yang seragam ukuran dan massanya. Sebagian kecil butir, dengan fraksi *p*, mengandung analit dalam jumlah yang sama. Sisanya tidak mengandung analit. Kita sebut butir yang mengandung analit sebagai partikel “kaya”.

Jika setiap pengambilan dapat dianggap independen, peluang memperoleh partikel kaya selalu *p*. Dalam *n* kali pengambilan, kita mengharapkan rata-rata *np* partikel kaya. Menurut sebaran binomial, simpangan baku jumlah partikel kaya itu adalah $\sqrt{np(1-p)}$. Untuk menyatakannya sebagai simpangan baku relatif, kita bagi dengan rerata *np*.

$$\sigma_\text{r} = \sqrt{\frac{1-p}{np}} \qquad\Longrightarrow\qquad n = \frac{1-p}{p\,\sigma_\text{r}^2} \qquad \text{(3.4)}$$

Bila *p* dan simpangan baku relatif yang kita inginkan tetap, persamaan (3.4) memberi jumlah partikel yang sama, berapa pun ukuran butirnya. Yang berubah ketika kita menggiling bijih adalah massa setiap butir. Untuk bentuk dan kerapatan yang sama, massa itu sebanding dengan pangkat tiga diameter. Jadi, jika diameter menjadi setengahnya, kita dapat mengumpulkan jumlah partikel yang diperlukan dengan massa **delapan kali** lebih kecil.

::: {.contoh}
**Contoh 3.4 · Menggiling atau menimbang lebih banyak?**

Sebuah bijih mengandung mineral berharga sebagai partikel tersendiri yang jumlahnya 1 % dari semua partikel (*p* = 0,01). Kerapatan bijih 2,6 g/cm³. Berapa massa sampel yang diperlukan agar simpangan baku relatif sampling 1 % bila bijih digiling sampai diameter partikel (a) 0,1 mm; (b) 0,05 mm; (c) 0,02 mm? Anggap semua partikel berbentuk bola dengan diameter dan kerapatan yang sama pada setiap kondisi penggilingan.

**Perkiraan.** Untuk mencapai variasi relatif satu persen, kita memerlukan sekitar 10.000 partikel kaya karena 1/√10.000 = 0,01. Hanya satu dari seratus partikel yang kaya, jadi satu porsi perlu memuat sekitar sejuta partikel. Menggiling lebih halus memungkinkan kita memperoleh jumlah itu dengan massa yang lebih kecil.

**Penyelesaian.** Pada persamaan (3.4), peluang *p* dan simpangan baku relatif dimasukkan sebagai pecahan. Keduanya bernilai 0,01 dalam contoh ini. Kita peroleh $n=(1-0{,}01)/(0{,}01\times0{,}01^2)=990\,000$ partikel.

Untuk mengubah jumlah itu menjadi massa, kita kalikan volume satu bola, $\pi d^3/6$, dengan kerapatan dan jumlah partikel. Karena kerapatan dinyatakan dalam g/cm³, diameter 0,1 mm kita tulis sebagai 0,010 cm sebelum dipangkatkan tiga.

(a) Massa satu partikel: $\frac{\pi}{6}d^3\rho = 0{,}5236 \times (0{,}010\ \text{cm})^3 \times 2{,}6\ \text{g cm}^{-3} = 1{,}36 \times 10^{-6}$ g. Massa sampel $= 9{,}9 \times 10^5 \times 1{,}36 \times 10^{-6} = 1{,}35$ g.

(b) Ketika diameter menjadi setengahnya, massa setiap partikel tinggal seperdelapan massa semula, yaitu $1{,}70 \times 10^{-7}$ g. Karena jumlah partikel yang kita perlukan tetap, massa sampel juga tinggal seperdelapannya, sekitar 0,17 g.

(c) Pada penggilingan paling halus, diameter tinggal seperlima diameter pada bagian (a). Massa setiap partikel turun menjadi $1{,}09 \times 10^{-8}$ g. Untuk mengumpulkan jumlah partikel yang sama, kita cukup menimbang 0,011 g = 11 mg.

**Memahami hasil.** Ketika diameter turun dari 0,1 mm menjadi 0,02 mm, massa sampel yang diperlukan turun dengan faktor lima pangkat tiga, yaitu 125. Perhatikan Gambar 3.2. Pilih satu nilai simpangan baku relatif pada sumbu tegak, lalu ikuti arah mendatar hingga memotong ketiga garis. Titik potong paling kiri menunjukkan massa terkecil yang diperlukan, yaitu untuk partikel paling halus.

Dalam model ini, yang menentukan sebaran hasil adalah **jumlah partikel** kaya yang terambil. Makin jarang partikel kaya itu dijumpai, makin banyak butir yang harus kita kumpulkan. Itulah sebabnya untuk menentukan emas dalam bijih kita dapat memerlukan porsi puluhan gram, sedangkan untuk silikon yang melimpah dalam bijih yang sama kita cukup mengambil sebagian kecil dari massa itu.
:::

![Gambar 3.2 Simpangan baku relatif sampling sebagai fungsi massa sampel (skala logaritma), dari model partikel pada Contoh 3.4, untuk tiga ukuran partikel. Setiap garis mempunyai kemiringan −1/2 (*R* ∝ 1/√*m*, persamaan (3.3)); menggiling menggeser garis ke kiri sebanding dengan pangkat tiga diameter.](fig/ukuran-sampel.png)

::: {.otak}
**Otak-atik: sampel yang benar-benar sudah homogen**

Bagaimana dengan larutan? Di sini "partikel"-nya adalah molekul atau ion. Satu mikroliter larutan 1 µM mengandung $10^{-6}\ \text{L} \times 10^{-6}\ \text{mol L}^{-1} \times 6{,}02 \times 10^{23} = 6 \times 10^{11}$ molekul analit. Dengan persamaan (3.4) dan *p* sangat kecil, $\sigma_\text{r} \approx 1/\sqrt{np} = 1/\sqrt{6 \times 10^{11}} \approx 10^{-6}$, yaitu satu per sejuta. Fluktuasi sekecil ini tenggelam dalam variasi pengukuran biasa. Yang masih perlu dijaga hanyalah pencampurannya, sebab gradien konsentrasi tetap dapat membuat sampel tidak mewakili.

Keadaannya berubah bila volume yang diambil sangat kecil. Satu femtoliter (10⁻¹⁵ L, kira-kira volume satu bakteri) larutan 1 nM rata-rata hanya memuat 0,6 molekul! Pada skala ini, analisis sel tunggal menghadapi galat sampling yang sama dengan penambang emas. Bedanya, "butir" yang jarang dijumpai itu berupa molekul.
:::

::: {.kuis}
**Kuis cepat 3.2**

(a) Bila $K_\text{s}$ = 40 g, berapa *R* untuk porsi 0,50 g? (b) Sampling acak dengan $s_\text{s}$ = 10 % dan target ±5 % (95 %): berapa sampel yang diperlukan?
:::

## 3.3 Rencana sampling dan penanganan sampel

Dua belas titik di sepanjang pematang mudah dijangkau, tetapi bagian tengah sawah sama sekali tidak terwakili. Perhitungan jumlah sampel di subbab 3.2 baru berguna jika cara memilih titik sesuai dengan asumsi perhitungannya. Dalam sampling acak sederhana, setiap satuan populasi memiliki peluang yang sama untuk terpilih. **Rencana sampling** mencatat cara memilih titik, waktu, jumlah dan ukuran sampel, peralatan, serta petugas yang bertanggung jawab.

### Jenis-jenis rancangan sampling

- Pada **sampling acak** (*random sampling*), titik dipilih dengan bilangan acak, misalnya untuk menentukan koordinat pada peta petak tanah atau nomor kemasan dalam satu gudang. Cara ini tidak bias, tetapi dapat secara kebetulan melewatkan bagian populasi yang penting.
- **Sampling sistematik** dilakukan pada selang yang teratur, misalnya setiap 10 m pada kisi atau setiap jam dari aliran limbah. Perhatikan apakah selang itu bertepatan dengan suatu siklus. Jika pabrik membuang limbah sebentar setiap jam pada menit ke-30, pengambilan sampel setiap awal jam dapat terus-menerus melewatkan pembuangan itu.
- Dalam **sampling berlapis** (*stratified*), kita membagi populasi menjadi kelompok yang diperkirakan berbeda, misalnya tanah pada kedalaman 0–20 cm dan 20–40 cm, hasil produksi pagi dan malam, atau air di hulu dan hilir. Kita mengambil sampel secara acak dari setiap lapisan. Jika kadar di dalam tiap lapisan lebih seragam daripada kadar dalam seluruh populasi, kita dapat memperoleh taksiran rerata yang lebih presisi dengan memperhitungkan ukuran setiap lapisan.
- Pada **sampling berdasarkan pertimbangan** (*judgmental*), analis memilih titik yang dianggap paling penting, misalnya tepat di bawah pipa pembuangan. Cara ini berguna untuk mencari sumber pencemaran. Hasilnya tidak mewakili rata-rata populasi, sehingga tidak boleh dipakai untuk menaksir rata-rata itu.

Pada Gambar 3.3, perhatikan letak titik-titik di dekat saluran pembuangan pada keempat rancangan. Jika kita ingin menemukan lokasi dengan kadar pencemar tertinggi, kita perlu mengetahui hasil tiap titik secara terpisah. Jika yang kita cari adalah kadar rata-rata, kita dapat menghemat biaya dengan menggabungkan bahan dari beberapa titik menjadi **sampel komposit**. Kita perlu mengatur banyaknya bahan yang disumbangkan setiap titik sesuai dengan bagian populasi yang diwakilinya. Setelah bahan tercampur, kita tidak dapat lagi mengetahui seberapa besar variasi kadar antartitik dari satu hasil analisis komposit.

![Gambar 3.3 Empat rancangan sampling pada petak berbentuk persegi panjang yang sama. Sampling acak, sistematik (kisi), berlapis (petak dibagi menjadi tiga lapisan yang diketahui berbeda, misalnya jarak dari sumber), dan berdasarkan pertimbangan (titik dipilih dekat saluran pembuangan).](fig/rancangan.png)

### Mengecilkan sampel bruto

Sampel bruto bahan padat bisa berupa puluhan kilogram, padahal laboratorium hanya memerlukan beberapa gram. Agar bagian kecil itu tetap mewakili, bahan digiling supaya partikelnya lebih halus, dicampur, lalu dibagi. Pembagiannya harus dilakukan dengan cara yang tidak memberi analis kesempatan untuk memilih. Dua cara yang umum adalah sebagai berikut.

- Pada **pengerucutan dan pemerempatan** (*coning and quartering*), bahan ditumpuk menjadi kerucut, diratakan menjadi cakram, lalu dibagi empat. Dua perempat yang berseberangan dibuang dan sisanya dicampur kembali. Langkah ini diulang sampai massanya cukup kecil.
- Pada **pembagi riffle**, bahan yang dituang merata melewati deretan saluran sempit. Saluran yang bersebelahan mengarahkan bahan ke penampung yang berbeda. Dengan demikian, kedua penampung menerima bagian dari sepanjang aliran bahan dan analis tidak perlu memilih butir mana yang akan dipertahankan.

Setiap kali bahan dibagi, ukuran partikelnya harus cukup kecil untuk massa yang tersisa, sesuai persamaan (3.3). Salah satu sumber galat sampling yang paling sering adalah membagi bahan yang masih berbutir kasar menjadi porsi kecil.

### Mengawetkan dan menyimpan sampel

Sampel mulai berubah sejak diambil. Bakteri dalam air sungai memakan nitrat dan fosfat. Logam dalam air menempel pada dinding wadah atau mengendap sebagai hidroksida. Senyawa organik yang mudah menguap lolos ke ruang udara di atas cairan, dan sayuran kehilangan vitamin C karena oksidasi. Jika perubahan itu dibiarkan, kita akan mengukur kadar yang berbeda dari kadar di lapangan. Karena itu, prosedur baku menetapkan wadah, cara pengawetan, dan waktu simpan maksimum. Beberapa contohnya sebagai berikut.

- Untuk banyak logam dalam air, contoh metode EPA 200.8 membedakan fraksi terlarut dan yang dapat diperoleh kembali dari sampel utuh. Untuk fraksi terlarut, penyaringan 0,45 µm mendahului pengawetan filtrat dengan HNO₃ hingga pH < 2. Ikuti syarat wadah khusus metode. Raksa pada kadar sangat rendah memerlukan perhatian tersendiri.
- Bentuk nutrien yang diukur menentukan pengawetan. Pendinginan memperlambat perubahan biologis, tetapi persyaratan penyaringan, keasaman dan lama simpan untuk ortofosfat, fosfor total dan amonia berbeda.
- Sampel untuk senyawa organik yang mudah menguap disimpan dalam botol kaca yang diisi penuh tanpa ruang udara, ditutup dengan septum, lalu didinginkan. Tanpa ruang udara, senyawa itu tidak punya tempat untuk menguap.
- Oksigen terlarut diikat langsung di lapangan (cara Winkler, Bab 13) karena kadarnya berubah begitu wadah dibuka.

Wadah, alat sampling, dan pereaksi pengawet sendiri dapat menjadi sumber **kontaminasi**. Kisah Clair Patterson di Bab 1 memperlihatkan betapa besar pengaruhnya pada analisis renik. Timbal dari debu laboratorium jauh lebih banyak daripada timbal dalam sampelnya. Karena itu, sampel untuk analisis renik memerlukan **blangko lapangan** (subbab 3.5) yang ikut menjalani seluruh perjalanan sampel.

Setiap sampel juga memerlukan **rantai pengawasan** (*chain of custody*). Catatan ini menyebutkan siapa yang mengambil sampel, kapan, di mana, dan dengan cara apa, siapa yang memegangnya kemudian, serta bagaimana sampel itu disimpan. Jika hasilnya dapat menjadi bukti hukum, misalnya dalam sengketa pencemaran, kasus forensik, atau sengketa dagang, catatan ini sama pentingnya dengan hasil analisisnya.

::: {.contoh}
**Contoh 3.5 · Rerata lahan dari sampling berlapis**

Lahan 4,0 ha dibagi dua lapis: lapis A (1,0 ha, berbatasan dengan jalan) dan lapis B (3,0 ha, sisanya). Dari setiap lapis diambil 4 sampel tanah secara acak. Rerata kadar kadmium lapis A 2,6 mg/kg dan lapis B 0,8 mg/kg. (a) Berapa rerata kadar seluruh lahan? (b) Seorang teknisi mencampur kedelapan sampel dengan massa sama menjadi satu komposit. Kadar berapa yang akan ia dapat, dan apa salahnya? (c) Sampel bruto lapis B seberat 25 kg akan dikecilkan dengan pemerempatan sampai kurang dari 1 kg. Berapa kali pemerempatan diperlukan?

**Perkiraan.** Banyaknya sampel yang diambil dari kedua lapis sama, tetapi luas lahan yang diwakilinya berbeda. Karena lapis B tiga kali lebih luas daripada lapis A, kita mengharapkan rerata seluruh lahan lebih dekat ke 0,8 mg/kg daripada ke 2,6 mg/kg.

**Penyelesaian.** (a) Kita mencari rerata menurut luas. Bayangkan lahan terbagi menjadi empat petak seluas satu hektare. Satu petak berada di lapis A dan tiga di lapis B. Jadi bobot A adalah 1/4 dan bobot B adalah 3/4, meskipun jumlah sampel dari setiap lapis sama. Jika yang dicari kadar rata-rata berdasarkan massa tanah, pembobotan ini memerlukan massa tanah per hektare yang sama pada kedalaman yang ditinjau.

$$\bar{x} = \frac{1{,}0 \times 2{,}6 + 3{,}0 \times 0{,}8}{4{,}0} = 1{,}25\ \text{mg/kg}$$

(b) Komposit dengan massa sama dari 4 + 4 sampel memberi rerata tak berbobot $(2{,}6 + 0{,}8)/2 = 1{,}7$ mg/kg. Hasil ini terlalu tinggi 36 %, karena lapis A menyumbang separuh massa komposit padahal luasnya hanya seperempat lahan. Agar komposit mewakili lahan, massa yang diambil harus sebanding dengan luas. Setiap sampel lapis A menyumbang 1 bagian massa dan setiap sampel lapis B 3 bagian.

(c) Pada setiap pemerempatan kita mempertahankan dua bagian yang berseberangan dari empat bagian yang sama besar. Jadi, setiap kali kita mengulangi langkah ini, massa yang tersisa menjadi separuh, dengan urutan 25 → 12,5 → 6,25 → 3,1 → 1,6 → 0,78 kg. Baru setelah 5 kali pemerempatan massanya kurang dari satu kilogram. Menjelang tahap akhir pemerempatan, bahan perlu digiling lebih halus agar porsi yang makin kecil itu masih memuat cukup banyak partikel sesuai persamaan (3.3).

**Memahami hasil.** Rerata 1,25 mg/kg memang lebih dekat ke kadar lapis B. Untuk melihat akibat kesalahan pembobotan, gunakan batas ilustratif 1,5 mg/kg bagi rerata lahan. Komposit bermassa sama memberi 1,7 mg/kg dan akan mengubah kesimpulan. Hasil per lapis juga memperlihatkan bahwa kadar rata-rata di tepi jalan mencapai 2,6 mg/kg. Informasi lokasi ini penting jika kita perlu menelusuri sumber kadmium. Setelah semua sampel dicampur, pengukuran ulang komposit tidak akan mengembalikan informasi itu.
:::

::: {.awas}
**Awas: sampel yang paling mudah diambil jarang mewakili**

Jika kita mengambil air hanya dari tepi sungai yang dangkal, kita mungkin terus mengambil air yang alirannya lebih lambat atau lebih banyak menerima limpasan. Hal serupa dapat terjadi ketika kita mengambil butiran dari permukaan karung yang sudah mengalami segregasi atau tablet dari bagian atas botol yang lebih sering terpapar udara lembap. Mengulangi analisis bahan yang sama hanya memberi tahu kita seberapa konsisten hasilnya. Untuk menyelidiki kemungkinan bias, kita juga harus mengambil bahan dari bagian yang selama ini terlewat.
:::

::: {.kuis}
**Kuis cepat 3.3**

Kamu diminta memeriksa apakah rata-rata kadar kadmium tanah di sebuah lahan pertanian seluas 4 hektare melampaui batas. Lahan itu berbatasan dengan jalan raya di sisi utara. Rancangan sampling apa yang kamu pilih? Apakah sampel boleh dikompositkan?
:::

## 3.4 Menyiapkan sampel: pelarutan, destruksi basah dan kering, peleburan

Misalkan kita hendak menentukan timbal dalam tanah dengan spektrometri serapan atom (AAS) menggunakan larutan. Alat akan mengukur timbal yang sampai ke dalam larutan ukur. Jika sebagian timbal tertinggal dalam butir mineral, pembacaan yang sangat presisi sekalipun akan memberi taksiran terlalu rendah untuk kadar total. Karena itu, sejak awal kita perlu membedakan kadar total dari kadar yang dapat diekstraksi dengan prosedur tertentu.

Banyak metode titrasi, spektrofotometri, ICP dan kromatografi cair juga memakai sampel dalam bentuk larutan. Bila sasarannya kadar total, ada tiga hal yang perlu dijaga selama penyiapan.

1. Pelarutan harus **lengkap**, artinya seluruh analit masuk ke larutan.
2. Penyiapan berlangsung **tanpa kehilangan**. Analit tidak boleh menguap, mengendap, atau tertinggal di wadah.
3. Penyiapan juga berlangsung **tanpa kontaminasi**. Pereaksi dan wadah tidak boleh menambah analit.

### Pelarutan dengan asam

Banyak logam, paduan, karbonat, dan oksida larut dalam asam mineral. Setiap asam mempunyai kegunaan dan risikonya sendiri.

- **HCl** melarutkan logam yang potensialnya lebih negatif daripada hidrogen (Fe, Zn, Al) serta karbonat dan banyak oksida. Klorida yang mudah menguap, misalnya GeCl₄, AsCl₃, dan SnCl₄, dapat hilang bila larutan dipanaskan.
- **HNO₃** merupakan asam pengoksidasi. Asam ini melarutkan logam yang tidak larut dalam HCl (Cu, Ag, Pb) dan mengoksidasi bahan organik. Beberapa logam, seperti Al dan Cr, justru menjadi pasif dalam HNO₃ pekat.
- **Air raja** (HCl : HNO₃ = 3 : 1) dapat melarutkan emas dan platina karena menggabungkan daya oksidasi dengan pembentukan kompleks klorido.
- **H₂SO₄ pekat panas** merupakan pengering dan pengoksidasi yang kuat. Titik didihnya tinggi, sekitar 340 °C, sehingga asam ini dipakai untuk menghancurkan bahan organik, misalnya pada cara Kjeldahl untuk nitrogen (Bab 9).
- **HClO₄ pekat panas** merupakan pengoksidasi kuat yang dapat bereaksi eksplosif dengan bahan organik. Penggunaannya memerlukan prosedur khusus, petugas terlatih, dan lemari asam khusus untuk asam perklorat.
- **HF** dapat menguraikan banyak silikat melalui pembentukan spesies fluorida seperti SiF₄ dan SiF₆²⁻. Jika silikon yang hendak diukur, hilangnya SiF₄ sebagai gas akan menurunkan hasil. HF dapat menyebabkan cedera berat meskipun nyeri baru terasa kemudian. Penggunaannya memerlukan fasilitas, pelatihan dan prosedur darurat khusus. Setiap dugaan paparan memerlukan penanganan medis segera.

### Destruksi basah dan destruksi kering

Pada analisis logam total dalam daun, ikan, darah atau makanan, salah satu cara melepaskan logam dari jaringan adalah menguraikan matriks organiknya. Pilihan cara bergantung pada bentuk kimia analit dan kemudahannya menguap.

**Destruksi basah** menguraikan matriks dengan pereaksi pengoksidasi seperti HNO₃, kadang bersama H₂O₂ atau asam lain sesuai metode. Pada **destruksi gelombang mikro**, bejana khusus yang tertutup dan tahan tekanan memungkinkan suhu melampaui titik didih normal larutan. Proses ini dapat mempercepat penguraian, mengurangi konsumsi pereaksi, dan membatasi kehilangan unsur yang mudah menguap. Larutan yang jernih belum membuktikan bahwa seluruh analit telah berpindah. Salah satu cara memeriksanya adalah menganalisis bahan acuan dengan matriks serupa melalui prosedur yang sama.

**Destruksi kering** atau pengabuan memanaskan sampel dalam cawan porselen atau platina di tanur pada 450–550 °C sampai bahan organiknya terbakar. Abunya kemudian dilarutkan dalam asam. Cara ini sederhana dan dapat menangani sampel besar, tetapi unsur yang mudah menguap dapat **hilang** selama pemanasan. Raksa hampir pasti hilang. Arsen, selenium, kadmium, dan timbal dapat hilang sebagian, bergantung pada suhu dan matriksnya. Sebagian analit juga dapat terikat pada dinding cawan atau pada silikat dalam abu.

### Peleburan

Sebagian silikat, oksida logam seperti Al₂O₃, TiO₂ dan Cr₂O₃, serta mineral seperti kromit dan kasiterit sukar larut dalam asam. Salah satu cara menguraikannya adalah **peleburan**. Sampel dicampur dengan garam yang disebut *fluks*, biasanya sebanyak 5–20 kali massa sampel. Pada suhu yang sesuai dengan jenis fluks (300–1100 °C), garam meleleh dan bereaksi dengan bahan yang sukar larut tadi. Setelah dingin, hasil peleburan dapat dilarutkan dalam air atau asam encer.

Pilihan fluks bergantung pada bahan dan pengukuran berikutnya. Untuk silikat kita dapat menggunakan fluks basa Na₂CO₃, sedangkan untuk sejumlah oksida logam digunakan fluks asam K₂S₂O₇ (kalium pirosulfat). Litium metaborat LiBO₂ digunakan untuk silikat yang akan dianalisis dengan ICP atau fluoresensi sinar-X. Untuk mineral yang sukar dioksidasi, seperti kromit, salah satu pilihan adalah Na₂O₂.

Perhatikan berapa banyak fluks yang masuk dibandingkan dengan massa sampel. Sedikit cemaran dalam setiap gram fluks dapat menyumbang cukup banyak analit. Selain itu, kadar garam yang tinggi dalam larutan akhir dapat mengubah respons alat terhadap analit (efek matriks, subbab 3.8).

::: {.contoh}
**Contoh 3.6 · Dari larutan destruksi kembali ke sampel**

Sebanyak 0,5012 g tanah kering didestruksi dengan asam dalam gelombang mikro, lalu diencerkan sampai 50,00 mL. Pengukuran AAS memberi kadar timbal 0,842 mg/L dalam larutan itu. Blangko metode (seluruh prosedur tanpa sampel) memberi 0,012 mg/L. Hitung kadar timbal dalam tanah dalam mg/kg.

**Perkiraan.** Satu liter larutan mengandung sekitar 0,84 mg timbal sebelum koreksi blangko. Larutan yang kita buat hanya 50 mL, sehingga jumlah timbalnya sekitar 0,042 mg. Jumlah itu berasal dari setengah gram tanah, jadi kadarnya sekitar 84 mg/kg dan akan sedikit turun setelah koreksi blangko.

**Penyelesaian.** Alat memberi tahu kita kadar timbal dalam larutan, sedangkan yang perlu kita laporkan adalah massa timbal per kilogram tanah kering. Kita mulai dengan mencari bagian timbal dalam larutan yang berasal dari tanah. Karena blangko metode menjalani seluruh perlakuan yang sama tanpa tanah, kita gunakan hasilnya untuk menaksir sumbangan pereaksi dan wadah. Setelah sumbangan itu kita kurangkan, konsentrasi bersihnya menjadi 0,842 − 0,012 = 0,830 mg/L.

Satu liter larutan mengandung 0,830 mg timbal, sedangkan volume yang tersedia hanya 50,00 mL atau 0,05000 L. Jadi seluruh larutan mengandung 0,830 × 0,05000 = 0,0415 mg timbal. Massa tanah asalnya 0,5012 g atau 0,0005012 kg. Dengan asumsi semua timbal berpindah ke larutan, kita peroleh
$$w_\text{Pb} = \frac{0{,}830\ \text{mg L}^{-1} \times 0{,}05000\ \text{L}}{0{,}5012 \times 10^{-3}\ \text{kg}} = 82{,}8\ \text{mg/kg}$$

**Memahami hasil.** Tanpa koreksi blangko kita akan melaporkan 84,0 mg/kg, sekitar 1,4 % terlalu tinggi. Bayangkan kita memakai pereaksi dan wadah yang sama untuk tanah yang mengandung jauh lebih sedikit timbal. Jika sumbangan blangko tetap, bagian sinyal yang berasal dari blangko akan jauh lebih besar.

Perhatikan pula bahwa kita melaporkan kadar per kilogram tanah **kering**. Jika tanah ditimbang dalam keadaan lembap, kita perlu menggunakan kadar airnya untuk menghitung massa tanah kering yang menjadi penyebut. Sebutkan dasar pelaporan ini agar pembaca dapat membandingkan hasil dari sampel yang kadar airnya berbeda (subbab 2.13).
:::

::: {.kuis}
**Kuis cepat 3.4**

Untuk setiap analisis, pilih cara penyiapan sampel dan sebutkan satu bahaya galatnya: (a) raksa dalam ikan; (b) silikon dalam semen; (c) besi dalam tablet suplemen; (d) tembaga dalam kawat kuningan.
:::

## 3.5 Standar: baku primer, bahan acuan baku, blangko

Dua laboratorium dapat membaca absorbansi yang sama dan tetap melaporkan kadar berbeda jika larutan pembandingnya berbeda. Misalnya, larutan yang diberi label 10,0 mg/L ternyata hanya mengandung 9,0 mg/L. Saat sampel memberi sinyal yang sama dengan larutan itu dalam kondisi identik, analis akan mencatat 10,0 mg/L untuk kadar yang sebenarnya 9,0 mg/L. Kesalahan pada **standar** dapat terbawa ke setiap hasil yang menggunakan standar tersebut.

### Baku primer

Untuk memastikan konsentrasi larutan pembanding, kita perlu mengetahui berapa banyak zat murni yang masuk ke dalam labu takar. Jika kemurnian suatu zat diketahui dengan baik dan komposisinya tetap selama penimbangan, kita dapat menghitung jumlah zat itu dari massanya dan menyiapkan larutan dengan volume akhir yang diketahui. Zat yang dapat dijadikan acuan langsung seperti ini disebut **baku primer**. Berikut sifat yang kita pertimbangkan saat memilihnya.

1. **Kemurnian tinggi** (umumnya ≥ 99,9 %) dan diketahui, dengan cara yang mapan untuk memastikannya.
2. **Stabil di udara.** Zat itu tidak menyerap air (tidak higroskopis), tidak bereaksi dengan CO₂ atau O₂, dan tidak kehilangan air kristal, sehingga massanya tetap selama ditimbang.
3. **Dapat dikeringkan** tanpa terurai, untuk menghilangkan air permukaan (subbab 1.14).
4. **Massa per ekuivalen yang besar** menguntungkan karena memperkecil ketidakpastian relatif penimbangan untuk jumlah zat yang bereaksi sama.
5. **Bereaksi secara stoikiometris, cepat, dan lengkap** dengan zat yang dibakukan.
6. Harga yang terjangkau dan ketersediaan yang baik memudahkan pemakaian rutin. Keduanya merupakan pertimbangan praktis.

Dalam buku ini kita akan memakai beberapa baku primer. Untuk membakukan basa tersedia kalium hidrogen ftalat (KHP) dan asam benzoat, sedangkan untuk asam tersedia natrium karbonat dan tris(hidroksimetil)aminometana (Tris). Larutan kalium permanganat dibakukan dengan natrium oksalat. Kalium dikromat dan kalium iodat dipakai sebagai pengoksidasi, sedangkan natrium klorida dan perak nitrat dipakai dalam argentometri.

Bagaimana jika kita hendak menyiapkan larutan NaOH? Padatan yang kita timbang dapat mengandung air dan menyerap CO₂, sehingga massanya saja tidak cukup untuk menentukan jumlah NaOH. Kita buat larutan dengan konsentrasi mendekati sasaran, lalu tentukan konsentrasi sebenarnya melalui reaksi dengan baku primer. Proses ini disebut pembakuan. Larutan KMnO₄ juga perlu **dibakukan** karena pereaksinya dapat mengandung MnO₂ dan larutannya perlahan terurai. Hal yang sama berlaku untuk larutan HCl yang konsentrasinya dapat berubah. Larutan yang sudah dibakukan seperti itu disebut **baku sekunder**.

::: {.contoh}
**Contoh 3.7 · Pengaruh massa per ekuivalen pada penimbangan**

Larutan NaOH sekitar 0,1 M akan dibakukan dengan titrasi yang memerlukan sekitar 25 mL, yaitu 2,5 mmol NaOH. Dua baku primer yang dapat dipakai: KHP (*M* = 204,22 g/mol, satu proton asam) dan asam oksalat dihidrat H₂C₂O₄·2H₂O (*M* = 126,07 g/mol, dua proton). Neraca analitik mempunyai ketidakpastian baku 0,0001 g per pembacaan, dan setiap penimbangan memerlukan dua pembacaan. Bandingkan ketidakpastian relatif penimbangan.

**Perkiraan.** Satu mol asam oksalat dapat menetralkan dua kali lebih banyak NaOH daripada satu mol KHP. Selain itu, massa satu mol asam oksalat dihidrat lebih kecil. Untuk menetralkan jumlah NaOH yang sama, kita tentu menimbang lebih banyak KHP. Karena ketidakpastian neraca dalam miligram tetap, penimbangan KHP seharusnya memberi ketidakpastian relatif yang lebih kecil.

**Penyelesaian.** Sebanyak 25 mL NaOH 0,1 mol/L mengandung sekitar 0,0025 mol ion OH⁻. Setiap mol KHP menetralkan satu mol OH⁻, sedangkan setiap mol asam oksalat menetralkan dua mol OH⁻ sampai netralisasi lengkap. Karena itu, jumlah mol asam oksalat yang diperlukan hanya separuh jumlah mol KHP. Kita gunakan 2,5 mmol sebagai sasaran perbandingan dan simpan angka tambahan agar pengaruh penimbangan terlihat.
$$m_\text{KHP} = 2{,}5 \times 10^{-3}\ \text{mol} \times 204{,}22\ \text{g/mol} = 0{,}5106\ \text{g}$$
$$m_\text{oksalat} = \tfrac{1}{2} \times 2{,}5 \times 10^{-3}\ \text{mol} \times 126{,}07\ \text{g/mol} = 0{,}1576\ \text{g}$$

Massa diperoleh dari selisih dua pembacaan independen, masing-masing dengan ketidakpastian baku 0,0001 g. Ketidakpastian baku selisihnya $\sqrt{2}\times0{,}0001=0{,}0001414$ g. Untuk menyatakan nilai itu sebagai persentase, bagi dengan massa yang benar-benar ditimbang dan kalikan dengan 100 %. Hasilnya 0,028 % untuk KHP dan 0,090 % untuk asam oksalat dihidrat.

**Memahami hasil.** Massa KHP sekitar 3,24 kali massa asam oksalat dihidrat. Dengan neraca yang sama, ketidakpastian relatif penimbangan KHP menjadi sekitar sepertiganya. Perbandingan ini menjelaskan keuntungan KHP pada tahap penimbangan. Untuk menilai seluruh titrasi, kita masih harus mempertimbangkan kemurnian dan kestabilan baku, volume titran serta penentuan titik akhir.
:::

### Bahan acuan baku

Bayangkan dua laboratorium menguji seng dalam daun. Larutan seng murni dapat menguji respons alat. Serbuk daun yang nilai kadar sengnya sudah ditetapkan dapat sekaligus menguji apakah seng berhasil dilepaskan dari jaringan daun. Pilih pembanding sesuai bagian prosedur yang ingin diperiksa.

**Bahan acuan** (RM) cukup homogen dan stabil untuk sifat serta kegunaan yang ditentukan. Pada **bahan acuan bersertifikat** (CRM), dokumen dari badan berwenang juga menyatakan nilai sifat tertentu, ketidakpastian dan ketertelusurannya berdasarkan prosedur yang sah. Periksa sifat mana yang benar-benar disertifikasi. CRM dapat digunakan untuk kalibrasi atau pemeriksaan kebenaran sesuai tujuan pada sertifikat. Untuk menilai kebenaran kalibrasi secara independen, gunakan pembanding terpisah.

**Ketertelusuran metrologis** adalah sifat hasil ukur yang memungkinkan kita menghubungkannya dengan acuan melalui rantai kalibrasi terdokumentasi yang tidak terputus. Setiap langkah turut menyumbang ketidakpastian.

### Blangko

Pada Contoh 3.6, alat masih memberikan bacaan timbal ketika kita menjalankan prosedur tanpa tanah. Untuk menaksir sumbangan semacam ini, kita memakai **blangko**, yaitu bahan yang mula-mula bebas analit atau mengandung analit dalam jumlah yang dapat diabaikan. Tahap yang kita sertakan dalam perlakuan blangko menentukan sumber sinyal yang dapat kita telusuri.

- **Blangko kalibrasi** mengandung pelarut dan komponen lain yang sama dengan larutan standar, tanpa tambahan analit. Blangko ini menunjukkan respons pada kadar tambahan nol. Garis kalibrasi masih dapat memiliki intersep yang berbeda dari nol. **Blangko pereaksi** digunakan untuk menilai kontribusi pereaksi. Keduanya dapat memiliki komposisi sama apabila rancangan metode memang demikian.
- **Blangko metode** atau blangko prosedur menjalani **seluruh** penyiapan sampel, yaitu destruksi, pengenceran, dan ekstraksi, dengan pereaksi yang sama tetapi tanpa sampel. Blangko ini mengukur analit yang masuk dari pereaksi, wadah, dan udara laboratorium, seperti pada Contoh 3.6.
- **Blangko lapangan** berupa wadah berisi air murni atau bahan bebas analit yang dibawa ke lapangan. Wadah ini dibuka di lokasi sampling, lalu diawetkan, diangkut, dan disimpan bersama sampel. Hasilnya menunjukkan kontaminasi yang terjadi selama sampling dan pengangkutan.

Misalkan blangko metode tinggi, sedangkan blangko kalibrasi rendah. Perbedaan itu mengarahkan perhatian kita pada tahap tambahan yang hanya dilalui blangko metode, misalnya pemanasan dalam bejana destruksi. Sebelum mengoreksi hasil, telusuri penyebabnya dan periksa apakah metode mengizinkan koreksi tersebut. Pastikan kontribusi yang sudah dikoreksi melalui kalibrasi tidak dikurangkan dua kali.

Ukur pula beberapa blangko. Jika hasilnya berubah-ubah sebesar sinyal yang ingin kita ukur, pengurangan satu angka rerata masih menyisakan variasi yang besar. Pengaruh variasi ini terhadap batas deteksi akan kita hitung di subbab 3.10.

::: {.inti}
**Inti**

Kita perlu memilih titik yang mewakili populasi sekaligus mengambil cukup bahan dari setiap titik. Jika variasi sampling dan analisis independen, kedua variansinya dapat dijumlahkan. Dengan membandingkan sumbangannya, kita dapat menentukan tahap mana yang paling perlu diperbaiki. Bila variasi sampling jauh lebih besar, kita dapat merencanakan jumlah sampel dengan $n = t^2 s_\text{s}^2/e^2$. Untuk bahan berbutir yang tercampur rata, hubungan $mR^2 = K_\text{s}$ membantu kita memilih massa porsi uji. Dalam model partikel seragam, massa yang diperlukan sebanding dengan pangkat tiga diameter butir.

Sampel yang sudah mewakili populasi tetap perlu disiapkan tanpa kehilangan analit atau masuknya cemaran. Blangko membantu kita menelusuri sumber sinyal di luar sampel, sedangkan standar menghubungkan sinyal dengan kadar.
:::

::: {.kuis}
**Kuis cepat 3.5**

Pada analisis raksa dalam air sungai, blangko metode memberi 0,05 µg/L, sedangkan blangko lapangan memberi 0,32 µg/L. Apa yang dapat kamu simpulkan? Apa yang harus dilakukan?
:::
