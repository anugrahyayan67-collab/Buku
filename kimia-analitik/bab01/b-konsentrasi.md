## 1.7 Satuan, mol, dan massa molar

Sekarang kita beralih dari "bagaimana berpikir tentang analisis" ke "bagaimana menghitungnya". Hampir semua perhitungan analitik adalah perjalanan bolak-balik antara tiga besaran: **massa** yang ditimbang, **volume** yang diukur, dan **jumlah zat** (mol) yang bereaksi. Reaksi kimia menghitung partikel, bukan gram; neraca menghitung gram, bukan partikel. Mol adalah jembatan di antara keduanya.

Satu **mol** adalah jumlah zat yang mengandung tepat $6{,}022\,140\,76 \times 10^{23}$ entitas (bilangan Avogadro, *N*_A). Sejak 2019 nilai ini ditetapkan secara pasti dalam definisi SI, sehingga mol tidak lagi didefinisikan lewat 12 g karbon-12, walaupun dalam praktik perbedaannya tidak terasa. **Massa molar** *M* adalah massa satu mol zat, dalam g mol⁻¹, dan dihitung dengan menjumlahkan massa atom relatif semua atom dalam rumus. Untuk NaCl: $M = 22{,}990 + 35{,}45 = 58{,}44$ g mol⁻¹.

Hubungan dasarnya sederhana:

$$n = \frac{m}{M} \qquad \text{(1.2)}$$

dengan *n* jumlah mol, *m* massa (g), dan *M* massa molar. Dalam analisis, jumlah zat biasanya kecil, sehingga lebih nyaman memakai **milimol** (1 mmol = 10⁻³ mol) dan **mikromol** (1 µmol = 10⁻⁶ mol). Ada trik yang sangat berguna: karena 1 mmol = 10⁻³ mol dan 1 mg = 10⁻³ g, maka

$$n\ (\text{mmol}) = \frac{m\ (\text{mg})}{M\ (\text{g mol}^{-1})} = \frac{m\ (\text{mg})}{M\ (\text{mg mmol}^{-1})}$$

Massa molar dalam g mol⁻¹ sama angkanya dengan mg mmol⁻¹. Begitu pula 1 M = 1 mol L⁻¹ = 1 mmol mL⁻¹. Kebanyakan perhitungan titrasi menjadi lebih rapi bila semuanya dikerjakan dalam mmol, mL, dan mg.

::: {.contoh}
**Contoh 1.8 · Dari gram ke mol dan ke partikel**

(a) Berapa milimol dan berapa ion Na⁺ dalam 2,500 g NaCl? (b) Berapa mikromol besi dalam 0,250 mg Fe?

**Perkiraan.** Satu milimol NaCl bermassa hampir 60 mg. Dari 2 500 mg kita mengharapkan sedikit lebih dari 40 mmol. Untuk besi, ubah dahulu massa ke mikrogram agar hasil pembagian langsung dalam mikromol.

**Penyelesaian.** (a) $n = 2{,}500\ \text{g} / 58{,}44\ \text{g mol}^{-1} = 0{,}042\,78$ mol = 42,78 mmol. Setiap satuan rumus NaCl memberi satu Na⁺, jadi jumlah ion $0{,}042\,78 \times 6{,}022 \times 10^{23} = 2{,}576 \times 10^{22}$. (b) $n = 0{,}250\ \text{mg} / 55{,}845\ \text{mg mmol}^{-1} = 4{,}477 \times 10^{-3}$ mmol = 4,477 µmol.

**Memahami hasil.** Seperempat miligram besi, jumlah yang sulit dilihat, masih berisi sekitar $2{,}7 \times 10^{18}$ atom. Itulah sebabnya metode kimia dapat mendeteksi jumlah zat yang jauh di bawah batas kemampuan mata dan neraca.
:::

::: {.awas}
**Awas: jumlah angka penting massa molar**

Massa molar harus mempunyai angka penting setidaknya sebanyak data lain. Memakai 58 untuk NaCl ketika massa ditimbang 2,500 g membuat hasil hitung jumlah mol sekitar 0,76 % terlalu tinggi. Sebagai pembanding, perubahan 0,001 g pada penimbangan 2,500 g hanya setara dengan 0,04 %. Gunakan massa atom dengan empat sampai lima angka penting (Lampiran A).
:::

::: {.kuis}
**Kuis cepat 1.7**

Berapa mg KHC₈H₄O₄ (kalium hidrogen ftalat, *M* = 204,22 g mol⁻¹) yang mengandung 4,000 mmol? Kerjakan tanpa mengubah ke gram dan mol.
:::

## 1.8 Menyatakan konsentrasi

Konsentrasi menjawab pertanyaan "seberapa banyak analit per sejumlah sampel atau larutan". Masalahnya, "seberapa banyak" dapat dihitung dalam mol atau massa, dan "per sejumlah" dapat berarti per volume larutan, per massa pelarut, atau per massa larutan. Setiap pilihan menghasilkan satuan yang berbeda, masing-masing dengan kelebihannya. Kita bahas satu per satu, lalu lihat kapan masing-masing dipakai.

### Molaritas

**Molaritas** (konsentrasi molar) adalah jumlah mol zat terlarut per liter larutan:

$$c = \frac{n}{V} \qquad \text{(1.3)}$$

