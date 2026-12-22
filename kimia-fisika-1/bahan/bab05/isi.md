<!-- PEMBUKA Bab 3 Edisi 1 -->
# Bab 3 Energi, Kerja, Kalor, dan Hukum Pertama

Pompa sepeda menjadi hangat setelah dipakai memompa ban beberapa kali. Tidak ada api, tidak ada listrik; yang kita lakukan hanyalah mendorong tuas. Sebaliknya, kaleng semprot terasa dingin di tangan setelah isinya disemprotkan beberapa detik, padahal tidak ada es di dalamnya. Dari mana datangnya panas pada pompa, dan ke mana perginya panas dari kaleng?

Kedua peristiwa itu adalah dua sisi dari satu hukum yang sama, hukum yang barangkali paling penting dalam seluruh ilmu pengetahuan: energi tidak dapat diciptakan atau dimusnahkan. Pada pompa, kerja yang kita berikan dengan tangan masuk ke dalam gas dan muncul sebagai kenaikan suhu. Pada kaleng semprot, gas yang memuai mendorong udara di luar, melakukan kerja, dan membayarnya dengan energinya sendiri, sehingga ia mendingin.

Bab ini membangun hukum itu dengan cermat. Kita akan mendefinisikan **energi dalam** suatu sistem dan dua cara energi berpindah melintasi batas sistem: **kerja** dan **kalor**. Kita akan menghitung kerja yang dilakukan gas ketika memuai, menemukan bahwa besarnya bergantung pada cara gas itu memuai, dan melihat mengapa proses yang dilakukan sangat perlahan, proses reversibel, memberikan kerja terbesar. Lalu kita menuliskan hukum pertama termodinamika dan memakainya untuk gas ideal yang memuai pada suhu tetap dan tanpa pertukaran kalor. Bab ditutup dengan pertanyaan yang menghubungkan kembali termodinamika dengan molekul: di dalam molekul, di mana sebenarnya energi dalam itu tersimpan?

::: {.strategi}
**Pertanyaan pembuka**

1. Apa bedanya kerja dan kalor, bila keduanya sama-sama energi yang berpindah?
2. Mengapa gas yang memuai ke ruang hampa tidak melakukan kerja sama sekali?
3. Mengapa kerja yang dilakukan gas bergantung pada cara ia memuai, padahal keadaan awal dan akhirnya sama?
4. Mengapa proses yang sangat lambat memberikan kerja yang paling besar?
5. Mengapa gas mendingin ketika memuai tanpa menerima kalor, dan memanas ketika dimampatkan?
6. Mengapa kapasitas kalor molar helium hampir tepat $\tfrac32R$, nitrogen $\tfrac52R$, dan klorin lebih besar lagi?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Membedakan fungsi keadaan dan besaran yang bergantung pada jalan.
2. Menghitung kerja ekspansi terhadap tekanan luar tetap, ke ruang hampa, dan secara reversibel.
3. Menjelaskan arti proses reversibel dan mengapa ia memberikan kerja maksimum.
4. Menghitung kalor dari kapasitas kalor dan menentukan kapasitas kalor kalorimeter.
5. Memakai hukum pertama, $\Delta U = q + w$, dengan konvensi tanda IUPAC.
6. Membedakan diferensial eksak dan tak eksak.
7. Menghitung *q*, *w*, dan Δ*U* untuk proses isotermal dan adiabatik gas ideal.
8. Memakai asas ekuipartisi untuk meramalkan kapasitas kalor gas dan menjelaskan mengapa getaran molekul "membeku" pada suhu kamar.
:::

::: {.mat}
**Prasyarat**

Dari Bab 1: persamaan gas ideal dan teori kinetik (subbab 1.5, 1.7). Dari *Fisika Umum*: kerja oleh gas dan hukum pertama (Bab 11). Dari matematika: integral $\int dx/x = \ln x$ dan turunan parsial (dijelaskan di subbab 3.6).
:::


## 3.1 Energi dalam dan fungsi keadaan

Setiap sistem menyimpan energi. Gas di dalam silinder menyimpannya dalam gerak molekul-molekulnya: translasi, rotasi, getaran. Larutan menyimpannya juga dalam tarikan antara molekul pelarut dan zat terlarut, dan setiap molekul menyimpannya dalam ikatan kimianya. Jumlah semua energi itu disebut **energi dalam** dan diberi lambang *U*.

Berapa nilai *U* untuk segelas air? Pertanyaan ini ternyata tidak dapat dijawab, dan untungnya juga tidak perlu dijawab. Untuk menghitungnya kita harus memasukkan energi inti atom, energi massa diam menurut Einstein, dan segala macam energi yang tidak pernah berubah dalam reaksi kimia. Yang dapat diukur, dan yang penting bagi kimia, hanyalah **perubahannya**, Δ*U*, ketika sistem berpindah dari satu keadaan ke keadaan lain.

Energi dalam mempunyai sifat yang sangat berguna: ia adalah **fungsi keadaan**. Nilainya hanya bergantung pada keadaan sistem saat ini, misalnya suhu, tekanan, dan komposisinya, bukan pada sejarah bagaimana sistem itu sampai ke keadaan tersebut. Akibatnya,

$$
\Delta U = U_\text{akhir} - U_\text{awal} , \qquad \text{(3.1)}
$$

apa pun jalan yang ditempuh di antara keduanya. Bandingkan dengan mendaki gunung: perubahan ketinggian antara kaki dan puncak sama, entah kita lewat jalan setapak yang landai atau tebing yang curam. Ketinggian adalah fungsi keadaan. Jarak yang ditempuh dan tenaga yang dikeluarkan pendaki tidak; keduanya bergantung pada jalan yang dipilih.

Dalam termodinamika, kedua besaran yang bergantung pada jalan itu adalah **kerja** dan **kalor**. Keduanya bukan sesuatu yang dimiliki sistem, melainkan cara energi **berpindah** melintasi batas sistem. Sebuah gas tidak "mengandung kerja" atau "mengandung kalor"; ia mengandung energi dalam, yang dapat bertambah atau berkurang lewat kerja atau kalor.

* **Kerja** (*w*) adalah perpindahan energi yang dapat dipakai untuk mengangkat beban, misalnya piston yang terdorong. Di tingkat molekul, kerja adalah perpindahan energi melalui gerak yang **teratur**: semua molekul dinding piston bergerak searah.
* **Kalor** (*q*) adalah perpindahan energi karena perbedaan suhu. Di tingkat molekul, kalor adalah perpindahan energi melalui gerak yang **acak**: molekul-molekul yang bergetar kuat di dinding panas menumbuk molekul-molekul sistem ke segala arah.

::: {.inti}
**Konvensi tanda IUPAC.** *w* dan *q* positif bila energi **masuk** ke sistem, dan negatif bila energi **keluar** dari sistem.
:::

::: {.awas}
**Dua konvensi tanda.** Buku fisika dan teknik, termasuk *Fisika Umum*, sering menulis hukum pertama sebagai $\Delta U = Q - W$, dengan *W* kerja yang dilakukan **oleh** sistem. Kimiawan memakai konvensi IUPAC, $\Delta U = q + w$, dengan *w* kerja yang dilakukan **pada** sistem. Kedua konvensi menggambarkan fisika yang sama; hanya tanda kerjanya yang terbalik ($w = -W$). Saat membaca buku lain, selalu periksa konvensi yang dipakai.
:::

