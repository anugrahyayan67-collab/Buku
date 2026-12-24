## 6.7 Kirchhoff

Tabel 6.1 berlaku pada 298,15 K, sedangkan pabrik amonia bekerja di sekitar 723 K. Berapa kalor yang harus dibuang dari reaktor setiap mol reaksi? Mengulang semua pengukuran pada suhu tinggi akan mahal, dan untungnya tidak perlu.

Bayangkan pereaksi yang sudah panas didinginkan sampai 298 K, dibiarkan bereaksi di sana, lalu hasilnya dipanaskan kembali. Jalan memutar ini berangkat dan berakhir di tempat yang sama dengan reaksi langsung pada suhu tinggi (Gambar 6.12). Mendinginkan pereaksi melepas kalor sesuai kapasitas kalornya, dan memanaskan hasil menyerap kalor sesuai kapasitas kalornya sendiri. Selisih keduanya itulah yang mengubah entalpi reaksi.

![Gambar 6.12 Jalan langsung pada suhu $T_2$ (atas) dan jalan memutar lewat $T_1$. Jumlah ketiga langkah bawah sama dengan langkah atas.](fig/siklus.png){width=76%}

::: {.inti}
$$
\Delta_\text{r}H^\circ(T_2) = \Delta_\text{r}H^\circ(T_1) + \int_{T_1}^{T_2}\Delta_\text{r}C_p^\circ\,dT \qquad \text{(6.17)}
$$

$$
\Delta_\text{r}C_p^\circ = \sum_\text{hasil}\nu C_{p,\text{m}}^\circ - \sum_\text{pereaksi}\nu C_{p,\text{m}}^\circ
$$

**Hukum Kirchhoff.** Bila hasil reaksi memerlukan kalor lebih banyak untuk dipanaskan daripada pereaksinya, entalpi reaksi menjadi lebih positif ketika suhu naik.
:::

Untuk selang yang tidak terlalu lebar, $\Delta_\text{r}C_p^\circ$ boleh dianggap tetap, sehingga $\Delta_\text{r}H^\circ(T_2) \approx \Delta_\text{r}H^\circ(T_1) + \Delta_\text{r}C_p^\circ(T_2 - T_1)$. Perhatikan satuannya. Kapasitas kalor biasanya ditulis dalam joule, sedangkan entalpi reaksi dalam kilojoule.

::: {.contoh}
**Contoh 6.46 · Sintesis amonia pada 723 K**

Untuk $\text{N}_2(g) + 3\text{H}_2(g) \rightarrow 2\text{NH}_3(g)$, $\Delta_\text{r}H^\circ(298{,}15\ \text{K}) = -91{,}88$ kJ mol⁻¹. Kapasitas kalor molarnya N₂ 29,12, H₂ 28,84, dan NH₃ 35,65 J K⁻¹ mol⁻¹. Hitung $\Delta_\text{r}H^\circ$ pada 723 K.

**Perkiraan.** Empat mol gas menjadi dua. Hasilnya lebih mudah dipanaskan, jadi $\Delta_\text{r}C_p^\circ$ negatif dan reaksinya makin eksoterm.

**Penyelesaian.** $\Delta_\text{r}C_p^\circ = 2(35{,}65) - 29{,}12 - 3(28{,}84) = -44{,}34$ J K⁻¹ mol⁻¹, sehingga

$$
\Delta_\text{r}H^\circ(723\ \text{K}) \approx -91{,}88 + (-0{,}04434)(424{,}85) = -110{,}7\ \text{kJ mol}^{-1} .
$$

**Memahami hasil.** Bila kapasitas kalor yang berubah dengan suhu dipakai, hasilnya −105,8 kJ mol⁻¹. Anggapan tetap meleset 5 kJ karena $C_p$ amonia naik dari 36 ke 49 J K⁻¹ mol⁻¹ sepanjang selang itu. Arah perubahannya tetap benar, dan perancang reaktor tahu bahwa kalor yang harus dibuang 15% lebih besar daripada angka di tabel.
:::

![Gambar 6.13 Entalpi sintesis amonia terhadap suhu. Garis lurus memakai kapasitas kalor pada 298 K, dan kurva memakai kapasitas kalor yang berubah. Bandingkan keduanya di 400 K dan di 800 K.](fig/kirchhoff.png){width=74%}

