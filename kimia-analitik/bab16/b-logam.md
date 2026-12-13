## 16.5 Ekstraksi ion logam dengan pengkelat

Ion logam terhidrasi seperti Cu(H₂O)₆²⁺ tidak dapat masuk ke kloroform: muatannya terlalu mahal untuk dilepas dari air. Tetapi bila ion itu dibungkus oleh ligan organik yang menetralkan muatannya dan menyelimuti permukaannya dengan gugus hidrokarbon, kompleks yang terbentuk berperilaku seperti molekul organik netral. Ligan semacam itu adalah **pengkelat** berupa asam lemah HL: 8-hidroksikuinolina (oksin), ditizon, dietilditiokarbamat, asetilaseton, dan dimetilglioksim (Bab 7).

Reaksi keseluruhannya, dengan pengkelat dilarutkan dalam fase organik, adalah

$$\text{M}^{n+}_\text{(aq)} + n\,\text{HL}_\text{(org)} \rightleftharpoons \text{ML}_{n\text{(org)}} + n\,\text{H}^+_\text{(aq)}$$

dengan tetapan ekstraksi *K*ex = [ML*n*]org[H⁺]ⁿ/([Mⁿ⁺][HL]ⁿorg). Bila logam di fase air sebagian besar berupa Mⁿ⁺ dan di fase organik seluruhnya berupa ML*n*, perbandingan distribusinya

$$D = K_\text{ex}\,\frac{[\text{HL}]^n_\text{org}}{[\text{H}^+]^n} \qquad \text{(16.7)}$$

Dalam bentuk logaritma: log *D* = log *K*ex + *n* log [HL]org + *n* pH. Grafik log *D* terhadap pH adalah garis lurus dengan kemiringan *n*, yaitu muatan ion logam. pH ketika *D* = 1 (separuh terekstraksi untuk volume sama) disebut **pH½**:

$$\text{pH}_{1/2} = -\frac{1}{n}\log K_\text{ex} - \log\,[\text{HL}]_\text{org} \qquad \text{(16.8)}$$

