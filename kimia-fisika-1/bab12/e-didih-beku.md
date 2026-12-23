## 12.5 Kenaikan titik didih

Letakkan larutan pegangan di atas kompor, di samping panci berisi air murni. Pada 100,0 °C air murni mendidih. Larutannya belum. Tekanan uapnya masih 1% di bawah tekanan udara, dan ia harus dipanaskan sedikit lagi. Seberapa sedikit?

### Titik potong yang bergeser

Di 10.2 kita menggambar potensial kimia setiap fase terhadap suhu. Kemiringan setiap garis adalah minus entropi molarnya, dan titik potong dua garis adalah suhu transisinya. Sekarang tambahkan zat terlarut dengan dua syarat. Ia tidak menguap dan tidak masuk ke dalam kristal pelarut. Garis uap dan garis es tidak berubah karena kedua fase itu tetap murni. Hanya garis cairan yang turun, sebesar $RT\ln x_\text{A}$.

![Gambar 12.10 Potensial kimia pelarut dalam tiga fase terhadap suhu. Zat terlarut hanya menurunkan garis cairan. Titik potong dengan uap bergeser ke kanan dan titik potong dengan padatan bergeser ke kiri. Penurunannya dilebih-lebihkan supaya terlihat.](fig/muT.png){width=80%}

Pada diagram fase, kedua pergeseran itu tampak sekaligus. Tekanan uap larutan lebih rendah pada setiap suhu, sehingga garis cair–uapnya turun. Garis itu memotong garis padat–uap pada suhu yang lebih rendah, dan garis padat–cairnya ikut bergeser dari sana. Rentang suhu tempat larutan tetap cair melebar di kedua ujungnya.

![Gambar 12.11 Diagram fase air murni (garis penuh) dan air di dalam larutan (garis putus-putus). Pada 1 atm titik beku bergeser ke kiri dan titik didih ke kanan. Sketsa tanpa skala.](fig/diagram.png){width=74%}

Dari Gambar 12.10 besarnya pergeseran dapat langsung ditaksir. Di dekat titik didih, garis uap menjauhi garis cairan dengan laju $\Delta_\text{vap}S$ untuk setiap kelvin, karena itulah selisih kemiringannya. Garis cairan sudah turun sebesar $RT\,x_\text{B}$. Untuk mengejar selisih itu, suhunya harus naik

$$
\Delta T_\text{b} \approx \frac{RT_\text{b}^*\,x_\text{B}}{\Delta_\text{vap}S} . \qquad \text{(12.13)}
$$

Pembilangnya adalah turunnya garis, penyebutnya kecuraman pertemuannya. Rumus yang sama berlaku untuk titik beku dengan entropi peleburan. Entropi penguapan air 109 J K⁻¹ mol⁻¹, sedangkan entropi peleburannya hanya 22. Garis es dan garis air bertemu dengan sudut yang sempit, sehingga penurunan yang sama menggeser titik potongnya lebih jauh. Itulah jawaban pertanyaan kelima di awal bab.

### Rumus yang lebih tepat

Syarat mendidih adalah $\mu_\text{A}^*(g) = \mu_\text{A}^*(l) + RT\ln x_\text{A}$, sehingga $\ln x_\text{A} = \Delta_\text{vap}G/RT$. Turunkan terhadap suhu dengan Gibbs–Helmholtz (subbab 9.8),

$$
\frac{d\ln x_\text{A}}{dT} = -\frac{\Delta_\text{vap}H}{RT^2} ,
$$

lalu jumlahkan dari pelarut murni ($x_\text{A} = 1$ pada $T_\text{b}^*$) sampai larutan. Bila entalpi penguapannya dianggap tetap,

$$
\ln x_\text{A} = \frac{\Delta_\text{vap}H}{R}\left(\frac{1}{T} - \frac{1}{T_\text{b}^*}\right) . \qquad \text{(12.14)}
$$

