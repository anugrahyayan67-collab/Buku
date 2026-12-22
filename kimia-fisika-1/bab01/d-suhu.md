## 1.4 Suhu dan hukum ke-nol termodinamika

Saat ujung termometer yang dingin dicelupkan ke dalam air hangat, bacaannya mula-mula naik, lalu menetap. Bayangkan wadah terlindung dari pengaruh luar dan air diaduk perlahan agar suhunya merata. Pada mulanya kalor mengalir dari air ke termometer. Setelah keduanya mencapai **kesetimbangan termal**, tidak ada lagi aliran kalor bersih di antara keduanya.

Kita sering membandingkan suhu dua sampel yang harus tetap terpisah. Bagaimana sebuah termometer dapat menggantikan kontak langsung antara kedua sampel itu?

::: {.inti}
**Hukum ke-nol termodinamika.** Jika benda A berada dalam kesetimbangan termal dengan benda B, dan B berada dalam kesetimbangan termal dengan benda C, maka A juga berada dalam kesetimbangan termal dengan C.
:::

Besaran yang sama nilainya bagi benda-benda yang setimbang termal satu sama lain adalah **suhu**. Ambil termometer sebagai benda B. Jika termometer mencapai bacaan setimbang yang sama pada kedua sampel dan keadaan masing-masing sampel tetap terjaga, kita dapat menyimpulkan bahwa suhu keduanya sama. Dalam praktik, kita memilih termometer yang menyerap atau melepas cukup sedikit kalor sehingga perubahan suhu sampel dapat diabaikan.

Panjang batang logam, volume cairan, dan hambatan kawat platina dapat berubah dengan suhu. Untuk mengubah sifat semacam itu menjadi bacaan suhu, kita perlu mengalibrasi alat. Dua jenis termometer yang sepakat di dua titik kalibrasi masih dapat berbeda di antaranya karena sifat yang kita ukur berubah dengan cara yang berbeda.

Satuan SI untuk suhu termodinamika $T$ adalah **kelvin** (K). Definisi kelvin menetapkan nilai tetapan Boltzmann $k_\mathrm{B}$, yang menghubungkan skala suhu dengan skala energi. Nol pada skala ini disebut **nol mutlak**. Skala Celsius memiliki ukuran selang yang sama, dengan titik nol yang digeser. Untuk suhu Celsius $\theta$ berlaku

$$
\frac{\theta}{{}^\circ\mathrm{C}}=\frac{T}{\mathrm{K}}-273{,}15. \qquad \text{(1.3)}
$$

Di sini $T/\mathrm{K}$ berarti angka yang kita peroleh jika suhu dinyatakan dalam kelvin. Kenaikan 1 °C sama besarnya dengan kenaikan 1 K. Untuk membandingkan suhu dengan pembagian, kita perlu memakai skala mutlak.

### Bagaimana tekanan gas memberi tahu kita suhu?

Pada termometer gas, kita menjaga jumlah gas dan volume wadah tetap selama membandingkan dua suhu. Saat gas dipanaskan, tekanannya naik. Kita membaca tekanan terhadap ruang hampa (vakum), yaitu **tekanan absolut**. Pada gas yang cukup renggang, perbandingan dua tekanan absolut mendekati perbandingan suhu kelvinnya.

Sebagai acuan, gunakan sel **titik tripel air**, tempat es, air cair, dan uap air berada bersama dalam kesetimbangan. Pada ketelitian yang kita perlukan, suhunya $T_3\approx273{,}16\ \mathrm{K}$. Jika tekanan gas dalam termometer pada suhu itu adalah $p_3$ dan pada suhu yang dicari adalah $p$, maka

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
\theta\approx(370{,}600045-273{,}15)\,{}^\circ\mathrm{C}\approx97{,}5\,{}^\circ\mathrm{C}.
$$

**Memahami hasil.** Air dapat mendidih di bawah 100 °C bila tekanan di atas permukaannya cukup rendah. Angka 36,17 kPa adalah tekanan gas di dalam termometer. Untuk mengetahui tekanan di atas air, kita memerlukan pengukuran lain.
:::

::: {.terapan}
**Terapan · Air mendidih di dua laboratorium**

Di laboratorium pegunungan, berat udara di atas setiap meter persegi umumnya lebih kecil daripada di dekat pantai. Akibatnya, tekanan pada permukaan air dalam gelas terbuka lebih rendah. Saat dipanaskan, air menghasilkan uap yang tekanannya makin tinggi. Air mendidih ketika tekanan uap setimbangnya menyamai tekanan di atas permukaan, jika pengaruh kedalaman dan kelengkungan gelembung kita abaikan. Di pegunungan, syarat itu tercapai pada suhu lebih rendah.

Jika kamu memakai air mendidih untuk memeriksa termometer, catat juga tekanan udara setempat. Menyetel alat agar selalu menunjukkan 100 °C saat air mendidih dapat menggeser semua bacaan berikutnya. Angka 97,5 °C pada contoh adalah hasil latihan dan tidak menetapkan titik didih untuk kota tertentu.
:::

Untuk menguji pendekatan (1.4), kita dapat mengulang percobaan dengan isian gas yang makin sedikit. Dalam setiap pasangan pengukuran, jumlah gas dan volumenya dijaga tetap. Kita lalu memperkirakan nilai yang didekati rasio $p/p_3$ ketika $p_3$ mendekati nol. Cara ini disebut **ekstrapolasi**. Kita tidak mengosongkan termometer lalu membagi dua tekanan nol. Dalam batas gas renggang, pengaruh jenis gas terhadap rasio itu makin kecil.

Misalkan pengukuran pembanding dalam latihan ini memberi suhu acuan 370,50 K. Untuk menilai selisihnya terhadap ukuran besaran yang diukur, kita bagi besar selisih dengan nilai acuan. **Galat relatif** dalam persen menjadi

$$
\frac{|370{,}600045\ \mathrm{K}-370{,}50\ \mathrm{K}|}{370{,}50\ \mathrm{K}}\times100\%
\approx0{,}027\%.
$$

Nilai ini menguji hasil pada data ilustrasi tersebut. Tanpa pemeriksaan alat dan pengulangan dengan isian berbeda, kita belum dapat memisahkan penyimpangan perilaku gas dari kesalahan pembacaan.

### Di mana garis tekanan mencapai nol?

Bayangkan suhu Celsius pada sumbu mendatar dan tekanan absolut pada sumbu tegak. Untuk satu isian gas renggang pada volume tetap, setiap penurunan suhu sebesar satu kelvin menurunkan tekanan hampir sama banyaknya. Jika garis lurus itu kita perpanjang ke kiri, tekanannya mencapai nol di sekitar −273,15 °C. Itulah letak 0 K. Memperpanjang garis lebih jauh akan menuntut tekanan absolut negatif, padahal tumbukan molekul gas pada dinding hanya dapat mendorong dinding ke luar.

Garis ini membantu kita memahami asal titik nol skala mutlak. Gas nyata dapat mengembun jauh sebelum mencapai titik itu, sehingga kita tidak dapat mengikuti garis sampai ujungnya dengan mendinginkan satu tabung. Perhatikan pula perbedaannya dengan percobaan sebelumnya. Di sana kita mengurangi isian gas pada suhu acuan tetap. Di sini kita membayangkan pendinginan pada jumlah gas tetap.

::: {.kuis}
**Kuis cepat 1.4** Suhu sebuah ruangan naik dari 20 °C menjadi 30 °C. Apakah suhu termodinamikanya naik 50%? Berapa kenaikan relatifnya dalam kelvin?
:::

