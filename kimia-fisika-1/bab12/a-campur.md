# Bab 12 Larutan ideal dan sifat koligatif

Dua cawan diletakkan di bawah satu sungkup kaca. Cawan kiri berisi 100 g air murni. Cawan kanan berisi larutan gula. Sungkup ditutup rapat, suhunya dijaga 25 °C, lalu kita tinggalkan. Keduanya tidak bersentuhan dan tidak ada pipa yang menghubungkannya. Beberapa minggu kemudian cawan kiri kering. Permukaan larutan di cawan kanan naik, dan bila cawannya kekecilan, larutannya meluap.

![Gambar 12.1 Dua cawan di bawah satu sungkup pada awal dan akhir percobaan. Air berpindah lewat uap, sedangkan gula tetap di tempatnya. Banyaknya cairan digambar tanpa skala.](fig/cawan.png){width=86%}

Air murni itu menguap, dan uapnya mengembun di larutan. Kita tidak mendinginkan cawan kanan dan tidak memanaskan cawan kiri. Yang membedakan kedua cawan hanyalah gula. Bab 11 memberi bahasa untuk menyatakannya. Air berpindah dari tempat yang potensial kimianya tinggi ke tempat yang rendah, jadi potensial kimia air di dalam larutan harus lebih rendah daripada di dalam air murni.

Penurunan ini kecil. Untuk 171 g gula dalam 1 kg air nilainya hanya 22 J mol⁻¹, sedangkan menguapkan air memerlukan 44 000 J mol⁻¹. Namun akibatnya mudah dilihat di tempat lain. Larutan yang sama membeku sekitar 0,9 K lebih rendah daripada air, mendidih seperempat kelvin lebih tinggi, dan dapat menahan kolom air setinggi lebih dari seratus meter lewat selembar membran. Air laut yang kita tinggalkan di akhir Bab 10 membeku pada −1,9 °C karena sebab yang sama.

Di bab ini kita mengikuti pelarut. Mula-mula kita mencari berapa potensial kimianya turun ketika zat lain dilarutkan. Sesudah itu kita membawa satu angka penurunan itu ke uap, ke es, dan ke membran, lalu melihat apa yang harus diubah supaya kesetimbangan kembali.

::: {.kuis}
**Pertanyaan pembuka**

1. Mengapa air berpindah ke cawan larutan, padahal tidak ada yang mendorongnya?
2. Apa yang membuat dua cairan bercampur bila tidak ada energi yang dilepaskan?
3. Mengapa uap di atas campuran berbeda komposisinya dari cairannya?
4. Mengapa satu hukum cocok untuk pelarut dan hukum lain cocok untuk zat terlarut di dalam gelas yang sama?
5. Mengapa garam lebih banyak menurunkan titik beku daripada menaikkan titik didih?
6. Mengapa tekanan osmotik larutan encer mempunyai rumus seperti gas?
7. Bagaimana sebutir protein dapat ditimbang dengan kolom cairan setinggi beberapa sentimeter?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Menjelaskan arti larutan ideal dari sudut energi dan susunan molekul, serta menghitung besaran pencampurannya.
2. Memperoleh potensial kimia suatu komponen dari tekanan uapnya.
3. Memakai hukum Raoult untuk menghitung tekanan dan komposisi uap, titik didih campuran, dan hasil satu tahap penyulingan.
4. Memakai hukum Henry untuk zat terlarut encer dan menentukan kapan memakai Raoult atau Henry.
5. Menghitung penurunan potensial kimia pelarut dan penurunan tekanan uapnya dari banyaknya partikel terlarut.
6. Menurunkan kenaikan titik didih dan penurunan titik beku dari pergeseran titik potong potensial kimia.
7. Menghitung kelarutan ideal zat padat dan banyaknya es yang terbentuk dari larutan yang didinginkan.
8. Menghitung tekanan osmotik dan kerja terkecil untuk memisahkan air dari larutan.
9. Memilih cara mengukur massa molar yang sesuai dan mengenali hasil yang menyesatkan.
10. Menyebutkan kapan rumus larutan encer masih cukup teliti.
:::