Untuk larutan encer, $\ln x_\text{A} \approx -x_\text{B}$ dan $1/T - 1/T_\text{b}^* \approx -\Delta T/T_\text{b}^{*2}$. Karena $\Delta_\text{vap}S = \Delta_\text{vap}H/T_\text{b}^*$, hasilnya kembali ke (12.13). Ganti $x_\text{B}$ dengan $b_\text{B}M_\text{A}$ untuk memperoleh bentuk yang dipakai di laboratorium.

::: {.inti}
$$
\Delta T_\text{b} = K_\text{b}\,b_\text{B} , \qquad K_\text{b} = \frac{RT_\text{b}^{*2}M_\text{A}}{\Delta_\text{vap}H} \qquad \text{(12.15)}
$$

**Kenaikan titik didih larutan encer.** Tetapan ebulioskopik $K_\text{b}$ milik pelarut. Untuk elektrolit, $b_\text{B}$ adalah molalitas seluruh partikel.
:::

::: {.contoh}
**Contoh 12.29 · Dari entalpi ke tetapan, lalu ke larutan pegangan**

Entalpi penguapan air 40,66 kJ mol⁻¹ pada 373,15 K. Hitung $K_\text{b}$ air dan titik didih larutan pegangan.

**Perkiraan.** Larutannya hampir 1% partikel. Dari (12.13), $8{,}3 \times 373 \times 0{,}009/109 \approx 0{,}25$ K.

**Penyelesaian.**

$$
K_\text{b} = \frac{(8{,}314)(373{,}15)^2(0{,}018015)}{40\,660} = 0{,}513\ \text{K kg mol}^{-1} .
$$

$\Delta T_\text{b} = (0{,}513)(0{,}500) = 0{,}26$ K, jadi larutannya mendidih pada 100,2 °C bila air murni mendidih pada 100,0 °C.

**Memahami hasil.** Penurunan tekanan uap 1% cukup ditebus dengan seperempat kelvin, karena tekanan uap air naik sekitar 3,6% setiap kelvin di dekat 100 °C. Kedua cara berpikir ini, lewat uap dan lewat potensial kimia, menghasilkan angka yang sama.
:::

::: {.contoh}
**Contoh 12.30 · Menaksir tetapan tanpa tabel kalor**

Entropi penguapan kebanyakan cairan nonpolar sekitar 87 J K⁻¹ mol⁻¹ (8.5). (a) Tulis $K_\text{b}$ dengan aturan itu. (b) Hitung untuk benzena (353,3 K, 78,11 g mol⁻¹) dan karbon tetraklorida (349,9 K, 153,8 g mol⁻¹). Nilai dari entalpinya 2,64 dan 5,25 K kg mol⁻¹.

**Perkiraan.** Titik didihnya hampir sama, jadi perbandingan tetapannya mengikuti massa molar, sekitar dua kali.

**Penyelesaian.** (a) $K_\text{b} = RT_\text{b}^*M_\text{A}/\Delta_\text{vap}S \approx RT_\text{b}^*M_\text{A}/87$. (b) Benzena $(8{,}314)(353{,}3)(0{,}07811)/87 = 2{,}64$. Karbon tetraklorida 5,14 K kg mol⁻¹.

**Memahami hasil.** Pelarut bermolekul berat mempunyai tetapan besar karena satu kilogramnya berisi lebih sedikit molekul. Satu mol zat terlarut menjadi bagian yang lebih besar. Untuk etanol cara ini memberi 1,55, sedangkan nilai dari entalpinya 1,23. Aturan Trouton memang gagal untuk cairan berikatan hidrogen.
:::

::: {.contoh}
**Contoh 12.31 · Garam di air rebusan**

Satu sendok makan garam, 17 g NaCl, dimasukkan ke dalam 2,0 L air. Berapa kenaikan titik didihnya? Berapa garam per liter untuk menaikkannya 2 K?

