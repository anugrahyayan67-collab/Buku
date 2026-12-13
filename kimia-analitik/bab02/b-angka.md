## 2.5 Angka penting dan pembulatan

Kalkulator tidak tahu apa pun tentang buret. Bila 0,5105 g KHP dibagi 204,22 g mol⁻¹ lalu dibagi 24,85 mL, layar menampilkan 0,100593769… M. Apakah konsentrasi itu benar-benar diketahui sampai sembilan angka? Tentu tidak: volume buret saja hanya terbaca sampai perseratus mililiter. Angka-angka di belakang itu bukan informasi; ia hanya sisa aritmetika. Menuliskannya justru menyesatkan pembaca, karena ia mengira kita tahu jauh lebih banyak daripada yang sebenarnya.

**Angka penting** (*significant figures*) adalah semua angka yang pasti dalam suatu hasil ukur, ditambah satu angka pertama yang tidak pasti. Bila buret dibaca 24,85 mL, angka 2, 4, dan 8 pasti (garis skala terlihat), sedangkan 5 adalah taksiran kita di antara dua garis 0,1 mL. Hasil ini mempunyai empat angka penting. Menulis 24,850 berarti mengklaim bahwa kita dapat membaca sampai seperseribu mililiter, dan itu tidak benar.

### Menghitung angka penting

Aturan nol adalah satu-satunya bagian yang membingungkan:

- Nol **di antara** angka lain selalu penting: 1,005 g mempunyai empat angka penting.
- Nol **di depan** tidak pernah penting; ia hanya menunjukkan letak koma: 0,000 51 mol mempunyai dua angka penting (lebih jelas ditulis 5,1 × 10⁻⁴ mol).
- Nol **di belakang setelah koma** penting: 0,1200 M mempunyai empat angka penting. Nol ini menyatakan bahwa angka keempat sudah diukur dan hasilnya nol.
- Nol **di belakang tanpa koma** ambigu: "500 mL" bisa satu, dua, atau tiga angka penting. Tulislah dengan notasi ilmiah: 5,00 × 10² mL (tiga angka penting).

**Bilangan eksak** mempunyai angka penting tak terhingga dan tidak pernah membatasi hasil: bilangan cacahan (5 ulangan, 2 atom H dalam H₂O), koefisien stoikiometri, dan konstanta yang didefinisikan (1 L = 1000 mL tepat; massa satu mol ¹²C dahulu didefinisikan tepat 12 g).

### Angka penting dalam perhitungan

Penjumlahan dan pengurangan dibatasi oleh **letak desimal** terakhir yang pasti, bukan oleh banyaknya angka penting. Hasil dibulatkan pada desimal yang sama dengan bilangan yang desimal pastinya paling sedikit.

Perkalian dan pembagian dibatasi oleh **banyaknya angka penting**: hasil dibulatkan sampai jumlah angka penting yang sama dengan faktor yang angka pentingnya paling sedikit. Aturan ini sebenarnya perkiraan kasar dari rambatan galat relatif (subbab 2.6), dan kadang memerlukan akal sehat: 9,8 × 1,05 = 10,29 sebaiknya ditulis 10,3, bukan 10, karena galat relatif 9,8 (sekitar 1 %) lebih dekat dengan galat relatif 10,3 daripada dengan galat relatif 10 (10 %).

Logaritma memerlukan perhatian khusus. Logaritma suatu bilangan terdiri atas **karakteristik** (angka di depan koma), yang hanya menunjukkan pangkat sepuluh, dan **mantisa** (angka di belakang koma), yang membawa informasi angka penting. Karena itu:

- Banyaknya angka di belakang koma pada logaritma sama dengan banyaknya angka penting bilangan asalnya.
- Sebaliknya, antilogaritma mempunyai angka penting sebanyak angka di belakang koma pada logaritmanya.

Dengan aturan ini, pH 4,37 mempunyai **dua** angka penting (bukan tiga), dan [H⁺] yang sesuai hanya boleh ditulis dengan dua angka penting.