dengan satuan mol L⁻¹, yang disingkat M. Molaritas adalah satuan yang paling sering dipakai karena volume larutan mudah diukur dengan pipet dan buret, sehingga jumlah mol yang diambil langsung dihitung sebagai $n = cV$.

Perhatikan bahwa volume yang dimaksud adalah volume **larutan**, bukan volume pelarut. Melarutkan 5,844 g NaCl ke dalam 1,000 L air tidak menghasilkan larutan 0,1000 M, karena volume larutannya bukan 1,000 L. Larutan 0,1000 M dibuat dengan melarutkan garam itu lalu **menambahkan air sampai** volume larutan tepat 1,000 L di dalam labu takar.

### Konsentrasi analitik dan konsentrasi kesetimbangan

Di sini muncul pembedaan yang sangat penting untuk bab-bab kesetimbangan. Bila kita melarutkan 0,100 mol asam asetat dalam air sampai 1 L, kita menyebut larutan itu "0,100 M asam asetat". Tetapi asam asetat terionisasi sebagian:

$$\text{CH}_3\text{COOH} \rightleftharpoons \text{H}^+ + \text{CH}_3\text{COO}^-$$

sehingga konsentrasi molekul CH₃COOH yang benar-benar ada lebih kecil dari 0,100 M. Kita perlu dua istilah:

- **Konsentrasi analitik** (konsentrasi total, atau **konsentrasi formal**, dengan satuan F) adalah jumlah mol zat yang *dimasukkan* per liter, tanpa peduli bentuk apa yang terjadi kemudian. Kita tulis $c_\text{HOAc} = 0{,}100$ M atau 0,100 F.
- **Konsentrasi kesetimbangan** (konsentrasi spesies) adalah konsentrasi satu bentuk tertentu yang ada pada kesetimbangan, ditulis dengan kurung siku: [CH₃COOH], [CH₃COO⁻].

Keduanya dihubungkan oleh **neraca massa**: semua asetat yang dimasukkan harus berada dalam salah satu bentuk, sehingga $c_\text{HOAc} = [\text{CH}_3\text{COOH}] + [\text{CH}_3\text{COO}^-]$. Neraca massa menjadi alat utama di Bab 5.

::: {.contoh}
**Contoh 1.9 · Seberapa jauh konsentrasi formal berbeda dari konsentrasi spesies?**

Larutan asam asetat 0,100 F mempunyai $K_\text{a} = 1{,}75 \times 10^{-5}$. Hitung [CH₃COO⁻] dan [CH₃COOH], lalu persen asam yang terionisasi.

**Perkiraan.** Asam lemah: bagian yang terionisasi kira-kira $\sqrt{K_\text{a} c} = \sqrt{1{,}75 \times 10^{-6}} \approx 1{,}3 \times 10^{-3}$ M, sekitar 1 %.

**Penyelesaian.** Misalkan *x* = [H⁺] = [CH₃COO⁻] (air diabaikan sebagai sumber H⁺; Bab 4 menunjukkan kapan ini boleh). Maka [CH₃COOH] = 0,100 − *x* dan
$$\frac{x^2}{0{,}100 - x} = 1{,}75 \times 10^{-5}$$
Persamaan kuadrat $x^2 + 1{,}75 \times 10^{-5}x - 1{,}75 \times 10^{-6} = 0$ memberi $x = 1{,}31 \times 10^{-3}$ M. Jadi [CH₃COO⁻] = 0,001 31 M, [CH₃COOH] = 0,0987 M, dan bagian terionisasi 1,3 %.

**Memahami hasil.** Untuk asam asetat 0,1 F, konsentrasi formal dan konsentrasi molekul asam hanya berbeda 1,3 %. Tetapi untuk ion asetatnya, konsentrasi spesies (0,0013 M) hampir seratus kali lebih kecil daripada konsentrasi formal. Kalimat "larutan 0,1 M asam asetat" selalu berarti konsentrasi formal; jangan menyimpulkan bahwa ion asetatnya 0,1 M.
:::

::: {.otak}
**Otak-atik**

*Bagaimana jika* larutan itu diencerkan sepuluh kali menjadi 0,0100 F? Hitungan yang sama memberi [CH₃COO⁻] = 4,10 × 10⁻⁴ M, atau 4,1 % terionisasi. Diencerkan lagi menjadi 0,001 00 F: 1,24 × 10⁻⁴ M, atau 12,4 %. Makin encer, makin besar bagian yang terionisasi, karena kesetimbangan bergeser ke arah yang menghasilkan lebih banyak partikel terlarut (asas Le Châtelier, subbab 4.3). Pada pengenceran yang ekstrem, asam lemah pun hampir terionisasi sempurna.
:::

### Persen, ppm, dan ppb

Untuk sampel padat dan larutan pekat, konsentrasi sering dinyatakan sebagai perbandingan massa atau volume.

- **Persen massa** (% b/b): $\dfrac{\text{massa zat}}{\text{massa sampel atau larutan}} \times 100\,\%$. Asam klorida pekat "37 %" berarti 37 g HCl dalam 100 g larutan.
- **Persen volume** (% v/v): $\dfrac{\text{volume zat}}{\text{volume larutan}} \times 100\,\%$, dipakai untuk campuran cairan, misalnya etanol 70 % v/v.
- **Persen massa per volume** (% b/v): $\dfrac{\text{massa zat (g)}}{\text{volume larutan (mL)}} \times 100\,\%$, dipakai untuk larutan pereaksi encer, misalnya larutan AgNO₃ 5 % b/v (5 g dalam 100 mL larutan).

