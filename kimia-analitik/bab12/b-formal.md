## 12.5 Potensial formal

Celupkan kawat platina ke dalam campuran Fe(III) dan Fe(II). Campuran itu dapat kita siapkan dengan memipet dua larutan baku, sehingga dari volume dan konsentrasinya kita tahu berapa mol besi dalam setiap tingkat oksidasi. Sesudah HCl ditambahkan, sebagian Fe³⁺ mengikat Cl⁻ menjadi FeCl²⁺ dan FeCl₂⁺. Jumlah besi(III) tidak berubah, tetapi konsentrasi Fe³⁺ bebas turun. Lalu, bagian mana yang sebenarnya menentukan potensial kawat platina: seluruh besi(III) yang kita pipet, atau hanya Fe³⁺ yang masih bebas?

Persamaan Nernst untuk Fe³⁺ + e⁻ ⇌ Fe²⁺ memerlukan aktivitas kedua ion **bebas**. Untuk sampai ke sana dari angka hasil pemipetan, kita menempuh dua langkah yang sudah kita kenal.

- Seperti pada pembahasan EDTA di Bab 11, kita hitung fraksi bebas. Untuk besi(III), penyebutnya mencakup **seluruh besi(III)** dalam larutan, termasuk yang berkompleks. Besi(II) mempunyai penyebutnya sendiri. Jadi, jika konsentrasi analitik besi(III) adalah *C*₃ dan fraksi bebasnya α₃, konsentrasi Fe³⁺ bebas adalah α₃*C*₃.
- Kita perhitungkan interaksi ion dengan lingkungannya melalui koefisien aktivitas γ (subbab 4.13). Pada skala konsentrasi, aktivitas Fe³⁺ adalah γ₃α₃*C*₃/*c*°, dengan *c*° = 1 mol/L. Faktor *c*° saling menghapus ketika kita mengambil rasio aktivitas kedua ion, sehingga untuk selanjutnya tidak perlu kita tuliskan.

Sekarang kita perluas penalaran ini ke pasangan umum Ox + *n*e⁻ ⇌ Red dengan koefisien Ox dan Red masing-masing satu. Pada 25 °C, kita pisahkan suku yang hanya bergantung pada medium (γ dan α) dari suku yang berubah setiap kali kita mencampur kedua bentuk dengan perbandingan lain (*C*Red/*C*Ox). Potensial dalam volt menjadi

$$E^{\circ\prime} = E^\circ + \frac{0{,}05916}{n}\log\frac{\gamma_\text{Ox}\,\alpha_\text{Ox}}{\gamma_\text{Red}\,\alpha_\text{Red}},\qquad E=E^{\circ\prime} - \frac{0{,}05916}{n}\log\frac{C_\text{Red}}{C_\text{Ox}} \qquad \text{(12.6)}$$

Besaran pertama disebut **potensial formal**, *E*°′. Kita dapat memperlakukannya sebagai tetapan selama suhu, kekuatan ion dan kadar ligan bebas praktis tetap. Itulah sebabnya setiap nilai di Lampiran E.2 selalu disertai nama dan konsentrasi asamnya: angka 0,70 V untuk besi hanya berlaku dalam HCl 1 M. Keuntungannya besar, karena kita boleh langsung memakai konsentrasi analitik hasil pemipetan tanpa menghitung γ dan α setiap kali. Batasnya juga perlu diingat: bila ligan hampir habis terikat ketika logam ditambahkan, fraksi bebas ikut berubah dan satu nilai *E*°′ tidak lagi memadai.

**Tiga angka untuk pasangan yang sama.** Bayangkan kita selalu mengukur platina terhadap elektrode hidrogen baku (SHE) pada 25 °C. Kita abaikan potensial sambungan cair untuk sementara.

| Keadaan pasangan besi pada Pt | Besaran yang dipakai | Potensial terhadap SHE |
|---|---|---|
| Aktivitas Fe³⁺ dan Fe²⁺ masing-masing satu dalam keadaan baku | Potensial baku *E*° | 0,771 V |
| Dalam HCl 1 M, misalnya 5 mmol/L Fe(III) dan 5 mmol/L Fe(II) | Potensial formal *E*°′ | 0,70 V |
| Dalam HCl 1 M, 1 mmol/L Fe(III) dan 9 mmol/L Fe(II) | Potensial aktual *E* | sekitar 0,644 V |

Pada baris kedua, kedua konsentrasi analitik sama besar sehingga log(5/5) = 0 dan potensial yang terukur sama dengan *E*°′. Pada baris ketiga, jumlah besi total masih 10 mmol/L, tetapi bagian yang tereduksi kini sembilan kali bagian yang teroksidasi. Potensial turun sebesar 0,05916 log 9 = 0,0565 V, hampir sebesar satu langkah sepuluh kali lipat. Dengan 0,70 V sebagai titik awal hitungan, kita memperoleh 0,6435 V. Angka keempat di belakang koma itu hanya hasil aritmetika; ketelitian sebenarnya dibatasi oleh data potensial formal yang hanya diberikan sampai 0,01 V.

::: {.contoh}
**Contoh 12.9 · Mengapa besi(III) menjadi oksidator lebih lemah dalam asam fosfat**

*E*° Fe³⁺/Fe²⁺ = 0,771 V. (a) Perkirakan pengaruh koefisien aktivitas saja pada kekuatan ion 0,1 M (γFe³⁺ = 0,18, γFe²⁺ = 0,40). (b) Dalam H₃PO₄ 0,3 M, *E*°′ = 0,44 V. Berapa rasio (γ₃α₃)/(γ₂α₂) yang tersirat? Kapan angka itu juga menyatakan α₃/α₂?

**Rencana.** Pada (a) kita bayangkan tidak ada kompleks, sehingga kedua fraksi bebas sama dengan satu dan hanya γ yang tersisa. Pada (b) kita gunakan potensial formal terukur untuk menelusuri kembali seluruh suku koreksi pada persamaan (12.6). Perlu diingat bahwa kedua bagian memakai medium yang berbeda.

**Perkiraan.** (a) log(0,18/0,40) ≈ −0,35, jadi *E*°′ turun sekitar 0,02 V. (b) Turun 0,33 V berarti log[(γ₃α₃)/(γ₂α₂)] ≈ −0,33/0,059 ≈ −5,6.

**Penyelesaian.** (a) Rasio koefisien aktivitas adalah 0,18/0,40 = 0,45. Karena *n* = 1, kita peroleh *E*°′ = 0,771 + 0,05916 log 0,45 = **0,750 V**.

(b) Di dalam asam fosfat, koreksi terhadap potensial baku adalah 0,44 − 0,771 = −0,331 V. Menurut persamaan (12.6), koreksi ini sama dengan 0,05916 V dikalikan logaritma rasio yang kita cari. Jadi, pembagian dengan 0,05916 V memberi logaritma rasio itu (−5,59), dan rasionya sendiri kita peroleh dengan memakai hasil pembagian sebagai pangkat dari sepuluh.

$$(\gamma_3\alpha_3)/(\gamma_2\alpha_2)=10^{(0{,}44-0{,}771)/0{,}05916}\approx 2{,}5\times10^{-6}.$$

**Memahami hasil.** Bagian (a) menunjukkan bahwa koefisien aktivitas saja hanya menggeser potensial sekitar 0,02 V, jauh dari penurunan 0,33 V yang teramati. Jadi, penyebab utamanya tentu reaksi samping. Jika kedua konsentrasi analitik sama, aktivitas Fe³⁺ hanya sekitar 1/400 000 dari aktivitas Fe²⁺. Fosfat mengikat Fe(III) jauh lebih kuat daripada Fe(II), sehingga hampir semua besi(III) tersembunyi dalam kompleks dan potensial turun tajam. Untuk mendapatkan rasio fraksi bebas, kita masih perlu mengalikan hasil tadi dengan γ₂/γ₃ dalam medium fosfat. Hanya jika kedua γ dianggap sama kita memperoleh α₃/α₂ ≈ 2,5 × 10⁻⁶. Gejala ini dimanfaatkan dalam titrasi besi dengan dikromat di Bab 13: penambahan asam fosfat menurunkan potensial awal pasangan besi, sehingga daerah lonjakan potensial melebar dan mencakup daerah perubahan warna indikator.
:::

Logika yang sama, yaitu ion bebas yang kadarnya diatur oleh kesetimbangan lain, menjelaskan potensial **elektrode jenis kedua**: logam yang dilapisi garamnya yang sukar larut. Elektrode perak–perak klorida pada dasarnya adalah elektrode Ag⁺/Ag yang [Ag⁺]-nya diatur oleh *K*sp AgCl dan kadar Cl⁻ di sekitarnya.

::: {.contoh}
**Contoh 12.10 · *E*° AgCl/Ag dari Ag⁺/Ag dan *K*sp**

Hitung *E*° untuk AgCl(s) + e⁻ ⇌ Ag(s) + Cl⁻ dari *E*° Ag⁺/Ag = 0,7996 V dan *K*sp AgCl = 1,8 × 10⁻¹⁰.

**Rencana.** Saat AgCl padat bersentuhan dengan larutan jenuhnya, hasil kali aktivitas Ag⁺ dan Cl⁻ sama dengan *K*sp. Kita gunakan hubungan ini untuk mengganti aktivitas Ag⁺ dalam persamaan Nernst.

**Perkiraan.** Saat aktivitas Cl⁻ satu, aktivitas Ag⁺ sekitar satu per sepuluh miliar (10⁻⁹·⁷⁴). Penurunan hampir sepuluh kali 59 mV dari 0,80 V membawa kita ke sekitar 0,22 V.

**Penyelesaian.** Untuk Ag⁺ + e⁻ ⇌ Ag(s), potensial dalam volt adalah 0,7996 + 0,05916 log *a*(Ag⁺). Dengan memasukkan *a*(Ag⁺) = *K*sp/*a*(Cl⁻), kita peroleh

$$E = 0{,}7996 + 0{,}05916\log K_\text{sp} - 0{,}05916\log a(\text{Cl}^-).$$

Saat aktivitas Cl⁻ satu, suku terakhir bernilai nol, dan dua suku pertama itulah potensial baku yang kita cari: 0,7996 + 0,05916 × (−9,7447) = **0,2231 V**.

**Memahami hasil.** Nilai tabel 0,2223 V lebih rendah sekitar 0,8 mV. Pada Contoh 12.12 kita akan menghitung balik *K*sp yang sesuai dengan pasangan data tabel itu. Untuk AgBr/Ag dan AgI/Ag, potensial bakunya sekitar 0,072 V dan −0,152 V. Urutannya masuk akal: makin sukar garam itu larut, makin kecil aktivitas Ag⁺ pada aktivitas halida yang sama, dan makin rendah potensialnya. Pada elektrode Ag/AgCl, kenaikan aktivitas Cl⁻ sepuluh kali menurunkan aktivitas Ag⁺ sepuluh kali dan potensial turun 59,16 mV. Sifat ini dapat dipakai dua arah. Jika aktivitas Cl⁻ dibiarkan berubah, elektrode itu menjadi indikator klorida; jika aktivitas Cl⁻ dijaga tetap, kita memperoleh elektrode pembanding (subbab 12.7).
:::

::: {.kuis}
**Kuis cepat 12.5**

(a) *E*°′ Ce⁴⁺/Ce³⁺ adalah 1,70 V dalam HClO₄ 1 M tetapi 1,44 V dalam H₂SO₄ 1 M. Jika perubahan terutama berasal dari pembentukan kompleks, bentuk mana yang lebih kuat diikat sulfat? (b) Hitung *K*sp Hg₂Cl₂ dari potensial baku Hg₂²⁺/Hg (0,7973 V) dan Hg₂Cl₂/Hg (0,2681 V). Tuliskan dahulu reaksi pelarutannya.
:::

## 12.6 Tetapan kesetimbangan dari potensial baku

Setelah setetes larutan Ce(IV) masuk ke dalam larutan Fe(II), sebagian Fe(II) berubah menjadi Fe(III). Potensial pasangan besi naik, sedangkan terbentuknya Ce(III) menurunkan potensial pasangan serium. Reaksi berhenti ketika kedua potensial itu sama. Pada saat itu beda potensial untuk reaksi bersih bernilai nol, walaupun platina yang tercelup masih memberi bacaan tertentu terhadap SHE, yaitu potensial bersama kedua pasangan.

Pertanyaan analitiknya: seberapa jauh reaksi berlangsung sebelum mencapai keadaan itu? Jika masih banyak Fe(II) tersisa, titrasi tidak akan teliti. Tetapan kesetimbangan *K* terkait dengan perubahan energi Gibbs baku melalui Δ*G*° = −*RT* ln *K*. Dengan menyamakan ruas kanan hubungan ini dan Δ*G*° = −*nFE*°sel, lalu mengubah logaritma alami ke logaritma berbasis sepuluh, kita peroleh

$$\log K = \frac{n\,E^\circ_\text{sel}}{0{,}05916} = \frac{n\,(E^\circ_\text{katode} - E^\circ_\text{anode})}{0{,}05916} \quad (25\ ^\circ\text{C}) \qquad \text{(12.7)}$$

dengan *n* jumlah elektron yang dipertukarkan dalam reaksi yang sudah disetarakan. Setiap 0,0592/*n* V selisih potensial bernilai satu satuan log *K*. Akibatnya, selisih yang tampak kecil, misalnya 0,5 V untuk *n* = 1, sudah memberi *K* = 10⁸·⁵. Skala volt ternyata adalah skala logaritma yang sangat "rapat".

::: {.contoh}
**Contoh 12.11 · Seberapa lengkap reaksi Ce⁴⁺ dengan Fe²⁺?**

Hitung tetapan bersyarat *K*′ untuk Ce⁴⁺ + Fe²⁺ ⇌ Ce³⁺ + Fe³⁺ dalam H₂SO₄ 1 M (*E*°′ Ce 1,44 V; Fe 0,68 V), lalu hitung fraksi Fe²⁺ yang tersisa di titik ekuivalen.

**Rencana.** Kita memakai potensial formal karena asam sulfat memengaruhi kedua pasangan. Dengan *E*°′ sebagai pengganti *E*°, persamaan (12.7) memberi *K*′ yang dinyatakan dalam konsentrasi analitik dalam medium tersebut, yaitu besaran yang benar-benar kita ketahui dari buret. Anggap mula-mula hanya ada Fe(II) dan Ce(IV) sebagai pereaksi redoks dan volume sudah memperhitungkan pencampuran.

**Perkiraan.** Selisih 0,76 V untuk satu elektron memberi log *K*′ sekitar 13. Pada titik ekuivalen kedua pereaksi tersisa sama banyak dan kedua produk terbentuk sama banyak. Karena itu rasio produk terhadap sisa pereaksi kira-kira sebesar akar kuadrat dari sepuluh triliun, sekitar tiga juta.

**Penyelesaian.** Dalam reaksi yang ditanyakan, Ce⁴⁺ menerima satu elektron dari Fe²⁺. Karena serium mengalami reduksi (katode) dan besi mengalami oksidasi (anode), kita kurangkan potensial reduksi besi dari potensial reduksi serium. Satu elektron berpindah untuk setiap ion Ce⁴⁺ yang bereaksi, sehingga *n* = 1 dalam (12.7). Hasilnya log *K*′ = (1,44 − 0,68)/0,05916 = **12,85**.

Misalkan *C* konsentrasi total besi dalam campuran, dalam mol/L. Pada titik ekuivalen konsentrasi total serium juga *C*. Jika tersisa *x* mol/L Fe(II), tersisa pula *x* mol/L Ce(IV). Masing-masing produk terbentuk sebanyak (*C* − *x*) mol/L. Karena semua konsentrasi positif, kita boleh langsung menarik akar kedua ruas tanpa menyelesaikan persamaan kuadrat.

$$K'=\frac{(C-x)^2}{x^2},\qquad \sqrt{K'}=\frac{C-x}{x},\qquad \frac{x}{C}=\frac{1}{1+\sqrt{K'}}.$$

Dengan menyimpan angka tambahan pada log *K*′, kita peroleh fraksi sisa **3,8 × 10⁻⁷**.

**Memahami hasil.** Dari sepuluh juta bagian besi, hanya sekitar empat bagian yang masih berupa Fe(II). Angka ini jauh di bawah batas satu bagian per seribu (0,1 %) yang biasa kita minta dari titrasi. Jadi, kesetimbangan tidak menjadi penghalang; titrasi yang teliti hanya masih bergantung pada dua syarat lain, yaitu reaksi cukup cepat dan titik akhir dapat dikenali. Permanganat yang direduksi menjadi Mn²⁺ menerima lima elektron dan dikromat yang direduksi menjadi dua Cr³⁺ menerima enam. Nilai log *K* untuk reaksi lengkapnya ikut membesar karena faktor *n*. Namun, *K* yang lebih besar tidak otomatis berarti sisa Fe(II) lebih kecil, karena satuan dan stoikiometri reaksinya berbeda; untuk membandingkan sisa Fe(II), kita perlu menyusun neraca masing-masing reaksi pada keasaman yang sama. Bab 13 melanjutkan persoalan ini.
:::

Hubungan (12.7) bekerja dua arah. Kita dapat memperkirakan kelengkapan reaksi dari potensial, tetapi juga dapat menentukan tetapan dari potensial yang diukur. Pengukuran potensial yang teliti adalah salah satu cara terbaik untuk menentukan tetapan kesetimbangan yang sangat kecil atau sangat besar, yang konsentrasi salah satu spesiesnya terlalu kecil untuk dianalisis langsung.

::: {.contoh}
**Contoh 12.12 · *K*sp AgCl dari dua potensial**

Hitung *K*sp AgCl dari *E*° Ag⁺/Ag = 0,7996 V dan *E*° AgCl/Ag = 0,2223 V.

**Rencana.** Reaksi pelarutan menghasilkan Ag⁺ dan Cl⁻ sekaligus. Kita pakai reduksi AgCl untuk menghasilkan Cl⁻, lalu membalik reduksi Ag⁺ sehingga perak padat yang baru terbentuk teroksidasi kembali menjadi Ag⁺.

**Perkiraan.** Untuk reaksi yang melibatkan satu elektron pada 25 °C, perubahan potensial sekitar 0,059 V setara dengan satu satuan logaritma tetapan. Selisih 0,577 V berarti hampir sepuluh satuan logaritma. Karena yang kita cari adalah tetapan pelarutan AgCl, kita memperkirakan *K*sp sekitar 10⁻¹⁰.

**Penyelesaian.** Untuk memperoleh reaksi pelarutan AgCl(s) ⇌ Ag⁺ + Cl⁻, kita perlu menempatkan AgCl di ruas kiri dan Ag⁺ di ruas kanan. Kita pertahankan arah reduksi AgCl + e⁻ → Ag + Cl⁻, lalu membalik reaksi Ag⁺ + e⁻ → Ag. Ketika kedua reaksi dijumlahkan, logam perak dan elektron saling menghilangkan.

Karena reaksi kedua dibalik (menjadi oksidasi di anode), potensial reduksinya kita kurangkan dari potensial reduksi pertama. Dengan satu elektron yang dipertukarkan, kita peroleh log *K*sp = (0,2223 − 0,7996)/0,05916 = −9,758. Jadi *K*sp = **1,74 × 10⁻¹⁰**.

**Memahami hasil.** Dibandingkan dengan 1,8 × 10⁻¹⁰ di Lampiran B, selisih relatifnya sekitar 3,1 %. Kita sekarang tahu mengapa Contoh 12.10 tidak tepat menghasilkan angka tabel: tabel *K*sp dan tabel potensial baku berasal dari pengukuran yang berbeda, sehingga hasilnya berdekatan tetapi tidak identik. Selisih 0,8 mV setara dengan selisih sekitar 3 % pada *K*sp. Dengan mengabaikan reaksi samping dan mendekati aktivitas dengan konsentrasi relatif, kelarutan AgCl dalam air sekitar √*K*sp mol/L atau 1,3 × 10⁻⁵ mol/L. Dalam 100 mL hanya ada sekitar 0,19 mg AgCl terlarut. Massa sekecil itu sulit ditimbang dengan teliti, sedangkan beda potensial 0,577 V mudah diukur sampai sepersepuluh milivolt. Di sinilah potensiometri unggul.
:::

::: {.kuis}
**Kuis cepat 12.6**

(a) Hitung log *K* untuk Sn²⁺ + 2Fe³⁺ ⇌ Sn⁴⁺ + 2Fe²⁺ dari potensial baku. (b) Bila semua koefisien reaksi (a) dikalikan dua, apa yang terjadi pada *E*°sel, *n* dan *K*?
:::

## 12.7 Elektrode pembanding dan elektrode indikator

Voltmeter selalu membaca beda potensial dua elektrode, sehingga bacaannya dapat berubah karena salah satu dari keduanya berubah. Agar setiap perubahan bacaan dapat kita kaitkan dengan analit, kita jaga satu elektrode tetap dan menghubungkan elektrode yang peka terhadap analit ke terminal positif meter. Susunannya kita tulis sebagai berikut.

$$\text{elektrode pembanding}\,\|\,\text{larutan analit}\,|\,\text{elektrode indikator}$$

**Elektrode pembanding** mempunyai potensial yang tetap dan diketahui, tidak bergantung pada larutan analit. **Elektrode indikator** mempunyai potensial yang bergantung pada aktivitas analit. Potensial sel adalah *E*indikator − *E*pembanding (+ potensial sambungan cair, dibahas di bawah).

**Elektrode pembanding.** SHE tidak praktis untuk pekerjaan sehari-hari karena memerlukan gas hidrogen, platina berlapis hitam platina yang bersih, dan larutan H⁺ beraktivitas satu. Dalam praktik, dua elektrode jenis kedua menggantikannya:

- **Elektrode kalomel jenuh (SCE)** tersusun atas Hg | Hg₂Cl₂(s) | KCl jenuh dan mempunyai *E* = 0,241 V terhadap SHE pada 25 °C. Karena mengandung merkuri, penggunaannya kini dikurangi.
- **Elektrode perak–perak klorida** tersusun atas Ag | AgCl(s) | KCl. Potensialnya 0,197 V dengan KCl jenuh dan 0,210 V dengan KCl 3 M. Elektrode pembanding ini paling banyak dipakai sekarang, termasuk di dalam elektrode pH kombinasi.

Kedua pembanding ini stabil karena KCl di dalamnya menjaga aktivitas Cl⁻ tetap pada suhu tetap, sehingga potensialnya pun tetap (Contoh 12.10). Elektrolitnya merembes perlahan ke larutan sampel melalui **sambungan cair** berupa keramik berpori atau serat, yang sekaligus berfungsi sebagai jembatan garam.

**Potensial sambungan cair.** Di batas antara dua larutan yang berbeda, ion berdifusi dengan laju berbeda (H⁺ jauh lebih cepat daripada Cl⁻; K⁺ dan Cl⁻ hampir sama cepat). Akibatnya muatan sedikit terpisah dan menimbulkan beda potensial beberapa milivolt yang tidak dapat diukur maupun dihitung dengan tepat. KCl pekat dipakai karena K⁺ dan Cl⁻ bergerak hampir sama cepat, sehingga potensial sambungannya kecil, tetapi tidak nol. Potensial sambungan cair adalah batas dasar ketelitian potensiometri langsung: 1 mV yang tidak diketahui setara dengan 0,017 satuan pH, atau sekitar 4 % pada konsentrasi ion bermuatan satu (8 % untuk ion bermuatan dua).

**Memperkirakan besar potensial sambungan.** Bayangkan HCl dan KCl yang sama pekat bersentuhan. H⁺ berdifusi ke sisi KCl lebih cepat daripada K⁺ berdifusi ke sisi HCl. Akibatnya sisi KCl menjadi sedikit lebih positif. Medan listrik yang timbul memperlambat H⁺ dan mempercepat K⁺ ke arah sebaliknya, sampai kedua aliran muatan seimbang. Pada rangkaian terbuka ion masih berdifusi, tetapi arus listrik bersihnya praktis nol; beda potensial yang menjaga keseimbangan itulah potensial sambungan.

Untuk dua elektrolit 1 : 1 yang sama konsentrasinya dan mempunyai anion bersama, kita dapat memperkirakan besar efek ini dengan persamaan Lewis–Sargent. Lambang Λ₁ dan Λ₂ menyatakan daya hantar molar kedua larutan dalam satuan yang sama. Kita gunakan logaritma alami karena faktor *RT*/*F* pada 25 °C bernilai 25,69 mV. Kita ambil nilai mutlak agar hasilnya menyatakan besar beda potensial, terlepas dari urutan penulisan sambungan.