Karena kemiringannya *n*, ekstraksi berubah dari 1 % ke 99 % dalam rentang 4/*n* satuan pH: hanya 2 satuan untuk ion bermuatan 2+, dan 1,3 satuan untuk 3+. Dua logam dapat dipisahkan bila pH½-nya cukup berjauhan.

::: {.contoh}
**Contoh 16.9 · Memisahkan Cu dari Ni dengan oksin**

Dengan oksin 0,10 M dalam kloroform (volume sama dengan fase air), anggap log *K*ex = 1,8 untuk Cu²⁺ dan −2,2 untuk Ni²⁺ (nilai ilustratif yang mendekati data oksin–kloroform). (a) Hitung pH½ masing-masing. (b) Pada pH berapa Cu terekstraksi ≥ 99 % sedangkan Ni ≤ 1 %? (c) Apa yang terjadi bila pH dinaikkan ke 1,5?

**Perkiraan.** Selisih log *K*ex = 4 untuk *n* = 2 memberi selisih pH½ = 2 satuan. Cu perlu 1 satuan di atas pH½-nya untuk 99 %, Ni perlu 1 satuan di bawah pH½-nya untuk 1 %: pas di tengah.

**Penyelesaian.** (a) Cu: pH½ = −1,8/2 − log 0,10 = −0,9 + 1 = **0,1**. Ni: pH½ = 2,2/2 + 1 = **2,1**. (b) Cu 99 % memerlukan *D* ≥ 99, yaitu pH ≥ 0,1 + 1,0 = 1,1; Ni ≤ 1 % memerlukan *D* ≤ 0,0101, yaitu pH ≤ 2,1 − 1,0 = 1,1. Jadi tepat pada **pH 1,1** kedua syarat terpenuhi. (c) Pada pH 1,5: *D*Cu = 631 (99,8 %), tetapi *D*Ni = 0,063, sehingga **5,9 %** Ni ikut terekstraksi.

**Memahami hasil.** Selisih pH½ 2 satuan hanya memberi "jendela" selebar satu titik. Dalam praktik, analis memperlebar jendela dengan **penopengan**: EDTA, sianida, atau tartrat ditambahkan untuk mengikat logam pengganggu di fase air, sehingga *D*-nya turun tanpa banyak memengaruhi analit. Dua pemisahan kecil (pH dan penopeng) dikalikan menjadi satu pemisahan besar.
:::

::: {.dalam}
**Lebih dalam: dari mana *K*ex berasal?**

Ekstraksi kelat terdiri atas empat kesetimbangan yang lebih sederhana: (1) distribusi pengkelat, *K*D,HL = [HL]org/[HL]aq; (2) disosiasi pengkelat di air, *K*a = [H⁺][L⁻]/[HL]aq; (3) pembentukan kompleks di air, β*n* = [ML*n*]aq/([Mⁿ⁺][L⁻]ⁿ); (4) distribusi kompleks, *K*D,ML = [ML*n*]org/[ML*n*]aq.

Kalikan dan susun ulang:

$$K_\text{ex} = \frac{K_\text{D,ML}\,\beta_n\,K_\text{a}^n}{K_\text{D,HL}^n}$$

Bentuk ini menjelaskan banyak pengamatan. Pengkelat yang terlalu larut dalam pelarut organik (*K*D,HL besar) justru menurunkan *K*ex, karena ia "enggan" turun ke air untuk mengikat logam. Pengkelat yang lebih asam (*K*a besar) memungkinkan ekstraksi pada pH lebih rendah. Dan selektivitas antarlogam dengan pengkelat yang sama datang terutama dari β*n*: deret kestabilan kompleks Irving–Williams (Mn < Fe < Co < Ni < Cu > Zn) muncul langsung sebagai urutan pH½.

Asumsi tersembunyi di persamaan (16.7) juga patut diingat: logam di fase air dianggap hanya Mⁿ⁺. Bila ada hidroksokompleks atau kompleks dengan ligan lain (termasuk penopeng), *D* harus dikalikan fraksi α logam bebas, persis seperti α*HA* untuk asam lemah.
:::

Pengkelat lain yang sering dipakai: **ditizon** (difeniltiokarbazon) dalam CCl₄ atau kloroform untuk Pb, Hg, Cd, Zn, Cu, dan Ag dalam jumlah renik, dengan warna kompleks yang dapat langsung diukur secara spektrofotometri; **amonium pirolidinditiokarbamat** (APDC) dengan metil isobutil keton (MIBK) untuk memekatkan logam renik dari air sebelum spektrometri serapan atom, karena MIBK juga memperbaiki efisiensi pengabutan nyala; dan **asetilaseton** untuk Be, Al, dan Fe(III).

Persamaan (16.7) meramalkan *D* naik terus dengan pH. Dalam kenyataan, kurva log *D* biasanya mendatar lalu turun pada pH tinggi, karena dua alasan. Pertama, pengkelat sendiri adalah asam lemah: pada pH di atas p*K*a-nya, HL terion menjadi L⁻ dan pindah ke air, sehingga [HL]org turun. Oksin bahkan amfoter (p*K*a sekitar 5,0 untuk gugus NH⁺ dan 9,8 untuk gugus OH), sehingga juga tertarik ke air pada pH sangat rendah. Kedua, ion logam membentuk hidroksokompleks atau mengendap sebagai hidroksida. Karena itu setiap ekstraksi kelat punya **jendela pH**, bukan sekadar batas bawah.

Penopengan dapat dihitung dengan cara yang sama seperti reaksi samping lain: bila hanya fraksi αM logam di fase air yang berbentuk Mⁿ⁺ bebas, *D* dikalikan αM, dan pH½ bergeser sebesar −(1/*n*) log αM.

::: {.contoh}
**Contoh 16.10 · Penopeng memperlebar jendela Cu–Ni**

Lanjutkan Contoh 16.9. Suatu penopeng ditambahkan ke fase air sehingga hanya αNi = 1,0 × 10⁻³ dari nikel yang berupa Ni²⁺ bebas, sedangkan untuk tembaga αCu = 0,50. Hitung pH½ baru dan lebar jendela pH tempat Cu ≥ 99 % terekstraksi dan Ni ≤ 1 %.

**Perkiraan.** Untuk *n* = 2, αNi = 10⁻³ menggeser pH½ nikel naik 1,5 satuan; αCu = 0,5 hanya menggeser tembaga 0,15. Jendela yang semula selebar nol menjadi sekitar 1,3 satuan.

**Penyelesaian.** pH½(Cu) = 0,1 − (1/2) log 0,50 = **0,25**; pH½(Ni) = 2,1 − (1/2) log (1,0 × 10⁻³) = **3,6**. Cu ≥ 99 % pada pH ≥ 0,25 + 1,0 = 1,25; Ni ≤ 1 % pada pH ≤ 3,6 − 1,0 = 2,6. Jendela: **pH 1,25–2,6**, selebar 1,35 satuan.

**Memahami hasil.** Tanpa penopeng, analis harus mengatur pH tepat 1,1; dengan penopeng, bufer biasa sudah cukup. Penopeng yang baik mengikat pengganggu jauh lebih kuat daripada analit, sehingga selisih α yang besar (di sini 500 kali) diterjemahkan menjadi selisih pH½. Inilah gagasan yang sama dengan EDTA bersyarat di Bab 11: tetapan nyata dikalikan fraksi spesies yang benar-benar bereaksi.
:::

Kadang dua pereaksi bersama-sama mengekstraksi jauh lebih baik daripada jumlah masing-masing. Pada **ekstraksi sinergis**, kelat logam yang masih memiliki molekul air terkoordinasi (sehingga agak hidrofilik) menerima pereaksi netral kedua, misalnya tributil fosfat (TBP), yang menggantikan air itu. Kompleks campuran menjadi lebih "berminyak", dan *D* dapat naik ratusan sampai ribuan kali. Contoh klasik adalah ekstraksi uranium dan lantanida dengan tenoiltrifluoroaseton (TTA) ditambah TBP, yang dipakai dalam pengolahan bahan bakar nuklir dan pemisahan unsur tanah jarang.

::: {.kuis}
**Kuis cepat 16.5**

(a) Bila konsentrasi oksin dinaikkan dari 0,10 ke 1,0 M, berapa besar pergeseran pH½ untuk ion bermuatan 2+? (b) Mengapa ekstraksi logam bermuatan 3+ lebih "tajam" terhadap pH daripada logam bermuatan 2+?
:::

## 16.6 Ekstraksi pasangan ion

Cara kedua membawa ion ke fase organik adalah memasangkannya dengan ion lawan yang besar dan berminyak, sehingga keduanya berpindah bersama sebagai **pasangan ion** yang netral. Ion amonium kuaterner (tetrabutilamonium, Bu₄N⁺) atau tetrafenilarsonium (Ph₄As⁺) membawa anion seperti ClO₄⁻, MnO₄⁻, atau ReO₄⁻; sebaliknya, anion besar seperti tetrafenilborat atau surfaktan alkil sulfat membawa kation organik. Untuk pasangan Q⁺X⁻:

$$\text{Q}^+_\text{(aq)} + \text{X}^-_\text{(aq)} \rightleftharpoons \text{QX}_\text{(org)} \qquad D_\text{X} = K_\text{ex}[\text{Q}^+]_\text{aq}$$

Perbandingan distribusi anion naik sebanding dengan konsentrasi ion lawan, sehingga analis dapat mengaturnya dengan menambah pereaksi. Ion yang lebih besar dan lebih "lunak" (muatan tersebar, hidrasi lemah) lebih mudah diekstraksi: urutannya kira-kira ClO₄⁻ > I⁻ > NO₃⁻ > Br⁻ > Cl⁻ > SO₄²⁻, kebalikan dari energi hidrasinya.

Dua penerapan klasik:

1. **Besi dari baja.** Dalam HCl sekitar 6 M, Fe(III) membentuk FeCl₄⁻, yang terekstraksi ke dietil eter sebagai pasangan ion dengan H⁺ yang tersolvasi eter. Langkah ini membuang sebagian besar besi dari larutan baja, sehingga unsur paduan yang sedikit (Ni, Cr, Mn, Co) tertinggal di air dan dapat ditentukan tanpa gangguan besi.
2. **Surfaktan anionik dalam air.** Deterjen alkilbenzena sulfonat (R–SO₃⁻) dipasangkan dengan kation biru metilena dan diekstraksi ke kloroform; warna biru fase organik diukur secara spektrofotometri. Hasilnya disebut zat aktif biru metilena (MBAS), dipakai dalam pemantauan air limbah.

::: {.contoh}
**Contoh 16.11 · Membuang besi dari larutan baja**

Larutan 1,00 g baja dalam 50 mL HCl 6 M diekstraksi dengan dietil eter (volume sama). Anggap *D*Fe = 50 dan *D*Ni ≈ 0,001 pada kondisi ini. (a) Berapa persen besi tertinggal setelah satu dan dua kali ekstraksi? (b) Berapa persen nikel hilang ke eter setelah dua kali?

**Perkiraan.** Satu kali dengan *D* = 50: sekitar 2 % besi tertinggal; dua kali: sekitar 0,04 %. Nikel hampir tidak terekstraksi.

**Penyelesaian.** (a) *q* = 1/(1 + 50) = 0,0196 per ekstraksi: tertinggal **1,96 %** setelah satu kali dan 0,0196² = **0,038 %** setelah dua kali. (b) Nikel tertinggal (1/1,001)² = 0,998; hilang **0,2 %**.

**Memahami hasil.** Baja berkadar Ni 0,5 % mengandung besi sekitar 200 kali lebih banyak dari nikel. Setelah dua kali ekstraksi, besi yang tersisa hanya sekitar 0,0004 × 200 = 0,08 kali jumlah nikel: dari pengganggu utama menjadi pengotor kecil. Perhatikan bahwa di sini **matriks** yang diekstraksi, bukan analit. Ekstraksi dapat dipakai dua arah: mengambil analit dari matriks, atau mengambil matriks dari analit.
:::

Kation logam alkali juga dapat dibawa ke fase organik dengan cara yang lebih halus: dibungkus oleh **eter mahkota**, cincin polieter yang rongganya pas untuk ion tertentu. 18-mahkota-6 mengikat K⁺ jauh lebih kuat dari Na⁺, karena diameter rongganya hampir sama dengan diameter K⁺. Kompleks bermuatan itu lalu terekstraksi sebagai pasangan ion dengan anion besar seperti pikrat. Charles Pedersen, yang menemukan eter mahkota secara kebetulan pada tahun 1960-an, berbagi Hadiah Nobel Kimia 1987 karena membuka bidang kimia "inang–tamu". Gagasan rongga yang cocok ukuran ini kembali di elektrode selektif K⁺ berbasis valinomisin (Bab 12).

::: {.contoh}
**Contoh 16.12 · Mengatur *D* dengan konsentrasi ion lawan**

Anion X⁻ diekstraksi ke kloroform sebagai pasangan ion dengan Bu₄N⁺. Anggap *K*ex = 1 × 10⁴ untuk perklorat dan 1 untuk klorida (nilai ilustratif yang mencerminkan urutan hidrasi). Hitung *D* dan persen terekstraksi (volume sama) masing-masing bila [Bu₄N⁺]aq = 1,0 × 10⁻³ M dan 1,0 × 10⁻² M.

**Perkiraan.** *D* = *K*ex[Q⁺]: perklorat *D* = 10 dan 100, klorida 0,001 dan 0,01.

**Penyelesaian.**

| [Bu₄N⁺] (M) | *D* perklorat | perklorat terekstraksi | *D* klorida | klorida terekstraksi |
|---|---|---|---|---|
| 1,0 × 10⁻³ | 10 | 90,9 % | 0,0010 | 0,10 % |
| 1,0 × 10⁻² | 100 | 99,0 % | 0,010 | 0,99 % |

**Memahami hasil.** Menaikkan pereaksi sepuluh kali menaikkan *D* kedua anion sepuluh kali, sehingga faktor pemisahannya tetap 10⁴; yang berubah hanya posisi kedua zat. Pilihan [Q⁺] adalah kompromi: cukup tinggi agar analit hampir tuntas terekstraksi, cukup rendah agar klorida (yang biasanya jauh lebih banyak di sampel air) tidak ikut terbawa dalam jumlah berarti. Bila klorida 1000 kali lebih banyak dari perklorat, 1 % klorida yang ikut berarti 10 kali lebih banyak dari perkloratnya sendiri.
:::

::: {.kuis}
**Kuis cepat 16.6**

(a) Bila konsentrasi Bu₄N⁺ di fase air dilipatduakan, bagaimana *D* perklorat berubah? (b) Mengapa sulfat jauh lebih sukar diekstraksi sebagai pasangan ion daripada perklorat?
:::

## 16.7 Distribusi lawan arus (Craig)

Ekstraksi berulang di subbab 16.3 selalu memakai fase air yang sama dan pelarut organik yang segar. Itu baik untuk mengambil satu zat dari matriks, tetapi buruk untuk memisahkan dua zat yang *D*-nya berdekatan, karena kedua zat terus ikut terambil. Pada tahun 1940-an Lyman Craig membuat cara yang lebih cerdas: **distribusi lawan arus**. Bayangkan deretan tabung bernomor 0, 1, 2, ..., masing-masing berisi fase bawah dengan volume sama. Sampel dimasukkan ke tabung 0, ditambah fase atas, dikocok, dan dibiarkan memisah. Lalu **semua fase atas digeser satu tabung ke kanan** sekaligus, fase atas segar masuk ke tabung 0, dan semua tabung dikocok lagi. Langkah ini diulang *n* kali.

Bila *p* adalah fraksi zat yang berada di fase atas setelah setimbang (*p* = *DR*/(1 + *DR*), dengan *R* perbandingan volume fase atas terhadap bawah) dan *q* = 1 − *p*, maka setelah *n* pemindahan fraksi zat di tabung *r* mengikuti **sebaran binomial**:

$$T_{n,r} = \frac{n!}{r!\,(n-r)!}\,p^r q^{n-r} \qquad \text{(16.9)}$$

Puncak sebaran berada di tabung *r* ≈ *np* dan lebarnya (simpangan baku) √(*npq*). Kedua zat bergerak sepanjang deret tabung dengan "kecepatan" *p* yang berbeda. Jarak antarpuncak naik sebanding *n*, sedangkan lebar puncak hanya naik sebanding √*n*: makin banyak pemindahan, makin terpisah.

![Gambar 16.2 Distribusi lawan arus dua zat dengan *D* = 1 dan *D* = 2 (*R* = 1). Setelah 20 pemindahan (kiri) kedua sebaran tumpang tindih lebar; setelah 100 pemindahan (kanan) puncaknya di tabung 50 dan 67, sedangkan simpangan bakunya hanya 5,0 dan 4,7 tabung, sehingga keduanya hampir terpisah.](fig/craig.png)

::: {.contoh}
**Contoh 16.13 · Berapa pemindahan untuk memisahkan D = 1 dan D = 2?**

Dua zat dengan *D* = 1 dan *D* = 2 (*R* = 1) dipisahkan dengan distribusi lawan arus. (a) Hitung posisi puncak dan lebar masing-masing setelah 20 dan 100 pemindahan. (b) Dengan resolusi *R*s = (jarak puncak)/(4 × lebar rata-rata), berapa pemindahan yang diperlukan untuk *R*s = 1,5 (pemisahan baseline)?

