## 14.4 Pemisahan mekanis: penyaringan, sentrifugasi, ayakan

Pemisahan mekanis memisahkan fase yang **sudah** berbeda, misalnya endapan dari larutannya atau butiran kasar dari halus. Ia tidak membuat perbedaan baru, tetapi hampir setiap pemisahan kesetimbangan berakhir dengan satu langkah mekanis.

**Penyaringan.** Pilihan penyaring ditentukan oleh ukuran partikel dan oleh apa yang akan dilakukan dengan endapan:

- **Kertas saring kuantitatif** (bebas abu, sisa pembakaran sekitar 0,1 mg per lembar) untuk endapan yang dipijarkan: jenis cepat untuk endapan bergelatin seperti Fe(OH)₃ (menahan partikel sekitar 20–25 μm), sedang untuk kebanyakan endapan kristal (sekitar 8 μm), dan lambat untuk endapan halus seperti BaSO₄ (sekitar 2,5 μm).
- **Krus kaca masir** (*sintered glass*) dengan berbagai tingkat porositas, untuk endapan yang cukup dikeringkan pada 110–150 °C (AgCl, nikel dimetilglioksimat).
- **Krus porselen berpori** atau krus Gooch, untuk endapan yang dipijarkan pada suhu tinggi.
- **Penyaring membran** (selulosa asetat, nilon, PTFE) dengan pori tertentu. Pori 0,45 μm dipakai sebagai **definisi operasional** "terlarut" dalam analisis air: apa yang lolos dianggap terlarut, walaupun koloid halus ikut lolos. Pori 0,2 μm menahan bakteri.

**Sentrifugasi.** Partikel dalam cairan mengendap karena gaya berat, melawan gaya gesek cairan. Untuk bola kecil dengan jari-jari *a* dan kerapatan ρp dalam cairan berkerapatan ρf dan kekentalan η, kecepatan akhir menurut **hukum Stokes** adalah

$$v = \frac{2a^2(\rho_\text{p} - \rho_\text{f})\,g}{9\eta} \qquad \text{(14.4)}$$

Kecepatan sebanding dengan kuadrat ukuran: partikel sepuluh kali lebih kecil mengendap seratus kali lebih lambat. Sentrifus mengganti *g* dengan percepatan sentripetal *r*ω², yang biasanya dinyatakan sebagai **gaya sentrifugal relatif** (RCF), kelipatan *g*:

$$\text{RCF} = 1{,}118 \times 10^{-5}\, r\,N^2 \qquad \text{(14.5)}$$

dengan *r* jari-jari putaran dalam cm dan *N* kecepatan dalam putaran per menit (rpm). Karena RCF bergantung pada *r*, prosedur yang baik menyebutkan RCF (misalnya "1000 *g* selama 10 menit"), bukan rpm saja.

::: {.contoh}
**Contoh 14.5 · Didiamkan atau disentrifus?**

Endapan BaSO₄ (ρ = 4,5 g/cm³) terdiri dari partikel berdiameter 1 μm dalam air (ρ = 0,997 g/cm³, η = 0,89 × 10⁻³ Pa·s, *g* = 9,81 m/s²). (a) Berapa lama partikel itu mengendap 5 cm bila didiamkan? (b) Hitung RCF sentrifus dengan *r* = 10 cm pada 3000 rpm, dan waktu mengendap 5 cm di dalamnya.

**Perkiraan.** (a) *v* ≈ 2 × (0,5 × 10⁻⁶)² × 3500 × 10/(9 × 10⁻³) ≈ 2 × 10⁻⁶ m/s, jadi 5 cm memerlukan sekitar 25 000 s, beberapa jam. (b) RCF ≈ 10⁻⁵ × 10 × 9 × 10⁶ ≈ 1000; waktunya seribu kali lebih singkat, sekitar setengah menit.

**Penyelesaian.** (a) *v* = 2(0,5 × 10⁻⁶)²(4500 − 997)(9,81)/(9 × 0,89 × 10⁻³) = 2,15 × 10⁻⁶ m/s; *t* = 0,05/2,15 × 10⁻⁶ = 2,33 × 10⁴ s = **6,5 jam**. (b) RCF = 1,118 × 10⁻⁵ × 10 × 3000² = **1006**; *t* = 2,33 × 10⁴/1006 = **23 s**.

