## 5.6 Larutan penyangga: cara kerja dan persamaan Henderson–Hasselbalch

Kembali ke gelas kedua di awal bab. Sebelum HCl masuk, ada 100 mmol ion asetat yang dapat menerima proton, dan sesudah 10 mmol HCl ditambahkan masih tersisa sekitar 90 mmol. Seandainya yang ditambahkan NaOH, asam asetatlah yang akan bereaksi dengan OH⁻. Karena kedua bentuk itu tersedia sekaligus, larutan mampu menahan perubahan pH akibat penambahan sedikit asam maupun basa. Larutan seperti ini disebut **larutan penyangga**.

### Mengapa campuran itu menahan pH

Untuk pasangan asam lemah HA dan basa konjugatnya A⁻, kedua reaksi penahan itu dapat ditulis berdampingan.

$$\begin{aligned}\mathrm{A^-+H^+}&\longrightarrow\mathrm{HA}\\\mathrm{HA+OH^-}&\longrightarrow\mathrm{A^-+H_2O}\end{aligned}$$

Jumlah HA dan A⁻ yang tersisa sesudah reaksi itulah yang menentukan pH akhir. Bila hampir semua A⁻ sudah habis, sedikit tambahan asam pun dapat menggeser pH cukup jauh; hal serupa terjadi bila basa ditambahkan ke larutan yang hanya menyisakan sedikit HA.

Untuk menghitung pH dari komposisi yang tersisa, kita menyusun ulang tetapan asam menjadi $[\mathrm H^+]=K_\mathrm a[\mathrm{HA}]/[\mathrm A^-]$, lalu mengambil logaritma negatif kedua ruas. Tanda minus membalik pecahan di dalam logaritma, sehingga bentuk basa muncul di pembilang.

$$K_\text{a} = \frac{[\text{H}^+][\text{A}^-]}{[\text{HA}]} \quad\Rightarrow\quad \text{pH} = \text{p}K_\text{a} + \log\frac{[\text{A}^-]}{[\text{HA}]} \qquad \text{(5.5)}$$

Inilah **persamaan Henderson–Hasselbalch**. Perbandingan di dalam logaritma tidak bersatuan karena kedua konsentrasi memakai satuan yang sama. Jika keduanya sama besar, log 1 = 0 sehingga pH = p*K*a; jika bentuk asam lebih banyak, logaritmanya negatif dan pH berada di bawah p*K*a.

Persamaan (5.5) memakai konsentrasi kesetimbangan dalam model ideal, padahal yang kita ketahui dari penimbangan biasanya konsentrasi formal. Setelah reaksi dengan asam atau basa kuat diperhitungkan, konsentrasi formal yang tersisa, *F*ₐ dan *F*ᵦ, dapat dipakai sebagai pendekatan.

$$\text{pH} \approx \text{p}K_\text{a} + \log\frac{F_\text{b}}{F_\text{a}}$$

Penggantian ini cukup teliti bila reaksi lanjutan dengan air hanya sedikit mengubah jumlah masing-masing komponen. Karena kedua komponen menempati volume yang sama, perbandingan konsentrasinya sama dengan perbandingan jumlah molnya. Pada gelas kedua, pH awal 4,756 + log(100/100) = 4,756, dan setelah penambahan HCl pH menjadi 4,756 + log(90/110) = 4,669. Perubahan kecil yang kita lihat di awal bab kini terjelaskan oleh perubahan perbandingan asetat terhadap asam asetat.

::: {.ilmuwan}
**Jejak ilmuwan · Henderson, Hasselbalch, dan keasaman darah**

Lawrence J. Henderson, ahli biokimia di Harvard, bertanya pada 1908 mengapa cairan tubuh dapat menampung asam hasil metabolisme tanpa berubah keasamannya. Dalam makalah "Concerning the relationship between the strength of acids and their capacity to preserve neutrality" di *American Journal of Physiology*, ia menyusun ulang hukum aksi massa menjadi $[\text{H}^+] = K_\text{a}[\text{asam}]/[\text{garam}]$ dan menunjukkan bahwa campuran asam lemah dan garamnya menahan keasaman paling baik ketika keduanya hampir sama banyak. Ia menerapkannya pada asam karbonat dan bikarbonat dalam darah.

