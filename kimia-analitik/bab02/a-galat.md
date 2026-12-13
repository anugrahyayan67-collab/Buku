# Bab 2 Galat, Angka Penting, dan Statistika Dasar

Tahun 1892, fisikawan Inggris Lord Rayleigh sedang mengerjakan sesuatu yang terdengar membosankan: menimbang gas. Ia ingin menentukan kerapatan nitrogen dengan sangat teliti, dan untuk itu ia mengisi sebuah bola kaca dengan nitrogen murni lalu menimbangnya. Nitrogen dapat dibuat dengan dua cara: dari udara (oksigennya diikat dengan tembaga panas, uap air dan karbon dioksida dihilangkan), atau dari senyawa kimia seperti amonia dan urea. Seharusnya keduanya sama. Namun bola berisi nitrogen dari udara selalu sekitar 11 mg lebih berat daripada bola berisi nitrogen kimia, dari total sekitar 2,30 g. Selisihnya hanya setengah persen.

Setengah persen itu kecil. Banyak orang akan menganggapnya "galat percobaan" lalu melaporkan rata-ratanya. Rayleigh tidak. Ia bertanya: apakah selisih ini lebih besar daripada yang dapat ditimbulkan oleh ketidakpastian penimbangannya sendiri? Bila ya, maka kedua gas itu *memang berbeda*, dan sesuatu yang belum diketahui sedang bersembunyi di dalam udara. Jawaban atas pertanyaan itu, yang kita kerjakan ulang dengan data aslinya di subbab 2.10, membawa Rayleigh dan William Ramsay menemukan argon, unsur yang sama sekali baru.

Kisah ini memperlihatkan inti bab ini. Setiap angka hasil pengukuran membawa ketidakpastian. Untuk memakai angka itu, kita perlu tahu seberapa besar ketidakpastiannya, dari mana asalnya, dan bagaimana ia merambat ke hasil akhir. Setelah itu kita dapat menjawab pertanyaan yang sebenarnya penting: apakah dua hasil benar-benar berbeda? Apakah metode kita bias? Apakah satu data yang "aneh" boleh dibuang? Seberapa yakin kita bahwa kadar timbal dalam air ini melampaui batas?

Bab ini dimulai dengan jenis-jenis galat dan cara mendeteksi galat sistematik (subbab 2.1–2.4). Lalu kita pelajari bahasa angka yang jujur, yaitu angka penting, dan cara menghitung bagaimana ketidakpastian setiap pengukuran merambat ke hasil (2.5–2.6). Bagian ketiga membangun statistika dari sebaran normal: rerata, simpangan baku, dan selang kepercayaan (2.7–2.8). Bagian terakhir memakai semua itu untuk mengambil keputusan: uji t, uji F, menangani pencilan, dan melaporkan hasil (2.9–2.13).

::: {.kuis}
**Pertanyaan pembuka**

1. Kamu menitrasi sampel yang sama tiga kali dan memperoleh 24,85; 24,91; 24,88 mL. Berapa volume "sebenarnya"? Apakah pertanyaan ini dapat dijawab dengan pasti?
2. Timbangan dapur yang selalu menunjukkan 5 g terlalu berat, dan timbangan yang angkanya meloncat-loncat ±5 g: mana yang lebih berbahaya untuk membuat kue? Mana yang lebih berbahaya untuk laboratorium?
3. Mengapa kalkulator menampilkan 0,100593769 tetapi kita hanya boleh menulis 0,1006?
4. Bila massa ditimbang dengan galat 0,02 % dan volume diukur dengan galat 0,1 %, kira-kira berapa galat konsentrasinya? Apakah 0,12 %?
5. Dari lima hasil titrasi, satu jauh berbeda dari yang lain. Bolehkah ia dibuang? Apa dasarnya?
6. Dua metode memberi rerata 48,2 dan 47,6 mg vitamin C per 100 mL. Apakah keduanya "berbeda"?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. membedakan galat kasar, sistematik, dan acak, serta galat sistematik yang tetap dan yang sebanding;
2. menyatakan akurasi dan presisi secara kuantitatif dengan galat absolut, galat relatif, simpangan baku, dan simpangan baku relatif;
3. merancang cara mendeteksi galat sistematik dengan blangko, bahan acuan baku, metode bebas, dan variasi ukuran sampel;
4. menulis hasil dengan jumlah angka penting yang benar, termasuk untuk logaritma, dan membulatkan dengan benar;
5. menghitung rambatan galat acak melalui penjumlahan, perkalian, pangkat, logaritma, dan rumus umum, serta menunjukkan sumber galat terbesar;
6. menjelaskan sebaran normal, makna simpangan baku dan derajat kebebasan, dan menghitung peluang dari skor *z*;
7. menghitung selang kepercayaan rerata dengan *z* atau *t* Student dan merencanakan jumlah ulangan;
8. melakukan uji *t* terhadap nilai acuan, uji *t* dua rerata, uji *t* berpasangan, dan uji *F*, serta menafsirkan hasilnya dengan benar;
9. memutuskan nasib data pencilan dengan uji *Q* dan uji Grubbs, beserta kehati-hatiannya;
10. melaporkan hasil analisis lengkap dengan ketidakpastian dan jumlah angka yang jujur.
:::

