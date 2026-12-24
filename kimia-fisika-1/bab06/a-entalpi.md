# Bab 6 Entalpi, kalorimetri, dan termokimia

Dua potong seng masing-masing 5,00 g dilarutkan dalam asam klorida berlebih. Potongan pertama bereaksi di dalam kapsul baja yang tertutup rapat. Potongan kedua bereaksi di dalam silinder berpiston yang bebas naik melawan udara luar bertekanan 1,00 bar. Kapsul dan silinder itu dibenamkan dalam dua bak air berisolasi yang dibuat sama persis, dan setiap bak beserta isinya memerlukan 4,00 kJ untuk naik satu kelvin.

Reaksinya sama, jumlah sengnya sama, dan hasilnya pun sama, yaitu larutan seng klorida dan hidrogen. Namun, kedua termometer tidak sepakat. Bak di sekitar kapsul naik 2,980 K, sedangkan bak di sekitar silinder hanya naik 2,933 K.

![Gambar 6.1 Dua potong seng yang sama dalam dua wadah. Bandingkan apa yang terjadi pada hidrogen di sebelah kiri dan di sebelah kanan. Kenaikan suhunya hasil hitungan pada Contoh 6.1.](fig/seng.png){width=88%}

Selisih 0,047 K itu dapat dibaca dengan termometer yang baik. Bila dikalikan dengan 4,00 kJ K⁻¹, hasilnya sekitar 190 J. Angka ini pernah kita temui. Di Contoh 5.6 kita menghitung kerja yang dilakukan hidrogen dari 5,00 g seng ketika mengangkat piston, dan jawabannya 190 J. Rupanya energi yang tidak sampai ke bak kedua telah pergi ke tempat lain, yaitu ke udara yang terdorong oleh piston.

Kalau begitu, berapa sebenarnya kalor reaksi seng dengan asam? Kedua bak memberi jawaban yang berbeda dan keduanya benar. Seorang kimiawan hampir selalu bekerja di wadah yang terbuka ke udara, seperti silinder kedua. Ia memerlukan angka yang langsung cocok dengan termometernya, tanpa harus menghitung kerja terhadap udara setiap kali. Bab ini membangun besaran yang memberi angka itu, lalu memakainya untuk menghitung kalor ribuan reaksi dari satu tabel yang pendek.

Kita mulai dengan mencari besaran itu di 6.1, mempelajari caranya berubah dengan suhu di 6.2, dan mengukurnya dengan alat di 6.3. Setelah itu kita mengikuti perubahan fase (subbab 6.4) dan menyepakati bahasa untuk mencatat reaksi (subbab 6.5). Dengan bekal itu kita dapat menggabungkan data lama menjadi jawaban baru di 6.6, membawanya ke suhu lain di 6.7, dan memakainya untuk bahan bakar serta garam yang larut di 6.8. Di akhir bab besaran yang sama muncul sekali lagi di dalam pipa. Dengannya kita menjawab teka-teki dua termometer di kedua sisi katup yang tersisa dari Bab 4 (subbab 6.9).

::: {.kuis}
**Pertanyaan pembuka**

1. Mengapa reaksi yang sama dapat memberi kalor yang berbeda di dua wadah?
2. Bagaimana kalor suatu reaksi diketahui bila reaksi itu tidak pernah dapat dijalankan dengan bersih?
3. Suhu air mendidih tidak naik walaupun terus dipanaskan. Ke mana energinya pergi?
4. Apa artinya entalpi pembentukan oksigen sama dengan nol?
5. Mengapa kantong kompres menjadi dingin sendiri ketika diremas, sedangkan kantong penghangat menjadi panas?
6. Mengapa hidrogen unggul bila bahan bakar ditimbang, tetapi kalah bila diukur dengan liter?
7. Nitrogen mendingin ketika melewati katup, padahal tidak ada kalor yang keluar dan tidak ada poros yang diputar. Apa yang mengambil energinya?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Menjelaskan mengapa $H = U + pV$ memberi kalor pada tekanan tetap, beserta syaratnya.
2. Mengubah Δ*U* menjadi Δ*H* dan sebaliknya untuk reaksi yang melibatkan gas.
3. Menghitung perubahan entalpi pemanasan dari kapasitas kalor yang tetap maupun yang berubah dengan suhu.
4. Mengkalibrasi kalorimeter dan menilai arah kesalahan bila sebagian penerima kalor terlupakan.
5. Menyusun neraca kalor yang memuat pemanasan dan perubahan fase.
6. Menulis persamaan termokimia dengan wujud, keadaan standar, dan jumlah reaksi yang jelas.
7. Menghitung entalpi reaksi dari reaksi lain, dari entalpi pembentukan, dan dari entalpi ikatan, serta menilai ketelitian masing-masing.
8. Memindahkan entalpi reaksi ke suhu lain dan menaksir suhu nyala.
9. Membandingkan bahan bakar per massa, per volume, dan per CO₂ yang dihasilkan.
10. Menjelaskan kalor pelarutan garam sebagai selisih entalpi kisi dan entalpi hidrasi.
11. Menerapkan neraca energi aliran pada pemanas, turbin, dan katup, lalu membaca koefisien Joule–Thomson.
:::

