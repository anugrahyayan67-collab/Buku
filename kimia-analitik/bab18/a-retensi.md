# Bab 18 Dasar Kromatografi

Dua bercak pada pelat silika itu tampak persis sejajar. Yang satu berasal dari larutan baku obat pereda nyeri, sedangkan yang lain muncul di antara beberapa bercak dari ekstrak jamu pegal linu. Kalau kita hanya melihat kedua bercak itu, mudah sekali menyimpulkan bahwa obat yang dicari sudah ditemukan.

Coba kita ikuti dahulu bagaimana keduanya sampai di sana. Seorang analis hendak memeriksa dugaan penambahan **bahan kimia obat** ke dalam jamu. Ketika ia mengekstraksi serbuk jamu dengan metanol, berbagai senyawa tumbuhan ikut larut. Akibatnya, sekalipun obat itu ada dan ikut terekstraksi, ia masih bercampur dengan banyak zat lain dalam satu larutan.

Untuk memisahkan isi larutan itu, analis menotolkan sedikit ekstrak pada garis pensil dekat tepi bawah pelat. Di sebelahnya, pada garis yang sama, ia menotolkan larutan baku. Ia lalu menegakkan pelat dalam bejana tertutup berisi sedikit pelarut. Permukaan cairan mula-mula berada di bawah garis pensil. Dari situ pelarut merambat naik melalui lapisan silika dan membawa serta zat-zat yang ditemuinya.

Saat pelarut sudah menempuh 8,0 cm dari garis pensil, analis mengangkat pelat dan segera menandai batas yang dicapai pelarut. Pada pelat kering yang diamati di bawah sinar ultraviolet, pusat bercak baku dan salah satu bercak sampel sama-sama berada 3,2 cm dari garis awal. Rupanya kedua zat menempuh bagian yang sama dari perjalanan pelarut. Namun, angka 3,2 cm itu menyisakan satu pertanyaan penting. Mungkinkah senyawa lain dalam jamu kebetulan menempuh jarak yang sama dengan obat tersebut?

Untuk menilainya, kita perlu memahami lebih dahulu mengapa sebagian zat tertinggal jauh di belakang pelarut. Ingat kembali tabung-tabung Craig di Bab 16. Setiap kali satu fase dipindahkan, zat terlarut mendapat kesempatan baru untuk membagi diri di antara dua fase. Pada pelat tadi, pelarut yang terus merambat menyediakan kesempatan serupa di sepanjang perjalanannya. Pemisahan yang berlangsung dengan cara inilah yang kita kenal sebagai **kromatografi**.

Kita akan mengikuti perjalanan zat itu dari dua sudut pandang. Pada pelat, kita menghentikan percobaan pada waktu tertentu lalu mengukur jarak. Pada kolom, kita menetapkan satu tempat pengamatan di ujung kolom lalu mencatat waktu kedatangan zat. Dengan menghubungkan jarak dan waktu, kita dapat menjelaskan mengapa dua zat yang bergerak dengan kecepatan berbeda pun kadang tampak sebagai satu bercak atau satu puncak. Kelak, ketika kembali ke pelat jamu, kita akan tahu percobaan apa yang layak dilakukan untuk menguji dugaan analis tadi.

::: {.kuis}
**Pertanyaan pembuka**

1. Mengapa pigmen daun yang dituangkan ke kolom kapur terpisah menjadi pita-pita berwarna?
2. Apa yang membuat satu zat keluar dari kolom lebih lambat daripada zat lain?
3. Mengapa pita makin lebar ketika makin lama berada di kolom?
4. Bila dua puncak bertumpang tindih, apakah lebih baik memakai kolom yang lebih panjang atau mengganti pelarut?
5. Mengapa komponen minyak atsiri umumnya lebih mudah dianalisis langsung dengan kromatografi gas daripada gula?
6. Bagaimana luas puncak dapat dipakai untuk menentukan kadar?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. menjelaskan prinsip kromatografi sebagai distribusi berulang antara fase diam dan fase gerak, dan menggolongkan teknik kromatografi;
2. menghitung faktor retensi, faktor selektivitas, dan hubungannya dengan koefisien distribusi;
3. menghitung jumlah pelat teoretis dan tinggi pelat dari kromatogram;
4. menjelaskan suku-suku persamaan van Deemter dan menentukan laju alir optimum;
5. menghitung resolusi dan memilih cara yang paling efektif untuk memperbaikinya;
6. memakai nilai *R*f pada kromatografi lapis tipis dan merancang kromatografi kolom kilat;
7. menjelaskan prinsip dasar kromatografi gas, kromatografi cair kinerja tinggi, dan elektroforesis;
8. menilai bukti identitas dari waktu atau indeks retensi dan menentukan kadar dengan memperhitungkan respons detektor.
:::

::: {.mat}
**Prasyarat**

Cara zat membagi diri di antara dua fase dan distribusi lawan arus (Bab 16) membantu kita memahami retensi. Untuk menilai lebar pita, ingat kembali sebaran normal dan penjumlahan varians (Bab 2) serta gagasan pelat teoretis pada distilasi (Bab 15). Pertukaran ion dan eksklusi ukuran (Bab 17) akan kita jumpai lagi saat memilih kolom. Di akhir bab, kita memakai kembali kalibrasi dan baku internal dari Bab 3.
:::

::: {.strategi}
**Jalur baca · 18.3, 18.5, 18.6**

Dua puncak pada kromatogram dapat bertumpang tindih meskipun pusatnya berada pada waktu yang berbeda. Jika masing-masing puncak menjadi lebih sempit, kita mungkin dapat membedakan kedua zat itu tanpa mengubah waktu keluarnya. Subbab 18.3 menjelaskan jarak antarpusat puncak melalui retensi dan selektivitas, sedangkan subbab 18.5 membahas penyebab pelebaran pita melalui persamaan van Deemter. Di subbab 18.6 kita menggabungkan jarak dan lebar puncak dalam satu ukuran yang disebut resolusi.