**Perkiraan.** 17 g sekitar 0,3 mol, menjadi 0,6 mol ion dalam 2 kg air. Kenaikannya sekitar 0,15 K.

**Penyelesaian.** $b_\text{partikel} = 2(17/58{,}44)/2{,}0 = 0{,}291$ mol kg⁻¹, sehingga $\Delta T_\text{b} = 0{,}15$ K. Untuk 2 K diperlukan 3,9 mol partikel per kilogram, atau 114 g NaCl per liter.

**Memahami hasil.** Garam hampir tidak mengubah suhu memasak. Jumlah yang menaikkannya 2 K sudah tiga kali lebih asin daripada air laut. Letupan yang terjadi ketika garam ditaburkan ke air yang hampir mendidih berasal dari butir garam yang menyediakan tempat bagi gelembung.
:::

::: {.contoh}
**Contoh 12.32 · Dapatkah garam mengalahkan ketinggian?**

Di sebuah desa pegunungan tekanan udaranya 0,900 bar dan air murni mendidih pada 96,7 °C. Berapa molalitas partikel yang diperlukan supaya larutan mendidih pada 100,0 °C di sana?

**Perkiraan.** Diperlukan 3,3 K, dan setiap mol partikel hanya memberi setengah kelvin. Jadi di atas 6 mol kg⁻¹.

**Penyelesaian.** $b = 3{,}3/0{,}513 = 6{,}4$ mol kg⁻¹. Untuk NaCl itu berarti 3,2 mol atau 188 g per kilogram air.

**Memahami hasil.** Larutan sepekat itu tidak dapat dimakan. Panci tekan menyelesaikan masalah yang sama dengan menaikkan tekanan 0,1 bar. Angka ini juga menunjukkan bahwa titik didih lebih peka terhadap tekanan udara daripada terhadap garam. Dalam pengukuran $\Delta T_\text{b}$ yang teliti, pelarut murni dan larutannya harus diukur pada tekanan yang sama.
:::

### Seberapa encer yang masih encer

::: {.contoh}
**Contoh 12.33 · Rumus pendek diuji dengan rumus panjang**

Hitung kenaikan titik didih larutan ideal di dalam air untuk $x_\text{A} = 0{,}99$, 0,95, dan 0,80 dengan (12.14). Bandingkan dengan $K_\text{b}b_\text{B}$.

**Perkiraan.** Pada larutan 1% keduanya harus hampir sama. Pada 20% pendekatan $\ln(1-x) \approx -x$ sudah buruk, dan $b_\text{B}$ juga tidak lagi sebanding dengan $x_\text{B}$.

**Penyelesaian.**

| $x_\text{A}$ | $b_\text{B}$ (mol kg⁻¹) | (12.14) (K) | $K_\text{b}b_\text{B}$ (K) |
|---|---:|---:|---:|
| 0,99 | 0,561 | 0,286 | 0,288 |
| 0,95 | 2,92 | 1,47 | 1,50 |
| 0,80 | 13,9 | 6,46 | 7,12 |

**Memahami hasil.** Sampai sekitar 3 mol kg⁻¹ kesalahan matematisnya hanya 2%. Pada larutan nyata, penyimpangan dari keidealan biasanya sudah lebih besar daripada itu. Jadi (12.14) tidak otomatis lebih benar untuk larutan pekat. Ia membuang satu pendekatan dan tetap menyimpan anggapan ideal.
:::

::: {.otak}
**Otak-atik · Termometer pembuat selai**

Pembuat selai menghentikan pemanasan ketika suhu campuran buah dan gula mencapai sekitar 103 sampai 105 °C. Mengapa suhu dapat dipakai untuk mengukur kadar gula? Taksir kadarnya pada 103 °C.

