## 4.6 Titik kritis dan hukum keadaan sehubungan

Kembali ke isoterm CO₂. Makin tinggi suhunya, makin pendek garis mendatar pada isoterm. Pada sekitar 31,0 °C, garis itu menyusut menjadi satu titik saja. Di atas suhu itu garis mendatar lenyap, sehingga pemampatan isotermal tidak lagi menghasilkan batas cair–uap. Suhu khusus ini disebut **suhu kritis** $T_\text{c}$, dan titik tempat garis mendatar lenyap disebut **titik kritis**, dengan tekanan kritis $p_\text{c}$ dan volume molar kritis $V_\text{c}$.

Pada 25 °C suhu CO₂ masih di bawah suhu kritisnya, 304,1 K. Bila isi tabung cukup banyak, sebagian CO₂ berada sebagai cairan yang setimbang dengan uapnya. Pada suhu yang sama, oksigen sudah jauh di atas suhu kritisnya, 154,6 K. Untuk mengembunkannya kita perlu menurunkan suhunya terlebih dahulu.

### Mengikuti kedua ujung garis mendatar

Kita dapat melihat penyusutan ruas itu pada hasil persamaan acuan CO₂. Mulailah membaca Gambar 4.9 dari baris terbawah. Jarak mendatar antara dua tanda adalah volume yang dibebaskan oleh satu mol uap saat mengembun pada suhu yang ditunjukkan.

![Gambar 4.9 Volume molar cairan jenuh di kiri dan uap jenuh di kanan menurut persamaan acuan CO₂. Setiap ruas menghubungkan dua keadaan setimbang pada satu suhu. Sumbu tegak menyatakan suhu, sehingga gambar ini berbeda dari grafik tekanan terhadap volume.](fig/jenuh.png)

Pada 280 K, kedua volume molar itu sekitar 0,0498 dan 0,3615 L mol⁻¹. Selisihnya 0,3117 L mol⁻¹. Pada 304 K selisihnya tinggal $0{,}1083-0{,}0830=0{,}0253$ L mol⁻¹. Ruas yang memendek membuat aturan tuas makin peka. Misalkan pembacaan volume molar kita meleset 0,001 L mol⁻¹. Pada 280 K, fraksi uap yang dihitung hanya bergeser $0{,}001/0{,}3117=0{,}0032$. Pada 304 K, kesalahan baca yang sama menggesernya $0{,}001/0{,}0253=0{,}040$, lebih dari sepuluh kali lipat.

Di titik kritis, kedua volume molar berimpit dan perbedaan massa jenis lenyap. Penyebut aturan tuas menjadi nol, dan memang tidak ada lagi bagian cair dan bagian uap yang dapat dipisahkan. Perhatikan bahwa kita sampai pada kesimpulan ini dengan mengikuti dua ujung ruas, sebelum menggunakan turunan apa pun.

### Mencari jejak pertemuan itu pada persamaan satu fase

Pada Gambar 4.7, ikuti dahulu kurva van der Waals di bawah suhu kritis. Gunakan lengkungan model sebelum bagian itu diganti oleh garis kesetimbangan dua fase. Di satu tempat kurva berhenti menurun dan mulai mendaki. Sedikit lebih ke kanan, kurva berhenti mendaki dan kembali menurun. Pada kedua tempat itu garis singgungnya mendatar. Itulah sebabnya mencari satu titik dengan kemiringan nol saja belum cukup untuk menemukan titik kritis.

Ketika suhu dinaikkan, kedua titik itu mendekat. Pada isoterm kritis keduanya berimpit. Kurva mendatar sesaat, tetapi tekanan tetap menurun dari kiri ke kanan. Di sekitar titik itu kemiringan yang semula negatif naik hingga nol lalu menjadi negatif lagi. Artinya, kemiringan sendiri mencapai maksimum. Laju perubahan kemiringan terhadap volume molar, yang kita tulis sebagai turunan kedua, juga nol di titik tersebut.

Selama menelusuri satu kurva, kita menjaga suhu tetap. Itulah arti huruf $T$ kecil di luar tanda kurung pada kedua syarat berikut.

$$
\left(\frac{\partial p}{\partial V_\text{m}}\right)_T = 0 , \qquad \left(\frac{\partial^2 p}{\partial V_\text{m}^2}\right)_T = 0 . \qquad \text{(4.4)}
$$

Untuk model van der Waals, kedua syarat itu menentukan volume molar dan suhu pada titik pertemuan tadi. Tekanannya kemudian kita peroleh dari persamaan keadaan.

