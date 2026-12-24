# Bab 2 Galat, Angka Penting, dan Statistika Dasar

Pada akhir Bab 1, dua analis melaporkan kadar besi 35,24 % dan 35,41 % untuk bijih yang sama. Selisihnya 0,17 poin persentase. Bayangkan sekarang kita meminta masing-masing analis mengulangi pengukuran. Jika hasil seorang analis saja biasa berubah sampai 0,30 poin dari satu percobaan ke percobaan berikutnya, selisih tadi mudah kita jumpai. Jika hasil pengulangan biasanya hanya berubah sekitar 0,01 poin, selisih yang sama patut kita telusuri lebih jauh.

Pada 1892, fisikawan Inggris Lord Rayleigh menghadapi persoalan serupa ketika menentukan kerapatan nitrogen. Ia menimbang gas dalam bola kaca dengan volume tertentu. Sebagian gas ia peroleh dari udara setelah memisahkan oksigen, uap air, dan karbon dioksida. Sebagian lagi ia peroleh dari senyawa yang mengandung nitrogen. Pada suhu dan tekanan yang sama, gas dari udara secara konsisten lebih berat sekitar 11 mg. Dibandingkan dengan massa gas sekitar 2,30 g, selisihnya hanya setengah persen.

Untuk menilai arti 11 mg itu, kita perlu melihat hasil penimbangan dari setiap cara penyiapan gas. Dalam subbab 2.10 kita akan membandingkan variasi di dalam masing-masing kelompok dengan selisih antara kedua kelompok. Penelusuran lebih lanjut oleh Rayleigh dan William Ramsay akhirnya mengungkap keberadaan argon dalam udara. Perhitungan statistika dapat menunjukkan bahwa suatu perbedaan layak diselidiki. Penjelasan kimianya memerlukan percobaan lanjutan.

Kita akan mulai dari catatan titrasi untuk melihat informasi yang dapat diperoleh dari pengulangan dan jenis kesalahan yang dapat luput darinya (2.1–2.4). Selanjutnya kita mengikuti pengaruh ketelitian neraca dan buret sampai ke angka konsentrasi yang dilaporkan (2.5–2.6). Setelah mengenali pola sebaran hasil (2.7–2.8), kita dapat membandingkan metode, menilai hasil yang menyimpang, dan menyusun laporan yang menjelaskan seberapa jauh data mendukung kesimpulan kita (2.9–2.13).

::: {.kuis}
**Pertanyaan pembuka**

1. Tiga titrasi memberi volume 24,85 mL, 24,91 mL, dan 24,88 mL. Pilih satu angka yang mewakili ketiganya dan jelaskan informasi yang hilang jika kita hanya menyimpan angka itu.
2. Neraca pertama selalu membaca 5 g terlalu tinggi. Neraca kedua kadang membaca 5 g terlalu tinggi dan kadang 5 g terlalu rendah. Perkirakan pengaruh pengulangan pada rerata hasil dari tiap neraca.
3. Pada pembakuan NaOH, kalkulator menampilkan 0,100593769 mol/L. Apa yang menentukan banyaknya angka yang layak kita laporkan?
4. Ketidakpastian baku relatif massa dan volume masing-masing 0,02 % dan 0,10 %. Perkirakan pengukuran mana yang paling memengaruhi ketidakpastian konsentrasi jika keduanya saling bebas.
5. Satu dari lima hasil titrasi jauh dari keempat hasil lain. Sebutkan bukti yang perlu dicari sebelum memutuskan apakah hasil itu dapat digunakan.
6. Dua metode memberi rerata 48,2 dan 47,6 mg vitamin C per 100 mL. Data tambahan apa yang kamu perlukan untuk menilai selisihnya?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. membedakan galat kasar, sistematik, dan acak, serta galat sistematik yang tetap dan yang sebanding;
2. menyatakan akurasi dan presisi secara kuantitatif dengan galat absolut, galat relatif, simpangan baku, dan simpangan baku relatif;
3. merancang cara mendeteksi galat sistematik dengan blangko, bahan acuan baku, metode bebas, dan variasi ukuran sampel;
4. menulis hasil dengan jumlah angka penting yang benar, termasuk untuk logaritma, dan membulatkan dengan benar;
5. menghitung rambatan galat acak melalui penjumlahan, perkalian, pangkat, logaritma, dan rumus umum, serta menunjukkan sumber galat terbesar;
6. menjelaskan sebaran normal, makna simpangan baku dan derajat kebebasan, dan menghitung peluang dari skor *z*;
7. menghitung selang kepercayaan rerata dengan *z* atau *t* Student dan merencanakan jumlah ulangan;
8. melakukan uji *t* terhadap nilai acuan, uji *t* dua rerata, uji *t* berpasangan, dan uji *F*, serta menafsirkan hasilnya dengan benar;
9. menilai dugaan pencilan dengan catatan laboratorium, uji *Q*, atau uji Grubbs serta menjelaskan alasan mempertahankan atau menyisihkan data;
10. melaporkan hasil analisis dengan satuan, ketidakpastian, dan pembulatan yang sesuai.
:::

::: {.mat}
**Prasyarat**

