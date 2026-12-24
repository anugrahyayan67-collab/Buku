## 6.3 Kalorimeter dan kalibrasi

Di pembuka kita berpura-pura tahu bahwa setiap bak memerlukan 4,00 kJ untuk naik satu kelvin. Di laboratorium angka itu tidak datang bersama alatnya. Kalor reaksi menghangatkan air, wadah, pengaduk, dan ujung termometer, lalu sebagian menyelinap ke udara. Mengukur kalor berarti menemukan semua penerima itu dan mengetahui berapa yang diambil masing-masing.

### Bom kalorimeter

Kalorimeter pembakaran, yang lazim disebut **bom kalorimeter**, adalah wadah baja tebal yang volumenya tetap. Sampel yang sudah ditimbang diletakkan di dalamnya, oksigen dipompakan sampai sekitar 30 bar, lalu wadah direndam dalam air yang terisolasi. Arus sesaat melalui kawat halus menyalakan sampel.

![Gambar 6.4 Bom kalorimeter. Garis putus-putus dalam adalah batas sistem yang bereaksi. Semua yang berada di antara kedua garis putus-putus menerima kalornya dan ikut dikalibrasi. Sketsa.](fig/bom.png){width=70%}

Batas dalam pada Gambar 6.4 membungkus sampel dan oksigen. Volumenya tetap, jadi kalor yang keluar darinya sama dengan $-\Delta U$. Batas luar membungkus seluruh alat. Alat yang terisolasi tidak menukar energi dengan ruangan, sehingga energi yang dilepas reaksi seluruhnya diterima alat.

$$
q_\text{reaksi} = -C_\text{alat}\,\Delta T . \qquad \text{(6.12)}
$$

Tanda minus di sini penting. $\Delta T$ adalah perubahan suhu **penerima**. Penerima yang menghangat berarti reaksi yang melepas kalor.

$C_\text{alat}$ diperoleh dengan membakar zat yang kalor pembakarannya sudah diketahui teliti. Zat bakunya asam benzoat, sebab ia mudah dimurnikan, tidak menyerap air dari udara, dan terbakar sempurna. Sertifikat NIST untuk bahan ini mencantumkan 26 434 J g⁻¹ dengan ketidakpastian 3 J g⁻¹ pada keadaan bom yang ditetapkan.

::: {.contoh}
**Contoh 6.13 · Kalori sesendok gula**

Pembakaran 0,825 g asam benzoat menaikkan suhu kalorimeter 2,18 K. Dalam alat yang sama, 1,000 g glukosa menaikkan suhu 1,56 K. Hitung Δ*U* dan Δ*H* pembakaran glukosa per mol. Massa molarnya 180,16 g mol⁻¹.

**Perkiraan.** Asam benzoat melepas sekitar 22 kJ untuk 2,2 K, jadi alat memerlukan sekitar 10 kJ setiap kelvin. Glukosa melepas kira-kira 16 kJ per gram.

**Penyelesaian.** Kalibrasinya memberi

$$
C_\text{alat} = \frac{(0{,}825\ \text{g})(26{,}434\ \text{kJ g}^{-1})}{2{,}18\ \text{K}} = 10{,}00\ \text{kJ K}^{-1} .
$$

Satu gram glukosa melepas $10{,}00 \times 1{,}56 = 15{,}6$ kJ, sehingga $\Delta_\text{c}U = -15{,}6 \times 180{,}16 = -2{,}81 \times 10^3$ kJ mol⁻¹. Pada $\text{C}_6\text{H}_{12}\text{O}_6(s) + 6\text{O}_2(g) \rightarrow 6\text{CO}_2(g) + 6\text{H}_2\text{O}(l)$ jumlah mol gas tidak berubah. Jadi $\Delta_\text{c}H = \Delta_\text{c}U$.

**Memahami hasil.** Nilai dari tabel −2 803 kJ mol⁻¹, berbeda 0,3%. Dalam satuan gizi, 15,6 kJ g⁻¹ sama dengan 3,7 kkal g⁻¹, dekat dengan angka bulat 4 kkal g⁻¹ yang dipakai label makanan untuk karbohidrat. Tubuh mengoksidasi glukosa melalui puluhan langkah, tetapi keadaan awal dan akhirnya sama dengan yang di bom.
:::

::: {.contoh}
**Contoh 6.14 · Seberapa yakin kita pada angka itu?**

Termometer pada Contoh 6.13 dibaca dengan ketidakpastian 0,01 K setiap kali. Taksir ketidakpastian $\Delta_\text{c}U$ glukosa. Bagaimana cara paling mudah memperbaikinya?

**Perkiraan.** Setiap ΔT memerlukan dua pembacaan. Ketidakpastiannya sekitar 0,014 K dari 1,56 K, atau hampir 1%.