::: {.inti}
$$
V_\text{c} = 3b , \qquad T_\text{c} = \frac{8a}{27Rb} , \qquad p_\text{c} = \frac{a}{27b^2} \qquad \text{(4.5)}
$$
:::

::: {.dalam}
**Lebih dalam · Mengapa volume molar kritis sama dengan tiga kali b?**

Agar aljabarnya mudah diikuti, tulis $v=V_\text{m}$. Dari persamaan (4.3), $p=RT/(v-b)-a/v^2$. Sepanjang isoterm, $RT$ tetap. Karena itu, turunan pertama suku pertama bertanda negatif, sedangkan turunan suku tarikan bertanda positif. Di titik kritis keduanya tepat mengimbangi satu sama lain. Setelah suku negatif dipindahkan ke kanan, kedua syarat (4.4) menjadi

$$
\frac{RT}{(v-b)^2}=\frac{2a}{v^3},\qquad
\frac{2RT}{(v-b)^3}=\frac{6a}{v^4}.
$$

Kedua persamaan memuat suhu yang sama. Bagilah persamaan kedua dengan yang pertama, ruas kiri dengan ruas kiri dan ruas kanan dengan ruas kanan. Faktor $RT$ dan $a$ hilang, sehingga hanya tersisa satu besaran yang belum diketahui.

$$
\frac{2}{v-b}=\frac{3}{v}
\quad\Longrightarrow\quad 2v=3(v-b)
\quad\Longrightarrow\quad v=3b.
$$

Nilai itu memenuhi syarat $v>b$. Kembali ke persamaan turunan pertama dengan $v-b=2b$. Kita memperoleh

$$
RT_\text{c}=\frac{2a(2b)^2}{(3b)^3}=\frac{8a}{27b}.
$$

Terakhir, masukkan suhu dan volume ini ke persamaan tekanan. Kedua suku kini dapat dibandingkan dengan penyebut yang sama.

$$
p_\text{c}=\frac{8a}{27b(2b)}-\frac{a}{(3b)^2}
=\frac{4a-3a}{27b^2}=\frac{a}{27b^2}.
$$

Sebagai uji, bentuklah rasio $p_\text{c}V_\text{c}/(RT_\text{c})$. Semua satuan dan kedua parameter hilang, menyisakan $3/8$. Jadi model ini membuat ramalan yang bisa diuji bahkan tanpa mengetahui nilai $a$ dan $b$.
:::

Persamaan (4.5) bekerja ke dua arah. Dari *a* dan *b* kita dapat meramalkan titik kritis. Sebaliknya, dari $T_\text{c}$ dan $p_\text{c}$ yang terukur kita dapat menghitung *a* dan *b*. Cara kedua inilah yang biasanya dipakai untuk menyusun tabel tetapan van der Waals:

$$
a = \frac{27R^2T_\text{c}^2}{64p_\text{c}} , \qquad b = \frac{RT_\text{c}}{8p_\text{c}} . \qquad \text{(4.6)}
$$

| Gas | $T_\text{c}$ (K) | $p_\text{c}$ (bar) | $V_\text{c}$ (cm³ mol⁻¹) |
|---|---|---|---|
| He | 5,2 | 2,3 | 58 |
| N₂ | 126,2 | 34,0 | 89 |
| O₂ | 154,6 | 50,5 | 75 |
| Ar | 150,7 | 48,6 | 75 |
| CO₂ | 304,1 | 73,8 | 94 |
| H₂O | 647,1 | 220,6 | 56 |

Tabel 4.2 Tetapan kritis untuk perhitungan. Suhu dan tekanan dibulatkan dari persamaan acuan. Volume molar dalam tabel dibulatkan ke cm³ mol⁻¹ terdekat.

::: {.contoh}
**Contoh 4.16 · Meramalkan titik kritis CO₂**

Dari tetapan van der Waals CO₂ ($a = 3{,}640$ L² bar mol⁻², $b = 0{,}042\,67$ L mol⁻¹), hitung $T_\text{c}$, $p_\text{c}$, dan $V_\text{c}$, lalu bandingkan dengan Tabel 4.2.

**Perkiraan.** Volume kritis model adalah tiga kali *b*. Tiga kali 43 cm³ mol⁻¹ hampir 130 cm³ mol⁻¹. Dibandingkan dengan angka 94 cm³ mol⁻¹ di tabel, kita sudah menduga selisihnya akan lebih dari sepertiga.

