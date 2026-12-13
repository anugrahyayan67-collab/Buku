## 4.10 Kesetimbangan kompleks: tetapan bertahap dan keseluruhan

Ion logam dalam air selalu dikelilingi molekul air. Bila ada molekul atau ion lain yang dapat memberikan pasangan elektron (NH₃, CN⁻, Cl⁻, OH⁻, EDTA), molekul air dapat digantikan satu per satu. Zat pemberi pasangan elektron itu disebut **ligan**, dan hasilnya **kompleks**. Kompleks penting bagi analis karena tiga hal: ia dapat **melarutkan** endapan (AgCl dalam amonia), **menyembunyikan** ion pengganggu (penopengan), dan menjadi dasar **titrasi** (EDTA, Bab 11) serta banyak reaksi warna (spektrofotometri).

### Tetapan bertahap dan tetapan keseluruhan

Tembaga(II) dan amonia membentuk empat kompleks berturut-turut. Setiap tahap mempunyai **tetapan pembentukan bertahap** *K*ₙ:

$$\begin{aligned}
\text{Cu}^{2+} + \text{NH}_3 &\rightleftharpoons \text{Cu(NH}_3)^{2+} & K_1 &= 10^{4{,}04}\\
\text{Cu(NH}_3)^{2+} + \text{NH}_3 &\rightleftharpoons \text{Cu(NH}_3)_2^{2+} & K_2 &= 10^{3{,}43}\\
\text{Cu(NH}_3)_2^{2+} + \text{NH}_3 &\rightleftharpoons \text{Cu(NH}_3)_3^{2+} & K_3 &= 10^{2{,}80}\\
\text{Cu(NH}_3)_3^{2+} + \text{NH}_3 &\rightleftharpoons \text{Cu(NH}_3)_4^{2+} & K_4 &= 10^{1{,}48}
\end{aligned}$$

Untuk menghitung, sering lebih mudah memakai **tetapan pembentukan keseluruhan** βₙ untuk reaksi langsung dari ion logam bebas:

$$\text{M} + n\text{L} \rightleftharpoons \text{ML}_n \qquad \beta_n = \frac{[\text{ML}_n]}{[\text{M}][\text{L}]^n} = K_1K_2\cdots K_n \qquad \text{(4.15)}$$

Persamaan (4.15) adalah aturan penjumlahan reaksi lagi (subbab 4.3). Untuk Cu–NH₃: log β₁ = 4,04; log β₂ = 7,47; log β₃ = 10,27; log β₄ = 11,75.

Perhatikan bahwa *K*ₙ menurun dari tahap ke tahap. Ada dua alasan. Alasan statistik: makin banyak ligan yang sudah terikat, makin sedikit tempat kosong untuk ligan baru dan makin banyak ligan yang dapat lepas. Alasan muatan dan ruang: ligan yang sudah terikat mengurangi daya tarik ion logam dan berdesakan.

### Fraksi spesies

Neraca massa logam dengan konsentrasi analitis $c_\text{M}$ adalah $c_\text{M} = [\text{M}] + [\text{ML}] + [\text{ML}_2] + \cdots$. Dengan (4.15), setiap suku dapat ditulis sebagai $\beta_i[\text{M}][\text{L}]^i$, sehingga fraksi logam dalam bentuk ML$_n$ adalah

$$\alpha_n = \frac{[\text{ML}_n]}{c_\text{M}} = \frac{\beta_n[\text{L}]^n}{1 + \beta_1[\text{L}] + \beta_2[\text{L}]^2 + \cdots + \beta_N[\text{L}]^N} \qquad \text{(4.16)}$$

dengan $\beta_0 = 1$ untuk ion logam bebas. Hal yang penting: semua fraksi hanya bergantung pada konsentrasi ligan **bebas** [L], bukan pada konsentrasi logam.

::: {.contoh}
**Contoh 4.17 · Tembaga dalam amonia**

Larutan mengandung Cu²⁺ $1{,}0 \times 10^{-3}$ M dalam amonia yang konsentrasi bebasnya 0,10 M. Hitung fraksi setiap spesies dan konsentrasi Cu²⁺ bebas.

**Perkiraan.** Jika amonia bebas cukup banyak, sebagian besar tembaga terikat. Konsentrasi ion Cu²⁺ bebas harus lebih kecil daripada konsentrasi analitis tembaga.

