## 2.7 Sebaran normal: rerata, simpangan baku, derajat kebebasan

### Dari histogram ke kurva lonceng

Bayangkan sebuah laboratorium mengukur vitamin C dalam satu botol besar jus jeruk berulang-ulang, setiap hari selama berbulan-bulan, sampai terkumpul seribu hasil. Bila hasil-hasil itu dikelompokkan ke dalam selang-selang sempit dan banyaknya hasil di setiap selang digambar sebagai batang, terbentuk **histogram**. Dengan sepuluh data, histogramnya kasar dan tidak beraturan. Dengan seratus data, mulai tampak bentuk: tinggi di tengah, menurun ke kedua sisi. Dengan seribu data, bentuknya mendekati kurva lonceng yang mulus dan simetris (Gambar 2.5). Kurva batas itu, bila datanya tak terhingga, adalah **sebaran normal** atau **sebaran Gauss**.

![Gambar 2.5 Histogram hasil ulangan yang makin banyak (simulasi dengan μ = 48,15 dan σ = 0,40 mg/100 mL). Dengan 10 data bentuknya belum jelas; dengan 1000 data histogram mendekati kurva normal (garis).](fig/histogram.png)

Kurva normal ditentukan sepenuhnya oleh dua bilangan:

$$y = \frac{1}{\sigma\sqrt{2\pi}}\,\exp\!\left[-\frac{(x - \mu)^2}{2\sigma^2}\right] \qquad \text{(2.9)}$$

**Rerata populasi** μ adalah letak puncaknya, yaitu rerata dari tak terhingga banyak pengukuran. Bila tidak ada galat sistematik, μ adalah nilai sebenarnya. **Simpangan baku populasi** σ menyatakan lebar kurva: jarak dari μ ke titik belok kurva. Kata "populasi" di sini berarti kumpulan semua hasil yang *mungkin* diperoleh dengan metode itu pada sampel itu, bukan sekumpulan orang.

Sifat paling berguna kurva normal adalah bahwa luas di bawahnya menyatakan peluang. Seluruh luasnya 1 (100 %). Untuk setiap sebaran normal, berapa pun μ dan σ-nya:

- 68,3 % hasil berada dalam μ ± 1σ;
- 95,4 % hasil berada dalam μ ± 2σ (tepatnya, 95,0 % dalam μ ± 1,96σ);
- 99,7 % hasil berada dalam μ ± 3σ.

Jadi hasil yang menyimpang lebih dari 3σ dari rerata sangat jarang terjadi karena galat acak saja: hanya 3 dari 1000. Bila hasil seperti itu muncul, wajar untuk mencurigai galat kasar.

![Gambar 2.6 Luas di bawah kurva normal. Simpangan dinyatakan dalam satuan σ (skor *z*). Sebanyak 68,3 % hasil berada dalam ±1σ, 95,4 % dalam ±2σ, dan 99,7 % dalam ±3σ.](fig/luas-normal.png)

Untuk memakai sifat ini, simpangan dari rerata dinyatakan dalam satuan σ, yang disebut **skor z**:

$$z = \frac{x - \mu}{\sigma} \qquad \text{(2.10)}$$

Peluang untuk setiap nilai *z* dapat dibaca dari tabel sebaran normal atau dihitung dengan fungsi lembar kerja (misalnya `NORM.S.DIST`).

::: {.contoh}
**Contoh 2.12 · Seberapa jarang sebuah hasil?**

Dari pengalaman panjang, metode titrasi vitamin C di sebuah laboratorium mempunyai σ = 0,40 mg/100 mL. Untuk jus dengan μ = 48,15 mg/100 mL, berapa peluang satu hasil lebih besar daripada 49,0? Berapa persen hasil yang menyimpang lebih dari 2σ ke arah mana pun?

**Perkiraan.** Batas 49,0 berada sedikit lebih dari dua simpangan baku di atas rerata. Luas ekor kanan seharusnya hanya beberapa persen dan lebih kecil daripada luas dua ekor di luar dua simpangan baku.

**Penyelesaian.**
$$z = \frac{49{,}0 - 48{,}15}{0{,}40} = 2{,}12$$
Luas kurva normal di kanan *z* = 2,12 adalah 0,017, jadi hanya sekitar **1,7 %** hasil melebihi 49,0. Luas di luar ±2σ (kedua ekor) adalah 0,046, atau **4,6 %**.

