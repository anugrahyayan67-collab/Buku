## 3.6 Kalibrasi eksternal dan metode kuadrat terkecil

Alat analisis modern tidak mengukur konsentrasi. Spektrofotometer mengukur absorbansi, AAS mengukur serapan cahaya oleh atom, kromatograf mengukur luas puncak, elektrode mengukur potensial. Yang menghubungkan sinyal-sinyal itu dengan konsentrasi adalah **kalibrasi**: kita mengukur sinyal dari sederet **larutan standar** yang konsentrasinya diketahui, menggambarkan hubungan sinyal–konsentrasi (**kurva kalibrasi**), lalu membaca konsentrasi sampel dari sinyalnya. Karena standar disiapkan terpisah dari sampel, cara ini disebut **kalibrasi eksternal**.

Pada banyak metode, sinyal *y* sebanding dengan konsentrasi *x* dalam rentang tertentu (misalnya hukum Beer pada spektrofotometri), sehingga hubungannya berupa garis lurus

$$y = mx + b$$

dengan kemiringan *m* (kepekaan, subbab 3.10) dan titik potong *b* (sinyal ketika *x* = 0, misalnya absorbansi pereaksi). Titik-titik data tidak akan tepat segaris karena galat acak. Garis mana yang "terbaik"?

### Gagasan kuadrat terkecil

Pada kalibrasi biasa, konsentrasi standar diketahui jauh lebih teliti daripada sinyalnya, sehingga kita menganggap semua galat ada pada *y*. Untuk setiap titik, simpangan tegak antara sinyal terukur dan garis, $d_i = y_i - (mx_i + b)$, disebut **residu**. **Metode kuadrat terkecil** memilih *m* dan *b* yang membuat jumlah kuadrat residu

$$S = \sum_i \left[y_i - (mx_i + b)\right]^2$$

sekecil mungkin. Mengapa kuadrat? Residu positif dan negatif tidak boleh saling meniadakan; kuadrat menghilangkan tanda, dan ia memberi bobot lebih pada simpangan besar. Lebih dari itu, bila galat *y* tersebar normal, garis kuadrat terkecil adalah garis yang paling mungkin menghasilkan data yang teramati, seperti yang ditunjukkan Gauss (lihat kotak *Jejak ilmuwan*).

Dengan mendiferensialkan *S* terhadap *m* dan *b* dan menyamakannya dengan nol (kotak *Pendalaman*), diperoleh

$$m = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2} = \frac{S_{xy}}{S_{xx}} \qquad \text{(3.5)}$$

$$b = \bar{y} - m\bar{x} \qquad \text{(3.6)}$$

Persamaan (3.6) mengatakan bahwa garis terbaik selalu melalui titik pusat data $(\bar{x}, \bar{y})$. Persamaan (3.5) dapat dibaca sebagai rata-rata kemiringan dari titik pusat ke setiap titik data, yang diberi bobot $(x_i - \bar{x})^2$: titik yang jauh dari pusat lebih menentukan kemiringan daripada titik yang dekat.

Seberapa jauh titik-titik tersebar di sekitar garis diukur oleh **simpangan baku regresi** (simpangan baku residu)

$$s_y = \sqrt{\frac{\sum d_i^2}{n - 2}} \qquad \text{(3.7)}$$

Penyebutnya *n* − 2, bukan *n* − 1: dua parameter (*m* dan *b*) dihitung dari data, sehingga dua derajat kebebasan terpakai. Dua titik selalu dapat dihubungkan sempurna oleh sebuah garis; baru titik ketiga yang memberi informasi tentang sebaran.

Dari $s_y$, ketidakpastian kemiringan dan titik potong:

$$s_m = \frac{s_y}{\sqrt{S_{xx}}} \qquad \text{(3.8)}$$

$$s_b = s_y\sqrt{\frac{\sum x_i^2}{n\sum x_i^2 - \left(\sum x_i\right)^2}} \qquad \text{(3.9)}$$

Persamaan (3.8) memperlihatkan cara mendapatkan kemiringan yang teliti: rentangkan standar selebar mungkin (*S*_xx besar).

::: {.dalam}
**Pendalaman: menurunkan rumus kuadrat terkecil**

Turunan *S* terhadap *b* dan *m*:
$$\frac{\partial S}{\partial b} = -2\sum (y_i - mx_i - b) = 0 \qquad \frac{\partial S}{\partial m} = -2\sum x_i(y_i - mx_i - b) = 0$$

