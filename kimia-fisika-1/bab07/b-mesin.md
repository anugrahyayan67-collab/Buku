## 7.2 Reservoir dan mesin

Biarkan kedua balok bersentuhan, dan 25 kJ kalor berpindah tanpa menghasilkan apa-apa selain dua balok hangat. Pada awal abad kesembilan belas, orang tahu bahwa kalor yang mengalir dari panas ke dingin dapat dimanfaatkan di tengah jalan. Uap mendorong piston, dan piston memutar roda. Pertanyaannya, seberapa banyak kerja yang dapat diambil?

Suhu balok kita berubah selama percobaan, dan itu merepotkan. Untuk sementara, gantilah balok dengan benda yang begitu besar sehingga suhunya praktis tetap walaupun kalor keluar masuk. Benda ideal seperti ini disebut **reservoir**. Kolam berisi seribu ton air hampir memenuhi syarat itu. Bila 25 kJ dari balok kita dimasukkan ke dalamnya, suhunya naik hanya 0,000006 K. Suasana di sekitar gelas kimia, air sungai di dekat pembangkit listrik, dan bak air besar di laboratorium biasanya boleh dianggap reservoir.

### Mengapa mesin harus berputar kembali

Gas yang memuai secara isotermal mengambil kalor dan melakukan kerja yang sama besarnya. Kalau begitu, bukankah mesin sempurna sudah ada di dalam silinder?

::: {.contoh}
**Contoh 7.5 · Mesin yang hanya bekerja satu kali**

Satu mol gas ideal pada 300 K memuai perlahan dari 12,5 L ke 25,0 L sambil menyentuh reservoir 300 K. Hitung kalor yang masuk dan kerja yang dilakukan gas. Apakah ini mesin yang mengubah semua kalor menjadi kerja?

**Perkiraan.** Pada suhu tetap energi dalam gas ideal tidak berubah, sehingga kalor yang masuk keluar seluruhnya sebagai kerja.

**Penyelesaian.** $\Delta U = 0$, jadi

$$
q = |w| = nRT\ln\frac{V_2}{V_1} = (1{,}00\ \text{mol})(8{,}314\ \text{J K}^{-1}\,\text{mol}^{-1})(300\ \text{K})\ln 2 = 1{,}73\ \text{kJ} .
$$

**Memahami hasil.** Seluruh 1,73 kJ memang menjadi kerja, tetapi sekarang piston berada di ujung silinder. Supaya dapat bekerja lagi, gas harus dimampatkan kembali ke 12,5 L. Bila pemampatan dilakukan pada 300 K juga, kerja yang diperlukan paling sedikit 1,73 kJ dan keuntungannya habis. Pada satu kali pemuaian, kita membayar kerja itu dengan perubahan keadaan gas.
:::

Contoh ini menunjukkan mengapa mesin harus dinilai dalam satu **siklus**, yaitu rangkaian langkah yang mengembalikan zat kerjanya ke keadaan semula. Sesudah satu siklus, mesin tidak menyimpan perubahan apa pun, sehingga semua yang diperoleh benar-benar berasal dari kalor. Contoh 7.5 juga memberi petunjuk. Supaya ada keuntungan, pemampatan harus lebih murah daripada pemuaian. Gas lebih mudah dimampatkan ketika dingin, dan untuk itu diperlukan tempat yang lebih dingin.

### Neraca satu siklus

**Mesin kalor** menerima kalor $q_\text{h}$ dari reservoir panas bersuhu $T_\text{h}$, melakukan kerja, dan membuang kalor ke reservoir dingin bersuhu $T_\text{c}$. Dilihat dari mesin, $q_\text{h}$ positif, sedangkan $q_\text{c}$ dan *w* negatif. Karena zat kerjanya kembali ke keadaan awal, $\Delta U = 0$ dan $q_\text{h} + q_\text{c} + w = 0$. Dinyatakan dalam besarnya,