$$|E_j| \approx \frac{RT}{F}\left|\ln\frac{\Lambda_1}{\Lambda_2}\right| \qquad \text{(12.8)}$$

KCl pekat membantu karena K⁺ dan Cl⁻ hampir sama cepat dan keduanya jauh lebih melimpah daripada ion sampel di dekat sambungan. Arus difusi terutama dibawa oleh K⁺ dan Cl⁻, sehingga pengaruh ion sampel terhadap pemisahan muatan berkurang. Namun, dalam susunan nyata konsentrasi di kedua sisi berbeda jauh, padahal persamaan (12.8) disusun untuk konsentrasi yang sama; karena itu angka dari persamaan ini hanya perkiraan kasar.

::: {.contoh}
**Contoh 12.13 · Milivolt tersembunyi di sambungan**

(a) Perkirakan potensial sambungan HCl 0,1 M | KCl 0,1 M dan HCl 0,1 M | NaCl 0,1 M dengan persamaan (12.8). Daya hantar molar ionik (S cm² mol⁻¹, pengenceran tak hingga): H⁺ 349,8; K⁺ 73,5; Na⁺ 50,1; Cl⁻ 76,3. (b) Misalkan setelah kalibrasi, sambungan KCl jenuh dengan sampel HCl 0,1 M menyumbang tambahan +3,1 mV dibandingkan dengan bufer. Berapa galat pH dan galat relatif aktivitas H⁺ jika potensial turun 59,16 mV per kenaikan satu satuan pH?

