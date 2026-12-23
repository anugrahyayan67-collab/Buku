## 8.4 Pemanasan dengan kapasitas kalor berubah

Sebuah pemanas listrik kecil ditanam di dalam balok padat. Setiap kali tombol ditekan, pemanas memberi tepat 100 J. Kita menekannya sekali ketika balok bersuhu sekitar 50 K, dan sekali lagi ketika suhunya sekitar 300 K. Meteran listrik mencatat angka yang sama. Apakah entropi balok bertambah sama banyak?

Misalkan kapasitas kalor balok 20 J K⁻¹ pada kedua keadaan itu. Suhunya naik 5 K setiap kali. Pada percobaan pertama entropinya bertambah $20\ln(55/50) = 1{,}91$ J K⁻¹. Pada percobaan kedua hanya $20\ln(305/300) = 0{,}33$ J K⁻¹. Energi yang sama memberi hampir enam kali lebih banyak entropi ketika zatnya dingin. Pada suhu rendah, energi yang sudah tersimpan masih sedikit, sehingga tambahan 100 J memperbanyak cara pembagian energi dengan sangat berarti.

::: {.contoh}
**Contoh 8.19 · Menekan tombol berulang kali**

Balok dengan kapasitas kalor tetap 20 J K⁻¹ mula-mula bersuhu 50 K. Setiap tekanan tombol memberi 100 J. (a) Berapa kenaikan entropi pada tekanan pertama, kesepuluh, dan kelima puluh? (b) Bandingkan kenaikan total pada sepuluh tekanan pertama, sepuluh berikutnya, dan sepuluh sesudah itu.

**Perkiraan.** Suhu naik 5 K setiap kali. Sepuluh tekanan pertama membawa balok dari 50 ke 100 K, yang berarti suhu mutlaknya berlipat dua. Sepuluh berikutnya hanya menaikkannya satu setengah kali.

**Penyelesaian.** (a) Tekanan pertama membawa balok dari 50 ke 55 K, yang kesepuluh dari 95 ke 100 K, dan yang kelima puluh dari 295 ke 300 K. Dengan $20\ln(T_2/T_1)$ hasilnya 1,91, 1,03, dan 0,34 J K⁻¹.

(b) Untuk 50 → 100 → 150 → 200 K, kenaikannya $20\ln 2 = 13{,}9$, $20\ln 1{,}5 = 8{,}1$, dan $20\ln\tfrac43 = 5{,}8$ J K⁻¹.

**Memahami hasil.** Energi yang masuk pada ketiga kelompok itu sama, 1 000 J. Tidak ada tekanan yang memberi nol, betapa pun panasnya balok, tetapi setiap tekanan memberi lebih sedikit daripada sebelumnya. Pola inilah yang membuat kalor mengalir dari benda panas ke benda dingin. Memindahkan 100 J dari balok 300 K ke balok 50 K menurunkan entropi yang satu sekitar 0,34 dan menaikkan entropi yang lain 1,91 J K⁻¹.
:::

Untuk perubahan suhu yang lebar, kapasitas kalor sendiri ikut berubah. Kita tidak dapat lagi menarik $C_p$ keluar dari integral. Jumlahkan sumbangan setiap selang sempit, $C_p\,dT/T$, dari suhu awal sampai suhu akhir.

$$
\Delta S = \int_{T_1}^{T_2}\frac{C_p(T)}{T}\,dT . \qquad \text{(8.6)}
$$

Rumus ini berlaku pada tekanan tetap selama zat tetap berada dalam satu fase. Bila $C_{p,\text{m}}$ dinyatakan dengan $a + bT + c/T^2$, seperti pada banyak tabel (6.2), setiap suku dapat dijumlahkan sendiri.

$$
\Delta S_\text{m} = a\ln\frac{T_2}{T_1} + b(T_2 - T_1) - \frac c2\left(\frac{1}{T_2^2} - \frac{1}{T_1^2}\right) . \qquad \text{(8.7)}
$$

::: {.contoh}
**Contoh 8.20 · CO₂ di dalam tungku**

Untuk CO₂ gas, $C_{p,\text{m}} = 44{,}22 + 8{,}79\times10^{-3}\,T - 8{,}62\times10^5/T^2$ dalam J K⁻¹ mol⁻¹ dengan *T* dalam kelvin. Hitung $\Delta S_\text{m}$ dari 298,15 ke 1 000 K pada 1 bar. Bandingkan dengan hasil yang memakai $C_{p,\text{m}}$ tetap 37,11 J K⁻¹ mol⁻¹ dan dengan tabel JANAF, 55,50 J K⁻¹ mol⁻¹.

