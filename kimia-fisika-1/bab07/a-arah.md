# Bab 7 Arah proses dan entropi

Dua balok tembaga yang sama besar dimasukkan ke dalam kotak berisolasi. Balok kiri bersuhu 400 K, balok kanan 300 K. Sebuah kamera merekam kedua termometer melalui jendela kecil, lalu kedua balok dirapatkan sampai bersentuhan. Jarum termometer kiri turun, jarum kanan naik, dan setelah beberapa menit keduanya berhenti di 350 K.

Rekaman itu kemudian diputar dua kali, sekali maju dan sekali mundur. Pada putaran mundur, dua balok yang sama-sama bersuhu 350 K perlahan berpisah. Yang kiri memanas sampai 400 K dan yang kanan mendingin sampai 300 K. Siapa pun yang menonton akan segera tahu mana film yang asli, padahal tidak seorang pun pernah mengajarinya cara mengenali film seperti itu.

Coba sekarang buktikan dengan hukum pertama. Kapasitas kalor setiap balok 500 J K⁻¹. Pada film yang asli, balok kiri melepaskan 25 kJ dan balok kanan menerima 25 kJ. Pada film yang terbalik, balok kanan melepaskan 25 kJ dan balok kiri menerima 25 kJ. Jumlah energi di dalam kotak tidak berubah pada keduanya. Neraca energi tidak menemukan satu pun kesalahan pada film yang mustahil itu.

Berarti ada aturan lain yang dipatuhi alam dan belum kita tuliskan. Aturan itu harus dapat membedakan kedua film hanya dari angka di termometer dan jumlah kalor yang berpindah. Kita akan mencarinya lewat jalan yang benar-benar ditempuh orang pada abad kesembilan belas, yaitu dengan bertanya seberapa banyak kerja yang dapat diperoleh dari kalor. Pertanyaan para pembuat mesin itu membawa kita ke mesin terbaik yang mungkin (7.2–7.5), lalu ke sebuah besaran baru bernama entropi (7.6). Dengan entropi, kedua film dapat dibedakan dengan satu penjumlahan (7.7), dan kita dapat menghitung apa yang hilang ketika kedua balok dibiarkan bersentuhan begitu saja (7.8). Di akhir bab kita melihat molekul-molekulnya dan bertanya seberapa mustahil film yang terbalik itu sebenarnya (7.9).

::: {.kuis}
**Pertanyaan pembuka**

1. Mengapa hukum pertama tidak dapat membedakan film yang asli dari film yang diputar mundur?
2. Apakah proses yang spontan selalu berlangsung cepat?
3. Mengapa mesin yang mengubah kalor menjadi kerja harus membuang sebagian kalornya?
4. Bagaimana kulkas dapat memindahkan kalor dari tempat dingin ke tempat panas tanpa melanggar aturan apa pun?
5. Mengapa kalor perlu dibagi dengan suhu sebelum dijumlahkan?
6. Bila hukum kedua berasal dari peluang, mengapa kita tidak pernah melihatnya dilanggar?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Membedakan arah spontan suatu proses dari lajunya.
2. Menyusun neraca energi untuk mesin kalor, mesin pendingin, dan pompa kalor.
3. Menyatakan hukum kedua menurut Kelvin dan Clausius serta memakainya untuk menilai usulan mesin.
4. Menghitung kalor, kerja, dan perubahan energi pada setiap langkah siklus Carnot.
5. Menghitung efisiensi dan koefisien kinerja terbesar yang mungkin di antara dua suhu.
6. Menjelaskan mengapa $dq_\text{rev}/T$ mendefinisikan fungsi keadaan dan menghitung perubahan entropi untuk proses sederhana.
7. Memakai ketaksamaan Clausius dan entropi total untuk menentukan arah proses.
8. Menghitung entropi yang dihasilkan dan kaitannya dengan kerja yang hilang.
9. Menghubungkan entropi dengan banyaknya keadaan mikro.
10. Menaksir pembagian molekul di antara keadaan yang energinya berbeda.
:::

::: {.mat}
**Prasyarat**