::: {.mat}
**Prasyarat**

Dari Bab 5 kita membawa neraca $\Delta U = q + w$ dengan *q* dan *w* positif bila energi masuk (5.3 dan 5.6), kerja volume $-p_\text{luar}\Delta V$ (5.3), kapasitas kalor dan kalibrasi listrik (5.5), serta sifat fungsi keadaan (5.7). Persamaan gas ideal (2.4) dan tarikan antarmolekul (4.2) akan dipakai di beberapa tempat. Dari kimia dasar kita memerlukan penyetaraan reaksi dan pereaksi pembatas.

**Dua jenis kalor.** Tulisan $q_V$ berarti kalor yang diterima sistem pada volume tetap, dan $q_p$ pada tekanan tetap. Keduanya kalor biasa. Huruf kecil di bawahnya hanya mencatat keadaan percobaan.
:::

::: {.strategi}
**Jalur baca**

Pada pembacaan pertama ikuti 6.1, 6.3, 6.5, dan 6.6 sampai bagian entalpi pembentukan. Keempatnya cukup untuk menghitung kalor sebagian besar reaksi. Sesudah itu 6.4 dan 6.8 dapat dibaca dalam urutan apa pun.

Untuk pendalaman, baca 6.7 bersama suhu nyala, lalu 6.9. Neraca katup akan dipakai lagi di 8.2 dan 9.7.

**Cek setelah contoh.** Tutup penyelesaiannya, lalu jawab dua pertanyaan. Apa yang termasuk sistem? Apa saja yang menerima energinya? Kesalahan tanda di bab ini hampir selalu berasal dari jawaban yang samar pada salah satu pertanyaan itu.
:::

## 6.1 Entalpi dan kerja aliran

Letakkan batas sistem di sekeliling semua zat yang bereaksi, yaitu seng, asam, larutan yang terbentuk, dan hidrogen. Di kapsul baja batas itu tidak dapat bergeser. Tidak ada kerja volume, dan bila tidak ada kerja lain, hukum pertama menyisakan satu suku saja.

$$
q_V = \Delta U \qquad \text{(volume tetap, tanpa kerja lain).} \qquad \text{(6.1)}
$$

Jadi bak pertama membaca perubahan energi dalam. Di silinder berpiston ceritanya lain. Hidrogen yang lahir memerlukan tempat, dan tempat itu diperoleh dengan mendorong udara. Sistem membayar kerja $p\Delta V$ dari energinya sendiri. Kalor yang tersisa untuk bak kedua berkurang sebanyak itu.

Tuliskan neracanya untuk tekanan luar tetap *p*. Tekanan sistem di awal dan di akhir juga *p*, karena piston diam di kedua keadaan itu.

$$
\Delta U = q_p - p(V_2 - V_1) \quad\Longrightarrow\quad q_p = (U_2 + pV_2) - (U_1 + pV_1) .
$$

Perhatikan bentuk ruas kanan. Kalor yang dibaca termometer ternyata selisih dua nilai dari besaran yang sama, sekali di akhir dan sekali di awal. Setiap bagian besaran itu, yaitu *U*, *p*, dan *V*, sudah ditentukan oleh keadaan sistem. Gabungannya pasti juga fungsi keadaan. Besaran ini diberi nama **entalpi**.

::: {.inti}
$$
H = U + pV \qquad \text{(6.2)}
$$

$$
\Delta H = q_p \qquad \text{(tekanan awal, akhir, dan luar sama; hanya kerja volume)} \qquad \text{(6.3)}
$$

**Pada tekanan tetap, termometer di luar sistem membaca perubahan entalpi.** Bila Δ*H* negatif, sistem melepas kalor dan prosesnya **eksoterm**. Bila positif, sistem menyerap kalor dan prosesnya **endoterm**.
:::

Definisi (6.2) berlaku untuk keadaan apa pun, termasuk sistem yang tekanannya berubah. Yang memerlukan syarat adalah persamaan (6.3). Tanpa syarat itu Δ*H* tetap ada nilainya, hanya saja ia tidak lagi sama dengan kalor.

