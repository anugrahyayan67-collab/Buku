## 5.9 Ekuipartisi dan batasnya

Bayangkan dua bejana kaku yang sama, satu berisi satu mol nitrogen dan satu lagi satu mol klorin. Keduanya cukup encer sehingga dapat kita perlakukan sebagai gas ideal. Kita mulai di dekat 298 K dan menyalurkan kalor 20 J ke masing-masing gas. Dalam hitungan dengan kapasitas kalor yang berlaku di sekitar suhu itu, kenaikan suhu nitrogen mendekati 0,96 K, sedangkan kenaikan suhu klorin hanya sekitar 0,78 K.

Selisih itu menarik karena setiap molekul pada kedua gas sama-sama tersusun dari dua atom. Mungkin kita menduga molekul klorin yang lebih berat membutuhkan lebih banyak energi untuk bergerak. Tetapi di 3.3 kita sudah belajar bahwa pada suhu yang sama, molekul yang lebih berat bergerak lebih lambat sedemikian rupa sehingga energi translasi rata-ratanya sama. Untuk menaikkan suhu sebesar satu kelvin, kedua gas memerlukan tambahan energi translasi yang sama per mol. Di sinilah kita perlu menyelidiki apa lagi yang berubah ketika gas dihangatkan.

### Menghitung sumbangan gerak molekul

Tuliskan energi gerak pusat massa sebuah molekul sebagai jumlah dari tiga arah yang saling tegak lurus.

$$
E_\mathrm{trans}=\tfrac12 m v_x^2+\tfrac12 m v_y^2+\tfrac12 m v_z^2.
$$

Di dalam gas setimbang tanpa arah istimewa, tidak ada alasan bagi satu arah untuk memperoleh bagian rata-rata lebih besar daripada arah lain. Kita telah mengetahui jumlah rata-ratanya $\tfrac32 k_\mathrm BT$. Maka masing-masing suku kuadrat menyumbang rata-rata $\tfrac12 k_\mathrm BT$.

Dalam mekanika statistik klasik, hasil ini berlaku lebih luas. Pada kesetimbangan termal, setiap suku kuadrat independen yang dapat berubah bebas dalam energi menyumbang rata-rata $\tfrac12 k_\mathrm BT$ per molekul. Inilah **asas ekuipartisi energi**. Untuk satu mol, sumbangannya $\tfrac12 RT$. Ketika suhu naik satu kelvin, sumbangan itu bertambah sebesar $\tfrac12 R$ joule per mol jika $R$ kita nyatakan dalam J mol⁻¹ K⁻¹. Kita baru saja beralih dari menghitung energi ke menghitung kapasitas kalor.

Pada atom argon, tiga komponen translasi sudah cukup untuk menjelaskan kapasitas kalor gas ideal di sekitar suhu kamar selama keadaan elektroniknya tidak berubah. Untuk molekul diatomik, bayangkan dua bola pada kedua ujung batang ringan. Memutar batang seperti jarum jam membuat kedua bola bergerak melingkar. Kita juga dapat memutarnya keluar dari bidang kertas. Namun memutar batang terhadap sumbu yang tepat melalui kedua pusat bola tidak memindahkan kedua pusat itu. Dalam model inti titik, momen inersia terhadap sumbu terakhir nol. Itulah sebabnya kita menghitung dua sumbangan rotasi untuk molekul linear.

![Gambar 5.14 Sketsa gerak molekul diatomik. Bandingkan arah panah pada kedua inti. Pada rotasi jarak antarinti tetap, sedangkan pada getaran jarak itu berubah.](fig/mode.png)

Untuk molekul bengkok seperti air, tidak ada garis lurus yang melalui semua inti sekaligus. Setiap putaran terhadap tiga sumbu utama dapat menggerakkan setidaknya sebagian inti. Model benda tegar kini memberi tiga sumbangan rotasi. Pada tahap ini kita sengaja menjaga jarak antarinti tetap agar dapat menguji seberapa jauh translasi dan rotasi saja menjelaskan pengukuran.

::: {.contoh}
**Contoh 5.25 · Dari bentuk molekul ke kemiringan adiabat**

Hitung $C_{V,\mathrm m}$ dan $\gamma$ untuk atom, molekul linear, serta molekul tak linear dengan rotasi yang mengikuti batas klasik. Abaikan getaran dan perubahan keadaan elektronik.

**Perkiraan.** Makin banyak cara menyimpan energi, makin besar tambahan energi yang diperlukan untuk menaikkan suhu satu kelvin. Karena pada gas ideal $C_{p,\mathrm m}$ hanya lebih besar sebesar $R$, rasio kedua kapasitas kalor seharusnya makin dekat ke satu.