**Cek setelah contoh.** Bayangkan jarak antarpusat kedua puncak tetap, sementara lebar keduanya menjadi dua kali semula. Nilai resolusi seharusnya turun menjadi separuh karena kedua puncak kini lebih banyak bertumpang tindih.
:::

## 18.1 Dari pita warna Tswett ke kromatografi modern

Pada pelat jamu, kita perlu bantuan lampu untuk melihat bercak. Pigmen daun sudah berwarna sehingga pemisahannya dapat kita saksikan selagi berlangsung. Bayangkan sedikit ekstrak daun berwarna hijau kecokelatan dituangkan di atas serbuk kalsium karbonat yang dipadatkan merata dalam tabung kaca. Sewaktu petroleum eter dialirkan dari atas, lapisan hijau itu turun dan perlahan terurai menjadi pita-pita kuning, hijau kekuningan, dan hijau kebiruan. Warna yang semula bercampur dalam satu tetes kini dapat kita ikuti satu per satu.

::: {.ilmuwan}
**Jejak ilmuwan · Mikhail Tswett dan pita-pita pigmen daun**

Mikhail Tswett (1872–1919) lahir di Asti, Italia, dan belajar di Jenewa sebelum bekerja di Rusia. Sebagai ahli botani, ia ingin mengetahui pigmen apa saja yang menyusun warna hijau daun. Dalam percobaan seperti ini ada satu kesulitan yang mudah terlewat. Jika serbuk di dalam tabung mengubah pigmen selama pemisahan, warna baru yang muncul mungkin berasal dari hasil reaksi di dalam tabung. Karena itu, dalam memilih penjerap ia perlu mempertimbangkan pula apakah pigmennya tetap utuh dan bisa dilepaskan kembali.

Tswett mengemukakan hasil penelitiannya di Warsawa pada 1903. Dalam dua tulisan pada 1906 ia menguraikan pemisahan dengan penjerapan dan memperkenalkan istilah kromatografi, yang secara harfiah berarti “menulis dengan warna”. Di antara pigmen yang dapat dibedakan dengan cara ini terdapat dua klorofil yang kini kita sebut klorofil *a* dan *b*, beserta beberapa karotenoid.

Pemisahan karotenoid kembali menarik perhatian luas sekitar 1931 melalui pekerjaan Richard Kuhn dan rekan-rekannya, termasuk Alfred Winterstein dan Edgar Lederer. Sepuluh tahun kemudian, Archer Martin dan Richard Synge menunjukkan bahwa satu cairan dapat ditahan pada penyangga sementara cairan lain dialirkan melewatinya. Dalam kromatografi partisi ini, perbedaan kelarutan di antara dua cairan mengambil peran yang semula dimainkan oleh perbedaan penjerapan pada serbuk.

*Pelajaran untuk kita.* Munculnya beberapa pita dari satu ekstrak hijau mengingatkan kita bahwa mata mudah terkecoh oleh campuran. Sebaliknya, jika suatu pita masih tampak seragam, kita baru tahu bahwa komponen di dalamnya belum dapat kita bedakan dengan percobaan itu.
:::

Perhatikan pita kuning pada Gambar 18.1. Di antara semua pita, pita itulah yang paling jauh mengikuti aliran pelarut. Untuk menjelaskannya kita memerlukan dua istilah. Kalsium karbonat yang tetap di tempat merupakan **fase diam**, sedangkan pelarut yang mengalir merupakan **fase gerak**. Selama suatu molekul berada di fase gerak, aliran membawanya turun. Ketika molekul itu terjerap, gerak majunya bersama aliran terhenti sampai ia lepas kembali. Pergantian ini berlangsung berkali-kali. Selisih kecil dalam bagian waktu yang dihabiskan bersama pelarut pun akhirnya tampak sebagai jarak yang cukup besar di antara pusat dua pita.

Untuk zat tak berwarna, kita dapat memasang detektor di ujung kolom. Ketika sebuah pita melintas, sinyal naik, mencapai maksimum, lalu turun kembali. Rekaman sinyal terhadap waktu disebut **kromatogram**. Dalam contoh pertama ini, kita anggap pita simetris sehingga waktu di puncak maksimum mewakili waktu tempuh rata-rata.

![Gambar 18.1 Ilustrasi pemisahan pigmen daun. Kolom yang sama digambarkan pada tiga waktu. Urutan dan lebar pita bergantung pada fase diam dan pelarut. Skema ini tidak merekonstruksi data eksperimen asli Tswett.](fig/pita.png)

::: {.contoh}
**Contoh 18.1 · Waktu tinggal di fase gerak**

Suatu zat keluar dari kolom setelah 5,40 menit, sedangkan zat yang sama sekali tidak tertahan keluar setelah 1,20 menit. Berapa bagian waktu zat itu berada di fase gerak, dan berapa di fase diam?

**Rencana.** Gunakan zat yang tidak tertahan sebagai penanda perjalanan fase gerak. Jika kedua zat menempuh lintasan efektif yang sama dan bergerak sama cepat selama terbawa aliran, selisih waktu tempuhnya berasal dari waktu yang dihabiskan di fase diam.

**Perkiraan.** Dalam waktu yang diperlukan analit untuk satu kali perjalanan, penanda dapat menempuh jarak yang sama empat sampai lima kali. Jadi analit hanya menghabiskan sekitar seperlima waktunya bersama aliran.

**Penyelesaian.** Dalam perjalanan selama 5,40 menit, waktu rata-rata yang diperlukan untuk menempuh kolom bersama fase gerak tetap 1,20 menit. Sisanya, 5,40 − 1,20 = 4,20 menit, merupakan jumlah dari banyak selang singkat di fase diam. Jadi bagian waktu di fase gerak adalah 1,20/5,40 = **0,222** dan di fase diam 4,20/5,40 = **0,778**.

**Memahami hasil.** Kedua bagian itu berjumlah satu. Jika kita dapat mengamati banyak molekul sekaligus sewaktu pita masih di tengah kolom, dalam keadaan setimbang kita berharap menemukan kira-kira 22 dari setiap 100 molekul di fase gerak. Jika kita mengamati pita itu lagi sesaat kemudian, proporsinya kurang lebih tetap, tetapi molekul yang berada di fase gerak sudah berganti. Setiap molekul ikut maju selama berada di fase gerak dan berhenti sementara ketika berada di fase diam.
:::