Selama masih ada air yang menguap, suhu larutan mendidih ditentukan oleh komposisinya. Air pada 103 °C mempunyai tekanan uap 1,112 atm, jadi supaya larutan mendidih di bawah 1 atm diperlukan $x_\text{air} = 0{,}899$. Untuk sukrosa itu berarti 6,2 mol atau 2,1 kg per kilogram air, sekitar 68% massa. Gula selai yang dianjurkan memang di sekitar angka itu. Makin pekat larutannya, makin cepat titik didihnya naik untuk setiap gram air yang hilang, sehingga suhu menjadi penunjuk yang makin peka.
:::

::: {.contoh}
**Contoh 12.34 · Zat terlarut yang ikut mendidih**

Ke dalam benzena ditambahkan 2,0% mol zat lain. Hitung perubahan titik didih pada 1 atm bila zat itu (a) tidak menguap dan (b) toluena. Pada suhu didih benzena, tekanan uap toluena sekitar 0,39 atm.

**Perkiraan.** (a) $RT_\text{b}^*x/\Delta_\text{vap}S = 8{,}3 \times 353 \times 0{,}02/87 \approx 0{,}7$ K. (b) Toluena menyumbang 39% dari tekanan yang hilang, jadi kenaikannya tinggal 61%.

**Penyelesaian.** Dengan tekanan uap murni dari persamaan acuan, suhu tempat tekanan total mencapai 1 atm naik (a) 0,66 K dan (b) 0,40 K.

**Memahami hasil.** Perkiraan 61% dari 0,66 K memberi 0,40 K. Bila zat terlarut lebih mudah menguap daripada pelarutnya, sumbangannya melebihi yang hilang, dan titik didihnya turun. Air yang diberi sedikit etanol mendidih di bawah 100 °C karena alasan ini.
:::

::: {.kuis}
**Kuis cepat 12.5** Dua pelarut mempunyai titik didih dan massa molar yang sama, tetapi entalpi penguapan yang kedua dua kali lebih besar. Pelarut mana yang memberi kenaikan titik didih lebih besar? Jelaskan dengan kemiringan garis pada Gambar 12.10.
:::

## 12.6 Penurunan titik beku

Di Bab 10 kita bertanya mengapa air laut masih cair pada 0 °C. Gambar 12.10 sudah memuat jawabannya. Pada 0 °C garis es dan garis air murni berpotongan. Garam menurunkan garis air sebesar $RT\ln x_\text{A}$, sedangkan es hampir tidak menerima garam ke dalam kristalnya. Pada suhu itu air di dalam larutan lebih rendah potensial kimianya daripada es, sehingga es yang ada akan mencair. Kesetimbangan baru tercapai pada suhu yang lebih rendah.

Penurunannya mengikuti langkah yang sama dengan 12.5, dengan peleburan sebagai pengganti penguapan.

::: {.inti}
$$
\ln x_\text{A} = -\frac{\Delta_\text{fus}H}{R}\left(\frac{1}{T} - \frac{1}{T_\text{f}^*}\right) , \qquad \Delta T_\text{f} = K_\text{f}\,b_\text{B} , \qquad K_\text{f} = \frac{RT_\text{f}^{*2}M_\text{A}}{\Delta_\text{fus}H} \qquad \text{(12.16)}
$$

**Penurunan titik beku.** $\Delta T_\text{f} = T_\text{f}^* - T$ ditulis sebagai bilangan positif. Syaratnya, yang membeku adalah pelarut murni.
:::

::: {.contoh}
**Contoh 12.35 · Larutan pegangan di dalam lemari pembeku**

Entalpi peleburan es 6,01 kJ mol⁻¹ pada 273,15 K. Hitung $K_\text{f}$ air dan titik beku larutan pegangan.

**Perkiraan.** Perbandingan entropi penguapan dan peleburan sekitar 5, dan suhunya sedikit lebih rendah. Tetapannya harus 3 sampai 4 kali $K_\text{b}$.

**Penyelesaian.**

$$
K_\text{f} = \frac{(8{,}314)(273{,}15)^2(0{,}018015)}{6\,010} = 1{,}86\ \text{K kg mol}^{-1} ,\qquad \Delta T_\text{f} = 0{,}93\ \text{K} .
$$

