## 6.9 Neraca aliran tunak dan Joule–Thomson

Di akhir Bab 4 kita meninggalkan dua termometer pada sebuah pipa. Nitrogen mengalir melalui katup dari 10 bar ke 1 bar. Termometer di sisi masuk membaca 298,15 K, dan di sisi keluar 296,23 K. Pipanya dibungkus rapat sehingga tidak ada kalor yang keluar. Tidak ada poros yang diputar. Lalu apa yang membuat nitrogen mendingin?

Selama ini sistem kita berupa sejumlah zat yang tetap. Di pipa, zat terus masuk dan keluar, sehingga lebih mudah mengamati sebuah **ruang** daripada mengikuti gasnya. Gambarlah batas di sekeliling katup, dari satu termometer ke termometer lain (Gambar 6.17). Setelah aliran berjalan cukup lama, tidak ada yang berubah lagi di dalam ruang itu. Jumlah zat yang masuk sama dengan yang keluar, dan energi di dalamnya tetap. Keadaan ini disebut **aliran tunak**.

![Gambar 6.17 Batas di sekeliling katup. Setiap mol yang masuk didorong oleh gas di belakangnya, dan setiap mol yang keluar mendorong gas di depannya. Bandingkan suhu di kedua sisi. Sketsa dengan data nitrogen.](fig/katup.png){width=84%}

Energi yang masuk ke ruang tunak harus sama dengan yang keluar. Setiap mol yang melintasi batas membawa energi dalamnya, energi geraknya, dan energi karena ketinggiannya. Ia juga didorong masuk oleh gas di belakangnya, dan di 6.1 kita sudah menghitung kerja aliran itu, yaitu $pV_\text{m}$. Jumlah $U_\text{m} + pV_\text{m}$ adalah entalpi. Untuk satu kilogram zat yang mengalir,

::: {.inti}
$$
q + w_\text{poros} = \Delta h + \tfrac12\Delta(v^2) + g\,\Delta z \qquad \text{(aliran tunak, satu masukan dan satu keluaran)} \qquad \text{(6.20)}
$$

Huruf kecil *h* berarti entalpi per kilogram, *v* kecepatan aliran, dan *z* ketinggian. Kerja aliran sudah termasuk di dalam *h*, sehingga $w_\text{poros}$ hanya memuat kerja dari pompa, turbin, atau pengaduk.
:::

Persamaan ini berlaku untuk semua alat pada aliran tunak. Yang membedakan alat satu dengan yang lain hanyalah suku mana yang boleh dicoret. Mencoret suku harus disertai alasan.

| Alat | Yang biasanya diabaikan | Yang tersisa |
|---|---|---|
| Pemanas, pendingin | kerja poros, energi gerak, ketinggian | $q = \Delta h$ |
| Turbin, kompresor | kalor, energi gerak, ketinggian | $w_\text{poros} = \Delta h$ |
| Pancaran (*nozzle*) | kalor, kerja poros, ketinggian | $\tfrac12\Delta(v^2) = -\Delta h$ |
| Katup, sumbat berpori | semuanya | $\Delta h = 0$ |

::: {.contoh}
**Contoh 6.60 · Kapan kecepatan dan ketinggian boleh dilupakan**

Nitrogen di dalam pipa dipercepat dari hampir diam menjadi 10 m s⁻¹ sambil naik 5 m. Berapa kelvin pengaruh masing-masing terhadap suhunya? $c_p = 1\,041$ J kg⁻¹ K⁻¹. Pada kecepatan berapa pengaruhnya mencapai 1 K?

**Perkiraan.** $\tfrac12 v^2$ pada 10 m s⁻¹ sebesar 50 J kg⁻¹, dan kapasitas kalornya seribu. Jadi beberapa perseratus kelvin.

**Penyelesaian.** Energi geraknya $\tfrac12(10)^2 = 50$ J kg⁻¹, setara 0,048 K. Ketinggian memberi $9{,}81 \times 5 = 49$ J kg⁻¹, setara 0,047 K. Untuk 1 K diperlukan $v = \sqrt{2(1\,041)} = 46$ m s⁻¹.

