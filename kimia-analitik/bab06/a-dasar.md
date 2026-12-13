# Bab 6 Analisis Kualitatif Anorganik

Seorang petugas laboratorium menerima sebotol cairan jernih tanpa warna dari sebuah sumur yang membuat warga sakit perut. Pertanyaannya sederhana: *apa isinya?* Tidak ada label, tidak ada petunjuk, hanya cairan bening yang tampak sama seperti air. Jika laboratorium itu modern, ia akan memasukkan beberapa mililiter cairan ke spektrometer plasma dan dalam beberapa menit memperoleh daftar puluhan unsur beserta kadarnya. Jika laboratorium itu berada di tahun 1850, atau di desa tanpa listrik hari ini, ia harus bekerja dengan tabung reaksi, beberapa botol pereaksi, nyala api, dan kepalanya sendiri.

Cara kedua itu tidak sekadar versi miskin dari cara pertama. Analis yang bekerja dengan tabung reaksi harus **merancang** urutan percobaan sehingga setiap pengamatan, ada endapan atau tidak, berwarna atau tidak, larut atau tidak, mencoret sebagian kemungkinan dan menyisakan sebagian lain. Ia bekerja seperti detektif: mula-mula semua tersangka mungkin, lalu satu per satu dikeluarkan dari daftar oleh bukti, sampai tinggal yang tidak dapat dikeluarkan. Dan setiap langkahnya, ternyata, adalah keputusan kesetimbangan yang sudah kita pelajari di Bab 4 dan Bab 5: kapan *Q* melampaui *K*sp, bagaimana pH mengatur konsentrasi anion, bagaimana ligan menarik ion logam kembali ke larutan.

Bab ini membahas **analisis kualitatif anorganik**: cara mengenali kation dan anion dalam sampel. Kita mulai dari cara berpikirnya (subbab 6.1), teknik kerja skala semimikro (subbab 6.2), dan pengatur utama skema klasik, yaitu ion sulfida yang konsentrasinya dikendalikan pH (subbab 6.3). Lalu kita menelusuri skema golongan kation dari golongan I sampai V (subbab 6.4–6.9), skema yang tidak memakai gas H₂S (subbab 6.10), analisis anion (subbab 6.11), dan cara menyusun kesimpulan untuk sampel yang tidak dikenal (subbab 6.12). Bab ditutup dengan uji bintik, batas deteksi, dan tempat analisis kualitatif di laboratorium modern (subbab 6.13).

Satu peringatan sejak awal. Bab ini **tidak** dimaksudkan untuk dihafal sebagai daftar warna endapan. Daftar seperti itu ada di setiap buku petunjuk praktikum. Yang ingin kita pahami adalah *mengapa* urutannya begitu, sehingga kamu dapat merancang pemisahan sendiri untuk campuran yang tidak ada di buku petunjuk mana pun.

::: {.kuis}
**Pertanyaan pembuka**

1. Asam klorida encer mengendapkan Ag⁺ dari larutan, tetapi tidak mengendapkan Cu²⁺. Apa yang membedakan keduanya?
2. Dalam larutan asam, H₂S mengendapkan CuS tetapi tidak ZnS. Dalam larutan basa, keduanya mengendap. Bagaimana pH dapat menjadi "saklar"?
3. Mengapa NH₄Cl ditambahkan **sebelum** amonia dalam pengendapan golongan III?
4. Uji ion amonium selalu dilakukan pada sampel asli, tidak pada larutan sisa setelah pemisahan golongan. Mengapa?
5. Endapan dicuci dengan 1 mL air. Apakah lebih baik mencuci sekali dengan 1 mL atau dua kali dengan 0,5 mL?
6. Jika sebuah spektrometer dapat mengukur 70 unsur dalam beberapa menit, apakah analisis kualitatif dengan tabung reaksi masih ada gunanya?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. menjelaskan perbedaan pereaksi selektif, spesifik, dan pereaksi golongan, serta peran blanko dan kontrol positif dalam uji kualitatif;
2. bekerja dengan teknik semimikro (tetes, sentrifus, pencucian) dan menghitung efisiensi pencucian endapan;
3. menghitung [S²⁻] dalam larutan H₂S jenuh sebagai fungsi pH dan meramalkan sulfida mana yang mengendap pada keasaman tertentu;
4. menjelaskan urutan golongan kation dalam skema klasik dari sudut pandang *K*sp, pH, dan pembentukan kompleks;
5. menguraikan pemisahan dan uji penegasan kation golongan I sampai V, beserta alasan kimia setiap langkah;
6. menilai keamanan dan pilihan pengganti H₂S, termasuk tioasetamida dan skema asam–basa;
7. melakukan uji pendahuluan dan uji khusus untuk anion umum, termasuk pemisahan halida dengan amonia;
8. menyusun kesimpulan yang sah dari serangkaian pengamatan, termasuk kesimpulan "tidak ada" beserta batasnya;
9. menghitung batas identifikasi, batas pengenceran, dan p*D* untuk uji bintik;
10. menempatkan analisis kualitatif klasik di samping metode instrumen modern dan uji lapangan.
:::