**Penyelesaian.** Jika terdapat $f$ suku kuadrat yang menyumbang, energi molar bagian itu adalah $fRT/2$. Kemiringannya terhadap suhu menjadi $fR/2$. Dari (5.12) kita peroleh $\gamma=1+R/C_{V,\mathrm m}=1+2/f$.

| Model partikel | Banyak suku | $C_{V,\mathrm m}$ dalam J mol⁻¹ K⁻¹ | $\gamma$ |
|---|---:|---:|---:|
| Atom | 3 | 12,47 | $5/3$ |
| Molekul linear | 5 | 20,79 | $7/5$ |
| Molekul tak linear | 6 | 24,94 | $4/3$ |

**Memahami hasil.** Bila masing-masing gas menerima kerja yang sama per mol tanpa perpindahan kalor, suhu gas monoatomik naik paling banyak. Pada Gambar 5.13 kita dapat melihat akibat yang sama dalam arah sebaliknya. Saat volume dilipatduakan secara adiabatik reversibel, gas dengan $\gamma=5/3$ mengalami penurunan suhu yang lebih besar.
:::

### Menguji dugaan bahwa kedua gas diatomik akan sama

Untuk membandingkan model dengan data, kita perlu menyamakan besaran yang dilaporkan. NIST Chemistry WebBook menyediakan kapasitas kalor gas ideal pada tekanan tetap. Kita memerlukan nilai pada volume tetap, sehingga kita kurangkan $R$ satu kali per mol sesuai (5.12). Tabel 5.1 memakai hasil fungsi Shomate untuk tiga gas dan nilai tabel untuk metana. Nilainya sudah melalui pengolahan data. Ketelitian angka dalam tabel tidak mewakili ketelitian sebuah termometer di laboratorium kita.

Tabel 5.1 · Kapasitas kalor molar gas ideal pada 298,15 K dalam J mol⁻¹ K⁻¹

| Gas | $C_{p,\mathrm m}$ acuan | $C_{V,\mathrm m}$ dari acuan | Model tanpa getaran | Selisih acuan $C_V$ dari model |
|---|---:|---:|---:|---:|
| N₂ | 29,12 | 20,81 | 20,79 | +0,02 |
| Cl₂ | 33,95 | 25,63 | 20,79 | +4,85 |
| CO₂ | 37,13 | 28,82 | 20,79 | +8,03 |
| CH₄ | 35,69 | 27,38 | 24,94 | +2,43 |

Selisih dihitung sebelum pembulatan. Ikuti dua baris pertama. Pembagian $20\ \mathrm J$ dengan kapasitas kalor satu mol masing-masing gas memberikan dua kenaikan suhu yang kita lihat di awal subbab. Kini selisih itu dapat kita nyatakan dengan cara yang lebih tajam. Untuk kenaikan suhu satu kelvin, satu mol klorin memerlukan hampir 5 J lagi di luar yang dapat kita jelaskan dari translasi dan rotasi.

Kita masih mempunyai satu gerak yang sengaja kita tahan tadi. Ketika dua inti mendekat dan menjauh dari jarak setimbangnya, energinya bisa berupa energi gerak relatif kedua inti dan energi potensial karena ikatan teregang atau tertekan. Dalam pendekatan pegas harmonik, keduanya berbentuk kuadrat. Satu cara bergetar yang mengikuti batas klasik sepenuhnya akan menyumbang $\tfrac12R+\tfrac12R=R$ pada kapasitas kalor molar.

Pada klorin, menambahkan $R$ penuh justru membawa ramalan ke 29,10 J mol⁻¹ K⁻¹, melampaui acuan 25,63. Pada nitrogen hasilnya lebih jauh lagi dari 20,81. Jadi kita perlu menjelaskan mengapa kontribusi getaran bisa berada di antara nol dan $R$, dan mengapa kedua molekul berbeda begitu besar.

### Jarak antara dua tingkat energi

Dalam model kuantum sebuah getaran harmonik, dua tingkat energi berturutan dipisahkan oleh $h\nu$, dengan $h$ tetapan Planck dan $\nu$ frekuensi getaran. Bila jarak itu besar dibandingkan dengan skala energi termal $k_\mathrm BT$, sangat sedikit molekul berada pada tingkat getaran yang lebih tinggi. Kenaikan suhu sedikit saja nyaris tidak mengubah pembagian tersebut.

Yang diukur kapasitas kalor adalah **perubahan** energi rata-rata saat suhu naik. Molekul dapat memiliki energi getaran pada tingkat dasarnya sekalipun sumbangannya pada kapasitas kalor hampir nol. Sering dikatakan bahwa getarannya membeku. Yang hampir tidak berubah di sini adalah populasi tingkat-tingkat energi ketika suhu sedikit dinaikkan.