**Memahami hasil.** Pada percobaan katup, penurunan 1,92 K jauh lebih besar daripada kedua pengaruh itu, asalkan pipanya cukup lebar. Bila sisi keluarnya sempit dan gasnya melesat di atas 50 m s⁻¹, sebagian pendinginan yang terbaca hanyalah entalpi yang berubah menjadi gerak.
:::

::: {.contoh}
**Contoh 6.61 · Pemanas air mandi**

Air mengalir 2,0 L setiap menit melalui pemanas listrik dan naik dari 25 ke 40 °C. Berapa daya yang diperlukan?

**Perkiraan.** Dua liter setiap menit berarti 33 g setiap detik. Menaikkan 15 K memerlukan sekitar 2 kW.

**Penyelesaian.** Batas dipasang mengelilingi air di dalam pemanas, sehingga kawat pemanas memberi kalor. Dengan $q = \Delta h = c_p\Delta T$, dayanya $(0{,}0333\ \text{kg s}^{-1})(4\,184)(15) = 2{,}1$ kW.

**Memahami hasil.** Bila batasnya digambar di luar kawat, energi yang melintas disebut kerja listrik. Angkanya tetap 2,1 kW. Rumah dengan daya listrik 900 W tidak dapat memakai pemanas seperti ini, dan karena itu dijual pemanas yang mengumpulkan air panas di tangki sedikit demi sedikit.
:::

::: {.contoh}
**Contoh 6.62 · Kerja dari uap**

Uap 400 °C dan 40 bar, $h = 3\,214$ kJ kg⁻¹, masuk ke turbin yang terisolasi. Di keluaran $h = 2\,345$ kJ kg⁻¹. Alirannya 5,0 kg s⁻¹. Kecepatan uapnya 50 m s⁻¹ di masukan dan 150 m s⁻¹ di keluaran. Berapa daya porosnya? Berapa pengaruh energi gerak?

**Perkiraan.** Entalpi turun hampir 900 kJ setiap kilogram, jadi dayanya sekitar 4 MW.

**Penyelesaian.** $\Delta h = -869$ kJ kg⁻¹ dan $\tfrac12\Delta(v^2) = \tfrac12(150^2 - 50^2) = 10\,000$ J kg⁻¹ = 10 kJ kg⁻¹. Maka $w_\text{poros} = -859$ kJ kg⁻¹ dan dayanya 4,3 MW.

**Memahami hasil.** Tanda negatif berarti energi meninggalkan uap. Energi gerak hanya mengurangi hasil sekitar 1%. Seberapa rendah entalpi keluaran dapat turun tidak ditentukan oleh hukum pertama, dan pertanyaan itu menjadi awal Bab 7.
:::

::: {.contoh}
**Contoh 6.63 · Nitrogen yang melesat**

Nitrogen 300 K dan 5,0 bar memuai melalui pancaran yang halus sampai 1,0 bar, dan suhunya turun menjadi 189 K. Berapa kecepatan keluarnya bila kecepatan masuknya kecil? $c_p = 1\,041$ J kg⁻¹ K⁻¹.

**Perkiraan.** Entalpi turun lebih dari 100 kJ kg⁻¹. Akar dari dua kali angka itu sekitar 480 m s⁻¹.

**Penyelesaian.** $v = \sqrt{2(1\,041)(111)} = 481$ m s⁻¹.

**Memahami hasil.** Tekanan awal dan akhirnya mirip dengan yang ada di katup, tetapi suhunya turun lebih dari 100 K. Di pancaran, entalpi berubah menjadi gerak yang teratur. Di katup, gerak itu langsung teraduk menjadi gerak acak lagi, sehingga entalpinya kembali. Perbedaan antara "teratur" dan "teraduk" ini akan sangat penting mulai Bab 7.
:::

### Kembali ke dua termometer