**Penyelesaian.** Suku-suku penyebut dengan [NH₃] = 0,10:

$$1 \;+\; 10^{4{,}04}(0{,}1) \;+\; 10^{7{,}47}(0{,}1)^2 \;+\; 10^{10{,}27}(0{,}1)^3 \;+\; 10^{11{,}75}(0{,}1)^4$$
$$= 1 + 1{,}10 \times 10^{3} + 2{,}95 \times 10^{5} + 1{,}86 \times 10^{7} + 5{,}62 \times 10^{7} = 7{,}52 \times 10^{7}$$

Fraksi: α₄ = 0,748; α₃ = 0,248; α₂ = 0,0039; α₁ = $1{,}5 \times 10^{-5}$; α₀ = $1{,}3 \times 10^{-8}$. Jadi [Cu²⁺] bebas = $1{,}3 \times 10^{-11}$ M.

**Memahami hasil.** Dari satu milimolar tembaga, hanya seperseratus miliar yang berupa ion Cu²⁺ bebas; tiga perempat berupa Cu(NH₃)₄²⁺ yang biru tua. Karena [Cu²⁺] bebas begitu kecil, hasil kali ion Cu(OH)₂ (*K*sp $4{,}8 \times 10^{-20}$) tetap di bawah *K*sp meskipun larutan amonia basa: tembaga tidak mengendap. Itulah cara amonia memisahkan Cu²⁺ (dan Ni²⁺, Zn²⁺, Cd²⁺) dari Fe³⁺ dan Al³⁺ yang mengendap sebagai hidroksida dalam analisis kualitatif. Perhatikan juga bahwa kita menganggap [NH₃] bebas diketahui. Karena amonia jauh berlebih (0,10 M dibandingkan dengan paling banyak 0,004 M yang terikat), anggapan itu wajar.
:::

![Gambar 4.7 Fraksi spesies Cu(II)–amonia terhadap p[NH₃] = −log [NH₃] bebas. Setiap kompleks mendominasi di sekitar p[NH₃] antara dua nilai log *K* berturut-turut. Cu(NH₃)²⁺ dan Cu(NH₃)₂²⁺ hanya mencapai puncak sekitar 0,49 karena log *K* yang berurutan berdekatan (4,04; 3,43; 2,80), sehingga daerah dominannya sempit; Cu(NH₃)₃²⁺ mencapai 0,69 karena log *K*₄ jauh lebih kecil.](fig/kompleks-cu.png)

::: {.contoh}
**Contoh 4.18 · AgCl, AgBr, dan AgI dalam amonia 1,0 M**

Dengan *K* = *K*sp β₂ dari Contoh 4.3, hitung kelarutan AgCl, AgBr, dan AgI dalam larutan amonia 1,0 M. *K*sp: AgCl $1{,}8 \times 10^{-10}$, AgBr $5{,}0 \times 10^{-13}$, AgI $8{,}3 \times 10^{-17}$; log β₂ = 7,22.

**Perkiraan.** Kompleks perak yang sama terbentuk pada ketiga garam. Perbedaan hasil kali kelarutan membuat AgCl paling mudah dilarutkan dan AgI paling sukar.

**Penyelesaian.** Untuk AgCl, *K* = $3{,}0 \times 10^{-3}$. Bila *s* mol AgCl melarut, [Ag(NH₃)₂⁺] = [Cl⁻] = *s* dan [NH₃] = 1,0 − 2*s* (bagian kecil berupa Ag⁺ bebas atau Ag(NH₃)⁺ diabaikan):

$$\frac{s^2}{(1{,}0 - 2s)^2} = K \quad\Rightarrow\quad \frac{s}{1{,}0 - 2s} = \sqrt{K} = 0{,}0547 \quad\Rightarrow\quad s = \frac{0{,}0547}{1 + 2(0{,}0547)} = 0{,}049\ \text{M}$$

Untuk AgBr, $\sqrt{K} = \sqrt{5{,}0 \times 10^{-13} \times 10^{7{,}22}} = 2{,}9 \times 10^{-3}$, jadi *s* ≈ $2{,}9 \times 10^{-3}$ M. Untuk AgI, $\sqrt{K} = 3{,}7 \times 10^{-5}$, jadi *s* ≈ $3{,}7 \times 10^{-5}$ M (8,7 mg/L).