Gambar 5.15 memperlihatkan satu kurva yang dapat dipakai untuk bermacam-macam molekul. Di sumbu mendatar kita tempatkan ukuran jarak tingkat relatif terhadap energi termal, $x=h\nu/(k_\mathrm BT)$. Pada suhu yang sama, getaran berfrekuensi lebih tinggi berada lebih jauh ke kanan. Untuk satu molekul tertentu, menaikkan suhu justru membawa kita ke kiri.

![Gambar 5.15 Hitungan osilator harmonik. Titik Cl₂ dan N₂ memakai bilangan gelombang yang dibulatkan pada 298,15 K. Sumbu tegak menyatakan bagian dari R yang disumbang oleh satu mode.](fig/getar.png)

::: {.dalam}
**Lebih dalam · Menghitung kontribusi satu mode getaran**

Dalam model osilator harmonik setimbang, bagian energi getaran molar yang berubah dengan suhu adalah $R\Theta/(e^{\Theta/T}-1)$, dengan $\Theta=h\nu/k_\mathrm B$. Asal pembagian molekul di antara tingkat energi akan kita pelajari di Bab 17. Di sini kita mengambil hasil tersebut untuk menilai data.

Ketika $T$ bertambah, $x=\Theta/T$ berkurang dengan laju $-x/T$. Turunan $1/(e^x-1)$ terhadap $x$ adalah $-e^x/(e^x-1)^2$. Mengalikan kedua turunan itu dengan $R\Theta$ memberi tambahan energi per mol per kelvin

$$
C_{V,\mathrm m}^\mathrm{get}=R\frac{x^2 e^x}{(e^x-1)^2},\qquad
x=\frac{hc\tilde\nu}{k_\mathrm BT}. \qquad \text{(5.18)}
$$

Dalam bentuk kedua kita menggunakan bilangan gelombang $\tilde\nu=\nu/c$ yang lazim dilaporkan dalam cm⁻¹. Di sini $c$ adalah kelajuan cahaya. Gunakan $hc/k_\mathrm B\simeq1{,}4388$ cm K, sehingga sentimeter dan kelvin habis ketika menghitung $x$.

Untuk $x$ kecil, $e^x-1$ mendekati $x$ dan $e^x$ mendekati satu. Sumbangannya menuju $R$. Untuk $x$ besar, faktor setelah $R$ mendekati $x^2e^{-x}$ dan turun menuju nol. Kedua ujung kurva dengan demikian mempunyai arti fisik yang dapat kita periksa.
:::

::: {.contoh}
**Contoh 5.26 · Menaksir bagian getaran klorin dan nitrogen**

Gunakan bilangan gelombang harmonik yang dibulatkan, 560 cm⁻¹ untuk Cl₂ dan 2 359 cm⁻¹ untuk N₂. Berapa bagian selisih pada Tabel 5.1 yang dapat dijelaskan model satu getaran pada 298,15 K?

**Perkiraan.** Jarak tingkat nitrogen sekitar empat kali jarak tingkat klorin. Pada suhu yang sama kontribusi nitrogen semestinya lebih kecil. Untuk klorin kita memerlukan sedikit lebih dari separuh $R$ agar mendekati acuan.

**Penyelesaian.** Untuk klorin, $(1{,}4388\ \mathrm{cm\,K})(560\ \mathrm{cm^{-1}})=805{,}7$ K. Membaginya dengan 298,15 K memberi $x=2{,}702$. Kita gunakan (5.18) untuk kedua gas dengan angka sebelum pembulatan.

| Gas | $x$ | Sumbangan getaran dalam J mol⁻¹ K⁻¹ | Jumlah dengan $\tfrac52R$ dalam J mol⁻¹ K⁻¹ |
|---|---:|---:|---:|
| Cl₂ | 2,702 | 4,677 | 25,462 |
| N₂ | 11,384 | 0,012 | 20,797 |

**Memahami hasil.** Untuk klorin, galat relatif ramalan tanpa getaran sekitar −18,9%. Setelah getaran dimasukkan, galatnya tinggal sekitar −0,67%. Pada nitrogen perubahan kecil itu membawa galat dari sekitar −0,12% ke −0,06%. Data klorin jauh lebih tajam untuk membedakan kedua model pada suhu ini. Sisa selisih belum dapat kita bebankan pada satu penyebab tertentu hanya dari satu suhu.
:::

### Dari dua atom ke banyak atom

Satu molekul dengan $N$ atom memerlukan $3N$ koordinat untuk menentukan posisi semua inti. Tiga koordinat menyatakan perpindahan molekul sebagai satu kesatuan. Setelah kita pisahkan pula dua koordinat orientasi untuk molekul linear atau tiga untuk molekul tak linear, sisanya menyatakan perubahan bentuk. Gerak-gerak kecil ini dapat diuraikan menjadi pola getaran independen yang disebut mode normal.