::: {.contoh}
**Contoh 6.1 · Dua bak yang tidak sepakat**

Untuk $\text{Zn}(s) + 2\text{H}^+(aq) \rightarrow \text{Zn}^{2+}(aq) + \text{H}_2(g)$ pada 298,15 K, $\Delta H = -153{,}39$ kJ setiap mol seng. Hitung kenaikan suhu kedua bak pada percobaan pembuka. Massa molar seng 65,38 g mol⁻¹. Abaikan uap air dan perubahan kecil sifat zat karena suhu akhirnya sedikit lebih tinggi.

**Perkiraan.** Seng yang dipakai kurang dari sepersepuluh mol, jadi kalornya belasan kilojoule. Dibagi 4 kJ K⁻¹, kenaikannya sekitar 3 K. Kapsul kaku menyimpan kerja yang seharusnya diberikan kepada udara, sehingga baknya lebih panas.

**Penyelesaian.** Jumlah sengnya $5{,}00/65{,}38 = 0{,}07648$ mol. Di silinder, bak menerima $0{,}07648 \times 153{,}39 = 11{,}73$ kJ dan naik $11{,}73/4{,}00 = 2{,}933$ K.

Di kapsul yang kita perlukan adalah Δ*U*. Satu mol seng menghasilkan satu mol gas, dan pada tekanan tetap gas itu menempati $V = RT/p$. Jadi $p\Delta V = RT = 2{,}479$ kJ per mol seng, dan

$$
\Delta U = \Delta H - p\Delta V = -153{,}39 - 2{,}48 = -155{,}87\ \text{kJ mol}^{-1} .
$$

Bak menerima $0{,}07648 \times 155{,}87 = 11{,}92$ kJ dan naik 2,980 K.

**Memahami hasil.** Selisih kalornya 0,190 kJ, sama dengan kerja pada Contoh 5.6. Kita tidak kehilangan energi sedikit pun. Kita hanya menemukan dua penerima, yaitu bak dan udara. Entalpi menghitung bagian yang diterima bak bila udara dibiarkan mengambil bagiannya.
:::

### Seberapa jauh Δ*H* dan Δ*U* berbeda

Hitungan tadi dapat dibuat umum. Volume zat padat dan cair hampir tidak berubah selama reaksi, dan pada tekanan biasa sumbangannya ke $p\Delta V$ sangat kecil. Yang menentukan adalah gasnya. Bila jumlah mol gas berubah sebesar $\Delta n_\text{gas}$ pada suhu yang sama,

$$
\Delta H = \Delta U + \Delta n_\text{gas}RT \qquad \text{(gas ideal, suhu awal dan akhir sama).} \qquad \text{(6.4)}
$$

Pada 298,15 K setiap mol gas menyumbang 2,48 kJ. Angka ini berguna diingat, karena dengannya kamu dapat menilai koreksi tanpa kalkulator.

::: {.contoh}
**Contoh 6.2 · Udara yang mendorong masuk**

Untuk $\text{CH}_4(g) + 2\text{O}_2(g) \rightarrow \text{CO}_2(g) + 2\text{H}_2\text{O}(l)$ pada 298,15 K, $\Delta H = -890{,}4$ kJ mol⁻¹. Hitung Δ*U* dan jelaskan mana yang lebih besar kalornya, pembakaran di bawah piston atau di wadah kaku.

**Perkiraan.** Tiga mol gas menjadi satu mol, karena airnya cair. Volume menyusut, sehingga udara luar mendorong piston masuk dan memberi kerja kepada sistem. Koreksinya sekitar $2 \times 2{,}5 = 5$ kJ.

**Penyelesaian.** Dengan $\Delta n_\text{gas} = 1 - 3 = -2$,

$$
\Delta U = -890{,}4 - (-2)(2{,}479) = -885{,}4\ \text{kJ mol}^{-1} .
$$

**Memahami hasil.** Kali ini wadah berpiston yang memberi kalor lebih banyak. Kerja 5 kJ dari udara masuk ke sistem lalu keluar lagi sebagai kalor. Arah selisihnya berlawanan dengan percobaan seng, dan keduanya dijelaskan oleh satu pertanyaan yang sama, yaitu apakah gasnya bertambah atau berkurang.
:::

::: {.contoh}
**Contoh 6.3 · Berapa bagian kalor penguapan yang dipakai memisahkan molekul?**

Penguapan satu mol air pada 100 °C dan 1 atm menyerap 40,65 kJ. Berapa yang menjadi kenaikan energi dalam? Anggap uapnya ideal dan abaikan volume cairan.

