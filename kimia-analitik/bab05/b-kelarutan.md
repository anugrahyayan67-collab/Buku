## 5.4 Kelarutan yang dipengaruhi pH

Pada contoh CaCO₃ kita melihat bahwa sebagian karbonat terlarut menerima proton dan berubah menjadi bikarbonat. Apa yang terjadi jika pH larutan jenuh yang masih bersentuhan dengan padatan itu kita turunkan? Makin banyak karbonat menerima proton, sehingga konsentrasi CO₃²⁻ bebas turun, hasil kali ion turun ke bawah *K*sp, dan lebih banyak CaCO₃ larut.

Penalaran yang sama berlaku untuk setiap anion yang dapat menerima proton, misalnya OH⁻, CO₃²⁻, C₂O₄²⁻, PO₄³⁻, F⁻, CrO₄²⁻, dan S²⁻. Sebaliknya, Cl⁻, Br⁻, dan I⁻ adalah basa konjugat asam kuat, sehingga praktis tetap dalam bentuk ionnya pada pH yang lazim dipakai. Sulfat berada di antara keduanya: p*K*a HSO₄⁻ ialah 1,99 (Tabel C.1), sehingga di sekitar pH 2 konsentrasi HSO₄⁻ dan SO₄²⁻ masih hampir sama, dan baru pada pH yang jauh lebih tinggi bagian sulfat yang terprotonasi menjadi kecil.

### Kelarutan pada pH yang dikendalikan

Bayangkan ada 100 ion fluorida yang berasal dari CaF₂. Jika 60 di antaranya menerima proton dan menjadi HF, larutan tetap mengandung 100 atom fluor, tetapi hanya 40 yang masuk ke [F⁻] dalam *K*sp. Besaran yang kita perlukan ialah **fraksi bebas**, dalam contoh ini 40/100 = 0,40. Untuk anion A⁻ yang hanya dapat berubah menjadi HA, bentuk umumnya diperoleh dengan membagi konsentrasi A⁻ dengan konsentrasi total kedua bentuk.

$$\alpha_{\text{A}^-} = \frac{[\text{A}^-]}{[\text{HA}] + [\text{A}^-]} = \frac{K_\text{a}}{K_\text{a} + [\text{H}^+]} \qquad \text{(5.3)}$$

Untuk garam MA, neraca massa memberi *s* = [M] = [HA] + [A⁻], sehingga [A⁻] = $\alpha_\text{A}s$, dan

$$K_\text{sp} = s \cdot \alpha_\text{A}s \quad\Rightarrow\quad s = \sqrt{\frac{K_\text{sp}}{\alpha_\text{A}}}$$

Untuk garam MA₂ (misalnya CaF₂), [A total] = 2*s*, sehingga $K_\text{sp} = s(2\alpha_\text{A}s)^2$ dan $s = \left(K_\text{sp}/4\alpha_\text{A}^2\right)^{1/3}$.

Pada pH tetap, pengaruh protonasi dapat digabungkan ke dalam **hasil kali kelarutan bersyarat**. Untuk MA, $K'_\mathrm{sp}=K_\mathrm{sp}/\alpha_{\mathrm A}$, sehingga konsentrasi total anion dapat langsung dipakai dalam hitungan. Perhatikan pangkatnya: pada MA₂ konsentrasi anion muncul dua kali, sehingga pembaginya menjadi α². Karena α bergantung pada pH, tetapan bersyarat hanya berlaku pada satu pH dan harus dihitung ulang bila pH berubah. Kita akan memakai gagasan yang sama pada titrasi kompleksometri di Bab 11.

::: {.contoh}
**Contoh 5.5 · Kelarutan CaF₂ pada berbagai pH**

Hitung kelarutan CaF₂ (*K*sp = 3,9 × 10⁻¹¹) dalam larutan yang pH-nya dijaga 7,0; 4,0; 3,0; 2,0; dan 1,0. p*K*a HF = 3,17.

