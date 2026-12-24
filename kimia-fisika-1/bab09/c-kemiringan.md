## 9.4 Diferensial total dan variabel alami

Angka 320,48 kJ untuk baterai seng berlaku pada 298 K dan 1 bar. Alat bantu dengar dipakai di tempat yang lebih dingin, lebih panas, dan lebih tinggi. Sebelum menghitung perubahan bagi suatu reaksi, kita perlu tahu bagaimana *G* satu zat berubah ketika suhu dan tekanannya diganti.

Ambil satu mol air dan ubah satu hal saja. Tekanannya dijaga 1 bar, suhunya dinaikkan bertahap. Karena yang dapat ditentukan hanya selisih *G*, kita pakai air pada 25 °C dan 1 bar sebagai titik nol.

| Suhu pada 1 bar (°C) | 15 | 20 | 25 | 30 | 35 |
|---|---:|---:|---:|---:|---:|
| $G_\text{m} - G_\text{m}(25\ ^\circ\text{C})$ (J mol⁻¹) | +686,7 | +346,6 | 0 | −352,9 | −712,0 |

::: {.contoh}
**Contoh 9.18 · Membaca satu irisan**

Dari tabel di atas, taksir kemiringan $G_\text{m}$ terhadap suhu pada 25 °C dan tekanan tetap. Besaran apa yang bersatuan sama?

**Perkiraan.** Dalam 10 K nilainya turun sekitar 700 J mol⁻¹, sehingga kemiringannya sekitar −70 J K⁻¹ mol⁻¹.

**Penyelesaian.** Pakai dua titik yang mengapit 25 °C,

$$
\left(\frac{\partial G_\text{m}}{\partial T}\right)_p \approx \frac{-352{,}9 - 346{,}6}{10} = -69{,}95\ \text{J K}^{-1}\ \text{mol}^{-1}.
$$

**Memahami hasil.** Entropi molar air pada 25 °C dari Tabel 8.1 adalah 69,95 J K⁻¹ mol⁻¹. Kemiringan irisan itu adalah entropinya dengan tanda minus. Kecocokan ini tidak kebetulan, dan sebentar lagi kita akan melihat alasannya.
:::

Irisan kedua diambil ke arah yang lain. Suhu dijaga 25 °C dan tekanan dinaikkan dari 1 ke 11 bar. $G_\text{m}$ air naik 18,06 J mol⁻¹. Kemiringannya $18{,}06/(10 \times 10^5\ \text{Pa}) = 1{,}806 \times 10^{-5}$ m³ mol⁻¹, yaitu 18,06 cm³ mol⁻¹. Itu volume satu mol air.

![Gambar 9.8 Dua irisan dari permukaan $G_\text{m}(T, p)$ untuk air cair. Kiri: tekanan dijaga 1 bar dan kemiringannya −*S*~m~. Kanan: suhu dijaga 25 °C dan kemiringannya *V*~m~. Kedua sumbu tegak berskala berbeda.](fig/iris.png){width=96%}

### Dari mana kedua kemiringan itu

Mulai dari hukum pertama untuk sistem tertutup yang hanya melakukan kerja volume. Pada lintasan reversibel $dq = T\,dS$ dan $dw = -p\,dV$, sehingga

$$
dU = T\,dS - p\,dV . \qquad \text{(9.6)}
$$

Persamaan ini diturunkan dengan lintasan reversibel, tetapi semua besaran di dalamnya adalah sifat keadaan. Ia karena itu berlaku untuk setiap perubahan kecil di antara dua keadaan setimbang zat murni, dengan cara apa pun perubahan itu terjadi. Pada proses tak reversibel $T\,dS$ tidak lagi sama dengan kalor dan $-p\,dV$ tidak lagi sama dengan kerja, sedangkan jumlah keduanya tetap benar.

Sekarang ambil $G = U + pV - TS$ dan ubah setiap bagiannya sedikit. Perubahan hasil kali $pV$ adalah $p\,dV + V\,dp$, dan perubahan $TS$ adalah $T\,dS + S\,dT$. Maka

$$
dG = (T\,dS - p\,dV) + (p\,dV + V\,dp) - (T\,dS + S\,dT).
$$

Empat suku saling menghapus dan yang tersisa hanya dua.