Persamaan pertama memberi $\sum y_i = m\sum x_i + nb$, yaitu $\bar{y} = m\bar{x} + b$: persamaan (3.6). Ganti *b* dalam persamaan kedua dengan $\bar{y} - m\bar{x}$:
$$\sum x_i(y_i - \bar{y}) = m\sum x_i(x_i - \bar{x})$$
Karena $\sum \bar{x}(y_i - \bar{y}) = 0$ dan $\sum \bar{x}(x_i - \bar{x}) = 0$, kedua jumlah dapat ditulis dengan $(x_i - \bar{x})$ di depan, dan diperoleh persamaan (3.5). Turunan keduanya positif, jadi titik ini memang minimum.

Satu hal penting: rumus ini menganggap galat hanya pada *y* dan sama besar untuk semua titik. Bila galat *y* bertambah besar seiring *y* (yang sering terjadi pada rentang konsentrasi yang lebar), titik-titik besar perlu diberi bobot lebih kecil: kuadrat terkecil berbobot. Bila galat pada *x* dan *y* sebanding, misalnya membandingkan dua metode, dipakai regresi yang memperhitungkan galat keduanya.
:::

::: {.contoh}
**Contoh 3.8 · Kurva kalibrasi besi–fenantrolin**

Besi(II) membentuk kompleks merah jingga dengan 1,10-fenantrolin yang absorbansinya diukur pada 510 nm. Enam larutan standar memberi data berikut (absorbansi sudah dikoreksi terhadap sel kosong).

| Fe (mg/L) | 0,00 | 1,00 | 2,00 | 3,00 | 4,00 | 5,00 |
|---|---|---|---|---|---|---|
| *A* | 0,004 | 0,201 | 0,397 | 0,603 | 0,792 | 0,998 |

Hitung *m*, *b*, $s_y$, $s_m$, dan $s_b$. Apakah titik potongnya berbeda nyata dari nol?

**Perkiraan.** Dari titik pertama dan terakhir: kemiringan ≈ (0,998 − 0,004)/5 ≈ 0,199 L/mg.

**Penyelesaian.** $\bar{x}$ = 2,500 mg/L; $\bar{y}$ = 0,4992. Dengan tabel bantu:

| *x*ᵢ | *y*ᵢ | *x*ᵢ − *x̄* | *y*ᵢ − *ȳ* | (*x*ᵢ − *x̄*)² | (*x*ᵢ − *x̄*)(*y*ᵢ − *ȳ*) |
|---|---|---|---|---|---|
| 0 | 0,004 | −2,5 | −0,4952 | 6,25 | 1,2379 |
| 1 | 0,201 | −1,5 | −0,2982 | 2,25 | 0,4472 |
| 2 | 0,397 | −0,5 | −0,1022 | 0,25 | 0,0511 |
| 3 | 0,603 | 0,5 | 0,1038 | 0,25 | 0,0519 |
| 4 | 0,792 | 1,5 | 0,2928 | 2,25 | 0,4392 |
| 5 | 0,998 | 2,5 | 0,4988 | 6,25 | 1,2471 |
| Jumlah | | | | 17,50 | 3,4745 |

$$m = \frac{3{,}4745}{17{,}50} = 0{,}198\,54\ \text{L/mg} \qquad b = 0{,}4992 - 0{,}198\,54 \times 2{,}500 = 0{,}0028$$

Residu: +0,0012; −0,0004; −0,0029; +0,0046; −0,0050; +0,0025. Jumlah kuadratnya 6,17 × 10⁻⁵, sehingga
$$s_y = \sqrt{\frac{6{,}17 \times 10^{-5}}{4}} = 0{,}0039 \qquad s_m = \frac{0{,}0039}{\sqrt{17{,}50}} = 0{,}000\,94 \qquad s_b = 0{,}0039\sqrt{\frac{55}{6 \times 55 - 15^2}} = 0{,}0028$$

Garis kalibrasi: $A = (0{,}1985 \pm 0{,}0009)\,c + (0{,}0028 \pm 0{,}0028)$, dengan ketidakpastian berupa simpangan baku.

Titik potong dibandingkan dengan nol: $t = 0{,}0028/0{,}0028 = 1{,}0$, jauh di bawah $t_\text{kritis}$ = 2,776 (ν = 4). Titik potong tidak berbeda nyata dari nol.

