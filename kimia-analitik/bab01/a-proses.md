# Bab 1 Kimia Analitik dan Proses Analisis

Akhir 1940-an, seorang mahasiswa doktoral muda di Universitas Chicago, Clair Patterson, mendapat tugas yang terdengar sederhana: mengukur berapa banyak timbal di dalam butir mineral kecil. Timbal itu terbentuk perlahan dari peluruhan uranium, sehingga perbandingan timbal terhadap uranium dapat dipakai sebagai jam untuk menghitung umur batuan, dan pada akhirnya umur Bumi. Alat ukurnya spektrometer massa, salah satu alat paling peka pada masanya. Namun angka timbal yang ia peroleh tidak masuk akal: terlalu besar, dan berubah-ubah setiap kali pengukuran diulang. Alatnya tidak rusak. Perhitungannya tidak salah. Lalu dari mana kelebihan timbal itu datang?

Teka-teki ini menyimpan pelajaran pertama kimia analitik: **angka yang keluar dari alat paling canggih sekalipun hanya sebaik rantai langkah yang mendahuluinya.** Sebuah analisis dimulai jauh sebelum alat dinyalakan, yaitu ketika kita merumuskan pertanyaan, memilih metode, mengambil sampel, melarutkannya, dan membuat larutan pembanding. Analisis juga belum selesai ketika angka muncul, karena angka itu masih harus dihitung, diuji, dan diterjemahkan menjadi jawaban atas pertanyaan semula. Kesalahan di satu mata rantai mana pun merusak seluruh hasil.

Bab ini membangun cara berpikir itu dan alat-alat dasarnya. Kita mulai dari pertanyaan apa yang sebenarnya dikerjakan kimia analitik dan kosakatanya (subbab 1.1–1.3). Lalu kita ikuti proses analisis dari masalah sampai keputusan (subbab 1.4), cara menggolongkan metode (subbab 1.5), dan cara memilih metode yang tepat dari ciri kinerjanya (subbab 1.6). Bagian kedua bab ini berisi bahasa kuantitatif yang dipakai di seluruh buku: mol, konsentrasi dalam berbagai satuan, pembuatan larutan, stoikiometri reaksi analitik, dan normalitas (1.7–1.11). Bagian ketiga membahas alat paling dasar yang mengubah "berapa banyak?" menjadi angka, yaitu neraca analitik dan alat ukur volume, termasuk mengapa sebuah gelas kimia tampak "lebih ringan" di udara daripada di ruang hampa (1.12–1.14).

Bab ini penting karena semua bab berikutnya memakai bahasanya. Titrasi, gravimetri, ekstraksi, dan kromatografi semuanya berakhir dengan perhitungan konsentrasi dari massa dan volume, dan semuanya hanya dapat dipercaya bila setiap langkah dari sampel sampai angka dikendalikan.

::: {.kuis}
**Pertanyaan pembuka**

1. Apa beda pertanyaan "apakah air ini mengandung besi?" dengan "berapa kadar besi dalam air ini?" Apakah keduanya memerlukan cara kerja yang sama?
2. Mengapa sebuah laboratorium bisa memakai alat yang sangat peka tetapi tetap melaporkan hasil yang salah?
3. Larutan asam klorida pekat di botol bertuliskan "37 %". Berapa mol HCl dalam satu liternya, dan informasi apa lagi yang kamu perlukan untuk menghitungnya?
4. Larutan 0,02 M KMnO₄ kadang ditulis "0,1 N". Mengapa angkanya berbeda, padahal larutannya sama?
5. Bila kamu menimbang 10 g air pada neraca analitik, apakah massa air yang sesungguhnya tepat 10 g?
6. Pipet bertuliskan "10 mL" dipakai pada suhu 30 °C. Apakah volume yang dikeluarkannya tetap 10,00 mL?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. menjelaskan apa yang dikerjakan kimia analitik dan membedakan analisis kualitatif dan kuantitatif, analit dan matriks, serta teknik, metode, prosedur, dan protokol;
2. menguraikan tahapan proses analisis dari perumusan masalah sampai keputusan, dan menunjukkan di tahap mana galat besar biasanya masuk;
3. menggolongkan metode menurut prinsipnya, ukuran sampelnya, dan kadar analitnya;
4. memilih metode berdasarkan ciri kinerja: akurasi, presisi, kepekaan, batas deteksi, rentang, selektivitas, waktu, dan biaya;
5. menyatakan dan mengubah konsentrasi dalam molaritas, konsentrasi formal, molalitas, persen, ppm, ppb, dan fungsi p;
6. merancang pembuatan larutan dari padatan dan dari larutan pekat, termasuk pengenceran berseri;
7. menyelesaikan perhitungan stoikiometri analitik dalam satuan mol, milimol, dan normalitas, beserta jebakannya;
8. menghitung koreksi daya apung, mengkalibrasi pipet dan buret dengan air, serta menjelaskan pengaruh suhu pada volume;
9. memperkirakan hasil sebelum menghitung dan menguji apakah hasil masuk akal.
:::

::: {.mat}
**Prasyarat**

Stoikiometri dan persamaan reaksi dari kimia dasar; persamaan gas ideal untuk kerapatan udara. Kesetimbangan asam lemah hanya disinggung di subbab 1.8 dan dibahas lengkap di Bab 4. Kerapatan dan ekspansi termal cairan dibahas di *Fisika Umum* Bab 10.
:::

::: {.strategi}
**Jalur baca · 1.2, 1.4, 1.8**

Bab ini menjawab pertanyaan yang tampak sederhana: apa sebenarnya yang kita ukur, dari bahan apa, dan bagaimana menyatakannya? Subbab 1.2 memisahkan analit dari matriks dan sampel, subbab 1.4 menunjukkan bahwa pengukuran hanyalah satu tahap dari rantai panjang yang berawal dari keputusan, dan subbab 1.8 memberi bahasa untuk melaporkan kadar. Ketiganya menjadi pegangan sebelum kita masuk ke hitungan dan alat.

**Cek setelah contoh.** Sebelum menghitung, lengkapi kalimat "Saya akan melaporkan … per … dalam …". Bila kalimat itu sudah jelas, satuan dan dasar pelaporan jarang salah; ingat pula bahwa menggandakan jumlah sampel menggandakan massa analit, tetapi kadarnya tetap.
:::