**Memahami hasil.** Satu dari sekitar 60 hasil akan melebihi 49,0 walaupun tidak ada yang salah. Bila laboratorium memeriksa ribuan sampel setahun, hasil "aneh" seperti itu pasti muncul berkali-kali. Ini peringatan pertama tentang pencilan (subbab 2.12): hasil yang tidak biasa belum tentu salah.
:::

### Dari populasi ke sampel: rerata dan simpangan baku sampel

Di laboratorium kita tidak pernah memiliki tak terhingga data. Kita punya *N* hasil, sering hanya 3 sampai 6. Dari hasil-hasil itu kita memperkirakan μ dan σ. Perkiraan terbaik untuk μ adalah **rerata sampel**:

$$\bar{x} = \frac{\sum_{i=1}^{N} x_i}{N} \qquad \text{(2.11)}$$

dan perkiraan untuk σ adalah **simpangan baku sampel**:

$$s = \sqrt{\frac{\sum_{i=1}^{N} (x_i - \bar{x})^2}{N - 1}} \qquad \text{(2.12)}$$

Kuadrat simpangan baku, *s*², disebut **variansi**. Presisi relatif dinyatakan dengan **simpangan baku relatif** (RSD), yang bila dikalikan 100 % juga disebut koefisien variasi (CV):

$$\text{RSD} = \frac{s}{\bar{x}} \times 100\,\% \qquad \text{(2.13)}$$

Pertanyaan yang hampir selalu muncul: **mengapa dibagi *N* − 1, bukan *N*?** Jawaban intuitifnya: simpangan dihitung dari $\bar{x}$, bukan dari μ yang tidak kita ketahui. Padahal $\bar{x}$ dihitung dari data yang sama, sehingga ia selalu berada "di tengah-tengah" data itu, lebih dekat ke data daripada μ yang sebenarnya. Akibatnya jumlah kuadrat simpangan dari $\bar{x}$ selalu sedikit lebih kecil daripada jumlah kuadrat simpangan dari μ. Membagi dengan *N* − 1 yang lebih kecil mengoreksi kecenderungan ini. Cara lain melihatnya: setelah $\bar{x}$ dihitung, hanya *N* − 1 simpangan yang bebas, karena jumlah semua simpangan $(x_i - \bar{x})$ pasti nol; simpangan terakhir dapat dihitung dari yang lain. Banyaknya nilai yang bebas ini disebut **derajat kebebasan**, ν = *N* − 1. Dengan satu data saja, ν = 0 dan simpangan baku tidak dapat dihitung, sesuai akal sehat: satu pengukuran tidak memberi tahu apa pun tentang sebaran.

::: {.contoh}
**Contoh 2.13 · Rerata, simpangan baku, dan RSD**

Kadar vitamin C sebuah jus jeruk dititrasi enam kali dengan 2,6-diklorofenolindofenol. Hasilnya (mg/100 mL): 48,2; 47,6; 48,9; 48,0; 47,8; 48,4. Hitung rerata, simpangan baku, variansi, dan RSD.

**Perkiraan.** Data berkisar 47,6–48,9; reratanya sekitar 48,2. Rentangnya 1,3; untuk 6 data simpangan baku kira-kira rentang dibagi 2,5, yaitu sekitar 0,5.

**Penyelesaian.**
$$\bar{x} = \frac{48{,}2 + 47{,}6 + 48{,}9 + 48{,}0 + 47{,}8 + 48{,}4}{6} = \frac{288{,}9}{6} = 48{,}15$$

| $x_i$ | 48,2 | 47,6 | 48,9 | 48,0 | 47,8 | 48,4 |
|---|---|---|---|---|---|---|
| $x_i - \bar{x}$ | 0,05 | −0,55 | 0,75 | −0,15 | −0,35 | 0,25 |
| $(x_i - \bar{x})^2$ | 0,0025 | 0,3025 | 0,5625 | 0,0225 | 0,1225 | 0,0625 |

Jumlah kuadrat simpangan 1,0750; dibagi ν = 5 memberi variansi *s*² = 0,2150, dan
$$s = \sqrt{0{,}2150} = 0{,}46\ \text{mg/100 mL} \qquad \text{RSD} = \frac{0{,}46}{48{,}15} \times 100 = 0{,}96\,\%$$

