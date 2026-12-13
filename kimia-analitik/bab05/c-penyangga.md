## 5.6 Larutan penyangga: cara kerja dan persamaan Henderson–Hasselbalch

**Larutan penyangga** adalah larutan yang pH-nya hampir tidak berubah bila sedikit asam atau basa ditambahkan, atau bila larutan diencerkan. Penyangga dibuat dari asam lemah dan basa konjugatnya dalam jumlah sebanding: asam asetat dan natrium asetat, NH₄Cl dan NH₃, NaH₂PO₄ dan Na₂HPO₄.

### Mengapa campuran itu menahan pH

Bayangkan dua "tangki" dalam larutan: tangki asam HA yang siap menyerahkan proton dan tangki basa A⁻ yang siap menerimanya. Bila asam kuat masuk, H⁺ ditangkap A⁻ menjadi HA; bila basa kuat masuk, OH⁻ mengambil proton dari HA menjadi A⁻ dan air. Asam atau basa kuat "ditukar" dengan asam atau basa lemah, dan yang berubah hanyalah **perbandingan** isi kedua tangki. Selama kedua tangki masih cukup terisi, perbandingannya hanya bergeser sedikit, dan pH bergantung pada perbandingan itu, bukan pada jumlah asam yang ditambahkan.

Untuk melihat ketergantungan itu, tulis ungkapan *K*a dan ambil logaritmanya:

$$K_\text{a} = \frac{[\text{H}^+][\text{A}^-]}{[\text{HA}]} \quad\Rightarrow\quad \text{pH} = \text{p}K_\text{a} + \log\frac{[\text{A}^-]}{[\text{HA}]} \qquad \text{(5.5)}$$

Ini adalah **persamaan Henderson–Hasselbalch**. Persamaan ini tidak lebih dari ungkapan *K*a yang ditulis ulang, jadi selalu benar bila [A⁻] dan [HA] adalah konsentrasi kesetimbangan. Pendekatannya terletak pada langkah berikutnya: kita mengganti konsentrasi kesetimbangan dengan **konsentrasi yang dimasukkan**, *F*ₐ (asam) dan *F*ᵦ (garam):

$$\text{pH} \approx \text{p}K_\text{a} + \log\frac{F_\text{b}}{F_\text{a}}$$

Penggantian itu sah selama penguraian asam dan protonasi basa mengubah *F*ₐ dan *F*ᵦ hanya sedikit, yaitu bila [H⁺] dan [OH⁻] jauh lebih kecil daripada *F*ₐ dan *F*ᵦ. Dua akibat langsung dapat dibaca dari persamaan itu. Bila *F*ᵦ = *F*ₐ, pH = p*K*a. Setiap kali perbandingan dikalikan sepuluh, pH naik satu satuan.

::: {.ilmuwan}
**Jejak ilmuwan · Henderson, Hasselbalch, dan keasaman darah**

Lawrence J. Henderson, ahli biokimia di Harvard, bertanya pada 1908 mengapa cairan tubuh dapat menampung asam hasil metabolisme tanpa berubah keasamannya. Dalam makalah "Concerning the relationship between the strength of acids and their capacity to preserve neutrality" di *American Journal of Physiology*, ia menyusun ulang hukum aksi massa menjadi $[\text{H}^+] = K_\text{a}[\text{asam}]/[\text{garam}]$ dan menunjukkan bahwa campuran asam lemah dan garamnya menahan keasaman paling baik ketika keduanya hampir sama banyak. Ia menerapkannya pada asam karbonat dan bikarbonat dalam darah.

Setahun kemudian Sørensen memperkenalkan skala pH (Bab 4). Karl Albert Hasselbalch, dokter dan peneliti di Kopenhagen, menulis ulang rumus Henderson dalam bahasa logaritma itu dan memakainya untuk menghitung pH darah dari kadar CO₂ bebas dan CO₂ terikat (bikarbonat) yang dapat diukur. Bentuk logaritma itulah yang kini kita kenal sebagai persamaan Henderson–Hasselbalch.

