## 18.5 Pelebaran pita: persamaan van Deemter

Mengapa pita melebar? Bayangkan sekelompok molekul yang mula-mula berada di satu irisan tipis di puncak kolom. Tiga proses acak membuat mereka menyebar.

1. **Lintasan ganda (difusi eddy), suku *A*.** Di kolom terkemas, fase gerak mengalir melalui celah di antara butiran. Sebagian molekul mendapat jalur pendek dan lurus, sebagian lain jalur panjang dan berkelok. Sebaran ini tidak bergantung pada laju alir, dan diperkecil dengan butiran yang kecil dan seragam yang dikemas rapi. Kolom kapiler terbuka (KG) tidak memiliki suku ini.
2. **Difusi longitudinal, suku *B*/*u*.** Molekul berdifusi ke depan dan ke belakang di fase gerak, dari daerah pekat ke daerah encer, selama berada di kolom. Makin lambat aliran, makin lama waktunya berdifusi, sehingga kontribusinya sebanding dengan 1/*u*. Suku ini besar pada KG (koefisien difusi gas sekitar 10⁴ kali lebih besar daripada cairan) dan kecil pada KCKT.
3. **Transfer massa yang terbatas, suku *Cu*.** Kesetimbangan antara fase diam dan fase gerak memerlukan waktu: molekul harus berdifusi masuk dan keluar dari pori butiran atau lapisan fase diam. Bila aliran cepat, molekul yang kebetulan berada di fase gerak terbawa jauh ke depan sebelum sempat masuk fase diam, dan molekul yang tertahan tertinggal. Kontribusinya sebanding dengan *u*, dan diperkecil dengan butiran kecil, lapisan fase diam tipis, dan suhu tinggi.

Ketiganya dijumlahkan dalam **persamaan van Deemter** (J. J. van Deemter, F. J. Zuiderweg, dan A. Klinkenberg, 1956):

$$H = A + \frac{B}{u} + C\,u \qquad \text{(18.6)}$$

dengan *u* kecepatan linear fase gerak. Kurva *H* terhadap *u* berbentuk lengkung dengan minimum. Dengan menurunkan *H* terhadap *u* dan menyamakan dengan nol, laju optimum adalah *u*opt = √(*B*/*C*) dan tinggi pelat minimum *H*min = *A* + 2√(*BC*).

<!-- GAMBAR NANTI: kurva van Deemter H terhadap u (data Contoh 18.5) dengan tiga suku A, B/u, Cu digambar terpisah dan titik minimum -->

::: {.dalam}
**Lebih dalam: mengapa varians dijumlahkan?**

Pelebaran pita adalah jalan acak. Bila sebuah molekul membuat *n* langkah acak bebas, masing-masing dengan panjang ±*l*, simpangan posisinya setelah *n* langkah mempunyai varians σ² = *nl*². Karena *n* sebanding dengan jarak tempuh *L*, maka σ² ∝ *L*. Inilah definisi tinggi pelat yang lebih mendasar:

*H* = σ²*L*/*L*, atau σ*L*² = *HL*,

dengan σ*L* lebar pita dalam satuan panjang. Proses-proses acak yang saling bebas menambahkan **varians**, bukan simpangan baku, seperti galat acak yang saling bebas pada perambatan galat (Bab 3). Karena itu sumbangan lintasan ganda, difusi, dan transfer massa dijumlahkan sebagai suku-suku *H*.

Dua akibat langsung. Pertama, lebar pita tumbuh sebanding dengan √*L*, sedangkan jarak antarpita tumbuh sebanding dengan *L*; ini alasan yang sama dengan tabung Craig. Kedua, setiap sumber pelebaran di luar kolom (volume injektor, pipa penghubung, sel detektor) juga menambahkan variansnya sendiri. Pada kolom modern yang sangat efisien, pipa sepanjang beberapa sentimeter dengan diameter terlalu besar dapat merusak puncak yang dihasilkan kolom bernilai mahal. Sebagai gambaran, pada kolom KCKT 150 mm dengan *H* = 11,9 µm, σ*L* = √(150 000 µm × 11,9 µm) = 1,34 mm: seluruh pita yang keluar hanya beberapa milimeter tebalnya.
:::

::: {.contoh}
**Contoh 18.5 · Laju alir terbaik untuk kolom KCKT**

Untuk suatu kolom KCKT, *A* = 5 µm, *B* = 4 µm mm s⁻¹, dan *C* = 3 µm s mm⁻¹ (dengan *u* dalam mm/s). Hitung laju optimum dan *H*min, serta *H* pada 0,3; 2 dan 4 mm/s.

**Perkiraan.** √(4/3) ≈ 1,2 mm/s; 2√12 ≈ 7, jadi *H*min ≈ 12 µm.

**Penyelesaian.** *u*opt = √(4/3) = **1,15 mm/s**; *H*min = 5 + 2√(4 × 3) = 5 + 6,93 = **11,9 µm**. Dengan persamaan (18.6): pada 0,3 mm/s, *H* = 5 + 13,3 + 0,9 = **19,2 µm**; pada 2 mm/s, *H* = 5 + 2 + 6 = **13,0 µm**; pada 4 mm/s, *H* = 5 + 1 + 12 = **18,0 µm**.

**Memahami hasil.** Kurva ini tidak simetris. Bekerja pada laju 2 mm/s, hampir dua kali lebih cepat dari optimum, hanya menaikkan *H* sebesar 9 %, sedangkan analisis selesai hampir dua kali lebih cepat. Karena itu analis biasanya bekerja sedikit di atas *u*opt. Bekerja di bawah optimum justru merugikan dua kali: lebih lambat dan lebih buruk.
:::

::: {.otak}
**Otak-atik · Mengalir lebih pelan, pemisahan lebih buruk?**

Naluri berkata bahwa memberi zat lebih banyak waktu di kolom akan memperbaiki kesetimbangan, sehingga aliran yang lebih lambat seharusnya selalu lebih baik. Contoh 18.5 menunjukkan sebaliknya: pada 0,3 mm/s, *H* hampir 1,6 kali *H*min. Di mana salahnya naluri itu? Pikirkan sebelum membaca.

Naluri itu benar untuk suku *C*: aliran lambat memang membuat transfer massa lebih mendekati setimbang. Yang dilupakan adalah suku *B*: selama zat berada di kolom, ia juga berdifusi ke depan dan ke belakang di fase gerak, **tanpa ada yang memisahkannya**. Difusi itu hanya menyebarkan pita. Memperlambat aliran dua kali menggandakan waktu tinggal, dan menggandakan sebaran oleh difusi.

Gejala ini paling jelas pada KG, karena gas berdifusi sangat cepat. Itulah salah satu alasan kromatografer gas memilih hidrogen atau helium sebagai gas pembawa: koefisien difusi zat di dalamnya besar, sehingga suku *C* kecil dan *u*opt bergeser ke laju yang lebih tinggi. Analisis menjadi lebih cepat tanpa kehilangan banyak pelat. Pelajaran umumnya: dalam setiap proses pemisahan, waktu bukan hanya teman kesetimbangan, tetapi juga teman entropi.
:::

::: {.kuis}
**Kuis cepat 18.5**

(a) Untuk kolom KG dengan *A* = 0,10 cm, *B* = 0,25 cm² s⁻¹, *C* = 0,010 s, hitung *u*opt dan *H*min. (b) Mengapa memperkecil ukuran butiran KCKT dari 5 µm menjadi 2 µm memperbaiki *A* dan *C*, tetapi memerlukan pompa bertekanan jauh lebih tinggi?
:::

## 18.6 Resolusi dan cara memperbaikinya

Dua puncak terpisah dengan baik bila jarak antarpuncaknya besar dibandingkan lebarnya. **Resolusi**:

$$R_\text{s} = \frac{2\,(t_\text{R2} - t_\text{R1})}{W_1 + W_2} \qquad \text{(18.7)}$$

Untuk dua puncak Gauss setinggi sama, *R*s = 1,0 berarti tumpang tindih sekitar 2 % (cukup untuk banyak keperluan), dan *R*s = 1,5 berarti **pemisahan garis dasar** (tumpang tindih sekitar 0,1 %).

<!-- GAMBAR NANTI: pasangan puncak Gauss dengan Rs 0,5; 0,75; 1,0; 1,5 --> Bila kita menyatakan selisih *t*R dengan *k* dan α, dan lebar dengan *N*, diperoleh **persamaan resolusi** (sering disebut persamaan Purnell):

$$R_\text{s} = \frac{\sqrt{N}}{4}\cdot\frac{\alpha - 1}{\alpha}\cdot\frac{k_2}{1 + k_2} \qquad \text{(18.8)}$$

Persamaan ini adalah peta jalan pengembangan metode, karena memisahkan tiga faktor yang dapat diatur hampir secara terpisah.

1. **Efisiensi, √*N*.** Kolom lebih panjang atau butiran lebih kecil. Tetapi *R*s hanya naik dengan **akar** *N*: menggandakan panjang kolom menaikkan *R*s 1,41 kali dan menggandakan waktu analisis.
2. **Selektivitas, (α − 1)/α.** Mengubah fase diam, pelarut organik, pH, atau suhu. Faktor ini paling peka: ketika α mendekati 1, perubahan kecil pada α memberi perubahan besar pada *R*s.
3. **Retensi, *k*/(1 + *k*).** Menaikkan *k* dari 0,5 ke 2 menaikkan faktor ini dari 0,33 ke 0,67; di atas *k* ≈ 5–10, faktornya hampir 1 dan menaikkan *k* lebih jauh hanya memperpanjang analisis.

