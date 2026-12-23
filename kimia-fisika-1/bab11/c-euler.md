## 11.5 Ekstensivitas dan hubungan Euler

Pada Contoh 11.6 kita mengalikan volume molar parsial dengan jumlah mol, menjumlahkannya, dan memperoleh volume campuran yang benar. Mengapa cara itu berhasil? Volume molar parsial didefinisikan sebagai **kemiringan** untuk tambahan yang sangat kecil. Tidak ada alasan yang jelas mengapa kemiringan di satu titik dapat memberi seluruh volume. Untuk kebanyakan kurva hal itu tidak berlaku. Mengetahui kecepatan mobil pada saat ini, misalnya, tidak memberi tahu kita berapa jauh mobil itu sudah berjalan.

Volume campuran mempunyai satu sifat yang tidak dimiliki perjalanan mobil. Menggandakan jumlah semua komponen pada suhu dan tekanan yang sama menggandakan volumenya. Kita sudah melihatnya di Otak-atik subbab 11.2. Sifat ini memberi kita cara membangun campuran yang membuat perhitungannya sederhana.

![Gambar 11.6 Dua cara mencapai campuran dengan 6 mol A dan 3 mol B. Pada garis penuh, A dan B masuk bersama dalam perbandingan 2 banding 1. Pada garis putus-putus, A masuk lebih dahulu. Volume akhirnya sama, tetapi hanya pada garis penuh komposisinya tetap sepanjang jalan.](fig/lintasan.png){width=70%}

Ikuti garis penuh pada Gambar 11.6. Di setiap titik, perbandingan A dan B tetap 2 banding 1. Komposisinya tidak berubah, sehingga $V_\text{A}$ dan $V_\text{B}$ juga tidak berubah sepanjang jalan. Setiap mol A menambah volume yang sama dengan mol sebelumnya. Setelah 6 mol A dan 3 mol B masuk, volumenya tepat $6V_\text{A} + 3V_\text{B}$.

Pada garis putus-putus, tetes B pertama masuk ke A murni, sedangkan tetes terakhir masuk ke campuran akhir. Volume molar parsialnya berubah terus, dan penjumlahannya harus memakai nilai yang berbeda pada setiap langkah. Meskipun lebih rumit, hasil akhirnya harus sama, karena volume adalah fungsi keadaan. Kita bebas memilih jalan yang paling mudah.

::: {.inti}
**Penjumlahan besaran molar parsial.** Untuk campuran dalam satu fase pada suhu dan tekanan tertentu,

$$
V = \sum_\text{J} n_\text{J}V_\text{J} ,\qquad G = \sum_\text{J} n_\text{J}\mu_\text{J} . \qquad \text{(11.10)}
$$

Setiap $V_\text{J}$ dan $\mu_\text{J}$ harus berasal dari komposisi campuran itu.
:::

Hubungan ini berlaku untuk setiap besaran ekstensif, termasuk entalpi dan entropi, karena alasan yang dipakai hanya sifat ekstensifnya. Sebaliknya, suhu, tekanan, dan massa jenis bersifat intensif dan tidak dapat disusun dengan cara ini.

::: {.contoh}
**Contoh 11.12 · Dua takaran 50 mL**

Sebanyak 50,0 mL etanol (0,8520 mol) dicampur dengan 50,0 mL air (2,767 mol) pada 25 °C. Pada komposisi yang terbentuk, $V_\text{E} = 56{,}44$ dan $V_\text{W} = 17{,}51$ cm³ mol⁻¹. Hitung volume campuran.

**Perkiraan.** Kedua volume molar parsial lebih kecil daripada volume molar murninya, 58,68 dan 18,07 cm³ mol⁻¹. Hasilnya harus kurang dari 100 mL.

**Rencana.** Periksa dahulu bahwa nilai yang diberikan memang untuk komposisi ini. Fraksi mol etanolnya $0{,}8520/3{,}619 = 0{,}235$. Pada Gambar 11.4, kurva etanol di $x_\text{E} = 0{,}235$ berada sedikit di atas 56 cm³ mol⁻¹, jadi datanya sesuai.

**Penyelesaian.**