::: {.contoh}
**Contoh 3.1 · Fungsi keadaan atau bukan?**

Manakah di antara besaran berikut yang fungsi keadaan: suhu, tekanan, energi dalam, kerja, kalor, volume, massa jenis?

**Penyelesaian.** Suhu, tekanan, energi dalam, volume, dan massa jenis adalah fungsi keadaan: nilainya dapat dibaca dari sistem pada suatu saat tanpa mengetahui sejarahnya. Kerja dan kalor bukan: keduanya hanya bermakna untuk suatu **proses**, dan nilainya bergantung pada jalan proses itu.

**Memahami hasil.** Cara cepat mengenali fungsi keadaan: tanyakan apakah masuk akal bertanya "berapa nilainya **sekarang**?" Berapa suhu air ini sekarang? Masuk akal. Berapa kalor air ini sekarang? Tidak masuk akal. Karena itu kita menulis Δ*U* dan Δ*T*, tetapi hanya *q* dan *w*, tanpa Δ.
:::

::: {.kuis}
**Kuis cepat 3.1** Tangan yang digosok-gosokkan menjadi hangat. Apakah energi masuk ke tangan sebagai kerja atau sebagai kalor?
:::


## 3.2 Kerja ekspansi

Kerja yang paling sering muncul dalam kimia adalah **kerja ekspansi**: kerja yang dilakukan ketika sistem mengubah volumenya terhadap tekanan luar. Reaksi yang menghasilkan gas di dalam labu terbuka, misalnya, harus mendorong udara atmosfer untuk memberi ruang bagi gas yang baru. Berapa besar kerja itu?

Bayangkan gas di dalam silinder yang ditutup piston seluas *A*. Di sisi luar piston bekerja tekanan luar $p_\text{ex}$, sehingga gaya yang menahan piston adalah $p_\text{ex}A$. Bila gas mendorong piston keluar sejauh *dx*, gas melakukan kerja melawan gaya itu sebesar $p_\text{ex}A\,dx = p_\text{ex}\,dV$. Karena energi **keluar** dari sistem, menurut konvensi IUPAC kerja itu bertanda negatif:

$$
dw = -p_\text{ex}\,dV . \qquad \text{(3.2)}
$$

![Gambar 3.1 Kerja ekspansi. Gas mendorong piston seluas *A* sejauh Δ*h* melawan tekanan luar, sehingga volumenya bertambah Δ*V* = *A*Δ*h*. Energi yang dikeluarkan gas untuk mendorong lingkungan adalah $p_\text{ex}\Delta V$; karena energi itu keluar dari sistem, $w = -p_\text{ex}\Delta V$.](fig/b03-piston.png){width=80%}

Perhatikan bahwa yang muncul di sini adalah tekanan **luar**, bukan tekanan gas. Tekanan gas menentukan apakah piston bergerak; tekanan luar menentukan berapa banyak kerja yang dilakukan untuk menggerakkannya. Dua kasus sederhana langsung mengikuti.

**Ekspansi bebas.** Bila gas memuai ke ruang hampa, $p_\text{ex} = 0$ dan $w = 0$. Gas tidak mendorong apa pun, sehingga tidak melakukan kerja, walaupun volumenya bertambah. Inilah jawaban pertanyaan pembuka yang kedua.

**Ekspansi terhadap tekanan luar tetap.** Bila $p_\text{ex}$ tetap selama ekspansi, integral (3.2) menjadi sangat sederhana:

$$
w = -p_\text{ex}\,\Delta V . \qquad \text{(3.3)}
$$

Kerja ini dapat dilihat sebagai luas persegi panjang pada diagram tekanan–volume, dengan tinggi $p_\text{ex}$ dan lebar Δ*V*.

::: {.contoh}
**Contoh 3.2 · Kerja reaksi yang menghasilkan gas**

Sebanyak 5,00 g seng direaksikan dengan asam klorida berlebih dalam labu terbuka pada 25 °C dan 1,00 atm: $\text{Zn}(s) + 2\text{HCl}(aq) \to \text{ZnCl}_2(aq) + \text{H}_2(g)$. Berapa kerja yang dilakukan sistem?

**Rencana.** Hidrogen yang terbentuk harus mendorong atmosfer sejauh volumenya sendiri. Volume zat padat dan cair dapat diabaikan dibanding volume gas.

**Penyelesaian.** $n(\text{H}_2) = n(\text{Zn}) = 5{,}00/65{,}38 = 0{,}0765$ mol. Perubahan volume $\Delta V = nRT/p_\text{ex}$, sehingga
$$
w = -p_\text{ex}\,\Delta V = -nRT = -(0{,}0765)(8{,}314)(298{,}15)\ \text{J} = -190\ \text{J} .
$$

**Memahami hasil.** Tekanan luar ternyata tidak perlu diketahui, karena ia saling menghapus: $p_\text{ex}\,\Delta V = \Delta n_\text{gas}RT$. Setiap mol gas yang dihasilkan reaksi pada 25 °C "membayar" sekitar 2,5 kJ untuk menyingkirkan atmosfer. Energi ini tidak hilang; ia menjadi energi potensial atmosfer yang sedikit terangkat.
:::

::: {.kuis}
**Kuis cepat 3.2** Bila reaksi pada Contoh 3.2 dilakukan di dalam bejana tertutup yang kaku, berapa kerjanya?
:::


## 3.3 Proses reversibel dan tak reversibel

Sekarang kita sampai pada salah satu gagasan terpenting termodinamika. Satu mol gas ideal pada 298 K memuai dari 10,0 L menjadi 20,0 L, dan suhunya dijaga tetap. Keadaan awal dan akhirnya selalu sama. Tetapi berapa kerja yang dilakukan gas?

Jawabannya: bergantung pada caranya. Mula-mula tekanan gas 2,48 bar (dari $p = nRT/V$ pada 10,0 L). Bila tekanan luar langsung diturunkan ke tekanan akhir gas, 1,24 bar (tekanan gas pada 20,0 L), gas memuai dalam satu langkah melawan tekanan itu dan melakukan kerja $|w| = (1{,}24 \times 10^5\ \text{Pa})(0{,}0100\ \text{m}^3) = 1239$ J. Bila ekspansi dilakukan dalam dua tahap, mula-mula melawan 1,65 bar (tekanan gas pada 15,0 L) sampai 15,0 L, lalu melawan 1,24 bar sampai 20,0 L, kerjanya 1446 J. Makin banyak tahapnya, makin besar kerjanya (Gambar 3.2).

![Gambar 3.2 Kerja ekspansi isotermal 1 mol gas ideal pada 298 K dari 10 L ke 20 L, digambarkan sebagai luas di bawah tekanan luar. Garis gelap adalah tekanan gas. Makin dekat tekanan luar mengikuti tekanan gas, makin besar kerja yang dilakukan; batasnya adalah ekspansi reversibel.](fig/b03-kerja.png){width=96%}