::: {.contoh}
**Contoh 2.6 · Angka penting dalam empat operasi**

Hitung dengan angka penting yang benar: (a) 12,11 + 18,0 + 1,013; (b) $\dfrac{3{,}26 \times 10^{-5} \times 1{,}78}{4{,}4}$; (c) massa molar KHC₈H₄O₄ dari *A*ᵣ: K 39,098; H 1,008; C 12,011; O 15,999.

**Perkiraan.** Pada (a), bilangan paling kasar adalah 18,0 yang hanya pasti sampai persepuluhan, jadi jawabannya akan berakhir di satu desimal, sekitar 31. Pada (b), 3 × 2/4 ≈ 1,5, jadi hasilnya berorde 10⁻⁵ dengan dua angka penting mengikuti 4,4. Massa molar KHP sudah kita kenal dari laboratorium, kira-kira 204 g/mol.

**Penyelesaian.** (a) Jumlah mentahnya 31,123. Bilangan 18,0 hanya pasti sampai persepuluhan, jadi hasilnya **31,1**.

(b) Hasil mentah 1,318… × 10⁻⁵. Faktor paling lemah, 4,4, mempunyai dua angka penting, jadi hasilnya **1,3 × 10⁻⁵**.

(c) $39{,}098 + 5 \times 1{,}008 + 8 \times 12{,}011 + 4 \times 15{,}999 = 39{,}098 + 5{,}040 + 96{,}088 + 63{,}996 = 204{,}222$. Angka 5, 8, dan 4 adalah bilangan eksak. Semua suku pasti sampai tiga desimal, jadi hasilnya **204,222 g mol⁻¹**, yang biasa dibulatkan menjadi 204,22.

**Memahami hasil.** Pada (a), bilangan 1,013 mempunyai empat angka penting dan 18,0 hanya tiga, tetapi yang menentukan adalah *letak desimal*. Pada (b) kebalikannya: letak desimal tidak penting, yang menentukan banyaknya angka penting.
:::

::: {.contoh}
**Contoh 2.7 · pH dan konsentrasi ion hidrogen**

(a) pH larutan diukur 4,37. Berapa [H⁺]? (b) [H⁺] = 2,0 × 10⁻³ M. Berapa pH?

**Perkiraan.** pH 4,37 berada di antara 4 dan 5. Dalam pendekatan ideal, konsentrasi ion hidrogen harus terletak di antara 10⁻⁵ dan 10⁻⁴ M.

**Penyelesaian.** (a) $[\text{H}^+] = 10^{-4{,}37} = 4{,}265… \times 10^{-5}$. Mantisa ,37 mempunyai dua angka, jadi [H⁺] = **4,3 × 10⁻⁵ M**.

(b) $\text{pH} = -\log(2{,}0 \times 10^{-3}) = 2{,}698…$. Bilangan asal mempunyai dua angka penting, jadi pH ditulis dengan dua desimal: **2,70**.

**Memahami hasil.** Angka 2 pada pH 2,70 hanya menyatakan bahwa konsentrasinya di orde 10⁻³; nol pada 2,70 tetap ditulis karena ia penting. Menulis "pH 2,7" membuang satu angka penting, dan menulis "pH 2,699" mengklaim [H⁺] diketahui sampai empat angka penting.
:::

### Pembulatan

Bulatkan hanya **sekali, di akhir perhitungan**. Simpan sedikitnya satu atau dua angka tambahan pada setiap hasil antara (bila ditulis, angka tambahan itu dapat ditandai dengan subskrip, misalnya 0,1005₉). Membulatkan di setiap langkah membuat galat pembulatan menumpuk.

Ketika membulatkan, angka yang dibuang lebih dari 5 membuat angka terakhir naik, kurang dari 5 membuatnya tetap. Bila yang dibuang tepat 5 (diikuti nol semua), banyak buku analitik menganjurkan **pembulatan ke genap**: 2,45 → 2,4 dan 2,55 → 2,6. Alasannya statistik: bila 5 selalu dibulatkan ke atas, rerata banyak hasil yang dibulatkan sedikit bergeser ke atas; dengan membulatkan ke angka genap, separuh kasus naik dan separuh turun, sehingga tidak ada bias. Untuk hasil yang dibulatkan satu kali saja, perbedaan aturan ini hampir tidak berarti.

