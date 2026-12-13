# Bab 18 Dasar Kromatografi

Di rak toko obat tradisional ada sebungkus jamu "pegal linu" yang konon bekerja ajaib: nyeri sendi hilang dalam satu jam, tidak seperti jamu lain yang perlu diminum berhari-hari. Petugas pengawas obat dan makanan curiga. Jamu yang bekerja secepat itu sering ternyata dicampuri **bahan kimia obat**, misalnya antiradang golongan steroid atau pereda nyeri, yang dapat merusak lambung, ginjal, dan hormon bila diminum terus-menerus tanpa diketahui. Masalahnya, serbuk jamu berisi ratusan senyawa dari tumbuhan: alkaloid, flavonoid, tanin, minyak atsiri, gula. Obat yang disembunyikan mungkin hanya beberapa miligram per bungkus.

Pemeriksaan pertama di laboratorium ternyata tidak memerlukan alat mahal. Sedikit serbuk diekstraksi dengan metanol, setetes ekstrak ditotolkan di ujung pelat kaca berlapis silika, di sebelahnya ditotolkan larutan baku obat yang dicurigai, dan pelat dicelupkan ke campuran pelarut di dasar bejana tertutup. Dua puluh menit kemudian, di bawah lampu ultraviolet, sebuah bercak dari ekstrak jamu berhenti tepat sejajar dengan bercak baku obat. Bagaimana satu lembar pelat dan sedikit pelarut dapat memisahkan satu senyawa dari ratusan senyawa lain, padahal ekstraksi di Bab 16 memerlukan perhitungan dan pengulangan yang cermat untuk memisahkan dua zat saja? Dan apakah bercak yang sejajar cukup untuk membuktikan bahwa obat itu ada? Kita akan menjawab keduanya di akhir bab.

Bab ini menutup bagian pemisahan buku ini dan sekaligus seluruh buku. Di Bab 14 kita belajar bahwa satu tahap pemisahan jarang cukup; di Bab 15–17 kita melihat bagaimana banyak tahap kecil (pelat kolom distilasi, tabung Craig, lapisan resin) dapat memisahkan zat yang hampir kembar. Kromatografi adalah bentuk paling sempurna dari gagasan itu. Kita mulai dari sejarahnya (subbab 18.1) dan cara menggolongkannya (subbab 18.2), lalu membangun teorinya: retensi dan selektivitas (subbab 18.3), teori pelat (subbab 18.4), pelebaran pita dan persamaan van Deemter (subbab 18.5), serta resolusi (subbab 18.6). Paruh kedua bab memperkenalkan tekniknya: kromatografi kertas dan lapis tipis (subbab 18.7), kromatografi kolom dan kilat (subbab 18.8), kromatografi gas (subbab 18.9), kromatografi cair kinerja tinggi (subbab 18.10), dan elektroforesis (subbab 18.11), sebelum kita belajar membaca kromatogram secara kualitatif dan kuantitatif (subbab 18.12).

Satu peringatan sejak awal. Kromatografi adalah alat **pemisahan**, bukan alat **identifikasi**. Waktu retensi atau nilai *R*f yang sama dengan baku hanya berarti "tidak dapat dibedakan dengan sistem ini". Dua zat yang berbeda dapat keluar bersamaan; identifikasi yang meyakinkan selalu memerlukan bukti kedua yang tidak bergantung pada yang pertama.

::: {.kuis}
**Pertanyaan pembuka**

1. Mengapa pigmen daun yang dituangkan ke kolom kapur terpisah menjadi pita-pita berwarna?
2. Apa yang membuat satu zat keluar dari kolom lebih lambat daripada zat lain?
3. Mengapa pita makin lebar ketika makin lama berada di kolom?
4. Bila dua puncak bertumpang tindih, apakah lebih baik memakai kolom yang lebih panjang atau mengganti pelarut?
5. Mengapa kromatografi gas tidak dapat dipakai untuk gula atau protein?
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
8. mengidentifikasi zat dengan waktu retensi atau indeks retensi dan menentukan kadar dengan baku eksternal atau baku internal.
:::

::: {.mat}
**Prasyarat**

Koefisien distribusi dan perbandingan distribusi (subbab 16.1 dan 16.2); distribusi lawan arus Craig (subbab 16.7); pelat teoretis pada distilasi (subbab 15.5); pertukaran ion dan eksklusi ukuran (subbab 17.2 dan 17.5); kalibrasi dan baku internal (Bab 3 dan 4); sebaran normal (Bab 3).
:::