**Memahami hasil.** Perkiraan dari rentang (0,5) dekat dengan hasil hitungan (0,46): cara cepat ini berguna untuk memeriksa hasil kalkulator. Perhatikan pula bahwa kolom $x_i - \bar{x}$ berjumlah nol, sesuai alasan derajat kebebasan di atas. Fungsi lembar kerja `STDEV.S` menghitung *s* dengan pembagi *N* − 1; `STDEV.P` membagi dengan *N*, dan tidak tepat untuk data ulangan.
:::

### Menggabungkan data: simpangan baku gabungan

Sering kita punya beberapa set ulangan kecil dari sampel yang *berbeda* tetapi dianalisis dengan metode yang sama. Masing-masing set terlalu kecil untuk memberi *s* yang andal. Bila presisi metode sama untuk semua sampel, data itu dapat digabungkan menjadi **simpangan baku gabungan** (*pooled*):

$$s_\text{gab} = \sqrt{\frac{\sum_{i} (x_i - \bar{x}_1)^2 + \sum_{j} (x_j - \bar{x}_2)^2 + \cdots}{N_1 + N_2 + \cdots - N_\text{set}}} \qquad \text{(2.14)}$$

Simpangan setiap data dihitung dari rerata set-nya sendiri, dan satu derajat kebebasan hilang untuk setiap rerata yang dihitung.

::: {.contoh}
**Contoh 2.14 · Simpangan baku gabungan dari tiga sampel pupuk**

Kadar kalium (% K) tiga sampel pupuk ditentukan dengan metode yang sama: sampel 1: 2,31; 2,27; 2,35. Sampel 2: 4,82; 4,90; 4,85; 4,87. Sampel 3: 1,12; 1,09; 1,15. Hitung simpangan baku gabungan.

**Perkiraan.** Tiga sampel mungkin mempunyai kadar rata-rata berbeda. Ukur penyebaran di sekitar rerata masing-masing. Hasil gabungan harus berada di antara simpangan baku terkecil dan terbesar.

**Penyelesaian.** Rerata masing-masing 2,310; 4,860; 1,120. Jumlah kuadrat simpangan dari reratanya sendiri: sampel 1: 0,0032; sampel 2: 0,0034; sampel 3: 0,0018. Totalnya 0,0084, dengan derajat kebebasan $10 - 3 = 7$.
$$s_\text{gab} = \sqrt{\frac{0{,}0084}{7}} = 0{,}035\ \%\,\text{K}$$

**Memahami hasil.** Masing-masing set hanya mempunyai 2 atau 3 derajat kebebasan; gabungannya 7. Simpangan baku dengan 7 derajat kebebasan jauh lebih dapat dipercaya. Penggabungan sah karena simpangan baku masing-masing set mirip (0,040; 0,034; 0,030). Bila satu set jauh lebih tersebar, uji *F* (subbab 2.11) dipakai untuk memeriksa apakah penggabungan layak.
:::

### Rerata lebih pasti daripada satu hasil

Mengapa kita mengulang pengukuran? Karena rerata dari *N* hasil lebih dekat ke μ daripada satu hasil. Seberapa dekat? Rambatan galat menjawabnya. Rerata adalah jumlah *N* hasil dibagi *N*. Ketidakpastian jumlahnya $\sqrt{N}\,\sigma$ (persamaan 2.3 dengan *N* suku yang sama), dan dibagi *N*:

$$\sigma_{\bar{x}} = \frac{\sigma}{\sqrt{N}} \qquad s_{\bar{x}} = \frac{s}{\sqrt{N}} \qquad \text{(2.15)}$$

Besaran ini disebut **simpangan baku rerata** atau **galat baku**. Untuk data Contoh 2.13, $s_{\bar{x}} = 0{,}46/\sqrt{6} = 0{,}19$ mg/100 mL.

Faktor $\sqrt{N}$ membawa kabar baik sekaligus kabar buruk. Kabar baik: empat ulangan membuat rerata dua kali lebih pasti daripada satu hasil. Kabar buruk: untuk dua kali lebih pasti lagi, perlu enam belas ulangan; untuk sepuluh kali lebih pasti, seratus ulangan. Mengulang pengukuran cepat sekali kehilangan manfaatnya. Di atas 5–10 ulangan, lebih baik memperbaiki metodenya (subbab 2.6).