**Penyelesaian.** Masukkan *a* dan *b* ke persamaan (4.5). Pada suhu kritis, satuan volume dan tekanan saling menghapus dan tersisa kelvin. Pada tekanan kritis tersisa bar.
$$
\begin{aligned}
T_\mathrm{c}&=\frac{8(3{,}640\ \mathrm{L^2\,bar\,mol^{-2}})}{27(0{,}08314\ \mathrm{L\,bar\,K^{-1}\,mol^{-1}})(0{,}04267\ \mathrm{L\,mol^{-1}})}\approx304\ \mathrm K,\\
p_\mathrm{c}&=\frac{3{,}640\ \mathrm{L^2\,bar\,mol^{-2}}}{27(0{,}04267\ \mathrm{L\,mol^{-1}})^2}\approx74{,}0\ \mathrm{bar},
\end{aligned}
$$
dan $V_\text{c} = 3b = 0{,}128$ L mol⁻¹ $= 128$ cm³ mol⁻¹.

**Memahami hasil.** Jika *a* dan *b* diperoleh dari suhu dan tekanan kritis melalui (4.6), memasukkan keduanya kembali ke (4.5) hanya mengembalikan data awal, sampai batas pembulatan. Volume kritis memberi uji tersendiri. Ramalan 128 cm³ mol⁻¹ melampaui 94 cm³ mol⁻¹ sekitar 36%. Dibandingkan dengan angka tabel, suhu kritis meleset sekitar 0,03% dan tekanan kritis 0,33%.
:::

::: {.terapan}
**Mengapa elpiji ditimbang?** Pada suhu kamar, propana dan butana dapat disimpan sebagai cairan bersama uapnya. Selama kedua fase zat murni masih ada, pengambilan sebagian uap pada suhu tetap diikuti penguapan sebagian cairan. Tekanan kembali ke tekanan uapnya.

Pada 30 °C, tekanan uap propana murni sekitar 10,8 bar dan *n*-butana murni sekitar 2,83 bar. Elpiji adalah campuran. Komposisinya dapat berubah saat uap diambil, sehingga tekanannya pun dapat berubah. Tekanan saja tidak cukup untuk menentukan sisa massa. Kita dapat menimbang tabung dan mengurangi hasilnya dengan massa tabung kosong. Penguapan juga menyerap kalor sehingga dinding tabung bisa terasa dingin. Kita akan menghitung kalor ini di subbab 6.4.

Untuk membayangkan selisih volumenya, misalkan massa molar rata-rata elpiji 50 g mol⁻¹. Tiga kilogram berarti $(3\,000\ \mathrm g)/(50\ \mathrm{g\,mol^{-1}})=60$ mol. Jika seluruhnya berupa gas ideal pada 1 bar dan 25 °C, volumenya sekitar $(60\ \mathrm{mol})(24{,}79\ \mathrm{L\,mol^{-1}})\approx1\,487\ \mathrm L\approx1{,}49\ \mathrm{m^3}$. Angka ini memberi skala volume gas setelah keluar dari tabung. Di dalam tabung, ruang di atas cairan memungkinkan pemuaian cairan saat suhu naik.
:::

::: {.kuis}
**Kuis cepat 4.6** Suhu kritis NH₃ adalah 405,6 K. Dapatkah amonia dicairkan pada suhu kamar hanya dengan menekannya? Bagaimana dengan metana ($T_\text{c} = 190{,}6$ K)?
:::

### Membandingkan gas pada skala masing-masing

Nitrogen dan CO₂ berperilaku sangat berbeda pada 300 K, dan kini kita dapat melihat salah satu sebabnya. Suhu itu 2,38 kali suhu kritis nitrogen, tetapi hanya 0,99 kali suhu kritis CO₂. Nitrogen berada jauh di atas suhu yang memungkinkannya mengembun, sedangkan CO₂ berada tepat di tepinya.

Bagaimana kalau keduanya kita tempatkan pada jarak yang sama dari tepi masing-masing? Untuk CO₂, 2,38 kali suhu kritisnya berarti sekitar 723 K. Pada suhu setinggi itu, tarikan antarmolekul CO₂ juga sudah tidak terlalu berarti dibandingkan dengan geraknya. Mungkin saja penyimpangannya mirip dengan nitrogen pada 300 K. Dugaan inilah yang akan kita uji, mula-mula pada persamaan van der Waals.

Kita dapat menyatakan setiap pengukuran sebagai kelipatan nilai kritis zat yang bersangkutan. Ketiga rasio ini disebut **variabel tereduksi**.

$$
T_\text{r} = \frac{T}{T_\text{c}} , \qquad p_\text{r} = \frac{p}{p_\text{c}} , \qquad V_\text{r} = \frac{V_\text{m}}{V_\text{c}} . \qquad \text{(4.7)}
$$

