# Bab 9 Energi bebas dan hubungan Maxwell

Sebuah baterai alat bantu dengar dikirim dengan stiker kecil di punggungnya. Selama stiker itu menempel, baterai dapat disimpan bertahun-tahun. Begitu stiker dikelupas, beberapa lubang sehalus jarum terbuka, udara masuk, dan baterai mulai bekerja. Di dalamnya ada serbuk seng. Oksigen dari udara mengubah seng itu menjadi seng oksida, dan alat bantu dengar memperoleh listriknya dari perubahan tersebut.

$$
\text{Zn(s)} + \tfrac12\text{O}_2\text{(g)} \rightarrow \text{ZnO(s)}
$$

Seng juga dapat bereaksi dengan oksigen tanpa baterai. Bakar serbuknya di atas nyala, dan ia menyala putih kebiruan sambil meninggalkan debu putih. Zat awalnya sama, zat akhirnya sama, dan hukum pertama menuntut agar energi yang dilepaskan juga sama. Pada pembakaran, setiap mol seng memberi 350,5 kJ kalor. Baterai yang bekerja pada 1,30 V memberi 250,9 kJ listrik dan 99,6 kJ kalor. Jumlahnya tetap 350,5 kJ.

Sekarang bayangkan seorang insinyur yang ingin memperbaiki baterai itu. Ia mengganti katalis, mengencerkan arus, dan menghaluskan serbuk sengnya. Bagian listriknya naik menjadi 260 kJ, lalu 270 kJ. Dapatkah ia terus maju sampai seluruh 350,5 kJ keluar sebagai listrik? Hukum pertama tidak keberatan. Bab 7 mengajari kita untuk curiga, karena setiap proses juga harus membayar entropi.

Bab ini menjawab pertanyaan insinyur itu, dan jawabannya ternyata berupa satu angka yang tersimpan di dalam seng, oksigen, dan seng oksida sendiri. Kita mulai dengan menghitung entropi lingkungan pada berbagai tegangan (subbab 9.1). Pekerjaan itu melelahkan bila harus diulang untuk setiap percobaan, sehingga kita mencari besaran sistem yang sudah memuat perhitungan lingkungan di dalamnya (subbab 9.2). Besaran itu ternyata juga menentukan kerja terbesar (subbab 9.3). Setelah memilikinya, kita belajar membacanya sebagai grafik, satu irisan demi satu irisan (9.4 dan 9.5), lalu memakai kemiringannya untuk memperoleh sifat yang sulit diukur dari sifat yang mudah diukur (9.6 dan 9.7). Dua subbab terakhir membawa angka 25 °C dan 1 bar ke suhu dan tekanan yang lain (9.8 dan 9.9).

::: {.kuis}
**Pertanyaan pembuka**

1. Mengapa baterai yang sempurna pun tidak dapat mengubah seluruh entalpi reaksinya menjadi listrik?
2. Hukum kedua memerlukan entropi sistem dan lingkungan. Bagaimana mungkin kita menentukan arah reaksi hanya dari sifat sistem?
3. Apa yang sebenarnya "bebas" pada energi bebas?
4. Es dan air mempunyai energi Gibbs yang sama pada 0 °C. Mengapa kemiringan grafik keduanya berbeda?
5. Entropi tidak mempunyai alat ukur. Bagaimana termometer dan manometer dapat memberitahukan perubahan entropi?
6. Mengapa nitrogen mendingin ketika melewati katup, sedangkan helium menghangat?
7. Bila $\Delta_\text{r}G^\circ$ suatu reaksi positif, apakah reaksinya tidak terjadi sama sekali?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Memilih kriteria kespontanan yang sesuai dengan kendala percobaan, yaitu entropi total, energi Helmholtz, atau energi Gibbs.
2. Menghitung Δ*A* dan Δ*G* serta menafsirkan tandanya bersama syaratnya.
3. Menghitung kerja terbesar suatu proses dan menghubungkannya dengan tegangan sel.
4. Menuliskan diferensial *U*, *H*, *A*, dan *G* serta memperkirakan perubahan kecil ketika suhu dan tekanan berubah bersama.
5. Membaca entropi dan volume molar sebagai kemiringan grafik $G_\text{m}$.
6. Menurunkan dan memakai hubungan Maxwell untuk memperoleh perubahan entropi dari data *p*, *V*, dan *T*.
7. Memakai koefisien pemuaian dan kompresibilitas untuk menghitung kenaikan tekanan, $C_p - C_V$, dan koefisien Joule–Thomson.
8. Mengubah $\Delta_\text{r}G$ dari satu suhu ke suhu lain dengan persamaan Gibbs–Helmholtz.
9. Menghitung pengaruh tekanan pada *G* zat padat, cair, dan gas, serta energi Gibbs reaksi standar dari data tabel.
:::

