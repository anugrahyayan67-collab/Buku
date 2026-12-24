<!-- PEMBUKA Bab 10 Edisi 1 -->
# Bab 10 Larutan Ideal dan Sifat Koligatif

Di negeri bermusim dingin, petugas jalan menaburkan garam di atas jalan yang membeku, dan es pun mencair walaupun suhu udara tetap di bawah nol. Di dapur, air yang diberi garam mendidih sedikit di atas 100 °C. Di rumah sakit, cairan infus harus mengandung tepat 0,9% NaCl. Dengan air yang lebih murni, sel darah merah menggembung dan pecah; dengan air yang lebih asin, sel mengerut. Di pabrik desalinasi, air laut ditekan sampai puluhan bar melewati membran agar menghasilkan air tawar.

Keempat gejala itu tampak tidak berhubungan, tetapi ternyata bersumber dari satu hal: **zat terlarut menurunkan potensial kimia pelarut**. Yang lebih mengejutkan, besarnya penurunan itu, dalam larutan encer, hanya bergantung pada **banyaknya** partikel zat terlarut, bukan pada jenisnya. Satu mol gula dan satu mol urea dalam satu kilogram air menurunkan titik beku dengan besar yang sama. Sifat-sifat yang hanya bergantung pada banyaknya partikel ini disebut **sifat koligatif**, dari kata Latin *colligatus*, "terikat bersama".

Di Bab 9 kita memperoleh potensial kimia gas dan menunjukkan (Contoh 9.10) bahwa bila potensial kimia satu komponen mengikuti bentuk $\mu^* + RT\ln x$, komponen lain juga harus demikian. Bab ini menunjukkan kapan bentuk itu berlaku, lewat hukum Raoult untuk pelarut dan hukum Henry untuk zat terlarut. Dari keduanya kita akan menurunkan keempat sifat koligatif: penurunan tekanan uap, kenaikan titik didih, penurunan titik beku, dan tekanan osmotik. Bab ditutup dengan larutan nyata, tempat fraksi mol diganti oleh **aktivitas**, "konsentrasi efektif" yang memainkan peran fugasitas bagi larutan.

::: {.strategi}
**Pertanyaan pembuka**

1. Apa yang membuat suatu larutan disebut ideal?
2. Mengapa uap di atas campuran benzena dan toluena lebih kaya benzena daripada cairannya?
3. Berapa banyak oksigen yang larut dalam air sungai, dan mengapa penyelam bisa terkena penyakit dekompresi?
4. Mengapa garam menaikkan titik didih dan menurunkan titik beku air?
5. Mengapa cairan infus harus 0,9% NaCl?
6. Bagaimana massa molar protein dapat diukur dengan tekanan osmotik?
7. Bagaimana menangani larutan yang tidak ideal?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Menghitung fungsi termodinamika pencampuran larutan ideal.
2. Memakai hukum Raoult untuk menghitung tekanan uap dan komposisi uap campuran ideal.
3. Memakai hukum Henry untuk menghitung kelarutan gas dan membedakan larutan ideal dari larutan encer ideal.
4. Menurunkan dan menghitung penurunan tekanan uap, kenaikan titik didih, dan penurunan titik beku.
5. Menurunkan persamaan van 't Hoff untuk tekanan osmotik dan memakainya untuk menentukan massa molar.
6. Menjelaskan aktivitas dan koefisien aktivitas serta menghitungnya dari data tekanan uap.
:::

::: {.mat}
**Prasyarat**

Dari Bab 9: potensial kimia, $\mu_\text{J} = \mu_\text{J}^\circ + RT\ln(p_\text{J}/p^\circ)$ untuk gas ideal, energi Gibbs pencampuran gas ideal, dan Contoh 9.10. Dari Bab 8: syarat kesetimbangan fasa $\mu(\alpha) = \mu(\beta)$ dan entalpi transisi. Dari Kimia Dasar: molalitas, molaritas, dan fraksi mol. Dari matematika: $\ln(1 - x) \approx -x$ untuk *x* kecil.
:::


## 10.1 Termodinamika pencampuran

Mulailah dari pertanyaan yang paling sederhana: apa yang terjadi pada energi Gibbs ketika dua cairan bercampur? Untuk gas ideal, jawabannya sudah kita peroleh di subbab 9.5. Molekul gas ideal tidak saling berinteraksi, sehingga pencampuran hanya menambah ketidakteraturan.

Molekul cairan, sebaliknya, selalu saling berinteraksi kuat; tanpa itu mereka tidak akan menjadi cairan. Tetapi bayangkan dua cairan yang molekul-molekulnya **sangat mirip**, seperti benzena dan toluena, atau heksana dan heptana. Molekul benzena dikelilingi molekul toluena merasakan hampir tepat gaya yang sama seperti bila dikelilingi molekul benzena lain. Bagi setiap molekul, tidak ada bedanya siapa tetangganya. Campuran seperti itu disebut **larutan ideal**.

Dalam larutan ideal, interaksi A–B sama dengan rata-rata interaksi A–A dan B–B. Akibatnya tidak ada kalor yang diserap atau dilepaskan ketika kedua cairan dicampur, dan volume tidak berubah. Yang berubah hanya ketidakteraturan susunan molekul, persis seperti pada gas ideal. Di Contoh 9.10 kita sudah melihat bahwa larutan seperti itu mempunyai potensial kimia

::: {.inti}
$$
\mu_\text{J}(l) = \mu_\text{J}^*(l) + RT\ln x_\text{J} . \qquad \text{(10.1)}
$$
**Potensial kimia komponen larutan ideal.** $\mu_\text{J}^*$ adalah potensial kimia cairan J murni pada suhu dan tekanan yang sama. Karena $x_\text{J} < 1$, potensial kimia setiap komponen dalam larutan lebih rendah daripada dalam keadaan murni.
:::

Subbab 10.2 akan menunjukkan dari mana (10.1) berasal secara percobaan. Untuk sekarang, kita pakai saja untuk menghitung energi Gibbs pencampuran. Penurunannya sama persis dengan subbab 9.5: sebelum dicampur $G = n_\text{A}\mu_\text{A}^* + n_\text{B}\mu_\text{B}^*$; sesudah dicampur $G = n_\text{A}(\mu_\text{A}^* + RT\ln x_\text{A}) + n_\text{B}(\mu_\text{B}^* + RT\ln x_\text{B})$. Selisihnya:

$$
\Delta_\text{mix}G = nRT\left(x_\text{A}\ln x_\text{A} + x_\text{B}\ln x_\text{B}\right) , \qquad \Delta_\text{mix}S = -nR\left(x_\text{A}\ln x_\text{A} + x_\text{B}\ln x_\text{B}\right) , \qquad \Delta_\text{mix}H = 0 , \qquad \Delta_\text{mix}V = 0 . \qquad \text{(10.2)}
$$