Sekarang terapkan (6.20) pada katup. Tidak ada kalor karena pipanya terbungkus. Tidak ada kerja poros. Pipanya mendatar dan lebar, sehingga kecepatan dan ketinggian tidak berpengaruh. Yang tersisa hanya satu pernyataan,

$$
H_\text{m}(\text{keluar}) = H_\text{m}(\text{masuk}) . \qquad \text{(6.21)}
$$

Suhu tidak disebut di sana. Untuk gas ideal entalpi hanya bergantung pada suhu, sehingga suhu kedua sisi harus sama. Termometer kita membaca suhu yang berbeda. Jadi nitrogen pada 10 bar bukan gas ideal, dan perbedaan suhu itu adalah alat ukur yang peka untuk tarikan antarmolekulnya.

Apa yang sebenarnya terjadi pada energinya? Persamaan keadaan nitrogen yang teliti memberi angka berikut untuk satu mol.

| | Masuk, 10 bar | Keluar, 1 bar | Perubahan |
|---|---:|---:|---:|
| Suhu (K) | 298,15 | 296,23 | −1,92 |
| $pV_\text{m}$ (J mol⁻¹) | 2 474,6 | 2 462,5 | −12,1 |
| $U_\text{m}$ (J mol⁻¹) | 6 133,2 | 6 145,3 | +12,1 |
| $H_\text{m}$ (J mol⁻¹) | 8 607,8 | 8 607,8 | 0 |

Titik nol *U* pada tabel itu sembarang. Perhatikan baris ketiga. Energi dalam nitrogen **naik**, padahal suhunya turun!

::: {.contoh}
**Contoh 6.64 · Suhu turun, energi dalam naik**

Jelaskan tabel di atas. Pakai $C_{V,\text{m}} = 20{,}8$ J K⁻¹ mol⁻¹ untuk menaksir berapa energi gerak molekul yang hilang, lalu hitung energi yang tersimpan dalam jarak antarmolekul.

**Perkiraan.** Penurunan 1,92 K mengambil sekitar 40 J dari gerak molekul. Karena *U* tetap naik, ada bagian lain yang bertambah lebih dari 40 J.

**Penyelesaian.** Gas di belakang mendorong satu mol nitrogen masuk dengan kerja 2 474,6 J, dan nitrogen itu mendorong gas di depannya dengan kerja 2 462,5 J. Selisihnya 12,1 J tertinggal sebagai kenaikan *U*.

Bagian gerak berubah sebesar $20{,}8 \times (-1{,}92) = -39{,}9$ J. Supaya jumlahnya +12,1 J, energi karena tarikan antarmolekul harus naik $12{,}1 + 39{,}9 = 52{,}0$ J.

**Memahami hasil.** Molekul pada 1 bar terpisah lebih jauh daripada pada 10 bar. Menjauhkan mereka dari tarikan tetangganya memerlukan 52 J per mol. Dua belas joule dibayar oleh kerja aliran, dan 40 J diambil dari gerak molekul itu sendiri. Itulah jawaban teka-teki Bab 4. Tidak ada energi yang hilang. Nitrogen mendingin karena ia membayar jarak dengan kecepatannya.
:::

Lihatlah juga apa yang akan salah bila kita mengira energi dalamnya tetap, seperti pada pemuaian ke ruang hampa di 5.8. Di sana gas tidak didorong dan tidak mendorong apa pun, sehingga *U* tetap. Di katup, gas selalu mempunyai tetangga di belakang dan di depan, sehingga yang tetap adalah *H*.

### Koefisien Joule–Thomson

Pada 1850-an James Joule dan William Thomson mengganti katup dengan sumbat berpori agar alirannya halus, lalu mengukur suhu di kedua sisinya untuk berbagai gas. Hasilnya diringkas dengan satu koefisien, yaitu perubahan suhu setiap satuan tekanan pada entalpi tetap.

$$
\mu_\text{JT} = \left(\frac{\partial T}{\partial p}\right)_H . \qquad \text{(6.22)}
$$