**Perkiraan.** Selama pH jauh di atas p*K*a, hampir semua fluorida berupa F⁻ sehingga kelarutannya sama dengan dalam air. Untuk setiap satuan pH di bawah p*K*a, α turun sekitar sepuluh kali, dan karena *s* ∝ α^(−2/3), kelarutan naik sekitar $10^{2/3} \approx 4{,}6$ kali per satuan pH.

**Penyelesaian.** Kita kerjakan satu baris tabel sebagai contoh. Pada pH 3,00, [H⁺] = 1,00 × 10⁻³ M. Dari p*K*a HF = 3,17 diperoleh *K*a = 6,76 × 10⁻⁴, sehingga bagian fluorida yang bebas adalah

$$\alpha_{\mathrm F^-}=\frac{6{,}76\times10^{-4}}{6{,}76\times10^{-4}+1{,}00\times10^{-3}}=0{,}403.$$

Setiap mol CaF₂ memberi dua mol fluorida, sehingga jika *s* mol padatan larut per liter, [Ca²⁺] = *s* dan [F⁻] = 2α*s*. Karena konsentrasi fluorida dikuadratkan dalam *K*sp, $K_\mathrm{sp}=s(2\alpha s)^2=4\alpha^2s^3$, dan *s* diperoleh dengan akar pangkat tiga.

$$s=\left(\frac{3{,}9\times10^{-11}}{4(0{,}403)^2}\right)^{1/3}=3{,}91\times10^{-4}\ \mathrm{mol/L}.$$

Langkah yang sama diulang pada pH lainnya. Kolom terakhir membandingkan kelarutan pada setiap pH dengan kelarutan pada pH 7.