Kita dapat menyatakan hasil tadi sebagai perbandingan waktu di fase diam terhadap waktu di fase gerak. Perbandingan ini disebut **faktor retensi** *k*. Pada Contoh 18.1 nilainya 4,20/1,20 = 3,50. Artinya, untuk setiap satu menit bersama aliran, zat menghabiskan rata-rata 3,50 menit di fase diam.

Jika panjang kolom *L* dan kecepatan linear rata-rata fase gerak *u*, waktu lintas penanda adalah *L*/*u*. Waktu lintas analit menjadi (1 + *k*) kali waktu itu. Dengan membagi *L* dengan waktu lintas analit, kita memperoleh kecepatan pusat pita, dalam satuan yang sama dengan *u*.

$$v_\text{zona} = \frac{u}{1 + k} \qquad \text{(18.1)}$$

Untuk *k* = 0, pusat pita bergerak bersama penanda. Begitu *k* naik menjadi 0,5, kecepatannya tinggal 1/1,5 atau dua pertiga kecepatan penanda. Pada Contoh 18.1, nilainya tinggal 1/4,5 atau 22,2 % dari *u*, tepat seperti bagian waktu yang kita hitung tadi.

Proses membawa zat menyusuri kolom dengan mengalirkan pelarut disebut **elusi**. Pelarut yang masuk disebut **eluen**, sedangkan cairan yang keluar bersama zat yang dibawanya disebut **eluat**. Pada pompa kromatografi cair, yang kita atur biasanya volume per menit, bukan kecepatan. Untuk mengubah laju alir volume *F* itu menjadi kecepatan linear, kita perlu mengetahui volume fase gerak yang dapat dimasuki penanda. Dalam kolom berjari-jari dalam *r*, hanya sebagian volume silinder π*r*²*L* yang terisi cairan. Jika fraksi itu ε, termasuk ruang antarbutir dan pori yang terjangkau, volume fase geraknya *V*M = επ*r*²*L*.

Pada aliran cairan yang mantap, waktu untuk mengalirkan sebanyak satu *V*M adalah **waktu mati** *t*M = *V*M/*F*. Dari waktu itulah kita menghitung *u* = *L*/*t*M. Kecepatan ini dirata-ratakan sepanjang kolom. Di celah sempit antarbutir, kecepatan setempat bisa sangat berbeda.

::: {.contoh}
**Contoh 18.2 · Waktu mati dari ukuran kolom**

Kolom kromatografi cair kinerja tinggi (KCKT) berukuran 150 mm × 4,6 mm (diameter dalam) dengan porositas total 0,65 dialiri fase gerak 1,0 mL/menit. Perkirakan *V*M, *t*M, dan kecepatan linear *u*. Pada kecepatan berapa pusat pita zat dengan *k* = 3,5 bergerak?

**Rencana.** Hitung volume silinder dalam cm³ agar langsung dapat dibandingkan dengan laju alir dalam mL/menit. Gunakan jari-jari, yaitu setengah diameter dalam.

**Perkiraan.** Tabung kosong memuat sekitar π × 0,23² × 15 ≈ 2,5 mL. Jika hampir dua pertiganya terisi cairan, pada aliran 1 mL/menit kita memerlukan sekitar 1,6 menit untuk menggantikan cairan itu.

**Penyelesaian.** Panjang kolom 15,0 cm dan jari-jarinya 0,230 cm. Dengan demikian, *V*M = 0,65 × π × (0,230 cm)² × 15,0 cm = **1,62 mL**. Pada 1,0 mL/menit, *t*M = **1,62 menit**, atau 97,2 s.

Selama 97,2 s itu penanda menempuh 150 mm, sehingga *u* = 150/97,2 = **1,54 mm/s**. Pusat pita analit bergerak dengan kecepatan 1,54/4,5 = **0,343 mm/s** bila angka sebelum pembulatan dipakai.

**Memahami hasil.** Perkiraan ini berguna untuk memeriksa waktu mati yang diukur dengan penanda, karena gangguan pertama pada garis dasar belum tentu berasal dari penanda. Jika waktu terukur jauh dari 1,62 menit, periksa volume pipa penghubung, akses penanda ke pori, dan laju alir yang sesungguhnya.

Perhitungan ini juga membantu ketika kita pindah ke kolom yang lebih ramping. Pada porositas yang sama, untuk menjaga *u* tetap, laju alir harus berubah sebanding dengan luas penampang. Jadi kolom berdiameter 2,1 mm cukup dialiri 1,0 × (2,1/4,6)² ≈ **0,21 mL/menit**. Nanti kita akan melihat mengapa menjaga *u* sangat penting bagi lebar pita.
:::

::: {.kuis}
**Kuis cepat 18.1**

(a) Pada Gambar 18.1, karoten bergerak paling cepat. Apa artinya bagi bagian waktu yang dihabiskannya pada kalsium karbonat dibandingkan dengan klorofil? (b) Apa risiko memakai penjerap yang mengikat pigmen sangat kuat atau mengubahnya secara kimia?
:::

## 18.2 Menggolongkan kromatografi

Kolom Tswett dapat kita sebut kromatografi cair, kromatografi kolom, sekaligus kromatografi adsorpsi. Ketiga nama itu tidak bertentangan. Masing-masing menerangkan segi yang berbeda dari percobaan yang sama, yaitu apa yang mengalir, di mana pemisahan berlangsung, dan apa yang menahan zat.

**Fase yang mengalir.** Pada kromatografi cair, pelarut cair membawa analit. Bila pembawanya gas, kita menyebutnya kromatografi gas (KG). Ada pula kromatografi fluida superkritis, misalnya dengan karbon dioksida pada suhu dan tekanan di atas titik kritisnya.

**Tempat pemisahan.** Dalam kromatografi kolom, fase diam mengisi tabung atau melapisi dinding dalamnya. Pada kromatografi planar, pemisahan berlangsung di bidang datar seperti kertas atau pelat kromatografi lapis tipis (KLT) yang kita pakai untuk jamu.

