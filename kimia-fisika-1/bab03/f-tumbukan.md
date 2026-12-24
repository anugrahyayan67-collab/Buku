## 3.6 Tumbukan dan jalan bebas rata-rata

Dari Contoh 3.14 kita tahu bahwa dalam satu milidetik molekul oksigen rata-rata menempuh lintasan sepanjang hampir setengah meter. Sekarang bayangkan kita memberi tanda pada posisi molekul itu setiap kali ia bertumbukan. Jika kita menarik benang mengikuti semua ruas garis di antara tanda-tanda itu, panjang benang tetap menghitung seluruh perjalanan. Jarak antara kedua ujung benang dapat jauh lebih pendek.

Untuk memperkirakan panjang satu ruas, kita perlu memikirkan sesuatu yang belum diperlukan sewaktu menurunkan tekanan gas ideal, yaitu ukuran molekul saat berpapasan. Dua titik yang bergerak di ruang tiga dimensi hampir tidak pernah bertemu tepat di satu tempat. Dua bola berukuran kecil dapat bertumbukan walaupun lintasan pusatnya meleset satu sama lain.

### Seberapa dekat dua pusat harus lewat

Bayangkan dua bola keras yang masing-masing berjari-jari $r$. Saat permukaannya baru bersentuhan, pusat yang satu berjarak $r+r=2r$ dari pusat yang lain. Jarak ini sama dengan diameter satu bola, $d$. Jika kita mengikuti pusat bola yang bergerak dan untuk sementara menahan pusat tetangga diam, tumbukan mungkin terjadi bila jarak lintasan lurus ke pusat tetangga tidak melebihi $d$.

Lihat lingkaran putus-putus pada Gambar 3.9. Kita telah mengganti persoalan dua bola dengan satu pusat yang bergerak mendekati sasaran berjari-jari $d$. Luas sasaran efektif itu disebut **penampang tumbukan**. Untuk dua bola identik, $\sigma=\pi d^2$. Jika kita justru memakai $\pi r^2$, luasnya menjadi seperempat nilai yang diperlukan.

![Gambar 3.9 Di kiri, dua permukaan baru bersentuhan saat pusat terpisah sejauh dua jari-jari. Di kanan, sebuah titik bergerak menuju daerah sasaran berjari-jari d. Jalur bawah melintas di luar sasaran.](fig/sasaran.png){width=98%}

::: {.contoh}
**Contoh 3.16 · Dua diameter yang berlainan**

Dua jenis partikel model A dan B memiliki diameter efektif 0,30 dan 0,50 nm. Hitung penampang tumbukan pasangan A–B dan bandingkan dengan A–A.

**Perkiraan.** Untuk A–B, jarak antarpusat ketika bersentuhan harus berada di antara 0,30 dan 0,50 nm. Luas tumbukan lebih besar daripada A–A, tetapi tidak sebesar B–B.

**Penyelesaian.** Jumlah jari-jari kedua partikel adalah $0{,}15+0{,}25=0{,}40$ nm. Kita kuadratkan jarak ini setelah penjumlahan. Hasilnya $\sigma_{\mathrm{AB}}=\pi(0{,}40)^2\approx0{,}50$ nm². Untuk A–A, luasnya $\pi(0{,}30)^2\approx0{,}28$ nm². Rasio menggunakan angka sebelum pembulatan adalah $(0{,}40/0{,}30)^2\approx1{,}78$.

**Memahami hasil.** Penampang meningkat sekitar 78% walaupun jarak kontaknya bertambah sekitar 33%. Dalam satuan SI, 1 nm² sama dengan $(10^{-9}\ \mathrm m)^2=10^{-18}$ m². Penampang A–B sekitar $5{,}0\times10^{-19}$ m².
:::

### Dari luas sasaran ke banyaknya pertemuan

Bayangkan satu partikel bergerak relatif terhadap tetangganya sejauh $\ell$ selama selang pendek. Sepanjang geraknya, daerah yang dapat menghasilkan tumbukan menyapu bentuk silinder berpenampang $\sigma$ dan panjang $\ell$. Volume sapuan adalah $\sigma\ell$. Jika dalam satu meter kubik terdapat $C_N=N/V$ pusat partikel yang tersebar merata, banyaknya pusat yang diharapkan berada di dalam sapuan adalah $C_N\sigma\ell$. Hasil ini bisa berupa pecahan karena kita berbicara tentang rata-rata dari banyak kesempatan.

![Gambar 3.10 Tampak samping daerah sapuan. Batas atas dan bawah terpisah 2d. Lingkaran penuh menandai pusat sasaran di dalam sapuan dan lingkaran kosong berada di luar. Panjang yang dipakai adalah jarak relatif.](fig/sapuan.png){width=96%}

