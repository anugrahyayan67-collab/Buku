## 8.6 Hukum ketiga, Debye, dan entropi residu

Buka tabel data termodinamika dan cari argon. Pada 25 °C dan 1 bar tertulis entropi molar standar 154,8 J K⁻¹ mol⁻¹. Tidak ada tanda Δ di depannya. Padahal sejauh ini kita hanya pernah menghitung perubahan entropi. Bagaimana orang dapat menuliskan entropi satu mol argon seolah-olah semuanya dihitung dari nol?

Cara yang kita punya sebenarnya sudah hampir sampai ke sana. Untuk belerang kita menjumlahkan entropi dari 100 K ke atas. Tidak ada yang melarang kita mulai lebih rendah lagi. Dinginkan zat sedekat mungkin ke nol mutlak, lalu catat setiap joule yang dimasukkan sampai zat itu menjadi gas pada 25 °C. Jumlah seluruh sumbangannya

$$
\begin{aligned}
S_\text{m}(T) = S_\text{m}(0) &+ \int_0^{T_\text{f}}\frac{C_{p,\text{m}}(\text{s})}{T}\,dT + \frac{\Delta_\text{fus}H}{T_\text{f}} + \int_{T_\text{f}}^{T_\text{b}}\frac{C_{p,\text{m}}(\text{l})}{T}\,dT \\
&+ \frac{\Delta_\text{vap}H}{T_\text{b}} + \int_{T_\text{b}}^{T}\frac{C_{p,\text{m}}(\text{g})}{T}\,dT .
\end{aligned}
\qquad \text{(8.9)}
$$

Masih ada dua hal yang mengganjal. Integral pertama dimulai dari nol, tempat penyebutnya nol. Lalu ada $S_\text{m}(0)$ yang belum kita ketahui. Kita selesaikan satu per satu.

### Apa yang terjadi pada kapasitas kalor di dekat nol mutlak?

Seandainya kapasitas kalor padatan tetap sampai 0 K, luas di bawah grafik $C_p/T$ tidak akan ada batasnya. Setiap kali suhu dibagi dua, dari 1 K ke 0,5 K lalu ke 0,25 K dan seterusnya, entropinya berkurang $C_p\ln 2$ lagi tanpa pernah habis. Pengukuran menunjukkan hal lain. Kapasitas kalor semua padatan mengecil ketika suhu turun, dan di dekat nol mutlak ia lenyap.

Peter Debye menjelaskan caranya. Pada suhu yang sangat rendah, hanya getaran kisi berfrekuensi rendah yang masih dapat menyimpan energi, dan banyaknya sebanding dengan $T^3$. Untuk padatan yang bukan logam,

$$
C_{p,\text{m}} \approx aT^3 \qquad (T\ \text{sangat rendah}) . \qquad \text{(8.10)}
$$

Sekarang integralnya tidak lagi bermasalah. Setelah dibagi suhu, yang tersisa $aT^2$, dan luasnya

$$
S_\text{m}(T) - S_\text{m}(0) = \int_0^T aT'^{\,2}\,dT' = \frac{aT^3}{3} = \frac{C_{p,\text{m}}(T)}{3} .
$$

Tetapan *a* tidak perlu dicari. Satu pengukuran kapasitas kalor pada suhu terendah yang dapat dicapai sudah menutup sisa perjalanan sampai nol.

::: {.contoh}
**Contoh 8.34 · Menutup sepuluh kelvin terakhir**

Pengukuran pada suatu padatan bukan logam hanya sampai 10 K. Di sana kapasitas kalornya 0,43 J K⁻¹ mol⁻¹. Taksir entropi yang diperoleh zat itu dari 0 sampai 10 K. Bila taksiran ini meleset 20%, seberapa besar pengaruhnya pada entropi total sekitar 47 J K⁻¹ mol⁻¹?

**Perkiraan.** Kapasitas kalornya kecil, jadi entropinya pun kecil, kurang dari 0,43 J K⁻¹ mol⁻¹.

**Penyelesaian.** Hukum *T*³ memberi $0{,}43/3 = 0{,}14$ J K⁻¹ mol⁻¹. Dua puluh persennya sekitar 0,03 J K⁻¹ mol⁻¹, atau 0,06% dari entropi total.

**Memahami hasil.** Daerah yang paling sulit diukur ternyata menyumbang paling sedikit. Syaratnya, pengukuran harus sudah sampai ke daerah hukum *T*³. Bila data berhenti di 50 K dan kapasitas kalornya masih 14 J K⁻¹ mol⁻¹, membagi tiga tidak lagi dapat dipercaya dan galatnya bisa mencapai beberapa J K⁻¹ mol⁻¹.
:::