::: {.mat}
**Prasyarat**

Bab 1, terutama ciri kinerja metode (subbab 1.6), toleransi alat gelas (Tabel 1.1), dan stoikiometri (subbab 1.10). Turunan parsial dari kalkulus dipakai di subbab 2.6, tetapi rumus-rumus praktisnya dapat dipakai tanpa menurunkannya. Tabel nilai kritis *t*, *F*, *Q*, dan Grubbs ada di Lampiran F.
:::

::: {.strategi}
**Jalur baca · 2.1, 2.7, 2.10**

Mengapa dua laboratorium yang mengukur bahan yang sama hampir tidak pernah mendapat angka yang persis sama, dan kapan selisihnya patut dicurigai? Subbab 2.1 menunjukkan bahwa setiap hasil membawa ketidakpastian, subbab 2.7 menggambarkan sebaran pembacaan dengan rerata dan simpangan baku, dan subbab 2.10 memakai keduanya untuk memutuskan apakah dua rerata benar-benar berbeda. Bedakan sejak awal sebaran setiap pembacaan dari ketelitian reratanya, karena rerata dari banyak ulangan jauh lebih teliti daripada satu pembacaan.

**Cek setelah contoh.** Gambarlah rentang kedua hasil pada satu sumbu sebelum memakai rumus uji; bila pertanyaannya tentang perbedaan, yang kamu uji adalah selisih dua rerata, bukan masing-masing angka.
:::

## 2.1 Hasil analisis selalu disertai ketidakpastian

Mari mulai dari percobaan yang hampir semua mahasiswa kimia pernah lakukan. Enam mahasiswa diberi larutan sampel yang sama, buret yang sama jenisnya, dan larutan NaOH baku yang sama. Mereka masing-masing menitrasi 25,00 mL sampel asam. Hasilnya tidak akan sama persis. Mungkin 24,85; 24,91; 24,80; 24,88; 24,93; 24,86 mL. Tidak ada yang curang, dan tidak ada yang ceroboh. Perbedaan itu datang dari banyak sebab kecil yang tidak dapat dikendalikan sepenuhnya: tetes terakhir yang ukurannya berbeda, mata yang membaca meniskus sedikit lebih tinggi atau lebih rendah, warna indikator yang dinilai "sudah merah muda" sedikit lebih awal atau lebih lambat, suhu larutan yang bergeser setengah derajat.

Karena itu, pertanyaan "berapa volume yang sebenarnya?" tidak dapat dijawab dengan satu angka pasti. Yang dapat kita lakukan adalah memberikan **nilai terbaik** (biasanya rerata) dan **rentang** tempat nilai sebenarnya kemungkinan besar berada. Ketika kita menulis

$$V = 24{,}87 \pm 0{,}05\ \text{mL}$$

kita membuat dua pernyataan sekaligus: nilai terbaik kita 24,87 mL, dan kita cukup yakin (dengan tingkat keyakinan yang harus disebut, misalnya 95 %) bahwa nilai sebenarnya berada di antara 24,82 dan 24,92 mL.

Misalkan batas kadar timbal yang dipakai dalam suatu latihan adalah 10 µg/L. Sebelum membaca hasilnya, sepakati aturan keputusan. Dalam contoh ini kita menyatakan kadar melampaui batas hanya bila seluruh selang berada di atas 10 µg/L. Hasil 11 ± 0,5 µg/L memenuhi syarat itu. Hasil 11 ± 3 µg/L masih mencakup nilai di kedua sisi batas. Laboratorium harus memakai aturan keputusan yang berlaku untuk tugasnya.