## 1.1 Apa yang dikerjakan kimia analitik

Bayangkan sederet pertanyaan yang datang ke sebuah laboratorium dalam satu minggu. Seorang petani bertanya apakah pupuk yang dibelinya benar mengandung nitrogen 46 % seperti tertulis di karung. Sebuah pabrik air minum dalam kemasan perlu memastikan kadar timbal di bawah batas aman sebelum produksi hari itu dikirim. Seorang dokter menunggu kadar glukosa dan kalium darah pasien untuk memutuskan dosis obat. Polisi membawa serbuk putih dan bertanya apakah isinya narkotika. Seorang peneliti ingin tahu apakah ekstrak daun yang ia buat mengandung senyawa yang sama dengan obat paten. Pertanyaannya berbeda-beda, tetapi semuanya bermuara pada dua hal: **apa** yang ada di dalam suatu bahan, dan **berapa banyak**.

Kimia analitik adalah ilmu tentang cara memperoleh, mengolah, dan menyampaikan informasi tentang susunan dan struktur materi. Kata yang penting di sini adalah *informasi*. Kimiawan sintesis menghasilkan zat baru; kimiawan analitik menghasilkan pengetahuan yang dapat dipercaya tentang zat yang sudah ada. Produk akhirnya bukan endapan atau larutan, melainkan sebuah angka beserta ketidakpastiannya, atau sebuah pernyataan "ada" atau "tidak ada" beserta batas kemampuannya untuk mendeteksi.

Mengapa ini menjadi cabang kimia tersendiri, bukan sekadar keterampilan teknis? Karena memperoleh informasi yang benar dari sepotong materi ternyata sulit dan penuh jebakan. Analit sering hanya sedikit dan tersembunyi di antara zat lain yang jauh lebih banyak. Zat lain itu dapat ikut bereaksi atau memberi sinyal yang mirip. Sampel dapat berubah sejak diambil sampai dianalisis. Laboratorium sendiri dapat menambahkan analit, seperti yang dialami Patterson. Untuk mengatasi semua itu, kimiawan analitik memakai hampir seluruh kimia: kesetimbangan dan kinetika untuk merancang reaksi yang lengkap dan selektif, elektrokimia dan spektroskopi untuk mengubah jumlah zat menjadi sinyal listrik atau cahaya, serta statistika untuk menilai seberapa jauh sebuah angka dapat dipercaya.

Kimia analitik juga menjadi dasar bagi cabang kimia lain. Rumus molekul senyawa baru ditetapkan dari analisis unsur. Tetapan kesetimbangan dalam buku *Termodinamika Kimia* diukur dengan potensiometri, spektrofotometri, atau titrasi. Laju reaksi diukur dengan mengikuti konsentrasi terhadap waktu. Hukum perbandingan tetap dan massa atom relatif, yang menjadi landasan seluruh kimia, ditemukan oleh para analis yang menimbang dengan sangat teliti. Tidak berlebihan bila dikatakan bahwa kimia menjadi ilmu kuantitatif karena analisis.

::: {.terapan}
**Analisis di sekitar kita**

Laboratorium klinik menjalankan jutaan uji darah setiap hari untuk diagnosis. Badan pengawas obat dan makanan menguji kadar zat aktif dan cemaran pada obat, kosmetik, dan pangan. Industri baja menganalisis karbon dalam logam cair beberapa menit sebelum dituang, lalu menyesuaikan campuran. Pemantauan kualitas udara mengukur partikel halus dan ozon setiap jam. Semua keputusan ini, dari dosis obat sampai komposisi baja, bergantung pada angka yang dihasilkan kimia analitik.
:::

::: {.contoh}
**Contoh 1.1 · Pertanyaan petani tentang pupuk urea**

Karung pupuk urea, CO(NH₂)₂, bertuliskan "N 46 %". (a) Apakah angka itu masuk akal untuk urea murni? (b) Laboratorium menganalisis sampel dari karung itu dan memperoleh N 44,8 %. Jika satu-satunya zat lain dalam pupuk tidak mengandung nitrogen, berapa persen urea dalam pupuk?

**Perkiraan.** Urea (*M* ≈ 60) mengandung dua atom N (2 × 14 = 28), jadi sekitar 28/60 ≈ 47 % N.

**Penyelesaian.** (a) *M*(urea) = 12,011 + 15,999 + 2(14,007 + 2 × 1,008) = 60,056 g/mol. Fraksi nitrogen = 2 × 14,007/60,056 = 0,4665, yaitu 46,6 %. Label "46 %" sedikit di bawah nilai teoretis, wajar untuk produk teknis. (b) Persen urea = 44,8/46,65 × 100 = 96,0 %.

**Memahami hasil.** Pertanyaan petani yang sederhana sudah memuat kedua pertanyaan kimia analitik: **apa** (benarkah ini urea, bukan zat lain yang juga mengandung nitrogen?) dan **berapa banyak** (berapa persen nitrogen?). Jawaban (b) bergantung pada anggapan bahwa zat lain tidak mengandung nitrogen; bila pupuk dicampur zat bernitrogen lain, angka 96,0 % menjadi salah walaupun pengukurannya benar. Analis selalu menyebut anggapan seperti ini bersama hasilnya. Ada satu hal lagi yang belum kita jawab: apakah 44,8 % berbeda nyata dari 46 %, atau selisihnya masih dalam ketidakpastian pengukuran? Bab 2 memberi alat untuk menjawabnya.
:::

::: {.kuis}
**Kuis cepat 1.1**

Sebutkan "produk" kimia analitik dan jelaskan mengapa sebuah angka tanpa ketidakpastian dianggap belum lengkap.
:::

## 1.2 Analisis kualitatif dan kuantitatif; analit, matriks, dan sampel

Pertanyaan "apakah serbuk ini mengandung morfin?" dan "berapa miligram morfin dalam satu tablet?" terdengar mirip, tetapi menuntut pekerjaan yang berbeda. Yang pertama adalah **analisis kualitatif**: menentukan identitas zat atau unsur yang ada. Yang kedua adalah **analisis kuantitatif**: menentukan jumlah relatifnya. Analisis kualitatif hampir selalu datang lebih dulu, karena kita tidak dapat mengukur jumlah sesuatu sebelum tahu apa yang diukur dan apa saja yang mungkin mengganggu. Bab 6 buku ini membahas analisis kualitatif anorganik secara sistematis; sebagian besar bab lain membahas analisis kuantitatif.