Larutan mulai membeku pada −0,93 °C.

**Memahami hasil.** Penurunan ini 3,6 kali kenaikan titik didihnya. Dari larutan yang sama, dan dari penurunan potensial kimia yang hampir sama, diperoleh dua pergeseran suhu yang berbeda. Perbedaannya seluruhnya milik air, yaitu dari 22 dan 109 J K⁻¹ mol⁻¹.
:::

*Tabel 12.1 Tetapan krioskopik dan ebulioskopik beberapa pelarut, dalam K kg mol⁻¹.*

| Pelarut | $T_\text{f}^*$ (°C) | $K_\text{f}$ | $T_\text{b}^*$ (°C) | $K_\text{b}$ |
|---|---:|---:|---:|---:|
| air | 0,0 | 1,86 | 100,0 | 0,513 |
| asam asetat | 16,6 | 3,90 | 118,1 | 3,07 |
| benzena | 5,5 | 5,12 | 80,1 | 2,53 |
| sikloheksana | 6,5 | 20,0 | 80,7 | 2,79 |
| kamper | 178,8 | 37,7 | 207,4 | 5,61 |

Sikloheksana dan kamper menonjol. Molekulnya hampir bulat dan sudah dapat berputar di dalam kristal, sehingga ketika meleleh entropinya hanya bertambah sedikit (8.5). Garis padat dan garis cairnya hampir sejajar, dan titik potongnya mudah bergeser.

::: {.contoh}
**Contoh 12.36 · Mengapa Raoult melihat bilangan yang sama**

Raoult melarutkan satu molekul zat dalam seratus molekul pelarut dan mendapati penurunan titik beku sekitar 0,62 K untuk banyak pelarut. Dengan $\Delta T_\text{f} \approx RT_\text{f}^*x_\text{B}/\Delta_\text{fus}S$, hitung penurunan itu untuk benzena (278,7 K, 35,4 J K⁻¹ mol⁻¹), asam asetat (289,8 K, 40,4), dan air (273,2 K, 22,0) pada $x_\text{B} = 0{,}010$.

**Perkiraan.** Titik beku ketiganya hampir sama, jadi yang menentukan adalah entropi peleburannya. Air akan memberi angka paling besar.

**Penyelesaian.** Benzena 0,65 K, asam asetat 0,60 K, dan air 1,03 K.

**Memahami hasil.** Angka 0,62 K bukan tetapan alam. Ia muncul karena banyak pelarut organik mempunyai titik beku dan entropi peleburan yang berdekatan. Air berada di luar pola itu, dan sikloheksana (9,6 J K⁻¹ mol⁻¹) lebih jauh lagi dengan 2,4 K. Keteraturan yang sebenarnya terletak pada penurunan potensial kimianya, yang sama untuk semua pelarut.
:::

::: {.ilmuwan}
**Jejak ilmuwan · Raoult dan termometer di dalam es**

François-Marie Raoult bekerja di Grenoble. Pada 1882 ia melaporkan penurunan titik beku berbagai larutan, dan lima tahun kemudian ia menerbitkan hukum umum tentang tekanan uap pelarut. Laporan-laporannya di antara kedua tahun itu menunjukkan cara memperoleh massa molekul senyawa organik dari penurunan titik beku.

Cara itu tiba pada saat yang tepat. Kimiawan dapat menganalisis perbandingan unsur suatu senyawa, tetapi untuk zat yang tidak dapat diuapkan mereka tidak mempunyai jalan yang mudah untuk mengetahui ukuran molekulnya. Ernst Beckmann kemudian memperbaiki alatnya, dan pengukuran titik beku menjadi pekerjaan biasa di laboratorium organik.

*Pelajaran untuk kita.* Raoult menemukan keteraturan dengan membandingkan jumlah **molekul**, dan tidak berhenti pada jumlah gram. Memilih besaran pembanding yang tepat sering lebih menentukan daripada menambah ketelitian alat.
:::