Dalam gas, partikel sasaran juga bergerak. Dua partikel yang bergerak searah dengan kecepatan sama tidak saling menyusul, sedangkan dua yang berhadapan bisa mendekat dengan cepat. Kecepatan relatifnya adalah selisih dua vektor kecepatan. Kita perlu mengambil besar selisih itu untuk mengetahui panjang sapuan per sekon.

Untuk dua partikel sejenis dengan kecepatan bebas satu sama lain dan tersebar menurut Maxwell pada suhu yang sama, rata-rata kelajuan relatif adalah $\sqrt2\,\bar v$. Faktor ini berada di antara keadaan dua laju yang benar-benar searah dan dua laju sama besar yang saling berlawanan. Asalnya bisa dilihat dari satu komponen. Selisih dua komponen acak yang saling bebas memiliki varians sebesar jumlah kedua varians, yaitu dua kali varians satu komponen. Karena keduanya bersebaran normal, selisihnya tetap normal dengan lebar $\sqrt2$ kali semula. Ketiga komponen mengalami perubahan skala yang sama sehingga rata-rata besar kecepatan relatif juga dikalikan $\sqrt2$.

Banyaknya pertemuan rata-rata per sekon yang dialami **satu partikel** disebut frekuensi tumbukan $z$. Kalikan volume sapuan per sekon dengan rapat jumlah. Jika selama waktu yang panjang partikel menempuh panjang lintasan total $s$ dan mengalami $K$ tumbukan, jarak rata-rata antartumbukan mendekati $s/K$. Membagi pembilang dan penyebut dengan waktu yang sama memberi $\bar v/z$. Jarak rata-rata ini disebut **jalan bebas rata-rata**, $\lambda$.

$$
z=\sqrt2\,\sigma C_N\bar v,\qquad
\lambda=\frac{\bar v}{z}=\frac{1}{\sqrt2\,\sigma C_N}. \qquad \text{(3.13)}
$$

Produk m² dan m⁻³ memberi m⁻¹. Dikalikan kelajuan, hasilnya s⁻¹ seperti yang diperlukan untuk frekuensi. Dibalik, produk tadi memberi satuan panjang. Untuk gas renggang, $C_N=p/(k_\mathrm B T)$ dari persamaan gas ideal. Kita memperoleh bentuk yang dapat dipakai langsung dari manometer dan termometer.

$$
\lambda=\frac{k_\mathrm BT}{\sqrt2\,\pi d^2p},\qquad
\tau=\frac1z=\frac{\lambda}{\bar v}. \qquad \text{(3.14)}
$$

Di sini $\tau$ adalah waktu bebas rata-rata. Kita menggunakan kelajuan rata-rata karena pembilang jarak total tadi merupakan penjumlahan panjang lintasan. Menggunakan $v_\mathrm{rms}$ akan memasukkan pembobotan energi ke persoalan jarak.

::: {.contoh}
**Contoh 3.17 · Berapa kali nitrogen berbelok dalam satu nanodetik**

Anggap N₂ sebagai bola keras berdiameter efektif 0,370 nm pada 25 °C dan 1 atm. Gunakan $M=28{,}02$ g mol⁻¹. Tentukan $\lambda$, $z$ dan $\tau$. Diameter ini merupakan masukan model latihan.

**Perkiraan.** Pada suhu kamar, $k_\mathrm BT$ sekitar $4\times10^{-21}$ J. Penampangnya sekitar $4\times10^{-19}$ m² dan tekanannya sekitar $10^5$ Pa. Membagi energi dengan hasil kali luas dan tekanan memberi panjang sekitar $10^{-7}$ m sebelum memperhitungkan faktor $\sqrt2$.

**Penyelesaian.** Gunakan $d=3{,}70\times10^{-10}$ m, $p=101\,325$ Pa dan $T=298{,}15$ K. Karena satu joule sama dengan satu pascal meter kubik, satuan pada pembagian di bawah menyisakan meter.

$$
\lambda=\frac{(1{,}380649\times10^{-23})(298{,}15)}
{\sqrt2\,\pi(3{,}70\times10^{-10})^2(101\,325)}\ \mathrm m
\approx6{,}68\times10^{-8}\ \mathrm m.
$$

Dari (3.12), $\bar v\approx474{,}6$ m s⁻¹. Membagi kelajuan dengan panjang rata-rata 66,8 nm memberi $z\approx7{,}11\times10^9$ s⁻¹. Kebalikannya $\tau\approx1{,}41\times10^{-10}$ s, sekitar 0,141 ns.

**Memahami hasil.** Dalam satu nanodetik terdapat rata-rata sekitar tujuh tumbukan per molekul. Jarak di antara dua tumbukan rata-rata sekitar 181 diameter. Pada skala diameter sendiri, molekul dapat menempuh perjalanan yang panjang. Pada skala ruangan, ruas bebas itu amat pendek. Angka ini berlaku untuk model nitrogen yang kita pilih. Molekul pewangi di dalam udara menghadapi campuran dan penampang tumbukan yang berbeda.
:::