Hukum ini berlaku juga untuk perubahan fase, sebab penguapan hanyalah "reaksi" dengan satu pereaksi dan satu hasil.

::: {.contoh}
**Contoh 6.47 · Mengapa penguapan makin murah pada suhu tinggi**

Entalpi penguapan air 43,99 kJ mol⁻¹ pada 25 °C. Dengan $C_{p,\text{m}}$ air 75,29 dan uap 33,58 J K⁻¹ mol⁻¹, taksir nilainya pada 100 °C.

**Perkiraan.** Cairan lebih sukar dipanaskan daripada uapnya. Jadi jarak antara keduanya mengecil ketika suhu naik, sekitar 0,04 kJ setiap kelvin.

**Penyelesaian.** $\Delta C_p = 33{,}58 - 75{,}29 = -41{,}71$ J K⁻¹ mol⁻¹. Maka $\Delta_\text{vap}H(100\ \text{°C}) \approx 43{,}99 - (0{,}04171)(75) = 40{,}86$ kJ mol⁻¹.

**Memahami hasil.** Nilai terukurnya 40,65, jadi taksirannya meleset 0,5%. Air cair yang hangat sudah mengendurkan sebagian ikatan hidrogennya, sehingga sisa yang harus dilepas ketika menguap lebih sedikit. Pada 374 °C, di titik kritis, jarak itu habis sama sekali seperti yang kita lihat di 4.6.
:::

::: {.contoh}
**Contoh 6.48 · Jalan yang melewati titik didih**

Entalpi pembentukan air cair pada 298,15 K −285,83 kJ mol⁻¹. Hitung entalpi pembentukan uap air pada 400 K. $C_{p,\text{m}}$ dalam J K⁻¹ mol⁻¹: H₂ 28,84, O₂ 29,38, H₂O(*l*) 75,29, H₂O(*g*) 33,6. $\Delta_\text{vap}H(373{,}15\ \text{K}) = 40{,}65$ kJ mol⁻¹.

**Perkiraan.** Air harus diuapkan di tengah jalan, jadi hasilnya sekitar 43 kJ lebih positif.

**Penyelesaian.** Dinginkan unsurnya dari 400 ke 298,15 K, reaksikan, lalu panaskan airnya sampai 400 K.

| Langkah | Δ*H* (kJ mol⁻¹) |
|---|---:|
| H₂ + ½O₂ mendingin 101,85 K | −4,43 |
| Reaksi pada 298,15 K | −285,83 |
| Air menghangat 75,00 K | +5,65 |
| Air menguap pada 373,15 K | +40,65 |
| Uap menghangat 26,85 K | +0,90 |
| Jumlah | −243,1 |

**Memahami hasil.** Tabel acuan memberi −242,9 kJ mol⁻¹. Persamaan (6.17) tidak dapat dipakai begitu saja dari ujung ke ujung, sebab pada 373 K entalpi air melompat dan kapasitas kalornya berganti. Setiap perubahan fase di sepanjang jalan harus dimasukkan sebagai langkah tersendiri.
:::

::: {.contoh}
**Contoh 6.49 · Membekukan air pada −10 °C**

Air murni dapat tetap cair pada −10 °C. Berapa entalpi peleburan es pada suhu itu? Pakai 6,01 kJ mol⁻¹ pada 0 °C dan $C_{p,\text{m}}$ air 75,3 serta es 37,7 J K⁻¹ mol⁻¹.

**Perkiraan.** Pada peleburan hasilnya, yaitu air, lebih sukar dipanaskan. Mendinginkan 10 K berarti nilainya turun sekitar 0,4 kJ.

**Penyelesaian.** $6{,}01 + (0{,}0753 - 0{,}0377)(-10) = 5{,}63$ kJ mol⁻¹.

**Memahami hasil.** Ketika air itu akhirnya membeku pada −10 °C, kalor yang dilepas 5,63 kJ setiap mol. Kita akan memerlukan angka ini di Bab 7, ketika menanyakan mengapa pembekuan pada −10 °C berjalan sendiri sedangkan pada +10 °C tidak pernah.
:::

### Seberapa panas nyala api?

