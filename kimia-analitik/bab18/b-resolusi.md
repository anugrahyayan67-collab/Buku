## 18.5 Pelebaran pita: persamaan van Deemter

Mengapa pita melebar? Bayangkan sekelompok molekul yang mula-mula berada di satu irisan tipis di puncak kolom. Tiga proses acak membuat mereka menyebar.

1. **Lintasan ganda (difusi eddy), suku *A*.** Di kolom terkemas, fase gerak mengalir melalui celah di antara butiran. Sebagian molekul mendapat jalur pendek dan lurus, sebagian lain jalur panjang dan berkelok. Sebaran ini tidak bergantung pada laju alir, dan diperkecil dengan butiran yang kecil dan seragam yang dikemas rapi. Kolom kapiler terbuka (KG) tidak memiliki suku ini.
2. **Difusi longitudinal, suku *B*/*u*.** Molekul berdifusi ke depan dan ke belakang di fase gerak, dari daerah pekat ke daerah encer, selama berada di kolom. Makin lambat aliran, makin lama waktunya berdifusi, sehingga kontribusinya sebanding dengan 1/*u*. Suku ini besar pada KG (koefisien difusi gas sekitar 10⁴ kali lebih besar daripada cairan) dan kecil pada KCKT.
3. **Transfer massa yang terbatas, suku *Cu*.** Kesetimbangan antara fase diam dan fase gerak memerlukan waktu: molekul harus berdifusi masuk dan keluar dari pori butiran atau lapisan fase diam. Bila aliran cepat, molekul yang kebetulan berada di fase gerak terbawa jauh ke depan sebelum sempat masuk fase diam, dan molekul yang tertahan tertinggal. Kontribusinya sebanding dengan *u*, dan diperkecil dengan butiran kecil, lapisan fase diam tipis, dan suhu tinggi.

Ketiganya dijumlahkan dalam **persamaan van Deemter** (J. J. van Deemter, F. J. Zuiderweg, dan A. Klinkenberg, 1956):

$$H = A + \frac{B}{u} + C\,u \qquad \text{(18.8)}$$

dengan *u* kecepatan linear fase gerak. Kurva *H* terhadap *u* berbentuk lengkung dengan minimum. Dengan menurunkan *H* terhadap *u* dan menyamakan dengan nol, laju optimum adalah *u*opt = √(*B*/*C*) dan tinggi pelat minimum *H*min = *A* + 2√(*BC*).

![Gambar 18.3 Kurva total adalah jumlah ketiga suku pada Contoh 18.9. Di titik minimum, B/u sama dengan Cu. Kontribusi A tetap sepanjang kurva.](fig/van-deemter.png)

::: {.dalam}
**Lebih dalam: mengapa varians dijumlahkan?**

Pelebaran pita adalah jalan acak. Bila sebuah molekul membuat *n* langkah acak bebas, masing-masing dengan panjang ±*l*, simpangan posisinya setelah *n* langkah mempunyai varians σ² = *nl*². Karena *n* sebanding dengan jarak tempuh *L*, maka σ² ∝ *L*. Inilah definisi tinggi pelat yang lebih mendasar:

*H* = σ²*L*/*L*, atau σ*L*² = *HL*,

dengan σ*L* lebar pita dalam satuan panjang. Proses-proses acak yang saling bebas menambahkan **varians**, bukan simpangan baku, seperti galat acak yang saling bebas pada perambatan galat (Bab 3). Karena itu sumbangan lintasan ganda, difusi, dan transfer massa dijumlahkan sebagai suku-suku *H*.

Dua akibat langsung. Pertama, lebar pita tumbuh sebanding dengan √*L*, sedangkan jarak antarpita tumbuh sebanding dengan *L*; ini alasan yang sama dengan tabung Craig. Kedua, setiap sumber pelebaran di luar kolom (volume injektor, pipa penghubung, sel detektor) juga menambahkan variansnya sendiri. Pada kolom modern yang sangat efisien, pipa sepanjang beberapa sentimeter dengan diameter terlalu besar dapat merusak puncak yang dihasilkan kolom bernilai mahal. Sebagai gambaran, pada kolom KCKT 150 mm dengan *H* = 11,9 µm, σ*L* = √(150 000 µm × 11,9 µm) = 1,34 mm: seluruh pita yang keluar hanya beberapa milimeter tebalnya.
:::

::: {.contoh}
**Contoh 18.9 · Laju alir terbaik untuk kolom KCKT**

Untuk suatu kolom KCKT, *A* = 5 µm, *B* = 4 µm mm s⁻¹, dan *C* = 3 µm s mm⁻¹ (dengan *u* dalam mm/s). Hitung laju optimum dan *H*min, serta *H* pada 0,3; 2 dan 4 mm/s.

**Perkiraan.** √(4/3) ≈ 1,2 mm/s; 2√12 ≈ 7, jadi *H*min ≈ 12 µm.

**Penyelesaian.** *u*opt = √(4/3) = **1,15 mm/s**; *H*min = 5 + 2√(4 × 3) = 5 + 6,93 = **11,9 µm**. Dengan persamaan (18.8): pada 0,3 mm/s, *H* = 5 + 13,3 + 0,9 = **19,2 µm**; pada 2 mm/s, *H* = 5 + 2 + 6 = **13,0 µm**; pada 4 mm/s, *H* = 5 + 1 + 12 = **18,0 µm**.

**Memahami hasil.** Kurva ini tidak simetris. Bekerja pada laju 2 mm/s, hampir dua kali lebih cepat dari optimum, hanya menaikkan *H* sebesar 9 %, sedangkan analisis selesai hampir dua kali lebih cepat. Karena itu analis biasanya bekerja sedikit di atas *u*opt. Bekerja di bawah optimum justru merugikan dua kali: lebih lambat dan lebih buruk.
:::

::: {.otak}
**Otak-atik · Mengalir lebih pelan, pemisahan lebih buruk?**

Naluri berkata bahwa memberi zat lebih banyak waktu di kolom akan memperbaiki kesetimbangan, sehingga aliran yang lebih lambat seharusnya selalu lebih baik. Contoh 18.9 menunjukkan sebaliknya: pada 0,3 mm/s, *H* hampir 1,6 kali *H*min. Di mana salahnya naluri itu? Pikirkan sebelum membaca.

Naluri itu benar untuk suku *C*: aliran lambat memang membuat transfer massa lebih mendekati setimbang. Yang dilupakan adalah suku *B*: selama zat berada di kolom, ia juga berdifusi ke depan dan ke belakang di fase gerak, **tanpa ada yang memisahkannya**. Difusi itu hanya menyebarkan pita. Memperlambat aliran dua kali menggandakan waktu tinggal, dan menggandakan sebaran oleh difusi.

Gejala ini paling jelas pada KG, karena gas berdifusi sangat cepat. Itulah salah satu alasan kromatografer gas memilih hidrogen atau helium sebagai gas pembawa: koefisien difusi zat di dalamnya besar, sehingga suku *C* kecil dan *u*opt bergeser ke laju yang lebih tinggi. Analisis menjadi lebih cepat tanpa kehilangan banyak pelat. Pelajaran umumnya: dalam setiap proses pemisahan, waktu bukan hanya teman kesetimbangan, tetapi juga teman entropi.
:::

Bagaimana membandingkan kolom yang butirannya berbeda? Teori laju memberi jawaban yang rapi bila *H* dan *u* dinyatakan tanpa dimensi. **Tinggi pelat tereduksi** *h* = *H*/*d*p (tinggi pelat dalam satuan diameter butiran) dan **kecepatan tereduksi** ν = *u d*p/*D*m (dengan *D*m koefisien difusi zat di fase gerak) menghapus pengaruh ukuran butiran. Kolom yang dikemas dengan baik, apa pun ukuran butirannya, memiliki *h* minimum sekitar 2 pada ν sekitar 3. Dari dua angka ini mengikuti dua aturan yang menjelaskan sejarah KCKT dalam empat puluh tahun terakhir: *H*min sebanding dengan *d*p, dan *u*opt berbanding terbalik dengan *d*p. Butiran yang lebih kecil memberi pelat lebih pendek **dan** laju optimum lebih cepat. Harganya adalah tekanan. Menurut hukum Darcy, beda tekanan yang diperlukan untuk mendorong cairan melalui unggun butiran sebanding dengan panjang kolom, kekentalan, dan kecepatan, dan berbanding terbalik dengan **kuadrat** diameter butiran.

::: {.contoh}
**Contoh 18.10 · Butiran 5 µm atau 1,7 µm?**

Bandingkan dua kolom yang sama-sama dikemas dengan baik (*h* = 2 pada ν = 3; *D*m = 1,0 × 10⁻⁵ cm²/s): kolom A 150 mm berisi butiran 5 µm, dan kolom B 50 mm berisi butiran 1,7 µm. Hitung *H*, *N*, *u*opt, dan *t*M masing-masing pada *u*opt, serta perbandingan tekanan yang diperlukan.

**Perkiraan.** Butiran tiga kali lebih kecil: *H* tiga kali lebih pendek, sehingga kolom sepertiga panjangnya memberi *N* yang hampir sama. *u*opt tiga kali lebih cepat di kolom yang tiga kali lebih pendek: waktu sekitar sembilan kali lebih singkat.

**Penyelesaian.** Kolom A: *H* = 2 × 5 = 10 µm; *N* = 150 000/10 = **15 000**; *u*opt = 3 × 1,0 × 10⁻⁵/5 × 10⁻⁴ = 0,060 cm/s = **0,60 mm/s**; *t*M = 150/0,60 = **250 s**. Kolom B: *H* = 3,4 µm; *N* = 50 000/3,4 = **14 700**; *u*opt = **1,76 mm/s**; *t*M = 50/1,76 = **28 s**. Waktu analisis berbanding **8,8 : 1**. Perbandingan tekanan B terhadap A = (*L*B/*L*A)(*u*B/*u*A)(*d*A/*d*B)² = (1/3)(2,94)(8,65) = **8,5** kali.

**Memahami hasil.** Efisiensi yang sama dalam waktu hampir sembilan kali lebih singkat, dibayar dengan tekanan hampir sembilan kali lebih tinggi. Bila kolom A bekerja pada 120 bar, kolom B memerlukan sekitar 1000 bar: itulah sebabnya kromatografi cair dengan butiran di bawah 2 µm memerlukan pompa, injektor, dan sambungan khusus (UHPLC). Ada pula harga tersembunyi. Puncak dari kolom B hanya bervolume beberapa mikroliter, sehingga varians dari luar kolom (subbab 18.5, Lebih dalam) yang dapat diabaikan pada kolom A dapat merusak efisiensi kolom B. Pada KG kapiler terbuka, tidak ada butiran; peran *d*p digantikan diameter kolom, dan persamaan van Deemter diganti persamaan Golay yang tidak mempunyai suku *A*.
:::

::: {.kuis}
**Kuis cepat 18.5**

(a) Untuk kolom KG dengan *A* = 0,10 cm, *B* = 0,25 cm² s⁻¹, *C* = 0,010 s, hitung *u*opt dan *H*min. (b) Mengapa memperkecil ukuran butiran KCKT dari 5 µm menjadi 2 µm memperbaiki *A* dan *C*, tetapi memerlukan pompa bertekanan jauh lebih tinggi?
:::

## 18.6 Resolusi dan cara memperbaikinya

Dua puncak terpisah dengan baik bila jarak antarpuncaknya besar dibandingkan lebarnya. **Resolusi**:

$$R_\text{s} = \frac{2\,(t_\text{R2} - t_\text{R1})}{W_1 + W_2} \qquad \text{(18.9)}$$

Untuk dua puncak Gauss setinggi sama, *R*s = 1,0 berarti tumpang tindih sekitar 2 % (cukup untuk banyak keperluan), dan *R*s = 1,5 berarti **pemisahan garis dasar** (tumpang tindih sekitar 0,1 %).

![Gambar 18.4 Dua puncak Gauss dengan lebar dan tinggi yang sama. Garis utuh menunjukkan respons gabungan. Jarak pusat meningkat dari dua sampai enam simpangan baku. Skala kedua sumbu tetap agar kamu dapat membandingkan kedalaman lembah.](fig/resolusi.png)

Bila kita menyatakan selisih *t*R dengan *k* dan α, dan lebar dengan *N*, diperoleh **persamaan resolusi** (sering disebut persamaan Purnell):

$$R_\text{s} = \frac{\sqrt{N}}{4}\cdot\frac{\alpha - 1}{\alpha}\cdot\frac{k_2}{1 + k_2} \qquad \text{(18.10)}$$

Persamaan ini adalah peta jalan pengembangan metode, karena memisahkan tiga faktor yang dapat diatur hampir secara terpisah.

1. **Efisiensi, √*N*.** Kolom lebih panjang atau butiran lebih kecil. Tetapi *R*s hanya naik dengan **akar** *N*: menggandakan panjang kolom menaikkan *R*s 1,41 kali dan menggandakan waktu analisis.
2. **Selektivitas, (α − 1)/α.** Mengubah fase diam, pelarut organik, pH, atau suhu. Faktor ini paling peka: ketika α mendekati 1, perubahan kecil pada α memberi perubahan besar pada *R*s.
3. **Retensi, *k*/(1 + *k*).** Menaikkan *k* dari 0,5 ke 2 menaikkan faktor ini dari 0,33 ke 0,67; di atas *k* ≈ 5–10, faktornya hampir 1 dan menaikkan *k* lebih jauh hanya memperpanjang analisis.