Karena ketiganya berbeda, label "%" tanpa keterangan adalah sumber kesalahan yang sering terjadi. Untuk asam dan basa pekat komersial yang dimaksud hampir selalu % b/b.

Untuk kadar kecil, persen menjadi canggung (0,000 15 %), sehingga dipakai **bagian per juta** (ppm) dan **bagian per miliar** (ppb):

$$c_\text{ppm} = \frac{\text{massa zat}}{\text{massa sampel}} \times 10^{6} \qquad c_\text{ppb} = \frac{\text{massa zat}}{\text{massa sampel}} \times 10^{9} \qquad \text{(1.4)}$$

Jadi 1 ppm = 1 mg per kg = 1 µg per g, dan 1 ppb = 1 µg per kg. Untuk larutan dalam air yang encer, kerapatannya hampir 1,00 g/mL, sehingga 1 kg larutan hampir sama dengan 1 L, dan **1 ppm ≈ 1 mg/L**, **1 ppb ≈ 1 µg/L**. Pendekatan ini sangat praktis untuk air minum dan air sungai, tetapi gagal untuk larutan pekat atau pelarut lain: air laut (kerapatan 1,025 g/mL) dengan klorida 19,35 g/kg mengandung 19,8 g/L, berbeda 2,5 %.

### Molalitas dan fraksi mol

**Molalitas** (*m*) adalah mol zat terlarut per kilogram **pelarut**. Kelebihannya: tidak bergantung pada suhu, karena massa tidak memuai seperti volume. Molalitas dipakai dalam sifat koligatif dan termodinamika larutan (*Termodinamika Kimia* Bab 10), jarang dalam analisis rutin. **Fraksi mol** *x* adalah mol satu komponen dibagi mol total; dipakai untuk campuran cairan dan gas, misalnya dalam hukum Raoult (Bab 15).

### Fungsi p

Konsentrasi dalam analisis dapat merentang dari 10 M sampai 10⁻¹² M. Agar angka-angka seperti ini mudah ditangani, dipakai **fungsi p**: logaritma negatif (basis 10) dari konsentrasi molar suatu spesies,

$$\text{pX} = -\log_{10}[\text{X}] \qquad \text{(1.5)}$$

pH adalah contoh yang paling terkenal, tetapi kita akan sering bertemu pAg (titrasi pengendapan, Bab 10), pCa dan pM (titrasi kompleksometri, Bab 11), dan pK (logaritma tetapan kesetimbangan). Perhatikan dua sifat fungsi p. Pertama, nilainya *naik* bila konsentrasi *turun*. Kedua, setiap perubahan satu satuan p berarti perubahan konsentrasi sepuluh kali. Kurva titrasi yang digambar sebagai pX terhadap volume menampilkan perubahan konsentrasi jutaan kali dalam satu grafik yang rapi.

::: {.contoh}
**Contoh 1.10 · Fungsi p dalam campuran garam**

Larutan dibuat dengan melarutkan NaCl dan CaCl₂ sehingga konsentrasi analitiknya 0,0200 M NaCl dan 0,005 00 M CaCl₂. Hitung pNa, pCa, dan pCl.

**Perkiraan.** Setiap satuan CaCl₂ menyumbangkan dua klorida. Jika tidak ada ion lain yang bereaksi, konsentrasi klorida harus lebih tinggi daripada konsentrasi setiap kation, sehingga nilai p untuk klorida paling kecil.

**Penyelesaian.** Kedua garam larut dan terurai sempurna. [Na⁺] = 0,0200 M, [Ca²⁺] = 0,005 00 M, dan klorida berasal dari keduanya: [Cl⁻] = 0,0200 + 2(0,005 00) = 0,0300 M. Maka pNa = −log 0,0200 = 1,699; pCa = −log 0,005 00 = 2,301; pCl = −log 0,0300 = 1,523.

**Memahami hasil.** Faktor 2 untuk klorida dari CaCl₂ adalah stoikiometri yang paling sering dilupakan. Perhatikan juga bahwa ion dengan konsentrasi lebih besar (Cl⁻) mempunyai fungsi p lebih kecil.
:::

### Dari persen dan kerapatan ke molaritas

Larutan pereaksi pekat dijual dengan label persen massa dan kerapatan (atau berat jenis, yaitu kerapatan relatif terhadap air). Untuk membuat larutan encer yang molaritasnya diketahui, kita perlu mengubah keduanya menjadi molaritas. Jalan pikirnya: ambil 1 L larutan; massanya = kerapatan × 1000 mL; massa zat = massa larutan × fraksi massa; mol = massa zat / *M*. Digabung,

$$c = \frac{1000\ \text{mL L}^{-1} \times \rho \times w}{M} \qquad \text{(1.6)}$$

dengan ρ kerapatan (g/mL) dan *w* fraksi massa.

::: {.contoh}
**Contoh 1.11 · Molaritas asam klorida pekat**

Botol HCl pekat bertuliskan 37 % (b/b), kerapatan 1,19 g/mL. Berapa molaritasnya?

