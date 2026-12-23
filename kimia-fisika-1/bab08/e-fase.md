## 8.5 Transisi fase dan aturan Trouton

Teruskan pemanasan belerang tadi melewati 368,3 K. Pada suhu itu termometer berhenti naik, padahal pemanas tetap bekerja. Kristal rombik sedang berubah menjadi kristal monoklin, dan setiap mol memerlukan 401 J untuk menyelesaikan perubahan itu. Baru setelah kristal rombik habis, suhunya naik lagi. Hal serupa terjadi ketika es meleleh atau air mendidih.

Pada grafik $C_p/T$, peristiwa ini tampak ganjil. Kalor terus masuk sementara suhu tidak bertambah, sehingga perbandingan kalor terhadap kenaikan suhu menjadi tak hingga. Lebar selangnya nol dan tingginya tak hingga. Luasnya tidak dapat dibaca dari grafik, tetapi mudah dihitung dengan kembali ke definisi. Di suhu transisi kedua fase setimbang, jadi perubahan yang lambat bersifat reversibel. Suhunya tetap dan dapat dikeluarkan dari integral. Kalornya, pada tekanan tetap, adalah entalpi transisi.

::: {.inti}
$$
\Delta_\text{trs}S = \frac{\Delta_\text{trs}H}{T_\text{trs}} \qquad \text{(8.8)}
$$
**Entropi transisi fase.** Rumus ini berlaku pada suhu dan tekanan ketika kedua fase setimbang.
:::

::: {.contoh}
**Contoh 8.25 · Dari kristal rombik sampai cairan**

Lanjutkan Contoh 8.23. Belerang dipanaskan dari 298,15 K. Pada 368,3 K terjadi perubahan ke bentuk monoklin dengan $\Delta_\text{trs}H = 401$ J mol⁻¹, dan pada 388,36 K bentuk itu meleleh dengan $\Delta_\text{fus}H = 1\,721$ J mol⁻¹. Kapasitas kalor bentuk monoklin 24,77 J K⁻¹ mol⁻¹ pada 368,3 K dan 25,17 J K⁻¹ mol⁻¹ pada 388,36 K. Hitung kenaikan entropi molar sampai semuanya cair, lalu tunjukkan sumbangan setiap tahap.

**Perkiraan.** Ada dua ruas pemanasan dan dua transisi. Entalpi peleburan empat kali entalpi transisi pertama, sedangkan suhunya hampir sama. Jadi entropinya juga sekitar empat kali.

**Penyelesaian.** Luas trapesium memberi 4,97 J K⁻¹ mol⁻¹ untuk 298,15–368,3 K dan 1,32 J K⁻¹ mol⁻¹ untuk 368,3–388,36 K. Persamaan (8.8) memberi $401/368{,}3 = 1{,}09$ dan $1\,721/388{,}36 = 4{,}43$ J K⁻¹ mol⁻¹.

| Tahap | Δ*S* (J K⁻¹ mol⁻¹) | Bagian |
|---|---:|---:|
| Pemanasan rombik | 4,97 | 42% |
| Transisi ke monoklin | 1,09 | 9% |
| Pemanasan monoklin | 1,32 | 11% |
| Peleburan | 4,43 | 38% |
| **Jumlah** | **11,81** | 100% |

**Memahami hasil.** Tabel JANAF memberi 11,80 J K⁻¹ mol⁻¹. Hampir separuh kenaikan entropi datang dari dua peristiwa yang berlangsung tanpa kenaikan suhu sama sekali. Seandainya kita memakai satu nilai $C_{p,\text{m}}$ dari 298 sampai 388 K dan melupakan transisinya, hasilnya hanya 6,00 J K⁻¹ mol⁻¹.
:::

### Tangga entropi air

Air memperlihatkan pola yang sama dengan lompatan yang jauh lebih besar. Pada Gambar 8.11, ikuti kurva dari kiri. Dalam setiap fase entropinya naik perlahan. Di 0 °C kurva melompat 22 J K⁻¹ mol⁻¹, dan di 100 °C melompat 109 J K⁻¹ mol⁻¹.