Ada pula jenis pertanyaan ketiga yang makin penting: **analisis struktur dan spesiasi**. Kromium dalam air limbah, misalnya, dapat hadir sebagai Cr(III) yang relatif tidak berbahaya atau Cr(VI) yang beracun dan karsinogenik. Mengetahui "kromium total 0,2 mg/L" belum cukup; kita perlu tahu bentuk kimianya. Spesiasi juga muncul dalam bab-bab kesetimbangan: asam asetat dalam larutan hadir sebagai CH₃COOH dan CH₃COO⁻, dan perbandingan keduanya bergantung pada pH (Bab 4–5).

Supaya pembicaraan tentang analisis tidak membingungkan, kita perlu beberapa istilah yang tepat.

- **Analit** adalah komponen yang ingin ditentukan: besi dalam bijih, glukosa dalam darah, kafein dalam kopi.
- **Matriks** adalah semua komponen sampel selain analit. Dalam penentuan timbal dalam darah, matriksnya adalah air, protein, sel darah, garam, lipid, dan ratusan zat lain. Matriks sering menjadi sumber kesulitan terbesar.
- **Gangguan** (interferensi) adalah komponen matriks yang ikut memberi sinyal, mengurangi sinyal analit, atau bereaksi dengan pereaksi. Ion klorida mengganggu penentuan bromida dengan perak nitrat karena ikut mengendap; ion besi(III) mengganggu penentuan tembaga dengan iodometri karena ikut mengoksidasi iodida.
- **Sampel** adalah bagian bahan yang diambil untuk dianalisis. Sampel harus **mewakili** bahan asalnya (populasi), dan ini jauh dari mudah bila bahan itu satu kapal bijih atau satu danau (Bab 3).
- **Penentuan** (*determination*) adalah pengukuran jumlah analit; yang dianalisis adalah sampel. Jadi kita *menganalisis* air sungai untuk *menentukan* kadar merkuri. Perbedaan kata ini kecil, tetapi membantu berpikir jernih: yang memberi angka adalah analit, yang menentukan kesulitan adalah sampel.

::: {.contoh}
**Contoh 1.2 · Mengenali analit, matriks, dan gangguan**

Sebuah laboratorium diminta memeriksa apakah lipstik impor mengandung timbal melebihi batas. Pada tahap awal, sampel dilarutkan dengan asam nitrat pekat lalu diukur dengan spektrometri serapan atom. Sebutkan jenis analisisnya, analit, matriks, dan satu kemungkinan gangguan.

**Perkiraan.** Pertanyaannya menyangkut batas kadar timbal, jadi jawabannya pasti analisis kuantitatif dan analitnya timbal. Semua bahan lain dalam lipstik, yaitu lilin, minyak, dan pigmen, adalah matriks. Karena bahan organik itu sukar terurai sempurna oleh asam, gangguan yang paling mungkin berasal dari sisanya di dalam nyala.

**Penyelesaian.** Pertanyaannya "melebihi batas atau tidak", jadi ini analisis kuantitatif yang hasilnya dibandingkan dengan nilai batas. Analitnya timbal (semua bentuk timbal, karena asam nitrat panas melarutkan senyawa timbal menjadi ion Pb²⁺). Matriksnya lilin, minyak, pigmen (sering oksida besi dan titanium dioksida), dan pengawet. Gangguan yang mungkin: zat organik yang tidak terurai sempurna dapat menyerap atau menghamburkan cahaya di dalam nyala sehingga sinyal tampak lebih besar; garam dalam jumlah besar dapat mengubah efisiensi pengatoman.

**Memahami hasil.** Langkah pelarutan dengan asam bukan sekadar "persiapan". Langkah itu menentukan apakah seluruh timbal benar-benar masuk ke larutan dan apakah matriks yang mengganggu sudah dihancurkan. Bila pelarutan tidak sempurna, alat sepeka apa pun akan memberi angka yang terlalu kecil.
:::

::: {.awas}
**Awas: sampel tidak sama dengan analit**

Kalimat "sampel ini mengandung 24 ppm" tidak bermakna sebelum disebut *apa* yang 24 ppm. Kalimat "kadar sampel" juga sering keliru dipakai untuk "kadar analit dalam sampel". Biasakan menulis lengkap: "kadar timbal dalam lipstik 24 mg/kg".
:::

::: {.kuis}
**Kuis cepat 1.2**

Dalam penentuan kalsium dalam susu dengan titrasi EDTA, sebutkan analit, dua komponen matriks, dan satu ion yang mungkin mengganggu karena juga bereaksi dengan EDTA.
:::

## 1.3 Teknik, metode, prosedur, dan protokol

Ketika seseorang berkata "kami menganalisis besi dengan spektrofotometri", ia sedang menyebut sesuatu yang sangat umum. Spektrofotometri dapat dipakai dengan banyak cara, dengan banyak pereaksi, untuk banyak sampel. Agar orang lain dapat mengulang hasil kita, kita perlu membedakan empat tingkat kerincian (Harvey, 2016, memakai susunan ini).

1. **Teknik** adalah prinsip kimia atau fisika yang dipakai untuk memperoleh informasi tentang analit. Contoh: spektrofotometri serapan (mengukur cahaya yang diserap), titrimetri (mengukur volume pereaksi yang tepat habis bereaksi), gravimetri (mengukur massa), potensiometri (mengukur beda potensial).
2. **Metode** adalah penerapan teknik pada analit tertentu dalam matriks tertentu. "Penentuan besi dalam air dengan spektrofotometri kompleks Fe(II)–1,10-fenantrolin" adalah sebuah metode. Metode menjelaskan reaksi yang dipakai, cara mengatasi gangguan, dan cara kalibrasi.
3. **Prosedur** adalah petunjuk tertulis langkah demi langkah untuk menjalankan metode: berapa mililiter sampel, berapa gram pereaksi, berapa lama dipanaskan, pada panjang gelombang berapa diukur.
4. **Protokol** adalah sekumpulan petunjuk ketat yang ditetapkan oleh lembaga (badan standar, regulator, atau perusahaan) yang harus diikuti tanpa penyimpangan bila hasilnya hendak diterima secara resmi. Protokol biasanya juga menetapkan cara pengendalian mutu, misalnya berapa blangko dan bahan acuan yang wajib dijalankan dalam setiap kelompok sampel.