**Perkiraan.** Satu liter beratnya sekitar 1,2 kg; sepertiganya lebih sedikit, sekitar 0,44 kg HCl; dibagi 36 g/mol, sekitar 12 M.

**Penyelesaian.** Massa 1 L larutan = 1000 mL × 1,19 g/mL = 1190 g. Massa HCl = 0,37 × 1190 g = 440 g. Jumlah HCl = 440 g / 36,46 g mol⁻¹ = 12,1 mol. Jadi *c* = 12,1 M.

**Memahami hasil.** Dengan cara yang sama, asam sulfat 96 % (ρ = 1,84 g/mL) sekitar 18,0 M, asam nitrat 70 % (1,42 g/mL) sekitar 15,8 M, amonia 28 % NH₃ (0,90 g/mL) sekitar 14,8 M, dan asam asetat glasial 99,7 % (1,05 g/mL) sekitar 17,4 M. Angka-angka ini layak diingat kasar karena muncul setiap kali larutan dibuat. Karena kadar dan kerapatan pada label hanya kira-kira, larutan yang dibuat dari asam pekat **tidak** pernah diketahui konsentrasinya dengan teliti dan harus dibakukan (Bab 8).
:::

::: {.kuis}
**Kuis cepat 1.8**

(a) Sebanyak 0,45 mg besi terdapat dalam 250 mL air sumur. Nyatakan kadarnya dalam mg/L dan dalam ppm. (b) Sebuah lipstik 0,500 g mengandung 12 µg timbal. Nyatakan dalam ppm. (c) Mengapa pendekatan "1 ppm = 1 mg/L" berlaku untuk (a) tetapi pertanyaan itu tidak relevan untuk (b)?
:::

## 1.9 Membuat larutan dan pengenceran

Membuat larutan dengan konsentrasi tertentu adalah pekerjaan sehari-hari di laboratorium analitik. Ada dua jalan: menimbang padatan, atau mengencerkan larutan yang lebih pekat.

### Dari padatan

Untuk membuat volume *V* larutan dengan konsentrasi *c* dari padatan dengan massa molar *M*, massa yang diperlukan adalah $m = c V M$. Padatan ditimbang, dilarutkan dalam sedikit air di gelas kimia, dipindahkan secara kuantitatif ke labu takar (gelas kimia dibilas beberapa kali dan bilasannya ikut dimasukkan), lalu air ditambahkan sampai tanda batas dan larutan dikocok sampai homogen. Kata "secara kuantitatif" berarti tanpa kehilangan yang berarti; seluruh analit harus berpindah.

### Pengenceran

Saat larutan diencerkan, jumlah mol zat terlarut tidak berubah; yang berubah hanya volumenya. Maka

$$c_\text{pekat} V_\text{pekat} = c_\text{encer} V_\text{encer} \qquad \text{(1.7)}$$

Persamaan ini berlaku untuk satuan konsentrasi apa pun yang berbasis volume (M, mg/L, ppm dalam larutan encer), asalkan kedua sisi memakai satuan yang sama.

::: {.contoh}
**Contoh 1.12 · Larutan natrium karbonat dari padatan**

Bagaimana membuat 500,0 mL Na₂CO₃ 0,1000 M dari padatan murni yang sudah dikeringkan (*M* = 105,99 g mol⁻¹)?

**Perkiraan.** Setengah liter larutan 0,1 M memerlukan 0,05 mol. Massa molar natrium karbonat sedikit di atas 100 g/mol, jadi kita perlu sedikit di atas 5 g.

**Penyelesaian.** $m = 0{,}1000\ \text{mol L}^{-1} \times 0{,}5000\ \text{L} \times 105{,}99\ \text{g mol}^{-1} = 5{,}299$ g. Timbang sekitar 5,30 g dengan teliti (catat massanya sampai 0,1 mg), larutkan dalam ±200 mL air di gelas kimia, pindahkan ke labu takar 500 mL, bilas gelas kimia tiga kali, tambahkan air sampai tanda batas, kocok. Bila yang tertimbang ternyata 5,3127 g, konsentrasinya $5{,}3127 / 105{,}99 / 0{,}5000 = 0{,}1003$ M.

**Memahami hasil.** Dalam praktik kita tidak perlu menimbang *tepat* 5,299 g; yang penting massa yang ditimbang *diketahui* dengan tepat, lalu konsentrasinya dihitung. Menimbang tepat pada angka tertentu membuang waktu dan sering membuat orang mengembalikan zat ke botol, yang mencemari isi botol.
:::

::: {.contoh}
**Contoh 1.13 · Larutan encer dari asam pekat**

Berapa mL HCl pekat (12,1 M, Contoh 1.11) yang diperlukan untuk membuat 1,00 L HCl sekitar 0,100 M?

**Perkiraan.** Larutan asal sekitar 120 kali lebih pekat. Volume yang menyumbang jumlah mol yang diperlukan sekitar seperatus liter, sedikit di bawah 10 mL.

**Penyelesaian.** $V_\text{pekat} = (0{,}100\ \text{M})(1000\ \text{mL})/(12{,}1\ \text{M}) = 8{,}28$ mL. Ambil sekitar 8,3 mL dengan gelas ukur, masukkan ke dalam ±500 mL air (asam ke air, bukan sebaliknya), lalu encerkan sampai sekitar 1 L.

