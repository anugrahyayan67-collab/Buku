## 12.2 Hukum Raoult

Potensial kimia tidak dapat dibaca langsung dari alat ukur. Di akhir Bab 11 kita menemukan petunjuknya. Uap di atas cairan setimbang dengan cairan itu, dan potensial kimia uap dapat dihitung dari tekanannya. Pengukur tekanan karena itu menjadi jendela untuk melihat keadaan molekul di dalam cairan.

### Tekanan uap sebagai jendela

Untuk komponen A yang setimbang antara larutan dan uapnya,

$$
\mu_\text{A}(l) = \mu_\text{A}(g) = \mu_\text{A}^\circ + RT\ln\frac{p_\text{A}}{p^\circ} .
$$

Tulis hubungan yang sama untuk A murni, yang tekanan uapnya $p_\text{A}^*$, lalu kurangkan. Keadaan standar gasnya hilang, dan yang tersisa hanya perbandingan dua tekanan yang dapat diukur.

::: {.inti}
$$
\mu_\text{A} = \mu_\text{A}^* + RT\ln\frac{p_\text{A}}{p_\text{A}^*} \qquad \text{(12.5)}
$$

Hubungan ini berlaku untuk larutan apa pun, ideal atau tidak, selama uapnya cukup renggang.
:::

::: {.contoh}
**Contoh 12.7 · Dari manometer ke potensial kimia**

Pada 25 °C, tekanan uap air murni 3,169 kPa. Di atas suatu larutan garam tekanan uap airnya 3,090 kPa. Berapa penurunan potensial kimia air di dalam larutan? Apakah kita perlu tahu garam apa yang dilarutkan?

**Perkiraan.** Tekanannya turun 2,5%, jadi penurunannya sekitar 2,5% dari $RT$, atau 60 J mol⁻¹.

**Penyelesaian.** $\Delta\mu = (2\,479)\ln(3{,}090/3{,}169) = -62{,}6$ J mol⁻¹.

**Memahami hasil.** Jenis dan jumlah garam tidak masuk ke dalam hitungan. Manometer melaporkan keadaan air, apa pun penyebabnya. Untuk **meramalkan** angka itu dari komposisi barulah kita memerlukan model.
:::

### Yang ditemukan Raoult

Untuk campuran cairan yang serupa, pengukuran memperlihatkan pola yang sederhana. Tekanan uap setiap komponen sebanding dengan fraksi molnya di dalam cairan.

::: {.inti}
$$
p_\text{A} = x_\text{A}\,p_\text{A}^* \qquad \text{(12.6)}
$$

**Hukum Raoult.** Bila semua komponen mematuhinya pada semua komposisi, larutannya ideal.
:::

Masukkan (12.6) ke (12.5) dan persamaan (12.3) muncul kembali. Model yang kita bangun dari tetangga dan susunan molekul ternyata meramalkan tekanan uap yang lurus terhadap fraksi mol. Pengukuran tekanan uap dengan demikian menjadi ujian bagi model itu.

Gambaran molekulnya dapat disusun dari dua laju. Molekul A lepas dari permukaan dengan laju yang sebanding dengan banyaknya A di sana. Molekul A dari uap kembali dengan laju yang sebanding dengan tekanan parsialnya. Bila tarikan pada A tidak berubah oleh pencampuran, peluang lepas setiap molekul tetap. Dengan separuh permukaan ditempati B, laju lepasnya tinggal separuh, dan kesetimbangan tercapai pada separuh tekanan.

Untuk dua komponen yang sama-sama menguap, tekanan totalnya

$$
p = x_\text{A}p_\text{A}^* + x_\text{B}p_\text{B}^* = p_\text{B}^* + \left(p_\text{A}^* - p_\text{B}^*\right)x_\text{A} , \qquad \text{(12.7)}
$$

yaitu garis lurus dari tekanan uap B murni ke tekanan uap A murni.

::: {.contoh}
**Contoh 12.8 · Uap di atas benzena dan toluena**

Pada 25 °C tekanan uap benzena murni 12,7 kPa dan toluena murni 3,80 kPa. Untuk cairan dengan $x_\text{benzena} = 0{,}400$, hitung kedua tekanan parsial, tekanan total, dan fraksi mol benzena di dalam uap.

**Perkiraan.** Benzena lebih mudah menguap, jadi bagiannya di uap harus lebih dari 40%. Tekanan totalnya di antara 3,8 dan 12,7 kPa.

