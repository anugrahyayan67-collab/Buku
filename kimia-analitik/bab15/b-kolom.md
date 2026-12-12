## 15.4 Distilasi sederhana

Pada **distilasi sederhana**, cairan di labu dididihkan, uapnya langsung diembunkan di pendingin, dan distilat ditampung. Uap tidak dikembalikan ke labu, sehingga hanya ada satu tahap kesetimbangan antara cairan yang mendidih dan uap yang meninggalkannya. Tetapi tahap itu terus bergeser: komponen atsiri pergi lebih cepat, cairan di labu makin miskin komponen atsiri, dan uap yang keluar kemudian juga makin miskin.

Untuk mengikuti pergeseran itu, tulis neraca massa komponen atsiri ketika sejumlah kecil d*L* mol cairan menguap dengan komposisi uap *y*: *x* d*L* + *L* d*x* = *y* d*L*. Dengan memisahkan variabel dan mengintegralkan dari jumlah awal *L*₀ (komposisi *x*₀) sampai sisa *L* (komposisi *x*), diperoleh **persamaan Rayleigh**:

$$\ln\frac{L}{L_0} = \int_{x_0}^{x}\frac{\mathrm{d}x}{y - x} = \frac{1}{\alpha - 1}\left[\ln\frac{x}{x_0} + \alpha\ln\frac{1 - x_0}{1 - x}\right] \qquad \text{(15.6)}$$

Bentuk kanan berlaku bila α tetap. Komposisi rata-rata distilat yang terkumpul diperoleh dari neraca massa keseluruhan: *x*D = (*L*₀*x*₀ − *L x*)/(*L*₀ − *L*).

::: {.contoh}
**Contoh 15.4 · Separuh campuran didistilasi**

Campuran benzena–toluena *x*₀ = 0,50 (α = 2,5) didistilasi sederhana sampai separuh jumlah molnya tertampung. Hitung komposisi residu dan komposisi rata-rata distilat. Bandingkan dengan uap pertama (*y* = 0,714).

**Perkiraan.** Distilat pasti lebih kaya benzena dari 0,50 tetapi kurang dari 0,714, karena uap yang keluar belakangan makin miskin. Residu pasti di bawah 0,50.

**Penyelesaian.** Dengan *L*/*L*₀ = 0,50, persamaan (15.6) diselesaikan secara numerik untuk *x*: hasilnya *x* = **0,346**. Neraca massa: *x*D = (0,50 − 0,50 × 0,346)/0,50 = **0,654**. Bila distilasi diteruskan sampai 80 % tertampung (*L*/*L*₀ = 0,20), residu *x* = 0,162 dan distilat rata-rata 0,584.

**Memahami hasil.** Distilasi sederhana dengan α = 2,5 hanya menaikkan benzena dari 50 % menjadi 65 % di distilat. Makin banyak yang didistilasi, makin tinggi perolehan kembali benzena tetapi makin rendah kemurniannya: kompromi yang sama dengan pengulangan ekstraksi di Bab 14. Distilasi sederhana cukup hanya bila α sangat besar (misalnya pelarut dari zat padat yang tidak atsiri, atau komponen dengan selisih titik didih lebih dari sekitar 70 °C).
:::

::: {.kuis}
**Kuis cepat 15.4**

(a) Pada Contoh 15.4, berapa persen benzena awal yang berada di distilat ketika separuh campuran tertampung? (b) Mengapa uap terakhir pada distilasi sederhana selalu lebih miskin komponen atsiri daripada uap pertama?
:::

## 15.5 Distilasi fraksional dan pelat teoretis

Diagram suhu–komposisi di subbab 15.2 menunjukkan cara menuju kemurnian: uapkan, embunkan, uapkan lagi, berulang-ulang. **Kolom fraksionasi** melakukannya secara otomatis. Uap naik melalui kolom yang berisi pelat-pelat atau isian (manik kaca, cincin, kawat spiral), sementara sebagian uap yang diembunkan di puncak dikembalikan sebagai cairan yang turun. Di setiap ketinggian kolom, uap yang naik bersentuhan dengan cairan yang turun: komponen kurang atsiri dalam uap mengembun, melepaskan panas yang menguapkan komponen atsiri dari cairan. Uap makin kaya komponen atsiri ke atas; cairan makin kaya komponen kurang atsiri ke bawah.

**Pelat teoretis** adalah bagian kolom yang menghasilkan satu tahap kesetimbangan penuh: uap yang meninggalkannya setimbang dengan cairan yang meninggalkannya. Pelat nyata atau isian tidak pernah mencapai kesetimbangan sempurna, sehingga panjang kolom dinyatakan dengan **tinggi setara satu pelat teoretis**, HETP (*height equivalent to a theoretical plate*):

