## 5.8 Asam poliprotik: *K*a bertahap

Ketika H₃PO₄ melepaskan satu proton, hasilnya H₂PO₄⁻. Ion ini masih menyimpan dua proton yang dapat dilepaskan. Kita perlu membedakan ketiga tahapnya karena setiap pelepasan mengubah muatan dan sifat spesies yang tersisa. Asam yang dapat melepaskan lebih dari satu proton disebut **asam poliprotik**. Asam oksalat dan asam karbonat bersifat diprotik, sedangkan asam fosfat dan asam sitrat bersifat triprotik. Untuk asam fosfat, ketiga tahap itu dapat dituliskan sebagai berikut.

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

**Penyelesaian.** Mula-mula kita perhitungkan pelepasan proton pertama. Bila *x* mol H₃PO₄ per liter melepas proton, terbentuk *x* mol H⁺ dan *x* mol H₂PO₄⁻ per liter. Konsentrasi H₃PO₄ yang tersisa adalah 0,10 − *x*. Substitusi ke dalam *K*a₁ memberi

$$\frac{x^2}{0{,}10-x}=7{,}11\times10^{-3}.$$

Dengan mengambil akar positif persamaan kuadrat, kita memperoleh *x* = 0,0233 M. Jadi pH sementara 1,63 dan [H₃PO₄] = 0,0767 M. Hampir seperempat asam awal sudah melepaskan proton pertama. Menganggap konsentrasinya tetap 0,10 M akan menghasilkan galat yang cukup besar.

*Uji tahap kedua.* Dari *K*a₂:

$$[\text{HPO}_4^{2-}] = K_\text{a2}\frac{[\text{H}_2\text{PO}_4^-]}{[\text{H}^+]} = K_\text{a2} = 6{,}3 \times 10^{-8}\ \text{M}$$

karena [H₂PO₄⁻] = [H⁺]. H⁺ dari tahap kedua sebanyak ini tidak berarti dibanding 0,0233 M. Dari *K*a₃: $[\text{PO}_4^{3-}] = K_\text{a3}[\text{HPO}_4^{2-}]/[\text{H}^+] = 1{,}2 \times 10^{-18}$ M. Penyelesaian lengkap dengan komputer memberi pH yang sama sampai tiga desimal.

**Memahami hasil.** Perbandingan [H₂PO₄⁻]/[H⁺] mendekati satu karena kedua ion itu terutama terbentuk dari reaksi yang sama. Itulah alasan [HPO₄²⁻] secara numerik mendekati *K*a₂ pada contoh ini. Coba bayangkan ada HCl dalam jumlah besar sejak awal. HCl ikut menyumbang H⁺ tanpa menghasilkan H₂PO₄⁻, sehingga perbandingan tadi mengecil. Di Bab 6, kita akan memakai pengaruh asam tambahan ini untuk mengatur kadar S²⁻ dalam larutan H₂S.
:::

### pH larutan basa poliprotik

