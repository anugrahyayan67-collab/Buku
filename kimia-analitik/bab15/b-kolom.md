## 15.4 Distilasi sederhana

Pada **distilasi sederhana**, cairan di labu dididihkan, uapnya langsung diembunkan di pendingin, dan distilat ditampung. Uap tidak dikembalikan ke labu, sehingga hanya ada satu tahap kesetimbangan antara cairan yang mendidih dan uap yang meninggalkannya. Tetapi tahap itu terus bergeser: komponen atsiri pergi lebih cepat, cairan di labu makin miskin komponen atsiri, dan uap yang keluar kemudian juga makin miskin.

Untuk mengikuti pergeseran itu, tulis neraca massa komponen atsiri ketika jumlah cairan dalam labu berubah sebesar d*L* < 0. Uap yang keluar berjumlah −d*L* mol dengan komposisi *y*. Perubahan jumlah mol komponen atsiri dalam labu adalah d(*Lx*) = *y* d*L*. Dengan aturan turunan hasil kali: *x* d*L* + *L* d*x* = *y* d*L*. Dengan memisahkan variabel dan mengintegralkan dari jumlah awal *L*₀ (komposisi *x*₀) sampai sisa *L* (komposisi *x*), diperoleh **persamaan Rayleigh**:

$$\ln\frac{L}{L_0} = \int_{x_0}^{x}\frac{\mathrm{d}x}{y - x} = \frac{1}{\alpha - 1}\left[\ln\frac{x}{x_0} + \alpha\ln\frac{1 - x_0}{1 - x}\right] \qquad \text{(15.7)}$$

Bentuk kanan berlaku bila α tetap. Komposisi rata-rata distilat yang terkumpul diperoleh dari neraca massa keseluruhan: *x*D = (*L*₀*x*₀ − *L x*)/(*L*₀ − *L*).

::: {.contoh}
**Contoh 15.6 · Separuh campuran didistilasi**

Campuran benzena–toluena *x*₀ = 0,50 (α = 2,5) didistilasi sederhana sampai separuh jumlah molnya tertampung. Hitung komposisi residu dan komposisi rata-rata distilat. Bandingkan dengan uap pertama (*y* = 0,714).

**Perkiraan.** Distilat pasti lebih kaya benzena dari 0,50 tetapi kurang dari 0,714, karena uap yang keluar belakangan makin miskin. Residu pasti di bawah 0,50.

**Penyelesaian.** Dengan *L*/*L*₀ = 0,50, persamaan (15.7) diselesaikan secara numerik untuk *x*: hasilnya *x* = **0,346**. Neraca massa: *x*D = (0,50 − 0,50 × 0,346)/0,50 = **0,654**. Bila distilasi diteruskan sampai 80 % tertampung (*L*/*L*₀ = 0,20), residu *x* = 0,162 dan distilat rata-rata 0,584.

**Memahami hasil.** Distilasi sederhana dengan α = 2,5 hanya menaikkan benzena dari 50 % menjadi 65 % di distilat. Makin banyak yang didistilasi, makin tinggi perolehan kembali benzena tetapi makin rendah kemurniannya: kompromi yang sama dengan pengulangan ekstraksi di Bab 14. Distilasi sederhana cukup hanya bila α sangat besar (misalnya pelarut dari zat padat yang tidak atsiri, atau komponen dengan selisih titik didih lebih dari sekitar 70 °C).
:::

Persamaan Rayleigh membuat kompromi itu dapat dihitung. Untuk *x*₀ = 0,50 dan α = 2,5:

| Bagian yang tertampung | 10 % | 20 % | 30 % | 50 % | 70 % | 80 % | 90 % |
|---|---|---|---|---|---|---|---|
| *x*B rata-rata distilat | 0,705 | 0,695 | 0,683 | 0,654 | 0,613 | 0,584 | 0,547 |
| Benzena awal yang tertampung | 14 % | 28 % | 41 % | 65 % | 86 % | 94 % | 99 % |
| *x*B residu | 0,477 | 0,451 | 0,422 | 0,346 | 0,237 | 0,162 | 0,074 |