Bab 1, terutama ciri kinerja metode (subbab 1.6), toleransi alat gelas (Tabel 1.1), dan stoikiometri (subbab 1.10). Turunan parsial dari kalkulus dipakai di subbab 2.6, tetapi rumus-rumus praktisnya dapat dipakai tanpa menurunkannya. Tabel nilai kritis *t*, *F*, *Q*, dan Grubbs ada di Lampiran F.
:::

::: {.strategi}
**Jalur baca · 2.1, 2.7, 2.10**

Dua laboratorium yang menganalisis sampel yang sama melaporkan kadar yang sedikit berbeda. Untuk menilai arti selisih itu, kita perlu tahu seberapa besar perubahan hasil yang biasa terjadi ketika pengukuran diulang. Itulah alasan ketidakpastian menyertai hasil analisis sejak subbab 2.1. Di subbab 2.7 kita belajar membedakan sebaran hasil individual dari ketelitian reratanya. Perbedaan ini menentukan cara kita membandingkan hasil kedua laboratorium di subbab 2.10.

**Cek setelah contoh.** Bayangkan jumlah ulangan independen bertambah dari empat menjadi enam belas dengan simpangan baku yang sama. Galat baku rerata semestinya tinggal separuh, meskipun sebaran tiap pembacaan tetap sama.
:::

## 2.1 Hasil analisis selalu disertai ketidakpastian

Enam mahasiswa menerima larutan asam dari botol yang sama. Masing-masing memipet 25,00 mL larutan itu dan menitrasi dengan NaOH dari satu larutan baku. Mereka menggunakan buret sejenis. Volume yang tercatat, dalam mL, adalah 24,85, 24,91, 24,80, 24,88, 24,93, dan 24,86.

Selisih antara hasil pertama dan kedua hanya 0,06 mL. Perbedaan sekecil ini dapat timbul ketika dua orang menilai warna merah muda yang sangat pucat. Satu orang berhenti saat warna itu pertama kali bertahan, sementara yang lain menambahkan satu tetes lagi. Cara membaca meniskus juga ikut memengaruhi volume yang tercatat.

Kita akan merangkum enam pembacaan itu dengan dua keterangan. Rerata memberi perkiraan volume yang diperlukan. Sebaran hasil membantu kita menilai seberapa teliti kita telah memperkirakan rerata tersebut. Dengan cara yang akan kita pelajari di subbab 2.8, selang kepercayaan 95 % untuk rerata volume dapat ditulis, setelah pembulatan, sebagai

$$V = 24{,}87 \pm 0{,}05\ \text{mL}$$

Angka 24,87 mL menyatakan rerata enam hasil. Angka 0,05 mL menyatakan jarak dari rerata ke masing-masing batas selang setelah pembulatan. Jadi, selang yang tertulis membentang dari 24,82 sampai 24,92 mL. Dua hasil individual, yaitu 24,80 dan 24,93 mL, berada di luarnya. Hal ini wajar karena yang kita perkirakan di sini adalah rerata proses titrasi. Kita belum menghitung batas untuk hasil titrasi berikutnya.

Arti angka setelah tanda ± perlu dicantumkan dalam laporan. Angka itu dapat menyatakan simpangan baku satu hasil, ketidakpastian baku rerata, atau setengah lebar selang pada tingkat kepercayaan tertentu. Masing-masing menjawab pertanyaan yang berbeda. Dalam Contoh 2.1, kita akan memakai suatu aturan keputusan sederhana. Untuk latihan itu, kita menyatakan hasil melampaui batas hanya jika seluruh selang yang dilaporkan berada di atas batas. Aturan ini kita pilih sebelum melihat hasil.

Untuk menyusun perkiraan ketidakpastian dan memeriksa keandalan hasil, kita dapat memanfaatkan tiga sumber informasi yang saling melengkapi.

1. **Mengulang pengukuran** dan melihat sebaran hasilnya (subbab 2.7). Ulangan memperlihatkan variasi yang terjadi pada kondisi pengulangan. Bila semua ulangan bergeser ke arah yang sama, misalnya karena konsentrasi larutan baku yang kita pakai keliru, sebaran hasil saja tidak akan mengungkap penyimpangan bersama itu. Penyimpangan sistematik seperti ini dapat menimbulkan bias pada rerata.
2. **Menggabungkan komponen ketidakpastian** dari spesifikasi alat dan pengalaman (subbab 2.6). Cara ini memperlihatkan langkah mana yang paling banyak menyumbang, sehingga kita dapat memilih langkah yang paling bermanfaat untuk diperbaiki.
3. **Memeriksa pembanding independen.** Bahan acuan bersertifikat, metode lain, atau hasil laboratorium lain membantu kita menyelidiki kemungkinan bias. Ketidakpastian pembanding juga perlu diperhitungkan (subbab 2.4 dan 2.9).

Misalkan anak timbangan dengan nilai acuan 10,000 g terbaca 10,002 g. Selisih pembacaan terhadap acuan, yaitu +0,002 g, disebut **galat** terhadap nilai acuan itu. Jika pemeriksaan berulang menunjukkan penyimpangan yang stabil di sekitar beban tersebut, kita dapat menerapkan koreksi −0,002 g pada pembacaan yang relevan.