Setahun kemudian Sørensen memperkenalkan skala pH (Bab 4). Karl Albert Hasselbalch, dokter dan peneliti di Kopenhagen, menulis ulang rumus Henderson dalam bahasa logaritma itu dan memakainya untuk menghitung pH darah dari kadar CO₂ bebas dan CO₂ terikat (bikarbonat) yang dapat diukur. Bentuk logaritma itulah yang kini kita kenal sebagai persamaan Henderson–Hasselbalch.

*Pelajaran untuk kita:* rumus yang sangat sederhana lahir dari pertanyaan biologis yang konkret, dan menjadi berguna karena ditulis dalam besaran yang dapat diukur. Henderson memberi hubungan kimianya; Hasselbalch memberi bentuk yang dapat dipakai di klinik. Keduanya tidak menemukan kimia baru, tetapi melihat kegunaan baru dari hukum aksi massa.
:::

::: {.contoh}
**Contoh 5.9 · Penyangga asetat menahan asam**

(a) Hitung pH larutan yang mengandung asam asetat 0,100 M dan natrium asetat 0,080 M. (b) Ke dalam 100,0 mL penyangga itu ditambahkan 1,00 mL HCl 1,00 M. Hitung pH baru. (c) Bandingkan dengan menambahkan 1,00 mL HCl 1,00 M ke 100,0 mL air. p*K*a = 4,756.

**Perkiraan.** Perbandingan basa/asam sedikit di bawah 1, jadi pH sedikit di bawah 4,76. HCl 1 mmol akan mengubah 1 mmol asetat menjadi asam asetat, sehingga perbandingannya berubah sekitar 20 % dan pH turun sekitar 0,1.

**Penyelesaian.** (a) Basa dalam penyangga ini ialah ion asetat dari natrium asetat, sehingga konsentrasinya menjadi pembilang, sedangkan konsentrasi asam asetat menjadi penyebut: $\text{pH} = 4{,}756 + \log(0{,}080/0{,}100) = 4{,}756 - 0{,}097 = 4{,}66$.

(b) Dalam 100,0 mL larutan terdapat (0,100 mmol/mL)(100,0 mL) = 10,0 mmol asam asetat dan, dengan cara yang sama, 8,0 mmol asetat. Setiap mmol HCl mengubah satu mmol asetat menjadi satu mmol asam asetat, sehingga setelah 1,00 mmol HCl masuk, asetat tinggal 8,0 − 1,0 = 7,0 mmol dan asam asetat menjadi 10,0 + 1,0 = 11,0 mmol. Karena keduanya menempati 101,0 mL larutan yang sama, faktor volume saling menghapus.

$$\text{pH} = 4{,}756 + \log\frac{7{,}0}{11{,}0} = 4{,}56$$

pH turun 0,10 satuan.

(c) Dalam air murni tidak ada ion asetat yang dapat menerima proton dari HCl, sehingga [H⁺] = 1,00 mmol/101,0 mL = 9,9 × 10⁻³ M. Nilai ini memberi pH 2,00: pH turun 5 satuan, dari 7 ke 2.

**Memahami hasil.** Asam yang sama menurunkan pH air sebesar 5 satuan, tetapi pH penyangga hanya 0,1 satuan. Dalam penyangga, hampir semua proton yang ditambahkan diterima ion asetat membentuk HOAc, dan hanya sebagian kecil HOAc itu yang terurai kembali. Akibatnya, pada bagian (b) [H⁺] bebas hanya 2,8 × 10⁻⁵ M, padahal asam yang ditambahkan cukup untuk membuat [H⁺] = 10⁻² M dalam air.
:::

### Kapan Henderson–Hasselbalch gagal

Persamaan Henderson–Hasselbalch bekerja sangat baik untuk penyangga yang **pekat** dengan pH **di tengah** (antara sekitar 3 dan 11). Ia gagal bila [H⁺] atau [OH⁻] tidak lagi kecil dibandingkan dengan *F*ₐ dan *F*ᵦ, yaitu pada penyangga yang sangat encer, pada pasangan dengan p*K*a rendah (sekitar 3 atau kurang), dan pada pasangan dengan p*K*a tinggi (sekitar 11 atau lebih). Dalam kasus itu, konsentrasi kesetimbangan harus dihitung dari neraca. Untuk penyangga HA + NaA, neraca massa dan muatan memberi rumus tepat (tanpa pendekatan selain mengabaikan aktivitas):

$$[\text{HA}] = F_\text{a} - [\text{H}^+] + [\text{OH}^-] \qquad [\text{A}^-] = F_\text{b} + [\text{H}^+] - [\text{OH}^-] \qquad \text{(5.6)}$$