::: {.inti}
$$
dG = -S\,dT + V\,dp \qquad \text{(9.7)}
$$

Untuk satu mol, $dG_\text{m} = -S_\text{m}\,dT + V_\text{m}\,dp$. Syaratnya sistem tertutup, komposisi tetap, dan hanya ada kerja volume.
:::

Bila tekanan tetap, $dp = 0$ dan kemiringannya $-S$. Bila suhu tetap, $dT = 0$ dan kemiringannya *V*. Kedua irisan tadi adalah dua bagian dari satu persamaan ini.

::: {.contoh}
**Contoh 9.19 · Suhu dan tekanan naik bersama**

Satu mol air mula-mula 25 °C dan 1 bar. Suhunya naik 1 K dan tekanannya naik 10 bar. Taksir perubahan $G_\text{m}$ dengan persamaan (9.7).

**Perkiraan.** Kenaikan 1 K menurunkan *G* sekitar 70 J. Kenaikan 10 bar menaikkannya sekitar 18 J. Jumlahnya negatif.

**Penyelesaian.**

$$
\Delta G_\text{m} \approx -(69{,}95)(1) + (18{,}07 \times 10^{-6})(10 \times 10^5) = -69{,}95 + 18{,}07 = -51{,}9\ \text{J mol}^{-1}.
$$

**Memahami hasil.** Persamaan keadaan air yang lengkap memberi −52,0 J mol⁻¹. Kedua pengaruh cukup dijumlahkan karena langkahnya kecil. Untuk air, mengubah suhu satu kelvin sama berartinya dengan mengubah tekanan hampir 40 bar.
:::

::: {.contoh}
**Contoh 9.20 · Kapan penjumlahan itu mulai meleset**

Ulangi untuk kenaikan 10 K dan 100 bar sekaligus. Persamaan keadaan air memberi −712,0 J mol⁻¹ untuk kenaikan suhu saja, +180,3 J mol⁻¹ untuk kenaikan tekanan saja, dan −531,2 J mol⁻¹ untuk keduanya. Bandingkan dengan taksiran satu langkah.

**Perkiraan.** Sepuluh kali suku suhu dan sepuluh kali suku tekanan memberi sekitar $-700 + 181$ J mol⁻¹.

**Penyelesaian.** Taksirannya $-699{,}5 + 180{,}7 = -518{,}8$ J mol⁻¹, meleset 12 J mol⁻¹. Hampir seluruh selisihnya berasal dari suku suhu, sebab $S_\text{m}$ naik dari 69,95 ke 72,4 J K⁻¹ mol⁻¹ selama pemanasan.

Jumlah kedua perubahan terpisah, $-712{,}0 + 180{,}3 = -531{,}7$, juga berbeda sedikit dari −531,2 J mol⁻¹.

**Memahami hasil.** Selisih pertama timbul karena kemiringan berubah di sepanjang irisannya sendiri. Selisih kedua, 0,5 J mol⁻¹, jauh lebih menarik. Kemiringan ke arah suhu ternyata sedikit bergantung pada tekanan, dan kemiringan ke arah tekanan bergantung pada suhu. Kedua ketergantungan silang itu sama besar, dan dari kesamaan itulah subbab 9.6 akan lahir.
:::

### Empat fungsi, empat pasangan

Langkah yang sama dapat dilakukan untuk $H = U + pV$ dan $A = U - TS$.

| Fungsi | Diferensial | Variabel alami | Kemiringannya |
|---|---|---|---|
| *U* | $dU = T\,dS - p\,dV$ | *S* dan *V* | $(\partial U/\partial S)_V = T$, $(\partial U/\partial V)_S = -p$ |
| *H* = *U* + *pV* | $dH = T\,dS + V\,dp$ | *S* dan *p* | $(\partial H/\partial S)_p = T$, $(\partial H/\partial p)_S = V$ |
| *A* = *U* − *TS* | $dA = -S\,dT - p\,dV$ | *T* dan *V* | $(\partial A/\partial T)_V = -S$, $(\partial A/\partial V)_T = -p$ |
| *G* = *H* − *TS* | $dG = -S\,dT + V\,dp$ | *T* dan *p* | $(\partial G/\partial T)_p = -S$, $(\partial G/\partial p)_T = V$ |