**Penyelesaian.** Dengan aturan akar jumlah kuadrat (1.7), ketidakpastian setiap ΔT adalah $\sqrt{0{,}01^2 + 0{,}01^2} = 0{,}014$ K. Nilai relatifnya 0,65% pada kalibrasi dan 0,91% pada glukosa. Gabungannya $\sqrt{0{,}65^2 + 0{,}91^2} = 1{,}1\%$, atau sekitar 31 kJ mol⁻¹.

**Memahami hasil.** Hasilnya $-2\,811 \pm 31$ kJ mol⁻¹, dan nilai tabel berada di dalam rentang itu. Selisih 8 kJ tidak boleh dipakai untuk menyalahkan sampel. Penimbangan sudah jauh lebih teliti daripada termometernya, jadi yang perlu diganti adalah termometer. Alat dengan ketelitian 0,001 K menurunkan ketidakpastian menjadi 0,1%.
:::

::: {.contoh}
**Contoh 6.15 · Dari kaku ke tekanan tetap**

Sebanyak 0,640 g naftalena, C₁₀H₈, dibakar di dalam alat berkapasitas kalor 10,2 kJ K⁻¹ dan suhunya naik 2,513 K. Hitung $\Delta_\text{c}U$ dan $\Delta_\text{c}H$ per mol pada 298 K. Massa molarnya 128,17 g mol⁻¹.

**Perkiraan.** Kalornya sekitar 25 kJ dari 5 mmol, jadi kira-kira 5 000 kJ mol⁻¹. Koreksi gasnya beberapa kilojoule saja.

**Penyelesaian.** Kalor yang diterima alat $10{,}2 \times 2{,}513 = 25{,}63$ kJ, dan $n = 0{,}640/128{,}17 = 4{,}993 \times 10^{-3}$ mol. Maka $\Delta_\text{c}U = -5\,133$ kJ mol⁻¹. Persamaannya $\text{C}_{10}\text{H}_8(s) + 12\text{O}_2(g) \rightarrow 10\text{CO}_2(g) + 4\text{H}_2\text{O}(l)$, dengan $\Delta n_\text{gas} = -2$. Jadi $\Delta_\text{c}H = -5\,133 - 2(2{,}479) = -5\,138$ kJ mol⁻¹.

**Memahami hasil.** Koreksinya 0,1%, lebih kecil daripada ketidakpastian pengukuran sekolah. Koreksi itu baru berarti bila entalpi pembakaran dipakai untuk menghitung selisih kecil, misalnya entalpi pembentukan di 6.6.
:::

::: {.contoh}
**Contoh 6.16 · Kawat yang ikut terbakar**

Sebanyak 1,50 g biskuit kering dibakar di alat berkapasitas 10,00 kJ K⁻¹. Suhu naik 2,85 K. Kawat penyala menyumbang 60 J. Berapa kandungan energi biskuit dalam kkal per 100 g? Label kemasannya 440 kkal per 100 g. Mengapa angkanya berbeda? 1 kkal = 4,184 kJ.

**Perkiraan.** Kalornya sekitar 28 kJ, jadi 19 kJ g⁻¹ atau 450 kkal per 100 g.

**Penyelesaian.** Alat menerima 28,50 kJ. Bagian biskuit $28{,}50 - 0{,}06 = 28{,}44$ kJ, atau 18,96 kJ g⁻¹. Untuk 100 g hasilnya 1 896 kJ atau 453 kkal.

**Memahami hasil.** Bom membakar semuanya, termasuk serat. Tubuh tidak mencerna seluruh serat dan membuang nitrogen protein sebagai urea yang masih menyimpan energi. Angka label sudah dikurangi untuk itu, sehingga wajar bila sedikit lebih kecil. Koreksi kawatnya sendiri hanya 0,2%, tetapi menghitungnya tidak memerlukan alat tambahan.
:::

### Kalorimeter tekanan tetap

Untuk reaksi dalam larutan cukup dipakai dua gelas busa bertumpuk, tutup, pengaduk, dan termometer. Udara menekan larutan dengan tekanan tetap, sehingga kalor yang terbaca adalah Δ*H*. Larutannya sendiri menjadi penerima kalor utama, dan gelas serta termometer ikut mengambil sedikit.

![Gambar 6.5 Kalorimeter gelas busa. Panah menunjukkan tiga penerima kalor reaksi. Dua yang pertama masuk ke neraca, dan yang ketiga ditaksir dari kemiringan pembacaan sesudah reaksi. Sketsa.](fig/busa.png){width=62%}

::: {.contoh}
**Contoh 6.17 · Penetralan dan gelas yang terlupakan**