Rumus-rumus ini identik dengan gas ideal, tetapi alasannya berbeda. Pada gas ideal, $\Delta_\text{mix}H = 0$ karena tidak ada interaksi sama sekali. Pada larutan ideal, interaksinya ada dan kuat, tetapi **sama** untuk semua pasangan molekul, sehingga mengganti tetangga tidak mengubah energi.

Gambar 10.1 (kiri) memperlihatkan fungsi-fungsi ini per mol dalam satuan *RT*. Energi Gibbs pencampuran selalu negatif dan paling negatif pada campuran setara, $-RT\ln2 = -1{,}72$ kJ mol⁻¹ pada 25 °C; kurvanya sangat curam di dekat zat murni, sehingga sedikit saja zat lain selalu larut. Bila pencampuran juga menyerap kalor (panel kanan, dengan $\Delta_\text{mix}H$ model larutan reguler yang akan dibahas di subbab 10.7), kurva itu terangkat di tengah, dan untuk β > 2 ia mempunyai dua minimum: campuran memisah menjadi dua lapisan (subbab 11.5).

![Gambar 10.1 Kiri: energi Gibbs, entropi (sebagai $T\Delta_\text{mix}S$), dan entalpi pencampuran per mol larutan ideal, dalam satuan *RT*. Kanan: energi Gibbs pencampuran bila $\Delta_\text{mix}H = \beta RTx_\text{A}x_\text{B}$. Untuk β > 2 kurvanya mempunyai dua minimum, tanda campuran memisah menjadi dua lapisan.](fig/b10-campur.png){width=94%}

::: {.contoh}
**Contoh 10.1 · Mencampur benzena dan toluena**

Hitung $\Delta_\text{mix}G$, $\Delta_\text{mix}S$, dan $\Delta_\text{mix}H$ bila 1,00 mol benzena dicampur dengan 1,00 mol toluena pada 25 °C. Anggap larutannya ideal.

**Penyelesaian.** Dengan $x = 0{,}500$ untuk keduanya dan *n* = 2,00 mol:
$$
\Delta_\text{mix}G = (2{,}00)(8{,}314)(298{,}15)(2)(0{,}500\ln0{,}500) = -3{,}44\ \text{kJ} ,
$$
$$
\Delta_\text{mix}S = -(2{,}00)(8{,}314)(2)(0{,}500\ln0{,}500) = +11{,}5\ \text{J K}^{-1} , \qquad \Delta_\text{mix}H = 0 .
$$

**Memahami hasil.** Pencampuran spontan sepenuhnya karena entropi. Pengukuran kalorimetri yang teliti memberi $\Delta_\text{mix}H$ benzena–toluena sekitar +0,03 kJ untuk campuran ini, seratus kali lebih kecil daripada $T\Delta_\text{mix}S$. Itulah sebabnya benzena–toluena sering dipakai sebagai contoh baku larutan yang hampir ideal.
:::

Bagaimana dengan cairan yang **tidak** bercampur, seperti minyak dan air? Untuk campuran itu, $\Delta_\text{mix}H$ sangat positif: molekul air harus memutuskan sebagian ikatan hidrogennya untuk memberi tempat bagi molekul minyak yang tidak dapat membentuk ikatan hidrogen. Bila $\Delta_\text{mix}H$ melebihi $T\Delta_\text{mix}S$, $\Delta_\text{mix}G$ positif dan kedua cairan memilih tetap terpisah. Larutan ideal selalu bercampur dalam segala perbandingan; larutan nyata dapat bercampur sebagian saja. Bab 11 akan membahas campuran yang bercampur sebagian.

::: {.kuis}
**Kuis cepat 10.1** Apakah larutan ideal dapat dibuat dari air dan etanol? Pakai hasil Bab 9 tentang volume campuran untuk menjawab.
:::


## 10.2 Hukum Raoult dan larutan ideal

Pada akhir abad ke-19, François-Marie Raoult mengukur tekanan uap berbagai larutan dan menemukan pola sederhana. Untuk campuran cairan yang mirip, tekanan parsial uap setiap komponen sebanding dengan fraksi molnya di dalam cairan:

::: {.inti}
$$
p_\text{A} = x_\text{A}\,p_\text{A}^* . \qquad \text{(10.3)}
$$
**Hukum Raoult.** $p_\text{A}^*$ adalah tekanan uap A murni pada suhu yang sama. Larutan yang memenuhi hukum ini untuk semua komponen dan pada semua komposisi disebut **larutan ideal**.
:::

Gambaran molekulnya sederhana. Laju molekul A lepas dari permukaan cairan sebanding dengan banyaknya molekul A di permukaan, yaitu dengan $x_\text{A}$, sedangkan laju pengembunannya sebanding dengan tekanan parsial A di dalam uap. Bila setiap molekul A terikat sama kuatnya pada tetangga apa pun, peluangnya untuk lepas tidak berubah oleh pencampuran; hanya banyaknya yang berubah. Kesetimbangan tercapai ketika tekanan uapnya turun sebanding dengan fraksi mol.

Dari hukum Raoult, rumus (10.1) langsung diperoleh. Pada kesetimbangan antara larutan dan uapnya, potensial kimia A di kedua fasa sama:
$$
\mu_\text{A}(l) = \mu_\text{A}(g) = \mu_\text{A}^\circ + RT\ln\frac{p_\text{A}}{p^\circ} .
$$
Untuk A murni, dengan cara yang sama, $\mu_\text{A}^*(l) = \mu_\text{A}^\circ + RT\ln(p_\text{A}^*/p^\circ)$. Kurangkan keduanya:
$$
\mu_\text{A}(l) = \mu_\text{A}^*(l) + RT\ln\frac{p_\text{A}}{p_\text{A}^*} . \qquad \text{(10.4)}
$$
Persamaan (10.4) berlaku untuk **larutan apa pun**, ideal atau tidak, selama uapnya ideal. Untuk larutan ideal, hukum Raoult memberi $p_\text{A}/p_\text{A}^* = x_\text{A}$, dan (10.4) menjadi (10.1). Jadi hukum Raoult adalah wajah percobaan dari rumus potensial kimia larutan ideal. Tekanan uap adalah "jendela" untuk melihat potensial kimia zat di dalam cairan.

Untuk campuran dua komponen yang keduanya mengikuti hukum Raoult, tekanan uap total adalah

$$
p = p_\text{A} + p_\text{B} = x_\text{A}p_\text{A}^* + x_\text{B}p_\text{B}^* = p_\text{B}^* + (p_\text{A}^* - p_\text{B}^*)x_\text{A} , \qquad \text{(10.5)}
$$

garis lurus dari $p_\text{B}^*$ ke $p_\text{A}^*$. Gambar 10.2 memperlihatkannya untuk benzena dan toluena.

![Gambar 10.2 Tekanan uap campuran benzena–toluena pada 25 °C menurut hukum Raoult. Tekanan parsial setiap komponen (garis putus-putus) sebanding dengan fraksi molnya; tekanan total (garis tebal) adalah jumlahnya.](fig/b10-raoult.png){width=72%}