**Perkiraan.** Faktor pemisahan satu tahap hanya 2. Dengan satu corong pisah, kedua zat terbagi 50 % dan 67 % ke fase atas: tidak ada pemisahan berarti. Diperlukan ratusan tahap.

**Penyelesaian.** (a) *p*₁ = 1/2 = 0,500; *p*₂ = 2/3 = 0,667.

| *n* | puncak zat 1 | lebar zat 1 | puncak zat 2 | lebar zat 2 | *R*s |
|---|---|---|---|---|---|
| 20 | 10,0 | 2,24 | 13,3 | 2,11 | 0,38 |
| 100 | 50,0 | 5,00 | 66,7 | 4,71 | 0,86 |

(b) *R*s sebanding √*n*: *n* = 100 × (1,5/0,86)² ≈ **306 pemindahan**.

**Memahami hasil.** Tiga ratus pemindahan dengan corong pisah adalah pekerjaan berhari-hari; alat Craig yang bergerak otomatis mengerjakannya dalam beberapa jam. Rumus "resolusi naik sebanding akar jumlah tahap" akan muncul lagi tanpa perubahan di kromatografi (Bab 18), dengan pelat teoretis menggantikan tabung Craig. Kromatografi adalah distribusi lawan arus yang tabungnya dibuat sangat kecil dan sangat banyak.
:::

