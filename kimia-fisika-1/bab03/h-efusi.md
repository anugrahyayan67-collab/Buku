## 3.8 Efusi dan hukum Graham

Kini pindahkan perhatian dari ruangan ke dinding sebuah bejana. Pada suatu petak kecil di dinding, molekul datang dan memantul. Seandainya petak itu tiba-tiba diganti dengan bukaan, molekul yang semula akan mengenai petak tersebut bisa melintas ke ruang sebelah. Dengan demikian, pengetahuan tentang berapa sering dinding menerima tumbukan dapat kita pakai untuk meramalkan banyaknya partikel yang keluar.

Ada syarat penting pada percobaan bayangan ini. Jika bukaan lebar, molekul yang melintas dapat sering bertumbukan satu sama lain dan membentuk aliran bersama. Jika dindingnya tebal, lintasan ke sisi lain menyerupai perjalanan melalui saluran. Untuk menghubungkan laju keluar langsung dengan banyaknya kedatangan, kita pilih dinding tipis dengan bukaan yang jauh lebih besar daripada ukuran molekul tetapi jauh lebih kecil daripada jalan bebas rata-ratanya. Di seberang terdapat ruang bertekanan cukup rendah sehingga arus balik dapat diabaikan. Gas di sisi asal hampir setimbang dan kehilangan partikel cukup lambat sehingga sebarannya tetap mendekati Maxwell.

![Gambar 3.13 Dua bukaan dilihat dari samping. Di kiri, partikel yang mencapai bukaan tipis umumnya dapat lewat tanpa tumbukan tambahan. Di kanan, banyak tumbukan dapat terjadi pada skala lebar bukaan. Jejak merupakan sketsa dua keadaan, tanpa skala mutlak.](fig/bukaan.png){width=98%}

Gerak partikel melalui bukaan kecil dalam keadaan pertama disebut **efusi**. Dalam difusi pada subbab sebelumnya, molekul justru berkali-kali berubah arah di tengah medium. Kita dapat membedakan kedua keadaan dengan membandingkan dua panjang sebelum menghitung laju apa pun.

::: {.contoh}
**Contoh 3.22 · Apakah sebuah bukaan cukup kecil**

Jalan bebas suatu gas model pada tekanan awal adalah 60 nm. Bandingkan dengan bukaan berdiameter 6,0 µm. Bagaimana penilaian kita jika tekanan di sisi asal diperkecil menjadi 1/10 000 dari tekanan semula pada suhu tetap? Anggap sisi tujuan tetap mendekati vakum dan dinding sangat tipis.

**Perkiraan.** Satu mikrometer setara dengan seribu nanometer. Pada awalnya diameter bukaan berlipat-lipat lebih besar daripada jalan bebas. Setelah tekanan turun, jalan bebas berubah sangat besar sementara bukaan tetap sama.

**Penyelesaian.** Pakai rasio jalan bebas terhadap diameter bukaan $b$, yaitu $\lambda/b$. Karena satuan kedua panjang sama, hasilnya tidak bersatuan. Rasio semacam ini disebut **bilangan Knudsen** untuk skala panjang yang kita pilih. Pada awalnya $60/6\,000=0{,}010$. Menurunkan tekanan dengan faktor 10 000 menaikkan $\lambda$ menjadi 600 µm, sehingga rasionya menjadi $600/6{,}0=100$.

**Memahami hasil.** Pada keadaan pertama, perjalanan sepanjang lebar bukaan setara dengan sekitar seratus jalan bebas. Pada keadaan kedua, lebar bukaan hanya seperseratus jalan bebas. Model efusi jauh lebih beralasan pada keadaan kedua. Kata “kecil” baru mempunyai arti setelah ukuran pembandingnya ditentukan.
:::

### Menghitung partikel yang datang ke sebuah petak

Mulailah dengan gas yang seluruh partikelnya kita bayangkan memiliki kelajuan $v$ dan arah acak merata. Separuh dari semua arah menunjuk ke dinding yang kita pilih. Dalam kelompok yang mengarah ke dinding, partikel yang melaju hampir sejajar permukaan hanya dapat mencapai petak jika berangkat sangat dekat. Partikel yang datang tegak lurus masih dapat mencapainya dari jarak lebih jauh selama waktu yang sama.

Untuk arah yang membentuk sudut $\theta$ terhadap garis tegak lurus menuju dinding, jarak mendatar menuju dinding yang dapat ditempuh dalam waktu $\Delta t$ adalah $v\cos\theta\,\Delta t$. Jika kita ambil rata-rata $\cos\theta$ atas semua arah yang menghadap dinding **sebelum** memilih partikel yang tiba, hasilnya setengah. Jadi ada dua faktor setengah. Separuh arah menuju dinding, dan komponen normal rata-rata untuk separuh arah itu adalah setengah kelajuannya.