$$
|w| = q_\text{h} - |q_\text{c}| . \qquad \text{(7.1)}
$$

**Efisiensi** adalah bagian kalor masuk yang keluar sebagai kerja,

$$
\eta = \frac{|w|}{q_\text{h}} = 1 - \frac{|q_\text{c}|}{q_\text{h}} . \qquad \text{(7.2)}
$$

Pembaginya adalah $q_\text{h}$ karena kalor itulah yang harus dibeli, misalnya sebagai bahan bakar.

![Gambar 7.4 Diagram aliran energi. Lebar panah sebanding dengan energinya. Kiri, mesin kalor mengubah sebagian kalor menjadi kerja. Kanan, mesin pendingin memakai kerja untuk mengangkat kalor dari reservoir dingin. Pada kedua gambar, energi yang masuk sama dengan energi yang keluar.](fig/mesin.png){width=94%}

::: {.contoh}
**Contoh 7.6 · Sungai di belakang pembangkit listrik**

Sebuah pembangkit listrik tenaga uap menghasilkan 1 000 MW dengan efisiensi 40%. (a) Berapa laju kalor dari bahan bakar dan laju kalor yang dibuang? (b) Air sungai pendingin hanya boleh naik 10 K. Berapa ton air yang harus mengalir setiap detik? Kapasitas kalor air 4 184 J K⁻¹ kg⁻¹.

**Perkiraan.** Bila 40% menjadi listrik, yang dibuang 60%, yaitu satu setengah kali daya listriknya.

**Penyelesaian.** (a) Kalor masuk $1\,000/0{,}40 = 2\,500$ MW. Kalor buangan $2\,500 - 1\,000 = 1\,500$ MW.

(b) Setiap detik ada $1{,}5 \times 10^9$ J yang harus dibawa pergi, sehingga

$$
m = \frac{1{,}5 \times 10^9\ \text{J}}{(4\,184\ \text{J K}^{-1}\,\text{kg}^{-1})(10\ \text{K})} = 3{,}6 \times 10^4\ \text{kg} ,
$$

yaitu sekitar 36 ton setiap detik.

**Memahami hasil.** Angka ini menjelaskan mengapa pembangkit besar dibangun di tepi laut, danau, atau sungai, atau dilengkapi menara pendingin. Seorang manajer tentu akan bertanya apakah buangan 1 500 MW itu dapat dihapus dengan mesin yang lebih baik. Neraca energi tidak melarangnya. Jawabannya ada di subbab berikut.
:::

Sebelum meninggalkan neraca energi, perhatikan bahwa kalor buangan belum tentu tidak berguna. Kalor itu hanya keluar pada suhu yang lebih rendah. Bila suhunya masih cukup tinggi, ia dapat menjadi kalor masuk bagi mesin berikutnya.

::: {.contoh}
**Contoh 7.7 · Gas buang yang memutar turbin kedua**

Sebuah turbin gas mengubah 38% kalor pembakaran menjadi listrik. Gas buangnya masih sangat panas dan dipakai untuk mendidihkan air bagi turbin uap, yang mengubah 33% kalor yang diterimanya menjadi listrik. Anggap seluruh kalor buangan turbin pertama sampai ke turbin kedua. Berapa efisiensi gabungannya?

**Perkiraan.** Jawabannya lebih dari 38%, tetapi kurang dari $38 + 33 = 71\%$, karena turbin kedua hanya menerima sisa turbin pertama.

**Penyelesaian.** Dari setiap 100 J kalor pembakaran, turbin gas menghasilkan 38 J dan membuang 62 J. Turbin uap mengubah $0{,}33 \times 62 = 20$ J menjadi kerja dan membuang 42 J. Kerja seluruhnya 58 J, sehingga efisiensinya 0,58.

