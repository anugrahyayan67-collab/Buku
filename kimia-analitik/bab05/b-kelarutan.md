## 5.4 Kelarutan yang dipengaruhi pH

Contoh CaCO₃ di subbab sebelumnya memuat gagasan umum yang sangat berguna: bila anion garam sukar larut adalah basa, asam "mencuri" anion itu dari kesetimbangan kelarutan, sehingga lebih banyak padatan melarut. Hampir semua anion yang membentuk endapan penting dalam analisis adalah basa: OH⁻, CO₃²⁻, C₂O₄²⁻, PO₄³⁻, F⁻, CrO₄²⁻, dan S²⁻. Hanya anion dari asam kuat (Cl⁻, Br⁻, I⁻, SO₄²⁻ pada pH di atas 2) yang praktis tidak terpengaruh.

### Kelarutan pada pH yang dikendalikan

Kasus yang paling sering dalam praktik adalah larutan yang **pH-nya dijaga tetap** oleh penyangga atau oleh asam berlebih. Bila pH tetap, fraksi anion yang berada dalam bentuk terdeprotonasi penuh juga tetap. Sebut fraksi itu $\alpha_\text{A}$ (lambang yang dibakukan di subbab 5.10). Untuk asam monoprotik HA,

$$\alpha_{\text{A}^-} = \frac{[\text{A}^-]}{[\text{HA}] + [\text{A}^-]} = \frac{K_\text{a}}{K_\text{a} + [\text{H}^+]} \qquad \text{(5.3)}$$

Untuk garam MA, neraca massa memberi *s* = [M] = [HA] + [A⁻], sehingga [A⁻] = $\alpha_\text{A}s$, dan

$$K_\text{sp} = s \cdot \alpha_\text{A}s \quad\Rightarrow\quad s = \sqrt{\frac{K_\text{sp}}{\alpha_\text{A}}}$$

Untuk garam MA₂ (misalnya CaF₂), [A total] = 2*s*, sehingga $K_\text{sp} = s(2\alpha_\text{A}s)^2$ dan $s = \left(K_\text{sp}/4\alpha_\text{A}^2\right)^{1/3}$.

Cara berpikir yang lebih umum adalah menggabungkan *K*sp dan α menjadi **hasil kali kelarutan bersyarat**, $K'_\text{sp} = K_\text{sp}/\alpha_\text{A}$ untuk garam MA. *K*′sp adalah tetapan yang "berlaku" pada pH tertentu, ditulis dengan **konsentrasi total** anion (semua bentuk protonasinya), bukan hanya bentuk A⁻. Begitu *K*′sp dihitung, semua rumus Bab 4 dapat dipakai lagi tanpa perubahan. Gagasan tetapan bersyarat ini akan muncul berulang kali, terutama di titrasi kompleksometri (Bab 11).

::: {.contoh}
**Contoh 5.5 · Kelarutan CaF₂ pada berbagai pH**

Hitung kelarutan CaF₂ (*K*sp = 3,9 × 10⁻¹¹) dalam larutan yang pH-nya dijaga 7,0; 4,0; 3,0; 2,0; dan 1,0. p*K*a HF = 3,17.

**Perkiraan.** Selama pH jauh di atas p*K*a, hampir semua fluorida berupa F⁻ dan kelarutan sama dengan dalam air. Setiap satuan pH di bawah p*K*a, α turun sekitar sepuluh kali; karena *s* ∝ α^(−2/3), kelarutan naik sekitar $10^{2/3} \approx 4{,}6$ kali per satuan pH.

**Penyelesaian.** $\alpha_{\text{F}^-} = K_\text{a}/(K_\text{a} + [\text{H}^+])$ dengan $K_\text{a} = 10^{-3{,}17} = 6{,}8 \times 10^{-4}$, lalu $s = (K_\text{sp}/4\alpha^2)^{1/3}$:

| pH | $\alpha_{\text{F}^-}$ | *s* (M) | *s*/*s*(air) |
|---|---|---|---|
| 7,0 | 0,9999 | 2,14 × 10⁻⁴ | 1,00 |
| 4,0 | 0,871 | 2,34 × 10⁻⁴ | 1,10 |
| 3,0 | 0,403 | 3,91 × 10⁻⁴ | 1,83 |
| 2,0 | 0,0633 | 1,34 × 10⁻³ | 6,3 |
| 1,0 | 0,00672 | 6,00 × 10⁻³ | 28 |

**Memahami hasil.** Selama pH di atas sekitar p*K*a + 1 (4,2), asam hampir tidak berpengaruh. Di bawah p*K*a kelarutan naik dengan laju yang diramalkan perkiraan: dari pH 2 ke pH 1, naik 4,5 kali. Pada pH 1 (HCl 0,1 M), CaF₂ 28 kali lebih larut daripada dalam air: sekitar 0,47 g/L. Inilah sebabnya batuan fluorit dapat dilarutkan dengan asam kuat untuk analisis, sedangkan dalam air netral ia hampir tidak larut.
:::

![Gambar 5.2 Logaritma kelarutan CaF₂ dan CaC₂O₄ terhadap pH. Garis putus-putus: kelarutan dalam air tanpa pengaruh asam; garis titik-titik: p*K*a anion. Kelarutan mulai naik ketika pH turun di bawah p*K*a anion yang paling basa (HF 3,17; HC₂O₄⁻ 4,27).](fig/kelarutan-ph.png)

Kalsium oksalat menunjukkan pola yang sama, tetapi dengan dua tahap protonasi (p*K*a₁ = 1,250, p*K*a₂ = 4,266). Kelarutannya dalam M adalah 4,1 × 10⁻⁵ pada pH 7, 7,0 × 10⁻⁵ pada pH 4, 1,8 × 10⁻⁴ pada pH 3, dan 6,1 × 10⁻⁴ pada pH 2. Fakta ini dipakai dalam penentuan gravimetri kalsium (Bab 7): oksalat ditambahkan ke larutan **asam**, sehingga belum ada endapan; lalu pH dinaikkan perlahan dengan urea yang terurai saat dipanaskan menghasilkan amonia. Karena [C₂O₄²⁻] bebas naik perlahan dan merata di seluruh larutan, kristal CaC₂O₄ tumbuh besar dan murni. Kendali pH di sini adalah kendali atas laju pengendapan.

::: {.otak}
**Otak-atik: email gigi dan minuman asam**

Email gigi sebagian besar adalah hidroksiapatit, Ca₅(PO₄)₃OH. Anionnya, PO₄³⁻ dan OH⁻, keduanya basa. Ketika pH di permukaan gigi turun, H⁺ mengubah PO₄³⁻ menjadi HPO₄²⁻ dan H₂PO₄⁻, serta OH⁻ menjadi air, sehingga kesetimbangan pelarutan tertarik ke kanan, sama seperti CaF₂ di contoh tadi. Dokter gigi menyebut pH sekitar 5,5 sebagai "pH kritis" email: di bawah angka itu, ludah tidak lagi jenuh terhadap hidroksiapatit dan email mulai larut. Coba bandingkan dengan pH minuman ringan yang biasanya sekitar 2,5–3,5. Lalu mengapa fluorida melindungi gigi? Ion F⁻ menggantikan OH⁻ dan membentuk fluorapatit, Ca₅(PO₄)₃F. Fluorida jauh kurang basa daripada OH⁻ (p*K*a HF 3,17 lawan p*K*a H₂O 14), sehingga fluorapatit baru "terserang" asam pada pH yang lebih rendah; pH kritisnya sekitar 4,5. Satu penggantian anion menggeser batas aman satu satuan pH, sepuluh kali lipat [H⁺].
:::

::: {.kuis}
**Kuis cepat 5.4**

(a) Mengapa kelarutan AgCl praktis tidak berubah antara pH 1 dan pH 10, padahal kelarutan Ag₂CO₃ berubah sangat besar? (b) Hitung kelarutan CaC₂O₄ pada pH 4,0 dan bandingkan dengan pada pH 7,0 (*K*sp = 1,7 × 10⁻⁹; p*K*a oksalat 1,250 dan 4,266).
:::

## 5.5 Kelarutan yang dipengaruhi pembentukan kompleks

Gagasan yang sama berlaku dari sisi kation. Bila ada ligan L yang mengikat ion logam M, sebagian logam terlarut berada sebagai ML, ML₂, dan seterusnya. Konsentrasi M bebas turun, hasil kali ion turun di bawah *K*sp, dan padatan melarut lebih banyak.

Kita sudah menemui dua contoh di Bab 4: AgCl yang larut dalam amonia dan AgBr yang larut dalam tiosulfat. Sekarang kita merumuskannya secara umum. Dengan tetapan keseluruhan β*ₙ* (subbab 4.10), konsentrasi total logam terlarut adalah

$$c_\text{M} = [\text{M}] + [\text{ML}] + [\text{ML}_2] + \cdots = [\text{M}](1 + \beta_1[\text{L}] + \beta_2[\text{L}]^2 + \cdots)$$

Fraksi logam yang bebas, $\alpha_\text{M} = [\text{M}]/c_\text{M}$, adalah

$$\alpha_\text{M} = \frac{1}{1 + \beta_1[\text{L}] + \beta_2[\text{L}]^2 + \cdots} \qquad \text{(5.4)}$$

Untuk garam MX yang larut ke dalam larutan ligan, *s* = *c*ₘ = [X], dan $K_\text{sp} = \alpha_\text{M}s \cdot s$, sehingga

$$s = \sqrt{\frac{K_\text{sp}}{\alpha_\text{M}}}$$

Rumus ini sejajar dengan rumus di subbab 5.4: di sana anion "disembunyikan" oleh H⁺, di sini kation disembunyikan oleh ligan. Bila kedua hal terjadi bersamaan, tetapan bersyarat menjadi $K'_\text{sp} = K_\text{sp}/(\alpha_\text{M}\alpha_\text{A})$.

::: {.contoh}
**Contoh 5.6 · AgCl dalam larutan amonia**

Hitung kelarutan AgCl (*K*sp = 1,8 × 10⁻¹⁰) dalam larutan amonia 0,010 M; 0,10 M; dan 1,0 M. Untuk Ag⁺–NH₃, log *K*₁ = 3,31 dan log *K*₂ = 3,91. Abaikan protonasi NH₃.

**Perkiraan.** Untuk NH₃ 0,10 M: β₂[NH₃]² = 10⁷·²² × 0,01 ≈ 1,7 × 10⁵ jauh lebih besar dari suku lain, sehingga $s \approx \sqrt{1{,}8 \times 10^{-10} \times 1{,}7 \times 10^5} \approx 5 \times 10^{-3}$ M. Kelarutan sebanding dengan [NH₃].

**Penyelesaian.** β₁ = 10³·³¹ = 2,0 × 10³; β₂ = 10⁷·²² = 1,7 × 10⁷. Neraca massa amonia: [NH₃] = *F* − [AgNH₃⁺] − 2[Ag(NH₃)₂⁺] ≈ *F* − 2*s*. Mula-mula anggap [NH₃] = *F*, hitung *s*, perbaiki [NH₃], dan ulangi sampai tetap:

| [NH₃] awal (M) | *s* (M) | *s* (g AgCl/L) | *s*/*s*(air) | $\alpha_{\text{Ag}^+}$ |
|---|---|---|---|---|
| 0,010 | 4,96 × 10⁻⁴ | 0,071 | 37 | 7,3 × 10⁻⁴ |
| 0,10 | 4,93 × 10⁻³ | 0,71 | 370 | 7,4 × 10⁻⁶ |
| 1,0 | 4,93 × 10⁻² | 7,1 | 3700 | 7,4 × 10⁻⁸ |