*Tabel 9.1 Empat fungsi termodinamika. Berlaku untuk sistem tertutup berkomposisi tetap dengan kerja volume saja.*

Dua variabel yang muncul setelah tanda *d* disebut **variabel alami** fungsi itu. Namanya mempunyai arti praktis. Fungsi yang ditulis dalam variabel alaminya menyimpan semua sifat zat, dan sifat itu dapat dikeluarkan hanya dengan mengambil kemiringan. *T* dan *p* adalah dua besaran yang paling mudah dikunci di laboratorium, dan karena itulah *G* paling sering dipakai.

::: {.contoh}
**Contoh 9.21 · Semua sifat dari satu fungsi**

Energi Gibbs molar suatu gas pada tekanan rendah cukup baik ditulis $G_\text{m} = g(T) + RT\ln(p/p^\circ) + Bp$, dengan *B* tetapan yang kita anggap tidak bergantung pada suhu. Peroleh volume, entropi, dan entalpi molarnya.

**Penyelesaian.** Kemiringan terhadap tekanan memberi volume,

$$
V_\text{m} = \left(\frac{\partial G_\text{m}}{\partial p}\right)_T = \frac{RT}{p} + B .
$$

Kemiringan terhadap suhu memberi entropi, $S_\text{m} = -g'(T) - R\ln(p/p^\circ)$. Entalpinya $H_\text{m} = G_\text{m} + TS_\text{m} = g(T) - Tg'(T) + Bp$.

**Memahami hasil.** Dari satu rumus kita memperoleh persamaan keadaan, pengaruh tekanan pada entropi yang sudah dikenal dari 8.2, dan entalpi. Untuk gas ideal *B* = 0 dan entalpinya hanya bergantung pada suhu, sesuai dengan yang kita pakai sejak Bab 6. Tidak ada percobaan tambahan yang diperlukan.
:::

Sekarang bandingkan dengan fungsi yang ditulis dalam variabel yang kurang tepat. Untuk gas monoatomik ideal, $U = \tfrac32nRT$. Rumus ini benar, tetapi dari sini kita tidak dapat menemukan tekanan maupun entropinya. Sebagian keterangannya hilang karena *T* bukan variabel alami *U*.

::: {.contoh}
**Contoh 9.22 · Kerja pompa air**

Pompa menaikkan tekanan air dari 1 bar menjadi 100 bar pada 25 °C secara adiabatik dan reversibel. Berapa kenaikan entalpinya per mol dan per kilogram? Fungsi mana yang paling cocok?

**Perkiraan.** Volume air kecil dan hampir tetap, sehingga $V\Delta p$ hanya beberapa ratus joule per mol.

**Penyelesaian.** Adiabatik dan reversibel berarti entropi tetap. Yang berubah tekanan. Variabel *S* dan *p* adalah milik *H*, sehingga $dH = V\,dp$ dan

$$
\Delta H_\text{m} = (18{,}07 \times 10^{-6})(99 \times 10^5) = 179\ \text{J mol}^{-1}.
$$

Per kilogram $179/0{,}018015 = 9{,}9$ kJ.

**Memahami hasil.** Untuk aliran yang tunak, kenaikan entalpi ini adalah kerja poros pompa. Mengangkat 1 kg air setinggi satu kilometer memerlukan 9,8 kJ, hampir sama. Memilih fungsi yang variabel alaminya sesuai dengan yang dikunci membuat soal selesai dalam satu baris.
:::

::: {.awas}
**Jangan mencampur lintasan dan diferensial.** Dari $dG = -S\,dT + V\,dp$ orang kadang menyimpulkan bahwa Δ*G* sama dengan $-S\Delta T$ untuk pemanasan apa pun. Rumus itu hanya untuk langkah yang cukup kecil sehingga *S* praktis tetap. Selain itu, *S* di sini nilai entropi zat, sedangkan Δ*S* pada $\Delta G = \Delta H - T\Delta S$ adalah perubahan entropi proses. Keduanya sering tertukar.
:::