Nilai acuan dan besarnya koreksi sendiri diketahui dengan ketelitian terbatas. Bahkan sesudah koreksi, masih ada rentang nilai massa yang sesuai dengan informasi pengukuran kita. **Ketidakpastian pengukuran** menyatakan sebaran nilai yang dapat dikaitkan dengan besaran yang diukur berdasarkan informasi tersebut. Ketidakpastian baku dinyatakan sebagai simpangan baku dan tidak memiliki tanda positif atau negatif seperti galat.

::: {.contoh}
**Contoh 2.1 · Membaca rerata, rentang, dan batas keputusan**

(a) Gunakan enam volume titrasi di awal subbab untuk menghitung rerata dan rentang pengamatan. (b) Hasil pemeriksaan timbal dalam air sebesar 11,0 µg/L. Batas pembanding dalam latihan ini 10 µg/L. Terapkan aturan keputusan di atas untuk dua laporan yang memiliki setengah lebar selang 95 % masing-masing 0,5 µg/L dan 3 µg/L.

**Perkiraan.** Keenam volume mengelompok di sekitar 24,8 hingga 24,9 mL. Kita perkirakan reratanya sekitar 24,87 mL dan jarak antara hasil terbesar dan terkecil kurang dari dua persepuluh mililiter. Untuk bagian (b), bayangkan kita bergerak dari kadar yang dilaporkan ke arah batas 10 µg/L. Dengan selang ±0,5 µg/L kita belum sampai ke batas itu, sedangkan dengan selang ±3 µg/L kita sudah melewatinya.

**Penyelesaian.** (a) Jumlah enam volume itu 149,23 mL. Setiap pengamatan mendapat bobot yang sama, sehingga reratanya 149,23 mL ÷ 6 ≈ **24,87 mL**. Untuk memperoleh rentang pengamatan, kurangkan nilai terkecil dari nilai terbesar. Hasilnya 24,93 mL − 24,80 mL = **0,13 mL**.

(b) Pada laporan pertama, batas bawahnya 11,0 − 0,5 = 10,5 µg/L dan batas atasnya 11,5 µg/L. Bahkan batas bawahnya lebih besar daripada 10 µg/L, sehingga hasil memenuhi syarat untuk dinyatakan melampaui batas.

Pada laporan kedua, selangnya membentang dari 8 sampai 14 µg/L. Nilai 10 µg/L berada di dalam selang itu. Dengan aturan yang telah kita pilih, bukti untuk menyatakan pelampauan belum cukup. Kita juga belum dapat menyatakan kadar pasti berada di bawah batas.

**Memahami hasil.** Pada bagian (a), rentang 0,13 mL menggambarkan jarak antara dua pengamatan terluar. Pada bagian (b), kita justru mendapat dua laporan dengan taksiran kadar yang sama. Keputusan kita berbeda karena hanya selang pada laporan pertama yang seluruhnya berada di atas batas pembanding. Jika laporan kedua hanya memuat angka 11,0 µg/L, pembaca tidak akan mengetahui bahwa selangnya masih mencakup kadar di bawah 10 µg/L.
:::

::: {.kuis}
**Kuis cepat 2.1**

Laboratorium A melaporkan kadar besi 35,2 % tanpa keterangan lain. Laboratorium B melaporkan 35,24 % ± 0,05 % (95 %, *N* = 4). Tuliskan dua hal yang dapat kamu lakukan dengan hasil B tetapi tidak dapat dengan hasil A.
:::

## 2.2 Galat kasar, sistematik, dan acak

Misalkan hasil titrasi hari ini lebih tinggi daripada kemarin. Kita dapat mulai dengan memeriksa apakah sampelnya tertukar, apakah konsentrasi titran berubah, dan seberapa besar variasi volume jika titrasi diulang. Setiap pemeriksaan itu menelusuri jenis galat yang berbeda.

### Galat kasar

Jika sebagian endapan tumpah sebelum ditimbang, massa yang tersisa tidak lagi mewakili seluruh endapan. Kekeliruan seperti ini disebut **galat kasar** (*gross error*). Contoh lain adalah menyalin 24,85 mL menjadi 28,45 mL atau menukar label dua botol. Catat kejadian dan dampaknya. Kesalahan salin dapat diperbaiki jika data asli tersedia. Jika bahan hilang dan jumlahnya tidak diketahui, biasanya kita perlu mengulang analisis. Satu angka yang jauh dari kelompoknya belum membuktikan adanya galat kasar (subbab 2.12).

### Galat sistematik

Pipet bertanda 25,00 mL ternyata berulang kali mengeluarkan volume sekitar 24,96 mL. Pada setiap pemakaian, sampel yang masuk ke labu cenderung kurang sekitar 0,04 mL. Bagian galat yang tetap atau berubah menurut pola yang dapat diperkirakan ini disebut **galat sistematik** (*systematic error*). Kita dapat menelusuri sumbernya pada alat, pada reaksi yang digunakan, atau pada cara pengamatan.