*Pelajaran untuk kita:* rumus yang sangat sederhana lahir dari pertanyaan biologis yang konkret, dan menjadi berguna karena ditulis dalam besaran yang dapat diukur. Henderson memberi hubungan kimianya; Hasselbalch memberi bentuk yang dapat dipakai di klinik. Keduanya tidak menemukan kimia baru, tetapi melihat kegunaan baru dari hukum aksi massa.
:::

::: {.contoh}
**Contoh 5.9 · Penyangga asetat menahan asam**

(a) Hitung pH larutan yang mengandung asam asetat 0,100 M dan natrium asetat 0,080 M. (b) Ke dalam 100,0 mL penyangga itu ditambahkan 1,00 mL HCl 1,00 M. Hitung pH baru. (c) Bandingkan dengan menambahkan 1,00 mL HCl 1,00 M ke 100,0 mL air. p*K*a = 4,756.

**Perkiraan.** Perbandingan basa/asam sedikit di bawah 1, jadi pH sedikit di bawah 4,76. HCl 1 mmol akan mengubah 1 mmol asetat menjadi asam asetat; perbandingan berubah sekitar 20 %, pH turun sekitar 0,1.

**Penyelesaian.** (a) $\text{pH} = 4{,}756 + \log(0{,}080/0{,}100) = 4{,}756 - 0{,}097 = 4{,}66$.

(b) Bekerja dengan **mol**, bukan konsentrasi, karena volume berubah (dan perbandingan mol sama dengan perbandingan konsentrasi). Mula-mula: HOAc 10,0 mmol, OAc⁻ 8,0 mmol. HCl 1,00 mmol bereaksi sempurna dengan OAc⁻ (asam kuat dengan basa yang jauh lebih kuat daripada Cl⁻). Sesudahnya: HOAc 11,0 mmol, OAc⁻ 7,0 mmol.

$$\text{pH} = 4{,}756 + \log\frac{7{,}0}{11{,}0} = 4{,}56$$

pH turun 0,10 satuan.

(c) Dalam air: [H⁺] = 1,00 mmol/101,0 mL = 9,9 × 10⁻³ M, pH 2,00. pH turun 5 satuan, dari 7 ke 2.

**Memahami hasil.** Asam yang sama menurunkan pH air sebesar 5 satuan dan pH penyangga hanya 0,1 satuan. Penyangga tidak "menghilangkan" asam; ia menukar H⁺ yang bebas dengan HOAc yang hampir tidak terurai. Pada titik (b), [H⁺] bebas hanya 2,8 × 10⁻⁵ M, padahal kita telah menambahkan asam yang cukup untuk membuat [H⁺] = 10⁻² M.
:::

### Kapan Henderson–Hasselbalch gagal

Persamaan itu bekerja dengan sangat baik untuk penyangga yang **pekat** dan pH-nya **di tengah** (antara sekitar 3 dan 11). Ia gagal bila [H⁺] atau [OH⁻] tidak lagi kecil dibanding *F*ₐ dan *F*ᵦ, yaitu untuk penyangga yang sangat encer, atau untuk asam dengan p*K*a rendah (sekitar 3 atau kurang) dan basa dengan p*K*a tinggi (sekitar 11 atau lebih). Dalam kasus itu, konsentrasi kesetimbangan harus dihitung dari neraca. Untuk penyangga HA + NaA, neraca massa dan muatan memberi rumus tepat (tanpa pendekatan selain mengabaikan aktivitas):

$$[\text{HA}] = F_\text{a} - [\text{H}^+] + [\text{OH}^-] \qquad [\text{A}^-] = F_\text{b} + [\text{H}^+] - [\text{OH}^-] \qquad \text{(5.6)}$$

Pada larutan asam, [OH⁻] dapat diabaikan, sehingga penguraian asam memindahkan [H⁺] dari kolom HA ke kolom A⁻.

::: {.contoh}
**Contoh 5.10 · Menguji Henderson–Hasselbalch pada penyangga fluorida**

Hitung pH campuran HF dan NaF yang masing-masing (a) 0,10 M; (b) 0,010 M; (c) 0,0010 M, dengan Henderson–Hasselbalch dan dengan persamaan (5.6). p*K*a HF = 3,17.