**Penyebab retensi.** Untuk memilih isi kolom, kita perlu tahu sifat apa yang membedakan komponen sampel. Tabel berikut menghubungkan sifat itu dengan mekanisme yang paling berperan. Pada satu kolom, beberapa mekanisme dapat bekerja bersamaan.

| Mekanisme | Fase diam | Dasar pemisahan | Contoh |
|---|---|---|---|
| Adsorpsi | permukaan padatan polar (silika, alumina) | gugus polar menempel pada permukaan | KLT, kolom kilat, kolom Tswett |
| Partisi | film cair atau lapisan organik terikat | distribusi di antara dua lingkungan | KG dengan film cair, model sederhana fase terbalik C18 |
| Pertukaran ion | resin atau silika bergugus bermuatan | tarikan listrik (Bab 17) | kromatografi ion, pemisahan asam amino |
| Eksklusi ukuran | butiran berpori | ukuran molekul (subbab 17.5) | penentuan massa molar polimer, desalinasi protein |
| Afinitas | ligan khusus yang terikat | pengenalan biologis (antibodi–antigen, enzim–substrat) | pemurnian protein |

Pada **fase normal**, silika yang polar berhadapan dengan pelarut yang relatif kurang polar. Zat yang berinteraksi kuat dengan permukaan silika cenderung tertinggal, sehingga zat polar umumnya keluar belakangan. Kalau permukaan silika kita tutupi dengan rantai hidrokarbon berisi 18 atom karbon (C18) dan kita alirkan campuran air dan metanol, urutan kepolaran kedua fase berbalik. Pada **fase terbalik** ini, zat netral yang sukar berinteraksi dengan air sering lebih lama tertahan.

Kata “terbalik” mudah menimbulkan kesan bahwa kita tinggal membalik seluruh urutan bercak. Untuk melihat apa yang sebenarnya dapat kita ramalkan, mari kita ikuti tiga zat yang sama pada dua sistem.

::: {.contoh}
**Contoh 18.3 · Urutan keluar pada dua sistem**

Naftalena, fenol, dan asam benzoat memberikan data ilustratif berikut dalam urutan nama tersebut. Pada KLT silika dengan heksana–etil asetat 4 : 1, ketiganya menempuh 78 %, 41 %, dan 15 % jarak pelarut. Pada KCKT dengan kolom C18 dan metanol–air 60 : 40 yang diasamkan agar asam benzoat terutama netral, nilai *k* berturut-turut 7,0, 1,5, dan 2,8. Urutkan bercak dari yang terjauh dan puncak dari yang keluar paling awal.

**Rencana.** Pada pelat, bandingkan jarak pada waktu yang sama. Di kolom, gunakan persamaan (18.1) untuk membandingkan kecepatan pada panjang lintasan yang sama.

**Perkiraan.** Naftalena tidak memiliki gugus yang mudah membentuk ikatan hidrogen dengan silika. Karena itu kita menduga naftalena akan bergerak jauh bersama eluen yang kaya heksana dan tertahan cukup lama pada C18.

**Penyelesaian.** Pada pelat, 78 % > 41 % > 15 %, sehingga dari atas ke bawah kita menemukan **naftalena, fenol, lalu asam benzoat**. Di kolom, nilai *k* terkecil memberi kecepatan terbesar. Urutan elusinya adalah **fenol, asam benzoat, lalu naftalena**. Sebagai cek, fenol memerlukan 2,5 kali waktu penanda, sedangkan asam benzoat memerlukan 3,8 kali waktu penanda.

**Memahami hasil.** Naftalena memang berpindah dari urutan pertama ke urutan terakhir. Namun, fenol tetap mendahului asam benzoat. Jadi, urutan pada fase terbalik bukan sekadar kebalikan urutan pada fase normal. Kekuatan ikatan hidrogen dengan silika saja tidak cukup untuk meramalkan bagaimana kedua zat ini terbagi antara campuran metanol–air dan lapisan C18.

Jika pH dinaikkan sehingga asam benzoat banyak berubah menjadi benzoat, interaksinya dengan fase gerak berair biasanya makin menguntungkan. Puncaknya dapat mendahului fenol yang masih netral. Kita akan menghitung pergeseran satu puncak asam ini pada Contoh 18.20.
:::

Sifat yang menyulitkan pada satu kolom dapat kita manfaatkan pada kolom lain. Gula, misalnya, sangat suka air sehingga pada C18 sering keluar terlalu dekat dengan penanda. Dalam **kromatografi interaksi hidrofilik** (HILIC), fase gerak kaya asetonitril melewati permukaan polar seperti silika atau amida. Di dekat permukaan terbentuk lapisan yang lebih kaya air daripada cairan yang mengalir. Gula dapat berpartisi ke lapisan ini sehingga tertahan. Untuk analit bermuatan, interaksi listrik dengan permukaan juga dapat berperan.

Jika kita tetap memakai C18 untuk anion, salah satu pilihan adalah menambahkan kation amfifilik seperti tetrabutilamonium. Dalam **kromatografi pasangan ion**, anion dapat berasosiasi dengan kation itu di larutan, seperti pada ekstraksi pasangan ion di Bab 16. Kation yang tertahan pada permukaan juga dapat menyediakan tempat bermuatan positif bagi anion.

Kesulitan lain muncul bila dua molekul merupakan bayangan cermin satu sama lain. Dalam lingkungan akiral kedua enansiomer mengalami interaksi yang setara sehingga waktu keluarnya sama. Pada **kromatografi kiral**, penyeleksi seperti turunan selulosa atau siklodekstrin memberi lingkungan tiga dimensi yang berbeda bagi keduanya. Jika salah satu membentuk kompleks sementara yang lebih stabil, waktu tinggal rata-ratanya pun lebih panjang.

::: {.contoh}
**Contoh 18.4 · Memilih jenis kromatografi**