- **Galat alat** dapat kita telusuri dengan memeriksa kalibrasi dan kondisi pemakaian alat. Contohnya adalah pipet 25,00 mL yang hanya mengeluarkan 24,96 mL, neraca yang penunjukannya menyimpang dari nilai acuan, elektrode pH yang kalibrasinya bergeser, dan labu takar yang dipakai jauh dari suhu kalibrasinya.
- **Galat metode** dapat timbul sekalipun semua alat bekerja dengan baik. Jika sebagian endapan larut saat dicuci, massa yang kita timbang akan terlalu kecil. Pada titrasi, indikator dapat berubah warna sebelum atau sesudah titik ekuivalen. Reaksi yang tidak berlangsung sempurna atau komponen matriks yang ikut bereaksi juga dapat menggeser hasil. Karena sumbernya melekat pada prosedur, mengulangi prosedur yang sama sering kali tidak mengungkap galat ini.
- **Galat pribadi** dapat berasal dari kebiasaan analis, misalnya selalu membaca meniskus dari posisi yang terlalu tinggi. Analis yang sulit membedakan warna pucat juga dapat berulang kali melewati titik akhir. Bahkan ketika skala terlihat jelas, kita bisa tanpa sadar membaca angka yang lebih dekat ke hasil yang kita harapkan atau ke angka bulat. Kecenderungan ini disebut **prasangka angka**.

Jika kita mengulang pemipetan sepuluh kali, rerata volume yang keluar mungkin makin dekat ke 24,96 mL. Pengulangan justru memperjelas perilaku pipet tersebut. Untuk mengetahui bahwa rerata itu menyimpang dari volume nominal, kita perlu mengukur volume secara independen, misalnya dengan menimbang air seperti pada Contoh 1.21.

### Galat tetap dan galat sebanding

Cara lain untuk menelusuri galat sistematik adalah mengubah banyaknya sampel. Perhatikan apa yang terjadi ketika jumlah analit kita lipatgandakan. Sebagian sumber galat menyumbang selisih massa yang tetap, sedangkan sebagian lainnya membuat selisih massa ikut berlipat dua.

Bayangkan kita mencuci dua endapan dari senyawa yang sama, yang satu bermassa dua kali lipat dari yang lain. Jika suhu dan volume air pencuci sama serta air pencuci menjadi jenuh pada kedua percobaan, massa yang larut akan sama. **Galat tetap** (*constant error*) seperti ini tidak bergantung pada massa awal endapan. Karena massa yang hilang sama, persentase kehilangan pada endapan yang lebih berat hanya separuhnya.

Kita juga dapat menjumpai galat tetap bila volume titran tambahan yang diperlukan untuk mengubah warna indikator selalu sama (galat indikator), atau bila pereaksi membawa masuk cemaran dalam jumlah yang sama pada setiap analisis.

Sekarang bayangkan ada pengganggu yang kadarnya selalu sebanding dengan kadar analit. Jika kita mengambil dua kali lebih banyak bahan, kita juga memasukkan dua kali lebih banyak pengganggu. Bila sumbangan pengganggu pada hasil ikut berlipat dua, galat relatifnya tetap. **Galat sebanding** (*proportional error*) seperti ini juga dapat timbul bila kita memakai nilai konsentrasi yang keliru untuk titran atau untuk larutan standar yang dipakai saat mengkalibrasi alat.

![Gambar 2.1 Galat tetap dan galat sebanding. Kiri: massa analit yang ditemukan terhadap massa analit yang sebenarnya; galat tetap menggeser garis (titik potong tidak nol), galat sebanding mengubah kemiringannya. Kanan: galat relatif akibat kehilangan tetap 0,40 mg mengecil ketika massa analit bertambah.](fig/galat-tetap.png)

::: {.contoh}
**Contoh 2.2 · Kehilangan endapan: galat tetap**

Pada suatu penentuan gravimetri, pencucian endapan dengan 200 mL air melarutkan sekitar 0,40 mg endapan, berapa pun banyak endapannya. Hitung galat relatif bila massa endapan yang seharusnya 50 mg, 200 mg, dan 500 mg.

**Perkiraan.** Kehilangan 0,4 mg dari endapan seberat 50 mg berarti hampir 1 % endapan hilang. Jika massa endapan menjadi 500 mg sementara massa yang hilang tetap 0,4 mg, persentase kehilangannya tinggal sepersepuluh dari semula.

**Penyelesaian.** Jika massa endapan semula 50 mg, yang tertinggal sesudah pencucian sekitar 49,60 mg. Selisih terhadap massa semula adalah 49,60 − 50 = −0,40 mg. Selisih bertanda ini disebut galat absolut dalam buku ini. Untuk melihat bagian yang hilang, kita bagi selisih itu dengan massa endapan sebelum dicuci, kemudian kalikan dengan 100 %. Karena pada ketiga percobaan yang hilang sama-sama 0,40 mg, hanya penyebutnya yang berubah.
$$\frac{-0{,}40}{50} \times 100 = -0{,}80\,\% \qquad \frac{-0{,}40}{200} \times 100 = -0{,}20\,\% \qquad \frac{-0{,}40}{500} \times 100 = -0{,}08\,\%$$

**Memahami hasil.** Ketika massa endapan naik sepuluh kali dari 50 menjadi 500 mg, besar galat relatif turun menjadi sepersepuluhnya. Bila sasaran kita adalah kehilangan paling banyak 0,10 %, massa awal perlu sedikitnya 0,40 mg ÷ 0,001 = 400 mg dalam model ini. Itulah salah satu alasan prosedur gravimetri mengatur ukuran sampel dan volume cairan pencuci. Anggapan kehilangan tetap perlu ditinjau kembali bila volume atau komposisi cairan pencuci berubah.
:::

