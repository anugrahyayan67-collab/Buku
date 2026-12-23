## 7.6 Kalor reversibel dan entropi

Buka kembali tabel pada Contoh 7.9 dan perhatikan dua angka saja. Gas menerima 2 881 J pada 500 K dan melepaskan 1 729 J pada 300 K. Jumlah kalornya tidak nol, dan memang tidak seharusnya nol, karena kalor bergantung pada lintasan. Sekarang bagi setiap kalor dengan suhu ketika ia berpindah. Yang pertama menjadi $2\,881/500 = 5{,}76$ J K⁻¹ dan yang kedua $-1\,729/300 = -5{,}76$ J K⁻¹. Jumlahnya nol.

Ini terjadi pada setiap siklus Carnot. Persamaan (7.3) dapat ditulis ulang dengan $q_\text{c}$ yang bertanda negatif menjadi

$$
\frac{q_\text{h}}{T_\text{h}} + \frac{q_\text{c}}{T_\text{c}} = 0 . \qquad \text{(7.7)}
$$

Besaran yang kembali ke nilai semula sesudah satu siklus mengingatkan kita pada ketinggian. Orang yang berjalan mengelilingi bukit dan pulang ke titik awal telah naik dan turun sama banyak, lewat jalan mana pun. Jika perbandingan kalor terhadap suhu berperilaku seperti ketinggian, kita baru saja menemukan fungsi keadaan. Mari kita uji pada dua jalan yang berbeda di antara dua titik yang sama.

::: {.contoh}
**Contoh 7.20 · Dua jalan dari A ke C**

Pada siklus Contoh 7.9, gas dapat dibawa dari A ke C lewat B (isotermal 500 K, lalu adiabatik) atau lewat D (adiabatik, lalu isotermal 300 K). Bandingkan jumlah kalor dan jumlah kalor dibagi suhu untuk kedua jalan.

**Perkiraan.** Kalornya harus berbeda. Bila dugaan kita benar, kalor dibagi suhu harus sama.

**Penyelesaian.** Lewat B, kalornya +2 881 J pada 500 K dan nol pada langkah adiabatik. Kalor dibagi suhu +5,76 J K⁻¹. Lewat D, langkah A ke D adiabatik, lalu gas memuai dari 21,5 ke 43,0 L pada 300 K dan menerima +1 729 J. Kalor dibagi suhu $1\,729/300 = +5{,}76$ J K⁻¹.

**Memahami hasil.** Kedua jalan memerlukan kalor yang berbeda 1 153 J, tetapi menghasilkan kalor dibagi suhu yang sama. Perhatikan bahwa kedua jalan itu reversibel. Bila gas dibiarkan memuai ke ruang hampa di tengah jalan, kalornya berubah dan kesamaan ini hilang. Syarat reversibel tidak boleh dilupakan.
:::

### Dari siklus Carnot ke siklus apa saja

Siklus Carnot hanya memakai dua suhu. Kebanyakan proses nyata melewati banyak suhu. Clausius memperluas hasil tadi dengan cara mengisi siklus sembarang dengan siklus-siklus Carnot yang sempit (Gambar 7.8). Dua siklus yang bertetangga memakai garis batas yang sama. Yang satu melewatinya ke kanan dan yang lain ke kiri, sehingga sumbangannya saling menghapus. Setelah semua petak dijumlahkan, yang tersisa hanyalah batas luarnya. Setiap petak memenuhi persamaan (7.7), jadi jumlah di sepanjang batas luar juga nol. Makin sempit petaknya, makin tepat batas itu mengikuti siklus yang sebenarnya.

![Gambar 7.8 Sebuah siklus reversibel (garis tebal) diisi dengan siklus-siklus Carnot. Garis landai adalah isoterm dan garis curam adalah adiabat. Bagian dalam yang dilewati dua kali dalam arah berlawanan saling menghapus. Sketsa, dengan beda kemiringan yang diperbesar.](fig/ubin.png){width=60%}

Dalam lambang integral, dengan lingkaran yang menandai siklus tertutup,

$$
\oint\frac{dq_\text{rev}}{T} = 0 .
$$