**Rencana.** Jumlahkan daya hantar molar kation dan anion untuk mendekati Λ setiap larutan. Pada bagian (b), perubahan potensial sambungan sudah diberikan; tandanya kita gunakan untuk menentukan arah galat.

**Perkiraan.** (a) Λ(HCl) ≈ 426, Λ(KCl) ≈ 150, perbandingan hampir 3; ln 3 ≈ 1,1; dikali 25,7 mV ≈ 28 mV. Untuk NaCl perbandingannya 3,4: sekitar 31 mV. (b) 3 mV/59 ≈ 0,05 satuan pH, sekitar 12 % aktivitas.

**Penyelesaian.** (a) Untuk HCl kita peroleh 349,8 + 76,3 = 426,1 S cm² mol⁻¹. Dengan cara yang sama, Λ untuk KCl dan NaCl masing-masing 149,8 dan 126,4 S cm² mol⁻¹. Satuan ini habis ketika kita membagi kedua nilai.

$$\begin{aligned}
|E_j|_{\text{HCl/KCl}} &\approx 25{,}69\ln(426{,}1/149{,}8)\ \text{mV}=26{,}86\ \text{mV},\\
|E_j|_{\text{HCl/NaCl}} &\approx 25{,}69\ln(426{,}1/126{,}4)\ \text{mV}=31{,}22\ \text{mV}.
\end{aligned}$$