**Memahami hasil.** Residu tersebar acak di sekitar nol, berganti tanda tanpa pola, dan semuanya lebih kecil daripada 2$s_y$: tidak ada tanda kelengkungan atau pencilan (Gambar 3.4). Kemiringan diketahui sampai sekitar 0,5 % relatif. Walaupun titik potongnya tidak berbeda nyata dari nol, kita tetap memakai garis lengkap dengan *b*; memaksa garis melalui nol hanya dibenarkan bila ada alasan fisika yang kuat dan blangkonya benar-benar nol.
:::

![Gambar 3.4 Kurva kalibrasi besi–fenantrolin dari Contoh 3.8 (atas) dan residunya (bawah). Residu yang tersebar acak dan kecil adalah tanda model garis lurus memadai. Garis putus-putus di panel bawah menandai ±2$s_y$.](fig/kalibrasi.png)

### Koefisien korelasi bukan bukti kelurusan

Program pengolah data hampir selalu menampilkan **koefisien korelasi** *r* atau **koefisien determinasi** *R*² untuk garis kalibrasi. Nilai *r* yang dekat 1 berarti titik-titik dekat dengan *suatu* garis lurus. Namun ia bukan ukuran yang baik untuk menilai kalibrasi. Data pada Contoh 3.8 memberi *r* = 0,999 96. Kurva yang jelas melengkung pun dapat memberi *r* = 0,995 atau lebih, karena *r* terutama dipengaruhi rentang *x* yang lebar. Sebaliknya, *r* tidak mengatakan apa pun tentang ketelitian konsentrasi yang akan dibaca dari kurva.

Cara yang benar untuk menilai kurva kalibrasi adalah **melihat residunya**. Residu yang membentuk pola lengkung (negatif di tengah, positif di kedua ujung, atau sebaliknya) menandakan model garis lurus tidak cocok. Residu yang makin lebar ke arah konsentrasi tinggi menandakan galat tidak seragam. Satu residu yang jauh lebih besar daripada yang lain menandakan pencilan.

::: {.awas}
**Awas: empat data, satu persamaan garis**

Pada tahun 1973, ahli statistik F. J. Anscombe membuat empat himpunan data yang mempunyai rerata, variansi, garis regresi, dan koefisien korelasi yang praktis sama, padahal bila digambar bentuknya sangat berbeda: satu tersebar acak di sekitar garis, satu melengkung jelas, satu lurus sempurna dengan satu pencilan, dan satu berupa kumpulan titik pada satu nilai *x* ditambah satu titik jauh. Pelajarannya sederhana: **gambar dulu datamu**. Jangan menerima persamaan garis dan *r* dari perangkat lunak tanpa melihat grafiknya dan grafik residunya.
:::

::: {.ilmuwan}
**Jejak ilmuwan · Gauss, Legendre, dan planet yang hilang, 1801**

Pada 1 Januari 1801, astronom Giuseppe Piazzi di Palermo menemukan sebuah benda langit kecil yang bergerak di antara bintang-bintang. Ia mengamatinya selama beberapa minggu sebelum benda itu menghilang di dekat cahaya Matahari. Benda yang kelak dinamai Ceres itu hanya teramati pada busur yang sangat pendek, dan para astronom tidak tahu harus mencari ke mana ketika ia muncul kembali.

Carl Friedrich Gauss, saat itu berusia 24 tahun, menghitung orbitnya dari pengamatan yang sedikit dan tidak teliti itu. Pada akhir Desember 1801, Franz Xaver von Zach menemukan Ceres kembali sangat dekat dengan posisi yang diramalkan Gauss. Gauss belakangan menyatakan bahwa ia memakai metode yang meminimalkan jumlah kuadrat selisih antara pengamatan dan perhitungan, dan bahwa ia sudah memakainya sejak 1795.

Namun yang pertama kali **menerbitkan** metode kuadrat terkecil adalah Adrien-Marie Legendre, pada 1805, dalam lampiran karyanya tentang orbit komet. Ia menyajikannya sebagai cara yang praktis dan adil untuk menyelesaikan persamaan yang jumlahnya lebih banyak daripada yang tidak diketahui. Gauss menerbitkannya pada 1809 dalam *Theoria Motus*, dengan sesuatu yang tidak ada pada Legendre: pembenaran dari teori peluang. Bila galat pengamatan tersebar menurut kurva lonceng, yang kini kita sebut sebaran normal atau Gauss, garis kuadrat terkecil adalah garis yang paling mungkin. Perselisihan tentang siapa yang lebih dulu tidak pernah selesai.

