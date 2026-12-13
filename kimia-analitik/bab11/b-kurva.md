## 11.5 Kurva titrasi EDTA

Kurva titrasi EDTA digambar sebagai **pM = −log [M]** terhadap volume EDTA, sejajar dengan pH pada titrasi asam–basa dan pAg pada titrasi pengendapan. Dengan *K*′f, reaksi titrasi dalam bufer cukup ditulis M + Y′ ⇌ MY, dan kurvanya mempunyai tiga daerah yang sudah kita kenal.

- **Sebelum titik ekuivalen.** Logam berlebih. [M] dihitung dari logam yang belum bereaksi, dibagi volume total. Disosiasi MY dapat diabaikan bila *K*′f besar.
- **Di titik ekuivalen.** Semua logam menjadi MY. Sedikit MY terdisosiasi: [M] = [Y′] = *x*, dan *x* = √(*C*MY/*K*′f) bila *x* ≪ *C*MY.
- **Sesudah titik ekuivalen.** EDTA berlebih. [Y′] diketahui dari kelebihan EDTA, [MY] dari jumlah logam, dan [M] = [MY]/(*K*′f[Y′]).

Seperti di Bab 10, ketiga daerah dapat disatukan dengan neraca massa. Untuk *V*M mL logam berkonsentrasi *C*M yang dititrasi dengan EDTA *C*E, pada volume EDTA *V*: logam total = [M] + [MY], EDTA total = [Y′] + [MY], dan [Y′] = [MY]/(*K*′f[M]). Bila *m* = [M], hasil penyelesaiannya adalah

$$V = V_\text{M}\,\frac{g\,(C_\text{M} - m)}{C_\text{E} + g\,m}, \qquad g = 1 + \frac{1}{K'_\text{f}\,m} \qquad \text{(11.5)}$$

Persamaan ini memberi volume dari pM secara langsung; untuk mendapat pM dari volume, cari akar persamaan secara numerik (cukup beberapa baris Python, seperti di Bab 10). Perhatikan bentuknya: bila *K*′f*m* ≫ 1 (logam berlebih), *g* ≈ 1 dan persamaan menjadi neraca logam biasa; bila *K*′f*m* ≪ 1 (EDTA berlebih), suku 1/(*K*′f*m*) mendominasi dan *m* turun sebanding dengan 1/*K*′f.

::: {.contoh}
**Contoh 11.10 · Kurva titrasi kalsium pada pH 10**

Sebanyak 50,00 mL Ca²⁺ 0,0100 M dalam bufer pH 10,00 dititrasi dengan EDTA 0,0200 M. Hitung pCa pada 0; 10,00; 24,90; 25,00; 25,10; dan 26,00 mL. Gunakan log *K*′f = 10,13 (Contoh 11.8).

**Perkiraan.** Titik ekuivalen di 25,00 mL. Sebelumnya pCa sekitar 2–4,6; di titik ekuivalen sekitar ½(log *K*′ + p*C*) ≈ ½(10,1 + 2,2) ≈ 6,2; sesudahnya pCa sekitar log *K*′ − log([MY]/[Y′]).

**Penyelesaian.**

- 0 mL: pCa = −log 0,0100 = **2,00**.
- 10,00 mL: Ca sisa = 0,5000 − 0,2000 = 0,3000 mmol dalam 60,00 mL, [Ca²⁺] = 5,00 × 10⁻³ M, pCa = **2,30**.
- 24,90 mL: Ca sisa = 0,5000 − 0,4980 = 0,0020 mmol dalam 74,90 mL, [Ca²⁺] = 2,67 × 10⁻⁵ M, pCa = **4,57**.
- 25,00 mL: *C*CaY = 0,5000/75,00 = 6,67 × 10⁻³ M; [Ca²⁺] = √(6,67 × 10⁻³/1,34 × 10¹⁰) = 7,1 × 10⁻⁷ M, pCa = **6,15**.
- 25,10 mL: [Y′] = 0,0020/75,10, [CaY] = 0,5000/75,10; [Ca²⁺] = [CaY]/(*K*′f[Y′]) = 250/(1,34 × 10¹⁰) = 1,87 × 10⁻⁸ M, pCa = **7,73**.
- 26,00 mL: [CaY]/[Y′] = 0,5000/0,0200 = 25; [Ca²⁺] = 25/(1,34 × 10¹⁰) = 1,87 × 10⁻⁹ M, pCa = **8,73**.

Persamaan (11.5) dengan pencarian akar memberi angka yang sama di semua titik.

**Memahami hasil.** Lompatan pCa antara 24,90 dan 25,10 mL (±0,4 %) adalah 3,2 satuan, cukup untuk indikator. Perhatikan bahwa sesudah titik ekuivalen kurva hanya bergantung pada *K*′f dan perbandingan [MY]/[Y′]: pada 50,00 mL EDTA (dua kali titik ekuivalen) [MY] = [Y′] dan pCa = log *K*′f = 10,13. Di bagian ini kurva EDTA mirip kurva bufer, dengan "p*K*a" diganti log *K*′f.
:::

Karena *K*′f bergantung pada pH, bagian kurva **sesudah** titik ekuivalen naik makin tinggi bila pH naik, sedangkan jauh sebelum titik ekuivalen, kurva hampir berimpit bila pengikatan cukup kuat. Dekat titik ekuivalen, pengaruh pH sudah terlihat di kedua sisi. Bandingkan pCa pada 24,90 mL di tabel berikut. Ini persis analog dengan pengaruh *K*sp pada titrasi pengendapan (subbab 10.3).

| pH | log *K*′f | pCa pada 24,90 mL | 25,00 mL | 25,10 mL | lompatan ±0,10 mL |
|---|---|---|---|---|---|
| 6 | 5,91 | 3,98 | 4,05 | 4,11 | 0,13 |
| 8 | 8,27 | 4,55 | 5,22 | 5,89 | 1,34 |
| 10 | 10,13 | 4,57 | 6,15 | 7,73 | 3,16 |
| 12 | 10,64 | 4,57 | 6,41 | 8,24 | 3,67 |

Pada pH 6 lompatannya praktis lenyap; pada pH 8 lompatan 1,3 satuan sudah cukup untuk titik akhir instrumental tetapi sempit untuk indikator; pada pH 10–12 titrasi tajam. Dari pH 10 ke 12 keuntungannya kecil, karena αY⁴⁻ sudah mendekati 1.

![Gambar 11.3 Kurva model Contoh 11.10 pada empat pH. Perhatikan perbedaan ketajaman di sekitar 25,00 mL. Model ini mengabaikan pengendapan dan reaksi samping logam.](fig/ca-ph.png)

::: {.kuis}
**Kuis cepat 11.5**

(a) Dalam Contoh 11.10, hitung pCa pada 20,00 mL dan 30,00 mL. (b) Pada pH 10, mengapa kurva titrasi Mg²⁺ 0,0100 M dengan EDTA mempunyai lompatan yang lebih kecil dari kurva Ca²⁺?
:::

## 11.6 Pengaruh pH dan ligan bantu

Subbab 11.4 memberi aturan "makin tinggi pH, makin baik". Tetapi banyak ion logam mengendap sebagai hidroksida jauh sebelum pH 10: seng sudah mulai mengendap sekitar pH 7, besi(III) di bawah pH 3. Hidroksida yang mengendap bereaksi lambat dengan EDTA, sehingga titik akhirnya merayap. Jalan keluarnya adalah **ligan bantu**: ligan yang mengikat logam cukup kuat untuk menahannya dalam larutan, tetapi cukup lemah untuk diambil alih oleh EDTA. Contoh klasiknya adalah amonia untuk Zn²⁺, Cu²⁺, Ni²⁺, Cd²⁺ dalam bufer NH₃/NH₄⁺ pH 10, dan tartrat atau sitrat untuk Pb²⁺.

Ligan bantu adalah reaksi samping pada **logam**, sejajar dengan proton sebagai reaksi samping pada EDTA. Logam yang tidak terikat EDTA, [M′], tersebar di M bebas dan kompleks dengan ligan bantu L:

$$[\text{M}'] = [\text{M}] + [\text{ML}] + [\text{ML}_2] + \cdots, \qquad \alpha_\text{M} = \frac{[\text{M}]}{[\text{M}']} = \frac{1}{1 + \beta_1[\text{L}] + \beta_2[\text{L}]^2 + \cdots}$$

Bila L jauh berlebih, [L] praktis tetap selama titrasi, dan αM juga tetap. Tetapan bersyaratnya menjadi

$$K''_\text{f} = \alpha_\text{M}\,\alpha_{\text{Y}^{4-}}\,K_\text{f} = \frac{[\text{MY}]}{[\text{M}'][\text{Y}']} \qquad \text{(11.6)}$$

Persamaan (11.5) tetap berlaku dengan *K*″f menggantikan *K*′f dan *m* = [M′]. Konsentrasi ion logam bebas yang sebenarnya diperoleh dari [M] = αM[M′].

::: {.contoh}
**Contoh 11.11 · Titrasi seng dalam bufer amonia**

Sebanyak 50,00 mL Zn²⁺ 1,00 × 10⁻³ M dalam bufer pH 10,00 dengan NH₃ bebas 0,100 M dititrasi dengan EDTA 1,00 × 10⁻³ M. Log β Zn(NH₃)ₙ²⁺ = 2,21; 4,50; 6,86; 8,89 (Lampiran D). Hitung αZn, log *K*″f, dan pZn′ serta pZn pada 49,90; 50,00; dan 50,10 mL. Ulangi untuk NH₃ bebas 1,00 M.

**Perkiraan.** Dengan [NH₃] = 0,1, suku terbesar adalah β₄[NH₃]⁴ = 10⁸·⁸⁹ × 10⁻⁴ = 10⁴·⁸⁹, jadi log αZn ≈ −4,9 dan log *K*″ ≈ 16,5 − 0,5 − 4,9 ≈ 11,1, masih cukup besar. Dengan [NH₃] = 1, log αZn ≈ −8,9 dan log *K*″ ≈ 7,1: terlalu kecil.

**Penyelesaian.** αZn = 1/(1 + 10²·²¹(0,1) + 10⁴·⁵⁰(0,1)² + 10⁶·⁸⁶(0,1)³ + 10⁸·⁸⁹(0,1)⁴) = 1,17 × 10⁻⁵ (log −4,93). log *K*″f = 16,5 − 0,52 − 4,93 = **11,05**.

- 49,90 mL: [Zn′] = (0,05000 − 0,04990)/99,90 mmol/mL = 1,00 × 10⁻⁶ M, pZn′ = **6,00**; pZn = 6,00 + 4,93 = 10,93.
- 50,00 mL: *C*ZnY = 5,00 × 10⁻⁴ M; [Zn′] = √(5,00 × 10⁻⁴/1,12 × 10¹¹) = 6,7 × 10⁻⁸ M, pZn′ = **7,17**; pZn = 12,10.
- 50,10 mL: [Zn′] = [ZnY]/(*K*″[Y′]) = 500/1,12 × 10¹¹ = 4,5 × 10⁻⁹ M, pZn′ = **8,35**; pZn = 13,28.

Dengan NH₃ 1,00 M: log αZn = −8,89, log *K*″f = 7,08, dan pZn′ pada ketiga volume adalah 5,16; 5,19; 5,23. Lompatannya hanya 0,07 satuan.

**Memahami hasil.** Amonia adalah pedang bermata dua. Tanpa amonia, Zn(OH)₂ mengendap pada pH 10. Dengan 0,1 M amonia, seng tetap larut dan lompatan pZn′ 2,35 satuan masih cukup tajam. Dengan 1 M amonia, amonia terlalu bersaing dengan EDTA dan titik akhirnya hilang. Aturan praktisnya: pakai ligan bantu secukupnya untuk mencegah pengendapan, jangan lebih. Perhatikan juga bahwa pZn bebas sangat tinggi (sekitar 11–13): indikator yang dipakai harus merespons Zn²⁺ bebas pada tingkat itu, atau lebih tepatnya, pada [Zn′] yang dilihatnya melalui kesetimbangan yang sama.
:::

::: {.otak}
**Otak-atik: proton di satu sisi, amonia di sisi lain**

Bayangkan menitrasi Zn²⁺ dalam bufer amonia–amonium dengan konsentrasi total tetap 0,20 M, sambil menggeser pH. Menaikkan pH memperbesar αY⁴⁻ (baik), tetapi juga menaikkan fraksi NH₃ bebas dari bufer (p*K*a NH₄⁺ 9,24), sehingga αZn mengecil (buruk). Hasil hitungannya:

| pH | 7,0 | 7,5 | 8,0 | 8,5 | 9,0 | 10,0 | 11,0 |
|---|---|---|---|---|---|---|---|
| [NH₃] bebas (M) | 0,0011 | 0,0035 | 0,011 | 0,031 | 0,073 | 0,170 | 0,197 |
| log *K*″f ZnY | 12,98 | 13,23 | 12,71 | 11,66 | 10,72 | 10,14 | 10,32 |

*K*″f mencapai maksimum di sekitar pH 7,5, turun hampir tiga satuan log sampai pH 10, lalu naik sedikit lagi ketika amonia bebas tidak bertambah lagi tetapi αY⁴⁻ terus naik. Mengapa titrasi seng tetap dikerjakan pada pH 10? Karena pada pH 7,5 bufer amonia hampir tidak berkapasitas (jauh dari p*K*a), amonia bebasnya terlalu sedikit untuk mencegah pengendapan seng, dan EBT belum berwarna biru murni. Pada pH 10 tetapannya masih di atas 10¹⁰, cukup untuk titrasi yang tajam. Pilihan kondisi titrasi adalah kompromi beberapa syarat sekaligus, dan pembukuan Ringbom membuat kompromi itu dapat dihitung, bukan ditebak.
:::

::: {.kuis}
**Kuis cepat 11.6**

(a) Hitung αZn dan log *K*″f ZnY²⁻ pada pH 10 dengan NH₃ bebas 0,0100 M. (b) Mengapa ligan bantu tidak mengubah bagian kurva pZn′ sebelum titik ekuivalen?
:::

## 11.7 Indikator logam

**Indikator logam** adalah zat warna yang juga ligan: warnanya berbeda bila bebas dan bila terikat ion logam. Sebagian besar adalah zat warna azo atau trifenilmetana dengan gugus fenol di dekat gugus pengikat. Karena itu ia juga indikator asam–basa, dan warnanya bergantung pada pH. Cara kerjanya dalam titrasi langsung:

1. Sebelum titrasi, sedikit indikator ditambahkan ke larutan logam. Sebagian kecil logam terikat sebagai **MIn**, berwarna "warna kompleks".
2. Selama titrasi, EDTA mengikat logam bebas lebih dahulu (karena logam bebas jauh lebih banyak dari MIn).
3. Di titik ekuivalen, logam bebas hampir habis. Tetes EDTA berikutnya **mengambil logam dari MIn**: MIn + Y′ → MY + In. Warna berubah menjadi "warna indikator bebas".

Dua syarat langsung mengikuti. Kompleks MIn harus **lebih lemah** dari MY, kalau tidak EDTA tidak dapat merebut logamnya; dan harus **cukup kuat** sehingga tidak terdisosiasi sebelum titik ekuivalen. Dalam bahasa tetapan bersyarat: log *K*′MIn harus jatuh di dalam lompatan pM kurva titrasi, karena perubahan warna terjadi di sekitar pM = log *K*′MIn (saat [MIn] = [In′]).

**Eriochrome Black T (EBT).** Zat warna azo ini, dengan lambang H₂In⁻ untuk bentuk asam yang biasa dalam larutan, mempunyai p*K*a₂ = 6,3 dan p*K*a₃ = 11,6:

$$\underset{\text{merah}}{\text{H}_2\text{In}^-} \;\overset{6,3}{\rightleftharpoons}\; \underset{\text{biru}}{\text{HIn}^{2-}} \;\overset{11,6}{\rightleftharpoons}\; \underset{\text{jingga}}{\text{In}^{3-}}$$

Kompleks logamnya, MgIn⁻ dan CaIn⁻, berwarna **merah anggur**. Supaya perubahan merah anggur → biru terlihat, indikator bebas harus berada sebagai HIn²⁻ yang biru, yaitu pada pH antara sekitar 7 dan 11. Itulah salah satu alasan titrasi Ca–Mg dikerjakan pada pH 10.

::: {.contoh}
**Contoh 11.12 · Di pMg berapa EBT berubah warna?**

Log *K*f MgIn⁻ = 7,0 dan CaIn⁻ = 5,4 (terhadap In³⁻). Hitung pMg dan pCa saat perubahan warna EBT pada pH 10,00, lalu bandingkan dengan kurva titrasi 50,00 mL Mg²⁺ (atau Ca²⁺) 0,0100 M dengan EDTA 0,0200 M pada pH 10.

**Perkiraan.** Pada pH 10, In³⁻ hanya sekitar 10⁻¹·⁶ dari indikator bebas (p*K*a₃ = 11,6), jadi log *K*′MIn ≈ log *K*f − 1,6: Mg sekitar 5,4, Ca sekitar 3,8.

**Penyelesaian.** αIn³⁻ = *K*₂*K*₃/([H⁺]² + [H⁺]*K*₂ + *K*₂*K*₃) = 2,45 × 10⁻² (log −1,61). Perubahan warna terjadi pada pM = log *K*′MIn:

- Mg: pMg = 7,0 − 1,61 = **5,39**. Kurva Mg pada pH 10 (log *K*′MgY = 8,27): pMg = 4,55 pada 24,90 mL; 5,22 pada 25,00 mL; 5,89 pada 25,10 mL. Titik akhir jatuh hampir tepat di titik ekuivalen.
- Ca: pCa = 5,4 − 1,61 = **3,79**. Kurva Ca: pCa = 3,57 pada 24,00 mL; 3,87 pada 24,50 mL; 4,57 pada 24,90 mL; 6,15 pada 25,00 mL. Titik tengah perubahan warna tercapai sekitar 0,6 mL sebelum titik ekuivalen. Warna mulai bergeser lebih awal lagi.

**Memahami hasil.** EBT adalah indikator yang baik untuk magnesium tetapi buruk untuk kalsium: kompleks CaIn⁻ terlalu lemah, sehingga warnanya pudar perlahan sebelum titik ekuivalen dan perubahan ke biru murni tidak tajam. Inilah yang dihadapi Schwarzenbach pada 1948.
:::

::: {.contoh}
**Contoh 11.13 · Berapa persen galat EBT untuk Mg dan untuk Ca?**

Pakai persamaan galat titrasi (11.3) dengan angka Contoh 11.12 (pH 10, *C*MY di titik ekuivalen = 0,5000/75,00 = 6,67 × 10⁻³ M) untuk menghitung galat bila titrasi dihentikan tepat pada pM perubahan warna EBT, untuk magnesium dan untuk kalsium.

**Perkiraan.** Mg: Δ*p*M ≈ 5,39 − 5,22 ≈ +0,2, √(*K*′*C*) ≈ √(10⁸·³ × 0,007) ≈ 1100: galat sekitar +0,07 %. Ca: Δ*p*M ≈ 3,8 − 6,2 ≈ −2,4; 10²·⁴ ≈ 250; √(10¹⁰·¹ × 0,007) ≈ 9000: galat sekitar −2,5 %.

**Penyelesaian.** Mg: Δ*p*M = 5,39 − 5,22 = +0,17; *E*t = (10⁰·¹⁷ − 10⁻⁰·¹⁷)/√(10⁸·²⁷ × 6,67 × 10⁻³) = **+0,07 %**. Ca: Δ*p*M = 3,79 − 6,15 = −2,36; *E*t = (10⁻²·³⁶ − 10²·³⁶)/√(10¹⁰·¹³ × 6,67 × 10⁻³) = **−2,4 %**.

**Memahami hasil.** Untuk magnesium, galat model ini setara dengan sekitar 0,018 mL pada titrasi 25,00 mL. Bandingkan dengan ketidakpastian buret yang kamu gunakan. Untuk kalsium, titik akhir datang 2,4 % terlalu dini, persis seperti pengamatan Contoh 11.12 bahwa titik tengah perubahan warna tercapai sekitar 0,6 mL sebelum titik ekuivalen. Galat sebesar ini tidak dapat diperbaiki dengan "menitrasi lebih hati-hati", karena warnanya memang berubah di tempat yang salah. Ada dua jalan: memilih indikator lain yang log *K*′MIn-nya lebih dekat ke pCa titik ekuivalen, atau mengganti logam yang dilihat indikator. Schwarzenbach memilih jalan kedua.
:::

**Trik magnesium.** Jalan keluar Schwarzenbach adalah menambahkan sedikit kompleks MgY²⁻ ke dalam larutan EDTA (atau sedikit Mg²⁺ ke sampel lalu memperhitungkannya dengan blanko). Kalsium membentuk kompleks EDTA yang lebih kuat dari magnesium, sehingga Ca²⁺ dalam sampel menggeser Mg²⁺ dari MgY²⁻:

$$\text{Ca}^{2+} + \text{MgY}^{2-} \rightleftharpoons \text{CaY}^{2-} + \text{Mg}^{2+} \qquad K = 10^{10{,}65 - 8{,}79} = 72$$

Mg²⁺ yang terlepas mengikat EBT sebagai MgIn⁻ yang merah anggur. EDTA menitrasi Ca²⁺ terlebih dahulu (kompleksnya lebih kuat), lalu sedikit Mg²⁺, dan di titik ekuivalen tetes terakhir EDTA mengambil Mg²⁺ dari MgIn⁻: perubahan warnanya setajam titrasi magnesium. Karena MgY²⁻ yang ditambahkan mengandung Mg dan Y dengan jumlah sama, tidak ada galat stoikiometri. Pada sampel air alami, magnesium biasanya sudah ada dengan sendirinya.

**Indikator lain dan masalahnya.**

- **Kalmagit** mirip EBT (merah anggur → biru pada pH 10), tetapi larutannya jauh lebih stabil; EBT dalam larutan air terurai dalam beberapa minggu.
- **Murexida** dan **kalkon** (Patton–Reeder) dipakai untuk kalsium pada pH 12–13. Pada pH itu Mg²⁺ mengendap sebagai Mg(OH)₂ dan tidak dititrasi, sehingga hasilnya kalsium saja (subbab 11.10).
- **Jingga xilenol** dan **jingga pirokatekol** bekerja dalam larutan asam (pH 1–6) untuk Bi³⁺, Th⁴⁺, Zn²⁺, Pb²⁺, Cd²⁺.
- **Penghalangan (*blocking*) indikator.** Cu²⁺, Ni²⁺, Co²⁺, Fe³⁺, dan Al³⁺ membentuk kompleks dengan EBT yang begitu kuat atau begitu lambat terurai sehingga EDTA tidak dapat merebut logamnya di titik ekuivalen. Indikator "terkunci" merah. Logam ini dititrasi dengan cara balik (subbab 11.8) atau ditopengi (subbab 11.9).

::: {.awas}
**Awas: indikator adalah logam yang ikut dititrasi**

Indikator mengikat sebagian logam. Bila konsentrasi indikator terlalu besar (misalnya larutan sangat encer dan indikator ditambahkan "secukupnya" dengan sendok penuh), logam yang terikat sebagai MIn menjadi bagian berarti dari sampel, dan perubahan warnanya juga menjadi lambat karena banyak MIn yang harus diubah. Pakai indikator sesedikit mungkin yang warnanya masih jelas, biasanya beberapa tetes larutan 0,1–0,5 % atau sejumput campuran padat dengan NaCl, dan titrasi blanko bila sampel sangat encer.
:::

![Gambar 11.4 Dua titrasi terpisah pada pH 10. Pita menunjukkan transisi warna EBT. Untuk Ca, pusat pita berada sebelum titik ekuivalen. Untuk Mg, pusatnya hampir tepat pada bagian kurva yang curam.](fig/ebt.png)

::: {.kuis}
**Kuis cepat 11.7**

(a) Hitung pMg transisi EBT pada pH 9 dan pH 11. Apa akibatnya bila bufer kesadahan terlalu basa? (b) Mengapa titrasi Cu²⁺ langsung dengan EDTA memakai indikator EBT tidak berhasil?
:::
