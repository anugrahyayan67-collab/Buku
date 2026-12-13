## 17.5 Pemisahan berdasarkan ukuran: dialisis dan eksklusi ukuran

Pertukaran ion memilah menurut muatan. Banyak masalah analitik justru menuntut pemilahan menurut **ukuran**: membuang garam dari larutan protein, memisahkan polimer menurut massa molarnya, atau mengukur ion kecil dalam darah tanpa terganggu protein.

**Dialisis** memakai membran semipermeabel, biasanya selulosa terregenerasi, dengan pori berukuran beberapa nanometer. Larutan sampel dimasukkan ke kantong membran yang direndam dalam larutan penyangga bervolume besar. Molekul kecil (garam, gula, urea) berdifusi melewati pori sampai konsentrasinya di dalam dan di luar kantong sama; molekul besar (protein, DNA) tertinggal. Batas ukuran membran dinyatakan sebagai **batas massa molekul** (*molecular weight cut-off*, MWCO), misalnya 10 kDa: zat yang lebih besar dari itu ditahan sekitar 90 % atau lebih.

Dialisis tidak didorong tekanan, melainkan **perbedaan konsentrasi**, dan berhenti ketika konsentrasi di kedua sisi sama. Karena itu satu kali dialisis hanya mengencerkan garam sebesar perbandingan volume; untuk membuang garam hampir seluruhnya, larutan luar diganti beberapa kali, dan setiap penggantian mengalikan faktor pengenceran. Gagasannya persis ekstraksi berulang di subbab 16.3: **beberapa porsi kecil lebih baik daripada satu porsi besar**.

**Kromatografi eksklusi ukuran** (juga disebut filtrasi gel atau permeasi gel) memakai kolom berisi butiran berpori. Molekul yang lebih besar dari pori terbesar tidak dapat masuk dan keluar paling cepat, bersama volume ruang kosong di antara butiran, *V*₀. Molekul yang sangat kecil masuk ke semua pori dan keluar paling lambat, setelah melewati *V*₀ + *V*i, dengan *V*i volume di dalam pori. Molekul berukuran sedang hanya dapat menjelajah sebagian pori:

$$V_\text{e} = V_0 + K_\text{SEC}\,V_\text{i}, \qquad 0 \le K_\text{SEC} \le 1 \qquad \text{(17.5)}$$

*K*SEC adalah fraksi volume pori yang dapat dimasuki molekul itu.

![Gambar 17.3 Molekul besar yang sepenuhnya tertolak dari pori keluar lebih awal. Molekul kecil yang menjangkau seluruh cairan pori keluar mendekati V₀ + Vᵢ. Kromatogram skematis ini mengandaikan tidak ada adsorpsi.](fig/eksklusi.png)

Berbeda dengan semua pemisahan lain di Bab 14–17, di sini **tidak ada interaksi kimia** yang diinginkan: pada model eksklusi murni, volume elusi berada dari *V*₀ hingga *V*₀ + *V*i. Nilai yang melampaui batas atas perlu diperiksa, misalnya kemungkinan adsorpsi atau kekeliruan dalam menaksir volume kolom. Kurva log *M* terhadap *V*e untuk baku polimer dipakai untuk memperkirakan massa molar polimer yang tidak diketahui.

::: {.contoh}
**Contoh 17.10 · Membuang garam dari larutan protein**

(a) Sebanyak 5,0 mL larutan protein dalam NaCl 0,50 M didialisis terhadap 500 mL penyangga bebas NaCl sampai setimbang, lalu penyangga diganti dua kali lagi. Berapa [NaCl] akhir di dalam kantong? Bandingkan dengan satu kali dialisis terhadap 1500 mL. (b) Larutan yang sama dapat juga dihilangkan garamnya dengan kolom eksklusi ukuran (*V*₀ = 8,0 mL, *V*i = 12,0 mL). Pada volume berapa protein (*K*SEC = 0) dan NaCl (*K*SEC = 1) keluar?