*Pelajaran untuk kita:* metode yang kita pakai setiap kali membuat kurva kalibrasi lahir dari masalah yang sama dengan masalah analis: menarik kesimpulan terbaik dari data yang terbatas dan bergalat. Legendre memberi resepnya, Gauss memberi alasannya. Menguasai keduanya, cara dan alasan, membuat kita tahu kapan resep itu boleh dipakai dan kapan tidak.
:::

::: {.kuis}
**Kuis cepat 3.6**

Tiga standar memberi titik (1,0; 2,1), (2,0; 3,9), (3,0; 6,0). Hitung *m* dan *b* dengan persamaan (3.5) dan (3.6).
:::

## 3.7 Ketidakpastian hasil dari kurva kalibrasi

Setelah garis kalibrasi diperoleh, konsentrasi sampel dihitung dari sinyalnya dengan membalik persamaan garis:

$$x = \frac{\bar{y}_\text{s} - b}{m}$$

dengan $\bar{y}_\text{s}$ rerata *k* kali pengukuran sinyal sampel. Ketidakpastian *x* berasal dari tiga sumber: sinyal sampel itu sendiri, kemiringan, dan titik potong garis. Kemiringan dan titik potong tidak bebas satu sama lain (bila kemiringan sedikit lebih curam, titik potong sedikit lebih rendah, karena garis harus tetap melalui titik pusat), sehingga rambatan galatnya perlu dihitung dengan cermat. Hasilnya

$$s_x = \frac{s_y}{\lvert m\rvert}\sqrt{\frac{1}{k} + \frac{1}{n} + \frac{(\bar{y}_\text{s} - \bar{y})^2}{m^2 S_{xx}}} \qquad \text{(3.10)}$$

dengan *n* jumlah titik kalibrasi dan $\bar{y}$ rerata sinyal standar. Selang kepercayaan konsentrasi adalah $x \pm t s_x$, dengan *t* untuk ν = *n* − 2.

Tiga suku di bawah akar memberi tahu cara merancang kalibrasi yang baik:

- **1/*k***: mengukur sampel berulang kali mengurangi suku pertama, yang biasanya terbesar.
- **1/*n***: lebih banyak standar mengurangi suku kedua.
- **Suku ketiga**: nol bila sinyal sampel tepat di pusat kurva kalibrasi, dan membesar ketika sampel jauh dari pusat. Ketidakpastian paling kecil di tengah kurva dan membesar ke kedua ujung, membentuk "pita kepercayaan" berbentuk dua hiperbola (Gambar 3.5). Karena itu standar harus disiapkan sedemikian rupa sehingga sampel jatuh di tengah rentangnya, dan **ekstrapolasi** di luar rentang standar tidak dapat dibenarkan.

::: {.contoh}
**Contoh 3.9 · Konsentrasi besi dalam air sumur**

Sampel air sumur yang diperlakukan sama dengan standar Contoh 3.8 diukur tiga kali: *A* = 0,452; 0,447; 0,455. Hitung konsentrasi besi dan selang kepercayaan 95 %-nya. Bandingkan dengan ketidakpastian bila sampel hanya diukur sekali.

**Perkiraan.** Ketiga serapan berkumpul dekat 0,45. Dengan kemiringan sekitar 0,2 per mg/L, besinya kira-kira 0,45/0,2 ≈ 2,2 mg/L, dekat tengah deret standar. Sampel di tengah kurva memberi ketidakpastian paling kecil, dan tiga ulangan seharusnya menyusutkan ketidakpastian itu dibanding satu pengukuran.

**Penyelesaian.** $\bar{y}_\text{s}$ = 0,4513.
$$x = \frac{0{,}4513 - 0{,}0028}{0{,}198\,54} = 2{,}259\ \text{mg/L}$$

Dengan persamaan (3.10), *k* = 3, *n* = 6, $\bar{y}$ = 0,4992, *S*_xx = 17,50:
$$s_x = \frac{0{,}003\,93}{0{,}198\,54}\sqrt{\frac{1}{3} + \frac{1}{6} + \frac{(0{,}4513 - 0{,}4992)^2}{0{,}198\,54^2 \times 17{,}50}} = 0{,}0198 \times \sqrt{0{,}5000 + 0{,}0033} = 0{,}0140\ \text{mg/L}$$

Untuk ν = 4, *t* = 2,776: selang kepercayaan $\pm 2{,}776 \times 0{,}0140 = \pm 0{,}039$ mg/L.

Hasil: **Fe = 2,26 ± 0,04 mg/L** (95 %).

Bila sampel hanya diukur sekali (*k* = 1), $s_x$ = 0,0214 mg/L, sekitar 50 % lebih besar.

**Memahami hasil.** Sampel jatuh dekat pusat kurva, sehingga suku ketiga hanya 0,0033, sangat kecil dibandingkan 1/*k* + 1/*n* = 0,500. Ketidakpastian didominasi oleh sinyal sampel dan oleh jumlah standar. Seandainya sampel memberi *A* = 0,95, di dekat ujung atas, $s_x$ akan menjadi 0,0176 mg/L, sekitar 25 % lebih besar. Perhatikan pula bahwa selang ini hanya memuat galat acak kalibrasi dan pengukuran. Galat dari pengenceran sampel, kemurnian bahan standar, dan efek matriks harus ditambahkan secara terpisah (subbab 2.6).
:::

![Gambar 3.5 Pita kepercayaan 95 % garis kalibrasi Contoh 3.8 (diperbesar 20 kali agar terlihat) dan ketidakpastian $s_x$ konsentrasi yang dibaca dari kurva sebagai fungsi sinyal sampel (*k* = 3). Ketidakpastian paling kecil di pusat data $(\bar{x}, \bar{y})$ dan membesar ke kedua ujung, apalagi di luar rentang standar.](fig/pita.png)

::: {.kuis}
**Kuis cepat 3.7**

Dalam persamaan (3.10), suku mana yang tidak dapat diperkecil dengan menambah ulangan pengukuran sampel? Bagaimana cara memperkecilnya?
:::

## 3.8 Adisi standar

Kalibrasi eksternal menganggap bahwa satu mikrogram analit memberi sinyal yang sama, baik dalam larutan standar maupun dalam sampel. Anggapan ini sering tidak berlaku. Komponen lain dalam sampel, yaitu **matriks**, dapat memperbesar atau memperkecil sinyal analit tanpa menghasilkan sinyal sendiri. Garam berkadar tinggi mengubah kekentalan larutan dan efisiensi pengabutan pada AAS nyala; fosfat mengikat kalsium menjadi senyawa yang sukar teratomisasi; protein dalam serum mengubah respons elektrode; komponen sampel yang terelusi bersama analit menekan ionisasi pada spektrometri massa. Gejala ini disebut **efek matriks**: kemiringan kurva kalibrasi dalam sampel berbeda dengan kemiringan dalam larutan standar.

Bila efek matriks ada, kalibrasi eksternal memberi hasil yang bias, dan biasnya tidak terlihat dari kurva kalibrasi yang sebagus apa pun. Ada dua jalan keluar. Pertama, buat standar dalam matriks yang sama dengan sampel (*matrix matching*), misalnya standar dalam air laut buatan untuk sampel air laut. Ini hanya mungkin bila matriksnya diketahui dan dapat ditiru. Kedua, kalibrasi **di dalam sampel itu sendiri**. Itulah gagasan **adisi standar**: sejumlah analit yang diketahui ditambahkan ke porsi-porsi sampel, sehingga analit yang ditambahkan mengalami efek matriks yang sama persis dengan analit asli.

### Adisi standar ganda

Cara yang paling umum: beberapa porsi sampel yang sama volumenya dimasukkan ke labu takar, ke masing-masing ditambahkan volume larutan standar yang berbeda (termasuk nol), lalu semuanya diencerkan sampai tanda. Konsentrasi analit asli dalam setiap labu sama; yang berbeda hanya konsentrasi tambahan. Sinyal dialurkan terhadap konsentrasi tambahan $x_\text{tambah}$:

$$y = m\,(x_\text{tambah} + x_\text{labu}) = m x_\text{tambah} + b$$

dengan $x_\text{labu}$ konsentrasi analit asli dalam labu. Titik potong garis dengan sumbu-*x* terjadi ketika $x_\text{tambah} = -x_\text{labu}$, sehingga

$$x_\text{labu} = \frac{b}{m} \qquad \text{(3.11)}$$

Secara grafis, garis diekstrapolasikan ke kiri sampai memotong sumbu-*x*; jarak titik potong itu dari nol adalah konsentrasi analit asli dalam labu (Gambar 3.6). Ketidakpastiannya

$$s_{x_\text{E}} = \frac{s_y}{\lvert m\rvert}\sqrt{\frac{1}{n} + \frac{\bar{y}^2}{m^2 S_{xx}}} \qquad \text{(3.12)}$$

yang merupakan persamaan (3.10) dengan $\bar{y}_\text{s}$ = 0 dan tanpa suku 1/*k* (tidak ada pengukuran sampel yang terpisah). Karena titik yang dicari berada di luar rentang data, ketidakpastian adisi standar umumnya lebih besar daripada kalibrasi eksternal dengan jumlah titik yang sama. Itulah harga yang dibayar untuk bebas dari efek matriks.

::: {.contoh}
**Contoh 3.10 · Tembaga dalam limbah industri yang kaya garam**

Sampel limbah cair dari industri pelapisan logam dianalisis dengan AAS nyala. Ke lima labu takar 25,00 mL masing-masing dimasukkan 10,00 mL sampel, lalu 0; 1,00; 2,00; 3,00; dan 4,00 mL larutan standar Cu 10,0 mg/L, dan semuanya diencerkan sampai tanda. Absorbansinya 0,218; 0,316; 0,415; 0,509; 0,611. (a) Hitung kadar Cu dalam sampel limbah beserta selang kepercayaan 95 %. (b) Kurva kalibrasi eksternal dalam air suling mempunyai kemiringan 0,2950 L/mg. Berapa hasil yang akan diperoleh dengan kalibrasi eksternal, dan apa artinya?

**Perkiraan.** Tambahan 0,4 mg/L Cu (1 mL standar dalam 25 mL) menaikkan absorbansi sekitar 0,098. Absorbansi tanpa tambahan 0,218 setara dengan 0,218/0,098 × 0,4 ≈ 0,89 mg/L dalam labu.

**Penyelesaian.** (a) Konsentrasi tambahan dalam labu: $x_\text{tambah} = V_\text{std} \times 10{,}0/25{,}00$ = 0; 0,40; 0,80; 1,20; 1,60 mg/L. Kuadrat terkecil memberi *m* = 0,2448 L/mg, *b* = 0,2180, $s_y$ = 0,0019. Dengan persamaan (3.11):
$$x_\text{labu} = \frac{0{,}2180}{0{,}2448} = 0{,}891\ \text{mg/L}$$
Dengan persamaan (3.12), *n* = 5, $\bar{y}$ = 0,4138, *S*_xx = 1,600: $s_{x_\text{E}}$ = 0,0109 mg/L. Untuk ν = 3, *t* = 3,182: ±0,035 mg/L.

Sampel diencerkan 25,00/10,00 = 2,5 kali, jadi kadar dalam limbah
$$c_\text{Cu} = 2{,}5 \times (0{,}891 \pm 0{,}035) = 2{,}23 \pm 0{,}09\ \text{mg/L}$$

(b) Dengan kalibrasi eksternal, absorbansi sampel tanpa tambahan 0,218 dibaca sebagai 0,218/0,2950 = 0,739 mg/L dalam labu, atau 1,85 mg/L dalam limbah: **17 % terlalu rendah**.

**Memahami hasil.** Kemiringan dalam sampel (0,2448) lebih kecil daripada dalam air suling (0,2950): kadar garam yang tinggi menekan sinyal tembaga. Kalibrasi eksternal tidak dapat mengetahui hal ini, dan hasilnya bias tanpa tanda apa pun. Perbandingan kedua kemiringan sekaligus menjadi uji efek matriks: bila kemiringan adisi standar tidak berbeda nyata dari kemiringan kalibrasi eksternal, kalibrasi eksternal yang lebih murah boleh dipakai untuk sampel sejenis.
:::

![Gambar 3.6 Adisi standar pada Contoh 3.10. Garis adisi standar (biru) diekstrapolasikan ke kiri dan memotong sumbu-*x* pada −0,891 mg/L, yaitu konsentrasi Cu asli dalam labu. Garis kalibrasi eksternal dalam air suling (jingga putus-putus) lebih curam; membaca sinyal sampel dari garis itu memberi hasil yang terlalu rendah.](fig/adisi.png)

### Adisi standar tunggal

Bila waktu atau sampel terbatas, cukup satu tambahan. Misalkan sinyal sampel tanpa tambahan $I_\text{X}$ dan dengan tambahan $I_\text{S+X}$, keduanya diencerkan sampai volume akhir yang sama, sehingga konsentrasi analit asli dalam kedua labu sama, $[\text{X}]_\text{f}$, dan konsentrasi tambahan $[\text{S}]_\text{f}$. Karena sinyal sebanding dengan konsentrasi:

$$\frac{I_\text{X}}{I_\text{S+X}} = \frac{[\text{X}]_\text{f}}{[\text{X}]_\text{f} + [\text{S}]_\text{f}} \quad\Longrightarrow\quad [\text{X}]_\text{f} = \frac{I_\text{X}\,[\text{S}]_\text{f}}{I_\text{S+X} - I_\text{X}} \qquad \text{(3.13)}$$

Dengan data Contoh 3.10, memakai labu tanpa tambahan dan labu dengan 2,00 mL standar ($[\text{S}]_\text{f}$ = 0,800 mg/L): $[\text{X}]_\text{f} = 0{,}218 \times 0{,}800/(0{,}415 - 0{,}218) = 0{,}885$ mg/L, atau 2,21 mg/L dalam limbah. Hasilnya mendekati adisi ganda, tetapi tanpa pemeriksaan kelurusan apa pun. Adisi tunggal menganggap respons lurus dan melalui nol pada konsentrasi nol (setelah blangko dikurangkan); adisi ganda memperlihatkan apakah anggapan itu benar.

::: {.kuis}
**Kuis cepat 3.8**

Mengapa adisi standar tidak dapat mengoreksi galat yang disebabkan oleh zat pengganggu yang memberi sinyal sendiri, misalnya zat lain yang juga menyerap cahaya pada panjang gelombang yang sama?
:::

## 3.9 Standar internal

Pada beberapa teknik, sinyal berubah dari pengukuran ke pengukuran karena hal-hal yang sulit dikendalikan: volume yang disuntikkan ke kromatograf gas tidak persis sama (suntikan manual 1 µL dapat bervariasi beberapa persen), laju aspirasi nebulizer berubah, suhu plasma bergeser, sebagian sampel hilang ketika diekstraksi. Galat-galat ini mempengaruhi semua komponen dalam satu suntikan atau satu larutan dengan cara yang sama.

**Standar internal** memanfaatkan sifat itu. Sejumlah tetap senyawa lain, S, yang tidak ada dalam sampel dan berperilaku mirip analit X, ditambahkan ke setiap standar dan setiap sampel. Yang diukur bukan sinyal analit saja, melainkan **perbandingan** sinyal analit terhadap sinyal standar internal. Bila volume suntikan 5 % terlalu kecil, kedua sinyal turun 5 %, dan perbandingannya tetap. Gambar 3.7 memperlihatkannya.

Respons relatif analit terhadap standar internal dinyatakan dengan **faktor respons** *F*:

$$\frac{A_\text{X}}{[\text{X}]} = F\,\frac{A_\text{S}}{[\text{S}]} \qquad \text{(3.14)}$$

dengan *A* sinyal (misalnya luas puncak). *F* ditentukan dari campuran yang konsentrasi X dan S-nya diketahui, lalu dipakai untuk sampel yang mengandung S dengan konsentrasi yang diketahui. Bila rentang konsentrasinya lebar, yang dibuat adalah kurva kalibrasi perbandingan sinyal $A_\text{X}/A_\text{S}$ terhadap perbandingan konsentrasi.

![Gambar 3.7 Prinsip standar internal pada kromatografi gas. Dua suntikan larutan yang sama, dengan volume yang berbeda 20 %: luas setiap puncak berubah, tetapi perbandingan luas puncak etanol (X) terhadap 1-propanol (S) tetap.](fig/standar-internal.png)

::: {.contoh}
**Contoh 3.11 · Etanol dalam pembersih tangan**

Kadar etanol dalam gel pembersih tangan ditentukan dengan kromatografi gas memakai 1-propanol sebagai standar internal. (a) Campuran standar yang mengandung 5,00 % v/v etanol dan 2,00 % v/v 1-propanol memberi luas puncak 41 250 (etanol) dan 18 910 (1-propanol). (b) Sebanyak 1,00 mL sampel dicampur dengan 1-propanol lalu diencerkan sampai 10,00 mL sehingga kadar 1-propanol dalam larutan ukur 2,00 % v/v; luas puncaknya 58 900 (etanol) dan 19 475 (1-propanol). Hitung kadar etanol dalam pembersih tangan.

**Perkiraan.** Jika volume injeksi berubah, luas kedua puncak ikut berubah. Rasio keduanya lebih stabil selama respons masing-masing tetap sebanding dengan jumlah yang masuk.

**Penyelesaian.** (a) Dari persamaan (3.14):
$$F = \frac{A_\text{X}/[\text{X}]}{A_\text{S}/[\text{S}]} = \frac{41\,250/5{,}00}{18\,910/2{,}00} = \frac{8250}{9455} = 0{,}8726$$

(b) Dalam larutan ukur:
$$[\text{X}] = \frac{A_\text{X}}{A_\text{S}} \times \frac{[\text{S}]}{F} = \frac{58\,900}{19\,475} \times \frac{2{,}00}{0{,}8726} = 6{,}93\,\%\ \text{v/v}$$

Sampel diencerkan 10 kali, jadi kadar etanol dalam pembersih tangan **69,3 % v/v**.

**Memahami hasil.** Kadar ini wajar untuk pembersih tangan berbasis alkohol, yang umumnya mengandung 60–80 % etanol. Perhatikan bahwa kita tidak perlu tahu volume yang disuntikkan, dan luas mutlak setiap puncak tidak dipakai; hanya perbandingannya. Itulah keuntungan standar internal. Syaratnya: 1-propanol harus tidak ada dalam sampel, puncaknya terpisah baik dari puncak etanol dan komponen lain, dan ia ditambahkan dengan sangat teliti, karena galat pada [S] langsung menjadi galat hasil.
:::

### Memilih standar internal

Standar internal yang baik mempunyai sifat kimia dan fisika semirip mungkin dengan analit, sehingga ia mengalami perlakuan yang sama, tetapi sinyalnya dapat dibedakan. Pada kromatografi, dipakai homolog atau isomer analit yang tidak ada dalam sampel. Pada ICP, dipakai unsur yang tidak ada dalam sampel dan energi ionisasinya mirip (misalnya Y, In, atau Rh). Pilihan terbaik pada spektrometri massa adalah **analit yang dilabel isotop** (misalnya analit dengan beberapa atom H diganti deuterium atau ¹²C diganti ¹³C): sifat kimianya praktis identik, tetapi massanya berbeda. Bila standar internal ditambahkan pada awal prosedur, sebelum ekstraksi dan pemurnian, ia juga mengoreksi kehilangan analit selama penyiapan sampel. Teknik ini, pengenceran isotop, adalah salah satu cara pengukuran paling akurat dalam kimia analitik.

::: {.strategi}
**Strategi: memilih cara kalibrasi**

| Keadaan | Cara kalibrasi |
|---|---|
| Matriks sederhana atau dapat ditiru; banyak sampel sejenis | kalibrasi eksternal (standar dalam matriks yang sama bila perlu) |
| Matriks rumit, berbeda dari sampel ke sampel, atau tidak diketahui; efek matriks terbukti | adisi standar |
| Sinyal berubah karena volume suntikan, aspirasi, atau kehilangan selama penyiapan | standar internal |
| Efek matriks dan sinyal yang tidak stabil sekaligus | standar internal yang dilabel isotop, atau adisi standar dengan standar internal |

Cara untuk memeriksa: bandingkan kemiringan kalibrasi eksternal dengan kemiringan adisi standar pada beberapa sampel yang mewakili. Bila tidak berbeda nyata, efek matriks dapat diabaikan untuk sampel sejenis.
:::

::: {.kuis}
**Kuis cepat 3.9**

Pada Contoh 3.11, analis lupa menambahkan 1-propanol ke satu sampel sehingga kadarnya dalam larutan ukur hanya 1,90 % v/v, tetapi ia tetap memakai 2,00 % dalam perhitungan. Berapa persen galat hasilnya, dan ke arah mana?
:::