$$
V = (0{,}8520)(56{,}44) + (2{,}767)(17{,}51) = 48{,}09 + 48{,}45 = 96{,}5\ \text{cm}^3 .
$$

**Memahami hasil.** Volumenya 3,5 mL lebih kecil daripada jumlah kedua takaran. Etanol menyumbang 1,9 mL dari penyusutan itu dan air 1,5 mL. Pembagian ini hanya cara menghitung. Kita tidak dapat menunjuk satu bagian cairan sebagai tempat etanol dan bagian lain sebagai tempat air, karena keduanya bercampur sampai skala molekul. Massanya tetap, sehingga campuran itu lebih rapat daripada yang diharapkan dari kedua cairan.
:::

::: {.contoh}
**Contoh 11.13 · Angka yang tidak dapat benar bersama-sama**

Sebuah laporan memuat data berikut untuk campuran 2,00 mol etanol dan 10,0 mol air pada 25 °C. Volume terukur 288,55 cm³, $V_\text{E} = 55{,}26$ cm³ mol⁻¹, dan $V_\text{W} = 18{,}07$ cm³ mol⁻¹. Periksa apakah ketiganya cocok. Bila tidak, angka mana yang paling patut dicurigai?

**Perkiraan.** Angka 18,07 adalah volume molar air murni. Campuran ini mengandung etanol cukup banyak, sehingga nilai itu mencurigakan.

**Penyelesaian.** Jumlah sumbangannya

$$
(2{,}00)(55{,}26) + (10{,}0)(18{,}07) = 110{,}52 + 180{,}7 = 291{,}2\ \text{cm}^3 ,
$$

lebih besar 2,7 cm³ daripada volume terukur. Bila volume dan $V_\text{E}$ benar, air harus mempunyai

$$
V_\text{W} = \frac{288{,}55 - 110{,}52}{10{,}0} = 17{,}80\ \text{cm}^3\,\text{mol}^{-1} .
$$

**Memahami hasil.** Pemeriksaan ini membuktikan bahwa sedikitnya satu angka keliru, tetapi tidak menunjukkan angka yang mana. Dugaan tentang $V_\text{W}$ berasal dari alasan lain, yaitu nilainya persis sama dengan nilai zat murni. Seseorang mungkin menyalinnya dari tabel yang salah. Cara menguji dugaan itu adalah membaca garis singgung di $x_\text{E} = 0{,}167$, atau menambahkan sedikit air dan mengukur pertambahan volumenya.
:::

::: {.dalam}
**Lebih dalam: hubungan Euler.** Alasan pada Gambar 11.6 dapat ditulis tanpa gambar. Sifat ekstensif berarti untuk setiap bilangan positif λ,

$$
V(\lambda n_\text{A}, \lambda n_\text{B}) = \lambda V(n_\text{A}, n_\text{B})
$$

pada suhu dan tekanan yang sama. Turunkan kedua ruas terhadap λ. Di ruas kiri, jumlah mol A berubah dengan laju $n_\text{A}$ dan jumlah mol B dengan laju $n_\text{B}$, sehingga turunannya $n_\text{A}V_\text{A} + n_\text{B}V_\text{B}$, dengan volume molar parsial di campuran berukuran λ kali. Ruas kanan memberi $V(n_\text{A}, n_\text{B})$. Ambil λ = 1 dan persamaan (11.10) diperoleh. Sifat matematika fungsi seperti ini dikenal sebagai teorema Euler.

Penurunan ini juga menunjukkan kapan hubungannya gagal. Bila campuran berupa tetes yang sangat kecil, sebagian energinya bergantung pada luas permukaan. Menggandakan isi tetes tidak menggandakan luasnya, sehingga suku permukaan harus ditambahkan (subbab 18.1).
:::

### Memeriksa penjumlahan dengan dua cara memperbesar sampel

Kembali ke campuran model pada akhir subbab 11.3. Kita mempunyai 3 mol A dan 1 mol B, dengan volume molar parsial 39,5 dan 55,5 cm³ per mol. Persamaan Euler mengembalikan volume semula, yaitu $3(39{,}5)+1(55{,}5)=174$ cm³. Sekarang disediakan tambahan satu mol zat. Apakah volume akan bertambah 43,5 cm³ seperti rata-rata semula?

