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
**Contoh 14.4 · Didiamkan atau disentrifus?**

Endapan BaSO₄ (ρ = 4,5 g/cm³) terdiri dari partikel berdiameter 1 μm dalam air (ρ = 0,997 g/cm³, η = 0,89 × 10⁻³ Pa·s, *g* = 9,81 m/s²). (a) Berapa lama partikel itu mengendap 5 cm bila didiamkan? (b) Hitung RCF sentrifus dengan *r* = 10 cm pada 3000 rpm, dan waktu mengendap 5 cm di dalamnya.

**Perkiraan.** (a) *v* ≈ 2 × (0,5 × 10⁻⁶)² × 3500 × 10/(9 × 10⁻³) ≈ 2 × 10⁻⁶ m/s, jadi 5 cm memerlukan sekitar 25 000 s, beberapa jam. (b) RCF ≈ 10⁻⁵ × 10 × 9 × 10⁶ ≈ 1000; waktunya seribu kali lebih singkat, sekitar setengah menit.

**Penyelesaian.** (a) *v* = 2(0,5 × 10⁻⁶)²(4500 − 997)(9,81)/(9 × 0,89 × 10⁻³) = 2,15 × 10⁻⁶ m/s; *t* = 0,05/2,15 × 10⁻⁶ = 2,33 × 10⁴ s = **6,5 jam**. (b) RCF = 1,118 × 10⁻⁵ × 10 × 3000² = **1006**; *t* = 2,33 × 10⁴/1006 = **23 s**.

**Memahami hasil.** Inilah sebabnya endapan yang dicerna (Bab 7) jauh lebih mudah disaring: partikel yang tumbuh dari 1 μm menjadi 10 μm mengendap seratus kali lebih cepat. Partikel 0,1 μm memerlukan sekitar 27 hari untuk turun 5 cm dengan gaya berat, dan dalam praktik tidak pernah mengendap karena gerak Brown mengaduknya terus-menerus; partikel seperti ini adalah koloid, yang hanya dapat dipisahkan dengan sentrifus kecepatan tinggi, penggumpalan (koagulasi), atau penyaring membran.
:::

::: {.otak}
**Otak-atik: mengapa sentrifus tidak memisahkan larutan?**

Bila sentrifus 1000 *g* mengendapkan BaSO₄ dalam setengah menit, mengapa ion Ba²⁺ dan SO₄²⁻ yang terlarut tidak ikut terkumpul di dasar tabung? Coba masukkan ukuran ion (jari-jari sekitar 0,3 nm, termasuk selubung hidrasi) ke persamaan Stokes: kecepatannya jutaan kali lebih kecil dari partikel 1 μm, sedangkan gerak Brown ion menyebar jauh lebih cepat dari itu. Yang terjadi adalah **kesetimbangan sedimentasi**: konsentrasi sedikit lebih tinggi di dasar, tetapi jauh dari terpisah. Untuk memisahkan molekul besar (protein, DNA) dengan sentrifus, diperlukan ultrasentrifus sekitar 10⁵ *g*, dan bahkan di sana yang dimanfaatkan adalah perbedaan **laju** pengendapan, bukan pengendapan tuntas. Pertanyaan untukmu: mengapa laju sedimentasi protein dapat dipakai untuk memperkirakan massa molekulnya?
:::

**Ayakan.** Padatan kasar (tanah, bijih, bahan pangan) dipisahkan menurut ukuran butir dengan ayakan baku yang dinyatakan dengan nomor *mesh* (jumlah lubang per inci) atau ukuran lubang dalam μm. Pengayakan sering menjadi bagian penyiapan sampel (Bab 3): sampel tanah biasanya diayak lolos 2 mm sebelum dianalisis.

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
**Contoh 14.5 · Memisahkan Fe³⁺ dari Mg²⁺**

Larutan mengandung Fe³⁺ 0,010 M dan Mg²⁺ 0,010 M. (a) Tentukan jendela pH untuk mengendapkan Fe(OH)₃ tuntas tanpa mengendapkan Mg(OH)₂. (b) Apakah bufer NH₃ 0,10 M + NH₄Cl 1,0 M cocok? Bagaimana dengan NH₃ 1,0 M + NH₄Cl 0,10 M? (p*K*a NH₄⁺ 9,24.)

**Perkiraan.** Fe³⁺ tuntas sekitar pH 3, Mg²⁺ mulai sekitar pH 9,4. Jendela lebar, dari 3 sampai 9. Bufer dengan NH₄⁺ berlebih memberi pH di bawah p*K*a, sekitar 8.

**Penyelesaian.** (a) Fe³⁺ tuntas: pH = 14 + ⅓ log (2 × 10⁻³⁹/10⁻⁶) = **3,1**. Mg²⁺ mulai: pH = 14 + ½ log (7,1 × 10⁻¹²/0,010) = **9,4**. Jendela pH 3,1–9,4. (b) pH = 9,24 + log (0,10/1,0) = **8,24**: di dalam jendela, aman. Bufer kedua: pH = 9,24 + 1 = **10,24**: Mg(OH)₂ ikut mengendap.