::: {.dalam}
**Lebih dalam · Menghitung rata-rata arah tanpa memilih sudut secara keliru**

Pada permukaan setengah bola berjari-jari satu, pita di antara sudut $\theta$ dan $\theta+d\theta$ memiliki luas $2\pi\sin\theta\,d\theta$. Semua arah sama mungkin berarti semua petak dengan luas sama mendapat peluang sama. Pita dekat sudut 90° jauh lebih luas daripada pita dengan lebar sudut yang sama dekat 0°.

Setelah membagi luas pita dengan luas setengah bola, kita mendapat bobot $\sin\theta\,d\theta$. Rata-rata yang dicari adalah $\int_0^{\pi/2}\cos\theta\sin\theta\,d\theta=1/2$, seperti terlihat dari antiturunan $\tfrac12\sin^2\theta$. Mengambil nilai kosinus pada sudut tengah 45° tidak memberikan rata-rata ini.
:::

Sekarang kembalikan variasi kelajuan. Banyaknya kedatangan pada setiap kelas sebanding dengan kelajuannya, sehingga rata-rata yang masuk adalah $\bar v$. Jika luas petak $A$ dan rapat jumlah partikel $C_N=N/V$, banyaknya partikel yang datang per sekon adalah

$$
\dot N_\mathrm{datang}=\tfrac14 C_N\bar v A. \qquad \text{(3.17)}
$$

Titik di atas $N$ menyatakan laju hitung partikel. Satuan partikel m⁻³ dikalikan m s⁻¹ dan m² menghasilkan partikel per sekon. Untuk petak yang menjadi bukaan ideal, nilai ini sama dengan laju keluar satu arah. Kita juga dapat melihat lagi asal kuadrat kelajuan pada tekanan. Menghitung **kedatangan** sudah memakai satu faktor komponen kecepatan. Saat menghitung **tekanan**, setiap kedatangan masih dikalikan dengan impuls yang juga bergantung pada komponen tersebut.

### Potret gas dan catatan molekul yang lolos

Ambil dua kelompok dengan jumlah sama besar dan arah isotropik. Kelajuan kelompok pertama 200 m s⁻¹ dan kelompok kedua 600 m s⁻¹. Jika kita memilih satu partikel dari potret gas, peluang memperoleh anggota kelompok cepat adalah setengah. Jika kita memilih satu dari daftar partikel yang melintasi lubang, kelompok cepat mendapat tiga kali lebih banyak kesempatan per sekon. Dari setiap empat catatan keluaran, rata-rata tiga berasal dari kelompok cepat.

Rata-rata kelajuan dalam potret adalah $(200+600)/2=400$ m s⁻¹. Di daftar keluaran, rata-ratanya berubah menjadi $(200+3\times600)/4=500$ m s⁻¹. Bukaan itu sendiri tidak mempercepat satu pun partikel. Yang berubah adalah kesempatan tiap kelompok untuk tercatat.

Untuk sebaran kontinu, peluang suatu kelas terpilih dalam daftar keluaran sebanding dengan $v f(v)\,dv$. Agar seluruh luas kembali satu, kita membaginya dengan $\int_0^\infty v f(v)\,dv=\bar v$. Jadi kerapatan kelajuan partikel yang lolos adalah $v f(v)/\bar v$ dalam batas efusi ideal. Untuk menghitung berapa banyak yang lolos menggunakan (3.17), tetap gunakan $\bar v$ **di dalam bejana**. Memakai kelajuan rata-rata dari daftar keluaran berarti menghitung kelebihan kelompok cepat dua kali.

### Menetapkan apa yang dibandingkan

Gunakan dua gas murni A dan B dalam percobaan terpisah dengan suhu, tekanan absolut dan luas bukaan sama. Persamaan gas ideal memastikan keduanya memiliki rapat jumlah sama. Karena faktor-faktor itu sama, perbandingan laju keluar partikel sama dengan perbandingan kelajuan rata-rata. Masukkan $\bar v$ dari (3.12). Akar suhu dan semua tetapan saling menghapus sehingga tinggal perbandingan massa molar.

::: {.inti}
**Hukum Graham untuk efusi ideal**

Jika $r$ menyatakan banyaknya partikel atau mol yang keluar per satuan waktu pada kondisi pembanding yang sama,