::: {.mat}
**Prasyarat**

*K*sp, hasil kali ion *Q*, dan pengaruh ion senama (subbab 4.4–4.5); asam–basa lemah dan poliprotik (subbab 4.8 dan 5.8); kelarutan yang dipengaruhi pH dan kompleks (subbab 5.4–5.5); fraksi α (subbab 5.10). Tetapan dari Lampiran B, C, dan D pada 25 °C. Untuk H₂S dipakai p*K*a₁ = 7,02 dan *K*a₂ = 1,3 × 10⁻¹⁴, konvensi yang sesuai dengan nilai *K*sp sulfida di Lampiran B (lihat subbab 6.3).
:::

::: {.strategi}
**Jalur baca · 6.3, 6.4, 6.5**

Analisis kualitatif adalah pekerjaan detektif: dari campuran yang tidak dikenal, kita menyisihkan ion satu kelompok demi satu kelompok sampai yang tersisa dapat dikenali dengan uji khusus. Subbab 6.3 menunjukkan bagaimana pH mengatur jumlah sulfida sehingga sulfida yang berbeda dapat diendapkan bergiliran, subbab 6.4 menyusun skema golongannya, dan subbab 6.5 menjalankan golongan pertama sebagai contoh lengkap. Untuk setiap tahap, simpan dua catatan sejajar: apa yang ada di endapan dan apa yang masih tinggal di larutan.

**Cek setelah contoh.** Telusuri satu ion dari sampel asli sampai uji pengenalnya; bila jejaknya hilang di tengah jalan, biasanya ada anggapan tentang kelarutan atau pembentukan kompleks yang dipakai terlalu dini.
:::

## 6.1 Dari reaksi ke identifikasi: cara berpikir analisis kualitatif

Bayangkan kamu diberi larutan yang mungkin mengandung salah satu atau beberapa dari 25 kation umum. Kamu dapat mencari setiap kation satu per satu dengan uji khususnya. Masalahnya, hampir tidak ada uji yang benar-benar khusus. Pereaksi yang memberi endapan merah dengan nikel juga memberi warna dengan paladium; pereaksi yang memberi warna merah darah dengan besi(III) juga bereaksi dengan kobalt dan merkurium. Ion yang satu sering **mengganggu** uji ion yang lain: menutupi warnanya, menghabiskan pereaksinya, atau memberi endapan serupa.

Jalan keluar yang ditemukan para kimiawan abad ke-19 adalah **memisahkan dulu, baru menguji**. Campuran dibagi menjadi beberapa golongan kecil dengan pereaksi yang mengendapkan sekelompok ion sekaligus. Di dalam golongan kecil itu, jumlah kemungkinan jauh lebih sedikit, dan gangguan antarion dapat dikendalikan. Barulah setiap ion dipastikan dengan uji yang, di dalam golongan itu, cukup khas.

### Selektif, spesifik, dan pereaksi golongan

Tiga istilah perlu dibedakan dengan tegas.

- Pereaksi **spesifik** bereaksi dengan satu spesies saja, dalam kondisi apa pun. Dalam praktik hampir tidak ada; istilah ini lebih merupakan cita-cita.
- Pereaksi **selektif** bereaksi dengan sedikit spesies, dan selektivitasnya dapat ditingkatkan dengan mengatur kondisi (pH, penopeng, pelarut). Dimetilglioksim dalam larutan amonia lemah adalah contoh baik: di antara kation umum, hanya nikel yang memberi endapan merah.
- Pereaksi **golongan** sengaja tidak selektif. HCl encer mengendapkan Ag⁺, Hg₂²⁺, dan Pb²⁺ sekaligus; tugasnya bukan mengenali, tetapi **memisahkan** sekelompok ion dari sisanya.