| pH | $\alpha_{\text{F}^-}$ | *s* (M) | *s*/*s*(air) |
|---|---|---|---|
| 7,0 | 0,9999 | 2,14 × 10⁻⁴ | 1,00 |
| 4,0 | 0,871 | 2,34 × 10⁻⁴ | 1,10 |
| 3,0 | 0,403 | 3,91 × 10⁻⁴ | 1,83 |
| 2,0 | 0,0633 | 1,34 × 10⁻³ | 6,3 |
| 1,0 | 0,00672 | 6,00 × 10⁻³ | 28 |

**Memahami hasil.** Selama pH di atas sekitar p*K*a + 1 (4,2), asam hampir tidak berpengaruh. Di bawah p*K*a, kelarutan naik dengan laju yang diramalkan perkiraan: dari pH 2 ke pH 1 kelarutan naik 4,5 kali. Pada pH 1 (HCl 0,1 M), CaF₂ 28 kali lebih larut daripada dalam air, sekitar 0,47 g/L. Inilah sebabnya batuan fluorit dapat dilarutkan dengan asam kuat untuk analisis, sedangkan dalam air netral ia hampir tidak larut.
:::

![Gambar 5.2 Logaritma kelarutan CaF₂ dan CaC₂O₄ terhadap pH. Garis putus-putus: kelarutan dalam air tanpa pengaruh asam; garis titik-titik: p*K*a anion. Kelarutan mulai naik ketika pH turun di bawah p*K*a anion yang paling basa (HF 3,17; HC₂O₄⁻ 4,27).](fig/kelarutan-ph.png)

Kalsium oksalat menunjukkan pola yang sama, tetapi dengan dua tahap protonasi (p*K*a₁ = 1,250, p*K*a₂ = 4,266). Kelarutannya dalam M adalah 4,1 × 10⁻⁵ pada pH 7, 7,0 × 10⁻⁵ pada pH 4, 1,8 × 10⁻⁴ pada pH 3, dan 6,1 × 10⁻⁴ pada pH 2. Sifat ini dimanfaatkan dalam penentuan gravimetri kalsium (Bab 7). Oksalat ditambahkan ke larutan yang **asam** sehingga belum terbentuk endapan, lalu pH dinaikkan perlahan dengan urea, yang terurai menjadi amonia ketika dipanaskan. Karena [C₂O₄²⁻] bebas naik perlahan dan merata di seluruh larutan, kristal CaC₂O₄ tumbuh besar dan murni. Jadi, di sini mengendalikan pH berarti mengendalikan laju pengendapan.

::: {.otak}
**Otak-atik: email gigi dan minuman asam**

Mineral email gigi dapat dimodelkan sebagai hidroksiapatit, Ca₅(PO₄)₃OH. Ketika cairan di sekitar mineral menjadi lebih asam, sebagian PO₄³⁻ menerima proton dan berubah menjadi HPO₄²⁻ atau H₂PO₄⁻, dan konsentrasi OH⁻ juga turun. Kedua perubahan itu menurunkan hasil kali ion $Q=[\mathrm{Ca}^{2+}]^5[\mathrm{PO}_4^{3-}]^3[\mathrm{OH}^-]$ dalam model ideal. Bila *Q* turun di bawah *K*sp, pelarutan mineral menjadi mungkin.

Sekarang bandingkan dua cairan dengan pH sama, tetapi kadar kalsium berbeda. Jika [Ca²⁺] bebas pada cairan kedua dua kali lebih besar dan konsentrasi ion lain tetap, nilai *Q* menjadi 2⁵ = 32 kali lebih besar. Karena itu, angka pH kritis yang sering dikutip, sekitar 5,5, hanyalah perkiraan: kadar kalsium dan fosfat dalam cairan ikut menentukan kapan cairan itu mencapai batas jenuh. Fluorida juga dapat masuk ke struktur apatit dan mengubah kelarutannya. Untuk mineral dengan komposisi berbeda, kita perlu memakai tetapan yang sesuai.
:::

::: {.kuis}
**Kuis cepat 5.4**

(a) Mengapa kelarutan AgCl praktis tidak berubah antara pH 1 dan pH 10, padahal kelarutan Ag₂CO₃ berubah sangat besar? (b) Hitung kelarutan CaC₂O₄ pada pH 4,0 dan bandingkan dengan pada pH 7,0 (*K*sp = 1,7 × 10⁻⁹; p*K*a oksalat 1,250 dan 4,266).
:::

## 5.5 Kelarutan yang dipengaruhi pembentukan kompleks

Gagasan yang sama berlaku dari sisi kation. Bila ada ligan L yang mengikat ion logam M, sebagian logam terlarut berada sebagai ML, ML₂, dan seterusnya. Akibatnya konsentrasi M bebas turun, hasil kali ion turun di bawah *K*sp, dan lebih banyak padatan larut.

Kita sudah menemui dua contoh di Bab 4, yaitu AgCl yang larut dalam amonia dan AgBr yang larut dalam tiosulfat. Sekarang gagasan itu kita rumuskan secara umum. Dengan tetapan keseluruhan β*ₙ* (subbab 4.10), konsentrasi total logam terlarut adalah

$$c_\text{M} = [\text{M}] + [\text{ML}] + [\text{ML}_2] + \cdots = [\text{M}](1 + \beta_1[\text{L}] + \beta_2[\text{L}]^2 + \cdots)$$

Fraksi logam yang bebas, $\alpha_\text{M} = [\text{M}]/c_\text{M}$, adalah

$$\alpha_\text{M} = \frac{1}{1 + \beta_1[\text{L}] + \beta_2[\text{L}]^2 + \cdots} \qquad \text{(5.4)}$$

Untuk garam MX yang larut ke dalam larutan ligan, *s* = *c*ₘ = [X], dan $K_\text{sp} = \alpha_\text{M}s \cdot s$, sehingga

$$s = \sqrt{\frac{K_\text{sp}}{\alpha_\text{M}}}$$

Rumus ini sejajar dengan rumus di subbab 5.4: di sana anion "disembunyikan" oleh H⁺, di sini kation disembunyikan oleh ligan. Bila kedua hal terjadi bersamaan, tetapan bersyarat menjadi $K'_\text{sp} = K_\text{sp}/(\alpha_\text{M}\alpha_\text{A})$.

::: {.contoh}
**Contoh 5.6 · AgCl dalam larutan amonia**

Hitung kelarutan AgCl (*K*sp = 1,8 × 10⁻¹⁰) dalam larutan amonia 0,010 M; 0,10 M; dan 1,0 M. Untuk Ag⁺–NH₃, log *K*₁ = 3,31 dan log *K*₂ = 3,91. Abaikan protonasi NH₃.

**Perkiraan.** Untuk NH₃ 0,10 M, β₂[NH₃]² = 10⁷·²² × 0,01 ≈ 1,7 × 10⁵, jauh lebih besar daripada suku lain, sehingga $s \approx \sqrt{1{,}8 \times 10^{-10} \times 1{,}7 \times 10^5} \approx 5 \times 10^{-3}$ M. Karena suku β₂[NH₃]² dominan, *s* ≈ [NH₃]√(*K*sp β₂), jadi kelarutan sebanding dengan [NH₃].

**Penyelesaian.** Sebut konsentrasi amonia bebas *L*. Karena AgNH₃⁺ mengikat satu NH₃ dan Ag(NH₃)₂⁺ mengikat dua, neraca amonia (dengan mengabaikan protonasi) menjadi

$$F=L+[\mathrm{AgNH}_3^+]+2[\mathrm{Ag(NH}_3)_2^+].$$

Untuk setiap dugaan *L*, hitung $D=1+\beta_1L+\beta_2L^2$ dengan β₁ = 10³·³¹ dan β₂ = 10⁷·²². Karena [Ag⁺] = *s*/*D* dan [Cl⁻] = *s*, kita memperoleh $s=\sqrt{K_\mathrm{sp}D}$. Bagian perak yang mengikat satu dan dua ligan berturut-turut adalah β₁*L*/*D* dan β₂*L*²/*D*.

Misalnya, untuk *F* = 0,10 M, dugaan pertama dengan menganggap seluruh amonia bebas memberi *s* sekitar 0,00547 M. Karena hampir setiap ion perak mengikat dua NH₃, *L* tinggal sekitar 0,10 − 2(0,00547) = 0,0891 M, lalu *s* dihitung lagi dengan nilai *L* ini. Bila perhitungan diulang dengan memakai kedua fraksi kompleks sampai neraca terpenuhi, hasilnya *L* ≈ 0,0901 M dan *s* = 0,00493 M.

| Amonia total awal (M) | *s* (M) | *s* (g AgCl/L) | *s*/*s*(air) | $\alpha_{\text{Ag}^+}$ |
|---|---|---|---|---|
| 0,010 | 4,96 × 10⁻⁴ | 0,071 | 37 | 7,3 × 10⁻⁴ |
| 0,10 | 4,93 × 10⁻³ | 0,71 | 370 | 7,4 × 10⁻⁶ |
| 1,0 | 4,93 × 10⁻² | 7,1 | 3700 | 7,4 × 10⁻⁸ |