Artinya, setiap H⁺ yang dilepaskan HA mengurangi HA dan menambah A⁻ dengan jumlah yang sama, sedangkan setiap OH⁻ yang terbentuk dari A⁻ bekerja ke arah sebaliknya. Pada larutan asam, [OH⁻] dapat diabaikan.

::: {.contoh}
**Contoh 5.10 · Menguji Henderson–Hasselbalch pada penyangga fluorida**

Hitung pH campuran HF dan NaF yang masing-masing (a) 0,10 M; (b) 0,010 M; (c) 0,0010 M, dengan Henderson–Hasselbalch dan dengan persamaan (5.6). p*K*a HF = 3,17.

**Perkiraan.** Henderson–Hasselbalch memberi pH 3,17 untuk ketiganya, dengan [H⁺] ≈ 7 × 10⁻⁴ M. Pada (a), angka ini kecil dibandingkan dengan 0,10 M, tetapi pada (c) hampir sama besar dengan 0,0010 M, jadi pendekatan itu kita harapkan gagal pada (c).

**Penyelesaian.** Dengan (5.6) dan [OH⁻] diabaikan:

$$K_\text{a} = \frac{[\text{H}^+](F_\text{b} + [\text{H}^+])}{F_\text{a} - [\text{H}^+]}$$

Kita kerjakan bagian (c) lebih dahulu karena di situ pengaruh pengenceran paling besar. Dengan menulis $h=[\mathrm H^+]$, mengalikan kedua ruas dengan penyebut, dan mengumpulkan suku yang mengandung *h*, kita memperoleh

$$h^2+(F_\mathrm b+K_\mathrm a)h-K_\mathrm a F_\mathrm a=0.$$

Dengan *F*ₐ = *F*ᵦ = 0,0010 M dan *K*a = 6,76 × 10⁻⁴, akar positifnya memberi *h* = 3,36 × 10⁻⁴ M atau pH 3,47 (akar lainnya negatif dan tidak bermakna). Untuk (a) dan (b), cara yang sama menghasilkan pH 3,18 dan 3,22, sedangkan pendekatan dengan perbandingan formal tetap memberi 3,17 untuk ketiganya.

**Memahami hasil.** Pada (a) galatnya hanya 0,01 satuan pH dan dapat diabaikan, tetapi pada (c) galatnya 0,3 satuan: [H⁺] sebenarnya hanya setengah dari ramalan Henderson–Hasselbalch. Sebabnya, HF dengan p*K*a 3,17 cukup kuat sehingga dari 1,0 mM HF sebanyak 0,34 mM terurai; penguraian ini mengurangi HF dan menambah F⁻ secara berarti, sehingga perbandingan yang sebenarnya tidak lagi 1:1. Aturan praktisnya: hitung [H⁺] dengan Henderson–Hasselbalch, lalu bandingkan dengan *F*ₐ dan *F*ᵦ; bila [H⁺] lebih dari sekitar 5 % dari yang lebih kecil, pakai persamaan (5.6).
:::

### Mengencerkan penyangga