**Perkiraan.** (a) Setiap kali, NaCl diencerkan sekitar seratus kali: tiga kali menghasilkan sekitar 10⁻⁶ dari semula, sekitar 0,5 µM. Satu kali dengan 1500 mL hanya sekitar 300 kali. (b) Protein di 8 mL, garam di 20 mL.

**Penyelesaian.** (a) Faktor setiap tahap = 5,0/(5,0 + 500) = 0,00990. Setelah tiga tahap: 0,50 × 0,00990³ = **4,9 × 10⁻⁷ M**. Dengan 1500 mL sekaligus: 0,50 × 5,0/1505 = **1,7 × 10⁻³ M**, sekitar 3400 kali lebih tinggi. (b) Dengan persamaan (17.5): protein keluar pada *V*e = **8,0 mL**; NaCl pada 8,0 + 12,0 = **20,0 mL**.

**Memahami hasil.** Volume penyangga yang sama, dibagi tiga, memberi hasil ribuan kali lebih baik. Ini menghitung keadaan setimbang; dalam praktik setiap tahap memerlukan beberapa jam karena difusi melalui membran lambat. Kolom eksklusi ukuran jauh lebih cepat (beberapa menit) dan protein keluar sebelum garam mulai keluar. Kekurangannya, sampel ikut diencerkan oleh eluen, sedangkan dialisis hampir tidak mengubah volume sampel.
:::

Dua hal tentang dialisis sering mengejutkan. Pertama, kecepatannya. Garam yang tersisa di dalam kantong mendekati keadaan setimbang secara eksponensial, dengan tetapan waktu yang sebanding dengan volume sampel dan berbanding terbalik dengan luas membran dan permeabilitasnya. Kantong yang ramping (luas besar untuk volume kecil) dan larutan luar yang diaduk menyelesaikan satu tahap dalam beberapa jam; kantong gemuk yang dibiarkan diam dapat memerlukan semalam. Kedua, **efek Donnan**: protein bermuatan yang tertahan di dalam kantong ikut menahan ion lawannya. Protein yang bermuatan negatif pada pH kerja membuat sedikit Na⁺ berlebih tertinggal di dalam dan Cl⁻ sedikit kekurangan, gejala yang sama dengan eksklusi Donnan di subbab 17.9. Pada konsentrasi penyangga yang wajar efek ini kecil, tetapi pada dialisis terhadap air murni ia dapat menggeser pH dan kekuatan ion di dalam kantong secara berarti.

Untuk kromatografi eksklusi ukuran, kurva kalibrasi pada rentang pemisahan kolom kira-kira lurus bila log *M* digambarkan terhadap *K*SEC:

$$\log M = a - b\,K_\text{SEC} \qquad \text{(17.6)}$$

Tetapan *a* dan *b* ditentukan dari baku. Satu hal harus diingat: yang sebenarnya dipilah kolom adalah **ukuran** molekul dalam larutan (volume hidrodinamik), bukan massanya. Protein globular yang padat dan protein yang memanjang dengan massa sama keluar pada volume berbeda; polistirena dan polimer lain dengan massa sama pun begitu. Karena itu massa molar dari SEC hanya tepercaya bila bakunya berbentuk sama dengan sampel. Pengamatan Benoit dan rekan-rekannya pada 1967 bahwa banyak polimer berbeda jatuh pada satu kurva bila yang digambarkan adalah log([η]*M*), hasil kali viskositas intrinsik dan massa molar yang sebanding dengan volume hidrodinamik, melahirkan **kalibrasi universal**: kolom dikalibrasi dengan satu jenis baku, lalu dipakai untuk polimer lain yang viskositasnya diukur.

::: {.contoh}
**Contoh 17.11 · Menaksir massa molar protein dengan SEC**

