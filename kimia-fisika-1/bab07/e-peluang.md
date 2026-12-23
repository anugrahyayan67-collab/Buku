## 7.8 Produksi entropi

Uang di rekening berubah karena ada setoran, penarikan, dan bunga. Bunga berbeda dari dua yang lain karena muncul di dalam rekening, tanpa ada yang mengirimnya. Entropi pun mempunyai dua macam asal. Sebagian datang melewati batas sistem bersama kalor. Sebagian lagi muncul di dalam sistem ketika sesuatu berlangsung secara tak reversibel. Ketaksamaan Clausius dapat ditulis sebagai persamaan bila bagian kedua ini diberi lambang sendiri,

$$
\Delta S = \int\frac{dq}{T} + S_\text{prod} , \qquad S_\text{prod} \ge 0 . \qquad \text{(7.13)}
$$

$S_\text{prod}$ disebut **entropi yang dihasilkan** atau produksi entropi. Nilainya nol untuk proses reversibel dan tidak pernah negatif. Berbeda dari energi, entropi tidak kekal. Ia dapat dihasilkan, tetapi tidak dapat dimusnahkan. Yang dapat kita lakukan untuk menurunkan entropi suatu benda hanyalah mengirimnya keluar.

Untuk kedua balok, seluruh 10,31 J K⁻¹ adalah entropi yang dihasilkan, karena tidak ada kalor yang melewati dinding kotak. Di mana tepatnya entropi itu muncul? Pasang kembali batang penghubung pada Contoh 7.2 dan kita dapat menunjuk tempatnya.

::: {.contoh}
**Contoh 7.29 · Entropi yang lahir di dalam batang**

Sebuah batang logam menghubungkan reservoir 400 K dengan reservoir 300 K dan mengalirkan 100 J setiap sekon. Setelah beberapa lama suhu di setiap titik batang tidak lagi berubah. Hitung entropi yang masuk ke batang, yang keluar dari batang, dan yang dihasilkan di dalamnya setiap sekon.

**Perkiraan.** Kalor yang masuk sama dengan yang keluar, tetapi keluar pada suhu yang lebih rendah. Entropi yang keluar lebih banyak.

**Penyelesaian.** Yang masuk $100/400 = 0{,}250$ J K⁻¹ setiap sekon. Yang keluar $100/300 = 0{,}333$ J K⁻¹ setiap sekon. Keadaan batang tidak berubah, sehingga entropinya sendiri tetap. Persamaan (7.13) memberi $0 = 0{,}250 - 0{,}333 + S_\text{prod}$, jadi batang menghasilkan 0,083 J K⁻¹ setiap sekon.

**Memahami hasil.** Entropi batang tidak naik walaupun ia menghasilkan entropi terus-menerus, karena semuanya langsung dikirim ke reservoir dingin. Keadaan yang tetap seperti ini disebut keadaan tunak. Keadaan tunak berbeda dari kesetimbangan. Bila batang itu setimbang, suhunya sama di semua titik dan tidak ada yang dihasilkan.
:::

Beda suhu bukan satu-satunya sumber. Gesekan, pengadukan, pemuaian mendadak, pencampuran, aliran listrik melalui hambatan, dan reaksi kimia yang berlangsung sendiri semuanya menghasilkan entropi.

::: {.contoh}
**Contoh 7.30 · Mengerem sebuah mobil**

Mobil bermassa 1 000 kg melaju 20 m s⁻¹ lalu direm sampai berhenti. Setelah rem kembali dingin, seluruh energi geraknya berada di udara bersuhu 300 K. Berapa entropi yang dihasilkan?

**Perkiraan.** Beberapa ratus kilojoule dibagi 300 K memberi sekitar satu kilojoule per kelvin atau kurang.

**Penyelesaian.** Energi geraknya $\tfrac12(1\,000)(20)^2 = 2{,}0 \times 10^5$ J. Mobil dan remnya kembali ke suhu semula, jadi entropinya tidak berubah. Udara menerima 200 kJ pada 300 K, sehingga

$$
S_\text{prod} = \frac{2{,}0 \times 10^5\ \text{J}}{300\ \text{K}} = 667\ \text{J K}^{-1} .
$$