Karena tekanan turun di katup, koefisien **positif** berarti gas mendingin dan koefisien **negatif** berarti gas menghangat.

Tabel 6.5 · Koefisien Joule–Thomson pada 298 K dan 1 bar

| Gas | $\mu_\text{JT}$ (K bar⁻¹) | Suhu balik pada tekanan rendah (K) |
|---|---:|---:|
| CO₂ | +1,09 | ≈ 1 350 |
| CH₄ | +0,44 | ≈ 980 |
| Ar | +0,37 | 763 |
| O₂ | +0,27 | 757 |
| N₂ | +0,215 | 608 |
| H₂ | −0,030 | 201 |
| He | −0,063 | 46 |

Suhu balik, yang juga disebut suhu inversi, adalah suhu ketika koefisien itu berganti tanda. Di atasnya tolakan antarmolekul lebih menentukan daripada tarikan. Hidrogen dan helium sudah melewati suhu baliknya pada suhu kamar, sehingga keduanya menghangat di katup. Nilai untuk CH₄ dan CO₂ berada di luar atau di tepi rentang data, jadi hanya taksiran.

![Gambar 6.18 Perubahan suhu lima gas yang melewati katup dari berbagai tekanan ke 1 bar, mulai dari 298 K. Garis putus-putus adalah taksiran $\mu_\text{JT}\Delta p$ untuk N₂. Dihitung pada entalpi tetap dari persamaan keadaan acuan.](fig/jt.png){width=80%}

::: {.contoh}
**Contoh 6.65 · Nitrogen dan helium melewati katup yang sama**

Taksir suhu keluar N₂ dan He dari 298 K bila tekanan turun dari 200 ke 1 bar. Bandingkan dengan hitungan pada entalpi tetap, yaitu 267 K dan 311 K.

**Perkiraan.** Nitrogen mendingin sekitar 40 K, dan helium menghangat belasan kelvin.

**Penyelesaian.** N₂: $\Delta T \approx 0{,}215 \times (-199) = -43$ K, menjadi 255 K. He: $-0{,}063 \times (-199) = +12{,}5$ K, menjadi 311 K.

**Memahami hasil.** Untuk helium taksiran itu tepat. Untuk nitrogen ia terlalu besar 12 K, sebab pada tekanan tinggi molekulnya sudah berdesakan dan tolakan mulai mengurangi pendinginan. Pada 200 bar koefisiennya tinggal 0,07 K bar⁻¹. Koefisien di tabel adalah kemiringan di satu titik, dan hanya boleh dikalikan dengan perubahan tekanan yang kecil.
:::

Titik-titik ketika $\mu_\text{JT} = 0$ membentuk sebuah kurva pada bidang tekanan dan suhu, yang disebut **kurva inversi**. Di dalamnya gas mendingin dan di luarnya gas menghangat (Gambar 6.19). Untuk nitrogen kurva itu menutup di sekitar 390 bar. Di atas tekanan tersebut katup selalu menghangatkan nitrogen.

![Gambar 6.19 Kurva inversi nitrogen. Titik-titiknya tempat $\mu_\text{JT} = 0$. Tandai 298 K, lalu ikuti ke kanan sampai keluar dari daerah pendinginan. Dihitung dari persamaan keadaan acuan (CoolProp).](fig/inversi.png){width=72%}

Bab 9 akan menurunkan koefisien ini dari volume dan pemuaian termal, sehingga ia dapat dihitung tanpa sumbat berpori.

### Katup yang bekerja untuk kita

::: {.contoh}
**Contoh 6.66 · Apa yang dilakukan katup di dalam kulkas?**

Zat pendingin R-134a berupa cairan jenuh 30 °C dan 7,70 bar, dengan $h = 241{,}7$ kJ kg⁻¹. Setelah katup, tekanannya 2,01 bar dan suhunya −10 °C. Pada keadaan itu cairan jenuh mempunyai $h = 186{,}7$ dan uap jenuh 392,7 kJ kg⁻¹. Berapa bagian yang menjadi uap? Berapa kalor yang diserap setiap kilogram bila sisanya diuapkan di ruang beku?