Dari persamaan (18.10), jumlah pelat yang diperlukan untuk resolusi tertentu adalah *N* = 16*R*s²[α/(α − 1)]²[(1 + *k*)/*k*]².

::: {.contoh}
**Contoh 18.11 · Resolusi dua zat dari Contoh 18.5**

Gunakan data Contoh 18.5 dan 18.7 (*t*R 5,40 dan 6,00 menit, *N* = 13 850, *k*₂ = 4,00, α = 1,143). (a) Hitung *R*s dari lebar puncak dan dari persamaan (18.10). (b) Berapa pelat yang cukup untuk *R*s = 1,5?

**Perkiraan.** √*N* ≈ 118; (α − 1)/α = 0,125; *k*/(1 + *k*) = 0,8: *R*s ≈ 118/4 × 0,125 × 0,8 ≈ 3.

**Penyelesaian.** (a) *W*₁ = 4 × 5,40/√13 850 = 0,184 menit; *W*₂ = 0,204 menit. Dengan persamaan (18.9): *R*s = 2 × 0,60/(0,184 + 0,204) = **3,10**. Dengan persamaan (18.10): *R*s = (117,7/4) × 0,125 × 0,800 = **2,94**. (b) *N* = 16 × 1,5² × (1,143/0,143)² × (5,00/4,00)² = **3600** pelat.

**Memahami hasil.** Kedua cara memberi hasil yang hampir sama; selisihnya karena persamaan (18.10) menganggap kedua puncak selebar puncak kedua. Resolusi 3 jauh lebih dari cukup. Kolom ini dapat dipotong menjadi seperempatnya (sekitar 4 cm) dengan *R*s masih 1,5, dan analisis menjadi empat kali lebih cepat. Pengembangan metode yang baik tidak mencari resolusi sebesar mungkin, tetapi resolusi yang **cukup** dalam waktu sesingkat mungkin.
:::

::: {.otak}
**Otak-atik · Kolom dua kali lebih panjang, atau pelarut lain?**

Dua zat keluar dengan α = 1,05 dan *R*s = 0,8. Kamu punya dua pilihan: menyambung dua kolom yang sama (*N* dua kali), atau mencoba pelarut organik lain yang mungkin menaikkan α menjadi 1,10. Mana yang lebih menjanjikan? Hitung sebelum membaca.

Menggandakan *N* menaikkan *R*s dengan faktor √2 = 1,41, menjadi 1,13: masih belum pemisahan garis dasar, dan waktu analisis dua kali lipat. Menaikkan α dari 1,05 ke 1,10 mengubah (α − 1)/α dari 0,0476 menjadi 0,0909, faktor **1,91**, sehingga *R*s menjadi 1,53, tanpa memperpanjang waktu. Untuk mendapat faktor 1,91 dengan memperpanjang kolom, *N* harus dinaikkan 1,91² = 3,6 kali.

Inilah alasan analis berpengalaman pertama-tama "bermain" dengan kimia (pelarut, pH, fase diam) sebelum membeli kolom yang lebih panjang. Efisiensi adalah urusan alat; selektivitas adalah urusan kimia, dan kimia memberi hasil yang jauh lebih besar per usaha. Distilasi memberi pelajaran yang sama di subbab 15.6: memperbesar α (misalnya dengan zat ketiga) sering lebih efektif daripada menambah pelat.
:::

Persamaan (18.10) juga menunjukkan berapa **waktu** yang harus dibayar untuk resolusi. Karena *t*R = *t*M(1 + *k*) = (*NH*/*u*)(1 + *k*), dan *N* yang diperlukan sebanding dengan [(1 + *k*)/*k*]², waktu analisis untuk resolusi tertentu sebanding dengan (1 + *k*)³/*k*². Fungsi ini mempunyai minimum pada *k* = 2: terlalu kecil, kolom harus sangat panjang; terlalu besar, zat menunggu terlalu lama. Dalam praktik *k* 2–5 memberi waktu yang hampir sama baiknya.

::: {.contoh}
**Contoh 18.12 · Harga sebuah pasangan yang sulit**

Dua isomer memiliki α = 1,05. Dengan *k*₂ = 3, berapa pelat diperlukan untuk *R*s = 1,5? Berapa panjang kolom dengan *H* = 10 µm, dan berapa waktu retensinya bila *u* = 1,5 mm/s? Bagaimana jumlah pelat dan waktu bila *k*₂ = 1 atau 10?

**Rencana.** Pakai *N* = 16*R*s²[α/(α − 1)]²[(1 + *k*)/*k*]², lalu *L* = *NH* dan *t*R = (*L*/*u*)(1 + *k*).

**Perkiraan.** [α/(α − 1)]² = 21² = 441; 16 × 2,25 × 441 ≈ 16 000; dikali (4/3)² ≈ 1,8: sekitar 28 000 pelat.

**Penyelesaian.** *N* = 16 × 2,25 × 441 × 1,778 = **28 200**; *L* = 28 200 × 10 µm = **28 cm**; *t*R = (282 mm/1,5 mm s⁻¹) × 4 = 752 s = **12,5 menit**. Untuk *k* = 1: *N* = **63 500**, dan *N*(1 + *k*) naik 1,12 kali dibanding *k* = 3; untuk *k* = 10: *N* = **19 200**, tetapi *N*(1 + *k*) naik 1,87 kali.

**Memahami hasil.** Pasangan dengan α = 1,05 memerlukan hampir dua kolom 15 cm yang disambung, dan itu pun hanya bila *k* dipilih dengan baik. Mengubah *k* dari 3 ke 1 atau 10 tidak menyelamatkan apa pun: yang satu menuntut kolom dua kali lebih panjang, yang lain menuntut waktu hampir dua kali lebih lama. Satu-satunya jalan keluar yang murah tetap α, seperti Otak-atik di atas: α = 1,10 akan menurunkan *N* yang diperlukan menjadi sekitar 7700.
:::

Sampel nyata jarang hanya berisi dua zat. Untuk campuran dengan puluhan komponen, misalnya ekstrak tumbuhan atau minyak atsiri, ukuran yang lebih berguna adalah **kapasitas puncak** *n*c: jumlah puncak terbanyak yang dapat ditampung berdampingan dengan resolusi 1 di antara *t*M dan waktu akhir *t*maks. Untuk elusi isokratik dengan *N* tetap:

$$n_\text{c} \approx 1 + \frac{\sqrt{N}}{4}\ln\frac{t_\text{maks}}{t_\text{M}} \qquad \text{(18.11)}$$

Angka ini adalah batas atas yang optimistis, karena komponen tidak menunggu antre dengan rapi; waktu retensinya tersebar secara acak. Davis dan Giddings (1983) menunjukkan dengan statistika bahwa bila *m* komponen tersebar acak di ruang berkapasitas *n*c, jumlah puncak tunggal yang diharapkan hanya sekitar *m* e^(−2*m*/*n*c).

::: {.contoh}
**Contoh 18.13 · Dua puluh komponen, berapa yang benar-benar terpisah?**

Kolom dengan *N* = 10 000 dipakai untuk ekstrak berisi 20 komponen yang keluar acak antara *t*M dan 10*t*M. Hitung kapasitas puncak, perkiraan jumlah puncak tunggal, dan perkiraan jumlah puncak yang tampak (setiap kelompok yang menumpuk tampak sebagai satu puncak, sekitar *m* e^(−*m*/*n*c)).