Jawabannya bergantung pada apa yang dibawa satu mol tambahan itu. Jika kita mengambil 0,75 mol A dan 0,25 mol B yang sudah bercampur pada suhu dan tekanan yang sama, setiap bagian sampel lama dan baru mempunyai komposisi identik. Kedua volume molar parsial tetap. Tambahan volumenya tepat $0{,}75(39{,}5)+0{,}25(55{,}5)=43{,}5$ cm³.

Jika yang datang seluruhnya B, komposisi akhir menjadi 3 mol A dan 2 mol B. Fraksi mol B kini 0,40. Kurva model memberi $V_\text{m}=46{,}08$ cm³ mol⁻¹, sehingga lima mol campuran menempati 230,4 cm³. Pertambahannya 56,4 cm³. Bahkan taksiran 55,5 cm³ yang memakai kemiringan awal sudah meleset 0,9 cm³.

Untuk memeriksa persamaan Euler pada keadaan akhir, tentukan kembali kedua ujung garis singgung di 0,40. Hasilnya 38,72 dan 57,12 cm³ per mol. Penjumlahan $3(38{,}72)+2(57{,}12)$ memang memberi 230,4 cm³. Menariknya, jumlah A tidak berubah sedikit pun, tetapi sumbangan yang kita hitung untuk A ikut berubah. B yang masuk telah mengubah lingkungan A. Di subbab berikutnya kita akan melihat bagaimana kedua perubahan ini saling berkaitan.

::: {.kuis}
**Kuis cepat 11.5** Suatu campuran berisi 2,00 mol A dan 3,00 mol B dengan $V_\text{A} = 40{,}0$ dan $V_\text{B} = 55{,}0$ cm³ mol⁻¹. Berapa volumenya? Kemudian 1,00 mol A ditambahkan. Dapatkah volume akhirnya dihitung tepat dari data itu?
:::

## 11.6 Gibbs–Duhem

Kembalilah ke Gambar 11.4. Di dekat $x_\text{E} = 0{,}06$, kurva etanol mencapai nilai terendah tepat ketika kurva air mencapai nilai tertinggi. Di kanan titik itu, etanol naik dan air turun. Kedua kurva diperoleh dari satu set data, tetapi tidak ada yang meminta keduanya bergerak berlawanan. Apakah campuran lain dapat berperilaku berbeda?

Sekarang kita mempunyai dua cara menghitung perubahan volume ketika campuran diubah sedikit pada suhu dan tekanan tetap. Cara pertama berasal dari pengertian volume molar parsial. Tambahkan $dn_\text{A}$ mol A dan $dn_\text{B}$ mol B, maka

$$
dV = V_\text{A}\,dn_\text{A} + V_\text{B}\,dn_\text{B} .
$$

Cara kedua berangkat dari $V = n_\text{A}V_\text{A} + n_\text{B}V_\text{B}$, yang berlaku sebelum **dan** sesudah penambahan. Selama penambahan, jumlah mol berubah. Komposisinya juga bergeser, sehingga $V_\text{A}$ dan $V_\text{B}$ ikut berubah. Dengan perubahan hasil kali dari bekal di awal bab,

$$
dV = V_\text{A}\,dn_\text{A} + V_\text{B}\,dn_\text{B} + n_\text{A}\,dV_\text{A} + n_\text{B}\,dV_\text{B} .
$$

Keduanya menghitung perubahan yang sama, jadi kelebihan pada cara kedua harus nol,

$$
n_\text{A}\,dV_\text{A} + n_\text{B}\,dV_\text{B} = 0 . \qquad \text{(11.11)}
$$

Jumlah mol selalu positif. Bila $V_\text{B}$ naik, $V_\text{A}$ harus turun. Bila $V_\text{B}$ sedang mencapai nilai terendah, perubahannya nol, dan perubahan $V_\text{A}$ pun harus nol. Titik ekstrem keduanya terpaksa berimpit. Yang kita lihat pada Gambar 11.4 berlaku untuk setiap campuran dua komponen.

Penalaran ini tidak memakai sifat khusus volume. Untuk energi Gibbs, dengan $dG = \sum\mu_\text{J}\,dn_\text{J}$ pada suhu dan tekanan tetap, langkah yang sama memberi hubungan berikut.

