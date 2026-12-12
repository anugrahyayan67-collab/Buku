## 11.8 Cara titrasi: langsung, balik, penggantian, tidak langsung

Karena EDTA bereaksi 1 : 1 dengan hampir semua logam, persoalannya jarang "dapatkah EDTA bereaksi?", tetapi "dapatkah titik akhirnya dilihat dengan baik?". Empat cara titrasi menjawab persoalan itu untuk keadaan yang berbeda.

**Titrasi langsung.** Logam dalam bufer dititrasi dengan EDTA memakai indikator yang cocok. Ini cara terbaik bila ada indikator yang baik dan reaksinya cepat: Ca, Mg, Zn, Cd, Pb, Mn (dengan asam askorbat supaya tidak teroksidasi), Cu dengan indikator yang sesuai.

**Titrasi balik.** EDTA berlebih yang diketahui jumlahnya ditambahkan ke sampel, lalu kelebihannya dititrasi dengan larutan baku logam kedua (biasanya Zn²⁺ atau Mg²⁺). Cara ini dipakai bila:

- logam bereaksi **lambat** dengan EDTA (Al³⁺, Cr³⁺, Co³⁺), sehingga EDTA berlebih dan pemanasan memberi waktu reaksi selesai;
- logam **menghalangi** indikator (Al³⁺, Cu²⁺, Ni²⁺, Co²⁺, Fe³⁺);
- logam **mengendap** pada pH titrasi tanpa EDTA, tetapi tetap larut bila EDTA sudah ada sejak awal;
- sampel berupa **padatan** yang larut lambat dalam EDTA, misalnya endapan BaSO₄ atau PbSO₄.

Logam kedua harus membentuk kompleks EDTA yang lebih lemah atau lebih lambat dari analit, supaya ia tidak merebut EDTA dari kompleks analit.

::: {.contoh}
**Contoh 11.10 · Aluminium hidroksida dalam tablet antasid**

Satu tablet antasid dilarutkan dalam HCl dan diencerkan menjadi 100,0 mL. Alikuot 10,00 mL diberi 25,00 mL EDTA 0,05000 M, didihkan beberapa menit pada pH sekitar 4,5, didinginkan, dibufer pada pH 5–6, lalu kelebihan EDTA dititrasi dengan Zn²⁺ 0,02000 M memakai jingga xilenol sampai 44,62 mL. Hitung massa Al(OH)₃ per tablet.

**Perkiraan.** EDTA 1,25 mmol, Zn sekitar 0,9 mmol, jadi Al sekitar 0,36 mmol per alikuot, 3,6 mmol per tablet, dikali 78 g/mol ≈ 280 mg.

**Penyelesaian.** mol EDTA = 25,00 × 0,05000 = 1,2500 mmol; mol Zn = 44,62 × 0,02000 = 0,8924 mmol; mol Al = 1,2500 − 0,8924 = 0,3576 mmol per 10,00 mL; per tablet 3,576 mmol; massa Al(OH)₃ = 3,576 × 78,00 = **278,9 mg**.

**Memahami hasil.** Nilai ini masuk akal untuk antasid yang biasanya mengandung 200–400 mg Al(OH)₃ per tablet. Magnesium hidroksida yang sering ikut dalam tablet antasid tidak mengganggu: pada pH 5–6 log *K*′MgY hanya sekitar 2–4 (Otak-atik subbab 11.4), sehingga Mg²⁺ hampir tidak mengikat EDTA. Pemilihan pH di sini bekerja sebagai pemisahan.
:::

::: {.dalam}
**Lebih dalam: mengapa seng tidak merebut EDTA dari aluminium?**

Lihat Tabel D.2: log *K*f AlY⁻ = 16,4 dan ZnY²⁻ = 16,5. Secara termodinamika seng sedikit **lebih** kuat. Bila semuanya mencapai kesetimbangan, Zn²⁺ berlebih di akhir titrasi balik seharusnya menggeser sebagian Al³⁺ dari AlY⁻, dan titik akhirnya akan datang terlambat. Mengapa cara ini tetap berhasil?