**Memahami hasil.** Gelas ukur sudah cukup, karena konsentrasi asam pekat sendiri hanya diketahui kira-kira. Larutan "sekitar 0,1 M" ini kemudian dibakukan terhadap baku primer (natrium karbonat, Bab 9) untuk mendapatkan konsentrasi yang teliti. Membuang tenaga untuk mengukur 8,28 mL dengan buret tidak membuat hasilnya lebih teliti, karena galat terbesarnya ada pada label botol.
:::

### Larutan standar logam dan pengenceran berseri

Larutan standar untuk kurva kalibrasi biasanya dibuat dari **larutan induk** 1000 ppm (1000 mg/L), lalu diencerkan bertahap. Untuk membuat larutan induk besi 1000 mg/L dari garam Mohr, Fe(NH₄)₂(SO₄)₂·6H₂O (*M* = 392,13 g mol⁻¹), diperlukan $1{,}000\ \text{g Fe} \times 392{,}13 / 55{,}845 = 7{,}022$ g garam per liter. Garam ini dipilih karena stabil, tidak higroskopis, dan besinya dalam keadaan Fe(II) yang tidak mudah teroksidasi dalam padatan.

Mengapa tidak langsung mengencerkan 1 mL larutan induk menjadi 1000 mL? Karena pipet kecil mempunyai galat relatif yang lebih besar. Pipet 1 mL kelas A mempunyai toleransi ±0,006 mL (0,6 %), sedangkan pipet 10 mL ±0,02 mL (0,2 %). Pengenceran bertahap dengan pipet dan labu yang lebih besar sering lebih teliti daripada satu langkah dengan pipet sangat kecil, walaupun setiap langkah menambah galatnya sendiri (rambatan galat, Bab 2). Pengenceran bertahap juga menghemat larutan induk dan memudahkan pembuatan seluruh deret standar.

::: {.contoh}
**Contoh 1.14 · Deret standar dengan pengenceran berseri**

Dari larutan induk Fe 1000 mg/L, buatlah larutan kerja 10,0 mg/L, lalu dari larutan kerja itu deret standar 0,50; 1,00; 2,00; dan 4,00 mg/L masing-masing 50,00 mL.

**Perkiraan.** Dari 1000 ke 10 mg/L diperlukan pengenceran seratus kali. Satu langkah 1 mL ke 100 mL memakai volume pipet yang kecil sehingga kurang teliti, jadi lebih aman dua langkah sepuluh kali dengan pipet 10 mL. Untuk standar 0,50 sampai 4,00 mg/L dalam 50 mL, larutan kerja yang diambil kira-kira 2,5 sampai 20 mL.

**Penyelesaian.** *Langkah 1:* pipet 10,00 mL larutan induk ke labu 100 mL, encerkan: 100 mg/L. *Langkah 2:* pipet 10,00 mL larutan 100 mg/L ke labu 100 mL: 10,0 mg/L. *Langkah 3:* untuk setiap standar, $V = c_\text{standar} \times 50{,}00\ \text{mL} / 10{,}0\ \text{mg L}^{-1}$: 2,50; 5,00; 10,00; dan 20,00 mL larutan kerja, masing-masing diencerkan menjadi 50,00 mL dalam labu takar.

**Memahami hasil.** Volume 2,50 mL dan 20,00 mL diambil dengan buret atau pipet ukur (tidak ada pipet volumetrik 2,5 mL yang umum). Perhatikan juga bahwa setiap standar mewarisi galat dari langkah 1 dan 2. Bila larutan induk salah 2 %, *seluruh* deret salah 2 % ke arah yang sama, dan semua sampel ikut salah. Galat sistematik seperti ini tidak terlihat dari kurva kalibrasi yang lurus sempurna; hanya bahan acuan yang independen dapat mengungkapnya (Bab 3).
:::

::: {.kuis}
**Kuis cepat 1.9**

Berapa mL larutan NaOH 6,0 M yang harus diencerkan untuk membuat 500 mL NaOH sekitar 0,10 M? Mengapa larutan ini tetap harus dibakukan?
:::

## 1.10 Stoikiometri dalam analisis

Metode klasik bekerja dengan cara yang sama: analit direaksikan sempurna dengan pereaksi, lalu jumlah pereaksi atau hasil reaksi diukur. Jembatan dari besaran yang diukur ke jumlah analit adalah **perbandingan stoikiometri** dalam persamaan reaksi yang setara. Seluruh perhitungan dapat diringkas menjadi tiga langkah:

1. Ubah besaran yang diukur menjadi mol (atau mmol): massa ÷ *M*, atau *c* × *V*.
2. Kalikan dengan perbandingan stoikiometri dari persamaan reaksi untuk mendapatkan mol analit.
3. Ubah mol analit menjadi besaran yang diminta (massa, persen, konsentrasi), dengan memperhitungkan pengenceran dan alikuot.

::: {.contoh}
**Contoh 1.15 · Membakukan NaOH dengan kalium hidrogen ftalat**

Sebanyak 0,5105 g kalium hidrogen ftalat (KHP, KHC₈H₄O₄, *M* = 204,22 g mol⁻¹) dilarutkan dan dititrasi dengan larutan NaOH; titik akhir tercapai pada 24,85 mL. Berapa konsentrasi NaOH?