(b) Karena potensial turun ketika pH naik, meter menafsirkan tambahan potensial positif sebagai penurunan pH. Galatnya (+3,1 mV)/(−59,16 mV per satuan pH) = **−0,052**. Karena pH = −log *a*(H⁺), rasio aktivitas terbaca terhadap aktivitas sebenarnya adalah $10^{3{,}1/59{,}16}$ = 1,128. Aktivitas terbaca **sekitar 13 % terlalu tinggi**.

**Memahami hasil.** Mengganti K⁺ dengan Na⁺ yang lebih lambat memperbesar selisih mobilitas terhadap H⁺. Hasil bagian (a) mengikuti urutan itu. Kita memakai daya hantar pada pengenceran tak hingga untuk larutan 0,1 M, sehingga dua angka desimal di sini hanya memudahkan pemeriksaan hitungan. Pada bagian (b), setiap kontribusi yang sama persis pada bufer dan sampel sudah masuk ke dalam kalibrasi. Yang menimbulkan galat hanyalah **perubahan** potensial sambungan saat elektrode dipindahkan dari bufer ke sampel. Nilai +3,1 mV hanya berlaku untuk ilustrasi ini.
:::

::: {.contoh}
**Contoh 12.14 · Berpindah antara skala potensial**

(a) Potensial formal Fe³⁺/Fe²⁺ dalam HCl 1 M adalah 0,70 V terhadap SHE. Berapa nilainya terhadap SCE dan terhadap Ag/AgCl (KCl jenuh)? (b) Suatu elektrode terukur −0,367 V terhadap SCE. Berapa terhadap SHE?