**Perkiraan.** Pendinginan 40 K memerlukan sekitar 55 kJ kg⁻¹, sedangkan penguapan menyediakan 206 kJ kg⁻¹. Kira-kira seperempatnya harus menguap.

**Penyelesaian.** Entalpi tetap, jadi $241{,}7 = (1 - x)(186{,}7) + x(392{,}7)$ dan $x = 55{,}0/206{,}0 = 0{,}27$. Kalor yang diserap di ruang beku $392{,}7 - 241{,}7 = 151{,}0$ kJ kg⁻¹.

**Memahami hasil.** Suhunya turun 40 K dalam sekejap tanpa kalor keluar. Sebagian cairan menguap dan mengambil kalor dari sisanya. Pendinginan di katup kulkas karena itu terutama pendinginan karena penguapan, jauh lebih kuat daripada efek pada gas.
:::

::: {.contoh}
**Contoh 6.67 · Salju dari tabung pemadam**

Tabung pemadam menyimpan CO₂ cair pada 25 °C dan 64 bar. Cairan itu keluar melalui katup ke udara dan sebagian menjadi padat pada −78,5 °C. Terhadap titik nol yang sama, entalpi cairan 12,1 dan gas pada −78,5 °C 18,6 kJ mol⁻¹. Entalpi penyubliman CO₂ 25,2 kJ mol⁻¹. Berapa bagian yang menjadi salju CO₂?

**Perkiraan.** Entalpi campuran harus tetap 12,1. Gas saja terlalu tinggi 6,5 kJ, dan setiap mol padatan menurunkan 25,2 kJ. Jadi sekitar seperempat.

**Penyelesaian.** $12{,}1 = 18{,}6 - 25{,}2y$, sehingga $y = 0{,}26$.

**Memahami hasil.** Dari tabung 5 kg terbentuk paling banyak sekitar 1,3 kg salju kering. Hitungan ini mengabaikan energi gerak semburan dan kalor dari corong, sehingga jumlah nyatanya lebih sedikit. Corongnya dapat jauh di bawah titik beku air, dan karena itu tangan tidak boleh memegang bagian logamnya.
:::

::: {.contoh}
**Contoh 6.68 · Berapa udara yang menjadi cair?**

Nitrogen 300 K dan 200 bar masuk ke penukar kalor, didinginkan oleh gas yang kembali, lalu melewati katup ke 1 atm. Sebagian menjadi cair dan diambil. Sisanya kembali dan keluar pada 300 K. Entalpinya, dalam kJ kg⁻¹, 279,1 (300 K, 200 bar), 311,2 (300 K, 1 atm), dan −122,0 (cairan jenuh 1 atm). Berapa bagian yang mencair? Batas sistem mengelilingi penukar kalor, katup, dan penampung.

**Perkiraan.** Pendinginan satu kali lewat katup kecil, jadi hanya beberapa persen yang mencair.

**Penyelesaian.** Tidak ada kalor dan kerja poros yang melintasi batas. Satu kilogram masuk, *y* keluar sebagai cairan, dan $1 - y$ sebagai gas.

$$
279{,}1 = y(-122{,}0) + (1 - y)(311{,}2) \quad\Longrightarrow\quad y = \frac{32{,}1}{433{,}2} = 0{,}074 .
$$

**Memahami hasil.** Sekitar 7% setiap putaran. Perhatikan bahwa kita tidak memerlukan suhu di dalam alat. Batas yang dipilih dengan baik menyembunyikan semua yang rumit. Yang memungkinkan pencairan adalah selisih entalpi gas pada 200 bar dan 1 atm di suhu kamar, 32 kJ kg⁻¹. Untuk helium selisih itu berbalik tanda, sehingga helium harus didinginkan dahulu di bawah suhu baliknya.
:::