Mengapa pembedaan ini berguna? Karena ketika sebuah hasil diragukan, kita tahu di tingkat mana harus mencari. Bila tekniknya tidak cocok (misalnya spektrofotometri dipakai untuk analit yang tidak berwarna dan tidak dapat dibuat berwarna), seluruh pendekatan harus diganti. Bila metodenya kurang selektif untuk matriks tertentu, kita perlu langkah pemisahan atau penopengan. Bila prosedurnya kurang rinci, dua analis dapat melakukan hal yang berbeda tanpa sadar. Seorang analis yang berpikir seperti ilmuwan selalu bertanya: hasil saya ditentukan oleh prinsip, oleh rancangan metode, atau oleh pelaksanaan?

::: {.contoh}
**Contoh 1.3 · Menempatkan pernyataan pada tingkat yang benar**

Golongkan setiap pernyataan berikut sebagai teknik, metode, prosedur, atau protokol. (a) "Titrasi kompleksometri." (b) "Kesadahan total air ditentukan dengan titrasi EDTA pada pH 10 memakai indikator Eriochrome Black T." (c) "Pipet 50,00 mL sampel ke erlenmeyer 250 mL, tambahkan 2 mL penyangga NH₃/NH₄Cl pH 10 dan 3 tetes indikator, titrasi dengan EDTA 0,01 M sampai warna berubah dari merah anggur menjadi biru." (d) "Standar nasional untuk uji kesadahan air minum, yang mensyaratkan satu blangko dan satu bahan acuan setiap sepuluh sampel."

**Perkiraan.** Keempat pernyataan makin lama makin rinci, jadi urutannya kemungkinan besar teknik, metode, prosedur, lalu protokol. Ujinya sederhana: makin banyak keputusan yang sudah diambil oleh sebuah pernyataan (analit, pH, takaran, aturan mutu), makin tinggi tingkatnya.

**Penyelesaian.** (a) Teknik: prinsip umum mengukur volume pereaksi pembentuk kompleks. (b) Metode: teknik itu diterapkan pada analit tertentu (Ca²⁺ dan Mg²⁺) dalam matriks tertentu (air), dengan kondisi kimia yang dipilih. (c) Prosedur: langkah rinci yang dapat diikuti di laboratorium. (d) Protokol: ketentuan resmi yang juga mengatur pengendalian mutu.

**Memahami hasil.** Perhatikan bahwa pilihan pH 10 dan indikator EBT berada di tingkat metode, karena keduanya hasil penalaran kimia (EDTA hanya mengikat Ca²⁺ dan Mg²⁺ dengan kuat bila cukup terdeprotonasi; Bab 11). Prosedur hanya menerjemahkan pilihan itu menjadi takaran.
:::

::: {.kuis}
**Kuis cepat 1.3**

"Gravimetri" dan "penentuan sulfat dalam pupuk sebagai BaSO₄" masing-masing termasuk tingkat apa? Tuliskan satu kalimat prosedur yang mungkin untuk metode kedua.
:::

## 1.4 Tahapan proses analisis: dari masalah sampai keputusan

Sekarang kita kembali ke teka-teki Patterson. Pertanyaannya: di mana dalam rangkaian kerja timbal tambahan itu masuk? Untuk menjawabnya kita perlu melihat analisis sebagai **proses** yang terdiri atas tahap-tahap, bukan sebagai satu kali pengukuran. Gambar 1.1 menunjukkan tahap-tahap itu.

![Gambar 1.1 Proses analisis sebagai rantai tahap. Panah balik menunjukkan bahwa hasil yang tidak menjawab masalah (atau gagal uji mutu) membawa kita kembali ke tahap sebelumnya. Kotak jingga menandai tahap yang paling sering menjadi sumber galat terbesar.](fig/proses.png){width=96%}

**1. Merumuskan masalah.** Analisis selalu melayani sebuah keputusan. Sebelum memilih metode kita bertanya: keputusan apa yang akan diambil dari hasil ini, seberapa teliti hasil yang diperlukan, berapa banyak sampel, berapa cepat, berapa biaya yang wajar? Pertanyaan "berapa kadar besi dalam air sumur ini?" akan dijawab berbeda bila tujuannya memutuskan perlu tidaknya saringan pasir (cukup tahu apakah di atas atau di bawah sekitar 0,3 mg/L, sasaran ilustratif untuk noda dalam contoh ini) dibanding bila tujuannya penelitian geokimia (perlu angka teliti beserta bentuk Fe(II) dan Fe(III)).

**2. Memilih metode.** Pilihan ditentukan oleh kadar analit yang diharapkan, matriks, ketelitian yang diperlukan, jumlah sampel, dan sarana yang ada. Subbab 1.6 membahas ciri kinerja yang menjadi dasar pilihan.

**3. Mengambil sampel.** Sampel harus mewakili bahan yang ditanyakan. Air yang diambil dari permukaan sumur berbeda dengan air dari dasar; tanah dari satu titik berbeda dengan rata-rata satu petak sawah. Galat sampling sering lebih besar daripada semua galat laboratorium digabung (Bab 3).

**4. Menyiapkan sampel.** Sebagian besar metode memerlukan analit dalam bentuk larutan. Padatan dikeringkan, digerus, ditimbang, lalu dilarutkan dengan air, asam, atau peleburan. Bahan organik dihancurkan dengan pengabuan basah atau kering. Di tahap ini analit dapat hilang (menguap, tertinggal di wadah) atau bertambah (dari pereaksi dan peralatan).

**5. Menghilangkan gangguan.** Bila matriks mengandung zat yang mengganggu, zat itu dipisahkan (pengendapan, ekstraksi, kromatografi; Bab 14–18) atau ditopengi secara kimia (Bab 11). Tidak ada metode yang benar-benar spesifik untuk satu analit; yang ada hanyalah metode yang cukup selektif untuk matriks tertentu.