**Memahami hasil.** Dalam air, kelarutan AgCl hanya $1{,}3 \times 10^{-5}$ M; dalam amonia 1 M, 0,049 M, hampir 3700 kali lebih besar. AgCl larut sempurna dalam amonia; AgBr hanya sedikit; AgI praktis tidak. Perbedaan ini tidak berasal dari amonia (β₂ sama untuk ketiganya) melainkan dari *K*sp. Dengan hitungan seperti ini, kita tidak perlu menghafal "AgCl larut dalam amonia, AgI tidak": kita dapat menurunkannya.
:::

::: {.kuis}
**Kuis cepat 4.10**

Untuk Ag⁺–NH₃: log *K*₁ = 3,31, log *K*₂ = 3,91. (a) Hitung log β₂. (b) Pada [NH₃] bebas berapa [Ag(NH₃)₂⁺] = [Ag⁺]? (c) Mengapa *K*₂ di sini lebih besar daripada *K*₁, tidak seperti tembaga?
:::

## 4.11 Diagram tangga: membaca spesies dominan sekilas

Persamaan fraksi spesies memberi jawaban tepat, tetapi sering kita hanya perlu tahu: spesies mana yang **dominan** pada kondisi tertentu, dan apakah dua zat akan bereaksi bila dicampur? Untuk itu **diagram tangga** sangat ampuh.

### Tangga asam–basa

Dari persamaan (4.11), $\dfrac{[\text{A}^-]}{[\text{HA}]} = \dfrac{K_\text{a}}{[\text{H}^+]}$, atau dalam logaritma

$$\text{pH} = \text{p}K_\text{a} + \log\frac{[\text{A}^-]}{[\text{HA}]} \qquad \text{(4.17)}$$

Bila pH = p*K*a, [A⁻] = [HA]. Bila pH di bawah p*K*a, HA dominan; di atasnya, A⁻ dominan. Setiap satuan pH menjauh dari p*K*a, perbandingan berubah sepuluh kali. Diagram tangga menggambarkan sumbu pH tegak dengan garis anak tangga di setiap p*K*a; di atas garis tertulis basa, di bawahnya asam.

Untuk asam fosfat dengan p*K*a 2,15; 7,20; 12,35, tangga mempunyai tiga anak tangga dan empat daerah: H₃PO₄ di bawah pH 2,15; H₂PO₄⁻ antara 2,15 dan 7,20; HPO₄²⁻ antara 7,20 dan 12,35; PO₄³⁻ di atas 12,35. Sekilas kita tahu bahwa pada pH 5 (urine yang agak asam) fosfat terutama berupa H₂PO₄⁻, dan pada pH darah 7,4 campuran HPO₄²⁻ dan H₂PO₄⁻ dengan HPO₄²⁻ sedikit lebih banyak.

### Meramalkan reaksi dengan tangga

Letakkan dua sistem pada satu tangga. Dua zat yang **daerah dominannya tidak bertumpang tindih** tidak dapat hidup berdampingan: mereka bereaksi sampai salah satunya habis. Zat yang daerahnya bertumpang tindih dapat berada bersama dalam kesetimbangan.

::: {.contoh}
**Contoh 4.19 · Asam asetat dan hidrogen fosfat**

Apakah asam asetat bereaksi dengan Na₂HPO₄ bila keduanya dicampur dalam jumlah mol sama? Berapa *K*-nya?

**Perkiraan.** Asam asetat (p*K*a 4,76) jauh lebih kuat daripada H₂PO₄⁻ (p*K*a 7,20) yang terbentuk bila HPO₄²⁻ menerima proton. Proton berpindah ke arah asam yang lebih lemah, jadi reaksi berjalan ke kanan, dan *K*-nya kira-kira 10 pangkat selisih p*K*a, sekitar 10²·⁴ atau beberapa ratus.

**Penyelesaian.** Pada tangga pH, CH₃COOH dominan di bawah 4,76; HPO₄²⁻ dominan antara 7,20 dan 12,35. Daerah keduanya tidak bertumpang tindih: tidak ada pH tempat keduanya sama-sama dominan. Mereka bereaksi:

$$\text{CH}_3\text{COOH} + \text{HPO}_4^{2-} \rightleftharpoons \text{CH}_3\text{COO}^- + \text{H}_2\text{PO}_4^- \qquad K = 10^{7{,}20 - 4{,}76} = 10^{2{,}44} = 2{,}8 \times 10^{2}$$

