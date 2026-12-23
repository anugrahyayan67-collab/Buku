## 4.3 Potensial Lennard–Jones

Kita sudah tahu mengapa dua atom netral saling menarik dan mengapa keduanya menolak bila terlalu dekat. Yang belum kita ketahui adalah di jarak berapa tarikan berganti menjadi tolakan. Untuk menjawabnya, kita ikuti energi pasangan itu ketika jaraknya diubah.

### Membuat dua pengaruh tampak pada satu kurva

Kita pilih dua atom argon. Jarak kedua intinya kita sebut $r$ dan energi interaksinya kita pilih nol ketika keduanya terpisah tak terhingga.

Ambil sebuah atom di kiri sebagai penanda dan bayangkan kita dapat memindahkan atom di kanan perlahan-lahan. Pada jarak yang sangat jauh energi interaksi hampir nol. Ketika kita mendekatkan keduanya sedikit demi sedikit dari sana, tarikan membantu gerak tangan kita. Agar atom tidak memperoleh kelajuan, kita justru perlu menahannya. Energi yang bisa kita ambil selama gerak perlahan ini sama dengan penurunan energi potensial pasangan.

Pada suatu jarak, energi itu mencapai nilai terendahnya. Mulai dari sana, tangan kita harus mendorong. Mendekatkan kedua atom lebih jauh kini memerlukan energi. Jika setiap kali berpindah kita mencatat jarak dan perubahan energi, kita dapat membangun bentuk kurva bahkan sebelum mengetahui rumusnya. Di jarak pendek kurva menanjak tajam seperti dinding, di jarak jauh kurva mendekati nol dari bawah, dan di antara keduanya terdapat sebuah cekungan.

Agar kurva berbagai pasangan atom dapat dibandingkan, kita memerlukan dua ukuran. Yang pertama berupa panjang, kita sebut $\sigma$, agar jarak dapat dinyatakan sebagai kelipatan ukuran khas pasangan. Yang kedua berupa energi, $\varepsilon$, yang menyatakan seberapa dalam dasar cekungan di bawah acuan dua atom yang berjauhan. Karena $\sigma/r$ tak bersatuan, setiap pangkatnya juga tak bersatuan. Faktor di depan kurunglah yang memberi hasil akhir dalam satuan energi.

Dalam model sederhana untuk sepasang atom seperti argon, suku dispersi pada jarak cukup jauh mengikuti ketergantungan $-1/r^6$. Kita memerlukan suku positif yang bertambah lebih cepat ketika jarak mengecil. Model Lennard–Jones memilih pangkat dua belas. Lihat bagaimana selisih dua pangkat ini menghasilkan tiga daerah pada satu kurva.

$$
V(r) = 4\varepsilon\left[\left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^6\right] . \qquad \text{(4.2)}
$$

Di sini $V(r)$ menyatakan energi potensial satu pasangan dalam joule. Lambang *V* dengan argumen *r* membedakannya dari volume wadah. Suku $r^{-6}$ bertanda negatif adalah tarikan dispersi, yang melemah perlahan dengan jarak. Suku $r^{-12}$ adalah tolakan, yang lemah pada jarak jauh tetapi naik sangat curam pada jarak dekat. Pangkat 12 adalah pilihan model yang praktis karena merupakan dua kali pangkat 6. Untuk membaca Gambar 4.4, mulai dari kanan dan cari dahulu dasar cekungan. Setelah itu teruskan ke kiri sampai kedua suku sama besar. Di sana $r=\sigma$. Jarak ini sering dipakai sebagai ukuran efektif atom dalam model.

![Gambar 4.4 Potensial Lennard–Jones untuk argon dengan $\sigma=0{,}3405$ nm. Sumbu tegak menyatakan energi per mol pasangan. Dasar cekungan berada di sebelah kanan titik yang berenergi nol.](fig/lj.png)

Cobalah membaca satu titik pada kurva itu dengan membagi jarak oleh $\sigma$. Pada $r=2\sigma$, suku pangkat enam bernilai $1/64$, sedangkan suku pangkat dua belas hanya $1/4096$. Suku yang dikurangkan jauh lebih besar, sehingga energi masih sedikit di bawah nol. Ketika $r=\sigma$, kedua suku sama dengan satu dan saling menghapus. Pada jarak yang lebih kecil lagi, $\sigma/r$ melebihi satu sehingga suku berpangkat dua belas mengambil alih. Kini kita dapat menjelaskan peralihan tanda energi tanpa menghafal bentuk gambar.

### Mengapa gaya dibaca dari kemiringan?

