## 17.5 Pemisahan berdasarkan ukuran: dialisis dan eksklusi ukuran

Pertukaran ion memilah menurut muatan. Banyak masalah analitik justru menuntut pemilahan menurut **ukuran**: membuang garam dari larutan protein, memisahkan polimer menurut massa molarnya, atau mengukur ion kecil dalam darah tanpa terganggu protein.

**Dialisis** memakai membran semipermeabel, biasanya selulosa terregenerasi, dengan pori berukuran beberapa nanometer. Larutan sampel dimasukkan ke kantong membran yang direndam dalam larutan penyangga bervolume besar. Molekul kecil (garam, gula, urea) berdifusi melewati pori sampai konsentrasinya di dalam dan di luar kantong sama; molekul besar (protein, DNA) tertinggal. Batas ukuran membran dinyatakan sebagai **batas massa molekul** (*molecular weight cut-off*, MWCO), misalnya 10 kDa: zat yang lebih besar dari itu ditahan sekitar 90 % atau lebih.

Dialisis tidak didorong tekanan, melainkan **perbedaan konsentrasi**, dan berhenti ketika konsentrasi di kedua sisi sama. Karena itu satu kali dialisis hanya mengencerkan garam sebesar perbandingan volume; untuk membuang garam hampir seluruhnya, larutan luar diganti beberapa kali, dan setiap penggantian mengalikan faktor pengenceran. Gagasannya persis ekstraksi berulang di subbab 16.3: **beberapa porsi kecil lebih baik daripada satu porsi besar**.

**Kromatografi eksklusi ukuran** (juga disebut filtrasi gel atau permeasi gel) memakai kolom berisi butiran berpori. Molekul yang lebih besar dari pori terbesar tidak dapat masuk dan keluar paling cepat, bersama volume ruang kosong di antara butiran, *V*₀. Molekul yang sangat kecil masuk ke semua pori dan keluar paling lambat, setelah melewati *V*₀ + *V*i, dengan *V*i volume di dalam pori. Molekul berukuran sedang hanya dapat menjelajah sebagian pori:

$$V_\text{e} = V_0 + K_\text{SEC}\,V_\text{i}, \qquad 0 \le K_\text{SEC} \le 1 \qquad \text{(17.4)}$$

*K*SEC adalah fraksi volume pori yang dapat dimasuki molekul itu.

<!-- GAMBAR NANTI: kolom eksklusi ukuran: molekul besar melewati ruang antarbutiran, molekul kecil masuk pori; kromatogram dengan V₀ dan V₀ + Vi --> Berbeda dengan semua pemisahan lain di Bab 14–17, di sini **tidak ada interaksi kimia** yang diinginkan: zat keluar sebelum *V*₀ + *V*i, tidak pernah sesudahnya, kecuali ada penyerapan yang tidak disengaja. Kurva log *M* terhadap *V*e untuk baku polimer dipakai untuk memperkirakan massa molar polimer yang tidak diketahui.

::: {.contoh}
**Contoh 17.5 · Membuang garam dari larutan protein**

(a) Sebanyak 5,0 mL larutan protein dalam NaCl 0,50 M didialisis terhadap 500 mL penyangga bebas NaCl sampai setimbang, lalu penyangga diganti dua kali lagi. Berapa [NaCl] akhir di dalam kantong? Bandingkan dengan satu kali dialisis terhadap 1500 mL. (b) Larutan yang sama dapat juga dihilangkan garamnya dengan kolom eksklusi ukuran (*V*₀ = 8,0 mL, *V*i = 12,0 mL). Pada volume berapa protein (*K*SEC = 0) dan NaCl (*K*SEC = 1) keluar?

**Perkiraan.** (a) Setiap kali, NaCl diencerkan sekitar seratus kali: tiga kali menghasilkan sekitar 10⁻⁶ dari semula, sekitar 0,5 µM. Satu kali dengan 1500 mL hanya sekitar 300 kali. (b) Protein di 8 mL, garam di 20 mL.

**Penyelesaian.** (a) Faktor setiap tahap = 5,0/(5,0 + 500) = 0,00990. Setelah tiga tahap: 0,50 × 0,00990³ = **4,9 × 10⁻⁷ M**. Dengan 1500 mL sekaligus: 0,50 × 5,0/1505 = **1,7 × 10⁻³ M**, sekitar 3400 kali lebih tinggi. (b) Dengan persamaan (17.4): protein keluar pada *V*e = **8,0 mL**; NaCl pada 8,0 + 12,0 = **20,0 mL**.

**Memahami hasil.** Volume penyangga yang sama, dibagi tiga, memberi hasil ribuan kali lebih baik. Ini menghitung keadaan setimbang; dalam praktik setiap tahap memerlukan beberapa jam karena difusi melalui membran lambat. Kolom eksklusi ukuran jauh lebih cepat (beberapa menit) dan protein keluar sebelum garam mulai keluar. Kekurangannya, sampel ikut diencerkan oleh eluen, sedangkan dialisis hampir tidak mengubah volume sampel.
:::