Kolom SEC dengan *V*₀ = 8,0 mL dan *V*i = 12,0 mL dikalibrasi dengan dua baku protein globular: imunoglobulin G (150 kDa) keluar pada 11,0 mL dan ribonuklease A (13,7 kDa) pada 15,8 mL. Protein yang belum dikenal keluar pada 13,4 mL. Taksir massa molarnya.

**Rencana.** Ubah setiap *V*e menjadi *K*SEC dengan persamaan (17.5), tentukan *a* dan *b* persamaan (17.6) dari dua baku, lalu sisipkan sampel.

**Perkiraan.** 13,4 mL terletak tepat di tengah 11,0 dan 15,8 mL. Karena kalibrasinya logaritmik, *M* sampel kira-kira rata-rata geometrik kedua baku: √(150 × 13,7) ≈ 45 kDa.

**Penyelesaian.** *K*SEC baku: (11,0 − 8,0)/12,0 = 0,25 dan (15,8 − 8,0)/12,0 = 0,65. Kemiringan *b* = (log 150 000 − log 13 700)/(0,65 − 0,25) = 2,60; *a* = log 150 000 + 2,60 × 0,25 = 5,83. Sampel: *K*SEC = (13,4 − 8,0)/12,0 = 0,45; log *M* = 5,83 − 2,60 × 0,45 = 4,66; *M* ≈ **45 kDa**.

**Memahami hasil.** Perkiraan rata-rata geometrik sudah tepat karena kurvanya linear dalam log *M*. Perhatikan kepekaannya: kemiringan 2,60 berarti salah membaca *V*e sebesar 0,1 mL (Δ*K* = 0,008) menggeser *M* sekitar 5 %; SEC adalah cara menaksir, bukan menimbang. Bila protein itu ternyata memanjang, misalnya fibrinogen, taksiran dari baku globular dapat meleset berlipat-lipat. Spektrometri massa atau elektroforesis SDS memberi massa yang lebih langsung; SEC memberi sesuatu yang lain dan sama berharganya, yaitu ukuran dan keadaan penggabungan protein dalam larutan aslinya (apakah ia monomer, dimer, atau agregat).
:::

::: {.kuis}
**Kuis cepat 17.5**

(a) Suatu protein keluar dari kolom pada *V*e = 14,0 mL (dengan *V*₀ dan *V*i seperti Contoh 17.10). Berapa *K*SEC-nya? (b) Mengapa dialisis protein dalam air murni (tanpa garam penyangga) dapat menyebabkan sebagian protein mengendap?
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

$$J = L_\text{p}\,(\Delta P - \Delta\pi) \qquad \text{(17.7)}$$

*L*p adalah permeabilitas membran, Δ*P* beda tekanan hidrostatik antara umpan dan permeat, dan Δπ beda tekanan osmotik. Pada mikrofiltrasi dan ultrafiltrasi, zat yang ditahan berukuran besar sehingga tekanan osmotiknya kecil, dan Δπ dapat diabaikan. Pada osmosis balik, Δπ justru menjadi suku utama (subbab 17.8). Fluks biasa dinyatakan dalam L m⁻² h⁻¹ (LMH). Kemampuan membran menahan zat dinyatakan sebagai **rejeksi**:

$$R = 1 - \frac{c_\text{p}}{c_\text{f}}$$

dengan *c*p dan *c*f konsentrasi di permeat dan umpan.

::: {.contoh}
**Contoh 17.12 · Fluks dan rejeksi**

Dalam uji laboratorium, membran nanofiltrasi seluas 50 cm² menghasilkan 120 mL permeat dalam 30 menit. Umpan mengandung sulfat 200 mg/L; permeat 12 mg/L. Hitung fluks dalam LMH dan rejeksi sulfat.

**Perkiraan.** 0,12 L dalam setengah jam dari 0,005 m²: 0,24 L/h dibagi 0,005 ≈ 50 LMH. Rejeksi sekitar 94 %.