Ada tiga cara untuk memperkirakan ketidakpastian, dan analis yang baik memakai ketiganya:

1. **Mengulang pengukuran** dan melihat sebaran hasilnya (subbab 2.7). Ulangan memperlihatkan variasi yang terjadi pada kondisi pengulangan. Bias tetap dapat luput dari pengamatan.
2. **Menggabungkan komponen ketidakpastian** dari spesifikasi alat dan pengalaman (subbab 2.6). Cara ini memperlihatkan langkah mana yang paling banyak menyumbang, sehingga kita tahu di mana harus memperbaiki.
3. **Membandingkan dengan sesuatu yang nilainya diketahui**: bahan acuan baku, metode lain, laboratorium lain (subbab 2.4 dan 2.9). Perbandingan ini membantu mengungkap bias.

**Galat** adalah selisih hasil pengukuran terhadap nilai acuan. **Ketidakpastian pengukuran** mencirikan sebaran nilai yang, berdasarkan informasi yang tersedia, dapat diberikan kepada besaran yang diukur. Bayangkan neraca yang selalu menunjukkan 2 mg terlalu tinggi. Kita dapat mengoreksi bacaan dengan mengurangi 2 mg. Seberapa baik kita mengetahui angka koreksi itu? Ketidakpastian kalibrasi tetap ikut menyumbang pada ketidakpastian hasil setelah koreksi.

::: {.contoh}
**Contoh 2.1 · Satu angka atau satu rentang?**

(a) Dari enam hasil titrasi di awal subbab ini (24,85; 24,91; 24,80; 24,88; 24,93; 24,86 mL), hitung rerata dan selisih hasil terbesar dan terkecil. (b) Sebuah laboratorium melaporkan timbal 11,0 µg/L dalam air minum yang batasnya 10 µg/L. Apa kesimpulannya bila ketidakpastian (95 %) adalah ±0,5 µg/L, dan bila ±3 µg/L?

**Perkiraan.** Keenam hasil berkisar antara 24,8 dan 24,9 mL, jadi reratanya sekitar 24,87 mL dan selisih hasil terbesar dan terkecil kurang dari dua persepuluh mililiter. Pada (b), yang menentukan adalah apakah seluruh rentang ketidakpastian berada di atas 10 µg/L: rentang ±0,5 tidak menjangkau batas itu, sedangkan ±3 jelas menjangkaunya.

**Penyelesaian.** (a) Rerata = 149,23/6 = 24,87 mL; hasil terkecil 24,80 dan terbesar 24,93 mL, selisihnya 0,13 mL. (b) Dengan ±0,5 µg/L, rentangnya 10,5 sampai 11,5 µg/L, seluruhnya di atas batas: menurut aturan tadi, hasil dinyatakan melampaui batas. Dengan ±3 µg/L, rentangnya 8 sampai 14 µg/L, mencakup nilai di bawah maupun di atas batas: data ini belum cukup untuk memutuskan.

**Memahami hasil.** Angka 11,0 µg/L yang sama mendukung dua kesimpulan berbeda, bergantung pada ketidakpastiannya. Karena itu ketidakpastian bukan hiasan di belakang angka, tetapi bagian dari hasil itu sendiri. Pada kasus kedua, jalan keluarnya adalah mengurangi ketidakpastian (mengulang pengukuran, memakai metode yang lebih teliti), dan subbab 2.7–2.9 menunjukkan berapa banyak ulangan yang diperlukan. Selisih 0,13 mL pada bagian (a) adalah bahan mentah untuk menghitung ketidakpastian itu.
:::

::: {.kuis}
**Kuis cepat 2.1**

Laboratorium A melaporkan kadar besi 35,2 % tanpa keterangan lain. Laboratorium B melaporkan 35,24 % ± 0,05 % (95 %, *N* = 4). Tuliskan dua hal yang dapat kamu lakukan dengan hasil B tetapi tidak dapat dengan hasil A.
:::

## 2.2 Galat kasar, sistematik, dan acak

Galat dalam pengukuran kimia dibagi menjadi tiga jenis menurut cara munculnya. Pembagian ini bukan sekadar soal istilah: setiap jenis dideteksi dan diatasi dengan cara yang berbeda.

### Galat kasar