::: {.awas}
**Awas: angka penting bukan pengganti ketidakpastian**

Aturan angka penting hanya cara kasar untuk tidak menulis angka yang tidak bermakna. Ia tidak memberi tahu berapa ketidakpastian sebenarnya. Hasil 0,1006 M bisa berarti ±0,0001 atau ±0,0005 M. Untuk hasil yang dilaporkan, hitunglah ketidakpastiannya (subbab 2.6 dan 2.8), lalu sesuaikan banyaknya angka dengan ketidakpastian itu (subbab 2.13).
:::

::: {.kuis}
**Kuis cepat 2.5**

Berapa angka penting pada: (a) 0,020 30 M; (b) 6,022 × 10²³; (c) pH 10,25; (d) 3 ulangan? Hitung $\dfrac{25{,}00 \times 0{,}1052}{1{,}2}$ dengan angka penting yang benar.
:::

## 2.6 Rambatan galat

Hasil analisis hampir tidak pernah diukur langsung. Konsentrasi NaOH dihitung dari massa KHP, massa molar, dan volume buret; volume buret sendiri adalah selisih dua pembacaan. Setiap besaran itu membawa ketidakpastian. Pertanyaannya: berapa ketidakpastian hasil akhirnya? Dan, yang lebih berguna bagi analis, **langkah mana yang menyumbang paling besar**, sehingga patut diperbaiki?

Bagian ini membahas rambatan **galat acak**. Kita nyatakan ketidakpastian setiap besaran dengan simpangan bakunya, *u* (atau *s*, bila diperoleh dari ulangan). Galat sistematik tidak dirambatkan dengan cara ini; ia dikoreksi bila diketahui (catatan di akhir subbab).

### Penjumlahan dan pengurangan

Misalkan $y = a + b - c$. Bila galat masing-masing acak dan tidak saling bergantung, galat-galat itu kadang saling memperkuat dan kadang saling meniadakan. Hasilnya, ketidakpastian *y* bukan jumlah biasa ketidakpastian masing-masing, melainkan akar dari jumlah kuadratnya:

$$u_y = \sqrt{u_a^2 + u_b^2 + u_c^2} \qquad \text{(2.3)}$$

Perhatikan bahwa tanda minus tidak mengurangi ketidakpastian: selisih dua bilangan sama tidak pastinya dengan jumlahnya. Dan yang dijumlahkan adalah **ketidakpastian absolut** (bersatuan sama dengan *y*).

Mengapa akar jumlah kuadrat, bukan jumlah biasa? Jumlah biasa $u_a + u_b$ adalah kasus terburuk, yaitu kedua galat kebetulan maksimum dan searah. Itu jarang terjadi. Bila galatnya acak dan bebas, variansi (kuadrat simpangan baku) yang terjumlahkan, bukan simpangan bakunya. Bukti singkatnya ada di kotak pendalaman di akhir subbab.

::: {.contoh}
**Contoh 2.8 · Volume dari dua pembacaan buret**

Pembacaan awal buret 0,05 mL dan pembacaan akhir 24,85 mL; masing-masing dibaca dengan ketidakpastian ±0,02 mL. Berapa volume dan ketidakpastiannya? Bagaimana bila penilaian titik akhir (warna indikator) menambah ketidakpastian ±0,02 mL lagi?

**Perkiraan.** Dua sumber sebesar 0,02 tidak menghasilkan 0,04, melainkan lebih kecil; sekitar 0,03.

**Penyelesaian.**
$$V = 24{,}85 - 0{,}05 = 24{,}80\ \text{mL} \qquad u_V = \sqrt{0{,}02^2 + 0{,}02^2} = 0{,}028\ \text{mL}$$