Bila jumlahnya nol untuk setiap siklus, jumlah dari satu keadaan ke keadaan lain tidak bergantung pada jalannya. Alasannya sederhana. Pergi lewat jalan pertama dan pulang lewat jalan kedua membentuk siklus, sehingga jumlah pada kedua jalan harus sama besar. Clausius memberi nama **entropi** pada fungsi keadaan ini.

::: {.inti}
$$
dS = \frac{dq_\text{rev}}{T} , \qquad \Delta S = \int_\text{awal}^\text{akhir}\frac{dq_\text{rev}}{T} \qquad \text{(7.8)}
$$
**Entropi** adalah fungsi keadaan dengan satuan J K⁻¹. Perubahannya dihitung dengan kalor pada lintasan reversibel yang menghubungkan kedua keadaan.
:::

::: {.ilmuwan}
**Jejak ilmuwan · Rudolf Clausius, 1865**

Clausius sudah bertahun-tahun bekerja dengan jumlah kalor dibagi suhu sebelum memberinya nama. Mula-mula ia berpikir tentang "nilai perubahan". Kalor yang menjadi kerja dan kalor yang turun dari suhu tinggi ke suhu rendah adalah dua macam perubahan yang dapat saling mengimbangi, dan ia mencari ukuran yang membuat keduanya dapat dibandingkan.

Dalam makalah tahun 1865 ia memutuskan bahwa besaran sepenting itu layak mempunyai nama yang dapat dipakai tanpa diterjemahkan dalam semua bahasa modern. Ia memilih kata Yunani *tropē* yang berarti perubahan, lalu dengan sengaja membentuk kata "entropi" supaya mirip dengan "energi", karena kedua besaran itu menurutnya sangat berdekatan. Makalahnya ditutup dengan dua kalimat pendek. Energi alam semesta tetap. Entropi alam semesta menuju maksimum.

*Pelajaran untuk kita.* Nama datang sesudah gunanya jelas. Ketika menemukan kombinasi besaran yang terus muncul dalam hitunganmu, periksalah apakah ia menyimpan sesuatu yang layak diikuti.
:::

### Mengapa dibagi suhu

Persamaan (7.8) mengatakan bahwa satu joule yang masuk ke benda dingin menaikkan entropi lebih banyak daripada satu joule yang masuk ke benda panas. Bayangkan seorang tamu yang masuk ke ruang baca yang hening, lalu tamu yang sama masuk ke pasar yang ramai. Tambahan keributannya sama, tetapi perbedaannya jauh lebih terasa di ruang baca. Perumpamaan ini hanya pengantar. Pada 7.9 kita akan menghitung sendiri mengapa tambahan energi yang sama membuka lebih banyak kemungkinan pada benda dingin.

::: {.contoh}
**Contoh 7.21 · Es yang mencair perlahan**

Sebanyak 100 g es pada 0 °C mencair di dalam ruangan yang suhunya hanya sedikit di atas 0 °C. Berapa perubahan entropinya? $\Delta_\text{fus}H = 6{,}01$ kJ mol⁻¹.

**Perkiraan.** Kalor masuk ke es, jadi entropinya naik. Kalornya sekitar 33 kJ dan suhunya sekitar 270 K, sehingga hasilnya sedikit di atas 120 J K⁻¹.

**Penyelesaian.** Pada 0 °C es dan air setimbang. Sedikit saja perubahan suhu ruangan dapat membalik arahnya, sehingga peleburan yang lambat ini reversibel. Suhunya tetap dan dapat dikeluarkan dari integral.

$$
\Delta S = \frac{q_\text{rev}}{T} = \frac{(100/18{,}02)(6\,010\ \text{J})}{273{,}15\ \text{K}} = +122\ \text{J K}^{-1} .
$$

**Memahami hasil.** Pembagian langsung diperbolehkan karena dua syarat terpenuhi, yaitu prosesnya reversibel dan suhunya tetap. Bila es itu ditaruh di dapur 30 °C, entropi esnya tetap naik 122 J K⁻¹ karena keadaan awal dan akhirnya sama. Yang berbeda adalah apa yang terjadi pada dapur.
:::