Bagaimana mengetahui bahwa pengukuran sudah sampai ke daerah itu? Persamaan (8.10) memberi ujinya. Bila $C_{p,\text{m}} = aT^3$, perbandingan $C_{p,\text{m}}/T^3$ harus sama di semua suhu.

::: {.contoh}
**Contoh 8.35 · Suhu tempat hukum itu berhenti berlaku**

Kapasitas kalor suatu padatan bukan logam tercantum di bawah. Data disusun untuk latihan. (a) Sampai suhu berapa hukum *T*³ boleh dipakai? (b) Taksir entropinya pada 30 K dengan cara yang benar. (c) Berapa hasilnya bila $C_{p,\text{m}}$ pada 30 K langsung dibagi tiga?

| *T* (K) | 4 | 8 | 12 | 20 | 30 |
|---|---:|---:|---:|---:|---:|
| $C_{p,\text{m}}$ (J K⁻¹ mol⁻¹) | 0,0275 | 0,220 | 0,742 | 3,20 | 8,60 |

**Perkiraan.** Dari 4 ke 8 K suhunya dua kali, jadi kapasitas kalornya harus delapan kali. Memang demikian. Dari 12 ke 30 K suhunya 2,5 kali dan kapasitas kalor seharusnya naik 15,6 kali, tetapi data hanya naik 11,6 kali.

**Penyelesaian.** (a) Nilai $C_{p,\text{m}}/T^3$ berturut-turut 0,430, 0,430, 0,429, 0,400, dan 0,319 mJ K⁻⁴ mol⁻¹. Tiga yang pertama sama, sedangkan pada 20 K sudah turun 7%. Batas amannya sekitar 12 K.

(b) Sampai 12 K entropinya $0{,}742/3 = 0{,}247$. Trapesium $C_{p,\text{m}}/T$ memberi 0,887 dari 12 ke 20 K dan 2,233 dari 20 ke 30 K. Jumlahnya 3,37 J K⁻¹ mol⁻¹.

(c) $8{,}60/3 = 2{,}87$ J K⁻¹ mol⁻¹, terlalu rendah 15%.

**Memahami hasil.** Kesalahan 0,5 J K⁻¹ mol⁻¹ mungkin tampak kecil, tetapi ia akan ikut terbawa ke setiap entropi reaksi yang memakai zat itu. Memeriksa $C_{p,\text{m}}/T^3$ hanya memerlukan beberapa detik dan menunjukkan apakah pengukuran perlu diteruskan ke suhu yang lebih rendah.
:::

Logam mempunyai tambahan kecil. Elektronnya yang bebas bergerak menyimpan energi dengan kapasitas kalor $\gamma T$, sehingga di dekat nol mutlak $C_{p,\text{m}} \approx \gamma T + aT^3$. Dengan cara yang sama entropinya $\gamma T + aT^3/3$. Pada tembaga 4 K kedua suku kapasitas kalor itu hampir sama besar.

::: {.contoh}
**Contoh 8.36 · Memisahkan elektron dari getaran**

Kapasitas kalor tembaga pada suhu sangat rendah sebagai berikut. Tentukan γ dan *a*, lalu hitung entropinya pada 4 K.

| *T* (K) | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| $C_{p,\text{m}}$ (mJ K⁻¹ mol⁻¹) | 0,743 | 1,774 | 3,381 | 5,852 |

**Perkiraan.** Pada 1 K suku *T*³ hampir tidak berarti, jadi γ mendekati 0,7 mJ K⁻² mol⁻¹.

**Rencana.** Bagi persamaannya dengan suhu, $C_{p,\text{m}}/T = \gamma + aT^2$. Bila $C_{p,\text{m}}/T$ digambar terhadap $T^2$, titik-titiknya membentuk garis lurus. Titik potongnya γ dan kemiringannya *a*.

**Penyelesaian.** Nilai $C_{p,\text{m}}/T$ berturut-turut 0,743, 0,887, 1,127, dan 1,463 mJ K⁻² mol⁻¹ untuk $T^2$ = 1, 4, 9, dan 16 K². Kemiringannya

$$
a = \frac{1{,}463 - 0{,}887}{16 - 4} = 0{,}048\ \text{mJ K}^{-4}\,\text{mol}^{-1} ,
$$

dan $\gamma = 0{,}887 - (4)(0{,}048) = 0{,}695$ mJ K⁻² mol⁻¹. Entropinya

$$
S_\text{m}(4\ \text{K}) = \gamma T + \frac{aT^3}{3} = 2{,}78 + 1{,}02 = 3{,}80\ \text{mJ K}^{-1}\,\text{mol}^{-1} .
$$