![Gambar 8.11 Entropi molar air pada 1 atm, disusun dari entropi cairan pada 298 K, kapasitas kalor setiap fase, dan entalpi transisinya. Ruas tegak menunjukkan transisi fase. Bandingkan tinggi kedua ruas itu dengan kenaikan di sepanjang fase cair.](fig/tangga-air.png){width=78%}

::: {.contoh}
**Contoh 8.26 · Dari es −20 °C sampai uap 120 °C**

Hitung perubahan entropi satu mol H₂O dari es −20 °C sampai uap 120 °C pada 1 atm. Gunakan $C_{p,\text{m}}$ es 37,7, air 75,3, dan uap 33,6 J K⁻¹ mol⁻¹, $\Delta_\text{fus}H = 6{,}01$ kJ mol⁻¹, serta $\Delta_\text{vap}H = 40{,}66$ kJ mol⁻¹.

**Perkiraan.** Penguapan sendiri memberi sekitar 40 660/373, yaitu 109 J K⁻¹. Peleburan memberi sekitar 22 J K⁻¹. Jumlah seluruhnya pasti di atas 130 J K⁻¹.

**Penyelesaian.** Susun lintasannya menjadi lima tahap yang masing-masing reversibel.

| Tahap | Hitungan | Δ*S* (J K⁻¹) |
|---|---|---:|
| Es, 253,15 → 273,15 K | 37,7 ln(273,15/253,15) | 2,87 |
| Peleburan | 6 010/273,15 | 22,00 |
| Air, 273,15 → 373,15 K | 75,3 ln(373,15/273,15) | 23,49 |
| Penguapan | 40 660/373,15 | 108,96 |
| Uap, 373,15 → 393,15 K | 33,6 ln(393,15/373,15) | 1,75 |
| **Jumlah** | | **159,1** |

**Memahami hasil.** Penguapan menyumbang 68%. Memanaskan air cair sejauh 100 K memberi entropi yang kira-kira sama dengan melelehkan es. Molekul di dalam cairan sudah bebas berganti tetangga, tetapi baru di dalam gas mereka memperoleh ruang seribu kali lebih luas.
:::

### Bila transisi terjadi di suhu yang "salah"

Air yang bersih di dalam botol licin dapat didinginkan sampai −10 °C tanpa membeku. Ketuk botolnya, dan dalam beberapa detik air itu dipenuhi kristal es. Anggap bak pendingin menjaga suhunya tetap −10 °C. Kalor yang keluar 5,63 kJ per mol. Bolehkah kita membaginya dengan 263 K untuk memperoleh perubahan entropi air?

Keadaannya mirip dengan catatan pertama di awal bab. Kalor itu memang benar-benar berpindah, tetapi air dan es pada −10 °C tidak setimbang sehingga prosesnya tak reversibel. Kita memerlukan jalan memutar. Pada 0 °C kedua fase setimbang dan pembekuan dapat berlangsung reversibel. Jadi hangatkan air sampai 0 °C, bekukan di sana, lalu dinginkan esnya kembali ke −10 °C.

![Gambar 8.12 Pembekuan air pada −10 °C. Panah tebal adalah proses yang benar-benar terjadi. Tiga panah tipis adalah lintasan hitung yang melewati 0 °C. Angka di setiap panah tipis menyatakan perubahan entropi per mol.](fig/jalan-beku.png){width=86%}

::: {.contoh}
**Contoh 8.27 · Entropi air, bak pendingin, dan jumlahnya**

Hitung Δ*S* sistem, lingkungan, dan total untuk pembekuan satu mol air pada −10 °C dan 1 atm. Pakai data Contoh 8.26.

**Perkiraan.** Entropi air turun sekitar 22 J K⁻¹, seperti pada pembekuan biasa. Pembekuan terjadi dengan sendirinya, sehingga entropi bak pendingin harus naik sedikit lebih banyak daripada itu.

**Penyelesaian.** Untuk sistem, jumlahkan ketiga langkah lintasan hitung.

