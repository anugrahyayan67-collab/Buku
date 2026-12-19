## 5.8 Asam poliprotik: *K*a bertahap

Ketika H₃PO₄ melepaskan satu proton, hasilnya H₂PO₄⁻, ion yang masih menyimpan dua proton yang dapat dilepaskan. Asam yang dapat melepaskan lebih dari satu proton seperti ini disebut **asam poliprotik**: asam oksalat dan asam karbonat bersifat diprotik, sedangkan asam fosfat dan asam sitrat bersifat triprotik. Setiap tahap pelepasan perlu dibedakan karena setiap tahap mengubah muatan dan sifat spesies yang tersisa. Untuk asam fosfat, ketiga tahap itu adalah

$$\begin{aligned}
\text{H}_3\text{PO}_4 &\rightleftharpoons \text{H}^+ + \text{H}_2\text{PO}_4^- & K_\text{a1} &= 7{,}11 \times 10^{-3} & (\text{p}K_\text{a1} = 2{,}148)\\
\text{H}_2\text{PO}_4^- &\rightleftharpoons \text{H}^+ + \text{HPO}_4^{2-} & K_\text{a2} &= 6{,}32 \times 10^{-8} & (\text{p}K_\text{a2} = 7{,}199)\\
\text{HPO}_4^{2-} &\rightleftharpoons \text{H}^+ + \text{PO}_4^{3-} & K_\text{a3} &= 4{,}5 \times 10^{-13} & (\text{p}K_\text{a3} = 12{,}35)
\end{aligned}$$

Mengapa setiap tetapan jauh lebih kecil daripada tetapan sebelumnya? Proton kedua harus lepas dari ion yang sudah bermuatan negatif, yang menarik proton lebih kuat, dan proton ketiga harus lepas dari ion bermuatan −2, yang menariknya lebih kuat lagi. Ada pula faktor statistik: H₃PO₄ mempunyai tiga proton yang dapat lepas dan satu tempat untuk menerima kembali, sedangkan HPO₄²⁻ hanya satu proton dan tiga tempat. Untuk banyak asam anorganik, *K*a berturut-turut terpaut sekitar 10⁵ kali (aturan empiris Pauling). Sebaliknya, asam organik dengan dua gugus karboksil yang berjauhan, seperti asam adipat, mempunyai *K*a yang lebih berdekatan, karena muatan pada gugus yang satu hampir tidak memengaruhi gugus yang lain.

### pH larutan asam poliprotik

Selisih besar antara *K*a₁ dan *K*a₂ memberi jalan pintas yang sangat berguna: **untuk menghitung pH larutan asam poliprotik, perlakukan asam itu sebagai asam monoprotik dengan *K*a₁**. Tahap kedua hanya menambah sangat sedikit H⁺, karena tahap itu sudah lemah dan masih harus berlangsung di dalam larutan yang telah diasamkan oleh tahap pertama (asas Le Châtelier lagi). Seperti setiap pendekatan, anggapan ini harus diuji.

::: {.contoh}
**Contoh 5.14 · Asam fosfat 0,10 M**

Hitung pH dan konsentrasi semua spesies fosfat dalam larutan H₃PO₄ 0,10 M.