**Galat kasar** (*gross error*) adalah kesalahan besar yang terjadi sesekali dan membuat hasil jelas tidak dapat dipakai: sebagian endapan tumpah, angka buret salah dibaca 24,85 menjadi 23,85, labu takar yang belum diisi sampai tanda, larutan yang tertukar, salah ketik ketika memasukkan data. Galat kasar tidak dipelajari dengan statistika; ia dicegah dengan kecermatan, buku catatan yang rapi, dan pemeriksaan masuk akal. Namun ia sering muncul sebagai satu data yang menyimpang jauh dari yang lain, sehingga kita perlu cara yang adil untuk memutuskan apakah suatu data boleh dibuang (subbab 2.12).

### Galat sistematik

**Galat sistematik** (juga disebut galat tertentu, *determinate error*) mempunyai arah yang tetap: ia membuat semua hasil terlalu tinggi, atau semua terlalu rendah, dengan besar yang kurang lebih sama setiap kali percobaan diulang. Galat sistematik menimbulkan **bias**, yaitu selisih antara rerata hasil (bila pengukuran diulang tak terhingga kali) dan nilai sebenarnya. Sumbernya biasanya digolongkan menjadi tiga:

- **Galat alat**: pipet yang volumenya sebenarnya 24,96 mL padahal tertulis 25,00 mL; neraca yang belum dikalibrasi; elektrode pH yang kalibrasinya bergeser; labu takar yang dipakai pada suhu jauh dari suhu kalibrasinya.
- **Galat metode**: berasal dari kimia sistemnya sendiri. Endapan yang sedikit larut ketika dicuci, reaksi yang tidak berjalan sempurna, indikator yang berubah warna sedikit sebelum atau sesudah titik ekuivalen, zat lain dalam matriks yang ikut bereaksi. Galat metode paling sulit ditemukan karena ia melekat pada prosedurnya.
- **Galat pribadi**: kebiasaan analis, misalnya selalu menilai titik akhir sedikit terlambat karena kurang peka terhadap warna pucat, atau membaca meniskus selalu dari posisi yang sedikit lebih tinggi. Termasuk di sini **prasangka angka**: kecenderungan tanpa sadar untuk membaca skala ke arah nilai yang diharapkan atau ke angka "bulat".

Pertanyaan wajar: mengapa galat sistematik lebih berbahaya daripada galat acak? Karena mengulang pengukuran tidak menolong. Pipet yang kurang 0,04 mL akan kurang 0,04 mL setiap kali dipakai; rerata seratus ulangan sama biasnya dengan satu pengukuran. Lebih buruk lagi, hasil yang berulang dengan sangat konsisten memberi rasa percaya diri yang palsu. Galat sistematik hanya dapat dideteksi dengan membandingkan hasil kita dengan sesuatu dari luar (subbab 2.4).

### Galat tetap dan galat sebanding

Galat sistematik dapat dibedakan lagi menurut hubungannya dengan ukuran sampel, dan pembedaan ini sangat berguna untuk mendeteksinya.

**Galat tetap** (*constant error*) besarnya sama, tidak bergantung pada banyaknya analit. Contohnya kehilangan endapan karena kelarutan ketika dicuci dengan volume air pencuci yang sama, atau jumlah titran yang diperlukan untuk mengubah warna indikator (galat indikator), atau kontaminasi dari pereaksi. Karena besarnya tetap, galat relatifnya mengecil bila sampelnya besar.

**Galat sebanding** (*proportional error*) besarnya sebanding dengan banyaknya analit, sehingga galat relatifnya sama untuk semua ukuran sampel. Contohnya konsentrasi titran yang salah, pengganggu yang terdapat dalam sampel dengan perbandingan tetap terhadap analit, atau kalibrasi alat dengan larutan standar yang konsentrasinya keliru.

![Gambar 2.1 Galat tetap dan galat sebanding. Kiri: massa analit yang ditemukan terhadap massa analit yang sebenarnya; galat tetap menggeser garis (titik potong tidak nol), galat sebanding mengubah kemiringannya. Kanan: galat relatif akibat kehilangan tetap 0,40 mg mengecil ketika massa analit bertambah.](fig/galat-tetap.png)

::: {.contoh}
**Contoh 2.2 · Kehilangan endapan: galat tetap**

Pada suatu penentuan gravimetri, pencucian endapan dengan 200 mL air melarutkan sekitar 0,40 mg endapan, berapa pun banyak endapannya. Hitung galat relatif bila massa endapan yang seharusnya 50 mg, 200 mg, dan 500 mg.