Dalam ketiga pecahan itu pembilang dan penyebut mempunyai satuan yang sama. Misalnya, $T_\mathrm{r}=2$ berarti suhu mutlak gas dua kali suhu kritisnya. Gunakan kelvin agar titik nol kedua suhu mempunyai makna yang sama.

Sekarang tulis kembali persamaan van der Waals dengan ketiga rasio itu. Setiap besaran kita ganti dengan rasionya dikalikan nilai kritis dari (4.5),

$$
p=p_\mathrm{r}\frac{a}{27b^2},\qquad V_\mathrm{m}=3bV_\mathrm{r},\qquad RT=\frac{8a}{27b}T_\mathrm{r}.
$$

Masukkan ketiganya ke dalam bentuk kedua persamaan (4.3). Suku tarikannya menjadi $a/(3bV_\mathrm{r})^2=a/(9b^2V_\mathrm{r}^2)$, yang sama dengan $3a/(27b^2V_\mathrm{r}^2)$. Dengan begitu kedua suku di dalam kurung pertama mempunyai faktor $a/(27b^2)$.

$$
\frac{a}{27b^2}\left(p_\text{r}+\frac{3}{V_\text{r}^2}\right)\,b\,(3V_\text{r}-1)=\frac{8a}{27b}\,T_\text{r}.
$$

Faktor di ruas kiri, $(a/27b^2)\,b$, sama dengan $a/(27b)$. Faktor yang sama ada di ruas kanan. Setelah keduanya dicoret, tidak ada lagi *a* maupun *b* yang tersisa.

$$
\left(p_\text{r} + \frac{3}{V_\text{r}^2}\right)(3V_\text{r} - 1) = 8T_\text{r} . \qquad \text{(4.8)}
$$

Perhatikan apa yang hilang. Persamaan (4.3) memerlukan dua angka yang khas untuk setiap gas. Persamaan (4.8) tidak memuat satu pun keterangan tentang jenis gasnya.

Akibatnya, dua gas van der Waals pada suhu dan tekanan tereduksi yang sama, dan pada cabang fase yang sama, mempunyai volume tereduksi dan faktor kompresi yang sama. Pernyataan ini disebut **hukum keadaan sehubungan**. Untuk model van der Waals hukum itu berlaku tepat. Untuk gas nyata hukum itu merupakan pendekatan, dan hasilnya paling baik bagi molekul sederhana yang hampir bulat dan nonpolar.

Mari kita uji di titik kritis. Jika kita masukkan (4.5) ke $Z_\mathrm{c}=p_\mathrm{c}V_\mathrm{c}/(RT_\mathrm{c})$, hasilnya $3/8=0{,}375$ untuk semua gas van der Waals. Untuk CO₂, data Tabel 4.2 memberi $(73{,}8\ \mathrm{bar})(0{,}094\ \mathrm{L\,mol^{-1}})/(25{,}28\ \mathrm{L\,bar\,mol^{-1}})\approx0{,}274$. Selisih ini mencerminkan keterbatasan yang kita temukan pada Contoh 4.16.

Untuk membaca keadaan lain kita memerlukan $Z$ dalam bentuk rasio. Ganti $p$, $V_\mathrm m$ dan $T$ pada $Z=pV_\mathrm m/(RT)$ dengan rasio dikalikan nilai kritisnya. Ketiga nilai kritis berkumpul menjadi $Z_\mathrm c$, dan tersisa

$$
Z=\frac{(p_\mathrm r p_\mathrm c)(V_\mathrm r V_\mathrm c)}{R\,T_\mathrm r T_\mathrm c}=Z_\mathrm c\,\frac{p_\mathrm r V_\mathrm r}{T_\mathrm r}.
$$

Pada model van der Waals $Z_\mathrm{c}=3/8$. Jadi setelah $V_\mathrm r$ ditemukan dari (4.8), nilai $Z$ langsung mengikuti. Hasil hitungan seperti itu dikumpulkan dalam **diagram faktor kompresi umum**. Setiap kurvanya menunjukkan perubahan $Z$ terhadap tekanan tereduksi pada satu suhu tereduksi. Untuk membaca Gambar 4.10, pilih kurva suhunya lebih dahulu. Dari tekanan tereduksi pada sumbu mendatar, naiklah sampai bertemu kurva itu, lalu baca $Z$ pada sumbu tegak.

![Gambar 4.10 Hasil hitungan van der Waals tereduksi. Pada tekanan tereduksi dua, bandingkan kurva untuk suhu tereduksi 1,2 dan 1,5. Titik di antaranya menunjukkan keadaan metana pada Contoh 4.17.](fig/zumum.png)