::: {.contoh}
**Contoh 2.3 · Konsentrasi titran yang keliru: galat sebanding**

Seorang analis memakai larutan KMnO₄ yang di labelnya tertulis 0,020 00 M, padahal konsentrasinya sudah naik menjadi 0,020 20 M karena sebagian air menguap. Ke arah mana dan berapa persen hasil kadar besinya bergeser? Apakah bergantung pada massa sampel?

**Perkiraan.** Setelah sebagian air menguap, setiap mililiter titran mengandung lebih banyak permanganat daripada yang tercantum pada label. Akibatnya, kita memerlukan volume titran yang lebih kecil untuk mengoksidasi besi dalam sampel yang sama. Jika volume itu dikalikan dengan konsentrasi lama, kita akan menaksir kadar besi terlalu rendah, kira-kira satu persen.

**Penyelesaian.** Untuk setiap mililiter titran, analis mencatat 0,02000 mmol permanganat, padahal yang bereaksi 0,02020 mmol. Jika volume yang keluar *V* mL, kedua jumlah itu masing-masing dikalikan dengan *V*. Saat kita membagi jumlah yang dihitung dengan jumlah yang sebenarnya, volume dan faktor stoikiometri yang sama saling meniadakan. Untuk mengubah rasio menjadi galat relatif, kurangi rasio dengan satu dan nyatakan dalam persen.
$$\frac{0{,}02000}{0{,}02020}=0{,}9901,\qquad E_\mathrm{r}=(0{,}9901-1)\times100\,\%=-0{,}99\,\%.$$

Dengan demikian, untuk setiap 100 mg analit yang sebenarnya ada, perhitungan memberi sekitar 99,01 mg. Jika massa analit sebenarnya 200 mg, perhitungan akan memberi sekitar 198,02 mg.

**Memahami hasil.** Bayangkan kita menimbang dua kali lebih banyak sampel dari bahan yang sama. Jumlah besi yang harus dioksidasi menjadi dua kali lipat, begitu pula volume permanganat yang terpakai. Selisih massa besi dalam miligram pun berlipat dua, sehingga galat relatifnya tetap −0,99 %. Pada Contoh 2.2 memperbesar sampel membantu karena massa yang hilang tetap. Di sini yang perlu diperiksa adalah konsentrasi permanganat. Setelah pembakuan ulang, gunakan nilai yang telah diperbarui untuk menghitung hasil titrasi.
:::

### Galat acak

Dua kali pembacaan meniskus pada kedudukan yang sama dapat berbeda sedikit, bahkan ketika analis sudah berusaha menempatkan mata sejajar dengan permukaan cairan. Perubahan kecil yang arahnya tidak dapat diperkirakan dari satu pengulangan ke pengulangan berikutnya menyumbang **galat acak** (*random error*). Sumbernya dapat berupa getaran pada neraca, perubahan suhu, atau variasi kecil dalam penilaian warna indikator.

Untuk melihat mengapa hasil sering berkumpul di sekitar rerata, bayangkan empat sumber galat yang saling bebas. Setiap sumber dapat menambah atau mengurangi hasil sebesar *U* dengan peluang sama. Ada 2⁴ = 16 kombinasi yang sama mungkin. Hanya satu kombinasi menghasilkan +4*U*, yaitu ketika keempat pengaruh menambah hasil. Sebaliknya, ada enam cara memilih dua pengaruh yang menambah dan dua yang mengurangi. Keenamnya menghasilkan galat total nol.

Dalam model ini, pengaruh yang saling mengimbangi lebih sering terjadi daripada pengaruh yang seluruhnya searah. Jika banyak pengaruh kecil yang saling bebas bergabung dan tidak ada yang dominan, sebaran hasil sering mendekati kurva berbentuk lonceng yang disebut **sebaran normal** (subbab 2.7).

::: {.awas}
**Awas: "galat manusia" bukan jenis galat**

Keterangan “galat manusia” belum memberi rekan kerja cukup informasi untuk mengulang pemeriksaan. Bandingkan dengan catatan “mata berada di atas meniskus pada setiap pembacaan awal”. Catatan kedua menunjuk bagian pekerjaan yang dapat diperiksa. Jika penyebabnya baru dugaan, catat pula pengamatan yang mendasarinya dan cara untuk mengujinya.
:::

::: {.kuis}
**Kuis cepat 2.2**

Golongkan sebagai galat kasar, sistematik tetap, sistematik sebanding, atau acak: (a) buret yang skala atasnya terkikis sehingga semua pembacaan awal 0,05 mL terlalu kecil; (b) larutan baku NaOH yang telah menyerap CO₂; (c) neraca yang angka terakhirnya berganti-ganti antara 0,5104 dan 0,5106 g; (d) sampel yang tertukar label dengan sampel lain.
:::

## 2.3 Akurasi dan presisi; galat absolut dan relatif

Pada Gambar 1.3 kita membedakan letak kelompok titik dari seberapa rapat titik-titik itu mengelompok. Untuk data laboratorium, kita dapat melakukan dua perbandingan serupa. Pertama, bandingkan hasil dengan nilai acuan. Kemudian, bandingkan hasil pengulangan satu sama lain.