**Memahami hasil.** Yang dijumlahkan adalah kerjanya. Kedua efisiensi tidak boleh dijumlahkan karena pembaginya berbeda. Pembagi yang pertama adalah kalor bahan bakar, sedangkan pembagi yang kedua adalah buangan turbin gas. Pembangkit nyata sedikit di bawah angka ini karena sebagian kalor gas buang lolos lewat cerobong. Perhatikan juga bahwa 42 J yang terakhir tetap harus dibuang. Menyusun mesin bertingkat mengecilkan buangan tanpa menghapusnya.
:::

::: {.contoh}
**Contoh 7.8 · Ketika yang diperlukan juga kalor**

Sebuah pabrik kimia memerlukan listrik dan uap pemanas. Pabrik itu membakar bahan bakar senilai 100 MW, memperoleh listrik 35 MW, dan memakai 50 MW kalor buangannya untuk reaktor. Bandingkan dengan pabrik lain yang membeli listrik dari pembangkit berefisiensi 40% dan membuat uap dengan ketel yang meneruskan 90% kalor pembakarannya.

**Perkiraan.** Pabrik kedua membuang kalor di pembangkit, lalu membakar bahan bakar lagi untuk memperoleh kalor. Kebutuhan bahan bakarnya pasti lebih besar.

**Penyelesaian.** Pabrik kedua memerlukan $35/0{,}40 = 87{,}5$ MW untuk listrik dan $50/0{,}90 = 55{,}6$ MW untuk uap, jumlahnya 143 MW. Pabrik pertama memakai 100 MW, atau 30% lebih sedikit.

**Memahami hasil.** Sebagai mesin, pabrik pertama hanya berefisiensi 35% dan kalah dari pembangkit listrik. Ukuran itu tidak adil baginya, karena kalor buangannya termasuk hasil yang diinginkan. Sebelum membandingkan dua alat, tentukan dahulu apa yang dihitung sebagai hasil dan apa yang dibayar. Kita akan memerlukan kehati-hatian yang sama untuk kulkas dan pompa kalor.
:::

Bila semua panah di Gambar 7.4 kiri dibalik, kita memperoleh mesin pendingin. Mesin itu menerima kerja, mengambil kalor dari tempat dingin, dan membuang jumlah keduanya ke tempat panas. Kulkas, penyejuk ruangan, dan pompa kalor semuanya bekerja dengan cara ini. Perhatikan bahwa kalor yang dibuang lebih besar daripada yang diambil. Itulah sebabnya bagian belakang kulkas terasa hangat.

::: {.kuis}
**Kuis cepat 7.2** Dalam satu siklus, sebuah mesin menerima 800 J kalor dan membuang 560 J. Berapa kerja yang dilakukannya, berapa efisiensinya, dan berapa perubahan energi dalam zat kerjanya?
:::

## 7.3 Hukum kedua

Sebuah kapal berlayar tanpa bahan bakar. Mesinnya mengambil kalor dari air laut, mengubah seluruhnya menjadi kerja untuk memutar baling-baling, dan meninggalkan jejak air yang sedikit lebih dingin. Energi laut sangat besar dan setiap joule di kapal itu tercatat dengan benar. Namun, tidak ada yang pernah berhasil membuatnya. Kegagalan semacam ini terjadi pada begitu banyak percobaan, dengan begitu banyak jenis mesin, sehingga orang akhirnya menerimanya sebagai hukum alam.

::: {.inti}
**Hukum kedua menurut Kelvin.** Tidak ada proses siklus yang satu-satunya hasilnya adalah mengambil kalor dari satu reservoir dan mengubah seluruhnya menjadi kerja.
:::

Setiap kata dalam kalimat itu bekerja. "Proses siklus" menyingkirkan pemuaian satu kali seperti pada Contoh 7.5. "Satu-satunya hasil" berarti tidak boleh ada perubahan lain yang tertinggal, termasuk kalor yang dibuang ke tempat dingin. William Thomson, yang kemudian bergelar Lord Kelvin, menuliskan versi pertamanya pada 1851. Dalam catatan kaki ia menjelaskan akibatnya bila aturan itu ditolak. Orang akan dapat membuat mesin yang bekerja sendiri dengan mendinginkan laut atau bumi, tanpa batas selain habisnya kalor dari seluruh dunia. Mesin khayal seperti itu sekarang disebut mesin abadi jenis kedua. Ia patuh kepada hukum pertama dan tetap mustahil.