Pilih sistem kromatografi yang masuk akal untuk setiap tugas, dan sebutkan alasannya: (a) residu pestisida organoklorin dalam sayur; (b) glukosa, fruktosa, dan sukrosa dalam minuman; (c) klorida, nitrat, dan sulfat dalam air sumur; (d) sebaran massa molar polistirena; (e) dua enansiomer obat ibuprofen.

**Rencana.** Mulailah dari sifat yang membedakan zat-zat sasaran. Sesudah menemukan cara memisahkannya, periksa apakah zat tetap utuh selama pemisahan dan apakah detektor dapat melihatnya pada kadar yang dituju.

**Perkiraan.** Gula dan ion anorganik sama-sama mudah larut dalam air, tetapi hanya kelompok kedua yang sudah bermuatan pada kondisi biasa. Karena itu, pilihan kolom untuk keduanya belum tentu sama.

**Penyelesaian.** (a) Untuk organoklorin yang cukup atsiri dan tahan panas, pertimbangkan **KG dengan detektor tangkap elektron** setelah pembersihan ekstrak. Respons yang kuat terhadap senyawa berhalogen membantu menemukan residu kecil. Untuk memastikan identitasnya, periksa pula kemungkinan gangguan dari senyawa berhalogen lain.

(b) Untuk ketiga gula, **HILIC dengan detektor indeks bias** dapat dicoba pada komposisi pelarut tetap. Uji dengan campuran baku apakah glukosa dan fruktosa yang berisomer benar-benar terpisah. Keduanya sukar diamati dengan detektor UV biasa.

(c) **Pertukaran anion** membedakan klorida, nitrat, dan sulfat menurut afinitasnya terhadap penukar. Konduktivitas dapat dipakai untuk mengikuti keluarnya ion, misalnya setelah konduktivitas latar eluen ditekan.

(d) Untuk polistirena, gunakan **eksklusi ukuran** dalam pelarut yang melarutkan polimer. Rantai dengan ukuran hidrodinamik lebih besar dapat memasuki lebih sedikit pori dan keluar lebih dahulu. Hubungkan volume elusi dengan massa molar melalui kalibrasi dengan baku polistirena.

(e) Untuk ibuprofen, uji **kolom kiral** dengan campuran kedua enansiomer. Gunakan baku enansiomer yang diketahui untuk menetapkan urutan puncak.

**Memahami hasil.** Perhatikan perbedaan tugas pada (d) dan (e). Pada (d) kita justru memanfaatkan perbedaan ukuran. Pada (e) kedua molekul memiliki massa dan ukuran yang sama dalam lingkungan akiral, sehingga keduanya dapat memasuki pori yang sama. Karena itu, mengganti ukuran pori tidak akan membantu. Yang diperlukan adalah lingkungan kiral, tempat kedua molekul berinteraksi dengan kekuatan yang berbeda.
:::

::: {.kuis}
**Kuis cepat 18.2**

(a) Mekanisme apa yang bekerja ketika protein dipisahkan menurut ukuran pada kolom gel? (b) Pada fase terbalik, apa yang terjadi pada waktu retensi bila persen metanol dinaikkan?
:::

## 18.3 Retensi: faktor retensi dan selektivitas

Dalam Contoh 18.1, zat pertama memerlukan 5,40 menit untuk mencapai detektor. Waktu sejak penyuntikan sampai maksimum puncak ini disebut **waktu retensi** *t*R. Dari waktu itu, 1,20 menit dihabiskan sekadar untuk melintasi kolom, sama seperti penanda yang tidak tertahan. Jika waktu penanda kita kurangkan, tersisa **waktu retensi terkoreksi** *t*′R = *t*R − *t*M. Kedua waktu diukur dengan titik awal yang sama. Dalam pembahasan sifat kolom, kita anggap waktu tempuh di luar kolom sudah dikoreksi atau dapat diabaikan.

Waktu tambahan 4,20 menit akan terasa sangat panjang pada kolom yang dapat dilintasi dalam satu menit, tetapi terasa singkat pada kolom yang memerlukan dua puluh menit. Agar dapat dibandingkan, waktu tambahan itu kita nyatakan sebagai kelipatan waktu lintas penanda. Hasilnya tidak lain adalah *k*, yang kini dapat dihitung dari dua waktu yang langsung terbaca pada kromatogram.

$$k = \frac{t_\text{R} - t_\text{M}}{t_\text{M}} \qquad \text{(18.2)}$$

Bila laju alir digandakan dan kesetimbangan tetap tercapai, kedua waktu menjadi separuhnya sehingga *k* tetap. Penjelasannya dapat kita lihat dengan menghitung banyaknya zat di dalam pita. Pada kesetimbangan linear, perbandingan waktu rata-rata dalam dua fase sama dengan perbandingan jumlah zat di dalam keduanya. Misalkan *K* menyatakan konsentrasi di fase diam dibagi konsentrasi di fase gerak. Karena jumlah mol sama dengan konsentrasi dikalikan volume, kita memperoleh

$$k = \frac{\text{mol di fase diam}}{\text{mol di fase gerak}} = K\,\frac{V_\text{S}}{V_\text{M}}$$

Di sini *V*S menyatakan volume fase diam dan *V*M volume fase gerak yang tersedia. Hubungan ini paling mudah dibayangkan untuk partisi antara dua cairan. Pada lapisan terikat, batas fase diam tidak selalu mudah ditetapkan. Kita tetap dapat mengukur *k* meskipun belum dapat memberikan nilai *K* yang unik.

Nilai *k* yang besar belum menjamin pemisahan. Dua zat dengan *k* masing-masing 5,00 sama-sama lama tertahan, tetapi pusat pitanya tetap berimpit. Jadi, selain besarnya retensi, kita perlu ukuran untuk perbedaan retensi.

Kita urutkan dua zat yang tertahan sehingga *k*₂ ≥ *k*₁ > 0 dan kita sebut nisbah keduanya **faktor selektivitas** α. Bila keduanya mengalami perbandingan volume fase yang sama, faktor volume saling menghapus.

$$\alpha = \frac{k_2}{k_1} = \frac{K_2}{K_1} \qquad \text{(18.3)}$$