**Perkiraan.** √*N*/4 = 25; ln 10 ≈ 2,3: *n*c ≈ 59. Ruangnya tampak lega untuk 20 komponen.

**Penyelesaian.** Dengan persamaan (18.11): *n*c = 1 + 25 × 2,303 = **59**. Puncak tunggal ≈ 20 × e^(−2 × 20/59) = 20 × e⁻⁰·⁶⁸ = **10**. Puncak yang tampak ≈ 20 × e⁻⁰·³⁴ = **14**.

**Memahami hasil.** Walaupun kapasitasnya hampir tiga kali jumlah komponen, hanya separuh komponen yang muncul sebagai puncak murni, dan analis yang menghitung puncak akan melihat sekitar 14, bukan 20. Inilah alasan matematis mengapa satu kromatogram tidak pernah dapat membuktikan bahwa suatu puncak murni (subbab 18.12), dan mengapa pemisahan sampel yang sangat rumit memerlukan dua dimensi (KG×KG atau KC×KC), yang kapasitasnya hampir hasil kali kapasitas kedua dimensi.
:::

::: {.kuis}
**Kuis cepat 18.6**

(a) Bila *R*s = 1,0 dengan kolom 10 cm, berapa panjang kolom untuk *R*s = 1,5 (dengan *H* sama)? (b) Zat 1 dan 2 memiliki *k* 0,40 dan 0,48 (α = 1,2). Faktor mana dalam persamaan (18.10) yang paling perlu diperbaiki?
:::