**Perkiraan.** Setengah gram KHP kira-kira 2,5 mmol; dibagi 25 mL, sekitar 0,1 M.

**Penyelesaian.** KHP mempunyai satu proton asam: $\text{HP}^- + \text{OH}^- \rightarrow \text{P}^{2-} + \text{H}_2\text{O}$ (perbandingan 1 : 1).
$$n_\text{KHP} = \frac{510{,}5\ \text{mg}}{204{,}22\ \text{mg mmol}^{-1}} = 2{,}4998\ \text{mmol} \qquad c_\text{NaOH} = \frac{2{,}4998\ \text{mmol}}{24{,}85\ \text{mL}} = 0{,}1006\ \text{M}$$

**Memahami hasil.** Mengapa justru KHP? Karena KHP padatan murni, tidak higroskopis, stabil saat dikeringkan, dan massa molarnya besar (galat penimbangan 0,1 mg pada 0,5 g hanya 0,02 %). NaOH sendiri tidak dapat ditimbang langsung dengan teliti karena menyerap air dan CO₂ dari udara. Kita mengalihkan ketelitian dari zat yang "nakal" ke zat yang "jinak". Gagasan baku primer ini dibahas di Bab 8.
:::

::: {.contoh}
**Contoh 1.16 · Kadar besi bijih dengan permanganat**

Sebanyak 0,4500 g bijih besi dilarutkan, seluruh besinya direduksi menjadi Fe²⁺, lalu dititrasi dengan KMnO₄ 0,020 00 M; diperlukan 28,40 mL. Hitung persen besi.

**Perkiraan.** Sekitar 0,6 mmol permanganat menerima elektron dari sekitar 3 mmol besi. Massanya sekitar 0,16 g dari 0,45 g bijih, jadi kadarnya mendekati sepertiga.

**Penyelesaian.** Reaksinya: $\text{MnO}_4^- + 5\,\text{Fe}^{2+} + 8\,\text{H}^+ \rightarrow \text{Mn}^{2+} + 5\,\text{Fe}^{3+} + 4\,\text{H}_2\text{O}$. Satu mol permanganat mengoksidasi lima mol besi(II).
$$n_{\text{MnO}_4^-} = 0{,}020\,00 \times 28{,}40 = 0{,}5680\ \text{mmol} \qquad n_\text{Fe} = 5 \times 0{,}5680 = 2{,}840\ \text{mmol}$$
$$m_\text{Fe} = 2{,}840\ \text{mmol} \times 55{,}845\ \text{mg mmol}^{-1} = 158{,}6\ \text{mg} \qquad \%\text{Fe} = \frac{158{,}6}{450{,}0} \times 100 = 35{,}24\,\%$$

**Memahami hasil.** Faktor 5 datang dari setengah reaksi: Mn berubah dari +7 menjadi +2 (menerima 5 elektron), sedangkan setiap Fe hanya melepas 1 elektron. Tanpa persamaan reaksi yang setara, angka 5 ini tidak akan muncul, dan hasilnya salah lima kali lipat. Langkah "semua besi direduksi menjadi Fe²⁺" juga penting: Fe³⁺ yang tersisa tidak bereaksi dengan permanganat dan tidak ikut terhitung (pra-perlakuan, Bab 13).
:::

::: {.contoh}
**Contoh 1.17 · Sulfat dalam pupuk sebagai barium sulfat**

Sebanyak 0,6000 g pupuk dilarutkan dan sulfatnya diendapkan dengan BaCl₂ berlebih. Endapan BaSO₄ yang sudah dipijarkan beratnya 0,7354 g. Hitung persen SO₄²⁻ dan persen S.

**Perkiraan.** Sulfat menyumbang sekitar dua perlima massa BaSO₄. Dari 0,74 g endapan kita mengharapkan kira-kira 0,3 g sulfat, sekitar setengah massa pupuk.

**Penyelesaian.** Setiap mol BaSO₄ berasal dari satu mol sulfat. $M(\text{BaSO}_4) = 233,39$ g mol⁻¹, $M(\text{SO}_4^{2-}) = 96{,}06$ g mol⁻¹, $M(\text{S}) = 32{,}06$ g mol⁻¹.
$$m_{\text{SO}_4} = 0{,}7354\ \text{g} \times \frac{96{,}06}{233{,}39} = 0{,}3027\ \text{g} \qquad \%\,\text{SO}_4^{2-} = \frac{0{,}3027}{0{,}6000} \times 100 = 50{,}45\,\%$$
dan dengan cara yang sama %S = 0,7354 × (32,06/233,39)/0,6000 × 100 = 16,84 %.

**Memahami hasil.** Perbandingan massa molar 96,06/233,39 = 0,4116 disebut **faktor gravimetri**: ia mengubah massa endapan langsung menjadi massa analit (Bab 7). Pupuk ZA (amonium sulfat) murni mengandung 24,3 % S, jadi pupuk ini bukan ZA murni; mungkin campuran atau jenis lain. Angka analisis langsung memberi informasi untuk keputusan.
:::

### Titrasi langsung, titrasi balik, dan analisis tidak langsung