::: {.strategi}
**Jalur baca · 18.3, 18.5, 18.6**

Kromatografi memisahkan zat karena setiap zat menghabiskan waktu yang berbeda di fase diam, dan mutu pemisahan bergantung pada dua hal yang berbeda: seberapa jauh pusat puncak berjauhan dan seberapa lebar setiap puncak. Subbab 18.3 membahas yang pertama melalui faktor retensi dan selektivitas, subbab 18.5 membahas yang kedua melalui persamaan van Deemter, dan subbab 18.6 menggabungkan keduanya menjadi resolusi. Amati posisi pusat puncak dan lebar puncak secara terpisah setiap kali membaca kromatogram.

**Cek setelah contoh.** Bandingkan dua kromatogram dengan jarak pusat puncak yang sama: bila pitanya lebih lebar, pemisahan memburuk, dan tanyakan apakah perubahan itu berasal dari retensi, selektivitas, atau efisiensi kolom.
:::

## 18.1 Dari pita warna Tswett ke kromatografi modern

Pada awal abad ke-20, ahli botani Rusia Mikhail Tswett ingin mengetahui berapa macam pigmen yang ada di daun hijau. Ekstraksi biasa memberinya campuran yang hijau kecokelatan. Ia lalu mengisi tabung kaca dengan serbuk kalsium karbonat, menuangkan ekstrak daun dalam petroleum eter di puncaknya, dan terus mengalirkan pelarut. Campuran itu terurai menjadi pita-pita berwarna yang bergerak turun dengan kecepatan berbeda: kuning, hijau kekuningan, hijau kebiruan. Tswett menamai cara ini **kromatografi**, "menulis dengan warna".

::: {.ilmuwan}
**Jejak ilmuwan · Mikhail Tswett dan pita-pita pigmen daun**

Mikhail Semenovich Tswett (1872–1919) lahir di Italia dari ayah Rusia dan ibu Italia, belajar botani di Jenewa, lalu bekerja di Rusia, termasuk bertahun-tahun di Warsawa. Pertanyaannya adalah pertanyaan ahli fisiologi tumbuhan: apakah klorofil satu zat atau beberapa, dan pigmen apa saja yang menyertainya? Ia mencoba lebih dari seratus serbuk penjerap sebelum memilih kalsium karbonat, inulin, dan gula halus, yang cukup lembut untuk tidak merusak pigmen yang peka.

Ia memaparkan gagasannya pertama kali pada tahun 1903, dan pada tahun 1906 menerbitkan dua makalah di jurnal perhimpunan botani Jerman (*Berichte der Deutschen Botanischen Gesellschaft*) yang memuat kata "kromatografi". Ia menunjukkan bahwa ada setidaknya dua klorofil (kini klorofil *a* dan *b*) dan beberapa karotenoid, hasil yang bertentangan dengan pandangan beberapa kimiawan terkemuka saat itu.

Metodenya hampir dilupakan selama dua puluh lima tahun. Baru sekitar 1930–1931, Edgar Lederer di laboratorium Richard Kuhn di Heidelberg memakai kolom penjerap untuk memisahkan karotenoid, dan kromatografi dengan cepat menjadi alat kimia organik. Sepuluh tahun kemudian Martin dan Synge memperkenalkan kromatografi partisi (subbab 14.1), dan pada 1950-an lahir kromatografi gas.

*Pelajaran untuk kita:* Tswett tidak berhenti pada "ekstraknya berwarna hijau". Ia menolak menganggap campuran sebagai zat tunggal sampai ia memisahkannya dengan cara yang tidak merusak. Kebiasaan bertanya "ini benar-benar satu zat, atau beberapa yang belum terpisah?" adalah kebiasaan dasar setiap analis, dan pertanyaan itu pula yang kita bawa ke setiap kromatogram.
:::

Semua kromatografi modern memiliki unsur yang sama dengan kolom kapur Tswett: **fase diam** (padatan atau cairan yang terikat pada padatan) dan **fase gerak** (gas atau cairan) yang mengalir melewatinya. Setiap molekul analit berganti-ganti antara kedua fase ribuan kali. Ketika berada di fase gerak, ia bergerak maju; ketika berada di fase diam, ia diam. Zat yang lebih menyukai fase diam menghabiskan lebih banyak waktu diam, dan tertinggal. Inilah tabung-tabung Craig (subbab 16.7) yang menjadi kontinu: alih-alih 30 atau 300 pemindahan, kolom kromatografi menyediakan ribuan sampai ratusan ribu tahap kesetimbangan.