Garam yang terdeprotonasi penuh, misalnya Na₃PO₄ atau Na₂CO₃, adalah basa poliprotik. Caranya cermin dari asam: perlakukan sebagai basa monoprotik dengan $K_\text{b1} = K_\text{w}/K_\text{a}$ yang **terakhir**. Untuk PO₄³⁻, *K*b₁ = *K*w/*K*a₃; untuk CO₃²⁻, *K*b₁ = *K*w/*K*a₂.

::: {.contoh}
**Contoh 5.15 · Natrium karbonat dan natrium fosfat**

Hitung pH larutan (a) Na₂CO₃ 0,050 M; (b) Na₃PO₄ 0,10 M.

**Perkiraan.** (a) *K*b₁ = 10⁻¹⁴/10⁻¹⁰·³³ ≈ 2 × 10⁻⁴; [OH⁻] ≈ $\sqrt{2 \times 10^{-4} \times 0{,}05} \approx 3 \times 10^{-3}$, pH sekitar 11,5. (b) *K*b₁ = 10⁻¹⁴/10⁻¹²·³⁵ ≈ 0,02, sebanding dengan *F*: basa ini kuat dan pendekatan akar pasti gagal.

**Penyelesaian.** (a) Pada tahap pertama, setiap ion karbonat yang menerima proton dari air menghasilkan satu ion HCO₃⁻ dan satu ion OH⁻. Jika konsentrasi OH⁻ yang terbentuk kita nyatakan dengan *x*, konsentrasi karbonat yang tersisa ialah 0,050 − *x* dalam mol/L. Dengan *K*b₁ = 2,13 × 10⁻⁴, persamaan kuadrat $x^2/(0{,}050 - x) = 2{,}13 \times 10^{-4}$ memberi [OH⁻] = 3,16 × 10⁻³ M, pOH 2,50, pH 11,50. Bagian karbonat yang terprotonasi 6,3 %; pendekatan akar memberi 3,27 × 10⁻³ M, galat 3 %, masih dapat diterima. Tahap kedua (HCO₃⁻ → H₂CO₃, *K*b₂ = 2,2 × 10⁻⁸) diabaikan.

(b) Ketika ion fosfat menerima satu proton dari air, terbentuk HPO₄²⁻ dan OH⁻ dalam jumlah yang sama. Bentuk persamaannya tetap sama seperti pada bagian (a), tetapi sekarang konsentrasi awal fosfat 0,10 M dan *K*b₁ = 2,24 × 10⁻². Akar positif persamaan kuadrat memberi [OH⁻] = 0,0374 M, sehingga pOH = 1,43 dan pH = 12,57. Jadi, sekitar **37 %** fosfat berubah menjadi HPO₄²⁻. Jika kita mengabaikan jumlah yang berubah ini, konsentrasi fosfat bebas yang kita gunakan akan terlalu besar.

**Memahami hasil.** Ion fosfat adalah basa yang cukup kuat sehingga larutannya hampir sebasa NaOH sepertiga konsentrasinya. Itulah sebabnya trinatrium fosfat (TSP) dipakai sebagai pembersih lemak yang keras. Na₂CO₃ ("soda abu") lebih lunak. Dua hasil ini juga menjadi titik awal kurva titrasi karbonat dan fosfat di Bab 9.
:::

Asam oksalat menunjukkan bahwa jalan pintas "monoprotik dengan *K*a₁" juga harus diuji ke arah lain. Untuk H₂C₂O₄ 0,050 M, *K*a₁ = 0,056 lebih besar daripada *F*, sehingga tahap pertama hampir sempurna: penyelesaian memberi pH 1,50, dengan 64 % oksalat sebagai HC₂O₄⁻. Tahap kedua menyumbang kurang dari 0,2 % H⁺, jadi masih boleh diabaikan, tetapi untuk asam ini tidak ada pendekatan akar kuadrat yang sah.

::: {.kuis}
**Kuis cepat 5.8**

Hitung pH H₂CO₃ 0,010 M (anggap semua CO₂ terlarut sebagai H₂CO₃; p*K*a₁ = 6,351) dan [CO₃²⁻] dalam larutan itu.
:::

## 5.9 Spesies amfoter: larutan NaHA

Dalam larutan NaHCO₃, satu ion HCO₃⁻ dapat menerima proton menjadi H₂CO₃ atau melepaskannya menjadi CO₃²⁻. Kemampuan bertindak sebagai asam maupun basa disebut sifat **amfoter**. Untuk pertukaran proton seperti ini, istilah yang lebih khusus ialah **amfiprotik**. Ion H₂PO₄⁻, HPO₄²⁻ dan HC₂O₄⁻ juga memiliki kedua kemungkinan tersebut. Pada bikarbonat, kedua reaksinya adalah

$$\text{HCO}_3^- \rightleftharpoons \text{H}^+ + \text{CO}_3^{2-} \quad (K_\text{a2}) \qquad\qquad \text{HCO}_3^- + \text{H}_2\text{O} \rightleftharpoons \text{H}_2\text{CO}_3 + \text{OH}^- \quad (K_\text{b2} = K_\text{w}/K_\text{a1})$$

Apakah larutan menjadi asam atau basa bergantung pada mana yang lebih kuat. Untuk HCO₃⁻, *K*a₂ = 4,7 × 10⁻¹¹ dan *K*b₂ = 2,2 × 10⁻⁸: sifat basanya menang, jadi larutan bersifat basa.

### Rumus pH NaHA

Cara tercepat menurunkan rumusnya adalah dengan **kondisi proton**: hitung proton yang "diperoleh" dan "dilepas" relatif terhadap bahan awal (HA⁻ dan H₂O). Spesies yang mempunyai proton lebih banyak dari bahan awal adalah H₂A dan H⁺ (H₃O⁺); yang mempunyai proton lebih sedikit adalah A²⁻ dan OH⁻. Karena setiap proton yang diterima pasti dilepas oleh sesuatu,

$$[\text{H}^+] + [\text{H}_2\text{A}] = [\text{A}^{2-}] + [\text{OH}^-]$$

Kita dapat menurunkan persamaan yang sama dari neraca massa dan neraca muatan. Sekarang tujuannya mencari $h=[\mathrm H^+]$. Tulis $u=[\mathrm{HA}^-]$. Dari tetapan tahap pertama, $[\mathrm{H_2A}]=hu/K_1$. Dari tahap kedua, $[\mathrm{A}^{2-}]=K_2u/h$. Masukkan kedua bentuk itu ke kondisi proton dan kalikan semua suku dengan *hK*₁.

$$h+\frac{hu}{K_1}=\frac{K_2u}{h}+\frac{K_\mathrm w}{h}\quad\Longrightarrow\quad h^2(K_1+u)=K_1K_2u+K_1K_\mathrm w.$$

Jika sebagian besar zat tetap sebagai HA⁻, kita boleh mendekati *u* dengan konsentrasi formal *F*. Setelah kedua ruas dibagi dengan *K*₁ + *F*, ambil akar positif untuk memperoleh konsentrasi H⁺.

$$[\text{H}^+] = \sqrt{\frac{K_1K_2F + K_1K_\text{w}}{K_1 + F}} \qquad \text{(5.8)}$$

Bila *F* ≫ *K*₁ dan *K*₂*F* ≫ *K*w, rumus itu menyusut menjadi bentuk yang sangat sederhana:

$$[\text{H}^+] \approx \sqrt{K_1K_2} \qquad \text{pH} \approx \tfrac{1}{2}(\text{p}K_1 + \text{p}K_2)$$

pH larutan NaHA tidak bergantung pada konsentrasinya, selama larutan tidak terlalu encer. Ini menjelaskan pertanyaan pembuka nomor 4.

::: {.contoh}
**Contoh 5.16 · NaHCO₃ dan NaH₂PO₄ pada berbagai konsentrasi**

Hitung pH larutan NaHCO₃ dan NaH₂PO₄ masing-masing 0,10 M; 0,010 M; dan 0,0010 M dengan persamaan (5.8). Bandingkan dengan rata-rata p*K*a.

**Perkiraan.** Jika rata-rata kedua p*K*a dapat kita gunakan, pH larutan NaHCO₃ akan mendekati (6,351 + 10,329)/2 = 8,34 dan pH larutan NaH₂PO₄ mendekati (2,148 + 7,199)/2 = 4,67. Perhatikan larutan fosfat yang paling encer. Nilai *K*₁ = 0,007 justru lebih besar daripada *F* = 0,001, sehingga syarat untuk mengabaikan *K*₁ dalam penyebut tidak terpenuhi. Pada larutan inilah kita memperkirakan penyimpangan yang paling besar.

**Penyelesaian.** Kita ambil satu larutan yang memperlihatkan perbedaan terbesar. Untuk NaH₂PO₄ 0,0010 M, H₂PO₄⁻ berada di antara H₃PO₄ dan HPO₄²⁻. Pasangan tetapan yang mengapitnya adalah *K*₁ = 7,11 × 10⁻³ dan *K*₂ = 6,32 × 10⁻⁸. Karena *K*₁ lebih besar daripada *F*, menghilangkan *K*₁ dari penyebut akan banyak mengubah hasil.

$$h=\sqrt{\frac{(7{,}11\times10^{-3})[(6{,}32\times10^{-8})(0{,}0010)+10^{-14}]}{7{,}11\times10^{-3}+0{,}0010}}\approx7{,}44\times10^{-6}\ \mathrm M.$$

Logaritma negatifnya memberi pH 5,13. Bandingkan hasil ini dengan dua larutan fosfat yang lebih pekat pada tabel berikut.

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

1. **Pada pH tetap**, fraksi dapat digunakan kembali untuk berbagai kadar total *F* selama suhu, tetapan bersyarat dan jenis reaksi yang diperhitungkan tetap sama.
2. **Pada pH = p*K*ₙ**, dua spesies yang bertetangga sama banyak (masing-masing hampir 0,5 bila p*K* lain cukup jauh).
3. **Untuk asam diprotik**, fraksi HA⁻ paling besar tepat di tengah kedua p*K*a. Pada sistem dengan lebih banyak tahap, aturan ini menjadi pendekatan yang baik jika bentuk lain hanya sedikit.

Kita sudah memakai fraksi ini diam-diam: $\alpha_{\text{F}^-}$ di subbab 5.4 dan $\alpha_{\text{CO}_3}$ di Contoh 5.3 adalah persamaan (5.9) untuk asam monoprotik dan diprotik.

::: {.contoh}
**Contoh 5.17 · Fosfat pada pH 7,40 dan oksalat pada pH 4,00**

(a) Hitung fraksi semua spesies fosfat pada pH 7,40. (b) Hitung fraksi semua spesies oksalat pada pH 4,00.

**Perkiraan.** (a) pH 7,40 sedikit di atas p*K*a₂ = 7,20, jadi HPO₄²⁻ sedikit lebih banyak dari H₂PO₄⁻, kira-kira 60:40; H₃PO₄ dan PO₄³⁻ sangat kecil. (b) pH 4,00 sedikit di bawah p*K*a₂ = 4,27, jadi HC₂O₄⁻ lebih banyak dari C₂O₄²⁻.

**Penyelesaian.** (a) Dengan [H⁺] = 3,98 × 10⁻⁸ M dan persamaan (5.9) untuk asam triprotik:

| Spesies | H₃PO₄ | H₂PO₄⁻ | HPO₄²⁻ | PO₄³⁻ |
|---|---|---|---|---|
| α | 2,2 × 10⁻⁶ | 0,386 | 0,614 | 6,9 × 10⁻⁶ |

(b) Dengan [H⁺] = 1,0 × 10⁻⁴ M: α(H₂C₂O₄) = 0,0012; α(HC₂O₄⁻) = 0,648; α(C₂O₄²⁻) = 0,351.

**Memahami hasil.** Di dalam model fosfat ideal ini, setiap 100 bagian fosfat mengandung sekitar 39 bagian H₂PO₄⁻ dan 61 bagian HPO₄²⁻. Sebagai pemeriksaan, 0,614/0,386 ≈ 1,59, sesuai dengan $10^{7{,}40-7{,}199}$. Komposisi cairan biologis memerlukan tetapan yang sesuai dengan suhu dan kekuatan ionnya.

Untuk oksalat pada pH 4, hanya 35,1 % yang berupa C₂O₄²⁻. Kita kini dapat menjelaskan hasil di subbab 5.4. Bila fraksi bebas turun menjadi 0,351, kelarutan CaC₂O₄ meningkat sekitar $\sqrt{1/0{,}351}=1{,}69$ kali dibandingkan dengan keadaan saat hampir semua oksalat bebas.
:::

### Jumlah proton rata-rata dan makna kapasitas penyangga

Bayangkan 100 ion fosfat, 39 di antaranya berupa H₂PO₄⁻ dan 61 berupa HPO₄²⁻. Jika PO₄³⁻ dijadikan acuan, jumlah proton yang masih terikat adalah 39 × 2 + 61 × 1 = 139. Jadi **jumlah proton rata-rata** per fosfat adalah 1,39. Tidak ada satu ion pun yang membawa pecahan proton. Angka desimal itu muncul karena kita merata-ratakan seluruh populasi.

$$\bar{n} = \sum_j j\,\alpha_j \qquad \text{(5.10)}$$

Di sini αⱼ adalah fraksi spesies yang masih memiliki *j* proton. Jadi untuk H₃PO₄, *j* = 3, sedangkan untuk PO₄³⁻, *j* = 0. Jika kita menambahkan basa, rata-rata ini turun. Selama perubahan H⁺ dan OH⁻ bebas dapat diabaikan, penurunan *n̄* sebesar 0,10 berarti setiap mol fosfat telah menyerahkan 0,10 mol proton.

Untuk menghubungkan perubahan ini dengan kapasitas penyangga, ingat bahwa sumbangan fosfat pada β sama dengan $-C\,d\bar n/d\mathrm{pH}$. Fraksi setiap bentuk sebanding dengan $h^j$ sebelum dinormalisasi. Dengan menurunkan pembilang dan penyebut fraksi terhadap pH diperoleh $d\alpha_j/d\mathrm{pH}=-\ln(10)\,\alpha_j(j-\bar n)$. Kalikan dengan *j* dan jumlahkan. Hasilnya memuat rata-rata kuadrat selisih jumlah proton dari nilai tengahnya, yaitu **ragam**. Setelah menambahkan sumbangan air, kita memperoleh

$$\beta = 2{,}303\left([\text{OH}^-] + [\text{H}^+] + C\sum_j \alpha_j\,(j - \bar{n})^2\right) \qquad \text{(5.11)}$$

Untuk asam monoprotik, ragam itu sama dengan α(1 − α). Bila 50 % berada sebagai HA dan 50 % sebagai A⁻, hasilnya 0,25. Bila perbandingan berubah menjadi 99 % dan 1 %, hasilnya tinggal 0,0099. Pada konsentrasi total yang sama, campuran pertama mampu menerima atau melepaskan jauh lebih banyak proton untuk perubahan pH kecil yang sama.

::: {.contoh}
**Contoh 5.18 · Fosfat: jumlah proton rata-rata dan kapasitasnya**

Untuk fosfat total 0,10 M (p*K* 2,148; 7,199; 12,35), hitung *n̄* dan sumbangan fosfat pada β pada pH 2,15; 4,67; 7,20; 7,40; 9,77; dan 12,35. Mengapa masing-masing garam fosfat sendiri kurang efektif menyangga dibandingkan dengan campuran keduanya?

**Perkiraan.** Pada pH = p*K*, dua spesies masing-masing separuh, *n̄* berada di tengah (2,5; 1,5; 0,5) dan ragamnya ¼, sehingga β ≈ 2,303 × 0,10/4 = 0,058. Pada pH 4,67 dan 9,77, satu spesies amfoter mendominasi (*n̄* ≈ 2 dan 1), ragamnya hampir nol.

**Penyelesaian.** Pada pH 7,40 kita pakai fraksi dari Contoh 5.17. Setiap H₂PO₄⁻ masih mengikat dua proton dan setiap HPO₄²⁻ mengikat satu proton. Karena itu, untuk mencari jumlah proton rata-rata per satuan fosfat, kita kalikan banyaknya proton pada tiap bentuk dengan fraksi bentuk tersebut. Kedua bentuk utama memberi rata-rata 2(0,386) + 1(0,614) = 1,386 proton. Ragamnya sekitar 0,386(2 − 1,386)² + 0,614(1 − 1,386)² = 0,237. Setelah dikalikan 2,303 × 0,10 M, sumbangan fosfat menjadi 0,0546 mol L⁻¹ per satuan pH. Tabel memakai keempat bentuk fosfat dan tidak memasukkan sumbangan air.

| pH | 2,15 | 4,67 | 7,20 | 7,40 | 9,77 | 12,35 |
|---|---|---|---|---|---|---|
| *n̄* | 2,499 | 2,000 | 1,499 | 1,386 | 1,000 | 0,500 |
| β fosfat (M) | 0,0576 | 0,0014 | 0,0576 | 0,0546 | 0,0012 | 0,0576 |

**Memahami hasil.** Di sekitar pH 4,67, hampir seluruh fosfat berupa H₂PO₄⁻. Di sekitar pH 9,77, hampir semuanya berupa HPO₄²⁻. Pada kedua daerah itu sumbangan fosfat pada β sekitar seperempat puluh nilai di dekat pH 7,20. Nilai pH larutan garam tunggal bergantung pula pada kadarnya, sebagaimana terlihat dalam Contoh 5.16.

Bandingkan dua perlakuan. Menambahkan air pada larutan NaH₂PO₄ yang cukup pekat mungkin hanya sedikit mengubah pH. Menambahkan asam kuat pada larutan yang sama dapat mengubah pH jauh lebih besar karena persediaan HPO₄²⁻ sangat sedikit. Ketahanan terhadap pengenceran dan kemampuan menyerap asam merupakan dua sifat yang perlu diuji secara terpisah.
:::

### Diagram spesiasi

Bila fraksi semua spesies digambar terhadap pH, diperoleh **diagram spesiasi** (diagram distribusi). Untuk asam karbonat, kurva H₂CO₃ turun dari 1 ke 0 di sekitar pH 6,35, kurva HCO₃⁻ naik lalu turun membentuk "bukit" yang puncaknya di pH 8,34, dan kurva CO₃²⁻ naik di sekitar pH 10,33. Kurva-kurva bertetangga berpotongan pada α = 0,5 tepat di setiap p*K*a. Diagram ini adalah versi lengkap dari diagram tangga Bab 4: diagram tangga hanya menunjukkan spesies mana yang dominan, diagram spesiasi menunjukkan **berapa banyak** setiap spesies.

![Gambar 5.4 Diagram spesiasi asam karbonat (kiri) dan asam fosfat (kanan): fraksi α setiap spesies terhadap pH. Titik: perpotongan di pH = p*K*, tempat dua spesies bertetangga masing-masing 0,5.](fig/spesiasi.png)

::: {.terapan}
**Terapan dalam pengasaman laut.** Ketika CO₂ tambahan masuk ke air, sebagian karbonat berubah menjadi bikarbonat melalui reaksi neto CO₂ + CO₃²⁻ + H₂O ⇌ 2HCO₃⁻. Akibatnya, meskipun karbon anorganik total bertambah, kadar CO₃²⁻ dapat menurun. Pada aktivitas Ca²⁺ yang sama, hasil kali aktivitas ion pun turun dan kejenuhan terhadap CaCO₃ berkurang. Untuk menghitung besarnya perubahan di laut, gunakan tetapan yang sesuai dengan salinitas, suhu dan skala pH air laut. Diagram air tawar dalam bab ini membantu membaca arah perubahan.
:::

::: {.kuis}
**Kuis cepat 5.10**

Pada pH berapa (a) [H₂PO₄⁻] = [HPO₄²⁻]? (b) [H₂PO₄⁻] mencapai fraksi terbesarnya? (c) [HPO₄²⁻] sepuluh kali [H₂PO₄⁻]?
:::