Hasilnya, CH₃COO⁻ (dominan di atas 4,76) dan H₂PO₄⁻ (dominan antara 2,15 dan 7,20), mempunyai daerah yang bertumpang tindih antara pH 4,76 dan 7,20: keduanya dapat hidup berdampingan, dan pH campuran akan berada di daerah itu.

**Memahami hasil.** Tangga mengubah pertanyaan kimia menjadi pertanyaan geometri. Jarak antara dua anak tangga, dalam satuan pH, sama dengan log *K* reaksinya. Bila jaraknya lebih dari sekitar 3, reaksi praktis sempurna (lebih dari 97 % bila mol sama); bila kurang dari 1, reaksi jauh dari sempurna. Kriteria ini akan dipakai lagi untuk menilai apakah suatu titrasi mungkin (Bab 9).
:::

### Tangga kompleks

Hal yang sama berlaku untuk kompleks, dengan sumbu p[L] = −log [L] menggantikan pH, dan log *K*ₙ menggantikan p*K*a. Dari $K_n = [\text{ML}_n]/([\text{ML}_{n-1}][\text{L}])$:

$$\text{p[L]} = \log K_n + \log\frac{[\text{ML}_{n-1}]}{[\text{ML}_n]} \qquad \text{(4.18)}$$

Bila p[L] lebih besar dari log *K*ₙ (ligan sedikit), ML$_{n-1}$ dominan; bila lebih kecil (ligan banyak), ML$_n$ dominan. Untuk Cu–NH₃ anak tangganya di p[NH₃] = 4,04; 3,43; 2,80; 1,48. Dengan amonia bebas 0,10 M (p[NH₃] = 1,0, di bawah 1,48), Cu(NH₃)₄²⁺ dominan, sesuai dengan Contoh 4.17.

![Gambar 4.8 Diagram tangga. (a) Asam asetat dan asam fosfat pada sumbu pH. Daerah CH₃COOH dan HPO₄²⁻ tidak bertumpang tindih, sehingga keduanya bereaksi. (b) Tembaga–amonia pada sumbu p[NH₃]: ligan makin banyak ke arah bawah.](fig/tangga.png)

::: {.kuis}
**Kuis cepat 4.11**

Dengan tangga pH, ramalkan apakah pasangan berikut bereaksi bila dicampur dalam jumlah mol sama, dan hitung log *K*: (a) NH₃ dan HF (p*K*a 9,24 dan 3,17); (b) CH₃COO⁻ dan NH₄⁺.
:::

## 4.12 Aktivitas dan kekuatan ion

Kembali ke teka-teki pembuka: mengapa garam KNO₃, yang tidak bereaksi dengan BaSO₄, menaikkan kelarutannya? Dan mengapa urine yang menurut hitungan konsentrasi lewat jenuh 440 kali, menurut hitungan yang lebih teliti hanya lewat jenuh sekitar 40 kali?

Jawabannya: ion dalam larutan tidak sendirian. Setiap kation dikelilingi "awan" ion yang rata-rata sedikit lebih banyak bermuatan negatif, dan setiap anion oleh awan yang sedikit lebih positif. Awan ini **menyelubungi** muatan ion, sehingga daya tarik Ba²⁺ terhadap SO₄²⁻ melemah. Dengan selubung itu, Ba²⁺ dan SO₄²⁻ kurang "bersemangat" untuk bertemu dan mengendap; endapan menjadi lebih larut. Makin banyak ion di larutan, makin rapat selubungnya, dan makin besar pengaruhnya, berapa pun jenis ion itu.

### Kekuatan ion

Ukuran banyaknya muatan di larutan adalah **kekuatan ion** μ (sering juga ditulis *I*):

$$\mu = \tfrac{1}{2}\sum_i c_i z_i^2 \qquad \text{(4.19)}$$

dengan $c_i$ konsentrasi molar ion *i* dan $z_i$ muatannya. Muatan dikuadratkan: ion bermuatan dua menyumbang empat kali, bermuatan tiga sembilan kali.

::: {.contoh}
**Contoh 4.20 · Menghitung kekuatan ion**

Hitung μ untuk (a) NaCl 0,10 M; (b) Na₂SO₄ 0,010 M; (c) MgCl₂ 0,10 M; (d) campuran KNO₃ 0,010 M dan Na₂SO₄ 0,020 M.