::: {.mat}
**Prasyarat**

Dari Bab 11 kita membawa skala komposisi (11.1), potensial kimia sebagai kemiringan energi Gibbs dan arah perpindahan zat (11.4), persamaan Gibbs–Duhem (11.6), dan potensial kimia gas ideal (11.7). Dari Bab 10 kita memakai titik potong kurva potensial kimia (10.2). Dari Bab 8 kita memakai entropi transisi (8.5) dan hitungan susunan molekul (8.3).

**Logaritma di dekat satu.** Untuk *x* yang kecil, $\ln(1 - x) \approx -x$. Pada *x* = 0,01 nilai sebenarnya −0,01005 dan pada *x* = 0,1 nilainya −0,105. Jadi pendekatan ini meleset 0,5% untuk larutan 1% dan 5% untuk larutan 10%. Banyak rumus terkenal di bab ini lahir dari pendekatan ini, dan ketelitiannya ikut dari sana.

**Fraksi mol dan molalitas.** Satu kilogram air berisi 55,51 mol. Larutan bermolalitas *b* karena itu mempunyai $x_\text{B} = b/(b + 55{,}51)$, atau kira-kira $b/55{,}51$ bila encer.
:::

::: {.strategi}
**Jalur baca**

**Pembacaan pertama.** Baca 12.1 sampai *Dari energi Gibbs ke potensial kimia*, 12.2 seluruhnya, dan 12.3 sampai Contoh 12.15. Lanjutkan ke 12.4, lalu 12.5 sampai 12.7. Bila rumus-rumus di 12.5 dan 12.6 terasa banyak, kembali ke Gambar 12.10. Semuanya berasal dari gambar itu.

**Pendalaman.** Campuran yang tidak ideal di akhir 12.1 menyiapkan Bab 13 dan 14. Kelarutan ideal di 12.6 berguna bila kamu pernah mengkristalkan zat di laboratorium.

**Pencarian kembali.** Untuk komposisi uap, lihat Contoh 12.8. Untuk kelarutan gas, lihat Contoh 12.15. Tetapan titik beku dan titik didih ada di Tabel 12.1. Untuk massa molar, lihat 12.8.

**Cek setelah contoh.** Tanyakan komponen mana yang sedang diikuti, dan apa keadaan acuannya. Sesudah itu periksa apakah yang dihitung molekul atau partikel. Hampir semua kekeliruan di bab ini berasal dari salah satunya.
:::

## 12.1 Energi pencampuran

Tuangkan 50 mL toluena ke dalam 50 mL benzena pada suhu kamar. Kedua cairan menyatu tanpa sisa. Termometernya hampir tidak bergerak dan volumenya hampir tepat 100 mL. Dari luar tidak tampak ada yang berubah, padahal campuran itu tidak akan pernah memisah lagi dengan sendirinya.

Pada gas ideal kita sudah pernah melihat hal serupa. Dua gas bercampur karena setiap gas memperoleh ruang yang lebih luas (8.3), dan energinya tidak berubah karena molekulnya tidak saling menarik. Alasan kedua itu tidak dapat dipakai untuk cairan. Molekul benzena saling menarik cukup kuat, sebab bila tidak ia tidak akan menjadi cairan. Mengapa pencampurannya tetap hampir tanpa kalor?

### Mengganti tetangga

Bayangkan satu molekul benzena yang dikelilingi sepuluh molekul benzena. Setelah dicampur, sebagian tetangganya diganti oleh toluena. Kedua molekul itu sama-sama cincin datar yang nonpolar, dan tarikannya hampir sama kuat. Molekul benzena tadi tetap ditarik dari segala arah. Hanya nama penariknya yang berganti.