Pemisahan yang sebenarnya diambil analis dari alat Craig adalah **potongan**: tabung 0 sampai *r*c digabung sebagai satu fraksi, sisanya sebagai fraksi lain. Kemurnian dan perolehan kembali setiap fraksi dihitung dengan menjumlahkan persamaan (16.9) untuk tabung-tabung itu.

::: {.contoh}
**Contoh 16.14 · Memotong deret tabung**

Lanjutkan Contoh 16.13 dengan *n* = 100. Tabung 0–58 digabung sebagai fraksi A dan tabung 59–100 sebagai fraksi B. Dengan menjumlahkan sebaran binomial, fraksi zat 1 (*p* = 0,500) yang berada di tabung 0–58 adalah 0,956, dan fraksi zat 2 (*p* = 0,667) di sana 0,043. Hitung kemurnian dan perolehan kembali kedua fraksi untuk campuran awal 1 : 1. Bagaimana hasilnya bila *n* = 300 dan potongan di tabung 174 (zat 1: 0,998; zat 2: 0,001)?

**Perkiraan.** Dengan *R*s = 0,86 kedua puncak masih bertumpang tindih: kemurnian sekitar 95 %. Dengan *n* = 300, *R*s ≈ 1,5: kemurnian di atas 99 %.

**Penyelesaian.** *n* = 100: fraksi A berisi 0,956 zat 1 dan 0,043 zat 2; kemurnian A = 0,956/0,999 = **95,7 %**, perolehan kembali zat 1 **95,6 %**. Fraksi B berisi 0,044 zat 1 dan 0,957 zat 2; kemurnian B = **95,6 %**. *n* = 300: kemurnian A = 0,998/0,999 = **99,9 %**, perolehan kembali zat 1 **99,8 %**.