**Memahami hasil.** Kelarutan naik sebanding dengan konsentrasi amonia, seperti diramalkan perkiraan: setiap kali [NH₃] dikalikan sepuluh, *s* juga dikalikan sepuluh. Perbaikan "*F* − 2*s*" kecil di sini (2*s* paling banyak 10 % dari *F*). Dalam amonia 1 M, hanya 7 dari setiap seratus juta ion perak terlarut yang berupa Ag⁺ bebas; sisanya terselubung sebagai Ag(NH₃)₂⁺.

Dalam amonia 1,0 M yang sama, AgBr hanya larut 2,9 × 10⁻³ M dan AgI 3,7 × 10⁻⁵ M, karena *K*sp keduanya jauh lebih kecil. Perbedaan inilah yang dipakai di analisis anion (Bab 6) untuk membedakan klorida, bromida, dan iodida: endapan perak halida yang larut dalam amonia encer adalah AgCl.
:::

### Pengendapan dan kompleks bersama-sama: memisahkan logam dengan penyangga amonia

Kasus paling bermanfaat terjadi ketika pH dan ligan bekerja bersamaan. Dalam larutan amonia, OH⁻ datang dari NH₃ dan sekaligus NH₃ menjadi ligan. Logam yang membentuk kompleks amina kuat (Cu²⁺, Zn²⁺, Ni²⁺, Co²⁺, Cd²⁺, Ag⁺) tertahan di larutan, sedangkan logam yang tidak membentuk kompleks amina tetapi hidroksidanya sangat sukar larut (Fe³⁺, Al³⁺, Cr³⁺) mengendap. Inilah dasar pemisahan golongan III di analisis kualitatif (Bab 6).