**Perkiraan.** 0,4 mg dari 50 mg kira-kira 1 %; dari 500 mg sepersepuluhnya.

**Penyelesaian.** Galat absolutnya −0,40 mg (hasil terlalu rendah) pada ketiga kasus.
$$\frac{-0{,}40}{50} \times 100 = -0{,}80\,\% \qquad \frac{-0{,}40}{200} \times 100 = -0{,}20\,\% \qquad \frac{-0{,}40}{500} \times 100 = -0{,}08\,\%$$

**Memahami hasil.** Inilah alasan prosedur gravimetri menetapkan ukuran sampel minimum dan volume air pencuci maksimum. Kita tidak dapat menghilangkan kelarutan endapan, tetapi kita dapat membuat pengaruhnya kecil dibandingkan banyaknya analit. Pola yang sama berlaku pada titrasi: galat titik akhir sekitar 0,02–0,05 mL berarti titrasi dengan volume titran 5 mL jauh kurang teliti daripada titrasi 40 mL.
:::

::: {.contoh}
**Contoh 2.3 · Konsentrasi titran yang keliru: galat sebanding**

Seorang analis memakai larutan KMnO₄ yang di labelnya tertulis 0,020 00 M, padahal konsentrasinya sudah naik menjadi 0,020 20 M karena sebagian air menguap. Ke arah mana dan berapa persen hasil kadar besinya bergeser? Apakah bergantung pada massa sampel?

**Perkiraan.** Setiap mililiter membawa lebih banyak permanganat daripada yang diduga. Jika konsentrasi di label dipakai, jumlah analit akan ditaksir terlalu rendah, kira-kira satu persen.

**Penyelesaian.** Jumlah permanganat yang benar-benar bereaksi adalah $0{,}020\,20 \times V$, sedangkan analis menghitung $0{,}020\,00 \times V$. Hasilnya dikalikan faktor
$$\frac{0{,}020\,00}{0{,}020\,20} = 0{,}9901, \qquad \text{galat relatif} = -0{,}99\,\%$$

Faktor ini sama berapa pun volume titran, sehingga galat relatifnya −0,99 % untuk sampel kecil maupun besar.

**Memahami hasil.** Memperbesar sampel tidak menolong galat sebanding. Yang menolong adalah membakukan ulang titran pada hari pemakaian. Bandingkan dengan Contoh 2.2: membedakan kedua jenis galat ini langsung menunjukkan obatnya.
:::

### Galat acak

**Galat acak** (galat tak tertentu, *indeterminate error*) muncul dari banyak sumber kecil yang masing-masing tidak dapat dikenali atau dikendalikan: getaran kecil pada neraca, fluktuasi suhu, derau listrik alat, ketidakpastian membaca skala di antara dua garis. Setiap sumber kadang mendorong hasil ke atas, kadang ke bawah. Karena itu galat acak membuat hasil ulangan tersebar di sekitar reratanya, dan sebaran itu dapat diperkecil dengan merata-ratakan banyak ulangan.

Mengapa banyak sumber kecil menghasilkan pola sebaran yang khas? Bayangkan empat sumber galat, masing-masing dapat menambah atau mengurangi hasil sebesar *U* dengan peluang sama. Ada 2⁴ = 16 kombinasi. Hanya satu kombinasi menghasilkan +4*U* (keempatnya menambah) dan satu menghasilkan −4*U*, tetapi enam kombinasi menghasilkan 0 (dua menambah, dua mengurangi). Galat total yang kecil jauh lebih sering terjadi daripada galat total yang besar. Bila jumlah sumbernya sangat banyak, sebaran galat total mendekati kurva lonceng: **sebaran normal** atau sebaran Gauss (subbab 2.7). Inilah alasan matematika di balik pengamatan sehari-hari bahwa hasil ulangan berkumpul di tengah dan menipis ke pinggir.

::: {.awas}
**Awas: "galat manusia" bukan jenis galat**

Laporan praktikum sering menulis "perbedaan disebabkan oleh human error". Kalimat ini tidak menjelaskan apa pun. Sebutkan galatnya secara spesifik dan tentukan jenisnya: apakah titik akhir dinilai terlambat (sistematik, hasil terlalu tinggi), meniskus dibaca tidak konsisten (acak), atau ada larutan yang tumpah (kasar)? Hanya dengan begitu galat dapat diperbaiki pada percobaan berikutnya.
:::