**Memahami hasil.** Kalau kapasitas kalor pada 4 K dibagi tiga begitu saja, hasilnya 1,95 mJ K⁻¹ mol⁻¹, hampir separuh dari nilai yang benar. Suku elektron tidak dibagi tiga karena ia sebanding dengan *T*. Memilih sumbu $T^2$ membuat dua gejala yang bercampur dalam satu angka terlihat sebagai dua ciri dari satu garis.
:::

![Gambar 8.15 Data tembaga pada Contoh 8.36. Garis lurus memotong sumbu tegak di sumbangan elektron. Untuk padatan bukan logam, garis serupa berangkat dari nol.](fig/logam.png){width=66%}

### Dari mana nolnya?

Sekarang tentang $S_\text{m}(0)$. Belerang memberi kita cara mengujinya, karena ia mempunyai dua bentuk kristal. Bentuk monoklin seharusnya berubah menjadi rombik di bawah 368,3 K, tetapi perubahannya lambat. Bila didinginkan cepat, bentuk monoklin dapat bertahan sampai suhu sangat rendah, sehingga kapasitas kalor kedua bentuk dapat diukur sendiri-sendiri.

::: {.contoh}
**Contoh 8.37 · Dua kristal yang dibandingkan di nol mutlak**

Dengan menjumlahkan sumbangan dari 0 sampai 368,3 K, tabel JANAF mencantumkan kenaikan entropi 37,015 J K⁻¹ mol⁻¹ untuk belerang rombik dan 38,103 J K⁻¹ mol⁻¹ untuk monoklin. Di 368,3 K, entalpi transisi rombik → monoklin 401 J mol⁻¹. Berapa selisih entropi kedua kristal pada 0 K?

**Perkiraan.** Kita mempunyai dua jalan untuk membandingkan kedua kristal pada 368,3 K. Jika keduanya sepakat, selisih di 0 K harus nol.

**Penyelesaian.** Dari kalorimetri transisi, $S_\text{monoklin} - S_\text{rombik} = 401/368{,}3 = 1{,}089$ J K⁻¹ mol⁻¹ pada 368,3 K. Dari penjumlahan sejak 0 K selisihnya $38{,}103 - 37{,}015 = 1{,}088$ J K⁻¹ mol⁻¹ ditambah selisih di 0 K. Jadi

$$
S_\text{monoklin}(0) - S_\text{rombik}(0) = 1{,}089 - 1{,}088 \approx 0{,}00\ \text{J K}^{-1}\,\text{mol}^{-1} .
$$

**Memahami hasil.** Sisanya jauh di bawah ketelitian pengukuran. Kedua kristal belerang mempunyai entropi yang sama di nol mutlak, walaupun susunan atom, massa jenis, dan entalpinya berbeda.
:::

Hal yang sama ditemukan pada zat-zat lain dan pada reaksi di antara padatan. Walther Nernst merumuskannya sebagai kecenderungan umum. Perubahan entropi pada perubahan apa pun di antara kristal yang setimbang mendekati nol ketika suhu mendekati nol mutlak. Bila semua kristal yang teratur mempunyai entropi yang sama di 0 K, kita bebas memilih nilai bersama itu. Rumus Boltzmann, $S = k_\text{B}\ln W$ (7.9), menunjukkan pilihan yang wajar. Di 0 K, kristal yang sempurna hanya mempunyai satu susunan. Dengan $W = 1$ entropinya nol.

::: {.inti}
**Hukum ketiga termodinamika.** Entropi setiap zat murni yang berbentuk kristal sempurna mendekati nilai yang sama ketika suhu mendekati nol mutlak. Nilai bersama itu ditetapkan nol.
:::

Entalpi tidak mempunyai titik awal seperti ini. Dua kristal belerang tadi tetap berbeda entalpinya di 0 K, begitu pula zat-zat lain, sehingga tidak ada nilai bersama yang dapat dipakai sebagai nol alami. Itulah sebabnya tabel mencantumkan entalpi pembentukan sebagai selisih terhadap unsur, tetapi mencantumkan entropi apa adanya.

::: {.ilmuwan}
**Jejak ilmuwan · Walther Nernst, 1906**

Para kimiawan pada masa itu ingin menghitung kesetimbangan reaksi hanya dari pengukuran kalor. Marcellin Berthelot pernah menganggap kalor reaksi langsung menyatakan kecenderungan reaksi. Anggapan itu sering benar untuk reaksi yang melepaskan banyak kalor, tetapi gagal sama sekali untuk peristiwa sederhana seperti es yang meleleh.