**Memahami hasil.** Energi gerak yang teratur telah tersebar ke udara. Jumlah energinya masih lengkap, tetapi tidak ada mesin yang dapat mengembalikan semuanya ke mobil. Mobil listrik mengurangi kerugian ini dengan memperlambat roda lewat generator, sehingga sebagian energi geraknya kembali ke baterai sebelum sempat menjadi kalor.
:::

### Kerja yang tidak jadi diperoleh

Setiap entropi yang dihasilkan mempunyai harga dalam bentuk kerja. Untuk mesin yang membuang kalor ke lingkungan bersuhu $T_0$, neraca entropi satu siklus memberi $|q_\text{c}|/T_0 = q_\text{h}/T_\text{h} + S_\text{prod}$. Masukkan ke neraca energi $|w| = q_\text{h} - |q_\text{c}|$, dan

$$
|w| = q_\text{h}\left(1 - \frac{T_0}{T_\text{h}}\right) - T_0S_\text{prod} . \qquad \text{(7.14)}
$$

Suku pertama adalah kerja mesin Carnot. Suku kedua adalah **kerja yang hilang**. Setiap joule per kelvin yang dihasilkan di dalam mesin memotong kerja sebanyak $T_0$ joule.

::: {.contoh}
**Contoh 7.31 · Memeriksa mesin yang bercelah suhu**

Pada Contoh 7.11, gas bekerja pada 480 K dan 320 K di antara reservoir 500 K dan 300 K. Kalor masuknya 2 881 J dan kerjanya 960 J, sedangkan mesin tanpa celah menghasilkan 1 153 J. Tunjukkan bahwa kerja yang hilang berasal dari entropi yang dihasilkan di kedua celah.

**Penyelesaian.** Di celah panas, 2 881 J turun dari 500 K ke 480 K dan menghasilkan $2\,881(1/480 - 1/500) = 0{,}240$ J K⁻¹. Di celah dingin, 1 921 J turun dari 320 K ke 300 K dan menghasilkan $1\,921(1/300 - 1/320) = 0{,}400$ J K⁻¹. Jumlahnya 0,640 J K⁻¹. Dikalikan 300 K, hasilnya 192 J, sama dengan kerja yang hilang.

**Memahami hasil.** Neraca entropi menunjukkan lebih banyak daripada neraca energi. Ia memberi tahu **di mana** kerja itu hilang. Celah di sisi dingin menyumbang 63% kerugian walaupun lebarnya sama, karena 20 K lebih berarti di dekat 300 K daripada di dekat 500 K. Seorang insinyur yang hanya boleh memperbaiki satu penukar kalor sekarang tahu mana yang harus dipilih.
:::

![Gambar 7.11 Kalor yang turun melalui mesin bercelah suhu pada Contoh 7.31. Tinggi anak tangga menunjukkan suhu. Entropi dihasilkan di kedua celah, sedangkan bagian tengah antara 480 K dan 320 K reversibel.](fig/celah.png){width=80%}

Sekarang kita dapat menjawab pertanyaan yang tertunda sejak awal bab. Apa yang hilang ketika kedua balok dibiarkan bersentuhan?

::: {.contoh}
**Contoh 7.32 · Seandainya ada mesin di antara kedua balok**

Kedua balok 500 J K⁻¹ mula-mula bersuhu 400 K dan 300 K. Alih-alih disentuhkan, keduanya dipakai sebagai sumber dan pembuangan mesin reversibel sampai suhunya sama. (a) Berapa suhu akhirnya? (b) Berapa kerja yang diperoleh?

**Perkiraan.** Sebagian energi keluar sebagai kerja, sehingga suhu akhirnya di bawah 350 K.

**Rencana.** Mesin reversibel tidak menghasilkan entropi. Jumlah perubahan entropi kedua balok harus nol.

**Penyelesaian.** (a) Dari $500\ln(T_\text{f}/400) + 500\ln(T_\text{f}/300) = 0$ diperoleh $T_\text{f}^2 = (400)(300)$ dan $T_\text{f} = 346{,}4$ K.

(b) Energi yang meninggalkan kedua balok $500(400 + 300 - 2 \times 346{,}41) = 3{,}59$ kJ, dan semuanya menjadi kerja.