$$\text{HETP} = \frac{\text{panjang kolom}}{\text{jumlah pelat teoretis}}$$

Kolom Vigreux laboratorium (tabung kaca bertonjolan) sepanjang 30 cm biasanya hanya setara beberapa pelat; kolom berisi cincin kaca atau spiral logam dapat mencapai HETP 1–3 cm; kolom pita berputar (*spinning band*) mencapai HETP di bawah 1 cm. Istilah pelat dan HETP akan muncul lagi di kromatografi (Bab 18) dengan makna yang sama: ukuran berapa banyak tahap kesetimbangan yang dikemas dalam satu kolom.

::: {.contoh}
**Contoh 15.5 · Berapa panjang kolom yang diperlukan?**

Uji kolom dengan campuran baku menunjukkan bahwa kolom isian 60 cm setara 6 pelat teoretis. (a) Hitung HETP. (b) Bila suatu pemisahan memerlukan 20 pelat teoretis, berapa panjang kolom isian yang sama?

**Perkiraan.** 60 cm untuk 6 pelat berarti 10 cm per pelat; 20 pelat memerlukan sekitar 2 m.

**Penyelesaian.** (a) HETP = 60/6 = **10 cm**. (b) Panjang = 20 × 10 = **200 cm**.

**Memahami hasil.** Kolom 2 m tidak praktis di meja laboratorium, jadi analis memilih isian dengan HETP lebih kecil (misalnya spiral logam dengan HETP 1,5 cm: hanya 30 cm untuk 20 pelat). Perhatikan bahwa HETP bukan sifat tetap kolom: ia memburuk bila laju pendidihan terlalu tinggi (uap dan cairan tidak sempat setimbang) dan bila kolom tidak diselubungi sehingga kehilangan panas tidak merata.
:::

::: {.kuis}
**Kuis cepat 15.5**

(a) Kolom pita berputar 50 cm setara 100 pelat teoretis. Berapa HETP-nya? (b) Mengapa mendistilasi terlalu cepat menurunkan jumlah pelat teoretis efektif?
:::

## 15.6 Jumlah pelat minimum dan perbandingan refluks

Berapa pelat yang diperlukan untuk suatu pemisahan? Bayangkan kolom yang bekerja dengan **refluks total**: semua uap yang diembunkan di puncak dikembalikan, dan tidak ada distilat yang diambil. Dalam keadaan ini, cairan yang turun dari suatu pelat sama komposisinya dengan uap yang naik ke pelat itu, sehingga setiap pelat mengalikan perbandingan A/B tepat dengan α. Dari dasar kolom (komposisi *x*W) ke puncak (komposisi *x*D) melalui *N*min tahap:

$$N_\text{min} = \frac{\ln\left[\dfrac{x_\text{D}}{1 - x_\text{D}}\cdot\dfrac{1 - x_\text{W}}{x_\text{W}}\right]}{\ln\alpha} \qquad \text{(15.7)}$$

Ini **persamaan Fenske**. Hasilnya memasukkan labu pendidih sebagai satu tahap, karena labu juga tempat cairan dan uap mencapai kesetimbangan.

Refluks total memberi jumlah pelat paling sedikit, tetapi tidak menghasilkan distilat sama sekali. Dalam praktik, sebagian distilat diambil. **Perbandingan refluks** *R* adalah mol yang dikembalikan dibagi mol yang diambil sebagai distilat. Makin kecil *R*, makin cepat distilat diperoleh, tetapi pengayaan per pelat makin kecil, sehingga diperlukan lebih banyak pelat. Ada batas bawah, **perbandingan refluks minimum** *R*min: di bawahnya, pemisahan yang diinginkan tidak dapat dicapai berapa pun banyaknya pelat. Untuk campuran biner dengan α tetap dan umpan berupa cairan jenuh berkomposisi *x*F, persamaan Underwood memberi

$$R_\text{min} = \frac{1}{\alpha - 1}\left[\frac{x_\text{D}}{x_\text{F}} - \frac{\alpha(1 - x_\text{D})}{1 - x_\text{F}}\right] \qquad \text{(15.8)}$$

Para insinyur biasanya bekerja pada *R* = 1,2–1,5 kali *R*min: cukup dekat untuk menghemat energi, cukup jauh untuk menghemat pelat. Di laboratorium, kepala distilasi dengan katup pemisah memungkinkan analis mengatur *R*, misalnya mengembalikan 10 tetes untuk setiap 1 tetes yang diambil (*R* = 10).