**Penyelesaian.** $p_\text{benzena} = (0{,}400)(12{,}7) = 5{,}08$ kPa dan $p_\text{toluena} = (0{,}600)(3{,}80) = 2{,}28$ kPa. Jumlahnya 7,36 kPa. Fraksi mol di dalam uap adalah bagian tekanannya,

$$
y_\text{benzena} = \frac{5{,}08}{7{,}36} = 0{,}690 .
$$

**Memahami hasil.** Cairannya 40% benzena, uapnya 69%. Pada kesetimbangan yang sama adalah potensial kimia benzena di kedua fase, dan komposisinya boleh berbeda. Mulai sekarang kita memakai *x* untuk cairan dan *y* untuk uap.
:::

![Gambar 12.5 Tekanan uap campuran benzena dan toluena pada 25 °C menurut hukum Raoult. Garis tebal digambar terhadap komposisi cairan. Kurva putus-putus memakai tekanan yang sama terhadap komposisi uap. Garis mendatar menghubungkan cairan dan uap yang setimbang pada Contoh 12.8.](fig/raoult.png){width=74%}

### Menyuling berkali-kali

Bila uap pada Contoh 12.8 diembunkan seluruhnya, kita memperoleh cairan baru dengan 69% benzena. Uap di atas cairan baru itu lebih kaya lagi.

::: {.contoh}
**Contoh 12.9 · Tiga kali naik tangga**

Mulai dari $x_\text{benzena} = 0{,}400$ pada 25 °C, uapnya diembunkan lalu dibiarkan setimbang dengan uap baru. Berapa fraksi mol benzena sesudah dua dan tiga langkah?

**Perkiraan.** Perbandingan benzena terhadap toluena dikali $12{,}7/3{,}80 = 3{,}34$ pada setiap langkah. Mulai dari 0,667, hasilnya 2,23, lalu 7,4, lalu 25.

**Penyelesaian.** $y_1 = 0{,}690$. Dengan cairan 0,690, tekanan totalnya 9,94 kPa dan $y_2 = 0{,}882$. Langkah ketiga memberi $y_3 = 0{,}961$. Hasil ini sesuai dengan perbandingan 2,23, 7,4, dan 25.

**Memahami hasil.** Setiap langkah mengalikan perbandingan dengan faktor yang sama, sehingga kemurniannya mendekati satu tanpa pernah mencapainya. Kolom penyulingan bertingkat menjalankan langkah-langkah ini di sepanjang tingginya. Faktor 3,34 disebut **volatilitas relatif**. Untuk isomer yang titik didihnya hampir sama, faktornya mendekati 1 dan kolomnya harus sangat tinggi.
:::

![Gambar 12.6 Tangga penyulingan benzena dan toluena pada 25 °C. Langkah mendatar menyatakan pengembunan, langkah tegak menyatakan kesetimbangan dengan uap baru. Tangga makin pendek di dekat benzena murni.](fig/suling.png){width=58%}

::: {.contoh}
**Contoh 12.10 · Campuran yang mendidih pada 90 °C**

Pada 90,0 °C tekanan uap benzena murni 136,2 kPa dan toluena murni 54,3 kPa. Campuran mana yang mendidih pada suhu itu di bawah 101,3 kPa, dan bagaimana komposisi uap pertamanya?

**Perkiraan.** Benzena mendidih pada 80,1 °C dan toluena pada 110,6 °C. Suhu 90 °C lebih dekat ke benzena, jadi fraksi molnya mungkin sedikit di atas setengah.

**Penyelesaian.** Cairan mendidih bila tekanan uap totalnya menyamai tekanan luar. Dari (12.7),

$$
x_\text{benzena} = \frac{101{,}3 - 54{,}3}{136{,}2 - 54{,}3} = 0{,}574 , \qquad y_\text{benzena} = \frac{(0{,}574)(136{,}2)}{101{,}3} = 0{,}772 .
$$

**Memahami hasil.** Uap yang pergi lebih kaya benzena, sehingga cairan yang tertinggal makin kaya toluena dan titik didihnya terus naik. Termometer pada labu suling campuran karena itu merayap, sedangkan pada zat murni ia diam. Pengamatan sederhana ini sudah lama dipakai untuk menilai kemurnian cairan.
:::

::: {.contoh}
**Contoh 12.11 · Bila separuhnya sudah menguap**

Satu mol benzena dan satu mol toluena berada di silinder berpiston pada 25 °C. Tekanan luar diturunkan perlahan. (a) Pada tekanan berapa uap mulai terbentuk? (b) Pada tekanan berapa tetes cairan terakhir hilang? (c) Pada tekanan berapa tepat satu mol sudah menguap?