Nernst memperhatikan bahwa kedua besaran itu makin berimpit ketika suhu diturunkan. Yang ia tekankan adalah cara keduanya bertemu. Kedua kurvanya sudah bersinggungan sebelum nol mutlak tercapai. Untuk menguji gagasan itu diperlukan kapasitas kalor pada suhu yang sangat rendah, sehingga ia dan murid-muridnya harus mengembangkan alat ukurnya sendiri. Dalam kuliah Nobelnya ia menyebut lebih dari seratus penelitian yang lahir dari usaha itu.

*Pelajaran untuk kita.* Sebuah aturan yang hanya kadang-kadang benar tidak harus dibuang. Carilah di kondisi mana ia menjadi tepat, lalu tanyakan apa yang membuatnya meleset di tempat lain.
:::

### Dari pulsa kalor ke angka di tabel

Bagaimana kapasitas kalor pada suhu serendah itu diukur? Alat yang dipakai Giauque di Berkeley memberi gambarannya. Zat dibekukan di dalam sebuah wadah logam kecil yang digantung di ruang hampa, supaya hampir tidak ada kalor yang bocor. Wadah itu mempunyai kawat yang bertugas ganda, sebagai pemanas dan sebagai termometer. Setelah alat didinginkan dengan nitrogen cair lalu hidrogen cair sampai dekat 10 K, pengukur memberi satu pulsa listrik pendek, menunggu suhunya mantap, dan mencatat kenaikannya. Langkah kecil itu diulang puluhan kali sampai suhu kamar.

Setiap pulsa memberi satu titik, $C = q/\Delta T$. Di sini ada jebakan. Pulsa itu menghangatkan zat dan wadahnya sekaligus, sehingga kapasitas kalor wadah kosong harus diukur tersendiri dan dikurangkan.

::: {.contoh}
**Contoh 8.38 · Tiga pulsa di dekat nol mutlak**

Sebanyak 0,100 mol suatu padatan berada di dalam kalorimeter. Tiga pulsa kalor masing-masing menaikkan suhu 0,500 K. Data berikut disusun untuk latihan.

| Suhu rata-rata (K) | 15,0 | 30,0 | 45,0 |
|---|---:|---:|---:|
| Kalor pulsa (J) | 0,475 | 1,200 | 1,850 |
| Kapasitas kalor wadah kosong (J K⁻¹) | 0,45 | 0,90 | 1,30 |

(a) Hitung $C_{p,\text{m}}$ pada ketiga suhu. (b) Taksir entropi molar pada 45 K dengan hukum *T*³ di bawah 15 K dan aturan trapesium di atasnya. (c) Seberapa besar galatnya bila kapasitas kalor wadah lupa dikurangkan?

**Perkiraan.** Pada 15 K, kapasitas kalor total 0,95 J K⁻¹ dan hampir separuhnya milik wadah. Melupakan wadah pasti menghasilkan kesalahan yang besar.

**Penyelesaian.** (a) Kapasitas kalor total 0,950, 2,400, dan 3,700 J K⁻¹. Setelah dikurangi wadah tersisa 0,50, 1,50, dan 2,40 J K⁻¹. Dibagi 0,100 mol, hasilnya 5,0, 15,0, dan 24,0 J K⁻¹ mol⁻¹.

(b) Bagian di bawah 15 K menyumbang $5{,}0/3 = 1{,}67$. Nilai $C_{p,\text{m}}/T$ berturut-turut 0,333, 0,500, dan 0,533 J K⁻² mol⁻¹, sehingga kedua trapesium memberi 6,25 dan 7,75. Jumlahnya **15,7 J K⁻¹ mol⁻¹**.

(c) Tanpa pengurangan, kapasitas kalor molar semunya 9,5, 24,0, dan 37,0. Entropinya menjadi 26,1 J K⁻¹ mol⁻¹, terlalu tinggi 66%.

**Memahami hasil.** Kesalahan karena wadah selalu ke arah yang sama dan ikut dijumlahkan dari pulsa ke pulsa. Mengulang pengukuran tidak akan memperlihatkannya. Uji yang baik adalah mengukur zat pembanding yang entropinya sudah diketahui dengan alat yang sama.
:::

### Menjumlahkan nitrogen dari nol

Nitrogen memperlihatkan perhitungan ini secara lengkap, karena padatannya sendiri mempunyai dua bentuk kristal.

::: {.contoh}
**Contoh 8.39 · Asal angka 192 J K⁻¹ mol⁻¹**

Tabel berikut memuat hasil pengukuran kalorimetri nitrogen pada 1 atm. Jumlahkan, lalu bandingkan dengan nilai yang dihitung dari tingkat energi molekulnya, 191,6 J K⁻¹ mol⁻¹.