### Air laut, akhirnya

::: {.contoh}
**Contoh 12.37 · Titik beku air laut**

Air laut mengandung 1,16 mol partikel per kilogram air. (a) Hitung titik bekunya bila ideal. (b) Titik beku terukurnya −1,92 °C. Berapa molalitas partikel ideal yang setara? (c) Aktivitas air laut dari tekanan uap memberi 1,06 mol kg⁻¹ (Contoh 12.25). Apakah kedua pengukuran sejalan?

**Perkiraan.** (a) Sedikit di atas 2 K. (b) Mendekati 1 mol kg⁻¹.

**Penyelesaian.** (a) $(1{,}86)(1{,}16) = 2{,}16$ K, jadi −2,16 °C. (b) $1{,}92/1{,}86 = 1{,}03$ mol kg⁻¹. (c) Keduanya berselisih 2,5%.

**Memahami hasil.** Tekanan uap diukur pada 25 °C dan titik beku pada −2 °C, dengan alat yang sama sekali berbeda. Keduanya melaporkan penurunan potensial kimia air yang hampir sama. Selisih yang tersisa sebagian berasal dari pendekatan larutan encer, sebagian dari sifat ion yang berubah dengan suhu. Pertanyaan yang kita tinggalkan di akhir Bab 10 sekarang terjawab dengan angka.
:::

::: {.contoh}
**Contoh 12.38 · Air laut tidak membeku sekaligus**

Satu kilogram air di dalam air laut didinginkan sampai −5,0 °C. Berapa bagian airnya yang sudah menjadi es? Anggap esnya murni, dan pakai $\Delta T_\text{f}$ yang sebanding dengan molalitas mulai dari 1,92 K.

**Perkiraan.** Larutan yang tersisa harus membeku pada −5,0 °C, jadi ia harus 2,6 kali lebih pekat daripada air laut. Airnya tinggal kurang dari setengah.

**Penyelesaian.** Jumlah garamnya tetap, sehingga molalitas berbanding terbalik dengan massa air cair. Bagian yang masih cair $1{,}92/5{,}0 = 0{,}38$. Es yang terbentuk 62%.

**Memahami hasil.** Pada setiap suhu di bawah titik beku awal, es dan larutan pekat hidup berdampingan. Larutan tidak mempunyai satu titik beku seperti zat murni. Air garam pekat yang terperangkap di antara kristal perlahan mengalir keluar, sehingga es laut yang tua cukup tawar untuk diminum.
:::

![Gambar 12.12 Bagian air yang masih cair ketika tiga larutan ideal didinginkan. Semuanya dihitung dari $K_\text{f}b/\Delta T_\text{f}$. Makin pekat larutan awal, makin banyak yang tetap cair pada suhu yang sama.](fig/es.png){width=70%}

Keadaan yang sama membuat es krim dapat disendok. Pada −15 °C sebagian airnya masih berupa larutan gula pekat di antara kristal es. Es batu dari air murni pada suhu yang sama keras sepenuhnya.

::: {.contoh}
**Contoh 12.39 · Garam di atas es −5 °C**

Berapa gram NaCl diperlukan untuk mencairkan 1,00 kg es pada −5,0 °C menurut rumus ideal? Mengapa es dapat mencair padahal tidak ada yang memanaskannya?

**Perkiraan.** Penurunan 5 K memerlukan 2,7 mol partikel, atau 1,35 mol NaCl. Itu sekitar 80 g.

**Penyelesaian.** $b = 5{,}0/1{,}86 = 2{,}69$ mol partikel per kilogram air, sehingga NaCl-nya 1,34 mol = 79 g.