## 18.7 Kromatografi kertas dan lapis tipis; nilai Rf

Pada **kromatografi kertas**, fase diam adalah air yang terikat pada selulosa, dan fase gerak (misalnya butanol–asam asetat–air) merambat naik melalui kertas karena gaya kapiler. Pada **kromatografi lapis tipis** (KLT), lapisan silika atau alumina setebal sekitar 0,25 mm dilapiskan pada pelat kaca, aluminium, atau plastik. KLT lebih cepat, bercaknya lebih tajam, dan lapisannya tahan terhadap pereaksi pewarna yang korosif, sehingga kini hampir menggantikan kromatografi kertas.

Langkah KLT: sampel ditotolkan sekitar 1–1,5 cm dari tepi bawah (garis awal), pelat dimasukkan ke bejana tertutup yang dijenuhkan uap pelarut, dan pelarut dibiarkan naik sampai mendekati tepi atas. Garis depan pelarut ditandai, pelat dikeringkan, dan bercak dideteksi dengan lampu UV 254 nm (pada pelat berindikator fluoresen, bercak tampak gelap), uap iodin, atau pereaksi penyemprot (ninhidrin untuk asam amino, Dragendorff untuk alkaloid, vanilin–asam sulfat untuk terpenoid).

![Gambar 18.5 Ukur dari garis awal ke pusat bercak. Bercak pada 3,2 cm bergerak 40 % dari jarak depan pelarut. Posisi yang sama pada jalur baku dan sampel mendukung dugaan identitas, tetapi dua senyawa berbeda dapat bergerak bersama.](fig/klt.png)