**Akurasi** menyatakan kedekatan hasil pengukuran dengan nilai benar. Dalam praktik kita sering menggunakan nilai acuan bersertifikat sebagai pembanding. Untuk menyatakan seberapa jauh rerata $\bar{x}$ menyimpang dari nilai acuan $\mu$, kurangkan acuan dari rerata. Untuk satu hasil, ganti $\bar{x}$ dengan $x_i$. Jika ingin membandingkan penyimpangan pada skala pengukuran yang berbeda, bagi selisih itu dengan nilai acuan yang tidak nol. Persamaan kedua di bawah menyatakannya dalam persen.

$$E = \bar{x} - \mu \qquad \text{(2.1)}$$

$$E_\text{r} = \frac{\bar{x} - \mu}{\mu} \times 100\,\% \qquad \text{(2.2)}$$

Dalam buku ini, **galat absolut** *E* berarti selisih bertanda dalam satuan besaran semula. Tanda positif menunjukkan hasil terlalu tinggi dan tanda negatif menunjukkan hasil terlalu rendah. Jika yang kita perlukan hanya besarnya penyimpangan, gunakan nilai mutlak $|E|$.

Pada **galat relatif** $E_\mathrm{r}$, satuan pembilang dan penyebut saling meniadakan. Selisih +0,1 mL pada volume acuan 10 mL berarti +1 %, sedangkan selisih yang sama pada 40 mL hanya +0,25 %. Untuk selisih kecil, kita juga dapat memakai bagian per seribu (‰). Dalam latihan bab ini singkatan ppt berarti bagian per seribu.

**Presisi** (ketelitian) menyatakan seberapa dekat hasil pengulangan satu sama lain. Kita dapat menilainya meskipun belum mengetahui nilai benar. Untuk melihat sekilas sebaran 3–5 hasil, kita dapat menghitung **rentang** (*range*), yaitu selisih antara hasil terbesar dan terkecil. Karena rentang hanya menggunakan dua hasil terluar, kita juga memerlukan ukuran yang memperhitungkan semua hasil. Di subbab 2.7 kita akan menghitung simpangan baku *s*, variansi *s*², dan simpangan baku relatif RSD.

Sebelum membandingkan presisi, perhatikan apa saja yang berubah ketika pengukuran diulang. Berdasarkan kondisi pengulangan itu, kita membedakan tiga jenis presisi.

- **Keterulangan** (*repeatability*) adalah presisi bila semua ulangan dikerjakan oleh analis yang sama, dengan alat dan pereaksi yang sama, dalam waktu singkat.
- **Presisi antara** (*intermediate precision*) diperoleh dari ulangan di laboratorium yang sama, tetapi pada hari berbeda, oleh analis berbeda, atau dengan alat berbeda.
- **Ketertiruan** (*reproducibility*) diperoleh dari ulangan di laboratorium yang berbeda.

Jika hari, alat, dan analis ikut berubah, sumber variasi yang tercakup menjadi lebih banyak. Karena itu, simpangan baku antarlaboratorium sering lebih besar daripada simpangan baku dalam satu rangkaian pengukuran. Untuk membandingkan dua laporan presisi secara adil, periksa dulu kondisi pengulangan yang dipakai masing-masing laboratorium.

![Gambar 2.2 Akurasi dan presisi sebagai sebaran hasil ulangan. Metode A tidak bias (pusat sebarannya tepat pada nilai sebenarnya μ) tetapi kurang presisi; metode B presisi tetapi bias. Bias adalah selisih bertanda antara rerata populasi hasil pengukuran dan μ. Jarak pusat sebaran dari μ menunjukkan besar bias. Makin sempit sebarannya, makin tinggi presisinya.](fig/bias-sebaran.png)

::: {.contoh}
**Contoh 2.4 · Galat absolut dan relatif terhadap bahan acuan**

Sebuah bahan acuan bijih besi bersertifikat mengandung 35,24 % Fe. Seorang mahasiswa memperoleh rerata 35,09 % dari lima ulangan. Hitung galat absolut dan relatifnya dalam persen dan dalam ppt.

**Perkiraan.** Karena rerata hasil mahasiswa lebih rendah daripada nilai acuan, kita akan memperoleh galat negatif saat mengurangkan nilai acuan dari rerata. Selisih sekitar 0,15 poin persentase dibandingkan dengan kadar acuan sekitar 35 % menunjukkan bahwa besar galat relatifnya kurang dari satu persen.

**Penyelesaian.** Karena kedua kadar sudah dinyatakan dalam persen massa, pengurangan langsung memberi selisih dalam **poin persentase**. Untuk mendapatkan galat relatif, gunakan kadar acuan 35,24 % sebagai pembanding.
$$E=35{,}09-35{,}24=-0{,}15\ \text{poin persentase}.$$

$$E_\mathrm{r}=\frac{-0{,}15}{35{,}24}\times100\,\%\approx-0{,}43\,\%=-4{,}3\,\text{‰}.$$

