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

<!-- GAMBAR NANTI: kolom Tswett dengan pita-pita pigmen daun (karoten kuning di depan, klorofil a hijau kebiruan, klorofil b hijau kekuningan, xantofil) pada beberapa waktu berturut-turut -->

::: {.contoh}
**Contoh 18.1 · Waktu tinggal di fase gerak**

Suatu zat keluar dari kolom setelah 5,40 menit, sedangkan zat yang sama sekali tidak tertahan keluar setelah 1,20 menit. Berapa bagian waktu zat itu berada di fase gerak, dan berapa di fase diam?

**Perkiraan.** Zat itu butuh 4,5 kali lebih lama daripada fase gerak, jadi hanya sekitar seperlima waktunya bergerak.

**Penyelesaian.** Setiap molekul bergerak dengan kecepatan fase gerak hanya ketika berada di fase gerak, sehingga fraksi waktu di fase gerak = 1,20/5,40 = **0,222** (22,2 %); fraksi waktu di fase diam = **0,778** (77,8 %).

**Memahami hasil.** Semua molekul zat ini menempuh panjang kolom yang sama dan bergerak dengan kecepatan fase gerak ketika bergerak. Perbedaan antar-zat hanya terletak pada berapa lama mereka diam. Perbandingan waktu diam terhadap waktu bergerak, 0,778/0,222 = 3,50, adalah besaran terpenting dalam kromatografi, dan di subbab 18.3 kita menamainya faktor retensi.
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
**Contoh 18.2 · Urutan keluar pada dua sistem**

Campuran naftalena (nonpolar), fenol (dapat berikatan hidrogen), dan asam benzoat (lebih polar lagi) dipisahkan dengan (a) KLT silika dengan heksana–etil asetat 4 : 1 dan (b) KCKT fase terbalik C18 dengan metanol–air 60 : 40 yang diasamkan. Perkirakan urutan keluarnya pada masing-masing sistem.

**Perkiraan.** Fase normal dan fase terbalik seharusnya memberi urutan yang berlawanan.

**Penyelesaian.** (a) Silika polar menahan zat polar: naftalena bergerak paling jauh (*R*f terbesar), lalu fenol, lalu asam benzoat (sering tertahan dekat titik awal dan berekor). (b) C18 menahan zat nonpolar: **asam benzoat** keluar lebih dulu, lalu **fenol**, lalu **naftalena**.

**Memahami hasil.** Fase gerak diasamkan pada (b) dengan alasan yang sama seperti pada ekstraksi asam lemah (subbab 16.4): dalam bentuk ion, asam benzoat hampir tidak tertahan C18 dan puncaknya melebar karena bentuk HA dan A⁻ bergerak dengan kecepatan berbeda. Pengaturan pH fase gerak adalah alat terkuat untuk mengubah urutan dan selektivitas pada KCKT fase terbalik.
:::

::: {.kuis}
**Kuis cepat 18.2**

(a) Mekanisme apa yang bekerja ketika protein dipisahkan menurut ukuran pada kolom gel? (b) Pada fase terbalik, apa yang terjadi pada waktu retensi bila persen metanol dinaikkan?
:::

## 18.3 Retensi: faktor retensi dan selektivitas

Zat yang tidak tertahan sama sekali keluar pada **waktu mati** *t*M, yaitu waktu yang diperlukan fase gerak untuk melintasi kolom. Zat yang tertahan keluar pada **waktu retensi** *t*R. Selisihnya, *t*R − *t*M, adalah waktu yang dihabiskan di fase diam, dan disebut waktu retensi terkoreksi *t*′R. Faktor retensi (dulu disebut faktor kapasitas, *k*′) adalah:

$$k = \frac{t_\text{R} - t_\text{M}}{t_\text{M}} \qquad \text{(18.1)}$$

Besaran ini tidak bergantung pada panjang kolom atau laju alir, karena keduanya mengubah *t*R dan *t*M dengan perbandingan yang sama. Maknanya langsung: *k* adalah perbandingan waktu di fase diam terhadap waktu di fase gerak, dan karena itu juga perbandingan jumlah zat di kedua fase pada setiap saat:

$$k = \frac{\text{mol di fase diam}}{\text{mol di fase gerak}} = K\,\frac{V_\text{S}}{V_\text{M}}$$