**Perkiraan.** (a) Rata-rata kedua tekanan uap, 8,25 kPa. (b) Uapnya setara, dan cairan terakhir kaya toluena, jadi tekanannya lebih rendah. (c) Di antara keduanya.

**Rencana.** Pada (c) ada satu mol cairan dan satu mol uap. Karena jumlah benzenanya satu mol, $x + y = 1$ untuk benzena.

**Penyelesaian.** (a) $0{,}5(12{,}7 + 3{,}80) = 8{,}25$ kPa. (b) Setiap komponen memenuhi $x_\text{J} = y_\text{J}p/p_\text{J}^*$, dan jumlah *x* harus satu, sehingga $p = 1/(0{,}5/12{,}7 + 0{,}5/3{,}80) = 5{,}85$ kPa. (c) Dari $y/(1-y) = 3{,}34\,x/(1-x)$ dan $y = 1 - x$ diperoleh $(1-x)/x = \sqrt{3{,}34}$, jadi $x = 0{,}354$, $y = 0{,}646$, dan $p = 6{,}95$ kPa.

**Memahami hasil.** Zat murni menguap seluruhnya pada satu tekanan. Campuran menguap di sepanjang rentang dari 8,25 sampai 5,85 kPa, dan komposisi kedua fasenya bergeser sepanjang jalan. Kedua batas itu adalah garis tebal dan kurva putus-putus pada Gambar 12.5.
:::

::: {.otak}
**Otak-atik · Labu yang tidak ditutup**

Botol bensin yang dibiarkan terbuka berhari-hari menjadi sukar dinyalakan. Tebak dahulu apa yang berubah, lalu pakai dua komponen sebagai model.

Komponen ringan memperoleh bagian lebih besar di uap, dan uap itu pergi. Cairan yang tersisa makin kaya komponen berat, sehingga tekanan uapnya turun. Pada campuran benzena dan toluena, tekanannya turun dari 8,25 kPa pada komposisi setara menuju 3,80 kPa. Parfum juga berubah aromanya karena alasan ini, sebab komponen yang mudah menguap pergi lebih dahulu.
:::

### Seberapa sering hukum ini berlaku?

Benzena dengan toluena, heksana dengan heptana, dan campuran isotop mengikuti garis Raoult dengan baik. Kebanyakan pasangan lain menyimpang. Aseton dan kloroform saling menarik lewat ikatan hidrogen, sehingga keduanya lebih sukar lepas dan tekanan uapnya berada di bawah garis. Etanol dan heksana berada di atas garis.

Pada semua contoh itu ada satu daerah yang tetap patuh. Bila A hampir murni, tekanan uapnya mendekati $x_\text{A}p_\text{A}^*$ juga pada larutan yang jauh dari ideal. Hampir semua tetangga molekul A di sana adalah A, sehingga peluang lepasnya sama dengan di dalam A murni. Zat asing yang sedikit itu hanya mengurangi banyaknya. Karena itu hukum Raoult dapat dipakai untuk **pelarut** pada larutan encer apa pun, termasuk larutan gula dan garam.

::: {.contoh}
**Contoh 12.12 · Satu di antara seratus**

Raoult menyatakan pada 1887 bahwa satu molekul zat bukan garam di dalam seratus molekul cairan menurunkan tekanan uap cairan itu dengan bagian yang hampir tetap, yaitu 0,0105. Bandingkan dengan (12.6).

**Perkiraan.** Satu dari sekitar seratus molekul adalah zat asing, jadi penurunannya sekitar 1%.

**Penyelesaian.** $x_\text{B} = 1/101 = 0{,}0099$. Tekanan pelarut menjadi $0{,}9901p_\text{A}^*$, jadi penurunan relatifnya 0,0099.

**Memahami hasil.** Selisihnya 6% dari penurunan itu, atau 0,06% dari tekanan uapnya. Yang penting bagi Raoult adalah bilangannya hampir sama untuk cairan yang sangat berbeda. Jenis zat terlarut dan jenis pelarut tidak muncul, hanya perbandingan jumlah molekulnya.
:::

::: {.kuis}
**Kuis cepat 12.2** Cairan A dan B yang ideal mempunyai tekanan uap murni yang sama. Bagaimana komposisi uapnya? Dapatkah keduanya dipisahkan dengan penyulingan?
:::