$$
\frac{r_\mathrm A}{r_\mathrm B}=\sqrt{\frac{M_\mathrm B}{M_\mathrm A}}.
\qquad \text{(3.18)}
$$

Gas yang lebih ringan mempunyai laju jumlah partikel lebih besar. Jika kita menimbang massa yang keluar per sekon, setiap laju mol harus dikalikan dengan massa molarnya sendiri.
:::

::: {.contoh}
**Contoh 3.23 · Menentukan massa molar dari dua waktu**

Untuk mengumpulkan jumlah mol yang sama, suatu alat memerlukan 40,0 s dengan gas X dan 60,0 s dengan oksigen. Tekanan dan suhu di sisi asal dipertahankan sama selama masing-masing pengukuran. Gunakan $M_{\mathrm{O_2}}=32{,}0$ g mol⁻¹. Tentukan massa molar X.

**Perkiraan.** Gas X mengisi penampung lebih cepat. Jadi massa molar X seharusnya lebih kecil daripada 32,0 g mol⁻¹. Laju X satu setengah kali laju oksigen, sehingga massanya perlu dibagi dengan kuadrat 1,5.

**Penyelesaian.** Misalkan jumlah yang dikumpulkan $n_*$ mol. Karena laju tetap, laju X sebesar $n_*/40{,}0$ dan laju oksigen $n_*/60{,}0$ dalam mol per sekon. Saat dibagi, $n_*$ hilang dan waktu oksigen berada di atas.

$$
\frac{r_\mathrm X}{r_{\mathrm{O_2}}}=\frac{60{,}0}{40{,}0}
=\sqrt{\frac{M_{\mathrm{O_2}}}{M_\mathrm X}},\qquad
M_\mathrm X=32{,}0\left(\frac{40{,}0}{60{,}0}\right)^2
\ \mathrm{g\,mol^{-1}}\approx14{,}2\ \mathrm{g\,mol^{-1}}.
$$

**Memahami hasil.** Jika kita memperoleh 72,0 g mol⁻¹, urutan waktunya terbalik. Hasil 14,2 g mol⁻¹ pun hanya memberi nilai massa molar dalam model. Penentuan identitas kimia masih memerlukan bukti lain seperti yang kita lihat pada pengukuran massa jenis di Bab 2.
:::

::: {.contoh}
**Contoh 3.24 · Pencacah dan neraca memilih pemenang berbeda**

Helium dan argon masing-masing mengalami efusi pada suhu dan tekanan sama melalui bukaan identik. Gunakan massa molar latihan 4,00 dan 40,0 g mol⁻¹. Bandingkan jumlah atom dan massa yang keluar selama selang waktu sama dengan laju tetap.

**Perkiraan.** Pencacah akan menerima lebih banyak atom helium. Akan tetapi, satu atom argon memiliki massa sepuluh kali massa satu atom helium. Kita perlu memeriksa apakah keunggulan jumlah atom helium cukup untuk menutup perbedaan massa ini.

**Penyelesaian.** Menurut (3.18), rasio laju mol He terhadap Ar adalah $\sqrt{40{,}0/4{,}00}=\sqrt{10}\approx3{,}16$. Karena laju massa sama dengan laju mol dikali massa molar, perbandingan massa yang keluar pada waktu sama menjadi

$$
\frac{\Delta m_\mathrm{He}}{\Delta m_\mathrm{Ar}}
=\frac{4{,}00}{40{,}0}\sqrt{10}\approx0{,}316.
$$

**Memahami hasil.** Dalam selang ketika 1,00 mmol Ar keluar, sebanyak 3,16 mmol He keluar pada percobaan pasangannya. Neraca akan membandingkan 40,0 mg Ar dengan sekitar 12,6 mg He. Pernyataan bahwa suatu gas keluar lebih cepat perlu dilengkapi dengan apa yang dicatat oleh alatnya.
:::

::: {.ilmuwan}
**Jejak ilmuwan · Thomas Graham, 1833**

Graham menyelidiki pertukaran gas melalui penyekat berpori. Salah satu kesulitan membaca percobaan semacam ini adalah bahwa gas uji meninggalkan satu sisi sementara udara masuk menggantikannya. Perubahan volume yang terlihat bergantung pada kedua arus tersebut. Dengan membandingkan volume gas yang saling menggantikan pada keadaan yang dikendalikan, ia dapat menghubungkan perbandingan itu dengan massa jenis gas.

Penurunan kita memakai alat yang lebih sederhana, dengan satu bukaan tipis dan arus balik yang dapat diabaikan. Keadaan ini membuat hubungan akar massa bisa ditelusuri langsung sampai ke banyaknya partikel yang tiba pada dinding.