**Memahami hasil.** Pada baris terakhir, hampir 10 % amonia awal terikat pada perak, sehingga mengabaikannya akan membuat kelarutan terhitung terlalu besar. Meski begitu, ketika kompleks dengan dua ligan mendominasi, proporsi amonia yang terikat hampir sama pada setiap konsentrasi. Alasannya terlihat bila kita menulis $k=\sqrt{K_\mathrm{sp}\beta_2}$: dari *s* ≈ *kL* dan *L* ≈ *F* − 2*s* kita peroleh $s\approx kF/(1+2k)$, sehingga *s* tetap sebanding dengan *F*. Jika *F* dilipatduakan, *s* juga hampir dua kali lipat.

Dalam amonia 1,0 M yang sama, AgBr hanya larut 2,9 × 10⁻³ M dan AgI 3,7 × 10⁻⁵ M, karena *K*sp keduanya jauh lebih kecil. Perbedaan inilah yang dipakai di analisis anion (Bab 6) untuk membedakan klorida, bromida, dan iodida: endapan perak halida yang larut dalam amonia encer adalah AgCl.
:::

### Pengendapan dan kompleks bersama-sama: memisahkan logam dengan penyangga amonia

Kasus yang paling bermanfaat terjadi ketika pH dan ligan bekerja bersamaan. Dalam larutan amonia, NH₃ menghasilkan OH⁻ dan sekaligus menjadi ligan. Logam yang membentuk kompleks amina kuat (Cu²⁺, Zn²⁺, Ni²⁺, Co²⁺, Cd²⁺, Ag⁺) tertahan di larutan, sedangkan logam yang tidak membentuk kompleks amina tetapi hidroksidanya sangat sukar larut (Fe³⁺, Al³⁺, Cr³⁺) mengendap. Inilah dasar pemisahan golongan III di analisis kualitatif (Bab 6).