::: {.contoh}
**Contoh 10.2 · Uap di atas campuran benzena–toluena**

Pada 25 °C, tekanan uap benzena murni 12,7 kPa dan toluena murni 3,79 kPa. Untuk cairan dengan $x_\text{benzena} = 0{,}400$, hitung tekanan parsial setiap komponen, tekanan total, dan fraksi mol benzena di dalam uap.

**Penyelesaian.** Dari (10.3):
$$
p_\text{benzena} = (0{,}400)(12{,}7) = 5{,}08\ \text{kPa} , \qquad p_\text{toluena} = (0{,}600)(3{,}79) = 2{,}27\ \text{kPa} ,
$$
sehingga *p* = 7,35 kPa. Menurut hukum Dalton, fraksi mol dalam uap adalah perbandingan tekanan parsial terhadap tekanan total:
$$
y_\text{benzena} = \frac{5{,}08}{7{,}35} = 0{,}691 .
$$

**Memahami hasil.** Cairan berisi 40% benzena, tetapi uapnya 69% benzena. Komponen yang lebih mudah menguap selalu lebih banyak di dalam uap. Bila uap ini diembunkan lalu diuapkan lagi, uap kedua berisi 88% benzena. Pengulangan langkah penguapan dan pengembunan inilah prinsip **distilasi fraksional**, yang akan kita bahas dengan diagram fasa di Bab 11.
:::

::: {.contoh}
**Contoh 10.3 · Titik didih campuran**

Pada 1 atm (101,3 kPa), benzena mendidih pada 80,1 °C dan toluena pada 110,6 °C. Pada 90,0 °C, tekanan uap benzena murni 136,1 kPa dan toluena murni 54,2 kPa. Berapa komposisi cairan yang mendidih pada 90,0 °C di bawah 1 atm, dan berapa komposisi uap pertama yang terbentuk?

**Penyelesaian.** Cairan mendidih bila tekanan uap totalnya sama dengan tekanan luar. Dari (10.5):
$$
101{,}3 = 54{,}2 + (136{,}1 - 54{,}2)x_\text{benzena} \quad\Rightarrow\quad x_\text{benzena} = \frac{47{,}1}{81{,}9} = 0{,}575 .
$$
Uap: $y_\text{benzena} = (0{,}575)(136{,}1)/101{,}3 = 0{,}773$.

**Memahami hasil.** Campuran mendidih pada suhu di antara titik didih kedua komponen, dan suhu didihnya bergantung pada komposisi. Berbeda dari zat murni, campuran tidak mendidih pada satu suhu tetap: ketika benzena lebih banyak menguap, cairan yang tersisa makin kaya toluena, dan suhu didihnya terus naik.
:::

Bagaimana kita tahu suatu larutan ideal? Ujinya langsung dari percobaan: ukur tekanan uap setiap komponen pada beberapa komposisi, dan periksa apakah hasilnya terletak pada garis lurus Raoult. Hanya sedikit pasangan cairan yang mengikutinya dengan baik, yaitu pasangan yang molekulnya serupa ukuran dan sifat kimianya. Kebanyakan campuran menyimpang, ke atas (tekanan uap lebih besar, karena molekul A dan B saling "tidak suka") atau ke bawah (tekanan uap lebih kecil, karena A dan B saling menarik lebih kuat daripada sesamanya). Penyimpangan ini dibahas di subbab 10.7.

::: {.kuis}
**Kuis cepat 10.2** Dalam Contoh 10.2, mengapa fraksi mol toluena di dalam uap lebih kecil daripada di dalam cairan?
:::


## 10.3 Hukum Henry dan larutan encer ideal

Hukum Raoult berlaku baik untuk cairan yang mirip. Bagaimana dengan larutan yang zat terlarutnya sangat berbeda dari pelarut, seperti oksigen dalam air, atau garam dalam air? Di sini terjadi sesuatu yang menarik.

William Henry, pada 1803, menemukan bahwa banyaknya gas yang larut dalam cairan sebanding dengan tekanan parsial gas itu di atas cairan. Dalam bahasa tekanan uap: untuk zat terlarut B dalam larutan encer, tekanan parsial B di atas larutan juga sebanding dengan fraksi molnya, tetapi tetapan kesebandingannya **bukan** tekanan uap B murni:

::: {.inti}
$$
p_\text{B} = x_\text{B}\,K_\text{B} . \qquad \text{(10.6)}
$$
**Hukum Henry.** $K_\text{B}$ adalah tetapan Henry, yang bergantung pada zat terlarut, pelarut, dan suhu. Hukum ini berlaku untuk zat terlarut dalam larutan encer.
:::

Mengapa tetapannya berbeda? Dalam larutan encer, setiap molekul B dikelilingi hampir seluruhnya oleh molekul pelarut A, bukan oleh molekul B lain. Kecenderungannya untuk lepas ke uap ditentukan oleh interaksi B–A, yang dapat jauh lebih lemah atau lebih kuat daripada interaksi B–B di dalam B murni. Selama larutan cukup encer, lingkungan setiap molekul B tetap sama, yaitu "lautan A", sehingga tekanan uapnya tetap sebanding dengan $x_\text{B}$, tetapi dengan tetapan $K_\text{B}$ yang mencerminkan lingkungan itu.

Sementara itu, pelarut dalam larutan encer hampir murni: setiap molekul A dikelilingi oleh molekul A lain, kecuali sebagian kecil yang bertetangga dengan B. Pelarut karenanya mengikuti hukum Raoult. Larutan yang zat terlarutnya mengikuti hukum Henry dan pelarutnya mengikuti hukum Raoult disebut **larutan encer ideal**. Gambar 10.3 memperlihatkan kedua batas itu pada satu larutan nyata.

![Gambar 10.3 Tekanan uap B dalam larutan nyata yang menyimpang positif dari hukum Raoult (skematis). Ketika B hampir murni ($x_\text{B} \to 1$), kurva menyinggung garis Raoult. Ketika B sangat encer ($x_\text{B} \to 0$), kurva menyinggung garis Henry dengan kemiringan $K_\text{B}$.](fig/b10-henry.png){width=72%}

::: {.contoh}
**Contoh 10.4 · Oksigen untuk ikan**

Tetapan Henry O₂ dalam air pada 25 °C adalah $4{,}34 \times 10^4$ bar (berbasis fraksi mol). Hitung kelarutan O₂ dalam air yang bersentuhan dengan udara ($p_{\text{O}_2} = 0{,}21$ bar), dalam mol kg⁻¹ dan mg L⁻¹.

**Penyelesaian.** Dari (10.6): $x_{\text{O}_2} = 0{,}21/(4{,}34 \times 10^4) = 4{,}84 \times 10^{-6}$. Satu kilogram air berisi 55,51 mol, dan karena larutan sangat encer, $n_{\text{O}_2} \approx x_{\text{O}_2} \times 55{,}51 = 2{,}69 \times 10^{-4}$ mol. Dalam satu liter (praktis satu kilogram): $(2{,}69 \times 10^{-4})(32{,}00 \times 10^3)$ mg = 8,6 mg L⁻¹.