![Gambar 12.2 Tetangga sebuah molekul A sebelum dan sesudah dicampur dengan B. Bila tarikan A–B sama dengan rata-rata tarikan A–A dan B–B, penggantian tetangga tidak mengubah energi seluruhnya. Sketsa.](fig/tetangga.png){width=80%}

Supaya terlihat apa yang harus sama, hitung pasangannya. Ambil satu pasangan A–A dan satu pasangan B–B, lalu pisahkan. Dari keempat molekul itu dibentuk dua pasangan A–B. Energinya tidak berubah bila dua kali energi A–B sama dengan jumlah energi A–A dan B–B. Jadi yang diperlukan adalah tarikan A–B yang sama dengan **rata-rata** kedua tarikan semula. Tarikan A–A dan B–B sendiri boleh berbeda.

::: {.contoh}
**Contoh 12.1 · Beda kecil pada satu pasangan**

Pada sebuah campuran model, energi pasangan A–A −3,00 dan B–B −3,40 kJ per mol pasangan. Setiap molekul mempunyai 10 tetangga. (a) Berapa energi A–B supaya pencampuran tidak menyerap kalor? (b) Bila energi A–B −3,15, berapa kalor pencampuran satu mol campuran setara?

**Perkiraan.** Syaratnya rata-rata, yaitu −3,20. Pada (b) tarikan A–B sedikit lebih lemah, sehingga pencampuran menyerap sedikit kalor.

**Rencana.** Dalam satu mol campuran dengan fraksi mol $x_\text{A}$ dan $x_\text{B}$, setiap molekul A mempunyai rata-rata $10x_\text{B}$ tetangga B. Banyaknya pasangan A–B adalah $10x_\text{A}x_\text{B}$ mol. Kalikan dengan selisih energi terhadap rata-rata.

**Penyelesaian.** (a) $\tfrac12(-3{,}00 - 3{,}40) = -3{,}20$ kJ mol⁻¹. (b) Selisihnya +0,05 kJ per mol pasangan. Banyaknya pasangan A–B $10(0{,}5)(0{,}5) = 2{,}5$ mol, sehingga $\Delta_\text{mix}H_\text{m} = +0{,}13$ kJ mol⁻¹.

**Memahami hasil.** Selisih 1,6% pada satu jenis pasangan sudah memberi kalor yang dapat diukur, karena setiap molekul mempunyai banyak tetangga. Larutan yang benar-benar tanpa kalor pencampuran karena itu jarang. Yang sering dijumpai adalah campuran yang kalornya kecil dibandingkan suku entropinya.
:::

Campuran yang memenuhi syarat ini, dan yang molekulnya cukup serupa ukurannya sehingga dapat bertukar tempat, disebut **larutan ideal**. Kalor dan perubahan volume pencampurannya nol. Yang tersisa adalah banyaknya susunan. Molekul A dan B yang dapat bertukar tempat dengan bebas dihitung dengan cara yang sama seperti di 8.3, dan hasilnya pun sama.

::: {.inti}
$$
\Delta_\text{mix}H = 0 , \qquad \Delta_\text{mix}V = 0 , \qquad \Delta_\text{mix}S = -nR\left(x_\text{A}\ln x_\text{A} + x_\text{B}\ln x_\text{B}\right) \qquad \text{(12.1)}
$$

$$
\Delta_\text{mix}G = nRT\left(x_\text{A}\ln x_\text{A} + x_\text{B}\ln x_\text{B}\right) \qquad \text{(12.2)}
$$

**Pencampuran larutan ideal.** Logaritma fraksi mol selalu negatif, sehingga entropinya naik dan energi Gibbsnya turun pada setiap komposisi.
:::

Rumusnya sama dengan (11.16) untuk gas ideal, tetapi alasannya berbeda. Pada gas ideal kalornya nol karena tidak ada tarikan. Pada larutan ideal tarikannya kuat dan tidak berubah ketika tetangga diganti.