**Perkiraan.** Satu mol gas terbentuk pada 373 K, jadi kerja mendorong udara sekitar 3 kJ.

**Penyelesaian.** $\Delta n_\text{gas}RT = (8{,}314 \times 10^{-3})(373{,}15) = 3{,}10$ kJ mol⁻¹, sehingga $\Delta U = 40{,}65 - 3{,}10 = 37{,}55$ kJ mol⁻¹.

**Memahami hasil.** Sekitar 92% kalor itu dipakai untuk melepaskan molekul dari tarikan tetangganya. Sisanya, hampir 8%, membuka ruang di udara untuk uap yang volumenya 30 L. Persamaan keadaan uap yang lebih teliti memberi 37,60 kJ mol⁻¹, jadi anggapan gas ideal di sini hanya meleset 0,1%.
:::

Pada zat padat yang ditekan sangat kuat, volume kecil pun tidak boleh diabaikan lagi.

::: {.contoh}
**Contoh 6.4 · Mengabaikan volume zat padat, dengan syarat**

Volume molar grafit 5,30 cm³ dan intan 3,42 cm³. Untuk grafit → intan, hitung $\Delta H - \Delta U$ pada 1 bar dan pada 50 kbar. Anggap kedua volume tidak berubah oleh tekanan.

**Perkiraan.** Pada 1 bar, 1 cm³ setara dengan 0,1 J. Pada 50 000 bar kerjanya lima puluh ribu kali lebih besar.

**Penyelesaian.** $\Delta V = -1{,}88 \times 10^{-6}$ m³ mol⁻¹. Pada 1 bar, $p\Delta V = (10^5)(-1{,}88 \times 10^{-6}) = -0{,}19$ J mol⁻¹. Pada 50 kbar hasilnya $-9{,}4$ kJ mol⁻¹.

**Memahami hasil.** Entalpi pengubahan grafit menjadi intan pada 1 bar sekitar +1,9 kJ mol⁻¹. Terhadap angka itu, 0,19 J tidak berarti, sedangkan 9,4 kJ lima kali lebih besar. Mengabaikan $p\Delta V$ zat padat adalah keputusan yang bergantung pada tekanan, dan keputusan itu perlu dibuat dengan sadar.
:::

::: {.awas}
**Tiga pemeriksaan sebelum memakai (6.4).**

1. Hitung hanya zat yang berupa gas. Air cair pada pembakaran metana tidak ikut, walaupun koefisiennya 2.
2. Samakan satuan. Bila Δ*H* dalam kJ, tulis *R* sebagai $8{,}314 \times 10^{-3}$ kJ K⁻¹ mol⁻¹.
3. Pastikan suhunya kembali. Rumus itu membandingkan keadaan awal dan akhir pada suhu yang sama. Nyala api boleh sangat panas di tengah jalan, asalkan hasilnya didinginkan lagi sebelum neraca ditutup.
:::

### Bila ada kerja selain mendorong udara

Syarat "hanya kerja volume" mudah terlupakan karena di gelas kimia ia hampir selalu terpenuhi. Pasang dua kawat ke dalam larutan, dan syarat itu gugur. Pada tekanan tetap, kerja total terdiri atas kerja volume dan kerja lain $w_\text{lain}$, sehingga

$$
\Delta H = q_p + w_\text{lain} . \qquad \text{(6.5)}
$$

::: {.contoh}
**Contoh 6.5 · Elektrolisis yang mendinginkan atau memanaskan**

Penguraian satu mol air cair menjadi hidrogen dan oksigen pada 298 K dan 1 bar mempunyai $\Delta H = +285{,}83$ kJ. Muatan yang dialirkan $2 \times 96\,485$ C. Hitung kalor bila alat bekerja pada (a) 1,40 V dan (b) 1,80 V.

**Perkiraan.** Kerja listrik sama dengan muatan dikali tegangan. Pada tegangan yang tepat menutup 285,8 kJ, tidak ada kalor. Tegangan itu sekitar 1,48 V, jadi kedua soal ini berada di dua sisinya.

**Penyelesaian.** (a) $w_\text{listrik} = 2(96\,485)(1{,}40) = +270{,}16$ kJ, sehingga $q_p = 285{,}83 - 270{,}16 = +15{,}7$ kJ. (b) $w_\text{listrik} = +347{,}3$ kJ dan $q_p = -61{,}5$ kJ.