**6. Kalibrasi dan pengukuran.** Kita mencari hubungan antara besaran yang diukur dan analit. Massa endapan murni dengan komposisi tetap sebanding dengan jumlah analit yang mengendap. Beda potensial elektrode tertentu justru berhubungan linear dengan logaritma aktivitas ion. Hubungan antara sinyal dan jumlah analit ditetapkan dengan **kalibrasi** memakai standar yang diketahui kadarnya. Dalam gravimetri dan titrimetri, stoikiometri dapat menggantikan kurva kalibrasi analit. Kita tetap memerlukan neraca terkalibrasi, pengukuran volume yang sesuai dan, untuk titrasi, konsentrasi titran yang diketahui secara teliti.

**7. Menghitung hasil.** Data mentah diubah menjadi konsentrasi analit dalam sampel asal, memperhitungkan semua pengenceran dan faktor stoikiometri.

**8. Menilai hasil.** Hasil belum lengkap tanpa perkiraan ketidakpastian. Statistika (Bab 2) memberi selang kepercayaan dan menguji apakah perbedaan antara dua hasil nyata atau hanya kebetulan. Pengendalian mutu (blangko, bahan acuan, sampel duplo) memeriksa apakah prosedur berjalan benar.

**9. Melaporkan dan memutuskan.** Hasil dikomunikasikan dalam bentuk yang menjawab masalah awal: "kadar besi 1,2 ± 0,1 mg/L (selang kepercayaan 95 %), di atas batas 0,3 mg/L; disarankan pengolahan". Bila hasil belum menjawab masalah, proses kembali ke tahap yang sesuai.

Rantai ini menjelaskan mengapa angka Patterson salah. Spektrometer massanya (tahap 6) bekerja dengan benar dan mengukur timbal yang benar-benar ada dalam larutannya. Masalahnya, timbal di dalam larutan itu tidak semuanya berasal dari mineral. Sebagian datang dari pereaksi, dari wadah, dan dari debu udara laboratorium yang masuk selama tahap 4. Pada masa itu bensin bertimbal dipakai luas, sehingga udara dan debu kota mengandung timbal jauh lebih banyak daripada yang disangka orang. Untuk kadar timbal sebesar yang diukur Patterson, sumbangan sekecil itu sudah cukup untuk merusak hasil.

::: {.ilmuwan}
**Jejak ilmuwan · Clair Patterson dan laboratorium yang bersih**

Patterson tidak menyalahkan alat dan tidak menerima angka yang tidak masuk akal. Ia memperlakukan setiap tahap sebagai tersangka. Ia mengukur timbal dalam **blangko** (seluruh prosedur dijalankan tanpa sampel) dan mendapati bahwa blangko itu sendiri mengandung timbal dalam jumlah yang tidak bisa diabaikan. Maka ia menelusuri sumbernya satu per satu: pereaksi dimurnikan ulang, wadah dicuci berulang kali dengan asam, dan udara laboratorium disaring. Ia membangun salah satu ruang kerja "bersih" pertama untuk analisis kimia. Dengan blangko yang akhirnya kecil, ia mengukur komposisi isotop timbal dalam mineral troilit dari meteorit Canyon Diablo, dan pada 1956 menerbitkan umur Bumi sekitar 4,55 miliar tahun, nilai yang masih dipakai sampai sekarang. Penemuan bahwa timbal ada di mana-mana kemudian membawanya meneliti pencemaran timbal di lingkungan dan ikut mendorong penghapusan bensin bertimbal.

*Pelajaran untuk kita:* blangko bukan formalitas. Blangko adalah cara mengukur sumbangan prosedur itu sendiri. Bila analitnya sedikit, sumbangan laboratorium dapat sebesar sinyal sampel.
:::

::: {.contoh}
**Contoh 1.4 · Merancang proses analisis untuk masalah nyata**

Seorang warga mengeluh air sumurnya berbau logam dan meninggalkan noda kuning kecokelatan pada pakaian. Ia ingin tahu apakah perlu memasang saringan. Rancanglah garis besar proses analisisnya dan sebutkan satu sumber galat yang paling perlu diwaspadai pada setiap tahap.

**Rencana.** Ikuti sembilan tahap Gambar 1.1, mulai dari keputusan yang akan diambil.

**Perkiraan.** Noda kuning kecokelatan menunjuk ke besi, jadi besi hampir pasti analit utama, dan mangan perlu ikut diperiksa karena sering menyertai besi dalam air sumur. Keputusannya hanya ya atau tidak memasang saringan, sehingga ketelitian sedang sudah cukup asal kadar dapat dibandingkan dengan batas sekitar 0,3 mg/L. Galat terbesar kemungkinan datang dari sampling dan penyimpanan sampel, bukan dari alat ukurnya.

**Penyelesaian.**

1. *Masalah.* Keputusan: pasang saringan atau tidak. Analit yang dicurigai: besi (noda kuning cokelat khas Fe(III) hidroksida) dan mungkin mangan (noda hitam). Ketelitian cukup untuk membedakan apakah kadar besi jauh di atas atau di bawah sekitar 0,3 mg/L. Galat yang diwaspadai: salah memilih analit (misalnya hanya mengukur besi padahal mangan juga tinggi).
2. *Metode.* Spektrofotometri Fe(II)–1,10-fenantrolin dalam latihan ini sudah diuji pada 0,05–4 mg/L untuk matriks yang sesuai. Galat: memilih metode yang tidak peka untuk kadar rendah.
3. *Sampling.* Air dialirkan beberapa menit dulu supaya yang terambil air dari sumur, bukan air yang lama diam di pipa. Botol bersih dibilas dengan air sampel. Galat: air diam di pipa besi dapat memberi kadar terlalu tinggi.
4. *Pengawetan dan persiapan.* Untuk menilai besi terlarut, saring sampel sebelum mengawetkan filtrat sesuai metode. Jika yang ditanyakan mencakup partikel, simpan juga sampel utuh dan gunakan tahap pelarutan yang sesuai. Mengasamkan air sebelum penyaringan bisa melarutkan sebagian besi dari partikel, sehingga kadar yang disebut terlarut menjadi terlalu tinggi.
5. *Gangguan.* Besi(III) direduksi menjadi besi(II) dengan hidroksilamina agar semua besi terukur; pH diatur sekitar 3–4 agar kompleks terbentuk sempurna. Galat: reduksi tak sempurna memberi hasil rendah.
6. *Kalibrasi dan pengukuran.* Deret standar besi 0–4 mg/L dibuat dari larutan induk (subbab 1.9) dan diukur bersama blangko. Galat: larutan standar dibuat salah atau kuvet kotor.
7. *Perhitungan.* Kadar dari kurva kalibrasi, dikali faktor pengenceran. Galat: lupa faktor pengenceran.
8. *Penilaian.* Ukur sampel duplo dan satu standar kontrol. Galat: menerima satu angka tanpa pengulangan.
9. *Laporan.* "Besi terlarut 1,6 ± 0,1 mg/L (selang kepercayaan 95 %), melebihi sasaran contoh 0,3 mg/L. Uji efektivitas pengolahan dengan membandingkan air sebelum dan sesudah pengolahan." Galat: melaporkan angka tanpa menjawab pertanyaan warga.