Kedua balok kita tidak memenuhi syarat kedua, karena suhunya terus berubah. Untuk benda seperti itu, kalor yang masuk pada setiap langkah kecil adalah $C\,dT$, dan

$$
\Delta S = \int_{T_1}^{T_2}\frac{C\,dT}{T} = C\ln\frac{T_2}{T_1} \qquad (C\ \text{tetap}) .
$$

::: {.contoh}
**Contoh 7.22 · Entropi kedua balok**

Hitung perubahan entropi setiap balok ketika suhunya berubah dari 400 K dan 300 K menjadi 350 K. Kapasitas kalor masing-masing 500 J K⁻¹.

**Perkiraan.** Kedua balok bertukar 25 kJ. Balok dingin menerimanya pada suhu rata-rata sekitar 325 K dan balok panas melepaskannya pada sekitar 375 K. Kenaikannya kira-kira 77 J K⁻¹ dan penurunannya kira-kira 67 J K⁻¹.

**Rencana.** Perpindahan kalor di antara kedua balok tidak reversibel. Kita ganti dengan pemanasan dan pendinginan yang sangat lambat, masing-masing dengan serangkaian reservoir yang suhunya hanya sedikit berbeda dari balok. Keadaan awal dan akhir setiap balok tidak berubah oleh penggantian ini.

**Penyelesaian.**

$$
\Delta S_\text{dingin} = 500\ln\frac{350}{300} = +77{,}08\ \text{J K}^{-1} , \qquad \Delta S_\text{panas} = 500\ln\frac{350}{400} = -66{,}77\ \text{J K}^{-1} .
$$

Jumlahnya $+10{,}31$ J K⁻¹.

**Memahami hasil.** Akhirnya kita mempunyai angka yang membedakan kedua film. Energi yang dilepaskan satu balok sama dengan yang diterima balok lain, tetapi entropinya tidak. Pada film mundur semua tanda berbalik, dan jumlahnya menjadi −10,31 J K⁻¹. Pertanyaan berikutnya, apakah tanda jumlah itu memang selalu positif untuk film yang asli?
:::

### Membaca siklus pada diagram suhu dan entropi

Karena $dq_\text{rev} = T\,dS$, kalor reversibel adalah luas di bawah kurva suhu terhadap entropi, sama seperti kerja adalah luas di bawah kurva tekanan terhadap volume. Pada diagram ini siklus Carnot menjadi persegi panjang. Langkah isotermal mendatar, dan langkah adiabatik reversibel tegak karena entropinya tetap.

::: {.contoh}
**Contoh 7.23 · Efisiensi dari sebuah persegi panjang**

Baca kalor masuk, kalor buangan, dan kerja siklus Contoh 7.9 dari Gambar 7.9.

**Perkiraan.** Luas pada diagram ini bersatuan K × J K⁻¹, yaitu joule. Ketiga luasnya harus cocok dengan tabel siklus.

**Penyelesaian.** Lebar persegi panjangnya 5,76 J K⁻¹. Luas di bawah sisi atas $500 \times 5{,}763 = 2\,881$ J, yaitu $q_\text{h}$. Luas di bawah sisi bawah $300 \times 5{,}763 = 1\,729$ J, yaitu $|q_\text{c}|$. Luas di antara keduanya $200 \times 5{,}763 = 1\,153$ J, yaitu kerja bersih. Efisiensinya $200/500 = 0{,}400$.

**Memahami hasil.** Lebar persegi panjang tidak memengaruhi efisiensi. Mesin yang lebih besar mempunyai persegi panjang lebih lebar, dan semua luasnya membesar bersama. Yang menentukan hanya letak sisi atas dan sisi bawah. Gas diatomik pada Contoh 7.10 menghasilkan persegi panjang yang persis sama.
:::

![Gambar 7.9 Siklus Carnot Contoh 7.9 pada diagram suhu terhadap entropi. Entropi dihitung dari keadaan A. Daerah hijau adalah kerja bersih, dan daerah jingga di bawahnya adalah kalor yang dibuang ke reservoir dingin.](fig/ts.png){width=70%}