Nilai α = 1 berarti tidak ada selisih retensi. Untuk memperbesar selisih itu kita dapat mengubah pelarut, fase diam, suhu atau pH agar pengaruhnya berbeda bagi kedua zat. Memperpanjang kolom yang sama pada kondisi tetap tidak mengubah α. Meski demikian, kolom yang lebih panjang dapat memperjelas pemisahan dua puncak yang pusatnya memang sudah berbeda, seperti akan kita hitung di subbab 18.6.

Dalam elusi **isokratik**, komposisi fase gerak dipertahankan sepanjang analisis. Sebagai langkah awal pengembangan metode isokratik, kita sering mencoba *k* sekitar 2–10. Di dekat nol, puncak mudah bercampur dengan komponen tak tertahan. Terlalu jauh di atas rentang itu, tambahan waktu tunggu sering tidak sebanding dengan perbaikan pemisahan. Kita akan menghitung pertukaran ini di subbab 18.6.

::: {.contoh}
**Contoh 18.5 · Faktor retensi dan selektivitas**

Pada suatu kolom KCKT, *t*M = 1,20 menit; dua zat keluar pada 5,40 dan 6,00 menit. Hitung *k* masing-masing, α, dan koefisien distribusi *K* bila *V*M/*V*S = 8.

**Rencana.** Kurangi kedua waktu dengan waktu penanda sebelum mengambil perbandingan. Untuk mendapatkan *K*, perhatikan bahwa yang diberikan dalam soal adalah volume fase gerak dibagi volume fase diam.

**Perkiraan.** Zat pertama keluar setelah 5,40 menit, sedangkan fase gerak hanya memerlukan 1,20 menit untuk melewati kolom. Selisih 4,20 menit itu setara dengan 3,5 kali waktu tempuh fase gerak, sehingga *k*₁ sekitar 3,5. Untuk zat kedua kita memperoleh *k*₂ sekitar 4, jadi rasio keduanya sedikit di atas 1,1.

**Penyelesaian.** Untuk zat pertama, *k*₁ = (5,40 − 1,20)/1,20 = **3,50**. Untuk zat kedua, *k*₂ = (6,00 − 1,20)/1,20 = **4,00**. Jadi α = 4,00/3,50 = **1,143**. Membagi waktu retensi begitu saja, 6,00/5,40 = 1,111, memberi nilai yang terlalu kecil karena kedua waktu masih memuat waktu mati yang sama.

Dari hubungan jumlah mol tadi, *K* = *k* × (*V*M/*V*S). Kita memperoleh *K*₁ = 3,50 × 8 = **28** dan *K*₂ = 4,00 × 8 = **32**. Sebagai cek, 32/28 juga memberi 1,143.

**Memahami hasil.** Bayangkan kedua fase itu berupa cairan yang dapat kita pisahkan di corong pisah dengan volume sama. Dalam satu ekstraksi, fraksi yang berpindah ke cairan pengekstrak masing-masing 28/29 = 96,6 % dan 32/33 = 97,0 %. Kita akan memperoleh hampir seluruh kedua zat sekaligus, jadi corong pisah praktis tidak memisahkannya. Di kolom, perbedaan kecenderungan yang kecil itu bekerja berulang kali sampai pusat kedua pita berselisih 0,60 menit. Untuk mengetahui apakah selisih itu sudah cukup, kita masih perlu mengukur lebar kedua pita.
:::

Sebelum mengukur lebar pita, ada satu keadaan yang perlu kita jaga agar pusat pita tidak bergeser selama percobaan. Karena distribusi merupakan proses kesetimbangan, perubahan suhu dapat mengubah *K*. Untuk model partisi dengan keadaan standar yang sesuai, kita gunakan Δ*G*° = −*RT* ln *K* dan Δ*G*° = Δ*H*° − *T*Δ*S*°. Dengan memasukkan ln *K* ke dalam ln *k* = ln *K* + ln(*V*S/*V*M), kita memperoleh bentuk van ’t Hoff untuk retensi.

$$\ln k = -\frac{\Delta H^\circ}{RT} + \frac{\Delta S^\circ}{R} + \ln\frac{V_\text{S}}{V_\text{M}} \qquad \text{(18.4)}$$

Δ*H*° dan Δ*S*° merujuk pada perpindahan dari fase gerak ke fase diam. Gunakan suhu mutlak *T* dalam kelvin dan *R* = 8,314 J mol⁻¹ K⁻¹ bila entalpi dinyatakan dalam J/mol. Jika komposisi, bentuk kimia analit, perbandingan volume fase, entalpi dan entropi praktis tetap dalam selang yang dipakai, grafik ln *k* terhadap 1/*T* berupa garis dengan kemiringan −Δ*H*°/*R*. Bila proses lain ikut berubah, yang diperoleh dari kemiringan itu adalah entalpi semu.

::: {.contoh}
**Contoh 18.6 · Retensi dan suhu kolom**

Suatu zat memiliki *k* = 6,0 pada 30 °C dan *k* = 3,8 pada 50 °C di kolom KCKT fase terbalik. Hitung Δ*H*° perpindahannya dan perkirakan *k* pada 40 °C.

**Rencana.** Kurangkan persamaan (18.4) pada kedua suhu agar suku entropi dan perbandingan volume saling menghapus. Hitung kemiringan ln(*k*₂/*k*₁)/(1/*T*₂ − 1/*T*₁), lalu gunakan kemiringan yang sama untuk menghitung perubahan dari 30 ke 40 °C.

**Perkiraan.** Karena *k* turun saat suhu naik, perpindahan ke fase diam tampaknya eksotermik. Pada 40 °C, 1/*T* hampir di tengah kedua nilai 1/*T* ujung, sehingga *k* seharusnya dekat rata-rata geometrik √(6,0 × 3,8) ≈ 4,8.

**Penyelesaian.** Selisih koordinat mendatarnya 1/323,15 − 1/303,15 = −2,04 × 10⁻⁴ K⁻¹. Selisih koordinat tegaknya ln(3,8/6,0) = −0,457. Kedua selisih negatif, jadi kemiringan garis positif, sekitar 2240 K. Mengalikannya dengan −*R* memberi Δ*H*° ≈ **−18,6 kJ/mol**.

Dari 30 ke 40 °C perubahan ln *k* adalah 2240 × (1/313,15 − 1/303,15) ≈ −0,236. Dengan demikian *k* = 6,0 × exp(−0,236) ≈ **4,7**.

**Memahami hasil.** Nilai 4,7 berada di antara kedua pengukuran dan sesuai dengan perkiraan awal. Menurut model ini, kenaikan dari 30 ke 35 °C saja sudah menurunkan *k* sekitar 11 %. Itulah sebabnya suhu kolom perlu diatur meskipun kita bekerja dekat suhu kamar. Perlu diingat, melalui dua titik kita selalu dapat menarik garis lurus. Untuk menguji apakah hubungannya memang lurus, ukur *k* pada 40 °C, lalu bandingkan hasilnya dengan 4,7.
:::

::: {.kuis}
**Kuis cepat 18.3**

(a) Bila laju alir dinaikkan dua kali, apa yang terjadi pada *t*M, *t*R, dan *k*? (b) Zat dengan *k* = 0,2 keluar dekat sekali dengan *t*M. Bagaimana kamu menaikkan *k*-nya pada KCKT fase terbalik?
:::

## 18.4 Teori pelat

Seandainya semua molekul suatu zat tiba tepat bersamaan, selisih 0,60 menit pada Contoh 18.5 tentu mudah kita lihat. Kenyataannya, meski berangkat bersama, sebagian molekul lebih sering tertahan atau menempuh lintasan lebih panjang. Detektor mulai memberi respons ketika rombongan pertama tiba dan masih memberi respons sesudah sebagian besar molekul lewat.

Untuk menggambarkan sebaran waktu kedatangan itu, kita mulai dengan puncak berbentuk lonceng simetris, yaitu puncak Gauss. Pusatnya berada di *t*R dan simpangan baku waktunya kita tulis σ. Puncak dengan σ = 0,10 menit terasa lebar bila analit keluar dalam satu menit, tetapi relatif sempit bila analit keluar dalam sepuluh menit. Jadi yang kita perlukan adalah lebar relatif σ/*t*R.

Bayangkan kolom terdiri atas *N* tahap setara yang saling bebas seperti pelat teoretis di Bab 15. Dalam model sederhana dengan rata-rata waktu per tahap τ dan varians per tahap τ², waktu rata-rata total *N*τ, sedangkan simpangan bakunya √*N* × τ. Dengan membagi keduanya kita memperoleh σ/*t*R = 1/√*N*. Hubungan inilah yang kita gunakan untuk menyatakan efisiensi sebagai **jumlah pelat teoretis** *N* = (*t*R/σ)². Pelat ini hanya ukuran ketajaman pita. Di dalam kolom tidak ada sekat fisik yang dapat dihitung.

Untuk membaca σ dari Gambar 18.2, perhatikan dua garis singgung di titik belok puncak. Keduanya memotong garis dasar pada *t*R − 2σ dan *t*R + 2σ. Jarak antara titik potong itu memberi **lebar alas** *W* = 4σ. Kita memakai garis singgung karena ekor puncak Gauss hanya mendekati garis dasar dan tidak pernah benar-benar menyentuhnya. Jika lebar ditaksir dari tempat ekor tampak habis, dua orang dapat memperoleh angka yang berbeda.

Cara kedua adalah menarik garis mendatar pada separuh tinggi di atas garis dasar. Pada jarak waktu Δ*t* dari pusat, tinggi relatif puncak Gauss adalah exp[−(Δ*t*)²/(2σ²)]. Jika tinggi relatifnya ½, jarak ke masing-masing sisi adalah σ√(2 ln 2). Jadi **lebar pada setengah tinggi** *W*½ = 2σ√(2 ln 2) ≈ 2,355σ. Masukkan kedua cara menyatakan σ itu ke dalam rumus *N* dengan semua waktu dalam satuan yang sama.

![Gambar 18.2 Penanda lewat pada 1,20 menit. Puncak analit berpusat pada 6,00 menit dengan simpangan baku 1,00 menit agar kedua garis singgung terlihat jelas. Lebar alasnya 4,00 menit dan lebar pada setengah tinggi 2,355 menit. Puncak ilustratif ini sengaja lebih lebar daripada puncak pada Contoh 18.7.](fig/gauss.png)

$$N = 16\left(\frac{t_\text{R}}{W}\right)^2 \qquad \text{(18.5)}$$

$$N = 5{,}54\left(\frac{t_\text{R}}{W_{1/2}}\right)^2 \qquad \text{(18.6)}$$

Angka 16 berasal dari 4², sedangkan 5,54 adalah koefisien praktis yang lazim dipakai untuk 8 ln 2 ≈ 5,545. Kita akan memakai 5,54 secara konsisten. Perhatikan bahwa *W*½ diukur dari sisi kiri sampai sisi kanan, sehingga nilainya sekitar 0,589*W*, bukan separuh *W*.

Kolom yang lebih panjang memberi lebih banyak pelat walaupun mutu pengemasannya sama. Agar mutu dua kolom dapat dibandingkan secara adil, kita hitung panjang yang diperlukan untuk satu pelat. Besaran ini disebut **tinggi pelat** *H*.

$$H = \frac{L}{N} \qquad \text{(18.7)}$$

Pada panjang yang sama, makin kecil *H*, makin besar *N*. Sebagai gambaran, kolom cair 150 mm dengan *H* = 10 µm dan kolom gas 30 m dengan *H* = 0,50 mm masing-masing memberi 15 000 dan 60 000 pelat. Kolom gas itu memberi lebih banyak pelat secara keseluruhan meskipun tiap pelatnya memerlukan lintasan lebih panjang.

::: {.contoh}
**Contoh 18.7 · Jumlah pelat sebuah kolom KCKT**

Pada kolom sepanjang 15 cm, puncak zat 2 dari Contoh 18.5 (*t*R = 6,00 menit) mempunyai lebar setengah tinggi 0,120 menit. Hitung *N*, *H*, dan lebar alas puncak.

**Rencana.** Pilih persamaan sesuai tinggi pengukuran. Setelah mendapatkan *N*, gunakan panjang kolom untuk mencari *H* dan kembali ke simpangan baku untuk memperkirakan lebar alas.

**Perkiraan.** Waktu retensi sekitar 50 kali lebar puncak pada setengah tinggi. Karena rasio itu dikuadratkan, jumlah pelat diperkirakan sekitar 5,5 × 50² atau 14 000. Jika panjang kolom 150 mm dibagi dengan jumlah pelat itu, tinggi setiap pelat hanya sekitar 0,011 mm.

**Penyelesaian.** Dengan persamaan (18.6): *N* = 5,54 × (6,00/0,120)² = 5,54 × 2500 = **13 850**. Dengan persamaan (18.7): *H* = 150 mm/13 850 = 0,0108 mm = **10,8 µm**. Lebar alas: σ = *t*R/√*N* = 6,00/117,7 = 0,0510 menit, sehingga *W* = 4σ = **0,204 menit**.

**Memahami hasil.** Sebagai cek, 0,120/0,204 = 0,588, sesuai dengan bentuk Gauss. Sekarang kita dapat menjawab pertanyaan yang tersisa dari Contoh 18.5. Selisih waktu kedua puncak, 0,60 menit, hampir tiga kali lebar alas puncak kedua, jadi keduanya terpisah dengan baik asalkan puncak pertama juga cukup sempit dan tidak berekor panjang.
:::

Ekor panjang mudah luput ketika kita hanya mengukur lebar pada separuh tinggi. Misalnya, pada kolom C18, sebagian molekul basa terprotonasi dapat tertahan lebih lama oleh gugus silanol bermuatan negatif yang masih dapat dijangkau pada silika. Sementara sebagian besar molekul sudah lewat, sisanya terus memberi sinyal kecil di sisi belakang puncak. Rongga pada sambungan atau beban sampel yang terlalu besar juga dapat mengubah bentuk puncak. Untuk menelusuri penyebabnya kita perlu percobaan pembanding.

Tarik garis vertikal melalui maksimum, lalu ukur jarak mendatar dari garis itu ke sisi depan (*a*) dan belakang (*b*) pada 10 % tinggi. **Faktor asimetri** *A*s = *b*/*a* bernilai satu untuk puncak simetris dan melebihi satu bila sisi belakang lebih panjang. Ukuran lain yang sering dijumpai pada metode farmakope adalah faktor ekor pada 5 % tinggi, yaitu lebar penuh pada 5 % dibagi dua kali jarak ke sisi depan pada tinggi yang sama. Data pada 10 % tidak cukup untuk menghitung ukuran pada 5 %.