**Memahami hasil.** Peleburan tetap memerlukan kalor, dan kalor itu diambil dari es, jalan, dan udara di sekitarnya. Karena itu campuran es dan garam mendingin. Campuran es dan NaCl dapat turun sampai sekitar −21 °C. Di bawah suhu itu garam sendiri mengkristal bersama es, dan menaburkannya tidak lagi berguna. Titik istimewa itu akan muncul lagi pada diagram fase di Bab 14.
:::

::: {.contoh}
**Contoh 12.40 · Cairan pendingin mesin**

Cairan pendingin dibuat dari 300 g etilena glikol (62,07 g mol⁻¹) dan 700 g air. (a) Taksir titik bekunya dengan $K_\text{f}b$. (b) Ulangi dengan rumus logaritmanya. (c) Titik beku terukurnya sekitar −15 °C. Apa yang disimpulkan?

**Perkiraan.** Molalitasnya mendekati 7, jadi (a) sekitar −13 °C. Rumus logaritma biasanya memberi penurunan yang lebih kecil.

**Penyelesaian.** (a) $b = (300/62{,}07)/0{,}700 = 6{,}90$ mol kg⁻¹, sehingga $\Delta T_\text{f} = 12{,}8$ K. (b) $x_\text{A} = 0{,}8894$, dan (12.16) memberi $T = 261{,}6$ K atau −11,6 °C.

**Memahami hasil.** Rumus yang lebih tepat secara matematis justru lebih jauh dari pengukuran. Jadi penyebab selisihnya bukan pendekatan larutan encer. Air dan glikol saling mengikat dengan ikatan hidrogen, sehingga potensial kimia air turun lebih banyak daripada hitungan ideal. Mencari **sebab** selisih lebih berguna daripada memilih rumus yang kebetulan mendekati.
:::

### Rumus yang sama dibaca dari sisi lain

Bagian pertama (12.16) dapat dibaca dengan peran yang ditukar. Ia menyatakan fraksi mol A di dalam larutan yang setimbang dengan A padat. Bila A kita sebut pelarut, *T* adalah titik beku. Bila A adalah zat padat yang sedang dilarutkan, $x_\text{A}$ adalah **kelarutannya** pada suhu *T*.

::: {.contoh}
**Contoh 12.41 · Kelarutan tanpa menyebut pelarutnya**

Naftalena meleleh pada 353,4 K dengan entalpi peleburan 19,0 kJ mol⁻¹. (a) Hitung kelarutan idealnya pada 25 °C dan 40 °C. (b) Berapa gram yang larut dalam 100 g benzena pada 25 °C?

**Perkiraan.** Zat itu meleleh hanya 55 K di atas suhu kamar, jadi kelarutannya besar, puluhan persen mol, dan naik dengan suhu.

**Penyelesaian.** (a)

$$
\ln x = -\frac{19\,010}{8{,}314}\left(\frac{1}{298{,}15} - \frac{1}{353{,}4}\right) = -1{,}199 , \qquad x = 0{,}30 .
$$

Pada 40 °C hasilnya 0,44. (b) $n = 1{,}280(0{,}302/0{,}698) = 0{,}553$ mol, atau 71 g.

**Memahami hasil.** Hitungannya hanya memakai data naftalena. Semua pelarut yang membentuk larutan ideal dengannya harus melarutkan fraksi mol yang sama. Benzena dan toluena mendekati ramalan ini. Etanol melarutkan jauh lebih sedikit, dan itu menandakan larutannya jauh dari ideal.
:::

::: {.contoh}
**Contoh 12.42 · Dua isomer, dua nasib**

Antrasena dan fenantrena sama-sama C₁₄H₁₀. Antrasena meleleh pada 489 K dengan 29,4 kJ mol⁻¹, dan fenantrena pada 372 K dengan 16,5 kJ mol⁻¹. Bandingkan kelarutan ideal keduanya pada 25 °C.

**Perkiraan.** Antrasena meleleh jauh lebih tinggi dan kalornya lebih besar. Kristalnya lebih kukuh, jadi kelarutannya lebih kecil.