Dari Bab 5 kita membawa hukum pertama, $\Delta U = q + w$, dengan *q* dan *w* positif bila energi masuk ke sistem. Kita juga memerlukan kerja pemuaian isotermal gas ideal, $w = -nRT\ln(V_2/V_1)$, dan hubungan $TV^{\gamma-1}$ tetap untuk proses adiabatik reversibel (5.8). Dari Bab 6 kita memakai $q_p = \Delta H$ (6.1) dan entalpi peleburan (6.4).

**Tanda dan nilai mutlak.** Dalam bab ini mesin adalah sistemnya. Kalor yang masuk ke mesin positif, kalor yang dibuang negatif, dan kerja yang dilakukan mesin negatif. Bila yang kita bicarakan hanya besarnya, kita menulis $|q_\text{c}|$ atau $|w|$. Memeriksa tanda sebelum menghitung akan menyelamatkanmu dari sebagian besar kekeliruan di bab ini.

**Logaritma dan pangkat besar.** $\ln W$ memperkecil angka raksasa menjadi angka biasa. Bila $W = 2^N$, maka $\ln W = N\ln 2$. Bila dua angka dikalikan, logaritmanya dijumlahkan.
:::

::: {.strategi}
**Jalur baca**

**Pembacaan pertama.** Baca 7.1 sampai 7.3, lalu Contoh 7.14 di subbab 7.4 dan hasil akhir 7.5. Subbab 7.6 dan 7.7 adalah inti bab ini dan sebaiknya dibaca dua kali. Akhiri dengan 7.9, dengan contoh pertama tentang butir energi dan bagian "Seberapa mustahil?". Contoh tentang burung minum, siklus Stirling, dan ketiga balok boleh ditunda sampai pembacaan kedua.

**Pendalaman.** Bukti bahwa semua mesin reversibel sama baiknya ada di 7.5, dan perluasannya ke siklus sembarang ada di 7.6. Subbab 7.8 menghubungkan entropi dengan kerja yang hilang. Ketiganya berguna bagi pembaca yang ingin tahu asal rumus.

**Pencarian kembali.** Untuk efisiensi dan koefisien kinerja, lihat persamaan (7.4) sampai (7.6). Untuk menentukan arah proses, lihat persamaan (7.11) dan (7.12).

**Cek setelah contoh.** Tanyakan suhu siapa yang dipakai sebagai pembagi. Kalor yang sama dapat dibagi dengan suhu balok, suhu gas di dalam mesin, atau suhu lingkungan, dan ketiganya menjawab pertanyaan yang berbeda.
:::

## 7.1 Arah spontan dan laju

Mulailah dari potongan film yang sangat pendek. Kedua balok baru saja bersentuhan dan baru 100 J yang berpindah. Dengan kapasitas kalor 500 J K⁻¹, perpindahan sekecil itu mengubah suhu masing-masing balok hanya 0,2 K, sehingga kita masih dapat menyebut keduanya "balok 400 K" dan "balok 300 K".

::: {.contoh}
**Contoh 7.1 · Neraca energi untuk dua film**

Buat neraca energi ketika 100 J berpindah dari balok 400 K ke balok 300 K, lalu ketika 100 J berpindah ke arah sebaliknya. Kotaknya terisolasi dan volume balok dianggap tetap.

**Perkiraan.** Energi yang keluar dari satu balok masuk ke balok yang lain, jadi jumlahnya nol ke arah mana pun.

**Penyelesaian.** Tidak ada kerja, sehingga $\Delta U = q$ untuk setiap balok.

| | Balok panas | Balok dingin | Jumlah |
|---|---:|---:|---:|
| Film asli, Δ*U* (J) | −100 | +100 | 0 |
| Film mundur, Δ*U* (J) | +100 | −100 | 0 |

**Memahami hasil.** Kedua baris lolos pemeriksaan. Hukum pertama menetapkan berapa energi yang diterima satu balok bila balok lain melepaskan 100 J. Ia tidak mengatakan balok mana yang akan melepaskan. Untuk itu kita memerlukan keterangan yang tidak ada di dalam tabel ini, dan calon yang paling masuk akal adalah suhu.
:::

Proses yang dapat berlangsung tanpa terus-menerus didorong dari luar disebut **proses spontan**. Kalor mengalir dari kopi panas ke udara, gas memenuhi ruang yang kosong, gula menyebar di dalam teh, dan besi berkarat di udara lembap. Kebalikannya tidak spontan. Kita dapat memaksa kebalikan itu terjadi, misalnya dengan memompa gas kembali ke tabung atau menguapkan teh untuk memperoleh gulanya, tetapi selalu ada sesuatu di luar sistem yang harus membayar.