**Rencana.** Tuliskan bacaan sebagai potensial indikator terhadap SHE dikurangi potensial pembanding terhadap SHE, dengan mengabaikan beda sambungan. Untuk kembali ke skala SHE, kita tambahkan lagi potensial pembanding.

**Perkiraan.** Titik nol skala SCE berada 0,241 V di atas titik nol skala SHE. Karena itu, ketika kita mengganti pembanding dari SHE ke SCE, bacaan untuk elektrode yang sama akan turun 0,241 V.

**Penyelesaian.** (a) Kedua pembanding mempunyai potensial positif terhadap SHE. Bila kita memakai SCE, beda potensial yang terbaca adalah 0,70 − 0,241 = **0,46 V**. Bila pembandingnya Ag/AgCl, kita peroleh 0,70 − 0,197 = **0,50 V**.

(b) Kali ini kita mulai dari bacaan terhadap SCE. Potensial elektrode yang diukur berada 0,367 V di bawah potensial SCE. Karena SCE sendiri berada 0,241 V di atas SHE, kita peroleh *E*(SHE) = −0,367 + 0,241 = **−0,126 V**.

**Memahami hasil.** Gambarkan sebuah garis bilangan potensial dengan SHE di 0, Ag/AgCl di 0,197, dan SCE di 0,241. Potensial suatu elektrode terhadap pembanding tertentu adalah selisih bertanda dari titik pembanding itu. Nilai −0,126 V kebetulan dekat dengan potensial baku Pb²⁺/Pb, tetapi satu bacaan saja belum mengidentifikasi logam, karena aktivitas ion juga ikut menentukan potensial. Kebiasaan yang baik: setiap kali menulis potensial, tuliskan pula "terhadap apa".
:::