::: {.mat}
**Prasyarat**

Dari Bab 5 dan 6 kita membawa $\Delta U = q + w$, $q_V = \Delta U$, dan $q_p = \Delta H$. Dari Bab 7 kita membawa $\Delta S_\text{total} \ge 0$ (7.7) dan kerja yang hilang $T_0S_\text{prod}$ (7.8). Dari Bab 8 kita membawa entropi standar dan $\Delta_\text{r}S^\circ$ (8.7). Tanda kerja dan kalor tetap sama, positif bila energi masuk ke sistem.

**Turunan parsial.** Lambang $(\partial y/\partial x)_z$ berarti kemiringan *y* terhadap *x* ketika *z* dijaga tetap. Bayangkan peta sebuah bukit. Kemiringan ke arah timur berbeda dari kemiringan ke arah utara, jadi arah berjalan harus selalu disebut. Huruf di kaki kurung menyebutkan arah itu.

**Satuan.** Satu joule sama dengan 1 Pa m³. Volume molar 18,07 cm³ mol⁻¹ sama dengan $18{,}07 \times 10^{-6}$ m³ mol⁻¹, dan bila dikalikan 1 bar menghasilkan 1,807 J mol⁻¹. Satu liter bar sama dengan 100 J.

**Satu mol elektron** membawa muatan $F = 96\,485$ C. Muatan dikali tegangan adalah energi, dan 1 C V sama dengan 1 J.
:::

::: {.strategi}
**Jalur baca**

**Pembacaan pertama.** Baca 9.1 sampai 9.3, lalu 9.4 sampai hasil persamaan (9.7), dan seluruh 9.5. Kedua kemiringan di 9.5 adalah bekal utama untuk Bab 10. Dari 9.8 dan 9.9 baca contoh pertamanya dan bagian tentang tangga reaksi.

**Pendalaman.** Subbab 9.6 dan 9.7 menurunkan hubungan antara entropi, volume, dan tekanan. Bacalah ketika kamu sudah nyaman dengan turunan parsial. Bagian "Lebih dalam" boleh ditunda tanpa memutus alur.

**Pencarian kembali.** Keempat diferensial ada di Tabel 9.1 dan hubungan Maxwell ada di Tabel 9.2. Untuk mengubah suhu lihat persamaan (9.16), dan untuk mengubah tekanan lihat persamaan (9.19) dan (9.20).

**Cek setelah contoh.** Tanyakan apa yang dijaga tetap. Hampir setiap rumus di bab ini berlaku hanya bila dua besaran tertentu dikunci, dan jawaban yang salah biasanya berasal dari rumus yang benar pada kendala yang keliru.
:::

## 9.1 Kendala percobaan

Kita mulai dari dua cara mengoksidasi seng dan menghitung entropi totalnya dengan lengkap, seperti yang dilakukan di Bab 7 dan 8.

::: {.contoh}
**Contoh 9.1 · Seng yang dibakar**

Satu mol seng dioksidasi pada 298 K dan 1 bar tanpa menghasilkan listrik. Entalpi pembentukan ZnO −350,5 kJ mol⁻¹. Entropi molarnya dalam J K⁻¹ mol⁻¹ adalah 41,63 untuk Zn, 205,15 untuk O₂, dan 43,65 untuk ZnO. Hitung perubahan entropi sistem, lingkungan, dan totalnya bila zat akhirnya kembali ke 298 K.

**Perkiraan.** Setengah mol gas lenyap, jadi entropi sistem turun sekitar 100 J K⁻¹. Lingkungan menerima kalor yang sangat besar pada suhu kamar, sehingga kenaikannya di atas 1 000 J K⁻¹.