![Gambar 2.7 Sebaran hasil tunggal dibandingkan dengan sebaran rerata 4 hasil dan rerata 16 hasil (σ = 0,40). Rerata *N* hasil tersebar dengan lebar σ/√*N*: empat kali lebih banyak ulangan membuat sebaran dua kali lebih sempit.](fig/rerata.png)

::: {.kuis}
**Kuis cepat 2.7**

Hasil penentuan klorida (%): 20,15; 20,18; 20,22; 20,19. Hitung rerata, *s*, RSD, dan $s_{\bar{x}}$. Berapa ulangan diperlukan supaya $s_{\bar{x}}$ menjadi separuhnya?
:::

## 2.8 Selang kepercayaan dan t Student

Rerata enam titrasi vitamin C adalah 48,15 mg/100 mL. Kita tahu μ tidak tepat 48,15, tetapi seberapa jauh ia mungkin berada? Jawabannya adalah **selang kepercayaan**: rentang di sekitar $\bar{x}$ yang, dengan peluang tertentu (misalnya 95 %), memuat μ.

### Bila σ diketahui

Bila simpangan baku populasi σ diketahui dari pengalaman panjang, rerata *N* hasil tersebar normal di sekitar μ dengan lebar $\sigma/\sqrt{N}$. Sebanyak 95 % rerata berada dalam $\mu \pm 1{,}96\,\sigma/\sqrt{N}$. Membalik pernyataan ini: dengan peluang 95 %, μ berada dalam

$$\mu = \bar{x} \pm \frac{z\,\sigma}{\sqrt{N}} \qquad \text{(2.16)}$$

dengan *z* = 1,96 untuk 95 %, 1,64 untuk 90 %, dan 2,58 untuk 99 %.

### Bila σ tidak diketahui: t Student

Biasanya kita tidak tahu σ; kita hanya punya *s* dari beberapa ulangan. Masalahnya, *s* dari sedikit data sendiri tidak pasti. Dengan tiga data, *s* bisa kebetulan jauh lebih kecil atau lebih besar daripada σ. Bila kita memakai *s* seolah-olah ia σ, selang kita terlalu sempit, dan kita terlalu percaya diri. Untuk mengimbangi ketidakpastian tambahan ini, *z* diganti dengan bilangan yang lebih besar, **t Student**:

$$\mu = \bar{x} \pm \frac{t\,s}{\sqrt{N}} \qquad \text{(2.17)}$$

Nilai *t* bergantung pada tingkat kepercayaan dan pada derajat kebebasan ν = *N* − 1 (Tabel 2.1 dan Lampiran F). Untuk sedikit data, *t* jauh lebih besar daripada *z*: dengan dua data (ν = 1), *t*₉₅ % = 12,7! Bila ν bertambah, *s* makin mendekati σ, dan *t* mendekati *z*; pada ν = ∞, *t* = *z* = 1,96.

Tabel 2.1 Nilai *t* Student untuk selang kepercayaan dua sisi (ν = *N* − 1). Tabel lebih lengkap di Lampiran F.

| ν | 90 % | 95 % | 99 % |
|---|---|---|---|
| 1 | 6,314 | 12,706 | 63,657 |
| 2 | 2,920 | 4,303 | 9,925 |
| 3 | 2,353 | 3,182 | 5,841 |
| 4 | 2,132 | 2,776 | 4,604 |
| 5 | 2,015 | 2,571 | 4,032 |
| 6 | 1,943 | 2,447 | 3,707 |
| 7 | 1,895 | 2,365 | 3,499 |
| 8 | 1,860 | 2,306 | 3,355 |
| 9 | 1,833 | 2,262 | 3,250 |
| 10 | 1,812 | 2,228 | 3,169 |
| 20 | 1,725 | 2,086 | 2,845 |
| ∞ | 1,645 | 1,960 | 2,576 |