![Gambar 18.1 Ilustrasi pemisahan pigmen daun. Kolom yang sama digambarkan pada tiga waktu. Urutan dan lebar pita bergantung pada fase diam dan pelarut. Skema ini tidak merekonstruksi data eksperimen asli Tswett.](fig/pita.png)

::: {.contoh}
**Contoh 18.1 · Waktu tinggal di fase gerak**

Suatu zat keluar dari kolom setelah 5,40 menit, sedangkan zat yang sama sekali tidak tertahan keluar setelah 1,20 menit. Berapa bagian waktu zat itu berada di fase gerak, dan berapa di fase diam?

**Perkiraan.** Zat itu butuh 4,5 kali lebih lama daripada fase gerak, jadi hanya sekitar seperlima waktunya bergerak.

**Penyelesaian.** Setiap molekul bergerak dengan kecepatan fase gerak hanya ketika berada di fase gerak, sehingga fraksi waktu di fase gerak = 1,20/5,40 = **0,222** (22,2 %); fraksi waktu di fase diam = **0,778** (77,8 %).

**Memahami hasil.** Semua molekul zat ini menempuh panjang kolom yang sama dan bergerak dengan kecepatan fase gerak ketika bergerak. Perbedaan antar-zat hanya terletak pada berapa lama mereka diam. Perbandingan waktu diam terhadap waktu bergerak, 0,778/0,222 = 3,50, adalah besaran terpenting dalam kromatografi, dan di subbab 18.3 kita menamainya faktor retensi.
:::

Gagasan Contoh 18.1 dapat ditulis sebagai satu hubungan yang menjadi dasar seluruh bab ini. Bila fase gerak bergerak dengan kecepatan linear rata-rata *u*, dan zat menghabiskan fraksi 1/(1 + *k*) waktunya di fase gerak, maka pusat pita zat itu bergerak dengan kecepatan:

$$v_\text{zona} = \frac{u}{1 + k} \qquad \text{(18.1)}$$

Zat dengan *k* = 0,5 bergerak dengan dua pertiga kecepatan fase gerak, zat dengan *k* = 2 dengan sepertiganya, dan zat dengan *k* = 5 dengan seperenamnya. Kromatografi adalah perlombaan lari dengan aturan yang aneh: semua pelari berlari sama cepat, tetapi masing-masing harus sering berhenti, dan pemenangnya adalah yang paling jarang berhenti.

Kecepatan *u* sendiri ditentukan oleh alat. Fase gerak hanya mengalir di ruang kosong di antara dan di dalam butiran, sehingga volume fase gerak di kolom, *V*M, adalah volume tabung kosong dikalikan **porositas total** ε (untuk kolom KCKT terkemas sekitar 0,6–0,7).

::: {.contoh}
**Contoh 18.2 · Waktu mati dari ukuran kolom**

Kolom KCKT berukuran 150 mm × 4,6 mm (diameter dalam) dengan porositas total 0,65 dialiri fase gerak 1,0 mL/menit. Perkirakan *V*M, *t*M, dan kecepatan linear *u*. Pada kecepatan berapa pusat pita zat dengan *k* = 3,5 bergerak?

**Perkiraan.** Volume tabung π × 0,23² × 15 ≈ 2,5 mL; dua pertiganya ≈ 1,6 mL; pada 1 mL/menit, *t*M ≈ 1,6 menit.

**Penyelesaian.** *V*M = π × (0,23 cm)² × 15,0 cm × 0,65 = **1,62 mL**; *t*M = 1,62 mL ÷ 1,0 mL/menit = **1,62 menit**. *u* = 150 mm/(1,62 × 60 s) = **1,54 mm/s**. Dengan persamaan (18.1), pita zat dengan *k* = 3,5 bergerak dengan 1,54/4,5 = **0,34 mm/s**.

**Memahami hasil.** Perhitungan sederhana ini memberi dua kegunaan praktis. Pertama, *t*M dapat diperiksa tanpa menyuntikkan apa pun: bila gangguan garis dasar pertama muncul jauh dari 1,6 menit, mungkin ada kebocoran atau laju alir pompa salah. Kedua, kecepatan linear inilah yang dipakai dalam persamaan van Deemter (subbab 18.5), bukan laju alir volume. Kolom berdiameter 2,1 mm dengan laju alir yang sama akan memberi *u* hampir lima kali lebih besar, karena luas penampangnya (4,6/2,1)² = 4,8 kali lebih kecil; untuk memperoleh *u* yang sama, laju alirnya harus diturunkan menjadi sekitar 0,2 mL/menit.
:::

