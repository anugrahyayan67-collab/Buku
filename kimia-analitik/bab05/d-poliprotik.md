## 5.8 Asam poliprotik: *K*a bertahap

Asam yang dapat melepas lebih dari satu proton disebut **poliprotik**: asam oksalat dan asam karbonat (diprotik), asam fosfat dan asam sitrat (triprotik). Proton dilepas satu per satu, masing-masing dengan tetapannya sendiri. Untuk asam fosfat:

$$\begin{aligned}
\text{H}_3\text{PO}_4 &\rightleftharpoons \text{H}^+ + \text{H}_2\text{PO}_4^- & K_\text{a1} &= 7{,}11 \times 10^{-3} & (\text{p}K_\text{a1} = 2{,}148)\\
\text{H}_2\text{PO}_4^- &\rightleftharpoons \text{H}^+ + \text{HPO}_4^{2-} & K_\text{a2} &= 6{,}32 \times 10^{-8} & (\text{p}K_\text{a2} = 7{,}199)\\
\text{HPO}_4^{2-} &\rightleftharpoons \text{H}^+ + \text{PO}_4^{3-} & K_\text{a3} &= 4{,}5 \times 10^{-13} & (\text{p}K_\text{a3} = 12{,}35)
\end{aligned}$$

Mengapa setiap tetapan jauh lebih kecil dari sebelumnya? Proton kedua harus lepas dari ion yang sudah bermuatan negatif, yang menariknya lebih kuat; proton ketiga dari ion bermuatan −2, lebih kuat lagi. Ada pula faktor statistik: H₃PO₄ mempunyai tiga proton yang dapat lepas dan satu tempat untuk menerima kembali, sedangkan HPO₄²⁻ hanya satu proton dan tiga tempat. Untuk banyak asam anorganik, *K*a berturut-turut terpaut sekitar 10⁵ kali (aturan empiris Pauling). Asam organik dengan dua gugus karboksil yang berjauhan, seperti asam adipat, mempunyai *K*a yang lebih berdekatan, karena kedua gugus hampir tidak saling "merasakan".

### pH larutan asam poliprotik

Selisih besar antara *K*a₁ dan *K*a₂ memberi jalan pintas yang sangat berguna: **untuk menghitung pH larutan asam poliprotik, perlakukan sebagai asam monoprotik dengan *K*a₁**. Tahap kedua menambah H⁺ yang sangat sedikit, karena ia harus berlangsung di dalam larutan yang sudah asam oleh tahap pertama (Le Châtelier lagi). Seperti setiap pendekatan, ini harus diuji.

::: {.contoh}
**Contoh 5.14 · Asam fosfat 0,10 M**

Hitung pH dan konsentrasi semua spesies fosfat dalam larutan H₃PO₄ 0,10 M.