Kunci rancangan skema adalah urutan pereaksi golongan: setiap pereaksi harus mengendapkan golongannya **dan tidak mengendapkan** golongan berikutnya. Syarat kedua sama pentingnya dengan yang pertama, dan sering lebih sulit dipenuhi. Kita akan melihat bahwa sebagian besar "aturan" skema klasik (asam berapa molar, amonium klorida berapa banyak, dipanaskan atau tidak) ada untuk syarat kedua ini.

### Blanko, kontrol, dan arti "negatif"

Hasil negatif ("tidak ada endapan") selalu lebih sulit dipercaya daripada hasil positif. Endapan yang tidak muncul dapat berarti ionnya tidak ada, tetapi dapat pula berarti pereaksinya rusak, pH-nya salah, konsentrasinya di bawah batas deteksi, atau endapan terbentuk sangat lambat. Karena itu analis yang baik membiasakan dua percobaan pembanding:

- **Blanko**: seluruh langkah dikerjakan dengan air suling sebagai pengganti sampel. Jika blanko memberi hasil positif, pereaksinya tercemar atau "positif" itu berasal dari pereaksi sendiri.
- **Kontrol positif**: langkah yang sama dikerjakan pada larutan yang **pasti** mengandung ion yang dicari, dengan konsentrasi rendah. Jika kontrol tidak memberi hasil positif, kesimpulan negatif pada sampel tidak berarti apa-apa.

Pada akhirnya kesimpulan analisis kualitatif berbentuk "ion X **terdeteksi**" atau "ion X **tidak terdeteksi** di atas sekitar sekian mg/L". Kalimat "ion X tidak ada" adalah klaim yang tidak pernah dapat dibuktikan; yang dapat dibuktikan hanyalah bahwa kadarnya di bawah batas kemampuan uji. Kita kembali ke batas ini di subbab 6.13.

::: {.contoh}
**Contoh 6.1 · Merancang pemisahan empat kation**

Sebuah larutan mungkin mengandung Ag⁺, Cu²⁺, Fe³⁺, dan Ba²⁺, masing-masing sekitar 0,010 M. Rancang urutan tiga pereaksi (HCl, H₂SO₄, NH₃) untuk memisahkan keempatnya, dan periksa urutannya dengan *K*sp. *K*sp: AgCl 1,8 × 10⁻¹⁰; BaSO₄ 1,1 × 10⁻¹⁰; Ag₂SO₄ 1,5 × 10⁻⁵; Fe(OH)₃ 2 × 10⁻³⁹.

**Rencana.** Untuk setiap pereaksi, tanyakan dua hal: ion mana yang **harus** mengendap, dan ion mana yang **tidak boleh** mengendap. Pilih urutan sehingga pereaksi yang paling sempit jangkauannya dipakai lebih dulu.

**Perkiraan.** Dari keempat kation, hanya perak yang kloridanya sukar larut, jadi HCl hampir pasti menjadi pereaksi pertama karena ia hanya mengambil satu ion. Dengan *K*sp AgCl 1,8 × 10⁻¹⁰ dan Cl⁻ 0,10 M, perak yang tersisa mestinya sekitar 10⁻⁹ M, jauh di bawah 0,010 M semula. Urutan sisanya kita tentukan dengan pertanyaan yang sama: pereaksi mana yang paling sempit jangkauannya.

**Penyelesaian.** *Langkah 1, HCl sampai [Cl⁻] = 0,10 M.* Hanya AgCl yang sukar larut; klorida Cu, Fe, dan Ba mudah larut. Sisa perak:

$$[\text{Ag}^+] = \frac{1{,}8 \times 10^{-10}}{0{,}10} = 1{,}8 \times 10^{-9}\ \text{M}$$

kurang dari sepersejuta konsentrasi awal. *Langkah 2, H₂SO₄ sampai [SO₄²⁻] = 0,10 M* pada larutan sisa. BaSO₄ mengendap; sisa barium 1,1 × 10⁻¹⁰/0,10 = 1,1 × 10⁻⁹ M. Sulfat Cu dan Fe mudah larut. *Langkah 3, NH₃ berlebih.* Fe³⁺ mengendap sebagai Fe(OH)₃ (sisa sekitar 4 × 10⁻²⁵ M pada pH 9,24, subbab 5.5), sedangkan Cu²⁺ tetap larut sebagai Cu(NH₃)₄²⁺ yang biru tua; batas tembaga yang masih larut dalam NH₃ 0,50 M sekitar 6 M, jauh di atas 0,010 M (Soal 23 Bab 5).

Bagaimana jika langkah 1 dan 2 ditukar? Dengan [SO₄²⁻] = 0,10 M, perak baru mengendap sebagai Ag₂SO₄ bila