::: {.contoh}
**Contoh 15.6 · Merancang pemisahan benzena–toluena**

Campuran *x*F = 0,50 akan dipisahkan menjadi distilat *x*D = 0,95 dan residu *x*W = 0,05, dengan α = 2,5. Hitung (a) jumlah pelat minimum, (b) perbandingan refluks minimum, dan (c) jumlah pelat minimum bila kemurnian dinaikkan menjadi 0,99/0,01.

**Perkiraan.** Perbandingan A/B harus naik dari 0,05/0,95 ≈ 1/19 ke 19, yaitu faktor 361. Dengan 2,5 per tahap: 2,5⁶ ≈ 244, 2,5⁷ ≈ 610. Jadi sekitar 6–7 tahap.

**Penyelesaian.** (a) *N*min = ln (19 × 19)/ln 2,5 = 5,889/0,916 = **6,4 tahap**, termasuk labu pendidih, jadi sekitar 5,4 pelat teoretis di kolom. (b) *R*min = (1/1,5)[0,95/0,50 − 2,5 × 0,05/0,50] = (1/1,5)(1,90 − 0,25) = **1,10**; dalam praktik *R* ≈ 1,3 × 1,10 ≈ 1,4. (c) *N*min = ln (99 × 99)/ln 2,5 = **10,0 tahap**.

**Memahami hasil.** Menaikkan kemurnian dari 95 % ke 99 % di kedua ujung "hanya" menambah 3,6 tahap, karena kemurnian bekerja melalui logaritma. Yang jauh lebih menentukan adalah α: dengan α = 1,2, pemisahan 99/1 yang sama memerlukan 50 tahap, dan dengan α = 1,05 hampir 190 tahap. Inilah sebabnya isomer dengan titik didih berselisih 1–2 °C jarang dipisahkan dengan distilasi di laboratorium analitik; kromatografi memberi ribuan pelat dengan biaya yang jauh lebih kecil.
:::

::: {.dalam}
**Lebih dalam: dari mana persamaan Fenske berasal?**

Ambil pelat ke-*n* dari bawah. Pada kesetimbangan, perbandingan di uap yang meninggalkan pelat itu adalah (*y*/(1 − *y*))ₙ = α(*x*/(1 − *x*))ₙ. Pada refluks total, uap yang naik dari pelat *n* diembunkan sepenuhnya dan turun sebagai cairan pelat *n* + 1 (tidak ada yang diambil), sehingga (*x*/(1 − *x*))ₙ₊₁ = (*y*/(1 − *y*))ₙ = α(*x*/(1 − *x*))ₙ.

Jadi setiap pelat mengalikan perbandingan dengan α, dan setelah *N* tahap: *x*D/(1 − *x*D) = α^*N* · *x*W/(1 − *x*W). Ambil logaritma, dan persamaan (15.7) muncul. Ini struktur yang sama dengan ekstraksi berulang di subbab 14.9: faktor pemisahan satu tahap, dipangkatkan jumlah tahap. Bedanya, kolom distilasi melakukan semua tahap itu sekaligus dan terus-menerus, tanpa corong pisah yang harus dikocok satu per satu.

Dua asumsi tersembunyi patut diingat: α dianggap tetap sepanjang kolom (padahal berubah sedikit dengan suhu; pakai rata-rata geometris α puncak dan α dasar), dan aliran mol uap dan cairan dianggap tetap di setiap pelat (berlaku bila kedua komponen memiliki Δ*H*uap per mol yang hampir sama, seperti benzena dan toluena).
:::

::: {.kuis}
**Kuis cepat 15.6**

(a) Berapa *N*min untuk *x*D = 0,999 dan *x*W = 0,001 dengan α = 2,5? (b) Mengapa *R* = *R*min tidak pernah dipakai dalam praktik?
:::

## 15.7 Azeotrop dan cara melampauinya

Pada larutan tidak ideal, kurva *y* terhadap *x* dapat memotong garis *y* = *x*. Di titik potong itu, uap tepat sama komposisinya dengan cairan: α = 1. Campuran ini disebut **azeotrop** (Yunani: "mendidih tanpa berubah"). Distilasi tidak dapat melewati azeotrop, berapa pun banyaknya pelat, karena di titik itu tidak ada lagi pengayaan yang dapat dikalikan.