Ketidakpastian relatifnya $0{,}028/24{,}80 = 0{,}11\,\%$. Dengan ketidakpastian titik akhir sebagai suku ketiga:
$$u_V = \sqrt{3 \times 0{,}02^2} = 0{,}035\ \text{mL}\ (0{,}14\,\%)$$

**Memahami hasil.** Karena ketidakpastian pembacaan tetap ±0,02 mL berapa pun volumenya, galat relatif titrasi mengecil bila volume titran besar. Inilah dasar anjuran klasik: rancang titrasi supaya volume titran 30–45 mL pada buret 50 mL.
:::

### Perkalian dan pembagian

Untuk $y = \dfrac{a \times b}{c}$, yang terjumlahkan secara kuadrat adalah **ketidakpastian relatif**:

$$\frac{u_y}{y} = \sqrt{\left(\frac{u_a}{a}\right)^2 + \left(\frac{u_b}{b}\right)^2 + \left(\frac{u_c}{c}\right)^2} \qquad \text{(2.4)}$$

Masuk akal: bila *a* naik 1 %, *y* juga naik 1 %, berapa pun nilai *b* dan *c*. Pada perkalian dan pembagian, persenlah yang merambat.

::: {.contoh}
**Contoh 2.9 · Anggaran ketidakpastian pembakuan NaOH**

Pada Contoh 1.15, 0,5105 g KHP memerlukan 24,85 mL NaOH, sehingga *c* = 0,1006 M. Massa KHP diperoleh dengan penimbangan selisih (dua kali menimbang, masing-masing ±0,0001 g). Seperti di Contoh 2.8, ketidakpastian baku volume dari tiga kontribusi independen adalah √3 × 0,02 mL. Angka 0,035 mL hanya bentuk pembulatannya. Kemurnian KHP menurut sertifikat 100,00 ± 0,05 %. Ketidakpastian massa molar dapat diabaikan. Hitung ketidakpastian *c* dan tentukan sumber terbesarnya.

**Perkiraan.** Volume ±0,035 dari 25 mL sekitar 0,14 %; massa ±0,00014 dari 0,51 g sekitar 0,03 %; kemurnian 0,05 %. Volume tampaknya paling besar.

**Penyelesaian.** Ketidakpastian massa dari dua penimbangan: $u_m = \sqrt{2} \times 0{,}0001 = 0{,}000\,14$ g. Ketidakpastian relatif setiap suku:

| Sumber | Ketidakpastian relatif | Kuadrat (× 10⁻⁷) | Sumbangan pada variansi |
|---|---|---|---|
| massa KHP | (√2 × 0,0001)/0,5105 ≈ 0,028 % | 0,77 | 3 % |
| volume NaOH | (√3 × 0,02)/24,85 ≈ 0,139 % | 19,4 | 86 % |
| kemurnian KHP | 0,050 % | 2,50 | 11 % |
| **jumlah** | $\sqrt{22{,}7 \times 10^{-7}} = 0{,}151\,\%$ | 22,7 | 100 % |

$$u_c = 0{,}001\,51 \times 0{,}100\,59 = 0{,}000\,15\ \text{M} \qquad c = 0{,}1006 \pm 0{,}0002\ \text{M}$$

**Memahami hasil.** Sebanyak 86 % variansi berasal dari buret. Menimbang dengan neraca mikro (±0,000 001 g) tidak akan memperbaiki hasil secara berarti, karena sumbangan massa hanya 3 %. Bila ingin lebih teliti, perbaiki pengukuran volume: pakai buret yang lebih teliti, titrasi gravimetri (titran ditimbang, bukan diukur volumenya), atau perbesar volume titran. Daftar sumbangan seperti ini disebut **anggaran ketidakpastian** (*uncertainty budget*) dan merupakan alat paling berguna untuk memperbaiki sebuah metode.
:::

![Gambar 2.4 Anggaran ketidakpastian pembakuan NaOH dengan KHP (Contoh 2.9): sumbangan setiap sumber pada variansi hasil. Kiri: prosedur baku (0,51 g KHP, 24,85 mL). Kanan: prosedur "hemat" dengan 0,10 g KHP dan 4,97 mL titran (Otak-atik di bawah); ketidakpastian relatif total naik hampir lima kali, dan volume makin mendominasi.](fig/anggaran.png)