Jawabannya kinetika. Ion Al³⁺ yang kecil dan bermuatan tinggi menukar ligannya sangat lambat: molekul air di sekitar Al(H₂O)₆³⁺ ditukar sekitar satu kali per detik, sedangkan di sekitar Zn²⁺ sekitar sepuluh juta kali per detik. Lambatnya sama di dua arah. Pembentukan AlY⁻ memerlukan pendidihan, dan penguraiannya, yang diperlukan supaya Zn²⁺ dapat masuk, sama lambatnya pada suhu kamar. Selama titrasi balik yang berlangsung beberapa menit, AlY⁻ **inert** dan seng hanya melihat EDTA bebas. Titrasi balik aluminium adalah contoh langka ketika kimia analitik sengaja bergantung pada lambatnya reaksi, bukan pada kesetimbangan. Karena itu titrasi baliknya harus dikerjakan pada suhu kamar dan tanpa menunggu lama di dekat titik akhir.
:::

**Titrasi penggantian.** Bila tidak ada indikator yang baik untuk analit M, sampel diberi kelebihan kompleks MgY²⁻ (atau ZnY²⁻). Analit dengan kompleks EDTA yang lebih kuat menggantikan magnesium:

$$\text{M}^{n+} + \text{MgY}^{2-} \rightleftharpoons \text{MY}^{n-4} + \text{Mg}^{2+}$$

Mg²⁺ yang terlepas, yang jumlahnya sama dengan analit, lalu dititrasi dengan EDTA memakai EBT. Cara ini dipakai, misalnya, untuk Hg²⁺ dan Pb²⁺. Trik magnesium untuk kalsium (subbab 11.7) adalah versi kecil dari gagasan yang sama.

**Titrasi tidak langsung.** Anion dan zat yang tidak membentuk kompleks dengan EDTA dapat ditentukan lewat logam yang mengendapkannya. Sulfat diendapkan dengan Ba²⁺ berlebih, lalu kelebihan Ba²⁺ dititrasi; fosfat diendapkan sebagai MgNH₄PO₄, endapannya dilarutkan, lalu Mg²⁺ dititrasi; sianida dapat ditentukan dengan menambahkan Ni²⁺ berlebih (membentuk Ni(CN)₄²⁻) dan menitrasi kelebihan nikel.

::: {.contoh}
**Contoh 11.11 · Sulfat dalam air sumur secara tidak langsung**

Sebanyak 50,00 mL air sumur (setelah kation dihilangkan dengan penukar ion) diasamkan dan dipanaskan dengan 25,00 mL BaCl₂ 0,02000 M. Setelah BaSO₄ mengendap, larutan dibufer pada pH 10, diberi sedikit MgY²⁻ dan EBT, lalu kelebihan Ba²⁺ dititrasi dengan EDTA 0,01000 M sampai 18,40 mL. Hitung sulfat dalam mg/L.

**Perkiraan.** Ba 0,5 mmol, EDTA 0,18 mmol, sulfat sekitar 0,32 mmol dalam 50 mL, sekitar 6 mmol/L × 96 ≈ 600 mg/L.

**Penyelesaian.** mol Ba²⁺ = 25,00 × 0,02000 = 0,5000 mmol; Ba sisa = 18,40 × 0,01000 = 0,1840 mmol; sulfat = 0,3160 mmol; konsentrasi = 0,3160 × 96,06/0,05000 L = **607 mg/L**.

**Memahami hasil.** Dua hal membuat cara ini bekerja. Kation sampel (terutama Ca²⁺ dan Mg²⁺) harus dihilangkan dahulu, karena mereka akan ikut dititrasi sebagai "barium sisa". Dan barium sendiri kompleks EDTA-nya lemah (log *K*′ 7,4 pada pH 10, tabel subbab 11.4), sehingga trik MgY²⁻ diperlukan supaya EBT memberi titik akhir yang jelas. Air dengan sulfat di atas sekitar 250 mg/L mulai terasa pahit dan bersifat pencahar bagi orang yang tidak terbiasa.
:::

::: {.kuis}
**Kuis cepat 11.8**

(a) Sebanyak 25,00 mL larutan Ni²⁺ diberi 50,00 mL EDTA 0,01000 M; kelebihannya dititrasi dengan Mg²⁺ 0,01000 M (EBT, pH 10) sampai 21,40 mL. Hitung [Ni²⁺]. (b) Mengapa Mg²⁺ dapat dipakai sebagai titran balik untuk nikel tanpa masalah merebut EDTA?
:::

## 11.9 Selektivitas: pengaturan pH, penopengan, dan pembukaan topeng

EDTA hampir tidak memilih. Untuk menitrasi satu logam di tengah logam lain, kita mengubah persaingannya, dengan tiga cara.