Ke mana batasnya? Bayangkan ekspansi dilakukan dalam tahap yang tak terhingga banyaknya, dengan tekanan luar setiap saat hanya sedikit sekali lebih kecil daripada tekanan gas. Gas memuai sangat perlahan, selalu hampir setimbang dengan lingkungannya. Proses seperti ini disebut **proses reversibel**: perubahan sekecil apa pun pada tekanan luar, ke arah sebaliknya, cukup untuk membalik arah proses. Pada setiap langkahnya $p_\text{ex} = p$, sehingga untuk gas ideal

$$
w = -\int_{V_1}^{V_2} p\,dV = -nRT\int_{V_1}^{V_2}\frac{dV}{V} = -nRT\ln\frac{V_2}{V_1} . \qquad \text{(3.4)}
$$

Untuk contoh kita: $|w| = (8{,}314)(298{,}15)\ln 2 = 1718$ J, lebih besar daripada setiap ekspansi bertahap.

Bagaimana proses seperti itu dapat dibayangkan? Tahan piston dengan tumpukan butir pasir yang beratnya tepat mengimbangi tekanan gas, lalu ambil pasir itu **satu butir demi satu butir** (Gambar 3.3). Setiap butir yang diambil hanya mengurangi tekanan luar sedikit sekali, gas memuai sedikit sampai tekanannya kembali seimbang, dan seterusnya. Mengembalikan satu butir saja sudah cukup untuk membalik arah gerak piston. Itulah arti "reversibel": proses yang dapat dibalik oleh perubahan yang sangat kecil.

![Gambar 3.3 Ekspansi yang mendekati reversibel. Butir-butir pasir yang menahan piston diambil satu per satu, sehingga tekanan luar setiap saat hanya sedikit lebih kecil daripada tekanan gas.](fig/b03-pasir.png){width=88%}

::: {.inti}
**Proses reversibel memberikan kerja maksimum.** Pada ekspansi, gas tidak pernah dapat mendorong lebih kuat daripada tekanannya sendiri. Karena itu kerja terbesar diperoleh bila tekanan luar setiap saat dibuat sama dengan tekanan gas. Setiap proses nyata, yang berlangsung dengan kecepatan tertentu, memberikan kerja yang lebih kecil.
:::

Proses reversibel adalah idealisasi; ia memerlukan waktu tak terhingga. Tetapi ia sangat berharga sebagai **patokan**: ia memberi tahu kita batas atas kerja yang dapat diambil dari suatu perubahan, sebagaimana efisiensi Carnot nanti memberi batas atas mesin kalor (Bab 5). Di sepanjang buku ini, banyak rumus hanya berlaku untuk proses reversibel, dan kita akan selalu menandainya.

::: {.contoh}
**Contoh 3.3 · Tiga cara memuai**

Satu mol gas ideal pada 298 K memuai secara isotermal dari 10,0 L ke 20,0 L dengan tiga cara: (a) ke ruang hampa, (b) melawan tekanan luar tetap yang sama dengan tekanan akhir gas, (c) secara reversibel. Hitung kerja masing-masing.

**Penyelesaian.** (a) $p_\text{ex} = 0$, sehingga $w = 0$.

(b) Tekanan akhir $p_2 = nRT/V_2 = (8{,}314)(298{,}15)/(0{,}0200)$ Pa $= 1{,}239 \times 10^5$ Pa. Maka $w = -p_2\,\Delta V = -(1{,}239 \times 10^5)(0{,}0100)$ J $= -1239$ J.

(c) $w = -nRT\ln(V_2/V_1) = -(8{,}314)(298{,}15)\ln2$ J $= -1718$ J.

**Memahami hasil.** Keadaan awal dan akhir ketiga proses sama, sehingga Δ*U* juga sama (untuk gas ideal pada suhu tetap, Δ*U* = 0, seperti akan kita lihat di subbab 3.7). Tetapi kerjanya berkisar dari 0 sampai 1718 J. Inilah bukti paling jelas bahwa kerja bergantung pada jalan.
:::

::: {.kuis}
**Kuis cepat 3.3** Bila gas yang sama **dimampatkan** dari 20 L ke 10 L pada 298 K, apakah kerja yang diperlukan paling sedikit pada proses reversibel atau pada proses satu tahap? Jelaskan.
:::


## 3.4 Kalor dan kapasitas kalor

Cara kedua energi masuk atau keluar dari sistem adalah kalor. Bila sistem dan lingkungannya berbeda suhu dan batasnya tidak terisolasi, energi mengalir dari yang panas ke yang dingin sampai suhunya sama. Batas yang mengizinkan aliran kalor disebut **diatermik**, dan batas yang tidak mengizinkannya disebut **adiabatik**. Proses yang berlangsung di dalam wadah adiabatik, sehingga $q = 0$, disebut **proses adiabatik**.

Bagaimana kalor diukur? Kita tidak dapat melihat kalor mengalir, tetapi kita dapat melihat akibatnya: suhu berubah. Untuk sistem yang tidak mengalami reaksi atau perubahan fasa, kenaikan suhu sebanding dengan kalor yang diterima, dan tetapan kesebandingannya disebut **kapasitas kalor** *C*:

$$
q = C\,\Delta T . \qquad \text{(3.5)}
$$

Kapasitas kalor adalah besaran ekstensif: dua kali lebih banyak air memerlukan dua kali lebih banyak kalor untuk kenaikan suhu yang sama. Versi intensifnya adalah **kapasitas kalor spesifik** $c_s = C/m$ (per gram) dan **kapasitas kalor molar** $C_\text{m} = C/n$ (per mol). Air mempunyai kapasitas kalor spesifik yang luar biasa besar, 4,184 J K⁻¹ g⁻¹; itulah sebabnya laut menjaga iklim pantai tetap sejuk, dan itulah sebabnya kalori didefinisikan dari air (1 cal = 4,184 J tepat).

Ada satu kehalusan. Kapasitas kalor bergantung pada **kondisi** pemanasan. Bila volume dijaga tetap, semua kalor dipakai untuk menaikkan energi dalam; kapasitas kalor ini diberi lambang $C_V$. Bila tekanan dijaga tetap, sistem juga memuai dan melakukan kerja terhadap lingkungannya, sehingga diperlukan lebih banyak kalor untuk kenaikan suhu yang sama; kapasitas kalor ini diberi lambang $C_p$, dan selalu $C_p \ge C_V$. Hubungan keduanya akan kita bahas di Bab 4.

Alat untuk mengukur kalor disebut **kalorimeter**. Kalorimeter harus dikalibrasi lebih dulu: kita memasukkan sejumlah kalor yang diketahui, biasanya dari pemanas listrik, lalu mengukur kenaikan suhunya. Energi listrik yang diberikan arus *I* pada tegangan $\mathcal E$ selama waktu *t* adalah

$$
q = I\mathcal Et . \qquad \text{(3.6)}
$$

::: {.contoh}
**Contoh 3.4 · Kalibrasi kalorimeter**

Pemanas di dalam kalorimeter dialiri arus 2,00 A dari sumber 12,0 V selama 300 s. Suhu kalorimeter dan isinya naik 2,85 K. (a) Berapa kapasitas kalor kalorimeter? (b) Bila suatu reaksi di dalam kalorimeter yang sama menaikkan suhunya 1,62 K, berapa kalor yang dilepaskan reaksi itu?

