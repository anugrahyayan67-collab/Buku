## 1.4 Suhu dan hukum ke-nol termodinamika

Kita baru saja memutuskan arah aliran kalor dengan menyebut sisi kiri lebih hangat. Di laboratorium, keputusan itu sering bertumpu pada ujung sebuah termometer. Begitu ujung yang dingin dicelupkan ke air hangat, bacaannya mulai naik. Selama angka itu masih berubah, termometer sendiri sedang menghangat karena menerima kalor dari air. Yang langsung terbaca pada skala adalah keadaan termometer.

Anggap wadah terlindung dari pengaruh luar dan air diaduk perlahan agar suhunya merata. Setelah cukup lama, air dan ujung termometer mencapai **kesetimbangan termal**. Pada saat itu tidak ada lagi aliran kalor bersih di antara keduanya. Barulah kita mempunyai alasan untuk memakai bacaan termometer sebagai suhu air.

Sekarang ada dua sampel yang harus tetap terpisah. Pada sampel pertama, termometer mencapai bacaan tetap 25,0 °C. Setelah dipindahkan ke sampel kedua dan dibiarkan sampai setimbang, termometer menunjukkan angka yang sama. Kita biasa menyimpulkan bahwa kedua sampel bersuhu sama, meskipun keduanya belum pernah saling bersentuhan. Kesimpulan sehari-hari ini mengandalkan suatu keteraturan yang sangat penting dalam pengukuran suhu.

::: {.inti}
**Hukum ke-nol termodinamika.** Jika benda A berada dalam kesetimbangan termal dengan benda B, dan B berada dalam kesetimbangan termal dengan benda C, maka A juga berada dalam kesetimbangan termal dengan C.
:::

Dalam percobaan tadi, kedua sampel berperan sebagai A dan C, sedangkan termometer menjadi perantara B. Selama keadaan kedua sampel tetap terjaga dan bacaan itu mewakili keadaan termal B yang sama, kita dapat meramalkan apa yang akan terjadi jika kedua sampel diberi kesempatan bertukar kalor. Tidak akan ada aliran kalor bersih di antara keduanya. Besaran yang sama nilainya pada benda-benda yang setimbang termal satu sama lain itulah **suhu**.

Ada satu hal kecil yang perlu diperhatikan saat mengukur setetes cairan. Termometer yang besar dan dingin mungkin menyerap cukup banyak kalor hingga suhu tetes itu turun. Keduanya tetap dapat mencapai kesetimbangan, tetapi angka yang terbaca sekarang mewakili suhu akhir bersama. Untuk mendekati suhu tetes sebelum disentuh, kita memilih sensor kecil yang hanya memerlukan sedikit kalor untuk menghangat.

Panjang batang logam, volume cairan, dan hambatan kawat platina dapat berubah dengan suhu. Untuk mengubah sifat semacam itu menjadi bacaan suhu, kita perlu mengalibrasi alat. Dua jenis termometer yang sepakat di dua titik kalibrasi masih dapat berbeda di antaranya karena sifat yang kita ukur berubah dengan cara yang berbeda.

Satuan SI untuk suhu termodinamika $T$ adalah **kelvin** (K). Definisi kelvin menetapkan nilai tetapan Boltzmann $k_\mathrm{B}$, yang menghubungkan skala suhu dengan skala energi. Nol pada skala ini disebut **nol mutlak**. Skala Celsius memiliki ukuran selang yang sama, dengan titik nol yang digeser. Untuk suhu Celsius $\theta$ berlaku

$$
\frac{\theta}{{}^\circ\mathrm{C}}=\frac{T}{\mathrm{K}}-273{,}15. \qquad \text{(1.3)}
$$

Di sini $T/\mathrm{K}$ menyatakan angka suhu jika dilaporkan dalam kelvin. Perhatikan air yang menghangat dari 10 °C ke 20 °C. Pada skala kelvin, perubahan yang sama berlangsung dari 283,15 K ke 293,15 K. Selisihnya tetap sepuluh karena ketika kita mengurangkan dua suhu, pergeseran titik nol ikut terhapus.

Pada pembagian, pergeseran itu masih ikut menentukan hasil. Membagi 20 dengan 10 memberi 2, sedangkan membagi 293,15 dengan 283,15 memberi kira-kira 1,035. Jadi suhu termodinamikanya naik sekitar 3,5%. Untuk mengatakan berapa kali suhu akhir dibandingkan dengan suhu awal, kita memerlukan skala yang titik nolnya mempunyai arti fisik. Itulah alasan kita memakai kelvin dalam perbandingan suhu berikut.

### Bagaimana tekanan gas memberi tahu kita suhu?