$$
\Delta S_\text{sistem} = 75{,}3\ln\frac{273{,}15}{263{,}15} - \frac{6\,010}{273{,}15} + 37{,}7\ln\frac{263{,}15}{273{,}15} = 2{,}81 - 22{,}00 - 1{,}41 = -20{,}60\ \text{J K}^{-1} .
$$

Untuk lingkungan kita memerlukan kalor yang sebenarnya keluar pada −10 °C. Entalpi juga fungsi keadaan, jadi lintasan yang sama boleh dipakai.

$$
\Delta H = (75{,}3)(10) - 6\,010 - (37{,}7)(10) = -5\,634\ \text{J} .
$$

Bak pendingin menerima 5 634 J pada 263,15 K, sehingga $\Delta S_\text{lingk} = +21{,}41$ J K⁻¹. Jumlahnya

$$
\Delta S_\text{total} = -20{,}60 + 21{,}41 = +0{,}81\ \text{J K}^{-1} .
$$

**Memahami hasil.** Totalnya positif, sesuai dengan pembekuan yang berjalan sendiri. Bila kita membagi −5 634 J dengan 263,15 K dan menyebutnya entropi air, hasilnya −21,41 J K⁻¹ dan totalnya menjadi nol. Pembekuan yang jelas-jelas spontan itu akan tampak seperti kesetimbangan.
:::

Ulangi hitungan itu pada −5 °C dan −1 °C, dan totalnya mengecil menjadi 0,40 dan 0,08 J K⁻¹. Pada 0 °C nilainya nol. Di sanalah air dan es dapat hidup berdampingan tanpa batas waktu. Subbab 10.1 akan menyatakan hal yang sama dengan energi Gibbs.

::: {.awas}
**Kalor yang sama, dua peran.** Pada pembekuan air dingin-lewat, 5 634 J adalah kalor sebenarnya. Angka itu benar untuk bak pendingin karena suhu bak tetap dan ia hanya menerima kalor. Untuk air, yang dibagi suhu harus kalor di sepanjang lintasan reversibel.
:::

::: {.contoh}
**Contoh 8.28 · Menguapkan air pada 25 °C**

Hitung entropi penguapan air pada 25 °C dengan jalan memutar lewat 100 °C. Pakai $C_{p,\text{m}}$ air 75,29 dan uap 33,58 J K⁻¹ mol⁻¹. Bandingkan dengan selisih entropi molar standar uap dan air cair pada 25 °C, yaitu 118,9 J K⁻¹ mol⁻¹.

**Perkiraan.** Pada 100 °C nilainya 109. Air yang lebih dingin mempunyai jaringan ikatan hidrogen yang lebih teratur, sehingga penguapannya pada 25 °C seharusnya memberi kenaikan yang lebih besar.

**Penyelesaian.** Panaskan air ke 373,15 K, uapkan, lalu dinginkan uapnya.

$$
\Delta S_\text{m} = 75{,}29\ln\frac{373{,}15}{298{,}15} + \frac{40\,660}{373{,}15} + 33{,}58\ln\frac{298{,}15}{373{,}15} = 16{,}89 + 108{,}96 - 7{,}53 = 118{,}3\ \text{J K}^{-1}\,\text{mol}^{-1} .
$$

**Memahami hasil.** Selisihnya 0,5% dari nilai tabel. Sebagian berasal dari kapasitas kalor yang dianggap tetap, sebagian lagi dari perbedaan 1 atm dan 1 bar. Uap air bertekanan 1 atm pada 25 °C tidak dapat dibuat karena akan mengembun, tetapi keadaan khayal itu tetap berguna sebagai ujung lintasan.
:::

### Ketika transisi dan penyamaan suhu berjalan bersama

Dalam percobaan sehari-hari, transisi fase sering bercampur dengan pemanasan dan pendinginan bagian lain. Caranya tetap sama. Pecah sistem menjadi bagian-bagian, buat lintasan untuk setiap bagian, lalu jumlahkan.