::: {.contoh}
**Contoh 12.2 · Benzena dan toluena**

Hitung $\Delta_\text{mix}G$, $\Delta_\text{mix}S$, dan $\Delta_\text{mix}H$ bila 1,00 mol benzena dicampur dengan 1,00 mol toluena pada 25 °C. Anggap larutannya ideal.

**Perkiraan.** Setiap mol memperoleh $R\ln2 = 5{,}76$ J K⁻¹. Untuk dua mol sekitar 11,5 J K⁻¹, dan dikali 298 K menjadi 3,4 kJ.

**Penyelesaian.**

$$
\Delta_\text{mix}S = -(2{,}00)(8{,}314)\ln 0{,}500 = +11{,}5\ \text{J K}^{-1} ,\qquad \Delta_\text{mix}G = -(298{,}15)(11{,}53) = -3{,}44\ \text{kJ} ,
$$

dan $\Delta_\text{mix}H = 0$.

**Memahami hasil.** Tidak ada kalor yang keluar ke lingkungan, jadi entropi lingkungan tidak berubah. Seluruh dorongan pencampuran datang dari dalam sistem. Kalor pencampuran benzena dan toluena yang terukur hanya puluhan joule per mol, sekitar seperseratus dari $T\Delta_\text{mix}S$. Karena itu pasangan ini sering dipakai sebagai contoh larutan yang hampir ideal.
:::

![Gambar 12.3 Besaran pencampuran larutan ideal per mol pada 25 °C. Ruang di antara kurva $T\Delta S$ dan $\Delta G$ simetris terhadap garis nol karena $\Delta H$ nol. Perhatikan kecuraman kedua kurva di dekat zat murni.](fig/campur.png){width=70%}

### Dari energi Gibbs ke potensial kimia

Energi Gibbs seluruh campuran belum memberi tahu ke mana air akan berpindah. Untuk itu kita memerlukan kemiringannya. Sebelum dicampur energi Gibbsnya $n_\text{A}\mu_\text{A}^* + n_\text{B}\mu_\text{B}^*$, dengan bintang yang menandai zat murni. Sesudah dicampur, tambahkan (12.2) dan tulis $nx_\text{A} = n_\text{A}$,

$$
G = n_\text{A}\left(\mu_\text{A}^* + RT\ln x_\text{A}\right) + n_\text{B}\left(\mu_\text{B}^* + RT\ln x_\text{B}\right) .
$$

Bentuk $n_\text{A}\mu_\text{A} + n_\text{B}\mu_\text{B}$ dari hubungan Euler (11.10) langsung terlihat. Dugaan bahwa isi kurung itu memang potensial kimianya dapat diperiksa dengan menambahkan sedikit A.

::: {.contoh}
**Contoh 12.3 · Menambah seperseratus mol**

Campuran ideal berisi 1,00 mol A dan 3,00 mol B pada 25 °C. (a) Hitung $\Delta_\text{mix}G$ sebelum dan sesudah 0,01 mol A ditambahkan. (b) Bandingkan kemiringannya dengan $RT\ln x_\text{A}$.

**Perkiraan.** $x_\text{A} = 0{,}25$, sehingga $RT\ln x_\text{A} = 2{,}479 \times (-1{,}386) = -3{,}4$ kJ mol⁻¹.

**Penyelesaian.** (a) Dari (12.2) dengan jumlah mol yang tidak dibulatkan diperoleh −5,5757 kJ, lalu −5,6100 kJ. (b) Kemiringannya $-0{,}0343/0{,}0100 = -3{,}43$ kJ mol⁻¹, sedangkan $RT\ln 0{,}25 = -3{,}44$ kJ mol⁻¹.

**Memahami hasil.** Selisih 0,01 kJ mol⁻¹ berasal dari penambahan yang belum cukup kecil. Fraksi mol B juga ikut berubah selama penambahan, tetapi pengaruhnya tepat dihapus oleh perubahan pada A. Itulah isi persamaan Gibbs–Duhem.
:::