Rudolf Clausius memilih kalimat yang lebih dekat dengan film kita.

::: {.inti}
**Hukum kedua menurut Clausius.** Tidak ada proses yang satu-satunya hasilnya adalah memindahkan kalor dari benda yang lebih dingin ke benda yang lebih panas.
:::

Di sini pun ungkapan "satu-satunya hasil" menentukan. Kulkas memindahkan kalor dari dingin ke panas setiap hari, tetapi ada hasil lain, yaitu kerja listrik yang berubah menjadi kalor di dapur. Film mundur kita tidak mempunyai hasil lain. Kedua balok berpisah suhu tanpa ada yang membayar, dan itulah yang dilarang.

::: {.contoh}
**Contoh 7.9 · Menyaring empat usulan**

Empat mesin siklus diajukan kepada panitia. Semuanya bekerja dengan reservoir panas 500 K dan reservoir dingin 300 K. Tentukan mana yang gugur karena hukum pertama dan mana yang gugur karena hukum kedua. Angka per siklus tertulis di tabel, dalam joule. Untuk P, Q, dan R kalor masuk dari reservoir panas. Untuk S, kalor masuk dari reservoir dingin dan dibuang ke reservoir panas.

| Mesin | Kalor masuk | Kerja | Kalor dibuang |
|---|---:|---:|---:|
| P | 1 000 | dihasilkan 400 | 700 |
| Q | 1 000 | dihasilkan 1 000 | 0 |
| R | 1 000 | dihasilkan 450 | 550 |
| S | 600 | tidak ada | 600 |

**Rencana.** Periksa dahulu apakah energi masuk sama dengan energi keluar. Mesin yang lolos diperiksa dengan pernyataan Kelvin dan Clausius.

**Penyelesaian.** P mengeluarkan 1 100 J dari 1 000 J yang masuk, jadi gugur karena hukum pertama. Q lolos neraca energi, tetapi mengubah kalor dari satu reservoir seluruhnya menjadi kerja. Ia gugur menurut Kelvin. S juga lolos neraca energi, tetapi memindahkan kalor dari dingin ke panas tanpa hasil lain. Ia gugur menurut Clausius. R lolos neraca energi, membuang sebagian kalornya, dan tidak langsung bertentangan dengan salah satu pernyataan itu.

**Memahami hasil.** Mesin R meninggalkan persoalan. Ia tampak sopan, tetapi kita belum tahu apakah efisiensi 45% di antara 500 K dan 300 K memang mungkin. Pernyataan Kelvin mengatakan bahwa sebagian kalor harus dibuang, tanpa memberi tahu berapa banyak. Untuk memutuskan nasib R, kita perlu mengetahui efisiensi terbesar yang mungkin.
:::

Usulan yang jelas curang mudah disaring. Lebih sukar menilai alat yang benar-benar bergerak di depan mata kita tanpa baterai dan tanpa api.

::: {.contoh}
**Contoh 7.10 · Burung yang minum terus**

Mainan "burung minum" terdiri atas dua bola kaca yang dihubungkan pipa dan berisi cairan yang mudah menguap. Kepalanya dilapisi kain basah. Burung itu terayun, mencelupkan paruh ke gelas berisi air, tegak lagi, dan mengulanginya berjam-jam. Ruangan bersuhu 25 °C di mana-mana. Apakah burung ini mengambil kalor dari satu reservoir dan mengubahnya menjadi kerja?

**Perkiraan.** Alatnya memang bekerja, sedangkan pernyataan Kelvin belum pernah gagal. Dugaan yang masuk akal, ada tempat dingin atau hasil lain yang belum kita perhatikan.