dengan *K* koefisien distribusi (subbab 16.1) dan *V*S/*V*M perbandingan volume fase. Ini persis "*D**V*org/*V*aq" dari ekstraksi, sekarang di dalam kolom.

Dua zat terpisah hanya bila *k*-nya berbeda. **Faktor selektivitas** α, dengan zat 2 yang lebih tertahan:

$$\alpha = \frac{k_2}{k_1} = \frac{K_2}{K_1} \qquad \text{(18.2)}$$

α ditentukan oleh **kimia** sistem: jenis fase diam, komposisi fase gerak, pH, dan suhu. Bila α = 1, tidak ada kolom yang cukup panjang untuk memisahkan kedua zat. Nilai *k* yang ideal berada di sekitar 2–10: terlalu kecil, zat keluar terlalu dekat dengan *t*M dan tidak sempat terpisah; terlalu besar, analisis lama dan puncak melebar.

::: {.contoh}
**Contoh 18.3 · Faktor retensi dan selektivitas**

Pada suatu kolom KCKT, *t*M = 1,20 menit; dua zat keluar pada 5,40 dan 6,00 menit. Hitung *k* masing-masing, α, dan koefisien distribusi *K* bila *V*M/*V*S = 8.

**Perkiraan.** *k*₁ ≈ 4,2/1,2 = 3,5, *k*₂ ≈ 4; α sedikit di atas 1,1.

**Penyelesaian.** Dengan persamaan (18.1): *k*₁ = (5,40 − 1,20)/1,20 = **3,50**; *k*₂ = (6,00 − 1,20)/1,20 = **4,00**. Dengan persamaan (18.2): α = 4,00/3,50 = **1,143**. *K* = *k* *V*M/*V*S: *K*₁ = **28**, *K*₂ = **32**.

**Memahami hasil.** Kedua zat hanya berbeda 14 % dalam koefisien distribusinya. Dengan corong pisah, perbedaan sekecil ini tidak berguna: dua zat dengan *D* = 28 dan 32 sama-sama terekstraksi hampir sempurna. Di kolom, perbedaan 14 % itu diulang ribuan kali dan dapat memberi pemisahan sempurna, asalkan pitanya cukup sempit. Seberapa sempit pita itu, dibahas di subbab berikutnya.
:::

::: {.kuis}
**Kuis cepat 18.3**

(a) Bila laju alir dinaikkan dua kali, apa yang terjadi pada *t*M, *t*R, dan *k*? (b) Zat dengan *k* = 0,2 keluar dekat sekali dengan *t*M. Bagaimana kamu menaikkan *k*-nya pada KCKT fase terbalik?
:::

## 18.4 Teori pelat

Ketika zat bergerak melewati kolom, pitanya melebar. Pada kolom yang baik, puncak di kromatogram berbentuk hampir **Gauss**, dengan simpangan baku σ (dalam satuan waktu). Martin dan Synge meminjam bahasa distilasi untuk menggambarkan lebar ini: kolom dibayangkan sebagai rangkaian **pelat teoretis**, masing-masing satu tahap kesetimbangan, persis tabung Craig. Semakin banyak pelat, semakin sempit puncak relatif terhadap waktu retensinya. Untuk sebaran binomial Craig dengan *n* pemindahan, kita sudah melihat bahwa lebar relatif sebanding dengan 1/√*n*. Kromatografi mendefinisikan **jumlah pelat teoretis** *N* dengan cara yang sama: *N* = (*t*R/σ)².

Di kromatogram, σ tidak diukur langsung. Lebar alas *W*, yang diperoleh dengan menarik garis singgung di titik belok kedua sisi puncak sampai memotong garis dasar, sama dengan 4σ; lebar pada setengah tinggi *W*½ sama dengan 2,355σ. Karena itu:

<!-- GAMBAR NANTI: kromatogram satu puncak Gauss dengan tM, tR, lebar alas W (garis singgung titik belok) dan lebar setengah tinggi W½ -->

$$N = 16\left(\frac{t_\text{R}}{W}\right)^2 \qquad \text{(18.3)}$$

$$N = 5{,}54\left(\frac{t_\text{R}}{W_{1/2}}\right)^2 \qquad \text{(18.4)}$$

Lebar pada setengah tinggi lebih mudah diukur dengan teliti dan dipakai oleh perangkat lunak modern. Karena kolom yang lebih panjang memiliki lebih banyak pelat, mutu kolom dinyatakan dengan **tinggi setara pelat teoretis** (*height equivalent to a theoretical plate*, HETP):

$$H = \frac{L}{N} \qquad \text{(18.5)}$$

Makin kecil *H*, makin baik kolom. Kolom KCKT modern dengan butiran 3–5 µm memiliki *H* sekitar 2–3 kali diameter butirannya, yaitu sekitar 10 µm; kolom KG kapiler memiliki *H* sekitar 0,3–1 mm, tetapi panjangnya 30 m, sehingga *N* puluhan sampai ratusan ribu.

::: {.contoh}
**Contoh 18.4 · Jumlah pelat sebuah kolom KCKT**

Pada kolom sepanjang 15 cm, puncak zat 2 dari Contoh 18.3 (*t*R = 6,00 menit) mempunyai lebar setengah tinggi 0,120 menit. Hitung *N*, *H*, dan lebar alas puncak.

**Perkiraan.** *t*R/*W*½ = 50; 50² × 5,5 ≈ 14 000 pelat; 150 mm/14 000 ≈ 0,011 mm.

**Penyelesaian.** Dengan persamaan (18.4): *N* = 5,54 × (6,00/0,120)² = 5,54 × 2500 = **13 850**. Dengan persamaan (18.5): *H* = 150 mm/13 850 = 0,0108 mm = **10,8 µm**. Lebar alas: σ = *t*R/√*N* = 6,00/117,7 = 0,0510 menit, sehingga *W* = 4σ = **0,204 menit**.

**Memahami hasil.** Kolom 15 cm ini setara dengan hampir 14 000 tabung Craig, yang mustahil dibuat sebagai alat kaca. Tinggi pelat 10,8 µm berarti setiap ketebalan kira-kira dua butir fase diam menyelesaikan satu tahap kesetimbangan. Tetapi "pelat" hanyalah cara menghitung: di dalam kolom tidak ada sekat apa pun. Teori pelat menggambarkan **seberapa lebar** puncak, tetapi tidak menjelaskan **mengapa** ia melebar. Penjelasan itu memerlukan teori laju di subbab berikutnya.
:::

::: {.kuis}
**Kuis cepat 18.4**

(a) Zat dengan *t*R = 10,0 menit pada kolom yang sama (*N* = 13 850) akan memiliki lebar alas berapa? (b) Mengapa puncak yang keluar belakangan pada kromatografi isokratik selalu lebih lebar?
:::
