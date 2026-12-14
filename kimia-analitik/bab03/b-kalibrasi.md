## 3.6 Kalibrasi eksternal dan metode kuadrat terkecil

Larutan besi yang telah direaksikan dengan fenantrolin memberi absorbansi 0,45. Untuk memberi arti pada angka ini, kita dapat membandingkan warna larutan itu dengan warna sederet larutan besi yang konsentrasinya diketahui. Jika larutan 2 mg/L memberi absorbansi sekitar 0,40 dan larutan 3 mg/L sekitar 0,60, kita sudah punya alasan untuk menduga kadar sampel sedikit di atas 2 mg/L.

Ketika kita memetakan konsentrasi standar pada sumbu mendatar dan sinyal pada sumbu tegak, kita memperoleh **kurva kalibrasi**. Standar dalam contoh ini disiapkan terpisah dari sampel. Cara ini disebut **kalibrasi eksternal**. Prinsip yang sama digunakan untuk menghubungkan kadar dengan luas puncak kromatogram atau dengan sinyal lain yang sesuai.

Jika setiap kenaikan konsentrasi yang sama menghasilkan kenaikan sinyal yang hampir sama, kita dapat memakai model garis lurus dalam rentang tersebut. Dengan *x* sebagai konsentrasi dan *y* sebagai sinyal yang diperkirakan, modelnya adalah

$$y = mx + b$$

Kemiringan *m* menyatakan perubahan sinyal untuk setiap kenaikan satu satuan konsentrasi. Karena absorbansi tak berdimensi, kemiringan pada contoh besi bersatuan 1/(mg/L), atau L/mg. Intersep *b* menyatakan sinyal yang diperkirakan saat *x* = 0. Sebagian warna, misalnya, mungkin berasal dari pereaksi.

### Gagasan kuadrat terkecil

Misalkan garis yang kita coba meramalkan absorbansi 0,400, sedangkan pembacaan alat 0,397. Titik pengamatan berada 0,003 di bawah garis. Selisih bertanda ini disebut **residu**, $d_i=y_i-(mx_i+b)$. Kita mengukur jaraknya secara vertikal karena ketidakpastian konsentrasi standar dianggap kecil dibandingkan dengan ketidakpastian sinyal setelah keduanya dinyatakan pada skala yang sama.

Jika kita menjumlahkan residu begitu saja, selisih +0,003 dan −0,003 akan saling menghapus. Padahal kedua titik sama-sama meleset. **Metode kuadrat terkecil** mengukur keseluruhan penyimpangan melalui jumlah kuadrat residu

$$S = \sum_i \left[y_i - (mx_i + b)\right]^2$$

dan memilih kemiringan serta intersep yang membuat *S* sekecil mungkin. Residu dua kali lebih besar memberi sumbangan empat kali lipat pada *S*. Dalam regresi tanpa pembobotan di sini, galat sinyal dianggap independen, berpusat di nol, dan mempunyai variansi yang sama di seluruh rentang. Bila galat itu juga normal, pilihan ini memaksimumkan kemungkinan memperoleh data yang diamati menurut model tersebut.

Dengan mendiferensialkan *S* terhadap *m* dan *b* dan menyamakannya dengan nol (kotak *Pendalaman*), diperoleh

$$m = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2} = \frac{S_{xy}}{S_{xx}} \qquad \text{(3.5)}$$

$$b = \bar{y} - m\bar{x} \qquad \text{(3.6)}$$

Persamaan (3.6) mengatakan bahwa garis terbaik selalu melalui titik pusat data $(\bar{x}, \bar{y})$. Persamaan (3.5) dapat dibaca sebagai rata-rata kemiringan dari titik pusat ke setiap titik data, yang diberi bobot $(x_i - \bar{x})^2$: titik yang jauh dari pusat lebih menentukan kemiringan daripada titik yang dekat.

Seberapa jauh titik-titik tersebar di sekitar garis diukur oleh **simpangan baku regresi** (simpangan baku residu)