::: {.kuis}
**Kuis cepat 17.5**

(a) Suatu protein keluar dari kolom pada *V*e = 14,0 mL (dengan *V*₀ dan *V*i seperti Contoh 17.5). Berapa *K*SEC-nya? (b) Mengapa dialisis protein dalam air murni (tanpa garam penyangga) dapat menyebabkan sebagian protein mengendap?
:::

## 17.6 Membran: jenis dan gaya dorong

Semua proses membran memiliki unsur yang sama: **umpan** masuk, sebagian menembus membran sebagai **permeat**, dan sisanya keluar sebagai **retentat** (konsentrat). Proses dibedakan oleh dua hal: apa yang memisahkan (ukuran pori, kelarutan dalam bahan membran, atau muatan), dan **gaya dorong** yang membuat zat menembus.

| Proses | Gaya dorong | Yang ditahan | Ukuran pori kira-kira |
|---|---|---|---|
| Mikrofiltrasi | tekanan, 0,1–2 bar | partikel, bakteri | 0,1–10 µm |
| Ultrafiltrasi | tekanan, 1–10 bar | protein, koloid, virus | 2–100 nm |
| Nanofiltrasi | tekanan, 5–20 bar | ion bermuatan dua, gula, molekul > 200–500 Da | sekitar 1 nm |
| Osmosis balik | tekanan, 10–80 bar | hampir semua ion dan molekul terlarut | tanpa pori tetap (difusi–larutan) |
| Dialisis | perbedaan konsentrasi | makromolekul | 1–10 nm |
| Elektrodialisis | beda potensial listrik | ion bermuatan berlawanan dengan membran | membran penukar ion |
| Pemisahan gas | perbedaan tekanan parsial | gas yang larut dan berdifusi lambat | tanpa pori tetap |

Membran dapat bersifat **simetris** (struktur sama di seluruh tebal) atau **asimetris**: lapisan tipis yang selektif setebal 0,1–1 µm di atas lapisan penyangga berpori yang tebal. Lapisan tipis itulah yang memisahkan; lapisan penyangga hanya memberi kekuatan. Membran osmosis balik modern adalah **komposit film tipis**: lapisan poliamida setebal sekitar 0,2 µm di atas polisulfon berpori.

Untuk proses yang didorong tekanan, laju permeat per satuan luas, **fluks** *J*, sebanding dengan tekanan efektif:

$$J = L_\text{p}\,(\Delta P - \Delta\pi) \qquad \text{(17.5)}$$

*L*p adalah permeabilitas membran, Δ*P* beda tekanan hidrostatik antara umpan dan permeat, dan Δπ beda tekanan osmotik. Pada mikrofiltrasi dan ultrafiltrasi, zat yang ditahan berukuran besar sehingga tekanan osmotiknya kecil, dan Δπ dapat diabaikan. Pada osmosis balik, Δπ justru menjadi suku utama (subbab 17.8). Fluks biasa dinyatakan dalam L m⁻² h⁻¹ (LMH). Kemampuan membran menahan zat dinyatakan sebagai **rejeksi**:

$$R = 1 - \frac{c_\text{p}}{c_\text{f}}$$

dengan *c*p dan *c*f konsentrasi di permeat dan umpan.

::: {.contoh}
**Contoh 17.6 · Fluks dan rejeksi**

Dalam uji laboratorium, membran nanofiltrasi seluas 50 cm² menghasilkan 120 mL permeat dalam 30 menit. Umpan mengandung sulfat 200 mg/L; permeat 12 mg/L. Hitung fluks dalam LMH dan rejeksi sulfat.

**Perkiraan.** 0,12 L dalam setengah jam dari 0,005 m²: 0,24 L/h dibagi 0,005 ≈ 50 LMH. Rejeksi sekitar 94 %.

**Penyelesaian.** *J* = 0,120 L/(0,0050 m² × 0,50 h) = **48 L m⁻² h⁻¹**. *R* = 1 − 12/200 = **0,94** (94 %).

**Memahami hasil.** Fluks 48 LMH khas untuk nanofiltrasi air. Sulfat bermuatan dua ditahan kuat oleh nanofiltrasi, sedangkan klorida bermuatan satu biasanya lewat sebagian besar: nanofiltrasi memilah menurut muatan dan ukuran sekaligus, karena permukaan membrannya bermuatan negatif. Rejeksi yang diukur dengan cara ini adalah rejeksi **semu**: konsentrasi zat di permukaan membran sebenarnya lebih tinggi daripada di umpan (polarisasi konsentrasi, subbab 17.7), sehingga rejeksi sejati sedikit lebih besar.
:::

::: {.kuis}
**Kuis cepat 17.6**