::: {.inti}
**Persamaan Gibbs–Duhem.** Pada suhu dan tekanan tetap,

$$
\sum_\text{J} n_\text{J}\,d\mu_\text{J} = 0 . \qquad \text{(11.12)}
$$

Untuk dua komponen, $d\mu_\text{B} = -\dfrac{n_\text{A}}{n_\text{B}}\,d\mu_\text{A}$.
:::

::: {.contoh}
**Contoh 11.14 · Memeriksa dua laporan**

Dua kelompok melaporkan volume molar parsial campuran etanol–air ketika $x_\text{E}$ naik dari 0,30 menjadi 0,34. Kelompok pertama memperoleh $V_\text{E}$ naik 0,23 dan $V_\text{W}$ turun 0,11 cm³ mol⁻¹. Kelompok kedua memperoleh $V_\text{E}$ naik 0,23 dan $V_\text{W}$ turun 0,23 cm³ mol⁻¹. Laporan mana yang lebih sesuai dengan Gibbs–Duhem jika kurva hampir lurus dalam selang itu?

**Perkiraan.** Jumlah air dua kali lebih banyak daripada etanol. Supaya hasil kalinya saling menghapus, perubahan pada air harus sekitar separuh perubahan pada etanol.

**Rencana.** Bagi persamaan (11.11) dengan jumlah mol seluruhnya. Komposisi berubah sedikit selama selang ini, jadi pakai nilai tengahnya, $x_\text{E} = 0{,}32$ dan $x_\text{W} = 0{,}68$.

**Penyelesaian.** Kelompok pertama memperoleh $(0{,}32)(+0{,}23) + (0{,}68)(-0{,}11) = -0{,}0012$ cm³ mol⁻¹. Kelompok kedua memperoleh $(0{,}32)(+0{,}23)+(0{,}68)(-0{,}23)=-0{,}0828$ cm³ mol⁻¹.

**Memahami hasil.** Jika kedua perubahan dibulatkan ke 0,01 cm³ mol⁻¹ terdekat, jumlah berbobotnya dapat bergeser sampai 0,005 cm³ mol⁻¹ akibat pembulatan saja. Sisa pada kelompok pertama masih masuk rentang itu. Pada kelompok kedua sisanya jauh lebih besar. Kita perlu memeriksa data antara, ketidakpastian dan cara pengolahannya sebelum menunjuk sumber selisih. Hubungan diferensial berlaku tepat di satu komposisi, sedangkan di sini kita memakai bobot tengah untuk selang berhingga. Berlawanan arah saja belum cukup. Besarnya juga diatur oleh perbandingan jumlah mol. Perhatikan pula batasnya. Data yang lolos pemeriksaan ini belum tentu benar, sebab kedua volume molar parsial yang dihitung dari satu garis singgung akan selalu cocok satu sama lain walaupun massa jenisnya salah.
:::

### Menguji hasil kali pada selang yang lebar

Pada contoh dua laporan tadi, kita tidak mengetahui bentuk kurva di antara dua pengukuran. Campuran model di subbab 11.3 memberi kita kesempatan memeriksa apa yang hilang bila seluruh selang diwakili oleh satu angka komposisi.

Dari kedua ujung garis singgung diperoleh $V_\text{A}=40-8x^2$ dan $V_\text{B}=60-8(1-x)^2$ dalam cm³ per mol. Di $x=0{,}25$, kemiringan kedua fungsi terhadap $x$ adalah −4 dan +12. Dengan 3 mol A dan 1 mol B, jumlah berbobotnya $3(-4)+1(12)=0$.

Sekarang gunakan lagi keadaan akhir di subbab 11.5. Ketika $x$ berubah dari 0,25 ke 0,40, volume molar parsial A turun dari 39,50 menjadi 38,72 dan volume molar parsial B naik dari 55,50 menjadi 57,12 cm³ per mol. Jika seluruh perubahan kita kalikan dengan jumlah mol **awal**, hasilnya

$$
3(-0{,}78)+1(1{,}62)=-0{,}72\ \mathrm{cm^3}.
$$