**Memahami hasil.** Inilah alasan resep klasik selalu menyebut "tambahkan NH₄Cl, lalu NH₃": amonium klorida yang banyak menahan pH di bawah titik pengendapan magnesium. Jendela termodinamika sangat lebar, tetapi pemisahan nyata tidak sempurna karena alasan lain: endapan Fe(OH)₃ yang bergelatin dan luas permukaannya besar **menjerap** sebagian Mg²⁺ (kopresipitasi, Bab 7). Untuk hasil terbaik, endapan dilarutkan kembali dan diendapkan ulang: Mg yang terjerap kini berada dalam larutan yang jauh lebih encer, sehingga jumlah yang terjerap pada pengendapan kedua jauh lebih kecil.
:::

::: {.awas}
**Awas: jendela pH yang dihitung bukan jaminan**

Tabel pH pengendapan menganggap ion berada dalam keadaan yang dituliskan. Tiga hal sering menggagalkannya. **Oksidasi oleh udara**: Mn²⁺ dalam bufer amonia teroksidasi perlahan menjadi MnO(OH)₂ coklat yang mengendap jauh di bawah pH 8,6; Fe²⁺ menjadi Fe³⁺ dan mengendap di pH yang jauh lebih rendah. **Kompleks**: sitrat, tartrat, atau fluorida dalam sampel mencegah Fe(OH)₃ dan Al(OH)₃ mengendap sama sekali (inilah sebabnya pengompleks dipakai untuk penopengan). **Kopresipitasi**: endapan hidroksida yang bergelatin menyeret ion lain, bahkan ion yang secara termodinamika tidak mengendap; jumlah yang terseret dapat mencapai beberapa persen. Periksa pemisahan dengan uji perolehan kembali, jangan hanya dengan perhitungan.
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
**Contoh 14.6 · Memisahkan Cu dan Cd dari Zn dengan sulfida**

Larutan mengandung Cu²⁺, Cd²⁺, dan Zn²⁺, masing-masing 0,010 M, dan dijenuhkan dengan H₂S (0,10 M). (a) Pada pH 0,5, hitung [Cu²⁺] dan [Cd²⁺] yang tersisa, dan periksa apakah ZnS mengendap. (b) Ulangi pada pH 1,0. Pada pH mana pemisahan lebih baik?

**Perkiraan.** pH 0,5 memberi [S²⁻] ≈ 10⁻²¹. CuS (*K*sp ≈ 10⁻³⁵) tersisa sekitar 10⁻¹⁴ M; CdS (10⁻²⁶) sekitar 10⁻⁵ M, belum tuntas; ZnS (10⁻²²) memerlukan [S²⁻] sekitar 10⁻²⁰ untuk 0,01 M, jadi belum mengendap.

**Penyelesaian.** (a) [S²⁻] = 1,24 × 10⁻²²/10⁻¹ = 1,24 × 10⁻²¹ M. [Cu²⁺] = 6,3 × 10⁻³⁶/1,24 × 10⁻²¹ = **5,1 × 10⁻¹⁵ M**; [Cd²⁺] = 8,0 × 10⁻²⁷/1,24 × 10⁻²¹ = **6,5 × 10⁻⁶ M** (0,065 % tersisa, belum tuntas). Zn: *Q* = 0,010 × 1,24 × 10⁻²¹ = 1,24 × 10⁻²³ < *K*sp 2,5 × 10⁻²²; *Q*/*K*sp = 0,050, **tidak mengendap**. (b) pH 1,0: [S²⁻] = 1,24 × 10⁻²⁰; [Cd²⁺] = **6,5 × 10⁻⁷ M** (tuntas); Zn: *Q*/*K*sp = **0,50**, masih belum mengendap.

**Memahami hasil.** Pada pH 1,0 kadmium tuntas dan seng belum mengendap, tetapi cadangannya hanya dua kali: sedikit saja pH naik, atau sedikit lewat jenuh, ZnS mulai ikut mengendap. Pada pH 0,5 seng aman tetapi kadmium tidak tuntas. Inilah dilema klasik golongan II: keasaman harus dijaga dalam rentang sempit, dan dalam praktik larutan diencerkan selama pengendapan supaya keasaman turun perlahan. Karena *K*sp sulfida hanya tepat sampai orde besarnya (Lampiran B), angka-angka ini adalah panduan untuk memahami **arah** dan **kepekaan** pemisahan, bukan resep yang tepat.
:::

::: {.kuis}
**Kuis cepat 14.6**

(a) Berapa kali [S²⁻] berubah bila pH larutan H₂S jenuh naik dari 0,5 ke 2,5? (b) Apa keuntungan tioasetamida dibandingkan gas H₂S?
:::