**Memahami hasil.** Perubahan entalpinya sama pada kedua percobaan, tetapi kalornya berganti tanda. Pada 1,40 V alat mengambil kalor dari ruangan, dan pada 1,80 V ia menghangat. Menyebut Δ*H* sebagai "kalor reaksi" di sini akan menyesatkan. Bab 9 akan menjelaskan seberapa rendah tegangan itu boleh turun.
:::

### Ongkos menempati ruang

Suku $pV$ sering terasa seperti tempelan. Ada cara membayangkannya yang akan sangat berguna di akhir bab. Andaikan kamu harus menaruh sebuah benda bervolume *V* di ruangan yang sudah penuh udara. Udara setempat harus disingkirkan dahulu, dan kerja untuk itu $pV$. Entalpi menghitung energi di dalam benda ditambah ongkos menyediakan tempat baginya pada tekanan *p*.

Gambaran ini menjadi nyata di dalam pipa. Fluida yang bergerak di pipa selalu didorong oleh fluida di belakangnya dan mendorong fluida di depannya. Ambil satu mol fluida yang melewati garis khayal selebar penampang *A* (Gambar 6.2). Gaya di belakangnya $pA$ dan panjang sumbat fluida itu $V_\text{m}/A$. Kerja untuk mendorongnya melewati garis sama dengan $pV_\text{m}$, berapa pun luas pipanya. Kerja ini disebut **kerja aliran**.

![Gambar 6.2 Sumbat fluida yang didorong melewati garis putus-putus. Setiap mol fluida yang lewat membawa energi dalamnya sendiri dan kerja $pV_\text{m}$ dari fluida di belakangnya. Sketsa.](fig/dorong.png){width=76%}

Jadi setiap mol yang lewat memindahkan energi sebanyak $U_\text{m} + pV_\text{m} = H_\text{m}$ dari satu sisi garis ke sisi lain, di luar energi geraknya. Entalpi muncul lagi, kali ini tanpa satu pun reaksi. Kita simpan hasil ini untuk 6.9.

::: {.contoh}
**Contoh 6.6 · Kerja aliran air dan nitrogen**

Hitung kerja aliran untuk (a) 1,00 L air pada tekanan 5,00 bar di pipa rumah dan (b) 1,00 mol nitrogen pada 298 K dan 5,00 bar. Bandingkan kerja per kilogramnya.

**Perkiraan.** Satu liter bar sama dengan 100 J, jadi air memerlukan beberapa ratus joule. Untuk gas ideal $pV_\text{m} = RT$, sekitar 2,5 kJ pada tekanan berapa pun.

**Penyelesaian.** (a) $pV = (5{,}00)(1{,}00) = 5{,}00$ L bar = 500 J untuk hampir 1 kg air. (b) $RT = 2{,}48$ kJ untuk 28,0 g, atau 88,5 kJ per kilogram.

**Memahami hasil.** Gas memerlukan ruang hampir seribu kali lebih besar per kilogram, sehingga ongkos tempatnya pun jauh lebih mahal. Untuk cairan pada tekanan rendah, $pV$ sering dapat dilupakan. Untuk gas ia selalu berarti.
:::

::: {.contoh}
**Contoh 6.7 · Entalpi gas ideal hanya bergantung pada suhu**

Satu mol gas ideal memuai pada 298 K dari 10 L menjadi 40 L. Berapa Δ*H*-nya? Apakah jawabannya bergantung pada cara pemuaiannya?

**Perkiraan.** Suhunya tidak berubah, dan untuk gas ideal kedua penyusun *H* mengikuti suhu saja. Kita menduga nol.

**Penyelesaian.** Untuk gas ideal *U* hanya bergantung pada suhu (5.1), dan $pV = nRT$ juga hanya bergantung pada suhu. Jumlah keduanya, *H*, karena itu tidak berubah selama suhunya sama. Jadi $\Delta H = 0$, baik untuk pemuaian ke ruang hampa maupun pemuaian reversibel.

**Memahami hasil.** Pada pemuaian reversibel gas menyerap kalor $RT\ln 4 = 3{,}4$ kJ, padahal $\Delta H = 0$. Tidak ada pertentangan di sini. Tekanannya turun selama pemuaian, sehingga syarat (6.3) tidak terpenuhi dan kalor memang tidak perlu sama dengan Δ*H*.
:::

::: {.kuis}
**Kuis cepat 6.1** Untuk $\text{N}_2(g) + 3\text{H}_2(g) \rightarrow 2\text{NH}_3(g)$, mana yang lebih negatif, Δ*H* atau Δ*U*? Bagaimana dengan $\text{H}_2(g) + \text{Cl}_2(g) \rightarrow 2\text{HCl}(g)$? Jawab tanpa menghitung.
:::