::: {.otak}
**Otak-atik: bagaimana jika KHP-nya hanya 0,1 g?**

Seorang mahasiswa ingin menghemat KHP dan hanya menimbang 0,1021 g, sehingga titran yang diperlukan 4,97 mL. Konsentrasi yang dihitung sama, 0,1006 M. Ketidakpastiannya?

Massa: (√2 × 0,0001)/0,1021 ≈ 0,139 %. Volume: (√3 × 0,02)/4,97 ≈ 0,697 %. Kemurnian: 0,050 %. Total $\sqrt{0{,}139^2 + 0{,}697^2 + 0{,}050^2} = 0{,}71\,\%$, hampir **lima kali** prosedur baku (0,15 %). Penghematan 0,4 g KHP dibayar dengan konsentrasi yang jauh kurang pasti, dan galat itu akan terbawa ke setiap analisis yang memakai NaOH ini. Kesimpulan umumnya: ketidakpastian pembacaan yang tetap (neraca ±0,1 mg, buret ±0,02 mL) membuat **besaran yang diukur harus cukup besar**.
:::

### Pangkat dan logaritma

Untuk $y = x^a$, ketidakpastian relatif dikalikan dengan pangkatnya:

$$\frac{u_y}{y} = |a|\,\frac{u_x}{x} \qquad \text{(2.5)}$$

Mengkuadratkan sebuah besaran menggandakan ketidakpastian relatifnya; mengakarkannya membagi dua. Perhatikan bahwa $x^2$ tidak sama dengan $x \times x$ untuk dua pengukuran *bebas*: pada $x^2$ kedua faktor adalah besaran yang sama dengan galat yang sama, sehingga galatnya selalu searah dan tidak dapat saling meniadakan.

Untuk logaritma dan antilogaritma (dengan *x* tak bersatuan):

$$y = \log x:\quad u_y = \frac{1}{\ln 10}\,\frac{u_x}{x} = 0{,}434\,\frac{u_x}{x} \qquad \text{(2.6)}$$

$$y = 10^x:\quad \frac{u_y}{y} = \ln 10 \times u_x = 2{,}303\,u_x \qquad \text{(2.7)}$$

Persamaan (2.7) menjelaskan mengapa angka penting logaritma dihitung dari mantisanya: ketidakpastian *absolut* pada pH berubah menjadi ketidakpastian *relatif* pada [H⁺].

::: {.contoh}
**Contoh 2.10 · Seberapa pasti [H⁺] dari pembacaan pH?**

Elektrode pH yang dikalibrasi dengan baik dapat membaca pH dengan ketidakpastian sekitar ±0,03 (karena ketidakpastian penyangga kalibrasi dan potensial sambungan, Bab 12). Sebuah larutan terbaca pH 4,37. Berapa ketidakpastian relatif [H⁺]?

**Perkiraan.** Kenaikan pH mengurangi aktivitas ion hidrogen. Perubahan 0,03 pada skala logaritma menghasilkan faktor sekitar 1,07, sehingga ketidakpastian relatifnya beberapa persen.

**Penyelesaian.** Dengan persamaan (2.7):
$$\frac{u_{[\text{H}^+]}}{[\text{H}^+]} = 2{,}303 \times 0{,}03 = 0{,}069 = 6{,}9\,\% \qquad [\text{H}^+] = (4{,}3 \pm 0{,}3) \times 10^{-5}\ \text{M}$$

**Memahami hasil.** Ketidakpastian 0,03 satuan pH tampak sangat kecil, tetapi setara hampir 7 % pada konsentrasi. Inilah sebabnya potensiometri langsung (mengukur konsentrasi dari potensial elektrode) jarang lebih baik daripada beberapa persen, sedangkan titrasi dapat mencapai 0,1–0,2 %. Pada titrasi, pH hanya dipakai untuk menemukan titik akhir, bukan untuk menghitung konsentrasi.
:::