**Penyelesaian.** (a) $q = I\mathcal Et = (2{,}00\ \text{A})(12{,}0\ \text{V})(300\ \text{s}) = 7200$ J. Maka $C = q/\Delta T = 7200/2{,}85 = 2526$ J K⁻¹ $= 2{,}53$ kJ K⁻¹.

(b) $q = C\,\Delta T = (2{,}53\ \text{kJ K}^{-1})(1{,}62\ \text{K}) = 4{,}09$ kJ dilepaskan reaksi.

**Memahami hasil.** Kalibrasi listrik sangat teliti karena arus, tegangan, dan waktu dapat diukur dengan ketelitian tinggi. Setelah kapasitas kalor diketahui, kalorimeter berubah menjadi "neraca kalor": cukup baca termometernya.
:::

::: {.contoh}
**Contoh 3.5 · Merebus air untuk teh**

Berapa kalor yang diperlukan untuk memanaskan 250 g air dari 25 °C sampai 100 °C? Berapa lama waktu yang diperlukan ketel listrik 800 W bila semua energinya masuk ke air?

**Penyelesaian.** $q = mc_s\,\Delta T = (250\ \text{g})(4{,}184\ \text{J K}^{-1}\text{g}^{-1})(75\ \text{K}) = 7{,}85 \times 10^4$ J $= 78{,}5$ kJ. Waktunya $t = q/P = 78\,450/800 = 98$ s.

**Memahami hasil.** Dalam kenyataan ketel memerlukan sekitar dua menit, karena sebagian energi memanaskan ketel itu sendiri dan udara di sekitarnya. Perhatikan bahwa kenaikan suhu dalam kelvin sama dengan kenaikan dalam derajat Celsius; untuk selisih suhu, kedua skala dapat dipertukarkan.
:::

::: {.kuis}
**Kuis cepat 3.4** Dua gelas berisi 100 g air dan 100 g etanol ($c_s = 2{,}44$ J K⁻¹ g⁻¹) menerima kalor yang sama. Mana yang suhunya naik lebih banyak, dan berapa kali?
:::


## 3.5 Hukum pertama termodinamika

Kita sekarang mempunyai semua bahan untuk merumuskan hukum pertama. Energi dalam sistem hanya dapat berubah melalui dua jalan: kerja yang dilakukan pada sistem dan kalor yang masuk ke sistem. Tidak ada jalan ketiga. Karena itu:

::: {.inti}
$$
\Delta U = q + w \qquad \text{(3.7)}
$$
**Hukum pertama termodinamika.** Perubahan energi dalam sistem sama dengan kalor yang diterimanya ditambah kerja yang dilakukan padanya. Untuk sistem terisolasi, $q = w = 0$, sehingga $\Delta U = 0$: energi dalam sistem terisolasi tetap.
:::

Tanda dalam (3.7) mudah tertukar, karena buku fisika lama memakai konvensi lain (kerja yang dilakukan **oleh** sistem bertanda positif). Gambar 3.4 merangkum konvensi IUPAC yang dipakai di seluruh buku ini dengan satu aturan: lihat dari sudut sistem. Energi yang masuk, sebagai kalor atau kerja, menambah *U* dan bertanda positif; energi yang keluar bertanda negatif.

![Gambar 3.4 Konvensi tanda IUPAC. Kalor yang diterima sistem dan kerja yang dilakukan lingkungan **pada** sistem (pemampatan) bertanda positif; kalor yang dilepas dan kerja yang dilakukan sistem (pemuaian) bertanda negatif.](fig/b03-tanda.png){width=82%}

Bagaimana kita tahu hukum ini benar? Tidak ada penurunan matematisnya; hukum pertama adalah ringkasan dari pengalaman yang tidak pernah dilanggar. Bukti yang paling meyakinkan datang dari percobaan James Joule pada 1840-an. Joule menjatuhkan beban yang memutar kincir di dalam air yang terisolasi. Kincir mengaduk air, dan air menjadi hangat, persis seperti bila air itu dipanaskan dengan api. Kerja mekanis dan kalor menghasilkan efek yang sama, dan jumlah kerja yang diperlukan untuk menaikkan suhu satu gram air satu derajat selalu sama. Kalor bukan zat khusus, seperti yang diyakini sebelumnya, melainkan energi.

Akibat hukum pertama yang paling terkenal adalah mustahilnya **mesin abadi jenis pertama**: mesin yang terus bekerja tanpa diberi energi. Mesin semacam itu akan menghasilkan *w* negatif terus-menerus sambil kembali ke keadaan awalnya (Δ*U* = 0) tanpa menerima kalor, dan itu melanggar (3.7).

::: {.contoh}
**Contoh 3.6 · Membaca hukum pertama**

(a) Gas di dalam silinder menerima kalor 500 J dan mendorong piston dengan kerja 200 J. Berapa Δ*U*? (b) Gas lain dimampatkan dengan kerja 300 J sambil melepaskan kalor 450 J. Berapa Δ*U*?

**Penyelesaian.** (a) Kalor masuk: $q = +500$ J. Gas melakukan kerja, energi keluar: $w = -200$ J. Maka $\Delta U = +300$ J.

(b) Kerja dilakukan pada gas: $w = +300$ J. Kalor keluar: $q = -450$ J. Maka $\Delta U = -150$ J.

**Memahami hasil.** Langkah terpenting adalah menentukan tanda dengan bertanya "apakah energi masuk ke sistem atau keluar?" Setelah tanda benar, hukum pertama hanyalah penjumlahan. Pada (b), energi dalam gas turun walaupun ada kerja yang masuk, karena kalor yang keluar lebih besar.
:::

::: {.awas}
**Tanda *q* dan *w* dalam soal cerita.** Soal jarang menuliskan tanda; ia memakai kata kerja. Terjemahkan dalam dua langkah. Pertama, tetapkan apa sistemnya. Kedua, tanyakan arah energi terhadap sistem itu. "Gas melakukan kerja 200 J", "gas mendorong piston", dan "gas memuai melawan atmosfer" semuanya berarti *w* = −200 J. "Gas dimampatkan" atau "kerja dilakukan pada gas" berarti *w* positif. "Reaksi melepaskan kalor 4 kJ" berarti *q* = −4 kJ bagi campuran reaksi, tetapi +4 kJ bagi air kalorimeter yang menerimanya. Kesalahan yang paling sering bukan salah hitung, melainkan berganti sistem di tengah soal: *q* dihitung dari kenaikan suhu air, lalu dipakai sebagai *q* reaksi tanpa membalik tandanya.
:::

::: {.contoh}
**Contoh 3.7 · Percobaan Joule dalam angka**

Beban 10,0 kg dijatuhkan dari ketinggian 2,00 m sebanyak 20 kali. Setiap kali jatuh, beban memutar kincir di dalam 1,00 kg air dalam bejana terisolasi. Berapa kenaikan suhu air?

**Penyelesaian.** Kerja yang diberikan pada air sama dengan energi potensial yang dilepaskan beban: $w = 20mgh = 20(10{,}0)(9{,}807)(2{,}00)$ J $= 3923$ J. Bejana terisolasi, jadi $q = 0$ dan $\Delta U = w$. Kenaikan suhunya sama dengan bila air menerima kalor sebesar itu:
$$
\Delta T = \frac{3923\ \text{J}}{(1000\ \text{g})(4{,}184\ \text{J K}^{-1}\text{g}^{-1})} = 0{,}94\ \text{K} .
$$