![Gambar 15.2 Fraksi benzena dalam distilat gabungan dan fraksi benzena awal yang diperoleh kembali memakai penyebut berbeda. Keduanya kebetulan sama saat separuh campuran awal tertampung karena campuran awal mengandung 50 % mol benzena.](fig/fraksi.png)

Setiap kolom tabel menunjukkan satu pilihan kapan penampungan dihentikan. Makin lama menampung, makin banyak benzena terkumpul, tetapi kemurnian rata-ratanya makin rendah. Karena itu distilat sering ditampung dalam beberapa **fraksi** dalam penampung terpisah: **prafraksi** (*forerun*) yang membawa pengotor paling atsiri dan sisa air, **fraksi jantung** (*heart cut*) yang suhunya stabil, dan **ekor** yang dibuang atau didistilasi ulang. Termometer di kepala distilasi adalah penunjuk kapan mengganti penampung.

::: {.contoh}
**Contoh 15.7 · Kapan berhenti menampung?**

Dari campuran benzena–toluena *x*₀ = 0,50 (α = 2,5), seorang analis memerlukan distilat yang rata-rata mengandung paling sedikit 68 % mol benzena. (a) Berapa bagian campuran boleh ditampung, dan berapa persen benzena yang terkumpul? (b) Bila ia menampung 20 % pertama di penampung A, lalu 30 % berikutnya di penampung B, berapa komposisi isi B?

**Perkiraan.** Dari tabel, *x*D turun di bawah 0,68 sedikit setelah 30 % tertampung. Isi B pasti lebih miskin dari A, karena uap yang keluar belakangan makin miskin.

**Penyelesaian.** (a) Pada 30 % tertampung, *x*D = 0,683: analis boleh menampung sekitar **30 %** campuran, dan hanya **41 %** benzena yang terkumpul. (b) Mol benzena di A = 0,20 × 0,695 = 0,139; mol benzena di A dan B bersama (50 % tertampung) = 0,50 × 0,654 = 0,327. Isi B = (0,327 − 0,139)/0,30 = **0,627**.

**Memahami hasil.** Syarat kemurnian 68 % memaksa analis membuang 59 % benzenanya di residu. Fraksi B (62,7 %) bahkan lebih buruk dari campuran yang ditampung sampai 50 %, karena ia tidak lagi "dibantu" oleh uap pertama yang kaya. Distilasi sederhana dengan α = 2,5 tidak dapat memberi kemurnian dan perolehan kembali yang tinggi sekaligus. Untuk itu diperlukan banyak tahap, yaitu kolom.
:::

::: {.otak}
**Otak-atik · Mana komposisi botol kedua?**

Pada Contoh 15.6, misalkan campuran awal berjumlah 100 mol. Ketika 50 mol sudah tertampung, analis mengganti botol. Ia berhenti setelah jumlah keseluruhan distilat mencapai 80 mol. Apakah botol kedua mengandung 58,4 % mol benzena?

Buat neraca mol untuk kedua botol secara terpisah. Angka 58,4 % berlaku untuk campuran keduanya. Kita perlu mengurangi **jumlah mol benzena** lalu membaginya dengan mol cairan dalam botol kedua.

Dari penyelesaian Rayleigh sebelum pembulatan, pada batas pertama tertampung 32,70 mol benzena dan pada batas kedua 46,75 mol. Botol kedua berisi 46,75 − 32,70 = 14,05 mol benzena dalam 80 − 50 = 30 mol distilat. Fraksi molnya 14,05/30 ≈ **0,468**.

Cek balik dengan mencampur kedua botol. Hasilnya (32,70 + 14,05)/80 ≈ 0,584. Fraksi terakhir lebih miskin benzena daripada campuran awal walaupun distilat gabungan masih lebih kaya. Selama proses berjalan, cairan di labu terus berubah.
:::

::: {.kuis}
**Kuis cepat 15.4**

(a) Pada Contoh 15.6, berapa persen benzena awal yang berada di distilat ketika separuh campuran tertampung? (b) Mengapa uap terakhir pada distilasi sederhana selalu lebih miskin komponen atsiri daripada uap pertama?
:::

## 15.5 Distilasi fraksional dan pelat teoretis

