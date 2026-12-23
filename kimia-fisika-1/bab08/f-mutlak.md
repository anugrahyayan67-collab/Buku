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
**Contoh 8.20 · Menutup sepuluh kelvin terakhir**

Pengukuran pada suatu padatan bukan logam hanya sampai 10 K. Di sana kapasitas kalornya 0,43 J K⁻¹ mol⁻¹. Taksir entropi yang diperoleh zat itu dari 0 sampai 10 K. Bila taksiran ini meleset 20%, seberapa besar pengaruhnya pada entropi total sekitar 47 J K⁻¹ mol⁻¹?

**Perkiraan.** Kapasitas kalornya kecil, jadi entropinya pun kecil, kurang dari 0,43 J K⁻¹ mol⁻¹.

**Penyelesaian.** Hukum *T*³ memberi $0{,}43/3 = 0{,}14$ J K⁻¹ mol⁻¹. Dua puluh persennya sekitar 0,03 J K⁻¹ mol⁻¹, atau 0,06% dari entropi total.

**Memahami hasil.** Daerah yang paling sulit diukur ternyata menyumbang paling sedikit. Syaratnya, pengukuran harus sudah sampai ke daerah hukum *T*³. Bila data berhenti di 50 K dan kapasitas kalornya masih 14 J K⁻¹ mol⁻¹, membagi tiga tidak lagi dapat dipercaya dan galatnya bisa mencapai beberapa J K⁻¹ mol⁻¹.
:::

Logam mempunyai tambahan kecil. Elektronnya yang bebas bergerak menyimpan energi dengan kapasitas kalor $\gamma T$, sehingga di dekat nol mutlak $C_{p,\text{m}} \approx \gamma T + aT^3$. Dengan cara yang sama entropinya $\gamma T + aT^3/3$. Pada tembaga 4 K kedua suku kapasitas kalor itu hampir sama besar.

### Dari mana nolnya?

Sekarang tentang $S_\text{m}(0)$. Belerang memberi kita cara mengujinya, karena ia mempunyai dua bentuk kristal. Bentuk monoklin seharusnya berubah menjadi rombik di bawah 368,3 K, tetapi perubahannya lambat. Bila didinginkan cepat, bentuk monoklin dapat bertahan sampai suhu sangat rendah, sehingga kapasitas kalor kedua bentuk dapat diukur sendiri-sendiri.

::: {.contoh}
**Contoh 8.21 · Dua kristal yang dibandingkan di nol mutlak**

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
**Contoh 8.22 · Tiga pulsa di dekat nol mutlak**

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
**Contoh 8.23 · Asal angka 192 J K⁻¹ mol⁻¹**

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

![Gambar 8.10 Tangga entropi nitrogen dari 0 K sampai gas pada 298 K menurut data Contoh 8.23. Batang gelap menandai transisi fase dan batang terang menandai pemanasan. Setiap batang mulai dari ketinggian batang sebelumnya.](fig/tangga-nitrogen.png){width=98%}

::: {.contoh}
**Contoh 8.24 · Kembali ke angka argon**

Entropi molar standar argon 154,85 J K⁻¹ mol⁻¹. Persamaan acuan memberi 26,16 untuk gas dari titik didih 87,30 K sampai 298,15 K, 73,73 untuk penguapan, dan 1,82 untuk cairan dari 83,81 sampai 87,30 K, semuanya dalam J K⁻¹ mol⁻¹. Entalpi peleburannya 1 188 J mol⁻¹. Berapa entropi argon padat tepat di titik lelehnya?

**Perkiraan.** Penguapan dan gas bersama-sama sudah sekitar 100. Sisanya sekitar 55, dan peleburan mengambil belasan. Padatannya sekitar 40 J K⁻¹ mol⁻¹.

**Penyelesaian.** Peleburan memberi $1\,188/83{,}81 = 14{,}18$ J K⁻¹ mol⁻¹. Kurangkan semua yang diperoleh sesudah padatan.

$$
S_\text{m}(\text{padat}, 83{,}81\ \text{K}) = 154{,}85 - 26{,}16 - 73{,}73 - 1{,}82 - 14{,}18 = 38{,}96\ \text{J K}^{-1}\,\text{mol}^{-1} .
$$

**Memahami hasil.** Angka 154,8 di tabel kini mempunyai riwayat. Seperempatnya diperoleh argon selagi masih padat, hampir separuhnya ketika mendidih, dan sisanya di antara keduanya. Kita juga dapat memakai hasil ini sebagai ramalan. Siapa pun yang mengukur kapasitas kalor argon padat dari dekat 0 K sampai 83,8 K harus memperoleh luas sekitar 39 J K⁻¹ mol⁻¹ di bawah grafik $C_{p,\text{m}}/T$.
:::

### Ketika kedua cara tidak sepakat

Untuk karbon monoksida, hitungan dari tingkat energi memberi 197,7 J K⁻¹ mol⁻¹, sedangkan kalorimetri memberi angka yang lebih rendah sekitar 4,6 J K⁻¹ mol⁻¹. Selisih itu jauh di atas galat pengukuran. Ke mana perginya entropi tersebut?