| Tahap | $\Delta S_\text{m}$ (J K⁻¹ mol⁻¹) |
|---|---:|
| 0 → 10 K, hukum *T*³ | 1,92 |
| 10 → 35,61 K, padat I | 25,25 |
| Transisi pada 35,61 K | 6,43 |
| 35,61 → 63,14 K, padat II | 23,38 |
| Peleburan pada 63,14 K | 11,42 |
| 63,14 → 77,32 K, cair | 11,41 |
| Penguapan pada 77,32 K | 72,13 |
| 77,32 → 298,15 K, gas | 39,20 |
| Koreksi ke gas ideal | 0,92 |

**Perkiraan.** Penguapan memberi sekitar 72. Pemanasan padatan memberi sekitar 50, gasnya 39, dan sisanya sekitar 30. Totalnya mendekati 190 J K⁻¹ mol⁻¹.

**Penyelesaian.** Jumlah semua baris **192,06 J K⁻¹ mol⁻¹**.

**Memahami hasil.** Hasil kalorimetri hanya 0,2% di atas nilai dari tingkat energi, padahal kedua cara itu tidak berbagi satu data pun. Cara pertama hanya memerlukan termometer dan pemanas. Cara kedua memakai spektrum cahaya dan hitungan statistik yang akan kita pelajari di 17.9. Kesepakatan keduanya adalah bukti yang kuat bahwa nitrogen padat memang mulai dari entropi nol.
:::

![Gambar 8.16 Tangga entropi nitrogen dari 0 K sampai gas pada 298 K menurut data Contoh 8.39. Batang gelap menandai transisi fase dan batang terang menandai pemanasan. Setiap batang mulai dari ketinggian batang sebelumnya.](fig/tangga-nitrogen.png){width=98%}

::: {.contoh}
**Contoh 8.40 · Kembali ke angka argon**

Entropi molar standar argon 154,85 J K⁻¹ mol⁻¹. Persamaan acuan memberi 26,16 untuk gas dari titik didih 87,30 K sampai 298,15 K, 73,73 untuk penguapan, dan 1,82 untuk cairan dari 83,81 sampai 87,30 K, semuanya dalam J K⁻¹ mol⁻¹. Entalpi peleburannya 1 188 J mol⁻¹. Berapa entropi argon padat tepat di titik lelehnya?

**Perkiraan.** Penguapan dan gas bersama-sama sudah sekitar 100. Sisanya sekitar 55, dan peleburan mengambil belasan. Padatannya sekitar 40 J K⁻¹ mol⁻¹.

**Penyelesaian.** Peleburan memberi $1\,188/83{,}81 = 14{,}18$ J K⁻¹ mol⁻¹. Kurangkan semua yang diperoleh sesudah padatan.

$$
S_\text{m}(\text{padat}, 83{,}81\ \text{K}) = 154{,}85 - 26{,}16 - 73{,}73 - 1{,}82 - 14{,}18 = 38{,}96\ \text{J K}^{-1}\,\text{mol}^{-1} .
$$

**Memahami hasil.** Angka 154,8 di tabel kini mempunyai riwayat. Seperempatnya diperoleh argon selagi masih padat, hampir separuhnya ketika mendidih, dan sisanya di antara keduanya. Kita juga dapat memakai hasil ini sebagai ramalan. Siapa pun yang mengukur kapasitas kalor argon padat dari dekat 0 K sampai 83,8 K harus memperoleh luas sekitar 39 J K⁻¹ mol⁻¹ di bawah grafik $C_{p,\text{m}}/T$.
:::

### Padatan yang lunak dan padatan yang kaku

Entropi timbal pada suhu kamar 64,8, tembaga 33,2, dan intan 2,4 J K⁻¹ mol⁻¹. Ketiganya padatan dengan satu jenis atom, dan ketiganya berangkat dari nol. Untuk memahami selisihnya, bandingkan kapan kapasitas kalor masing-masing mulai naik.

![Gambar 8.17 Kapasitas kalor dibagi suhu untuk tiga padatan menurut model Debye, dengan suhu Debye 105 K, 343 K, dan 2 230 K. Luas di bawah setiap kurva sampai 298 K adalah entropinya. Sampai 100 K timbal sudah mengumpulkan lebih dari separuh entropinya, sedangkan tembaga baru seperempatnya.](fig/kaku.png){width=80%}

Debye merangkum kekakuan sebuah padatan dengan satu angka, yaitu suhu yang sekarang disebut **suhu Debye**, $\theta_\text{D}$. Di atas suhu itu hampir semua getaran kisi sudah terbangkitkan dan kapasitas kalornya mendekati 3*R*. Jauh di bawahnya berlaku hukum *T*³. Atom yang berat dengan ikatan yang lunak bergetar lambat, sehingga $\theta_\text{D}$-nya rendah.

::: {.contoh}
**Contoh 8.41 · Entropi timbal dari satu angka**