Pada Contoh 1.15 dan 1.16 titran bereaksi langsung dengan analit; ini **titrasi langsung**. Kadang cara itu tidak dapat dipakai: analit berupa padatan yang larut lambat, reaksinya lambat di dekat titik ekuivalen, atau tidak ada indikator yang cocok. Maka dipakai **titrasi balik**: ke dalam sampel ditambahkan pereaksi dalam jumlah *berlebih yang diketahui tepat*, reaksi dibiarkan sempurna, lalu sisa pereaksi dititrasi dengan titran kedua. Logikanya sebuah neraca:

$$n_\text{pereaksi yang bereaksi dengan analit} = n_\text{pereaksi ditambahkan} - n_\text{pereaksi sisa}$$

Cara ketiga adalah **analisis tidak langsung**: analit diubah lebih dulu menjadi zat lain dengan perbandingan tetap, dan zat lain itulah yang diukur. Kalsium, misalnya, tidak bereaksi dengan permanganat, tetapi dapat diendapkan sebagai CaC₂O₄; endapan dilarutkan dalam asam dan oksalatnya dititrasi dengan permanganat. Dalam semua kasus, kuncinya sama: tulis rantai stoikiometri dari analit sampai zat yang diukur sebelum menghitung.

::: {.contoh}
**Contoh 1.18 · Kalsium karbonat dalam antasida dengan titrasi balik**

Sebanyak 0,5000 g serbuk tablet antasida direaksikan dengan 50,00 mL HCl 0,2000 M. Setelah larutan dididihkan sebentar untuk mengusir CO₂ dan didinginkan, sisa HCl dititrasi dengan NaOH 0,1000 M sampai titik akhir fenolftalein, memerlukan 21,40 mL. Hitung persen CaCO₃ (anggap hanya CaCO₃ yang bereaksi dengan asam).

**Perkiraan.** HCl ditambahkan 10 mmol, sisa sekitar 2 mmol, jadi sekitar 8 mmol HCl terpakai, setara 4 mmol CaCO₃ atau sekitar 0,4 g: sekitar 80 %.

**Penyelesaian.** Reaksinya CaCO₃ + 2HCl → CaCl₂ + CO₂ + H₂O.
$$n_\text{HCl, total} = 50{,}00 \times 0{,}2000 = 10{,}000\ \text{mmol} \qquad n_\text{HCl, sisa} = 21{,}40 \times 0{,}1000 = 2{,}140\ \text{mmol}$$
$$n_\text{CaCO}_3 = \tfrac12(10{,}000 - 2{,}140) = 3{,}930\ \text{mmol} \qquad m = 3{,}930 \times 100{,}09 = 393{,}3\ \text{mg} \qquad \%\,\text{CaCO}_3 = 78{,}67\,\%$$

**Memahami hasil.** Mengapa tidak menitrasi CaCO₃ langsung dengan HCl? Padatan larut makin lambat ketika asam hampir habis, dan CO₂ yang terlarut membuat titik akhir kabur; analis akan menambah asam tetes demi tetes sambil menunggu, dan hasilnya selalu sedikit terlalu tinggi. Dengan asam berlebih, reaksi berlangsung cepat dan sempurna, dan titrasi terakhir hanya melibatkan asam kuat dengan basa kuat yang titik akhirnya tajam. Mendidihkan larutan penting: CO₂ yang tertinggal ikut bereaksi dengan NaOH, sehingga sisa asam tampak lebih besar dan CaCO₃ terlaporkan terlalu rendah.
:::

::: {.ilmuwan}
**Jejak ilmuwan · Gay-Lussac dan larutan yang "menghitung" perak**

Sampai awal abad ke-19, kadar perak dalam uang logam ditentukan dengan kupelasi, yaitu pemanasan dengan timbal sampai logam lain teroksidasi dan perak tertinggal. Cara ini lambat dan galatnya sulit dikendalikan. Pada 1832 Joseph Louis Gay-Lussac menyusun cara basah: perak dilarutkan dalam asam nitrat, lalu larutan natrium klorida ditambahkan sedikit demi sedikit sampai tidak ada lagi endapan AgCl yang terbentuk. Gagasannya yang paling cerdik ada pada larutan pereaksinya. Larutan garam dibuat dengan kekuatan sedemikian rupa sehingga 100 mL larutan tepat mengendapkan 1 g perak. Dengan begitu, volume yang terpakai langsung "terbaca" sebagai massa perak, tanpa perhitungan. Metode ini kemudian dipakai di percetakan uang untuk paduan perak standar.

Dengan massa atom sekarang, larutan seperti itu mengandung $1{,}000 / 107{,}87 \times 58{,}44 \times 10 = 5{,}418$ g NaCl per liter (0,0927 M). Perbandingan "massa analit per mililiter pereaksi" seperti ini kini disebut **titer**, dan masih dipakai di industri: titer kalium dikromat 0,016 67 M terhadap besi adalah 5,586 mg Fe per mL.

*Pelajaran untuk kita:* stoikiometri yang dipahami dengan baik dapat dirancang ke dalam alat atau larutan, sehingga pekerjaan rutin menjadi cepat dan sukar keliru.
:::

::: {.inti}
**Inti**

Setiap perhitungan analisis klasik adalah satu rantai: besaran terukur → mol pereaksi → (perbandingan dari persamaan setara) → mol analit → massa atau kadar analit, dengan faktor pengenceran dan alikuot di ujungnya. Tulis rantainya dulu, baru hitung.
:::

::: {.kuis}
**Kuis cepat 1.10**