**Memahami hasil.** Nilai terukurnya 8,3 mg L⁻¹. Ini adalah **oksigen terlarut** (DO) air jenuh pada 25 °C, salah satu ukuran utama mutu air. Ikan memerlukan sekitar 5 mg L⁻¹; di bawah 2 mg L⁻¹ kebanyakan ikan mati. Kelarutan gas turun bila suhu naik, sehingga pada musim kemarau yang panas, sungai yang tercemar bahan organik (yang menghabiskan oksigen untuk diuraikan) dapat mengalami kematian ikan massal.
:::

Tetapan Henry yang besar berarti gas sukar larut: diperlukan tekanan besar untuk melarutkan sedikit gas. O₂ dan N₂ mempunyai tetapan besar karena molekulnya nonpolar dan tidak bereaksi dengan air. CO₂ jauh lebih mudah larut, sekitar 26 kali lebih banyak per bar daripada O₂, karena molekulnya berinteraksi lebih kuat dengan air dan sebagian bereaksi membentuk asam karbonat.

::: {.contoh}
**Contoh 10.5 · Mengapa minuman bersoda berbuih**

Minuman bersoda dibotolkan di bawah tekanan CO₂ sekitar 4,0 bar. Tetapan Henry CO₂ dalam air pada 25 °C adalah $1{,}67 \times 10^3$ bar. (a) Berapa gram CO₂ yang larut per liter? (b) Berapa yang larut bila minuman dibiarkan terbuka sampai setimbang dengan udara ($p_{\text{CO}_2} = 4{,}2 \times 10^{-4}$ bar)?

**Penyelesaian.** (a) $x = 4{,}0/1670 = 2{,}40 \times 10^{-3}$; banyaknya per kg air $(2{,}40 \times 10^{-3})(55{,}51) = 0{,}133$ mol, atau $(0{,}133)(44{,}01) = 5{,}9$ g L⁻¹.

(b) Tekanannya hampir sepuluh ribu kali lebih kecil, sehingga kelarutannya juga: $5{,}9 \times (4{,}2 \times 10^{-4}/4{,}0) = 6{,}1 \times 10^{-4}$ g L⁻¹, atau sekitar 0,6 mg L⁻¹.

**Memahami hasil.** Ketika tutup botol dibuka, hampir seluruh 5,9 g CO₂ "berlebih" dan harus keluar. Ia keluar lewat gelembung yang tumbuh pada goresan dan butir debu di dinding gelas, tempat inti gelembung mudah terbentuk, seperti inti es pada air dingin-lewat di Bab 8. Minuman yang "basi" adalah minuman yang sudah mencapai kesetimbangan dengan udara.
:::

::: {.terapan}
**Penyakit dekompresi.** Pada kedalaman 30 m, tekanan total di paru-paru penyelam sekitar 4 bar, dan tekanan parsial N₂ sekitar 3,2 bar. Menurut hukum Henry, darah dan jaringan perlahan-lahan menyerap N₂ empat kali lebih banyak daripada di permukaan. Bila penyelam naik terlalu cepat, tekanan turun lebih cepat daripada N₂ dapat keluar lewat paru-paru, dan N₂ berlebih membentuk gelembung di dalam darah dan sendi, seperti buih minuman bersoda. Dengan tetapan Henry N₂ dalam air ($8{,}68 \times 10^4$ bar pada 25 °C) sebagai pendekatan, kelebihan N₂ per liter darah sekitar $1{,}5 \times 10^{-3}$ mol, yang pada suhu tubuh dan tekanan 1 bar menempati sekitar 40 mL gas. Gejalanya, yang disebut *the bends*, berkisar dari nyeri sendi sampai kelumpuhan. Pencegahannya adalah naik perlahan dengan berhenti di beberapa kedalaman, supaya N₂ sempat keluar lewat paru-paru.
:::

Larutan encer ideal mempunyai rumus potensial kimia yang mirip dengan (10.1), tetapi dengan keadaan acuan yang berbeda. Untuk zat terlarut, dari (10.4) dengan $p_\text{B} = x_\text{B}K_\text{B}$:

$$
\mu_\text{B} = \mu_\text{B}^\circ + RT\ln\frac{K_\text{B}}{p^\circ} + RT\ln x_\text{B} = \mu_\text{B}^\dagger + RT\ln x_\text{B} . \qquad \text{(10.7)}
$$

Bentuknya sama, tetapi $\mu_\text{B}^\dagger$ **bukan** potensial kimia B murni. Ia adalah potensial kimia B dalam keadaan hipotetis: B murni yang setiap molekulnya tetap merasakan lingkungan seperti dalam larutan sangat encer. Keadaan ini tidak pernah ada, tetapi seperti gas ideal hipotetis di Bab 9, ia memberikan titik acuan yang jelas. Dalam praktik, kimiawan lebih sering memakai molalitas $b_\text{B}$ atau konsentrasi molar $c_\text{B}$ daripada fraksi mol, dan keadaan standarnya dipilih $b^\circ = 1$ mol kg⁻¹ atau $c^\circ = 1$ mol L⁻¹:

$$
\mu_\text{B} = \mu_\text{B}^\circ + RT\ln\frac{b_\text{B}}{b^\circ} . \qquad \text{(10.8)}
$$

Pergantian dari $x_\text{B}$ ke $b_\text{B}$ sah karena dalam larutan encer $x_\text{B} \approx b_\text{B}M_\text{A}$, dengan $M_\text{A}$ massa molar pelarut dalam kg mol⁻¹. Maka $RT\ln x_\text{B} = RT\ln(b_\text{B}/b^\circ) + RT\ln(M_\text{A}b^\circ)$, dan suku terakhir, yang tetap, digabungkan ke dalam $\mu_\text{B}^\circ$ yang baru.

Rumus (10.8) adalah bentuk yang akan kita pakai untuk zat terlarut dalam kesetimbangan kimia (Bab 12) dan sel elektrokimia (Bab 13). Ia berlaku untuk larutan encer ideal; untuk larutan nyata, $b_\text{B}/b^\circ$ diganti aktivitas (subbab 10.7).

::: {.awas}
**Banyak satuan tetapan Henry.** Tetapan Henry ditabelkan dalam berbagai bentuk: berbasis fraksi mol (bar, seperti di bab ini), berbasis molalitas (bar kg mol⁻¹), atau sebagai kebalikannya, kelarutan per tekanan (mol L⁻¹ bar⁻¹). Nilai O₂ dalam air pada 25 °C, misalnya, adalah $4{,}34 \times 10^4$ bar, atau 782 bar kg mol⁻¹, atau $1{,}3 \times 10^{-3}$ mol L⁻¹ bar⁻¹. Selalu periksa satuan sebelum memakai tabel.
:::

::: {.kuis}
**Kuis cepat 10.3** Dalam larutan encer O₂ dalam air, komponen mana yang mengikuti hukum Raoult, dan mana yang mengikuti hukum Henry?
:::