::: {.kuis}
**Kuis cepat 9.4** Suatu zat berada di dalam bejana kaku dan suhunya dinaikkan 1 K. Fungsi mana yang perubahannya paling mudah ditulis, dan berapa perubahannya untuk 1 mol zat dengan $S_\text{m} = 100$ J K⁻¹ mol⁻¹?
:::

## 9.5 Turunan parsial sebagai kemiringan

Persamaan (9.7) terasa abstrak sampai kita menggambarnya untuk beberapa fase sekaligus. Mulailah dari tekanan yang dijaga 1 bar. Entropi selalu positif, sehingga setiap kurva $G_\text{m}$ menurun ketika suhu naik. Yang berbeda hanya curamnya.

::: {.inti}
$$
\left(\frac{\partial G_\text{m}}{\partial T}\right)_p = -S_\text{m} , \qquad \left(\frac{\partial G_\text{m}}{\partial p}\right)_T = V_\text{m} \qquad \text{(9.8)}
$$

Grafik terhadap suhu selalu menurun, dan fase yang entropinya besar menurun paling curam. Grafik terhadap tekanan selalu menanjak, dan fase yang volumenya besar menanjak paling curam.
:::

::: {.contoh}
**Contoh 9.23 · Tiga garis untuk air**

Di dekat 0 °C entropi molar es 41,4, air 63,4, dan uap (1 bar) 185,9 J K⁻¹ mol⁻¹. Berapa perubahan $G_\text{m}$ masing-masing bila suhu naik dari 0 ke 10 °C pada 1 bar? Fase mana yang paling diuntungkan oleh pemanasan?

**Perkiraan.** Semua nilai turun. Uap turun beberapa kali lebih banyak daripada es dan air.

**Penyelesaian.** Dengan entropi yang dianggap tetap selama 10 K, es turun 414, air 634, dan uap 1 859 J mol⁻¹.

**Memahami hasil.** Pada 0 °C es dan air sama tinggi. Sesudah pemanasan, air berada 220 J mol⁻¹ di bawah es, persis seperti pada Contoh 9.6. Uap mula-mula jauh di atas keduanya, tetapi ia turun paling cepat. Pada suatu suhu ia akan menyusul air, dan di situlah air mendidih.
:::

![Gambar 9.9 Energi Gibbs molar es, air, dan uap air pada 1 bar, diukur terhadap air pada 0 °C. Garis paling bawah adalah fase yang stabil. Kemiringan setiap garis adalah entropi molar dengan tanda minus.](fig/fase.png){width=80%}

### Tinggi dan kemiringan menjawab pertanyaan yang berbeda

Lihat titik potong es dan air pada Gambar 9.9. Tingginya sama, tetapi kemiringannya berbeda. Dua kenyataan itu mempunyai arti masing-masing.

::: {.contoh}
**Contoh 9.24 · Jarak tegak dan selisih kemiringan**

Pada −10 °C kurva air berada 220 J mol⁻¹ di atas kurva es (memakai entropi tetap). Pada 0 °C jaraknya nol. (a) Apa arti 220 J mol⁻¹ itu? (b) Peroleh $\Delta_\text{fus}S$ dari kedua jarak tersebut. (c) Apakah pada 0 °C $\Delta_\text{fus}S$ juga nol?

**Perkiraan.** Jaraknya berubah 220 J mol⁻¹ dalam 10 K, sehingga selisih kemiringannya sekitar 22 J K⁻¹ mol⁻¹.

**Penyelesaian.** (a) Jarak tegak adalah $\Delta_\text{fus}G$ pada suhu itu. Nilai positif berarti air akan membeku. (b) Kemiringan jarak terhadap suhu adalah

$$
\frac{0 - 220}{10} = -22{,}0\ \text{J K}^{-1}\ \text{mol}^{-1} = -\Delta_\text{fus}S .
$$

(c) Tidak. Jaraknya nol, sedangkan perubahan jaraknya tidak.

**Memahami hasil.** Pada titik lebur tidak ada kecenderungan ke arah mana pun, tetapi peleburan tetap menyerap kalor 6 010 J mol⁻¹ dan menaikkan entropi. Tinggi menentukan arah, kemiringan menentukan apa yang terjadi bila suhu digeser. Kekeliruan antara keduanya adalah sumber kebingungan yang paling sering di Bab 10.
:::