::: {.awas}
**Kalor yang masuk belum tentu kalor reversibel.** Persamaan (7.8) meminta $q_\text{rev}$. Membagi kalor sebenarnya dengan suhu memberi perubahan entropi sistem hanya bila prosesnya reversibel. Untuk proses lain, carilah lintasan reversibel di antara keadaan yang sama, seperti pada Contoh 7.22. Bab 8 seluruhnya tentang keterampilan ini.
:::

::: {.kuis}
**Kuis cepat 7.6** Gas ideal dimampatkan secara adiabatik dan reversibel. Suhunya naik dan volumenya turun. Berapa perubahan entropinya? Jelaskan mengapa kedua perubahan itu dapat saling menghapus.
:::

## 7.7 Ketaksamaan Clausius

Entropi kedua balok naik pada film yang asli. Untuk mengetahui apakah itu kebetulan, kita kembali ke mesin, karena batas Carnot sudah memuat jawabannya.

Mesin apa pun yang bekerja di antara dua reservoir tidak dapat lebih efisien daripada mesin Carnot. Jadi

$$
1 - \frac{|q_\text{c}|}{q_\text{h}} \le 1 - \frac{T_\text{c}}{T_\text{h}} ,
$$

dan setelah disusun ulang dengan $q_\text{c}$ yang negatif, $q_\text{h}/T_\text{h} + q_\text{c}/T_\text{c} \le 0$. Tanda sama berlaku untuk mesin reversibel. Suhu yang muncul di sini adalah suhu reservoir, yaitu suhu di tempat kalor memasuki mesin. Untuk siklus yang bertukar kalor dengan banyak reservoir, hubungan itu menjadi $\oint dq/T \le 0$.

Sekarang susun siklus yang terdiri atas dua bagian. Sistem pergi dari keadaan 1 ke keadaan 2 lewat proses sembarang yang mungkin tidak reversibel, lalu pulang lewat lintasan reversibel. Bagian pulang menyumbang $-\Delta S$, sehingga jumlah seluruhnya $\int dq/T - \Delta S \le 0$. Pindahkan satu suku, dan kita memperoleh hasil yang paling banyak dipakai di bab ini.

::: {.inti}
$$
\Delta S \ge \int\frac{dq}{T} \qquad \text{(7.9)}
$$
**Ketaksamaan Clausius.** *dq* adalah kalor yang benar-benar masuk dan *T* suhu di batas tempat kalor itu masuk. Tanda sama berlaku untuk proses reversibel, dan tanda lebih besar untuk proses tak reversibel.
:::

Untuk sistem terisolasi, tidak ada kalor yang melewati batas. Ruas kanan menjadi nol dan

$$
\Delta S_\text{terisolasi} \ge 0 . \qquad \text{(7.10)}
$$

Entropi sistem terisolasi tidak pernah berkurang. Inilah hukum kedua dalam bentuk yang dapat membedakan kedua film. Kotak berisi dua balok itu terisolasi. Film asli memberi +10,31 J K⁻¹ dan boleh terjadi. Film mundur memberi −10,31 J K⁻¹ dan terlarang.

::: {.contoh}
**Contoh 7.24 · Seratus joule, dua arah**

Kembali ke Contoh 7.1. Lengkapi neraca energinya dengan neraca entropi. Karena hanya 100 J yang berpindah, suhu kedua balok boleh dianggap tetap 400 K dan 300 K.

**Perkiraan.** Penurunan entropi balok panas lebih kecil karena pembaginya lebih besar.

**Penyelesaian.**

| | Δ*S* balok panas | Δ*S* balok dingin | Jumlah |
|---|---:|---:|---:|
| Film asli (J K⁻¹) | $-100/400 = -0{,}250$ | $+100/300 = +0{,}333$ | $+0{,}083$ |
| Film mundur (J K⁻¹) | $+0{,}250$ | $-0{,}333$ | $-0{,}083$ |

**Memahami hasil.** Kalor yang sama menjadi dua angka yang berbeda setelah dibagi suhu, dan perbedaan itulah yang mencatat arah. Pada film mundur jumlahnya negatif, sehingga perpindahan ini tidak dapat terjadi sendiri. Pernyataan Clausius tentang kalor dari dingin ke panas sekarang menjadi akibat dari persamaan (7.10). Bila kedua balok bersuhu sama, jumlahnya nol ke arah mana pun, dan tidak ada arah yang diutamakan.
:::