**Elektrode indikator logam.**

- **Elektrode jenis pertama** berupa logam dalam larutan ionnya sendiri, misalnya kawat perak untuk Ag⁺ (*E* = 0,7996 − 0,05916 pAg). Hanya sedikit logam yang berperilaku baik, yaitu Ag, Cu, Hg, Pb, dan Cd. Banyak logam lain terlapisi oksida atau bereaksi dengan asam.
- **Elektrode jenis kedua** berupa logam yang dilapisi garamnya yang sukar larut. Karena itu elektrode ini merespons anion garam tersebut, misalnya Ag/AgCl untuk Cl⁻ (Contoh 12.10).
- **Elektrode inert** (redoks), misalnya platina atau emas, tidak ikut bereaksi dan hanya menjadi tempat serah-terima elektron. Potensialnya ditentukan oleh perbandingan bentuk teroksidasi dan tereduksi dalam larutan, misalnya Fe³⁺/Fe²⁺ atau Ce⁴⁺/Ce³⁺. Inilah elektrode untuk titrasi redoks potensiometri di Bab 13.

::: {.contoh}
**Contoh 12.15 · Melihat kurva titrasi Bab 10 dengan voltmeter**

Titrasi 50,00 mL NaCl 0,0500 M dengan AgNO₃ 0,1000 M (Contoh 10.5) diikuti dengan kawat perak terhadap SCE dengan jembatan luar KNO₃. Anggap kontribusi sambungan kecil dan gunakan pendekatan konsentrasi seperti di Bab 10. Hitung potensial sel pada pAg 8,31; 5,87; 4,87; 3,87; dan 2,20.

**Rencana.** Persamaan Nernst memberi potensial kawat perak terhadap SHE; kurangkan 0,241 V untuk mendapatkan bacaan terhadap SCE. Jembatan luar KNO₃ diperlukan untuk memisahkan KCl dalam SCE dari sampel, karena Cl⁻ yang merembes dapat mengendapkan Ag⁺ dan ikut menghabiskan titran.

**Perkiraan.** *E* = 0,7996 − 0,0592 pAg − 0,241 = 0,559 − 0,0592 pAg. Lompatan pAg dua satuan di dekat titik ekuivalen menjadi sekitar 0,12 V.

**Penyelesaian.** Pada pAg 8,31, potensial kawat adalah 0,7996 − 0,05916 × 8,31 = 0,3080 V. Meter membaca 0,3080 − 0,241 = 0,0670 V. Untuk setiap kolom berikutnya kita pakai hubungan yang sama, *E*sel = (0,5586 − 0,05916 pAg) V.

| pAg | 8,31 | 5,87 | 4,87 | 3,87 | 2,20 |
|---|---|---|---|---|---|
| *E*sel (V) | 0,067 | 0,211 | 0,270 | 0,330 | 0,428 |

**Memahami hasil.** Voltmeter memberi kurva pAg yang sama dengan Bab 10, hanya terbalik arahnya (potensial naik ketika pAg turun) dan berskala 59 mV per satuan pAg. Titik akhir dapat diambil dari titik belok kurva tanpa indikator warna apa pun, sehingga cara ini tetap bekerja dalam larutan keruh atau berwarna. Ini salah satu jawaban untuk pertanyaan sampel limbah gelap di Bab 10 (subbab 10.8).
:::

::: {.kuis}
**Kuis cepat 12.7**

(a) Potensial elektrode Ag/AgCl dalam Cl⁻ 0,0010 M terhadap SCE jika γ ≈ 1 dan potensial sambungan diabaikan? (b) Mengapa jembatan garam elektrode pembanding diisi KCl pekat, dan mengapa elektrode itu tidak baik dipakai untuk mengukur sampel yang mengandung Ag⁺ atau ion perklorat?
:::

## 12.8 Elektrode kaca dan pengukuran pH

**Elektrode kaca** yang kita celupkan ke dalam sampel berupa tabung yang ujungnya berbentuk bola berdinding kaca khusus setebal hanya 0,03–0,1 mm. Di balik dinding kaca terdapat larutan dengan pH tetap, biasanya HCl 0,1 M atau bufer berklorida, dan di dalam larutan itu tercelup elektrode Ag/AgCl.

Pada **elektrode kombinasi** yang lazim kita gunakan sekarang, elektrode kaca dan elektrode pembanding Ag/AgCl berada dalam satu badan. Jika kamu melihat cincin keramik di dekat bola kaca, di situlah larutan elektrode pembanding berhubungan dengan sampel melalui sambungan cair.

**Mengapa kaca merespons H⁺.** Kaca pH terbuat dari jaringan silikat dengan ion logam (Na⁺, Li⁺, Ca²⁺) di celahnya. Permukaan kaca yang terhidrasi membentuk lapisan gel setebal sekitar 10–100 nm dengan gugus ≡Si–O⁻ yang dapat mengikat H⁺. Permukaan luar bola bersentuhan dengan sampel, sedangkan permukaan dalam bersentuhan dengan larutan yang pH-nya tetap. Di masing-masing permukaan, H⁺ dari larutan bertukar dengan ion logam kaca sampai tercapai kesetimbangan. Jika aktivitas H⁺ di kedua larutan berbeda, jumlah muatan yang terikat pada kedua permukaan pun berbeda. Akibatnya timbul beda potensial melintasi membran, yang besarnya bergantung pada perbandingan aktivitas H⁺ di luar dan di dalam.

Bagian tengah kaca yang kering menghantarkan arus melalui Na⁺ atau Li⁺ yang berpindah dari celah ke celah; **H⁺ sendiri tidak menembus kaca**. Jadi, membran kaca bekerja seperti dua elektrode H⁺ yang saling berhadapan dan dihubungkan oleh penghantar ion logam.

Bayangkan kita memindahkan elektrode dari bufer pH 4 ke bufer pH 5. Aktivitas H⁺ di luar turun sepuluh kali, sementara larutan di dalam tetap sama. Dengan sambungan meter seperti di subbab 12.7, potensial ideal turun 59,16 mV. Untuk menyatakan seberapa dekat perubahan yang kita amati dengan nilai ideal, kita gunakan rasio β. Jika *E*sel ditulis dalam volt, hubungannya menjadi