**Memahami hasil.** Dua puluh kali menjatuhkan beban sepuluh kilogram dari ketinggian dua meter hanya menaikkan suhu satu liter air kurang dari satu derajat. Ini menunjukkan betapa besarnya energi yang tersimpan sebagai "panas" dibanding energi mekanis sehari-hari, dan mengapa Joule memerlukan termometer yang sangat teliti untuk membuktikan kesetaraan keduanya.
:::

::: {.kuis}
**Kuis cepat 3.5** Sebuah reaksi di dalam bom kalorimeter (volume tetap, terisolasi dari laboratorium) melepaskan energi. Berapa Δ*U* sistem gabungan "reaksi + kalorimeter"? Berapa Δ*U* campuran reaksi saja?
:::


## 3.6 Diferensial eksak dan tak eksak

Perbedaan antara fungsi keadaan dan besaran yang bergantung pada jalan mempunyai bahasa matematika yang tepat, dan bahasa itu akan sangat berguna di bab-bab berikutnya. Untuk perubahan yang sangat kecil, hukum pertama ditulis

$$
dU = dq + dw . \qquad \text{(3.8)}
$$

Ketiga suku tampak serupa, tetapi sifatnya berbeda. *dU* adalah **diferensial eksak**: perubahan kecil dari suatu fungsi yang benar-benar ada, sehingga integralnya antara dua keadaan selalu memberi $U_2 - U_1$, apa pun jalannya. *dq* dan *dw* adalah **diferensial tak eksak**: jumlah kecil energi yang berpindah, yang integralnya bergantung pada jalan. Banyak buku menulisnya dengan lambang khusus (đ*q*, đ*w*) untuk mengingatkan perbedaan ini.

::: {.mat}
**Matematika: diferensial total dan uji eksak.** Bila *f* adalah fungsi dua peubah *x* dan *y*, perubahan kecilnya adalah
$$
df = \left(\frac{\partial f}{\partial x}\right)_y dx + \left(\frac{\partial f}{\partial y}\right)_x dy .
$$
Turunan parsial $(\partial f/\partial x)_y$ berarti turunan *f* terhadap *x* dengan *y* dianggap tetap. Suatu ungkapan $M\,dx + N\,dy$ adalah diferensial eksak, yaitu ada fungsi *f* dengan $df = M\,dx + N\,dy$, jika dan hanya jika
$$
\left(\frac{\partial M}{\partial y}\right)_x = \left(\frac{\partial N}{\partial x}\right)_y ,
$$
karena kedua ruas sama dengan turunan kedua campuran $\partial^2 f/\partial x\,\partial y$. Uji ini akan kita pakai lagi untuk menurunkan hubungan Maxwell di Bab 7.
:::

Contoh berikut memperlihatkan perbedaan itu dengan angka.

Gambar 3.5 memperlihatkan gagasan ini pada bidang *p*–*V*. Ketiga jalur menghubungkan keadaan 1 dan 2 yang sama untuk satu mol gas ideal. Kerja yang dilakukan gas sama dengan luas di bawah jalurnya, dan luas itu jelas berbeda: paling kecil untuk jalur A, paling besar untuk jalur B. Karena kedua keadaan ujungnya bersuhu sama (300 K), Δ*U* = 0 untuk ketiga jalur, sehingga *q* = −*w* juga berbeda untuk setiap jalur. Yang tetap hanya fungsi keadaan.

![Gambar 3.5 Tiga jalur dari keadaan 1 ke keadaan 2 untuk satu mol gas ideal (keduanya pada 300 K). Kerja gas sama dengan luas di bawah jalur (arsiran untuk jalur A), sehingga berbeda untuk setiap jalur; Δ*U* sama untuk ketiganya.](fig/b03-jalur.png){width=74%}

::: {.contoh}
**Contoh 3.8 · Dua jalan, satu Δ*U***

Satu mol gas ideal monoatomik ($U_\text{m} = \tfrac32RT$ + tetapan) dibawa dari keadaan 1 (1,00 bar; 10,0 L) ke keadaan 2 (2,00 bar; 20,0 L) melalui dua jalan reversibel:
Jalan A: dipanaskan pada volume tetap sampai 2,00 bar, lalu dipanaskan pada tekanan tetap sampai 20,0 L.
Jalan B: dipanaskan pada tekanan tetap sampai 20,0 L, lalu dipanaskan pada volume tetap sampai 2,00 bar.
Hitung Δ*U*, *w*, dan *q* untuk kedua jalan.

**Penyelesaian.** Energi dalam hanya bergantung pada suhu, dan $nRT = pV$, sehingga $\Delta U = \tfrac32(p_2V_2 - p_1V_1) = \tfrac32(4000 - 1000)$ J $= 4500$ J untuk kedua jalan. (Ingat: 1 bar L = 100 J.)

Jalan A: kerja hanya terjadi pada langkah tekanan tetap, $w = -(2{,}00\ \text{bar})(10{,}0\ \text{L}) = -2000$ J. Maka $q = \Delta U - w = 6500$ J.

Jalan B: $w = -(1{,}00\ \text{bar})(10{,}0\ \text{L}) = -1000$ J, dan $q = 5500$ J.

**Memahami hasil.** Δ*U* sama untuk kedua jalan, sedangkan *q* dan *w* berbeda masing-masing 1000 J. Selisih itu saling menghapus dalam jumlah $q + w$. Inilah isi hukum pertama: walaupun kerja dan kalor masing-masing bergantung pada jalan, jumlahnya tidak.
:::

::: {.kuis}
**Kuis cepat 3.6** Gas dibawa melalui suatu siklus dan kembali ke keadaan awalnya. Berapa Δ*U* untuk siklus itu? Apakah *q* dan *w* juga harus nol?
:::


## 3.7 Proses isotermal gas ideal

Hukum pertama berlaku untuk sistem apa pun, tetapi untuk memakainya kita perlu tahu bagaimana *U* bergantung pada keadaan sistem. Untuk gas ideal, jawabannya sangat sederhana: **energi dalam gas ideal hanya bergantung pada suhu**.

Mengapa? Ingat model kinetik (subbab 1.7): molekul gas ideal tidak saling menarik atau menolak. Energinya hanya berupa energi gerak masing-masing molekul, dan energi gerak rata-rata ditentukan oleh suhu. Bila gas ideal memuai pada suhu tetap, jarak antarmolekul bertambah, tetapi karena tidak ada gaya antarmolekul, tidak ada energi potensial yang berubah. Joule menguji hal ini pada 1845 dengan membiarkan udara memuai ke ruang hampa di dalam air: suhu air tidak berubah dalam batas ketelitiannya. (Untuk gas nyata, perubahan kecil memang ada; itulah efek Joule–Thomson dari subbab 2.9.)

Akibatnya langsung: untuk setiap proses **isotermal** gas ideal,

$$
\Delta U = 0 , \qquad q = -w . \qquad \text{(3.9)}
$$