**Perkiraan.** Henderson–Hasselbalch memberi 3,17 untuk ketiganya, dengan [H⁺] ≈ 7 × 10⁻⁴ M. Bandingkan dengan *F*: untuk (a) [H⁺] kecil dibanding 0,10; untuk (c) [H⁺] hampir sama besar dengan 0,0010. Kita harapkan (c) gagal.

**Penyelesaian.** Dengan (5.6) dan [OH⁻] diabaikan:

$$K_\text{a} = \frac{[\text{H}^+](F_\text{b} + [\text{H}^+])}{F_\text{a} - [\text{H}^+]}$$

yang diselesaikan sebagai persamaan kuadrat dalam [H⁺]. Hasilnya: (a) pH 3,18; (b) pH 3,22; (c) pH 3,47. Henderson–Hasselbalch memberi 3,17 untuk ketiganya.

**Memahami hasil.** Untuk (a) galat 0,01 satuan pH, dapat diabaikan. Untuk (c) galatnya 0,3 satuan: [H⁺] yang sebenarnya hanya setengah dari ramalan HH. Sebabnya, HF dengan p*K*a 3,17 cukup kuat untuk terurai cukup banyak, sehingga dari 1,0 mM HF, 0,34 mM terurai, mengurangi HF dan menambah F⁻. Aturan praktis: hitung [H⁺] dari HH, lalu bandingkan dengan *F*ₐ dan *F*ᵦ. Bila lebih dari sekitar 5 % dari yang lebih kecil, pakai persamaan (5.6).
:::

### Mengencerkan penyangga