**Perkiraan.** Pada konsentrasi ion yang sama, satu ion bermuatan dua menyumbang empat kali pengaruh ion bermuatan satu karena muatannya dikuadratkan.

**Penyelesaian.** (a) $\tfrac{1}{2}(0{,}10 \times 1 + 0{,}10 \times 1) = 0{,}10$ M.

(b) [Na⁺] = 0,020, [SO₄²⁻] = 0,010: $\tfrac{1}{2}(0{,}020 \times 1 + 0{,}010 \times 4) = 0{,}030$ M.

(c) [Mg²⁺] = 0,10, [Cl⁻] = 0,20: $\tfrac{1}{2}(0{,}10 \times 4 + 0{,}20 \times 1) = 0{,}30$ M.

(d) [K⁺] = [NO₃⁻] = 0,010; [Na⁺] = 0,040; [SO₄²⁻] = 0,020: $\tfrac{1}{2}(0{,}010 + 0{,}010 + 0{,}040 + 0{,}020 \times 4) = 0{,}070$ M.

**Memahami hasil.** Untuk elektrolit 1:1, μ sama dengan konsentrasinya; untuk elektrolit 2:1 atau 1:2, μ tiga kali konsentrasinya; untuk 2:2 (MgSO₄), empat kali. Kekuatan ion campuran adalah jumlah sumbangan semua ion. Garam sukar larut yang konsentrasinya sangat kecil (BaSO₄ 10⁻⁵ M) hampir tidak menyumbang apa pun.
:::

### Aktivitas dan koefisien aktivitas

Misalkan konsentrasi ion bebas 0,050 mol/L dan koefisien aktivitasnya 0,85. Untuk membandingkan keadaan ion dengan acuan, bagi konsentrasi itu dengan konsentrasi standar 1 mol/L, lalu kalikan dengan 0,85. Hasilnya 0,0425. Satuan konsentrasi saling menghapus.

Pada skala konsentrasi, **aktivitas** ditulis

$$a_i = \gamma_i\frac{c_i}{c^\circ} \qquad \text{(4.20)}$$

Di sini *c*ᵢ merupakan konsentrasi spesies bebas, $c^\circ$ konsentrasi standar dan γᵢ koefisien aktivitas. Dalam persamaan berikut, tanda kurung siku pada ungkapan aktivitas menyatakan nilai numerik konsentrasi dalam mol/L dibagi nilai standar itu. Dalam batas pengenceran tak terhingga, γᵢ mendekati satu. Model larutan encer sering memberi γᵢ di bawah satu untuk ion. Pada medium lain nilainya dapat melampaui satu. Koefisien aktivitas ion tunggal bergantung pada konvensi. Dalam praktik, pH ditentukan melalui kalibrasi terhadap larutan penyangga acuan.

Tetapan kesetimbangan yang sejati, yang dihitung dari ΔG°, ditulis dengan aktivitas. Untuk BaSO₄:

$$K_\text{sp} = a_{\text{Ba}^{2+}}a_{\text{SO}_4^{2-}} = \gamma_{\text{Ba}^{2+}}[\text{Ba}^{2+}]\,\gamma_{\text{SO}_4^{2-}}[\text{SO}_4^{2-}] \qquad \text{(4.21)}$$

*K*sp tetap; bila γ mengecil, hasil kali **konsentrasi** harus membesar agar persamaan tetap berlaku. Itulah efek garam: garam lembam menaikkan kelarutan endapan dan menaikkan derajat penguraian asam lemah. Semua tetapan di Lampiran B–D adalah tetapan termodinamika (kekuatan ion nol), kecuali disebut lain.

::: {.kuis}
**Kuis cepat 4.12**

Hitung kekuatan ion (a) K₃PO₄ 0,010 M (anggap terurai sempurna menjadi K⁺ dan PO₄³⁻); (b) campuran HCl 0,050 M dan CaCl₂ 0,010 M.
:::

## 4.13 Persamaan Debye–Hückel dan efek garam pada kesetimbangan

::: {.ilmuwan}
**Jejak ilmuwan · Debye dan Hückel: awan ion**

Sejak Arrhenius mengusulkan pada 1880-an bahwa garam terurai menjadi ion dalam air (gagasan yang memberinya Hadiah Nobel Kimia 1903), para kimiawan menghadapi teka-teki: larutan elektrolit kuat tidak berperilaku seperti larutan ion yang benar-benar bebas. Daya hantar, titik beku, dan kelarutannya menyimpang dari ramalan, bahkan pada konsentrasi kecil.