$$s_y = \sqrt{\frac{\sum d_i^2}{n - 2}} \qquad \text{(3.7)}$$

Untuk dua standar berkonsentrasi berbeda, kita selalu dapat menarik satu garis tepat melalui keduanya. Kedua residunya otomatis nol, walaupun pembacaan alat mengandung galat. Kita baru memperoleh informasi tentang sebaran setelah menambahkan titik lain. Karena kita menaksir dua parameter dari *n* pengamatan, tersisa *n* − 2 derajat kebebasan.

Nilai $s_y$ mempunyai satuan sinyal. Untuk mengetahui seberapa baik kita telah menentukan kemiringan dan intersep, kita juga perlu melihat letak titik standar pada sumbu konsentrasi. Simpangan baku kedua parameter tersebut ditaksir dengan

$$s_m = \frac{s_y}{\sqrt{S_{xx}}} \qquad \text{(3.8)}$$

$$s_b = s_y\sqrt{\frac{\sum x_i^2}{n\sum x_i^2 - \left(\sum x_i\right)^2}} \qquad \text{(3.9)}$$

Pada persamaan (3.8), $S_{xx}$ bertambah ketika konsentrasi standar tersebar lebih jauh dari pusatnya. Dengan $s_y$ yang sama, kemiringan menjadi lebih pasti. Pilih rentang yang mencakup sampel dan masih memenuhi model linear. Menambah standar pada daerah yang mulai melengkung justru dapat menggeser garis.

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

**Perkiraan.** Dari standar pertama hingga terakhir, absorbansi bertambah hampir satu satuan, dari 0,004 menjadi 0,998, untuk kenaikan konsentrasi 5 mg/L. Jadi, setiap kenaikan 1 mg/L diperkirakan menambah absorbansi sekitar 0,20. Kemiringan garis yang dihitung dari semua titik seharusnya dekat dengan 0,20 L/mg.

**Penyelesaian.** Jumlah enam konsentrasi adalah 15,00 mg/L dan jumlah absorbansinya 2,995. Setelah masing-masing dibagi enam, kita memperoleh $\bar{x}=2{,}500$ mg/L dan $\bar{y}\approx0{,}4992$.

Ikuti baris pertama tabel. Konsentrasi nol berada 2,5 mg/L di bawah rerata, sehingga simpangannya −2,5. Absorbansinya juga di bawah rerata. Hasil kali kedua simpangan itu positif. Kita jumlahkan kolom terakhir untuk memperoleh $S_{xy}$ dan kolom di sebelah kirinya untuk memperoleh $S_{xx}$. Angka pada tabel dibulatkan untuk dibaca, sedangkan perhitungan memakai nilai sebelum pembulatan.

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

Sebagai pemeriksaan, masukkan 4,00 mg/L ke persamaan garis. Absorbansi yang diperkirakan sekitar 0,7970. Pengamatan 0,792 memberi residu −0,0050. Dengan urutan konsentrasi seperti pada tabel, keenam residunya ialah +0,0012, −0,0004, −0,0029, +0,0046, −0,0050, dan +0,0025. Jumlah kuadrat residu sebelum pembulatan sekitar 6,17 × 10⁻⁵. Untuk persamaan (3.9), jumlah konsentrasi adalah 15 dan jumlah kuadratnya 55 bila dinyatakan dalam satuan tabel.
$$s_y=\sqrt{\frac{6{,}17\times10^{-5}}{6-2}}\approx0{,}00393$$

$$s_m=\frac{0{,}00393}{\sqrt{17{,}50}}\approx0{,}00094\ \text{L/mg}$$

$$s_b=0{,}00393\sqrt{\frac{55}{6\times55-15^2}}\approx0{,}00284$$

Garis kalibrasi: $A = (0{,}1985 \pm 0{,}0009)\,c + (0{,}0028 \pm 0{,}0028)$, dengan ketidakpastian berupa simpangan baku.

