## 5.4 Dari luas persegi panjang ke integral kerja

Mari kembali ke dua rekaman di awal bab. Untuk setiap langkah, angka yang kita perlukan adalah tekanan luar **sesudah** beban dikurangi. Beban yang sudah dipindahkan ke meja tidak ikut naik. Kita juga perlu mengetahui berapa liter tambahan ruang yang diperoleh gas sebelum beban diubah lagi.

Kita dapat menentukan beban yang tepat untuk membuat piston berhenti pada tanda yang kita inginkan. Misalnya, agar satu mol gas ideal kembali setimbang pada 300 K tepat di 20 L, tekanan luar harus sama dengan tekanan akhir gas di sana. Kita gunakan $R=0{,}08314$ L bar mol⁻¹ K⁻¹ karena kita sedang mencari tekanan dalam bar dari volume dalam liter.

$$
p_2=\frac{(1\ \mathrm{mol})(0{,}08314\ \mathrm{L\,bar\,mol^{-1}K^{-1}})(300\ \mathrm K)}{20\ \mathrm L}=1{,}2471\ \mathrm{bar}.
$$

Pada 10 L tekanan awalnya dua kali lipat, yaitu 2,4942 bar. Untuk memudahkan perbandingan, kita pertahankan beberapa angka tambahan selama menghitung. Angka itu berasal dari model. Kita belum menyatakan ketelitian alat apa pun.

### Satu langkah dibandingkan dengan dua langkah

Pada rekaman pertama, kita segera menurunkan tekanan luar menjadi 1,2471 bar dan menunggu. Pada rekaman kedua kita sisakan beban lebih besar agar piston berhenti dahulu di 15 L. Tekanan yang dibutuhkan pada perhentian ini adalah $24{,}942\ \mathrm{L\,bar}/15\ \mathrm L=1{,}6628$ bar. Setelah gas setimbang, tekanan luar baru diturunkan lagi menjadi 1,2471 bar.

Perhatikan sisi kiri kedua bidang berarsir di Gambar 5.5. Garis putus-putus melalui ketiga titik setimbang menyatakan tekanan yang akan kita baca **jika** gas setimbang pada 300 K di masing-masing volume. Garis bertangga yang membatasi arsiran mengikuti beban yang benar-benar dipasang.

![Gambar 5.5 Hasil hitungan untuk satu mol gas ideal. Sisi atas bidang berarsir menunjukkan tekanan luar. Pada bagian 15–20 L kedua beban sama.](fig/tangga.png)

Bidang berarsir mempunyai lebar dalam liter dan tinggi dalam bar. Mengalikan keduanya persis sama dengan menghitung besar kerja dalam liter bar. Ketika kita mengangkat anak timbangan dari baki pada volume tetap, garis tekanan luar turun tegak. Lebar langkah tegak itu nol, sehingga kita tidak menambah kerja volume gas pada saat penggantian beban. Tentu orang yang memindahkan anak timbangan bisa saja melakukan kerja. Batas sistem kita tetap mengelilingi gas.

::: {.contoh}
**Contoh 5.8 · Menemukan selisih kerja langsung pada gambar**

Hitung kerja pada gas untuk kedua rekaman. Periksa selisihnya dari bagian gambar yang hanya diarsir pada percobaan kedua.

**Perkiraan.** Kedua piston bergerak keluar, jadi kedua kerja bertanda negatif. Pada 5 L pertama, rekaman kedua memakai tekanan sekitar 0,4 bar lebih tinggi. Tambahan energi yang keluar semestinya sekitar $0{,}4\times5\times100$ J atau 200 J.

**Penyelesaian.** Dalam satu langkah, kerja pada gas adalah $-(1{,}2471\ \mathrm{bar})(10\ \mathrm L)=-12{,}471$ L bar atau −1 247,10 J. Untuk dua langkah, tulis satu baris bagi setiap beban yang ikut terangkat.

| Selang volume | Tekanan luar | Kerja pada gas |
|---|---:|---:|
| 10 hingga 15 L | 1,6628 bar | −831,40 J |
| 15 hingga 20 L | 1,2471 bar | −623,55 J |
| Seluruh pemuaian | Berganti sekali | −1 454,95 J |

Bagian tambahan pada gambar lebarnya 5 L dan tingginya $1{,}6628-1{,}2471=0{,}4157$ bar. Luasnya 2,0785 L bar atau 207,85 J.

**Memahami hasil.** Kita tahu persis kapan gas menyerahkan tambahan 207,85 J itu. Seluruh selisih terjadi sebelum piston mencapai 15 L. Seandainya kita hanya mengamati separuh terakhir perjalanan, kedua percobaan akan memberikan catatan kerja yang sama untuk bagian yang kita saksikan.
:::

### Sampai seberapa jauh beban dapat ditambah?

Bayangkan anak timbangan kita ganti dengan pasir. Setiap kali sedikit pasir diambil, piston naik sedikit lalu berhenti lagi. Dengan langkah lebih pendek, kita dapat membiarkan lebih banyak pasir di baki selama bagian awal setiap langkah. Kurva pada Gambar 5.5 menurun ke kanan, sehingga membagi satu langkah menjadi dua menaikkan tinggi persegi panjang pertama tanpa menurunkan yang kedua.