$$[\text{Ag}^+] > \sqrt{\frac{1{,}5 \times 10^{-5}}{0{,}10}} = 0{,}012\ \text{M}$$

Perak 0,010 M berada sedikit di bawah batas itu: ia tidak mengendap, tetapi nyaris. Jika konsentrasinya sedikit lebih tinggi, sebagian perak ikut mengendap bersama BaSO₄ dan "golongan barium" menjadi tercemar. Bagaimana jika NH₃ dipakai lebih dulu? Perak akan larut sebagai Ag(NH₃)₂⁺ bersama tembaga, dan harus dipisahkan lagi kemudian.

**Memahami hasil.** Urutan HCl → H₂SO₄ → NH₃ bekerja karena setiap pereaksi "sempit": masing-masing hanya mengenai satu ion dari yang tersisa. Perhatikan juga bahwa keputusan urutan diambil dari *batas* konsentrasi (Ag₂SO₄ mulai mengendap pada 0,012 M), bukan dari pengetahuan "Ag₂SO₄ larut". Kata "larut" dan "tidak larut" dalam tabel kelarutan selalu berarti "pada konsentrasi yang biasa dipakai"; analis yang berpikir dengan *K*sp tahu di mana batas kata-kata itu.
:::

::: {.kuis}
**Kuis cepat 6.1**

(a) Mengapa pereaksi golongan sengaja dibuat tidak selektif? (b) Sebuah uji Fe³⁺ dengan tiosianat memberi hasil negatif pada sampel. Percobaan apa yang harus kamu lakukan sebelum menulis "besi tidak ada"?
:::

## 6.2 Teknik semimikro: pengendapan, sentrifugasi, pencucian, pemanasan

Skema klasik semula dikerjakan dengan gram sampel, gelas kimia, dan kertas saring. Sejak pertengahan abad ke-20, hampir semua laboratorium pendidikan beralih ke skala **semimikro**: sampel sekitar 1 mL atau kurang, pereaksi diteteskan, endapan dipisahkan dengan sentrifus di dalam tabung kecil. Keuntungannya nyata: pereaksi beracun yang dipakai jauh lebih sedikit, limbah berkurang, pekerjaan lebih cepat, dan gas berbahaya (H₂S, HCN, NH₃) yang mungkin lepas jumlahnya kecil.

Beberapa angka praktis perlu dikenal. Satu tetes dari pipet tetes biasa sekitar **0,05 mL**, jadi sekitar 20 tetes per mililiter. Satu tetes larutan perak 0,10 M berisi 0,0050 mmol Ag⁺, sekitar 0,54 mg perak, jumlah yang cukup untuk memberi endapan AgCl yang jelas terlihat. Skala ini menuntut kebiasaan yang berbeda dari skala makro: menambahkan pereaksi tetes demi tetes sambil mengaduk, memeriksa kelengkapan pengendapan dengan **satu tetes tambahan** pada cairan jernih di atas endapan, dan tidak pernah memasukkan batang pengaduk yang kotor ke tabung lain.

### Sentrifus

Endapan dipisahkan dari larutan dengan memutar tabung. Yang menentukan seberapa cepat endapan turun adalah percepatan sentrifugal relatif (RCF), dinyatakan dalam kelipatan *g*:

$$\text{RCF} = 1{,}118 \times 10^{-5}\, r\, N^2 \qquad \text{(6.1)}$$

dengan *r* jari-jari putaran dalam cm dan *N* kecepatan dalam putaran per menit. Sentrifus meja dengan *r* = 10 cm pada 3000 putaran per menit memberi RCF sekitar 1000*g*: endapan yang dalam medan gravitasi biasa memerlukan berjam-jam untuk turun dapat terkumpul di dasar tabung dalam satu sampai dua menit. Karena RCF sebanding dengan *N*², menggandakan kecepatan putaran menaikkan percepatan empat kali.

Setelah sentrifus, cairan jernih di atas endapan (**sentrifugat** atau supernatan) dipindahkan dengan pipet tetes ke tabung lain. Endapan tidak pernah dapat dipisahkan sempurna: selalu ada sedikit larutan yang tertinggal di antara butir endapan dan di dinding tabung.

### Mencuci endapan

Larutan yang tertinggal itu membawa ion dari golongan berikutnya. Jika endapan golongan I tidak dicuci, misalnya, tembaga dari larutan yang tertinggal akan ikut ke tahap uji golongan I dan dapat mengganggu. Endapan karena itu dicuci: ditambah sedikit cairan pencuci, diaduk, disentrifus, dan cairannya dibuang (atau digabung ke sentrifugat bila perlu).