Posisi bercak dinyatakan sebagai **faktor retardasi**:

$$R_\text{f} = \frac{\text{jarak tempuh zat dari garis awal}}{\text{jarak tempuh pelarut dari garis awal}} \qquad \text{(18.12)}$$

*R*f selalu antara 0 dan 1. Karena zat bergerak hanya ketika berada di fase gerak, *R*f adalah fraksi waktu zat di fase gerak, dan hubungannya dengan faktor retensi adalah *k* = (1 − *R*f)/*R*f. *R*f yang baik untuk pemisahan berada di sekitar 0,2–0,6.

*R*f sangat peka terhadap kondisi: kejenuhan bejana, kadar air lapisan, suhu, ketebalan lapisan, dan jumlah sampel. Karena itu *R*f dari buku hanya petunjuk kasar. Identifikasi dengan KLT selalu dilakukan dengan menotolkan baku **di pelat yang sama**, dan sebaiknya juga **totolan campuran** (sampel dan baku ditotolkan di titik yang sama): bila zatnya sama, totolan campuran memberi satu bercak bulat, bukan dua bercak atau bercak memanjang.

::: {.contoh}
**Contoh 18.14 · Membaca pelat KLT**

Pada pelat KLT silika dengan fase gerak heksana–etil asetat, garis depan pelarut berada 8,0 cm di atas garis awal. Suatu bercak berada 3,2 cm dari garis awal. Hitung *R*f dan *k*. Bila zat lain pada pelat yang sama memiliki *R*f 0,20, hitung α kedua zat.

**Perkiraan.** 3,2/8,0 = 0,4; *k* = 0,6/0,4 = 1,5.

**Penyelesaian.** Dengan persamaan (18.12): *R*f = 3,2/8,0 = **0,40**; *k* = (1 − 0,40)/0,40 = **1,50**. Untuk *R*f 0,20: *k* = 0,80/0,20 = 4,00; α = 4,00/1,50 = **2,67**.

**Memahami hasil.** Selisih *R*f 0,20 tampak kecil di pelat (1,6 cm), tetapi α = 2,67 adalah selektivitas yang sangat besar menurut ukuran KCKT. KLT memiliki jumlah pelat yang kecil (ratusan sampai beberapa ribu), sehingga ia hanya memisahkan dengan baik zat yang α-nya besar. Kekuatannya terletak di tempat lain: murah, cepat, banyak sampel sekaligus di satu pelat, dan seluruh sampel terlihat, termasuk zat yang tertahan di garis awal dan tidak akan pernah keluar dari kolom KCKT.
:::

Bagaimana memilih komposisi fase gerak KLT tanpa mencoba sembarangan? Besaran *R*M = log[(1 − *R*f)/*R*f], yang tidak lain adalah log *k*, berubah hampir linear terhadap logaritma fraksi mol pelarut polar *X* dalam campuran dengan pelarut nonpolar (model adsorpsi Snyder dan Soczewiński):

$$R_\text{M} = a - n\,\log X \qquad \text{(18.13)}$$

Kemiringan *n* mencerminkan berapa "tempat" di permukaan silika yang diduduki zat ketika menggeser molekul pelarut polar, sehingga zat yang lebih besar dan lebih polar memiliki *n* lebih besar dan lebih peka terhadap komposisi. Dua pelat percobaan sudah cukup untuk menentukan *a* dan *n*.

::: {.contoh}
**Contoh 18.15 · Dua pelat percobaan untuk memilih fase gerak**

Pada silika, produk sintesis memiliki *R*f 0,15 dengan etil asetat 10 % (fraksi mol, dalam heksana) dan *R*f 0,35 dengan etil asetat 20 %. Untuk kolom kilat diinginkan *R*f 0,30. Berapa fraksi etil asetat yang diperlukan?

**Rencana.** Hitung *R*M kedua pelat, tentukan *n* dan *a* persamaan (18.13), lalu selesaikan untuk *X* pada *R*M sasaran.

**Perkiraan.** *R*f 0,30 sedikit di bawah 0,35; komposisinya sedikit di bawah 20 %, mungkin 17–18 %.

**Penyelesaian.** *R*M(0,15) = log(0,85/0,15) = 0,753; *R*M(0,35) = 0,269. *n* = (0,753 − 0,269)/(log 0,20 − log 0,10) = 0,484/0,301 = **1,61**; *a* = 0,753 + 1,61 × log 0,10 = −0,856. Sasaran *R*M(0,30) = 0,368: log *X* = (−0,856 − 0,368)/1,61 = −0,761, *X* = **0,17**.

**Memahami hasil.** Fase gerak dengan sekitar 17 % etil asetat memberi *R*f 0,30. Dengan *n* = 1,61, menggandakan fraksi pelarut polar menurunkan *k* sebesar 2¹·⁶¹ = 3,1 kali; inilah alasan *R*f sangat peka terhadap komposisi pada pelarut encer dan mengapa campuran sebaiknya dibuat dengan pipet, bukan "sekitar segini". Aturan yang sama, dalam bentuk log *k* terhadap φ, telah kita lihat untuk fase terbalik di subbab 18.10.
:::

KLT modern juga dapat kuantitatif. Pada **KLT kinerja tinggi** (KLTKT, HPTLC), pelat berbutiran lebih halus dan seragam, sampel ditotolkan dengan alat otomatis sebagai pita sempit, dan intensitas bercak diukur dengan **densitometer** yang memindai pelat dengan berkas UV atau cahaya tampak. Untuk campuran yang sulit, KLT **dua dimensi** mengembangkan pelat sekali dengan satu pelarut, memutarnya 90°, lalu mengembangkannya lagi dengan pelarut yang mekanismenya berbeda; zat yang bertumpuk pada arah pertama tersebar pada arah kedua, sesuai pelajaran kapasitas puncak di atas.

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
**Contoh 18.16 · Dari KLT ke kolom kilat**

Pada KLT, produk sintesis memiliki *R*f 0,35 dan pengotornya *R*f 0,20 dengan heksana–etil asetat 3 : 1. Perkirakan volume kolom tempat masing-masing keluar, dan nilai apakah pemisahan di kolom kilat akan mudah.

**Perkiraan.** 1/0,35 ≈ 3; 1/0,20 = 5: selisih sekitar 2 CV.

**Penyelesaian.** Produk keluar pada sekitar 1/0,35 = **2,9 CV**; pengotor pada 1/0,20 = **5,0 CV**. Selisihnya **2,1 CV**, jauh di atas 1, sehingga pemisahannya mudah.

**Memahami hasil.** Untuk kolom berisi 40 g silika (volume kolom sekitar 60 mL), produk keluar setelah sekitar 170 mL dan pengotor setelah sekitar 300 mL. Dengan fraksi 20 mL, ada sekitar enam fraksi kosong di antara keduanya. Bila sampel terlalu banyak (aturan praktis: tidak lebih dari 1–5 % massa silika, tergantung selisih CV), pita melebar dan selisih ini habis.
:::

Mengapa sampel yang terlalu banyak merusak pemisahan, bukan sekadar menghasilkan puncak yang lebih besar? Semua persamaan bab ini menganggap *K* tetap, artinya konsentrasi zat di fase diam sebanding dengan konsentrasinya di fase gerak (isoterm **linear**). Pada konsentrasi tinggi, tempat penjerapan mulai penuh, dan isoterm melengkung seperti isoterm Langmuir: *q* = *aC*/(1 + *bC*). Di pusat pita yang pekat, *K* efektif lebih kecil daripada di tepinya yang encer, sehingga pusat pita bergerak lebih cepat daripada tepinya. Bagian depan pita menjadi tajam dan bagian belakang landai: puncak berbentuk segitiga dengan ekor panjang, dan waktu retensinya maju makin banyak sampel. Bila isoterm melengkung ke arah sebaliknya (zat lebih disukai fase diam pada konsentrasi tinggi, misalnya karena molekul zat saling menarik di permukaan), yang terjadi adalah **pengedepanan** (*fronting*). Ini gejala yang sama dengan muka pita tajam dan landai pada isoterm pertukaran ion (Contoh 17.4). Kromatografi preparatif sengaja bekerja di daerah taklinear untuk memaksimalkan hasil per jam, dan menerima resolusi yang lebih rendah sebagai harganya.

::: {.kuis}
**Kuis cepat 18.8**

(a) Dua zat memiliki *R*f 0,50 dan 0,40. Hitung selisih CV-nya. Apakah sebaiknya fase gerak dibuat lebih lemah? (b) Mengapa sampel sering dimuat ke kolom dalam bentuk terserap pada sedikit silika kering, bukan sebagai larutan dalam pelarut kuat?
:::