::: {.kuis}
**Kuis cepat 18.1**

(a) Pada kolom Tswett, karoten bergerak paling cepat. Apa artinya tentang interaksinya dengan kalsium karbonat dibandingkan klorofil? (b) Mengapa Tswett memilih penjerap yang lembut seperti kalsium karbonat, bukan alumina yang lebih kuat?
:::

## 18.2 Menggolongkan kromatografi

Kromatografi dapat digolongkan menurut tiga hal.

**Menurut fase gerak:** kromatografi gas (KG; fase gerak gas pembawa seperti He, N₂, atau H₂), kromatografi cair (KC; fase gerak cairan), dan kromatografi fluida superkritis (fase gerak CO₂ superkritis, subbab 16.10).

**Menurut bentuk fase diam:** kromatografi **kolom** (fase diam dikemas dalam tabung atau dilapiskan pada dinding kapiler) dan kromatografi **planar** (fase diam berupa lapisan tipis di atas pelat, atau kertas).

**Menurut mekanisme penahanan:**

| Mekanisme | Fase diam | Dasar pemisahan | Contoh |
|---|---|---|---|
| Adsorpsi | permukaan padatan polar (silika, alumina) | gugus polar menempel pada permukaan | KLT, kolom kilat, kolom Tswett |
| Partisi | cairan terikat pada padatan atau dinding kolom | kelarutan dalam dua fase (*K*D, Bab 16) | KG kapiler, KCKT fase terbalik C18 |
| Pertukaran ion | resin atau silika bergugus bermuatan | tarikan listrik (Bab 17) | kromatografi ion, pemisahan asam amino |
| Eksklusi ukuran | butiran berpori | ukuran molekul (subbab 17.5) | penentuan massa molar polimer, desalinasi protein |
| Afinitas | ligan khusus yang terikat | pengenalan biologis (antibodi–antigen, enzim–substrat) | pemurnian protein |

Dua istilah yang sering membingungkan: pada kromatografi **fase normal**, fase diam lebih polar daripada fase gerak (silika dengan heksana–etil asetat), sehingga zat nonpolar keluar lebih dulu. Pada kromatografi **fase terbalik**, fase diam nonpolar (C18) dan fase gerak polar (air–metanol atau air–asetonitril), sehingga zat polar keluar lebih dulu. Nama "terbalik" hanya karena fase normal lebih dulu ditemukan; kini lebih dari separuh pemisahan KCKT memakai fase terbalik.

::: {.contoh}
**Contoh 18.3 · Urutan keluar pada dua sistem**

Campuran naftalena (nonpolar), fenol (dapat berikatan hidrogen), dan asam benzoat (lebih polar lagi) dipisahkan dengan (a) KLT silika dengan heksana–etil asetat 4 : 1 dan (b) KCKT fase terbalik C18 dengan metanol–air 60 : 40 yang diasamkan. Perkirakan urutan keluarnya pada masing-masing sistem.

**Perkiraan.** Fase normal dan fase terbalik seharusnya memberi urutan yang berlawanan.

**Penyelesaian.** (a) Silika polar menahan zat polar: naftalena bergerak paling jauh (*R*f terbesar), lalu fenol, lalu asam benzoat (sering tertahan dekat titik awal dan berekor). (b) C18 menahan zat nonpolar: **asam benzoat** keluar lebih dulu, lalu **fenol**, lalu **naftalena**.

**Memahami hasil.** Fase gerak diasamkan pada (b) dengan alasan yang sama seperti pada ekstraksi asam lemah (subbab 16.4): dalam bentuk ion, asam benzoat hampir tidak tertahan C18 dan puncaknya melebar karena bentuk HA dan A⁻ bergerak dengan kecepatan berbeda. Pengaturan pH fase gerak adalah alat terkuat untuk mengubah urutan dan selektivitas pada KCKT fase terbalik.
:::

Lima mekanisme di tabel di atas bukan daftar lengkap. Tiga varian sering dijumpai analis. **Kromatografi interaksi hidrofilik** (HILIC) memakai fase diam polar (silika, amida, atau zwiter-ion) dengan fase gerak yang kaya asetonitril dan sedikit air; air membentuk lapisan di permukaan fase diam, dan zat yang sangat polar (gula, asam amino, metabolit kecil) berpartisi ke lapisan itu. HILIC menahan justru zat yang lewat begitu saja pada C18. **Kromatografi pasangan ion** menambahkan ion amfifilik (misalnya tetrabutilamonium untuk analit anion) ke fase gerak fase terbalik, sehingga ion analit tertahan sebagai pasangan ion netral, gagasan yang sama dengan ekstraksi pasangan ion di subbab 16.6. **Kromatografi kiral** memakai fase diam yang dirinya kiral (turunan selulosa, siklodekstrin, atau protein), sehingga dua enansiomer, yang sifat fisikanya identik dalam lingkungan akiral, membentuk kompleks sementara dengan energi berbeda dan dapat dipisahkan.