::: {.contoh}
**Contoh 3.18 · Dua cara menggandakan tekanan**

Dari keadaan Contoh 3.17, kita dapat melipatgandakan tekanan dengan mengurangi volume menjadi separuh pada suhu tetap. Kita juga dapat menggandakan suhu mutlak pada volume tetap. Dengan jumlah partikel dan diameter efektif tetap, bandingkan $\lambda$ dan $z$ akhir.

**Perkiraan.** Dalam pemampatan, tetangga menjadi lebih rapat. Dalam pemanasan pada volume tetap, banyaknya tetangga per meter kubik tidak berubah, tetapi partikel menyapu ruang lebih cepat.

**Penyelesaian.** Pada pemampatan, $C_N$ menjadi dua kali sedangkan $\bar v$ sama. Dari (3.13), $\lambda$ tinggal 33,4 nm dan $z$ menjadi sekitar $1{,}42\times10^{10}$ s⁻¹. Pada pemanasan, $C_N$ tetap, sedangkan $\bar v$ menjadi $\sqrt2$ kali semula. Maka $\lambda$ tetap 66,8 nm dan $z$ menjadi sekitar $1{,}00\times10^{10}$ s⁻¹.

**Memahami hasil.** Pembacaan manometer yang sama dapat menyembunyikan perbedaan panjang perjalanan bebas sampai dua kali lipat. Di (3.14), suhu pada pembilang menjelaskan mengapa menggunakan tekanan saja bisa menyesatkan.
:::

::: {.otak}
**Otak-atik · Siapa yang menghitung satu tumbukan dua kali**

Suatu simulasi mencatat 100 partikel dengan rata-rata enam pertemuan antarmolekul per partikel selama satu selang. Perkirakan jumlah peristiwa yang akan terlihat jika rekamannya diputar ulang.

Setiap kali A mengenai B, pencacah A dan pencacah B sama-sama maju satu. Ada 600 catatan, tetapi hanya 300 pertemuan berpasangan. Dalam gas sejenis dengan tumbukan biner, jumlah peristiwa antarmolekul per sekon adalah $Nz/2$. Jika yang dihitung adalah tumbukan pada satu dinding, partikel gas hanya menyumbang satu catatan per peristiwa. Pembagian dua tidak diperlukan untuk alasan ini.
:::

Di awal bab, kita mengabaikan ukuran partikel ketika menghitung volume yang dapat ditempatinya. Sekarang kita justru memerlukan diameter ketika memperkirakan pertemuan. Dua pilihan itu dapat dipakai bersama dalam gas renggang. Volume yang ditempati bola-bola sendiri sangat kecil dibandingkan dengan volume wadah, tetapi selama menempuh jalan yang panjang, bola kecil tetap dapat menyapu cukup ruang untuk bertemu banyak tetangga. Jika gas makin rapat, anggapan tentang ruang yang tersedia dan kebebasan gerak sebelum tumbukan perlu dinilai kembali.

### Saat batas wadah menentukan panjang perjalanan

Bayangkan tekanan nitrogen diturunkan sampai $10^{-6}$ torr pada suhu yang sama dengan Contoh 3.17. Karena 1 atm sama dengan 760 torr, rapat jumlahnya kini hanya satu bagian dalam $7{,}6\times10^8$ dari nilai semula. Rumus jalan bebas untuk tumbukan **antarmolekul** memberi $66{,}8\ \mathrm{nm}\times7{,}6\times10^8\approx51$ m. Padahal ruang alat mungkin hanya sepanjang 10 cm.

Tidak ada pertentangan di antara kedua ukuran itu. Jalan bebas 51 m menjawab seberapa panjang rata-rata lintasan sebelum sebuah partikel menemui partikel gas lain dalam model gas renggang yang luas. Di ruang kecil, ia dapat lebih dahulu menumbuk dinding, memantul dan memulai perjalanan baru. Bila hendak menaksir waktu sampai partikel pertama kali menyentuh sensor di seberang ruang itu, kita perlu memakai ukuran alat dan arah geraknya. Di dalam alat sekecil itu, panjang lintasan lurus ditentukan oleh jarak antardinding, dan perubahan kecil pada tekanan gas hampir tidak berpengaruh lagi.

::: {.kuis}
**Kuis cepat 3.6** Pada suhu dan diameter efektif tetap, tekanan gas diturunkan menjadi sepersepuluh nilai semula. Bandingkan kelajuan rata-rata, waktu bebas rata-rata dan banyaknya tumbukan antarmolekul per sekon per meter kubik.
:::