Pemeriksaan yang sama dapat dipakai untuk mesin. Zat kerja kembali ke keadaan semula, jadi cukup menjumlahkan entropi kedua reservoir.

::: {.contoh}
**Contoh 7.25 · Memeriksa mesin dengan satu penjumlahan**

Tiga mesin menerima 1 000 J per siklus dari reservoir 500 K dan membuang sisanya ke reservoir 300 K. Kerjanya berturut-turut 300, 400, dan 450 J. Hitung perubahan entropi total untuk masing-masing.

**Perkiraan.** Mesin Carnot di antara kedua suhu ini menghasilkan 400 J, sehingga mesin kedua seharusnya memberi nol.

**Penyelesaian.** Reservoir panas selalu kehilangan $1\,000/500 = 2{,}000$ J K⁻¹. Reservoir dingin menerima 700, 600, atau 550 J.

| Kerja (J) | Δ*S* reservoir dingin | Δ*S* total | Penilaian |
|---:|---:|---:|---|
| 300 | +2,333 | +0,333 | mungkin, tak reversibel |
| 400 | +2,000 | 0 | batas, reversibel |
| 450 | +1,833 | −0,167 | mustahil |

**Memahami hasil.** Mesin ketiga adalah mesin R dari Contoh 7.6. Dahulu kita memerlukan mesin Carnot pembanding untuk menolaknya. Sekarang cukup satu baris. Kita juga melihat mengapa kalor harus dibuang. Kalor dari reservoir panas membawa entropi masuk ke mesin, dan entropi itu harus dikeluarkan supaya mesin kembali ke keadaan semula. Kerja tidak membawa entropi, sehingga satu-satunya jalan keluar adalah kalor.
:::

### Sistem yang tidak terisolasi

Gelas kimia di meja laboratorium bertukar kalor dengan udara. Persamaan (7.10) tetap dapat dipakai asalkan kita mengurung sistem bersama lingkungannya. Gabungan keduanya terisolasi, sehingga

$$
\Delta S_\text{total} = \Delta S_\text{sistem} + \Delta S_\text{lingkungan} \ge 0 . \qquad \text{(7.11)}
$$

Lingkungan yang besar bersuhu tetap menerima kalor tanpa berubah suhu. Bagi lingkungan, tidak ada bedanya apakah kalor itu datang dari proses yang reversibel atau tidak, sehingga

$$
\Delta S_\text{lingkungan} = \frac{q_\text{lingkungan}}{T} = -\frac{q_\text{sistem}}{T} . \qquad \text{(7.12)}
$$

Pada tekanan tetap tanpa kerja selain pemuaian, $q_\text{sistem} = \Delta H$. Proses eksotermik menaikkan entropi lingkungan dan proses endotermik menurunkannya.

::: {.contoh}
**Contoh 7.26 · Mengapa kompres dingin bekerja**

Amonium nitrat yang larut dalam air menyerap kalor, $\Delta H = +25{,}7$ kJ mol⁻¹. Entropi campurannya naik 108,7 J K⁻¹ mol⁻¹. Tunjukkan bahwa pelarutan ini spontan pada 25 °C.

**Perkiraan.** Lingkungan kehilangan 25,7 kJ pada sekitar 300 K, sehingga entropinya turun sekitar 86 J K⁻¹. Penurunan itu lebih kecil daripada 108,7.

**Penyelesaian.** $\Delta S_\text{lingkungan} = -25\,700/298{,}15 = -86{,}2$ J K⁻¹ mol⁻¹, dan $\Delta S_\text{total} = 108{,}7 - 86{,}2 = +22{,}5$ J K⁻¹ mol⁻¹.

**Memahami hasil.** Pada akhir Bab 6 kita melihat bahwa ada proses yang menyerap kalor dan ada yang melepaskannya, dan keduanya sama-sama memenuhi hukum pertama. Sekarang jelas mengapa keduanya dapat berlangsung sendiri. Kalor hanya menentukan bagian lingkungan. Sistem menyumbang bagiannya sendiri, dan arah proses ditentukan oleh jumlahnya.
:::