::: {.kuis}
**Kuis cepat 2.2**

Golongkan sebagai galat kasar, sistematik tetap, sistematik sebanding, atau acak: (a) buret yang skala atasnya terkikis sehingga semua pembacaan awal 0,05 mL terlalu kecil; (b) larutan baku NaOH yang telah menyerap CO₂; (c) neraca yang angka terakhirnya berganti-ganti antara 0,5104 dan 0,5106 g; (d) sampel yang tertukar label dengan sampel lain.
:::

## 2.3 Akurasi dan presisi; galat absolut dan relatif

Subbab 1.6 telah memperkenalkan dua kata ini dengan gambar papan sasaran. Sekarang kita beri keduanya ukuran angka.

**Akurasi** (kecermatan) menyatakan kedekatan hasil dengan nilai sebenarnya. Ukurannya adalah galat. Untuk satu hasil $x_i$ atau rerata $\bar{x}$ dengan nilai sebenarnya $\mu$ (atau nilai yang diterima, misalnya nilai sertifikat bahan acuan):

$$E = \bar{x} - \mu \qquad \text{(2.1)}$$

$$E_\text{r} = \frac{\bar{x} - \mu}{\mu} \times 100\,\% \qquad \text{(2.2)}$$

*E* disebut **galat absolut** dan bersatuan sama dengan hasilnya; tandanya penting (positif berarti terlalu tinggi). *E*ᵣ adalah **galat relatif**, dinyatakan dalam persen atau dalam bagian per seribu (ppt, ‰) bila galatnya kecil. Galat relatif yang membuat dua hasil dapat dibandingkan: galat 0,1 mL pada titrasi 10 mL (1 %) jauh lebih serius daripada pada titrasi 40 mL (0,25 %).

**Presisi** (ketelitian) menyatakan kedekatan hasil-hasil ulangan satu sama lain, tanpa peduli nilai sebenarnya. Ukurannya adalah simpangan baku *s*, variansi *s*², dan simpangan baku relatif RSD, yang dibahas lengkap di subbab 2.7. Ukuran sederhana lain adalah **rentang** (*range*), selisih hasil terbesar dan terkecil, yang cukup baik untuk 3–5 data.

Presisi juga dibedakan menurut kondisi ulangannya:

- **Keterulangan** (*repeatability*): presisi bila semua ulangan dikerjakan oleh analis yang sama, dengan alat dan pereaksi yang sama, dalam waktu singkat.
- **Presisi antara** (*intermediate precision*): ulangan di laboratorium yang sama, tetapi pada hari berbeda, oleh analis berbeda, atau dengan alat berbeda.
- **Ketertiruan** (*reproducibility*): ulangan di laboratorium yang berbeda.

Keterulangan selalu yang paling baik (simpangan bakunya paling kecil), karena paling sedikit sumber variasi yang ikut. Ketertiruan biasanya dua sampai tiga kali lebih buruk. Ketika membandingkan presisi dua metode, pastikan kondisinya sama.

![Gambar 2.2 Akurasi dan presisi sebagai sebaran hasil ulangan. Metode A tidak bias (pusat sebarannya tepat pada nilai sebenarnya μ) tetapi kurang presisi; metode B presisi tetapi bias. Bias adalah jarak antara rerata dan μ; presisi adalah lebar sebaran.](fig/bias-sebaran.png)

::: {.contoh}
**Contoh 2.4 · Galat absolut dan relatif terhadap bahan acuan**

Sebuah bahan acuan bijih besi bersertifikat mengandung 35,24 % Fe. Seorang mahasiswa memperoleh rerata 35,09 % dari lima ulangan. Hitung galat absolut dan relatifnya dalam persen dan dalam ppt.

**Perkiraan.** Rerata berada di bawah nilai acuan. Galatnya harus negatif. Selisih sekitar 0,15 terhadap 35 memberi besar galat relatif kurang dari satu persen.

**Penyelesaian.**
$$E = 35{,}09 - 35{,}24 = -0{,}15\ \text{(satuan \%Fe)} \qquad E_\text{r} = \frac{-0{,}15}{35{,}24} \times 100 = -0{,}43\,\% = -4{,}3\ \text{ppt}$$