Letakkan kembali atom kanan sedikit di sebelah kanan dasar cekungan. Geser atom itu sedikit menjauhi pasangannya. Kurva naik, jadi energi harus kita berikan. Artinya, tarikan pasangannya melawan geseran ke kanan tadi. Jika kita melepaskan penahan saat atom diam di titik itu, percepatan awalnya mengarah ke kiri.

Supaya besarnya gaya juga dapat ditaksir, perhatikan gerak yang sangat pendek, sepanjang $\Delta r$. Selama selang itu, misalkan gaya hampir tetap. Kerja oleh gaya interaksi sepanjang arah radial kira-kira $F_r\Delta r$. Jika gaya melakukan kerja positif, energi potensial berkurang sebesar kerja tersebut. Dengan arah positif menuju jarak yang makin besar, kita memperoleh

$$
\Delta V\approx-F_r\Delta r,\qquad
F_r\approx-\frac{\Delta V}{\Delta r}.
$$

Ketika selang yang dipakai makin pendek, garis yang menghubungkan dua titik mendekati garis singgung. Kita menulis kemiringan setempat itu sebagai $dV/dr$, sehingga $F_r=-dV/dr$. Tanda minus itu menyatakan apa yang baru saja kita temukan, yaitu bahwa gaya mengarah ke sisi tempat energi berkurang. Jika energi satu pasangan dinyatakan dalam joule dan jarak dalam meter, hasil bagi joule per meter sama dengan newton. Untuk grafik yang memakai energi per mol pasangan, bagi dahulu energi molar dengan tetapan Avogadro bila yang dicari adalah gaya pada satu atom.

Bayangkan sekarang kita menggeser seluruh kurva energi ke atas dengan menambahkan suatu tetapan. Selisih ketinggian antara dua titik yang berdekatan tetap sama. Dengan demikian, letak titik potong dengan sumbu mendatar bisa berubah tanpa memengaruhi gaya sedikit pun. Sebaliknya, dasar cekungan tetap berada di tempat yang sama karena kemiringannya tetap nol di sana.

Pada kurva Lennard–Jones kita dapat menentukan kedua jarak itu secara terpisah. Perpotongan dengan sumbu mendatar memberi jarak saat energi nol, sedangkan garis singgung mendatar menunjukkan letak gaya nol.

::: {.contoh}
**Contoh 4.7 · Seberapa kuat tarikan antaratom argon?**

Gunakan parameter model argon berikut, $\sigma = 0{,}3405$ nm dan $\varepsilon/k_\mathrm{B} = 119{,}8$ K. (a) Pada jarak berapa energi potensialnya minimum? (b) Nyatakan kedalaman sumur per mol pasangan dalam kJ mol⁻¹ dan bandingkan dengan *RT* pada 298 K dan pada 87,3 K.

**Perkiraan.** Dasar cekungan pada Gambar 4.4 sedikit di kanan 0,34 nm dan dekat −1 kJ mol⁻¹. Karena 298 K lebih tinggi daripada 119,8 K, kita menduga energi termal per mol lebih besar daripada kedalaman sumur pada suhu kamar.

**Penyelesaian.** (a) Kita dapat menemukan dasar sumur tanpa menurunkan fungsi berpangkat dua belas. Misalkan $x=(\sigma/r)^6$. Karena $(\sigma/r)^{12}=x^2$, kita bisa melengkapkan kuadrat.

$$
V(r)=4\varepsilon(x^2-x)=4\varepsilon\left(x-\tfrac12\right)^2-\varepsilon.
$$

Kuadrat terkecil bernilai nol, sehingga nilai minimum energi adalah $-\varepsilon$ saat $x=\tfrac12$. Jadi $(r/\sigma)^6=2$ dan $r_\mathrm{min}=2^{1/6}(0{,}3405\ \mathrm{nm})=0{,}382$ nm.

(b) Kalikan energi satu pasangan dengan tetapan Avogadro $N_\mathrm{A}$. Karena $N_\mathrm{A}k_\mathrm{B}=R$, kita memperoleh $N_\mathrm{A}\varepsilon=(119{,}8\ \mathrm{K})(8{,}314\ \mathrm{J\,K^{-1}\,mol^{-1}})=0{,}996$ kJ mol⁻¹. Pada 298 K, $RT=2{,}48$ kJ mol⁻¹. Pada 87,3 K, $RT=0{,}73$ kJ mol⁻¹.

**Memahami hasil.** Pada 298 K, $RT$ sekitar dua setengah kali kedalaman sumur per mol pasangan. Pada 87,3 K, $RT$ tinggal 0,73 kali kedalaman sumur. Tarikan yang sama jadi lebih penting ketika suhu turun. Untuk menentukan fase argon kita masih perlu mengetahui tekanannya dan memperhitungkan interaksi dengan banyak tetangga.
:::

::: {.contoh}
**Contoh 4.8 · Gaya yang tersisa ketika energi sama dengan nol**