**Memahami hasil.** Bayangkan 100 g bijih. Nilai acuan menyatakan 35,24 g Fe, sedangkan rerata mahasiswa setara dengan 35,09 g Fe. Selisih 0,15 g hanya sekitar 0,43 % dari massa besi yang seharusnya ditemukan. Untuk mengetahui apakah perbedaan ini cukup besar dibandingkan dengan variasi pengukuran, kita masih memerlukan kelima hasil individual. Kita akan memeriksanya pada Contoh 2.17.
:::

::: {.kuis}
**Kuis cepat 2.3**

Dua mahasiswa menentukan klorida dalam sampel yang sebenarnya 20,00 %. Ani memperoleh 19,98; 20,05; 19,92; 20,07 %. Budi memperoleh 20,31; 20,33; 20,30; 20,32 %. Siapa yang lebih akurat dan siapa yang lebih presisi? Hasil siapa yang lebih mudah diperbaiki, dan bagaimana caranya?
:::

## 2.4 Sumber galat sistematik dan cara mendeteksinya

Jika volume yang dikeluarkan pipet selalu kurang 0,04 mL, semua hasil pengulangan bisa berdekatan. Untuk mengetahui apa yang menyimpang, kita perlu mengubah sesuatu dalam rancangan pemeriksaan. Kita dapat mengganti sampel dengan bahan yang kadarnya diketahui, mengukur sampel yang sama dengan prinsip lain, menjalankan prosedur tanpa sampel, atau mengubah massa sampel.

### 1. Bahan acuan baku

Misalkan kita ingin memeriksa metode penentuan besi dalam bijih. Kita dapat menganalisis bijih yang kadar besinya sudah ditetapkan secara independen dan disertai keterangan ketidakpastian serta ketertelusuran. Bahan seperti ini disebut **bahan acuan bersertifikat** (*certified reference material*, CRM). Salah satu seri bahan acuan yang diterbitkan NIST di Amerika Serikat dikenal sebagai *Standard Reference Materials* (SRM).

Pilih bahan acuan dengan matriks dan kadar yang mendekati sampel rutin. Kesesuaian hasil untuk bijih besi memberi informasi tentang cara kita melarutkan dan menganalisis bijih tersebut. Daun bayam mengandung bahan organik yang memerlukan penanganan berbeda, sehingga kinerja pada daun bayam masih perlu diperiksa tersendiri.

### 2. Metode pembanding independen

Kita dapat membandingkan dua metode yang mengandalkan sifat kimia atau fisika berbeda. Misalnya, kadar besi dalam larutan dapat ditentukan melalui titrasi redoks dan pengukuran serapan cahaya. Jika keduanya memberi hasil berbeda, telusuri sumber gangguan yang khas bagi tiap metode. Jika keduanya sepakat, periksa pula tahap yang digunakan bersama. Besi yang hilang saat pelarutan awal dapat luput dari kedua pengukuran.

### 3. Blangko

Pada percobaan Patterson di Bab 1, timbal yang masuk bersama debu dan pereaksi ikut terukur dalam blangko. **Blangko prosedur** menjalani tahapan yang sama dengan sampel tanpa penambahan bahan uji. Jika sumbangan itu dapat dijumlahkan dengan sinyal sampel dan cukup stabil, kita dapat mengurangkan rata-rata sinyal blangko. Variasi blangko tetap ikut menyumbang pada ketidakpastian hasil.

Karena blangko prosedur tidak mengandung sampel, kita belum dapat mengetahui apakah ada zat dalam sampel yang ikut memberi sinyal. Bila tersedia, **blangko matriks** membantu kita memeriksa kemungkinan ini. Blangko tersebut mengandung komponen matriks tanpa analit.

Untuk menyelidiki kemungkinan hilangnya analit, misalnya karena menguap, kita perlu mengikuti apa yang terjadi pada analit selama pengerjaan. Salah satu caranya adalah menambahkan sejumlah analit yang diketahui sebelum tahap yang dicurigai, lalu memeriksa berapa banyak tambahan yang dapat kita temukan kembali. Cara ini disebut uji perolehan kembali (subbab 3.11).

### 4. Variasi ukuran sampel

Ambil beberapa porsi dari bahan homogen. Jika massa sampel naik dua kali, massa analit di dalamnya juga naik dua kali. Pada grafik massa analit terhadap massa sampel, hubungan ini berupa garis lurus melalui titik asal. Tambahan massa yang sama pada setiap porsi akan menggeser titik potong garis dengan sumbu tegak. Sebaliknya, galat sebanding dapat mengubah kemiringan garis walaupun garis tetap melalui titik asal.

::: {.contoh}
**Contoh 2.5 · Mendeteksi galat tetap dengan variasi ukuran sampel**

Lima porsi sebuah bahan dengan massa berbeda dianalisis. Hasilnya:

| Massa sampel (g) | 0,2000 | 0,4000 | 0,6000 | 0,8000 | 1,0000 |
|---|---|---|---|---|---|
| Analit ditemukan (mg) | 22,31 | 43,10 | 64,27 | 85,38 | 106,11 |

Hitung persentase massa analit yang tampak pada tiap porsi. Gunakan pola hasilnya untuk menilai kemungkinan galat tetap dan perkirakan kadar setelah memperhitungkan galat tersebut. Anggap bahan homogen dan tidak ada galat sebanding yang berarti.