::: {.contoh}
**Contoh 5.27 · Apakah satu nilai kapasitas kalor cukup untuk menghitung mode aktif?**

CO₂ berbentuk linear. Tentukan banyak mode getarannya dan uji dugaan bahwa selisih hampir $R$ pada Tabel 5.1 berarti tepat satu mode sudah menyumbang penuh.

**Perkiraan.** Tiga inti memberi sembilan koordinat. Sesudah perpindahan dan rotasi diambil, masih ada lebih dari satu cara mengubah bentuk molekul.

**Penyelesaian.** Kita memperoleh $3(3)-3-2=4$ mode. Ada dua pola regangan serta dua tekukan pada bidang yang saling tegak lurus. Jika semua mode mencapai batas klasik, kapasitas kalor molarnya menjadi $(5/2+4)R=54{,}04$ J mol⁻¹ K⁻¹. Pada 298,15 K kelebihan terhadap model tanpa getaran hanya sekitar $8{,}03/8{,}314=0{,}97$ kali $R$.

**Memahami hasil.** Pengukuran itu memberi jumlah empat kontribusi. Dua kontribusi yang masing-masing hampir setengah $R$ pun dapat memberi jumlah mendekati $R$. Untuk memisahkannya kita dapat mengukur frekuensi masing-masing mode secara spektroskopi, lalu menguji perubahan kapasitas kalor pada beberapa suhu dengan (5.18).
:::

Pada suhu cukup rendah, selang antara tingkat rotasi pun dapat berpengaruh. Hidrogen, dengan momen inersianya yang kecil, memberi contoh penting. Dalam rentang gas encer ketika perubahan populasi rotasi sangat kecil, sumbangan translasi dapat mendominasi dan $C_{V,\mathrm m}$ mendekati $\tfrac32R$. Untuk membandingkan dengan data H₂ pada suhu rendah kita juga harus mengetahui komposisi bentuk spin inti orto dan para serta apakah keduanya sempat saling berubah. Pada ujung suhu tinggi kita perlu memeriksa apakah molekul masih utuh. Memperpanjang kurva satu getaran tanpa memeriksa komposisi bisa membuat kita menghitung zat yang sudah berubah.

::: {.kuis}
**Kuis cepat 5.9** Suatu getaran mempunyai $x=6$ pada 300 K. Jika suhunya dinaikkan menjadi 600 K tanpa mengubah frekuensi, ke arah mana titiknya bergerak pada Gambar 5.15? Bandingkan kontribusinya dengan batas klasik dan jelaskan mengapa jumlah mode molekul tidak perlu berubah.
:::

## Menuju bab berikutnya

Sekarang tutupi lagi baki pada kedua foto di awal bab. Selama kita tahu bahwa satu mol gas ideal yang sama kembali ke 300 K, kita masih bisa menyimpulkan bahwa energi dalamnya kembali ke nilai semula. Bahkan tekanan akhirnya dapat kita hitung dari ruang 20 L yang ditempatinya. Namun untuk menemukan selisih 207,85 J tadi kita harus membuka rekaman dan melihat beban yang ikut naik sepanjang 5 L pertama.

Ada cara lain untuk mendapatkan kembali informasi yang hilang itu. Kita dapat membaca catatan energi listrik yang dipakai untuk menjaga suhu bak. Jika bak tidak bertukar energi dengan tempat lain, tambahan 207,85 J yang masuk melalui kabel pada percobaan kedua memberi tahu kita besarnya tambahan kerja yang keluar melalui piston. Kita dapat menelusuri satu perpindahan energi dari ujung percobaan yang sama sekali berbeda.

Di laboratorium kimia kita lebih sering berhadapan dengan campuran yang bereaksi. Kita dapat mengukur kenaikan suhu kalorimeter ketika reaksinya berlangsung dalam kapsul kaku. Kita juga dapat membiarkan reaksi serupa berlangsung di bawah piston pada tekanan tetap. Jika gas terbentuk, sebagian energi mungkin sudah sampai ke beban sebelum kita membaca termometer. Untuk membandingkan kedua pengukuran itu kita memerlukan perubahan volume, tekanan yang dilawan, serta keadaan awal dan akhir zat yang bereaksi.

Di subbab 6.1 kita akan menyelidiki keuntungan mencatat $U$ bersama hasil kali $pV$ dalam satu besaran, **entalpi**. Setelah mengenali apa yang sudah tercakup di dalamnya, kita akan bisa kembali ke dua termometer di kedua sisi katup pada akhir Bab 4. Di sana zat ikut melewati batas alat, sehingga ada bagian perjalanan energi yang belum dicakup oleh neraca sistem tertutup kita.