*Pelajaran untuk kita.* Sewaktu menggunakan hukum yang dinamai menurut seorang ilmuwan, periksa kembali apa yang diukur dalam percobaan tertentu. Dua susunan yang sama-sama melibatkan perpindahan gas dapat mempunyai mekanisme dan syarat batas yang berbeda.
:::

Bayangkan pula dua zat yang menyebar dari kedua ujung tabung dan membentuk cincin padat di tempat keduanya bereaksi. Jika cincin muncul lebih dekat ke ujung kanan, zat dari kiri telah menempuh jarak yang lebih jauh. Untuk menerjemahkan pengamatan itu menjadi angka, kita perlu mengetahui bagaimana jarak tiap zat berubah terhadap waktu. Misalnya, jika percobaan terpisah memberi $x_A=a\sqrt{t}$ dan $x_B=b\sqrt{t}$ untuk dua batas sebaran yang kita amati, perbandingan jarak pada saat yang sama menjadi $a/b$. Dalam tabung sepanjang $L$, kedua jarak itu berjumlah $L$, sehingga $x_A=aL/(a+b)$. Letak cincin mengikuti taksiran ini hanya jika reaksi memang menandai pertemuan kedua batas tersebut. Konsentrasi awal dan seberapa cepat endapan mulai terlihat pun berperan. Memasukkan rasio laju efusi begitu saja berarti mengandaikan hubungan yang belum kita ukur.

::: {.awas}
**Lubang, selaput dan ruang terbuka.** Sebuah balon dapat kehilangan helium melalui bahan selaputnya. Molekul dapat masuk ke bahan tersebut, berpindah di dalamnya dan keluar pada sisi lain. Kelarutan dalam bahan, mobilitas dan ketebalan selaput ikut memengaruhi laju. Dari kenyataan bahwa sebuah balon mengempis saja, kita belum dapat menetapkan bahwa gas keluar melalui lubang tipis dalam batas efusi.
:::

::: {.kuis}
**Kuis cepat 3.8** Dua gas murni dengan massa molar sama keluar melalui bukaan identik ke vakum. Suhu keduanya sama, tetapi tekanan awal A dua kali tekanan awal B. Jika keduanya masih memenuhi syarat efusi, berapa perbandingan laju awal jumlah partikel? Mulailah dari (3.17).
:::

## Menuju bab berikutnya

Di ruang kuliah tadi, dua mahasiswa kini mencoba membedakan pengaruh kipas dari perubahan kepekaan penciuman. Mereka membayangkan dua sensor dengan ambang sama, berjarak sama dari sumber tetapi terletak pada sisi yang berlawanan. Jika udara mengalir ke satu sisi, sensor di sisi itu bisa lebih dahulu memberi tanda. Bila arah aliran dibalik dan urutan kedua sensor ikut berbalik, mereka memperoleh petunjuk tentang peran aliran yang tidak bisa didapat dari satu catatan waktu saja. Mereka masih perlu menjaga laju pelepasan uap, suhu dan posisi sumber agar perbandingan bermakna.

Teka-teki pertama sudah dapat kita jawab, walaupun waktu tibanya tetap tidak dapat dipastikan. Molekul terus menempuh lintasan yang panjang sambil berganti arah. Dalam udara tenang pun gerak acak dapat menyebarkan uap. Kipas menambahkan pengangkutan bersama udara dan dapat memperkuat pencampuran. Saat aroma tercium bergantung pula pada jumlah uap yang dilepaskan dan ambang pengamat. Di antara pintu dan bangku tidak ada bukaan tipis menuju ruang hampa yang akan membenarkan perhitungan waktu dengan hukum Graham.

Masih ada satu batas penting pada penjelasan kita tentang dinding. Kita mengizinkan molekul memiliki diameter ketika menghitung jalan bebas, tetapi memakai seluruh volume silinder ketika menghitung tekanan. Selama jarak antarmolekul cukup besar, perbedaan itu dapat memberi pengaruh kecil pada tekanan. Kini bayangkan dua silinder identik, masing-masing berisi satu mol gas yang suhunya kita jaga tetap pada 350 K. Satu berisi nitrogen dan satu lagi karbon dioksida. Beban di atas piston dinaikkan sampai tekanan keduanya 100 bar. Perhitungan ideal masih memberi kedua piston kedudukan yang sama. Di Bab 4 kita akan membandingkan ramalan itu dengan data sifat kedua gas dan mencari tanda bahwa ukuran serta tarikan antarmolekul mulai berpengaruh.