![Gambar 9.10 Perbesaran di sekitar titik lebur. Panah tegak pada −10 °C dan +10 °C adalah $\Delta_\text{fus}G$. Kedua garis singgung di 0 °C bertemu di satu titik dengan kemiringan yang berbeda.](fig/jarak.png){width=78%}

Hubungan yang sama berlaku untuk selisih apa pun, termasuk selisih antara hasil reaksi dan pereaksi,

$$
\left(\frac{\partial \Delta_\text{r}G}{\partial T}\right)_p = -\Delta_\text{r}S , \qquad \left(\frac{\partial \Delta_\text{r}G}{\partial p}\right)_T = \Delta_\text{r}V . \qquad \text{(9.9)}
$$

Persamaan pertama membuka cara yang bagus untuk mengukur entropi reaksi. Kita tidak memerlukan kalorimeter, cukup voltmeter dan termometer.

::: {.contoh}
**Contoh 9.25 · Mengukur entropi dengan voltmeter**

Sebuah sel seng–oksigen ideal (O₂ 1 bar) diukur pada tiga suhu. Tegangannya 1,6712 V pada 5 °C, 1,6608 V pada 25 °C, dan 1,6503 V pada 45 °C. Hitung $\Delta_\text{r}S$, lalu $\Delta_\text{r}G$ dan $\Delta_\text{r}H$ pada 25 °C.

**Perkiraan.** Tegangan turun ketika suhu naik. Karena $\Delta_\text{r}G = -2FE$, energi Gibbsnya naik dan $\Delta_\text{r}S$ negatif.

**Penyelesaian.** Kemiringan tegangannya $(1{,}6503 - 1{,}6712)/40 = -5{,}23 \times 10^{-4}$ V K⁻¹. Maka

$$
\Delta_\text{r}S = 2F\left(\frac{\partial E}{\partial T}\right)_p = 2(96\,485)(-5{,}23 \times 10^{-4}) = -101\ \text{J K}^{-1}\ \text{mol}^{-1}.
$$

Energi Gibbsnya $-2(96\,485)(1{,}6608) = -320{,}5$ kJ mol⁻¹, dan $\Delta_\text{r}H = \Delta_\text{r}G + T\Delta_\text{r}S = -320{,}5 - 30{,}1 = -350{,}6$ kJ mol⁻¹.

**Memahami hasil.** Kita memperoleh kembali kalor pembakaran seng tanpa membakar apa pun. Tegangan ini dihitung dari data tabel untuk sel yang reversibel. Baterai komersial memberi sekitar 1,4 V karena elektrode oksigennya tidak berada pada kesetimbangan, sehingga cara ini hanya boleh dipakai pada sel yang benar-benar reversibel. Kesalahan 0,1 mV pada setiap tegangan sudah menggeser entropinya sekitar 1 J K⁻¹ mol⁻¹, jadi voltmeternya pun harus baik.
:::

![Gambar 9.11 Tegangan reversibel sel seng–oksigen terhadap suhu pada O₂ 1 bar. Lingkaran adalah tiga titik pada Contoh 9.25. Kemiringannya sama dengan $\Delta_\text{r}S/2F$.](fig/voltmeter.png){width=74%}

::: {.ilmuwan}
**Jejak ilmuwan · Hermann von Helmholtz, 1882**

Helmholtz sampai pada gagasan yang serupa dengan Gibbs, dari arah yang berbeda. Ia bertanya apa hubungan tegangan sebuah baterai dengan perubahan kimia di dalamnya. Dalam makalah tahun 1882 ia membagi energi menjadi bagian "bebas", yang dapat diubah menjadi kerja jenis lain tanpa batas, dan bagian "terikat", yang hanya dapat keluar sebagai kalor. Arah reaksi pada suhu tetap, tulisnya, ditentukan oleh energi bebas dan tidak oleh energi total yang terlihat dari kalornya.

Ia juga mencatat sel yang tegangannya turun sekitar 0,08% setiap derajat dan sel lain yang tegangannya justru naik sedikit bila larutannya diencerkan. Perubahan yang kecil itu ternyata cukup untuk menghitung berapa kalor yang diserap atau dilepaskan sel. Mengukur tegangan jauh lebih teliti daripada mengukur kalor secara langsung.