**Pengaturan pH.** Logam dengan *K*f sangat besar dapat dititrasi dalam larutan asam, ketika logam lain belum bereaksi dengan EDTA (Otak-atik subbab 11.4). Syarat kasarnya: log *K*′ analit ≳ 8 dan log *K*′ pengganggu ≲ 1–2 pada pH yang sama.

::: {.contoh}
**Contoh 11.12 · Besi(III) di samping seng pada pH 2**

Larutan mengandung Fe³⁺ dan Zn²⁺, masing-masing sekitar 0,01 M. Fe³⁺ dititrasi pada pH 2,0 (indikator asam sulfosalisilat, ungu → kuning pucat, larutan dihangatkan). (a) Hitung log *K*′ FeY⁻ dan ZnY²⁻ pada pH 2. (b) Di titik ekuivalen besi (*C*FeY sekitar 0,005 M), berapa perbandingan [ZnY]/[Zn′]? (c) Bagaimana seng kemudian ditentukan?

**Perkiraan.** log αY⁴⁻ pada pH 2 adalah −13,6. Besi: 25,1 − 13,6 ≈ 11,5. Seng: 16,5 − 13,6 ≈ 2,9.

**Penyelesaian.** (a) log *K*′FeY = **11,51**; log *K*′ZnY = **2,91**. (b) Di titik ekuivalen besi, [Y′] = √(*C*FeY/*K*′FeY) = √(0,005/3,2 × 10¹¹) = 1,2 × 10⁻⁷ M. Perbandingan seng terikat terhadap seng bebas = *K*′ZnY[Y′] = 10²·⁹¹ × 1,2 × 10⁻⁷ = **1,0 × 10⁻⁴**; hanya 0,01 % seng ikut terikat. (c) Sesudah titik akhir besi, pH dinaikkan ke 5–6 dengan bufer asetat, lalu seng dititrasi dengan EDTA memakai jingga xilenol. FeY⁻ yang sudah terbentuk tidak terganggu, karena log *K*′-nya pada pH 5 bahkan lebih besar.

**Memahami hasil.** Pada pH 2, proton menjadi "penopeng" untuk seng. Satu larutan, dua titrasi berurutan, dua hasil. Cara yang sama dipakai untuk Bi³⁺ (pH 1–2) lalu Pb²⁺ (pH 5–6) dalam paduan solder.
:::

**Penopengan.** **Zat penopeng** (*masking agent*) adalah ligan yang mengikat pengganggu begitu kuat sehingga EDTA tidak dapat merebutnya, tetapi tidak mengikat analit (atau mengikatnya lemah). Dalam bahasa subbab 11.6, zat penopeng membuat αM pengganggu sangat kecil sehingga *K*″-nya jatuh jauh di bawah 10⁸.

| Zat penopeng | Logam yang ditopengi | Catatan |
|---|---|---|
| sianida, CN⁻ | Zn, Cd, Hg, Cu, Ni, Co, Ag, Fe(II) | hanya dalam larutan basa (pH > 9), di lemari asam; tidak menopengi Mg, Ca, Mn, Pb |
| trietanolamina | Al, Fe(III), Mn | pada pH 10; dipakai pada titrasi kesadahan air yang mengandung besi dan aluminium |
| fluorida, F⁻ | Al, juga Ca dan Mg (mengendap sebagai fluorida) | membedakan Al dari logam lain |
| iodida, I⁻ | Hg | HgI₄²⁻ |
| 2,3-dimerkaptopropanol | Hg, Cd, Zn, Pb, Bi | ligan belerang |

**Pembukaan topeng.** Beberapa topeng dapat dilepas dengan reagen yang menghancurkan zat penopengnya. Yang paling terkenal adalah formaldehida yang membebaskan seng dan kadmium dari kompleks sianidanya, karena formaldehida bereaksi dengan sianida membentuk glikolonitril:

$$\text{Zn(CN)}_4^{2-} + 4\,\text{HCHO} + 4\,\text{H}_2\text{O} \longrightarrow \text{Zn}^{2+} + 4\,\text{HOCH}_2\text{CN} + 4\,\text{OH}^-$$

Tembaga dan nikel tidak dibebaskan oleh formaldehida dalam kondisi yang sama, sehingga mereka tetap tertopengi.

::: {.contoh}
**Contoh 11.13 · Magnesium dan seng dalam satu alikuot**

Sebanyak 25,00 mL larutan berisi Mg²⁺ dan Zn²⁺ dibufer pada pH 10 dengan amonia, diberi KCN berlebih (menopengi seng) dan EBT, lalu dititrasi dengan EDTA 0,01000 M sampai biru pada 12,40 mL. Kemudian ditambahkan formaldehida; warna kembali merah anggur, dan titrasi dilanjutkan sampai biru lagi dengan tambahan 8,75 mL. Hitung Mg dan Zn dalam mg/L.

**Perkiraan.** Mg 0,124 mmol × 24 ≈ 3 mg dalam 25 mL, sekitar 120 mg/L. Zn 0,0875 mmol × 65 ≈ 5,7 mg, sekitar 230 mg/L.

**Penyelesaian.** Mg = 12,40 × 0,01000 × 24,305 = 3,014 mg dalam 25,00 mL = **120,6 mg/L**. Zn = 8,75 × 0,01000 × 65,38 = 5,721 mg = **228,8 mg/L**.

**Memahami hasil.** Warna yang kembali merah setelah formaldehida adalah tanda langsung bahwa seng baru saja dibebaskan dan mengikat EBT. Titrasi kedua hanya menghitung seng, karena magnesium sudah menjadi MgY²⁻ di titrasi pertama. Dua catatan keselamatan: KCN tidak boleh pernah ditambahkan ke larutan asam (HCN menguap), dan sisa larutan bersianida harus dioksidasi (misalnya dengan hipoklorit dalam suasana basa) sebelum dibuang.
:::

::: {.kuis}
**Kuis cepat 11.9**

(a) Dalam larutan Fe³⁺ dan Ca²⁺, pada pH berapa Fe³⁺ dapat dititrasi tanpa gangguan kalsium? Hitung log *K*′CaY pada pH tersebut. (b) Mengapa trietanolamina ditambahkan pada titrasi kesadahan air yang mengandung sedikit besi?
:::

## 11.10 Kesadahan air dan penerapan lain

**Kesadahan** air adalah jumlah ion logam bervalensi dua, praktis Ca²⁺ dan Mg²⁺, yang mengendapkan sabun dan membentuk kerak. Bila air mengandung hidrogenkarbonat, pemanasan mengendapkan sebagian kalsium sebagai CaCO₃ (Ca²⁺ + 2HCO₃⁻ → CaCO₃ + CO₂ + H₂O); bagian ini disebut **kesadahan sementara** (kesadahan karbonat), sisanya **kesadahan tetap**.

Karena kalsium dan magnesium berbeda massa, kesadahan dinyatakan sebagai jumlah zat yang setara dengan satu zat acuan. Yang paling umum adalah **mg CaCO₃/L**: jumlah mol Ca + Mg dikalikan 100,09 g/mol. Satuan lama masih ditemukan di label dan buku:

| Satuan | Definisi | Setara dengan |
|---|---|---|
| mg CaCO₃/L (ppm) | mol (Ca + Mg) × 100,09 g/mol per liter | 1 |
| derajat Jerman, °dH | 10 mg CaO/L | 17,85 mg CaCO₃/L |
| derajat Prancis, °fH | 10 mg CaCO₃/L | 10 mg CaCO₃/L |
| derajat Clark (Inggris) | 1 *grain* CaCO₃ per galon Inggris | 14,25 mg CaCO₃/L |
| mmol/L | mol (Ca + Mg) per liter | 100,09 mg CaCO₃/L |

Klasifikasi yang sering dipakai: lunak di bawah 60 mg CaCO₃/L, agak sadah 60–120, sadah 120–180, dan sangat sadah di atas 180.

**Prosedurnya** adalah hasil langsung dari subbab 11.4–11.7:

- **Kesadahan total**: sampel dibufer pada pH 10 dengan NH₃/NH₄Cl, diberi EBT atau kalmagit (dengan MgY²⁻ bila magnesium kurang), dititrasi dengan EDTA sampai merah anggur menjadi biru. Ca dan Mg sama-sama terhitung.
- **Kesadahan kalsium**: sampel dibasakan dengan NaOH sampai pH 12–13. Mg²⁺ mengendap sebagai Mg(OH)₂ dan tidak bereaksi; Ca²⁺ dititrasi dengan murexida atau kalkon.
- **Magnesium**: selisih keduanya.

::: {.contoh}
**Contoh 11.14 · Kesadahan air sumur kapur**

Sebanyak 50,00 mL air sumur dititrasi pada pH 10 (EBT) dengan EDTA 0,01000 M sampai 21,38 mL. Alikuot 50,00 mL lain, pada pH 12,5 dengan kalkon, memerlukan 14,06 mL. Hitung kesadahan total dalam mg CaCO₃/L, °dH, °fH, dan derajat Clark, serta Ca dan Mg dalam mg/L.

**Perkiraan.** 0,21 mmol dalam 50 mL ≈ 4,3 mmol/L ≈ 430 mg CaCO₃/L: sangat sadah, khas air dari batuan kapur.

**Penyelesaian.**

- Ca + Mg = 21,38 × 0,01000/50,00 = 4,276 × 10⁻³ M = 4,276 mmol/L; kesadahan total = 4,276 × 100,09 = **428,0 mg CaCO₃/L** = 428,0/17,85 = **24,0 °dH** = **42,8 °fH** = 428,0/14,25 = **30,0 derajat Clark**.
- Ca = 14,06 × 0,01000/50,00 = 2,812 mmol/L × 40,08 = **112,7 mg/L**.
- Mg = (4,276 − 2,812) mmol/L × 24,31 = **35,6 mg/L**.

**Memahami hasil.** Air ini jauh di atas batas "sangat sadah", tetapi masih di bawah batas 500 mg CaCO₃/L yang lama dipakai dalam peraturan air minum di Indonesia. Kesadahan terutama soal kenyamanan dan kerak pada ketel, bukan keracunan. Bandingkan dengan ketelitian yang dilaporkan Biedermann dan Schwarzenbach, sekitar 0,2 °fH: angka 42,8 °fH di atas dapat ditentukan sampai sekitar setengah persen, jauh lebih baik dari "busa yang bertahan lima menit".
:::

**Penerapan lain.** Titrasi EDTA dipakai di hampir setiap bidang yang mengukur logam pada tingkat persen sampai ppm:

- kalsium dalam susu, suplemen, semen, dan batu kapur; magnesium dalam garam Epsom dan pupuk;
- seng, tembaga, timbal, dan nikel dalam paduan, larutan penyepuhan, dan bijih (dengan pengaturan pH dan penopengan);
- aluminium dalam antasid dan tawas;
- sulfat, fosfat, dan sianida secara tidak langsung.

::: {.contoh}
**Contoh 11.15 · Kalsium dalam tablet suplemen**

Satu tablet suplemen kalsium (dengan label 500 mg Ca sebagai CaCO₃) dilarutkan dalam HCl encer dan diencerkan menjadi 250,0 mL. Alikuot 10,00 mL dibasakan sampai pH 12,5 dan dititrasi dengan EDTA 0,02000 M memakai kalkon sampai 24,92 mL. Apakah kadar sesuai label?

**Perkiraan.** 500 mg Ca = 12,5 mmol per tablet; per alikuot 0,50 mmol; dibagi 0,02 M = 25 mL. Volume yang teramati sangat dekat.

**Penyelesaian.** mol Ca per alikuot = 24,92 × 0,02000 = 0,4984 mmol; per tablet 0,4984 × 25,00 = 12,46 mmol; massa Ca = 12,46 × 40,078 = **499,4 mg**, yaitu 99,9 % dari label.

**Memahami hasil.** Titrasi pada pH 12,5 dipilih supaya magnesium (yang kadang ditambahkan ke suplemen) tidak terhitung. Merencanakan alikuot sehingga volume titran sekitar 25 mL, seperti di sini, adalah kebiasaan yang baik: galat baca buret menjadi sekitar 0,1 %.
:::

::: {.terapan}
**Terapan: EDTA di luar laboratorium**

EDTA dan garamnya diproduksi dalam jumlah besar untuk keperluan yang semuanya memanfaatkan sifat yang sama, mengikat ion logam. Dalam deterjen dan industri tekstil serta kertas, ia mencegah kalsium dan magnesium mengganggu sabun dan zat warna. Dalam makanan kaleng, mayones, dan minuman, kalsium dinatrium EDTA mengikat jejak besi dan tembaga yang mempercepat oksidasi lemak dan perubahan warna. Dalam kedokteran, kalsium dinatrium EDTA dipakai untuk terapi keracunan timbal: timbal menggantikan kalsium dalam kompleks (log *K*f PbY 18,0 jauh di atas CaY 10,65) dan dikeluarkan lewat ginjal. Bentuk kalsiumnya dipakai, bukan dinatrium EDTA, supaya EDTA tidak menarik kalsium darah. Dalam pertanian, Fe–EDTA dan Zn–EDTA dipakai sebagai pupuk mikro yang tetap larut di tanah basa. Sisi lainnya: EDTA sukar terurai secara hayati, dan di sungai ia dapat melarutkan kembali logam berat dari sedimen. Karena itu kelat yang lebih mudah terurai, seperti asam metilglisindiasetat (MGDA) dan asam glutamat diasetat (GLDA), kini mulai menggantikannya dalam deterjen.
:::

::: {.kuis}
**Kuis cepat 11.10**

(a) Air minum kemasan berlabel kesadahan 85 mg CaCO₃/L. Berapa mL EDTA 0,01000 M diperlukan untuk 100,0 mL air ini? (b) Mengapa magnesium tidak ikut terhitung pada titrasi pH 12,5, padahal log *K*′MgY pada pH itu justru lebih besar dari pada pH 10?
:::

::: {.inti}
**Inti bab**

- Titrasi kompleksometri memerlukan satu kompleks yang terbentuk dalam satu langkah kuat. Ligan monodentat memberi kompleks bertahap dan melemah tajam pada pengenceran; kelat, terutama EDTA (1 : 1, bergigi enam), mengatasi keduanya. Efek kelat terutama efek entropi.
- EDTA adalah asam heksaprotik; hanya Y⁴⁻ yang dihitung dalam *K*f. Dalam bufer dipakai *K*′f = αY⁴⁻*K*f; titrasi memerlukan log *K*′ ≳ 8, yang memberi pH minimum setiap logam (Fe³⁺ sekitar 1, Zn sekitar 4, Ca sekitar 8, Mg sekitar 10).
- Kurva pM: logam berlebih → √(*C*MY/*K*′) → [MY]/(*K*′[Y′]); satu persamaan neraca massa (11.3) mencakup seluruhnya. pH menaikkan bagian sesudah titik ekuivalen.
- Ligan bantu mencegah hidroksida mengendap tetapi melemahkan titrasi: *K*″ = αMαY*K*f. Setiap reaksi samping masuk sebagai faktor α (Ringbom).
- Indikator logam berubah warna pada pM ≈ log *K*′MIn, yang harus jatuh di lompatan kurva; EBT baik untuk Mg tetapi buruk untuk Ca, sehingga dipakai trik MgY²⁻. Logam seperti Cu, Ni, Fe, Al menghalangi EBT.
- Titrasi langsung, balik (reaksi lambat, indikator terhalang, padatan), penggantian (MgY²⁻), dan tidak langsung (anion lewat logam pengendap).
- Selektivitas dari pengaturan pH, penopengan (CN⁻, trietanolamina, F⁻), dan pembukaan topeng (formaldehida).
- Kesadahan total pada pH 10 (EBT), kalsium pada pH 12–13 (murexida/kalkon), magnesium dari selisih; dinyatakan sebagai mg CaCO₃/L atau derajat.
:::

## Menuju bab berikutnya

Sekarang kita dapat menjawab pertanyaan di awal bab. Sabun Clark adalah "titran" dengan banyak kelemahan sekaligus: ia membentuk endapan, bukan kompleks; ia bereaksi dengan kalsium dan magnesium dengan cara yang berbeda; dan "titik akhirnya" adalah busa yang bertahan, yang bergantung pada cara mengocok. EDTA membentuk satu kompleks 1 : 1 dengan setiap ion. Titrasinya dikerjakan pada pH 10 karena di sana log *K*′ kalsium (10,1) dan magnesium (8,3) sama-sama cukup besar, sementara EBT berwarna biru sebagai indikator bebas. Pada pH 12 magnesium mengendap sebagai hidroksida dan tinggal kalsium yang terhitung. Dan sedikit magnesium yang ditambahkan Schwarzenbach bukan pencemar, melainkan perantara: ia membuat indikator yang buruk untuk kalsium berubah warna setajam titrasi magnesium.

Di seluruh bab ini, dan di Bab 10, kita mengikuti titrasi lewat pM, pAg, atau pH, lalu mencari cara melihat besaran itu dengan mata: endapan berwarna, kompleks berwarna, zat warna yang teradsorpsi, zat warna yang mengikat logam. Schwarzenbach sendiri, ketika mengukur tetapan pembentukan kompleksona, tidak memakai zat warna. Ia memakai elektrode, yang memberi beda potensial sebanding dengan logaritma aktivitas ion. Di bab berikutnya kita masuk ke dunia itu: bagaimana sel elektrokimia bekerja, dari mana potensial elektrode datang, dan mengapa persamaan Nernst membuat sebatang kawat perak atau sebuah membran kaca dapat "membaca" pAg dan pH secara langsung.