Berapa efektif satu kali pencucian? Misalkan endapan menahan *v* mL larutan, dan dicuci dengan *V* mL cairan pencuci yang diaduk sampai rata. Setelah cairan dibuang, bagian pengotor yang tersisa adalah *v*/(*v* + *V*). Setelah *n* kali pencucian dengan volume sama:

$$\text{sisa} = \left(\frac{v}{v + V}\right)^n \qquad \text{(6.2)}$$

::: {.contoh}
**Contoh 6.2 · Sekali banyak atau berkali-kali sedikit?**

Endapan menahan 0,05 mL larutan. Kamu mempunyai 2 mL air untuk mencucinya. Bandingkan sisa pengotor bila air dipakai (a) sekali 2 mL; (b) dua kali 1 mL; (c) empat kali 0,5 mL.

**Perkiraan.** Pencucian pertama menyisakan sekitar *v*/*V*. Setiap pencucian berikutnya mengalikan sisa itu lagi, jadi beberapa pencucian kecil seharusnya jauh lebih baik.

**Penyelesaian.** Dengan persamaan (6.2):

| Cara | Sisa pengotor |
|---|---|
| 1 × 2 mL | 0,05/2,05 = 0,024 (2,4 %) |
| 2 × 1 mL | (0,05/1,05)² = 0,0023 (0,23 %) |
| 4 × 0,5 mL | (0,05/0,55)⁴ = 6,8 × 10⁻⁵ (0,007 %) |

**Memahami hasil.** Dengan jumlah air yang sama, empat pencucian kecil menyisakan pengotor sekitar 360 kali lebih sedikit daripada satu pencucian besar. Alasannya: pencucian bekerja dengan **pengenceran berulang**, dan pengenceran bertingkat berlipat ganda, bukan bertambah. Pelajaran yang sama berlaku untuk ekstraksi pelarut (Bab 16) dan untuk membilas buret: beberapa bilasan kecil selalu lebih baik daripada satu bilasan besar. Ada batasnya: setiap pencucian juga melarutkan sedikit endapan, terutama endapan yang cukup larut seperti PbCl₂, dan menambah waktu kerja. Dua atau tiga pencucian biasanya cukup.
:::

Cairan pencuci tidak selalu air murni. Endapan yang mudah menjadi koloid (sulfida, hidroksida) dicuci dengan larutan elektrolit encer, misalnya NH₄NO₃ atau NH₄Cl, agar butirnya tetap menggumpal. Endapan yang agak larut dicuci dengan larutan yang mengandung **ion senamanya**, misalnya AgCl dengan HCl sangat encer, sehingga kelarutannya ditekan (subbab 4.5). Untuk endapan sulfida golongan II, cairan pencuci yang baik mengandung sedikit NH₄Cl dan H₂S, agar sulfida tidak teroksidasi atau melarut kembali.

### Memanaskan

Banyak langkah memerlukan pemanasan: mempercepat pengendapan, menggumpalkan endapan koloid, melarutkan PbCl₂, atau mengusir gas (H₂S, CO₂) dari larutan. Tabung semimikro dipanaskan di **penangas air** mendidih, tidak langsung di atas nyala. Larutan sebanyak 1 mL dalam tabung sempit yang dipanaskan langsung mudah "meletup" (*bumping*): uap terbentuk tiba-tiba di dasar dan menyemburkan isi tabung, kadang berisi asam pekat. Penangas air juga membatasi suhu pada sekitar 100 °C, cukup untuk hampir semua keperluan. Untuk menguapkan larutan sampai hampir kering (misalnya mengusir garam amonium sebelum uji golongan V), dipakai cawan porselen kecil di atas penangas atau di atas nyala kecil dengan pengawasan.

Pemanasan juga mengubah kesetimbangan dan laju, kadang dengan cara yang menentukan hasil. Endapan yang terbentuk panas biasanya lebih kasar dan lebih mudah disentrifus (Bab 7 menjelaskan alasannya). Sebaliknya, larutan yang dipanaskan dapat kehilangan pereaksi yang mudah menguap: larutan amonia yang dipanaskan lama kehilangan NH₃, dan larutan yang dijenuhkan H₂S kehilangan H₂S-nya. Setiap kali buku petunjuk menyuruh "panaskan", tanyakan apa yang ingin dicapai, dan apa yang mungkin ikut hilang.

### Keselamatan pada skala kecil

Skala kecil tidak berarti bebas bahaya. Beberapa pereaksi dalam bab ini sangat beracun (garam merkurium, sianida, arsenik), korosif (asam pekat, air raja), atau mudah terbakar (eter, aseton). Kerjakan langkah yang melepaskan gas (H₂S, NH₃, HCN, NO₂, Cl₂) di lemari asam, jangan pernah mengasamkan larutan yang mungkin mengandung sianida, kumpulkan limbah logam berat di wadah khusus, dan jangan pernah mencium tabung reaksi langsung. Aturan ini bukan basa-basi: H₂S dan HCN membunuh pada konsentrasi yang jauh di bawah yang dapat kamu bayangkan dari baunya (subbab 6.10).

::: {.kuis}
**Kuis cepat 6.2**

(a) Hitung RCF sentrifus dengan *r* = 8 cm pada 2000 putaran per menit. (b) Endapan menahan 0,10 mL larutan dan dicuci dua kali dengan 1,0 mL. Berapa persen pengotor yang tersisa?
:::

## 6.3 Mengatur [S²⁻] dengan pH: dasar pemisahan sulfida

Jantung skema kation klasik adalah satu pereaksi: **hidrogen sulfida**. Kekuatannya terletak pada kenyataan bahwa sulfida logam mempunyai *K*sp yang terbentang lebih dari 40 orde besaran, dari MnS (sekitar 10⁻¹³ sampai 10⁻¹⁰) sampai HgS (sekitar 10⁻⁵²), dan perubahan pH mengubah fraksi sulfida yang tersedia untuk mengendap.

### [S²⁻] sebagai fungsi pH

H₂S adalah asam diprotik lemah. Larutan yang dijenuhkan dengan gas H₂S pada 1 atm dan 25 °C mengandung [H₂S] ≈ 0,10 M. Dengan mengalikan kedua tetapan disosiasi,

$$\text{H}_2\text{S} \rightleftharpoons 2\text{H}^+ + \text{S}^{2-} \qquad K_\text{a1}K_\text{a2} = \frac{[\text{H}^+]^2[\text{S}^{2-}]}{[\text{H}_2\text{S}]}$$

Selama konsentrasi **H₂S molekuler** dipertahankan sekitar 0,10 M, misalnya dalam model kesetimbangan dengan reservoir gas pada tekanan parsial tetap, berlaku

$$[\text{S}^{2-}] = \frac{K_\text{a1}K_\text{a2}[\text{H}_2\text{S}]}{[\text{H}^+]^2} = \frac{1{,}24 \times 10^{-22}}{[\text{H}^+]^2} \qquad \text{(6.3)}$$

dengan *K*a₁*K*a₂ = 9,55 × 10⁻⁸ × 1,3 × 10⁻¹⁴ = 1,24 × 10⁻²¹. Persamaan ini mengatakan sesuatu yang sangat kuat: **[S²⁻] berbanding terbalik dengan kuadrat [H⁺]**. Dalam diagram log konsentrasi (subbab 5.11), log[S²⁻] = −21,91 + 2pH, sebuah garis dengan kemiringan +2. Menaikkan pH satu satuan menaikkan [S²⁻] seratus kali. Dari pH 0 ke pH 7, [S²⁻] naik dari 1,2 × 10⁻²² M ke 1,2 × 10⁻⁸ M: empat belas orde besaran, hanya dengan mengubah keasaman.

::: {.awas}
**Mengapa memakai sepasang tetapan?** Dalam model buku, campuran tepat jenuh bila $[\mathrm{M}^{2+}][\mathrm{S}^{2-}]=K_\mathrm{sp}$ untuk padatan MS. Ganti konsentrasi sulfida dengan hasil kesetimbangan asam. Yang tersisa ialah

$$\frac{[\mathrm{M}^{2+}][\mathrm{H_2S}]}{[\mathrm{H}^+]^2}=\frac{K_\mathrm{sp}}{K_\mathrm{a1}K_\mathrm{a2}}.$$

Ruas kanan memadukan dua jenis data. Jika hanya *K*a₂ diganti dengan nilai seratus kali lebih kecil sementara *K*sp dibiarkan, pH ambang yang dihitung naik satu satuan. Perubahan itu dapat berasal dari cara kita menggabungkan tabel. Karena itu, contoh di sini selalu memakai pasangan angka yang disebutkan dalam buku.

Keberadaan S²⁻ bebas pada kadar yang bermakna dalam air diperdebatkan dalam literatur. Gunakan [S²⁻] sebagai besaran dalam model klasik ini. Periksa bentuk kristal, aktivitas dan kompleks samping sebelum menerapkan hasil pada sampel nyata. Dalam sistem tertutup dengan jumlah sulfida total tetap, hitung pula distribusi H₂S, HS⁻ dan S²⁻ menurut pH. Konsentrasi H₂S molekuler dapat turun jauh di bawah 0,10 M.
:::

### Pada pH berapa sebuah sulfida mulai mengendap?

Untuk sulfida MS dengan konsentrasi ion logam bebas *C*, pengendapan mulai bila [S²⁻] > *K*sp/*C*. Gabungkan dengan persamaan (6.3):

$$[\text{H}^+]_\text{batas} = \sqrt{\frac{1{,}24 \times 10^{-22}\, C}{K_\text{sp}}} \qquad \text{(6.4)}$$

Pada keasaman lebih tinggi dari batas itu, logam tetap larut; pada keasaman lebih rendah, ia mengendap.

::: {.contoh}
**Contoh 6.3 · Peta pengendapan sulfida**

Untuk ion logam 0,010 M dalam larutan H₂S jenuh, hitung pH pada saat pengendapan mulai untuk CuS, CdS, ZnS (segar), CoS, NiS, FeS, dan MnS (merah muda). Ambil *K*sp dari Lampiran B.

**Perkiraan.** Setiap kali *K*sp turun 100 kali, [H⁺] batas naik 10 kali dan pH batas turun satu satuan. CuS (10⁻³⁵) dan MnS (10⁻¹⁰) terpisah 25 orde besaran, jadi pH batasnya terpisah sekitar 12 satuan.

**Penyelesaian.** Dengan persamaan (6.4) dan *C* = 0,010 M:

| Sulfida | *K*sp | [S²⁻] perlu (M) | pH mulai mengendap |
|---|---|---|---|
| CuS | 6,3 × 10⁻³⁶ | 6,3 × 10⁻³⁴ | −5,65 |
| CdS | 8,0 × 10⁻²⁷ | 8,0 × 10⁻²⁵ | −1,10 |
| ZnS (segar) | 2,5 × 10⁻²² | 2,5 × 10⁻²⁰ | 1,15 |
| CoS | 4,0 × 10⁻²¹ | 4,0 × 10⁻¹⁹ | 1,75 |
| NiS | 3,2 × 10⁻¹⁹ | 3,2 × 10⁻¹⁷ | 2,71 |
| FeS | 6,3 × 10⁻¹⁸ | 6,3 × 10⁻¹⁶ | 3,35 |
| MnS (merah muda) | 2,5 × 10⁻¹⁰ | 2,5 × 10⁻⁸ | 7,15 |

Nilai negatif di tabel merupakan hasil ekstrapolasi model. Angka itu menunjukkan betapa mudahnya ambang pengendapan terlampaui dalam suasana asam. Pada keasaman ekstrem, aktivitas ion, kompleksasi, dan kelarutan gas perlu ditinjau kembali. Jika jumlah sulfida total tetap, [H₂S] juga tidak dapat dianggap konstan saat pH mendekati atau melampaui p*K*a₁.

**Memahami hasil.** Tabel terbelah menjadi dua kelompok besar. CuS dan CdS (bersama PbS, HgS, Bi₂S₃, SnS, dan sulfida arsen–antimon, yang *K*sp-nya juga sangat kecil) dapat mengendap dalam suasana asam pada kondisi contoh ini. ZnS, CoS, NiS, FeS, dan MnS baru mengendap bila pH di atas sekitar 1 sampai 7. Di antara kedua kelompok itu ada "jendela" keasaman: jika larutan dibuat cukup asam, misalnya [H⁺] = 0,3 M (pH 0,5), kelompok pertama mengendap dan kelompok kedua tidak. Itulah pemisahan golongan II dari golongan III. Jika kemudian pH dinaikkan ke sekitar 9 dengan amonia, kelompok kedua mengendap pula. Satu pereaksi, H₂S, memisahkan dua golongan hanya dengan mengubah pH.
:::

![Gambar 6.1 Setiap perpotongan menandai kejenuhan menurut Contoh 6.3. Pada pH 0,5 ambang CdS telah terlampaui, sedangkan ambang ZnS belum tercapai. Bagian berarsir mengingatkan bahwa batas ekstrem memerlukan peninjauan asumsi aktivitas serta konsentrasi H₂S.](fig/ambang-sulfida.png)

Contoh itu menyimpan satu kejanggalan yang jujur harus kita akui. Jika dipakai *K*sp ZnS bentuk **sfalerit** (1,6 × 10⁻²⁴, bentuk kristal yang stabil), pH batasnya 0,06, artinya pada [H⁺] = 0,3 M seharusnya sebagian seng ikut mengendap: *Q*/*K*sp sekitar 9. Dalam praktik seng tidak mengendap pada keasaman itu. Penjelasannya kinetik. Endapan yang pertama terbentuk dari larutan bukan kristal sfalerit yang sempurna, tetapi padatan halus yang kurang teratur dan lebih mudah larut (bentuk "segar", *K*sp sekitar 10⁻²² dalam konvensi yang sama). Untuk membentuk inti endapan diperlukan lewat jenuh, dan pada *Q*/*K*sp yang hanya beberapa kali, pengintian berjalan sangat lambat. Pemisahan golongan II dan III dengan demikian bergantung pada **termodinamika dan kinetika sekaligus**, dan inilah salah satu alasan mengapa keasaman harus diatur cukup cermat: terlalu sedikit asam, dan lewat jenuh ZnS menjadi cukup besar untuk mengendap.

### Batas bawah keasaman: logam golongan II yang paling "larut"

Keasaman juga tidak boleh terlalu tinggi. Logam golongan II dengan *K*sp terbesar (CdS, SnS, PbS) harus tetap mengendap **lengkap**. Pada [H⁺] = 0,30 M, persamaan (6.3) memberi [S²⁻] = 1,4 × 10⁻²¹ M, dan sisa logam yang masih larut adalah *K*sp/[S²⁻]:

| Logam | Sisa larut (M) | Persen dari 0,010 M |
|---|---|---|
| Pb²⁺ | 5,8 × 10⁻⁷ | 0,006 % |
| Cd²⁺ | 5,8 × 10⁻⁶ | 0,06 % |
| Sn²⁺ | 7,3 × 10⁻⁵ | 0,7 % |

Sementara itu ZnS (segar) mempunyai *Q*/*K*sp = 0,055 dan CoS 0,0035: keduanya tetap larut. Apa yang terjadi bila keasaman dibuat jauh lebih tinggi kita hitung di subbab 6.6 (Contoh 6.6): logam golongan II yang paling larut mulai tertinggal di larutan dan terbawa ke golongan berikutnya. Nilai 0,3 M yang dipakai buku petunjuk adalah kompromi antara dua batas ini.