**Memahami hasil.** Hanya tahap 6 yang melibatkan alat ukur, tetapi galat terbesar justru mungkin terjadi di tahap 3 dan 4 yang tampak sepele. Pola ini berlaku hampir di setiap analisis, dan inilah alasan seorang analis berpikir tentang seluruh rantai, bukan hanya tentang alatnya.
:::

::: {.otak}
**Otak-atik**

*Bagaimana jika* warga itu bertanya "apakah air ini aman diminum?" Masalahnya berubah: kini perlu diperiksa juga zat yang berbahaya bagi kesehatan walaupun tidak berbau dan tidak berwarna, seperti arsen, nitrat, dan bakteri. Satu kalimat dalam rumusan masalah mengubah daftar analit, metode, dan biaya. *Bagaimana jika* sampel baru dapat dianalisis seminggu kemudian? Pengawetan menjadi lebih penting, dan untuk besi(II)/besi(III) yang terpisah, penundaan itu bahkan membuat spesiasi tidak mungkin lagi karena Fe(II) teroksidasi oleh udara.
:::

::: {.inti}
**Inti**

Sebuah hasil analisis hanya sebaik mata rantai terlemahnya. Galat terbesar jarang berasal dari alat ukur; ia lebih sering masuk lewat sampling, penyiapan, dan kontaminasi. Blangko yang dijalankan melalui *seluruh* prosedur adalah cara utama untuk melihatnya.
:::

::: {.kuis}
**Kuis cepat 1.4**

Mengapa blangko yang dijalankan melalui *seluruh* prosedur lebih bermakna daripada sekadar mengukur pelarut murni di alat? Hubungkan dengan pengalaman Patterson.
:::

## 1.5 Menggolongkan metode: klasik dan instrumental; skala sampel dan kadar analit

Ada ratusan metode analisis, dan menghafalnya satu per satu tidak mungkin. Untungnya, metode dapat digolongkan dengan beberapa cara yang membantu kita melihat pola.

### Menurut besaran yang diukur

Golongan pertama didasarkan pada besaran yang akhirnya diukur.

- **Metode gravimetri** mengukur massa: massa endapan yang terbentuk dari analit (sulfat sebagai BaSO₄, nikel sebagai nikel dimetilglioksimat), massa zat yang menguap (air, CO₂), atau massa yang hilang saat pemanasan (Bab 7).
- **Metode volumetri** (titrimetri) mengukur volume larutan pereaksi yang tepat bereaksi habis dengan analit (Bab 8–13). Termasuk di sini titrasi asam–basa, pengendapan, kompleksometri, dan redoks.
- **Metode elektroanalitik** mengukur besaran listrik: potensial (potensiometri, pH-meter), arus (voltametri), muatan (kulometri), atau hambatan (konduktometri) (Bab 12).
- **Metode spektroskopi** mengukur interaksi radiasi elektromagnetik dengan analit: serapan, pancaran, hamburan.
- **Metode lain** mengukur rasio massa terhadap muatan (spektrometri massa), laju reaksi (metode kinetik), panas reaksi (termometri), atau radioaktivitas.

Gravimetri dan volumetri disebut **metode klasik** atau **metode basah** karena berkembang lebih dulu (abad ke-18 dan ke-19) dan bekerja dengan reaksi dalam larutan serta alat gelas. Metode yang memakai alat ukur listrik atau optik disebut **metode instrumental**. Pembagian ini bersifat sejarah, bukan mutu. Metode klasik tetap dipakai luas karena murah, kokoh, dan, yang terpenting, **absolut**: hasilnya dihitung langsung dari massa, volume, dan stoikiometri tanpa kurva kalibrasi. Karena itu metode klasik dipakai untuk menetapkan kadar bahan acuan baku yang kemudian dipakai mengkalibrasi metode instrumental. Sebaliknya, metode instrumental unggul untuk kadar rendah, untuk banyak sampel, dan untuk analit yang tidak mempunyai reaksi kimia yang bagus.

Pemisahan (pengendapan, distilasi, ekstraksi, kromatografi) bukan metode pengukuran, tetapi tahap yang hampir selalu diperlukan untuk sampel nyata. Kromatografi modern menggabungkan pemisahan dan pengukuran dalam satu alat (Bab 18).

### Menurut ukuran sampel dan kadar analit

Golongan kedua didasarkan pada dua ukuran yang sering tertukar: **seberapa banyak sampel** yang dipakai, dan **seberapa besar bagian analit** di dalam sampel itu. Gambar 1.2 memperlihatkan keduanya.

![Gambar 1.2 Dua skala yang berbeda. Atas: penggolongan menurut massa sampel. Bawah: penggolongan menurut kadar analit dalam sampel. Batas-batasnya mengikuti penggunaan umum (Skoog dkk., 2022).](fig/skala.png){width=92%}

Untuk menghindari tumpang tindih di titik batas, buku ini memakai konvensi berikut. Menurut massa sampel, analisis disebut **makro** bila sampel lebih dari 0,1 g, **semimikro** bila 0,01–0,1 g, **mikro** bila 0,1 mg sampai kurang dari 10 mg, dan **ultramikro** bila kurang dari 10⁻⁴ g. Menurut kadar analit, komponen disebut **utama** (mayor) bila 1–100 % massa, **minor** bila 0,01 % sampai kurang dari 1 %, **renik** (*trace*) bila mulai 1 ppb sampai kurang dari 100 ppm (0,01 %), dan **ultrarenik** bila kurang dari 1 ppb. Satuan ppm dan ppb dijelaskan di subbab 1.8.