Dari persamaan (18.8), jumlah pelat yang diperlukan untuk resolusi tertentu adalah *N* = 16*R*s²[α/(α − 1)]²[(1 + *k*)/*k*]².

::: {.contoh}
**Contoh 18.6 · Resolusi dua zat dari Contoh 18.3**

Gunakan data Contoh 18.3 dan 18.4 (*t*R 5,40 dan 6,00 menit, *N* = 13 850, *k*₂ = 4,00, α = 1,143). (a) Hitung *R*s dari lebar puncak dan dari persamaan (18.8). (b) Berapa pelat yang cukup untuk *R*s = 1,5?

**Perkiraan.** √*N* ≈ 118; (α − 1)/α = 0,125; *k*/(1 + *k*) = 0,8: *R*s ≈ 118/4 × 0,125 × 0,8 ≈ 3.

**Penyelesaian.** (a) *W*₁ = 4 × 5,40/√13 850 = 0,184 menit; *W*₂ = 0,204 menit. Dengan persamaan (18.7): *R*s = 2 × 0,60/(0,184 + 0,204) = **3,10**. Dengan persamaan (18.8): *R*s = (117,7/4) × 0,125 × 0,800 = **2,94**. (b) *N* = 16 × 1,5² × (1,143/0,143)² × (5,00/4,00)² = **3600** pelat.

**Memahami hasil.** Kedua cara memberi hasil yang hampir sama; selisihnya karena persamaan (18.8) menganggap kedua puncak selebar puncak kedua. Resolusi 3 jauh lebih dari cukup. Kolom ini dapat dipotong menjadi seperempatnya (sekitar 4 cm) dengan *R*s masih 1,5, dan analisis menjadi empat kali lebih cepat. Pengembangan metode yang baik tidak mencari resolusi sebesar mungkin, tetapi resolusi yang **cukup** dalam waktu sesingkat mungkin.
:::

::: {.otak}
**Otak-atik · Kolom dua kali lebih panjang, atau pelarut lain?**

Dua zat keluar dengan α = 1,05 dan *R*s = 0,8. Kamu punya dua pilihan: menyambung dua kolom yang sama (*N* dua kali), atau mencoba pelarut organik lain yang mungkin menaikkan α menjadi 1,10. Mana yang lebih menjanjikan? Hitung sebelum membaca.

Menggandakan *N* menaikkan *R*s dengan faktor √2 = 1,41, menjadi 1,13: masih belum pemisahan garis dasar, dan waktu analisis dua kali lipat. Menaikkan α dari 1,05 ke 1,10 mengubah (α − 1)/α dari 0,0476 menjadi 0,0909, faktor **1,91**, sehingga *R*s menjadi 1,53, tanpa memperpanjang waktu. Untuk mendapat faktor 1,91 dengan memperpanjang kolom, *N* harus dinaikkan 1,91² = 3,6 kali.

Inilah alasan analis berpengalaman pertama-tama "bermain" dengan kimia (pelarut, pH, fase diam) sebelum membeli kolom yang lebih panjang. Efisiensi adalah urusan alat; selektivitas adalah urusan kimia, dan kimia memberi hasil yang jauh lebih besar per usaha. Distilasi memberi pelajaran yang sama di subbab 15.6: memperbesar α (misalnya dengan zat ketiga) sering lebih efektif daripada menambah pelat.
:::

::: {.kuis}
**Kuis cepat 18.6**

(a) Bila *R*s = 1,0 dengan kolom 10 cm, berapa panjang kolom untuk *R*s = 1,5 (dengan *H* sama)? (b) Zat 1 dan 2 memiliki *k* 0,40 dan 0,48 (α = 1,2). Faktor mana dalam persamaan (18.8) yang paling perlu diperbaiki?
:::

## 18.7 Kromatografi kertas dan lapis tipis; nilai Rf

Pada **kromatografi kertas**, fase diam adalah air yang terikat pada selulosa, dan fase gerak (misalnya butanol–asam asetat–air) merambat naik melalui kertas karena gaya kapiler. Pada **kromatografi lapis tipis** (KLT), lapisan silika atau alumina setebal sekitar 0,25 mm dilapiskan pada pelat kaca, aluminium, atau plastik. KLT lebih cepat, bercaknya lebih tajam, dan lapisannya tahan terhadap pereaksi pewarna yang korosif, sehingga kini hampir menggantikan kromatografi kertas.

Langkah KLT: sampel ditotolkan sekitar 1–1,5 cm dari tepi bawah (garis awal), pelat dimasukkan ke bejana tertutup yang dijenuhkan uap pelarut, dan pelarut dibiarkan naik sampai mendekati tepi atas. Garis depan pelarut ditandai, pelat dikeringkan, dan bercak dideteksi dengan lampu UV 254 nm (pada pelat berindikator fluoresen, bercak tampak gelap), uap iodin, atau pereaksi penyemprot (ninhidrin untuk asam amino, Dragendorff untuk alkaloid, vanilin–asam sulfat untuk terpenoid).

<!-- GAMBAR NANTI: pelat KLT: garis awal, garis depan pelarut, bercak sampel, baku, dan totolan campuran; jarak untuk Rf -->

Posisi bercak dinyatakan sebagai **faktor retardasi**:

$$R_\text{f} = \frac{\text{jarak tempuh zat dari garis awal}}{\text{jarak tempuh pelarut dari garis awal}} \qquad \text{(18.9)}$$

*R*f selalu antara 0 dan 1. Karena zat bergerak hanya ketika berada di fase gerak, *R*f adalah fraksi waktu zat di fase gerak, dan hubungannya dengan faktor retensi adalah *k* = (1 − *R*f)/*R*f. *R*f yang baik untuk pemisahan berada di sekitar 0,2–0,6.

*R*f sangat peka terhadap kondisi: kejenuhan bejana, kadar air lapisan, suhu, ketebalan lapisan, dan jumlah sampel. Karena itu *R*f dari buku hanya petunjuk kasar. Identifikasi dengan KLT selalu dilakukan dengan menotolkan baku **di pelat yang sama**, dan sebaiknya juga **totolan campuran** (sampel dan baku ditotolkan di titik yang sama): bila zatnya sama, totolan campuran memberi satu bercak bulat, bukan dua bercak atau bercak memanjang.

::: {.contoh}
**Contoh 18.7 · Membaca pelat KLT**

Pada pelat KLT silika dengan fase gerak heksana–etil asetat, garis depan pelarut berada 8,0 cm di atas garis awal. Suatu bercak berada 3,2 cm dari garis awal. Hitung *R*f dan *k*. Bila zat lain pada pelat yang sama memiliki *R*f 0,20, hitung α kedua zat.

**Perkiraan.** 3,2/8,0 = 0,4; *k* = 0,6/0,4 = 1,5.

**Penyelesaian.** Dengan persamaan (18.9): *R*f = 3,2/8,0 = **0,40**; *k* = (1 − 0,40)/0,40 = **1,50**. Untuk *R*f 0,20: *k* = 0,80/0,20 = 4,00; α = 4,00/1,50 = **2,67**.

**Memahami hasil.** Selisih *R*f 0,20 tampak kecil di pelat (1,6 cm), tetapi α = 2,67 adalah selektivitas yang sangat besar menurut ukuran KCKT. KLT memiliki jumlah pelat yang kecil (ratusan sampai beberapa ribu), sehingga ia hanya memisahkan dengan baik zat yang α-nya besar. Kekuatannya terletak di tempat lain: murah, cepat, banyak sampel sekaligus di satu pelat, dan seluruh sampel terlihat, termasuk zat yang tertahan di garis awal dan tidak akan pernah keluar dari kolom KCKT.
:::

::: {.kuis}
**Kuis cepat 18.7**

(a) Mengapa garis awal harus berada di atas permukaan pelarut di dasar bejana? (b) Bila *R*f suatu zat 0,05, bagaimana kamu mengubah fase gerak pada KLT silika?
:::

## 18.8 Kromatografi kolom dan kilat

Untuk memisahkan zat dalam jumlah miligram sampai gram, misalnya memurnikan hasil sintesis atau mengisolasi senyawa dari ekstrak tumbuhan, dipakai **kromatografi kolom** preparatif: tabung kaca berisi silika gel (biasanya butiran 40–63 µm), sampel di puncak, dan pelarut dialirkan dengan gravitasi. W. C. Still dan rekan-rekannya pada tahun 1978 mempercepatnya dengan **kromatografi kilat** (*flash*): aliran didorong dengan tekanan udara atau nitrogen yang rendah, sehingga pemisahan yang dulu berjam-jam selesai dalam belasan menit.

KLT adalah alat perencana untuk kromatografi kolom, karena keduanya memakai silika dan pelarut yang sama. Aturan praktis: pilih fase gerak yang memberi *R*f zat yang diinginkan sekitar 0,25–0,35 di KLT. Volume pelarut yang diperlukan untuk mengelusi zat itu dari kolom, dinyatakan dalam **volume kolom** (CV, volume fase gerak di dalam kolom terkemas), kira-kira:

CV ≈ 1/*R*f.

Dua zat terpisah dengan baik bila selisih CV-nya sekitar 1 atau lebih. Bila selisihnya kecil, fase gerak dibuat lebih lemah (*R*f semua zat turun, selisih CV melebar) atau dipakai **elusi bergradien**: komposisi pelarut diubah dari lemah ke kuat selama elusi, sehingga zat yang lemah tertahan keluar lebih dulu dan zat yang kuat tertahan tidak menunggu terlalu lama.

::: {.contoh}
**Contoh 18.8 · Dari KLT ke kolom kilat**

Pada KLT, produk sintesis memiliki *R*f 0,35 dan pengotornya *R*f 0,20 dengan heksana–etil asetat 3 : 1. Perkirakan volume kolom tempat masing-masing keluar, dan nilai apakah pemisahan di kolom kilat akan mudah.

**Perkiraan.** 1/0,35 ≈ 3; 1/0,20 = 5: selisih sekitar 2 CV.

**Penyelesaian.** Produk keluar pada sekitar 1/0,35 = **2,9 CV**; pengotor pada 1/0,20 = **5,0 CV**. Selisihnya **2,1 CV**, jauh di atas 1, sehingga pemisahannya mudah.

**Memahami hasil.** Untuk kolom berisi 40 g silika (volume kolom sekitar 60 mL), produk keluar setelah sekitar 170 mL dan pengotor setelah sekitar 300 mL. Dengan fraksi 20 mL, ada sekitar enam fraksi kosong di antara keduanya. Bila sampel terlalu banyak (aturan praktis: tidak lebih dari 1–5 % massa silika, tergantung selisih CV), pita melebar dan selisih ini habis.
:::

::: {.kuis}
**Kuis cepat 18.8**

(a) Dua zat memiliki *R*f 0,50 dan 0,40. Hitung selisih CV-nya. Apakah sebaiknya fase gerak dibuat lebih lemah? (b) Mengapa sampel sering dimuat ke kolom dalam bentuk terserap pada sedikit silika kering, bukan sebagai larutan dalam pelarut kuat?
:::