![Gambar 2.8 Sebaran *t* untuk ν = 2 dan ν = 5 dibandingkan dengan sebaran normal (ν = ∞). Sebaran *t* lebih pendek dan berekor lebih tebal, sehingga batas yang memuat 95 % luasnya (garis tegak) lebih jauh dari pusat: 4,30 untuk ν = 2, 2,57 untuk ν = 5, dan 1,96 untuk sebaran normal.](fig/sebaran-t.png)

::: {.contoh}
**Contoh 2.15 · Selang kepercayaan vitamin C**

Dari data Contoh 2.13 ($\bar{x}$ = 48,15; *s* = 0,464; *N* = 6), hitung selang kepercayaan 90 %, 95 %, dan 99 % untuk μ.

**Perkiraan.** Ketiga selang berpusat pada 48,15. Selang 99 % harus paling lebar karena prosedurnya perlu lebih sering mencakup rerata populasi.

**Penyelesaian.** ν = 5; dari Tabel 2.1, *t* = 2,015; 2,571; 4,032. Galat baku $s/\sqrt{6} = 0{,}189$.

| Tingkat kepercayaan | $t\,s/\sqrt{N}$ | Selang kepercayaan |
|---|---|---|
| 90 % | 2,015 × 0,189 = 0,38 | 48,15 ± 0,38 |
| 95 % | 2,571 × 0,189 = 0,49 | 48,15 ± 0,49 |
| 99 % | 4,032 × 0,189 = 0,76 | 48,15 ± 0,76 |

**Memahami hasil.** Makin tinggi tingkat kepercayaan yang diminta, makin lebar selangnya. Tidak ada yang gratis: selang ±0,76 hampir pasti memuat μ, tetapi kurang berguna; selang ±0,38 lebih tajam tetapi salah satu kali dari sepuluh. Tingkat 95 % adalah kompromi yang paling banyak dipakai dalam kimia analitik.
:::

### Apa arti "95 %" sebenarnya?

Kalimat "dengan peluang 95 % μ berada dalam 48,15 ± 0,49" sering disalahpahami. μ bukan bilangan acak; ia tetap, hanya tidak kita ketahui. Yang acak adalah selangnya: setiap kali percobaan diulang, kita mendapat $\bar{x}$ dan *s* yang berbeda, sehingga selang yang berbeda pula. Arti yang tepat adalah: **bila prosedur ini diulang berkali-kali, 95 % dari selang yang dihasilkan akan memuat μ**. Gambar 2.9 memperlihatkannya dengan simulasi: dari 50 percobaan, masing-masing dengan enam ulangan, sekitar 47 atau 48 selang memotong garis μ, dan dua atau tiga tidak. Kita tidak pernah tahu apakah selang *kita* termasuk yang meleset; kita hanya tahu bahwa cara kita membuat selang jarang meleset.

![Gambar 2.9 Lima puluh selang kepercayaan 95 % dari simulasi (setiap selang dari 6 hasil, μ = 48,15, σ = 0,40). Selang yang tidak memuat μ (garis tegak) ditandai jingga. Lebar selang berbeda-beda karena *s* setiap percobaan berbeda.](fig/selang.png)

::: {.ilmuwan}
**Jejak ilmuwan · William S. Gosset, "Student", 1908**

Di awal abad ke-20, pabrik bir Guinness di Dublin mempekerjakan lulusan kimia dan matematika untuk mengendalikan mutu bahan bakunya: barli, hop, dan ragi. Salah satunya William Sealy Gosset. Masalahnya sangat praktis: setiap percobaan di ladang atau tempat pembuatan bir mahal dan lambat, sehingga Gosset sering hanya punya empat atau lima hasil. Statistika pada masa itu dibangun untuk data yang banyak, dan memperlakukan simpangan baku dari beberapa data seolah-olah ia simpangan baku sebenarnya. Gosset menyadari bahwa untuk sampel kecil cara ini terlalu optimistis: selang yang dihitung terlalu sempit, dan kesimpulan "berbeda nyata" terlalu sering salah.

Ia lalu menghitung sebaran yang tepat untuk perbandingan $(\bar{x} - \mu)/(s/\sqrt{N})$ bila *s* dihitung dari data yang sama, dan mengujinya dengan percobaan acak yang ia kerjakan dengan tangan. Hasilnya terbit pada 1908 di jurnal *Biometrika* dengan judul "The probable error of a mean". Gosset tidak memakai namanya sendiri, karena Guinness tidak mengizinkan karyawannya menerbitkan hasil kerja perusahaan atas nama mereka; ia menulis dengan nama samaran "Student". Ronald Fisher kemudian mengembangkan dan menyebarluaskan karya itu, dan sebaran itu sejak lama dikenal sebagai sebaran *t* Student.