**Perkiraan.** *K*a₁/*F* = 0,07, cukup besar sehingga pendekatan akar kuadrat akan meleset; perlu rumus kuadrat. [H⁺] sekitar $\sqrt{7 \times 10^{-4}} \approx 0{,}026$ M dikurangi sedikit, pH sekitar 1,6.

**Penyelesaian.** Sebagai asam monoprotik: $x^2/(0{,}10 - x) = 7{,}11 \times 10^{-3}$ memberi *x* = [H⁺] = [H₂PO₄⁻] = 0,0233 M, pH 1,63, dan [H₃PO₄] = 0,0767 M.

*Uji tahap kedua.* Dari *K*a₂:

$$[\text{HPO}_4^{2-}] = K_\text{a2}\frac{[\text{H}_2\text{PO}_4^-]}{[\text{H}^+]} = K_\text{a2} = 6{,}3 \times 10^{-8}\ \text{M}$$

karena [H₂PO₄⁻] = [H⁺]. H⁺ dari tahap kedua sebanyak ini tidak berarti dibanding 0,0233 M. Dari *K*a₃: $[\text{PO}_4^{3-}] = K_\text{a3}[\text{HPO}_4^{2-}]/[\text{H}^+] = 1{,}2 \times 10^{-18}$ M. Penyelesaian lengkap dengan komputer memberi pH yang sama sampai tiga desimal.

**Memahami hasil.** Dalam larutan asam fosfat, hampir tidak ada fosfat dalam bentuk PO₄³⁻: 1,2 × 10⁻¹⁸ M berarti kira-kira sejuta ion per liter, di tengah sekitar 6 × 10²² molekul dan ion fosfat lainnya. Hasil "[HPO₄²⁻] = *K*a₂" adalah sifat umum asam diprotik dan triprotik yang tahap pertamanya dominan: konsentrasi anion kedua sama dengan *K*a₂, berapa pun konsentrasi asamnya. Hasil yang sama untuk H₂S akan sangat penting di Bab 6: [S²⁻] dalam larutan H₂S kira-kira sama dengan *K*a₂, kecuali bila pH diatur dengan asam lain.
:::

### pH larutan basa poliprotik

Garam yang terdeprotonasi penuh, misalnya Na₃PO₄ atau Na₂CO₃, adalah basa poliprotik. Caranya cermin dari asam: perlakukan sebagai basa monoprotik dengan $K_\text{b1} = K_\text{w}/K_\text{a}$ yang **terakhir**. Untuk PO₄³⁻, *K*b₁ = *K*w/*K*a₃; untuk CO₃²⁻, *K*b₁ = *K*w/*K*a₂.

::: {.contoh}
**Contoh 5.15 · Natrium karbonat dan natrium fosfat**

Hitung pH larutan (a) Na₂CO₃ 0,050 M; (b) Na₃PO₄ 0,10 M.

**Perkiraan.** (a) *K*b₁ = 10⁻¹⁴/10⁻¹⁰·³³ ≈ 2 × 10⁻⁴; [OH⁻] ≈ $\sqrt{2 \times 10^{-4} \times 0{,}05} \approx 3 \times 10^{-3}$, pH sekitar 11,5. (b) *K*b₁ = 10⁻¹⁴/10⁻¹²·³⁵ ≈ 0,02, sebanding dengan *F*: basa ini kuat dan pendekatan akar pasti gagal.

**Penyelesaian.** (a) *K*b₁ = 2,13 × 10⁻⁴. Rumus kuadrat $x^2/(0{,}050 - x) = 2{,}13 \times 10^{-4}$ memberi [OH⁻] = 3,16 × 10⁻³ M, pOH 2,50, pH 11,50. Bagian karbonat yang terprotonasi 6,3 %; pendekatan akar memberi 3,27 × 10⁻³ M, galat 3 %, masih dapat diterima. Tahap kedua (HCO₃⁻ → H₂CO₃, *K*b₂ = 2,2 × 10⁻⁸) diabaikan.

(b) *K*b₁ = 2,24 × 10⁻². Rumus kuadrat: [OH⁻] = 0,0374 M, pOH 1,43, pH 12,57. **37 %** fosfat berubah menjadi HPO₄²⁻.

**Memahami hasil.** Ion fosfat adalah basa yang cukup kuat sehingga larutannya hampir sebasa NaOH sepertiga konsentrasinya. Itulah sebabnya trinatrium fosfat (TSP) dipakai sebagai pembersih lemak yang keras. Na₂CO₃ ("soda abu") lebih lunak. Dua hasil ini juga menjadi titik awal kurva titrasi karbonat dan fosfat di Bab 9.
:::

Asam oksalat menunjukkan bahwa jalan pintas "monoprotik dengan *K*a₁" juga harus diuji ke arah lain. Untuk H₂C₂O₄ 0,050 M, *K*a₁ = 0,056 lebih besar daripada *F*, sehingga tahap pertama hampir sempurna: penyelesaian memberi pH 1,50, dengan 64 % oksalat sebagai HC₂O₄⁻. Tahap kedua menyumbang kurang dari 0,2 % H⁺, jadi masih boleh diabaikan, tetapi untuk asam ini tidak ada pendekatan akar kuadrat yang sah.

::: {.kuis}
**Kuis cepat 5.8**

Hitung pH H₂CO₃ 0,010 M (anggap semua CO₂ terlarut sebagai H₂CO₃; p*K*a₁ = 6,351) dan [CO₃²⁻] dalam larutan itu.
:::

## 5.9 Spesies amfoter: larutan NaHA

Ion seperti HCO₃⁻, H₂PO₄⁻, HPO₄²⁻, dan HC₂O₄⁻ dapat bertindak sebagai asam dan sebagai basa sekaligus. Zat semacam ini disebut **amfoter** (atau amfiprotik). Larutan NaHCO₃ mengandung dua reaksi yang bersaing:

$$\text{HCO}_3^- \rightleftharpoons \text{H}^+ + \text{CO}_3^{2-} \quad (K_\text{a2}) \qquad\qquad \text{HCO}_3^- + \text{H}_2\text{O} \rightleftharpoons \text{H}_2\text{CO}_3 + \text{OH}^- \quad (K_\text{b2} = K_\text{w}/K_\text{a1})$$

Apakah larutan menjadi asam atau basa bergantung pada mana yang lebih kuat. Untuk HCO₃⁻, *K*a₂ = 4,7 × 10⁻¹¹ dan *K*b₂ = 2,2 × 10⁻⁸: sifat basanya menang, jadi larutan bersifat basa.

### Rumus pH NaHA

Cara tercepat menurunkan rumusnya adalah dengan **kondisi proton**: hitung proton yang "diperoleh" dan "dilepas" relatif terhadap bahan awal (HA⁻ dan H₂O). Spesies yang mempunyai proton lebih banyak dari bahan awal adalah H₂A dan H⁺ (H₃O⁺); yang mempunyai proton lebih sedikit adalah A²⁻ dan OH⁻. Karena setiap proton yang diterima pasti dilepas oleh sesuatu,

$$[\text{H}^+] + [\text{H}_2\text{A}] = [\text{A}^{2-}] + [\text{OH}^-]$$

(Persamaan ini adalah gabungan neraca massa dan neraca muatan, ditulis dalam bentuk yang langsung siap dipakai.) Mengganti setiap spesies dengan [HA⁻] dan [H⁺] melalui tetapan, lalu menganggap [HA⁻] ≈ *F* karena reaksi keduanya hanya sedikit, memberi

$$[\text{H}^+] = \sqrt{\frac{K_1K_2F + K_1K_\text{w}}{K_1 + F}} \qquad \text{(5.8)}$$

Bila *F* ≫ *K*₁ dan *K*₂*F* ≫ *K*w, rumus itu menyusut menjadi bentuk yang sangat sederhana:

$$[\text{H}^+] \approx \sqrt{K_1K_2} \qquad \text{pH} \approx \tfrac{1}{2}(\text{p}K_1 + \text{p}K_2)$$

pH larutan NaHA tidak bergantung pada konsentrasinya, selama larutan tidak terlalu encer. Ini menjelaskan pertanyaan pembuka nomor 4.

::: {.contoh}
**Contoh 5.16 · NaHCO₃ dan NaH₂PO₄ pada berbagai konsentrasi**

Hitung pH larutan NaHCO₃ dan NaH₂PO₄ masing-masing 0,10 M; 0,010 M; dan 0,0010 M dengan persamaan (5.8). Bandingkan dengan rata-rata p*K*a.

**Perkiraan.** NaHCO₃: (6,351 + 10,329)/2 = 8,34. NaH₂PO₄: (2,148 + 7,199)/2 = 4,67. Untuk fosfat, *K*₁ = 0,007 tidak jauh lebih kecil dari *F* = 0,001, jadi rumus sederhana akan meleset untuk larutan yang encer.

**Penyelesaian.**

| *F* (M) | NaHCO₃, pH (5.8) | NaH₂PO₄, pH (5.8) |
|---|---|---|
| 0,10 | 8,34 | 4,69 |
| 0,010 | 8,34 | 4,79 |
| 0,0010 | 8,30 | 5,13 |
| rata-rata p*K*a | 8,34 | 4,67 |

Penyelesaian lengkap tanpa anggapan [HA⁻] ≈ *F* memberi angka yang sama sampai dua desimal.

**Memahami hasil.** Untuk bikarbonat, pH praktis tetap 8,3 dari 0,1 sampai 0,001 M, karena *K*₁ (4,5 × 10⁻⁷) jauh lebih kecil daripada *F*. Untuk dihidrogen fosfat, suku *K*₁ dalam penyebut mulai berperan ketika *F* mendekati *K*₁ = 7 × 10⁻³, sehingga pH naik ketika larutan diencerkan. Pada pH 8,34, larutan NaHCO₃ berisi 98,0 % HCO₃⁻ dengan sisa 1,0 % H₂CO₃ dan 1,0 % CO₃²⁻: spesies amfoter mencapai fraksi terbesarnya tepat di tengah dua p*K*a. pH titik ekuivalen pertama titrasi karbonat dan fosfat (Bab 9) dihitung dengan rumus ini.
:::

Rumus yang sama berlaku untuk garam yang kation dan anionnya sama-sama "lemah", misalnya amonium asetat. NH₄⁺ adalah asam (p*K*a 9,24) dan OAc⁻ adalah basa (asam konjugatnya p*K*a 4,76). Dengan peran *K*₁ dimainkan oleh *K*a HOAc dan *K*₂ oleh *K*a NH₄⁺, pH = (4,76 + 9,24)/2 = 7,00. Larutan amonium asetat ber-pH 7 bukan karena garamnya "netral", tetapi karena kekuatan asam NH₄⁺ dan basa OAc⁻ kebetulan seimbang.

::: {.kuis}
**Kuis cepat 5.9**

Hitung pH Na₂HPO₄ 0,10 M. Spesies HPO₄²⁻ adalah bentuk amfoter "tengah" yang mana, dan p*K*a mana yang dipakai?
:::

## 5.10 Fraksi α dan diagram spesiasi

### Fraksi setiap spesies

Pada setiap pH, larutan asam poliprotik berisi campuran semua bentuknya. **Fraksi** α suatu spesies adalah bagian dari konsentrasi total yang berada dalam bentuk itu. Untuk asam diprotik H₂A dengan konsentrasi total *F* = [H₂A] + [HA⁻] + [A²⁻], tuliskan setiap spesies dalam [H₂A] memakai tetapan: [HA⁻] = *K*₁[H₂A]/[H⁺] dan [A²⁻] = *K*₁*K*₂[H₂A]/[H⁺]². Dengan menjumlahkan dan membagi:

$$\alpha_{\text{H}_2\text{A}} = \frac{[\text{H}^+]^2}{D} \qquad \alpha_{\text{HA}^-} = \frac{K_1[\text{H}^+]}{D} \qquad \alpha_{\text{A}^{2-}} = \frac{K_1K_2}{D} \qquad \text{(5.9)}$$

dengan $D = [\text{H}^+]^2 + K_1[\text{H}^+] + K_1K_2$. Polanya mudah diperluas: untuk asam berproton *n*, penyebut berisi *n* + 1 suku, dimulai dari [H⁺]ⁿ, dan setiap suku berikutnya mengganti satu [H⁺] dengan satu *K* lagi. Pembilang setiap fraksi adalah suku penyebut yang bersesuaian. Untuk H₃PO₄, $D = [\text{H}^+]^3 + K_1[\text{H}^+]^2 + K_1K_2[\text{H}^+] + K_1K_2K_3$.

Tiga sifat fraksi α patut diingat:

1. **Fraksi hanya bergantung pada pH**, bukan pada *F*. Ini membuatnya sangat berguna: hitung sekali untuk pH tertentu, lalu kalikan dengan berapa pun *F*.
2. **Pada pH = p*K*ₙ**, dua spesies yang bertetangga sama banyak (masing-masing hampir 0,5 bila p*K* lain cukup jauh).
3. **Spesies amfoter** mencapai fraksi terbesarnya pada pH = rata-rata dua p*K* di kedua sisinya, sesuai subbab 5.9.

Kita sudah memakai fraksi ini diam-diam: $\alpha_{\text{F}^-}$ di subbab 5.4 dan $\alpha_{\text{CO}_3}$ di Contoh 5.3 adalah persamaan (5.9) untuk asam monoprotik dan diprotik.

::: {.contoh}
**Contoh 5.17 · Fosfat dalam darah dan oksalat dalam jus**

(a) Hitung fraksi semua spesies fosfat pada pH 7,40. (b) Hitung fraksi semua spesies oksalat pada pH 4,00.

**Perkiraan.** (a) pH 7,40 sedikit di atas p*K*a₂ = 7,20, jadi HPO₄²⁻ sedikit lebih banyak dari H₂PO₄⁻, kira-kira 60:40; H₃PO₄ dan PO₄³⁻ sangat kecil. (b) pH 4,00 sedikit di bawah p*K*a₂ = 4,27, jadi HC₂O₄⁻ lebih banyak dari C₂O₄²⁻.

**Penyelesaian.** (a) Dengan [H⁺] = 3,98 × 10⁻⁸ M dan persamaan (5.9) untuk asam triprotik:

| Spesies | H₃PO₄ | H₂PO₄⁻ | HPO₄²⁻ | PO₄³⁻ |
|---|---|---|---|---|
| α | 2,2 × 10⁻⁶ | 0,386 | 0,614 | 6,9 × 10⁻⁶ |

(b) Dengan [H⁺] = 1,0 × 10⁻⁴ M: α(H₂C₂O₄) = 0,0012; α(HC₂O₄⁻) = 0,648; α(C₂O₄²⁻) = 0,351.

**Memahami hasil.** Dalam darah, fosfat anorganik terbagi kira-kira 40:60 antara H₂PO₄⁻ dan HPO₄²⁻, dua spesies yang membentuk pasangan penyangga dengan p*K*a dekat pH fisiologis. Hasil (b) adalah angka yang kita pakai di subbab 5.4: hanya 35 % oksalat berupa C₂O₄²⁻ pada pH 4, sehingga kelarutan CaC₂O₄ naik menjadi $\sqrt{1/0{,}351} = 1{,}7$ kali kelarutannya pada pH netral.
:::

### Jumlah proton rata-rata dan makna kapasitas penyangga

Fraksi α dapat diringkas menjadi satu bilangan: **jumlah proton rata-rata** yang terikat pada setiap molekul asam (fungsi pembentukan Bjerrum),

$$\bar{n} = \sum_j j\,\alpha_j \qquad \text{(5.10)}$$

dengan *j* jumlah proton yang masih dimiliki spesies itu (untuk fosfat: H₃PO₄ *j* = 3, H₂PO₄⁻ *j* = 2, dan seterusnya). Kurva *n̄* terhadap pH adalah kurva titrasi asam itu dibaca terbalik: setiap mol NaOH per mol asam yang ditambahkan menurunkan *n̄* satu satuan (selama H⁺ dan OH⁻ bebas dapat diabaikan). Mendiferensialkan persamaan (5.10) memberi hasil yang indah: kemiringan kurva itu sebanding dengan **ragam** (varians) jumlah proton di antara spesies,

$$\beta = 2{,}303\left([\text{OH}^-] + [\text{H}^+] + C\sum_j \alpha_j\,(j - \bar{n})^2\right) \qquad \text{(5.11)}$$

Untuk asam monoprotik, ragam itu α(1 − α) = *K*a[H⁺]/(*K*a + [H⁺])², sehingga (5.11) kembali menjadi persamaan (5.7). Maknanya: larutan menyangga paling kuat ketika molekul asamnya paling "tidak sepakat" tentang berapa proton yang mereka pegang. Bila hampir semua molekul berada dalam satu bentuk, ragamnya nol, dan sedikit asam atau basa tambahan langsung mengubah pH.

::: {.contoh}
**Contoh 5.18 · Fosfat: jumlah proton rata-rata dan kapasitasnya**

Untuk fosfat total 0,10 M (p*K* 2,148; 7,199; 12,35), hitung *n̄* dan sumbangan fosfat pada β pada pH 2,15; 4,67; 7,20; 7,40; 9,77; dan 12,35. Mengapa larutan NaH₂PO₄ dan Na₂HPO₄ murni tidak dapat dipakai sebagai penyangga?

**Perkiraan.** Pada pH = p*K*, dua spesies masing-masing separuh, *n̄* berada di tengah (2,5; 1,5; 0,5) dan ragamnya ¼, sehingga β ≈ 2,303 × 0,10/4 = 0,058. Pada pH 4,67 dan 9,77, satu spesies amfoter mendominasi (*n̄* ≈ 2 dan 1), ragamnya hampir nol.

**Penyelesaian.**

| pH | 2,15 | 4,67 | 7,20 | 7,40 | 9,77 | 12,35 |
|---|---|---|---|---|---|---|
| *n̄* | 2,500 | 2,000 | 1,500 | 1,386 | 1,000 | 0,500 |
| β fosfat (M) | 0,0576 | 0,0014 | 0,0576 | 0,0546 | 0,0012 | 0,0576 |

**Memahami hasil.** Larutan NaH₂PO₄ (pH 4,67) dan Na₂HPO₄ (pH 9,77) berada tepat di **lembah** kurva β: kapasitasnya empat puluh kali lebih kecil daripada campuran keduanya, sehingga setetes asam atau basa menggesernya jauh. Spesies amfoter murni menentukan pH yang stabil terhadap **pengenceran** (subbab 5.9), tetapi tidak terhadap **penambahan asam atau basa**. Itu dua sifat yang berbeda dan sering tertukar. Darah pada pH 7,40 berada dekat puncak fosfat, *n̄* = 1,39: kira-kira 61 % fosfat darah berupa HPO₄²⁻ dan 39 % H₂PO₄⁻, sesuai Contoh 5.17. Bab 9 akan membaca kurva titrasi asam poliprotik sebagai kurva *n̄* yang dibalik, dan gagasan yang sama untuk logam (jumlah ligan rata-rata yang terikat) adalah cara klasik Bjerrum mengukur tetapan kompleks bertahap.
:::

### Diagram spesiasi

Bila fraksi semua spesies digambar terhadap pH, diperoleh **diagram spesiasi** (diagram distribusi). Untuk asam karbonat, kurva H₂CO₃ turun dari 1 ke 0 di sekitar pH 6,35, kurva HCO₃⁻ naik lalu turun membentuk "bukit" yang puncaknya di pH 8,34, dan kurva CO₃²⁻ naik di sekitar pH 10,33. Kurva-kurva bertetangga berpotongan pada α = 0,5 tepat di setiap p*K*a. Diagram ini adalah versi lengkap dari diagram tangga Bab 4: diagram tangga hanya menunjukkan spesies mana yang dominan, diagram spesiasi menunjukkan **berapa banyak** setiap spesies.

![Gambar 5.4 Diagram spesiasi asam karbonat (kiri) dan asam fosfat (kanan): fraksi α setiap spesies terhadap pH. Titik: perpotongan di pH = p*K*, tempat dua spesies bertetangga masing-masing 0,5.](fig/spesiasi.png)

::: {.terapan}
**Terapan: pengasaman laut.** Diagram spesiasi menjawab banyak pertanyaan praktis sekilas. Pada pH air laut (sekitar 8,1–8,2), karbon anorganik terlarut hampir 98 % berupa HCO₃⁻, sekitar 1 % CO₂ terlarut, dan kurang dari 1 % CO₃²⁻ (dengan p*K*a air tawar; dalam air laut nilai tetapannya berbeda karena kekuatan ionnya tinggi). Ketika lautan menyerap CO₂ dan pH-nya turun, fraksi CO₃²⁻ yang sudah kecil itu makin kecil, sehingga hewan bercangkang kapur lebih sulit membentuk CaCO₃. Inilah inti masalah **pengasaman laut**, dan ia dapat dipahami langsung dari persamaan (5.9).
:::

::: {.kuis}
**Kuis cepat 5.10**

Pada pH berapa (a) [H₂PO₄⁻] = [HPO₄²⁻]? (b) [H₂PO₄⁻] mencapai fraksi terbesarnya? (c) [HPO₄²⁻] sepuluh kali [H₂PO₄⁻]?
:::