Sekarang kita akan memanfaatkan tekanan untuk mengukur suhu. Bayangkan sebuah bola kecil berisi gas yang dihubungkan dengan pengukur tekanan. Saat bola dicelupkan ke air hangat, gas di dalamnya ikut menghangat. Jika banyaknya gas dan volume yang tersedia tetap, tekanannya naik. Tekanan yang kita baca di sini adalah tekanan gas di dalam bola terhadap vakum, yang disebut **tekanan absolut**. Tabel memakai kilopascal (kPa), satuan tekanan dengan 100 kPa sama dengan 1 bar.

Mengetahui bahwa angka pada alat naik sudah cukup untuk mengurutkan dua suhu. Untuk membaca berapa kelvin suhunya, kita perlu mengetahui seberapa besar kenaikan tekanan yang menyertai setiap kenaikan suhu. Kita uji dahulu dengan termometer pembanding. Misalkan hasilnya mengikuti data ilustratif berikut.

| Suhu pembanding (K) | Tekanan absolut (kPa) | Tekanan per kelvin (kPa K⁻¹) |
|---|---|---|
| 250 | 25,0 | 0,100 |
| 300 | 30,0 | 0,100 |
| 350 | 35,0 | 0,100 |

Dari baris pertama ke baris kedua, suhu naik seperlima dari nilai awalnya. Tekanan juga naik seperlima. Jika hanya mengetahui bahwa tekanan naik ketika gas dipanaskan, kita belum dapat meramalkan bacaan ketiga. Namun, bila perbandingan tekanan terhadap suhu tetap, pada 350 K kita mengharapkan 35,0 kPa. Baris terakhir memperlihatkan cara menguji dugaan itu.

Nilai 0,100 kPa K⁻¹ hanya berlaku untuk isian dan volume pada tabel. Termometer dengan isian lain akan memberi nilai yang berbeda, tetapi cara membandingkan dua tekanannya tetap sama. Namakan tekanan per kelvin tadi $c$. Pada suhu acuan $T_3$, tekanan gas $p_3$ mendekati $cT_3$. Pada suhu $T$ yang ingin kita ketahui, tekanan $p$ dari isian gas yang sama mendekati $cT$. Dengan membagi kedua tekanan, kita memperoleh

$$
\frac{p}{p_3}\approx\frac{cT}{cT_3}=\frac{T}{T_3}.
$$

Di sinilah pentingnya menjaga isian dan volume tetap. Jika sebagian gas lolos di antara pembacaan, kedua faktor $c$ bisa berbeda dan kita kehilangan alasan untuk mencoretnya. Untuk gas yang cukup renggang, perbandingan ini dapat dipakai untuk menaksir suhu dari satu suhu acuan. Indeks 3 menandai acuan yang akan kita gunakan.

Di dalam sel **titik tripel air**, es, air cair, dan uap air hadir bersama dalam kesetimbangan. Suhunya dapat direproduksi dengan teliti, sehingga kita bisa mencelupkan termometer ke lingkungan yang suhunya sudah diketahui, $T_3\approx273{,}16\ \mathrm{K}$. Sesudah mengukur $p_3$ di sana dan $p$ pada sampel, kita kalikan perbandingan tekanan yang tak bersatuan tadi dengan suhu acuan dalam kelvin.

$$
T\approx T_3\frac{p}{p_3}. \qquad \text{(1.4)}
$$

Angka 273,16 K menyatakan suhu acuan percobaan ini. Angka 273,15 pada persamaan (1.3) menyatakan pergeseran tepat antara dua skala. Selisihnya menempatkan titik tripel air di sekitar 0,01 °C.

::: {.contoh}
**Contoh 1.4 · Termometer gas bervolume tetap**

Dalam percobaan ilustratif, termometer gas menunjukkan 26,66 kPa dalam sel titik tripel air dan 36,17 kPa dalam air yang mendidih. Kedua tekanan adalah tekanan absolut dalam kilopascal (kPa). Berapa suhu air mendidih menurut termometer ini?

**Perkiraan.** Tekanan naik sedikit lebih dari sepertiga nilai awal. Suhu kelvin seharusnya juga naik sedikit lebih dari sepertiganya.

**Penyelesaian.** Karena kedua tekanan memakai satuan yang sama, hasil baginya tidak bersatuan. Dari persamaan (1.4),

$$
T\approx273{,}16\ \mathrm{K}\times\frac{36{,}17\ \mathrm{kPa}}{26{,}66\ \mathrm{kPa}}
\approx370{,}6\ \mathrm{K}.
$$

Dengan menyimpan angka tambahan sampai akhir, kita peroleh

$$
\theta\approx(370{,}600-273{,}15)\,{}^\circ\mathrm{C}\approx97{,}5\,{}^\circ\mathrm{C}.
$$