**Penyelesaian.** Untuk sistem,

$$
\Delta S_\text{sistem} = 43{,}65 - 41{,}63 - \tfrac12(205{,}15) = -100{,}6\ \text{J K}^{-1}.
$$

Lingkungan menerima 350,5 kJ, sehingga entropinya naik $350\,460/298{,}15 = 1\,175{,}4$ J K⁻¹. Totalnya $+1\,074{,}9$ J K⁻¹.

**Memahami hasil.** Entropi sistem turun, tetapi kalor yang dibuang ke lingkungan membayarnya hampir dua belas kali lipat. Pembayaran sebesar itu terasa berlebihan. Hukum kedua hanya meminta jumlah yang tidak negatif, jadi masih ada ruang untuk membuang kalor lebih sedikit.
:::

Baterai memanfaatkan ruang itu. Sebagian energi reaksinya keluar sebagai kerja listrik, dan kerja tidak membawa entropi. Akibatnya lingkungan menerima kalor lebih sedikit. Setiap atom seng melepaskan dua elektron, sehingga satu mol seng mengalirkan $2F$ muatan dan kerja listrik yang keluar pada tegangan *E* besarnya $2FE$.

::: {.contoh}
**Contoh 9.2 · Baterai seng pada empat tegangan**

Baterai seng–udara bekerja pada 298 K. Untuk satu mol seng, hitung listrik yang keluar, kalor yang dilepaskan, dan entropi total bila tegangannya 1,10 V, 1,30 V, 1,40 V, dan 1,45 V. Berapa tegangan ketika entropi totalnya tepat nol?

**Perkiraan.** Semakin tinggi tegangan, semakin banyak listrik dan semakin sedikit kalor. Entropi total karena itu mengecil. Pada suatu tegangan ia akan mencapai nol, dan tegangan yang lebih tinggi lagi tidak mungkin dicapai.

**Penyelesaian.** Untuk 1,30 V, listriknya $2(96\,485)(1{,}30) = 250{,}9$ kJ. Neraca energi menyisakan $350{,}5 - 250{,}9 = 99{,}6$ kJ kalor. Entropi lingkungan naik $99\,600/298{,}15 = 334{,}1$ J K⁻¹, dan totalnya $334{,}1 - 100{,}6 = 233{,}5$ J K⁻¹.

| Tegangan (V) | Listrik (kJ) | Kalor ke lingkungan (kJ) | $\Delta S_\text{lingkungan}$ (J K⁻¹) | $\Delta S_\text{total}$ (J K⁻¹) |
|---:|---:|---:|---:|---:|
| 0 (dibakar) | 0 | 350,5 | 1 175,4 | 1 074,9 |
| 1,10 | 212,3 | 138,2 | 463,5 | 362,9 |
| 1,30 | 250,9 | 99,6 | 334,1 | 233,5 |
| 1,40 | 270,2 | 80,3 | 269,3 | 168,8 |
| 1,45 | 279,8 | 70,7 | 237,0 | 136,4 |

Entropi total menjadi nol ketika lingkungan menerima tepat 100,6 J K⁻¹, yaitu kalor $298{,}15 \times 100{,}56 = 29{,}98$ kJ. Listriknya tinggal $350{,}46 - 29{,}98 = 320{,}48$ kJ, dan tegangannya $320\,480/(2 \times 96\,485) = 1{,}661$ V.

**Memahami hasil.** Insinyur kita sekarang tahu garis akhirnya. Sebaik apa pun baterainya, 30 kJ dari setiap mol seng harus keluar sebagai kalor, karena entropi sistem turun dan seseorang harus menampungnya. Baterai nyata berada di bawah garis itu. Lembar data pabrik menyebut sekitar 1,4 V, dan selisihnya terutama hilang karena reaksi oksigen di elektrode berjalan lambat.
:::

![Gambar 9.1 Pembagian energi satu mol seng pada berbagai tegangan. Kiri: jumlah listrik dan kalor selalu 350,5 kJ. Kanan: entropi total berkurang ketika tegangan naik dan mencapai nol pada 1,661 V. Daerah di kanan garis tegak tidak dapat dicapai.](fig/tegangan.png){width=96%}