## 10.4 Penurunan tekanan uap

Kini kita siap untuk sifat koligatif. Pandanglah larutan encer zat terlarut B yang **tidak mudah menguap**, seperti gula atau garam, dalam pelarut A. Uap di atas larutan hanya berisi A. Menurut hukum Raoult, tekanan uap larutan adalah $p = x_\text{A}p_\text{A}^* = (1 - x_\text{B})p_\text{A}^*$, sehingga penurunannya dibandingkan pelarut murni adalah

::: {.inti}
$$
\Delta p = p_\text{A}^* - p = x_\text{B}\,p_\text{A}^* . \qquad \text{(10.9)}
$$
**Penurunan tekanan uap.** Penurunan relatif $\Delta p/p_\text{A}^*$ sama dengan fraksi mol zat terlarut, apa pun jenisnya.
:::

Di sinilah sifat koligatif menampakkan wajahnya. Persamaan (10.9) tidak memuat satu pun sifat zat terlarut selain banyaknya. Satu mol sukrosa, satu mol urea, atau satu mol gliserol dalam jumlah air yang sama menurunkan tekanan uap dengan besar yang sama. Untuk zat yang terurai menjadi ion, yang dihitung adalah banyaknya **partikel**: satu mol NaCl yang terurai sempurna memberi dua mol partikel.

Mengapa zat terlarut menurunkan tekanan uap? Penjelasan yang sering dijumpai, bahwa molekul zat terlarut "menutupi" sebagian permukaan sehingga lebih sedikit molekul pelarut yang dapat lepas, menyesatkan: penurunan yang sama terjadi walaupun zat terlarut tidak berkumpul di permukaan. Penjelasan yang benar adalah entropi. Larutan lebih tidak teratur daripada pelarut murni. Bila pelarut menguap dari larutan, keteraturan "hilang" di uap dan "bertambah" di larutan yang makin pekat; bila menguap dari pelarut murni, tidak ada pertambahan keteraturan semacam itu di cairan. Dengan kata lain, potensial kimia pelarut dalam larutan lebih rendah, $\mu_\text{A} = \mu_\text{A}^* + RT\ln x_\text{A}$, sehingga kecenderungannya untuk lepas ke uap lebih kecil. Seluruh sifat koligatif berasal dari penurunan μ pelarut ini, yang untuk larutan encer bernilai

$$
\mu_\text{A} - \mu_\text{A}^* = RT\ln(1 - x_\text{B}) \approx -RT\,x_\text{B} . \qquad \text{(10.10)}
$$

Gambar 10.4 merangkum akibat penurunan ini pada diagram fasa air. Kurva tekanan uap larutan terletak di bawah kurva air murni pada setiap suhu (Δ*p*). Karena itu larutan baru mencapai 1 atm pada suhu yang lebih tinggi (kenaikan titik didih), dan kurvanya memotong kurva sublimasi es pada suhu yang lebih rendah (penurunan titik beku). Ketiga sifat koligatif pertama ternyata adalah satu gejala yang dilihat dari tiga sisi. Penurunan titik beku lebih besar daripada kenaikan titik didih karena kurva sublimasi es dan kurva penguapan cairan berpotongan dengan sudut kecil, sehingga pergeseran kecil pada kurva cairan menggeser titik potongnya jauh.

![Gambar 10.4 Diagram fasa air di sekitar titik tripel dan titik didih (skala tekanan logaritmik), dengan kurva tekanan uap larutan berfraksi mol air 0,90 (dibesar-besarkan agar terlihat). Penurunan tekanan uap Δ*p* menggeser titik didih naik dan titik beku turun.](fig/b10-koligatif.png){width=84%}

::: {.contoh}
**Contoh 10.6 · Air gula dan air laut**

(a) Hitung penurunan tekanan uap dan penurunan potensial kimia air bila 1,00 mol sukrosa dilarutkan dalam 1,000 kg air pada 25 °C ($p_\text{A}^* = 3{,}169$ kPa). (b) Air laut mengandung sekitar 1,09 mol partikel terlarut (ion dan molekul) per kilogram air. Hitung penurunan potensial kimia airnya.

**Penyelesaian.** (a) 1,000 kg air berisi 55,51 mol, sehingga $x_\text{B} = 1{,}00/56{,}51 = 0{,}0177$. Dari (10.9): $\Delta p = (0{,}0177)(3{,}169) = 0{,}0561$ kPa. Dari (10.10): $\Delta\mu = RT\ln(1 - 0{,}0177) = (2479)(-0{,}0179) = -44{,}3$ J mol⁻¹.

(b) $x_\text{air} = 55{,}51/(55{,}51 + 1{,}09) = 0{,}9807$, sehingga $\Delta\mu = (2479)\ln0{,}9807 = -48{,}2$ J mol⁻¹.

**Memahami hasil.** Hasil (b) adalah selisih potensial kimia yang kita pakai di Contoh 9.7 untuk menghitung tekanan osmotik air laut (di sana 47,5 J mol⁻¹; selisih kecil itu datang dari penyimpangan air laut dari keidealan). Larutan gula yang cukup pekat pun hanya menurunkan tekanan uap air kurang dari 2%. Penurunannya kecil, tetapi seperti yang akan kita lihat, akibatnya pada titik beku dan tekanan osmotik sangat terasa.
:::

Penurunan tekanan uap memberi cara menentukan massa molar zat terlarut yang tidak menguap: ukur Δ*p*, hitung $x_\text{B}$, lalu hitung banyaknya mol dari massa yang ditimbang.

::: {.contoh}
**Contoh 10.7 · Massa molar dari tekanan uap**

Sebanyak 10,0 g zat tak dikenal yang tidak menguap dilarutkan dalam 100 g benzena. Pada 25 °C, tekanan uap turun dari 12,70 kPa menjadi 12,40 kPa. Tentukan massa molar zat itu.

**Penyelesaian.** $x_\text{B} = \Delta p/p_\text{A}^* = 0{,}30/12{,}70 = 0{,}0236$. Banyaknya benzena $100/78{,}11 = 1{,}280$ mol. Dari $x_\text{B} = n_\text{B}/(n_\text{A} + n_\text{B})$:
$$
n_\text{B} = \frac{x_\text{B}\,n_\text{A}}{1 - x_\text{B}} = \frac{(0{,}0236)(1{,}280)}{0{,}9764} = 0{,}0310\ \text{mol} , \qquad M = \frac{10{,}0\ \text{g}}{0{,}0310\ \text{mol}} = 323\ \text{g mol}^{-1} .
$$

**Memahami hasil.** Ketelitian cara ini dibatasi oleh pengukuran Δ*p* yang kecil: kesalahan 0,01 kPa pada selisih 0,30 kPa sudah memberi kesalahan 3% pada massa molar. Karena itu, untuk penentuan massa molar, penurunan titik beku dan terutama tekanan osmotik lebih disukai, seperti yang akan kita lihat.
:::

