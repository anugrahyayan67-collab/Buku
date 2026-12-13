## 14.7 Penguapan, sublimasi, dan pembentukan zat atsiri

Bila analit atau pengganggu dapat diubah menjadi zat yang mudah menguap, pemisahan menjadi sangat bersih: gas meninggalkan larutan atau padatan dengan sendirinya, tanpa penyaringan. Ada dua arah pemakaian:

- **Pengganggu diuapkan dan dibuang.** Silikat dalam batuan dihilangkan sebagai SiF₄ dengan HF dan H₂SO₄; asam berlebih (HCl, HNO₃) diusir dengan penguapan hampir kering; karbonat diusir sebagai CO₂; amonium diusir dengan pemanasan dalam basa.
- **Analit diuapkan dan ditangkap.** Amonia dari sampel Kjeldahl didistilasi ke dalam asam borat atau asam baku (Bab 15); karbonat ditentukan dari CO₂ yang diserap atau dari kehilangan massa; boron diusir sebagai trimetil borat B(OCH₃)₃; arsen, antimon, dan timah sebagai klorida atau bromida atsiri; arsen dan selenium sebagai hidrida (AsH₃, H₂Se) dalam spektrometri hidrida; raksa sebagai uap atom.

**Pelucutan dengan gas: menguapkan tanpa memanaskan.** Zat organik atsiri dalam air (benzena, kloroform, trikloroetilena) atau uap raksa hasil reduksi Hg²⁺ oleh SnCl₂ dapat diusir dengan **mengalirkan gelembung gas pembawa** (misalnya N₂ atau He yang sesuai dengan sistem) melewati larutan. Setiap gelembung yang keluar membawa uap zat dengan konsentrasi yang setimbang dengan larutan menurut hukum Henry (Bab 15). Tulis tetapan Henry dalam bentuk tak berdimensi, *H*cc = *C*gas/*C*cair. Bila gelembung setimbang dan volume cairan *V*c tetap, gas sebanyak d*V*g membawa *H*cc*C* d*V*g mol zat, sehingga *V*c d*C* = −*H*cc*C* d*V*g, dan setelah volume gas total *V*g

$$\frac{C}{C_0} = \exp\left(-\frac{H_\text{cc}\,V_\text{g}}{V_\text{c}}\right) \qquad \text{(14.8)}$$

Bentuknya sama dengan limit ekstraksi tak terhingga kali dengan volume sangat kecil pada Otak-atik subbab 14.9: pelucutan adalah "ekstraksi" ke dalam fase gas yang terus diperbarui. Gas yang keluar lalu dilewatkan ke perangkap sorben (atau, untuk raksa, langsung ke sel absorpsi atom). Cara ini disebut **purge-and-trap** untuk senyawa organik atsiri dan **uap dingin** untuk raksa.

::: {.contoh}
**Contoh 14.11 · Siapa yang terlucuti?**

Misalkan sampel air 5,00 mL dilucuti dengan helium 40 mL/menit selama 11 menit. Untuk latihan ini, gunakan nilai pendekatan rasio konsentrasi gas terhadap cairan pada 25 °C berikut. benzena 0,23; kloroform 0,15; metil *tert*-butil eter (MTBE) 0,024; nitrobenzena 0,000 98. (a) Berapa fraksi masing-masing yang tersisa di air? (b) Berapa lama pelucutan diperlukan agar 99 % MTBE terambil?

**Perkiraan.** *V*g/*V*c = 440/5 = 88. Benzena: eksponen 0,23 × 88 ≈ 20, sisa e⁻²⁰ ≈ 10⁻⁹. MTBE: eksponen 2,1, sisa sekitar 12 %. Nitrobenzena: eksponen 0,09, hampir semuanya tersisa.

**Penyelesaian.** (a) *V*g = 440 mL.

| Zat | *H*cc*V*g/*V*c | Fraksi tersisa | Terambil |
|---|---|---|---|
| Benzena | 20,2 | 1,6 × 10⁻⁹ | ≈ 100 % |
| Kloroform | 13,2 | 1,9 × 10⁻⁶ | ≈ 100 % |
| MTBE | 2,11 | 0,121 | 88 % |
| Nitrobenzena | 0,086 | 0,917 | 8 % |

(b) 0,01 = exp(−0,024*V*g/5,00), sehingga *V*g = 5,00 ln 100/0,024 = 959 mL, yaitu **24 menit** pada 40 mL/menit.

**Memahami hasil.** Mengapa MTBE baru terambil sekitar 88 % walaupun volume gas 88 kali volume air? Setiap gelembung yang lewat membawa zat lebih sedikit karena konsentrasi dalam air terus turun. Yang menentukan fraksi terambil ialah hasil kali *H*cc dengan perbandingan volume gas terhadap volume air. Angka ini juga bergantung pada suhu melalui *H*cc. Hasil model menyatakan bagian yang meninggalkan air. Untuk mengetahui berapa banyak yang terukur, periksa pula penangkapan, pelepasan kembali, serta respons alat dengan standar yang diperlakukan seperti sampel.
:::

::: {.otak}
**Otak-atik · Bisakah zat dengan rasio kecil ikut terambil?**

Pertahankan volume sampel 5,00 mL dan volume gas 440 mL. Misalkan *H*cc = 0,009. Besar eksponennya hanya 0,792, tetapi fraksi terambil sudah 1 − exp(−0,792) = 0,547 atau **54,7 %**. Bila volume gas dilipatduakan, fraksi yang tersisa menjadi kuadrat fraksi semula. Kamu bisa memeriksa modelnya dengan dua batas sederhana. Tanpa aliran gas, seluruh analit tetap di air. Bila volume gas terus bertambah dan *H*cc positif, fraksi tersisa mendekati nol.
:::

![Gambar 14.1 Garis vertikal menandai rasio volume 88. Pada garis yang sama, tiga nilai tetapan memberi tiga perolehan teoretis. Ikuti satu kurva ke kanan untuk melihat akibat menambah volume gas.](fig/terambil.png)

**Pengabuan.** Untuk menganalisis unsur logam dalam bahan organik (pangan, tumbuhan, jaringan), bahan organiknya harus dihilangkan lebih dahulu: karbon, hidrogen, dan nitrogen diubah menjadi gas. **Pengabuan kering** dilakukan dalam tanur pada 450–550 °C; sederhana dan dapat menampung sampel besar, tetapi unsur yang atsiri (Hg, As, Se, sebagian Cd dan Pb) dapat hilang. **Pengabuan basah** atau **destruksi** memakai asam pengoksidasi (HNO₃, dengan H₂SO₄, H₂O₂, atau HClO₄) pada suhu lebih rendah; kini sering dilakukan dalam bejana tertutup yang dipanaskan gelombang mikro, sehingga unsur atsiri tidak lolos. Asam perklorat panas dengan bahan organik dapat meledak, sehingga selalu didahului HNO₃ dan hanya dipakai di lemari asam khusus.

**Sublimasi.** Beberapa padatan berubah langsung menjadi gas di bawah titik lelehnya pada tekanan biasa atau rendah: iodin, naftalena, kafein, asam benzoat. Sublimasi memisahkan mereka dari pengotor yang tidak atsiri dan sering memberi kristal yang sangat murni.

::: {.contoh}
**Contoh 14.12 · Silika dengan penguapan HF**

Silika tak murni yang diperoleh dari 1,0000 g batuan dipijarkan dalam krus platina: krus + silika tak murni 20,4562 g, krus kosong 19,9874 g. Setelah diberi HF dan beberapa tetes H₂SO₄, diuapkan, dan dipijarkan lagi, massanya 19,9986 g. Hitung % SiO₂.

**Perkiraan.** Silika tak murni sekitar 0,47 g; sisa sesudah HF sekitar 0,011 g. SiO₂ murni sekitar 0,46 g, jadi sekitar 46 %.

**Penyelesaian.** Silika tak murni = 20,4562 − 19,9874 = 0,4688 g. Sisa = 19,9986 − 19,9874 = 0,0112 g. SiO₂ = 0,4688 − 0,0112 = 0,4576 g → **45,76 %**.

**Memahami hasil.** Analisis ini mengukur silika dari **apa yang hilang** (SiO₂ + 4HF → SiF₄↑ + 2H₂O), bukan dari apa yang tertinggal, sehingga pengotor yang ikut mengendap bersama silika (oksida Fe, Al, Ti) tidak mengganggu, asalkan massanya sama sebelum dan sesudah HF. H₂SO₄ ditambahkan justru untuk menjamin syarat itu: tanpa asam sulfat, sebagian oksida logam dapat berubah menjadi fluorida yang atsiri atau berbeda massanya. Krus platina diperlukan karena HF melarutkan kaca dan porselen.
:::

**Memilih cara menghilangkan bahan organik.** Pilihan antara pengabuan kering dan destruksi basah adalah contoh baik cara menimbang untung-rugi. Pengabuan kering hampir tidak memakai pereaksi, sehingga blankonya rendah dan sampelnya dapat besar (puluhan gram), hal yang penting untuk unsur renik. Kelemahannya, suhu tinggi menguapkan unsur atsiri, dan sebagian unsur dapat terikat ke dinding krus atau membentuk silikat yang sukar larut kembali. Destruksi basah bekerja pada suhu lebih rendah dan dalam bejana tertutup tidak ada yang lolos, tetapi memakai asam dalam jumlah besar, sehingga kemurnian asam menentukan blanko, dan jumlah sampelnya terbatas (biasanya di bawah 1 g per bejana). Untuk raksa, hanya destruksi basah dalam bejana tertutup yang aman. Untuk kalsium dan magnesium dalam pangan, pengabuan kering sudah sangat memadai dan bahkan menjadi dasar parameter mutu tersendiri, yaitu **kadar abu**.

::: {.contoh}
**Contoh 14.13 · Kadar abu tepung terigu**

Krus porselen yang sudah dipijarkan sampai bobot tetap: 25,4312 g. Krus + tepung: 30,4318 g. Setelah diarangkan perlahan di atas pembakar, lalu dipijarkan di tanur 550 °C sampai abu putih keabu-abuan dan bobot tetap, krus + abu: 25,4583 g. Hitung kadar abu.

**Perkiraan.** Sampel sekitar 5,0 g; abu sekitar 27 mg; kadar sekitar 0,54 %.

**Penyelesaian.** Sampel = 30,4318 − 25,4312 = 5,0006 g. Abu = 25,4583 − 25,4312 = 0,0271 g. Kadar abu = 0,0271/5,0006 × 100 = **0,54 %**.

**Memahami hasil.** Kadar abu mengukur mineral total sebagai oksida, karbonat, dan fosfat yang tertinggal. Pada tepung terigu angka ini dipakai sebagai petunjuk **tingkat ekstraksi** penggilingan: lapisan dedak kaya mineral, sehingga tepung yang lebih banyak membawa dedak berkadar abu lebih tinggi. Tiga hal kecil menentukan mutu hasil. Pengarangan harus perlahan, karena sampel yang langsung dimasukkan ke tanur panas dapat menyala dan memercikkan partikel. Abu yang masih hitam berarti karbon belum habis, sehingga perlu dibasahi sedikit air atau HNO₃ lalu dipijarkan lagi. Suhu di atas sekitar 600 °C mulai menguapkan sebagian klorida alkali, sehingga kadar abu menjadi terlalu rendah. Dengan 0,0271 g abu dan ketidakpastian penimbangan sekitar ±0,2 mg, ketidakpastian relatifnya sekitar 1 %: sampel 5 g dipilih justru supaya abunya cukup banyak untuk ditimbang.
:::

::: {.kuis}
**Kuis cepat 14.7**

(a) Unsur apa saja yang berisiko hilang pada pengabuan kering, dan cara apa yang lebih aman? (b) Mengapa krus porselen tidak dapat dipakai untuk penguapan HF?
:::

## 14.8 Pemisahan sebagai pemekatan

Sering analit tidak terganggu, tetapi **terlalu encer** untuk diukur. Timbal dalam air minum pada beberapa μg/L berada di bawah batas deteksi banyak alat; pestisida dalam sungai dalam ng/L. Pemisahan yang memindahkan analit dari volume besar ke volume kecil sekaligus **memekatkan**nya. **Faktor pemekatan** adalah

$$F = R_\text{A}\,\frac{V_\text{sampel}}{V_\text{akhir}}$$

dan batas deteksi metode (dalam sampel) adalah batas deteksi alat dibagi *F*.

Cara-cara pemekatan yang umum:

- **Penguapan** pelarut: sederhana tetapi ikut memekatkan semua garam matriks.
- **Kopresipitasi dengan pengumpul**: sedikit pengendap pembawa (misalnya Fe(OH)₃ atau Al(OH)₃) diendapkan dalam sampel besar, dan analit renik ikut terseret ke dalam endapan; endapan dilarutkan dalam volume kecil asam. Gejala yang merugikan pada gravimetri (Bab 7) di sini menjadi alat.
- **Ekstraksi cair–cair** ke volume pelarut organik yang kecil (Bab 16).
- **Ekstraksi fase padat** (SPE): sampel dialirkan melalui kartrid berisi sorben yang menahan analit, lalu analit dielusi dengan sedikit pelarut (Bab 16).
- **Pertukaran ion**: logam renik ditahan resin kelat lalu dielusi dengan asam (Bab 17).

::: {.contoh}
**Contoh 14.14 · Timbal dalam air minum**

Alat yang tersedia mempunyai batas deteksi Pb 5 μg/L dalam larutan ukur. Sebanyak 1,000 L air dipekatkan dengan kopresipitasi pada Fe(OH)₃, endapan dilarutkan dan diencerkan menjadi 10,00 mL, dengan perolehan kembali 95 %. (a) Hitung faktor pemekatan dan batas deteksi metode. (b) Dapatkah metode ini memeriksa kepatuhan terhadap batas Pb 10 μg/L?

**Perkiraan.** Volume turun 100 kali, kehilangan 5 %: *F* ≈ 95, batas deteksi sekitar 0,05 μg/L.

**Penyelesaian.** (a) *F* = 0,95 × 1000/10,00 = **95**; batas deteksi metode = 5/95 = **0,053 μg/L**. (b) Ya. Tanpa pemekatan, batas deteksi (5 μg/L) terlalu dekat dengan batas 10 μg/L untuk penilaian yang dapat dipercaya; sesudah pemekatan, sampel pada 10 μg/L memberi 950 μg/L dalam larutan ukur, jauh di atas batas deteksi dan batas penentuan alat.

**Memahami hasil.** Pemekatan menurunkan batas deteksi, tetapi tidak gratis: kontaminasi dari pereaksi (besi, asam) dan wadah ikut dipekatkan, sehingga **blanko** menjadi sangat penting, dan *R*A harus diukur karena kesalahan kecil di sini terbawa ke hasil akhir. Batas deteksi metode yang sebenarnya sering ditentukan oleh variasi blanko, bukan oleh alat.
:::

**Batas deteksi metode sesudah pemekatan.** Contoh 14.14 memberi batas deteksi metode 0,053 μg/L dengan membagi batas deteksi alat dengan *F*. Itu hanya benar bila blanko prosedur bersih. Pada analisis renik yang sebenarnya, besi, asam, air, dan wadah membawa sedikit timbal, dan jumlah itu berubah-ubah dari satu blanko ke blanko lain. Batas deteksi metode yang jujur dihitung dari **simpangan baku blanko prosedur**, yaitu blanko yang menjalani seluruh langkah pemekatan, bukan dari blanko alat.

::: {.contoh}
**Contoh 14.15 · Ketika blanko, bukan alat, yang membatasi**

Pada prosedur Contoh 14.14, tujuh blanko prosedur (1 L air murni yang dipekatkan dengan cara sama) memberi Pb dalam larutan ukur rata-rata 4,0 μg/L dengan simpangan baku 3,0 μg/L. (a) Hitung batas deteksi metode memakai 3*s* blanko. (b) Bandingkan dengan 0,053 μg/L dari Contoh 14.14. (c) Berapa yang harus dikurangkan dari hasil setiap sampel?

**Perkiraan.** 3 × 3 = 9 μg/L dalam larutan ukur, hampir dua kali batas deteksi alat; dibagi 95 ≈ 0,09 μg/L.

**Penyelesaian.** (a) Batas deteksi dalam larutan ukur = 3 × 3,0 = 9,0 μg/L; dalam sampel = 9,0/95 = **0,095 μg/L**. (b) Hampir dua kali lebih buruk dari perkiraan yang hanya memakai alat (0,053 μg/L). (c) Blanko rata-rata setara 4,0/95 = **0,042 μg/L** dalam sampel, dan nilai ini dikurangkan dari setiap hasil.

**Memahami hasil.** Membeli alat yang sepuluh kali lebih peka tidak akan menurunkan batas deteksi metode ini sama sekali, karena yang membatasi adalah **variasi kontaminasi**. Perbaikannya ada di tempat lain: asam yang lebih murni, wadah yang dicuci asam, pengendap pembawa dengan Pb lebih sedikit, dan ruang kerja yang bersih. Ini pelajaran umum analisis renik: setelah pemekatan, musuh utama analis bukan lagi alat yang kurang peka, tetapi timbal, seng, atau besi yang masuk dari lingkungannya sendiri.
:::

::: {.kuis}
**Kuis cepat 14.8**

(a) Berapa volume sampel yang harus dipekatkan ke 5,00 mL (*R*A = 0,90) agar batas deteksi metode 0,10 μg/L dengan alat yang batas deteksinya 2,0 μg/L? (b) Mengapa blanko menjadi lebih penting setelah pemekatan?
:::

## 14.9 Satu gambaran untuk semua pemisahan: kesetimbangan dan perpindahan

Kebanyakan pemisahan kimia mempunyai pola yang sama: zat terbagi antara **dua fase** sampai setimbang, lalu kedua fase dipisahkan secara mekanis. Padat–cair (pengendapan, kristalisasi, sorpsi), cair–cair (ekstraksi), uap–cair (distilasi), resin–larutan (pertukaran ion). Pembagian itu dinyatakan dengan **nisbah distribusi**

$$D = \frac{C_2}{C_1}$$

yaitu konsentrasi total zat di fase 2 dibagi konsentrasi totalnya di fase 1 pada kesetimbangan. Bila volume kedua fase *V*₁ dan *V*₂, fraksi zat yang tetap di fase 1 setelah satu kali kesetimbangan adalah

$$q = \frac{V_1}{V_1 + D V_2}, \qquad q_n = q^n \qquad \text{(14.9)}$$

dengan *qₙ* fraksi yang tersisa setelah *n* kali kesetimbangan dengan fase 2 yang baru. Persamaan sederhana ini mengatur ekstraksi, kristalisasi bertingkat, dan banyak lagi; Bab 16 memakainya untuk ekstraksi, dan Bab 15 serta 18 memakai bentuk lanjutnya.

::: {.contoh}
**Contoh 14.16 · Mengulang tidak sama dengan memurnikan**

Dua zat A (*D* = 10) dan B (*D* = 0,10), masing-masing 1 mmol, terbagi antara fase 1 dan fase 2 dengan volume sama. (a) Hitung fraksi A dan B yang berpindah ke fase 2 setelah 1, 2, 3, dan 5 kali kesetimbangan dengan fase 2 yang baru (fase-fase 2 digabung). (b) Bagaimana kemurnian A dalam gabungan fase 2 setelah 1 dan 3 kali?

**Perkiraan.** Satu kali: A berpindah 10/11 ≈ 91 %, B 0,1/1,1 ≈ 9 %. Setiap ulangan mengambil lagi 91 % dari sisa A, tetapi juga 9 % dari sisa B.

**Penyelesaian.** (a) *q*A = 1/11, *q*B = 1/1,1:

| *n* | A ke fase 2 | B ke fase 2 |
|---|---|---|
| 1 | 90,9 % | 9,1 % |
| 2 | 99,2 % | 17,4 % |
| 3 | 99,92 % | 24,9 % |
| 5 | 99,9994 % | 37,9 % |

(b) Kemurnian A = A/(A + B): satu kali 0,909/(0,909 + 0,091) = **90,9 %**; tiga kali 0,9992/(0,9992 + 0,2487) = **80,1 %**.

**Memahami hasil.** Mengulang ekstraksi menaikkan *R*A mendekati satu, tetapi pengganggu yang sedikit demi sedikit ikut terambil terus bertambah, sehingga **kemurnian turun**. Untuk mendapat keduanya sekaligus, pemisahan harus disusun lain: fase 2 yang membawa A dicuci lagi dengan fase 1 yang baru untuk mengembalikan B, dan seterusnya. Pola "ambil lalu cuci" yang diulang berkali-kali inilah ekstraksi lawan arus, dan dalam bentuk yang berkesinambungan, kromatografi. Curie mengerjakan hal yang sama dengan kristal: setiap fraksi kristal dilarutkan lagi dan dikristalkan ulang, sedangkan setiap larutan induk digabung dengan fraksi tetangganya.
:::

::: {.contoh}
**Contoh 14.17 · Berapa tahap yang diperlukan Curie?**

Andaikan setiap kristalisasi memperkaya perbandingan Ra/Ba di dalam kristal dengan faktor α dibandingkan larutannya (α adalah faktor pemisahan satu tahap). Berapa tahap ideal diperlukan untuk menaikkan perbandingan Ra/Ba seribu kali dan sejuta kali, untuk α = 1,1; 1,5; dan 2,0?

**Perkiraan.** Setiap tahap mengalikan perbandingan dengan α, sehingga setelah *n* tahap faktornya αⁿ. Untuk α = 2, 2¹⁰ ≈ 1000, jadi sekitar 10 tahap. Untuk α = 1,1, ln 1000/0,095 ≈ 70 tahap.

**Penyelesaian.** *n* = log (pengayaan)/log α:

| α | 10³ kali | 10⁶ kali |
|---|---|---|
| 1,1 | 72,5 | 145 |
| 1,5 | 17,0 | 34,1 |
| 2,0 | 10,0 | 19,9 |

**Memahami hasil.** Jumlah tahap bergantung pada **logaritma** pengayaan yang diinginkan, tetapi berbanding terbalik dengan log α, sehingga sangat peka terhadap α yang mendekati satu: ketika α turun dari 2,0 ke 1,1, jumlah tahap naik lebih dari tujuh kali. Angka ini adalah tahap **ideal**. Dalam kenyataan, setiap kristalisasi tidak mencapai kesetimbangan sempurna, dan Curie harus mengolah berton-ton bijih karena kadar radium dalam bijihnya hanya berorde sepersepuluh juta bagian, sehingga tahap-tahap itu harus disusun bertingkat agar radium tidak terbuang di larutan induk. Rumus yang sama muncul lagi sebagai persamaan Fenske untuk distilasi (Bab 15) dan sebagai jumlah pelat teoretis pada kromatografi (Bab 18).
:::

**Renik yang ikut mengkristal: dua hukum distribusi.** Contoh 14.17 menganggap setiap kristal setimbang dengan larutannya. Itu benar hanya bila kristal **seluruhnya** sempat menyesuaikan diri dengan larutan akhir, misalnya karena dicerna lama dan terus melarut-mengkristal ulang (Bab 7). Untuk ion renik (Ra) yang masuk ke kisi pembawa (Ba) membentuk larutan padat, keadaan ini memberi **distribusi homogen** (hukum Berthelot–Nernst):

$$\left(\frac{\text{Ra}}{\text{Ba}}\right)_\text{kristal} = D\left(\frac{\text{Ra}}{\text{Ba}}\right)_\text{larutan} \qquad \text{(14.10)}$$

Bila kristal tumbuh perlahan dari larutan lewat jenuh tetapi bagian dalamnya tidak lagi bertukar dengan larutan, setiap **lapisan** baru setimbang hanya dengan larutan pada saat lapisan itu terbentuk, lalu "membeku". Kristal menjadi seperti bawang dengan komposisi berubah dari inti ke kulit. Mengintegrasikan persamaan (14.10) lapis demi lapis memberi **distribusi logaritmik** (hukum Doerner–Hoskins):

$$\ln\frac{\text{Ra}_0}{\text{Ra}_\text{larutan}} = \lambda\,\ln\frac{\text{Ba}_0}{\text{Ba}_\text{larutan}} \qquad \text{(14.11)}$$

dengan Ra₀ dan Ba₀ jumlah semula, dan λ koefisien distribusi logaritmik, yang untuk lapisan setimbang sama dengan *D*.

::: {.contoh}
**Contoh 14.18 · Bawang atau adonan rata?**

Larutan mengandung Ba²⁺ dengan Ra²⁺ renik; untuk pasangan garam ini *D* = λ = 5. (a) Bila 50 % dan 90 % Ba dikristalkan, berapa fraksi Ra yang masuk kristal menurut distribusi homogen dan menurut distribusi logaritmik? (b) Dalam pemekatan dengan pengumpul (subbab 14.8), berapa fraksi pembawa yang harus diendapkan agar 99,9 % renik terkumpul, bila λ = 5 dan bila λ = 20? Berapa yang terkumpul bila jumlah pembawa yang sama mengendap dengan distribusi homogen (*D* = 5)?

**Perkiraan.** Logaritmik: Ra yang tersisa = (Ba yang tersisa)^λ. Bila separuh Ba mengkristal, Ra tersisa 0,5⁵ ≈ 3 %. Homogen: perbandingan Ra/Ba di kristal hanya lima kali larutan; dengan Ba terbagi rata, Ra terbagi 5 : 1, sekitar 83 % di kristal.

**Penyelesaian.** (a) Homogen: Ra(kristal)/Ra(larutan) = *D* × Ba(kristal)/Ba(larutan). Untuk 50 % Ba, nisbahnya 5, sehingga Ra di kristal 5/6 = **83,3 %**; untuk 90 %, nisbahnya 45, Ra di kristal **97,8 %**. Logaritmik: Ra tersisa = (1 − *f*Ba)⁵: **96,9 %** di kristal untuk 50 % Ba, dan **99,999 %** untuk 90 % Ba.

(b) (1 − *f*)^λ = 0,001 memberi *f* = 1 − 0,001^(1/λ): **74,9 %** pembawa untuk λ = 5 dan hanya **29,2 %** untuk λ = 20. Dengan distribusi homogen, 74,9 % pembawa mengumpulkan renik dengan nisbah 5 × 0,749/0,251 = 14,9, yaitu hanya **93,7 %**.

**Memahami hasil.** Pada distribusi logaritmik, renik yang disukai kisi (λ > 1) "dirampas" lebih dahulu oleh lapisan-lapisan pertama, sehingga larutan cepat kehabisan renik. Karena itu pengendapan pembawa yang **lambat dan bertahap**, misalnya dengan pengendapan homogen (subbab 14.6), mengumpulkan renik lebih efisien daripada pengendapan sekaligus lalu dicerna. Tujuan gravimetri justru kebalikannya: pengotor yang terjerap dalam kristal ingin **disingkirkan**, dan pencernaan yang membuat kristal setimbang ulang dengan larutan akhir mengubah distribusi menjadi homogen, sehingga pengotor dengan *D* < 1 terdorong keluar. Hukum yang sama, dua tujuan, dua resep yang berlawanan. Untuk pemurnian bertingkat ala Curie, distribusi logaritmik juga menguntungkan: kristal fraksi pertama sangat kaya radium, walaupun kristal fraksi akhir yang membeku berlapis tidak lagi seragam.
:::

::: {.otak}
**Otak-atik: sekali banyak atau berkali-kali sedikit?**

Kamu punya 100 mL fase 2 untuk mengambil zat dengan *D* = 10 dari 100 mL fase 1. Satu kali dengan 100 mL: *q* = 100/(100 + 10 × 100) = 1/11, terambil 90,9 %. Lima kali dengan 20 mL: setiap kali *q* = 100/(100 + 10 × 20) = 1/3, sehingga sisa (1/3)⁵ = 0,41 %, terambil 99,59 %. Volume pelarut yang sama, hasil jauh lebih baik. Sekarang dorong sampai batasnya: seratus kali dengan 1 mL, atau sejuta kali dengan 0,0001 mL. Apakah hasilnya naik tanpa batas? Hitung limit (1 + *DV*₂/(*nV*₁))⁻ⁿ untuk *n* → ∞, dan kamu akan menemukan e^(−*DV*₂/*V*₁) = e⁻¹⁰ = 4,5 × 10⁻⁵. Ada batas, dan batas itu ditentukan oleh *D* dan volume total. Apa artinya bagi kromatografi, yang pada dasarnya adalah "tak terhingga kali dengan volume sangat kecil"?
:::

::: {.ilmuwan}
**Jejak ilmuwan · Martin dan Synge: dari mesin ekstraksi ke kromatografi**

Pada akhir 1930-an, Archer Martin dan Richard Synge di Inggris ingin memisahkan asam-asam amino dari hidrolisat wol, campuran zat yang sangat mirip satu sama lain. Mereka mulai dengan cara yang sudah mereka pahami: **ekstraksi lawan arus** cair–cair, dengan mesin yang mengulang kesetimbangan antara dua pelarut berkali-kali. Mesin itu bekerja, tetapi besar, rumit, dan lambat. Lalu mereka menyadari bahwa tidak perlu memindahkan kedua fase: satu fase (air) dapat **dipegang diam** di dalam butiran silika, sementara fase lain (pelarut organik) mengalir melewatinya. Setiap butir menjadi satu "tahap kesetimbangan", dan satu kolom pendek berisi ribuan tahap. Mereka mendemonstrasikan **kromatografi partisi** pada pertemuan Biochemical Society di London tahun 1941, menerbitkan teorinya di *Biochemical Journal* tahun yang sama, dan dalam makalah itu juga mengusulkan bahwa fase gerak dapat berupa gas. Mereka berbagi Hadiah Nobel Kimia 1952.

*Pelajaran untuk kita:* Martin dan Synge tidak menemukan prinsip baru; prinsipnya adalah persamaan (14.9) yang diulang. Yang mereka temukan adalah **cara mengulang yang murah**: mengganti ribuan corong pisah dengan satu kolom. Banyak kemajuan besar dalam sains datang dari pertanyaan "bagaimana melakukan hal yang sama seribu kali lebih banyak dengan usaha yang sama".
:::

::: {.dalam}
**Lebih dalam: dari mana persamaan (14.9) berasal?**

Misalkan jumlah zat semula *Q*. Setelah setimbang, *C*₂ = *DC*₁, dan neraca massa memberi *Q* = *C*₁*V*₁ + *C*₂*V*₂ = *C*₁(*V*₁ + *DV*₂). Fraksi di fase 1 adalah *C*₁*V*₁/*Q* = *V*₁/(*V*₁ + *DV*₂) = *q*. Bila fase 2 dibuang dan diganti yang baru, fase 1 kini berisi *qQ*, dan langkah yang sama memberi *q*²*Q*; setelah *n* kali, *qⁿQ*. Tidak ada asumsi lain selain kesetimbangan tercapai dan *D* tidak berubah dengan konsentrasi. Asumsi kedua inilah yang sering gagal: bila zat berdimer, terion, atau berkompleks secara berbeda di kedua fase, *D* bergantung pada konsentrasi dan pada pH, dan Bab 16 akan menunjukkan bagaimana memanfaatkan ketergantungan itu untuk memilih zat yang diekstraksi.

Perhatikan juga apa yang terjadi bila dua zat dipisahkan dengan satu tahap: perbandingan A dan B di fase 2 terhadap perbandingannya semula adalah *D*A(*V*₁ + *D*B*V*₂)/(*D*B(*V*₁ + *D*A*V*₂)), yang paling besar *D*A/*D*B. **Satu tahap kesetimbangan tidak pernah dapat memperkaya lebih dari faktor pemisahan *D*A/*D*B**. Bila *D*A/*D*B hanya sedikit di atas satu, seperti kelarutan RaCl₂ dan BaCl₂, pengayaan yang besar memerlukan banyak tahap yang disusun bertingkat.
:::

::: {.kuis}
**Kuis cepat 14.9**

(a) Zat dengan *D* = 4 diekstraksi dari 50 mL air dengan 25 mL pelarut organik. Berapa persen terambil dalam satu kali, dan dalam tiga kali dengan 25 mL baru? (b) Mengapa satu tahap kesetimbangan tidak dapat memperkaya A terhadap B lebih dari *D*A/*D*B?
:::

::: {.inti}
**Inti bab**

- Pemisahan diperlukan karena metode jarang spesifik; galat pengganggu ≈ *k*I*C*I/*C*A, sehingga perbandingan pengganggu yang besar memerlukan pemisahan. Alternatifnya penopengan atau metode yang lebih selektif. Pemisahan juga memekatkan dan mengganti matriks.
- *R*A = *Q*A/*Q*A°, *S*I,A = *R*I/*R*A, *E* = (*R*A − 1) + *S*I,A*k*I*C*I°/*C*A°; nilai yang diterima bergantung kadar analit; *R*A diukur dengan uji perolehan kembali atau bahan acuan.
- Pemisahan digolongkan menurut sifat yang berbeda (ukuran, massa, kelarutan, keatsirian, distribusi, muatan, redoks, kereaktifan) dan menurut cara kerja (kesetimbangan atau laju).
- Penyaringan: kertas bebas abu, krus kaca masir, membran 0,45 μm; Stokes *v* ∝ *a*²; RCF = 1,118 × 10⁻⁵ *rN*².
- Hidroksida: pH = 14 + (1/*n*) log (*K*sp/[M]); bufer NH₃–NH₄Cl memisahkan Fe, Al, Cr dari Mg; Al amfoter; pengendapan ulang mengurangi kopresipitasi.
- Sulfida: [S²⁻] ∝ 1/[H⁺]²; golongan II di pH ≈ 0,5, Zn dan lainnya di basa; tioasetamida dan urea untuk pengendapan homogen.
- Penguapan (SiF₄, CO₂, NH₃, hidrida), pengabuan kering dan basah, sublimasi.
- Pemekatan: *F* = *R*A*V*sampel/*V*akhir; batas deteksi metode = batas alat/*F*; blanko menjadi penting.
- Distribusi: *q* = *V*₁/(*V*₁ + *DV*₂), *qⁿ* setelah *n* tahap; mengulang menaikkan perolehan tetapi bukan kemurnian; satu tahap memperkaya paling banyak *D*A/*D*B; pemisahan zat yang mirip memerlukan banyak tahap bertingkat.
- Pemisahan menambah risiko: tahap berurutan mengalikan perolehan kembali; pencucian dan pengendapan ulang mengikuti matematika yang sama dengan ekstraksi; setelah pemekatan, blanko prosedur (bukan alat) sering menentukan batas deteksi; jumlah tahap ideal *n* = log (pengayaan)/log α.

- Kesetimbangan sedimentasi: tinggi skala *H* = *k*B*T*/(*m*ef*g*); partikel ≲ 10–100 nm tidak pernah mengendap dengan gaya berat dan lolos penyaring 0,45 μm. Hidroksida amfoter: *S* = *K*sp/[OH⁻]³ + *K*₄[OH⁻], dengan minimum Al(OH)₃ sekitar pH 6 dan Al larut kembali di atas pH 12,5, sedangkan Fe tidak.
- Pelucutan gas: *C*/*C*₀ = exp(−*H*cc*V*g/*V*c), dasar purge-and-trap dan uap dingin Hg; fraksi terambil ditentukan oleh *H*cc*V*g/*V*c dan kesetimbangan antarfase. Renik dalam kristal pembawa: distribusi homogen (*D*, kristal setimbang ulang) atau logaritmik Doerner–Hoskins (λ, kristal berlapis); pengendapan lambat mengumpulkan renik lebih efisien.
:::

::: {.terapan}
**Terapan: pemisahan di industri nikel Indonesia**

Indonesia memiliki cadangan nikel laterit yang sangat besar, dan banyak pabrik di Sulawesi dan Maluku Utara mengolahnya secara hidrometalurgi. Bijih dilarutkan dengan asam sulfat pada suhu dan tekanan tinggi (HPAL), sehingga nikel, kobalt, besi, aluminium, dan magnesium masuk ke larutan. Selanjutnya pemisahan memakai prinsip bab ini dalam skala ribuan ton: sebagian besar besi sudah mengendap sebagai hematit di dalam autoklaf, sisa besi dan aluminium dibuang dengan menaikkan pH secara bertahap (biasanya dengan batu kapur), lalu nikel dan kobalt diendapkan bersama sebagai **endapan hidroksida campuran** (MHP) pada pH yang lebih tinggi, sementara magnesium tetap larut. Pemisahan nikel dari kobalt yang sangat mirip memerlukan ekstraksi pelarut bertahap banyak (Bab 16). Laboratorium di setiap tahap menentukan kadar logam setelah pemisahan analitis, dengan titrasi EDTA, spektrometri, atau keduanya.
:::

## Menuju bab berikutnya

Sekarang kita dapat menjawab pertanyaan Marie Curie. Satu kristalisasi adalah satu tahap kesetimbangan antara kristal dan larutan, dan satu tahap tidak dapat memperkaya radium terhadap barium lebih dari perbandingan "kesukaan" keduanya terhadap kristal, yang hanya sedikit di atas satu karena kedua ion sangat mirip. Untuk memperkaya radium dari bagian yang sangat kecil dalam barium menjadi radium hampir murni, faktor kecil itu harus dikalikan dengan dirinya sendiri berkali-kali; bila setiap tahap memperkaya, misalnya, 1,5 kali, diperlukan puluhan tahap berturut-turut hanya untuk sepuluh juta kali, dan karena setiap tahap juga kehilangan sebagian radium ke larutan induk yang harus diolah ulang, jumlah kristalisasi menjadi ribuan. Kesabaran Curie adalah persamaan (14.9) yang diulang dengan tangan.

Ada satu pemisahan yang paling tua dan paling luas dipakai yang memakai prinsip yang sama dengan cara jauh lebih efisien: **distilasi**. Di sana fase cair dan uap bertukar zat terus-menerus di sepanjang kolom, dan setiap "pelat" adalah satu tahap kesetimbangan, persis seperti setiap butir silika bagi Martin dan Synge. Bab 15 membahas tekanan uap, hukum Raoult, volatilitas relatif (padanan *D*A/*D*B untuk distilasi), dan bagaimana kolom fraksionasi mengalikan pengayaan kecil menjadi pemisahan yang hampir sempurna.