Perhatikan apa yang kita lakukan untuk memperoleh satu garis akhir itu. Kita menghitung kalor yang dilepaskan, membaginya dengan suhu lingkungan, lalu menjumlahkannya dengan entropi sistem. Bila tegangan berubah, seluruh hitungan harus diulang. Padahal angka akhirnya, 320,48 kJ, hanya bergantung pada $\Delta H$, $\Delta S$, dan suhu, dan ketiganya sudah diketahui sebelum baterai dibuat.

### Lingkungan dapat dibaca dari sistem

Ulangi hitungan itu untuk reaksi yang tidak menghasilkan listrik sama sekali, dan perhatikan ke mana lingkungannya menghilang.

::: {.contoh}
**Contoh 9.3 · Satu reaksi, dua buku catatan**

Untuk $\text{N}_2 + 3\text{H}_2 \rightarrow 2\text{NH}_3$ pada 298 K dan tekanan standar, $\Delta_\text{r}H^\circ = -91{,}88$ kJ mol⁻¹ dan $\Delta_\text{r}S^\circ = -198{,}1$ J K⁻¹ mol⁻¹. Hitung perubahan entropi total, lalu kalikan dengan $-T$. Bandingkan dengan $\Delta_\text{r}H^\circ - T\Delta_\text{r}S^\circ$.

**Perkiraan.** Kalor 92 kJ pada suhu kamar memberi lingkungan sekitar 300 J K⁻¹, lebih besar dari penurunan entropi sistem. Totalnya positif.

**Penyelesaian.** Buku pertama mencatat dua baris. Lingkungan memperoleh $91\,880/298{,}15 = +308{,}2$ J K⁻¹ dan sistem kehilangan 198,1 J K⁻¹, sehingga totalnya +110,1 J K⁻¹. Bila dikalikan $-T$ hasilnya −32,8 kJ.

Buku kedua hanya memakai sifat sistem,

$$
\Delta_\text{r}H^\circ - T\Delta_\text{r}S^\circ = -91{,}88 - (298{,}15)(-0{,}1981) = -32{,}8\ \text{kJ mol}^{-1}.
$$

**Memahami hasil.** Kedua buku memuat keterangan yang sama. Suku pertama pada buku kedua adalah entropi lingkungan yang sudah dikalikan $-T$. Lingkungan masih ikut dihitung, hanya saja ia sekarang diwakili oleh sifat sistem.
:::

Penggantian ini berhasil karena dua syarat terpenuhi bersamaan. Lingkungannya besar dan bersuhu tetap, sehingga $\Delta S_\text{lingkungan} = -q/T$. Tekanannya tetap dan tidak ada kerja lain, sehingga $q = \Delta H$. Bila syarat kedua diganti dengan volume tetap, kalornya menjadi $\Delta U$. Karena itu bentuk jalan pintasnya ditentukan oleh cara percobaan dijalankan.

![Gambar 9.2 Tiga kendala yang paling sering dijumpai di laboratorium. Kotak terisolasi tidak bertukar apa pun. Bejana kaku di dalam termostat bertukar kalor. Wadah berpiston di dalam termostat bertukar kalor dan volume.](fig/kendala.png){width=96%}

::: {.contoh}
**Contoh 9.4 · Memilih buku catatan**

Tentukan apa yang tetap pada setiap percobaan dan bagaimana entropi lingkungannya dihitung.

(a) Bom kalorimeter berisi metana dan oksigen dicelupkan dalam bak air besar 25 °C.
(b) Asam dan basa dicampur di gelas kimia terbuka, lalu dibiarkan kembali ke suhu kamar.
(c) Argon memuai ke labu kosong di dalam kotak berisolasi.
(d) Reaksi yang sama dengan (b) dilakukan di dalam termos tertutup busa, dan suhunya naik 6 K.

**Penyelesaian.** Pada (a) volume dan suhu bak tetap, sehingga $\Delta S_\text{lingkungan} = -\Delta U/T$. Pada (b) tekanan udara dan suhu ruangan tetap, sehingga $\Delta S_\text{lingkungan} = -\Delta H/T$. Pada (c) tidak ada pertukaran, sehingga $\Delta S_\text{lingkungan} = 0$ dan entropi argon sendiri menentukan arahnya. Pada (d) tekanannya tetap, tetapi hampir tidak ada kalor yang keluar. Entropi lingkungan mendekati nol dan suhu sistem berubah, jadi rumus untuk (b) tidak boleh dipakai langsung.