::: {.kuis}
**Kuis cepat 10.4** Larutan 0,1 mol kg⁻¹ glukosa dan larutan 0,1 mol kg⁻¹ NaCl dalam air. Mana yang tekanan uapnya lebih rendah? Kira-kira berapa kali lipat penurunannya?
:::


## 10.5 Kenaikan titik didih dan penurunan titik beku

Gambar 10.5 memperlihatkan akibat penurunan potensial kimia pelarut dalam satu pandangan. Garis-garis pada gambar itu adalah potensial kimia pelarut dalam fasa padat, cair, dan gas terhadap suhu, seperti Gambar 7.1. Zat terlarut tidak larut dalam padatan (yang membeku adalah pelarut murni) dan tidak menguap, sehingga hanya garis cairan yang turun, sebesar $RT\ln x_\text{A}$. Akibatnya, titik potong cairan dengan gas bergeser ke kanan (titik didih naik), dan titik potong cairan dengan padatan bergeser ke kiri (titik beku turun).

![Gambar 10.5 Potensial kimia pelarut terhadap suhu (skematis). Zat terlarut menurunkan potensial kimia cairan (garis putus-putus) tetapi tidak mengubah padatan dan gas. Titik potong dengan gas bergeser ke suhu lebih tinggi (kenaikan titik didih) dan titik potong dengan padatan bergeser ke suhu lebih rendah (penurunan titik beku). Kemiringan garis padat lebih kecil daripada gas, sehingga pergeseran titik beku lebih besar.](fig/b10-muT.png){width=72%}

Gambar itu juga menjelaskan mengapa penurunan titik beku lebih besar daripada kenaikan titik didih. Garis padat hampir sejajar dengan garis cair (selisih entropinya kecil), sehingga penurunan kecil pada garis cair menggeser titik potongnya jauh. Garis gas jauh lebih curam, sehingga titik potongnya bergeser sedikit.

### Menurunkan rumusnya

Mari kita hitung kenaikan titik didih. Pada titik didih larutan *T*, pelarut di dalam larutan setimbang dengan uap pelarut murni pada 1 atm:
$$
\mu_\text{A}^*(g) = \mu_\text{A}^*(l) + RT\ln x_\text{A} \quad\Rightarrow\quad \ln x_\text{A} = \frac{\mu_\text{A}^*(g) - \mu_\text{A}^*(l)}{RT} = \frac{\Delta_\text{vap}G}{RT} .
$$
Pada pelarut murni ($x_\text{A} = 1$, $\ln x_\text{A} = 0$), suhu ini adalah titik didih normal $T^*$. Untuk mengetahui bagaimana *T* bergeser ketika $x_\text{A}$ turun, turunkan terhadap *T* memakai persamaan Gibbs–Helmholtz (7.12), $d(\Delta G/T)/dT = -\Delta H/T^2$:
$$
\frac{d\ln x_\text{A}}{dT} = -\frac{\Delta_\text{vap}H}{RT^2} .
$$
Integralkan dari pelarut murni ($x_\text{A} = 1$, $T^*$) ke larutan ($x_\text{A}$, *T*), dengan $\Delta_\text{vap}H$ dianggap tetap:
$$
\ln x_\text{A} = \frac{\Delta_\text{vap}H}{R}\left(\frac{1}{T} - \frac{1}{T^*}\right) .
$$
Untuk larutan encer, $\ln x_\text{A} = \ln(1 - x_\text{B}) \approx -x_\text{B}$, dan karena *T* sangat dekat dengan $T^*$, $1/T - 1/T^* \approx -\Delta T/T^{*2}$. Maka $x_\text{B} = \Delta_\text{vap}H\,\Delta T/RT^{*2}$, atau $\Delta T = (RT^{*2}/\Delta_\text{vap}H)x_\text{B}$.

Dalam larutan encer, $x_\text{B} \approx n_\text{B}/n_\text{A} = b_\text{B}M_\text{A}$, dengan $b_\text{B}$ molalitas dan $M_\text{A}$ massa molar pelarut dalam kg mol⁻¹. Penurunan untuk titik beku sama persis, dengan $\Delta_\text{fus}H$ menggantikan $\Delta_\text{vap}H$ dan tanda yang berlawanan. Hasilnya:

::: {.inti}
$$
\Delta T_\text{b} = K_\text{b}\,b_\text{B} , \quad K_\text{b} = \frac{RT_\text{b}^{*2}M_\text{A}}{\Delta_\text{vap}H} ; \qquad \Delta T_\text{f} = K_\text{f}\,b_\text{B} , \quad K_\text{f} = \frac{RT_\text{f}^{*2}M_\text{A}}{\Delta_\text{fus}H} . \qquad \text{(10.11)}
$$
**Kenaikan titik didih dan penurunan titik beku.** $K_\text{b}$ (tetapan ebulioskopik) dan $K_\text{f}$ (tetapan krioskopik) hanya bergantung pada pelarut. Untuk elektrolit, $b_\text{B}$ adalah molalitas total partikel.
:::

Perhatikan apa yang **tidak** ada dalam (10.11): tidak ada sifat zat terlarut selain banyaknya. Semua informasi tentang zat terlarut sudah hilang dalam pendekatan larutan encer, karena satu-satunya cara zat terlarut berpengaruh adalah lewat entropi pencampuran $RT\ln x_\text{A}$, yang hanya bergantung pada jumlah partikel.

::: {.contoh}
**Contoh 10.8 · Tetapan krioskopik dan ebulioskopik air**

Hitung $K_\text{f}$ dan $K_\text{b}$ air dari $\Delta_\text{fus}H = 6{,}01$ kJ mol⁻¹ pada 273,15 K dan $\Delta_\text{vap}H = 40{,}66$ kJ mol⁻¹ pada 373,15 K.

**Penyelesaian.** Dengan $M_\text{A} = 0{,}018\,015$ kg mol⁻¹:
$$
K_\text{f} = \frac{(8{,}314)(273{,}15)^2(0{,}018\,015)}{6010} = 1{,}86\ \text{K kg mol}^{-1} , \qquad K_\text{b} = \frac{(8{,}314)(373{,}15)^2(0{,}018\,015)}{40\,660} = 0{,}513\ \text{K kg mol}^{-1} .
$$

**Memahami hasil.** Kedua nilai sama dengan yang tercantum di tabel Kimia Dasar, yang kini kita ketahui asal-usulnya. $K_\text{f}$ air tiga setengah kali $K_\text{b}$-nya, karena $\Delta_\text{fus}H$ jauh lebih kecil daripada $\Delta_\text{vap}H$, walaupun $T_\text{f}^{*2}$ juga lebih kecil. Angka ini memberi besaran pada penjelasan grafis Gambar 10.5.
:::

Tabel 10.1 mengumpulkan tetapan beberapa pelarut. Pelarut dengan titik leleh tinggi dan entalpi peleburan kecil mempunyai $K_\text{f}$ besar. Kamper adalah contoh ekstrem: penurunan titik bekunya dua puluh kali lebih besar daripada air untuk molalitas yang sama, sehingga ia dipakai untuk menentukan massa molar dengan alat sederhana (**metode Rast**).