**Penyelesaian.** Antrasena $x = 0{,}0098$ dan fenantrena $x = 0{,}27$. Perbandingannya 27 kali.

**Memahami hasil.** Molekul kedua isomer itu hampir sama di mata pelarut. Perbedaannya datang dari kristalnya. Antrasena yang lurus tersusun lebih rapat. Aturan "yang serupa melarutkan yang serupa" hanya bercerita tentang larutannya. Kelarutan zat padat juga ditentukan oleh harga meninggalkan kristal.
:::

![Gambar 12.13 Kelarutan ideal tiga zat padat terhadap suhu menurut persamaan (12.16). Setiap kurva berakhir di titik leleh zatnya, tempat *x* menjadi satu.](fig/larut.png){width=70%}

::: {.contoh}
**Contoh 12.43 · Titik leleh sebagai uji kemurnian**

Naftalena yang mengandung 1,0% mol pengotor dipanaskan perlahan. Pengotornya hanya larut di dalam cairan. Pada suhu berapa di bawah 353,4 K kristal terakhir meleleh? Pada suhu berapa baru separuhnya meleleh?

**Perkiraan.** Dari $RT_\text{f}^{*2}x/\Delta_\text{fus}H = 8{,}3 \times 353^2 \times 0{,}01/19\,000$ diperoleh sekitar 0,5 K. Bila baru separuhnya cair, seluruh pengotor berkumpul di separuh itu, dan penurunannya dua kali lebih besar.

**Penyelesaian.** Kristal terakhir meleleh 0,55 K di bawah titik leleh murni. Ketika separuhnya cair, fraksi mol pengotor di dalam cairan 0,020 dan suhunya 1,10 K di bawah. Ketika baru 10% cair, penurunannya sudah sekitar 5 K.

**Memahami hasil.** Zat tak murni meleleh lebih rendah **dan** dalam rentang yang lebih lebar. Rentang itulah yang paling mudah dilihat di laboratorium organik. Campurkan zat yang diduga naftalena dengan naftalena asli. Bila titik lelehnya tidak turun, keduanya memang zat yang sama.
:::

### Bila kristalnya menerima tamu

Semua rumus tadi menganggap padatannya murni. Beberapa zat terlarut ikut masuk ke dalam kristal pelarut. Garis padat pada Gambar 12.10 lalu ikut turun, dan untuk keadaan encer

$$
\Delta T_\text{f} \approx \frac{RT_\text{f}^{*2}}{\Delta_\text{fus}H}\left(x_\text{B}^l - x_\text{B}^s\right) . \qquad \text{(12.17)}
$$

::: {.contoh}
**Contoh 12.44 · Sebagian ikut membeku**

Suatu zat terlarut di dalam air mempunyai $x_\text{B} = 0{,}020$ di cairan. Pada model pertama kristal esnya murni. Pada model kedua kristalnya mengandung $x_\text{B} = 0{,}005$. Hitung kedua penurunan titik beku. Apa yang terjadi bila kristal lebih suka menerima B daripada cairannya?

**Perkiraan.** Model kedua kehilangan seperempat penurunannya.

**Penyelesaian.** $RT_\text{f}^{*2}/\Delta_\text{fus}H = 103$ K. Model pertama $103(0{,}020) = 2{,}06$ K. Model kedua $103(0{,}015) = 1{,}55$ K.

**Memahami hasil.** Bila $x_\text{B}^s$ lebih besar daripada $x_\text{B}^l$, tandanya terbalik dan titik beku naik. Hal seperti ini lazim pada paduan logam. Massa molar yang dihitung dari titik beku akan terlalu besar bila sebagian zat terlarut diam-diam masuk ke kristal.
:::

::: {.kuis}
**Kuis cepat 12.6** Larutan garam didinginkan sampai separuh airnya menjadi es. Apakah suhu pembekuannya tetap selama es terbentuk? Bandingkan dengan air murni.
:::