::: {.contoh}
**Contoh 18.4 · Memilih jenis kromatografi**

Pilih sistem kromatografi yang masuk akal untuk setiap tugas, dan sebutkan alasannya: (a) residu pestisida organoklorin dalam sayur; (b) glukosa, fruktosa, dan sukrosa dalam minuman; (c) klorida, nitrat, dan sulfat dalam air sumur; (d) sebaran massa molar polistirena; (e) dua enansiomer obat ibuprofen.

**Rencana.** Ajukan tiga pertanyaan secara berurutan: apakah zat itu atsiri dan tahan panas? apakah ia bermuatan? sifat apa yang membedakan zat-zat yang harus dipisahkan (polaritas, muatan, ukuran, kiralitas)?

**Perkiraan.** Pestisida organoklorin cukup atsiri dan tahan panas, jadi kandidat kuat untuk KG, sedangkan gula dan ion anorganik jelas tidak dapat diuapkan sehingga harus dipisahkan dalam fase cair. Polistirena dan ibuprofen tidak dibedakan oleh kepolaran biasa: yang satu berbeda ukuran molekul, yang lain hanya berbeda susunan ruang, jadi keduanya memerlukan fase diam yang khusus.

**Penyelesaian.** (a) Pestisida organoklorin atsiri, tahan panas, dan berhalogen: **KG** dengan detektor penangkap elektron yang sangat peka terhadap halogen (atau KG-SM). (b) Gula tidak atsiri, sangat polar, dan hampir tidak menyerap UV: **KCKT** dengan kolom amina, HILIC, atau pertukaran ligan, dengan detektor indeks bias (atau detektor hamburan cahaya). (c) Anion anorganik bermuatan dan tidak menyerap UV dengan baik: **kromatografi ion** dengan supresor dan detektor konduktivitas (Contoh 17.20). (d) Yang ditanyakan adalah ukuran: **eksklusi ukuran** (subbab 17.5). (e) Enansiomer hanya berbeda dalam lingkungan kiral: **KCKT dengan fase diam kiral**.

**Memahami hasil.** Tidak ada satu teknik yang terbaik; yang ada adalah kecocokan antara sifat zat dan mekanisme pemisahan. Perhatikan bahwa pertanyaan pertama selalu tentang sifat fisika (atsiri, bermuatan), bukan tentang alat yang tersedia di laboratorium. Analis yang memulai dari alat yang kebetulan ada sering menghabiskan minggu untuk memaksakan metode yang tidak cocok.
:::

::: {.kuis}
**Kuis cepat 18.2**

(a) Mekanisme apa yang bekerja ketika protein dipisahkan menurut ukuran pada kolom gel? (b) Pada fase terbalik, apa yang terjadi pada waktu retensi bila persen metanol dinaikkan?
:::

## 18.3 Retensi: faktor retensi dan selektivitas

Zat yang tidak tertahan sama sekali keluar pada **waktu mati** *t*M, yaitu waktu yang diperlukan fase gerak untuk melintasi kolom. Zat yang tertahan keluar pada **waktu retensi** *t*R. Selisihnya, *t*R − *t*M, adalah waktu yang dihabiskan di fase diam, dan disebut waktu retensi terkoreksi *t*′R. Faktor retensi (dulu disebut faktor kapasitas, *k*′) adalah:

$$k = \frac{t_\text{R} - t_\text{M}}{t_\text{M}} \qquad \text{(18.2)}$$

Besaran ini tidak bergantung pada panjang kolom atau laju alir, karena keduanya mengubah *t*R dan *t*M dengan perbandingan yang sama. Maknanya langsung: *k* adalah perbandingan waktu di fase diam terhadap waktu di fase gerak, dan karena itu juga perbandingan jumlah zat di kedua fase pada setiap saat:

$$k = \frac{\text{mol di fase diam}}{\text{mol di fase gerak}} = K\,\frac{V_\text{S}}{V_\text{M}}$$