Ada dua jenis. **Azeotrop titik didih minimum** muncul bila kedua komponen "tidak suka" satu sama lain (penyimpangan positif dari Raoult, γ > 1): campurannya lebih mudah menguap dari masing-masing komponen murni. Contoh paling terkenal adalah etanol–air: 95,6 % massa etanol, mendidih pada 78,2 °C, sedikit di bawah etanol murni (78,3 °C). Distilasi fraksional larutan etanol encer hanya dapat sampai ke komposisi ini di puncak kolom. **Azeotrop titik didih maksimum** muncul bila kedua komponen saling menarik (penyimpangan negatif, γ < 1): campurannya lebih sukar menguap. Contohnya HCl–air: sekitar 20,2 % massa HCl, mendidih pada 108,6 °C pada 1 atm. Apa pun komposisi awal asam klorida, mendidihkannya cukup lama akan meninggalkan residu dengan komposisi ini.

::: {.contoh}
**Contoh 15.7 · Membaca azeotrop dengan satuan yang tepat**

(a) Nyatakan azeotrop etanol–air 95,6 % massa dalam fraksi mol etanol. (b) HCl bertitik didih tetap mengandung 20,22 % massa HCl dan bermassa jenis 1,098 g/mL. Hitung molaritasnya.

**Perkiraan.** (a) Karena air (18 g/mol) jauh lebih ringan dari etanol (46 g/mol), 4,4 % massa air adalah bagian mol yang lebih besar: fraksi mol etanol mungkin sekitar 0,9. (b) 1 L ≈ 1100 g, seperlimanya ≈ 220 g HCl ≈ 6 mol.

**Penyelesaian.** (a) Per 100 g: etanol 95,6/46,07 = 2,075 mol, air 4,4/18,015 = 0,244 mol; *x*etanol = 2,075/2,319 = **0,895**. (b) *c* = 1098 × 0,2022/36,46 = **6,09 M**.

**Memahami hasil.** Komposisi azeotrop HCl bergantung pada tekanan, tetapi pada tekanan tertentu ia sangat dapat diulang. Itulah sebabnya HCl bertitik didih tetap pernah dipakai sebagai **baku primer** asam: konsentrasinya ditentukan dari tabel komposisi terhadap tekanan barometer saat distilasi, bukan dari titrasi. Sifat yang membatasi distilasi diubah menjadi alat ukur.
:::

::: {.awas}
**Awas · Azeotrop bukan kekurangan alat**

Mahasiswa yang gagal mendapatkan etanol di atas 96 % sering menyalahkan kolom yang terlalu pendek. Itu keliru. Azeotrop adalah batas termodinamika: pada titik itu uap dan cairan sama, sehingga kolom sepanjang apa pun tidak memberi pengayaan. Dua akibat lain yang sering terlewat:

1. **Komposisi azeotrop bergeser dengan tekanan.** Pada tekanan rendah azeotrop etanol–air bergeser ke arah etanol yang lebih tinggi dan akhirnya hilang di bawah sekitar 70 mmHg. Inilah dasar distilasi tekanan berubah (*pressure-swing*).
2. **Pada azeotrop titik didih maksimum, yang tertinggal di labu adalah azeotrop**, bukan komponen murni. Mendidihkan HCl encer tidak memekatkannya melewati ± 20 %, dan mendidihkan HCl pekat justru mengeluarkan gas HCl sampai komposisi azeotrop tercapai.
:::

Untuk melampaui azeotrop, analis dan insinyur mengubah sistemnya. **Distilasi azeotrop**: zat ketiga ditambahkan (dahulu benzena, kini sikloheksana atau heptana) yang membentuk azeotrop terner bertitik didih lebih rendah dengan air, sehingga air terbawa keluar dan etanol mutlak tertinggal. **Distilasi ekstraktif**: pelarut bertitik didih tinggi (misalnya etilena glikol) ditambahkan untuk mengubah koefisien keaktifan dan menjauhkan α dari 1. **Pengeringan dengan penyaring molekul** 3 Å: pori zeolit cukup besar untuk molekul air tetapi terlalu kecil untuk etanol, sehingga pemisahan dilakukan menurut ukuran, bukan keatsirian. Ketiganya menunjukkan pelajaran Bab 14: bila satu sifat tidak memberi faktor pemisahan, pilih sifat lain.

::: {.kuis}
**Kuis cepat 15.7**

(a) Azeotrop titik didih minimum atau maksimum: manakah yang muncul di distilat, dan manakah yang tertinggal di labu? (b) Mengapa penyaring molekul dapat mengeringkan etanol azeotrop, padahal distilasi tidak dapat?
:::