Diagram suhu–komposisi di subbab 15.2 menunjukkan cara menuju kemurnian: uapkan, embunkan, uapkan lagi, berulang-ulang. **Kolom fraksionasi** melakukannya secara otomatis. Uap naik melalui kolom yang berisi pelat-pelat atau isian (manik kaca, cincin, kawat spiral), sementara sebagian uap yang diembunkan di puncak dikembalikan sebagai cairan yang turun. Di setiap ketinggian kolom, uap yang naik bersentuhan dengan cairan yang turun: komponen kurang atsiri dalam uap mengembun, melepaskan panas yang menguapkan komponen atsiri dari cairan. Uap makin kaya komponen atsiri ke atas; cairan makin kaya komponen kurang atsiri ke bawah.

**Pelat teoretis** adalah bagian kolom yang menghasilkan satu tahap kesetimbangan penuh: uap yang meninggalkannya setimbang dengan cairan yang meninggalkannya. Pelat nyata atau isian tidak pernah mencapai kesetimbangan sempurna, sehingga panjang kolom dinyatakan dengan **tinggi setara satu pelat teoretis**, HETP (*height equivalent to a theoretical plate*):

$$\text{HETP} = \frac{\text{panjang kolom}}{\text{jumlah pelat teoretis}}$$

Kolom Vigreux laboratorium (tabung kaca bertonjolan) sepanjang 30 cm biasanya hanya setara beberapa pelat; kolom berisi cincin kaca atau spiral logam dapat mencapai HETP 1–3 cm; kolom pita berputar (*spinning band*) mencapai HETP di bawah 1 cm. Istilah pelat dan HETP akan muncul lagi di kromatografi (Bab 18) dengan makna yang sama: ukuran berapa banyak tahap kesetimbangan yang dikemas dalam satu kolom.

::: {.contoh}
**Contoh 15.8 · Berapa panjang kolom yang diperlukan?**

Uji kolom dengan campuran baku menunjukkan bahwa kolom isian 60 cm setara 6 pelat teoretis. (a) Hitung HETP. (b) Bila suatu pemisahan memerlukan 20 pelat teoretis, berapa panjang kolom isian yang sama?

**Perkiraan.** 60 cm untuk 6 pelat berarti 10 cm per pelat; 20 pelat memerlukan sekitar 2 m.

**Penyelesaian.** (a) HETP = 60/6 = **10 cm**. (b) Panjang = 20 × 10 = **200 cm**.

**Memahami hasil.** Kolom 2 m tidak praktis di meja laboratorium, jadi analis memilih isian dengan HETP lebih kecil (misalnya spiral logam dengan HETP 1,5 cm: hanya 30 cm untuk 20 pelat). Perhatikan bahwa HETP bukan sifat tetap kolom: ia memburuk bila laju pendidihan terlalu tinggi (uap dan cairan tidak sempat setimbang) dan bila kolom tidak diselubungi sehingga kehilangan panas tidak merata.
:::