dengan *K* koefisien distribusi (subbab 16.1) dan *V*S/*V*M perbandingan volume fase. Ini persis "*D**V*org/*V*aq" dari ekstraksi, sekarang di dalam kolom.

Dua zat terpisah hanya bila *k*-nya berbeda. **Faktor selektivitas** α, dengan zat 2 yang lebih tertahan:

$$\alpha = \frac{k_2}{k_1} = \frac{K_2}{K_1} \qquad \text{(18.3)}$$

α ditentukan oleh **kimia** sistem: jenis fase diam, komposisi fase gerak, pH, dan suhu. Bila α = 1, tidak ada kolom yang cukup panjang untuk memisahkan kedua zat. Nilai *k* yang ideal berada di sekitar 2–10: terlalu kecil, zat keluar terlalu dekat dengan *t*M dan tidak sempat terpisah; terlalu besar, analisis lama dan puncak melebar.

::: {.contoh}
**Contoh 18.5 · Faktor retensi dan selektivitas**

Pada suatu kolom KCKT, *t*M = 1,20 menit; dua zat keluar pada 5,40 dan 6,00 menit. Hitung *k* masing-masing, α, dan koefisien distribusi *K* bila *V*M/*V*S = 8.

**Perkiraan.** *k*₁ ≈ 4,2/1,2 = 3,5, *k*₂ ≈ 4; α sedikit di atas 1,1.

**Penyelesaian.** Dengan persamaan (18.2): *k*₁ = (5,40 − 1,20)/1,20 = **3,50**; *k*₂ = (6,00 − 1,20)/1,20 = **4,00**. Dengan persamaan (18.3): α = 4,00/3,50 = **1,143**. *K* = *k* *V*M/*V*S: *K*₁ = **28**, *K*₂ = **32**.

**Memahami hasil.** Kedua zat hanya berbeda 14 % dalam koefisien distribusinya. Dengan corong pisah, perbedaan sekecil ini tidak berguna: dua zat dengan *D* = 28 dan 32 sama-sama terekstraksi hampir sempurna. Di kolom, perbedaan 14 % itu diulang ribuan kali dan dapat memberi pemisahan sempurna, asalkan pitanya cukup sempit. Seberapa sempit pita itu, dibahas di subbab berikutnya.
:::

Karena *k* = *K**V*S/*V*M dan *K* adalah tetapan kesetimbangan, suhu memengaruhi retensi menurut hubungan van 't Hoff yang sama dengan kesetimbangan lain (Bab 4):

$$\ln k = -\frac{\Delta H^\circ}{RT} + \frac{\Delta S^\circ}{R} + \ln\frac{V_\text{S}}{V_\text{M}} \qquad \text{(18.4)}$$

Δ*H*° di sini adalah entalpi perpindahan zat dari fase gerak ke fase diam. Pada KCKT fase terbalik nilainya biasanya −5 sampai −30 kJ/mol, sehingga menaikkan suhu kolom menurunkan *k* secara moderat. Pada KG, perpindahan dari gas ke cairan fase diam mirip pengembunan, dengan Δ*H*° yang mendekati minus entalpi penguapan (subbab 15.1), sekitar −30 sampai −60 kJ/mol; itulah sebabnya suhu oven adalah pengatur retensi utama pada KG, sedangkan pada KCKT pengatur utamanya komposisi pelarut. Bila dua zat memiliki Δ*H*° yang berbeda, garis van 't Hoff keduanya tidak sejajar, dan suhu juga mengubah α; kadang dua puncak bahkan bertukar urutan pada suhu tertentu.

::: {.contoh}
**Contoh 18.6 · Retensi dan suhu kolom**

Suatu zat memiliki *k* = 6,0 pada 30 °C dan *k* = 3,8 pada 50 °C di kolom KCKT fase terbalik. Hitung Δ*H*° perpindahannya dan perkirakan *k* pada 40 °C.

**Rencana.** Kurangkan persamaan (18.4) untuk dua suhu: ln(*k*₂/*k*₁) = −(Δ*H*°/*R*)(1/*T*₂ − 1/*T*₁). Suku entropi dan perbandingan volume saling menghapus.

**Perkiraan.** *k* turun sekitar 1,6 kali untuk 20 °C. Pada 40 °C, di tengahnya dalam skala logaritma: sekitar √(6,0 × 3,8) ≈ 4,8.

**Penyelesaian.** 1/323,15 − 1/303,15 = −2,04 × 10⁻⁴ K⁻¹; ln(3,8/6,0) = −0,457. Δ*H*° = 8,314 × (−0,457)/(2,04 × 10⁻⁴) J/mol = **−18,6 kJ/mol**. Pada 40 °C: (Δ*H*°/*R*)(1/303,15 − 1/313,15) = (−2237 K)(1,053 × 10⁻⁴ K⁻¹) = −0,236, sehingga *k* = 6,0 × e⁻⁰·²³⁶ = **4,7**.

**Memahami hasil.** Tanda negatif berarti zat itu lebih suka fase diam pada suhu rendah, seperti kebanyakan proses adsorpsi atau pelarutan yang eksotermik. Pengaruh suhu ini kecil dibandingkan pengaruh pelarut (Contoh 18.19), tetapi tidak dapat diabaikan: perubahan suhu ruang 5 °C pada kolom tanpa pemanas menggeser *k* sekitar 10 %, cukup untuk membuat waktu retensi berpindah antara pagi dan siang. Karena itu kolom KCKT yang baik ditempatkan dalam oven bersuhu tetap.
:::

::: {.kuis}
**Kuis cepat 18.3**

(a) Bila laju alir dinaikkan dua kali, apa yang terjadi pada *t*M, *t*R, dan *k*? (b) Zat dengan *k* = 0,2 keluar dekat sekali dengan *t*M. Bagaimana kamu menaikkan *k*-nya pada KCKT fase terbalik?
:::

## 18.4 Teori pelat

Ketika zat bergerak melewati kolom, pitanya melebar. Pada kolom yang baik, puncak di kromatogram berbentuk hampir **Gauss**, dengan simpangan baku σ (dalam satuan waktu). Martin dan Synge meminjam bahasa distilasi untuk menggambarkan lebar ini: kolom dibayangkan sebagai rangkaian **pelat teoretis**, masing-masing satu tahap kesetimbangan, persis tabung Craig. Semakin banyak pelat, semakin sempit puncak relatif terhadap waktu retensinya. Untuk sebaran binomial Craig dengan *n* pemindahan, kita sudah melihat bahwa lebar relatif sebanding dengan 1/√*n*. Kromatografi mendefinisikan **jumlah pelat teoretis** *N* dengan cara yang sama: *N* = (*t*R/σ)².

Di kromatogram, σ tidak diukur langsung. Lebar alas *W*, yang diperoleh dengan menarik garis singgung di titik belok kedua sisi puncak sampai memotong garis dasar, sama dengan 4σ; lebar pada setengah tinggi *W*½ sama dengan 2,355σ. Karena itu:

![Gambar 18.2 Puncak kecil menandai waktu lewat spesies tak tertahan. Untuk puncak utama, lebar alas diperoleh dengan memperpanjang garis singgung di dua titik belok. Lebar setengah tinggi dibaca pada separuh tinggi puncak.](fig/gauss.png)

$$N = 16\left(\frac{t_\text{R}}{W}\right)^2 \qquad \text{(18.5)}$$

$$N = 5{,}54\left(\frac{t_\text{R}}{W_{1/2}}\right)^2 \qquad \text{(18.6)}$$

Lebar pada setengah tinggi lebih mudah diukur dengan teliti dan dipakai oleh perangkat lunak modern. Karena kolom yang lebih panjang memiliki lebih banyak pelat, mutu kolom dinyatakan dengan **tinggi setara pelat teoretis** (*height equivalent to a theoretical plate*, HETP):

$$H = \frac{L}{N} \qquad \text{(18.7)}$$

Makin kecil *H*, makin baik kolom. Kolom KCKT modern dengan butiran 3–5 µm memiliki *H* sekitar 2–3 kali diameter butirannya, yaitu sekitar 10 µm; kolom KG kapiler memiliki *H* sekitar 0,3–1 mm, tetapi panjangnya 30 m, sehingga *N* puluhan sampai ratusan ribu.

::: {.contoh}
**Contoh 18.7 · Jumlah pelat sebuah kolom KCKT**

Pada kolom sepanjang 15 cm, puncak zat 2 dari Contoh 18.5 (*t*R = 6,00 menit) mempunyai lebar setengah tinggi 0,120 menit. Hitung *N*, *H*, dan lebar alas puncak.

**Perkiraan.** *t*R/*W*½ = 50; 50² × 5,5 ≈ 14 000 pelat; 150 mm/14 000 ≈ 0,011 mm.

**Penyelesaian.** Dengan persamaan (18.6): *N* = 5,54 × (6,00/0,120)² = 5,54 × 2500 = **13 850**. Dengan persamaan (18.7): *H* = 150 mm/13 850 = 0,0108 mm = **10,8 µm**. Lebar alas: σ = *t*R/√*N* = 6,00/117,7 = 0,0510 menit, sehingga *W* = 4σ = **0,204 menit**.

**Memahami hasil.** Kolom 15 cm ini setara dengan hampir 14 000 tabung Craig, yang mustahil dibuat sebagai alat kaca. Tinggi pelat 10,8 µm berarti setiap ketebalan kira-kira dua butir fase diam menyelesaikan satu tahap kesetimbangan. Tetapi "pelat" hanyalah cara menghitung: di dalam kolom tidak ada sekat apa pun. Teori pelat menggambarkan **seberapa lebar** puncak, tetapi tidak menjelaskan **mengapa** ia melebar. Penjelasan itu memerlukan teori laju di subbab berikutnya.
:::

Persamaan (18.5) dan (18.6) menganggap puncak berbentuk Gauss. Puncak nyata sering **berekor**: sisi belakangnya lebih landai daripada sisi depan. Penyebab paling umum pada KCKT fase terbalik adalah interaksi sekunder, misalnya basa yang terprotonasi tertarik pada gugus silanol bermuatan negatif yang tersisa di permukaan silika. Sebagian kecil molekul tertahan lebih kuat dan lebih lama, sehingga keluar terlambat dan membentuk ekor. Ekor juga muncul ketika kolom kelebihan beban atau ujung kolom rusak membentuk rongga. Bentuk puncak diukur dengan **faktor asimetri** *A*s = *b*/*a*, perbandingan setengah lebar belakang dan depan yang diukur pada 10 % tinggi puncak; puncak Gauss memiliki *A*s = 1. (Farmakope memakai **faktor ekor** yang didefinisikan sedikit berbeda, pada 5 % tinggi.) Untuk puncak berekor, persamaan (18.6) memberi *N* yang terlalu besar, karena lebar setengah tinggi tidak melihat ekornya. Foley dan Dorsey mengusulkan rumus yang memperhitungkan ekor:

$$N \approx \frac{41{,}7\,(t_\text{R}/W_{0,1})^2}{A_\text{s} + 1{,}25}$$

dengan *W*₀,₁ = *a* + *b* lebar pada 10 % tinggi.

::: {.contoh}
**Contoh 18.8 · Uji kesesuaian sistem**

Sebelum analisis rutin sebuah obat, laboratorium menyuntikkan larutan baku. Puncak keluar pada 7,50 menit dengan lebar setengah tinggi 0,165 menit. Pada 10 % tinggi, setengah lebar depan *a* = 0,115 menit dan setengah lebar belakang *b* = 0,184 menit. Syarat metode: *N* ≥ 2000 dan faktor asimetri ≤ 2,0. Apakah sistem layak dipakai? Berapa *N* bila ekornya diperhitungkan?

**Perkiraan.** *t*R/*W*½ ≈ 45; 45² × 5,5 ≈ 11 000 pelat. *A*s = 0,184/0,115 ≈ 1,6.

**Penyelesaian.** Dengan persamaan (18.6): *N* = 5,54 × (7,50/0,165)² = **11 400**. *A*s = 0,184/0,115 = **1,60**. Dengan rumus Foley–Dorsey: *W*₀,₁ = 0,299 menit; *N* = 41,7 × (7,50/0,299)²/(1,60 + 1,25) = **9200**. Kedua syarat terpenuhi, dan sistem layak dipakai.

**Memahami hasil.** *N* dari lebar setengah tinggi melebih-lebihkan efisiensi sekitar 24 % karena tidak melihat ekor. Ekor yang lebih penting daripada angka *N* sendiri: ekor menelan puncak kecil yang keluar tepat sesudahnya (misalnya pengotor obat), dan membuat integrasi luas tidak tepat karena sulit menentukan di mana puncak berakhir. **Uji kesesuaian sistem** seperti ini, yang dijalankan setiap hari sebelum sampel, adalah cara laboratorium memastikan bahwa kolom yang sama masih kolom yang sama: kolom menua, silanol makin terbuka, dan *A*s naik pelan-pelan sampai suatu hari melewati batas. Obatnya pada basa: menurunkan pH fase gerak sampai silanol tidak terion, memakai kolom yang silanolnya ditutup (*end-capped*), atau menambahkan amina kecil yang bersaing menempati silanol.
:::

::: {.kuis}
**Kuis cepat 18.4**

(a) Zat dengan *t*R = 10,0 menit pada kolom yang sama (*N* = 13 850) akan memiliki lebar alas berapa? (b) Mengapa puncak yang keluar belakangan pada kromatografi isokratik selalu lebih lebar?
:::