::: {.inti}
$$
\mu_\text{J} = \mu_\text{J}^* + RT\ln x_\text{J} \qquad \text{(12.3)}
$$

**Potensial kimia komponen larutan ideal.** $\mu_\text{J}^*$ adalah potensial kimia cairan J murni pada suhu dan tekanan yang sama. Karena $x_\text{J}$ di bawah 1, setiap komponen mempunyai potensial kimia yang lebih rendah di dalam campuran.
:::

Persamaan ini menjelaskan mengapa pencampuran tidak kembali sendiri. Molekul benzena yang keluar dari campuran untuk membentuk lapisan murni harus naik ke potensial kimia yang lebih tinggi. Persamaan ini juga menjelaskan dua cawan di awal bab, asalkan gula dan air mengikuti model ini. Sejauh mana ia berlaku akan diuji lewat tekanan uap di 12.2.

::: {.contoh}
**Contoh 12.4 · Dituang sekaligus atau dua kali**

Satu mol A dicampur dengan 1 mol B. Setelah rata, 2 mol B lagi ditambahkan. Hitung penurunan energi Gibbs setiap tahap pada 25 °C, lalu bandingkan dengan menuang 3 mol B sekaligus.

**Perkiraan.** Keadaan akhirnya sama, jadi jumlahnya harus sama. Tahap kedua mungkin lebih kecil karena A sudah tersebar.

**Penyelesaian.** Tahap pertama −3,44 kJ. Campuran akhir dengan 1 mol A dan 3 mol B mempunyai $\Delta_\text{mix}G = -5{,}58$ kJ. Tahap kedua adalah selisihnya, −2,14 kJ.

**Memahami hasil.** Mencampur larutan dengan salah satu komponennya juga menurunkan energi Gibbs. Karena itu pengenceran selalu berlangsung sendiri pada larutan ideal, dan larutan pekat yang dibiarkan bersentuhan dengan pelarut akan meratakan dirinya.
:::

### Harga untuk memisahkan kembali

Bila pencampuran menurunkan energi Gibbs, pemisahan memerlukan kerja sekurang-kurangnya sebesar penurunan itu (9.3). Angkanya mengejutkan dalam dua arah. Untuk campuran setara nilainya kecil, sedangkan untuk membuang pengotor yang tersisa sedikit, setiap mol pengotornya mahal.

::: {.contoh}
**Contoh 12.5 · Murni, hampir murni, dan jejak**

Pada 25 °C, hitung kerja terkecil untuk (a) memisahkan 1 mol A dan 1 mol B dari campuran setara menjadi zat murni, (b) memisahkannya hanya sampai kemurnian 99%, dan (c) mengeluarkan 0,1% pengotor dari satu mol campuran, dinyatakan per mol pengotor.

**Perkiraan.** (a) 3,4 kJ. (b) Sedikit lebih kecil. (c) Untuk $x = 10^{-3}$, $-RT\ln x \approx 17$ kJ mol⁻¹, ditambah sumbangan zat utama.

**Penyelesaian.** (a) 3,44 kJ. (b) Hasilnya dua campuran masing-masing 1 mol yang masih menyimpan $2(0{,}139) = 0{,}28$ kJ, sehingga kerjanya 3,16 kJ. (c) $\Delta_\text{mix}G$ satu mol campuran −19,6 J, dan setiap mol campuran memuat $10^{-3}$ mol pengotor. Kerjanya 19,6 kJ per mol pengotor.

**Memahami hasil.** Persen terakhir memakan 8% dari seluruh kerja pada (a) dan (b), padahal yang berpindah hanya 1% zatnya. Pemisahan nyata memerlukan energi jauh lebih banyak daripada batas ini. Batasnya sendiri sudah menunjukkan mengapa bahan "sangat murni" berharga tinggi.
:::