**Memahami hasil.** Percobaan (b) dan (d) memakai zat yang sama. Yang membedakan hanya wadahnya. Bila termos (d) kemudian dibuka dan isinya dibiarkan mendingin sampai suhu kamar, barulah keseluruhan prosesnya sama dengan (b).
:::

::: {.contoh}
**Contoh 9.5 · Metana di dalam bejana kaku**

Metana terbakar menurut $\text{CH}_4\text{(g)} + 2\text{O}_2\text{(g)} \rightarrow \text{CO}_2\text{(g)} + 2\text{H}_2\text{O(l)}$ di dalam bom kalorimeter pada 298 K. Untuk satu mol reaksi, $\Delta_\text{r}H^\circ = -890{,}4$ kJ dan $\Delta_\text{r}S^\circ = -242{,}9$ J K⁻¹. Berapa kalor yang diterima bak air dan berapa entropi totalnya? Anggap keadaan awal dan akhirnya pada tekanan standar.

**Perkiraan.** Dua mol gas berkurang. Pada volume tetap tidak ada udara yang mendorong sistem, jadi kalornya sedikit lebih kecil dari 890 kJ.

**Penyelesaian.** Perubahan jumlah gas $\Delta n_\text{gas} = 1 - 3 = -2$. Maka

$$
\Delta_\text{r}U = \Delta_\text{r}H - \Delta n_\text{gas}RT = -890{,}36 + 2(8{,}314 \times 10^{-3})(298{,}15) = -885{,}40\ \text{kJ}.
$$

Bak air menerima 885,4 kJ dan entropinya naik 2 969,6 J K⁻¹. Totalnya $2\,969{,}6 - 242{,}9 = 2\,726{,}8$ J K⁻¹.

**Memahami hasil.** Pada tekanan tetap lingkungan akan menerima 5 kJ lebih banyak, karena udara luar mendorong piston dan melakukan kerja pada sistem yang menyusut. Untuk pembakaran perbedaan itu kecil. Untuk reaksi yang $\Delta H$-nya hanya beberapa kilojoule, keliru memilih antara $\Delta U$ dan $\Delta H$ dapat membalik kesimpulan.
:::

::: {.kuis}
**Kuis cepat 9.1** Baterai seng yang sama dipakai di ruangan 35 °C. Dengan $\Delta H$ dan $\Delta S$ yang dianggap tetap, apakah kalor terkecil yang harus dibuangnya bertambah atau berkurang?
:::

## 9.2 Energi Helmholtz dan energi Gibbs

Penggantian yang berhasil untuk amonia pantas dibuat umum. Mulai dari hukum kedua untuk perubahan kecil, $dS + dS_\text{lingkungan} \ge 0$. Lingkungan bersuhu *T* menerima kalor $-dq$, sehingga

$$
dS - \frac{dq}{T} \ge 0 \qquad\text{atau}\qquad dq - T\,dS \le 0 .
$$

Pada **volume tetap** tanpa kerja lain, $dq = dU$. Ketaksamaannya menjadi $dU - T\,dS \le 0$. Pada **tekanan tetap** dengan hanya kerja volume, $dq = dH$, dan kita memperoleh $dH - T\,dS \le 0$. Karena suhunya tetap, $T\,dS$ sama dengan $d(TS)$. Kedua gabungan itu dapat ditulis sebagai perubahan satu besaran, dan masing-masing diberi nama.

::: {.inti}
$$
A = U - TS \qquad\qquad G = H - TS = U + pV - TS \qquad \text{(9.1)}
$$

***A*** disebut **energi Helmholtz** dan ***G*** disebut **energi Gibbs**. Untuk sistem tertutup tanpa kerja selain kerja volume,

$$
\Delta A \le 0 \ \ (T, V\ \text{tetap}), \qquad \Delta G \le 0 \ \ (T, p\ \text{tetap}). \qquad \text{(9.2)}
$$

Tanda "kurang dari" berlaku untuk proses spontan dan tanda "sama dengan" untuk kesetimbangan.
:::