**Perkiraan.** *K*a₁/*F* = 0,07 cukup besar sehingga pendekatan akar kuadrat akan meleset, jadi kita memerlukan rumus kuadrat. [H⁺] sedikit di bawah $\sqrt{7 \times 10^{-4}} \approx 0{,}026$ M, sehingga pH sekitar 1,6.

**Penyelesaian.** Mula-mula hanya pelepasan proton pertama yang diperhitungkan. Bila *x* mol H₃PO₄ per liter melepas proton, terbentuk *x* mol H⁺ dan *x* mol H₂PO₄⁻ per liter, sedangkan H₃PO₄ tersisa 0,10 − *x*. Substitusi ke dalam *K*a₁ memberi

$$\frac{x^2}{0{,}10-x}=7{,}11\times10^{-3}.$$

Akar positif persamaan kuadrat ini ialah *x* = 0,0233 M, sehingga pH sementara 1,63 dan [H₃PO₄] = 0,0767 M. Karena hampir seperempat asam awal sudah melepaskan proton pertama, menganggap konsentrasinya tetap 0,10 M akan menimbulkan galat yang cukup besar.

*Uji tahap kedua.* Dari *K*a₂:

$$[\text{HPO}_4^{2-}] = K_\text{a2}\frac{[\text{H}_2\text{PO}_4^-]}{[\text{H}^+]} = K_\text{a2} = 6{,}3 \times 10^{-8}\ \text{M}$$

karena [H₂PO₄⁻] = [H⁺]. Tambahan H⁺ dari tahap kedua sebanyak ini tidak berarti dibandingkan dengan 0,0233 M, jadi pendekatan kita sah. Dari *K*a₃: $[\text{PO}_4^{3-}] = K_\text{a3}[\text{HPO}_4^{2-}]/[\text{H}^+] = 1{,}2 \times 10^{-18}$ M. Penyelesaian lengkap dengan komputer memberi pH yang sama sampai tiga desimal.

**Memahami hasil.** Perbandingan [H₂PO₄⁻]/[H⁺] mendekati satu karena kedua ion itu terutama berasal dari reaksi yang sama; itulah sebabnya [HPO₄²⁻] secara numerik mendekati *K*a₂ pada contoh ini. Keadaannya berubah bila sejak awal ada HCl dalam jumlah besar: HCl menyumbang H⁺ tanpa menghasilkan H₂PO₄⁻, sehingga perbandingan tadi mengecil dan [HPO₄²⁻] jauh lebih kecil daripada *K*a₂. Di Bab 6, kita akan memakai pengaruh asam tambahan ini untuk mengatur kadar S²⁻ dalam larutan H₂S.
:::

### pH larutan basa poliprotik

Garam yang terdeprotonasi penuh, misalnya Na₃PO₄ atau Na₂CO₃, adalah basa poliprotik. Caranya merupakan cermin dari cara untuk asam: perlakukan sebagai basa monoprotik dengan $K_\text{b1} = K_\text{w}/K_\text{a}$ dari tahap asam yang **terakhir**, karena basa terkuat dalam sistem itu adalah anion yang sudah kehilangan semua protonnya. Untuk PO₄³⁻, *K*b₁ = *K*w/*K*a₃; untuk CO₃²⁻, *K*b₁ = *K*w/*K*a₂.

::: {.contoh}
**Contoh 5.15 · Natrium karbonat dan natrium fosfat**

Hitung pH larutan (a) Na₂CO₃ 0,050 M; (b) Na₃PO₄ 0,10 M.

**Perkiraan.** (a) *K*b₁ = 10⁻¹⁴/10⁻¹⁰·³³ ≈ 2 × 10⁻⁴; [OH⁻] ≈ $\sqrt{2 \times 10^{-4} \times 0{,}05} \approx 3 \times 10^{-3}$, pH sekitar 11,5. (b) *K*b₁ = 10⁻¹⁴/10⁻¹²·³⁵ ≈ 0,02, sebanding dengan *F*, jadi basa ini cukup kuat dan pendekatan akar pasti gagal.

**Penyelesaian.** (a) Setiap ion karbonat yang menerima proton dari air menghasilkan satu ion HCO₃⁻ dan satu ion OH⁻, sehingga bila konsentrasi OH⁻ yang terbentuk ditulis *x*, karbonat yang tersisa ialah 0,050 − *x* mol/L. Dengan *K*b₁ = 2,13 × 10⁻⁴, persamaan kuadrat $x^2/(0{,}050 - x) = 2{,}13 \times 10^{-4}$ memberi [OH⁻] = 3,16 × 10⁻³ M, pOH 2,50, pH 11,50. Bagian karbonat yang terprotonasi 6,3 %, dan pendekatan akar memberi 3,27 × 10⁻³ M dengan galat 3 %, masih dapat diterima. Tahap kedua (HCO₃⁻ → H₂CO₃, *K*b₂ = 2,2 × 10⁻⁸) jauh lebih lemah dan dapat diabaikan.

(b) Ketika ion fosfat menerima satu proton dari air, terbentuk HPO₄²⁻ dan OH⁻ dalam jumlah sama. Persamaannya berbentuk sama seperti pada bagian (a), tetapi kini konsentrasi awal fosfat 0,10 M dan *K*b₁ = 2,24 × 10⁻². Akar positif persamaan kuadrat memberi [OH⁻] = 0,0374 M, sehingga pOH = 1,43 dan pH = 12,57. Jadi sekitar **37 %** fosfat berubah menjadi HPO₄²⁻, jumlah yang terlalu besar untuk diabaikan.

**Memahami hasil.** Ion fosfat adalah basa yang cukup kuat: larutan Na₃PO₄ 0,10 M kira-kira sebasa larutan NaOH yang konsentrasinya sepertiga. Itulah sebabnya trinatrium fosfat (TSP) dipakai sebagai pembersih lemak yang keras, sedangkan Na₂CO₃ ("soda abu") lebih lunak. Dua hasil ini juga menjadi titik awal kurva titrasi karbonat dan fosfat di Bab 9.
:::

Asam oksalat menunjukkan bahwa jalan pintas "monoprotik dengan *K*a₁" juga perlu diuji dari sisi lain. Untuk H₂C₂O₄ 0,050 M, *K*a₁ = 0,056 lebih besar daripada *F*, sehingga tahap pertama berlangsung jauh: penyelesaian kuadrat memberi pH 1,50, dengan 64 % oksalat sebagai HC₂O₄⁻. Tahap kedua menyumbang kurang dari 0,2 % H⁺ dan masih boleh diabaikan, tetapi tahap pertama tidak dapat dihitung dengan pendekatan akar kuadrat.

::: {.kuis}
**Kuis cepat 5.8**

Hitung pH H₂CO₃ 0,010 M (anggap semua CO₂ terlarut sebagai H₂CO₃; p*K*a₁ = 6,351) dan [CO₃²⁻] dalam larutan itu.
:::

## 5.9 Spesies amfoter: larutan NaHA

Dalam larutan NaHCO₃, ion HCO₃⁻ dapat menerima proton menjadi H₂CO₃ atau melepaskan proton menjadi CO₃²⁻. Kemampuan bertindak sebagai asam maupun basa ini disebut sifat **amfoter**; untuk pertukaran proton, istilah yang lebih khusus ialah **amfiprotik**. Ion H₂PO₄⁻, HPO₄²⁻, dan HC₂O₄⁻ juga memiliki kedua kemungkinan tersebut. Pada bikarbonat, kedua reaksinya adalah

$$\text{HCO}_3^- \rightleftharpoons \text{H}^+ + \text{CO}_3^{2-} \quad (K_\text{a2}) \qquad\qquad \text{HCO}_3^- + \text{H}_2\text{O} \rightleftharpoons \text{H}_2\text{CO}_3 + \text{OH}^- \quad (K_\text{b2} = K_\text{w}/K_\text{a1})$$

Larutan menjadi asam atau basa bergantung pada reaksi mana yang lebih kuat. Untuk HCO₃⁻, *K*a₂ = 4,7 × 10⁻¹¹ sedangkan *K*b₂ = 2,2 × 10⁻⁸; sifat basanya lebih kuat, sehingga larutan bersifat basa.

### Rumus pH NaHA

Cara tercepat menurunkan rumusnya adalah dengan **kondisi proton**, yaitu menghitung proton yang diterima dan dilepas relatif terhadap bahan awal (HA⁻ dan H₂O). Spesies yang mempunyai proton lebih banyak daripada bahan awal adalah H₂A dan H⁺ (H₃O⁺), sedangkan yang mempunyai proton lebih sedikit adalah A²⁻ dan OH⁻. Karena setiap proton yang diterima suatu spesies pasti dilepas oleh spesies lain,

$$[\text{H}^+] + [\text{H}_2\text{A}] = [\text{A}^{2-}] + [\text{OH}^-]$$

Persamaan yang sama juga dapat diturunkan dari neraca massa dan neraca muatan. Untuk mencari $h=[\mathrm H^+]$, tulis $u=[\mathrm{HA}^-]$. Tetapan tahap pertama memberi $[\mathrm{H_2A}]=hu/K_1$ dan tetapan tahap kedua memberi $[\mathrm{A}^{2-}]=K_2u/h$. Kedua bentuk ini dimasukkan ke kondisi proton, lalu semua suku dikalikan dengan *hK*₁.

$$h+\frac{hu}{K_1}=\frac{K_2u}{h}+\frac{K_\mathrm w}{h}\quad\Longrightarrow\quad h^2(K_1+u)=K_1K_2u+K_1K_\mathrm w.$$

Karena sebagian besar zat tetap sebagai HA⁻, *u* boleh didekati dengan konsentrasi formal *F*. Setelah kedua ruas dibagi dengan *K*₁ + *F* dan diambil akar positifnya, kita memperoleh

$$[\text{H}^+] = \sqrt{\frac{K_1K_2F + K_1K_\text{w}}{K_1 + F}} \qquad \text{(5.8)}$$

Bila *F* ≫ *K*₁ dan *K*₂*F* ≫ *K*w, rumus itu menyusut menjadi bentuk yang sangat sederhana:

$$[\text{H}^+] \approx \sqrt{K_1K_2} \qquad \text{pH} \approx \tfrac{1}{2}(\text{p}K_1 + \text{p}K_2)$$

Jadi, pH larutan NaHA praktis tidak bergantung pada konsentrasinya selama larutan tidak terlalu encer. Inilah jawaban pertanyaan pembuka nomor 4.

::: {.contoh}
**Contoh 5.16 · NaHCO₃ dan NaH₂PO₄ pada berbagai konsentrasi**

Hitung pH larutan NaHCO₃ dan NaH₂PO₄ masing-masing 0,10 M; 0,010 M; dan 0,0010 M dengan persamaan (5.8). Bandingkan dengan rata-rata p*K*a.

**Perkiraan.** Bila rata-rata kedua p*K*a berlaku, pH larutan NaHCO₃ mendekati (6,351 + 10,329)/2 = 8,34 dan pH larutan NaH₂PO₄ mendekati (2,148 + 7,199)/2 = 4,67. Namun, pada larutan fosfat yang paling encer, *K*₁ = 0,007 justru lebih besar daripada *F* = 0,001, sehingga syarat untuk mengabaikan *K*₁ dalam penyebut tidak terpenuhi. Di larutan inilah penyimpangan terbesar kita harapkan.

**Penyelesaian.** Kita hitung larutan yang memperlihatkan perbedaan terbesar, yaitu NaH₂PO₄ 0,0010 M. Karena H₂PO₄⁻ berada di antara H₃PO₄ dan HPO₄²⁻, tetapan yang mengapitnya ialah *K*₁ = 7,11 × 10⁻³ dan *K*₂ = 6,32 × 10⁻⁸, dan karena *K*₁ lebih besar daripada *F*, suku *K*₁ di penyebut harus dipertahankan.

$$h=\sqrt{\frac{(7{,}11\times10^{-3})[(6{,}32\times10^{-8})(0{,}0010)+10^{-14}]}{7{,}11\times10^{-3}+0{,}0010}}\approx7{,}44\times10^{-6}\ \mathrm M.$$

Logaritma negatifnya memberi pH 5,13. Tabel berikut membandingkan hasil ini dengan larutan yang lebih pekat.

| *F* (M) | NaHCO₃, pH (5.8) | NaH₂PO₄, pH (5.8) |
|---|---|---|
| 0,10 | 8,34 | 4,69 |
| 0,010 | 8,34 | 4,79 |
| 0,0010 | 8,30 | 5,13 |
| rata-rata p*K*a | 8,34 | 4,67 |

Penyelesaian lengkap tanpa anggapan [HA⁻] ≈ *F* memberi angka yang sama sampai dua desimal.

**Memahami hasil.** Untuk bikarbonat, pH praktis tetap 8,3 dari 0,1 sampai 0,001 M karena *K*₁ (4,5 × 10⁻⁷) jauh lebih kecil daripada *F*. Untuk dihidrogen fosfat, suku *K*₁ dalam penyebut mulai berperan ketika *F* mendekati *K*₁ = 7 × 10⁻³, sehingga pH naik ketika larutan diencerkan. Pada pH 8,34, larutan NaHCO₃ berisi 98,0 % HCO₃⁻ dengan sisa 1,0 % H₂CO₃ dan 1,0 % CO₃²⁻: spesies amfoter mencapai fraksi terbesarnya tepat di tengah dua p*K*a. pH titik ekuivalen pertama titrasi karbonat dan fosfat (Bab 9) dihitung dengan rumus ini.
:::

Rumus yang sama berlaku untuk garam yang kation dan anionnya sama-sama "lemah", misalnya amonium asetat: NH₄⁺ adalah asam (p*K*a 9,24) dan OAc⁻ adalah basa (p*K*a asam konjugatnya 4,76). Dengan peran *K*₁ dimainkan oleh *K*a HOAc dan *K*₂ oleh *K*a NH₄⁺, pH = (4,76 + 9,24)/2 = 7,00. Larutan amonium asetat ber-pH 7 bukan karena garamnya "netral", tetapi karena kekuatan asam NH₄⁺ dan basa OAc⁻ kebetulan seimbang.

::: {.kuis}
**Kuis cepat 5.9**

Hitung pH Na₂HPO₄ 0,10 M. Spesies HPO₄²⁻ adalah bentuk amfoter "tengah" yang mana, dan p*K*a mana yang dipakai?
:::

## 5.10 Fraksi α dan diagram spesiasi

### Fraksi setiap spesies

Pada setiap pH, larutan asam poliprotik berisi campuran semua bentuknya. **Fraksi** α suatu spesies adalah bagian dari konsentrasi total yang berada dalam bentuk itu. Untuk asam diprotik H₂A dengan konsentrasi total *F* = [H₂A] + [HA⁻] + [A²⁻], setiap spesies dapat dinyatakan dalam [H₂A] dengan memakai tetapan: [HA⁻] = *K*₁[H₂A]/[H⁺] dan [A²⁻] = *K*₁*K*₂[H₂A]/[H⁺]². Bila ketiganya dijumlahkan dan setiap spesies dibagi dengan jumlah itu, kita memperoleh

$$\alpha_{\text{H}_2\text{A}} = \frac{[\text{H}^+]^2}{D} \qquad \alpha_{\text{HA}^-} = \frac{K_1[\text{H}^+]}{D} \qquad \alpha_{\text{A}^{2-}} = \frac{K_1K_2}{D} \qquad \text{(5.9)}$$

dengan $D = [\text{H}^+]^2 + K_1[\text{H}^+] + K_1K_2$. Polanya mudah diperluas: untuk asam dengan *n* proton, penyebutnya berisi *n* + 1 suku yang dimulai dari [H⁺]ⁿ, dan setiap suku berikutnya mengganti satu [H⁺] dengan satu *K* lagi. Pembilang setiap fraksi adalah suku penyebut yang bersesuaian. Untuk H₃PO₄, $D = [\text{H}^+]^3 + K_1[\text{H}^+]^2 + K_1K_2[\text{H}^+] + K_1K_2K_3$.

Tiga sifat fraksi α patut diingat:

1. **Fraksi hanya bergantung pada pH** (dan tetapan), bukan pada *F*, sehingga pada pH tetap fraksi yang sama berlaku untuk berbagai kadar total selama suhu dan jenis reaksi yang diperhitungkan tidak berubah.
2. **Pada pH = p*K*ₙ**, dua spesies yang bertetangga sama banyak (masing-masing hampir 0,5 bila p*K* lain cukup jauh).
3. **Untuk asam diprotik**, fraksi HA⁻ paling besar tepat di tengah kedua p*K*a. Pada sistem dengan lebih banyak tahap, aturan ini menjadi pendekatan yang baik jika bentuk lain hanya sedikit.

Kita sudah memakai fraksi ini diam-diam: $\alpha_{\text{F}^-}$ di subbab 5.4 dan $\alpha_{\text{CO}_3}$ di Contoh 5.3 adalah persamaan (5.9) untuk asam monoprotik dan diprotik.

::: {.contoh}
**Contoh 5.17 · Fosfat pada pH 7,40 dan oksalat pada pH 4,00**

(a) Hitung fraksi semua spesies fosfat pada pH 7,40. (b) Hitung fraksi semua spesies oksalat pada pH 4,00.

**Perkiraan.** (a) pH 7,40 sedikit di atas p*K*a₂ = 7,20, jadi HPO₄²⁻ sedikit lebih banyak daripada H₂PO₄⁻, kira-kira 60:40, sedangkan H₃PO₄ dan PO₄³⁻ sangat sedikit. (b) pH 4,00 sedikit di bawah p*K*a₂ = 4,27, jadi HC₂O₄⁻ lebih banyak daripada C₂O₄²⁻.

**Penyelesaian.** (a) Dengan [H⁺] = 3,98 × 10⁻⁸ M dan persamaan (5.9) untuk asam triprotik:

| Spesies | H₃PO₄ | H₂PO₄⁻ | HPO₄²⁻ | PO₄³⁻ |
|---|---|---|---|---|
| α | 2,2 × 10⁻⁶ | 0,386 | 0,614 | 6,9 × 10⁻⁶ |

(b) Dengan [H⁺] = 1,0 × 10⁻⁴ M: α(H₂C₂O₄) = 0,0012; α(HC₂O₄⁻) = 0,648; α(C₂O₄²⁻) = 0,351.

**Memahami hasil.** Dalam model ideal ini, setiap 100 bagian fosfat terdiri atas sekitar 39 bagian H₂PO₄⁻ dan 61 bagian HPO₄²⁻. Sebagai pemeriksaan, 0,614/0,386 ≈ 1,59, sesuai dengan $10^{7{,}40-7{,}199}$. Untuk cairan biologis yang sebenarnya, tetapan perlu disesuaikan dengan suhu dan kekuatan ionnya.

Untuk oksalat pada pH 4, hanya 35,1 % yang berupa C₂O₄²⁻, dan angka ini menjelaskan hasil di subbab 5.4: bila fraksi bebas turun menjadi 0,351, kelarutan CaC₂O₄ meningkat sekitar $\sqrt{1/0{,}351}=1{,}69$ kali dibandingkan dengan keadaan saat hampir semua oksalat bebas.
:::

### Jumlah proton rata-rata dan makna kapasitas penyangga

Bayangkan 100 ion fosfat, 39 di antaranya berupa H₂PO₄⁻ dan 61 berupa HPO₄²⁻. Dengan PO₄³⁻ sebagai acuan, jumlah proton yang masih terikat adalah 39 × 2 + 61 × 1 = 139, sehingga **jumlah proton rata-rata** per fosfat adalah 1,39. Tidak ada satu ion pun yang membawa pecahan proton; angka desimal itu muncul karena kita merata-ratakan seluruh populasi.

$$\bar{n} = \sum_j j\,\alpha_j \qquad \text{(5.10)}$$

Di sini αⱼ adalah fraksi spesies yang masih memiliki *j* proton, misalnya *j* = 3 untuk H₃PO₄ dan *j* = 0 untuk PO₄³⁻. Bila basa ditambahkan, rata-rata ini turun. Selama perubahan H⁺ dan OH⁻ bebas dapat diabaikan, penurunan *n̄* sebesar 0,10 berarti setiap mol fosfat telah menyerahkan 0,10 mol proton.

Perubahan ini berhubungan langsung dengan kapasitas penyangga, karena sumbangan fosfat pada β sama dengan $-C\,d\bar n/d\mathrm{pH}$. Sebelum dinormalisasi, fraksi setiap bentuk sebanding dengan $h^j$; dengan menurunkan pembilang dan penyebut fraksi terhadap pH diperoleh $d\alpha_j/d\mathrm{pH}=-\ln(10)\,\alpha_j(j-\bar n)$. Bila hasil ini dikalikan dengan *j* lalu dijumlahkan, yang muncul adalah rata-rata kuadrat selisih jumlah proton dari nilai rata-ratanya, yaitu **ragam**. Setelah sumbangan air ditambahkan, kita memperoleh

$$\beta = 2{,}303\left([\text{OH}^-] + [\text{H}^+] + C\sum_j \alpha_j\,(j - \bar{n})^2\right) \qquad \text{(5.11)}$$

Untuk asam monoprotik, ragam itu sama dengan α(1 − α): 0,25 bila 50 % berada sebagai HA dan 50 % sebagai A⁻, tetapi hanya 0,0099 bila perbandingannya 99 % dan 1 %. Jadi, pada konsentrasi total yang sama, campuran pertama mampu menerima atau melepaskan proton sekitar 25 kali lebih banyak untuk perubahan pH kecil yang sama. Penyangga yang baik adalah campuran yang komposisinya paling "beragam".

::: {.contoh}
**Contoh 5.18 · Fosfat: jumlah proton rata-rata dan kapasitasnya**

Untuk fosfat total 0,10 M (p*K* 2,148; 7,199; 12,35), hitung *n̄* dan sumbangan fosfat pada β pada pH 2,15; 4,67; 7,20; 7,40; 9,77; dan 12,35. Mengapa masing-masing garam fosfat sendiri kurang efektif menyangga dibandingkan dengan campuran keduanya?

**Perkiraan.** Pada pH = p*K*, dua spesies masing-masing separuh, sehingga *n̄* berada di tengah (2,5; 1,5; 0,5), ragamnya ¼, dan β ≈ 2,303 × 0,10/4 = 0,058. Pada pH 4,67 dan 9,77, satu spesies amfoter mendominasi (*n̄* ≈ 2 dan 1), sehingga ragamnya hampir nol.

**Penyelesaian.** Pada pH 7,40 kita pakai fraksi dari Contoh 5.17. Karena setiap H₂PO₄⁻ masih mengikat dua proton dan setiap HPO₄²⁻ satu proton, jumlah proton rata-rata diperoleh dengan mengalikan banyaknya proton pada tiap bentuk dengan fraksinya: 2(0,386) + 1(0,614) = 1,386 proton. Ragamnya sekitar 0,386(2 − 1,386)² + 0,614(1 − 1,386)² = 0,237. Setelah dikalikan 2,303 × 0,10 M, sumbangan fosfat menjadi 0,0546 mol L⁻¹ per satuan pH. Tabel memakai keempat bentuk fosfat dan tidak memasukkan sumbangan air.

| pH | 2,15 | 4,67 | 7,20 | 7,40 | 9,77 | 12,35 |
|---|---|---|---|---|---|---|
| *n̄* | 2,499 | 2,000 | 1,499 | 1,386 | 1,000 | 0,500 |
| β fosfat (M) | 0,0576 | 0,0014 | 0,0576 | 0,0546 | 0,0012 | 0,0576 |

**Memahami hasil.** Di sekitar pH 4,67 hampir seluruh fosfat berupa H₂PO₄⁻, dan di sekitar pH 9,77 hampir semuanya berupa HPO₄²⁻. Pada kedua daerah itu, sumbangan fosfat pada β hanya sekitar seperempat puluh nilainya di dekat pH 7,20. Inilah jawaban pertanyaan dalam soal: larutan satu garam fosfat saja hampir tidak mengandung pasangannya, sehingga tidak ada persediaan untuk menerima atau melepaskan proton.

Bandingkan dua perlakuan. Menambahkan air pada larutan NaH₂PO₄ yang cukup pekat hanya sedikit mengubah pH (Contoh 5.16), tetapi menambahkan basa kuat pada larutan yang sama dapat mengubah pH jauh lebih besar karena persediaan pasangannya sangat sedikit. Jadi, ketahanan terhadap pengenceran dan kemampuan menyerap asam atau basa adalah dua sifat yang berbeda dan perlu diuji secara terpisah.
:::

### Diagram spesiasi

Bila fraksi semua spesies digambar terhadap pH, diperoleh **diagram spesiasi** (diagram distribusi). Untuk asam karbonat, kurva H₂CO₃ turun dari 1 ke 0 di sekitar pH 6,35, kurva HCO₃⁻ naik lalu turun membentuk "bukit" yang puncaknya di pH 8,34, dan kurva CO₃²⁻ naik di sekitar pH 10,33. Kurva-kurva yang bertetangga berpotongan pada α = 0,5 tepat di setiap p*K*a. Diagram ini adalah versi lengkap dari diagram tangga Bab 4: diagram tangga hanya menunjukkan spesies mana yang dominan, sedangkan diagram spesiasi menunjukkan **berapa banyak** setiap spesies.

![Gambar 5.4 Diagram spesiasi asam karbonat (kiri) dan asam fosfat (kanan): fraksi α setiap spesies terhadap pH. Titik: perpotongan di pH = p*K*, tempat dua spesies bertetangga masing-masing 0,5.](fig/spesiasi.png)

::: {.terapan}
**Terapan dalam pengasaman laut.** Ketika CO₂ tambahan masuk ke air laut, sebagian karbonat berubah menjadi bikarbonat melalui reaksi neto CO₂ + CO₃²⁻ + H₂O ⇌ 2HCO₃⁻. Akibatnya, meskipun karbon anorganik total bertambah, kadar CO₃²⁻ justru menurun, sehingga pada aktivitas Ca²⁺ yang sama hasil kali aktivitas ion turun dan kejenuhan terhadap CaCO₃ berkurang. Diagram air tawar dalam bab ini sudah cukup untuk membaca arah perubahan itu, tetapi untuk menghitung besarnya di laut diperlukan tetapan yang sesuai dengan salinitas, suhu, dan skala pH air laut.
:::

::: {.kuis}
**Kuis cepat 5.10**

Pada pH berapa (a) [H₂PO₄⁻] = [HPO₄²⁻]? (b) [H₂PO₄⁻] mencapai fraksi terbesarnya? (c) [HPO₄²⁻] sepuluh kali [H₂PO₄⁻]?
:::