Kecuraman kurva di Gambar 12.3 menceritakan hal yang sama. Kemiringan $\Delta_\text{mix}G_\text{m}$ terhadap $x_\text{A}$ adalah $RT\ln(x_\text{A}/x_\text{B})$. Pada $x_\text{A} = 10^{-2}$ nilainya −11 kJ mol⁻¹, pada $10^{-4}$ −23, dan pada $10^{-6}$ −34. Kemiringan itu tidak mempunyai batas bawah ketika $x_\text{A}$ mendekati nol. Kalor pencampuran, sebesar apa pun, mempunyai nilai yang terbatas. Jadi tetes pertama zat lain selalu larut, walaupun kadang banyaknya terlalu kecil untuk dideteksi.

### Ketika tetangga baru tidak disukai

Minyak dan air tetap memisah walaupun entropi pencampurannya positif. Air kehilangan sebagian ikatan hidrogen di sekitar molekul minyak, lalu molekul air di sana menyusun diri dan entropinya turun. Kedua pengaruh itu tidak ada dalam model ideal. Untuk campuran yang lebih sederhana, dengan molekul nonpolar yang ukurannya mirip, sebagian besar penyimpangan dapat diwakili oleh kalor dari Contoh 12.1,

$$
\Delta_\text{mix}H_\text{m} = \beta RT\,x_\text{A}x_\text{B} . \qquad \text{(12.4)}
$$

Bilangan β menyatakan besarnya ketidaksukaan itu dibandingkan dengan *RT*. Nilai negatif berarti A dan B saling menarik lebih kuat daripada sesamanya.

::: {.contoh}
**Contoh 12.6 · Kapan campuran memisah**

Untuk β = 1 dan β = 3, hitung $\Delta_\text{mix}G_\text{m}/RT$ pada *x* = 0,1 dan 0,5. Pada nilai mana campuran setara lebih baik memisah?

**Perkiraan.** Entropi memberi −0,69 di tengah. Kalornya β/4, yaitu 0,25 dan 0,75. Pada β = 3 titik tengah naik di atas nol.

**Penyelesaian.** Dengan $x\ln x + (1-x)\ln(1-x) + \beta x(1-x)$ diperoleh

| β | *x* = 0,1 | *x* = 0,5 |
|---|---:|---:|
| 1 | −0,235 | −0,443 |
| 3 | −0,055 | +0,057 |

Pada β = 1 titik tengahnya paling rendah. Pada β = 3 titik *x* = 0,1 lebih rendah daripada titik tengahnya, dan menurut simetri begitu pula *x* = 0,9. Campuran setara menurunkan energi Gibbsnya dengan membagi diri menjadi dua lapisan. Titik terendahnya terletak pada *x* = 0,071 dan 0,929.

**Memahami hasil.** Setiap lapisan tetap mengandung 7% komponen lain. Batas antara kedua perilaku itu ada pada β = 2, yang pada 25 °C setara dengan $2RT = 5{,}0$ kJ mol⁻¹. Karena β berisi 1/*T*, pemanasan dapat membuat dua lapisan menyatu. Bab 14 akan menggambarkannya sebagai diagram fase.
:::

![Gambar 12.4 Energi Gibbs pencampuran untuk empat nilai β. Di atas β = 2 muncul dua lembah, dan campuran di antaranya memisah menjadi dua lapisan.](fig/beta.png){width=68%}

::: {.awas}
**Bercampur tidak berarti ideal.** Etanol dan air bercampur dalam segala perbandingan, tetapi volumenya menyusut (11.3) dan campurannya menghangat. Keidealan menuntut kalor dan perubahan volume nol. Larut sempurna hanya menuntut $\Delta_\text{mix}G$ yang tidak memberi keuntungan bila memisah.
:::

::: {.kuis}
**Kuis cepat 12.1** Dua cairan bercampur sambil mendinginkan gelasnya. Apakah pencampurannya dapat spontan? Apakah larutannya ideal?
:::