::: {.otak}
**Otak-atik: seberapa peka skema terhadap angka *K*sp yang meragukan?**

Kita baru saja mengakui bahwa *K*sp sulfida dan *K*a₂ H₂S tidak pasti sampai beberapa orde besaran. Apakah skema golongan runtuh karenanya?

Coba ubah angka secara sengaja. Misalkan *K*a₂ yang sebenarnya 10⁵ kali lebih kecil dari yang kita pakai. Maka [S²⁻] pada setiap pH turun 10⁵ kali. Jika *K*sp semua sulfida juga 10⁵ kali lebih kecil (karena dihitung dengan *K*a₂ yang sama), setiap perbandingan *Q*/*K*sp tidak berubah sama sekali. Kesimpulan "CdS mengendap, ZnS tidak, pada pH 0,5" tetap sama.

Sekarang misalkan hanya *K*sp satu logam yang salah, misalnya *K*sp CdS sebenarnya 100 kali lebih besar. pH batasnya naik satu satuan, dari −1,1 ke −0,1, dan sisa kadmium pada [H⁺] = 0,3 M naik menjadi sekitar 6 %. Ini mulai mengganggu, tetapi pemisahan dari seng masih ada, karena jarak antara CdS dan ZnS lebih dari lima orde besaran.

*Yang bisa kamu pelajari:* skema yang kokoh tidak bergantung pada angka mutlak, tetapi pada **jarak** antara golongan. Pemisahan yang bekerja dengan selisih 10⁵ tetap bekerja walaupun setiap angka meleset 10 kali. Sebaliknya, pemisahan yang hanya mengandalkan selisih 10 kali akan rapuh, dan dalam praktik memang begitu (lihat pemisahan Ca dan Sr di subbab 6.8). Saat merancang pemisahan, selalu tanyakan: *seberapa lebar jaraknya?*
:::

::: {.kuis}
**Kuis cepat 6.3**

(a) Hitung [S²⁻] dalam larutan H₂S jenuh pada pH 2 dan pH 4. (b) Pada pH berapa FeS (*K*sp 6,3 × 10⁻¹⁸) mulai mengendap dari larutan Fe²⁺ 0,0010 M?
:::