Pada 1923 Peter Debye, profesor fisika di ETH Zürich, dan asistennya Erich Hückel menerbitkan "Zur Theorie der Elektrolyte" dalam *Physikalische Zeitschrift*. Mereka menggabungkan dua hukum yang sudah dikenal: hukum Coulomb untuk gaya antarion dan sebaran Boltzmann untuk cara ion menyebar karena gerak panas. Hasilnya gambaran setiap ion yang dikelilingi "atmosfer ion" bermuatan berlawanan, dan rumus sederhana: log γ sebanding dengan $-z^2\sqrt{\mu}$. Rumus itu cocok dengan data larutan encer tanpa satu pun parameter yang dicocokkan.

Debye kemudian menerima Hadiah Nobel Kimia 1936 untuk penelitiannya tentang momen dipol dan difraksi. Hückel beralih ke kimia kuantum dan beberapa tahun kemudian merumuskan teori orbital molekul untuk senyawa aromatik yang kini dikenal dengan namanya.

*Pelajaran untuk kita:* teori yang baik sering lahir dari menggabungkan dua hukum lama secara cermat, bukan dari menemukan hukum baru. Debye dan Hückel juga tahu batas teorinya: ia hanya berlaku untuk larutan encer. Rumus yang dipakai analis untuk larutan yang lebih pekat adalah perluasan yang sebagian bersifat empiris.
:::

### Tiga bentuk persamaan

Untuk larutan berair pada 25 °C, **hukum pembatas Debye–Hückel** adalah

$$\log\gamma = -0{,}51\,z^2\sqrt{\mu} \qquad \text{(4.22)}$$

Ia akurat sampai μ sekitar 0,001 M. Untuk kekuatan ion yang lebih tinggi, ukuran ion terhidrasi harus diperhitungkan, karena awan ion tidak dapat mendekat lebih dekat daripada jari-jari ion. Hasilnya **persamaan Debye–Hückel yang diperluas**:

$$\log\gamma = \frac{-0{,}51\,z^2\sqrt{\mu}}{1 + \alpha\sqrt{\mu}/305} \qquad \text{(4.23)}$$

dengan α **ukuran ion terhidrasi efektif** dalam pikometer (Tabel 4.1). Persamaan (4.23) cukup baik sampai μ sekitar 0,1 M. Bila ukuran ion tidak diketahui, analis sering memakai **persamaan Davies**, yang tidak memerlukan parameter ukuran dan cukup baik sampai μ sekitar 0,5 M:

$$\log\gamma = -0{,}51\,z^2\left(\frac{\sqrt{\mu}}{1 + \sqrt{\mu}} - 0{,}3\mu\right) \qquad \text{(4.24)}$$

Tabel 4.1 Ukuran ion terhidrasi efektif α (pm) untuk persamaan (4.23), menurut Kielland (1937).

| α (pm) | Ion bermuatan 1 | Ion bermuatan 2 dan 3 |
|---|---|---|
| 900 | H⁺ | Al³⁺, Fe³⁺, Cr³⁺ |
| 800 | | Mg²⁺, Be²⁺ |
| 600 | Li⁺ | Ca²⁺, Cu²⁺, Zn²⁺, Fe²⁺, Ni²⁺, Mn²⁺ |
| 500 | | Ba²⁺, Sr²⁺, Cd²⁺, Hg²⁺, S²⁻ |
| 450 | Na⁺, CH₃COO⁻, HCO₃⁻, H₂PO₄⁻ | Pb²⁺, CO₃²⁻, C₂O₄²⁻ |
| 400 | | SO₄²⁻, CrO₄²⁻, HPO₄²⁻, PO₄³⁻ |
| 350 | OH⁻, F⁻, SCN⁻, ClO₄⁻ | |
| 300 | K⁺, Cl⁻, Br⁻, I⁻, NO₃⁻, CN⁻ | |
| 250 | NH₄⁺, Ag⁺, Rb⁺, Cs⁺, Tl⁺ | |

Ion kecil seperti H⁺ dan Al³⁺ mempunyai α besar karena mengikat banyak molekul air di sekelilingnya; ion besar seperti Cs⁺ dan NH₄⁺ hanya terhidrasi lemah, sehingga α-nya kecil.