::: {.contoh}
**Contoh 8.29 · Es di dalam air hangat**

Lima puluh gram es 0,0 °C dimasukkan ke 200 g air 30,0 °C di dalam termos. Hitung suhu akhirnya dan perubahan entropi total. Kapasitas kalor air 4,184 J K⁻¹ g⁻¹.

**Perkiraan.** Melelehkan 50 g es memerlukan sekitar 17 kJ, sedangkan air hangat dapat melepaskan 25 kJ bila didinginkan sampai 0 °C. Jadi semua es mencair dan suhu akhirnya di atas 0 °C, tetapi jauh di bawah 30 °C.

**Penyelesaian.** Es itu 2,775 mol dan memerlukan 16 681 J untuk meleleh. Kalor yang dilepaskan air hangat sama dengan kalor untuk melelehkan es dan menghangatkan air lelehannya,

$$
(200)(4{,}184)(30{,}0 - \theta) = 16\,681 + (50{,}0)(4{,}184)(\theta - 0) , \qquad \theta = 8{,}05\ {}^\circ\text{C} .
$$

Sekarang hitung ketiga bagiannya.

| Bagian | Hitungan | Δ*S* (J K⁻¹) |
|---|---|---:|
| Es meleleh | 16 681/273,15 | +61,07 |
| Air lelehan, 273,15 → 281,20 K | 209,2 ln(281,20/273,15) | +6,08 |
| Air hangat, 303,15 → 281,20 K | 836,8 ln(281,20/303,15) | −62,89 |
| **Jumlah** | | **+4,26** |

**Memahami hasil.** Dua suku besarnya hampir saling menghapus dan menyisakan 4,26 J K⁻¹. Karena itu setiap suku perlu dihitung dengan beberapa angka tambahan sebelum dijumlahkan. Sisa yang positif berasal dari kalor yang mengalir dari air hangat ke es yang lebih dingin.
:::

Bila lingkungannya bersuhu tetap, bagian ketiga hitungan malah lebih mudah. Es kering memberi contoh yang mencolok karena suhunya jauh di bawah suhu ruangan.

::: {.contoh}
**Contoh 8.30 · Sebongkah es kering di atas meja**

Satu mol CO₂ padat (44 g) pada 194,7 K dan 1 atm dibiarkan di ruangan 25 °C sampai menjadi gas bersuhu 25 °C. Entalpi sublimasinya 25,2 kJ mol⁻¹ dan kapasitas kalor gas sekitar 35 J K⁻¹ mol⁻¹. Hitung perubahan entropi CO₂, ruangan, dan jumlahnya.

**Perkiraan.** Sublimasi memberi lebih dari 100 J K⁻¹ karena padatan langsung menjadi gas. Ruangan memberi kalor pada suhu yang 100 K lebih tinggi, jadi kehilangan entropinya jauh lebih kecil.

**Penyelesaian.** Pada 194,7 K padatan dan gasnya setimbang, sehingga (8.8) berlaku untuk sublimasi.

$$
\Delta S_{\text{CO}_2} = \frac{25\,200}{194{,}7} + 35\ln\frac{298{,}15}{194{,}7} = 129{,}4 + 14{,}9 = +144{,}3\ \text{J K}^{-1} .
$$

Ruangan memberi $25\,200 + (35)(103{,}5) = 28\,821$ J pada 298,15 K, sehingga entropinya turun 96,7 J K⁻¹. Jumlahnya **+47,7 J K⁻¹**.

**Memahami hasil.** Pada Contoh 8.29 totalnya hanya 4,26 J K⁻¹ untuk seperempat kilogram air dan es. Di sini 44 g bahan menghasilkan sebelas kali lebih banyak. Penyebabnya adalah beda suhu 100 K di antara es kering dan meja. Beda suhu sebesar itu dapat menggerakkan mesin kecil, dan mainan kapal bertenaga es kering memang bekerja dengan cara ini.
:::

### Mengapa banyak cairan memberi angka yang mirip