Bagaimana pelat-pelat itu bekerja ketika sebagian distilat diambil? Lihat bagian atas kolom, dari pelat ke-*n* sampai pendingin. Uap sebanyak *V* mol naik dari pelat di bawahnya, cairan *L* mol turun, dan *D* mol diambil sebagai distilat: *V* = *L* + *D*. Neraca komponen atsiri memberi *V y*ₙ₊₁ = *L x*ₙ + *D x*D. Dengan *R* = *L*/*D*:

$$y_{n+1} = \frac{R}{R + 1}\,x_n + \frac{x_\text{D}}{R + 1} \qquad \text{(15.8)}$$

Persamaan ini disebut **garis operasi** bagian atas kolom. Ia menghubungkan cairan yang turun dari satu pelat dengan uap yang naik dari pelat di bawahnya, sedangkan persamaan (15.6) menghubungkan cairan dan uap yang **meninggalkan pelat yang sama**. Perhitungan pelat demi pelat berganti-ganti antara keduanya: dari *x*D, cari cairan yang setimbang dengan uap puncak (kurva kesetimbangan), lalu cari uap dari pelat di bawahnya (garis operasi), dan seterusnya. Di grafik *y*–*x*, langkah-langkah ini berbentuk anak tangga di antara kurva kesetimbangan dan garis operasi, dan cara grafis ini dikenal sebagai **metode McCabe–Thiele** (1925). Pada refluks total, *R* → ∞ dan garis operasi menjadi *y* = *x*: anak tangga paling besar, jumlah tahap paling sedikit.

::: {.contoh}
**Contoh 15.9 · Menghitung pelat dari puncak ke bawah**

Distilat benzena–toluena *x*D = 0,95 diambil dengan perbandingan refluks *R* = 3 (α = 2,5). Hitung komposisi cairan di setiap pelat, mulai dari pelat puncak, sampai fraksi benzena di cairan turun di bawah 0,50. Bandingkan dengan refluks total dan dengan *R* = 1,5.

**Perkiraan.** Refluks total memerlukan ln 19/ln 2,5 ≈ 3,2 tahap untuk turun dari 0,95 ke 0,50. Dengan *R* = 3, setiap tahap memperkaya lebih sedikit, jadi perlu satu tahap lebih.

**Penyelesaian.** Pendingin mengembunkan semua uap puncak, jadi uap puncak *y*₁ = *x*D = 0,95. Cairan pelat 1: *x*₁ = *y*/(α − (α − 1)*y*) = 0,95/(2,5 − 1,5 × 0,95) = 0,884. Uap dari pelat 2: *y*₂ = 0,75 × 0,884 + 0,2375 = 0,900, sehingga *x*₂ = 0,783. Meneruskan cara yang sama:

| Pelat | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| *x* (refluks total) | 0,884 | 0,753 | 0,549 | 0,328 | | |
| *x* (*R* = 3) | 0,884 | 0,783 | 0,653 | 0,516 | 0,400 | |
| *x* (*R* = 1,5) | 0,884 | 0,802 | 0,713 | 0,627 | 0,554 | 0,498 |

Untuk mencapai cairan di bawah 0,50 diperlukan **4** tahap pada refluks total, **5** pada *R* = 3, dan **6** pada *R* = 1,5.

**Memahami hasil.** Mengurangi refluks mempercepat pengambilan distilat, tetapi setiap pelat memperkaya lebih sedikit, sehingga kolom yang sama memberi distilat yang kurang murni. Perhitungan pelat demi pelat ini adalah inti perancangan kolom; komputer modern melakukannya dengan data *x*–*y* terukur, tetapi logikanya tetap dua persamaan yang dipakai berganti-ganti.
:::

Dua hal praktis menentukan apakah kolom laboratorium benar-benar memberi pelat sebanyak yang diharapkan. Pertama, **cairan tertahan** (*holdup*): isian kolom menahan sejumlah cairan yang membasahi permukaannya. Pada kolom isian, cairan tertahan bisa beberapa mililiter, sehingga untuk sampel 10 mL sebagian besar campuran justru berada di kolom, bukan di labu. Mikrodistilasi analitik karena itu memakai kolom pendek berisian halus atau kolom pita berputar yang cairan tertahannya kecil. Kedua, **laju pendidihan**: terlalu lambat, kolom tidak terbasahi merata; terlalu cepat, uap mendorong cairan ke atas dan kolom **banjir** (*flooding*), sehingga kontak uap–cairan rusak. Analis menyesuaikan pemanasan sampai cincin kondensat naik perlahan dan tetesan di kepala distilasi teratur.

::: {.kuis}
**Kuis cepat 15.5**

(a) Kolom pita berputar 50 cm setara 100 pelat teoretis. Berapa HETP-nya? (b) Mengapa mendistilasi terlalu cepat menurunkan jumlah pelat teoretis efektif?
:::

## 15.6 Jumlah pelat minimum dan perbandingan refluks

Berapa pelat yang diperlukan untuk suatu pemisahan? Bayangkan kolom yang bekerja dengan **refluks total**: semua uap yang diembunkan di puncak dikembalikan, dan tidak ada distilat yang diambil. Dalam keadaan ini, cairan yang turun dari suatu pelat sama komposisinya dengan uap yang naik ke pelat itu, sehingga setiap pelat mengalikan perbandingan A/B tepat dengan α. Dari dasar kolom (komposisi *x*W) ke puncak (komposisi *x*D) melalui *N*min tahap:

$$N_\text{min} = \frac{\ln\left[\dfrac{x_\text{D}}{1 - x_\text{D}}\cdot\dfrac{1 - x_\text{W}}{x_\text{W}}\right]}{\ln\alpha} \qquad \text{(15.9)}$$

Ini **persamaan Fenske**. Hasilnya memasukkan labu pendidih sebagai satu tahap, karena labu juga tempat cairan dan uap mencapai kesetimbangan.

Refluks total memberi jumlah pelat paling sedikit, tetapi tidak menghasilkan distilat sama sekali. Dalam praktik, sebagian distilat diambil. **Perbandingan refluks** *R* adalah mol yang dikembalikan dibagi mol yang diambil sebagai distilat. Makin kecil *R*, makin cepat distilat diperoleh, tetapi pengayaan per pelat makin kecil, sehingga diperlukan lebih banyak pelat. Ada batas bawah, **perbandingan refluks minimum** *R*min: di bawahnya, pemisahan yang diinginkan tidak dapat dicapai berapa pun banyaknya pelat. Untuk campuran biner dengan α tetap dan umpan berupa cairan jenuh berkomposisi *x*F, persamaan Underwood memberi

$$R_\text{min} = \frac{1}{\alpha - 1}\left[\frac{x_\text{D}}{x_\text{F}} - \frac{\alpha(1 - x_\text{D})}{1 - x_\text{F}}\right] \qquad \text{(15.10)}$$

Para insinyur biasanya bekerja pada *R* = 1,2–1,5 kali *R*min: cukup dekat untuk menghemat energi, cukup jauh untuk menghemat pelat. Di laboratorium, kepala distilasi dengan katup pemisah memungkinkan analis mengatur *R*, misalnya mengembalikan 10 tetes untuk setiap 1 tetes yang diambil (*R* = 10).

::: {.contoh}
**Contoh 15.10 · Merancang pemisahan benzena–toluena**

Campuran *x*F = 0,50 akan dipisahkan menjadi distilat *x*D = 0,95 dan residu *x*W = 0,05, dengan α = 2,5. Hitung (a) jumlah pelat minimum, (b) perbandingan refluks minimum, dan (c) jumlah pelat minimum bila kemurnian dinaikkan menjadi 0,99/0,01.

**Perkiraan.** Perbandingan A/B harus naik dari 0,05/0,95 ≈ 1/19 ke 19, yaitu faktor 361. Dengan 2,5 per tahap: 2,5⁶ ≈ 244, 2,5⁷ ≈ 610. Jadi sekitar 6–7 tahap.

**Penyelesaian.** (a) *N*min = ln (19 × 19)/ln 2,5 = 5,889/0,916 = **6,4 tahap**, termasuk labu pendidih, jadi sekitar 5,4 pelat teoretis di kolom. (b) *R*min = (1/1,5)[0,95/0,50 − 2,5 × 0,05/0,50] = (1/1,5)(1,90 − 0,25) = **1,10**; dalam praktik *R* ≈ 1,3 × 1,10 ≈ 1,4. (c) *N*min = ln (99 × 99)/ln 2,5 = **10,0 tahap**.

**Memahami hasil.** Menaikkan kemurnian dari 95 % ke 99 % di kedua ujung "hanya" menambah 3,6 tahap, karena kemurnian bekerja melalui logaritma. Yang jauh lebih menentukan adalah α: dengan α = 1,2, pemisahan 99/1 yang sama memerlukan 50 tahap, dan dengan α = 1,05 hampir 190 tahap. Inilah sebabnya isomer dengan titik didih berselisih 1–2 °C jarang dipisahkan dengan distilasi di laboratorium analitik; kromatografi memberi ribuan pelat dengan biaya yang jauh lebih kecil.
:::

::: {.dalam}
**Lebih dalam: dari mana persamaan Fenske berasal?**