### Rumus umum

Semua aturan di atas adalah kasus khusus dari satu rumus. Bila $y = f(x_1, x_2, …)$ dan galat setiap $x_i$ kecil, acak, dan saling bebas:

$$u_y^2 = \left(\frac{\partial y}{\partial x_1}\right)^2 u_1^2 + \left(\frac{\partial y}{\partial x_2}\right)^2 u_2^2 + \cdots \qquad \text{(2.8)}$$

Turunan parsial $\partial y/\partial x_i$ disebut **koefisien kepekaan**: ia menyatakan seberapa kuat *y* berubah bila $x_i$ berubah sedikit. Rumus ini berguna untuk fungsi yang tidak dapat dipecah menjadi perkalian dan penjumlahan sederhana. Cara praktis tanpa kalkulus: ubah satu besaran sebesar ketidakpastiannya, hitung ulang *y*, catat perubahannya, ulangi untuk besaran lain, lalu jumlahkan perubahan-perubahan itu secara kuadrat. Cara ini mudah dikerjakan di lembar kerja.

::: {.contoh}
**Contoh 2.11 · Ketidakpastian pada titrasi balik**

Pada Contoh 1.18, CaCO₃ dihitung dari $n_\text{CaCO}_3 = \tfrac12(c_1V_1 - c_2V_2)$ dengan HCl $c_1 = 0{,}2000 \pm 0{,}0002$ M, $V_1 = 50{,}00 \pm 0{,}05$ mL (pipet kelas A), NaOH $c_2 = 0{,}1000 \pm 0{,}0002$ M, dan $V_2 = 21{,}40 \pm 0{,}03$ mL. Hitung ketidakpastian $n_\text{CaCO}_3$.

**Perkiraan.** Mengurangkan dua jumlah yang hampir sama menyisakan jawaban kecil. Ketidakpastian mutlak keduanya tetap berperan, sehingga ketidakpastian relatif sisa dapat membesar.

**Penyelesaian.** Kerjakan dari dalam ke luar. Setiap hasil kali dihitung dengan aturan relatif (2.4):
$$c_1V_1 = 10{,}000\ \text{mmol};\quad \frac{u}{c_1V_1} = \sqrt{(0{,}10\,\%)^2 + (0{,}10\,\%)^2} = 0{,}141\,\% \Rightarrow u = 0{,}0141\ \text{mmol}$$
$$c_2V_2 = 2{,}140\ \text{mmol};\quad \frac{u}{c_2V_2} = \sqrt{(0{,}20\,\%)^2 + (0{,}14\,\%)^2} = 0{,}244\,\% \Rightarrow u = 0{,}0052\ \text{mmol}$$

Selisihnya dihitung dengan aturan absolut (2.3), lalu dibagi 2 (bilangan eksak):
$$c_1V_1 - c_2V_2 = 7{,}860 \pm \sqrt{0{,}0141^2 + 0{,}0052^2} = 7{,}860 \pm 0{,}0151\ \text{mmol}$$
$$n_\text{CaCO}_3 = 3{,}930 \pm 0{,}0075\ \text{mmol}\ (0{,}19\,\%)$$

**Memahami hasil.** Ketidakpastian relatif hasilnya (0,19 %) lebih besar daripada ketidakpastian relatif suku terbesar (0,14 %). Pengurangan "memperbesar" ketidakpastian relatif, karena ketidakpastian absolut kedua suku dijumlahkan sementara nilainya dikurangkan. Bila sampel mengandung lebih sedikit CaCO₃ sehingga sisa asam dititrasi dengan 40,00 mL NaOH, selisihnya hanya 6,000 mmol dengan ketidakpastian 0,0165 mmol, yaitu 0,28 %. Titrasi balik paling teliti bila pereaksi yang dipakai analit cukup besar dibandingkan sisanya.
:::

::: {.dalam}
**Pendalaman: mengapa variansi yang terjumlahkan**