Untuk suhu di atas $\theta_\text{D}$, model Debye memberi $S_\text{m} \approx 3R\left[\tfrac43 + \ln(T/\theta_\text{D})\right]$. Hitung entropi timbal pada 298 K dengan $\theta_\text{D} = 105$ K, lalu bandingkan dengan tabel, 64,8 J K⁻¹ mol⁻¹. Bolehkah rumus ini dipakai untuk intan?

**Perkiraan.** Suhu kamar hampir tiga kali suhu Debye timbal. Kapasitas kalornya sudah penuh, sekitar 25 J K⁻¹ mol⁻¹, dan entropinya mestinya beberapa puluh.

**Penyelesaian.**

$$
S_\text{m} \approx (24{,}94)\left[1{,}333 + \ln\frac{298{,}15}{105}\right] = (24{,}94)(2{,}377) = 59{,}3\ \text{J K}^{-1}\,\text{mol}^{-1} .
$$

Untuk intan, $T/\theta_\text{D} = 0{,}13$. Rumus itu memberi angka negatif dan tidak berlaku.

**Memahami hasil.** Hasilnya 8% di bawah tabel. Kristal nyata memuai ketika dipanaskan dan getarannya melunak, dua hal yang tidak ada di dalam model. Bila model Debye dihitung lengkap tanpa pendekatan suhu tinggi, tembaga memperoleh 30,6 dan intan 1,5 J K⁻¹ mol⁻¹. Angkanya tidak tepat, tetapi urutan dan besarnya sudah benar. Satu ukuran kekakuan cukup untuk menjelaskan mengapa entropi dua padatan dapat berbeda puluhan kali.
:::

### Ketika kedua cara tidak sepakat

Untuk karbon monoksida, hitungan dari tingkat energi memberi 197,7 J K⁻¹ mol⁻¹, sedangkan kalorimetri memberi angka yang lebih rendah sekitar 4,6 J K⁻¹ mol⁻¹. Selisih itu jauh di atas galat pengukuran. Ke mana perginya entropi tersebut?

Kalorimeter hanya mencatat entropi yang masuk sesudah pemanasan dimulai. Bila kristalnya sudah mempunyai entropi sejak 0 K, alat itu tidak akan tahu. Molekul CO memberi alasan untuk mencurigainya. Kedua ujungnya hampir sama besar dan dipolnya sangat kecil, sehingga di dalam kristal molekul dapat duduk sebagai CO atau OC dengan energi yang hampir sama. Ketika kristal mendingin, molekulnya terlanjur terkunci di arah yang acak sebelum sempat menata diri.

::: {.contoh}
**Contoh 8.42 · Menghitung molekul yang terbalik**

(a) Berapa entropi CO padat di 0 K bila setiap molekul mempunyai dua arah yang sama mungkin? (b) Untuk es, selisih kedua cara 3,4 J K⁻¹ mol⁻¹. Bila setiap molekul air secara efektif mempunyai *w* pilihan susunan, berapa *w*?

**Perkiraan.** Dua pilihan per molekul memberi *R* ln 2, sekitar 5,8 J K⁻¹ mol⁻¹. Selisih pada es lebih kecil, jadi *w* harus kurang dari 2.

**Penyelesaian.** (a) Untuk $N_\text{A}$ molekul, $W = 2^{N_\text{A}}$, sehingga $S_\text{m}(0) = k_\text{B}\ln 2^{N_\text{A}} = R\ln 2 = 5{,}76$ J K⁻¹ mol⁻¹.

(b) Dari $R\ln w = 3{,}4$ diperoleh $w = e^{3{,}4/8{,}314} = 1{,}51$.

**Memahami hasil.** Nilai terukur CO, 4,6, sedikit di bawah 5,76. Sebagian molekul rupanya sempat mengarah dengan teratur. Untuk es, angka 1,51 sangat dekat dengan 3/2. Linus Pauling memperoleh pecahan itu dengan menghitung cara menempatkan atom hidrogen di antara atom oksigen, dan kamu akan mengulangi perhitungannya di bagian soal. Selisih kecil pada data kalor ternyata dapat memberi tahu kita tentang letak atom hidrogen di dalam es.
:::

Entropi yang tertinggal di 0 K seperti ini disebut **entropi residu**. Ia tidak membatalkan hukum ketiga, karena hukum itu hanya berbicara tentang kristal sempurna dalam kesetimbangan. CO dan es terjebak dalam susunan acak sebelum mencapai keadaan itu.

Kalau begitu, bagaimana dengan isotop? Klorin padat berisi ³⁵Cl dan ³⁷Cl yang tersebar acak. Kristalnya tetap acak sampai 0 K, dan menurut (8.5) keacakan itu bernilai entropi.