::: {.contoh}
**Contoh 4.17 · Metana di tabung bertekanan, dibaca dari diagram umum**

Tabung 50,0 L berisi metana ($T_\text{c}$ = 190,6 K, $p_\text{c}$ = 46,0 bar) pada 92,0 bar dan 250 K. Berapa kilogram metana di dalamnya menurut persamaan gas ideal dan menurut diagram faktor kompresi umum?

**Perkiraan.** Pada tekanan tereduksi dua, kurva yang mengapit suhu metana berada di bawah satu. Kita menduga isi tabung lebih besar daripada taksiran ideal, seperti pada Contoh 4.12.

**Rencana.** Hitung variabel tereduksi, baca *Z*, lalu pakai $n = pV/(ZRT)$.

**Penyelesaian.** $T_\mathrm{r}=(250\ \mathrm K)/(190{,}6\ \mathrm K)=1{,}31$ dan $p_\mathrm{r}=(92{,}0\ \mathrm{bar})/(46{,}0\ \mathrm{bar})=2{,}00$. Pada Gambar 4.10, ikuti garis tegak di 2,00 sampai daerah antara kurva 1,2 dan 1,5. Untuk memperoleh angka yang lebih teliti, selesaikan (4.8) dengan rasio sebelum pembulatan. Hasilnya $V_\mathrm{r}=1{,}161$ dan $Z=(3/8)p_\mathrm{r}V_\mathrm{r}/T_\mathrm{r}=0{,}664$. Menurut gas ideal,
$$
n_\text{ideal} = \frac{pV}{RT} = \frac{(92{,}0\ \text{bar})(50{,}0\ \text{L})}{(0{,}083\,14\ \text{L bar K}^{-1}\,\text{mol}^{-1})(250\ \text{K})} = 221\ \text{mol} \quad (3{,}55\ \text{kg}),
$$
sedangkan model van der Waals memberi $n = n_\text{ideal}/Z = 333$ mol, yaitu 5,35 kg.

**Memahami hasil.** Pada suhu dan tekanan yang sama, jumlah mol dalam tabung berbanding terbalik dengan $Z$. Membagi dengan 0,664 menaikkan taksiran massa sekitar 51%. Hitungan acuan memberi 5,03 kg. Taksiran dari diagram terlalu tinggi 6,3%, sementara hasil ideal terlalu rendah 29,4%.
:::

::: {.contoh}
**Contoh 4.18 · Dua gas dalam keadaan yang "sama"**

(a) Pada suhu dan tekanan berapa N₂ dan CO₂ masing-masing berada pada $T_\text{r} = 2{,}0$ dan $p_\text{r} = 2{,}0$? (b) Hitung *Z* keduanya dari persamaan (4.8).

**Perkiraan.** Suhu dan tekanan kritis CO₂ masing-masing lebih dari dua kali nilai untuk nitrogen. Untuk menyamakan kedua rasio, suhu dan tekanan CO₂ juga harus lebih dari dua kali nilai nitrogen. Pada diagram umum, kedua keadaan seharusnya jatuh di satu titik.

**Penyelesaian.** (a) N₂: $T = 2{,}0 \times 126{,}2 = 252{,}4$ K, $p = 2{,}0 \times 34{,}0 = 68$ bar. CO₂: $T = 608{,}2$ K, $p = 147{,}6$ bar.

(b) Masukkan $T_\text{r} = p_\text{r} = 2{,}0$ ke persamaan (4.8). Akar yang lebih besar daripada 1/3 adalah $V_\text{r} = 2{,}48$. Selanjutnya

$$
Z=\frac38\cdot\frac{p_\mathrm r V_\mathrm r}{T_\mathrm r}=\frac{(0{,}375)(2{,}0)(2{,}48)}{2{,}0}=0{,}93 .
$$

Dalam hitungan ini jenis gas tidak pernah ditanyakan, sehingga hasilnya sama untuk N₂ dan CO₂.

**Memahami hasil.** Suhu kedua gas berbeda ratusan kelvin, tetapi menurut model ini penyimpangannya sama. Persamaan ideal memberi volume sekitar 7,7% terlalu besar untuk keduanya. Seberapa dekat gas nyata mengikuti pola ini harus diperiksa dengan data pengukuran.
:::

::: {.kuis}
**Latihan lanjutan.** Gas A mempunyai suhu kritis 150 K dan gas B 300 K. Pada 300 K dan tekanan tereduksi satu, gas mana yang tepat berada di titik kritis? Gunakan Gambar 4.10 untuk memperkirakan gas mana yang lebih mendekati perilaku ideal.
:::