**Memahami hasil.** Balok panas melepaskan 26,8 kJ, balok dingin menerima 23,2 kJ, dan mesin mengambil selisihnya. Bila kedua balok disentuhkan begitu saja, 3,59 kJ itu tetap tinggal di dalam balok dan membuatnya 3,59 K lebih hangat. Pemanasan dari 346,41 ke 350 K menaikkan entropi kedua balok sebesar $1\,000\ln(350/346{,}41) = 10{,}31$ J K⁻¹, tepat sama dengan entropi pada Contoh 7.22. Film yang asli memperlihatkan kesempatan memperoleh kerja yang lewat begitu saja.
:::

::: {.contoh}
**Contoh 7.33 · Alat yang sempurna menurut hukum pertama**

Pemanas listrik memberi 1 000 J kalor ke ruangan 295 K dari 1 000 J kerja listrik. Udara luar 273 K. Berapa entropi yang dihasilkannya, dan berapa kerja paling sedikit yang sebenarnya diperlukan untuk tugas itu?

**Penyelesaian.** Pemanas tidak berubah keadaan, dan kerja tidak membawa entropi. Ruangan memperoleh $1\,000/295 = 3{,}39$ J K⁻¹, dan semuanya baru dihasilkan. Pompa kalor reversibel memerlukan $1\,000(1 - 273/295) = 75$ J.

**Memahami hasil.** Tugas yang dapat diselesaikan dengan 75 J dikerjakan dengan 1 000 J. Pompa kalor nyata dengan COP 3,5 memerlukan 286 J, masih jauh dari batasnya, tetapi sudah jauh lebih baik. Neraca entropi menemukan pemborosan yang tidak terlihat pada neraca energi.
:::

::: {.terapan}
**Terapan · Penukar kalor berlawanan arah.** Di pabrik kimia, cairan panas sering dipakai untuk menghangatkan cairan dingin lewat dinding pipa. Bila keduanya mengalir searah, beda suhu di pintu masuk sangat besar dan keduanya keluar dengan suhu yang hampir sama. Bila mengalir berlawanan arah, beda suhunya kecil dan lebih merata di sepanjang pipa, sehingga entropi yang dihasilkan untuk memindahkan kalor yang sama lebih sedikit. Susunan yang serupa terdapat di kaki burung air. Darah hangat yang turun ke kaki menghangatkan darah dingin yang naik kembali ke tubuh, sehingga hanya sedikit kalor yang hilang ke air.
:::

::: {.kuis}
**Kuis cepat 7.8** Sekaleng minuman hangat ditaruh di kulkas dan mendingin. Sebutkan tiga entropi yang berubah. Mana yang boleh negatif, dan mana yang tidak mungkin negatif?
:::

## 7.9 Peluang dan keadaan mikro

Sampai di sini entropi kita hitung dari kalor dan suhu, tanpa menyebut satu molekul pun. Itulah kekuatannya, karena hasilnya berlaku untuk zat apa saja. Namun, satu pertanyaan belum terjawab. Mengapa alam lebih menyukai film yang asli? Di dalam balok, atom-atom hanya bergetar dan saling mendorong menurut hukum gerak yang tidak mengenal maju atau mundur. Tabrakan dua molekul yang difilmkan dan diputar mundur tampak sama wajarnya.

### Empat partikel, dua ruang

Mulai dari kasus yang dapat dihitung dengan jari. Empat partikel gas, kita sebut a, b, c, dan d, bergerak bebas di dalam wadah yang secara khayal dibagi dua. Pada suatu saat setiap partikel berada di kiri atau di kanan. Daftarkan semuanya menurut isi ruang kiri.

| Jumlah di kiri | Isi ruang kiri | Banyaknya susunan |
|---:|---|---:|
| 0 | kosong | 1 |
| 1 | a; b; c; d | 4 |
| 2 | ab; ac; ad; bc; bd; cd | 6 |
| 3 | abc; abd; acd; bcd | 4 |
| 4 | abcd | 1 |

Ada 16 susunan. Setiap susunan yang terperinci, dengan keterangan partikel mana di ruang mana, disebut **keadaan mikro**. Yang dapat kita ukur dari luar hanyalah jumlah partikel di setiap ruang, dan itu disebut **keadaan makro**. Banyaknya keadaan mikro yang termasuk dalam satu keadaan makro diberi lambang *W*.