**Perkiraan.** Porsi terkecil mengandung sekitar 22 mg analit dalam 200 mg sampel, atau sekitar 11 %. Pada porsi terbesar kita memperoleh sekitar 106 mg dalam 1 000 mg, atau 10,6 %. Jika setiap porsi mendapat cemaran dalam jumlah yang sama, pengaruhnya memang akan terlihat lebih besar pada porsi kecil.

**Penyelesaian.** Ubah massa sampel menjadi miligram agar pembilang dan penyebut memakai satuan yang sama. Untuk porsi pertama kita memperoleh (22,31 mg ÷ 200,0 mg) × 100 % = 11,155 %, dibulatkan menjadi 11,16 %. Dengan cara yang sama kita peroleh hasil berikut.

| Massa sampel (g) | 0,2000 | 0,4000 | 0,6000 | 0,8000 | 1,0000 |
|---|---|---|---|---|---|
| Kadar tampak (%) | 11,16 | 10,78 | 10,71 | 10,67 | 10,61 |

Untuk memperkirakan banyaknya analit yang bertambah setiap kali kita menambah sampel, bandingkan dahulu porsi terbesar dengan yang terkecil. Penambahan 0,8000 g sampel diikuti kenaikan massa analit 106,11 − 22,31 = 83,80 mg. Setiap gram tambahan sampel kira-kira menyumbang 83,80/0,8000 = 104,75 mg analit. Dalam pengurangan ini, tambahan tetap pada dua porsi saling meniadakan.

Jika tambahan massa itu sama pada setiap porsi, selisih massa analit antara dua porsi hanya berasal dari selisih massa sampelnya. Jadi, kemiringan garis yang menghubungkan massa analit terukur dengan massa sampel memberi tahu kita berapa banyak analit yang berasal dari setiap gram bahan. Untuk menaksir kemiringan itu dari kelima titik sekaligus, kita gunakan metode kuadrat terkecil (subbab 3.6). Dengan massa sampel dalam gram, kita memperoleh garis berikut.

$$m_\text{analit} = 104{,}9\ \text{mg g}^{-1} \times m_\text{sampel} + 1{,}27\ \text{mg}$$

Kemiringan 104,9 mg/g menyatakan bahwa dalam 1 000 mg bahan terdapat sekitar 104,9 mg analit. Dengan asumsi soal, taksiran kadarnya **10,49 %**. Titik potong +1,27 mg menyatakan massa yang diprediksi oleh garis ketika massa sampel nol. Galat baku titik potong sekitar 0,15 mg. Besarnya titik potong dibandingkan dengan galat bakunya memberi alasan untuk menyelidiki tambahan tetap, misalnya dari pereaksi atau wadah.

**Memahami hasil.** Dengan menyimpan satu angka tambahan pada kemiringan garis, kita dapat menaksir sumbangan sampel pada tiap porsi. Pada porsi 0,2000 g, massa analit dari sampel diperkirakan 104,94 mg/g × 0,2000 g ≈ 20,99 mg. Tambahan 1,27 mg setara dengan sekitar 6 % dari jumlah itu. Pada porsi 1,0000 g, pengaruhnya tinggal sekitar 1,2 %. Untuk menguji dugaan pencemaran, jalankan blangko dengan jumlah pereaksi dan perlakuan yang sama. Grafik memberi kita perkiraan besarnya tambahan, sedangkan asal tambahan itu perlu diperiksa melalui percobaan.
:::

![Gambar 2.3 Data Contoh 2.5. Garis lurus terbaik melalui massa analit yang ditemukan memotong sumbu tegak di +1,27 mg, bukan di nol (perbesaran di kiri bawah): tanda galat tetap. Garis putus-putus adalah hasil yang diharapkan tanpa galat tetap.](fig/ukuran-sampel.png)

::: {.terapan}
**Uji banding antarlaboratorium**

Dalam uji profisiensi, penyelenggara mengirim bahan uji yang sebanding kepada sejumlah laboratorium. Setiap laboratorium mengerjakannya seperti sampel rutin dan melaporkan hasilnya secara mandiri. Penyelenggara kemudian membandingkan hasil itu dengan nilai yang ditetapkan dan kriteria penilaian. Jika satu laboratorium berulang kali melaporkan hasil terlalu tinggi, pola tersebut membantu laboratorium memilih bagian prosedur yang perlu diselidiki. Di Bab 3 kita akan mempelajari perhitungan skor untuk perbandingan seperti ini.
:::

::: {.inti}
**Inti**

Pengulangan membantu kita memperkirakan sebaran hasil. Untuk mencari penyimpangan yang terbawa pada setiap ulangan, kita memerlukan pembanding atau perubahan kondisi percobaan. Perubahan ukuran sampel sangat berguna ketika kita menduga ada tambahan atau kehilangan analit yang hampir sama pada setiap pengukuran.
:::

::: {.kuis}
**Kuis cepat 2.4**

Sebuah metode baru memberi hasil 12,8 ± 0,1 % untuk bahan acuan yang bersertifikat 12,8 %. Dapatkah disimpulkan bahwa metode itu bebas galat sistematik untuk sampel pupuk dari pabrik? Apa yang masih perlu dicek?
:::