::: {.contoh}
**Contoh 6.69 · Mengukur kebasahan uap dengan katup**

Uap di pipa 10 bar membawa sedikit tetes air. Sebagian kecil dialirkan melalui katup ke 1 bar, dan suhunya di sana 120 °C, dengan $h = 2\,716{,}6$ kJ kg⁻¹. Pada 10 bar, entalpi cairan jenuh 762,5 dan uap jenuh 2 777,1 kJ kg⁻¹. Berapa bagian massa yang berupa uap?

**Perkiraan.** Entalpinya sedikit di bawah uap jenuh, jadi uapnya sekitar 97%.

**Penyelesaian.** $x = (2\,716{,}6 - 762{,}5)/(2\,777{,}1 - 762{,}5) = 0{,}970$.

**Memahami hasil.** Suhu dan tekanan di pipa 10 bar tidak dapat memberi tahu berapa banyak tetes yang ada, karena keduanya sama untuk campuran apa pun. Katup memindahkan uap itu ke daerah satu fase, dan di sana termometer kembali berbicara. Cara ini gagal bila uapnya terlalu basah sehingga masih ada tetes pada 1 bar.
:::

::: {.contoh}
**Contoh 6.70 · Hidrogen yang bocor dan katanya menyala sendiri**

Sering dikatakan bahwa hidrogen bertekanan tinggi yang bocor memanas karena efek Joule–Thomson sampai menyala. Hitungan pada entalpi tetap dari 298 K memberi suhu keluar 305 K untuk 200 bar dan 329 K untuk 700 bar. Hidrogen di udara memerlukan suhu sekitar 850 K untuk menyala sendiri. Nilailah pernyataan itu.

**Penyelesaian.** Kenaikannya 7 K dan 31 K, sedangkan yang diperlukan lebih dari 500 K. Efek Joule–Thomson tidak dapat menjelaskannya sendirian.

**Memahami hasil.** Kebocoran hidrogen memang pernah menyala tanpa sumber api yang jelas. Penjelasan yang diteliti meliputi gelombang kejut yang memanaskan udara di depan semburan, percikan listrik statis, dan permukaan panas. Hidrogen menyala oleh percikan yang sangat lemah, sehingga hidrogen tetap harus ditangani dengan sangat hati-hati. Tanda suatu efek tidak cukup untuk menarik kesimpulan. Besarnya perlu dihitung juga.
:::

::: {.kuis}
**Kuis cepat 6.9** Air 100 bar pada 25 °C dilewatkan melalui katup ke 1 bar. Koefisien Joule–Thomson air −0,022 K bar⁻¹. Apakah airnya mendingin atau menghangat, dan berapa? Mengapa jawabannya berbeda dari nitrogen?
:::

## Menuju bab berikutnya

Kita berangkat dari dua bak air yang berbeda 0,047 K dan memperoleh satu besaran yang menghitung kalor pada tekanan tetap. Dengan besaran yang sama kita mengukur makanan di dalam bom, menjumlahkan reaksi yang tidak dapat dijalankan, membawanya ke suhu nyala api, dan menjelaskan mengapa nitrogen mendingin di katup. Neracanya selalu tertutup.

Sekarang letakkan dua kantong di atas meja, yaitu kompres dingin dan penghangat tangan. Yang satu menyerap kalor dan yang lain melepaskannya. Keduanya memenuhi hukum pertama, dan keduanya berjalan sendiri begitu diremas. Tidak ada yang pernah melihat larutan amonium nitrat mengumpulkan kalor dari ruangan, lalu memisahkan diri lagi menjadi kristal dan air murni. Padahal neraca energinya juga akan tertutup.

Entalpi memberi tahu kita berapa banyak kalor yang berpindah. Ia diam ketika ditanya ke arah mana proses berjalan. Kopi selalu mendingin, gas selalu menyebar, dan karat tidak pernah kembali menjadi besi dengan sendirinya. Bab 7 mencari besaran yang dapat menjawabnya.