**Penyelesaian.** Air di kain kepala menguap ke udara yang belum jenuh dan mendinginkan kepala beberapa kelvin di bawah suhu badan. Uap di dalam kepala mengembun, tekanannya turun, dan cairan terdorong naik lewat pipa. Kepala menjadi berat dan burung terayun. Jadi kalor masuk lewat badan pada 25 °C dan keluar lewat kepala yang lebih dingin. Bila kepala 3 K lebih dingin, efisiensinya sangat kecil, dan pada 7.5 kita dapat menghitung batasnya, yaitu sekitar 1%.

Selain itu ada perubahan yang tertinggal. Air di gelas berkurang dan udara menjadi lebih lembap.

**Memahami hasil.** Penjelasan ini dapat diuji. Tutup burung itu dengan sungkup kaca. Udara di dalamnya menjadi jenuh, penguapan berhenti, kepala kembali sehangat badan, dan burung berhenti minum walaupun ruangan masih penuh energi. Bila alat itu benar-benar hidup dari kalor satu reservoir, sungkup tidak akan berpengaruh. Setiap kali melihat alat yang tampak melanggar hukum kedua, carilah beda suhu, beda tekanan, atau beda komposisi yang sedang dihabiskannya.
:::

### Dua kalimat, satu hukum

Kelvin berbicara tentang mesin, Clausius tentang aliran kalor. Keduanya ternyata menyatakan hal yang sama. Cara membuktikannya adalah dengan mengandaikan salah satunya dapat dilanggar, lalu melihat apa yang terjadi pada yang lain.

::: {.contoh}
**Contoh 7.11 · Melanggar yang satu berarti melanggar yang lain**

Andaikan ada mesin terlarang yang mengambil 400 J dari reservoir panas dan mengubah semuanya menjadi kerja. Kerja itu dipakai menjalankan kulkas biasa yang mengambil 1 600 J dari reservoir dingin. Susun neraca kedua mesin sebagai satu kesatuan.

**Penyelesaian.** Kulkas menerima 400 J kerja dan 1 600 J kalor, sehingga ia membuang 2 000 J ke reservoir panas.

| Reservoir | Mesin terlarang | Kulkas | Gabungan |
|---|---:|---:|---:|
| Panas, kalor yang diterima (J) | −400 | +2 000 | +1 600 |
| Dingin, kalor yang diterima (J) | 0 | −1 600 | −1 600 |

Kerja 400 J berputar di antara kedua mesin dan tidak keluar.

**Memahami hasil.** Dilihat dari luar, 1 600 J berpindah dari dingin ke panas dan tidak ada perubahan lain. Itu persis yang dilarang Clausius. Kulkasnya sendiri mesin biasa, sehingga kesalahan harus ada pada mesin terlarang. Jadi setiap pelanggaran terhadap Kelvin menghasilkan pelanggaran terhadap Clausius. Bukti untuk arah sebaliknya dapat kamu susun sendiri dalam soal akhir bab.
:::

![Gambar 7.5 Gabungan pada Contoh 7.11. Kotak putus-putus mengurung kedua mesin. Kerja 400 J tidak melewati batas kotak, sehingga satu-satunya hasilnya adalah perpindahan 1 600 J dari reservoir dingin ke reservoir panas.](fig/setara.png){width=78%}

Kedua pernyataan ini berasal dari pengalaman. Tidak ada percobaan yang dapat membuktikannya untuk semua mesin yang mungkin, sebagaimana hukum pertama juga tidak dibuktikan untuk semua proses. Kepercayaan kita datang dari akibat-akibatnya, yang selama ini selalu cocok dengan pengukuran. Akibat pertama yang akan kita petik adalah batas efisiensi.

::: {.kuis}
**Kuis cepat 7.3** Kompor listrik mengubah seluruh kerja listrik menjadi kalor. Mengapa hal itu tidak melanggar hukum kedua, sedangkan kebalikannya melanggar?
:::