**Memahami hasil.** Inilah sebabnya endapan yang dicerna (Bab 7) jauh lebih mudah disaring: partikel yang tumbuh dari 1 μm menjadi 10 μm mengendap seratus kali lebih cepat. Partikel 0,1 μm memerlukan sekitar 27 hari untuk turun 5 cm dengan gaya berat, dan dalam praktik tidak pernah mengendap karena gerak Brown mengaduknya terus-menerus; partikel seperti ini adalah koloid, yang hanya dapat dipisahkan dengan sentrifus kecepatan tinggi, penggumpalan (koagulasi), atau penyaring membran.
:::

::: {.otak}
**Otak-atik: mengapa sentrifus tidak memisahkan larutan?**

Bila sentrifus 1000 *g* mengendapkan BaSO₄ dalam setengah menit, mengapa ion Ba²⁺ dan SO₄²⁻ yang terlarut tidak ikut terkumpul di dasar tabung? Coba masukkan ukuran ion (jari-jari sekitar 0,3 nm, termasuk selubung hidrasi) ke persamaan Stokes: kecepatannya jutaan kali lebih kecil dari partikel 1 μm, sedangkan gerak Brown ion menyebar jauh lebih cepat dari itu. Yang terjadi adalah **kesetimbangan sedimentasi**: konsentrasi sedikit lebih tinggi di dasar, tetapi jauh dari terpisah. Untuk memisahkan molekul besar (protein, DNA) dengan sentrifus, diperlukan ultrasentrifus sekitar 10⁵ *g*, dan bahkan di sana yang dimanfaatkan adalah perbedaan **laju** pengendapan, bukan pengendapan tuntas. Pertanyaan untukmu: mengapa laju sedimentasi protein dapat dipakai untuk memperkirakan massa molekulnya?
:::