Ambil $y = a + b$ dengan galat acak $e_a$ dan $e_b$. Galat *y* adalah $e_y = e_a + e_b$, dan kuadratnya $e_y^2 = e_a^2 + e_b^2 + 2e_ae_b$. Rata-ratakan atas banyak sekali pengukuran. Rerata $e_a^2$ adalah variansi $u_a^2$, rerata $e_b^2$ adalah $u_b^2$. Suku $2e_ae_b$ positif bila kedua galat searah dan negatif bila berlawanan; bila keduanya bebas, kedua kasus sama seringnya, sehingga reratanya nol. Tersisa $u_y^2 = u_a^2 + u_b^2$.

Bila kedua galat **tidak** bebas (misalnya dua volume diukur dengan pipet yang sama dan pipet itu sendiri bias), suku silang tidak hilang. Rumus lengkapnya memuat kovariansi, $u_y^2 = u_a^2 + u_b^2 + 2u_{ab}$. Kasus ekstrem: bila galat *a* dan *b* selalu sama besar dan searah, $u_y = u_a + u_b$ untuk penjumlahan, dan untuk pengurangan $u_y = |u_a - u_b|$, sehingga galat yang sama itu saling meniadakan. Inilah alasan teknik "penimbangan dengan selisih" memakai neraca yang sama: bias neraca yang tetap ikut terkurangkan.

Persamaan (2.8) diperoleh dengan cara yang sama setelah *f* diuraikan menjadi deret Taylor orde pertama di sekitar nilai terbaiknya: $e_y \approx \sum (\partial y/\partial x_i)\, e_i$.
:::

### Galat sistematik dan toleransi alat

Toleransi pipet 25 mL kelas A, ±0,03 mL (Tabel 1.1), menyatakan bahwa volume pipet tertentu berada di antara 24,97 dan 25,03 mL. Untuk *pipet itu*, galatnya tetap: ia sistematik, dan memakai pipet yang sama sepuluh kali tidak meratakannya. Ada dua cara menghadapinya. Cara terbaik adalah **mengkalibrasi** pipet (subbab 1.13), sehingga galat sistematiknya diketahui dan dikoreksi; yang tersisa hanya galat acak kalibrasi yang kecil. Bila tidak dikalibrasi, toleransi diperlakukan sebagai ketidakpastian. Pedoman internasional tentang ketidakpastian pengukuran (GUM) menganjurkan untuk mengubah toleransi ±*a* menjadi simpangan baku $a/\sqrt{3}$ bila nilai di mana pun di dalam rentang dianggap sama mungkinnya (sebaran persegi); untuk pipet 25 mL, $0{,}03/\sqrt{3} = 0{,}017$ mL. Dalam buku ini, demi kesederhanaan, toleransi dan ketidakpastian pembacaan dipakai langsung sebagai *u* kecuali disebut lain.

::: {.strategi}
**Strategi: menghitung rambatan galat**

1. Tulis persamaan hasil akhir dari besaran-besaran yang diukur.
2. Tentukan ketidakpastian setiap besaran (pembacaan alat, toleransi, simpangan baku ulangan, sertifikat).
3. Pecah perhitungan menjadi langkah penjumlahan/pengurangan (pakai ketidakpastian absolut) dan perkalian/pembagian (pakai ketidakpastian relatif). Jangan mencampur keduanya dalam satu langkah.
4. Simpan satu atau dua angka tambahan; bulatkan ketidakpastian hanya di akhir.
5. Buat anggaran: suku mana yang terbesar? Itulah yang patut diperbaiki. Suku yang kurang dari sepertiga suku terbesar hampir tidak berpengaruh, karena kuadratnya kurang dari sepersembilan.
:::

::: {.kuis}
**Kuis cepat 2.6**

Kadar besi dihitung dari $\%\text{Fe} = \dfrac{5\,c\,V\,M_\text{Fe}}{m} \times 100$, dengan ketidakpastian relatif *c* 0,15 %, *V* 0,12 %, *m* 0,02 %, dan $M_\text{Fe}$ dapat diabaikan. Berapa ketidakpastian relatif hasilnya? Apakah faktor 5 menambah ketidakpastian?
:::