Sebanyak 50,0 mL HCl 1,00 M dicampur dengan 50,0 mL NaOH 1,00 M. Kedua larutan bersuhu sama. Suhu naik 6,09 K. Massa larutan 100 g dan kalor jenisnya dianggap sama dengan air, 4,184 J g⁻¹ K⁻¹. Gelas dan termometer memerlukan 40 J K⁻¹. Hitung entalpi penetralan per mol air, sekali tanpa gelas dan sekali dengan gelas.

**Perkiraan.** Larutan memerlukan sekitar 420 J K⁻¹, jadi menerima sekitar 2,5 kJ. Gelas menambah hampir 10%. Mengabaikannya membuat reaksi tampak kurang eksoterm.

**Penyelesaian.** Air yang terbentuk 0,0500 mol. Tanpa gelas, kalor yang tercatat $(418{,}4)(6{,}09) = 2\,548$ J, sehingga $\Delta H = -51{,}0$ kJ mol⁻¹. Dengan gelas, $(418{,}4 + 40)(6{,}09) = 2\,792$ J dan $\Delta H = -55{,}8$ kJ mol⁻¹.

**Memahami hasil.** Nilai acuannya −55,8 kJ mol⁻¹ untuk larutan encer. Satu penerima yang terlupakan menggeser hasil 9%, dan geserannya selalu ke arah yang sama. Mengulang percobaan sepuluh kali tidak akan memperbaikinya. Larutan yang tidak terlalu encer juga mempunyai kalor jenis sedikit berbeda dari air, dan itu penerima kesalahan berikutnya yang perlu diperiksa.
:::

Asam kuat dan basa kuat lain memberi angka yang hampir sama, karena ion Na⁺ dan Cl⁻ tidak ikut bereaksi. Yang terjadi selalu $\text{H}^+(aq) + \text{OH}^-(aq) \rightarrow \text{H}_2\text{O}(l)$. Bila asamnya lemah, sebagian kalor terpakai untuk melepaskan H⁺ dari molekulnya, sehingga kalor yang keluar berbeda.

::: {.contoh}
**Contoh 6.18 · Entalpi pengionan dari selisih**

Penetralan asam sianida, HCN, oleh basa kuat melepas 12,1 kJ mol⁻¹, sedangkan penetralan asam kuat 55,8 kJ mol⁻¹. Berapa entalpi pengionan HCN dalam air?

**Perkiraan.** Kalor yang hilang sekitar 44 kJ. Kalor itu terpakai untuk memutus ikatan H–CN.

**Penyelesaian.** Tulis reaksinya dalam dua langkah, $\text{HCN}(aq) \rightarrow \text{H}^+(aq) + \text{CN}^-(aq)$ lalu $\text{H}^+(aq) + \text{OH}^-(aq) \rightarrow \text{H}_2\text{O}(l)$. Jumlah kedua entalpinya harus −12,1. Jadi $\Delta H_\text{pengionan} = -12{,}1 + 55{,}8 = +43{,}7$ kJ mol⁻¹.

**Memahami hasil.** Kita memperoleh entalpi sebuah langkah tanpa pernah menjalankannya sendirian. Asam asetat, yang pengionannya hampir tanpa kalor, memberi kalor penetralan yang mendekati asam kuat walaupun ia asam lemah. Jadi kalor penetralan saja tidak dapat dipakai untuk menggolongkan kekuatan asam.
:::

::: {.contoh}
**Contoh 6.19 · Mengkalibrasi gelas dengan air hangat**

Gelas busa berisi 50,0 g air 22,00 °C. Ke dalamnya dituangkan 50,0 g air 42,00 °C, dan suhu akhirnya 31,13 °C. Berapa kapasitas kalor gelas beserta termometernya?

**Perkiraan.** Tanpa gelas suhunya akan 32,00 °C. Kekurangan 0,87 K menunjukkan gelas mengambil sebagian kalor.

**Penyelesaian.** Air hangat melepas $(50{,}0)(4{,}184)(42{,}00 - 31{,}13) = 2\,274$ J. Air dingin menerima $(209{,}2)(9{,}13) = 1\,910$ J. Selisihnya, 364 J, diterima gelas yang naik 9,13 K juga. Jadi $C_\text{gelas} = 364/9{,}13 = 40$ J K⁻¹.

**Memahami hasil.** Hasilnya sangat peka terhadap suhu akhir. Bila terbaca 31,23 °C, kapasitasnya menjadi 35 J K⁻¹. Kalibrasi seperti ini perlu diulang beberapa kali, atau diganti dengan pemanas listrik seperti di 5.5.
:::

### Kalor yang bocor selama kita menunggu