**Kesetimbangan sedimentasi: di mana batas "mengendap".** Otak-atik di atas dapat dibuat kuantitatif. Partikel bermassa efektif *m*ef = ⁴⁄₃π*a*³(ρp − ρf) (massa dikurangi daya apung) ditarik ke bawah oleh gaya berat, sementara gerak Brown menyebarkannya ke atas. Setelah lama, kedua kecenderungan setimbang dan konsentrasi partikel berkurang secara eksponensial dengan ketinggian, persis seperti tekanan udara di atmosfer, *C*(*h*) = *C*(0) e^(−*h*/*H*), dengan **tinggi skala**

$$H = \frac{k_\text{B}T}{m_\text{ef}\,g} \qquad \text{(14.6)}$$

Bila *H* jauh lebih kecil dari tinggi cairan di dalam wadah, partikel praktis terkumpul di dasar: ia "mengendap". Bila *H* sebanding atau lebih besar dari tinggi cairan, partikel tersebar di seluruh cairan selamanya, berapa pun lama didiamkan. Karena *m*ef ∝ *a*³, batas itu sangat tajam terhadap ukuran.

::: {.contoh}
**Contoh 14.6 · Mengapa koloid tidak pernah mengendap?**

Partikel hidroksida besi (ρ = 3,8 g/cm³) dalam air 25 °C (ρ = 0,997 g/cm³, η = 0,89 mPa·s) berdiameter 10 nm, 100 nm, dan 450 nm. (a) Hitung tinggi skala sedimentasi masing-masing dengan gaya berat dan dengan sentrifus 10 000 *g*. (b) Hitung waktu partikel 100 nm dan 450 nm turun 3 cm menurut persamaan (14.4), dengan gaya berat dan dengan 10 000 *g*. (c) Apa artinya bagi besi "terlarut" yang ditentukan sesudah penyaringan 0,45 μm?

**Perkiraan.** *k*B*T* ≈ 4 × 10⁻²¹ J. Partikel 100 nm: *m*ef ≈ 4 × (5 × 10⁻⁸)³ × 2800 ≈ 1,4 × 10⁻¹⁸ kg, sehingga *H* ≈ 4 × 10⁻²¹/(1,4 × 10⁻¹⁸ × 10) ≈ 3 × 10⁻⁴ m, sepersekian milimeter. Partikel 10 nm seribu kali lebih ringan, sehingga *H* ≈ 30 cm, lebih tinggi dari tabung mana pun.

**Penyelesaian.** (a) *k*B*T* = 1,381 × 10⁻²³ × 298,15 = 4,12 × 10⁻²¹ J.

| Diameter | *H* (1 *g*) | *H* (10 000 *g*) |
|---|---|---|
| 10 nm | 0,29 m | 29 μm |
| 100 nm | 0,29 mm | 0,029 μm |
| 450 nm | 3,1 μm | 0,000 31 μm |

(b) Partikel 100 nm: *v* = 1,72 × 10⁻⁸ m/s; 3 cm memerlukan **20 hari** dengan gaya berat dan **175 s** pada 10 000 *g*. Partikel 450 nm: *v* = 3,48 × 10⁻⁷ m/s; **1,0 hari** dan **8,6 s**.

(c) Partikel 10 nm tidak pernah mengendap dengan gaya berat (*H* 29 cm), dan partikel 100 nm mengendap hanya setelah berminggu-minggu. Keduanya lolos penyaring 0,45 μm dan dihitung sebagai "terlarut".

**Memahami hasil.** Batas antara "larutan" dan "suspensi" tidak ditentukan oleh hukum alam yang tajam, tetapi oleh perbandingan *H* dengan ukuran wadah dan oleh kesabaran analis. Hasil (c) menjelaskan mengapa besi, aluminium, dan mangan "terlarut" dalam air sungai sering jauh di atas kelarutan termodinamika hidroksidanya: sebagian besar berupa koloid oksida yang lolos penyaring. Untuk membedakan keduanya diperlukan pemisahan yang lebih halus, misalnya ultrafiltrasi dengan pori beberapa nanometer, dan laporan harus selalu menyebut ukuran pori yang dipakai. Perhatikan juga bahwa sentrifus 10 000 *g* menurunkan *H* partikel 10 nm menjadi 29 μm: itulah sebabnya koloid dapat dipisahkan dengan sentrifus kecepatan tinggi, sedangkan ion (Otak-atik di atas) tidak.
:::

**Ayakan.** Padatan kasar (tanah, bijih, bahan pangan) dipisahkan menurut ukuran butir dengan ayakan baku yang dinyatakan dengan nomor *mesh* (jumlah lubang per inci) atau ukuran lubang dalam μm. Pengayakan sering menjadi bagian penyiapan sampel (Bab 3): sampel tanah biasanya diayak lolos 2 mm sebelum dianalisis.

**Mencuci endapan: matematika yang sama dengan ekstraksi.** Endapan yang sudah disaring tidak pernah kering; pori-porinya menahan sedikit larutan induk yang mengandung pengganggu. Pencucian mengencerkan larutan yang tertahan itu lalu membuangnya. Bila endapan menahan volume *V*r larutan dan dicuci dengan *V*c pencuci yang bercampur rata dengannya, fraksi pengganggu yang tersisa setelah satu kali pencucian adalah *V*r/(*V*r + *V*c), dan setelah *n* kali, (*V*r/(*V*r + *V*c))ⁿ. Bentuknya persis persamaan (14.9) dengan *D* = 1, dan kesimpulannya sama: **banyak kali sedikit lebih baik dari sekali banyak**. Ada dua syarat agar pencucian tidak merusak. Larutan pencuci tidak boleh melarutkan endapan (dipakai elektrolit yang mengandung ion sejenis atau zat yang menekan peptisasi, Bab 7), dan setiap porsi harus dibiarkan tiris sempurna sebelum porsi berikutnya ditambahkan.

::: {.contoh}
**Contoh 14.7 · Mencuci dengan 30 mL: sekali atau beberapa kali?**

Endapan di atas penyaring menahan 1,0 mL larutan induk yang mengandung pengotor 0,10 M. Bandingkan jumlah pengotor yang tersisa bila endapan dicuci dengan (a) 30 mL sekaligus, (b) 3 × 10 mL, (c) 6 × 5 mL. Anggap pencuci bercampur sempurna dengan larutan yang tertahan.

**Perkiraan.** Sekali 30 mL mengencerkan sekitar 31 kali: sisa sekitar 3 %. Tiga kali 10 mL: (1/11)³ ≈ 1/1300. Enam kali 5 mL: (1/6)⁶ ≈ 1/47 000.

**Penyelesaian.** Pengotor semula 0,10 mmol.

| Cara | Fraksi tersisa | Pengotor tersisa |
|---|---|---|
| 1 × 30 mL | 1/31 = 3,2 × 10⁻² | 3,2 × 10⁻³ mmol |
| 3 × 10 mL | (1/11)³ = 7,5 × 10⁻⁴ | 7,5 × 10⁻⁵ mmol |
| 6 × 5 mL | (1/6)⁶ = 2,1 × 10⁻⁵ | 2,1 × 10⁻⁶ mmol |

**Memahami hasil.** Dengan pencuci yang sama banyaknya, membaginya enam kali membuat endapan sekitar 1500 kali lebih bersih daripada sekali tuang. Kenyataannya tidak seideal ini: pencuci tidak bercampur sempurna dengan larutan di pori yang dalam, dan pengotor yang **terjerap** atau **terperangkap di dalam kristal** (Bab 7) tidak tercuci sama sekali. Pencucian hanya membersihkan permukaan dan pori; ia tidak menolong kopresipitasi di dalam kristal. Uji kebersihan cucian yang klasik, misalnya filtrat terakhir tidak lagi memberi kekeruhan dengan AgNO₃ bila pengotornya klorida, menguji tepat apa yang dapat diperbaiki pencucian.
:::

::: {.kuis}
**Kuis cepat 14.4**

(a) Hitung RCF sentrifus mikro dengan *r* = 8 cm pada 12 000 rpm. (b) Mengapa air yang disaring dengan penyaring 0,45 μm belum tentu hanya berisi zat terlarut?
:::

## 14.5 Pemisahan dengan pengendapan: mengatur pH dan pengendap

Pengendapan memisahkan ion yang membentuk endapan dari ion yang tidak. Untuk pemisahan (berbeda dengan gravimetri), endapan tidak perlu mempunyai komposisi tertentu; cukup bahwa satu kelompok ion mengendap **tuntas** dan kelompok lain **tidak mengendap sama sekali**. Biasanya "tuntas" berarti konsentrasi tersisa di bawah sekitar 10⁻⁶ M, atau di bawah 0,01 % dari konsentrasi awal.

**Hidroksida.** Banyak ion logam membentuk hidroksida yang sukar larut, dengan *K*sp yang sangat berbeda. Untuk M(OH)ₙ, hidroksida mulai mengendap bila [OH⁻]ⁿ[Mⁿ⁺] melampaui *K*sp, sehingga pH tempat suatu konsentrasi [Mⁿ⁺] tersisa adalah

$$\text{pH} = 14 + \frac{1}{n}\log\frac{K_\text{sp}}{[\text{M}^{n+}]}$$

Dengan *K*sp dari Lampiran B, untuk ion 0,010 M:

| Ion | Mulai mengendap (0,010 M) | Tuntas (10⁻⁶ M) |
|---|---|---|
| Fe³⁺ | pH 1,8 | pH 3,1 |
| Al³⁺ | pH 3,5 | pH 4,8 |
| Cr³⁺ | pH 4,6 | pH 5,9 |
| Cu²⁺ | pH 5,3 | pH 7,3 |
| Zn²⁺ | pH 7,2 | pH 9,2 |
| Fe²⁺ | pH 7,5 | pH 9,5 |
| Mn²⁺ | pH 8,6 | pH 10,6 |
| Mg²⁺ | pH 9,4 | pH 11,4 |

Angka-angka ini hanya perkiraan: *K*sp hidroksida bergantung pada umur endapan, dan banyak ion membentuk kompleks hidrokso yang larut. Tetapi urutannya dapat dipercaya. Dua ion dapat dipisahkan bila pH "tuntas" ion pertama berada di bawah pH "mulai" ion kedua, dengan cadangan.

Untuk menjaga pH di dalam jendela itu, dipakai **bufer**, bukan basa kuat. Bufer amonia–amonium klorida (pH 8–10) adalah klasik: ia mengendapkan Fe³⁺, Al³⁺, dan Cr³⁺ tuntas, sementara Mg²⁺ tetap larut dan Cu²⁺, Zn²⁺, Ni²⁺, serta Co²⁺ tertahan sebagai kompleks amina yang larut. Bufer asetat atau heksamina (pH 5–6) dipakai bila jendela lebih rendah diperlukan. Natrium hidroksida berlebih memisahkan Al dari Fe dengan cara lain: Al(OH)₃ **amfoter** dan larut kembali sebagai Al(OH)₄⁻, sedangkan Fe(OH)₃ tidak.

**Pengendap organik.** Dimetilglioksim (Ni²⁺ dalam amonia, Pd²⁺ dalam asam), 8-hidroksikuinolina (banyak logam, dengan selektivitas diatur pH), kupferon, dan natrium tetrafenilborat (K⁺, NH₄⁺) memberi selektivitas yang tidak dapat dicapai hidroksida atau sulfida (Bab 7).

::: {.contoh}
**Contoh 14.8 · Memisahkan Fe³⁺ dari Mg²⁺**

Larutan mengandung Fe³⁺ 0,010 M dan Mg²⁺ 0,010 M. (a) Tentukan jendela pH untuk mengendapkan Fe(OH)₃ tuntas tanpa mengendapkan Mg(OH)₂. (b) Apakah bufer NH₃ 0,10 M + NH₄Cl 1,0 M cocok? Bagaimana dengan NH₃ 1,0 M + NH₄Cl 0,10 M? (p*K*a NH₄⁺ 9,24.)

**Perkiraan.** Fe³⁺ tuntas sekitar pH 3, Mg²⁺ mulai sekitar pH 9,4. Jendela lebar, dari 3 sampai 9. Bufer dengan NH₄⁺ berlebih memberi pH di bawah p*K*a, sekitar 8.

**Penyelesaian.** (a) Fe³⁺ tuntas: pH = 14 + ⅓ log (2 × 10⁻³⁹/10⁻⁶) = **3,1**. Mg²⁺ mulai: pH = 14 + ½ log (7,1 × 10⁻¹²/0,010) = **9,4**. Jendela pH 3,1–9,4. (b) pH = 9,24 + log (0,10/1,0) = **8,24**: di dalam jendela, aman. Bufer kedua: pH = 9,24 + 1 = **10,24**: Mg(OH)₂ ikut mengendap.

**Memahami hasil.** Inilah alasan resep klasik selalu menyebut "tambahkan NH₄Cl, lalu NH₃": amonium klorida yang banyak menahan pH di bawah titik pengendapan magnesium. Jendela termodinamika sangat lebar, tetapi pemisahan nyata tidak sempurna karena alasan lain: endapan Fe(OH)₃ yang bergelatin dan luas permukaannya besar **menjerap** sebagian Mg²⁺ (kopresipitasi, Bab 7). Untuk hasil terbaik, endapan dilarutkan kembali dan diendapkan ulang: Mg yang terjerap kini berada dalam larutan yang jauh lebih encer, sehingga jumlah yang terjerap pada pengendapan kedua jauh lebih kecil.
:::

**Pengendapan ulang.** Jumlah ion lain yang ikut terseret endapan kira-kira sebanding dengan konsentrasinya di larutan saat endapan terbentuk. Bila pada pengendapan pertama 3 % Mg ikut terjerap pada Fe(OH)₃, endapan itu dilarutkan kembali dalam asam, dan sekarang larutan baru hanya mengandung 3 % Mg semula. Pengendapan kedua kembali menjerap sekitar 3 % dari Mg yang ada, sehingga yang terbawa tinggal 0,03 × 0,03 = 0,09 % dari Mg semula. Dengan sekali kerja tambahan, pengotoran turun lebih dari tiga puluh kali. Perlu dicatat, analit sendiri juga sedikit hilang setiap kali dilarutkan dan diendapkan ulang, sehingga dua kali biasanya cukup.

::: {.awas}
**Awas: jendela pH yang dihitung bukan jaminan**

Tabel pH pengendapan menganggap ion berada dalam keadaan yang dituliskan. Tiga hal sering menggagalkannya. **Oksidasi oleh udara**: Mn²⁺ dalam bufer amonia teroksidasi perlahan menjadi MnO(OH)₂ coklat yang mengendap jauh di bawah pH 8,6; Fe²⁺ menjadi Fe³⁺ dan mengendap di pH yang jauh lebih rendah. **Kompleks**: sitrat, tartrat, atau fluorida dalam sampel mencegah Fe(OH)₃ dan Al(OH)₃ mengendap sama sekali (inilah sebabnya pengompleks dipakai untuk penopengan). **Kopresipitasi**: endapan hidroksida yang bergelatin menyeret ion lain, bahkan ion yang secara termodinamika tidak mengendap; jumlah yang terseret dapat mencapai beberapa persen. Periksa pemisahan dengan uji perolehan kembali, jangan hanya dengan perhitungan.
:::

**Hidroksida amfoter: kelarutan yang punya minimum.** Al(OH)₃, Zn(OH)₂, Cr(OH)₃, Pb(OH)₂, dan Sn(OH)₂ larut lagi dalam basa kuat karena membentuk anion hidrokso, misalnya Al(OH)₃(s) + OH⁻ ⇌ Al(OH)₄⁻ dengan tetapan *K*₄ = *K*sp*β*₄. Kelarutan total adalah jumlah dua suku yang bergerak berlawanan arah terhadap pH:

$$S = [\text{Al}^{3+}] + [\text{Al(OH)}_4^-] = \frac{K_\text{sp}}{[\text{OH}^-]^3} + K_4[\text{OH}^-] \qquad \text{(14.7)}$$

(spesies hidrokso antara diabaikan). Suku pertama turun seribu kali setiap naik satu satuan pH; suku kedua naik sepuluh kali. Kelarutan paling kecil terjadi saat turunan *S* terhadap [OH⁻] nol, yaitu pada [OH⁻]⁴ = 3*K*sp/*K*₄. Pengendapan hidroksida amfoter dengan demikian mempunyai **jendela atas** selain jendela bawah, dan pH yang terlalu tinggi sama buruknya dengan pH yang terlalu rendah.

::: {.contoh}
**Contoh 14.9 · Memisahkan Al dari Fe dengan NaOH: seberapa basa?**

Larutan mengandung Al³⁺ dan Fe³⁺ masing-masing 0,010 M. Gunakan *K*sp Al(OH)₃ = 3 × 10⁻³⁴, log *β*₄ Al(OH)₄⁻ = 33,0, *K*sp Fe(OH)₃ = 2 × 10⁻³⁹, log *β*₄ Fe(OH)₄⁻ = 34,4. (a) Pada pH berapa Al(OH)₃ paling sukar larut, dan berapa kelarutannya? (b) Pada rentang pH berapa sedikitnya 99,9 % Al mengendap? (c) Di atas pH berapa seluruh Al larut kembali, dan berapa persen Fe ikut larut pada pH 13?

**Perkiraan.** *K*₄ = 3 × 10⁻³⁴ × 10³³ = 0,3. Minimum ada di tempat kedua suku sebanding, kira-kira 3 × 10⁻³⁴/[OH⁻]³ ≈ 0,3[OH⁻], sehingga [OH⁻]⁴ ≈ 10⁻³³, [OH⁻] ≈ 10⁻⁸, pH sekitar 6. Al larut kembali seluruhnya bila 0,3[OH⁻] ≈ 0,01, [OH⁻] ≈ 0,03, pH sekitar 12,5.

**Penyelesaian.** (a) [OH⁻] = (3 × 3 × 10⁻³⁴/0,3)^¼ = 7,4 × 10⁻⁹ M, **pH 5,9**; *S*min = **3,0 × 10⁻⁹ M** (sekitar 0,08 μg Al/L).

| pH | 4,0 | 7,0 | 9,0 | 12,0 | 13,0 |
|---|---|---|---|---|---|
| *S* (M) | 3,0 × 10⁻⁴ | 3,0 × 10⁻⁸ | 3,0 × 10⁻⁶ | 3,0 × 10⁻³ | 0,030 |

(b) 99,9 % mengendap berarti *S* ≤ 1,0 × 10⁻⁵ M. Batas bawah dari suku pertama: pH **4,5**; batas atas dari suku kedua: [OH⁻] = 10⁻⁵/0,3, pH **9,5**.

(c) Al larut seluruhnya bila *K*₄[OH⁻] ≥ 0,010, yaitu di atas **pH 12,5**. Untuk Fe, *K*₄ = 2 × 10⁻³⁹ × 10³⁴·⁴ = 5,0 × 10⁻⁵, sehingga pada pH 13 [Fe(OH)₄⁻] = 5,0 × 10⁻⁶ M, hanya **0,05 %** dari Fe.

**Memahami hasil.** Hasil (c) adalah dasar kuantitatif resep "NaOH berlebih memisahkan Al dari Fe": dengan NaOH 0,1 M, Al masuk ke larutan dan Fe tinggal dalam endapan, karena *K*₄ keduanya berbeda empat ribu kali. Hasil (b) memberi peringatan sebaliknya untuk Contoh 14.8: bufer amonia dengan pH 10,24 (bufer kedua) bukan hanya mengendapkan Mg(OH)₂, tetapi juga melarutkan kembali sekitar 5 × 10⁻⁵ M Al, yaitu 0,5 % dari 0,010 M. Kesalahan sebesar itu cukup untuk gravimetri Al yang teliti. Resep klasik gravimetri Al(OH)₃ memang menyebut "tambahkan amonia sampai metil merah tepat berubah warna", sekitar pH 6, tepat di dasar kurva kelarutan ini. Angka-angka di atas hanya perkiraan: *K*sp dan *β*₄ hidroksida aluminium bergantung pada bentuk kristal (gibsit, bayerit, endapan amorf yang baru), tetapi letak minimum di sekitar pH 6 dan kenaikan tajam di kedua sisinya berlaku umum.
:::

::: {.kuis}
**Kuis cepat 14.5**

(a) Dari tabel, dapatkah Cu²⁺ dipisahkan dari Zn²⁺ sebagai hidroksida? Hitung jendelanya. (b) Mengapa NaOH berlebih dapat memisahkan Al³⁺ dari Fe³⁺?
:::

## 14.6 Pengendapan sulfida dan hidroksida yang terkendali

Di subbab 6.3 kita melihat bahwa konsentrasi ion sulfida dalam larutan H₂S jenuh (sekitar 0,10 M) diatur oleh pH:

$$[\text{S}^{2-}] = \frac{K_\text{a1}K_\text{a2}[\text{H}_2\text{S}]}{[\text{H}^+]^2} = \frac{1{,}24 \times 10^{-22}}{[\text{H}^+]^2}$$

memakai konvensi Lampiran B. Satu satuan pH mengubah [S²⁻] seratus kali, sehingga pH adalah "kenop" yang sangat peka untuk memilih sulfida mana yang mengendap. Dengan cara yang sama seperti hidroksida, pH tempat ion 0,010 M mulai mengendap dan tempat ia tinggal 10⁻⁶ M dapat dihitung:

| Sulfida | Mulai (0,010 M) | Tuntas (10⁻⁶ M) |
|---|---|---|
| CuS | pH < 0 (selalu) | pH < 0 (selalu) |
| PbS | pH −1,6 | pH 0,4 |
| CdS | pH −1,1 | pH 0,9 |
| ZnS (segar) | pH 1,2 | pH 3,2 |
| CoS (α) | pH 1,8 | pH 3,8 |
| NiS (α) | pH 2,7 | pH 4,7 |
| FeS | pH 3,4 | pH 5,4 |
| MnS (merah muda) | pH 5,7 | pH 7,7 |

Inilah dasar kuantitatif pembagian golongan kation pada Bab 6: golongan II (Cu, Pb, Cd, Bi, Hg) diendapkan sebagai sulfida dalam HCl sekitar 0,3 M (pH sekitar 0,5), sedangkan Zn, Co, Ni, Fe, dan Mn baru mengendap dalam suasana basa amonia (golongan III).

Dalam praktik, sulfida sering diendapkan dari larutan **homogen**: tioasetamida (CH₃CSNH₂) yang dipanaskan melepaskan H₂S perlahan dan merata di seluruh larutan. Endapan yang terbentuk lebih kasar dan lebih murni, dan bau serta racun gas H₂S jauh berkurang.

Pengendapan hidroksida pun dapat dikendalikan dengan cara serupa: **urea** yang dipanaskan terhidrolisis perlahan menjadi NH₃ dan CO₂, sehingga pH naik merata dan perlahan. Endapan hidroksida yang terbentuk dengan cara ini lebih padat dan menjerap lebih sedikit ion lain dari endapan yang dibuat dengan menuang amonia.

::: {.contoh}
**Contoh 14.10 · Memisahkan Cu dan Cd dari Zn dengan sulfida**

Larutan mengandung Cu²⁺, Cd²⁺, dan Zn²⁺, masing-masing 0,010 M, dan dijenuhkan dengan H₂S (0,10 M). (a) Pada pH 0,5, hitung [Cu²⁺] dan [Cd²⁺] yang tersisa, dan periksa apakah ZnS mengendap. (b) Ulangi pada pH 1,0. Pada pH mana pemisahan lebih baik?

**Perkiraan.** pH 0,5 memberi [S²⁻] ≈ 10⁻²¹. CuS (*K*sp ≈ 10⁻³⁵) tersisa sekitar 10⁻¹⁴ M; CdS (10⁻²⁶) sekitar 10⁻⁵ M, belum tuntas; ZnS (10⁻²²) memerlukan [S²⁻] sekitar 10⁻²⁰ untuk 0,01 M, jadi belum mengendap.

**Penyelesaian.** (a) [S²⁻] = 1,24 × 10⁻²²/10⁻¹ = 1,24 × 10⁻²¹ M. [Cu²⁺] = 6,3 × 10⁻³⁶/1,24 × 10⁻²¹ = **5,1 × 10⁻¹⁵ M**; [Cd²⁺] = 8,0 × 10⁻²⁷/1,24 × 10⁻²¹ = **6,5 × 10⁻⁶ M** (0,065 % tersisa, belum tuntas). Zn: *Q* = 0,010 × 1,24 × 10⁻²¹ = 1,24 × 10⁻²³ < *K*sp 2,5 × 10⁻²²; *Q*/*K*sp = 0,050, **tidak mengendap**. (b) pH 1,0: [S²⁻] = 1,24 × 10⁻²⁰; [Cd²⁺] = **6,5 × 10⁻⁷ M** (tuntas); Zn: *Q*/*K*sp = **0,50**, masih belum mengendap.

**Memahami hasil.** Pada pH 1,0 kadmium tuntas dan seng belum mengendap, tetapi cadangannya hanya dua kali: sedikit saja pH naik, atau sedikit lewat jenuh, ZnS mulai ikut mengendap. Pada pH 0,5 seng aman tetapi kadmium tidak tuntas. Inilah dilema klasik golongan II: keasaman harus dijaga dalam rentang sempit, dan dalam praktik larutan diencerkan selama pengendapan supaya keasaman turun perlahan. Karena *K*sp sulfida hanya tepat sampai orde besarnya (Lampiran B), angka-angka ini adalah panduan untuk memahami **arah** dan **kepekaan** pemisahan, bukan resep yang tepat.
:::

**Termodinamika bukan satu-satunya penentu.** Dua gejala pada pengendapan sulfida memperlihatkan bahwa kinetika ikut menentukan. Yang pertama adalah **pengendapan susulan** (*post-precipitation*). ZnS seharusnya tidak mengendap pada pH 0,5, tetapi bila endapan CuS atau HgS dibiarkan lama bersama larutan berisi Zn²⁺ dan H₂S, ZnS perlahan terbentuk **di permukaan** endapan itu. Larutan sebetulnya sedikit lewat jenuh terhadap ZnS, tetapi ZnS sulit membentuk inti kristal sendiri. Permukaan sulfida lain menyediakan tempat tumbuh. Cara mencegahnya sederhana: saring segera setelah pengendapan selesai, jangan dicerna lama. Yang kedua adalah sulfida yang berubah setelah terbentuk. NiS dan CoS tidak mengendap dalam HCl 0,3 M, tetapi setelah diendapkan dalam suasana basa dan didiamkan, keduanya tidak lagi larut dalam HCl encer. Bentuk α yang mula-mula terbentuk berubah menjadi bentuk yang jauh lebih sukar larut. Tabel *K*sp di atas berlaku untuk bentuk segar; endapan tua mengikuti aturan lain.

**Selektivitas dengan pengompleks.** pH bukan satu-satunya kenop. Ion yang sulfidanya sama-sama sukar larut dapat dipisahkan dengan **menopeng** salah satunya. Contoh klasiknya adalah Cu dan Cd. Dalam larutan amonia dengan sianida berlebih, tembaga direduksi menjadi Cu(I) dan terikat sangat kuat sebagai Cu(CN)₄³⁻, sehingga [Cu⁺] bebas terlalu kecil untuk membentuk Cu₂S. Kompleks sianida kadmium jauh lebih lemah, sehingga H₂S tetap mengendapkan CdS kuning. Gagasan yang sama, yaitu memakai *K*f untuk menurunkan konsentrasi ion bebas di bawah batas *K*sp, sudah kita kenal dari subbab 11.9; di sini ia dipakai untuk pemisahan, bukan untuk titrasi.

::: {.kuis}
**Kuis cepat 14.6**

(a) Berapa kali [S²⁻] berubah bila pH larutan H₂S jenuh naik dari 0,5 ke 2,5? (b) Apa keuntungan tioasetamida dibandingkan gas H₂S?
:::