Dari mana muncul sisa itu? Setiap kali sedikit B masuk, jumlah A tetap 3 mol, tetapi jumlah B yang mengalikan perubahan berikutnya sudah lebih besar. Pada akhir penambahan bahkan sudah ada 2 mol B. Memakai satu mol sepanjang perhitungan membuat kita terus memberi bobot terlalu kecil pada perubahan yang positif.

Kita dapat melihat keseimbangannya kembali tanpa mengambil selang sekecil mungkin. Di setiap komposisi, kemiringan untuk A adalah $-16x$ dan untuk B adalah $16(1-x)$. Kalikan dengan fraksi mol setempat, yaitu $1-x$ untuk A dan $x$ untuk B. Hasilnya $-16x(1-x)+16x(1-x)=0$ untuk setiap $x$. Jadi modelnya konsisten di sepanjang perjalanan. Yang perlu diperbaiki adalah cara kita menggabungkan data dari dua ujung perjalanan tersebut.

### Pelarut yang hampir tidak berubah

Hubungan Gibbs–Duhem menjadi menarik ketika salah satu komponen sangat sedikit. Faktor $n_\text{A}/n_\text{B}$ menjadi besar, sehingga perubahan kecil pada potensial kimia pelarut berpasangan dengan perubahan besar pada zat terlarut.

::: {.contoh}
**Contoh 11.15 · Perubahan yang diperbesar sembilan kali**

Dalam larutan dengan $x_\text{A} = 0{,}900$ dan $x_\text{B} = 0{,}100$, sedikit B ditambahkan sehingga potensial kimia pelarut A turun 5,0 J mol⁻¹. Berapa perubahan potensial kimia B?

**Perkiraan.** Ada sembilan mol A untuk setiap mol B. Perubahan B harus berlawanan tanda dan sekitar sembilan kali lebih besar.

**Penyelesaian.**

$$
d\mu_\text{B} = -\frac{0{,}900}{0{,}100}(-5{,}0\ \text{J mol}^{-1}) = +45\ \text{J mol}^{-1} .
$$

**Memahami hasil.** Tambahan B terutama mengubah keadaan B sendiri. Bagi molekul A, lingkungannya nyaris sama seperti sebelumnya. Meskipun kecil, perubahan pada A itulah yang menurunkan titik beku dan menimbulkan tekanan osmotik, karena yang membeku atau melewati membran adalah pelarut. Bab 12 dibangun di atas perubahan kecil ini. Hitungan di atas memakai perubahan yang kecil. Untuk perubahan besar, perbandingan molnya ikut berubah dan sumbangannya harus dijumlahkan sepanjang jalan.
:::

::: {.awas}
**Potensial kimia pelarut dan zat terlarut tidak dapat diatur sendiri-sendiri.** Ketika zat terlarut ditambahkan dan potensial kimianya naik, potensial kimia pelarut turun pada saat yang sama. Pada suhu dan tekanan tetap, campuran dua komponen hanya mempunyai satu fraksi mol bebas. Begitu μ pelarut diketahui pada semua komposisi, μ zat terlarut sudah tertentu selain satu tetapan.
:::

::: {.terapan}
**Mengukur gula lewat airnya.** Potensial kimia sukrosa dalam air sukar diukur langsung, karena sukrosa tidak menguap. Air menguap, dan potensial kimia air dalam larutan dapat diperoleh dari tekanan uapnya (subbab 12.2). Salah satu caranya adalah menaruh cawan larutan sukrosa dan cawan larutan pembanding, misalnya NaCl, di dalam satu wadah tertutup bersuhu tetap. Uap air berpindah dari cawan dengan potensial kimia air lebih tinggi ke cawan yang lebih rendah. Setelah massa kedua cawan tidak lagi berubah, potensial kimia airnya sama. Dengan mengulanginya pada banyak konsentrasi, lalu memakai persamaan (11.12), orang memperoleh potensial kimia sukrosa. Yang ditimbang hanya air, tetapi yang diketahui pada akhirnya adalah sifat gula.
:::

### Membangun satu komponen dari komponen lain