Karena *U*, *H*, *T*, dan *S* fungsi keadaan, *A* dan *G* juga fungsi keadaan. Keduanya bersatuan joule dan bergantung pada jumlah zat. Bila dibagi dengan jumlah mol, hasilnya ditulis $A_\text{m}$ dan $G_\text{m}$. Pada suhu tetap,

$$
\Delta A = \Delta U - T\Delta S , \qquad \Delta G = \Delta H - T\Delta S . \qquad \text{(9.3)}
$$

Ada baiknya melihat sekali lagi dari mana tanda minusnya. Pada suhu dan tekanan tetap tanpa kerja lain,

$$
\Delta G = -T\,\Delta S_\text{total} .
$$

Penurunan energi Gibbs sebesar 32,8 kJ pada sintesis amonia adalah kenaikan entropi total 110,1 J K⁻¹ yang ditulis dalam satuan energi. Sistem tidak "mencari energi yang rendah". Yang naik adalah entropi semesta, dan *G* hanyalah cara mencatatnya dari dalam sistem.

::: {.awas}
**Setiap kriteria mempunyai syarat.** Energi Gibbs boleh naik pada proses yang spontan bila suhu atau tekanannya tidak tetap. Contohnya, *G* gas yang didinginkan di dalam bejana dapat naik walaupun pendinginannya berlangsung sendiri. Sebelum membaca tanda Δ*G*, pastikan suhu awal dan akhirnya sama dengan suhu lingkungan, tekanannya sama dengan tekanan luar, dan tidak ada kerja listrik yang dipaksakan dari luar.
:::

### Tanda Δ*G* berubah bersama suhu

::: {.contoh}
**Contoh 9.6 · Es pada tiga suhu**

Es melebur dengan $\Delta H = 6\,010$ J mol⁻¹ dan $\Delta S = 22{,}00$ J K⁻¹ mol⁻¹ pada 1 bar. Hitung Δ*G* pada −10 °C, 0 °C, dan +10 °C dengan menganggap keduanya tetap.

**Perkiraan.** Pada 0 °C es dan air setimbang sehingga Δ*G* harus nol. Setiap 10 K suku $T\Delta S$ berubah 220 J.

**Penyelesaian.**

| Suhu (K) | Δ*H* (J mol⁻¹) | *T*Δ*S* (J mol⁻¹) | Δ*G* (J mol⁻¹) | Arah pada 1 bar |
|---:|---:|---:|---:|---|
| 263,15 | 6 010 | 5 790 | +220 | air membeku |
| 273,15 | 6 010 | 6 010 | 0 | setimbang |
| 283,15 | 6 010 | 6 230 | −220 | es melebur |

**Memahami hasil.** Entalpi selalu menentang peleburan dan entropi selalu mendukungnya. Suhu menjadi pengali bagi pendukungnya. Pada 0 °C keduanya tepat seimbang, dan di sanalah titik lebur berada. Untuk hitungan yang lebih teliti, Δ*H* dan Δ*S* ikut berubah dengan suhu seperti pada Contoh 8.27, tetapi tandanya tidak berubah.
:::

![Gambar 9.3 Peleburan es pada 1 bar. Garis datar adalah Δ*H* dan garis miring adalah *T*Δ*S*. Jarak tegak di antara keduanya adalah Δ*G*, yang berganti tanda pada 0 °C. Sumbu tegak tidak dimulai dari nol.](fig/es.png){width=78%}

Gambar 9.3 memuat gagasan yang dapat dipakai untuk reaksi apa pun. Selama Δ*H* dan Δ*S* bertanda sama, akan ada suhu tempat keduanya seimbang, yaitu $T = \Delta H/\Delta S$. Bila tandanya berlawanan, kedua garis tidak pernah berpotongan pada suhu positif.

::: {.contoh}
**Contoh 9.7 · Tungku kapur**

Untuk $\text{CaCO}_3\text{(s)} \rightarrow \text{CaO(s)} + \text{CO}_2\text{(g)}$, $\Delta_\text{r}H^\circ = +178{,}5$ kJ mol⁻¹ dan $\Delta_\text{r}S^\circ = +159{,}0$ J K⁻¹ mol⁻¹. Hitung $\Delta_\text{r}G^\circ$ pada 298 K, 1 000 K, dan 1 200 K. Pada suhu berapa CO₂ dapat keluar pada tekanan 1 bar?