**Perkiraan.** Rumus itu memberi 37,1 pada 298 K dan 52,1 J K⁻¹ mol⁻¹ pada 1 000 K. Memakai nilai suhu kamar untuk seluruh rentang pasti menghasilkan angka yang terlalu kecil.

**Penyelesaian.** Dari (8.7),

$$
\begin{aligned}
\Delta S_\text{m} &= 44{,}22\ln\frac{1000}{298{,}15} + (8{,}79\times10^{-3})(701{,}85) + \frac{8{,}62\times10^5}{2}\left(\frac{1}{1000^2} - \frac{1}{298{,}15^2}\right) \\
&= 53{,}51 + 6{,}17 - 4{,}42 = 55{,}27\ \text{J K}^{-1}\,\text{mol}^{-1} .
\end{aligned}
$$

Dengan kapasitas kalor tetap hasilnya $37{,}11\ln(1000/298{,}15) = 44{,}91$ J K⁻¹ mol⁻¹.

**Memahami hasil.** Terhadap tabel JANAF, rumus tiga suku meleset 0,4% dan kapasitas kalor tetap meleset 19%. Pada suhu kamar sebagian getaran molekul CO₂ hampir tidak menyimpan energi (5.9). Ketika suhu naik, getaran itu makin berperan, sehingga setiap kelvin memerlukan lebih banyak energi.
:::

Tidak setiap hitungan memerlukan rumus tiga suku. Untuk selang yang sempit, seluruh kalor boleh dianggap masuk pada suhu tengahnya. Seberapa sempit yang masih aman?

::: {.contoh}
**Contoh 8.21 · Taksiran cepat dengan suhu tengah**

Perubahan entalpi molar CO₂ menurut rumus tadi 2,01 kJ dari 298,15 ke 350 K, 8,47 kJ dari 298,15 ke 500 K, dan 33,0 kJ dari 298,15 ke 1 000 K. Taksir setiap Δ*S* dengan membagi Δ*H* dengan suhu tengah, lalu bandingkan dengan hasil persamaan (8.7).

**Perkiraan.** Pada selang lebar, kalor yang masuk selagi gas masih dingin lebih berharga daripada rata-ratanya. Taksiran ini akan terlalu rendah, dan makin parah untuk selang yang makin lebar.

**Penyelesaian.**