**Penyelesaian.** *J* = 0,120 L/(0,0050 m² × 0,50 h) = **48 L m⁻² h⁻¹**. *R* = 1 − 12/200 = **0,94** (94 %).

**Memahami hasil.** Fluks 48 LMH khas untuk nanofiltrasi air. Sulfat bermuatan dua ditahan kuat oleh nanofiltrasi, sedangkan klorida bermuatan satu biasanya lewat sebagian besar: nanofiltrasi memilah menurut muatan dan ukuran sekaligus, karena permukaan membrannya bermuatan negatif. Rejeksi yang diukur dengan cara ini adalah rejeksi **semu**: konsentrasi zat di permukaan membran sebenarnya lebih tinggi daripada di umpan (polarisasi konsentrasi, subbab 17.7), sehingga rejeksi sejati sedikit lebih besar.
:::

Dari mana datangnya selisih antara rejeksi semu dan rejeksi sejati? Air terus mengalir menembus membran dan membawa zat terlarut ke permukaan; zat yang ditahan menumpuk di lapisan tipis dekat membran dan hanya dapat kembali ke larutan induk dengan difusi. Keadaan tunak tercapai ketika pembawaan oleh aliran sama dengan difusi balik. Neraca ini, yang disebut **model film**, memberi:

$$\frac{c_\text{m} - c_\text{p}}{c_\text{b} - c_\text{p}} = \exp\!\left(\frac{J}{k}\right) \qquad \text{(17.8)}$$

dengan *c*m konsentrasi di permukaan membran, *c*b di larutan induk, dan *k* koefisien perpindahan massa (difusivitas dibagi tebal lapisan batas, dalam m/s). Bentuk eksponensial ini penting: menaikkan fluks dua kali tidak menggandakan penumpukan, tetapi mengkuadratkan faktornya. Aliran silang yang lebih deras atau pengaduk yang lebih cepat menipiskan lapisan batas dan menaikkan *k*; itulah satu-satunya cara mengurangi polarisasi tanpa mengorbankan fluks.

::: {.contoh}
**Contoh 17.13 · Rejeksi sejati di balik rejeksi semu**

Pada uji Contoh 17.12 (fluks 48 LMH, sulfat 200 mg/L di umpan dan 12 mg/L di permeat), koefisien perpindahan massa sel uji diperkirakan 2,0 × 10⁻⁵ m/s. Hitung konsentrasi sulfat di permukaan membran dan rejeksi sejatinya.

**Rencana.** Ubah fluks ke m/s agar satuannya sama dengan *k*, hitung faktor eksponensial, lalu selesaikan persamaan (17.8) untuk *c*m.

**Perkiraan.** 48 L m⁻² h⁻¹ = 0,048 m/h ≈ 1,3 × 10⁻⁵ m/s; *J*/*k* ≈ 0,67; e⁰·⁶⁷ ≈ 2. Konsentrasi di permukaan hampir dua kali umpan.

**Penyelesaian.** *J* = 0,048/3600 = 1,33 × 10⁻⁵ m/s; exp(*J*/*k*) = exp(0,667) = 1,95. *c*m = 12 + (200 − 12) × 1,95 = **378 mg/L**. Rejeksi sejati = 1 − 12/378 = **0,968**, dibandingkan rejeksi semu 0,94.

**Memahami hasil.** Membran itu sendiri meloloskan hanya 3,2 % sulfat yang menyentuhnya, tetapi yang menyentuhnya hampir dua kali lebih pekat daripada umpan, sehingga permeat tampak meloloskan 6 %. Dua akibat praktis mengikuti. Pertama, membandingkan dua membran yang diuji pada sel dan fluks berbeda dengan rejeksi semu dapat menyesatkan; data pabrik selalu menyebut kondisi ujinya. Kedua, konsentrasi di permukaan inilah yang menentukan apakah garam sukar larut seperti CaSO₄ mulai mengendap di membran: umpan yang masih jauh di bawah jenuh dapat sudah lewat jenuh di permukaan.
:::