Pada Gambar 5.6, pilih volume 13 L, di antara tanda 12 dan 15 L. Lihat berapa jauh bagian atas anak tangga masih berada di bawah kurva halus. Celah itu menyusut ketika kita mengurangi lebar langkah. Kita dapat mengukur apa artinya bagi kerja dengan menjumlahkan semua persegi panjang.

![Gambar 5.6 Hasil hitungan dengan empat dan dua belas pengurangan beban. Setiap anak tangga menyentuh kurva kesetimbangan di ujung kanannya. Luas celah berkurang ketika langkah diperkecil.](fig/pasir.png)

Misalkan langkah ke-$i$ dimulai pada $V_{i-1}$ dan berakhir pada $V_i$. Dengan tekanan luar tetap $p_{\mathrm{luar},i}$ selama langkah itu, kerja total pada gas adalah

$$
w=-\sum_{i=1}^{N}p_{\mathrm{luar},i}(V_i-V_{i-1}).
$$

Huruf Yunani $\sum$ meminta kita melakukan persis apa yang kita lakukan pada tabel tadi, yakni menjumlahkan semua baris. Jika tekanan lawan berubah secara mulus, kita masih bisa membagi rekaman menjadi irisan pendek. Pada irisan yang cukup sempit, perubahan tekanan begitu kecil sehingga hasil kali satu tinggi dengan satu lebar mendekati luasnya. Nilai yang didekati jumlah itu ketika lebar irisan terbesar menuju nol disebut **integral**.

$$
w_\mathrm{volume}=-\int_{V_1}^{V_2}p_\mathrm{luar}\,dV. \qquad \text{(5.5)}
$$

Di sini $dV$ mengingatkan kita bahwa lebar irisan dibaca pada sumbu volume. Pada pemampatan kita menelusuri sumbu dari kanan ke kiri sehingga setiap perubahan volume negatif. Tanda di depan integral lalu memberi kerja positif. Jika piston berbalik arah di tengah perjalanan, hitung bagian maju dan mundurnya secara terpisah menurut urutan waktu. Satu volume dapat dilalui dua kali dengan dua beban berbeda.

::: {.contoh}
**Contoh 5.9 · Pegas yang makin kuat menahan piston**

Piston mendatar bergerak perlahan dari 2,00 L hingga 5,00 L. Selama itu tekanan luar total meningkat lurus dari 1,00 menjadi 1,60 bar karena pegas tertekan. Berapa kerja pada gas?

**Perkiraan.** Tekanan selalu di antara 1,00 dan 1,60 bar. Untuk perubahan 3 L, besar kerja harus di antara 300 dan 480 J.

**Rencana.** Kita tahu bentuk garis tekanan luar sehingga dapat menghitung integralnya dengan geometri. Kita tidak memerlukan suhu ataupun jenis gas.

**Penyelesaian.** Bagian bawah bidang berupa persegi panjang setinggi 1,00 bar. Tambahan di atasnya berupa segitiga setinggi 0,60 bar dengan alas yang sama, 3,00 L. Karena energi keluar, hasilnya

$$
w=-\left[(1{,}00\ \mathrm{bar})(3{,}00\ \mathrm L)+\tfrac12(0{,}60\ \mathrm{bar})(3{,}00\ \mathrm L)\right]=-390\ \mathrm J.
$$

**Memahami hasil.** Memakai tekanan rata-rata kedua ujung, 1,30 bar, memberi hasil yang tepat karena garisnya lurus. Jika pegas baru mulai tertekan menjelang akhir, bidang segitiganya menyempit walaupun kedua tekanan ujung sama. Kita perlu mengetahui bentuk rekamannya.
:::

### Makna batas reversibel

Pada percobaan pasir, ada dua hal yang secara fisik berbeda. Kita dapat mengecilkan selang pembacaan kamera tanpa mengubah beban yang ditanggung piston. Hasilnya hanya rekaman yang lebih teliti tentang proses lama. Sebaliknya, mengambil pasir dalam porsi yang makin kecil mengubah beban itu sendiri dan dengan demikian mengubah kerja yang diterima lingkungan.

Dalam batas ketika gaya dari kedua sisi hampir mengimbangi satu sama lain, sedikit sekali tambahan pasir sudah cukup untuk membalik arah gerak. Agar seluruh proses dapat dibalik, kita juga harus dapat membalik perpindahan energi melalui dinding dengan perubahan suhu yang sangat kecil. Jika gesekan masih menghangatkan dinding baik saat naik maupun turun, mengembalikan posisi piston tidak mengembalikan keadaan dinding dan lingkungannya.

Kita menyebut proses **reversibel** jika arah proses dapat dibalik melalui perubahan yang amat kecil sehingga sistem dan lingkungan dapat dipulihkan tanpa meninggalkan perubahan lain. Proses yang melewati deretan keadaan sangat dekat dengan kesetimbangan disebut kuasistatik. Gerak lambat membantu mendekati kondisi kuasistatik, tetapi gesekan memberi contoh mengapa kelambatan saja belum menjamin reversibilitas. Pada kesetimbangan tepat, tidak ada lagi selisih gaya yang memulai gerak dari diam. Karena itu kita berbicara tentang batas deretan percobaan, dengan waktu tunggu yang makin panjang.