| Selang (K) | Suhu tengah (K) | Δ*H*/*T* tengah | Persamaan (8.7) | Galat |
|---|---:|---:|---:|---:|
| 298–350 | 324,1 | 6,21 | 6,22 | −0,1% |
| 298–500 | 399,1 | 21,2 | 21,5 | −1,4% |
| 298–1 000 | 649,1 | 50,9 | 55,3 | −8,0% |

**Memahami hasil.** Untuk rentang 50 K di atas suhu kamar, galatnya lebih kecil daripada ketelitian kebanyakan data. Cara ini praktis untuk memeriksa hasil hitungan panjang dalam beberapa detik. Kalau jawabanmu berselisih puluhan persen dari Δ*H* dibagi suhu tengah, kemungkinan besar ada satuan atau tanda yang tertukar.
:::

Hitungan entropi gas CO₂ itu belum menyebut dari mana kalornya datang. Bila gas dimasukkan begitu saja ke tungku yang bersuhu 1 000 K, setiap joule diberikan pada 1 000 K walaupun gasnya masih 298 K.

::: {.contoh}
**Contoh 8.22 · Memanaskan dengan satu tungku atau dua**

Satu mol CO₂ 298,15 K dipanaskan sampai 1 000 K pada 1 bar. Bandingkan entropi total bila (a) gas langsung dimasukkan ke tungku 1 000 K, (b) gas lebih dahulu dipanaskan sampai 650 K di tungku 650 K, baru dipindahkan. Kalor yang diperlukan 15,46 kJ sampai 650 K dan 17,55 kJ dari 650 ke 1 000 K.

**Perkiraan.** Entropi gas naik 55,3 J K⁻¹ pada kedua cara. Tungku yang lebih dingin kehilangan entropi lebih banyak untuk kalor yang sama, sehingga cara (b) menghasilkan total yang lebih kecil.

**Penyelesaian.** (a) Tungku memberi 33,01 kJ pada 1 000 K dan entropinya turun 33,0 J K⁻¹. Totalnya $55{,}3 - 33{,}0 = +22{,}3$ J K⁻¹.

(b) Tungku pertama turun $15\,460/650 = 23{,}8$ dan tungku kedua $17\,551/1\,000 = 17{,}6$ J K⁻¹. Totalnya $55{,}3 - 41{,}3 = +13{,}9$ J K⁻¹.

**Memahami hasil.** Gas yang dihasilkan sama persis, dan kalor yang dipakai pun sama. Yang berbeda adalah suhu tempat kalor itu diambil. Hampir separuh kalor pada cara (b) datang dari tungku yang lebih dingin, dan kalor bersuhu rendah lebih mudah diperoleh, misalnya dari gas buang. Penukar kalor yang baik meneruskan gagasan ini sampai selisih suhunya kecil di sepanjang alat.
:::

### Membaca entropi sebagai luas

Persamaan (8.6) dapat dibaca dari grafik. Bila $C_p/T$ digambar terhadap *T*, setiap pita sempit di bawah kurva mempunyai tinggi $C_p/T$ dan lebar $dT$. Luas pita itu $C_p\,dT/T$, yaitu tambahan entropinya. Luas seluruhnya dari $T_1$ sampai $T_2$ adalah Δ*S*.

Biasakan memeriksa satuan luasnya. Pada panel kiri Gambar 8.9, tinggi kurva dinyatakan dalam J K⁻¹ mol⁻¹ dan lebarnya dalam K, sehingga luasnya J mol⁻¹. Itulah kalor yang masuk, atau perubahan entalpi. Pada panel kanan tingginya J K⁻² mol⁻¹ dan luasnya J K⁻¹ mol⁻¹, yaitu entropi. Datanya sama persis. Pembagian dengan suhu mengubah pertanyaan yang dijawab oleh luas itu.

![Gambar 8.9 Pemanasan CO₂ dari 298 ke 1 000 K. Luas di kiri menyatakan perubahan entalpi dan luas di kanan perubahan entropi. Garis putus-putus memakai kapasitas kalor suhu kamar untuk seluruh rentang. Daerah gelap adalah bagian yang hilang bila anggapan itu dipakai.](fig/dua-luas.png){width=100%}

Bandingkan juga letak daerah gelap di kedua panel. Di kiri, selisihnya makin tebal ke arah suhu tinggi. Di kanan, daerah suhu tinggi menjadi tipis karena dibagi suhu yang besar. Akibatnya, untuk pemanasan yang sama, galat relatif anggapan kapasitas kalor tetap tidak sama besar bagi entalpi dan entropi. Dari angka Contoh 8.20, entalpinya terlalu rendah 21% dan entropinya terlalu rendah 19%.

::: {.contoh}
**Contoh 8.23 · Entropi belerang dari enam pengukuran**

Kapasitas kalor belerang rombik menurut tabel JANAF tercantum di bawah. Hitung perubahan entropi molarnya dari 100 sampai 368,3 K dengan aturan trapesium. Nilai JANAF yang memakai data jauh lebih rapat adalah 24,49 J K⁻¹ mol⁻¹.

| *T* (K) | 100 | 200 | 250 | 298,15 | 350 | 368,3 |
|---|---:|---:|---:|---:|---:|---:|
| $C_{p,\text{m}}$ (J K⁻¹ mol⁻¹) | 12,77 | 19,37 | 21,30 | 22,70 | 23,87 | 24,25 |
| $C_{p,\text{m}}/T$ (J K⁻² mol⁻¹) | 0,1277 | 0,0968 | 0,0852 | 0,0761 | 0,0682 | 0,0658 |

**Perkiraan.** Kapasitas kalornya sekitar 19 di tengah rentang dan $\ln 3{,}683 = 1{,}30$. Hasil kalinya sekitar 25 J K⁻¹ mol⁻¹.

**Rencana.** Luas setiap trapesium adalah lebar selang dikalikan tinggi rata-rata kedua ujungnya. Tinggi yang dipakai $C_{p,\text{m}}/T$, jadi baris ketiga harus dihitung dahulu.

**Penyelesaian.** Selang pertama memberi $(100)(0{,}1277 + 0{,}0968)/2 = 11{,}23$ J K⁻¹ mol⁻¹. Empat selang berikutnya memberi 4,55, 3,88, 3,74, dan 1,23. Jumlahnya **24,63 J K⁻¹ mol⁻¹**.

**Memahami hasil.** Hasil ini 0,6% di atas nilai JANAF. Sebagian besar selisihnya berasal dari selang pertama yang lebarnya 100 K. Di sana kurva $C_{p,\text{m}}/T$ terletak di bawah garis lurus yang menghubungkan kedua titiknya. Bila hanya boleh menambah satu pengukuran, tempat terbaiknya di sekitar 150 K. Memakai satu nilai $C_{p,\text{m}}$ suhu kamar untuk seluruh rentang akan memberi 29,6 J K⁻¹ mol⁻¹, terlalu tinggi 21%.
:::

::: {.otak}
**Otak-atik · Mengganti sumbu mendatar**

Karena $dT/T = d(\ln T)$, persamaan (8.6) dapat ditulis $\Delta S = \int C_p\,d(\ln T)$. Gambarkan data belerang tadi dengan $C_{p,\text{m}}$ pada sumbu tegak dan $\ln T$ pada sumbu mendatar. Apakah luasnya berubah?

Luas sebenarnya tetap, karena yang dihitung masih besaran yang sama. Yang berubah adalah bentuk kurvanya. Pada sumbu ini kelima trapesium memberi 11,14, 4,54, 3,87, 3,73, dan 1,23, berjumlah 24,51 J K⁻¹ mol⁻¹. Selisihnya terhadap JANAF tinggal kurang dari 0,1%. Kurva $C_{p,\text{m}}$ terhadap ln *T* lebih mendekati lurus, sehingga garis penghubung antartitik lebih setia mengikutinya. Memilih sumbu yang tepat kadang lebih berguna daripada menambah pengukuran.
:::

### Ketika kapasitas kalor mempunyai puncak

Kapasitas kalor kebanyakan padatan naik halus dari nol. Garam yang mengandung ion magnetik menunjukkan sesuatu yang lain. Di atas kenaikan halus itu, pada suhu beberapa kelvin, muncul bukit kecil. Di bawah bukit tidak ada peleburan atau perubahan kristal. Apa yang sedang terjadi, dan berapa banyak entropi yang disembunyikan bukit itu?

Bayangkan setiap ion sebagai magnet kecil yang mempunyai dua arah dengan energi sedikit berbeda. Pada suhu yang sangat rendah semua ion berada di arah berenergi rendah dan susunannya hanya satu. Pada suhu tinggi kedua arah sama-sama terisi, sehingga setiap ion mempunyai dua pilihan. Di antara kedua keadaan itu, ion harus menyerap energi untuk pindah arah. Penyerapan itulah yang tampak sebagai bukit.

::: {.contoh}
**Contoh 8.24 · Luas sebuah bukit kecil**

Bagian magnetik kapasitas kalor suatu garam, setelah sumbangan kisinya dikurangkan, tercantum di bawah. Angkanya dihitung dari model dua arah dengan selisih energi yang setara dengan 10 K. (a) Hitung luas di bawah $C_\text{m}/T$ dari 1 sampai 40 K dengan aturan trapesium. (b) Di atas 40 K, $C_\text{m}$ berkurang sebanding dengan $1/T^2$. Berapa sisa luasnya? (c) Bandingkan jumlahnya dengan *R* ln 2.

| *T* (K) | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 15 | 20 | 30 | 40 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| $C_\text{m}$ | 0,04 | 1,38 | 3,07 | 3,64 | 3,49 | 3,09 | 2,25 | 1,63 | 0,83 | 0,49 | 0,22 | 0,13 |
| $C_\text{m}/T$ | 0,04 | 0,69 | 1,02 | 0,91 | 0,70 | 0,51 | 0,28 | 0,16 | 0,055 | 0,024 | 0,007 | 0,003 |

Kapasitas kalor dalam J K⁻¹ mol⁻¹ dan perbandingannya dalam J K⁻² mol⁻¹.

**Perkiraan.** Dua pilihan per ion berarti $R\ln 2 = 5{,}76$ J K⁻¹ mol⁻¹. Bila gambaran magnet dua arah benar, seluruh luasnya harus sebesar itu.

**Penyelesaian.** (a) Kesebelas trapesium berjumlah 5,80 J K⁻¹ mol⁻¹.

(b) Tulis $C_\text{m} = A/T^2$. Luas $A/T^3$ dari 40 K sampai tak hingga adalah $A/(2\cdot40^2) = C_\text{m}(40)/2 = 0{,}06$ J K⁻¹ mol⁻¹.

(c) Jumlahnya 5,86 J K⁻¹ mol⁻¹, hanya 1,7% di atas *R* ln 2.

**Memahami hasil.** Tinggi dan letak bukit bergantung pada selisih energi kedua arah. Luasnya tidak. Selisih energi 10 K atau 1 K memberi luas yang sama, karena yang dihitung hanyalah banyaknya pilihan di kedua ujung. Percobaan ini dapat dibalik. Orang mengukur luas sebuah bukit, lalu dari situ menyimpulkan berapa keadaan yang dimiliki setiap ion.
:::

![Gambar 8.10 Kapasitas kalor magnet dua arah pada Contoh 8.24. Di kiri kapasitas kalornya, di kanan setelah dibagi suhu. Luas daerah berwarna di kanan sama dengan R ln 2, berapa pun selisih energi kedua arahnya.](fig/puncak.png){width=98%}

::: {.kuis}
**Kuis cepat 8.4** Suatu zat mempunyai kapasitas kalor yang hampir tetap. Bandingkan kenaikan entropinya pada pemanasan dari 100 ke 200 K dan dari 200 ke 300 K. Mana yang lebih besar, dan mengapa selisih suhu yang sama tidak memberi hasil yang sama?
:::