Persamaan (11.12) dapat dipakai lebih jauh daripada memeriksa data. Bila kita mengetahui bentuk $\mu_\text{A}$ pada semua komposisi, bentuk $\mu_\text{B}$ dapat diturunkan.

::: {.contoh}
**Contoh 11.16 · Bentuk yang menular ke komponen lain**

Misalkan dalam suatu campuran dua komponen pada suhu dan tekanan tetap, potensial kimia A mengikuti $\mu_\text{A} = \mu^*_\text{A} + RT\ln x_\text{A}$ pada semua komposisi. Bagaimana bentuk $\mu_\text{B}$?

**Perkiraan.** Persamaan Gibbs–Duhem memperlakukan A dan B setara. Karena rumus A sederhana, kita dapat menduga B mempunyai bentuk yang sama.

**Rencana.** Cari perubahan $\mu_\text{A}$ ketika komposisi bergeser sedikit. Ubah menjadi perubahan $\mu_\text{B}$, lalu jumlahkan dari B murni sampai komposisi yang diinginkan. B murni dipilih sebagai awal karena nilainya di sana sudah diketahui, yaitu $\mu^*_\text{B}$.

**Penyelesaian.** Perubahan kecil logaritma adalah $d\ln x = dx/x$, sehingga $d\mu_\text{A} = RT\,dx_\text{A}/x_\text{A}$. Masukkan ke persamaan Gibbs–Duhem dengan $n_\text{A}/n_\text{B} = x_\text{A}/x_\text{B}$,

$$
d\mu_\text{B} = -\frac{x_\text{A}}{x_\text{B}}\cdot\frac{RT\,dx_\text{A}}{x_\text{A}} = -\frac{RT\,dx_\text{A}}{x_\text{B}} .
$$

Faktor $x_\text{A}$ hilang. Jumlah kedua fraksi mol selalu satu, sehingga $dx_\text{A} = -dx_\text{B}$ dan $d\mu_\text{B} = RT\,dx_\text{B}/x_\text{B}$. Dijumlahkan dari $x_\text{B} = 1$, tempat $\ln x_\text{B} = 0$, hasilnya

$$
\mu_\text{B} = \mu^*_\text{B} + RT\ln x_\text{B} .
$$

**Memahami hasil.** Komponen kedua tidak mempunyai pilihan lain. Bila satu komponen mengikuti bentuk ini di **seluruh** rentang komposisi, komponen lainnya harus mengikutinya. Campuran seperti itu disebut campuran ideal. Pada Bab 12 kita akan melihat campuran nyata yang pelarutnya mengikuti bentuk ini hanya selama zat terlarutnya sedikit. Syarat seluruh rentang tidak lagi terpenuhi, dan zat terlarutnya memperoleh tetapan yang berbeda.
:::

::: {.dalam}
**Lebih dalam: bila suhu dan tekanan ikut berubah.** Samakan persamaan (11.7) dengan perubahan $G = \sum n_\text{J}\mu_\text{J}$. Suku $\sum\mu_\text{J}\,dn_\text{J}$ hilang dari kedua ruas, dan tersisa

$$
S\,dT - V\,dp + \sum_\text{J} n_\text{J}\,d\mu_\text{J} = 0 .
$$

Untuk satu zat murni, bagi dengan *n* dan kita kembali ke $d\mu = -S_\text{m}\,dT + V_\text{m}\,dp$, dasar persamaan Clapeyron di subbab 10.3. Bentuk ini juga menjelaskan aturan fase. Satu fase dengan *C* komponen mempunyai *C* + 2 besaran intensif, yaitu *T*, *p*, dan *C* potensial kimia. Pada kesetimbangan, nilai semua besaran itu sama di setiap fase. Setiap fase memberi satu persamaan Gibbs–Duhem yang mengikatnya. Dengan *P* fase, tersisa $F = C + 2 - P$ pilihan bebas. Kita akan memakainya di subbab 14.1.
:::

::: {.kuis}
**Kuis cepat 11.6** Seorang mahasiswa melaporkan bahwa ketika fraksi mol B dinaikkan pada suhu dan tekanan tetap, volume molar parsial A **dan** B sama-sama naik. Mungkinkah laporan itu benar? Apa jawabanmu bila suhunya ternyata juga naik selama percobaan?
:::