::: {.contoh}
**Contoh 5.7 · Zn²⁺ dan Fe³⁺ dalam penyangga amonia**

Larutan berisi Zn²⁺ dan Fe³⁺ masing-masing 0,010 M diberi penyangga NH₃/NH₄Cl dengan [NH₃] bebas 0,50 M dan [NH₄⁺] 0,50 M (pH = p*K*a = 9,24). Apakah masing-masing mengendap sebagai hidroksida? *K*sp Zn(OH)₂ = 3,0 × 10⁻¹⁶; *K*sp Fe(OH)₃ = 2 × 10⁻³⁹; untuk Zn²⁺–NH₃, log β₄ = 8,89 (log *K*₁…*K*₄ = 2,21; 2,29; 2,36; 2,03). Fe³⁺ tidak membentuk kompleks amina yang berarti.

**Rencana.** Hitung [OH⁻] dari pH. Hitung [M] bebas terbesar yang masih dapat ada tanpa endapan, lalu kalikan dengan 1/α (untuk Zn) untuk mendapat konsentrasi total yang dapat tetap larut.

**Perkiraan.** Pada pH 9,24, OH⁻ sekitar 2 × 10⁻⁵ M. Dengan *K*sp sekecil 10⁻³⁹, besi pasti mengendap habis karena tidak ada ligan yang menahannya. Seng sendirian juga akan mengendap, tetapi amonia 0,50 M dengan log β₄ hampir 9 dapat mengikat seng menjadi kompleks puluhan juta kali lebih banyak daripada ion bebasnya, jadi seng kemungkinan besar tetap larut.

**Penyelesaian.** pOH = 14,00 − 9,24 = 4,76; [OH⁻] = 1,75 × 10⁻⁵ M.

*Seng.* [Zn²⁺] bebas paling banyak = 3,0 × 10⁻¹⁶/(1,75 × 10⁻⁵)² = 9,8 × 10⁻⁷ M. Tanpa amonia, hanya sebanyak itu seng yang dapat larut, jadi 0,010 M seng akan mengendap hampir seluruhnya. Dengan amonia 0,50 M:

$$\frac{1}{\alpha_{\text{Zn}}} = 1 + \sum_{n=1}^{4}\beta_n(0{,}50)^n = 4{,}9 \times 10^7$$

Total seng yang dapat larut = 9,8 × 10⁻⁷ × 4,9 × 10⁷ = 48 M. Angka itu jauh di atas 0,010 M: **seng tidak mengendap**. Hampir semuanya berupa Zn(NH₃)₄²⁺.

*Besi.* [Fe³⁺] paling banyak = 2 × 10⁻³⁹/(1,75 × 10⁻⁵)³ = 3,7 × 10⁻²⁵ M. Tidak ada ligan yang menolong, jadi praktis **semua besi mengendap** sebagai Fe(OH)₃.

**Memahami hasil.** "48 M" tentu bukan kelarutan nyata (tidak ada larutan seng 48 M); angka itu hanya berarti batas kelarutan jauh di atas konsentrasi yang ada, sehingga endapan tidak mungkin terbentuk. Pemisahan Fe dari Zn di sini sangat bersih karena dua alasan yang saling menguatkan: hidroksida besi(III) jauh lebih sukar larut, dan seng diselamatkan oleh amonia. NH₄Cl dalam penyangga juga penting: tanpa NH₄⁺, pH larutan amonia 0,5 M sekitar 11,5, [OH⁻] sekitar 170 kali lebih besar, dan Mg(OH)₂ ikut mengendap.
:::

### Ligan yang juga basa

Amonia pada Contoh 5.7 punya peran ganda yang perlu diperhatikan baik-baik: ia ligan, tetapi ia juga basa. Yang mengikat logam hanya bentuk NH₃, bukan NH₄⁺, sehingga [L] bebas dalam persamaan (5.4) adalah $\alpha_\text{L}$ kali konsentrasi total ligan yang tidak terikat logam, dengan $\alpha_\text{L} = K_\text{a}/(K_\text{a} + [\text{H}^+])$ untuk pasangan NH₄⁺/NH₃. Hal yang sama berlaku untuk hampir semua ligan penting dalam analisis (CN⁻, EDTA, oksalat, sitrat, tiosulfat dalam asam): **kekuatan pengompleks bergantung pada pH**, dan ketergantungan itu sering lebih besar daripada perbedaan β antarlogam. Bab 11 membangun titrasi kompleksometri di atas gagasan ini.

::: {.contoh}
**Contoh 5.8 · AgCl dalam amonia pada tiga pH**