Perbandingan *F*ᵦ/*F*ₐ tidak berubah bila larutan diencerkan, sehingga menurut Henderson–Hasselbalch pH-nya tetap. Perhitungan tepat untuk penyangga asetat yang masing-masing 0,10 M memberi pH 4,756; setelah diencerkan sepuluh kali, 4,758; seratus kali, 4,771; dan seribu kali (10⁻⁴ M), 4,87. Jadi pH hampir tidak berubah sampai penyangga sangat encer. Yang berubah adalah **kemampuannya** menahan asam, yang dibahas di subbab berikut.

### Penyangga nyata dan aktivitas

Ada satu kehalusan yang perlu dicatat. pH meter mengukur aktivitas H⁺, sedangkan penyangga yang cukup pekat mempunyai kekuatan ion yang besar (subbab 4.12), sehingga pH terukur dapat berbeda beberapa persepuluh dari hasil Henderson–Hasselbalch dengan konsentrasi. Contoh paling terkenal adalah penyangga fosfat baku untuk kalibrasi pH meter, yaitu campuran KH₂PO₄ dan Na₂HPO₄ masing-masing 0,025 mol/kg. Karena perbandingannya 1:1, hitungan sederhana memberi pH = p*K*a₂ = 7,20, padahal pH sebenarnya pada 25 °C adalah 6,865. Selisih 0,33 satuan itu hampir seluruhnya berasal dari koefisien aktivitas HPO₄²⁻ (bermuatan 2) yang jauh lebih kecil daripada H₂PO₄⁻. Karena itu, resep penyangga yang dihitung di atas kertas **selalu** diakhiri dengan langkah praktis: ukur pH dengan pH meter yang sudah dikalibrasi, lalu sesuaikan dengan sedikit asam atau basa kuat.

::: {.kuis}
**Kuis cepat 5.6**

Penyangga dibuat dengan mencampur 50,0 mL NH₃ 0,20 M dan 50,0 mL NH₄Cl 0,30 M. (a) Hitung pH-nya (p*K*a NH₄⁺ = 9,244). (b) Hitung pH setelah ditambah 1,0 mL NaOH 1,0 M.
:::

## 5.7 Kapasitas penyangga; membuat penyangga

### Kapasitas penyangga

Ambil satu liter penyangga yang mengandung 1 mmol asam asetat dan 1 mmol asetat. Satu mmol HCl sudah cukup untuk menghabiskan hampir seluruh asetatnya. Pada satu liter larutan yang mengandung 100 mmol masing-masing komponen, tambahan yang sama hanya memakai sekitar 1 % asetat. Kedua larutan berawal pada pH yang hampir sama; yang membedakannya ialah jumlah asam yang dapat diterima sebelum pH bergeser cukup jauh.

Untuk membandingkan keduanya, kita ukur banyaknya basa kuat per liter yang diperlukan untuk menaikkan pH sedikit, lalu membaginya dengan kenaikan pH itu. Dalam batas perubahan yang sangat kecil, hasil bagi ini disebut **kapasitas penyangga** β, dengan satuan mol L⁻¹ per satuan pH. Bila yang ditambahkan asam kuat, pH turun, sehingga diperlukan tanda minus agar β tetap positif.

$$\beta = \frac{dc_\text{b}}{d\,\text{pH}} = -\frac{dc_\text{a}}{d\,\text{pH}}$$

Untuk penyangga asam lemah monoprotik dengan konsentrasi total *C* = *F*ₐ + *F*ᵦ, turunannya (didapat dengan mendiferensialkan neraca muatan) adalah

$$\beta = 2{,}303\left(\frac{K_\text{w}}{[\text{H}^+]} + [\text{H}^+] + \frac{CK_\text{a}[\text{H}^+]}{(K_\text{a} + [\text{H}^+])^2}\right) \qquad \text{(5.7)}$$

Ketiga suku itu mempunyai arti yang jelas. Suku pertama dan kedua adalah sumbangan OH⁻ dan H⁺ sendiri: larutan yang sangat basa atau sangat asam juga "menyangga", karena sedikit asam yang ditambahkan ke larutan pH 1 tidak banyak mengubah [H⁺] yang sudah besar. Suku ketiga adalah sumbangan pasangan HA/A⁻, yang mencapai **maksimum tepat pada pH = p*K*a**, dengan nilai $2{,}303C/4 = 0{,}576C$.

::: {.contoh}
**Contoh 5.11 · Kapasitas penyangga asetat pada berbagai pH**

Hitung β untuk penyangga asetat dengan konsentrasi total 0,10 M pada pH 3,76; 4,26; 4,756; 5,26; 5,76; dan 6,76. Berapa mmol HCl, kira-kira, yang menurunkan pH satu liter penyangga pada pH 4,756 sebesar 0,10 satuan?

**Perkiraan.** Nilai maksimumnya 0,576 × 0,10 ≈ 0,058 M per satuan pH. Satu satuan pH dari p*K*a, perbandingan basa/asam menjadi 10:1 atau 1:10 dan kapasitasnya tinggal sekitar sepertiga.

**Penyelesaian.** Pada pH 4,756, [H⁺] sama dengan nilai numerik *K*a, sehingga dalam suku ketiga persamaan (5.7) pembilangnya *C* kali kuadrat *K*a dan penyebutnya empat kali kuadrat *K*a. Yang tersisa adalah *C*/4, dan setelah dikalikan 2,303 hasilnya 0,0576 mol L⁻¹ per satuan pH. Kedua suku air hanya menambah sekitar 0,000040 mol L⁻¹ per satuan pH. Untuk pH lain, [H⁺] yang sesuai dimasukkan ke persamaan yang sama, menghasilkan tabel berikut.