Sebanyak 25,00 mL larutan H₂SO₄ dititrasi dengan NaOH 0,1000 M dan memerlukan 25,00 mL. Berapa molaritas H₂SO₄? (Tulis persamaan reaksinya dulu.)
:::

## 1.11 Ekuivalen dan normalitas

Buku-buku analisis yang lebih lama, termasuk banyak buku berbahasa Indonesia, memakai satuan konsentrasi **normalitas** (N). Kamu perlu memahaminya untuk membaca prosedur lama, label botol, dan buku acuan, walaupun IUPAC menganjurkan untuk tidak memakainya lagi. Gagasannya justru menarik, karena normalitas adalah upaya lama untuk membuat stoikiometri "hilang" dari perhitungan.

Satu **ekuivalen** (ek) zat adalah jumlah zat yang bereaksi dengan, atau setara dengan, satu mol "satuan reaksi":

- dalam reaksi **asam–basa**, satu mol H⁺ yang diberikan atau diterima;
- dalam reaksi **redoks**, satu mol elektron yang dilepas atau diterima;
- dalam reaksi **pengendapan dan pembentukan kompleks**, satu mol muatan positif (atau ligan bervalensi satu) yang bereaksi.

Jadi satu mol H₂SO₄ yang memberikan dua proton adalah dua ekuivalen, dan satu mol KMnO₄ yang menerima lima elektron (MnO₄⁻ → Mn²⁺) adalah lima ekuivalen. Jumlah ekuivalen per mol disebut ***z*** (kadang *n*), dan **bobot ekuivalen** adalah *M*/*z*. **Normalitas** adalah jumlah ekuivalen per liter larutan:

$$N = z\,c \qquad \text{(1.8)}$$

Keuntungannya: karena pada titik ekuivalen jumlah ekuivalen analit selalu sama dengan jumlah ekuivalen titran, berlaku

$$N_1 V_1 = N_2 V_2 \qquad \text{(1.9)}$$

untuk reaksi apa pun, tanpa perbandingan stoikiometri.

::: {.contoh}
**Contoh 1.19 · Mengubah molaritas ke normalitas**

(a) KMnO₄ 0,020 00 M dalam titrasi Fe²⁺ dalam suasana asam. (b) H₂SO₄ 0,0500 M dalam titrasi dengan NaOH. (c) K₂Cr₂O₇ yang berlabel 0,1000 N untuk titrasi redoks (Cr₂O₇²⁻ → 2Cr³⁺).

**Perkiraan.** Tandai dahulu apa yang dipertukarkan. Jika satu mol pereaksi menerima beberapa mol elektron, nilai numerik normalitasnya lebih besar daripada molaritasnya.

**Penyelesaian.** (a) MnO₄⁻ → Mn²⁺ menerima 5 elektron, *z* = 5: *N* = 0,1000 N. (b) Dua proton, *z* = 2: *N* = 0,1000 N. (c) Dua atom Cr masing-masing dari +6 ke +3 berarti 6 elektron, *z* = 6: *c* = 0,1000/6 = 0,016 67 M, yaitu 4,903 g K₂Cr₂O₇ per liter.

**Memahami hasil.** Ketiga larutan "0,1 N" mempunyai molaritas yang berbeda, tetapi semuanya setara dengan 0,1 mol elektron atau proton per liter. Sekarang terlihat mengapa contoh Gay-Lussac dan titer dikromat di subbab 1.10 berhubungan dengan konsep yang sama: semua cara itu berusaha menyatakan "daya bereaksi" sebuah larutan.
:::

::: {.awas}
**Awas: normalitas bergantung pada reaksi, bukan hanya pada zat**

Larutan KMnO₄ 0,0200 M adalah 0,100 N dalam suasana asam (MnO₄⁻ → Mn²⁺, 5 e⁻), tetapi 0,0600 N dalam suasana netral (MnO₄⁻ → MnO₂, 3 e⁻). Asam oksalat 0,0500 M adalah 0,100 N sebagai asam (2 H⁺) dan juga 0,100 N sebagai reduktor (C₂O₄²⁻ → 2CO₂, 2 e⁻), tetapi kebetulan ini tidak berlaku untuk zat lain. Karena itu normalitas tanpa menyebut reaksinya tidak bermakna. Inilah alasan IUPAC menganjurkan molaritas: stoikiometri ditulis terang-terangan, sehingga tidak ada yang tersembunyi.
:::

Satuan ekuivalen masih hidup di satu bidang: kimia klinik dan gizi. Kadar elektrolit darah sering dinyatakan dalam **mEq/L** (miliekuivalen per liter). Untuk ion bermuatan satu, 1 mmol/L = 1 mEq/L, sehingga natrium serum 140 mmol/L adalah 140 mEq/L. Untuk ion bermuatan dua, kalsium 2,50 mmol/L adalah 5,00 mEq/L. Alasannya praktis: muatan positif dan negatif dalam cairan tubuh harus seimbang, dan menjumlahkan mEq kation lalu membandingkannya dengan mEq anion langsung memperlihatkan keseimbangan itu.

::: {.kuis}
**Kuis cepat 1.11**

Berapa normalitas Ba(OH)₂ 0,0250 M dalam titrasi asam–basa? Berapa mL larutan ini yang setara dengan 20,00 mL HCl 0,1000 N?
:::