![Gambar 4.9 Koefisien aktivitas terhadap $\sqrt{\mu}$ untuk ion bermuatan 1, 2, dan 3 menurut hukum pembatas (putus-putus), persamaan diperluas dengan α = 450, 600, dan 900 pm (garis tebal), dan persamaan Davies (titik-titik). Ion bermuatan tiga kehilangan lebih dari separuh "keefektifannya" pada μ = 0,02 M.](fig/aktivitas.png)

::: {.contoh}
**Contoh 4.21 · Kelarutan BaSO₄ dalam larutan KNO₃**

Hitung kelarutan BaSO₄ (*K*sp = $1{,}1 \times 10^{-10}$) dalam (a) air murni; (b) KNO₃ 0,050 M. Pakai persamaan (4.23) dengan α Ba²⁺ = 500 pm dan α SO₄²⁻ = 400 pm.

**Perkiraan.** Dalam larutan garam latar yang cukup encer, koefisien aktivitas ion bervalensi dua turun. Konsentrasi jenuh yang diperlukan untuk mencapai hasil kali aktivitas tetap pun meningkat.

**Penyelesaian.** (a) Dalam air murni, μ dari BaSO₄ sendiri hanya sekitar $4 \times 10^{-5}$ M, sehingga γ ≈ 1 dan $s = \sqrt{1{,}1 \times 10^{-10}} = 1{,}05 \times 10^{-5}$ M.

(b) μ = 0,050 M (dari KNO₃). Untuk Ba²⁺:

$$\log\gamma = \frac{-0{,}51 \times 4 \times \sqrt{0{,}050}}{1 + 500\sqrt{0{,}050}/305} = \frac{-0{,}456}{1{,}367} = -0{,}334 \quad\Rightarrow\quad \gamma_{\text{Ba}^{2+}} = 0{,}46$$

Dengan cara sama, $\gamma_{\text{SO}_4^{2-}}$ = 0,44. Dari persamaan (4.21):

$$s = \sqrt{\frac{K_\text{sp}}{\gamma_{\text{Ba}^{2+}}\gamma_{\text{SO}_4^{2-}}}} = \sqrt{\frac{1{,}1 \times 10^{-10}}{0{,}46 \times 0{,}44}} = 2{,}3 \times 10^{-5}\ \text{M}$$

**Memahami hasil.** Garam yang sama sekali tidak bereaksi dengan BaSO₄ menaikkan kelarutannya **2,2 kali**. Efeknya besar karena kedua ion bermuatan dua. Untuk AgCl dalam KNO₃ 0,10 M, kenaikannya hanya sekitar 1,3 kali. Dalam gravimetri sulfat dengan larutan yang kaya garam, efek ini menambah kehilangan endapan. Karena itu sedikit kelebihan ion senama tetap diperlukan; efek ion senama jauh lebih besar daripada efek garam.
:::

![Gambar 4.10 Efek garam. Kelarutan BaSO₄ relatif terhadap kelarutannya dalam air murni, sebagai fungsi kekuatan ion dari garam lembam (persamaan Debye–Hückel diperluas). Untuk perbandingan: AgCl, yang ionnya bermuatan satu.](fig/efek-garam.png)

### Aktivitas dan pH

Elektrode kaca merespons aktivitas H⁺, bukan konsentrasinya. Dalam HCl 0,10 M, μ = 0,10 dan $\gamma_{\text{H}^+}$ = 0,83 (α = 900 pm), sehingga

$$\text{pH} = -\log(0{,}83 \times 0{,}10) = 1{,}08$$

bukan 1,00. Dalam HCl 0,010 M, γ = 0,91 dan pH = 2,04. Selisih 0,04–0,08 satuan pH ini lebih besar daripada ketelitian pH meter yang baik (±0,02). Ketika hasil pengukuran pH dibandingkan dengan hitungan, aktivitas harus diperhitungkan.

Hal yang sama berlaku untuk tetapan asam. Dalam NaCl 0,10 M, tetapan "konsentrasi" asam asetat, $K_\text{c} = [\text{H}^+][\text{OAc}^-]/[\text{HOAc}] = K_\text{a}/(\gamma_{\text{H}^+}\gamma_{\text{OAc}^-})$, adalah $2{,}7 \times 10^{-5}$ (p*K*c = 4,56), bukan $1{,}75 \times 10^{-5}$ (4,76). Asam lemah tampak lebih kuat dalam larutan garam. Untuk pekerjaan yang teliti, misalnya larutan penyangga baku, perbedaan 0,2 satuan p*K* ini tidak dapat diabaikan.