**Memahami hasil.** Potongan di tabung 58 dipilih di tempat kedua kurva sama tingginya, sehingga kedua fraksi sama murni. Menggeser potongan ke kiri menaikkan kemurnian A tetapi menurunkan perolehannya: kompromi yang sama dengan distilasi sederhana (subbab 15.4), kini dalam bentuk dua lonceng yang bertumpang tindih. Menaikkan *n* tiga kali (resolusi naik √3 kali) mengubah kemurnian dari 95,7 % menjadi 99,9 %, karena ekor sebaran binomial menipis sangat cepat.
:::

::: {.ilmuwan}
**Jejak ilmuwan · Lyman Craig dan kereta tabung kaca**

Lyman C. Craig (1906–1974) bekerja di Institut Rockefeller di New York sejak 1933. Masalahnya adalah masalah analis yang paling klasik: ia harus memurnikan dan mencirikan zat yang tersedia hanya dalam jumlah sangat sedikit, di antaranya obat antimalaria atabrin (mepakrin) yang dipelajarinya dengan mengukur sebarannya di antara dua lapisan pelarut. Ekstraksi biasa terlalu kasar, dan kristalisasi sering gagal untuk zat sesedikit itu.

Pada tahun 1944, dalam *Journal of Biological Chemistry*, Craig memaparkan cara mengulang ekstraksi secara teratur dan menganalisis sebaran hasilnya dengan rumus binomial. Alat pertamanya berupa sel-sel yang dibor dalam satu balok baja tahan karat. Bersama peniup kaca Otto Post, ia kemudian merancang "kereta" ratusan tabung kaca yang saling terhubung, diterbitkan dalam *Analytical Chemistry* tahun 1949, yang dapat digoyang dan digeser secara otomatis. Alat ini dipakai untuk memurnikan antibiotik, hormon peptida, dan protein kecil pada masa sebelum kromatografi cair kinerja tinggi.

*Pelajaran untuk kita:* Craig tidak mencari pelarut ajaib dengan faktor pemisahan raksasa. Ia menerima faktor pemisahan yang kecil dan mengubah masalahnya menjadi masalah **pengulangan yang teratur dan dapat dihitung**. Sebaran binomial memberi tahu sebelumnya berapa tahap yang diperlukan, sehingga eksperimen dirancang, bukan ditebak.
:::

::: {.kuis}
**Kuis cepat 16.7**

(a) Setelah 20 pemindahan, berapa fraksi zat dengan *p* = 0,5 yang berada tepat di tabung 10? (b) Mengapa memperbesar *n* empat kali hanya melipatduakan resolusi?
:::