Kalor yang masuk tepat sama dengan kerja yang dilakukan gas. Gas yang memuai pada suhu tetap menyerap kalor dari lingkungannya sebanyak kerja yang ia lakukan; gas yang dimampatkan pada suhu tetap melepaskan kalor sebanyak kerja yang diterimanya. Untuk proses reversibel, dari (3.4):

$$
q_\text{rev} = -w_\text{rev} = nRT\ln\frac{V_2}{V_1} = nRT\ln\frac{p_1}{p_2} . \qquad \text{(3.10)}
$$

Bentuk kedua diperoleh dari hukum Boyle, $p_1V_1 = p_2V_2$.

::: {.contoh}
**Contoh 3.9 · Memampatkan nitrogen pada suhu tetap**

Dua mol N₂, yang dianggap gas ideal, dimampatkan pada 300 K dari 1,00 bar ke 10,0 bar. Hitung *w*, *q*, dan Δ*U* bila pemampatan dilakukan (a) secara reversibel, (b) sekaligus dengan tekanan luar tetap 10,0 bar.

**Penyelesaian.** Untuk kedua cara, suhu awal dan akhir sama, jadi $\Delta U = 0$ dan $q = -w$.

(a) Dari (3.10): $w = -nRT\ln(p_1/p_2) = nRT\ln10 = (2)(8{,}314)(300)(2{,}303)$ J $= +11{,}5$ kJ, dan $q = -11{,}5$ kJ.

(b) $w = -p_\text{ex}(V_2 - V_1) = -p_2\left(\frac{nRT}{p_2} - \frac{nRT}{p_1}\right) = nRT\left(\frac{p_2}{p_1} - 1\right) = (2)(8{,}314)(300)(9)$ J $= +44{,}9$ kJ, dan $q = -44{,}9$ kJ.

**Memahami hasil.** Pemampatan sekaligus memerlukan kerja hampir empat kali lebih besar daripada pemampatan reversibel, dan semua kelebihan itu keluar sebagai kalor ke lingkungan. Inilah sisi lain dari subbab 3.3: untuk ekspansi, proses reversibel **memberikan** kerja terbesar; untuk pemampatan, ia **memerlukan** kerja terkecil. Kompresor industri dirancang mendekati proses bertahap dengan pendinginan di antara tahap justru untuk menghemat kerja ini.
:::

::: {.contoh}
**Contoh 3.10 · Memampatkan dalam satu, dua, dan tak terhingga tahap**

Sebanyak 2,00 mol gas ideal pada 300 K dimampatkan secara isotermal dari 50,0 L ke 10,0 L. Hitung kerja yang harus diberikan bila pemampatan dilakukan (a) secara reversibel, (b) dalam satu tahap dengan tekanan luar tetap sama dengan tekanan akhir, (c) dalam dua tahap, mula-mula ke 25,0 L dengan tekanan luar sama dengan tekanan gas pada 25,0 L, lalu ke 10,0 L.

**Gambaran fisis.** Pada pemampatan, piston harus didorong dengan tekanan yang **paling sedikit** sama dengan tekanan gas di akhir setiap tahap. Makin sedikit tahap, makin besar tekanan yang harus dipakai sejak awal, dan makin banyak kerja yang "terbuang".

**Penyelesaian.** (a) Dari (3.10), $w = -nRT\ln(V_2/V_1) = -(2{,}00)(8{,}314)(300)\ln(10{,}0/50{,}0) = +8{,}03$ kJ.

(b) Tekanan akhir $p_2 = nRT/V_2 = (2{,}00)(8{,}314)(300)/(0{,}0100\ \text{m}^3) = 4{,}99$ bar, sehingga $w = -p_2(V_2 - V_1) = -(4{,}99 \times 10^5\ \text{Pa})(-0{,}0400\ \text{m}^3) = +19{,}95$ kJ.

(c) Tekanan gas pada 25,0 L adalah 2,00 bar. Tahap pertama: $w_1 = -(2{,}00 \times 10^5)(-0{,}0250) = +4{,}99$ kJ. Tahap kedua: $w_2 = -(4{,}99 \times 10^5)(-0{,}0150) = +7{,}48$ kJ. Totalnya +12,47 kJ.

**Memahami hasil.** Pemampatan satu tahap memerlukan kerja dua setengah kali kerja reversibel, dan dua tahap sudah memangkas kelebihan itu lebih dari separuh. Dengan makin banyak tahap, kerjanya terus turun dan mendekati 8,03 kJ, tetapi tidak pernah lebih kecil. Pada pemuaian, urutannya terbalik: proses reversibel memberi kerja **paling banyak**. Kedua pernyataan itu adalah satu gagasan: proses reversibel adalah batas efisiensi, dan kerja yang hilang di proses nyata menjadi kalor yang harus dibuang (Bab 5 menyebut ukurannya entropi).
:::

::: {.kuis}
**Kuis cepat 3.7** Pada proses isotermal reversibel gas ideal, kalor masuk tetapi suhu tidak naik. Ke mana perginya kalor itu?
:::


## 3.8 Proses adiabatik gas ideal

Sekarang kita siap menjawab teka-teki pembuka. Pada pompa sepeda, gas dimampatkan begitu cepat sehingga hampir tidak ada waktu bagi kalor untuk mengalir keluar melalui dinding: proses itu hampir **adiabatik**. Dengan $q = 0$, hukum pertama menjadi

$$
\Delta U = w . \qquad \text{(3.11)}
$$

Semua kerja yang kita berikan masuk ke energi dalam gas. Karena energi dalam gas ideal hanya bergantung pada suhu, suhunya harus naik. Sebaliknya, gas yang memuai secara adiabatik melakukan kerja dengan membayar dari energi dalamnya sendiri, sehingga suhunya turun. Itulah sebabnya kaleng semprot dingin: gas pendorong yang memuai keluar melakukan kerja terhadap atmosfer tanpa sempat menerima kalor, dan cairan pendorong yang menguap di dalamnya juga menyerap kalor.

Berapa besar perubahan suhunya? Untuk gas ideal, perubahan energi dalam pada setiap proses dapat ditulis $dU = nC_{V,\text{m}}\,dT$, karena *U* hanya bergantung pada *T* dan $C_V$ adalah laju perubahan *U* terhadap *T*. Untuk proses adiabatik **reversibel**, $dw = -p\,dV = -(nRT/V)\,dV$, sehingga hukum pertama menjadi

$$
nC_{V,\text{m}}\,dT = -\frac{nRT}{V}\,dV \qquad \Rightarrow \qquad C_{V,\text{m}}\frac{dT}{T} = -R\frac{dV}{V} .
$$

Mengintegralkan kedua ruas dari keadaan 1 ke keadaan 2, dengan $C_{V,\text{m}}$ dianggap tetap, menghasilkan $C_{V,\text{m}}\ln(T_2/T_1) = -R\ln(V_2/V_1) = R\ln(V_1/V_2)$. Membagi dengan $C_{V,\text{m}}$ dan mengambil eksponen kedua ruas:

$$
\frac{T_2}{T_1} = \left(\frac{V_1}{V_2}\right)^{R/C_{V,\text{m}}} .
$$