Partikel tidak mempunyai alasan untuk memilih salah satu susunan. Jika keenam belas susunan sama mungkinnya, pembagian dua-dua muncul enam kali lebih sering daripada "semuanya di kiri". Tidak ada gaya yang mendorong partikel ke pembagian merata. Pembagian merata hanya mempunyai lebih banyak cara untuk terjadi.

![Gambar 7.12 Keenam belas susunan empat partikel berlabel di dalam dua ruang, dikelompokkan menurut jumlah partikel di kiri. Tinggi setiap kolom adalah *W*.](fig/empat.png){width=80%}

### Berbagi energi

Kedua balok kita tidak bertukar atom. Yang berpindah adalah energi. Cara menghitungnya serupa, hanya saja yang dibagikan sekarang adalah butir-butir energi.

::: {.contoh}
**Contoh 7.34 · Enam butir energi untuk dua balok kecil**

Dua "balok" mungil masing-masing terdiri atas tiga atom. Setiap atom dapat menyimpan 0, 1, 2, … butir energi yang sama besar. Seluruhnya ada enam butir. Banyaknya cara membagi *q* butir kepada tiga atom adalah $W = (q+1)(q+2)/2$. Mula-mula keenam butir berada di balok A. Setelah bersentuhan, pembagian mana yang paling mungkin?

**Perkiraan.** Pembagian tiga-tiga seharusnya mempunyai cara terbanyak.

**Rencana.** Untuk setiap pembagian, setiap cara di balok A dapat dipasangkan dengan setiap cara di balok B, sehingga banyaknya keadaan mikro gabungan adalah $W_\text{A}W_\text{B}$.

**Penyelesaian.**

| Butir di A | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $W_\text{A}$ | 28 | 21 | 15 | 10 | 6 | 3 | 1 |
| $W_\text{B}$ | 1 | 3 | 6 | 10 | 15 | 21 | 28 |
| $W_\text{A}W_\text{B}$ | 28 | 63 | 90 | 100 | 90 | 63 | 28 |

Jumlahnya 462. Pembagian tiga-tiga mempunyai peluang $100/462 = 22\%$, sedangkan keadaan awal $28/462 = 6\%$.

**Memahami hasil.** Energi cenderung mengalir dari balok yang berisi enam butir ke balok yang kosong karena jumlah cara gabungannya bertambah dari 28 menjadi 100. Namun, dengan enam atom kecenderungan itu masih lemah. Keenam butir akan kembali berkumpul di A kira-kira sekali dalam 16 pengamatan, sehingga film mundur cukup sering terlihat. Untuk membuat film mundur mustahil, kita memerlukan lebih banyak atom.
:::

![Gambar 7.13 Banyaknya keadaan mikro gabungan untuk setiap pembagian enam butir energi pada Contoh 7.34. Angka di atas batang adalah hasil kali $W_\text{A}W_\text{B}$.](fig/butir.png){width=70%}

Tabel itu juga menjelaskan pembagian dengan suhu di 7.6. Ketika balok A turun dari enam ke lima butir, banyaknya cara berkurang dari 28 menjadi 21, yaitu tinggal tiga perempatnya. Ketika balok B yang kosong menerima satu butir, banyaknya cara naik dari 1 menjadi 3. Tambahan energi yang sama berarti jauh lebih banyak bagi balok yang miskin energi. Balok yang miskin energi adalah balok dingin.

### Rumus Boltzmann

Kita sekarang mempunyai dua besaran yang sama-sama membesar ketika alam bergerak ke arahnya, yaitu entropi *S* dan banyaknya cara *W*. Bagaimana hubungan keduanya? Entropi dua balok dijumlahkan, sedangkan banyaknya cara dikalikan. Fungsi yang mengubah perkalian menjadi penjumlahan adalah logaritma.

::: {.inti}
$$
S = k_\text{B}\ln W \qquad \text{(7.15)}
$$
**Entropi menurut Boltzmann.** *W* adalah banyaknya keadaan mikro yang sama mungkinnya untuk suatu keadaan makro, dan $k_\text{B} = R/N_\text{A} = 1{,}381 \times 10^{-23}$ J K⁻¹ adalah tetapan Boltzmann.
:::