$$E_\text{sel} = \text{konstanta} - \beta\,(0{,}05916)\,\text{pH} \quad (25\ ^\circ\text{C}) \qquad \text{(12.9)}$$

dengan β, **efisiensi elektrode**, biasanya 0,98–1,00 untuk elektrode yang terawat baik. Konstanta memuat potensial elektrode pembanding dalam dan luar, potensial sambungan cair, dan **potensial asimetri** (beda kecil antara permukaan dalam dan luar kaca yang berubah dengan umur dan perlakuan elektrode). Karena konstanta dan β tidak dapat diketahui dari teori dan berubah perlahan dari hari ke hari, **setiap elektrode harus dikalibrasi** dengan bufer yang pH-nya diketahui, sebaiknya setiap hari pemakaian.

::: {.ilmuwan}
**Jejak ilmuwan · Beckman dan kotak penguat**

Elektrode kaca sudah ditemukan jauh sebelum Arnold Beckman (1900–2004). Max Cremer mengamati beda potensial melintasi membran kaca tipis pada 1906, dan Fritz Haber bersama muridnya Zygmunt Klemensiewicz memakainya untuk titrasi asam–basa pada 1909, menunjukkan bahwa potensialnya mengikuti logaritma aktivitas proton. Hambatan bola kaca puluhan sampai ratusan megaohm, sehingga voltmeter biasa yang menarik sedikit arus saja membuat potensialnya runtuh. Beckman, yang pernah bekerja di laboratorium telepon Western Electric, memakai tabung hampa sebagai penguat yang hampir tidak menarik arus dari elektrode. Alat pertamanya, yang ia buat untuk sari lemon Glenn Joseph pada 1934, ditempatkan dalam kotak kayu dengan baterai di dalamnya. Ia lalu mendirikan perusahaan kecil di Pasadena dan memasarkannya.

*Pelajaran untuk kita:* penemuan kimia sering menunggu alat ukur yang tepat. Haber dan Klemensiewicz sudah memiliki elektrode yang benar; Beckman memberi cara membacanya tanpa mengganggunya. Ini juga pelajaran potensiometri secara umum: ukurlah potensial dengan arus yang praktis nol, kalau tidak yang kamu ukur bukan lagi potensial kesetimbangan.
:::

**Definisi operasional pH.** Aktivitas satu jenis ion tidak dapat diukur secara tersendiri tanpa konvensi tambahan, karena larutan selalu netral secara listrik. Karena itu, pH didefinisikan secara operasional: kita membandingkan sampel *X* dengan bufer baku *S* pada suhu yang sama. Jika β = 1 dan kontribusi sambungan tetap, pengurangan kedua bacaan dalam volt menghilangkan konstanta persamaan (12.9). Dengan *T* dalam kelvin, hasilnya

$$\text{pH}(X) = \text{pH}(S) + \frac{(E_S - E_X)\,F}{RT\ln 10}$$

Sebagai contoh, kita gunakan nilai pH latihan pada 25 °C sebesar 4,005 untuk kalium hidrogen ftalat 0,05 mol/kg, 6,865 untuk campuran fosfat dengan KH₂PO₄ dan Na₂HPO₄ masing-masing 0,025 mol/kg, serta 9,180 untuk boraks 0,01 mol/kg. Saat bekerja di laboratorium, gunakan nilai pada sertifikat bufer untuk suhu pengukuran. Satu bufer cukup untuk menetapkan konstanta, tetapi dengan dua bufer kita juga dapat mengukur kemiringan aktual, sehingga β tidak perlu diandaikan sama dengan satu.

::: {.contoh}
**Contoh 12.16 · Kalibrasi dua titik**

Elektrode kombinasi memberi +176,4 mV dalam bufer pH 4,005 dan +9,4 mV dalam bufer pH 6,865 (25 °C). Hitung kemiringan dan efisiensinya, lalu pH sampel yang memberi −112,3 mV.

**Rencana.** Ambil perubahan potensial dan perubahan pH dalam urutan bufer yang sama agar tandanya konsisten. Setelah kita tahu berapa milivolt perubahan per satuan pH, gunakan bufer yang paling dekat dengan sampel sebagai titik awal agar galat kemiringan berpengaruh sekecil mungkin.

**Perkiraan.** Selisih 167 mV untuk 2,86 satuan pH, sekitar 58 mV/pH. Dari bufer 6,865, sampel lebih rendah 122 mV, sekitar 2,1 satuan pH lebih tinggi: pH sekitar 8,95.

**Penyelesaian.** Dari bufer pertama ke bufer kedua, pH naik 2,860 dan potensial berubah sebesar 9,4 − 176,4 = −167,0 mV. Jadi, kemiringan *m* = −167,0/2,860 = **−58,39 mV per satuan pH**. Efisiensinya adalah rasio dua kemiringan, (−58,39)/(−59,16) × 100 % = **98,7 %**.

Dari bufer kedua ke sampel, perubahan potensialnya −112,3 − 9,4 = −121,7 mV. Kedua tanda negatif saling menghapus ketika kita menghitung perubahan pH. Jadi pH sampel = 6,865 + (−121,7)/(−58,39) = **8,95**.

**Memahami hasil.** Sampel berada di luar rentang kedua bufer, sehingga hasilnya bergantung pada anggapan bahwa kemiringan tetap sampai pH 9. Kalibrasi yang baik memakai dua bufer yang **mengapit** pH sampel (misalnya 6,865 dan 9,180 untuk sampel ini). Jika besar kemiringan jauh di bawah nilai ideal, periksa suhu dan kesegaran bufer, kebersihan serta hidrasi bola kaca, dan keadaan sambungan. Gunakan kriteria penerimaan metode atau petunjuk alat.
:::

**Sumber galat pengukuran pH.**