**Perkiraan.** Entropi 0,16 kJ K⁻¹ perlu dikalikan suhu di atas 1 000 K supaya menandingi 178 kJ.

**Penyelesaian.** Pada 298 K, $178{,}5 - 298{,}15(0{,}1590) = +131{,}1$ kJ mol⁻¹. Pada 1 000 K nilainya +19,5 dan pada 1 200 K −12,3 kJ mol⁻¹. Titik baliknya $178{,}5/0{,}1590 = 1\,123$ K atau sekitar 850 °C.

**Memahami hasil.** Batu kapur di gunung tidak terurai karena suhu kamar terlalu rendah untuk memberi bobot pada entropi CO₂. Tungku kapur bekerja di sekitar 900 °C, sedikit di atas titik balik supaya reaksinya juga cukup cepat. Hitungan ini memakai CO₂ bertekanan 1 bar. Udara biasa hanya mengandung sedikit CO₂, dan akibatnya akan kita lihat di 9.9.
:::

::: {.contoh}
**Contoh 9.8 · Kompres dingin**

Amonium nitrat larut dengan $\Delta H^\circ = +25{,}7$ kJ mol⁻¹ dan $\Delta S^\circ = +108{,}7$ J K⁻¹ mol⁻¹. Apakah pelarutannya spontan pada 25 °C? Di bawah suhu berapa kesimpulan itu berubah bila kedua nilai dianggap tetap?

**Perkiraan.** Entropinya 0,109 kJ K⁻¹, dan bila dikalikan 298 K hasilnya sekitar 32 kJ. Itu lebih besar dari 25,7 kJ.

**Penyelesaian.** $\Delta G^\circ = 25{,}7 - 298{,}15(0{,}1087) = -6{,}7$ kJ mol⁻¹. Suhu baliknya $25{,}7/0{,}1087 = 236$ K atau −37 °C.

**Memahami hasil.** Kompresnya dingin karena sistem mengambil kalor, dan ia tetap larut karena entropi sistem naik lebih banyak daripada penurunan entropi lingkungan. Suhu 236 K sendiri hanya angka bantu. Air sudah membeku jauh sebelum itu, sehingga anggapan "nilai tetap" tidak lagi berlaku.
:::

Empat gabungan tanda dapat diringkas dalam satu gambar. Daripada menghafalnya, tanyakan suku mana yang diperbesar oleh suhu.

![Gambar 9.4 Empat gabungan tanda pada suhu dan tekanan tetap. Garis miring menandai Δ*G* = 0 pada 298 K. Reaksi di bawah garis berjalan ke arah yang ditulis. Bila suhu naik, garis itu menjadi lebih curam.](fig/kuadran.png){width=74%}

::: {.contoh}
**Contoh 9.9 · Empat reaksi, empat sudut**

Tentukan letak keempat reaksi berikut pada Gambar 9.4 dan jelaskan pengaruh suhunya. Nilai dalam kurung adalah Δ*H*° dalam kJ mol⁻¹ dan Δ*S*° dalam J K⁻¹ mol⁻¹.

(a) $\text{N}_2 + 3\text{H}_2 \rightarrow 2\text{NH}_3$ (−91,9 dan −198,1)

(b) $\text{CaCO}_3 \rightarrow \text{CaO} + \text{CO}_2$ (+178,5 dan +159,0)

(c) $2\text{O}_3 \rightarrow 3\text{O}_2$ (−285,4 dan +137,6)

(d) $3\text{O}_2 \rightarrow 2\text{O}_3$ (+285,4 dan −137,6)

**Perkiraan.** Reaksi (c) dan (d) saling berkebalikan, jadi letaknya harus berseberangan terhadap titik pusat.

**Penyelesaian.** Pada 298 K nilai Δ*G*° berturut-turut −32,8, +131,1, −326,4, dan +326,4 kJ mol⁻¹. Reaksi (a) kehilangan dorongannya ketika suhu naik, dan titik baliknya 464 K. Reaksi (b) justru terbantu oleh suhu, dan titik baliknya 1 123 K. Reaksi (c) didukung oleh kedua suku pada setiap suhu. Reaksi (d) ditentang oleh keduanya.

