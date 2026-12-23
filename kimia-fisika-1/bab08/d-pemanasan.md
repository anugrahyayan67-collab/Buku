## 8.4 Pemanasan dengan kapasitas kalor berubah

Sebuah pemanas listrik kecil ditanam di dalam balok padat. Setiap kali tombol ditekan, pemanas memberi tepat 100 J. Kita menekannya sekali ketika balok bersuhu sekitar 50 K, dan sekali lagi ketika suhunya sekitar 300 K. Meteran listrik mencatat angka yang sama. Apakah entropi balok bertambah sama banyak?

Misalkan kapasitas kalor balok 20 J K⁻¹ pada kedua keadaan itu. Suhunya naik 5 K setiap kali. Pada percobaan pertama entropinya bertambah $20\ln(55/50) = 1{,}91$ J K⁻¹. Pada percobaan kedua hanya $20\ln(305/300) = 0{,}33$ J K⁻¹. Energi yang sama memberi hampir enam kali lebih banyak entropi ketika zatnya dingin. Pada suhu rendah, energi yang sudah tersimpan masih sedikit, sehingga tambahan 100 J memperbanyak cara pembagian energi dengan sangat berarti.

Untuk perubahan suhu yang lebar, kapasitas kalor sendiri ikut berubah. Kita tidak dapat lagi menarik $C_p$ keluar dari integral. Jumlahkan sumbangan setiap selang sempit, $C_p\,dT/T$, dari suhu awal sampai suhu akhir.

$$
\Delta S = \int_{T_1}^{T_2}\frac{C_p(T)}{T}\,dT . \qquad \text{(8.6)}
$$

Rumus ini berlaku pada tekanan tetap selama zat tetap berada dalam satu fase. Bila $C_{p,\text{m}}$ dinyatakan dengan $a + bT + c/T^2$, seperti pada banyak tabel (6.2), setiap suku dapat dijumlahkan sendiri.

$$
\Delta S_\text{m} = a\ln\frac{T_2}{T_1} + b(T_2 - T_1) - \frac c2\left(\frac{1}{T_2^2} - \frac{1}{T_1^2}\right) . \qquad \text{(8.7)}
$$

::: {.contoh}
**Contoh 8.12 · CO₂ di dalam tungku**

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

### Membaca entropi sebagai luas

Persamaan (8.6) dapat dibaca dari grafik. Bila $C_p/T$ digambar terhadap *T*, setiap pita sempit di bawah kurva mempunyai tinggi $C_p/T$ dan lebar $dT$. Luas pita itu $C_p\,dT/T$, yaitu tambahan entropinya. Luas seluruhnya dari $T_1$ sampai $T_2$ adalah Δ*S*.

Biasakan memeriksa satuan luasnya. Pada panel kiri Gambar 8.6, tinggi kurva dinyatakan dalam J K⁻¹ mol⁻¹ dan lebarnya dalam K, sehingga luasnya J mol⁻¹. Itulah kalor yang masuk, atau perubahan entalpi. Pada panel kanan tingginya J K⁻² mol⁻¹ dan luasnya J K⁻¹ mol⁻¹, yaitu entropi. Datanya sama persis. Pembagian dengan suhu mengubah pertanyaan yang dijawab oleh luas itu.

![Gambar 8.6 Pemanasan CO₂ dari 298 ke 1 000 K. Luas di kiri menyatakan perubahan entalpi dan luas di kanan perubahan entropi. Garis putus-putus memakai kapasitas kalor suhu kamar untuk seluruh rentang. Daerah gelap adalah bagian yang hilang bila anggapan itu dipakai.](fig/dua-luas.png){width=100%}

Bandingkan juga letak daerah gelap di kedua panel. Di kiri, selisihnya makin tebal ke arah suhu tinggi. Di kanan, daerah suhu tinggi menjadi tipis karena dibagi suhu yang besar. Akibatnya, untuk pemanasan yang sama, galat relatif anggapan kapasitas kalor tetap tidak sama besar bagi entalpi dan entropi. Dari angka Contoh 8.12, entalpinya terlalu rendah 21% dan entropinya terlalu rendah 19%.

::: {.contoh}
**Contoh 8.13 · Entropi belerang dari enam pengukuran**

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

::: {.kuis}
**Kuis cepat 8.4** Suatu zat mempunyai kapasitas kalor yang hampir tetap. Bandingkan kenaikan entropinya pada pemanasan dari 100 ke 200 K dan dari 200 ke 300 K. Mana yang lebih besar, dan mengapa selisih suhu yang sama tidak memberi hasil yang sama?
:::