Bila bahan bakar habis terbakar tanpa sempat membagi kalor ke sekitarnya, semua energi reaksi tertinggal di gas hasilnya. Suhu yang dicapai disebut **suhu nyala adiabatik**. Neracanya sederhana. Sistem berupa gas yang terbakar pada tekanan tetap dan tidak ada kalor keluar, jadi $\Delta H = 0$ dari pereaksi dingin sampai hasil panas. Tempuh jalan memutar lewat 298 K, yaitu bereaksi dahulu lalu memanaskan hasilnya.

$$
\Delta_\text{r}H^\circ(298\ \text{K}) + \int_{298}^{T_\text{nyala}}\sum_\text{hasil}nC_{p,\text{m}}\,dT = 0 . \qquad \text{(6.18)}
$$

::: {.contoh}
**Contoh 6.50 · Nyala biru kompor gas**

Satu mol metana terbakar dengan udara yang tepat cukup, yaitu 2 mol O₂ dan 7,52 mol N₂. Hasilnya CO₂, 2 mol uap air, dan nitrogen. Taksir suhu nyalanya (a) dengan $C_{p,\text{m}}$ pada 298 K, yaitu 37,1, 33,6, dan 29,1 J K⁻¹ mol⁻¹, dan (b) dengan nilai pada 1 200 K, yaitu 56,3, 43,8, dan 33,7. $\Delta_\text{r}H^\circ = -802{,}4$ kJ mol⁻¹.

**Perkiraan.** Lebih dari 10 mol gas harus dipanaskan oleh 802 kJ. Kapasitas kalornya sekitar 0,3–0,4 kJ K⁻¹, jadi kenaikannya 2 000 sampai 2 700 K.

**Penyelesaian.** (a) $\sum nC_{p,\text{m}} = 37{,}1 + 2(33{,}6) + 7{,}52(29{,}1) = 323$ J K⁻¹. Kenaikannya $802\,400/323 = 2\,484$ K, sehingga $T \approx 2\,780$ K. (b) Jumlahnya $56{,}3 + 87{,}6 + 253{,}4 = 397$ J K⁻¹, kenaikannya 2 021 K, dan $T \approx 2\,320$ K.

**Memahami hasil.** Integral lengkapnya memberi 2 327 K, jadi kapasitas kalor pada suhu tengah sudah hampir tepat. Nyala nyata sekitar 100 K lebih dingin karena sebagian CO₂ dan air terurai pada suhu setinggi itu. Tujuh dari sepuluh mol gas yang dipanaskan adalah nitrogen yang tidak ikut terbakar. Membakar dengan oksigen murni membuang beban itu, dan itulah rahasia obor las.
:::

![Gambar 6.14 Entalpi gas hasil pembakaran satu mol metana terhadap suhu. Suhu nyala terbaca ketika kurva mencapai 802 kJ. Bandingkan pembakaran dengan udara yang tepat cukup dan dengan udara dua kali lipat.](fig/nyala.png){width=78%}

::: {.otak}
**Otak-atik · Membuka lubang udara kompor**

Tukang kompor tahu bahwa terlalu banyak udara membuat nyala kurang panas. Gambar 6.14 menunjukkan sebabnya. Dengan udara dua kali kebutuhan, kalor yang keluar sama, 802 kJ, tetapi gas yang harus dipanaskan hampir dua kali lipat. Suhunya hanya 1 481 K.

Sekarang balik pertanyaannya. Bila udaranya kurang dari kebutuhan, apakah nyala menjadi lebih panas karena gasnya sedikit? Sebagian karbon akan berhenti di CO, dan Contoh 6.35 sudah memberi tahu kita berapa kalor yang tertinggal di sana. Nyala terpanas karena itu berada di dekat perbandingan yang tepat. Coba lihat nyala kompormu. Ujung kuning berarti ada butir karbon pijar yang belum mendapat oksigen.
:::

::: {.kuis}
**Kuis cepat 6.7** Reaksi A mempunyai $\Delta_\text{r}C_p^\circ = 0$ dan reaksi B mempunyai $\Delta_\text{r}C_p^\circ > 0$. Keduanya eksoterm. Apa yang terjadi pada kalor yang dilepas masing-masing ketika suhu dinaikkan?
:::