**Memahami hasil.** Perhatikan satuan galat absolut: "0,15 % Fe", yaitu satuan kadar, bukan galat relatif 0,15 %. Untuk menghindari kekeliruan ini, sebagian analis menulisnya "−0,15 satuan persen" atau "−0,15 % (absolut)". Apakah −0,43 % ini bias sungguhan atau hanya kebetulan dari galat acak? Pertanyaan ini dijawab dengan uji *t* pada Contoh 2.17.
:::

::: {.kuis}
**Kuis cepat 2.3**

Dua mahasiswa menentukan klorida dalam sampel yang sebenarnya 20,00 %. Ani memperoleh 19,98; 20,05; 19,92; 20,07 %. Budi memperoleh 20,31; 20,33; 20,30; 20,32 %. Siapa yang lebih akurat dan siapa yang lebih presisi? Hasil siapa yang lebih mudah diperbaiki, dan bagaimana caranya?
:::

## 2.4 Sumber galat sistematik dan cara mendeteksinya

Galat sistematik bersembunyi di balik hasil yang tampak rapi. Menemukannya memerlukan sikap seorang detektif: setiap langkah dicurigai, lalu diuji dengan pembanding dari luar. Ada empat alat utama.

### 1. Bahan acuan baku

**Bahan acuan baku** (*certified reference material*, CRM; di Amerika disebut SRM dari NIST) adalah bahan yang komposisinya telah ditetapkan dengan sangat teliti oleh lembaga yang berwenang, biasanya dengan beberapa metode bebas dan beberapa laboratorium. Tersedia ribuan jenis: bijih logam, baja, tanah, sedimen, daun, susu bubuk, serum darah, air laut. Cara memakainya sederhana: analisis bahan acuan dengan prosedur kita, lalu bandingkan reratanya dengan nilai sertifikat. Bila selisihnya lebih besar daripada yang dapat dijelaskan oleh galat acak (uji *t*, subbab 2.9), metode kita bias.

Syaratnya: matriks bahan acuan harus semirip mungkin dengan sampel kita. Metode yang benar untuk besi dalam bijih belum tentu benar untuk besi dalam daun bayam, karena pengganggu dan kesulitan pelarutannya berbeda.

### 2. Metode bebas

Bila tidak ada bahan acuan yang cocok, sampel dianalisis juga dengan **metode bebas**, yaitu metode yang prinsip kimianya berbeda sama sekali, sehingga kecil kemungkinan keduanya mempunyai galat sistematik yang sama. Kalsium dapat ditentukan dengan titrasi EDTA dan dengan spektrometri serapan atom; besi dengan titrasi permanganat dan dengan spektrofotometri fenantrolin. Bila kedua metode memberi hasil yang sama dalam batas galat acaknya, kita punya alasan kuat untuk memercayai keduanya. Untuk banyak sampel yang kadarnya berbeda-beda, perbandingannya dikerjakan dengan uji *t* berpasangan (subbab 2.10).

### 3. Blangko

**Blangko** adalah sampel tiruan yang tidak mengandung analit tetapi dijalankan melalui seluruh prosedur dengan pereaksi, wadah, dan langkah yang sama. Blangko mengungkap galat tetap yang berasal dari pereaksi, wadah, dan lingkungan, seperti kontaminasi timbal yang ditemukan Patterson (subbab 1.4) atau titran yang diperlukan untuk mengubah warna indikator. Hasil blangko dikurangkan dari hasil sampel. Pada titrasi, ini disebut **koreksi blangko**: volume titran untuk blangko dikurangkan dari volume titran untuk sampel.

Blangko tidak dapat menangkap galat yang hanya terjadi bila ada analit atau matriks, misalnya analit yang hilang karena menguap atau pengganggu dari matriks sampel. Untuk itu dipakai **blangko matriks** (matriks tanpa analit, bila tersedia) atau uji perolehan kembali (subbab 3.11).

### 4. Variasi ukuran sampel

Cara keempat memanfaatkan perbedaan galat tetap dan sebanding (subbab 2.2). Analisis beberapa porsi sampel yang massanya berbeda. Bila metodenya bebas galat tetap, banyaknya analit yang ditemukan berbanding lurus dengan massa sampel, dan garisnya melewati titik nol. Bila ada galat tetap, garis itu memotong sumbu tegak tidak di nol, dan kadar yang dihitung (analit ÷ massa sampel) berubah-ubah dengan ukuran sampel.