Tabel 10.1 Tetapan krioskopik dan ebulioskopik beberapa pelarut.

| Pelarut | $T_\text{f}^*$ (°C) | $K_\text{f}$ (K kg mol⁻¹) | $T_\text{b}^*$ (°C) | $K_\text{b}$ (K kg mol⁻¹) |
|---|---|---|---|---|
| air | 0,0 | 1,86 | 100,0 | 0,51 |
| asam asetat | 16,6 | 3,90 | 118,1 | 3,07 |
| benzena | 5,5 | 5,12 | 80,1 | 2,53 |
| sikloheksana | 6,5 | 20,0 | 80,7 | 2,79 |
| kamper | 178,8 | 37,7 | 207,4 | 5,61 |

::: {.contoh}
**Contoh 10.9 · Metode Rast**

Sebanyak 0,100 g senyawa organik dilarutkan dalam 5,00 g kamper cair, dan titik beku campuran turun 5,0 K dibandingkan kamper murni. Tentukan massa molar senyawa itu.

**Penyelesaian.** Dari (10.11): $b_\text{B} = \Delta T_\text{f}/K_\text{f} = 5{,}0/37{,}7 = 0{,}133$ mol kg⁻¹. Banyaknya mol dalam 5,00 g kamper: $(0{,}133)(0{,}005\,00) = 6{,}63 \times 10^{-4}$ mol. Maka $M = 0{,}100/(6{,}63 \times 10^{-4}) = 151$ g mol⁻¹.

**Memahami hasil.** Dengan air, sampel yang sama dalam 5,00 g pelarut hanya menurunkan titik beku 0,25 K, sulit diukur dengan termometer biasa. Kamper membuat penurunannya cukup besar untuk diukur dengan alat titik leleh di laboratorium organik. Cara ini praktis untuk senyawa yang larut dalam kamper dan stabil pada 180 °C.
:::

::: {.contoh}
**Contoh 10.10 · Antibeku radiator**

Cairan pendingin radiator dibuat dengan mencampur 300 g etilena glikol (HOCH₂CH₂OH, *M* = 62,07 g mol⁻¹) dengan 700 g air. Taksir titik bekunya dengan (10.11).

**Penyelesaian.** $b = (300/62{,}07)/0{,}700 = 6{,}90$ mol kg⁻¹. $\Delta T_\text{f} = (1{,}86)(6{,}90) = 12{,}8$ K. Titik beku sekitar −12,8 °C.

**Memahami hasil.** Titik beku terukur campuran 30% massa ini sekitar −15 °C. Pada molalitas setinggi ini larutan sudah jauh dari encer ideal: glikol dan air membentuk ikatan hidrogen yang kuat satu sama lain, sehingga potensial kimia air turun lebih banyak daripada yang diramalkan oleh fraksi mol saja. Rumus (10.11) memberi arah dan besar yang benar, tetapi untuk ketelitian pada konsentrasi tinggi diperlukan aktivitas (subbab 10.7).
:::

Sifat koligatif juga menjelaskan mengapa garam mencairkan es di jalan. Bila garam ditaburkan di atas es pada −5 °C, sedikit es di permukaan yang bersentuhan dengan butir garam larut membentuk larutan garam pekat. Larutan itu mempunyai titik beku jauh di bawah −5 °C, sehingga ia tetap cair, dan untuk mencapai kesetimbangan, es di sekitarnya terus mencair dan mengencerkan larutan sampai titik bekunya naik ke −5 °C. Cara ini bekerja sampai sekitar −21 °C; di bawah suhu itu (titik eutektik NaCl–air, Bab 11), garam tidak lagi dapat mencairkan es.

::: {.contoh}
**Contoh 10.11 · Benarkah garam membuat air mendidih lebih panas?**

Seorang juru masak menambahkan satu sendok makan garam (17 g NaCl) ke dalam 2,0 L air untuk merebus pasta. Berapa kenaikan titik didihnya?

**Penyelesaian.** $b_\text{NaCl} = (17/58{,}44)/2{,}0 = 0{,}145$ mol kg⁻¹; dengan dua ion per satuan rumus, molalitas partikel 0,291 mol kg⁻¹. $\Delta T_\text{b} = (0{,}513)(0{,}291) = 0{,}15$ K.

**Memahami hasil.** Kenaikan 0,15 °C tidak berpengaruh apa pun pada waktu memasak. Garam ditambahkan untuk rasa. Untuk menaikkan titik didih air sebanyak 2 °C saja diperlukan sekitar 115 g garam per liter, tiga kali lebih asin daripada air laut.
:::

::: {.kuis}
**Kuis cepat 10.5** Dalam penurunan rumus (10.11), anggapan apa yang dipakai tentang zat terlarut dalam fasa padat? Apa yang terjadi bila zat terlarut ikut membeku bersama pelarut membentuk larutan padat?
:::


## 10.6 Tekanan osmotik

Sifat koligatif keempat paling penting bagi biologi dan paling peka untuk pengukuran. **Osmosis** adalah perpindahan spontan pelarut melewati membran **semipermeabel**, yang dapat dilewati pelarut tetapi tidak dapat dilewati zat terlarut, dari pelarut murni ke larutan (atau dari larutan encer ke larutan pekat). **Tekanan osmotik** Π adalah tekanan tambahan yang harus diberikan pada larutan untuk menghentikan aliran itu.

Penjelasannya sudah kita temui di Contoh 9.7. Potensial kimia pelarut di dalam larutan lebih rendah daripada pelarut murni, sehingga pelarut mengalir ke larutan. Tekanan tambahan Π menaikkan potensial kimia pelarut di dalam larutan sebesar $\int V_\text{A}\,dp \approx V_\text{A}\Pi$ (persamaan (9.7)). Aliran berhenti ketika kenaikan itu tepat menutup penurunan oleh zat terlarut:
$$
V_\text{A}\Pi = -RT\ln x_\text{A} \approx RT\,x_\text{B} .
$$
Untuk larutan encer, $x_\text{B} \approx n_\text{B}/n_\text{A}$, dan $n_\text{A}V_\text{A}$ hampir sama dengan volume larutan *V*. Maka $\Pi V = n_\text{B}RT$, atau

::: {.inti}
$$
\Pi = [\text{B}]\,RT . \qquad \text{(10.12)}
$$
**Persamaan van 't Hoff.** [B] = $n_\text{B}/V$ adalah konsentrasi molar zat terlarut (untuk elektrolit, konsentrasi total partikel). Bentuknya sama dengan persamaan gas ideal: zat terlarut dalam larutan encer "menekan" seperti gas ideal dalam volume yang sama.
:::