![Gambar 7.1 Dua balok pada awal film. Panah menunjukkan arah perpindahan 100 J pada film asli dan film mundur. Jumlah perubahan energinya sama, yaitu nol.](fig/dua-film.png){width=92%}

### Arah tidak menentukan laju

Dalam percakapan sehari-hari, "spontan" sering berarti seketika. Dalam termodinamika artinya hanya tentang arah. Kita dapat menguji perbedaan itu dengan kedua balok kita sendiri.

::: {.contoh}
**Contoh 7.2 · Batang tembaga dan batang kayu**

Kedua balok sekarang tidak bersentuhan langsung. Keduanya dihubungkan oleh batang yang mengalirkan kalor sebanding dengan beda suhunya. Batang tembaga mengalirkan 2,0 W untuk setiap kelvin beda suhu, batang kayu hanya 0,010 W. Beda suhu balok menyusut menurut $\Delta T = (100\ \text{K})\,e^{-t/\tau}$ dengan $\tau = C/2G$, *C* kapasitas kalor satu balok, dan *G* daya hantar batang. Berapa lama sampai beda suhunya tinggal 1 K pada masing-masing batang? Berapa suhu akhirnya?

**Perkiraan.** Batang kayu 200 kali lebih buruk sebagai penghantar, sehingga waktunya 200 kali lebih lama. Suhu akhir ditentukan oleh neraca energi, jadi tidak bergantung pada batangnya.

**Penyelesaian.** Untuk tembaga $\tau = 500/(2 \times 2{,}0) = 125$ s, dan waktu yang diperlukan $\tau\ln 100 = 576$ s atau hampir 10 menit. Untuk kayu $\tau = 25\,000$ s dan waktunya $1{,}15 \times 10^5$ s atau 32 jam. Pada kedua percobaan suhu akhirnya 350 K.

**Memahami hasil.** Arah dan tujuan akhirnya sama. Yang berubah hanya waktu tempuhnya. Orang yang mengintip percobaan kayu selama lima menit mungkin menyimpulkan bahwa tidak terjadi apa-apa, dan kesimpulan itu keliru.
:::

![Gambar 7.2 Suhu kedua balok dalam Contoh 7.2. Sumbu waktu berskala logaritmik. Garis penuh untuk batang tembaga, garis putus-putus untuk batang kayu. Kedua pasangan kurva menuju 350 K.](fig/laju.png){width=80%}

### Arah dapat berbalik ketika keadaannya berubah

Karena kalor dari benda panas ke benda dingin selalu berjalan ke satu arah, mudah timbul kesan bahwa setiap proses mempunyai arah bawaan. Satu ruangan yang lembap cukup untuk menghapus kesan itu.

::: {.contoh}
**Contoh 7.3 · Handuk basah dan kaleng dingin**

Udara ruangan bersuhu 28 °C dan mengandung uap air bertekanan 2,84 kPa. Di ruangan itu ada handuk basah bersuhu 28 °C dan kaleng minuman yang permukaannya 8 °C. Tekanan uap jenuh air 3,78 kPa pada 28 °C dan 1,07 kPa pada 8 °C. Ke arah mana air berpindah pada masing-masing benda? Pada suhu berapa arahnya berbalik?

**Perkiraan.** Handuk akan mengering dan kaleng akan berembun, seperti yang biasa kita lihat. Suhu pembaliknya terletak di antara 8 dan 28 °C.

**Rencana.** Tekanan uap jenuh adalah tekanan uap yang setimbang dengan air cair pada suhu itu (2.7). Bandingkan tekanan uap yang tersedia di udara dengan nilai tersebut di permukaan setiap benda.

**Penyelesaian.** Di permukaan handuk, udara baru jenuh bila uapnya mencapai 3,78 kPa. Uap yang ada hanya 2,84 kPa, sehingga air terus menguap. Di permukaan kaleng, 1,07 kPa sudah cukup untuk menjenuhkan udara. Uap yang tersedia melebihi angka itu, sehingga uap mengembun. Arahnya berbalik pada suhu yang tekanan uap jenuhnya tepat 2,84 kPa, yaitu 23,2 °C.