::: {.contoh}
**Contoh 2.5 · Mendeteksi galat tetap dengan variasi ukuran sampel**

Lima porsi sebuah bahan dengan massa berbeda dianalisis. Hasilnya:

| Massa sampel (g) | 0,2000 | 0,4000 | 0,6000 | 0,8000 | 1,0000 |
|---|---|---|---|---|---|
| Analit ditemukan (mg) | 22,31 | 43,10 | 64,27 | 85,38 | 106,11 |

Hitung kadar dari setiap porsi. Adakah tanda galat tetap? Berapa kadar yang benar?

**Perkiraan.** 106 mg dari 1 g sekitar 10,6 %; 22 mg dari 0,2 g sekitar 11 %. Kadar tampak turun ketika sampel membesar: tanda galat tetap positif.

**Penyelesaian.** Kadar dari setiap porsi (mg analit ÷ mg sampel × 100):

| Massa sampel (g) | 0,2000 | 0,4000 | 0,6000 | 0,8000 | 1,0000 |
|---|---|---|---|---|---|
| Kadar tampak (%) | 11,16 | 10,78 | 10,71 | 10,67 | 10,61 |

Kadar menurun secara teratur, bukan berfluktuasi acak. Garis lurus terbaik (metode kuadrat terkecil, subbab 3.6) melalui data massa analit terhadap massa sampel adalah

$$m_\text{analit} = 104{,}9\ \text{mg g}^{-1} \times m_\text{sampel} + 1{,}27\ \text{mg}$$

Titik potongnya +1,27 mg (dengan simpangan baku sekitar 0,15 mg, jadi jelas bukan nol). Ada sekitar 1,3 mg "analit" yang muncul berapa pun ukuran sampelnya, kemungkinan dari pereaksi atau wadah. Kemiringannya memberi kadar yang bebas galat tetap: 104,9 mg per g, atau **10,49 %**.

**Memahami hasil.** Galat tetap +1,27 mg menyumbang sekitar +6 % relatif pada porsi 0,2 g (1,27 mg dari 20,99 mg) tetapi hanya +1,2 % pada porsi 1 g. Langkah berikutnya yang wajar adalah menjalankan blangko: bila blangko juga memberi sekitar 1,3 mg, sumbernya pereaksi atau wadah, dan koreksi blangko akan menghilangkannya. Perhatikan juga bahwa uji ini tidak dapat mendeteksi galat sebanding; galat sebanding hanya mengubah kemiringan dan tidak meninggalkan jejak pada titik potong.
:::

![Gambar 2.3 Data Contoh 2.5. Garis lurus terbaik melalui massa analit yang ditemukan memotong sumbu tegak di +1,27 mg, bukan di nol (perbesaran di kiri bawah): tanda galat tetap. Garis putus-putus adalah hasil yang diharapkan tanpa galat tetap.](fig/ukuran-sampel.png)

::: {.terapan}
**Uji banding antarlaboratorium**

Di Indonesia, laboratorium penguji yang terakreditasi (SNI ISO/IEC 17025) wajib ikut uji profisiensi secara berkala: penyelenggara mengirim sampel yang sama ke puluhan laboratorium, lalu hasil setiap laboratorium dibandingkan dengan nilai acuan. Laboratorium yang hasilnya menyimpang terlalu jauh harus mencari galat sistematiknya. Ini adalah "metode bebas" dalam skala besar: setiap laboratorium memakai alat, pereaksi, dan analis berbeda, sehingga galat sistematik satu laboratorium tidak tersembunyi lagi. Penilaiannya dengan skor *z* dibahas di subbab 3.12.
:::

::: {.inti}
**Inti**

Galat acak tampak sebagai sebaran dan dapat dikurangi dengan merata-ratakan. Galat sistematik tidak tampak dari sebaran; ia hanya terungkap bila hasil dibandingkan dengan sesuatu dari luar: bahan acuan baku, metode bebas, blangko, atau hasil dari ukuran sampel yang berbeda. Hasil yang sangat presisi belum tentu benar.
:::

::: {.kuis}
**Kuis cepat 2.4**

Sebuah metode baru memberi hasil 12,8 ± 0,1 % untuk bahan acuan yang bersertifikat 12,8 %. Dapatkah disimpulkan bahwa metode itu bebas galat sistematik untuk sampel pupuk dari pabrik? Apa yang masih perlu dicek?
:::