Larutan mengandung amonia total (NH₃ + NH₄⁺) 0,50 M dan pH-nya dijaga dengan penyangga pada (a) 8,00; (b) 9,24; (c) 11,00. Hitung kelarutan AgCl pada masing-masing pH dan bandingkan dengan kelarutannya dalam air murni. *K*sp AgCl = 1,8 × 10⁻¹⁰; log β₁ = 3,31, log β₂ = 7,22 untuk Ag–NH₃; p*K*a NH₄⁺ = 9,244.

**Perkiraan.** Bila Ag(NH₃)₂⁺ dominan, AgCl + 2NH₃ ⇌ Ag(NH₃)₂⁺ + Cl⁻ dengan *K* = *K*sp β₂ = 1,8 × 10⁻¹⁰ × 1,7 × 10⁷ = 3,0 × 10⁻³, sehingga *s*² = *K*[NH₃]² dan *s* ≈ 0,055[NH₃]. Pada pH 8, hanya sekitar 5 % amonia berupa NH₃ (0,027 M), jadi *s* ≈ 1,5 × 10⁻³ M. Pada pH 11 hampir semua berupa NH₃, *s* ≈ 0,025 M.

**Penyelesaian.** Dengan *s* = [Cl⁻] = *c*Ag, [NH₃] = $\alpha_{\text{NH}_3}$(0,50 − 2*s*), dan $K_\text{sp} = s^2\alpha_\text{Ag}$, diselesaikan secara numerik:

| pH | $\alpha_{\text{NH}_3}$ | [NH₃] bebas (M) | *s* (M) | mg AgCl/L |
|---|---|---|---|---|
| 8,00 | 0,054 | 0,0268 | 1,47 × 10⁻³ | 211 |
| 9,24 | 0,50 | 0,237 | 1,30 × 10⁻² | 1860 |
| 11,00 | 0,983 | 0,444 | 2,43 × 10⁻² | 3480 |

Dalam air murni *s* = √(1,8 × 10⁻¹⁰) = 1,34 × 10⁻⁵ M. Jadi amonia 0,50 M menaikkan kelarutan 110 kali pada pH 8 dan 1800 kali pada pH 11.

**Memahami hasil.** Dengan amonia total yang sama, menaikkan pH dari 8 ke 11 menaikkan kelarutan 16,5 kali, hanya karena makin banyak amonia berada dalam bentuk yang dapat mengikat Ag⁺. Inilah kimia di balik uji klorida klasik: endapan AgCl putih larut dalam amonia encer, lalu muncul kembali ketika larutan diasamkan dengan HNO₃, karena asam mengubah NH₃ menjadi NH₄⁺ dan "melepaskan" Ag⁺ dari kompleksnya. AgBr dan AgI, yang *K*sp-nya ribuan sampai jutaan kali lebih kecil, hampir tidak larut dalam amonia encer pada pH berapa pun; perbedaan itulah yang dipakai untuk membedakan ketiga halida dalam analisis kualitatif.
:::

### Kompleks dengan anion endapannya sendiri

Ligan tidak harus zat asing. Banyak ion logam membentuk kompleks dengan **anion endapannya sendiri**: Ag⁺ dengan Cl⁻ membentuk AgCl(aq) dan AgCl₂⁻; Pb²⁺ dengan I⁻ membentuk PbI₃⁻ dan PbI₄²⁻; Al³⁺, Zn²⁺, Pb²⁺, dan Sn²⁺ dengan OH⁻ berlebih membentuk anion hidrokso seperti Al(OH)₄⁻ dan Zn(OH)₄²⁻. Akibatnya kelarutan mula-mula turun ketika anion senama ditambahkan (efek ion senama, Bab 4), mencapai **minimum**, lalu naik lagi ketika kompleks mulai dominan. Hidroksida yang larut kembali dalam basa berlebih disebut **amfoter**. Dua akibat praktisnya: pengendap tidak boleh ditambahkan "sebanyak-banyaknya" dalam gravimetri (Bab 7), dan NaOH berlebih dapat memisahkan Al, Zn, Pb, dan Sn dari Fe, Mn, dan Mg dalam analisis kualitatif (Bab 6).

::: {.kuis}
**Kuis cepat 5.5**

(a) Hitung kelarutan AgBr (*K*sp = 5,0 × 10⁻¹³) dalam amonia 1,0 M. (b) Bila [NH₃] dinaikkan dari 1,0 M menjadi 2,0 M, kelarutan AgCl menjadi berapa kali semula? Mengapa?
:::