::: {.awas}
**Entropi sistem boleh turun.** Air membeku, uap mengembun, dan gas dimampatkan, semuanya dengan entropi sistem yang berkurang. Hukum kedua hanya melarang penurunan pada **jumlah** sistem dan lingkungan. Sebelum menyebut suatu proses mustahil, periksalah apakah entropi yang kamu hitung mencakup keduanya.
:::

::: {.contoh}
**Contoh 7.27 · Membuat es tanpa melanggar aturan**

Pembeku nyata dengan COP 3,0 mengubah 1,00 kg air 0 °C menjadi es 0 °C dan membuang kalornya ke dapur 25 °C. Hitung perubahan entropi air, dapur, dan jumlahnya. Entalpi peleburan es 334 kJ untuk satu kilogram.

**Perkiraan.** Dapur menerima kalor dari air ditambah kerja kompresor. Dapur memang lebih hangat sehingga pembaginya lebih besar, tetapi kalornya sepertiga lebih banyak.

**Penyelesaian.** Air kehilangan $334\,000/273{,}15 = 1\,221$ J K⁻¹. Kerja kompresor $334/3{,}0 = 111$ kJ, jadi dapur menerima 445 kJ dan entropinya naik $445\,000/298{,}15 = 1\,492$ J K⁻¹. Zat di dalam pipa kembali ke keadaan semula. Jumlahnya $+271$ J K⁻¹.

**Memahami hasil.** Molekul air menjadi jauh lebih teratur, dan keteraturan itu dibayar di dapur. Tanpa kerja kompresor, dapur hanya menerima 334 kJ dan entropinya naik 1 119 J K⁻¹, tidak cukup untuk menutup 1 221 J K⁻¹. Kerja paling sedikit yang membuat jumlahnya nol adalah 30,5 kJ, angka yang sudah kita temui pada Contoh 7.18.
:::

### Setimbang berarti entropinya sudah di puncak

Bila entropi sistem terisolasi terus naik selama ada perubahan, perubahan harus berhenti ketika entropinya tidak dapat naik lagi. Kita dapat melihatnya pada kedua balok.

::: {.contoh}
**Contoh 7.28 · Di mana kedua balok berhenti?**

Bayangkan kedua balok dihentikan pada berbagai pembagian energi. Balok kiri bersuhu $T_1$ dan balok kanan $T_2 = 700\ \text{K} - T_1$ karena energinya tetap. Hitung entropi total terhadap keadaan awal untuk $T_1$ = 400, 380, 360, 350, dan 340 K.

**Perkiraan.** Awal film dan film mundur sama-sama jauh dari akhir yang teramati, jadi puncaknya kita duga di 350 K.

**Penyelesaian.** Jumlahkan kedua balok,

$$
\Delta S = 500\ln\frac{T_1}{400} + 500\ln\frac{700 - T_1}{300} .
$$

| $T_1$ (K) | 400 | 380 | 360 | 350 | 340 |
|---|---:|---:|---:|---:|---:|
| Δ*S* (J K⁻¹) | 0 | 6,62 | 9,90 | 10,31 | 9,90 |

**Memahami hasil.** Puncaknya tepat di 350 K, ketika kedua suhu sama. Kita tidak memasukkan gagasan bahwa suhu harus menjadi sama. Gagasan itu keluar sendiri dari entropi terbesar. Dari kedua sisi puncak, perubahan hanya dapat berjalan menuju puncak. Di puncaknya kurva mendatar, sehingga perpindahan kalor yang sangat kecil tidak mengubah entropi total. Itulah ciri kesetimbangan.
:::

![Gambar 7.10 Entropi total kedua balok terhadap suhu balok kiri, dihitung dengan rumus pada Contoh 7.28. Panah menunjukkan arah yang diizinkan. Kurva mencapai puncak ketika kedua suhu sama.](fig/puncak.png){width=74%}

::: {.kuis}
**Kuis cepat 7.7** Air pada −10 °C membeku dan entropinya turun. Dari mana datangnya kenaikan yang membuat entropi total tetap positif? Apa yang berubah bila lingkungannya bersuhu +10 °C?
:::