::: {.contoh}
**Contoh 5.7 · Zn²⁺ dan Fe³⁺ dalam penyangga amonia**

Larutan berisi Zn²⁺ dan Fe³⁺ masing-masing 0,010 M diberi penyangga NH₃/NH₄Cl dengan [NH₃] bebas 0,50 M dan [NH₄⁺] 0,50 M (pH = p*K*a = 9,24). Apakah masing-masing mengendap sebagai hidroksida? *K*sp Zn(OH)₂ = 3,0 × 10⁻¹⁶; *K*sp Fe(OH)₃ = 2 × 10⁻³⁹; untuk Zn²⁺–NH₃, log β₄ = 8,89 (log *K*₁…*K*₄ = 2,21; 2,29; 2,36; 2,03). Fe³⁺ tidak membentuk kompleks amina yang berarti.

**Rencana.** Hitung [OH⁻] dari pH, lalu hitung [M] bebas terbesar yang masih dapat ada tanpa endapan. Untuk seng, bandingkan batas itu dengan [Zn²⁺] bebas yang tersisa setelah sebagian besar seng terikat amonia.

**Perkiraan.** Pada pH 9,24, OH⁻ sekitar 2 × 10⁻⁵ M. Dengan *K*sp sekecil 10⁻³⁹, besi pasti mengendap habis karena tidak ada ligan yang menahannya. Seng sendirian juga akan mengendap, tetapi amonia 0,50 M dengan log β₄ hampir 9 dapat mengikat seng menjadi kompleks puluhan juta kali lebih banyak daripada ion bebasnya, jadi seng kemungkinan besar tetap larut.

**Penyelesaian.** Pada pH 9,24, pOH = 4,76 dan [OH⁻] = 10⁻⁴·⁷⁶ = 1,74 × 10⁻⁵ M; angka sebelum pembulatan dipakai dalam perhitungan berikut.

*Seng.* Pada batas jenuh, [Zn²⁺] = *K*sp/[OH⁻]² = 9,93 × 10⁻⁷ M. Nilai ini kita bandingkan dengan seng **bebas** yang ada bila seluruh 0,010 M seng tetap larut. Pada [NH₃] bebas 0,50 M, faktor pembentukan kompleksnya adalah

$$\frac{1}{\alpha_{\text{Zn}}} = 1 + \sum_{n=1}^{4}\beta_n(0{,}50)^n = 4{,}9 \times 10^7$$

Jadi [Zn²⁺] ≈ 0,010/(4,9 × 10⁷) = 2,0 × 10⁻¹⁰ M, sekitar lima ribu kali di bawah batas jenuh. **Zn(OH)₂ tidak mengendap** dalam model ini, meskipun seng totalnya jauh melampaui batas untuk ion bebas.