Pada jarak $\sigma$ dalam model argon, taksir gaya radial pada satu atom. Gunakan $\varepsilon/k_\mathrm B=119{,}8$ K dan $\sigma=0{,}3405$ nm.

**Perkiraan.** Di daerah itu kurva turun tajam ke kanan. Gaya harus positif, ke arah jarak yang lebih besar.

**Penyelesaian.** Kita memerlukan kemiringan tepat di satu titik. Untuk setiap suku berpangkat $r^{-n}$, turunannya adalah $-nr^{-n}/r$. Dengan tanda minus dari hubungan gaya terhadap kemiringan, persamaan (4.2) memberi

$$
F_r=\frac{24\varepsilon}{r}\left[2\left(\frac{\sigma}{r}\right)^{12}-\left(\frac{\sigma}{r}\right)^6\right].
$$

Pada $r=\sigma$, isi kurung menjadi $2-1=1$. Skala energi per pasangan adalah $(1{,}380649\times10^{-23}\ \mathrm{J\,K^{-1}})(119{,}8\ \mathrm K)=1{,}654\times10^{-21}$ J. Dengan jarak dalam meter diperoleh $24(1{,}654\times10^{-21})/(3{,}405\times10^{-10})=1{,}17\times10^{-10}$ N.

**Memahami hasil.** Dua suku energi saling menghapus pada jarak ini. Ketika diturunkan, keduanya mendapat pengali yang berbeda, 12 dan 6. Karena itu gayanya tidak ikut nol.
:::

### Sepasang atom yang melewati dasar cekungan

Gaya nol di dasar sumur belum memberi tahu kita apakah kedua atom sedang diam. Bayangkan keduanya mula-mula diam relatif satu sama lain pada jarak sedikit lebih besar daripada jarak minimum. Kita lepaskan penahannya dan abaikan pertukaran energi dengan lingkungan. Tarikan membuat jarak berkurang. Energi potensial yang hilang muncul sebagai energi kinetik gerak relatif.

Saat kedua atom melintasi jarak minimum untuk pertama kali, energi potensialnya paling rendah. Justru pada saat itulah kelajuan relatifnya paling besar untuk gerak lurus ini. Kedua atom masih mendekat walaupun seketika gaya nol. Setelah memasuki daerah tolakan, geraknya diperlambat sampai jaraknya mencapai nilai terkecil. Kemudian keduanya bergerak saling menjauh.

Ada dua peristiwa yang kini bisa kita pisahkan pada grafik. Di titik balik gerak, kelajuan relatif sepanjang garis penghubung kedua atom nol, tetapi gaya dapat besar. Di dasar cekungan, gaya nol, tetapi kelajuan dapat besar. Jika kita ingin kedua atom tetap diam pada jarak minimum, kita harus menempatkannya di sana dengan kecepatan relatif nol sejak awal dalam model klasik ini.

![Gambar 4.5 Energi dan gaya untuk satu model pasangan. Bacalah kedua panel pada jarak yang sama. Garis tegak di dasar sumur berimpit dengan titik nol gaya. Kedua sumbu tegak memakai besaran tanpa satuan.](fig/energi-gaya.png){width=95%}

::: {.contoh}
**Contoh 4.9 · Energi gerak saat melewati dasar sumur**

Sepasang atom dilepas dari keadaan diam relatif pada $r=2\sigma$. Ambil gerak segaris tanpa gangguan. Berapa energi kinetik gerak relatifnya saat melintasi dasar sumur, dalam kelipatan $\varepsilon$?

**Perkiraan.** Pada titik awal, energi potensialnya sudah sedikit negatif. Penurunan energi menuju dasar sumur karena itu sedikit kurang dari kedalaman sumur.

**Penyelesaian.** Karena tidak ada pertukaran energi dengan lingkungan dan pusat massa bergerak seragam, kita cukup mengikuti perubahan energi gerak relatif. Mula-mula $V/\varepsilon=4(1/4096-1/64)=-0{,}06152$. Di dasar nilainya −1. Energi kinetik bertambah sebesar selisih energi potensial awal dan akhir, yaitu $[-0{,}06152-(-1)]\varepsilon=0{,}93848\varepsilon$.

**Memahami hasil.** Energi total relatif tetap negatif. Untuk berpisah sampai sangat jauh, kedua atom memerlukan energi total setidaknya nol dalam acuan kita. Karena itu gerak menjauh sesudah pantulan akan berbalik lagi dalam model ini.
:::

::: {.kuis}
**Kuis cepat 4.3** Dua atom berada pada jarak $\sigma$. Apakah keduanya saling menarik, saling menolak, atau tidak mengalami gaya? Jelaskan dari kemiringan kurva.
:::