Ambil pelat ke-*n* dari bawah. Pada kesetimbangan, perbandingan di uap yang meninggalkan pelat itu adalah (*y*/(1 − *y*))ₙ = α(*x*/(1 − *x*))ₙ. Pada refluks total, uap yang naik dari pelat *n* diembunkan sepenuhnya dan turun sebagai cairan pelat *n* + 1 (tidak ada yang diambil), sehingga (*x*/(1 − *x*))ₙ₊₁ = (*y*/(1 − *y*))ₙ = α(*x*/(1 − *x*))ₙ.

Jadi setiap pelat mengalikan perbandingan dengan α, dan setelah *N* tahap: *x*D/(1 − *x*D) = α^*N* · *x*W/(1 − *x*W). Ambil logaritma, dan persamaan (15.9) muncul. Ini struktur yang sama dengan ekstraksi berulang di subbab 14.9: faktor pemisahan satu tahap, dipangkatkan jumlah tahap. Bedanya, kolom distilasi melakukan semua tahap itu sekaligus dan terus-menerus, tanpa corong pisah yang harus dikocok satu per satu.

Dua asumsi tersembunyi patut diingat: α dianggap tetap sepanjang kolom (padahal berubah sedikit dengan suhu; pakai rata-rata geometris α puncak dan α dasar), dan aliran mol uap dan cairan dianggap tetap di setiap pelat (berlaku bila kedua komponen memiliki Δ*H*uap per mol yang hampir sama, seperti benzena dan toluena).
:::

Di antara dua batas itu, refluks total (*N*min) dan *R*min (pelat tak hingga), terletak semua kolom nyata. Hubungan keduanya dirangkum oleh korelasi empiris **Gilliland** (1940), yang dibentuk dari ratusan hasil perhitungan pelat demi pelat. Salah satu bentuk persamaannya:

$$\frac{N - N_\text{min}}{N + 1} = 0{,}75\left[1 - \left(\frac{R - R_\text{min}}{R + 1}\right)^{0{,}5668}\right] \qquad \text{(15.11)}$$

Korelasi ini hanya perkiraan (±10–20 %), tetapi cukup untuk melihat bentuk kompromi antara energi (refluks) dan peralatan (pelat).

::: {.contoh}
**Contoh 15.11 · Membayar dengan refluks atau dengan pelat**

Untuk pemisahan Contoh 15.10 (*N*min = 6,4, *R*min = 1,10), perkirakan jumlah tahap yang diperlukan pada *R*/*R*min = 1,1; 1,3; 1,5; 2; dan 3.

**Perkiraan.** Dekat *R*min, jumlah tahap melonjak; jauh di atas *R*min, jumlah tahap mendekati *N*min = 6,4.

**Penyelesaian.** Untuk *R*/*R*min = 1,3: *R* = 1,43; *X* = (1,43 − 1,10)/2,43 = 0,136; *X*⁰·⁵⁶⁶⁸ = 0,323; *Y* = 0,75 × 0,677 = 0,508; *N* = (*N*min + *Y*)/(1 − *Y*) = (6,43 + 0,508)/0,492 = **14,1 tahap**. Dengan cara yang sama:

| *R*/*R*min | 1,1 | 1,3 | 1,5 | 2 | 3 |
|---|---|---|---|---|---|
| *R* | 1,21 | 1,43 | 1,65 | 2,20 | 3,30 |
| *N* (tahap, termasuk labu) | 18,2 | 14,1 | 12,3 | 10,3 | 8,7 |

**Memahami hasil.** Dari *R*/*R*min = 1,1 ke 1,3, kenaikan refluks 18 % menghemat 4 tahap; dari 2 ke 3, kenaikan refluks 50 % hanya menghemat 1,5 tahap. Itulah sebabnya rentang 1,2–1,5 *R*min menjadi kebiasaan industri. Di laboratorium, energi murah tetapi waktu dan panjang kolom terbatas, sehingga analis biasanya memilih refluks tinggi (*R* = 5–20) pada kolom pendek.
:::

::: {.kuis}
**Kuis cepat 15.6**

(a) Berapa *N*min untuk *x*D = 0,999 dan *x*W = 0,001 dengan α = 2,5? (b) Mengapa *R* = *R*min tidak pernah dipakai dalam praktik?
:::

## 15.7 Azeotrop dan cara melampauinya