| pH | 3,76 | 4,26 | 4,756 | 5,26 | 5,76 | 6,76 |
|---|---|---|---|---|---|---|
| β (M per satuan pH) | 0,0196 | 0,0424 | 0,0576 | 0,0418 | 0,0189 | 0,0022 |

Pada pH 4,756, perubahan 0,10 satuan memerlukan sekitar β × 0,10 = 5,8 mmol HCl per liter. Perhitungan tepat dengan perbandingan mol (seperti Contoh 5.9) memberi 5,7 mmol.

**Memahami hasil.** Kapasitas turun cepat ketika pH menjauh dari p*K*a: satu satuan dari p*K*a, β tinggal sepertiga, dan dua satuan dari p*K*a tinggal 4 %. Inilah asal aturan praktis "**penyangga efektif dalam rentang p*K*a ± 1**". Aturan itu bukan batas tajam, tetapi di luar rentang itu sebagian besar kapasitas sudah hilang. Jadi, untuk memilih penyangga, carilah asam lemah yang p*K*a-nya sedekat mungkin dengan pH yang diinginkan; untuk menaikkan kapasitas, naikkan konsentrasi totalnya.
:::

![Gambar 5.3 Kapasitas penyangga β terhadap pH. Kiri: asetat 0,10 M dengan tiga suku persamaan (5.7); suku pasangan HA/A⁻ memuncak 0,058 M di pH = p*K*a, sedangkan suku H⁺ dan OH⁻ menguasai di ujung-ujung skala. Kanan: fosfat 0,10 M (puncak di setiap p*K*, lembah di pH 4,7 dan 9,8 tempat spesies amfoter murni) dan penyangga universal Britton–Robinson (Contoh 5.12), yang lebih rendah tetapi merata.](fig/kapasitas.png)

::: {.otak}
**Otak-atik: mengencerkan penyangga sampai habis**

Ambil penyangga asetat dengan kadar awal masing-masing komponen *c*. Pada *c* = 0,10 M, kapasitasnya sekitar 0,115 mol L⁻¹ per satuan pH. Setelah pengenceran sepuluh kali, pH hanya berubah dari 4,756 menjadi 4,758, tetapi kapasitasnya turun menjadi 0,0116 mol L⁻¹ per satuan pH. Artinya, untuk volume yang sama, sampel encer sudah bergeser pH-nya oleh kira-kira sepersepuluh jumlah asam.

Pada *c* = 0,0010 M dan 0,00010 M, nilai β berturut-turut 0,00119 dan 0,000144 mol L⁻¹ per satuan pH. Pada pengenceran terakhir, satu liter hanya mengandung 0,10 mmol asetat dari garam yang ditambahkan, jumlah yang habis oleh setetes asam encer. Karena itu, saat membaca label penyangga, perhatikan kadar totalnya, bukan hanya pH-nya.
:::

### Penyangga campuran: lebar, tetapi tidak setinggi

Satu pasangan asam–basa hanya menyangga dengan baik di sekitar p*K*a ± 1. Untuk percobaan yang harus menjelajahi rentang pH lebar dengan satu macam larutan, misalnya mengukur laju reaksi atau sifat zat pada pH 3 sampai 11, dipakai **penyangga universal**, yaitu campuran beberapa asam lemah yang p*K*a-nya tersebar, yang pH-nya kemudian diatur dengan NaOH. Karena setiap pasangan memberi sumbangan sendiri pada β, kapasitas campuran adalah jumlah suku ketiga persamaan (5.7) untuk semua pasangan, ditambah suku H⁺ dan OH⁻. Untuk asam poliprotik yang p*K*-nya berjarak lebih dari sekitar 2 satuan, setiap tahap boleh dihitung sebagai pasangan monoprotik tersendiri.

::: {.contoh}
**Contoh 5.12 · Penyangga universal asetat–fosfat–borat**

Penyangga Britton–Robinson dibuat dari asam asetat, asam fosfat, dan asam borat, masing-masing 0,040 M, lalu pH-nya diatur dengan NaOH. (a) Hitung β pada pH 3, 4, 5, 6, 7, 8, 9, 10, dan 11. (b) Bandingkan dengan penyangga asetat yang konsentrasi totalnya sama, 0,12 M. (p*K*a: asetat 4,756; fosfat 2,148; 7,199; 12,35; borat 9,24.)