::: {.awas}
**Awas: kapan aktivitas boleh diabaikan?**

Dalam sebagian besar perhitungan di buku ini kita memakai konsentrasi, karena (1) larutannya cukup encer, (2) tetapan kesetimbangan sendiri jarang diketahui lebih baik dari 10–20 %, dan (3) yang dicari sering pola, bukan angka ketiga di belakang koma. Namun aktivitas **harus** diperhitungkan bila kekuatan ion di atas sekitar 0,01 M dan ion bermuatan dua atau lebih terlibat, bila hasil dibandingkan dengan pengukuran elektrode (pH, ion selektif), dan bila kelarutan endapan dalam larutan yang kaya garam menentukan galat. Cara praktis di laboratorium: tambahkan elektrolit lembam dalam jumlah besar ke sampel dan standar sekaligus, sehingga kekuatan ionnya sama dan koefisien aktivitas saling meniadakan. Cara ini disebut penyangga kekuatan ion dan dipakai, misalnya, pada pengukuran dengan elektrode ion selektif.
:::

::: {.inti}
**Inti bab**

Satu gagasan menyatukan seluruh bab: pada kesetimbangan, perbandingan aktivitas hasil dan pereaksi tetap, dan tetapan itu dapat dihitung dari energi bebas. Kelarutan, asam–basa, dan kompleks hanyalah tiga jenis reaksi dengan tiga nama tetapan (*K*sp, *K*a, β), dan semua dapat digabungkan dengan aturan yang sama. Kekuatan seorang analis terletak pada dua kebiasaan: **menuliskan semua yang terjadi** di larutan (termasuk air dan ion lain), lalu **menguji setiap pendekatan**. Konsentrasi adalah perkiraan pertama; aktivitas adalah kenyataannya.
:::

::: {.kuis}
**Kuis cepat 4.13**

Hitung koefisien aktivitas Ca²⁺ dalam larutan dengan μ = 0,010 M menggunakan (a) hukum pembatas; (b) persamaan diperluas (α = 600 pm); (c) persamaan Davies. Mana yang paling kamu percaya, dan mengapa?
:::

## Menuju bab berikutnya

Kita kembali ke urine. Hitungan sederhana di awal bab menyebut urine sekitar 440 kali lewat jenuh terhadap kalsium oksalat. Sekarang kita tahu di mana hitungan itu terlalu sederhana. Urine kaya garam, sehingga koefisien aktivitas ion bermuatan dua jauh di bawah satu, dan hasil kali **aktivitas** kalsium dan oksalat jauh lebih kecil dari hasil kali konsentrasinya. Sebagian kalsium terikat sitrat dan sebagian oksalat terikat magnesium sebagai kompleks yang larut. Setelah semua itu diperhitungkan, lewat jenuhnya turun menjadi beberapa puluh kali, dan sisanya ditahan oleh kinetika: kristal sulit terbentuk dan inhibitor menahan pertumbuhannya.

Bab ini membangun alat-alat yang diperlukan untuk penalaran semacam itu: tetapan kesetimbangan dan hubungannya dengan energi bebas, cara menggabungkan tetapan, kelarutan dan ion senama, asam–basa lemah dan kuat, kompleks dan tetapan pembentukan bertahap, diagram tangga, serta aktivitas dan koefisien aktivitas.

Namun hampir setiap soal di bab ini dapat diselesaikan dengan **satu** kesetimbangan utama. Urine menunjukkan bahwa kenyataan tidak begitu: kalsium sekaligus mengendap, membentuk kompleks dengan sitrat, dan dipengaruhi pH lewat oksalat dan sitrat yang dapat terprotonasi. Ketika beberapa kesetimbangan berbagi satu spesies, hitungan "satu persamaan" dapat meleset jauh. Bab 5 membangun cara yang tidak pernah gagal untuk keadaan seperti itu, metode sistematis dengan neraca massa dan neraca muatan, dan memakainya untuk kelarutan yang bergantung pada pH, asam poliprotik, dan larutan penyangga, dimulai dari penyangga paling penting bagi hidup kita: darah.