Kalorimeter hanya mencatat entropi yang masuk sesudah pemanasan dimulai. Bila kristalnya sudah mempunyai entropi sejak 0 K, alat itu tidak akan tahu. Molekul CO memberi alasan untuk mencurigainya. Kedua ujungnya hampir sama besar dan dipolnya sangat kecil, sehingga di dalam kristal molekul dapat duduk sebagai CO atau OC dengan energi yang hampir sama. Ketika kristal mendingin, molekulnya terlanjur terkunci di arah yang acak sebelum sempat menata diri.

::: {.contoh}
**Contoh 8.25 · Menghitung molekul yang terbalik**

(a) Berapa entropi CO padat di 0 K bila setiap molekul mempunyai dua arah yang sama mungkin? (b) Untuk es, selisih kedua cara 3,4 J K⁻¹ mol⁻¹. Bila setiap molekul air secara efektif mempunyai *w* pilihan susunan, berapa *w*?

**Perkiraan.** Dua pilihan per molekul memberi *R* ln 2, sekitar 5,8 J K⁻¹ mol⁻¹. Selisih pada es lebih kecil, jadi *w* harus kurang dari 2.

**Penyelesaian.** (a) Untuk $N_\text{A}$ molekul, $W = 2^{N_\text{A}}$, sehingga $S_\text{m}(0) = k_\text{B}\ln 2^{N_\text{A}} = R\ln 2 = 5{,}76$ J K⁻¹ mol⁻¹.

(b) Dari $R\ln w = 3{,}4$ diperoleh $w = e^{3{,}4/8{,}314} = 1{,}51$.

**Memahami hasil.** Nilai terukur CO, 4,6, sedikit di bawah 5,76. Sebagian molekul rupanya sempat mengarah dengan teratur. Untuk es, angka 1,51 sangat dekat dengan 3/2. Linus Pauling memperoleh pecahan itu dengan menghitung cara menempatkan atom hidrogen di antara atom oksigen, dan kamu akan mengulangi perhitungannya di bagian soal. Selisih kecil pada data kalor ternyata dapat memberi tahu kita tentang letak atom hidrogen di dalam es.
:::

Entropi yang tertinggal di 0 K seperti ini disebut **entropi residu**. Ia tidak membatalkan hukum ketiga, karena hukum itu hanya berbicara tentang kristal sempurna dalam kesetimbangan. CO dan es terjebak dalam susunan acak sebelum mencapai keadaan itu.

::: {.terapan}
**Kaca dan permen.** Kaca jendela, banyak plastik, dan permen keras adalah padatan **amorf**. Ketika cairannya didinginkan cukup cepat, molekulnya kehilangan kelincahan sebelum sempat menyusun kristal, sehingga susunan acak cairan ikut membeku. Padatan seperti ini mempunyai entropi residu. Permen yang disimpan lembap lama-kelamaan menjadi keruh dan berpasir karena gulanya akhirnya mengkristal. Air yang terserap memberi molekul gula kesempatan bergerak yang tadinya tidak ada.
:::

::: {.awas}
**Entropi molar unsur tidak nol pada 25 °C.** Entalpi pembentukan unsur memang ditetapkan nol, tetapi itu kesepakatan. Entropi unsur dihitung dari 0 K dan sudah bertambah selama pemanasan. Entropi grafit 5,74 dan entropi O₂ 205,2 J K⁻¹ mol⁻¹ harus ikut dimasukkan ketika menghitung entropi reaksi.
:::

::: {.dalam}
**Lebih dalam · Mengapa nol mutlak tidak tercapai**

Alat pendingin bekerja dengan membedakan dua keadaan zat yang entropinya berlainan pada suhu yang sama. Contohnya garam paramagnetik di dalam dan di luar medan magnet. Medan yang kuat menjajarkan magnet-magnet atomnya, sehingga entropinya turun dan kalor dibuang. Garam itu lalu diisolasi dan medannya dikurangi perlahan. Entropinya tetap, jadi suhunya harus turun.

Pada Gambar 8.11, setiap ruas tegak menyatakan pemagnetan pada suhu tetap dan setiap ruas mendatar menyatakan penghilangan medan pada entropi tetap. Menurut hukum ketiga, kedua kurva bertemu di titik yang sama di 0 K. Ruang di antara keduanya makin sempit, sehingga penurunan suhu pada setiap putaran makin kecil. Berapa pun banyaknya putaran yang dilakukan, masih selalu ada sisa. Seandainya kedua kurva berakhir di ketinggian yang berbeda di 0 K, satu langkah mendatar yang tepat akan mencapai nol mutlak.

William Giauque mengusulkan cara pendinginan ini setelah menemukan, dari data pengukuran orang lain, bahwa garam gadolinium masih menyimpan banyak entropi pada suhu helium cair. Sebelumnya orang mengira pada suhu serendah itu hampir tidak ada lagi entropi yang tersisa.
:::

![Gambar 8.11 Pendinginan berulang dengan medan magnet, digambar untuk model garam dengan dua kurva entropi. Ikuti anak tangga dari kanan ke kiri dan bandingkan lebar anak tangga yang berurutan. Sketsa dari model, tanpa data suatu garam tertentu.](fig/menuju-nol.png){width=76%}

::: {.kuis}
**Kuis cepat 8.6** Entropi molar standar intan 2,4 dan grafit 5,7 J K⁻¹ mol⁻¹. Keduanya karbon dan keduanya mulai dari nol di 0 K. Apa yang harus berbeda pada grafik $C_{p,\text{m}}/T$ mereka? Hubungkan jawabanmu dengan kekakuan ikatannya.
:::