**Perkiraan.** Setiap pasangan 0,040 M memberi paling banyak 0,576 × 0,040 = 0,023 M di p*K*a-nya. Karena ada lima p*K*a yang tersebar dari 2,1 sampai 12,4, β mestinya sekitar 0,01–0,02 hampir di seluruh rentang, dengan lembah di antara p*K*a yang berjauhan (antara 4,76 dan 7,20). Sebaliknya, asetat 0,12 M memberi puncak 0,069 di pH 4,76, tetapi hampir nol di pH 7–10.

**Penyelesaian.** Anggap kadar yang disebutkan berlaku pada volume akhir. Sumbangan asetat dan borat dihitung dengan suku pasangan asam–basa pada persamaan (5.7). Karena fosfat dapat melepaskan tiga proton, sumbangannya dihitung dari seluruh bentuk fosfat melalui persamaan (5.11) yang akan diturunkan di subbab 5.10. Suku [H⁺] dan [OH⁻] hanya dihitung sekali, karena ketiga pasangan berada dalam larutan yang sama.

Pada pH 7, misalnya, fosfat menyumbang sekitar 0,0219 mol L⁻¹ per satuan pH, dan tambahan dari asetat, borat, dan air menjadikannya sekitar 0,0229. Semua nilai β dalam tabel dinyatakan dalam mol L⁻¹ per satuan pH.

| pH | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|
| β campuran (M) | 0,0138 | 0,0132 | 0,0220 | 0,0099 | 0,0229 | 0,0157 | 0,0228 | 0,0124 | 0,0076 |
| β asetat 0,12 M (M) | 0,0070 | 0,0353 | 0,0639 | 0,0141 | 0,0016 | 0,000 16 | 0,000 04 | 0,000 23 | 0,0023 |

**Memahami hasil.** Pilihan penyangga bergantung pada rentang pH yang ingin diteliti. Jika percobaan hanya dilakukan pada pH 4–5, penyangga asetat 0,12 M memberi kapasitas lebih besar; pada pH 5, misalnya, kapasitasnya 0,0639 M, sedangkan kapasitas campuran hanya 0,0220 M, karena dalam campuran hanya sepertiga konsentrasi total yang berasal dari pasangan asetat.

Keadaannya berbalik ke arah pH yang lebih tinggi. Pada pH 7, kapasitas campuran sudah sekitar 14 kali kapasitas penyangga asetat, dan pada pH 9 perbandingannya mencapai sekitar 570 kali. Ketika asetat hampir seluruhnya sudah berada dalam bentuk basa, pasangan fosfat dan kemudian borat masih dapat menahan perubahan pH.

Di antara nilai pH yang diuji, kapasitas campuran relatif rendah pada pH 6 dan paling rendah pada pH 11. Kapasitas di sekitar pH 6 dapat diperbesar dengan komponen tambahan seperti sitrat (p*K*₃ sekitar 6,4). Namun, fosfat dan sitrat juga dapat mengikat ion logam, sehingga setelah pH yang sesuai ditemukan, kita tetap perlu memilih pasangan penyangga yang paling sedikit mengganggu reaksi yang diteliti.
:::

### Membuat penyangga

Merancang penyangga adalah soal empat keputusan berurutan:

1. **Pilih pasangan** dengan p*K*a dalam ± 1 dari pH sasaran, sebaiknya ± 0,5. Pertimbangkan juga apakah pasangan itu bereaksi dengan analit atau mengganggu pengukuran (fosfat mengendapkan Ca²⁺; sitrat dan tartrat mengompleks logam; Tris bereaksi dengan aldehida).
2. **Pilih konsentrasi total** dari kapasitas yang diperlukan.
3. **Hitung perbandingan** dari Henderson–Hasselbalch (dengan aktivitas bila perlu ketelitian tinggi).
4. **Periksa pH akhir.** Larutkan bahan dalam volume yang sedikit lebih kecil daripada volume sasaran. Sesuaikan pH dengan asam atau basa, lalu tambahkan air sampai tanda batas. Homogenkan dan ukur lagi dengan pH meter terkalibrasi pada suhu pemakaian.

Ada dua cara mendapatkan perbandingan itu. Cara pertama mencampur asam dan garamnya dalam perbandingan yang dihitung. Cara kedua melarutkan satu bentuk saja, lalu **menitrasinya** dengan asam atau basa kuat sampai pH sasaran; cara ini lebih disukai di laboratorium biokimia karena penyesuaian akhirnya dapat dilakukan langsung sambil membaca pH meter.

