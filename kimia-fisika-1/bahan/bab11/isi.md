<!-- PEMBUKA Bab 9 Edisi 1 -->
# Bab 9 Potensial Kimia dan Besaran Molar Parsial

Tuangkan 50 mL etanol ke dalam 50 mL air, aduk, dan ukur volumenya dengan gelas ukur yang teliti. Hasilnya bukan 100 mL, melainkan sekitar 97 mL. Tidak ada yang tumpah, tidak ada yang menguap. Tiga mililiter itu hilang begitu saja. Ke mana perginya?

Pengamatan sederhana ini membuka pertanyaan yang lebih dalam. Selama delapan bab kita membahas zat murni: satu gas, satu cairan, satu padatan. Untuk zat murni, setiap besaran ekstensif sebanding dengan banyaknya zat. Dua mol air menempati volume dua kali satu mol air, mempunyai energi Gibbs dua kali, dan seterusnya. Tetapi begitu dua zat dicampur, aturan itu runtuh. Sumbangan setiap zat terhadap volume, entalpi, atau energi Gibbs campuran bergantung pada **lingkungannya**, yaitu pada molekul-molekul lain di sekitarnya.

Bab ini memperkenalkan alat untuk menangani campuran: **besaran molar parsial**, yang mengukur sumbangan satu mol suatu zat terhadap besaran campuran pada komposisi tertentu. Besaran molar parsial yang paling penting adalah energi Gibbs molar parsial, yang diberi nama khusus: **potensial kimia**. Di Bab 8 kita bertemu dengannya untuk zat murni, tempat ia sama dengan $G_\text{m}$. Kini kita akan melihat bahwa potensial kimia mengatur ke mana setiap zat bergerak dalam campuran: oksigen dari paru-paru ke darah, karbon dioksida dari darah ke paru-paru, zat terlarut dari satu pelarut ke pelarut lain. Bab ditutup dengan potensial kimia gas, ideal maupun nyata, yang membawa kita ke konsep **fugasitas**, "tekanan efektif" gas nyata.

::: {.strategi}
**Pertanyaan pembuka**

1. Mengapa 50 mL etanol dan 50 mL air tidak menghasilkan 100 mL larutan?
2. Bagaimana mengukur sumbangan satu zat terhadap volume campuran?
3. Apa arti fisis potensial kimia, dan mengapa disebut "potensial"?
4. Mengapa oksigen berpindah dari udara di paru-paru ke dalam darah?
5. Bila komposisi campuran berubah, apakah besaran molar parsial semua komponennya dapat berubah dengan bebas?
6. Bagaimana menyatakan potensial kimia gas nyata dengan rumus yang sederhana?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Mendefinisikan besaran molar parsial dan menjelaskan mengapa volume campuran tidak aditif.
2. Menentukan volume molar parsial dari data volume dengan metode garis singgung dan metode titik potong.
3. Mendefinisikan potensial kimia dan menuliskan persamaan fundamental untuk sistem terbuka.
4. Memakai potensial kimia untuk meramalkan arah perpindahan zat.
5. Menurunkan dan memakai persamaan Gibbs–Duhem.
6. Menghitung potensial kimia dan energi Gibbs pencampuran gas ideal.
7. Menjelaskan fugasitas dan koefisien fugasitas serta menghitungnya dari persamaan keadaan.
8. Memakai entalpi molar parsial untuk membedakan entalpi pelarutan diferensial dan integral.
9. Memakai potensial gravitokimia dan potensial elektrokimia untuk sedimentasi dan transpor ion melewati membran.
:::

::: {.mat}
**Prasyarat**

Dari Bab 7: persamaan fundamental $dG = -S\,dT + V\,dp$ dan $G_\text{m}(p) = G_\text{m}^\circ + RT\ln(p/p^\circ)$ untuk gas ideal (subbab 7.5, 7.8). Dari Bab 6: entropi pencampuran gas ideal (subbab 6.3). Dari Bab 2: faktor kompresi dan koefisien virial (subbab 2.1, 2.7). Dari Bab 8: syarat kesetimbangan fasa $\mu(\alpha) = \mu(\beta)$. Dari matematika: turunan parsial terhadap salah satu dari beberapa variabel.
:::


## 9.1 Besaran molar parsial

Mari kita mulai dari volume, besaran yang paling mudah dibayangkan. Bayangkan sebuah kolam besar berisi air murni. Tambahkan satu mol air lagi, sekitar 18 mL; volume kolam bertambah 18 mL. Sekarang bayangkan kolam itu berisi etanol murni, dan tambahkan satu mol air ke dalamnya. Ternyata volume bertambah hanya sekitar 14 mL. Molekul air yang sama, dalam jumlah yang sama, menambah volume yang berbeda, bergantung pada molekul apa yang mengelilinginya.

Mengapa demikian? Di dalam air murni, setiap molekul air terikat dalam jaringan ikatan hidrogen yang terbuka dan cukup longgar, seperti dalam es tetapi kurang teratur. Di dalam etanol, molekul air dikelilingi gugus OH dan gugus etil yang tersusun dengan cara lain; ia dapat menyelip dan terikat lebih rapat. Volume yang "ditempati" satu mol zat dalam campuran tidak ditentukan oleh ukuran molekulnya saja, tetapi juga oleh cara molekul-molekul tetangganya menyesuaikan diri.

Untuk menangkap gagasan ini dengan tepat, definisikan **volume molar parsial** zat J sebagai laju perubahan volume campuran terhadap banyaknya mol J, sementara suhu, tekanan, dan banyaknya mol semua zat lain dijaga tetap:

::: {.inti}
$$
V_\text{J} = \left(\frac{\partial V}{\partial n_\text{J}}\right)_{T,\,p,\,n'} . \qquad \text{(9.1)}
$$
**Volume molar parsial.** Lambang *n′* berarti banyaknya mol semua zat selain J dijaga tetap. Secara fisis, $V_\text{J}$ adalah pertambahan volume bila satu mol J ditambahkan ke campuran yang sangat besar, sehingga komposisinya tidak berubah.
:::

Syarat "campuran yang sangat besar" penting. Bila satu mol etanol ditambahkan ke satu mol air, komposisi berubah jauh selama penambahan, dan $V_\text{J}$ ikut berubah. Turunan (9.1) mengukur sumbangan **pada satu komposisi tertentu**; ia adalah sifat campuran pada titik itu, bukan sifat zat J sendiri.

::: {.mat}
**Matematika: turunan parsial dengan banyak variabel.** Volume campuran dua zat adalah fungsi empat variabel, $V(T, p, n_\text{A}, n_\text{B})$. Turunan parsial terhadap $n_\text{A}$ berarti: ubah $n_\text{A}$ sedikit, tahan *T*, *p*, dan $n_\text{B}$, lalu lihat perubahan *V*. Diferensial totalnya pada *T* dan *p* tetap adalah
$$
dV = \left(\frac{\partial V}{\partial n_\text{A}}\right)dn_\text{A} + \left(\frac{\partial V}{\partial n_\text{B}}\right)dn_\text{B} = V_\text{A}\,dn_\text{A} + V_\text{B}\,dn_\text{B} .
$$
:::

Dari diferensial itu kita dapat memperoleh volume total. Bayangkan campuran dibangun dari nol dengan menambahkan A dan B **bersamaan** dalam perbandingan tetap, sehingga komposisinya selalu sama. Karena komposisi tidak berubah, $V_\text{A}$ dan $V_\text{B}$ juga tetap selama penambahan, dan integralnya sederhana:

$$
V = n_\text{A}V_\text{A} + n_\text{B}V_\text{B} . \qquad \text{(9.2)}
$$

Volume total adalah jumlah volume molar parsial dikali banyaknya mol, **asalkan** volume molar parsial yang dipakai adalah nilai pada komposisi campuran itu. Untuk zat murni, (9.2) kembali ke $V = nV_\text{m}$. Untuk campuran ideal, tempat molekul-molekul tidak peduli siapa tetangganya, $V_\text{J} = V^*_\text{m,J}$, volume molar zat murni (tanda bintang menandai zat murni), dan volume bersifat aditif. Untuk campuran nyata, selisih $V_\text{J} - V^*_\text{m,J}$ mengukur seberapa besar lingkungan baru mengubah ruang yang ditempati molekul J.

::: {.contoh}
**Contoh 9.1 · Tiga mililiter yang hilang**

Etanol (rapatan 0,7849 g mL⁻¹, *M* = 46,07 g mol⁻¹) sebanyak 50,0 mL dicampur dengan 50,0 mL air (rapatan 0,9970 g mL⁻¹, *M* = 18,02 g mol⁻¹) pada 25 °C. Pada komposisi campuran yang terbentuk, volume molar parsial etanol 56,34 cm³ mol⁻¹ dan air 17,88 cm³ mol⁻¹. Hitung volume campuran.

**Penyelesaian.** Banyaknya mol: etanol $(50{,}0)(0{,}7849)/46{,}07 = 0{,}8519$ mol, air $(50{,}0)(0{,}9970)/18{,}02 = 2{,}767$ mol. Fraksi mol etanol $0{,}8519/3{,}619 = 0{,}235$. Dari (9.2):
$$
V = (0{,}8519)(56{,}34) + (2{,}767)(17{,}88) = 48{,}0 + 49{,}5 = 97{,}5\ \text{cm}^3 .
$$

**Memahami hasil.** Volume molar etanol murni 58,68 cm³ mol⁻¹ dan air murni 18,07 cm³ mol⁻¹. Dalam campuran, kedua zat menempati ruang lebih sedikit: etanol kehilangan sekitar 2,3 cm³ per mol, air sekitar 0,2 cm³ per mol. Tiga mililiter itu tidak hilang; molekul-molekul hanya tersusun lebih rapat karena ikatan hidrogen antara etanol dan air, dan karena gugus etil yang kecil dapat menyelip ke dalam rongga jaringan air.
:::

Volume hanyalah contoh pertama. Setiap besaran ekstensif *X* (entalpi, entropi, energi Gibbs, kapasitas kalor) mempunyai besaran molar parsialnya sendiri, $X_\text{J} = (\partial X/\partial n_\text{J})_{T,p,n'}$, dan untuk setiap besaran itu berlaku hubungan seperti (9.2):

$$
X = \sum_\text{J} n_\text{J}X_\text{J} . \qquad \text{(9.3)}
$$

Dari semua besaran molar parsial, satu menonjol: energi Gibbs molar parsial, karena energi Gibbs menentukan arah proses pada suhu dan tekanan tetap. Kita akan membahasnya di subbab 9.3. Lebih dulu, mari kita lihat bagaimana volume molar parsial diukur.

::: {.kuis}
**Kuis cepat 9.1** Bila volume molar parsial etanol dalam suatu campuran lebih kecil daripada volume molar etanol murni, apakah volume campuran lebih kecil atau lebih besar daripada jumlah volume komponennya sebelum dicampur? Anggap volume molar parsial air sama dengan volume molar air murni.
:::


## 9.2 Volume molar parsial

Definisi (9.1) langsung memberi cara pertama mengukurnya, yaitu **metode garis singgung**. Siapkan sederet larutan dengan jumlah pelarut tetap, misalnya 1 kg air, dan jumlah zat terlarut berbeda-beda. Ukur volume setiap larutan, gambarkan *V* terhadap banyaknya mol zat terlarut, dan kemiringan kurva di setiap titik adalah volume molar parsial zat terlarut pada komposisi itu. Bila data dinyatakan sebagai rumus empiris, kemiringan itu diperoleh dengan menurunkannya.

::: {.contoh}
**Contoh 9.2 · Larutan garam dapur**

Volume larutan NaCl dalam 1,000 kg air pada 25 °C mengikuti rumus empiris
$$
V/\text{cm}^3 = 1002{,}96 + 16{,}62\,b + 1{,}77\,b^{3/2} + 0{,}12\,b^2 ,
$$
dengan *b* molalitas NaCl dalam mol kg⁻¹ (pada 1 kg air, *b* sama dengan banyaknya mol NaCl). Hitung volume molar parsial NaCl dan air pada *b* = 1,000 mol kg⁻¹.

**Penyelesaian.** Turunkan terhadap *b*:
$$
V_\text{NaCl} = \frac{\partial V}{\partial b} = 16{,}62 + \tfrac32(1{,}77)b^{1/2} + 2(0{,}12)b = 16{,}62 + 2{,}655 + 0{,}24 = 19{,}52\ \text{cm}^3\ \text{mol}^{-1} .
$$
Volume larutan pada *b* = 1: $V = 1002{,}96 + 16{,}62 + 1{,}77 + 0{,}12 = 1021{,}47$ cm³. Banyaknya air $1000/18{,}015 = 55{,}51$ mol. Dari (9.2):
$$
V_\text{air} = \frac{V - n_\text{NaCl}V_\text{NaCl}}{n_\text{air}} = \frac{1021{,}47 - 19{,}52}{55{,}51} = 18{,}050\ \text{cm}^3\ \text{mol}^{-1} .
$$

**Memahami hasil.** Volume molar air murni adalah $1002{,}96/55{,}51 = 18{,}068$ cm³ mol⁻¹, sehingga air dalam larutan garam menempati ruang sedikit lebih kecil. Lebih menarik lagi, volume molar parsial NaCl pada larutan encer (*b* → 0) adalah 16,6 cm³ mol⁻¹, jauh lebih kecil daripada volume molar NaCl padat, 27,0 cm³ mol⁻¹. Ion-ion Na⁺ dan Cl⁻ menarik molekul air di sekitarnya dengan sangat kuat sehingga air di sekeliling ion termampatkan. Gejala ini disebut **elektrostriksi**.
:::

Pada beberapa garam, elektrostriksi begitu kuat sehingga volume molar parsial zat terlarut menjadi **negatif**. Untuk MgSO₄ dalam air encer, nilainya sekitar −1,4 cm³ mol⁻¹: menambahkan sedikit MgSO₄ ke dalam air justru **mengurangi** volume. Ion Mg²⁺ yang kecil dan bermuatan dua menarik molekul-molekul air begitu rapat sehingga penyusutan air lebih besar daripada ruang yang ditempati ion-ion itu sendiri.

::: {.awas}
**Volume molar parsial bukan ukuran molekul.** Volume molar parsial adalah sifat **campuran**, yaitu perubahan volume total ketika zat ditambahkan. Ia memuat ruang yang ditempati molekul itu sendiri **ditambah** perubahan susunan semua molekul di sekitarnya. Karena itu ia dapat lebih kecil daripada volume zat murninya, dan bahkan dapat negatif, padahal setiap molekul jelas menempati ruang positif.
:::

Cara kedua, yang lebih praktis untuk campuran dua cairan dengan rentang komposisi lebar, adalah **metode titik potong**. Gambarkan volume molar campuran $V_\text{m} = V/(n_\text{A} + n_\text{B})$, atau lebih baik volume pencampuran per mol $\Delta_\text{mix}V_\text{m} = V_\text{m} - x_\text{A}V^*_\text{m,A} - x_\text{B}V^*_\text{m,B}$, terhadap fraksi mol. Tarik garis singgung pada kurva di komposisi yang diinginkan. Titik potong garis singgung itu dengan sumbu tegak di $x_\text{B} = 0$ dan $x_\text{B} = 1$ memberi volume molar parsial A dan B (atau, untuk $\Delta_\text{mix}V_\text{m}$, selisihnya terhadap zat murni). Gambar 9.1 memperlihatkan cara ini untuk campuran etanol–air.

![Gambar 9.1 Perubahan volume pada pencampuran etanol dan air pada 25 °C, per mol campuran (kurva pendekatan yang dihaluskan dari data terukur). Garis singgung di $x_\text{etanol} = 0{,}30$ memotong sumbu kiri dan kanan pada selisih volume molar parsial air dan etanol terhadap volume molar zat murninya.](fig/b09-vmix.png){width=72%}

Mengapa titik potong itu memberi volume molar parsial? Tuliskan $V_\text{m} = x_\text{A}V_\text{A} + x_\text{B}V_\text{B}$ (bagi (9.2) dengan *n* total). Dapat ditunjukkan (lihat Pembahasan soal terpilih di akhir bab) bahwa garis singgung pada kurva $V_\text{m}(x_\text{B})$ di suatu titik adalah garis lurus $x_\text{A}V_\text{A} + x_\text{B}V_\text{B}$, dengan $V_\text{A}$ dan $V_\text{B}$ dihitung di titik itu dan dipandang tetap. Di $x_\text{B} = 0$ garis itu bernilai $V_\text{A}$; di $x_\text{B} = 1$ bernilai $V_\text{B}$.

::: {.contoh}
**Contoh 9.3 · Membaca Gambar 9.1**

Pada $x_\text{etanol} = 0{,}30$, garis singgung pada Gambar 9.1 memotong sumbu kiri di −0,32 cm³ mol⁻¹ dan sumbu kanan di −2,00 cm³ mol⁻¹. Hitung volume molar parsial air dan etanol, dan periksa hasilnya dengan menghitung volume molar campuran ($\Delta_\text{mix}V_\text{m} = -0{,}82$ cm³ mol⁻¹ pada komposisi itu).

**Penyelesaian.** $V_\text{air} = 18{,}07 - 0{,}32 = 17{,}75$ cm³ mol⁻¹, $V_\text{etanol} = 58{,}68 - 2{,}00 = 56{,}68$ cm³ mol⁻¹.

Pemeriksaan: $V_\text{m} = (0{,}70)(17{,}75) + (0{,}30)(56{,}68) = 12{,}43 + 17{,}00 = 29{,}43$ cm³ mol⁻¹. Dari zat murni dan volume pencampuran: $(0{,}70)(18{,}07) + (0{,}30)(58{,}68) - 0{,}82 = 12{,}65 + 17{,}60 - 0{,}82 = 29{,}43$ cm³ mol⁻¹. Cocok.

**Memahami hasil.** Pada komposisi ini etanol menyusut jauh lebih banyak daripada air, sekitar 3,4% berbanding 1,8%. Garis singgung meringkas dua informasi sekaligus: kemiringan kurva memberi selisih kedua volume molar parsial, dan ketinggian titik singgung memberi rata-ratanya.
:::

Dengan cara ini volume molar parsial dapat diperoleh pada setiap komposisi. Gambar 9.2 memperlihatkan hasilnya untuk seluruh rentang. Perhatikan pola yang mencolok: ketika volume molar parsial etanol naik, volume molar parsial air turun, dan sebaliknya. Keduanya tidak bebas. Subbab 9.4 akan menunjukkan bahwa pola cermin ini adalah keharusan termodinamika.

![Gambar 9.2 Volume molar parsial etanol (sumbu kiri) dan air (sumbu kanan) dalam campuran etanol–air pada 25 °C (dari kurva pendekatan pada Gambar 9.1). Ketika yang satu naik, yang lain turun.](fig/b09-vparsial.png){width=72%}

::: {.contoh}
**Contoh 9.4 · Meracik satu liter campuran**

Seorang analis memerlukan tepat 1000 cm³ campuran etanol–air dengan fraksi mol etanol 0,500. Pada komposisi itu, $V_\text{etanol} = 57{,}63$ dan $V_\text{air} = 17{,}12$ cm³ mol⁻¹. Berapa volume etanol murni dan air murni yang harus diukur?

**Penyelesaian.** Dengan $n_\text{etanol} = n_\text{air} = n$, dari (9.2): $1000 = n(57{,}63 + 17{,}12)$, sehingga $n = 13{,}38$ mol. Volume zat murni: etanol $(13{,}38)(58{,}68) = 785{,}0$ cm³, air $(13{,}38)(18{,}07) = 241{,}7$ cm³.

**Memahami hasil.** Jumlah kedua volume itu 1026,7 cm³, hampir 27 cm³ lebih banyak daripada larutan yang dihasilkan. Karena itu kadar alkohol "persen volume" selalu didefinisikan sebagai volume etanol murni yang dipakai per volume **larutan akhir** pada suhu tertentu (20 °C), bukan per jumlah volume yang dicampurkan. Kesalahan ini sering terjadi ketika mengencerkan alkohol 96% untuk antiseptik: menambahkan air sampai volume tertentu tidak sama dengan menambahkan sejumlah volume air.
:::

::: {.contoh}
**Contoh 9.5 · Garis singgung dari data laboratorium**

Di laboratorium, rumus empiris belum tersedia; yang ada hanya hasil pengukuran. Tiga larutan NaCl dalam 1,000 kg air pada 25 °C mempunyai volume berikut:

| $n_\text{NaCl}$ (mol) | 0,900 | 1,000 | 1,100 |
|---|---|---|---|
| *V* (cm³) | 1019,53 | 1021,47 | 1023,43 |

Taksir volume molar parsial NaCl pada 1,000 mol kg⁻¹.

**Penyelesaian.** Kemiringan kurva di titik tengah ditaksir dengan selisih terpusat:
$$
V_\text{NaCl} \approx \frac{V(1{,}100) - V(0{,}900)}{1{,}100 - 0{,}900} = \frac{1023{,}43 - 1019{,}53}{0{,}200} = 19{,}5\ \text{cm}^3\ \text{mol}^{-1} .
$$

**Memahami hasil.** Hasilnya sama dengan Contoh 9.2, yang memakai turunan rumus. Dalam praktik, selisih volumenya hanya beberapa sentimeter kubik dari sekitar seribu, sehingga volume harus diukur sangat teliti, biasanya dengan **piknometer** atau densitometer osilasi yang mengukur rapatan sampai enam angka penting. Kesalahan 0,01 cm³ pada setiap volume sudah mengubah hasil sekitar 0,1 cm³ mol⁻¹.
:::

::: {.kuis}
**Kuis cepat 9.2** Pada Gambar 9.1, mengapa garis singgung di dekat $x_\text{etanol} = 0$ memotong sumbu kiri hampir tepat di nol?
:::


## 9.3 Potensial kimia

Energi Gibbs molar parsial diberi nama dan lambang tersendiri, karena perannya jauh melampaui besaran molar parsial lain:

::: {.inti}
$$
\mu_\text{J} = \left(\frac{\partial G}{\partial n_\text{J}}\right)_{T,\,p,\,n'} . \qquad \text{(9.4)}
$$
**Potensial kimia** zat J: pertambahan energi Gibbs campuran bila satu mol J ditambahkan pada suhu, tekanan, dan komposisi tetap. Untuk zat murni, $\mu = G_\text{m}$.
:::

Menurut (9.3), energi Gibbs campuran adalah $G = \sum_\text{J} n_\text{J}\mu_\text{J}$. Potensial kimia adalah sumbangan per mol setiap zat terhadap energi Gibbs campuran, persis seperti volume molar parsial adalah sumbangan per mol terhadap volume.

Sekarang kita dapat menulis ulang persamaan fundamental untuk sistem yang komposisinya dapat berubah, karena reaksi kimia atau karena zat masuk dan keluar. Energi Gibbs kini bergantung pada *T*, *p*, dan banyaknya mol setiap zat, sehingga diferensial totalnya mempunyai suku tambahan untuk setiap zat:

::: {.inti}
$$
dG = -S\,dT + V\,dp + \sum_\text{J}\mu_\text{J}\,dn_\text{J} . \qquad \text{(9.5)}
$$
**Persamaan fundamental termodinamika kimia.** Dua suku pertama sudah kita kenal dari (7.8); suku ketiga menyatakan perubahan *G* karena perubahan komposisi.
:::

Persamaan (9.5) adalah titik awal hampir semua bab berikutnya. Pada suhu dan tekanan tetap ia menjadi $dG = \sum_\text{J}\mu_\text{J}\,dn_\text{J}$, dan karena $-dG$ adalah kerja bukan-ekspansi maksimum (subbab 7.4), potensial kimia juga mengukur kerja maksimum yang dapat diperoleh dari perubahan komposisi. Sel elektrokimia di Bab 13 mengubah selisih potensial kimia langsung menjadi kerja listrik.

::: {.dalam}
**Lebih dalam: empat wajah potensial kimia.** Suku $\sum\mu_\text{J}\,dn_\text{J}$ muncul dengan cara yang sama dalam keempat persamaan fundamental. Dengan menambahkannya ke $dU = T\,dS - p\,dV$ dan mengulang penurunan subbab 7.5, diperoleh
$$
\mu_\text{J} = \left(\frac{\partial U}{\partial n_\text{J}}\right)_{S,V,n'} = \left(\frac{\partial H}{\partial n_\text{J}}\right)_{S,p,n'} = \left(\frac{\partial A}{\partial n_\text{J}}\right)_{T,V,n'} = \left(\frac{\partial G}{\partial n_\text{J}}\right)_{T,p,n'} .
$$
Keempatnya adalah besaran yang sama, tetapi hanya yang terakhir merupakan besaran molar **parsial**, karena hanya *G* yang diturunkan pada *T* dan *p* tetap. Bentuk pertama menunjukkan bahwa potensial kimia mengukur berapa energi dalam bertambah bila satu mol zat ditambahkan tanpa mengubah entropi dan volume. Itulah sebabnya Gibbs, yang memperkenalkannya pada 1876, menyebutnya "potensial".
:::

### Ke mana zat bergerak

Arti paling penting dari potensial kimia adalah arah. Bayangkan zat J dapat berpindah antara dua daerah, α dan β, misalnya dua fasa, atau dua sisi sebuah membran, pada suhu dan tekanan tetap. Bila $dn$ mol J berpindah dari α ke β, menurut (9.5):

$$
dG = \mu_\text{J}(\beta)\,dn - \mu_\text{J}(\alpha)\,dn = \left[\mu_\text{J}(\beta) - \mu_\text{J}(\alpha)\right]dn . \qquad \text{(9.6)}
$$

Ini persis argumen subbab 8.2, kini untuk satu komponen di dalam campuran. Perpindahan spontan bila *dG* < 0, yaitu bila $\mu_\text{J}(\alpha) > \mu_\text{J}(\beta)$. Maka:

::: {.inti}
**Zat berpindah secara spontan dari tempat dengan potensial kimia tinggi ke tempat dengan potensial kimia rendah.** Kesetimbangan tercapai bila potensial kimia setiap zat sama di semua tempat yang dapat dijangkaunya.
:::

Perhatikan kata "setiap zat". Dalam campuran, setiap komponen mempunyai potensial kimianya sendiri, dan masing-masing bergerak menurut potensial kimianya sendiri. Oksigen dapat mengalir dari udara ke dalam darah sementara karbon dioksida mengalir ke arah sebaliknya, melewati membran yang sama pada saat yang sama, karena keduanya menuruni lereng potensial kimia masing-masing.

Analoginya dengan potensial listrik sangat dekat. Muatan listrik mengalir dari potensial tinggi ke rendah, dan aliran berhenti ketika potensial sama. Massa mengalir menuruni potensial gravitasi. Kalor mengalir dari suhu tinggi ke rendah. Potensial kimia adalah "suhu" bagi materi: ia memberi tahu ke mana setiap zat ingin pergi.

::: {.contoh}
**Contoh 9.6 · Iodin di antara dua pelarut**

Iodin larut sedikit dalam air dan jauh lebih baik dalam tetraklorometana (CCl₄). Larutan iodin dalam air dikocok bersama CCl₄ murni. Jelaskan dengan potensial kimia apa yang terjadi, dan kapan prosesnya berhenti.

**Penyelesaian.** Mula-mula tidak ada iodin dalam CCl₄. Seperti akan kita lihat di subbab 9.5 dan Bab 10, potensial kimia zat terlarut naik bila konsentrasinya naik dan turun tanpa batas bila konsentrasinya menuju nol. Jadi $\mu_{\text{I}_2}(\text{CCl}_4)$ sangat rendah dan iodin berpindah dari air ke CCl₄. Ketika konsentrasi di CCl₄ naik dan di air turun, kedua potensial kimia saling mendekati. Perpindahan berhenti ketika $\mu_{\text{I}_2}(\text{air}) = \mu_{\text{I}_2}(\text{CCl}_4)$.

**Memahami hasil.** Pada kesetimbangan, konsentrasi iodin dalam CCl₄ sekitar 85 kali konsentrasinya dalam air. Konsentrasi tidak sama, tetapi potensial kimia sama. Molekul iodin yang nonpolar lebih "nyaman" dikelilingi CCl₄ yang juga nonpolar, sehingga pada konsentrasi yang sama potensial kimianya dalam CCl₄ jauh lebih rendah. Inilah prinsip ekstraksi pelarut, yang akan kita bahas secara kuantitatif di Bab 11.
:::

### Potensial kimia, suhu, dan tekanan

Karena $\mu_\text{J}$ adalah besaran molar parsial dari *G*, ia mewarisi sifat-sifat *G*. Dari (9.5), turunan campuran $\partial^2 G/\partial p\,\partial n_\text{J}$ dapat dihitung dalam dua urutan, dan keduanya harus sama (uji eksak subbab 3.6). Hasilnya dua hubungan yang meniru (7.9):

$$
\left(\frac{\partial\mu_\text{J}}{\partial p}\right)_{T,n} = V_\text{J} , \qquad \left(\frac{\partial\mu_\text{J}}{\partial T}\right)_{p,n} = -S_\text{J} . \qquad \text{(9.7)}
$$

Potensial kimia zat dalam campuran naik bila tekanan naik, dengan laju sama dengan volume molar parsialnya, dan turun bila suhu naik, dengan laju sama dengan entropi molar parsialnya. Hubungan pertama memberi cara "mengangkat" potensial kimia yang terlalu rendah, yaitu dengan menekan.

::: {.contoh}
**Contoh 9.7 · Tekanan untuk melawan osmosis**

Pada 25 °C, potensial kimia air dalam air laut sekitar 47,5 J mol⁻¹ lebih rendah daripada air murni (Bab 10 akan menunjukkan cara menghitungnya dari komposisi). Air laut dan air murni dipisahkan oleh membran yang hanya dapat dilewati air. (a) Ke arah mana air mengalir? (b) Berapa tekanan tambahan yang harus diberikan pada air laut agar aliran berhenti? Volume molar parsial air dalam air laut praktis 18,07 cm³ mol⁻¹.

**Penyelesaian.** (a) Dari air murni (μ tinggi) ke air laut (μ rendah).

(b) Tekanan tambahan Δ*p* pada air laut menaikkan μ air di sana sebesar $V_\text{air}\Delta p$ menurut (9.7), karena $V_\text{air}$ hampir tetap. Aliran berhenti bila kenaikan itu tepat menutup selisih:
$$
\Delta p = \frac{\Delta\mu}{V_\text{air}} = \frac{47{,}5\ \text{J mol}^{-1}}{18{,}07 \times 10^{-6}\ \text{m}^3\ \text{mol}^{-1}} = 2{,}63 \times 10^6\ \text{Pa} = 26\ \text{bar} .
$$

**Memahami hasil.** Tekanan ini disebut **tekanan osmotik** air laut; nilai terukurnya sekitar 27 bar. Selisih potensial kimia yang tampak kecil, kurang dari 50 J mol⁻¹, memerlukan tekanan setara dengan kolom air setinggi 260 m untuk dilawan. Pabrik desalinasi **osmosis balik** memberikan tekanan lebih besar lagi, 55–80 bar, supaya air mengalir dari air laut **ke** sisi air tawar, melawan arah alaminya.
:::

Gambar 9.3 memperlihatkan bentuk hubungan $\mu_\text{A} = \mu_\text{A}^* + RT\ln x_\text{A}$ untuk campuran ideal. Potensial kimia zat selalu lebih rendah di dalam campuran daripada dalam keadaan murni, karena ln *x* negatif untuk *x* < 1. Penurunannya kecil selama A masih dominan, tetapi menjadi sangat besar ketika A encer: pada $x_\text{A}$ = 0,01, μ sudah 11,4 kJ mol⁻¹ di bawah nilai murninya pada 25 °C. Itulah sebabnya pemurnian tahap terakhir selalu paling sulit: mengeluarkan sisa kotoran yang tinggal sedikit berarti melawan potensial kimia yang sangat rendah.

![Gambar 9.3 Potensial kimia komponen A dalam campuran ideal, relatif terhadap zat murni, pada dua suhu. Kurva turun perlahan dekat $x_\text{A}$ = 1 dan menukik tajam ketika A sangat encer; pada suhu lebih tinggi penurunannya lebih besar karena sebanding dengan *RT*.](fig/b09-mux.png){width=76%}

::: {.kuis}
**Kuis cepat 9.3** Dalam campuran gas, oksigen mempunyai potensial kimia lebih tinggi di tabung A daripada di tabung B, sedangkan nitrogen sebaliknya. Bila kedua tabung dihubungkan, bagaimana arah aliran masing-masing gas?
:::


## 9.4 Persamaan Gibbs–Duhem

Gambar 9.2 memperlihatkan bahwa volume molar parsial etanol dan air bergerak berlawanan arah. Apakah itu kebetulan untuk campuran ini? Tidak. Ia akibat langsung dari (9.3), dan berlaku untuk setiap besaran molar parsial, termasuk potensial kimia.

Kita mempunyai dua ungkapan untuk perubahan *G*. Dari $G = \sum n_\text{J}\mu_\text{J}$, aturan perkalian memberi
$$
dG = \sum_\text{J}\mu_\text{J}\,dn_\text{J} + \sum_\text{J}n_\text{J}\,d\mu_\text{J} .
$$
Dari persamaan fundamental (9.5), pada suhu dan tekanan tetap, $dG = \sum_\text{J}\mu_\text{J}\,dn_\text{J}$. Kedua ungkapan hanya dapat sama bila suku kedua pada yang pertama nol:

::: {.inti}
$$
\sum_\text{J}n_\text{J}\,d\mu_\text{J} = 0 \qquad (T, p\ \text{tetap}). \qquad \text{(9.8)}
$$
**Persamaan Gibbs–Duhem.** Potensial kimia komponen-komponen suatu campuran tidak dapat berubah secara bebas. Untuk campuran dua zat: $d\mu_\text{B} = -(n_\text{A}/n_\text{B})\,d\mu_\text{A}$.
:::

Arti fisisnya: bila komposisi campuran dua zat berubah sedikit dan potensial kimia A naik, potensial kimia B harus turun, dan sebaliknya. Lebih dari itu, besarnya perubahan diatur oleh perbandingan mol. Penurunan yang sama berlaku untuk setiap besaran molar parsial, sehingga untuk volume:

$$
n_\text{A}\,dV_\text{A} + n_\text{B}\,dV_\text{B} = 0 . \qquad \text{(9.9)}
$$

::: {.contoh}
**Contoh 9.8 · Memeriksa Gambar 9.2**

Pada $x_\text{etanol} = 0{,}30$, kemiringan kurva volume molar parsial pada Gambar 9.2 adalah $dV_\text{etanol}/dx_\text{etanol} = +5{,}27$ cm³ mol⁻¹ dan $dV_\text{air}/dx_\text{etanol} = -2{,}26$ cm³ mol⁻¹. Tunjukkan bahwa keduanya memenuhi persamaan Gibbs–Duhem.

**Penyelesaian.** Bagi (9.9) dengan *n* total dan dengan $dx_\text{etanol}$:
$$
x_\text{etanol}\frac{dV_\text{etanol}}{dx_\text{etanol}} + x_\text{air}\frac{dV_\text{air}}{dx_\text{etanol}} = (0{,}30)(5{,}27) + (0{,}70)(-2{,}26) = 1{,}581 - 1{,}582 \approx 0 .
$$

**Memahami hasil.** Kemiringan kurva air lebih kecil, tetapi dikalikan fraksi mol yang lebih besar, sehingga keduanya tepat saling meniadakan. Dalam praktik, persamaan Gibbs–Duhem dipakai dua arah: untuk **memeriksa** apakah data terukur konsisten secara termodinamika, dan untuk **menghitung** besaran molar parsial satu komponen bila komponen lain sudah diketahui.
:::

Gibbs–Duhem mempunyai akibat yang sangat penting bagi larutan encer. Bila B adalah zat terlarut dalam jumlah sedikit, $n_\text{A}/n_\text{B}$ sangat besar, sehingga perubahan kecil pada potensial kimia pelarut berarti perubahan besar pada potensial kimia zat terlarut.

::: {.contoh}
**Contoh 9.9 · Pelarut yang tenang, zat terlarut yang peka**

Dalam larutan dengan $x_\text{A} = 0{,}90$ dan $x_\text{B} = 0{,}10$, sedikit B ditambahkan sehingga potensial kimia pelarut A turun 50 J mol⁻¹. Berapa perubahan potensial kimia B?

**Penyelesaian.** Dari (9.8) dalam fraksi mol: $d\mu_\text{B} = -(x_\text{A}/x_\text{B})\,d\mu_\text{A} = -(0{,}90/0{,}10)(-50) = +450$ J mol⁻¹.

**Memahami hasil.** Potensial kimia zat terlarut berubah sembilan kali lebih banyak daripada pelarut. Bila larutan makin encer, perbandingan ini makin besar. Dalam bahasa sehari-hari: pelarut hampir "tidak merasakan" kehadiran zat terlarut, sedangkan zat terlarut sangat merasakan setiap perubahan konsentrasinya sendiri. Di Bab 10 kita akan melihat bahwa sifat-sifat koligatif, seperti penurunan titik beku, berasal dari perubahan kecil potensial kimia pelarut ini.
:::

::: {.terapan}
**Mengukur zat yang tidak menguap lewat pelarutnya.** Potensial kimia sukrosa dalam air tidak dapat diukur langsung, karena sukrosa tidak menguap. Tetapi potensial kimia **air** dalam larutan sukrosa dapat diukur dengan mudah, dari tekanan uap air di atas larutan pada berbagai konsentrasi. Persamaan Gibbs–Duhem kemudian diintegralkan untuk memperoleh potensial kimia sukrosa. Cara inilah yang dipakai untuk memperoleh sebagian besar data termodinamika gula, protein, dan polimer dalam larutan. Prinsip yang sama mendasari **osmometer tekanan uap**, alat untuk menentukan massa molar polimer dan biomolekul.
:::

::: {.dalam}
**Lebih dalam: bentuk lengkap Gibbs–Duhem.** Bila suhu dan tekanan juga boleh berubah, penurunan yang sama dengan (9.5) lengkap memberi
$$
S\,dT - V\,dp + \sum_\text{J}n_\text{J}\,d\mu_\text{J} = 0 .
$$
Untuk satu zat murni, bentuk ini menjadi $d\mu = -S_\text{m}\,dT + V_\text{m}\,dp$, yang sudah kita pakai untuk menurunkan persamaan Clapeyron. Persamaan ini juga menjelaskan aturan fasa: dari *C* + 2 variabel intensif (*T*, *p*, dan *C* potensial kimia), setiap fasa memberikan satu persamaan Gibbs–Duhem yang mengikat mereka, sehingga yang tersisa bebas adalah *C* + 2 − *P*. Itulah aturan fasa (8.9), yang akan kita pakai lagi di Bab 11.
:::

Persamaan Gibbs–Duhem juga dapat dipakai untuk **membangun** potensial kimia satu komponen dari komponen lain. Contoh berikut melakukannya, dan hasilnya akan menjadi titik awal Bab 10.

::: {.contoh}
**Contoh 9.10 · Dari pelarut ke zat terlarut**

Misalkan dalam suatu campuran dua zat, pada suhu dan tekanan tetap, potensial kimia A mengikuti $\mu_\text{A} = \mu_\text{A}^* + RT\ln x_\text{A}$ pada semua komposisi. Pakai persamaan Gibbs–Duhem untuk menentukan bentuk $\mu_\text{B}$.

**Rencana.** Nyatakan $d\mu_\text{A}$ dengan $dx_\text{A}$, pakai $d\mu_\text{B} = -(x_\text{A}/x_\text{B})\,d\mu_\text{A}$, lalu integralkan.

**Penyelesaian.** $d\mu_\text{A} = RT\,dx_\text{A}/x_\text{A}$. Maka
$$
d\mu_\text{B} = -\frac{x_\text{A}}{x_\text{B}}\cdot\frac{RT\,dx_\text{A}}{x_\text{A}} = -\frac{RT\,dx_\text{A}}{x_\text{B}} = \frac{RT\,dx_\text{B}}{x_\text{B}} ,
$$
karena $dx_\text{A} = -dx_\text{B}$. Integralkan: $\mu_\text{B} = \text{tetapan} + RT\ln x_\text{B}$. Pada $x_\text{B} = 1$ (B murni), $\mu_\text{B} = \mu_\text{B}^*$, sehingga tetapannya $\mu_\text{B}^*$:
$$
\mu_\text{B} = \mu_\text{B}^* + RT\ln x_\text{B} .
$$

**Memahami hasil.** Bila satu komponen mengikuti hukum logaritma ini di seluruh rentang komposisi, komponen lain **harus** mengikutinya juga. Campuran seperti itu disebut **larutan ideal**, dan rumus $\mu = \mu^* + RT\ln x$ akan menjadi alat utama Bab 10. Perhatikan kemiripannya dengan rumus potensial kimia gas (9.11) di subbab berikutnya: fraksi mol dalam larutan memainkan peran yang sama dengan tekanan parsial dalam gas.
:::

::: {.kuis}
**Kuis cepat 9.4** Seorang mahasiswa melaporkan bahwa dalam campuran dua cairan, ketika fraksi mol B dinaikkan, volume molar parsial A dan B **keduanya** naik. Apakah laporannya mungkin benar?
:::


## 9.5 Potensial kimia gas ideal dan gas nyata

Untuk menghitung arah perpindahan zat, kita perlu rumus potensial kimia sebagai fungsi komposisi. Gas adalah tempat terbaik untuk memulai, karena rumusnya sudah hampir kita miliki.

### Gas ideal murni dan campuran gas ideal

Di subbab 7.8 kita menurunkan energi Gibbs molar gas ideal murni, $G_\text{m} = G_\text{m}^\circ + RT\ln(p/p^\circ)$. Untuk zat murni, $\mu = G_\text{m}$, sehingga

$$
\mu = \mu^\circ + RT\ln\frac{p}{p^\circ} . \qquad \text{(9.10)}
$$

Besaran $\mu^\circ$ disebut **potensial kimia standar**, yaitu potensial kimia gas pada tekanan standar $p^\circ = 1$ bar. Ia hanya bergantung pada suhu. Seluruh ketergantungan pada tekanan terkumpul di suku logaritma.

Bagaimana dengan gas dalam campuran? Dalam campuran gas ideal, molekul-molekul tidak saling berinteraksi, sehingga setiap komponen berperilaku seolah-olah ia sendirian di dalam wadah, dengan tekanan sama dengan tekanan parsialnya $p_\text{J} = x_\text{J}p$. Bayangkan campuran itu dipisahkan dari gas J murni oleh membran yang hanya dapat dilewati J. Molekul J akan mengalir melewati membran sampai tekanan J murni di sisi lain sama dengan tekanan parsial J di dalam campuran; tidak ada alasan lain bagi molekul J untuk lebih menyukai salah satu sisi, karena di kedua sisi ia tidak "merasakan" molekul lain. Pada kesetimbangan itu, potensial kimia J di kedua sisi sama, dan di sisi murni nilainya diberikan oleh (9.10) dengan $p = p_\text{J}$. Maka

::: {.inti}
$$
\mu_\text{J} = \mu_\text{J}^\circ + RT\ln\frac{p_\text{J}}{p^\circ} . \qquad \text{(9.11)}
$$
**Potensial kimia komponen campuran gas ideal.** Potensial kimia naik secara logaritmik dengan tekanan parsial. Ketika $p_\text{J} \to 0$, $\mu_\text{J} \to -\infty$: zat yang sangat encer mempunyai dorongan sangat kuat untuk masuk ke tempat yang belum memilikinya.
:::

Suku logaritma ini adalah sumber matematis semua gejala yang akan kita bahas di bab-bab berikutnya: tekanan uap larutan, sifat koligatif, tetapan kesetimbangan, dan persamaan Nernst. Ia juga menjelaskan mengapa tidak ada zat yang dapat dimurnikan sempurna: menghilangkan bagian terakhir suatu pengotor berarti melawan potensial kimia yang turun tanpa batas.

::: {.contoh}
**Contoh 9.11 · Pertukaran gas di paru-paru**

Pada 37 °C, tekanan parsial O₂ di dalam alveolus paru-paru sekitar 0,13 bar, sedangkan di dalam darah vena yang datang ke paru-paru sekitar 0,053 bar. Untuk CO₂, tekanan parsial di alveolus sekitar 0,053 bar dan di darah vena sekitar 0,061 bar. Anggap tekanan parsial gas terlarut dalam darah sama dengan tekanan parsial gas yang setimbang dengannya. Hitung selisih potensial kimia setiap gas antara alveolus dan darah, dan tentukan arah perpindahannya.

**Penyelesaian.** Dari (9.11), $\mu^\circ$ saling menghapus, sehingga $\Delta\mu = RT\ln(p_\text{akhir}/p_\text{awal})$, dengan *RT* = (8,314)(310,15) = 2579 J mol⁻¹.

O₂, dari alveolus ke darah: $\Delta\mu = 2579\ln(0{,}053/0{,}13) = -2{,}31$ kJ mol⁻¹. Negatif: O₂ masuk ke darah.

CO₂, dari darah ke alveolus: $\Delta\mu = 2579\ln(0{,}053/0{,}061) = -0{,}36$ kJ mol⁻¹. Negatif: CO₂ keluar dari darah.

**Memahami hasil.** Kedua gas menuruni lereng potensial kimia masing-masing melewati membran alveolus yang sama, dalam arah berlawanan. Lereng CO₂ jauh lebih landai, tetapi CO₂ larut dan berdifusi sekitar dua puluh kali lebih cepat daripada O₂ melewati jaringan, sehingga selisih kecil itu sudah cukup. Tubuh tidak memerlukan pompa untuk bernapas di tingkat molekul; termodinamika yang melakukannya.
:::

### Energi Gibbs pencampuran

Dengan (9.11), kita dapat menghitung energi Gibbs pencampuran gas ideal. Mula-mula, $n_\text{A}$ mol A dan $n_\text{B}$ mol B berada dalam wadah terpisah, masing-masing pada tekanan *p*. Energi Gibbs awal adalah $G_\text{awal} = n_\text{A}(\mu_\text{A}^\circ + RT\ln p/p^\circ) + n_\text{B}(\mu_\text{B}^\circ + RT\ln p/p^\circ)$. Sekat diangkat dan gas bercampur pada tekanan total *p* yang sama; kini tekanan parsialnya $x_\text{A}p$ dan $x_\text{B}p$. Energi Gibbs akhir sama dengan awal, tetapi dengan *p* diganti $p_\text{A}$ dan $p_\text{B}$. Selisihnya:

$$
\Delta_\text{mix}G = n_\text{A}RT\ln\frac{p_\text{A}}{p} + n_\text{B}RT\ln\frac{p_\text{B}}{p} = nRT\left(x_\text{A}\ln x_\text{A} + x_\text{B}\ln x_\text{B}\right) . \qquad \text{(9.12)}
$$

Karena fraksi mol kurang dari satu, logaritmanya negatif dan $\Delta_\text{mix}G < 0$: gas ideal selalu bercampur dengan sendirinya. Turunan terhadap suhu memberi $\Delta_\text{mix}S = -(\partial\Delta_\text{mix}G/\partial T)_p = -nR(x_\text{A}\ln x_\text{A} + x_\text{B}\ln x_\text{B})$, tepat entropi pencampuran yang kita peroleh di Bab 6 dengan cara yang sama sekali berbeda. Dan karena $\Delta_\text{mix}G = \Delta_\text{mix}H - T\Delta_\text{mix}S$, entalpi pencampurannya **nol**. Pencampuran gas ideal didorong sepenuhnya oleh entropi.

::: {.contoh}
**Contoh 9.12 · Membuat udara, dan memisahkannya kembali**

(a) Hitung $\Delta_\text{mix}G$ untuk membuat 1,00 mol udara ($x_{\text{N}_2} = 0{,}79$, $x_{\text{O}_2} = 0{,}21$) dari N₂ dan O₂ murni pada 25 °C dan 1 bar. (b) Berapa kerja minimum untuk mengambil 1,00 mol O₂ murni dari atmosfer yang sangat besar, pada tekanan yang sama?

**Penyelesaian.** (a) Dari (9.12):
$$
\Delta_\text{mix}G = (1{,}00)(8{,}314)(298{,}15)\left[0{,}79\ln0{,}79 + 0{,}21\ln0{,}21\right] = (2479)(-0{,}5139) = -1{,}27\ \text{kJ} .
$$
(b) Mengambil O₂ dari atmosfer yang sangat besar tidak mengubah komposisi atmosfer. Kita memindahkan 1 mol O₂ dari tekanan parsial 0,21 bar ke O₂ murni 1 bar, sehingga kerja minimumnya sama dengan kenaikan potensial kimia:
$$
w_\text{min} = \Delta\mu = RT\ln\frac{1}{0{,}21} = (2479)(1{,}561) = 3{,}87\ \text{kJ mol}^{-1} .
$$

**Memahami hasil.** Pemisahan adalah kebalikan pencampuran, dan termodinamika memberinya harga minimum. Konsentrator oksigen di rumah sakit dan pabrik oksigen industri memakai energi beberapa kali lebih banyak daripada batas ini, karena proses yang berjalan dengan laju yang wajar tidak pernah reversibel. Perhatikan bahwa jawaban (b) lebih besar per mol daripada (a): mengambil sedikit zat dari campuran besar lebih "mahal" per mol daripada memisahkan seluruh campuran.
:::

::: {.terapan}
**Biaya menangkap CO₂ dari udara.** Penangkapan karbon langsung dari udara (*direct air capture*) harus memisahkan CO₂ yang tekanan parsialnya hanya sekitar 0,00042 bar. Dengan cara Contoh 9.12, kerja minimumnya $RT\ln(1/0{,}000\,42) = 19{,}3$ kJ per mol CO₂ pada 25 °C, atau sekitar 120 kWh per ton CO₂. Menangkap CO₂ dari gas buang cerobong pembangkit listrik, tempat fraksi molnya sekitar 0,12, hanya memerlukan $RT\ln(1/0{,}12) = 5{,}3$ kJ mol⁻¹, hampir empat kali lebih murah. Karena itu penangkapan karbon pertama-tama diterapkan di cerobong. Batas termodinamika ini tidak dapat dikalahkan oleh teknologi apa pun; teknologi hanya dapat mendekatinya. Instalasi nyata saat ini memerlukan beberapa kali lipat energi minimum itu.
:::

::: {.contoh}
**Contoh 9.13 · Kerja minimum mengisi tabung selam**

Udara diisikan ke tabung selam dari 1 bar sampai 200 bar pada 25 °C. Anggap udara gas ideal. (a) Berapa kenaikan potensial kimia O₂ dan N₂ per mol? (b) Berapa kerja minimum per mol udara?

**Penyelesaian.** (a) Tekanan parsial setiap gas naik dengan faktor 200, karena komposisi tidak berubah. Dari (9.11), untuk setiap gas: $\Delta\mu = RT\ln200 = (2479)(5{,}298) = 13{,}1$ kJ mol⁻¹.

(b) Untuk pemampatan isotermal reversibel, kerja minimum sama dengan kenaikan energi Gibbs: $w_\text{min} = \sum n_\text{J}\Delta\mu_\text{J} = (0{,}79 + 0{,}21)(13{,}1) = 13{,}1$ kJ per mol udara.

**Memahami hasil.** Hasil ini tepat sama dengan kalor yang harus dibuang kompresor dalam Contoh 6.6: pada proses isotermal gas ideal, Δ*H* = 0, sehingga $\Delta G = -T\Delta S$, dan seluruh kerja yang masuk keluar lagi sebagai kalor. Energi yang "tersimpan" di dalam tabung bukan energi dalam yang lebih besar, tetapi energi Gibbs yang lebih besar, yaitu entropi yang lebih kecil. Ketika penyelam menghirup udara itu melalui regulator, kemampuan melakukan kerja tersebut terbuang sebagai pemuaian tak reversibel.
:::

### Gas nyata: fugasitas

Rumus (9.10) sangat elegan, tetapi hanya berlaku untuk gas ideal. Bab 2 menunjukkan bahwa gas nyata menyimpang, terutama pada tekanan tinggi. Bagaimana potensial kimia gas nyata dinyatakan?

G. N. Lewis memberi jawaban yang cerdik: **pertahankan bentuk rumusnya, dan ganti tekanan dengan besaran baru** yang disebut **fugasitas**, *f*:

::: {.inti}
$$
\mu = \mu^\circ + RT\ln\frac{f}{p^\circ} , \qquad f = \varphi p . \qquad \text{(9.13)}
$$
**Fugasitas** *f* adalah "tekanan efektif" gas nyata: tekanan yang harus dimiliki gas ideal agar potensial kimianya sama dengan gas nyata itu. **Koefisien fugasitas** φ mengukur penyimpangan dari keidealan; φ → 1 bila *p* → 0.
:::

Keadaan standar $\mu^\circ$ di sini adalah **gas ideal hipotetis** pada 1 bar: keadaan yang tidak pernah benar-benar ada, tetapi mempunyai nilai yang jelas, karena semua gas nyata menjadi ideal pada tekanan rendah. Dengan pilihan ini, semua penyimpangan dari keidealan terkumpul di dalam φ, dan semua tabel $\mu^\circ$ (yaitu tabel $\Delta_\text{f}G^\circ$) tetap berlaku untuk gas nyata.

Bagaimana φ dihitung? Bandingkan bagaimana potensial kimia gas nyata dan gas ideal berubah dengan tekanan pada suhu tetap. Untuk keduanya, $d\mu = V_\text{m}\,dp$ (dari (9.7) untuk zat murni). Untuk gas ideal $V_\text{m} = RT/p$; untuk gas nyata $V_\text{m} = ZRT/p$, dengan *Z* faktor kompresi dari Bab 2. Selisih kedua potensial kimia adalah $RT\ln\varphi$, dan selisih itu bertambah sebesar $(V_\text{m} - RT/p)\,dp = RT(Z - 1)\,dp/p$. Mulai dari tekanan nol, tempat kedua gas sama:

::: {.inti}
$$
\ln\varphi = \int_0^p\frac{Z - 1}{p}\,dp . \qquad \text{(9.14)}
$$
**Koefisien fugasitas dari persamaan keadaan.** Bila *Z* < 1 (tarikan dominan), φ < 1: gas nyata mempunyai potensial kimia **lebih rendah** daripada gas ideal pada tekanan yang sama. Bila *Z* > 1 (tolakan dominan), φ > 1.
:::

Untuk tekanan sedang, persamaan virial $Z = 1 + Bp/RT$ (subbab 2.7) membuat integralnya mudah: $(Z - 1)/p = B/RT$, tetap, sehingga

$$
\ln\varphi \approx \frac{Bp}{RT} . \qquad \text{(9.15)}
$$

::: {.contoh}
**Contoh 9.14 · Fugasitas CO₂ pada 10 bar**

Koefisien virial kedua CO₂ pada 25 °C adalah $B = -125$ cm³ mol⁻¹. Hitung koefisien fugasitas dan fugasitas CO₂ pada 10,0 bar, serta selisih potensial kimianya terhadap gas ideal pada tekanan yang sama.

**Penyelesaian.** Dalam satuan SI, $Bp = (-125 \times 10^{-6}\ \text{m}^3\ \text{mol}^{-1})(1{,}00 \times 10^6\ \text{Pa}) = -125$ J mol⁻¹. Dari (9.15):
$$
\ln\varphi = \frac{-125}{(8{,}314)(298{,}15)} = -0{,}0504 , \qquad \varphi = 0{,}951 , \qquad f = 9{,}51\ \text{bar} .
$$
Selisih potensial kimia: $\mu_\text{nyata} - \mu_\text{ideal} = RT\ln\varphi = Bp = -125$ J mol⁻¹.

**Memahami hasil.** Pada 10 bar, CO₂ "berperilaku" seperti gas ideal pada 9,51 bar. Tarikan antarmolekul menurunkan potensial kimianya, karena molekul-molekul yang saling menarik kurang "ingin" melepaskan diri. Nama fugasitas berasal dari kata Latin *fugere*, melarikan diri: fugasitas mengukur kecenderungan zat untuk lari dari fasanya. Pada 1 bar, φ = 0,995, sehingga untuk kebanyakan perhitungan pada tekanan atmosfer, menganggap CO₂ ideal hanya membawa kesalahan 0,5%.
:::

Pada tekanan tinggi, persamaan virial dua suku tidak cukup, dan (9.14) harus diintegralkan dengan persamaan keadaan yang lebih lengkap. Gambar 9.4 memperlihatkan hasilnya untuk tiga gas menurut persamaan van der Waals.

![Gambar 9.4 Koefisien fugasitas H₂, N₂, dan CH₄ pada 25 °C menurut persamaan van der Waals. Pada tekanan sedang, tarikan antarmolekul membuat φ < 1; pada tekanan sangat tinggi, tolakan (ukuran molekul) membuat φ naik melewati 1. Hidrogen berada di atas suhu Boyle-nya, sehingga φ > 1 pada semua tekanan.](fig/b09-phi.png){width=72%}

Bentuk kurva-kurva itu adalah cerminan langsung dari Gambar 2.1 tentang faktor kompresi. Metana, yang tarikannya paling kuat, menyimpang paling jauh ke bawah. Hidrogen, yang tarikannya sangat lemah, didominasi tolakan sejak awal; menurut van der Waals, suhu Boyle-nya, $a/Rb = 112$ K, jauh di bawah suhu kamar.

::: {.dalam}
**Lebih dalam: fugasitas gas van der Waals.** Untuk persamaan van der Waals, integral (9.14) dapat diselesaikan dalam bentuk tertutup. Dengan $A' = ap/(RT)^2$ dan $B' = bp/RT$, faktor kompresi *Z* adalah akar terbesar persamaan kubik $Z^3 - (1 + B')Z^2 + A'Z - A'B' = 0$, dan
$$
\ln\varphi = Z - 1 - \ln(Z - B') - \frac{A'}{Z} .
$$
Suku $-\ln(Z - B')$ positif dan berasal dari ukuran molekul (tolakan); suku $-A'/Z$ negatif dan berasal dari tarikan. Gambar 9.4 dibuat dengan rumus ini.
:::

::: {.contoh}
**Contoh 9.15 · Metana dalam tangki gas alam terkompresi**

Gas alam terkompresi untuk kendaraan disimpan pada tekanan sekitar 200–300 bar. Untuk metana pada 300 bar dan 25 °C ($a = 2{,}283$ L² bar mol⁻², $b = 0{,}042\,78$ L mol⁻¹), faktor kompresi van der Waalsnya *Z* = 0,981. Hitung koefisien fugasitas dan fugasitasnya.

**Penyelesaian.** Dengan *RT* = (0,083 14)(298,15) = 24,79 L bar mol⁻¹:
$$
A' = \frac{(2{,}283)(300)}{(24{,}79)^2} = 1{,}115 , \qquad B' = \frac{(0{,}042\,78)(300)}{24{,}79} = 0{,}518 .
$$
$$
\ln\varphi = (0{,}981 - 1) - \ln(0{,}981 - 0{,}518) - \frac{1{,}115}{0{,}981} = -0{,}019 + 0{,}769 - 1{,}136 = -0{,}386 .
$$
Maka φ = 0,680 dan *f* = (0,680)(300) = 204 bar.

**Memahami hasil.** Menariknya, *Z* hampir tepat 1 pada tekanan ini, sehingga persamaan gas ideal memberi volume yang hampir benar. Tetapi potensial kimianya jauh dari ideal: metana pada 300 bar mempunyai "kecenderungan melarikan diri" setara dengan gas ideal pada hanya 204 bar. Sebabnya, φ bergantung pada **seluruh riwayat** penyimpangan dari tekanan nol sampai 300 bar (integral (9.14)), bukan hanya pada *Z* di tekanan akhir. Dalam perhitungan kesetimbangan reaksi pada tekanan tinggi, misalnya sintesis amonia pada 200–300 bar, perbedaan seperti ini menggeser hasil secara berarti; Contoh 12.16 akan memakai fugasitas untuk menanganinya.
:::

Gambar 9.5 memperlihatkan arti fugasitas pada satu contoh, CO₂ pada 300 K menurut persamaan van der Waals. Pada tekanan rendah, kurva gas nyata berimpit dengan kurva gas ideal. Ketika tekanan naik, tarikan antarmolekul membuat molekul CO₂ "lebih nyaman" daripada molekul gas ideal, sehingga potensial kimianya lebih rendah; selisihnya adalah $RT\ln\varphi$. Pada 45 bar, φ ≈ 0,81, sehingga CO₂ berperilaku seolah-olah tekanannya hanya 37 bar.

![Gambar 9.5 Potensial kimia CO₂ pada 300 K terhadap tekanan, untuk gas ideal (garis putus) dan menurut persamaan van der Waals (garis padat). Fugasitas *f* adalah "tekanan efektif" yang membuat rumus gas ideal tetap berlaku; jarak antara kedua kurva adalah $RT\ln\varphi$.](fig/b09-mufug.png){width=76%}

::: {.kuis}
**Kuis cepat 9.5** Mengapa koefisien fugasitas semua gas mendekati 1 pada tekanan rendah? Untuk gas pada suhu di bawah suhu Boyle-nya, apakah φ pada tekanan sedang lebih besar atau lebih kecil dari 1?
:::


## 9.6 Entalpi molar parsial dan kalor pelarutan

Volume molar parsial hanyalah satu contoh. Setiap besaran ekstensif mempunyai versi molar parsialnya, dan yang paling penting setelah volume adalah **entalpi molar parsial** $H_\text{J} = (\partial H/\partial n_\text{J})_{T,p,n'}$. Seperti volume, entalpi campuran adalah $H = \sum_\text{J} n_\text{J}H_\text{J}$, dan entalpi pencampuran adalah selisihnya dengan entalpi komponen murni:

$$
\Delta_\text{campur}H = \sum_\text{J} n_\text{J}\left(H_\text{J} - H^*_\text{J}\right) . \qquad \text{(9.16)}
$$

Setiap suku $H_\text{J} - H^*_\text{J}$ adalah kalor yang diserap ketika satu mol J dipindahkan dari cairan murninya ke dalam campuran yang sangat banyak, sehingga komposisinya tidak berubah. Karena itu besaran ini disebut **entalpi pelarutan diferensial**. Ia berbeda dari **entalpi pelarutan integral** yang dibahas di subbab 4.11, yaitu kalor total per mol zat terlarut ketika zat terlarut dilarutkan dari nol sampai komposisi akhir. Hubungannya persis seperti hubungan volume molar parsial dengan volume campuran: entalpi diferensial adalah kemiringan, entalpi integral adalah rata-rata.

Semua hubungan termodinamika untuk zat murni berlaku pula untuk besaran molar parsial, karena turunan parsial terhadap $n_\text{J}$ dapat dipertukarkan dengan turunan terhadap *T* atau *p*. Dari $(\partial G/\partial T)_p = -S$ dan $(\partial G/\partial p)_T = V$ (Bab 7):

::: {.inti}
$$
\left(\frac{\partial\mu_\text{J}}{\partial T}\right)_{p,n} = -S_\text{J} , \qquad \left(\frac{\partial\mu_\text{J}}{\partial p}\right)_{T,n} = V_\text{J} , \qquad \left(\frac{\partial(\mu_\text{J}/T)}{\partial T}\right)_{p,n} = -\frac{H_\text{J}}{T^2} . \qquad \text{(9.17)}
$$

Hubungan terakhir adalah persamaan Gibbs–Helmholtz untuk satu komponen. Ia menjelaskan mengapa entalpi pelarutan menentukan bagaimana kelarutan berubah dengan suhu (subbab 10.5 dan 12.6).
:::

**Metode intersep untuk entalpi.** Bila entalpi pencampuran per mol campuran diplot terhadap fraksi mol, garis singgung di suatu komposisi memotong kedua sumbu tegak tepat di $H_\text{A} - H^*_\text{A}$ dan $H_\text{B} - H^*_\text{B}$, persis seperti Gambar 9.1 untuk volume. Untuk larutan reguler (subbab 10.7), $\Delta_\text{campur}H_\text{m} = w\,x_\text{A}x_\text{B}$, dan dengan menurunkan $n\,w\,x_\text{A}x_\text{B}$ terhadap $n_\text{A}$ dan $n_\text{B}$ diperoleh

$$
H_\text{A} - H^*_\text{A} = w\,x_\text{B}^2 , \qquad H_\text{B} - H^*_\text{B} = w\,x_\text{A}^2 . \qquad \text{(9.18)}
$$

![Gambar 9.6 Entalpi pencampuran per mol campuran A–B dengan *w* = −6,0 kJ mol⁻¹ (model larutan reguler), dan garis singgungnya di $x_\text{B}$ = 0,25. Perpotongan garis singgung dengan sumbu kiri dan kanan memberi entalpi molar parsial A dan B relatif terhadap zat murni (Contoh 9.16).](fig/b09-Hparsial.png){width=80%}

::: {.contoh}
**Contoh 9.16 · Kalor ketika dua cairan bercampur**

Dua cairan A dan B bercampur secara eksoterm, dengan entalpi pencampuran yang mengikuti model reguler $\Delta_\text{campur}H_\text{m} = w\,x_\text{A}x_\text{B}$, *w* = −6,0 kJ mol⁻¹. (a) Hitung entalpi pencampuran per mol campuran pada $x_\text{B}$ = 0,25 dan entalpi molar parsial kedua komponen relatif terhadap zat murni. (b) Periksa persamaan (9.16). (c) Bila 0,75 mol A dan 0,25 mol B dicampur dalam wadah terisolasi, dan kapasitas kalor campuran 120 J K⁻¹, berapa kenaikan suhunya?

**Penyelesaian.** (a) $\Delta_\text{campur}H_\text{m} = (-6{,}0)(0{,}75)(0{,}25) = -1{,}125$ kJ mol⁻¹. Dari (9.18): $H_\text{A} - H^*_\text{A} = (-6{,}0)(0{,}25)^2 = -0{,}375$ kJ mol⁻¹ dan $H_\text{B} - H^*_\text{B} = (-6{,}0)(0{,}75)^2 = -3{,}375$ kJ mol⁻¹.

(b) $(0{,}75)(-0{,}375) + (0{,}25)(-3{,}375) = -0{,}281 - 0{,}844 = -1{,}125$ kJ, cocok.

(c) Kalor 1125 J dilepaskan ke dalam campuran itu sendiri: $\Delta T = 1125/120 = 9{,}4$ K.

**Memahami hasil.** Komponen yang sedikit (B) mempunyai entalpi molar parsial jauh lebih negatif, karena setiap molekul B dikelilingi hampir seluruhnya oleh A, pasangan yang ia "sukai". Sebaliknya, molekul A sebagian besar masih bertetangga dengan A lain, sehingga entalpinya hampir tidak berubah. Pola ini, besaran parsial yang paling menyimpang untuk komponen yang paling encer, sama dengan pola volume pada Contoh 9.3.
:::

Pola yang sama menjelaskan aturan keselamatan laboratorium yang paling terkenal: **tuangkan asam pekat ke dalam air, jangan sebaliknya**. Entalpi pelarutan asam sulfat sampai encer tak hingga adalah $-909{,}27 - (-813{,}99) = -95{,}28$ kJ mol⁻¹ (dari entalpi pembentukan H₂SO₄(l) dan H₂SO₄ dalam air). Bila asam dituang ke banyak air, kalor itu dibagi ke seluruh massa air. Bila air diteteskan ke asam, tetes pertama air berada di dalam asam yang hampir murni, tempat entalpi molar parsial air paling negatif, dan kalornya terkumpul di sekitar tetes kecil itu sampai air mendidih seketika dan memercikkan asam.

::: {.contoh}
**Contoh 9.17 · Mengencerkan asam sulfat**

Sebanyak 10,0 mL asam sulfat pekat (98 persen massa, kerapatan 1,84 g mL⁻¹) dituang ke dalam 100 mL air. Taksir batas atas kenaikan suhu, dengan kapasitas kalor jenis larutan 4,0 J g⁻¹ K⁻¹.

**Penyelesaian.** Massa H₂SO₄ $= (10{,}0)(1{,}84)(0{,}98) = 18{,}0$ g, atau 0,184 mol. Dengan entalpi pelarutan sampai encer tak hingga sebagai batas atas, kalor yang dilepaskan paling banyak $(0{,}184)(95{,}28) = 17{,}5$ kJ. Massa larutan sekitar 118 g, sehingga $\Delta T \le 17\,500/[(118)(4{,}0)] = 37$ K.

**Memahami hasil.** Larutan sekitar 1,7 mol L⁻¹ ini belum encer tak hingga, sehingga kalor sebenarnya sedikit lebih kecil, tetapi suhunya tetap naik dari suhu kamar mendekati 60 °C. Bila 100 mL air dituang ke 10 mL asam, kalor yang sama mula-mula dilepaskan di dalam beberapa mililiter cairan saja, dan itulah yang berbahaya.
:::

::: {.kuis}
**Kuis cepat 9.6** Dalam larutan reguler dengan *w* < 0, komponen mana yang entalpi molar parsialnya paling menyimpang dari zat murni pada $x_\text{B}$ = 0,1? Berapa $H_\text{B} - H^*_\text{B}$ bila $x_\text{B} \to 0$?
:::


## 9.7 Potensial kimia dalam medan gravitasi dan medan listrik

Syarat kesetimbangan "potensial kimia setiap zat sama di mana-mana" (subbab 9.3) mengandaikan bahwa tidak ada medan luar. Bila molekul berada di dalam medan gravitasi atau medan sentrifugal, atau bila ia bermuatan dan berada di dalam medan listrik, memindahkan satu mol zat dari satu tempat ke tempat lain juga mengubah energi potensialnya. Yang harus sama pada kesetimbangan adalah potensial kimia **ditambah** energi potensial molar itu.

### Gravitasi dan sentrifugasi

Untuk zat bermassa molar *M* pada ketinggian *h*, **potensial gravitokimia** $\mu_\text{J} + M_\text{J}gh$ harus sama di semua ketinggian. Untuk gas ideal, $\mu = \mu^\circ + RT\ln(p/p^\circ)$, sehingga $RT\ln p + Mgh$ tetap, dan

$$
p(h) = p(0)\,e^{-Mgh/RT} ,
$$

rumus barometrik yang akan kita temui lagi di subbab 14.9 dari sudut pandang molekul. Setiap gas dalam campuran memenuhi rumus ini sendiri-sendiri dengan *M*-nya masing-masing; gas yang lebih berat lebih cepat menipis ke atas.

Di dalam **ultrasentrifus**, larutan diputar dengan kecepatan sudut ω, dan energi potensial sentrifugal satu mol zat pada jarak *r* dari sumbu adalah $-\tfrac12 M\omega^2r^2$. Untuk molekul besar dalam pelarut, gaya apung harus diperhitungkan: yang mendorong molekul ke luar hanyalah selisih massanya dengan massa pelarut yang dipindahkannya, sehingga *M* diganti $M(1 - \bar v\rho)$, dengan $\bar v$ volume spesifik parsial zat terlarut dan ρ kerapatan pelarut. Pada kesetimbangan sedimentasi, dengan larutan encer ideal $\mu = \mu^\circ + RT\ln c$:

::: {.inti}
$$
\ln\frac{c(r_2)}{c(r_1)} = \frac{M(1 - \bar v\rho)\,\omega^2\left(r_2^2 - r_1^2\right)}{2RT} . \qquad \text{(9.19)}
$$

Persamaan ini dipakai untuk menentukan massa molar protein dan polimer tanpa perlu mengetahui bentuk molekulnya.
:::

![Gambar 9.7 Sebaran konsentrasi tiga protein dalam sel ultrasentrifus pada kesetimbangan sedimentasi (8000 putaran per menit, 20 °C), dihitung dengan persamaan (9.19). Pada skala logaritmik, makin berat molekulnya, makin curam kenaikan konsentrasinya ke arah dasar sel.](fig/b09-sentrifus.png){width=80%}

::: {.contoh}
**Contoh 9.18 · Massa molar protein dari ultrasentrifus**

(a) Albumin serum sapi ($M$ = 66,4 kg mol⁻¹, $\bar v$ = 0,734 cm³ g⁻¹) dilarutkan dalam air (ρ = 0,998 g cm⁻³) dan diputar pada 8000 putaran per menit dan 20 °C. Hitung perbandingan konsentrasi pada *r* = 7,2 cm terhadap *r* = 6,8 cm. (b) Untuk protein lain yang tidak diketahui ($\bar v$ = 0,73 cm³ g⁻¹), perbandingan itu terukur 2,50. Hitung massa molarnya.

**Penyelesaian.** $\omega = 2\pi(8000)/60 = 837{,}8$ rad s⁻¹, dan $r_2^2 - r_1^2 = (0{,}072)^2 - (0{,}068)^2 = 5{,}60 \times 10^{-4}$ m².

(a) $M(1 - \bar v\rho) = (66{,}4)(1 - 0{,}734 \times 0{,}998) = 17{,}76$ kg mol⁻¹. Maka
$$
\ln\frac{c_2}{c_1} = \frac{(17{,}76)(837{,}8)^2(5{,}60 \times 10^{-4})}{2(8{,}314)(293{,}15)} = 1{,}432 , \qquad \frac{c_2}{c_1} = 4{,}19 .
$$

(b) $M(1 - \bar v\rho) = 2RT\ln(2{,}50)/[\omega^2(r_2^2 - r_1^2)] = 11{,}36$ kg mol⁻¹, sehingga $M = 11{,}36/(1 - 0{,}73 \times 0{,}998) = 41{,}9$ kg mol⁻¹.

**Memahami hasil.** Percepatan sentrifugal pada *r* = 7 cm adalah $\omega^2r = 4{,}9 \times 10^4$ m s⁻², sekitar 5000 kali gravitasi, dan dengan itu konsentrasi protein berubah empat kali dalam jarak hanya 4 mm. Dalam medan gravitasi Bumi saja, perubahan sebesar itu memerlukan larutan yang tenang setinggi sekitar 19 m, dan waktu berbulan-bulan untuk mencapai kesetimbangan. Gaya apung menghapus hampir tiga perempat massa protein: albumin "terasa" hanya 17,8 kg mol⁻¹ di dalam air, karena kerapatannya tidak jauh lebih besar daripada air.
:::

### Potensial elektrokimia

Untuk ion bermuatan $z_\text{J}$ di tempat yang potensial listriknya φ, memindahkan satu mol ion juga memindahkan muatan $z_\text{J}F$, yang energinya $z_\text{J}F\phi$. Besaran yang harus sama pada kesetimbangan adalah **potensial elektrokimia**

::: {.inti}
$$
\tilde\mu_\text{J} = \mu_\text{J} + z_\text{J}F\phi . \qquad \text{(9.20)}
$$
:::

Bila dua larutan dipisahkan oleh membran yang hanya dapat dilewati satu jenis ion, ion itu berpindah sampai $\tilde\mu$ sama di kedua sisi. Dengan $\mu = \mu^\circ + RT\ln c$:

$$
\phi_\text{dalam} - \phi_\text{luar} = \frac{RT}{z_\text{J}F}\ln\frac{c_\text{luar}}{c_\text{dalam}} ,
$$

potensial Nernst membran yang akan dipakai di Contoh 13.14. Bila beda potensial yang sebenarnya tidak sama dengan nilai itu, $\Delta\tilde\mu$ untuk memindahkan ion dari luar ke dalam,

$$
\Delta\tilde\mu = RT\ln\frac{c_\text{dalam}}{c_\text{luar}} + z_\text{J}F\left(\phi_\text{dalam} - \phi_\text{luar}\right) ,
$$

menunjukkan ke mana ion "ingin" bergerak dan berapa kerja minimum yang diperlukan pompa ion untuk melawannya.

::: {.contoh}
**Contoh 9.19 · Dorongan ion menembus membran sel**

Membran sel saraf beristirahat pada $\phi_\text{dalam} - \phi_\text{luar} = -70$ mV dan 37 °C. Hitung $\Delta\tilde\mu$ untuk memindahkan satu mol ion dari luar ke dalam sel untuk K⁺ (140 mmol L⁻¹ di dalam, 5,0 di luar), Na⁺ (12 di dalam, 145 di luar), dan Ca²⁺ (0,10 μmol L⁻¹ di dalam, 1,2 mmol L⁻¹ di luar).

**Penyelesaian.** Dengan $RT = 2{,}579$ kJ mol⁻¹ dan $F\Delta\phi = (96\,485)(-0{,}070) = -6{,}75$ kJ mol⁻¹:

- K⁺: $2{,}579\ln(140/5{,}0) - 6{,}75 = 8{,}59 - 6{,}75 = +1{,}84$ kJ mol⁻¹.
- Na⁺: $2{,}579\ln(12/145) - 6{,}75 = -6{,}42 - 6{,}75 = -13{,}2$ kJ mol⁻¹.
- Ca²⁺: $2{,}579\ln(10^{-7}/1{,}2 \times 10^{-3}) + 2(-6{,}75) = -24{,}2 - 13{,}5 = -37{,}7$ kJ mol⁻¹.

**Memahami hasil.** Untuk K⁺, $\Delta\tilde\mu$ kecil dan positif: tarikan listrik ke dalam hampir mengimbangi dorongan konsentrasi ke luar, sehingga K⁺ hanya sedikit bocor keluar. Na⁺ dan terutama Ca²⁺ sangat ingin masuk, karena konsentrasi **dan** listrik sama-sama mendorong ke dalam. Itulah sebabnya pembukaan saluran Na⁺ memicu impuls saraf, dan pembukaan saluran Ca²⁺ memicu kontraksi otot dan pelepasan neurotransmiter: sel menyimpan energi Gibbs besar dalam gradien elektrokimia, siap dilepas dalam sepersekian milidetik. Pompa yang mengembalikan Ca²⁺ ke luar memerlukan paling sedikit 37,7 kJ per mol, sebagian besar dari energi hidrolisis satu mol ATP (sekitar 53 kJ di dalam sel, Contoh 12.18).
:::

::: {.kuis}
**Kuis cepat 9.7** Dalam ultrasentrifus, bagaimana sebaran konsentrasi suatu zat terlarut yang kerapatannya **lebih kecil** daripada pelarut ($\bar v\rho > 1$), misalnya lipoprotein dalam larutan garam pekat?
:::

### Menuju bab berikutnya

Kita kini mempunyai tiga alat. Besaran molar parsial menjelaskan bagaimana setiap komponen menyumbang pada sifat campuran. Potensial kimia memberi tahu ke mana setiap zat bergerak, dan bahwa kesetimbangan tercapai ketika potensial kimia setiap zat sama di mana-mana. Persamaan Gibbs–Duhem mengikat potensial kimia semua komponen satu sama lain. Untuk gas, rumus (9.11) dan (9.13) memberi potensial kimia secara eksplisit.

Tetapi kebanyakan kimia terjadi dalam larutan cair, dan untuk cairan kita belum mempunyai rumus potensial kimia. Bab 10 memperolehnya dengan cara yang sangat sederhana: pada kesetimbangan, potensial kimia setiap zat di dalam larutan sama dengan potensial kimianya di dalam uap di atas larutan, dan potensial kimia uap sudah kita ketahui dari bab ini. Dari pengamatan Raoult tentang tekanan uap larutan, kita akan memperoleh rumus potensial kimia zat dalam larutan ideal, dan dari rumus itu seluruh sifat koligatif: penurunan tekanan uap, kenaikan titik didih, penurunan titik beku, dan tekanan osmotik yang sudah kita temui sekilas di Contoh 9.7.