::: {.kuis}
**Kuis cepat 17.6**

(a) Bila tekanan dinaikkan dua kali pada ultrafiltrasi dengan Δπ ≈ 0, bagaimana fluks berubah menurut persamaan (17.7)? Mengapa dalam praktik kenaikannya lebih kecil? (b) Mengapa membran asimetris dibuat dengan lapisan selektif yang sangat tipis?
:::

## 17.7 Mikrofiltrasi, ultrafiltrasi, dan nanofiltrasi

**Mikrofiltrasi** (MF) adalah penyaringan halus: membran 0,22 µm atau 0,45 µm di laboratorium dipakai untuk menyaring sampel sebelum KCKT atau untuk mensterilkan larutan yang tidak tahan panas, karena bakteri lebih besar dari 0,22 µm. Dalam analisis air, "terlarut" didefinisikan secara operasional sebagai apa yang lolos membran 0,45 µm. Ini contoh lain hasil yang didefinisikan oleh prosedur, seperti lemak kasar di subbab 16.8.

**Ultrafiltrasi** (UF) menahan makromolekul dan meloloskan pelarut serta zat kecil. Di laboratorium biokimia, tabung ultrafiltrasi sentrifus dipakai untuk memekatkan protein atau mengganti penyangganya (*diafiltrasi*: menambahkan penyangga baru sambil terus menyaring, dialisis yang didorong tekanan). Di industri, UF memekatkan protein whey, menjernihkan jus, dan menjadi tahap pra-olah osmosis balik.

Bila membran tidak menahan zat secara sempurna, pemekatan selalu disertai kehilangan. Untuk zat dengan rejeksi tetap *R*, yang dipekatkan dari volume *V*₀ menjadi *V* (*batch*, tanpa penambahan pelarut), neraca bahan diferensial memberi:

$$c_\text{r} = c_0\left(\frac{V_0}{V}\right)^R \qquad \text{dan perolehan} = \left(\frac{V}{V_0}\right)^{1-R} \qquad \text{(17.9)}$$

Untuk *R* = 1 (penahanan sempurna), konsentrasi naik tepat sebanding dengan pemekatan volume dan perolehan 100 %. Untuk *R* < 1, setiap tetes permeat membawa sedikit zat, dan kehilangan menumpuk.

**Nanofiltrasi** (NF) terletak di antara UF dan osmosis balik: menahan ion bermuatan dua (Ca²⁺, Mg²⁺, SO₄²⁻) dan molekul organik kecil seperti zat warna dan pestisida, tetapi meloloskan sebagian besar Na⁺ dan Cl⁻. Karena itu NF dipakai untuk melunakkan air tanpa garam regenerasi, dan untuk membuang zat warna alami (humat) dari air gambut.

Semua proses tekanan menghadapi dua musuh. **Polarisasi konsentrasi**: zat yang ditahan menumpuk di permukaan membran, menaikkan tekanan osmotik setempat dan menurunkan rejeksi semu. **Pengotoran** (*fouling*): partikel, protein, dan mikroba menempel dan menyumbat membran secara perlahan. Aliran silang (umpan mengalir sejajar membran, bukan tegak lurus) dan pembersihan berkala adalah jawaban terhadap keduanya.

::: {.contoh}
**Contoh 17.14 · Memekatkan protein dengan ultrafiltrasi**

Sebanyak 100 mL larutan enzim 0,50 mg/mL dipekatkan dengan tabung ultrafiltrasi menjadi 5,0 mL. Rejeksi enzim 0,98. (a) Hitung konsentrasi akhir dan perolehan enzim. (b) Bagaimana bila membran yang dipilih MWCO-nya terlalu dekat dengan ukuran enzim sehingga *R* = 0,90?

**Perkiraan.** Pemekatan volume 20 kali. Dengan *R* hampir 1, konsentrasi hampir 10 mg/mL dan perolehan sedikit di bawah 100 %.