Kumpulkan entropi penguapan beberapa cairan pada titik didih normalnya. Benzena 87, sikloheksana 85, toluena 87, dan heksana 84 J K⁻¹ mol⁻¹. Titik didihnya berbeda sampai 40 K dan entalpi penguapannya juga berbeda, tetapi perbandingannya berkumpul di sekitar 85 J K⁻¹ mol⁻¹. Pengamatan ini dikenal sebagai **aturan Trouton**.

Penjelasannya kembali ke ruang. Pada 1 atm dan sekitar 350 K, satu mol gas apa pun menempati kira-kira 28 L, sedangkan satu mol cairan hanya sekitar 0,1 L. Bagi molekul yang di dalam cairan tidak saling terikat secara khusus, kebebasan yang diperoleh saat menguap jadi hampir sama besar.

![Gambar 8.13 Entropi penguapan pada titik didih normal, dihitung dengan persamaan acuan melalui CoolProp. Pita menunjukkan daerah 85 ± 5 J K⁻¹ mol⁻¹. Cairan yang molekulnya berikatan hidrogen berada di atas pita, sedangkan metana dan argon berada di bawahnya.](fig/trouton.png){width=86%}

Penyimpangannya pun dapat dibaca. Air, metanol, dan etanol berada di atas pita karena molekulnya sudah tertata oleh ikatan hidrogen selagi cair, sehingga lebih banyak keteraturan yang hilang saat menguap. Metana dan argon berada di bawah pita. Keduanya mendidih pada suhu rendah, dan pada 1 atm volume molar gasnya hanya 8,8 dan 6,9 L. Ruang yang diperoleh molekulnya lebih sempit.

::: {.contoh}
**Contoh 8.31 · Entalpi penguapan dari satu termometer**

Titik didih normal toluena 383,8 K. (a) Taksir entalpi penguapannya dengan aturan Trouton. (b) Lakukan hal yang sama untuk air. Nilai acuannya 33,2 dan 40,7 kJ mol⁻¹.

**Perkiraan.** Molekul toluena tidak berikatan hidrogen, jadi taksirannya mestinya baik. Untuk air, aturan ini akan memberi angka yang terlalu kecil.

**Penyelesaian.** (a) $\Delta_\text{vap}H \approx (85)(383{,}8) = 32{,}6$ kJ mol⁻¹, terlalu rendah 1,8%.

(b) $\Delta_\text{vap}H \approx (85)(373{,}15) = 31{,}7$ kJ mol⁻¹, terlalu rendah 22%.

**Memahami hasil.** Satu pengukuran suhu sudah cukup untuk menaksir kalor penguapan toluena. Untuk air, selisih yang besar itu sendiri membawa informasi. Cairan yang jauh melampaui 85 J K⁻¹ mol⁻¹ hampir pasti mempunyai susunan khusus antarmolekul.
:::

Kita bahkan dapat menguji penjelasan tentang argon dan metana. Kalau penyebab penyimpangannya hanya ruang gas yang lebih sempit, penyimpangan itu harus hilang ketika semua gas dibandingkan pada volume yang sama.

::: {.contoh}
**Contoh 8.32 · Menyamakan ruang gasnya**

Entropi penguapan argon, nitrogen, metana, dan benzena pada titik didih normalnya 73,7, 72,1, 73,4, dan 87,1 J K⁻¹ mol⁻¹. Volume molar gasnya berturut-turut 6,9, 6,1, 8,8, dan 28,0 L. Muaikan setiap gas secara isotermal sampai 28,0 L mol⁻¹, lalu bandingkan jumlah entropinya.

**Perkiraan.** Gas argon dimuaikan sekitar empat kali. Tambahannya sekitar *R* ln 4, yaitu 11 J K⁻¹ mol⁻¹, dan membawa nilainya ke dekat 85.

**Penyelesaian.** Tambahkan $R\ln(28{,}0/V_\text{m})$ pada setiap nilai.