*Pelajaran untuk kita:* Gosset tidak menerima metode yang tidak cocok dengan kenyataan pekerjaannya. Ia bertanya "apa yang sebenarnya saya ketahui dari lima angka ini?", dan pertanyaan jujur itu melahirkan alat yang sekarang dipakai setiap laboratorium analitik di dunia.
:::

### Merencanakan jumlah ulangan

Persamaan (2.16) dapat dibalik untuk menjawab pertanyaan perencanaan: berapa ulangan diperlukan supaya selang kepercayaannya tidak lebih lebar daripada ±*E*?

$$N = \left(\frac{z\,\sigma}{E}\right)^2 \qquad \text{(2.18)}$$

Bila hanya *s* yang diketahui, *t* bergantung pada *N* yang belum diketahui, sehingga perhitungannya dicoba-ulang: tebak *N*, cari *t*, hitung *N* lagi, sampai stabil.

::: {.contoh}
**Contoh 2.16 · Berapa ulangan yang diperlukan?**

Metode vitamin C laboratorium mempunyai σ = 0,40 mg/100 mL (dari ratusan data kendali mutu). Pelanggan meminta hasil dengan selang kepercayaan 95 % tidak lebih lebar daripada ±0,30 mg/100 mL. Berapa ulangan harus dikerjakan?

**Perkiraan.** Lebar selang menyusut menurut kebalikan akar jumlah ulangan. Untuk membagi dua lebarnya kita perlu kira-kira empat kali jumlah pengukuran.

**Penyelesaian.**
$$N = \left(\frac{1{,}96 \times 0{,}40}{0{,}30}\right)^2 = 6{,}8$$
Bulatkan ke atas: **7 ulangan**. Cek: $1{,}96 \times 0{,}40/\sqrt{7} = 0{,}30$.

**Memahami hasil.** Bila pelanggan meminta ±0,15 (dua kali lebih sempit), *N* menjadi empat kali lebih banyak, yaitu 28 ulangan. Biaya naik empat kali untuk ketelitian dua kali. Analis yang baik memberi tahu pelanggan pertukaran ini sebelum bekerja, dan mungkin menawarkan metode yang lebih presisi.
:::

::: {.otak}
**Otak-atik: σ diketahui atau tidak?**

Kembali ke data Contoh 2.13, tetapi kali ini anggap hanya tiga hasil pertama yang ada: 48,2; 47,6; 48,9. Reratanya 48,23 dan *s* = 0,65. Dengan *t* (ν = 2): selang 95 % = $48{,}23 \pm 4{,}303 \times 0{,}65/\sqrt{3} = 48{,}23 \pm 1{,}62$. Bila laboratorium sudah tahu σ = 0,40 dari pengalaman panjang, selangnya $48{,}23 \pm 1{,}96 \times 0{,}40/\sqrt{3} = 48{,}23 \pm 0{,}45$, hampir empat kali lebih sempit dengan data yang sama. Pengetahuan tentang presisi metode yang dikumpulkan dari waktu ke waktu (kartu kendali, subbab 3.12) bernilai sama dengan banyak sekali ulangan tambahan.
:::

::: {.inti}
**Inti**

Rerata memperkirakan μ; simpangan baku memperkirakan σ. Rerata lebih pasti daripada satu hasil dengan faktor $\sqrt{N}$. Selang kepercayaan $\bar{x} \pm ts/\sqrt{N}$ memakai *t* yang lebih besar daripada *z* untuk menebus ketidakpastian *s* dari sedikit data. "95 %" adalah sifat prosedurnya: 95 dari 100 selang yang dibuat dengan cara ini memuat nilai sebenarnya.
:::

::: {.kuis}
**Kuis cepat 2.8**

Empat penentuan klorida memberi $\bar{x}$ = 20,185 % dan *s* = 0,029 %. Hitung selang kepercayaan 95 %. Mengapa selangnya lebih lebar daripada $\bar{x} \pm 2s/\sqrt{N}$?
:::