Perbandingan *F*ᵦ/*F*ₐ tidak berubah bila larutan diencerkan, jadi menurut Henderson–Hasselbalch pH tetap. Perhitungan tepat untuk penyangga asetat yang masing-masing 0,10 M memberi pH 4,756; setelah diencerkan sepuluh kali, 4,758; seratus kali, 4,771; seribu kali (10⁻⁴ M), 4,87. pH hampir tidak berubah sampai penyangga sangat encer. Yang berubah adalah sesuatu yang lain: **kemampuannya** menahan asam, yang dibahas di subbab berikut.

### Penyangga nyata dan aktivitas

Satu kehalusan perlu dicatat. pH meter mengukur aktivitas H⁺, dan penyangga yang cukup pekat mempunyai kekuatan ion yang besar (subbab 4.12). Akibatnya pH terukur dapat berbeda beberapa persepuluh dari hasil Henderson–Hasselbalch dengan konsentrasi. Contoh paling terkenal adalah penyangga fosfat baku untuk kalibrasi pH meter, campuran KH₂PO₄ dan Na₂HPO₄ masing-masing 0,025 mol/kg. Perbandingannya 1:1, sehingga hitungan sederhana memberi pH = p*K*a₂ = 7,20; pH yang sebenarnya pada 25 °C adalah 6,865. Selisih 0,33 satuan itu hampir seluruhnya berasal dari koefisien aktivitas HPO₄²⁻ (bermuatan 2) yang jauh lebih kecil daripada H₂PO₄⁻. Karena itu, resep penyangga yang dihitung di atas kertas **selalu** diakhiri dengan langkah praktis: ukur pH dengan pH meter yang sudah dikalibrasi, lalu sesuaikan dengan sedikit asam atau basa kuat.

::: {.kuis}
**Kuis cepat 5.6**

Penyangga dibuat dengan mencampur 50,0 mL NH₃ 0,20 M dan 50,0 mL NH₄Cl 0,30 M. (a) Hitung pH-nya (p*K*a NH₄⁺ = 9,244). (b) Hitung pH setelah ditambah 1,0 mL NaOH 1,0 M.
:::

## 5.7 Kapasitas penyangga; membuat penyangga

### Kapasitas penyangga

Penyangga asetat 0,10 M dan 0,0010 M mempunyai pH hampir sama, tetapi jelas tidak sama kuat: 1 mmol HCl akan menghabiskan seluruh basa pada penyangga yang encer. Ukuran kekuatan itu adalah **kapasitas penyangga** β, yang didefinisikan oleh Donald Van Slyke (1922) sebagai jumlah mol basa kuat per liter yang diperlukan untuk menaikkan pH sebesar satu satuan (dalam batas perubahan kecil):

$$\beta = \frac{dc_\text{b}}{d\,\text{pH}} = -\frac{dc_\text{a}}{d\,\text{pH}}$$

Untuk penyangga asam lemah monoprotik dengan konsentrasi total *C* = *F*ₐ + *F*ᵦ, turunannya (didapat dengan mendiferensialkan neraca muatan) adalah

$$\beta = 2{,}303\left(\frac{K_\text{w}}{[\text{H}^+]} + [\text{H}^+] + \frac{CK_\text{a}[\text{H}^+]}{(K_\text{a} + [\text{H}^+])^2}\right) \qquad \text{(5.7)}$$

Tiga suku itu mempunyai arti yang jelas. Suku pertama dan kedua adalah sumbangan OH⁻ dan H⁺ sendiri: larutan yang sangat basa atau sangat asam juga "menyangga", karena menambah sedikit asam ke larutan pH 1 tidak banyak mengubah [H⁺] yang sudah besar. Suku ketiga adalah sumbangan pasangan HA/A⁻, yang mencapai **maksimum tepat pada pH = p*K*a**, dengan nilai $2{,}303C/4 = 0{,}576C$.

::: {.contoh}
**Contoh 5.11 · Kapasitas penyangga asetat pada berbagai pH**

Hitung β untuk penyangga asetat dengan konsentrasi total 0,10 M pada pH 3,76; 4,26; 4,756; 5,26; 5,76; dan 6,76. Berapa mmol HCl, kira-kira, yang menurunkan pH satu liter penyangga pada pH 4,756 sebesar 0,10 satuan?

**Perkiraan.** Maksimum 0,576 × 0,10 ≈ 0,058 M per satuan pH. Satu satuan pH dari p*K*a, perbandingan basa/asam 10:1 atau 1:10, kapasitas tinggal sekitar sepertiga.

**Penyelesaian.** Dengan persamaan (5.7):

| pH | 3,76 | 4,26 | 4,756 | 5,26 | 5,76 | 6,76 |
|---|---|---|---|---|---|---|
| β (M per satuan pH) | 0,0196 | 0,0424 | 0,0576 | 0,0418 | 0,0189 | 0,0022 |

Pada pH 4,756, perubahan 0,10 satuan memerlukan sekitar β × 0,10 = 5,8 mmol HCl per liter. Perhitungan tepat dengan perbandingan mol (seperti Contoh 5.9) memberi 5,7 mmol.

**Memahami hasil.** Kapasitas turun cepat ketika pH menjauh dari p*K*a: satu satuan dari p*K*a, β tinggal sepertiga; dua satuan, tinggal 4 %. Inilah asal aturan praktis "**penyangga efektif dalam rentang p*K*a ± 1**". Aturan itu bukan batas tajam, tetapi di luar rentang itu sebagian besar kapasitas sudah hilang. Untuk memilih penyangga, cari asam lemah yang p*K*a-nya sedekat mungkin dengan pH yang diinginkan. Untuk menaikkan kapasitas, naikkan konsentrasi totalnya.
:::

![Gambar 5.3 Kapasitas penyangga β terhadap pH. Kiri: asetat 0,10 M dengan tiga suku persamaan (5.7); suku pasangan HA/A⁻ memuncak 0,058 M di pH = p*K*a, sedangkan suku H⁺ dan OH⁻ menguasai di ujung-ujung skala. Kanan: fosfat 0,10 M (puncak di setiap p*K*, lembah di pH 4,7 dan 9,8 tempat spesies amfoter murni) dan penyangga universal Britton–Robinson (Contoh 5.12), yang lebih rendah tetapi merata.](fig/kapasitas.png)

::: {.otak}
**Otak-atik: mengencerkan penyangga sampai habis**

Ambil penyangga asetat yang asam dan basanya masing-masing *c*, sehingga *C* = 2*c*. Seperti dilihat di subbab 5.6, pH-nya hampir tidak berubah ketika diencerkan. Tetapi kapasitasnya turun sebanding *C*: β = 0,115 M pada *c* = 0,10 M; 0,0116 M pada 0,010 M; 0,0012 M pada 0,0010 M; dan 1,4 × 10⁻⁴ M pada 10⁻⁴ M. Penyangga 10⁻⁴ M masih "ber-pH 4,87", tetapi 0,1 mmol HCl per liter sudah cukup untuk menghabiskan basanya. Pelajaran praktisnya: label "pH 4,8" pada botol penyangga tidak memberi tahu apa-apa tentang kekuatannya; konsentrasi totallah yang menentukan berapa banyak gangguan yang dapat ditahan. Sel hidup memilih jalan tengah: penyangga cukup pekat untuk menahan beban asam metabolisme, tetapi tidak terlalu pekat sampai kekuatan ionnya mengganggu protein.
:::

### Penyangga campuran: lebar, tetapi tidak setinggi

Satu pasangan asam–basa hanya menyangga dengan baik di sekitar p*K*a ± 1. Untuk percobaan yang harus menjelajahi pH lebar dengan satu macam larutan, misalnya mengukur laju reaksi atau sifat zat pada pH 3 sampai 11, dipakai **penyangga universal**: campuran beberapa asam lemah yang p*K*a-nya tersebar, lalu pH diatur dengan NaOH. Karena setiap pasangan memberi sumbangan sendiri pada β, kapasitas campuran adalah jumlah suku ketiga persamaan (5.7) untuk semua pasangan, ditambah suku H⁺ dan OH⁻. Untuk asam poliprotik yang p*K*-nya berjarak lebih dari sekitar 2 satuan, setiap tahap boleh dihitung sebagai pasangan monoprotik tersendiri.

::: {.contoh}
**Contoh 5.12 · Penyangga universal asetat–fosfat–borat**

Penyangga Britton–Robinson dibuat dari asam asetat, asam fosfat, dan asam borat, masing-masing 0,040 M, lalu pH-nya diatur dengan NaOH. (a) Hitung β pada pH 3, 4, 5, 6, 7, 8, 9, 10, dan 11. (b) Bandingkan dengan penyangga asetat yang konsentrasi totalnya sama, 0,12 M. (p*K*a: asetat 4,756; fosfat 2,148; 7,199; 12,35; borat 9,24.)

**Perkiraan.** Setiap pasangan 0,040 M memberi paling banyak 0,576 × 0,040 = 0,023 M di p*K*a-nya. Ada lima p*K*a yang tersebar dari 2,1 sampai 12,4, sehingga β sekitar 0,01–0,02 hampir di seluruh rentang, dengan lembah di antara p*K*a yang berjauhan (antara 4,76 dan 7,20). Asetat 0,12 M memberi puncak 0,069 di pH 4,76, tetapi hampir nol di pH 7–10.

**Penyelesaian.** Menjumlahkan suku-suku persamaan (5.7):

| pH | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|
| β campuran (M) | 0,0138 | 0,0132 | 0,0220 | 0,0099 | 0,0229 | 0,0157 | 0,0228 | 0,0124 | 0,0076 |
| β asetat 0,12 M (M) | 0,0070 | 0,0353 | 0,0639 | 0,0141 | 0,0016 | 0,000 16 | 0,000 04 | 0,000 23 | 0,0023 |

**Memahami hasil.** Penyangga universal menukar **tinggi** dengan **lebar**: tidak pernah sekuat asetat di puncaknya, tetapi kapasitasnya tidak pernah jatuh di bawah sepertiga puncaknya di seluruh rentang pH 3–11. Asetat 0,12 M lebih baik di pH 4–5, tetapi praktis tidak berguna di pH 7–10, tempat kapasitasnya ratusan kali lebih kecil. Lembah pada pH 6 dan 11 menunjukkan di mana campuran itu paling lemah; menambah asam ketiga dengan p*K*a sekitar 6 (misalnya sitrat, p*K*₃ 6,4) akan mengisinya. Harga kelebaran ini juga perlu diingat: setiap komponen dapat mengompleks ion logam (fosfat dan sitrat) atau mengganggu reaksi yang diteliti, sehingga penyangga universal dipakai untuk penjelajahan, sedangkan percobaan akhir memakai satu pasangan yang paling cocok.
:::

### Membuat penyangga

Merancang penyangga adalah soal empat keputusan berurutan:

1. **Pilih pasangan** dengan p*K*a dalam ± 1 dari pH sasaran, sebaiknya ± 0,5. Pertimbangkan juga apakah pasangan itu bereaksi dengan analit atau mengganggu pengukuran (fosfat mengendapkan Ca²⁺; sitrat dan tartrat mengompleks logam; Tris bereaksi dengan aldehida).
2. **Pilih konsentrasi total** dari kapasitas yang diperlukan.
3. **Hitung perbandingan** dari Henderson–Hasselbalch (dengan aktivitas bila perlu ketelitian tinggi).
4. **Buat lalu ukur**: timbang dan larutkan, ukur pH, sesuaikan dengan asam atau basa kuat, lalu encerkan sampai tanda.

Ada dua cara mendapatkan perbandingan. Cara pertama mencampur asam dan garamnya dalam perbandingan yang dihitung. Cara kedua melarutkan satu bentuk saja lalu **menitrasinya** dengan asam atau basa kuat sampai pH sasaran. Cara kedua lebih disukai di laboratorium biokimia karena penyesuaian akhir dapat dilakukan langsung dengan pH meter.

::: {.contoh}
**Contoh 5.13 · Dua resep penyangga**

(a) Buat 500,0 mL penyangga fosfat pH 7,00 dengan konsentrasi fosfat total 0,100 M dari Na₂HPO₄ (*M* = 141,96) dan NaH₂PO₄·H₂O (*M* = 137,99). (b) Buat 1,000 L penyangga Tris 0,050 M pH 8,00 dari Tris basa (*M* = 121,14) dan HCl 1,00 M. Abaikan aktivitas. p*K*a₂ H₃PO₄ = 7,199; p*K*a Tris-H⁺ = 8,07.

**Perkiraan.** (a) pH 7,00 sedikit di bawah p*K*a₂, jadi bentuk asam (H₂PO₄⁻) sedikit lebih banyak; total 0,050 mol. (b) pH 8,00 sedikit di bawah p*K*a, jadi sedikit lebih dari setengah Tris harus diprotonasi: sekitar 27 mmol HCl.

**Penyelesaian.** (a) $[\text{HPO}_4^{2-}]/[\text{H}_2\text{PO}_4^-] = 10^{7{,}00 - 7{,}199} = 0{,}632$. Fraksi HPO₄²⁻ = 0,632/1,632 = 0,387. Mol total 0,0500: HPO₄²⁻ 0,01937 mol (2,750 g Na₂HPO₄), H₂PO₄⁻ 0,03063 mol (4,227 g NaH₂PO₄·H₂O). Larutkan dalam sekitar 450 mL air, ukur pH, sesuaikan, lalu encerkan sampai 500,0 mL.

(b) Tris 0,050 mol = 6,057 g. Perbandingan [Tris]/[Tris-H⁺] = 10^(8,00 − 8,07) = 0,851; fraksi terprotonasi 1/1,851 = 0,540. HCl yang diperlukan 0,540 × 0,050 = 0,0270 mol = 27,0 mL HCl 1,00 M. Larutkan Tris dalam sekitar 900 mL air, tambahkan HCl sambil memantau pH sampai 8,00, lalu encerkan sampai 1,000 L.

**Memahami hasil.** Pada (a), Na⁺ dari kedua garam tidak berperan dalam perbandingan, tetapi menaikkan kekuatan ion, dan karena itu pH terukur akan sedikit lebih rendah daripada 7,00 (bandingkan dengan penyangga baku fosfat di subbab 5.6). Pada (b), HCl tidak menambah fosfat atau anion lain yang dapat mengganggu; hanya Cl⁻ yang masuk. Satu catatan penting tentang Tris: p*K*a-nya turun sekitar 0,028 per derajat. Penyangga yang dibuat pH 8,00 pada 25 °C akan ber-pH sekitar 8,00 − 0,028 × 12 = 7,66 pada 37 °C. Penyangga untuk percobaan enzim harus disesuaikan pada suhu pemakaiannya.
:::

::: {.kuis}
**Kuis cepat 5.7**

(a) Penyangga mana yang paling cocok untuk pH 9,5: asetat, fosfat (H₂PO₄⁻/HPO₄²⁻), atau amonia? (b) Hitung β penyangga yang kamu pilih bila konsentrasi totalnya 0,20 M dan pH-nya 9,5.
:::