::: {.contoh}
**Contoh 8.43 · Entropi yang sengaja tidak ditulis**

Klorin alami terdiri atas ³⁵Cl 75,76% dan ³⁷Cl 24,24%. (a) Hitung entropi pencampuran isotop per mol atom klorin. (b) Tabel entropi tidak menyertakan angka itu. Apakah entropi reaksi $\text{H}_2 + \text{Cl}_2 \rightarrow 2\,\text{HCl}$ menjadi salah?

**Perkiraan.** Kedua isotop cukup banyak, sehingga nilainya mendekati, tetapi tidak mencapai, 5,76 J K⁻¹ mol⁻¹.

**Penyelesaian.** (a) $-R\,[\,0{,}7576\ln 0{,}7576 + 0{,}2424\ln 0{,}2424\,] = 4{,}60$ J K⁻¹ per mol atom.

(b) Di kiri ada dua mol atom klorin, dan di kanan juga dua mol. Entropi isotopnya sama di kedua sisi dan saling menghapus. Entropi reaksinya tetap benar.

**Memahami hasil.** Nilai 4,60 J K⁻¹ mol⁻¹ sebesar entropi residu CO, jadi mengabaikannya tidak dapat dibenarkan dengan alasan kecil. Alasannya, reaksi kimia biasa tidak memilah isotop. Hal serupa berlaku bagi spin inti. Entropi di tabel karena itu disebut mutlak dalam arti praktis, yaitu dihitung dari kristal sempurna dengan mengesampingkan bagian yang tidak pernah berubah dalam reaksi.
:::

::: {.terapan}
**Kaca dan permen.** Kaca jendela, banyak plastik, dan permen keras adalah padatan **amorf**. Ketika cairannya didinginkan cukup cepat, molekulnya kehilangan kelincahan sebelum sempat menyusun kristal, sehingga susunan acak cairan ikut membeku. Padatan seperti ini mempunyai entropi residu. Permen yang disimpan lembap lama-kelamaan menjadi keruh dan berpasir karena gulanya akhirnya mengkristal. Air yang terserap memberi molekul gula kesempatan bergerak yang tadinya tidak ada.
:::

Ada satu pertanyaan yang lebih mengusik tentang kaca. Kapasitas kalor cairan lebih besar daripada kristalnya. Ketika cairan didinginkan di bawah titik lelehnya tanpa mengkristal, ia kehilangan entropi lebih cepat daripada kristal. Kalau pendinginan diteruskan cukup jauh, bukankah entropi cairan akan menyusul entropi kristal, bahkan menjadi lebih kecil?

::: {.contoh}
**Contoh 8.44 · Cairan yang mengejar kristalnya**

Suatu cairan meleleh pada 300 K dengan $\Delta_\text{fus}S = 60$ J K⁻¹ mol⁻¹. Kapasitas kalor cairannya 80 J K⁻¹ mol⁻¹ lebih besar daripada kristal, dan selisih itu dianggap tetap. Angka-angka ini dipilih untuk latihan. (a) Berapa selisih entropi cairan dan kristal pada 200 K? (b) Pada suhu berapa selisihnya habis? (c) Kenyataannya cairan membeku menjadi kaca pada 180 K. Berapa entropi residu kaca itu bila kapasitas kalor kaca sama dengan kristal?

**Perkiraan.** Setiap penurunan suhu mengurangi selisih entropi. Selisih awalnya 60 dan berkurang $80\ln(T_\text{f}/T)$, jadi habis ketika $\ln(T_\text{f}/T) = 0{,}75$.

**Penyelesaian.** (a) $60 - 80\ln(300/200) = 27{,}6$ J K⁻¹ mol⁻¹.

(b) $T = 300\,e^{-60/80} = 142$ K.

(c) Pada 180 K selisihnya $60 - 80\ln(300/180) = 19{,}1$ J K⁻¹ mol⁻¹. Di bawah suhu itu kaca dan kristal kehilangan entropi dengan laju yang sama, sehingga selisih itu terbawa sampai 0 K.

**Memahami hasil.** Di bawah 142 K cairan ini seharusnya lebih teratur daripada kristalnya, dan hal itu sulit diterima. Dalam kenyataan, keadaan itu tidak pernah dicapai. Cairan menjadi begitu kental sehingga molekulnya berhenti menata diri dan kaca terbentuk lebih dahulu. Walter Kauzmann menunjukkan keganjilan ini pada tahun 1948, dan sampai sekarang orang masih memperdebatkan apa yang akan terjadi seandainya kita dapat menunggu tanpa batas.
:::