Tetapan $k_\text{B}$ membuat satuannya cocok dengan entropi dari kalor. Kita dapat memeriksanya pada pemuaian isotermal. Bila volume gas ideal menjadi dua kali, setiap molekul mempunyai dua kali lebih banyak tempat, sehingga *W* untuk satu mol bertambah dengan faktor $2^{N_\text{A}}$. Perubahan entropinya

$$
\Delta S = k_\text{B}\ln 2^{N_\text{A}} = N_\text{A}k_\text{B}\ln 2 = R\ln 2 = 5{,}76\ \text{J K}^{-1} .
$$

Angka ini sudah kita kenal dari siklus Carnot. Di sana kita memperolehnya dengan membagi 2 881 J dengan 500 K. Di sini kita memperolehnya dengan menghitung tempat duduk molekul, tanpa kalor dan tanpa suhu.

::: {.ilmuwan}
**Jejak ilmuwan · Ludwig Boltzmann, 1877**

Boltzmann ingin menghitung peluang sebuah pembagian energi di antara molekul, tetapi energi molekul dapat bernilai berapa saja dan tidak dapat didaftar. Ia lalu mengambil langkah yang berani untuk zamannya. Ia berpura-pura bahwa energi hanya tersedia dalam butir-butir yang sama besar.

Contoh pertamanya memakai tujuh molekul dan tujuh butir energi. Ia mendaftar lima belas macam pembagian dan menghitung banyaknya susunan untuk masing-masing. Seluruhnya ada 1 716 susunan. Bila satu molekul memegang semua energi, hanya ada 7 susunan. Pembagian yang paling kaya mempunyai 420 susunan, yaitu tiga molekul tanpa energi, dua molekul dengan satu butir, satu dengan dua butir, dan satu dengan tiga butir.

Periksalah bahwa jumlah molekul dan jumlah energinya sama-sama tujuh. Dari cara menghitung itulah ia sampai pada hubungan antara entropi dan logaritma banyaknya susunan. Bentuk ringkas dengan tetapan *k* baru ditulis kemudian oleh Max Planck.

*Pelajaran untuk kita.* Bila suatu soal terlalu licin untuk dihitung, buatlah versi kasarnya yang dapat didaftar. Kalau hasilnya masuk akal, barulah haluskan.
:::

### Suhu dari menghitung cara

Bila volumenya tetap, kalor yang masuk ke suatu benda sama dengan kenaikan energinya, sehingga $dS = dU/T$ atau $1/T = dS/dU$. Kalimat ini boleh dibaca dari kanan ke kiri. Suhu menyatakan seberapa banyak entropi, dan karena itu seberapa banyak cara baru, yang dibuka oleh sedikit tambahan energi. Benda dingin adalah benda yang memperoleh banyak cara baru dari satu butir energi.

::: {.contoh}
**Contoh 7.35 · Membaca suhu dari tabel butir**

Pakai tabel Contoh 7.34. Bandingkan suhu balok A ketika menyimpan antara lima dan enam butir dengan suhu balok B ketika menyimpan antara nol dan satu butir. Satu butir berenergi ε.

**Perkiraan.** A kaya energi sehingga lebih panas. Perbandingannya beberapa kali.

**Rencana.** Untuk perubahan satu butir, $1/T \approx \Delta S/\Delta U = k_\text{B}\ln(W_\text{akhir}/W_\text{awal})/\varepsilon$.

**Penyelesaian.** Untuk A, $1/T_\text{A} \approx (k_\text{B}/\varepsilon)\ln(28/21) = 0{,}288\,k_\text{B}/\varepsilon$. Untuk B, $1/T_\text{B} \approx (k_\text{B}/\varepsilon)\ln(3/1) = 1{,}099\,k_\text{B}/\varepsilon$. Jadi $T_\text{A}/T_\text{B} \approx 1{,}099/0{,}288 = 3{,}8$.

**Memahami hasil.** Kita memperoleh "panas" dan "dingin" tanpa termometer, hanya dari menghitung. Pada balok sekecil ini suhu hanya perkiraan kasar karena satu butir sudah mengubahnya banyak. Pada balok tembaga, satu butir tidak berarti apa-apa dibandingkan dengan seluruh energinya, dan suhunya menjadi besaran yang tajam. Ketika kedua balok menyimpan energi yang sama, kemiringan entropinya sama, dan memindahkan butir ke arah mana pun tidak menguntungkan lagi.
:::