*Besi.* Pada batas jenuh, [Fe³⁺] = 2 × 10⁻³⁹/(10⁻⁴·⁷⁶)³ = 3,8 × 10⁻²⁵ M. Karena tidak ada ligan yang menahan besi, konsentrasi awal 0,010 M jauh melampaui batas itu dan **Fe(OH)₃ mengendap**. Angka yang sangat kecil tadi hanya menyatakan Fe³⁺ bebas; untuk menghitung besi terlarut total dengan teliti, spesies hasil hidrolisis juga perlu diperhitungkan.

**Memahami hasil.** Penyangga amonia memainkan dua peran: NH₃ mengikat seng, sedangkan perbandingan NH₃ terhadap NH₄⁺ menentukan pH dan dengan demikian [OH⁻]. Dari pH saja kita hanya dapat menghitung batas jenuh ion bebas; untuk memutuskan apakah endapan terbentuk, kita masih perlu tahu berapa banyak logam yang terikat oleh ligan.
:::

### Ligan yang juga basa

Peran ganda amonia pada Contoh 5.7 perlu diperhatikan baik-baik: ia ligan, tetapi juga basa. Hanya bentuk NH₃ yang mengikat logam, bukan NH₄⁺, sehingga [L] bebas dalam persamaan (5.4) adalah $\alpha_\text{L}$ kali konsentrasi total ligan yang tidak terikat logam, dengan $\alpha_\text{L} = K_\text{a}/(K_\text{a} + [\text{H}^+])$ untuk pasangan NH₄⁺/NH₃. Hal yang sama berlaku untuk hampir semua ligan penting dalam analisis (CN⁻, EDTA, oksalat, sitrat, tiosulfat dalam asam): **kekuatan pengompleks bergantung pada pH**, dan ketergantungan itu sering lebih besar daripada perbedaan β antarlogam. Bab 11 membangun titrasi kompleksometri di atas gagasan ini.

::: {.contoh}
**Contoh 5.8 · AgCl dalam amonia pada tiga pH**

Sebelum AgCl ditambahkan, jumlah NH₃ dan NH₄⁺ dalam setiap larutan adalah 0,50 mol per liter; sesudah pelarutan, amonia yang terikat pada perak juga termasuk dalam jumlah total tersebut. Anggap tidak ada klorida awal, volume tetap, dan pengatur pH tidak mengikat perak. Hitung kelarutan AgCl pada pH 8,00, 9,24 dan 11,00. Bandingkan dengan kelarutan dalam air murni. Gunakan *K*sp = 1,8 × 10⁻¹⁰, log β₁ = 3,31, log β₂ = 7,22 dan p*K*a NH₄⁺ = 9,244.

**Perkiraan.** Bila Ag(NH₃)₂⁺ dominan, AgCl + 2NH₃ ⇌ Ag(NH₃)₂⁺ + Cl⁻ dengan *K* = *K*sp β₂ = 1,8 × 10⁻¹⁰ × 1,7 × 10⁷ = 3,0 × 10⁻³, sehingga *s*² = *K*[NH₃]² dan *s* ≈ 0,055[NH₃]. Pada pH 8, hanya sekitar 5 % amonia berupa NH₃ (0,027 M), jadi *s* ≈ 1,5 × 10⁻³ M. Pada pH 11 hampir semua berupa NH₃, *s* ≈ 0,025 M.