| Zat | Pada titik didih | Tambahan | Pada 28,0 L mol⁻¹ |
|---|---:|---:|---:|
| Argon | 73,7 | 11,6 | 85,3 |
| Nitrogen | 72,1 | 12,7 | 84,8 |
| Metana | 73,4 | 9,6 | 83,0 |
| Benzena | 87,1 | 0,0 | 87,1 |

**Memahami hasil.** Rentang yang semula 15 J K⁻¹ mol⁻¹ menyusut menjadi 4. Atom argon dan molekul benzena, yang mendidih pada suhu yang berbeda 266 K, memperoleh kebebasan yang hampir sama ketika diberi ruang yang sama. Aturan Trouton ternyata lebih tepat bila dinyatakan pada volume gas yang tetap. Joel Hildebrand mengusulkan perbaikan itu pada tahun 1915. Air tetap menyimpang setelah dikoreksi, karena penyebabnya ada di cairannya.
:::

### Mengapa peleburan tidak mempunyai angka bersama

Wajar bila kita berharap ada aturan serupa untuk peleburan. Kumpulkan datanya, dan harapan itu segera buyar. Natrium 7,0, tembaga 9,8, argon 14,2, air 22,0, benzena 35,4, dan heksana 73,6 J K⁻¹ mol⁻¹. Nilai terbesarnya sepuluh kali nilai terkecil.

![Gambar 8.14 Entropi peleburan beberapa zat pada titik leleh normalnya. Bandingkan zat yang tersusun atas atom tunggal, molekul kaku, dan rantai yang lentur.](fig/lebur.png){width=84%}

Volume hampir tidak berubah ketika padatan meleleh, sehingga ruang tidak lagi menyeragamkan hasilnya. Yang menentukan adalah jenis keteraturan yang hilang. Pada logam, atom hanya kehilangan tempatnya yang tetap. Pada benzena, molekul juga kehilangan arah hadapnya. Rantai heksana masih mempunyai satu kebebasan lagi, yaitu menekuk pada setiap ikatan C–C.

::: {.contoh}
**Contoh 8.33 · Berapa harga satu lekukan?**

(a) Titik leleh perak 1 234,9 K. Dengan mengambil 9,5 J K⁻¹ mol⁻¹ sebagai nilai khas logam, taksir entalpi peleburannya. Nilai tabelnya 11,3 kJ mol⁻¹. (b) Entropi peleburan heksana 73,6 dan dekana 118,0 J K⁻¹ mol⁻¹. Berapa kenaikannya untuk setiap gugus CH₂? Bandingkan dengan *R* ln 3.

**Perkiraan.** Untuk perak hasilnya belasan kilojoule. Untuk rantai, setiap ikatan C–C di dalam cairan dapat memilih tiga kedudukan putar, sedangkan di dalam kristal hanya satu.

**Penyelesaian.** (a) $\Delta_\text{fus}H \approx (9{,}5)(1\,234{,}9) = 11{,}7$ kJ mol⁻¹, terlalu tinggi 4%.

(b) Dekana mempunyai empat gugus CH₂ lebih banyak. Kenaikannya $(118{,}0 - 73{,}6)/4 = 11{,}1$ J K⁻¹ mol⁻¹ per gugus, sedangkan *R* ln 3 = 9,1 J K⁻¹ mol⁻¹.

**Memahami hasil.** Tiga pilihan per ikatan sudah menjelaskan sebagian besar kenaikan itu. Sisanya masuk akal bila cairan juga memuai dan bergetar lebih longgar daripada kristalnya. Jangan membaca kecocokan ini terlalu jauh, karena ketiga kedudukan putar tidak persis sama energinya. Yang dapat kita pegang adalah urutannya. Makin banyak cara molekul bergerak yang terkunci di dalam kristal, makin besar entropi yang dilepaskan ketika kristal itu runtuh.
:::

::: {.kuis}
**Kuis cepat 8.5** Pada −10 °C, Δ*S* total untuk pembekuan air positif. Berapa tandanya untuk proses kebalikannya, yaitu es yang mencair pada −10 °C? Apa yang dikatakan tanda itu tentang nasib es batu di dalam lemari pembeku?
:::