Kedua skala ini bebas satu sama lain. Menentukan merkuri pada kadar 5 ppb dalam 1 mL air sungai adalah analisis *makro* untuk komponen *renik*. Coba pisahkan dua pertanyaannya. Berapa massa air yang diambil? Sekitar 1 g, sepuluh kali batas 0,1 g. Berapa bagian massa air itu berupa merkuri? Hanya 5 ng per gram. Jika dari air yang sama kita ambil 50 µL, massa sampel turun menjadi sekitar 50 mg sehingga skalanya berubah menjadi *semimikro*. Kadarnya tetap 5 ppb. Menentukan kadar kalsium dalam 5 mg tulang adalah analisis *mikro* untuk komponen *utama*. Analisis yang paling sulit adalah yang menggabungkan sampel kecil dengan kadar sangat rendah, karena jumlah mutlak analit menjadi sangat kecil, sedangkan sumbangan kontaminasi tidak ikut mengecil.

::: {.contoh}
**Contoh 1.5 · Berapa banyak analit yang sebenarnya ditimbang?**

Hitung massa mutlak analit dalam setiap kasus dan golongkan analisisnya. (a) 0,500 g bijih yang mengandung 35 % besi. (b) 25 mL air minum dengan arsen 8 µg/L. (c) 2,0 mg serbuk obat yang mengandung 98 % parasetamol.

**Perkiraan.** (a) sepertiga dari setengah gram, sekitar 0,2 g. (b) seperempat puluh liter kali 8 µg/L, sekitar 0,2 µg. (c) hampir 2 mg.

**Penyelesaian.** (a) 0,500 g × 0,35 = 0,175 g besi: sampel makro, komponen utama. (b) 0,025 L × 8 µg/L = 0,20 µg arsen. Kerapatan air sekitar 1 g/mL, jadi 25 mL ≈ 25 g sampel: sampel makro. Kadar 8 µg/L ≈ 8 µg/kg = 8 ppb: komponen renik. (c) 2,0 mg × 0,98 = 1,96 mg: sampel mikro, komponen utama.

**Memahami hasil.** Kasus (a) dan (c) sama-sama mengukur komponen utama, tetapi jumlah mutlaknya berbeda hampir seratus kali, sehingga kasus (c) memerlukan neraca mikro atau metode instrumental. Kasus (b) memakai sampel yang cukup besar, tetapi jumlah arsen yang diukur hanya 0,2 µg, hampir sejuta kali lebih kecil daripada besi pada kasus (a). Debu seberat satu miligram yang mengandung 100 ppm arsen sudah menyumbang 0,1 µg, separuh dari jumlah yang diukur. Di sinilah pelajaran Patterson berlaku.
:::

::: {.kuis}
**Kuis cepat 1.5**

Golongkan analisis 0,2 µL darah (kerapatan ≈ 1,05 g/mL) untuk menentukan glukosa yang kadarnya sekitar 1 mg/mL menurut kedua skala.
:::

## 1.6 Memilih metode: ciri kinerja

Untuk satu analit biasanya tersedia beberapa metode. Kalsium dalam air, misalnya, dapat ditentukan dengan titrasi EDTA, gravimetri kalsium oksalat, spektrometri serapan atom, elektrode selektif ion, atau kromatografi ion. Bagaimana memilih? Seorang analis yang berpengalaman tidak memilih metode yang paling canggih, melainkan metode yang **cukup baik untuk keputusan yang akan diambil**, dengan biaya dan waktu paling kecil. Untuk itu ia membandingkan **ciri kinerja** (*figures of merit*) setiap metode. Ciri-ciri ini dibahas lebih lengkap di Bab 2 dan Bab 3; di sini kita kenali maknanya.

**Akurasi** adalah kedekatan hasil dengan nilai sebenarnya. Selisihnya disebut **galat**; galat yang selalu ke arah yang sama disebut **bias**. **Presisi** adalah kedekatan hasil-hasil ulangan satu sama lain, biasanya dinyatakan dengan simpangan baku. Dua hal ini berbeda: sebuah metode dapat memberi hasil yang sangat berdekatan (presisi tinggi) tetapi semuanya meleset karena pereaksinya tercemar (akurasi rendah). Gambar 1.3 memperlihatkan keempat kemungkinan dengan perumpamaan papan sasaran. Perhatikan panel ketiga: rata-rata hasil yang tersebar bisa kebetulan dekat dengan nilai benar, tetapi satu hasil tunggal dari metode itu tidak dapat dipercaya.

![Gambar 1.3 Akurasi dan presisi digambarkan sebagai tembakan ke papan sasaran; pusat sasaran adalah nilai sebenarnya. Presisi menyangkut sebaran titik, akurasi menyangkut jarak pusat sebaran ke pusat sasaran.](fig/akurasi.png){width=96%}