Tidak ada isolasi yang sempurna. Setelah reaksi selesai, larutan hangat perlahan mendingin. Bila reaksinya sendiri memerlukan beberapa menit, sebagian kalor sudah pergi sebelum termometer mencapai puncak. Suhu tertinggi yang terbaca karena itu lebih rendah daripada suhu yang seharusnya dicapai.

Obatnya sederhana. Catat suhu sejak sebelum pencampuran sampai beberapa menit sesudahnya. Bagian akhir grafik berupa garis yang hampir lurus. Tarik garis itu mundur sampai saat pencampuran, dan baca suhunya di sana (Gambar 6.6).

![Gambar 6.6 Rekaman suhu setelah dua larutan dicampur pada menit ke-5. Garis putus-putus memperpanjang pendinginan ke belakang. Bandingkan ujungnya dengan puncak kurva. Data model.](fig/termogram.png){width=76%}

::: {.contoh}
**Contoh 6.20 · Membaca suhu yang tidak pernah tercapai**

Pada Gambar 6.6 suhu awalnya 25,00 °C dan puncak yang terbaca 27,87 °C. Sesudah reaksi selesai tercatat 27,78 °C pada menit ke-15 dan 27,54 °C pada menit ke-25. Pencampuran terjadi pada menit ke-5. Berapa Δ*T* yang benar? Berapa persen kesalahan bila puncaknya yang dipakai?

**Perkiraan.** Suhu turun 0,024 K setiap menit. Mundur sepuluh menit dari menit ke-15 menambah 0,24 K.

**Penyelesaian.** Kemiringannya $(27{,}54 - 27{,}78)/10 = -0{,}024$ K menit⁻¹. Pada menit ke-5 garis itu berada di $27{,}78 + 0{,}24 = 28{,}02$ °C, sehingga $\Delta T = 3{,}02$ K. Dari puncak hanya terbaca 2,87 K, atau 5,0% lebih kecil.

**Memahami hasil.** Garis itu menjawab pertanyaan khayalan, yaitu suhu yang akan terbaca seandainya reaksi selesai seketika. Untuk reaksi yang lambat, kebocoran selama reaksi tidak tetap, dan ahli kalorimetri memakai saat ketika kira-kira 60% kenaikan sudah tercapai sebagai titik mundurnya.
:::

::: {.contoh}
**Contoh 6.21 · Menentukan jumlah sampel sebelum percobaan**

Kamu ingin mengukur kalor pelarutan KNO₃, yang diperkirakan +35 kJ mol⁻¹, dalam 100 g air. Termometer dapat dibaca sampai 0,02 K, dan kamu menginginkan ketidakpastian Δ*T* sekitar 1%. Berapa gram garam diperlukan? Massa molarnya 101,1 g mol⁻¹.

**Perkiraan.** Dua pembacaan memberi ketidakpastian sekitar 0,03 K, jadi perubahan suhunya harus sekitar 3 K.

**Penyelesaian.** Dengan kapasitas kalor kira-kira $100 \times 4{,}18 + 40 = 458$ J K⁻¹, penurunan 3 K memerlukan 1,37 kJ. Jumlah garamnya $1{,}37/35 = 0{,}039$ mol, atau sekitar 4,0 g.

**Memahami hasil.** Memakai 0,4 g akan memberi perubahan 0,3 K dan ketidakpastian 10%, betapapun telitinya penimbangan. Menghitung mundur dari ketelitian yang diinginkan hampir selalu menghemat satu hari kerja di laboratorium.
:::

::: {.terapan}
**Terapan · Kalorimeter untuk beberapa miligram**

Obat baru, polimer, atau lemak cokelat sering hanya tersedia dalam jumlah sedikit. Alat **kalorimetri pemindaian diferensial** (DSC) menghangatkan dua cawan kecil dengan laju yang sama. Satu cawan berisi sampel dan satu lagi kosong. Yang dicatat adalah selisih daya yang diperlukan agar keduanya tetap bersuhu sama.

Selama tidak ada perubahan fase, selisih daya itu sebanding dengan kapasitas kalor. Untuk sampel 8,0 mg yang dipanaskan 10 K setiap menit, selisih 2,4 mW berarti $C_p = (2{,}4 \times 10^{-3}\ \text{W})/(0{,}167\ \text{K s}^{-1}) = 14$ mJ K⁻¹, atau 1,8 J g⁻¹ K⁻¹. Ketika sampel meleleh, dayanya melonjak dan luas puncaknya memberi entalpi peleburan. Produsen cokelat memakai puncak itu untuk memeriksa bentuk kristal lemaknya.
:::

::: {.kuis}
**Kuis cepat 6.3** Setelah kalibrasi, air di sekeliling bom diganti dengan jumlah yang 5% lebih sedikit tanpa mengulang kalibrasi. Apakah kalor pembakaran yang dihitung akan terlalu besar atau terlalu kecil?
:::