Hasil ini biasanya ditulis dengan **perbandingan kapasitas kalor** $\gamma = C_{p,\text{m}}/C_{V,\text{m}}$. Untuk gas ideal, $C_{p,\text{m}} - C_{V,\text{m}} = R$ (akan dibuktikan di Bab 4), sehingga $R/C_{V,\text{m}} = \gamma - 1$, dan memakai $pV = nRT$ kita peroleh tiga bentuk yang setara:

::: {.inti}
$$
TV^{\gamma - 1} = \text{tetap} , \qquad pV^\gamma = \text{tetap} , \qquad Tp^{(1 - \gamma)/\gamma} = \text{tetap} \qquad \text{(3.12)}
$$
**Adiabat reversibel gas ideal.** Untuk gas monoatomik $\gamma = 5/3$; untuk gas diatomik pada suhu kamar $\gamma = 7/5$.
:::

Karena $\gamma > 1$, adiabat pada diagram *p*–*V* lebih curam daripada isoterm (Gambar 3.6). Pada ekspansi isotermal, kalor yang masuk menjaga suhu tetap, sehingga tekanan turun hanya karena volume bertambah. Pada ekspansi adiabatik, suhu juga turun, sehingga tekanan turun lebih cepat.

![Gambar 3.6 Isoterm dan adiabat reversibel gas ideal yang berawal dari keadaan yang sama. Adiabat lebih curam karena suhu gas turun selama ekspansi; makin besar γ, makin curam adiabatnya.](fig/b03-adiabat.png){width=66%}

::: {.contoh}
**Contoh 3.11 · Pompa sepeda**

Udara ($\gamma = 1{,}40$) pada 25 °C dan 1,00 bar dimampatkan dengan cepat di dalam pompa sepeda sampai 4,00 bar. Taksir suhu udara di akhir pemampatan bila prosesnya dianggap adiabatik reversibel.

**Penyelesaian.** Dari bentuk ketiga (3.12), $T_2 = T_1(p_2/p_1)^{(\gamma - 1)/\gamma}$:
$$
T_2 = (298{,}15\ \text{K})(4{,}00)^{0{,}40/1{,}40} = (298{,}15)(1{,}486)\ \text{K} = 443\ \text{K} \approx 170\ ^\circ\text{C} .
$$

**Memahami hasil.** Pompa sepeda yang nyata tidak sepanas itu, karena kalor sempat mengalir ke dinding logam di setiap langkah dan sebagian udara bocor. Tetapi hasil ini menjelaskan mengapa ujung pompa terasa hangat, terutama dekat katup, tempat pemampatan paling besar. Teka-teki pembuka terjawab: kerja tangan kita menjadi energi dalam udara.
:::

::: {.contoh}
**Contoh 3.12 · Mesin diesel menyalakan bahan bakar tanpa busi**

Mesin diesel memampatkan udara dengan perbandingan volume 18 : 1 sebelum menyemprotkan solar. Taksir suhu udara pada akhir pemampatan bila suhu awalnya 300 K, dengan $\gamma = 1{,}40$.

**Penyelesaian.** Dari bentuk pertama (3.12), $T_2 = T_1(V_1/V_2)^{\gamma - 1} = (300\ \text{K})(18)^{0{,}40} = 953$ K, sekitar 680 °C.

**Memahami hasil.** Suhu ini jauh di atas suhu nyala sendiri solar (sekitar 250 °C), sehingga bahan bakar langsung terbakar begitu disemprotkan. Mesin bensin memakai perbandingan pemampatan yang jauh lebih kecil (sekitar 10 : 1) supaya campuran bensin dan udara tidak menyala sebelum waktunya, dan karena itu memerlukan busi.
:::

::: {.contoh}
**Contoh 3.13 · Argon yang mendingin**

Satu mol argon ($C_{V,\text{m}} = \tfrac32R$) pada 300 K dan 10,0 bar memuai secara adiabatik reversibel sampai 1,00 bar. Hitung suhu akhir dan kerja yang dilakukan.

**Penyelesaian.** $\gamma = 5/3$, sehingga $(\gamma - 1)/\gamma = 0{,}40$ dan $T_2 = (300\ \text{K})(0{,}100)^{0{,}40} = 119$ K. Kerjanya sama dengan perubahan energi dalam:
$$
w = \Delta U = nC_{V,\text{m}}\,\Delta T = (1)(\tfrac32)(8{,}314)(119{,}4 - 300)\ \text{J} = -2{,}25\ \text{kJ} .
$$

**Memahami hasil.** Pemuaian sepuluh kali lipat menurunkan suhu argon dari suhu kamar sampai jauh di bawah titik didih nitrogen. Pendinginan adiabatik semacam ini, yang dilakukan dengan turbin yang mengambil kerja dari gas, dipakai pada mesin pencair gas modern, bersama efek Joule–Thomson dari subbab 2.9.
:::

::: {.terapan}
**Mengapa puncak gunung dingin.** Udara yang naik ke lereng gunung masuk ke daerah bertekanan lebih rendah. Ia memuai hampir tanpa pertukaran kalor, karena udara adalah penghantar kalor yang buruk, sehingga ia mendingin secara adiabatik. Seberapa cepat? Turunkan bentuk ketiga (3.12) menjadi $dT/T = (R/C_{p,\text{m}})\,dp/p$, lalu pakai penurunan tekanan dengan ketinggian, $dp = -\rho g\,dz$ dengan $\rho = pM/RT$. Hasilnya sederhana: $dT/dz = -Mg/C_{p,\text{m}}$. Untuk udara kering ($M = 0{,}029$ kg mol⁻¹, $C_{p,\text{m}} = 29{,}1$ J K⁻¹ mol⁻¹), suhunya turun 9,8 K setiap kilometer naik. Udara nyata mendingin lebih lambat, rata-rata sekitar 6,5 K per kilometer, karena uap air yang mengembun menjadi awan melepaskan kalor. Proses yang sama, dibalik, juga bekerja: udara yang turun dari gunung dimampatkan dan memanas.
:::

::: {.kuis}
**Kuis cepat 3.8** Angin gending yang turun dari Pegunungan Tengger ke Probolinggo terasa panas dan kering. Pakai gagasan kotak di atas untuk menjelaskan mengapa udara itu memanas ketika turun, dan mengapa ia kering.
:::


## 3.9 Energi dalam dari sudut molekul: ekuipartisi

Kita telah memakai $C_{V,\text{m}} = \tfrac32R$ untuk argon dan $\gamma = 7/5$ untuk udara. Dari mana angka-angka itu? Termodinamika sendiri tidak dapat menjawabnya; ia hanya mengatakan bahwa *U* adalah fungsi keadaan. Untuk menghitung *U*, kita harus kembali ke molekul.

Di Bab 1 kita menemukan bahwa energi kinetik translasi rata-rata molekul adalah $\tfrac32kT$, yaitu $\tfrac12kT$ untuk setiap arah gerak *x*, *y*, dan *z*. Hasil ini ternyata merupakan contoh dari asas yang lebih umum, **asas ekuipartisi energi**: dalam kesetimbangan termal, setiap suku energi yang berbentuk kuadrat (seperti $\tfrac12mv_x^2$ atau $\tfrac12I\omega^2$ atau $\tfrac12kx^2$) menyumbang rata-rata $\tfrac12kT$ per molekul, atau $\tfrac12RT$ per mol.

Dengan asas ini, kita cukup menghitung suku-suku kuadrat untuk setiap jenis molekul:

* **Gas monoatomik** (He, Ne, Ar): hanya translasi, tiga suku. $U_\text{m} = \tfrac32RT$, sehingga $C_{V,\text{m}} = \tfrac32R = 12{,}47$ J K⁻¹ mol⁻¹.
* **Molekul linear** (N₂, O₂, CO₂): translasi ditambah rotasi terhadap dua sumbu tegak lurus ikatan, lima suku. $C_{V,\text{m}} = \tfrac52R = 20{,}79$ J K⁻¹ mol⁻¹.
* **Molekul tak linear** (H₂O, CH₄): translasi dan rotasi terhadap tiga sumbu, enam suku. $C_{V,\text{m}} = 3R = 24{,}94$ J K⁻¹ mol⁻¹.
* **Getaran**: setiap mode getaran mempunyai energi kinetik dan energi potensial, dua suku kuadrat, sehingga bila aktif penuh menyumbang *R* lagi.

| Gas | Terukur pada 298 K (J K⁻¹ mol⁻¹) | Ekuipartisi tanpa getaran |
|---|---|---|
| He, Ar | 12,47 | 12,47 |
| N₂ | 20,81 | 20,79 |
| O₂ | 21,05 | 20,79 |
| Cl₂ | 25,60 | 20,79 |
| H₂O | 25,27 | 24,94 |
| CO₂ | 28,80 | 20,79 |

Tabel 3.1 Kapasitas kalor molar pada volume tetap beberapa gas.

Untuk gas monoatomik dan N₂, ramalan ekuipartisi tepat sekali, **asalkan getaran diabaikan**. Bila getaran ikut dihitung, N₂ seharusnya mempunyai $\tfrac72R = 29{,}1$ J K⁻¹ mol⁻¹, jauh di atas nilai terukur. Mengapa getaran tidak ikut menyerap energi?

![Gambar 3.7 Kapasitas kalor molar hidrogen terhadap suhu (skematis). Pada suhu sangat rendah hanya translasi yang aktif ($\tfrac32 R$). Rotasi "bangun" di sekitar 100 K, sehingga pada suhu kamar $C_{V,\text{m}} \approx \tfrac52 R$. Getaran baru menyumbang di atas sekitar 1000 K.](fig/b03-cv.png){width=78%}

Jawabannya datang dari mekanika kuantum (*Kimia Kuantum* Bab 5). Energi getaran terkuantisasi: molekul hanya dapat menyerap energi getaran dalam paket sebesar *hν*. Bila *kT* jauh lebih kecil daripada *hν*, hampir tidak ada tumbukan yang cukup kuat untuk mengeksitasi getaran, dan mode itu praktis "membeku". Untuk N₂, *hν/k* sekitar 3400 K, sebelas kali suhu kamar. Untuk Cl₂, yang ikatannya lebih lemah dan atomnya lebih berat, *hν/k* hanya sekitar 800 K, sehingga getarannya sudah sebagian aktif pada suhu kamar. Untuk CO₂, dua mode tekuknya yang berfrekuensi rendah juga sebagian aktif. Inilah sebabnya Cl₂ dan CO₂ mempunyai kapasitas kalor di atas ramalan ekuipartisi tanpa getaran.

::: {.contoh}
**Contoh 3.14 · Getaran klorin yang setengah bangun**

Bilangan gelombang getaran Cl₂ adalah 560 cm⁻¹. Model kuantum (Einstein) memberi sumbangan getaran pada kapasitas kalor
$$
C_{V,\text{m}}^\text{get} = R\frac{x^2e^x}{(e^x - 1)^2} , \qquad x = \frac{hc\tilde\nu}{kT} .
$$
Hitung $C_{V,\text{m}}$ Cl₂ pada 298 K dan bandingkan dengan Tabel 3.1. Lakukan hal yang sama untuk N₂ ($\tilde\nu = 2359$ cm⁻¹).

**Penyelesaian.** Untuk Cl₂: $hc\tilde\nu/k = (1{,}4388\ \text{cm K})(560\ \text{cm}^{-1}) = 806$ K, sehingga $x = 806/298{,}15 = 2{,}70$, dan
$$
C_{V,\text{m}}^\text{get} = (8{,}314)\frac{(2{,}70)^2e^{2{,}70}}{(e^{2{,}70} - 1)^2} = 4{,}68\ \text{J K}^{-1}\text{mol}^{-1} .
$$
Totalnya $20{,}79 + 4{,}68 = 25{,}5$ J K⁻¹ mol⁻¹, hampir tepat nilai terukur 25,6. Untuk N₂: $x = 3394/298{,}15 = 11{,}4$, dan sumbangan getarannya hanya 0,012 J K⁻¹ mol⁻¹.

**Memahami hasil.** Getaran Cl₂ "setengah bangun": sumbangannya 4,68 dari *R* penuh (8,31). Getaran N₂ masih "tidur nyenyak". Bila suhu dinaikkan sampai beberapa ribu kelvin, getaran N₂ juga bangun dan kapasitas kalornya mendekati $\tfrac72R$. Inilah salah satu bukti paling awal bahwa fisika klasik tidak cukup untuk menjelaskan sifat termal zat.
:::

::: {.contoh}
**Contoh 3.15 · Menghitung γ dari ekuipartisi**

Hitung $\gamma = C_{p,\text{m}}/C_{V,\text{m}}$ untuk gas monoatomik, diatomik (tanpa getaran), dan tak linear (tanpa getaran), dengan $C_{p,\text{m}} = C_{V,\text{m}} + R$.

**Penyelesaian.** Monoatomik: $\gamma = (\tfrac52R)/(\tfrac32R) = 5/3 = 1{,}67$. Diatomik: $(\tfrac72R)/(\tfrac52R) = 7/5 = 1{,}40$. Tak linear: $(4R)/(3R) = 4/3 = 1{,}33$.

**Memahami hasil.** Makin banyak cara molekul menyimpan energi, makin dekat γ ke 1, dan makin landai adiabatnya. Molekul yang kompleks menyerap sebagian kerja pemampatan ke dalam rotasi dan getarannya, sehingga suhunya naik lebih sedikit. Pengukuran kecepatan bunyi dalam gas, yang bergantung pada γ, pernah dipakai untuk membuktikan bahwa argon adalah gas monoatomik.
:::

::: {.kuis}
**Kuis cepat 3.9** Mengapa kapasitas kalor molar gas monoatomik tidak bergantung pada suhu, sedangkan kapasitas kalor Cl₂ bertambah bila suhu dinaikkan?
:::

### Menuju bab berikutnya

Kebanyakan reaksi kimia tidak terjadi dalam wadah bervolume tetap, tetapi dalam gelas kimia yang terbuka ke atmosfer, pada tekanan tetap. Pada kondisi itu, sebagian energi selalu terpakai untuk mendorong atmosfer, seperti hidrogen pada Contoh 3.2. Agar pembukuan energi tetap sederhana, kimiawan memakai fungsi keadaan baru, **entalpi**, yang langsung sama dengan kalor yang dipertukarkan pada tekanan tetap. Bab 4 memperkenalkan entalpi dan memakainya untuk menghitung kalor reaksi, dari hukum Hess sampai energi bahan bakar.