### Seberapa mustahil?

::: {.contoh}
**Contoh 7.36 · Menunggu seratus molekul berkumpul**

Sebuah wadah berisi 100 molekul gas. Berapa peluang semuanya berada di separuh kiri pada suatu saat? Bila susunannya berganti sepenuhnya $10^{10}$ kali setiap sekon, berapa lama rata-rata kita harus menunggu?

**Penyelesaian.** Peluangnya $2^{-100} = 7{,}9 \times 10^{-31}$. Kita memerlukan sekitar $1{,}3 \times 10^{30}$ susunan, atau $1{,}3 \times 10^{20}$ s. Itu sekitar $4 \times 10^{12}$ tahun.

**Memahami hasil.** Alam semesta berumur sekitar $1{,}4 \times 10^{10}$ tahun, tiga ratus kali lebih singkat. Padahal ini baru seratus molekul. Kata "mustahil" dalam hukum kedua berarti "peluangnya terlalu kecil untuk pernah terlihat", dan bagi benda sehari-hari perbedaan kedua kata itu tidak mempunyai arti praktis.
:::

![Gambar 7.14 Peluang menemukan suatu fraksi molekul di separuh kiri wadah untuk 10, 100, dan 1 000 molekul. Setiap kurva diskalakan terhadap puncaknya. Makin banyak molekul, makin sempit kisaran yang masih mungkin terlihat.](fig/binomial.png){width=74%}

::: {.contoh}
**Contoh 7.37 · Peluang film yang terbalik**

Entropi kedua balok tembaga turun 10,31 J K⁻¹ pada film mundur. Berapa kali lebih sedikit keadaan mikro pada akhir film mundur dibandingkan dengan awalnya?

**Perkiraan.** $k_\text{B}$ sekitar $10^{-23}$ J K⁻¹, jadi logaritmanya sekitar $10^{24}$.

**Penyelesaian.** Dari (7.15), $\ln(W_2/W_1) = \Delta S/k_\text{B} = -10{,}31/(1{,}381 \times 10^{-23}) = -7{,}47 \times 10^{23}$. Dalam pangkat sepuluh,

$$
\frac{W_2}{W_1} \approx 10^{-3{,}2 \times 10^{23}} .
$$

**Memahami hasil.** Pangkatnya sendiri adalah angka dengan 24 digit. Jika perbandingan itu ditulis sebagai desimal dengan satu angka nol setiap milimeter, deretan nolnya sepanjang $3 \times 10^{20}$ m, puluhan ribu tahun cahaya. Itulah alasan penonton tidak pernah ragu. Mereka seumur hidup hanya melihat film yang banyaknya cara bertambah.
:::

::: {.contoh}
**Contoh 7.38 · Apakah kamar yang berantakan berentropi tinggi?**

Setumpuk 52 kartu dikocok sampai urutannya acak. Hitung entropi yang berasal dari $52!$ urutan yang mungkin. Bandingkan dengan kenaikan entropi ketika tumpukan itu, dengan kapasitas kalor kira-kira 100 J K⁻¹, menghangat dari 25 ke 26 °C di tangan.

**Perkiraan.** Jumlah kartunya 52, sedangkan jumlah molekul di dalam kartu sekitar $10^{23}$ atau lebih. Pemanasan pasti jauh lebih berpengaruh.

**Penyelesaian.** $\ln 52! = 156{,}4$, sehingga $S = (1{,}381 \times 10^{-23})(156{,}4) = 2{,}2 \times 10^{-21}$ J K⁻¹. Pemanasan memberi $100\ln(299{,}15/298{,}15) = 0{,}33$ J K⁻¹.

**Memahami hasil.** Menghangatkan kartu satu derajat menaikkan entropinya $10^{20}$ kali lebih banyak daripada mengocoknya. Entropi termodinamika hampir seluruhnya berasal dari cara energi dan tempat dibagi di antara $10^{23}$ molekul. Kamar yang berantakan berguna sebagai perumpamaan, tetapi letak buku dan bajunya hampir tidak menyumbang apa pun pada entropi yang terukur.
:::