**Kepekaan** (sensitivitas) adalah seberapa besar sinyal berubah bila konsentrasi analit berubah sedikit. Dalam kalibrasi linear $S = m c + S_\text{bl}$, dengan *S* sinyal, *c* konsentrasi, dan $S_\text{bl}$ sinyal blangko, kepekaan kalibrasi adalah kemiringan *m*. Kemiringan besar saja belum cukup: bila sinyal sangat bergoyang, perubahan kecil konsentrasi tetap tidak terlihat. Karena itu kadang dipakai **kepekaan analitik** γ = *m*/*s*ₛ, yaitu kemiringan dibagi simpangan baku sinyal.

**Batas deteksi** adalah konsentrasi terkecil yang sinyalnya dapat dibedakan dengan yakin dari sinyal blangko. Definisi yang lazim: sinyal terkecil yang dapat dideteksi adalah $S_\text{bl}$ ditambah tiga kali simpangan baku blangko, sehingga

$$c_\text{BD} = \frac{3\,s_\text{bl}}{m} \qquad \text{(1.1)}$$

**Batas kuantitasi** (biasanya 10*s*_bl/*m*) adalah konsentrasi terkecil yang dapat diukur dengan presisi yang memadai. Antara batas deteksi dan batas kuantitasi, kita dapat berkata "ada", tetapi angkanya belum dapat dipercaya.

**Rentang linear** adalah daerah tempat model garis lurus memadai untuk tujuan pengukuran. **Rentang dinamis** dapat mencakup daerah respons yang melengkung. Untuk melaporkan kadar dengan persamaan garis, pastikan hasil berada di atas batas kuantitasi dan di dalam rentang linear yang sudah diuji. Gambar 1.4 merangkum keempat ciri ini dalam satu kurva kalibrasi.

![Gambar 1.4 Ciri kinerja pada kurva kalibrasi (data Contoh 1.6: *s*_bl = 0,0012, *m* = 0,155 ppm⁻¹). Kiri: kemiringan adalah kepekaan; rentang linear berakhir ketika kurva mulai melengkung. Kanan: perbesaran dekat nol. Pita jingga adalah sebaran sinyal blangko (±3*s*_bl); batas deteksi (BD) dan batas kuantitasi (BK) adalah konsentrasi yang sinyalnya 3*s*_bl dan 10*s*_bl di atas blangko.](fig/kalibrasi.png){width=96%}

**Selektivitas** adalah kemampuan metode memberi sinyal hanya dari analit walaupun ada zat lain. Bila zat B ikut memberi sinyal dengan kepekaan $m_\text{B}$, maka **koefisien selektivitas** terhadap analit A adalah $k_\text{B,A} = m_\text{B}/m_\text{A}$. Makin kecil koefisien itu, makin selektif metodenya.

Di samping itu ada ciri praktis: **waktu** per sampel, **biaya** alat dan pereaksi, **keterampilan** yang dibutuhkan, **jumlah sampel** yang tersedia, dan apakah metodenya **merusak** sampel.

::: {.contoh}
**Contoh 1.6 · Batas deteksi dari data blangko**

Pada penentuan tembaga dengan spektrofotometri, dua puluh pengukuran blangko memberi simpangan baku serapan 0,0012. Kurva kalibrasi mempunyai kemiringan 0,155 per ppm. Hitung batas deteksi dan batas kuantitasi.

**Perkiraan.** Tiga kali 0,0012 sekitar 0,004; dibagi 0,15 kira-kira 0,02–0,03 ppm.

**Penyelesaian.** Dengan persamaan (1.1),
$$c_\text{BD} = \frac{3 \times 0{,}0012}{0{,}155\ \text{ppm}^{-1}} = 0{,}023\ \text{ppm}$$
dan batas kuantitasi $10 \times 0{,}0012 / 0{,}155 = 0{,}077$ ppm.

**Memahami hasil.** Sampel yang memberi 0,05 ppm dapat dinyatakan mengandung tembaga, tetapi angkanya belum cukup dipercaya untuk dilaporkan sebagai kadar. Bila kita perlu mengukur 0,05 ppm dengan baik, ada dua jalan: memperkecil *s*_bl (alat lebih stabil, kuvet lebih bersih) atau memperbesar *m* (pereaksi pembentuk warna yang lebih kuat, kuvet lebih panjang). Persamaan (1.1) memberi tahu kita persis tuas mana yang dapat diputar.
:::

::: {.contoh}
**Contoh 1.7 · Seberapa besar gangguan sebuah zat lain?**

Pada metode yang sama, nikel juga memberi serapan dengan kemiringan 0,0062 per ppm. Sebuah sampel mengandung 2,0 ppm tembaga dan 10 ppm nikel. Hitung koefisien selektivitas dan galat relatif bila nikel diabaikan.

**Perkiraan.** Kepekaan nikel kira-kira seperdua puluh lima kepekaan tembaga (0,0062 lawan 0,155), tetapi nikel hadir lima kali lebih banyak. Sumbangannya terhadap sinyal karena itu sekitar 5/25, atau seperlima sinyal tembaga, sehingga kadar tembaga akan terbaca kira-kira 20 % terlalu tinggi.

**Penyelesaian.** $k_\text{Ni,Cu} = 0{,}0062/0{,}155 = 0{,}040$. Sinyal tembaga $0{,}155 \times 2{,}0 = 0{,}310$; sumbangan nikel $0{,}0062 \times 10 = 0{,}062$. Bila seluruh sinyal 0,372 dianggap berasal dari tembaga, kadar yang dilaporkan $0{,}372/0{,}155 = 2{,}4$ ppm, terlalu tinggi 20 %.

**Memahami hasil.** Koefisien 0,040 tampak kecil, tetapi nikel hadir lima kali lebih banyak daripada tembaga. Yang menentukan besarnya gangguan adalah *k* dikalikan perbandingan konsentrasi (0,040 × 5 = 0,20). Metode yang "selektif" untuk satu sampel bisa tidak selektif untuk sampel lain dengan matriks berbeda.
:::

::: {.inti}
**Inti**

$c_\text{BD} = 3s_\text{bl}/m$: batas deteksi turun bila blangko lebih tenang (*s*_bl kecil) atau metode lebih peka (*m* besar). Besarnya gangguan sebuah zat lain adalah $k_\text{B,A} \times c_\text{B}/c_\text{A}$, bukan *k* saja.
:::

::: {.strategi}
**Strategi: memilih metode**

1. Tulis keputusan yang akan diambil dan ketelitian yang diperlukan (misalnya "galat relatif kurang dari 5 % di sekitar nilai batas").
2. Perkirakan kadar analit dan massa sampel yang tersedia; tentukan golongan skala (subbab 1.5).
3. Coret metode yang batas deteksinya tidak cukup rendah atau rentangnya tidak mencakup kadar yang diharapkan.
4. Daftar komponen matriks yang mungkin mengganggu; perkirakan besarnya dengan *k* × perbandingan konsentrasi; tambahkan langkah pemisahan atau penopengan bila perlu.
5. Dari metode yang tersisa, pilih yang paling murah dan cepat untuk jumlah sampel yang ada, dengan memperhitungkan alat dan keterampilan yang tersedia.
:::

::: {.kuis}
**Kuis cepat 1.6**

Kadar garam (NaCl) ikan asin sekitar 15 % dan perlu diketahui sampai sekitar 2 % relatif. Kadar timbal darah anak sekitar 30 µg/L. Untuk masing-masing, mana yang lebih cocok: titrasi klorida dengan perak nitrat atau spektrometri serapan atom tungku grafit? Jelaskan singkat dengan ciri kinerja.
:::