**Penyelesaian.** Dalam neraca amonia, bagian yang terikat pada perak dan bagian yang belum terikat dihitung secara terpisah. Dari bagian yang belum terikat, hanya fraksi $a=1/(1+10^{9{,}244-\mathrm{pH}})$ yang berupa NH₃, sedangkan sisanya NH₄⁺. Bila *L* menyatakan konsentrasi NH₃ bebas seperti pada Contoh 5.6, konsentrasi gabungan NH₃ dan NH₄⁺ yang belum terikat ialah *L*/*a*, dan besaran inilah yang menggantikan suku *L* dalam neraca amonia.

$$0{,}50=\frac{L}{a}+s\frac{\beta_1 L+2\beta_2 L^2}{1+\beta_1L+\beta_2 L^2}.$$

Pada pH 9,24, misalnya, *a* = 0,498. Dengan *s* = 0,01290 M, sekitar 0,0258 M amonia terikat pada perak, sehingga dari sisa 0,4742 M hanya sekitar 0,498 × 0,4742 = 0,236 M yang berupa NH₃ bebas. Konsentrasi inilah yang dipakai untuk menghitung fraksi Ag⁺ bebas.

| pH | $\alpha_{\text{NH}_3}$ | [NH₃] bebas (M) | *s* (M) | mg AgCl/L |
|---|---|---|---|---|
| 8,00 | 0,054 | 0,0268 | 1,47 × 10⁻³ | 211 |
| 9,24 | 0,498 | 0,236 | 1,29 × 10⁻² | 1850 |
| 11,00 | 0,983 | 0,444 | 2,43 × 10⁻² | 3480 |

Dalam air murni *s* = √(1,8 × 10⁻¹⁰) = 1,34 × 10⁻⁵ M. Jadi amonia 0,50 M menaikkan kelarutan 110 kali pada pH 8 dan 1800 kali pada pH 11.

**Memahami hasil.** Dengan amonia total yang sama, menaikkan pH dari 8 ke 11 menaikkan kelarutan 16,5 kali, hanya karena makin banyak amonia berada dalam bentuk yang dapat mengikat Ag⁺. Inilah kimia di balik uji klorida klasik: endapan AgCl putih larut dalam amonia encer, lalu muncul kembali ketika larutan diasamkan dengan HNO₃, karena asam mengubah NH₃ menjadi NH₄⁺ dan "melepaskan" Ag⁺ dari kompleksnya. AgBr dan AgI, yang *K*sp-nya ratusan sampai jutaan kali lebih kecil, hampir tidak larut dalam amonia encer pada pH berapa pun; perbedaan itulah yang dipakai untuk membedakan ketiga halida dalam analisis kualitatif.
:::

### Kompleks dengan anion endapannya sendiri

Ligan tidak harus zat asing. Banyak ion logam membentuk kompleks dengan **anion endapannya sendiri**: Ag⁺ dengan Cl⁻ membentuk AgCl(aq) dan AgCl₂⁻; Pb²⁺ dengan I⁻ membentuk PbI₃⁻ dan PbI₄²⁻; Al³⁺, Zn²⁺, Pb²⁺, dan Sn²⁺ dengan OH⁻ berlebih membentuk anion hidrokso seperti Al(OH)₄⁻ dan Zn(OH)₄²⁻. Akibatnya, ketika anion senama ditambahkan, kelarutan mula-mula turun (efek ion senama, Bab 4), mencapai **minimum**, lalu naik lagi ketika kompleks mulai dominan. Hidroksida yang larut kembali dalam basa berlebih disebut **amfoter**. Ada dua akibat praktis: pengendap tidak boleh ditambahkan "sebanyak-banyaknya" dalam gravimetri (Bab 7), dan NaOH berlebih dapat memisahkan Al, Zn, Pb, dan Sn dari Fe, Mn, dan Mg dalam analisis kualitatif (Bab 6).

::: {.kuis}
**Kuis cepat 5.5**

(a) Hitung kelarutan AgBr (*K*sp = 5,0 × 10⁻¹³) dalam amonia 1,0 M. (b) Bila [NH₃] dinaikkan dari 1,0 M menjadi 2,0 M, kelarutan AgCl menjadi berapa kali semula? Mengapa? Anggap konsentrasi amonia yang diberikan adalah konsentrasi total awal dan abaikan protonasi seperti pada Contoh 5.6.
:::