**Penyelesaian.** (a) Dengan persamaan (17.9): *c*r = 0,50 × 20⁰·⁹⁸ = **9,4 mg/mL**; perolehan = (1/20)⁰·⁰² = **0,942** (94,2 %). (b) *c*r = 0,50 × 20⁰·⁹⁰ = **7,4 mg/mL**; perolehan = (1/20)⁰·¹⁰ = **0,741** (74,1 %).

**Memahami hasil.** Rejeksi yang hanya turun dari 98 % ke 90 % menghilangkan seperempat enzim. Itulah mengapa aturan praktis memilih MWCO sekitar sepertiga sampai setengah dari massa molar protein: lebih aman membuang waktu sedikit (pori kecil berarti fluks kecil) daripada membuang sampel. Periksa juga bahwa (b) konsisten: 7,4 mg/mL × 5,0 mL = 37 mg = 74 % dari 50 mg semula.
:::

Persamaan (17.9) menggambarkan pemekatan. Untuk **diafiltrasi**, volume retentat dijaga tetap dengan menambahkan penyangga baru secepat permeat keluar. Neraca bahan untuk zat dengan rejeksi *R*, setelah volume penyangga yang ditambahkan mencapai *N* kali volume retentat (*N* disebut jumlah **diavolume**), memberi:

$$\frac{c}{c_0} = \exp\left[-N(1 - R)\right] \qquad \text{(17.10)}$$

Untuk garam (*R* ≈ 0), konsentrasinya turun dengan faktor e setiap satu diavolume. Untuk protein (*R* mendekati 1), eksponennya hampir nol dan protein hampir tidak berkurang.

::: {.contoh}
**Contoh 17.15 · Berapa diavolume untuk mengganti penyangga?**

Larutan protein 50 mL dalam penyangga fosfat berisi NaCl 0,50 M harus dipindahkan ke penyangga tanpa NaCl dengan diafiltrasi pada volume tetap. Rejeksi NaCl 0, rejeksi protein 0,99. Hitung fraksi NaCl yang tersisa dan perolehan protein setelah 3, 5, dan 7 diavolume.

**Perkiraan.** e⁻³ ≈ 0,05, e⁻⁵ ≈ 0,007, e⁻⁷ ≈ 0,001. Protein kehilangan sekitar 1 % per diavolume.

**Penyelesaian.**

| Diavolume *N* | 3 | 5 | 7 |
|---|---|---|---|
| NaCl tersisa | 5,0 % (25 mM) | 0,67 % (3,4 mM) | 0,091 % (0,46 mM) |
| perolehan protein | 97,0 % | 95,1 % | 93,2 % |

**Memahami hasil.** Setiap diavolume tambahan menurunkan garam sekitar 2,7 kali tetapi juga mengambil sekitar 1 % protein. Batas yang wajar ditentukan oleh tujuan analisis: 5 diavolume (250 mL penyangga) sudah cukup untuk kebanyakan uji enzim, sedangkan untuk spektrometri massa yang sangat peka terhadap Na⁺ mungkin perlu 7 atau lebih, dengan membran yang rejeksinya lebih tinggi. Bandingkan dengan dialisis di Contoh 17.10: dialisis memakai penyangga jauh lebih banyak tetapi tidak memerlukan pompa dan hampir tidak kehilangan protein; diafiltrasi lebih cepat dan lebih hemat penyangga. Pola pikirnya sama dengan ekstraksi berulang: pengenceran bertahap yang kecil-kecil selalu mengalahkan satu pengenceran besar.
:::

::: {.kuis}
**Kuis cepat 17.7**

(a) Mengapa air yang lolos membran 0,22 µm dapat dianggap steril, tetapi belum tentu bebas virus? (b) Dengan *R* = 0,98, berapa perolehan bila 100 mL dipekatkan menjadi 1,0 mL?
:::