Pada larutan tidak ideal, kurva *y* terhadap *x* dapat memotong garis *y* = *x*. Di titik potong itu, uap tepat sama komposisinya dengan cairan: α = 1. Campuran ini disebut **azeotrop** (Yunani: "mendidih tanpa berubah"). Distilasi tidak dapat melewati azeotrop, berapa pun banyaknya pelat, karena di titik itu tidak ada lagi pengayaan yang dapat dikalikan.

Ada dua jenis. **Azeotrop titik didih minimum** muncul bila kedua komponen "tidak suka" satu sama lain (penyimpangan positif dari Raoult, γ > 1): campurannya lebih mudah menguap dari masing-masing komponen murni. Contoh paling terkenal adalah etanol–air: 95,6 % massa etanol, mendidih pada 78,2 °C, sedikit di bawah etanol murni (78,3 °C). Distilasi fraksional larutan etanol encer hanya dapat sampai ke komposisi ini di puncak kolom. **Azeotrop titik didih maksimum** muncul bila kedua komponen saling menarik (penyimpangan negatif, γ < 1): campurannya lebih sukar menguap. Contohnya HCl–air: sekitar 20,2 % massa HCl, mendidih pada 108,6 °C pada 1 atm. Apa pun komposisi awal asam klorida, mendidihkannya cukup lama akan meninggalkan residu dengan komposisi ini.

::: {.contoh}
**Contoh 15.12 · Membaca azeotrop dengan satuan yang tepat**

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

Mengapa azeotrop harus terletak tepat di titik ekstrem kurva titik didih? Ada aturan umum, **aturan Konovalov**: uap selalu lebih kaya komponen yang penambahannya menurunkan titik didih campuran (atau menaikkan tekanan uap totalnya). Bila kurva titik didih memiliki minimum atau maksimum, di titik itu penambahan sedikit komponen mana pun tidak mengubah titik didih, sehingga uap tidak lebih kaya komponen mana pun: *y* = *x*. Azeotrop bukan kebetulan, melainkan akibat langsung dari bentuk kurva.

Pergeseran azeotrop dengan tekanan juga dimanfaatkan secara sistematis. Pada **distilasi tekanan berubah**, dua kolom bekerja pada tekanan berbeda. Distilat kolom pertama, yang berkomposisi azeotrop pada tekanan pertama, dimasukkan ke kolom kedua; pada tekanan kedua komposisi itu tidak lagi azeotrop, sehingga kolom kedua dapat memisahkannya lebih jauh. Cara ini hanya ekonomis bila komposisi azeotrop berubah cukup besar dengan tekanan, misalnya pada campuran tetrahidrofuran–air.

::: {.contoh}
**Contoh 15.13 · Mengeringkan satu liter etanol azeotrop**

Etanol 95,6 % massa bermassa jenis sekitar 0,804 g/mL. Penyaring molekul 3 Å menyerap air sampai sekitar 20 % massanya sendiri. Berapa gram penyaring molekul minimum untuk mengeringkan 1,00 L etanol itu?

**Perkiraan.** 1 L ≈ 800 g, 4,4 % air ≈ 35 g; seperlimanya berarti sekitar 175 g penyaring.

**Penyelesaian.** Massa larutan = 1000 × 0,804 = 804 g; air = 0,044 × 804 = 35,4 g; penyaring = 35,4/0,20 = **177 g**.

**Memahami hasil.** Dalam praktik dipakai lebih banyak (sering dua kali lipat), karena kapasitas penyaring turun ketika air yang tersisa sudah sedikit, sama seperti ekstraksi yang makin tidak efisien ketika analit tinggal sedikit. Penyaring yang jenuh dapat diaktifkan ulang dengan memanaskannya di atas 200 °C di bawah vakum, yang membalik kesetimbangan adsorpsi.
:::

::: {.kuis}
**Kuis cepat 15.7**

(a) Azeotrop titik didih minimum atau maksimum: manakah yang muncul di distilat, dan manakah yang tertinggal di labu? (b) Mengapa penyaring molekul dapat mengeringkan etanol azeotrop, padahal distilasi tidak dapat?
:::