(a) Bila tekanan dinaikkan dua kali pada ultrafiltrasi dengan Δπ ≈ 0, bagaimana fluks berubah menurut persamaan (17.5)? Mengapa dalam praktik kenaikannya lebih kecil? (b) Mengapa membran asimetris dibuat dengan lapisan selektif yang sangat tipis?
:::

## 17.7 Mikrofiltrasi, ultrafiltrasi, dan nanofiltrasi

**Mikrofiltrasi** (MF) adalah penyaringan halus: membran 0,22 µm atau 0,45 µm di laboratorium dipakai untuk menyaring sampel sebelum KCKT atau untuk mensterilkan larutan yang tidak tahan panas, karena bakteri lebih besar dari 0,22 µm. Dalam analisis air, "terlarut" didefinisikan secara operasional sebagai apa yang lolos membran 0,45 µm. Ini contoh lain hasil yang didefinisikan oleh prosedur, seperti lemak kasar di subbab 16.8.

**Ultrafiltrasi** (UF) menahan makromolekul dan meloloskan pelarut serta zat kecil. Di laboratorium biokimia, tabung ultrafiltrasi sentrifus dipakai untuk memekatkan protein atau mengganti penyangganya (*diafiltrasi*: menambahkan penyangga baru sambil terus menyaring, dialisis yang didorong tekanan). Di industri, UF memekatkan protein whey, menjernihkan jus, dan menjadi tahap pra-olah osmosis balik.

Bila membran tidak menahan zat secara sempurna, pemekatan selalu disertai kehilangan. Untuk zat dengan rejeksi tetap *R*, yang dipekatkan dari volume *V*₀ menjadi *V* (*batch*, tanpa penambahan pelarut), neraca bahan diferensial memberi:

$$c_\text{r} = c_0\left(\frac{V_0}{V}\right)^R \qquad \text{dan perolehan} = \left(\frac{V}{V_0}\right)^{1-R} \qquad \text{(17.6)}$$

Untuk *R* = 1 (penahanan sempurna), konsentrasi naik tepat sebanding dengan pemekatan volume dan perolehan 100 %. Untuk *R* < 1, setiap tetes permeat membawa sedikit zat, dan kehilangan menumpuk.

**Nanofiltrasi** (NF) terletak di antara UF dan osmosis balik: menahan ion bermuatan dua (Ca²⁺, Mg²⁺, SO₄²⁻) dan molekul organik kecil seperti zat warna dan pestisida, tetapi meloloskan sebagian besar Na⁺ dan Cl⁻. Karena itu NF dipakai untuk melunakkan air tanpa garam regenerasi, dan untuk membuang zat warna alami (humat) dari air gambut.

Semua proses tekanan menghadapi dua musuh. **Polarisasi konsentrasi**: zat yang ditahan menumpuk di permukaan membran, menaikkan tekanan osmotik setempat dan menurunkan rejeksi semu. **Pengotoran** (*fouling*): partikel, protein, dan mikroba menempel dan menyumbat membran secara perlahan. Aliran silang (umpan mengalir sejajar membran, bukan tegak lurus) dan pembersihan berkala adalah jawaban terhadap keduanya.

::: {.contoh}
**Contoh 17.7 · Memekatkan protein dengan ultrafiltrasi**

Sebanyak 100 mL larutan enzim 0,50 mg/mL dipekatkan dengan tabung ultrafiltrasi menjadi 5,0 mL. Rejeksi enzim 0,98. (a) Hitung konsentrasi akhir dan perolehan enzim. (b) Bagaimana bila membran yang dipilih MWCO-nya terlalu dekat dengan ukuran enzim sehingga *R* = 0,90?

**Perkiraan.** Pemekatan volume 20 kali. Dengan *R* hampir 1, konsentrasi hampir 10 mg/mL dan perolehan sedikit di bawah 100 %.

**Penyelesaian.** (a) Dengan persamaan (17.6): *c*r = 0,50 × 20⁰·⁹⁸ = **9,4 mg/mL**; perolehan = (1/20)⁰·⁰² = **0,942** (94,2 %). (b) *c*r = 0,50 × 20⁰·⁹⁰ = **7,4 mg/mL**; perolehan = (1/20)⁰·¹⁰ = **0,741** (74,1 %).

**Memahami hasil.** Rejeksi yang hanya turun dari 98 % ke 90 % menghilangkan seperempat enzim. Itulah mengapa aturan praktis memilih MWCO sekitar sepertiga sampai setengah dari massa molar protein: lebih aman membuang waktu sedikit (pori kecil berarti fluks kecil) daripada membuang sampel. Periksa juga bahwa (b) konsisten: 7,4 mg/mL × 5,0 mL = 37 mg = 74 % dari 50 mg semula.
:::

::: {.kuis}
**Kuis cepat 17.7**

(a) Mengapa air yang lolos membran 0,22 µm dapat dianggap steril, tetapi belum tentu bebas virus? (b) Dengan *R* = 0,98, berapa perolehan bila 100 mL dipekatkan menjadi 1,0 mL?
:::