**Memahami hasil.** Reaksi (d) tidak pernah berlangsung sendiri pada suhu berapa pun, padahal ozon di langit terus dibuat. Pembuatnya adalah cahaya ultraungu, yaitu energi yang datang dari luar. Syarat "tanpa kerja lain dan tanpa cahaya" pada persamaan (9.2) dilanggar oleh Matahari setiap hari.
:::

### Kapan energi Helmholtz lebih tepat

Kimiawan lebih sering memakai *G* karena gelas kimia terbuka ke udara. Energi Helmholtz diperlukan ketika volume totalnya terkunci.

::: {.contoh}
**Contoh 9.10 · Dinding yang mencari tempatnya**

Sebuah silinder bervolume total 30,0 L disekat oleh dinding yang dapat bergeser. Kiri berisi 1 mol gas ideal dan kanan 2 mol gas ideal. Seluruhnya dijaga pada 300 K. Dinding mula-mula di tengah. Ke mana ia bergerak setelah dilepas, dan berapa perubahan energi Helmholtznya?

**Perkiraan.** Sisi kanan berisi dua kali lebih banyak gas, sehingga tekanannya lebih besar dan dinding terdorong ke kiri.

**Penyelesaian.** Pada suhu tetap *U* gas ideal tidak berubah, sehingga $\Delta A = -T\Delta S$. Bila volume kiri *V*, bagian *A* yang bergantung pada letak dinding adalah

$$
A(V) = -RT\left[\ln V + 2\ln(30{,}0\ \text{L} - V)\right] + \text{tetap}.
$$

Kemiringannya nol ketika $1/V = 2/(30{,}0 - V)$, yaitu pada $V = 10{,}0$ L. Tekanan kedua sisi saat itu sama, 2,49 bar. Perubahan *A* dari 15,0 L ke 10,0 L adalah

$$
\Delta A = -(8{,}314)(300)\left[\ln\frac{10{,}0}{15{,}0} + 2\ln\frac{20{,}0}{15{,}0}\right] = -424\ \text{J}.
$$

**Memahami hasil.** Dinding berhenti di dasar lembah kurva *A*. Syarat matematikanya, kemiringan nol, sama dengan syarat mekanikanya, tekanan yang sama. Bila dinding kebablasan ke 5,0 L, *A* naik lagi 616 J dan tekanan sisi kiri akan mendorongnya kembali.
:::

![Gambar 9.5 Energi Helmholtz terhadap letak dinding pada Contoh 9.10, diukur dari nilai terendahnya. Bola kecil menunjukkan keadaan awal dan akhir. Kedua cabang yang curam adalah gas yang terhimpit.](fig/dinding.png){width=76%}

::: {.contoh}
**Contoh 9.11 · Seberapa jauh *A* dan *G* berbeda**

Lanjutkan pembakaran metana pada Contoh 9.5. Hitung Δ*A* dan Δ*G* pada 298 K, lalu jelaskan selisihnya.

**Perkiraan.** Keduanya memakai suku $T\Delta S$ yang sama, sehingga selisihnya sama dengan selisih Δ*H* dan Δ*U*, yaitu sekitar 5 kJ.

**Penyelesaian.** Suku entropinya $T\Delta S = 298{,}15(-0{,}24286) = -72{,}41$ kJ. Maka

$$
\Delta A = -885{,}40 + 72{,}41 = -813{,}0\ \text{kJ}, \qquad \Delta G = -890{,}36 + 72{,}41 = -818{,}0\ \text{kJ}.
$$

Selisihnya $\Delta G - \Delta A = \Delta n_\text{gas}RT = -4{,}96$ kJ.

**Memahami hasil.** Selisih itu adalah kerja udara luar ketika tiga mol gas menyusut menjadi satu. Untuk reaksi yang hanya melibatkan cairan dan padatan, Δ*A* dan Δ*G* praktis sama.
:::

::: {.kuis}
**Kuis cepat 9.2** Gas ideal memuai dua kali lipat ke ruang hampa di dalam kotak terisolasi. Suhunya tetap 300 K. Hitung Δ*A* untuk 1 mol, lalu jelaskan kriteria mana yang seharusnya dipakai untuk menentukan arahnya.
:::