![Gambar 8.18 Selisih entropi cairan dan kristal pada Contoh 8.44. Garis putus-putus adalah lintasan seandainya cairan tetap dapat menata diri. Garis mendatar adalah kaca, yang membawa selisihnya sampai 0 K.](fig/kejar.png){width=72%}

::: {.awas}
**Entropi molar unsur tidak nol pada 25 °C.** Entalpi pembentukan unsur memang ditetapkan nol, tetapi itu kesepakatan. Entropi unsur dihitung dari 0 K dan sudah bertambah selama pemanasan. Entropi grafit 5,74 dan entropi O₂ 205,2 J K⁻¹ mol⁻¹ harus ikut dimasukkan ketika menghitung entropi reaksi.
:::

::: {.dalam}
**Lebih dalam · Mengapa nol mutlak tidak tercapai**

Alat pendingin bekerja dengan membedakan dua keadaan zat yang entropinya berlainan pada suhu yang sama. Contohnya garam paramagnetik di dalam dan di luar medan magnet. Medan yang kuat menjajarkan magnet-magnet atomnya, sehingga entropinya turun dan kalor dibuang. Garam itu lalu diisolasi dan medannya dikurangi perlahan. Entropinya tetap, jadi suhunya harus turun.

Pada Gambar 8.19, setiap ruas tegak menyatakan pemagnetan pada suhu tetap dan setiap ruas mendatar menyatakan penghilangan medan pada entropi tetap. Menurut hukum ketiga, kedua kurva bertemu di titik yang sama di 0 K. Ruang di antara keduanya makin sempit, sehingga penurunan suhu pada setiap putaran makin kecil. Berapa pun banyaknya putaran yang dilakukan, masih selalu ada sisa. Seandainya kedua kurva berakhir di ketinggian yang berbeda di 0 K, satu langkah mendatar yang tepat akan mencapai nol mutlak.

William Giauque mengusulkan cara pendinginan ini setelah menemukan, dari data pengukuran orang lain, bahwa garam gadolinium masih menyimpan banyak entropi pada suhu helium cair. Sebelumnya orang mengira pada suhu serendah itu hampir tidak ada lagi entropi yang tersisa.
:::

![Gambar 8.19 Pendinginan berulang dengan medan magnet, digambar untuk model garam dengan dua kurva entropi. Ikuti anak tangga dari kanan ke kiri dan bandingkan lebar anak tangga yang berurutan. Sketsa dari model, tanpa data suatu garam tertentu.](fig/menuju-nol.png){width=76%}

::: {.contoh}
**Contoh 8.45 · Dari satu kelvin ke seperseratus kelvin**

Ion Gd³⁺ mempunyai delapan arah magnet yang mungkin. (a) Berapa entropi magnetik terbesar per mol ion? (b) Untuk ion yang tidak saling memengaruhi, entropi magnetiknya hanya bergantung pada perbandingan medan terhadap suhu, *B*/*T*. Garam dijajarkan pada 1,0 K dalam medan 2,0 T, lalu medannya diturunkan secara reversibel dan adiabatik. Berapa suhunya ketika medan tinggal 0,020 T? (c) Mengapa medan tidak diturunkan saja sampai nol supaya suhunya nol?

**Perkiraan.** Entropi tetap berarti *B*/*T* tetap. Medan turun seratus kali, jadi suhunya juga turun seratus kali.

**Penyelesaian.** (a) $S_\text{m} = R\ln 8 = 17{,}3$ J K⁻¹ mol⁻¹.

(b) $T_2 = T_1B_2/B_1 = (1{,}0\ \text{K})(0{,}020/2{,}0) = 0{,}010$ K.

(c) Setiap ion adalah magnet, jadi ia merasakan medan dari tetangganya walaupun medan luar sudah dimatikan. Medan sisa itu tidak dapat dihilangkan, dan suhunya berhenti turun di dekat situ.

**Memahami hasil.** Entropi 17,3 J K⁻¹ mol⁻¹ sangat besar untuk zat pada 1 K. Pada suhu itu getaran kisinya menyimpan jauh lebih sedikit, sehingga magnet ion dapat menyerap hampir semua energi kisi dan mendinginkan seluruh kristal. Medan sisa di (c) adalah wujud nyata dari kedua kurva yang bertemu pada Gambar 8.19. Interaksi antarion akhirnya menata magnet-magnet itu dengan sendirinya, dan entropinya lenyap sebelum medan luar sempat dipakai.
:::

::: {.kuis}
**Kuis cepat 8.6** Entropi molar standar intan 2,4 dan grafit 5,7 J K⁻¹ mol⁻¹. Keduanya karbon dan keduanya mulai dari nol di 0 K. Apa yang harus berbeda pada grafik $C_{p,\text{m}}/T$ mereka? Hubungkan jawabanmu dengan kekakuan ikatannya.
:::