::: {.otak}
**Otak-atik · Balok yang tidak sama besar**

Pada Contoh 7.34, ganti balok B dengan balok yang mempunyai enam atom. Banyaknya cara membagi *q* butir kepada enam atom untuk *q* = 0 sampai 6 adalah 1, 6, 21, 56, 126, 252, dan 462. Apakah enam butir masih cenderung terbagi tiga-tiga?

Hasil kalinya, dari enam butir di A sampai nol butir di A, adalah 28, 126, 315, 560, 756, 756, dan 462. Puncaknya bergeser ke satu atau dua butir di A. Balok yang dua kali lebih besar menyimpan kira-kira dua kali lebih banyak energi. Energi setiap atomnya yang menjadi hampir sama, dan itulah arti suhu yang sama.
:::

::: {.dalam}
**Lebih dalam · Menghitung campuran dengan rumus Stirling**

Tempatkan $N_1$ molekul jenis 1 dan $N_2$ molekul jenis 2 pada $N = N_1 + N_2$ tempat. Banyaknya susunan adalah $W = N!/(N_1!\,N_2!)$. Untuk *N* yang besar, rumus Stirling memberi $\ln N! \approx N\ln N - N$. Suku yang tidak mengandung logaritma saling menghapus, sehingga

$$
\ln W \approx N\ln N - N_1\ln N_1 - N_2\ln N_2 = -N(x_1\ln x_1 + x_2\ln x_2) ,
$$

dengan $x_1 = N_1/N$ dan $x_2 = N_2/N$. Setelah dikalikan $k_\text{B}$, diperoleh $\Delta_\text{mix}S = -nR(x_1\ln x_1 + x_2\ln x_2)$. Rumus yang sama akan muncul di 8.3 dari pemuaian gas, dan di Bab 12 untuk larutan. Di sini ia lahir hanya dari menghitung susunan.
:::

::: {.awas}
**Hukum kedua tidak melarang keteraturan setempat.** Molekul boleh sesaat berkumpul, dan pada kelompok yang sangat kecil hal itu sering terjadi. Yang tidak akan teramati adalah penurunan entropi total yang cukup besar untuk diukur pada benda berisi sangat banyak molekul.
:::

::: {.kuis}
**Kuis cepat 7.9** Suatu kristal pada 0 K hanya mempunyai satu susunan yang mungkin. Berapa entropinya menurut persamaan (7.15)? Apa yang berubah bila setiap molekulnya dapat menghadap ke dua arah?
:::

## Menuju bab berikutnya

Putar kembali rekaman kedua balok, kali ini dengan neraca yang lengkap di tangan.

| | Film asli | Film mundur |
|---|---:|---:|
| Perubahan energi di dalam kotak (kJ) | 0 | 0 |
| Perubahan entropi balok kiri (J K⁻¹) | −66,77 | +66,77 |
| Perubahan entropi balok kanan (J K⁻¹) | +77,08 | −77,08 |
| Perubahan entropi total (J K⁻¹) | +10,31 | −10,31 |
| Perbandingan banyaknya keadaan mikro | $10^{+3{,}2 \times 10^{23}}$ | $10^{-3{,}2 \times 10^{23}}$ |

Baris pertama tidak dapat membedakan kedua film. Baris keempat dapat, dan baris terakhir menjelaskan alasannya. Untuk sampai ke sana kita berangkat dari pertanyaan tentang mesin uap, menemukan bahwa kalor harus dibagi suhu, lalu mendapati bahwa angka yang sama dapat diperoleh dengan menghitung susunan.

Menghitung entropi balok ternyata mudah karena kapasitas kalornya tetap dan suhunya jelas. Banyak soal kimia tidak semudah itu. Gas dapat memuai ke ruang hampa tanpa menerima kalor sedikit pun, air dapat membeku pada −10 °C ketika kedua fasenya tidak setimbang, dan reaksi dapat mengubah satu zat menjadi zat lain. Pada semua kasus itu $q_\text{rev}$ tidak pernah benar-benar mengalir, sehingga kita harus mencarinya sendiri. Bab 8 dimulai dengan dua mahasiswa yang memuaikan argon dengan cara berbeda dan memperoleh jawaban yang bertentangan, padahal argon mereka berakhir di keadaan yang sama.