- **Galat alkali (galat natrium)** muncul pada pH sangat tinggi. [H⁺] begitu kecil sehingga Na⁺ (dan Li⁺, K⁺) ikut "terbaca" sebagai H⁺, dan pH yang terbaca terlalu **rendah** (Contoh 12.17).
- **Galat asam** muncul dalam asam sangat kuat (pH < 0,5). pH yang terbaca terlalu **tinggi**.
- **Potensial sambungan cair** dapat berbeda antara bufer kalibrasi dan sampel, terutama bila kekuatan ion sampel sangat berbeda, sampelnya suspensi, atau pelarutnya bukan air. Galatnya sekitar 0,01–0,02 satuan pH atau lebih.
- **Suhu** mengubah kemiringan, dari 54,2 mV/pH pada 0 °C menjadi 61,5 mV/pH pada 37 °C. pH bufer dan pH sampel juga berubah dengan suhu. pH meter hanya mengoreksi kemiringan dan tidak mengoreksi perubahan pH sampel.
- **Bufer kalibrasi yang tercemar** atau kedaluwarsa (bufer basa menyerap CO₂), dan **waktu kesetimbangan** yang terlalu pendek pada sampel encer atau tidak berbufer.

::: {.contoh}
**Contoh 12.17 · Galat natrium pada pH tinggi**

Respons elektrode kaca terhadap campuran H⁺ dan Na⁺ dapat ditulis seolah-olah aktivitasnya *a*H + *k*H,Na*a*Na, dengan *k*H,Na koefisien selektivitas (subbab 12.9). Untuk sebuah elektrode serbaguna, *k*H,Na = 10⁻¹². Berapa pH yang terbaca untuk larutan pH 12,50 dengan aktivitas Na⁺ sebesar 1,0? Anggap pH diatur terpisah dari kadar garam natrium.

**Rencana.** Ubah pH ke aktivitas H⁺ dahulu, karena kedua sumbangan harus dijumlahkan pada skala aktivitas, bukan pada skala pH. Baru sesudah itu kita ambil negatif logaritmanya.

**Perkiraan.** *a*H = 10⁻¹²·⁵ = 3 × 10⁻¹³; suku natrium 10⁻¹² × 1 = 10⁻¹², lebih besar. pH terbaca dekat 12, jauh di bawah 12,5.

**Penyelesaian.** Pada pH 12,50, aktivitas H⁺ hanya 3,16 × 10⁻¹³. Sumbangan Na⁺ pada respons elektrode setara dengan tambahan aktivitas H⁺ sebesar 1,0 × 10⁻¹². Jadi, aktivitas H⁺ yang tampak adalah 3,16 × 10⁻¹³ + 1,0 × 10⁻¹² = 1,32 × 10⁻¹². Negatif logaritma nilai ini memberi pH terbaca **11,88**. Dibandingkan dengan pH sebenarnya, galatnya 11,88 − 12,50 = −0,62 satuan pH.

**Memahami hasil.** Dalam sampel ini, rasio aktivitas Na⁺ terhadap H⁺ sekitar 3,16 × 10¹². Sesudah dikalikan dengan koefisien selektivitas sekecil 10⁻¹² pun, sumbangan natrium masih tiga kali sumbangan proton. Karena itu, untuk larutan basa berkadar natrium tinggi, pilih elektrode "pH tinggi" dengan kaca litium yang koefisien selektivitasnya terhadap natrium jauh lebih kecil, lalu periksa pengaruhnya pada komposisi sampel yang sesungguhnya.
:::

**Kompensasi suhu.** Besar kemiringan ideal elektrode sebanding dengan suhu mutlak, 0,1984*T* mV per satuan pH. Hampir semua elektrode pH dirancang sehingga garis kalibrasi pada berbagai suhu berpotongan di sekitar pH 7, **titik isopotensial**. Pengukur pH dengan kompensasi suhu otomatis (ATC) membaca suhu dengan sensor lalu mengganti kemiringan. Yang **tidak** dapat dikoreksinya adalah perubahan pH sampel sendiri karena suhu (kesetimbangan asam–basa dan *K*w bergantung suhu).

::: {.contoh}
**Contoh 12.18 · Mengukur pH pada 37 °C dengan kalibrasi 25 °C**

Sebuah pH meter dikalibrasi pada 25 °C dan tidak mempunyai kompensasi suhu. Elektrodenya ideal dengan titik isopotensial pH 7,00. Dua sampel diukur pada 37 °C: pH sebenarnya 4,00 dan 9,50. Berapa pH yang terbaca?

**Rencana.** Kita ukur semua selisih dari titik yang potensialnya tidak bergantung pada suhu, yaitu pH 7,00 pada model ini. Elektrode menghasilkan perubahan potensial dengan kemiringan 37 °C, tetapi meter membaginya dengan kemiringan 25 °C.

**Perkiraan.** Kemiringan sebenarnya 61,5 mV, sedangkan meter menganggap 59,2 mV: perbandingan 1,04. Jarak dari pH 7 dibaca 4 % terlalu jauh: 3 × 0,04 = 0,12 untuk sampel asam, 2,5 × 0,04 = 0,10 untuk sampel basa.

**Penyelesaian.** Kemiringan pada 37 °C = −59,16 × 310,15/298,15 = −61,54 mV per satuan pH. Pembagian dengan −59,16 mV per satuan pH memberi faktor positif. pH terbaca = 7,00 + (pH − 7,00) × 61,54/59,16. Sampel pH 4,00 terbaca **3,88** (−0,12); sampel pH 9,50 terbaca **9,60** (+0,10).

**Memahami hasil.** Kedua bacaan menjauh dari 7,00, dan galatnya makin besar makin jauh sampel dari titik isopotensial. Pada titik isopotensial sendiri, mengganti kemiringan tidak mengubah bacaan. Titik itu bergantung pada elektrode dan dapat bergeser dari pH 7. Kompensasi suhu memperhitungkan perubahan kemiringan, tetapi kita juga harus menggunakan pH bufer yang sesuai dengan suhunya. Jika sampel didinginkan sebelum diukur, tetapan kesetimbangan di dalam sampel pun dapat berubah, sehingga pH-nya memang berbeda. Karena itu, laporkan selalu suhu bersama hasil pengukuran pH.
:::

::: {.kuis}
**Kuis cepat 12.8**

(a) Berapa kemiringan teoretis elektrode pH pada 37 °C? (b) Potensial sambungan cair sampel pada 25 °C berbeda 1,5 mV dari bufer kalibrasi. Berapa besar galat pH yang ditimbulkannya untuk elektrode ideal?
:::