Untuk menaksir efisiensi dari puncak yang berekor, Foley dan Dorsey mengusulkan hubungan empiris berikut.

$$N \approx \frac{41{,}7\,(t_\text{R}/W_{0,1})^2}{A_\text{s} + 1{,}25}$$

Di sini *W*₀,₁ = *a* + *b*. Karena lebar dan asimetrinya diukur pada 10 % tinggi, ekor puncak kini ikut diperhitungkan dan nilai *N* yang diperoleh lebih rendah. Untuk menguji kesesuaian sistem, kita tetap mengikuti definisi yang ditetapkan dalam metode.

::: {.contoh}
**Contoh 18.8 · Uji kesesuaian sistem**

Sebelum analisis rutin sebuah obat, laboratorium menyuntikkan larutan baku. Puncak keluar pada 7,50 menit dengan lebar setengah tinggi 0,165 menit. Pada 10 % tinggi, setengah lebar depan *a* = 0,115 menit dan setengah lebar belakang *b* = 0,184 menit. Syarat metode: *N* ≥ 2000 dan faktor asimetri ≤ 2,0. Apakah sistem layak dipakai? Berapa *N* bila ekornya diperhitungkan? Metode ini menetapkan persamaan (18.6) dan *A*s pada 10 % tinggi.

**Rencana.** Periksa dua syarat metode secara terpisah. Kemudian hitung *N* menurut Foley–Dorsey sebagai pembanding agar pengaruh ekor terlihat.