Pada batas mekanis tanpa gesekan tersebut, tekanan luar mendekati tekanan gas di sepanjang lintasan. Untuk gas ideal yang suhunya tetap, tinggi irisan sekarang dapat kita nyatakan sebagai $nRT/V$. Faktor $nRT$ tetap sehingga dapat dikeluarkan dari penjumlahan.

$$
w_\mathrm{rev}=-nRT\int_{V_1}^{V_2}\frac{dV}{V}.
$$

Makna lebar $dV$ kini bergantung pada volume saat itu. Tambahan 1 L pada 10 L merupakan sepersepuluh volume semula, sedangkan 1 L pada 20 L hanya seperduapuluh. Yang dijumlahkan adalah perubahan relatif. Fungsi yang bertambah sebesar $dV/V$ untuk perubahan kecil itu adalah logaritma alami. Untuk menjaga agar yang masuk ke logaritma berupa perbandingan tanpa satuan, bayangkan sumbu baru $u=V/V_1$. Ujung kiri menjadi 1 dan ujung kanan menjadi $V_2/V_1$. Karena $du/u=dV/V$, hasilnya $\ln(V_2/V_1)-\ln 1$.

$$
w_\mathrm{rev}=-nRT\ln\frac{V_2}{V_1}
\qquad \text{(gas ideal, isotermal).} \qquad \text{(5.6)}
$$

::: {.contoh}
**Contoh 5.10 · Menilai manfaat pengurangan beban tambahan**

Bandingkan kerja yang diterima lingkungan pada rekaman pembuka dengan batas reversibel. Apakah seratus langkah sama lebar sudah cukup agar selisih relatifnya di bawah 1%?

**Perkiraan.** Luas kurva halus harus melebihi hasil dua tahap, 1 455 J. Seluruh kurva berada di bawah tekanan awal 2,4942 bar sehingga luasnya juga harus kurang dari 2 494,2 J.

**Penyelesaian.** Karena perbandingan volume $20/10=2$, besar kerja pada batas reversibel adalah $(1\ \mathrm{mol})(8{,}314\ \mathrm{J\,mol^{-1}K^{-1}})(300\ \mathrm K)\ln 2=1\,728{,}85$ J. Untuk $N$ langkah, tiap lebar sama dengan $10/N$ liter dan tinggi langkah ke-$i$ adalah 24,942 L bar dibagi volume di ujung kanannya. Sebagai contoh, pada empat langkah ujung pertama ada di 12,5 L sehingga tingginya 1,99536 bar.

| Banyak langkah | Energi yang diterima lingkungan | Kekurangan relatif terhadap batas |
|---|---:|---:|
| 1 | 1 247,10 J | 27,87% |
| 2 | 1 454,95 J | 15,84% |
| 4 | 1 582,63 J | 8,46% |
| 10 | 1 668,05 J | 3,52% |
| 100 | 1 722,63 J | 0,36% |

**Memahami hasil.** Seratus langkah memenuhi sasaran. Selisihnya masih sekitar 6,22 J, sehingga alat yang dapat membedakan 1 J masih mungkin memperlihatkannya. Keputusan untuk berhenti pada seratus langkah bergantung pada tujuan percobaan.
:::

::: {.otak}
**Otak-atik · Baki bergerak turun**

Bayangkan kita mengembalikan piston dari 20 L ke 10 L sekaligus dengan memasang tekanan luar akhir 2,4942 bar. Gambarkan lebih dulu persegi panjangnya. Kali ini seluruh bidang setinggi tekanan terbesar. Kerja masuk menjadi $+(2{,}4942\ \mathrm{bar})(10\ \mathrm L)=+2\,494{,}2$ J, sedangkan membalik lintasan reversibel hanya memerlukan 1 728,85 J.

Ketika memuai satu langkah, kita kehilangan kesempatan mengangkat sebagian beban. Selama pemampatan satu langkah kita memasang beban besar lebih awal daripada yang diperlukan. Kedua selisih dapat dilihat pada sisi yang berlawanan dari kurva yang sama.
:::

Untuk perbandingan tadi kita menetapkan keadaan ujung, satu bak bersuhu tetap, dan hanya kerja volume. Dalam keluarga proses ini, pemuaian reversibel memberikan kerja keluar terbesar dan pemampatan reversibel memerlukan kerja masuk terkecil. Bila kita menambahkan sumber panas bersuhu lain atau menggerakkan poros dari luar, kita telah mengubah apa yang diperbolehkan dalam perbandingan.

::: {.kuis}
**Kuis cepat 5.4** Pada pemuaian pembuka, seorang mahasiswa mengganti kurva reversibel dengan garis lurus yang menghubungkan kedua tekanan ujung. Gunakan luas trapesium untuk memperkirakan kerja keluar. Di sisi mana dari nilai reversibel hasilnya berada, dan bagaimana bentuk kurva menjelaskan selisih itu?
:::