*Pelajaran untuk kita.* Pilihlah besaran yang dapat diukur dengan baik, lalu biarkan teori menerjemahkannya ke besaran yang sulit diukur. Seluruh subbab 9.6 dan 9.7 adalah kelanjutan dari kebiasaan ini.
:::

### Kelengkungan juga bercerita

Kemiringan adalah entropi. Bagaimana dengan perubahan kemiringannya? Entropi naik ketika zat dipanaskan, dan pada tekanan tetap $(\partial S_\text{m}/\partial T)_p = C_{p,\text{m}}/T$. Maka

$$
\left(\frac{\partial^2 G_\text{m}}{\partial T^2}\right)_p = -\frac{C_{p,\text{m}}}{T} .
$$

Kapasitas kalor selalu positif, sehingga setiap kurva $G_\text{m}$ terhadap suhu melengkung ke bawah.

::: {.contoh}
**Contoh 9.26 · Kapasitas kalor dari lima angka**

Pakai tabel $G_\text{m}$ air pada awal 9.4 untuk menaksir $C_{p,\text{m}}$ pada 25 °C.

**Perkiraan.** Kapasitas kalor molar air sekitar 75 J K⁻¹ mol⁻¹, jadi hasilnya harus dekat ke sana.

**Penyelesaian.** Kelengkungan ditaksir dari tiga titik berjarak 5 K,

$$
\frac{(-352{,}9) + 346{,}6 - 2(0)}{5^2} = -0{,}252\ \text{J K}^{-2}\ \text{mol}^{-1}.
$$

Maka $C_{p,\text{m}} = 298{,}15 \times 0{,}252 = 75$ J K⁻¹ mol⁻¹.

**Memahami hasil.** Dari lima angka *G* kita sudah mendapatkan entropi dan kapasitas kalor. Pembilangnya merupakan selisih kecil dari dua angka besar, sehingga pembulatan satu angka di belakang koma sudah berpengaruh sekitar 2%. Karena itu dalam praktik $C_p$ diukur langsung dan *G* dihitung darinya, tidak sebaliknya.
:::

### Kemiringan terhadap tekanan

::: {.contoh}
**Contoh 9.27 · Cairan dan gas di bawah tekanan**

Pada 25 °C dan 1 bar volume molar air 18,07 cm³ dan volume molar gas ideal 24 790 cm³. Berapa perubahan $G_\text{m}$ keduanya bila tekanan dinaikkan 0,010 bar? Apa akibatnya bila tekanan pada suatu cairan dan uapnya dinaikkan bersama?

**Perkiraan.** Perbandingannya sama dengan perbandingan volumenya, lebih dari seribu kali.

**Penyelesaian.** Dengan $\Delta p = 1{,}0 \times 10^3$ Pa, air naik 0,018 J mol⁻¹ dan gas naik 24,8 J mol⁻¹.

**Memahami hasil.** Tekanan menghukum fase yang makan tempat. Bila cairan dan uap semula sama tinggi, sedikit tambahan tekanan membuat uap jauh lebih tinggi daripada cairan, dan uap mengembun. Untuk pasangan apa pun, tekanan yang dinaikkan menguntungkan fase dengan volume molar lebih kecil.
:::

::: {.otak}
**Otak-atik · Menebak grafik**

Tanpa membuka halaman sebelumnya, gambar sketsa $G_\text{m}$ terhadap tekanan untuk es dan air pada −1 °C. Ingat bahwa es mengapung. Pada 1 bar, fase mana yang lebih rendah? Garis mana yang lebih curam? Tandai tempat keduanya berpotongan dan jelaskan artinya bagi es yang ditekan kuat.

Sesudah itu ulangi untuk zat biasa yang padatannya lebih rapat daripada cairannya. Perpotongannya pindah ke mana?
:::

::: {.kuis}
**Kuis cepat 9.5** Dua bentuk kristal suatu zat mempunyai $G_\text{m}$ yang sama pada 100 °C dan 1 bar. Bentuk α mempunyai entropi lebih besar dan volume lebih besar daripada bentuk β. Bentuk mana yang stabil pada 120 °C dan 1 bar? Bentuk mana yang stabil pada 100 °C dan 1 000 bar?
:::