Kemiripan dengan gas ideal ini menakjubkan, dan van 't Hoff memperoleh Hadiah Nobel Kimia yang pertama (1901) sebagian karena menemukannya. Tetapi kemiripan itu tidak berarti molekul zat terlarut menumbuk membran seperti molekul gas. Tekanan osmotik adalah akibat potensial kimia pelarut, bukan tumbukan zat terlarut; kedua rumus sama bentuknya karena keduanya berasal dari entropi partikel yang tersebar bebas dan tidak saling berinteraksi.

Gambar 10.6 menunjukkan cara tekanan osmotik diukur. Pelarut mengalir melewati membran sampai kolom larutan cukup tinggi; tekanan hidrostatik ρ*gh* di dasar kolom itulah tekanan osmotik. Karena Π yang kecil sekalipun menghasilkan kolom yang tinggi (1 kPa setara dengan sekitar 10 cm air), osmometri adalah cara paling peka untuk menentukan massa molar polimer dan protein.

![Gambar 10.6 Osmometer skematis. Pelarut mengalir dari kiri ke kanan melewati membran semipermeabel sampai tekanan hidrostatik kolom larutan setinggi *h* menghentikannya; pada kesetimbangan Π = ρ*gh*.](fig/b10-osmometer.png){width=70%}

::: {.contoh}
**Contoh 10.12 · Air laut dan cairan infus**

(a) Air laut mengandung sekitar 1,09 mol partikel terlarut per liter. Hitung tekanan osmotiknya pada 25 °C. (b) Cairan infus "salin normal" berisi 0,90 g NaCl per 100 mL. Hitung tekanan osmotiknya pada suhu tubuh, 37 °C, dan bandingkan dengan tekanan osmotik darah, sekitar 7,7 bar.

**Penyelesaian.** (a) Dalam satuan SI, [B] = 1090 mol m⁻³:
$$
\Pi = (1090)(8{,}314)(298{,}15)\ \text{Pa} = 2{,}70 \times 10^6\ \text{Pa} = 27{,}0\ \text{bar} .
$$
(b) [NaCl] $= (9{,}0/58{,}44)$ mol L⁻¹ $= 0{,}154$ mol L⁻¹; partikel 0,308 mol L⁻¹ = 308 mol m⁻³.
$$
\Pi = (308)(8{,}314)(310{,}15)\ \text{Pa} = 7{,}9 \times 10^5\ \text{Pa} = 7{,}9\ \text{bar} .
$$

**Memahami hasil.** Hasil (a) cocok dengan nilai terukur 27 bar dan dengan perhitungan lewat potensial kimia di Contoh 9.7. Hasil (b) hampir sama dengan darah; larutan yang tekanan osmotiknya sama disebut **isotonik**. Bila sel darah merah dimasukkan ke dalam air murni (hipotonik), air masuk ke dalam sel dengan "dorongan" hampir 8 bar, jauh melebihi kekuatan membran sel, dan sel pecah (hemolisis). Dalam larutan yang lebih pekat (hipertonik), air keluar dan sel mengerut. Selisih kecil antara 7,9 dan 7,7 bar datang dari penyimpangan NaCl dari keidealan: ion-ionnya tidak sepenuhnya bebas satu sama lain.
:::

Tekanan osmotik sangat besar dibandingkan sifat koligatif lain. Larutan yang sama dengan Contoh 10.12 (b) menurunkan titik beku hanya sekitar 0,57 K, tetapi memberi tekanan osmotik setara kolom air setinggi 80 m. Karena itu osmometri adalah cara paling peka untuk menentukan massa molar molekul besar, yang dalam jumlah gram yang wajar hanya memberi sedikit mol.

::: {.contoh}
**Contoh 10.13 · Massa molar hemoglobin**

Larutan 10,0 g hemoglobin per liter air pada 25 °C mempunyai tekanan osmotik 3,84 mbar. Tentukan massa molar hemoglobin. Berapa penurunan titik beku larutan itu?

**Penyelesaian.** Dari (10.12), $[\text{B}] = \Pi/RT = 384\ \text{Pa}/(2479\ \text{J mol}^{-1}) = 0{,}155$ mol m⁻³ $= 1{,}55 \times 10^{-4}$ mol L⁻¹. Maka
$$
M = \frac{10{,}0\ \text{g L}^{-1}}{1{,}55 \times 10^{-4}\ \text{mol L}^{-1}} = 6{,}46 \times 10^4\ \text{g mol}^{-1} = 64{,}6\ \text{kg mol}^{-1} .
$$
Penurunan titik beku: $\Delta T_\text{f} = (1{,}86)(1{,}55 \times 10^{-4}) = 2{,}9 \times 10^{-4}$ K.

**Memahami hasil.** Tekanan 3,84 mbar setara kolom air setinggi 3,9 cm, mudah diukur. Penurunan titik bekunya, tiga persepuluh ribu derajat, praktis tidak terukur. Untuk molekul besar, osmometri adalah satu-satunya sifat koligatif yang berguna. Nilai 64,6 kg mol⁻¹ sesuai dengan massa empat rantai protein hemoglobin, dan pengukuran semacam inilah yang pertama kali membuktikan bahwa protein adalah molekul raksasa dengan massa molar yang tertentu.
:::

Untuk larutan polimer dan protein yang lebih pekat, (10.12) diperluas dengan deret seperti persamaan virial gas: $\Pi/[\text{B}]_\text{massa} = RT(1/M + B'[\text{B}]_\text{massa} + \cdots)$, dengan $[\text{B}]_\text{massa}$ konsentrasi massa. Menggambarkan $\Pi/[\text{B}]_\text{massa}$ terhadap $[\text{B}]_\text{massa}$ dan mengekstrapolasi ke konsentrasi nol memberi $RT/M$. Koefisien $B'$, yang disebut koefisien virial osmotik, mengukur interaksi antarmolekul polimer dalam pelarut, sama seperti *B* mengukur interaksi antarmolekul gas.

::: {.terapan}
**Energi minimum desalinasi.** Untuk memperoleh air tawar dari air laut dengan osmosis balik, tekanan pada sisi air laut harus melebihi tekanan osmotiknya, 27 bar. Kerja minimum untuk mendorong 1 m³ air melewati membran pada tekanan 27 bar adalah $\Pi V = (2{,}7 \times 10^6\ \text{Pa})(1\ \text{m}^3) = 2{,}7$ MJ, atau 0,75 kWh per meter kubik air tawar. Batas ini berlaku bila hanya sebagian kecil air laut yang diambil; bila separuhnya diambil, air laut sisa menjadi dua kali lebih pekat dan batas minimumnya naik menjadi sekitar 1,1 kWh m⁻³. Pabrik osmosis balik modern memakai 3–4 kWh m⁻³, sudah dalam beberapa kali batas termodinamika, jauh lebih baik daripada distilasi, yang memerlukan kalor penguapan 2,4 GJ per meter kubik bila kalornya tidak dipakai ulang.
:::

::: {.kuis}
**Kuis cepat 10.6** Mengapa sayuran yang layu menjadi segar kembali bila direndam dalam air, tetapi mengerut bila direndam dalam air garam pekat?
:::