**Perkiraan.** Waktu retensi 7,50 menit sekitar 45 kali lebar puncak pada setengah tinggi. Jadi, jumlah pelat diperkirakan 5,5 × 45² atau sekitar 11 000. Bagian belakang puncak lebih lebar daripada bagian depannya, sehingga kita juga mengharapkan faktor asimetri di atas satu, sekitar 0,184/0,115 atau 1,6.

**Penyelesaian.** Dari separuh tinggi, *N* = 5,54 × (7,50/0,165)² ≈ **11 400**. Pada 10 % tinggi, *A*s = 0,184/0,115 = **1,60**. Dengan demikian kedua syarat yang diberikan terpenuhi.

Untuk perhitungan pembanding, *W*₀,₁ = 0,115 + 0,184 = 0,299 menit. Kita memperoleh *N* ≈ 41,7 × (7,50/0,299)²/(1,60 + 1,25) ≈ **9200**.

**Memahami hasil.** Selisih sekitar seperlima dari taksiran pertama cukup besar untuk diperhatikan. Ekor terutama melebarkan puncak di dekat alas, sedangkan lebar pada separuh tinggi hanya sedikit berubah. Itulah sebabnya persamaan (18.6) cenderung menilai puncak yang berekor terlalu baik. Ketika membandingkan kinerja kolom dari hari ke hari, gunakan cara ukur yang sama. Jika bentuk puncaknya berubah, periksa kromatogramnya kembali sekalipun nilai *N* masih memenuhi syarat.
:::

::: {.kuis}
**Kuis cepat 18.4**

(a) Untuk *t*R = 10,0 menit dan *N* = 13 850, berapa lebar alas puncak Gauss? (b) Mengapa pada elusi isokratik puncak yang keluar belakangan lebih lebar dalam satuan waktu jika *N* kedua puncak sama?
:::