**Memahami hasil.** Gas di dalam termometer sudah mencapai suhu air, sehingga 97,5 °C juga merupakan taksiran suhu air mendidih. Perhatikan apa yang dapat kita simpulkan dari kesetimbangan termal itu. Dinding bola memungkinkan kalor berpindah, tetapi cukup kaku untuk menahan perbedaan tekanan. Karena itulah kita dapat memakai suhu gas sebagai suhu air, sementara angka 36,17 kPa tetap milik gas di dalam bola. Kita perlu alat lain untuk mengetahui tekanan udara di atas air.
:::

::: {.terapan}
**Terapan · Air mendidih di dua laboratorium**

Di laboratorium pegunungan, berat udara di atas setiap meter persegi umumnya lebih kecil daripada di dekat pantai. Akibatnya, tekanan pada permukaan air dalam gelas terbuka lebih rendah. Saat dipanaskan, air menghasilkan uap yang tekanannya makin tinggi. Air mendidih ketika tekanan uap setimbangnya menyamai tekanan di atas permukaan, jika pengaruh kedalaman dan kelengkungan gelembung kita abaikan. Di pegunungan, syarat itu tercapai pada suhu lebih rendah.

Jika kamu memakai air mendidih untuk memeriksa termometer, catat juga tekanan udara setempat. Menyetel alat agar selalu menunjukkan 100 °C saat air mendidih dapat menggeser semua bacaan berikutnya. Angka 97,5 °C pada contoh adalah hasil latihan dan tidak menetapkan titik didih untuk kota tertentu.
:::

Ada cara untuk memeriksa apakah jenis gas yang kita pilih masih banyak memengaruhi hasil. Ulangi pengukuran pada dua lingkungan bersuhu tetap yang sama, kali ini dengan isian gas yang lebih sedikit. Untuk setiap isian, catat sepasang tekanan dan hitung satu rasio $p/p_3$. Jumlah gas boleh berbeda **antarpercobaan**, tetapi harus tetap **di dalam setiap pasangan**.

Jika kita menggambarkan rasio itu terhadap $p_3$, kita dapat memperkirakan nilai yang didekatinya ketika $p_3$ makin kecil. Memperpanjang pola data ke daerah di luar jangkauan pengukuran disebut **ekstrapolasi**. Meskipun kedua tekanan sama-sama mengecil, rasionya dapat mendekati nilai tertentu. Yang kita gunakan adalah kecenderungan rasio dari serangkaian isian, sebab mengosongkan bola sama sekali hanya akan memberi kita pembagian nol dengan nol. Dalam batas gas renggang, pengaruh jenis gas terhadap rasio itu makin kecil.

Untuk melihat seberapa dekat perkiraan kita dengan hasil pembanding, misalkan pengukuran terpisah memberi suhu acuan 370,50 K. Selisihnya sekitar 0,10 K. Besar selisih yang sama akan jauh lebih berarti jika kita sedang mengukur suhu 1 K. Karena itu kita membandingkannya dengan nilai acuan yang tidak nol. Dengan memakai angka sebelum pembulatan, **besar galat relatif** dalam persen menjadi

$$
\frac{|370{,}600\ \mathrm{K}-370{,}50\ \mathrm{K}|}{370{,}50\ \mathrm{K}}\times100\%
\approx0{,}027\%.
$$

Nilai ini menguji hasil pada data ilustrasi tersebut. Tanpa pemeriksaan alat dan pengulangan dengan isian berbeda, kita belum dapat memisahkan penyimpangan perilaku gas dari kesalahan pembacaan.

### Di mana garis tekanan mencapai nol?

Bayangkan suhu Celsius pada sumbu mendatar dan tekanan absolut pada sumbu tegak. Untuk satu isian gas renggang pada volume tetap, setiap penurunan suhu sebesar satu kelvin menurunkan tekanan hampir sama banyaknya. Jika garis lurus itu kita perpanjang ke kiri, tekanannya mencapai nol di sekitar −273,15 °C. Itulah letak 0 K. Memperpanjang garis lebih jauh akan menuntut tekanan absolut negatif, padahal tumbukan molekul gas pada dinding hanya dapat mendorong dinding ke luar.

Garis ini membantu kita memahami asal titik nol skala mutlak. Gas nyata dapat mengembun jauh sebelum mencapai titik itu, sehingga kita tidak dapat mengikuti garis sampai ujungnya dengan mendinginkan satu tabung. Perhatikan pula perbedaannya dengan percobaan sebelumnya. Di sana kita mengurangi isian gas pada suhu acuan tetap. Di sini kita membayangkan pendinginan pada jumlah gas tetap.

::: {.kuis}
**Kuis cepat 1.4** Suhu sebuah ruangan naik dari 20 °C menjadi 30 °C. Apakah suhu termodinamikanya naik 50%? Berapa kenaikan relatifnya dalam kelvin?
:::