**Memahami hasil.** Penguapan dan pengembunan sama-sama berlangsung sendiri di ruangan yang sama dan pada saat yang sama. Jadi kata "spontan" tidak melekat pada nama prosesnya. Kata itu berlaku untuk proses dalam keadaan tertentu, sehingga suhu, tekanan, dan komposisinya harus disebutkan. Pada benda bersuhu 23,2 °C air tidak bertambah dan tidak berkurang. Keadaan tanpa arah seperti ini adalah kesetimbangan, dan kelak kita memerlukan ukuran yang bernilai nol tepat di sana.
:::

![Gambar 7.3 Tekanan uap jenuh air terhadap suhu. Garis mendatar adalah tekanan uap yang ada di udara ruangan pada Contoh 7.3. Di kiri titik potong uap mengembun pada permukaan benda, di kanannya air menguap.](fig/embun.png){width=72%}

### Reaksi yang menunggu

Perbedaan antara arah dan laju paling mencolok pada reaksi kimia. Pada suhu dan tekanan kamar, intan cenderung berubah menjadi grafit, tetapi atom-atom karbonnya harus melepaskan ikatan yang sangat kuat sebelum dapat menata diri kembali. Cincin intan karena itu aman dipakai turun-temurun. Campuran hidrogen dan oksigen juga dapat disimpan lama tanpa perubahan yang teramati, lalu bereaksi seketika bila terkena percikan api. Percikan itu mengubah lajunya. Arah menuju air sudah ditentukan sebelum percikan datang. Laju akan dibahas dalam *Kimia Fisika 2*, sedangkan di sini kita mencari penentu arahnya.

### Mencari penentu arah

Dugaan pertama biasanya menyangkut energi. Bola menggelinding ke bawah sambil kehilangan energi potensial, dan banyak reaksi yang berlangsung sendiri melepaskan kalor. Mungkinkah sistem selalu memilih arah yang menurunkan energinya? Sebuah dugaan tentang alam harus bersedia diuji dengan contoh yang dapat menggugurkannya.

::: {.contoh}
**Contoh 7.4 · Menguji tiga dugaan**

Periksa tiga dugaan berikut dengan empat proses yang kita ketahui spontan. Dugaan I: sistem selalu melepaskan kalor. Dugaan II: energi sistem selalu turun. Dugaan III: molekul di dalam sistem selalu menjadi lebih tersebar. Prosesnya adalah (a) es mencair di atas meja bersuhu 25 °C, (b) gas ideal memuai ke ruang hampa di dalam wadah terisolasi, (c) air murni membeku pada −10 °C, dan (d) metana terbakar menjadi CO₂ dan air cair.

**Penyelesaian.**

| Proses | Kalor sistem | Energi sistem | Molekul sistem |
|---|---|---|---|
| (a) es mencair | menyerap | naik | lebih tersebar |
| (b) gas ke ruang hampa | nol | tetap | lebih tersebar |
| (c) air membeku | melepaskan | turun | lebih teratur |
| (d) metana terbakar | melepaskan | turun | tiga mol gas menjadi satu |

Dugaan I dan II gugur oleh (a) dan (b). Dugaan III gugur oleh (c) dan (d).

**Memahami hasil.** Tidak ada satu pun dugaan yang selamat. Perhatikan apa yang sama pada ketiganya, yaitu semuanya hanya melihat sistem. Pada (c) dan (d) sistem menjadi lebih teratur, tetapi kalor yang dilepaskannya menyebar ke lingkungan yang jauh lebih besar. Aturan yang kita cari mungkin harus menghitung sistem dan lingkungannya sekaligus.
:::

Dugaan tentang penyebaran tidak perlu dibuang. Ia hanya belum lengkap dan belum berupa angka. Kita akan kembali kepadanya di 7.9 dengan cara menghitung yang tepat. Untuk sementara kita mengikuti kalor, karena kalor dan suhu dapat diukur tanpa mengetahui apa pun tentang molekul.

::: {.kuis}
**Kuis cepat 7.1** Besi yang dicat tidak berkarat selama bertahun-tahun. Apakah cat membuat perkaratan tidak lagi spontan? Jelaskan apa yang diubah oleh cat.
:::