::: {.contoh}
**Contoh 5.13 · Dua resep penyangga**

(a) Buat 500,0 mL penyangga fosfat pH 7,00 dengan konsentrasi fosfat total 0,100 M dari Na₂HPO₄ (*M* = 141,96) dan NaH₂PO₄·H₂O (*M* = 137,99). (b) Buat 1,000 L penyangga Tris 0,050 M pH 8,00 dari Tris basa (*M* = 121,14) dan HCl 1,00 M. Abaikan aktivitas. p*K*a₂ H₃PO₄ = 7,199; p*K*a Tris-H⁺ = 8,07.

**Perkiraan.** (a) pH 7,00 sedikit di bawah p*K*a₂, jadi bentuk asam (H₂PO₄⁻) sedikit lebih banyak daripada bentuk basa, dengan fosfat total 0,050 mol. (b) pH 8,00 sedikit di bawah p*K*a, jadi sedikit lebih dari setengah Tris harus diprotonasi, sekitar 27 mmol HCl.

**Penyelesaian.** (a) pH sasaran menentukan perbandingan kedua bentuk fosfat. Dari persamaan Henderson–Hasselbalch, $[\text{HPO}_4^{2-}]/[\text{H}_2\text{PO}_4^-] = 10^{7{,}00 - 7{,}199} = 0{,}632$, artinya setiap satu bagian H₂PO₄⁻ memerlukan 0,632 bagian HPO₄²⁻. Fraksi HPO₄²⁻ dalam fosfat total ialah 0,632/1,632 = 0,387.

Larutan 500,0 mL dengan fosfat total 0,100 M memerlukan 0,0500 mol fosfat. Dengan fraksi sebelum pembulatan, kita memperoleh 0,01937 mol HPO₄²⁻ dan sisanya 0,03063 mol H₂PO₄⁻. Karena setiap mol garam menyediakan satu mol fosfat, jumlah itu dikalikan dengan massa molar masing-masing garam dan setara dengan 2,750 g Na₂HPO₄ dan 4,227 g NaH₂PO₄·H₂O. Larutkan dalam sekitar 450 mL air, ukur pH, sesuaikan, lalu encerkan sampai 500,0 mL.

(b) Kali ini kita mulai dari satu bahan saja, yaitu 0,050 mol Tris basa (6,057 g), lalu sebagian Tris diubah menjadi Tris-H⁺ dengan HCl. Pada pH yang diminta, perbandingan [Tris]/[Tris-H⁺] = 10^(8,00 − 8,07) = 0,851, sehingga fraksi bentuk terprotonasi dalam campuran ialah 1/1,851 = 0,540. Karena setiap mol Tris-H⁺ memerlukan satu mol HCl, kita memerlukan 0,540 × 0,050 = 0,0270 mol HCl atau 27,0 mL HCl 1,00 M. Larutkan Tris dalam sekitar 900 mL air, tambahkan HCl sambil memantau pH sampai 8,00, lalu encerkan sampai 1,000 L.

**Memahami hasil.** Pada resep fosfat, massa kedua garam menentukan fosfat total sekaligus perbandingan awalnya, tetapi ion Na⁺ dan muatan HPO₄²⁻ ikut menaikkan kekuatan ion, sehingga pH terukur dapat berbeda dari 7,00 dan perlu disesuaikan. Pada resep Tris, setiap mol HCl yang mengubah satu mol Tris menjadi Tris-H⁺ sekaligus menambahkan satu mol Cl⁻, sehingga perlu diperiksa apakah klorida mengganggu analisis yang akan dilakukan.

Suhu juga penting. Di sekitar suhu kamar, p*K*a Tris-H⁺ turun sekitar 0,028 per kenaikan 1 °C. Karena perbandingan kedua bentuk tidak berubah, memindahkan penyangga dari 25 °C ke 37 °C menggeser pH dari 8,00 menjadi sekitar 8,00 − 0,028 × 12 = 7,66. Itulah sebabnya pH perlu diperiksa pada suhu ketika larutan akan dipakai.
:::

::: {.kuis}
**Kuis cepat 5.7**

(a) Penyangga mana yang paling cocok untuk pH 9,5: asetat, fosfat (H₂PO₄⁻/HPO₄²⁻), atau amonia? (b) Hitung β penyangga yang kamu pilih bila konsentrasi totalnya 0,20 M dan pH-nya 9,5.
:::