Untuk menguji apakah intersep berbeda dari nol, ukur jaraknya dari nol dalam satuan simpangan bakunya. Kita memperoleh $t=|b|/s_b\approx0{,}99$. Pada uji dua sisi dengan taraf 5 % dan empat derajat kebebasan, nilai kritisnya 2,776. Data ini belum memberi bukti cukup bahwa intersep berbeda dari nol.

**Memahami hasil.** Kemiringan 0,1985 L/mg sesuai dengan perkiraan awal 0,20 L/mg. Simpangan baku relatif kemiringannya sekitar 0,5 %. Pada panel bawah Gambar 3.4, titik dengan residu paling negatif berada pada 4 mg/L, sesuai dengan pemeriksaan kita. Keenam residu masih berada di antara garis ±2$s_y$ dan tidak memperlihatkan lengkungan yang jelas.

Kita tetap mempertahankan intersep. Bila garis dipaksa melalui titik asal, kemiringannya ikut berubah. Keputusan untuk menetapkan *b* = 0 memerlukan alasan kimia dan bukti dari pengukuran blangko.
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

Saat menyusun kalibrasi, kita mengetahui konsentrasi standar lalu mengukur sinyalnya. Sekarang kita menempuh arah sebaliknya. Dari rerata *k* pembacaan sampel, $\bar{y}_\mathrm{s}$, kita kurangi sinyal latar yang diwakili intersep. Sisanya kita bagi dengan perubahan sinyal per satuan konsentrasi. Untuk absorbansi dan kemiringan dalam L/mg, hasil pembagian ini bersatuan mg/L.

$$x = \frac{\bar{y}_\text{s} - b}{m}$$

Andaikan kita mengukur larutan yang sama berulang kali sampai rerata sinyalnya sangat teliti. Garis kalibrasi masih dapat sedikit bergeser atau berputar jika kita menyiapkan deret standar baru. Kemiringan dan intersep juga saling berkaitan karena garis harus melalui pusat data.

Persamaan berikut menaksir simpangan baku konsentrasi dengan memperhitungkan hubungan itu. Kita memakai model linear di subbab 3.6, menganggap pengukuran sampel independen dari kalibrasi, serta menganggap variansi sinyal sampel sama dengan variansi sinyal standar. Pendekatan ini cocok bila kemiringan terukur cukup pasti dan jauh dari nol.

$$s_x = \frac{s_y}{\lvert m\rvert}\sqrt{\frac{1}{k} + \frac{1}{n} + \frac{(\bar{y}_\text{s} - \bar{y})^2}{m^2 S_{xx}}} \qquad \text{(3.10)}$$

Di sini *n* menyatakan banyaknya pengamatan kalibrasi dan $\bar{y}$ rerata sinyal standar. Faktor $s_y/|m|$ mengubah sebaran sinyal menjadi sebaran konsentrasi. Semua suku di bawah akar tak berdimensi. Untuk galat normal, selang kepercayaan pendekatan ialah $x\pm t s_x$. Kita menggunakan *n* − 2 derajat kebebasan karena $s_y$ ditaksir dari garis kalibrasi.

Tiga suku di bawah akar memberi tahu cara merancang kalibrasi yang baik:

- **1/*k***: mengukur sampel berulang kali mengurangi suku pertama, yang biasanya terbesar.
- **1/*n***: lebih banyak standar mengurangi suku kedua.
- **Suku ketiga** mengukur pengaruh jarak sinyal sampel dari pusat data. Tepat di pusat, suku ini nol. Di kedua ujung, perubahan kecil pada kemiringan lebih terasa pengaruhnya. Jika sinyal sampel berada di luar rentang yang sudah diuji, sesuaikan pengenceran atau buat kalibrasi baru yang sesuai.

::: {.contoh}
**Contoh 3.9 · Konsentrasi besi dalam air sumur**

Sampel air sumur yang diperlakukan sama dengan standar Contoh 3.8 diukur tiga kali: *A* = 0,452; 0,447; 0,455. Hitung konsentrasi besi dan selang kepercayaan 95 %-nya. Bandingkan dengan ketidakpastian bila sampel hanya diukur sekali.

**Perkiraan.** Ketiga serapan berkumpul dekat 0,45. Dengan kemiringan sekitar 0,2 per mg/L, besinya kira-kira 0,45/0,2 ≈ 2,2 mg/L, dekat tengah deret standar. Sampel di tengah kurva memberi ketidakpastian paling kecil, dan tiga ulangan seharusnya menyusutkan ketidakpastian itu dibanding satu pengukuran.

**Penyelesaian.** Rerata tiga pembacaan ialah (0,452 + 0,447 + 0,455)/3 = 0,45133. Nilai ini berada di antara absorbansi standar 2 dan 3 mg/L. Setelah mengurangi intersep, kita membagi sisanya dengan kemiringan dari Contoh 3.8.
$$x = \frac{0{,}4513 - 0{,}0028}{0{,}198\,54} = 2{,}259\ \text{mg/L}$$

Ada tiga pembacaan sampel (*k* = 3) dan enam titik kalibrasi (*n* = 6). Perhatikan bahwa 0,4513 adalah rerata sampel, sedangkan 0,4992 adalah rerata standar. Selisih kedua angka inilah yang masuk ke suku terakhir persamaan (3.10).
$$\frac{(0{,}4513-0{,}4992)^2}{0{,}19854^2\times17{,}50}\approx0{,}0033$$

$$s_x=\frac{0{,}00393}{0{,}19854}\sqrt{\frac{1}{3}+\frac{1}{6}+0{,}0033}\approx0{,}0140\ \text{mg/L}$$

Untuk ν = 4, *t* = 2,776: selang kepercayaan $\pm 2{,}776 \times 0{,}0140 = \pm 0{,}039$ mg/L.

Hasil: **Fe = 2,26 ± 0,04 mg/L** (95 %).

Untuk membandingkan pengaruh jumlah ulangan saja, pertahankan sinyal di sekitar 0,4513 dan ganti 1/3 dengan 1 di bawah akar. Kini $s_x$ menjadi 0,0214 mg/L, sekitar 50 % lebih besar. Dua suku lain tetap sama karena deret standar yang kita pakai tetap sama.

**Memahami hasil.** Sampel jatuh dekat pusat kurva, sehingga suku ketiga hanya 0,0033, sangat kecil dibandingkan 1/*k* + 1/*n* = 0,500. Ketidakpastian didominasi oleh sinyal sampel dan oleh jumlah standar. Seandainya sampel memberi *A* = 0,95, di dekat ujung atas, $s_x$ akan menjadi 0,0176 mg/L, sekitar 25 % lebih besar. Perhatikan pula bahwa selang ini hanya memuat galat acak kalibrasi dan pengukuran. Galat dari pengenceran sampel, kemurnian bahan standar, dan efek matriks harus ditambahkan secara terpisah (subbab 2.6).
:::

![Gambar 3.5 Panel kiri memperlihatkan pita kepercayaan 95 % untuk rerata respons dari Contoh 3.8. Lebar pita diperbesar 20 kali agar terlihat. Panel kanan menunjukkan simpangan baku konsentrasi untuk tiga pembacaan sampel. Titik gelap menandai air sumur dari Contoh 3.9. Daerah berarsir abu-abu menunjukkan rentang standar.](fig/pita.png)

::: {.kuis}
**Kuis cepat 3.7**

Dalam persamaan (3.10), suku mana yang tidak dapat diperkecil dengan menambah ulangan pengukuran sampel? Bagaimana cara memperkecilnya?
:::

## 3.8 Adisi standar

Kalibrasi eksternal menganggap bahwa satu mikrogram analit memberi sinyal yang sama, baik dalam larutan standar maupun dalam sampel. Anggapan ini sering tidak berlaku. Komponen lain dalam sampel, yaitu **matriks**, dapat memperbesar atau memperkecil sinyal analit tanpa menghasilkan sinyal sendiri. Garam berkadar tinggi mengubah kekentalan larutan dan efisiensi pengabutan pada AAS nyala; fosfat mengikat kalsium menjadi senyawa yang sukar teratomisasi; protein dalam serum mengubah respons elektrode; komponen sampel yang terelusi bersama analit menekan ionisasi pada spektrometri massa. Gejala ini disebut **efek matriks**: kemiringan kurva kalibrasi dalam sampel berbeda dengan kemiringan dalam larutan standar.

Cobalah membandingkan dua larutan dengan kadar tembaga sama, satu dibuat dengan air suling dan satu lagi dengan air yang banyak mengandung garam. Jika larutan kedua memberi sinyal lebih kecil, kurva dalam air suling akan membuat kita menaksir kadar tembaga terlalu rendah. Kita dapat menyiapkan standar dalam matriks yang menyerupai sampel (*matrix matching*), misalnya air laut buatan.

Bila komposisi matriks sulit ditiru, kita dapat menambahkan tembaga dalam jumlah yang diketahui langsung ke beberapa porsi sampel. Perubahan sinyal lalu menunjukkan respons tembaga dalam lingkungan kimia sampel itu sendiri. Inilah dasar **adisi standar**. Cara ini mensyaratkan agar analit tambahan dan analit asli memberikan respons yang sama per satuan konsentrasi.

### Adisi standar ganda

Masukkan volume sampel yang sama ke setiap labu. Sisakan satu labu tanpa tambahan standar, beri labu lainnya tambahan yang berbeda, lalu encerkan semuanya sampai volume akhir yang sama. Dengan begitu, setiap labu mempunyai konsentrasi analit asli dan kadar komponen matriks yang sama.

Pada sumbu mendatar kita catat konsentrasi tambahan setelah pengenceran. Titik nol pada sumbu ini berarti tidak ada standar yang ditambahkan. Labu itu tetap mengandung analit dari sampel. Jika respons linear dan sinyal latar aditif telah dikoreksi, sinyal mengikuti hubungan

$$y = m\,(x_\text{tambah} + x_\text{labu}) = m x_\text{tambah} + b$$

Suku tetapnya adalah $b=m x_\mathrm{labu}$. Di sini $x_\mathrm{labu}$ menyatakan konsentrasi yang berasal dari sampel setelah pengenceran. Karena *b* adalah respons analit asli dan *m* adalah respons per satuan konsentrasi, kita memperoleh

$$x_\text{labu} = \frac{b}{m} \qquad \text{(3.11)}$$

Pada grafik, perpanjang garis ke kiri hingga *y* = 0. Di sana $x_\mathrm{tambah}=-b/m$. Tanda negatif menunjukkan letak perpotongan di sebelah kiri nol. **Jarak** perpotongan itu dari nol memberi kadar positif dalam labu. Karena kita memperpanjang garis di luar daerah yang diukur, ketidakpastian kemiringan perlu diperhitungkan. Simpangan baku pendekatan untuk koordinat perpotongan ini adalah

$$s_{x_\text{E}} = \frac{s_y}{\lvert m\rvert}\sqrt{\frac{1}{n} + \frac{\bar{y}^2}{m^2 S_{xx}}} \qquad \text{(3.12)}$$

yang merupakan persamaan (3.10) dengan $\bar{y}_\text{s}$ = 0 dan tanpa suku 1/*k* (tidak ada pengukuran sampel yang terpisah). Karena titik yang dicari berada di luar rentang data, ketidakpastian adisi standar umumnya lebih besar daripada kalibrasi eksternal dengan jumlah titik yang sama. Itulah harga yang dibayar untuk bebas dari efek matriks.

::: {.contoh}
**Contoh 3.10 · Tembaga dalam limbah industri yang kaya garam**

Sampel limbah cair dari industri pelapisan logam dianalisis dengan AAS nyala. Ke dalam lima labu takar 25,00 mL masing-masing dimasukkan 10,00 mL sampel, lalu 0; 1,00; 2,00; 3,00; dan 4,00 mL larutan standar Cu 10,0 mg/L, dan semuanya diencerkan sampai tanda. Setelah koreksi latar, absorbansinya 0,218; 0,316; 0,415; 0,509; 0,611. (a) Hitung kadar Cu dalam sampel limbah beserta selang kepercayaan 95 %. (b) Kurva kalibrasi eksternal dalam air suling mempunyai kemiringan 0,2950 L/mg. Berapa hasil yang akan diperoleh dengan kalibrasi eksternal, dan apa artinya?

**Perkiraan.** Tambahan 0,4 mg/L Cu (1 mL standar dalam 25 mL) menaikkan absorbansi sekitar 0,098. Absorbansi tanpa tambahan 0,218 setara dengan 0,218/0,098 × 0,4 ≈ 0,89 mg/L dalam labu.

**Penyelesaian.** (a) Dalam labu kedua, 1,00 mL larutan standar menyumbang 1,00/25,00 dari konsentrasi stok, yaitu 0,400 mg/L. Dengan cara yang sama kita memperoleh pasangan data berikut.

| Standar yang ditambahkan (mL) | Cu tambahan dalam labu (mg/L) | Absorbansi |
|---:|---:|---:|
| 0,00 | 0,000 | 0,218 |
| 1,00 | 0,400 | 0,316 |
| 2,00 | 0,800 | 0,415 |
| 3,00 | 1,200 | 0,509 |
| 4,00 | 1,600 | 0,611 |

Gunakan kolom kedua untuk *x* dan kolom terakhir untuk *y*. Regresi memberi *m* = 0,24475 L/mg, *b* = 0,2180 dan $s_y$ = 0,001889. Konsentrasi Cu yang berasal dari sampel dalam setiap labu ialah

$$x_\mathrm{labu}=\frac{0{,}2180}{0{,}24475}=0{,}8907\ \text{mg/L}.$$

Dengan lima titik, $\bar{y}=0{,}4138$ dan $S_{xx}=1{,}600$ (mg/L)². Dari persamaan (3.12) kita peroleh

$$s_{x_\mathrm{E}}=\frac{0{,}001889}{0{,}24475}\sqrt{\frac{1}{5}+\frac{0{,}4138^2}{0{,}24475^2\times1{,}600}}=0{,}0109\ \text{mg/L}.$$

Dengan tiga derajat kebebasan, setengah lebar selang 95 % sekitar 3,182 × 0,0109 = 0,035 mg/L. Tembaga dalam 25,00 mL larutan berasal dari 10,00 mL limbah. Dengan mengabaikan ketidakpastian volume, kita kalikan kadar dan setengah lebar selangnya dengan 25,00/10,00.

$$c_\mathrm{Cu}=2{,}5\times(0{,}891\pm0{,}035)=(2{,}23\pm0{,}09)\ \text{mg/L}$$


(b) Dengan asumsi intersep eksternal nol setelah koreksi latar, absorbansi 0,218 memberikan 0,218/0,2950 = 0,739 mg/L dalam labu. Setelah dikalikan 2,5 hasilnya menjadi 1,85 mg/L dalam limbah. Dibandingkan dengan hasil adisi standar, selisih relatifnya (1,85 − 2,23)/2,23 × 100 % ≈ −17 %.

**Memahami hasil.** Untuk kenaikan kadar Cu yang sama, kenaikan absorbansi dalam limbah hanya sekitar 0,24475/0,2950 = 83 % dari kenaikan dalam air suling. Ini menjelaskan mengapa kalibrasi eksternal menghasilkan kadar sekitar 17 % lebih rendah. Perbedaan ini konsisten dengan penekanan sinyal oleh matriks. Untuk memastikan komponen mana yang menyebabkannya, kita memerlukan percobaan tambahan.
:::

![Gambar 3.6 Garis biru memotong sumbu mendatar di −0,891 mg/L. Jarak titik itu dari nol memberi kadar Cu asal sampel dalam labu. Garis jingga memakai konsentrasi standar dalam air suling. Pada absorbansi 0,218, garis jingga memberi pembacaan hanya 0,739 mg/L.](fig/adisi.png)

### Adisi standar tunggal

Bila waktu atau sampel terbatas, cukup satu tambahan. Misalkan sinyal sampel tanpa tambahan $I_\text{X}$ dan dengan tambahan $I_\text{S+X}$, keduanya diencerkan sampai volume akhir yang sama, sehingga konsentrasi analit asli dalam kedua labu sama, $[\text{X}]_\text{f}$, dan konsentrasi tambahan $[\text{S}]_\text{f}$. Karena sinyal sebanding dengan konsentrasi:

$$\frac{I_\text{X}}{I_\text{S+X}} = \frac{[\text{X}]_\text{f}}{[\text{X}]_\text{f} + [\text{S}]_\text{f}} \quad\Longrightarrow\quad [\text{X}]_\text{f} = \frac{I_\text{X}\,[\text{S}]_\text{f}}{I_\text{S+X} - I_\text{X}} \qquad \text{(3.13)}$$

Ambil labu pertama dan ketiga dari Contoh 3.10. Tambahan 0,800 mg/L menghasilkan kenaikan absorbansi 0,415 − 0,218 = 0,197. Jika respons sebanding dengan kadar, absorbansi awal 0,218 setara dengan $0{,}218\times0{,}800/0{,}197=0{,}885$ mg/L. Dengan faktor pengenceran 2,5 kita memperoleh 2,21 mg/L dalam limbah. Dua titik ini memberi hasil yang dekat dengan hasil lima titik. Dengan lima titik kita juga bisa memeriksa kelengkungan melalui residu. Gangguan yang memberi sinyal tetap masih perlu diperiksa secara terpisah pada kedua cara.

::: {.kuis}
**Kuis cepat 3.8**

Mengapa adisi standar tidak dapat mengoreksi galat yang disebabkan oleh zat pengganggu yang memberi sinyal sendiri, misalnya zat lain yang juga menyerap cahaya pada panjang gelombang yang sama?
:::

## 3.9 Standar internal

Pada beberapa teknik, sinyal berubah dari pengukuran ke pengukuran karena hal-hal yang sulit dikendalikan: volume yang disuntikkan ke kromatograf gas tidak persis sama (suntikan manual 1 µL dapat bervariasi beberapa persen), laju aspirasi nebulizer berubah, suhu plasma bergeser, sebagian sampel hilang ketika diekstraksi. Galat-galat ini mempengaruhi semua komponen dalam satu suntikan atau satu larutan dengan cara yang sama.

**Standar internal** memanfaatkan sifat itu. Sejumlah tetap senyawa lain, S, yang tidak ada dalam sampel dan berperilaku mirip analit X, ditambahkan ke setiap standar dan setiap sampel. Yang diukur bukan sinyal analit saja, melainkan **perbandingan** sinyal analit terhadap sinyal standar internal. Bila volume suntikan 5 % terlalu kecil, kedua sinyal turun 5 %, dan perbandingannya tetap. Gambar 3.7 memperlihatkannya.

Pada Gambar 3.7, suntikan kedua hanya membawa 80 % volume suntikan pertama. Bila kedua luas puncak ikut menjadi 80 %, faktor 0,80 muncul sekaligus di pembilang dan penyebut rasio luas. Rasionya tetap. Namun, konsentrasi yang sama dari dua zat belum tentu menghasilkan luas puncak yang sama. Untuk memperhitungkan perbedaan itu, kita gunakan **faktor respons relatif** *F*. Dalam buku ini, respons per satuan konsentrasi analit X dibagi dengan respons per satuan konsentrasi standar internal S.

$$\frac{A_\text{X}}{[\text{X}]} = F\,\frac{A_\text{S}}{[\text{S}]} \qquad \text{(3.14)}$$

dengan *A* sinyal (misalnya luas puncak). *F* ditentukan dari campuran yang konsentrasi X dan S-nya diketahui, lalu dipakai untuk sampel yang mengandung S dengan konsentrasi yang diketahui. Bila rentang konsentrasinya lebar, yang dibuat adalah kurva kalibrasi perbandingan sinyal $A_\text{X}/A_\text{S}$ terhadap perbandingan konsentrasi.

![Gambar 3.7 Prinsip standar internal pada kromatografi gas. Dua suntikan larutan yang sama, dengan volume yang berbeda 20 %: luas setiap puncak berubah, tetapi perbandingan luas puncak etanol (X) terhadap 1-propanol (S) tetap.](fig/standar-internal.png)

::: {.contoh}
**Contoh 3.11 · Etanol dalam pembersih tangan**

Kadar etanol dalam gel pembersih tangan ditentukan dengan kromatografi gas memakai 1-propanol sebagai standar internal. (a) Campuran standar yang mengandung 5,00 % v/v etanol dan 2,00 % v/v 1-propanol memberi luas puncak 41 250 (etanol) dan 18 910 (1-propanol). (b) Sebanyak 1,00 mL sampel dicampur dengan 1-propanol lalu diencerkan sampai 10,00 mL sehingga kadar 1-propanol dalam larutan ukur 2,00 % v/v; luas puncaknya 58 900 (etanol) dan 19 475 (1-propanol). Hitung kadar etanol dalam pembersih tangan.

**Perkiraan.** Propanol di kedua larutan berkadar sama. Rasio luas etanol terhadap propanol naik dari sekitar 2,2 menjadi 3,0. Kadar etanol dalam larutan ukur diperkirakan sekitar 3,0/2,2 kali 5 %, atau hampir 7 %. Karena sampel diencerkan sepuluh kali, kadar awalnya seharusnya mendekati 70 % v/v.

**Penyelesaian.** (a) Untuk campuran standar, bagi setiap luas puncak dengan kadar zat yang menghasilkan puncak tersebut. Kedua kadar memakai satuan yang sama sehingga perbandingan responsnya tak berdimensi.
$$F = \frac{A_\text{X}/[\text{X}]}{A_\text{S}/[\text{S}]} = \frac{41\,250/5{,}00}{18\,910/2{,}00} = \frac{8250}{9455} = 0{,}8726$$

(b) Pada larutan ukur, rasio luas puncak etanol terhadap propanol ialah 58 900/19 475 ≈ 3,024. Menurut persamaan (3.14), rasio ini sama dengan *F* dikalikan rasio konsentrasi. Untuk mendapatkan konsentrasi etanol, kita kalikan rasio luas dengan kadar propanol lalu membaginya dengan *F*.
$$[\text{X}] = \frac{A_\text{X}}{A_\text{S}} \times \frac{[\text{S}]}{F} = \frac{58\,900}{19\,475} \times \frac{2{,}00}{0{,}8726} = 6{,}93\,\%\ \text{v/v}$$

Sampel diencerkan 10 kali, jadi kadar etanol dalam pembersih tangan **69,3 % v/v**.

**Memahami hasil.** Hasil 69,3 % v/v sesuai dengan perkiraan awal. Coba periksa arah koreksinya. Nilai *F* lebih kecil dari satu, sehingga pada kadar yang sama etanol memberi luas puncak lebih kecil daripada propanol. Rasio konsentrasi etanol terhadap propanol seharusnya lebih besar daripada rasio luas puncaknya. Hasil 6,93/2,00 ≈ 3,47 memang lebih besar daripada 3,024. Pemeriksaan ini membantu kita mengenali kekeliruan bila *F* tanpa sengaja dikalikan.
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

Bandingkan kemiringan eksternal dan kemiringan adisi pada beberapa sampel yang mewakili. Pertimbangkan ketidakpastian selisihnya. Dua kemiringan yang tampak serupa masih mungkin menghasilkan perbedaan kadar yang penting bagi tujuan analisis jika data pembanding terlalu sedikit.
:::

::: {.kuis}
**Kuis cepat 3.9**

Pada Contoh 3.11, analis menambahkan terlalu sedikit 1-propanol sehingga kadar sebenarnya dalam larutan ukur 1,90 % v/v. Dalam perhitungan ia tetap menggunakan 2,00 % v/v. Anggap volume akhir tepat. Tentukan besar dan arah galat relatif kadar etanol yang dilaporkan.
:::
