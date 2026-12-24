## 11.7 Gas ideal dan fugasitas

Kita sudah tahu apa yang dapat dilakukan dengan potensial kimia, tetapi belum dapat menghitungnya dari komposisi. Gas adalah tempat yang baik untuk memulai. Dalam gas ideal, molekul tidak saling memengaruhi, sehingga kita dapat menebak dengan tepat apa yang dilakukan setiap komponen.

### Gas ideal murni

Pada suhu tetap, kemiringan potensial kimia terhadap tekanan adalah volume molar. Untuk gas ideal $V_\text{m} = RT/p$. Dijumlahkan dari tekanan standar $p^\circ = 1$ bar sampai *p*, perubahan itu memberi logaritma (subbab 9.9),

$$
\mu = \mu^\circ + RT\ln\frac{p}{p^\circ} . \qquad \text{(11.13)}
$$

Besaran $\mu^\circ$ adalah **potensial kimia standar**, yaitu potensial kimia gas ideal pada 1 bar. Nilainya hanya bergantung pada suhu dan jenis gas. Logaritma di sebelahnya memuat perbandingan dua tekanan, jadi tidak bersatuan.

### Gas ideal dalam campuran

Sekarang masukkan gas J ke dalam campuran. Kita memerlukan cara membandingkan J di dalam campuran dengan J murni yang sudah kita kenal. Gambar 11.7 memakai sebuah membran yang hanya dapat dilewati J. Untuk hidrogen, lembaran tipis paladium panas mendekati sifat ini.

![Gambar 11.7 Campuran J dan K di kiri, J murni di kanan. Membran hanya dapat dilewati J. Hitunglah lingkaran di kedua ruang yang sama besar. Jumlahnya sama, meskipun tekanan total di kiri dua kali lebih tinggi. Sketsa, tidak menurut skala.](fig/membran.png){width=80%}

Molekul J melewati membran ke dua arah. Dalam gas ideal, molekul K tidak menarik atau menolak J, jadi banyaknya J yang mengenai membran dari kiri hanya bergantung pada suhu dan jumlah J per volume di sana. Perpindahan bersihnya nol ketika jumlah J per volume di kedua sisi sama. Itu berarti tekanan J murni di kanan sama dengan **tekanan parsial** J di kiri, $p_\text{J} = x_\text{J}p$.

Pada saat itu J setimbang di kedua sisi, sehingga potensial kimianya sama. Nilainya di sisi kanan sudah diberikan oleh persamaan (11.13), dan nilai di sisi kiri harus sama dengannya.

::: {.inti}
**Komponen campuran gas ideal.**

$$
\mu_\text{J} = \mu^\circ_\text{J} + RT\ln\frac{p_\text{J}}{p^\circ} . \qquad \text{(11.14)}
$$
:::

Perhatikan bahwa tekanan total di kedua sisi berbeda, dan hal itu tidak mengganggu kesetimbangan J. Membran yang kaku menahan perbedaan tekanannya, seperti pada osmosis di Contoh 11.11.

Bila tekanan total *p* ditahan, $\ln(p_\text{J}/p^\circ)$ dapat dipecah menjadi $\ln(p/p^\circ) + \ln x_\text{J}$. Bagian yang tidak memuat komposisi, yaitu $\mu^\circ_\text{J} + RT\ln(p/p^\circ)$, adalah potensial kimia J **murni** pada tekanan *p*. Kita menulisnya $\mu^*_\text{J}$. Jadi

$$
\mu_\text{J} = \mu^*_\text{J} + RT\ln x_\text{J} . \qquad \text{(11.15)}
$$

Inilah bentuk yang kita pakai sebagai misal di Contoh 11.16, dan model yang menghasilkan angka pada Contoh 11.8. Di sana $x_\text{B} = 0{,}25$, sehingga $RT\ln x_\text{B} = (2{,}479)(-1{,}386) = -3{,}44$ kJ mol⁻¹, sama dengan kemiringan yang kita taksir dari tabel.

![Gambar 11.8 Potensial kimia komponen campuran gas ideal terhadap zat murninya pada tekanan total yang sama. Bandingkan penurunan dari 1 ke 0,5 dengan penurunan di dekat nol.](fig/mu-komposisi.png){width=80%}

Kurva pada Gambar 11.8 turun landai di sebelah kanan. Mengencerkan J dari fraksi mol 1 menjadi 0,5 menurunkan μ sebesar 1,72 kJ mol⁻¹ pada 25 °C. Di sebelah kiri kurvanya terus menukik. Pada $x_\text{J} = 0{,}01$ penurunannya 11,4 kJ mol⁻¹, dan setiap pengenceran sepuluh kali lagi menambah 5,7 kJ mol⁻¹. Mengeluarkan sisa pengotor yang sangat sedikit karena itu memerlukan kerja minimum per mol yang makin besar. Tidak ada batas bawah pada kurva ini, sehingga pemurnian sempurna tidak pernah tercapai dalam model ini.

::: {.contoh}
**Contoh 11.17 · Dua gas melewati dinding yang sama**

Di dalam alveolus paru-paru, tekanan parsial O₂ sekitar 100 mmHg dan CO₂ sekitar 40 mmHg. Dalam darah yang datang dari jaringan, gas terlarutnya setimbang dengan tekanan parsial O₂ sekitar 40 mmHg dan CO₂ sekitar 45 mmHg. Suhunya 37 °C. Hitung perubahan potensial kimia (a) O₂ dari alveolus ke darah dan (b) CO₂ dari darah ke alveolus.

**Perkiraan.** Kedua gas bergerak ke tekanan parsial yang lebih rendah, jadi kedua hasilnya negatif. Perbandingan tekanan untuk CO₂ dekat dengan satu, sehingga nilainya kecil.

**Rencana.** Untuk gas terlarut, potensial kimianya sama dengan potensial kimia gas yang setimbang dengannya. Kita boleh memakai tekanan parsial yang diberikan untuk darah. Pada selisihnya, $\mu^\circ$ saling menghapus, dan satuan mmHg hilang dalam perbandingan.

**Penyelesaian.** Dengan $RT = (8{,}314)(310{,}15) = 2579$ J mol⁻¹,

$$
\begin{aligned}
\Delta\mu(\text{O}_2) &= (2579\ \text{J mol}^{-1})\ln\frac{40}{100} = -2{,}36\ \text{kJ mol}^{-1},\\
\Delta\mu(\text{CO}_2) &= (2579\ \text{J mol}^{-1})\ln\frac{40}{45} = -0{,}30\ \text{kJ mol}^{-1}.
\end{aligned}
$$

**Memahami hasil.** Oksigen masuk ke darah dan karbon dioksida keluar melalui dinding yang sama, tanpa saling menukar tempat satu per satu. Selisih untuk CO₂ delapan kali lebih kecil. Kecilnya selisih tidak berarti pengeluarannya lambat, sebab laju juga bergantung pada kelarutan dan difusi. CO₂ jauh lebih mudah larut dalam cairan jaringan daripada O₂.
:::

### Energi Gibbs pencampuran

Dua ruang bersekat berisi gas A dan gas B pada suhu dan tekanan yang sama. Sekat diangkat, dan kedua gas bercampur tanpa mengubah tekanan total. Setiap mol A mula-mula mempunyai potensial kimia $\mu^*_\text{A}$ dan akhirnya $\mu^*_\text{A} + RT\ln x_\text{A}$. Hal yang serupa berlaku untuk B. Dengan $G = \sum n_\text{J}\mu_\text{J}$ sebelum dan sesudah pencampuran, selisihnya

$$
\Delta_\text{mix}G = nRT\left(x_\text{A}\ln x_\text{A} + x_\text{B}\ln x_\text{B}\right) . \qquad \text{(11.16)}
$$

Kedua fraksi mol lebih kecil dari satu, sehingga hasilnya selalu negatif. Gas ideal bercampur dengan spontan pada perbandingan berapa pun.

Kemiringan terhadap suhu memberi entropinya, $\Delta_\text{mix}S = -nR(x_\text{A}\ln x_\text{A} + x_\text{B}\ln x_\text{B})$, sama dengan hasil subbab 8.3 yang diperoleh dari pemuaian setiap gas. Karena $\Delta G = \Delta H - T\Delta S$, entalpi pencampurannya nol. Tidak ada ikatan yang terbentuk atau putus. Pencampuran berlangsung karena setiap jenis molekul memperoleh ruang yang lebih besar.

::: {.contoh}
**Contoh 11.18 · Membuat udara dan mengambil kembali oksigennya**

Anggap udara campuran ideal dengan $x(\text{N}_2) = 0{,}79$ dan $x(\text{O}_2) = 0{,}21$. (a) Hitung $\Delta_\text{mix}G$ untuk membuat 1,00 mol udara dari kedua gas murni pada 25 °C dan 1 bar. (b) Berapa kerja minimum untuk mengambil 1,00 mol O₂ murni bertekanan 1 bar dari atmosfer?

**Perkiraan.** Nilai *RT* sekitar 2,5 kJ mol⁻¹. Kedua hasil seharusnya beberapa kilojoule. Bagian (a) negatif, sedangkan pemisahan pada bagian (b) memerlukan kerja.

**Rencana.** Pada bagian (b), atmosfer demikian besar sehingga komposisinya tidak berubah ketika satu mol O₂ diambil. Kita cukup menghitung kenaikan potensial kimia O₂.

**Penyelesaian.** (a)

$$
\Delta_\text{mix}G = (1{,}00)(2{,}479)\left[0{,}79\ln 0{,}79 + 0{,}21\ln 0{,}21\right] = (2{,}479)(-0{,}514) = -1{,}27\ \text{kJ} .
$$

(b) Tekanan parsial O₂ naik dari 0,21 menjadi 1 bar,

$$
w_\text{min} = \Delta\mu = RT\ln\frac{1}{0{,}21} = (2{,}479)(1{,}561) = 3{,}87\ \text{kJ mol}^{-1} .
$$

**Memahami hasil.** Untuk mengurai 1 mol udara sepenuhnya diperlukan sekurang-kurangnya 1,27 kJ. Udara itu mengandung 0,21 mol O₂, jadi bila seluruh kerjanya dibebankan kepada oksigen, nilainya 6,1 kJ per mol O₂. Hasil (b) lebih kecil karena menjawab pertanyaan lain. Di sana nitrogen tetap tertinggal dalam atmosfer yang masih mengandung oksigen, dan kita tidak membayar untuk memurnikannya. Keduanya adalah batas bawah. Alat yang bekerja dengan laju yang berguna selalu memerlukan lebih banyak.
:::

::: {.terapan}
**Menangkap CO₂ dari udara atau dari cerobong.** Tekanan parsial CO₂ di udara sekitar 0,00042 bar. Kerja minimum untuk memperoleh CO₂ murni 1 bar pada 25 °C adalah $RT\ln(1/0{,}00042) = 19{,}3$ kJ mol⁻¹, atau sekitar 120 kWh per ton. Dalam gas buang dengan fraksi mol CO₂ 0,12, nilainya $RT\ln(1/0{,}12) = 5{,}3$ kJ mol⁻¹, hampir empat kali lebih kecil. Fraksi molnya berbeda hampir tiga ratus kali, tetapi logaritma membuat selisih kerjanya jauh lebih sedikit. Hitungan ini memberi batas bawah termodinamika. Untuk membandingkan biaya kedua cara, kita juga perlu mengetahui banyaknya gas yang harus dialirkan, energi untuk melepaskan CO₂ dari penyerapnya, dan harga alatnya.
:::

::: {.contoh}
**Contoh 11.19 · Memampatkan udara**

Udara dimampatkan dari 1 bar menjadi 200 bar pada 25 °C secara reversibel. Anggap gasnya ideal. Berapa kenaikan potensial kimia O₂ dan N₂, dan berapa kerja minimum per mol udara?

**Perkiraan.** Komposisinya tidak berubah, jadi kedua tekanan parsial naik dengan faktor yang sama. Kenaikan potensial kimia kedua gas harus sama.

**Penyelesaian.** Untuk setiap gas, $\Delta\mu = RT\ln 200 = (2{,}479)(5{,}298) = 13{,}1$ kJ mol⁻¹. Kerja minimumnya $(0{,}79 + 0{,}21)(13{,}1) = 13{,}1$ kJ per mol udara.

**Memahami hasil.** Pada suhu tetap, entalpi gas ideal tidak berubah. Seluruh kerja yang masuk keluar kembali sebagai kalor. Yang tersimpan di dalam gas bertekanan adalah kemampuan memuai, dan itu tercatat pada energi Gibbs yang lebih tinggi. Anggapan ideal di 200 bar patut diperiksa, dan sekarang kita akan membangun cara untuk memeriksanya.
:::

### Gas nyata

Persamaan (11.13) diperoleh dengan memasukkan $V_\text{m} = RT/p$. Bab 4 menunjukkan bahwa volume molar gas nyata menyimpang dari nilai itu. Kita dapat kembali ke kemiringan $d\mu = V_\text{m}\,dp$ dan memakai volume yang sebenarnya, tetapi untuk setiap gas bentuk akhirnya akan berbeda. Semua rumus berikutnya, dari kesetimbangan reaksi sampai sel elektrokimia, harus ditulis ulang.

G. N. Lewis memilih jalan lain. Bentuk logaritmanya dipertahankan, dan tekanan diganti dengan besaran baru yang nilainya diatur supaya potensial kimianya benar.

::: {.inti}
**Fugasitas** *f* gas nyata didefinisikan oleh

$$
\mu = \mu^\circ + RT\ln\frac{f}{p^\circ} ,\qquad f = \varphi p , \qquad \text{(11.17)}
$$

dengan syarat **koefisien fugasitas** φ → 1 ketika *p* → 0.
:::

Syarat di akhir definisi itu perlu. Tanpanya, kita tidak tahu dari titik mana logaritma dihitung. Pada tekanan yang sangat rendah semua gas mendekati ideal, sehingga fugasitas harus bertemu dengan tekanan di sana. Akibatnya, $\mu^\circ$ mengacu pada gas yang berperilaku ideal pada 1 bar. Keadaan standar itu **hipotetis**, sebab gas nyata pada 1 bar sudah sedikit menyimpang. Keuntungannya, satu tabel $\mu^\circ$ dapat dipakai untuk semua tekanan.

Gambar 11.9 memperlihatkan cara membaca fugasitas. Mulailah dari titik CO₂ pada 45 bar di kurva bawah. Berjalanlah mendatar ke kiri sampai menyentuh kurva gas ideal, lalu turun ke sumbu tekanan. Gas ideal harus bertekanan 35,4 bar supaya mempunyai potensial kimia yang sama dengan CO₂ nyata pada 45 bar. Itulah fugasitasnya.

![Gambar 11.9 Potensial kimia CO₂ pada 300 K terhadap keadaan standarnya, dihitung dengan persamaan acuan (CoolProp), dan garis gas ideal sebagai pembanding. Lingkaran dan kotak mempunyai potensial kimia yang sama pada dua tekanan yang berbeda.](fig/mu-fugasitas.png){width=80%}

### Menghitung koefisien fugasitas

Jarak tegak antara kedua kurva pada tekanan yang sama adalah $RT\ln\varphi$. Jarak itu nol di tekanan nol, lalu bertambah karena kemiringan kedua kurva berbeda. Kemiringan gas nyata $V_\text{m} = ZRT/p$, sedangkan kemiringan gas ideal $RT/p$. Selisihnya $RT(Z - 1)/p$. Jumlahkan selisih kecil itu dari tekanan nol sampai *p*,

::: {.inti}
$$
\ln\varphi = \int_0^p \frac{Z - 1}{p'}\,dp' . \qquad \text{(11.18)}
$$
:::

Huruf $p'$ menandai tekanan yang dilalui sepanjang penjumlahan, supaya tidak tertukar dengan tekanan akhir *p*. Bila *Z* di bawah satu sepanjang jalan, φ lebih kecil dari satu. Tarikan antarmolekul membuat potensial kimia gas nyata lebih rendah daripada gas ideal pada tekanan yang sama.

Pada tekanan sedang, persamaan virial memberi $Z - 1 = Bp/RT$ (subbab 4.7). Pembagian dengan *p* menyisakan tetapan $B/RT$, sehingga penjumlahannya mudah,

$$
\ln\varphi \approx \frac{Bp}{RT} . \qquad \text{(11.19)}
$$

::: {.contoh}
**Contoh 11.20 · Fugasitas CO₂ pada 10 bar**

Koefisien virial kedua CO₂ pada 25 °C adalah −123 cm³ mol⁻¹. Hitung φ dan fugasitasnya pada 10,0 bar. Bandingkan dengan nilai acuan φ = 0,951.

**Perkiraan.** *B* negatif, jadi φ di bawah satu. Tekanan 10 bar dikali 123 cm³ memberi 123 J, sekitar 5% dari *RT*.

**Penyelesaian.** Dalam satuan SI, $Bp = (-123\times10^{-6}\ \text{m}^3\,\text{mol}^{-1})(1{,}00\times10^{6}\ \text{Pa}) = -123$ J mol⁻¹. Maka

$$
\ln\varphi = \frac{-123}{(8{,}314)(298{,}15)} = -0{,}0496 ,\qquad \varphi = 0{,}952 ,\qquad f = 9{,}52\ \text{bar}.
$$

**Memahami hasil.** Selisihnya dengan nilai acuan sekitar 0,1%. Potensial kimia CO₂ hanya 123 J mol⁻¹ lebih rendah daripada gas ideal pada tekanan yang sama. Pada 1 bar penyimpangannya sepersepuluhnya, sehingga dalam kebanyakan hitungan pada tekanan atmosfer kita boleh memakai tekanan biasa.
:::

Pada tekanan ratusan bar, dua suku virial tidak cukup. Kita memerlukan persamaan keadaan yang berlaku lebih jauh. Gambar 11.10 membandingkan hasil persamaan van der Waals dengan persamaan acuan yang dicocokkan pada banyak pengukuran.

![Gambar 11.10 Koefisien fugasitas H₂, N₂, dan CH₄ pada 25 °C. Garis tebal dari persamaan acuan (CoolProp), garis putus-putus dari persamaan van der Waals. Pada 200 bar, bandingkan letak kedua garis nitrogen terhadap garis mendatar φ = 1.](fig/phi.png){width=85%}

Urutan ketiga gas diramalkan dengan benar. Hidrogen, yang tarikannya lemah, mempunyai φ di atas satu, sedangkan metana jauh di bawah satu. Untuk nitrogen, model van der Waals keliru lebih serius. Pada 200 bar model itu memberi 0,93, padahal nilai acuannya 1,01. Model menyatakan tarikan masih lebih berpengaruh, sedangkan data menunjukkan pengaruh keduanya sudah hampir seimbang dan sedikit condong ke tolakan. Model yang baik untuk menjelaskan kecenderungan belum tentu cukup teliti untuk menentukan tanda koreksinya.

::: {.contoh}
**Contoh 11.21 · Faktor kompresi hampir satu, fugasitas jauh dari tekanan**

Menurut persamaan van der Waals, metana pada 300 bar dan 25 °C mempunyai *Z* = 0,981 dan φ = 0,680. Persamaan acuan memberi *Z* = 0,913 dan φ = 0,711. (a) Hitung fugasitasnya menurut kedua cara. (b) Seorang teman melihat *Z* = 0,981 lalu menyimpulkan bahwa metana pada keadaan ini boleh dianggap ideal. Nilailah kesimpulannya.

**Perkiraan.** Kedua φ sekitar 0,7, jadi fugasitasnya sekitar 210 bar, jauh di bawah 300 bar.

**Penyelesaian.** (a) Van der Waals memberi $(0{,}680)(300) = 204$ bar dan persamaan acuan $(0{,}711)(300) = 213$ bar.

(b) Nilai *Z* yang dekat satu hanya berarti bahwa **volume** pada tekanan ini hampir sama dengan volume ideal menurut model tersebut. Potensial kimia bergantung pada penjumlahan $(Z-1)/p$ sepanjang seluruh kenaikan tekanan. Dari tekanan rendah sampai sekitar 300 bar, *Z* metana terus berada di bawah satu, dan semua sumbangan negatif itu tersimpan di dalam φ.

**Memahami hasil.** Kesimpulan teman tadi mirip dengan yang kita temui di subbab 4.1, ketika kurva *Z* CO₂ kebetulan memotong garis satu. Satu titik yang cocok tidak menunjukkan bahwa modelnya cocok. Di sini akibatnya lebih jauh. Dua gas dengan volume molar yang sama pada tekanan yang sama dapat mempunyai potensial kimia berbeda, karena jalan menuju keadaan itu berbeda. Taksiran van der Waals untuk fugasitas meleset 4%, lebih kecil daripada galatnya untuk *Z*, 7%. Pada penjumlahan sepanjang tekanan, sebagian galat model saling menutup.
:::

::: {.dalam}
**Lebih dalam: rumus fugasitas van der Waals.** Untuk persamaan van der Waals, penjumlahan (11.18) dapat diselesaikan. Tulis $A' = ap/(RT)^2$ dan $B' = bp/RT$. Faktor kompresinya adalah akar terbesar dari

$$
Z^3 - (1 + B')Z^2 + A'Z - A'B' = 0 ,
$$

dan koefisien fugasitasnya

$$
\ln\varphi = Z - 1 - \ln(Z - B') - \frac{A'}{Z} .
$$

Untuk metana pada Contoh 11.21, $A' = 1{,}115$ dan $B' = 0{,}518$, sehingga $\ln\varphi = -0{,}019 + 0{,}769 - 1{,}136 = -0{,}386$. Suku logaritma berasal dari ruang yang dikecualikan dan menaikkan φ. Suku terakhir berasal dari tarikan dan menurunkannya. Hasil akhirnya adalah selisih dua suku yang besar, sehingga galat kecil pada *a* dan *b* dapat menggeser tandanya seperti pada nitrogen.
:::

::: {.ilmuwan}
**Jejak ilmuwan · Gilbert N. Lewis, 1901**

Pada pergantian abad, banyak hukum kimia fisika ditulis untuk gas ideal dan larutan encer. Pada tekanan tinggi hukum itu meleset. Lewis menghadapi pilihan antara mengumpulkan rumus koreksi untuk setiap kasus dan mencari satu besaran yang membuat bentuk hukumnya tetap berlaku. Dalam makalah tahun 1901 tentang hukum perubahan fisika-kimia, ia memperkenalkan *fugacity*, dari kata Latin yang berarti melarikan diri. Ia membayangkannya sebagai kecenderungan zat meninggalkan keadaannya.

Besaran baru itu tidak dapat dibaca pada alat ukur tekanan. Nilainya diperoleh dari pengukuran volume dan persamaan (11.18). Buku termodinamika yang ditulisnya bersama Merle Randall pada tahun 1923 membuat cara ini dipakai luas oleh kimiawan.

*Pelajaran untuk kita:* ketika suatu hukum gagal, periksa apakah bentuknya masih dapat dipertahankan dengan mendefinisikan besaran yang tepat. Definisi seperti itu baru berguna bila disertai cara mengukurnya. Di Bab 13 gagasan yang sama dipakai untuk larutan dan diberi nama aktivitas.
:::

### Dua gas dengan angka akhir yang sama

Bayangkan dua gas murni hipotetis pada suhu tetap. Ketika tekanannya mencapai 20 bar, keduanya mempunyai $Z=1$. Untuk gas pertama, $Z$ memang satu sepanjang lintasan. Pada gas kedua, $Z$ sempat turun ke 0,95 pada 10 bar sebelum naik kembali. Kita ingin melihat seberapa jauh fugasitas gas kedua menyimpang dari 20 bar.

Agar luas di bawah kurva dapat dihitung persis, tulis $u=p/(20\ \mathrm{bar})$. Ambil model $Z=1-0{,}20u(1-u)$ untuk gas kedua. Masukkan $u=0$, $0{,}5$ dan 1 untuk memeriksa tiga titik yang baru kita sebutkan. Karena $dp/p=du/u$, persamaan koefisien fugasitas menjadi

$$
\ln\phi=\int_0^1\frac{-0{,}20u(1-u)}{u}\,du
=-0{,}20\int_0^1(1-u)\,du=-0{,}10 .
$$

Faktor $u$ di pembilang menghapus $u$ di penyebut. Jadi di dekat tekanan nol nilai integrannya mendekati −0,20 dan dapat kita ikuti dengan mulus. Secara geometris, besar integral itu sama dengan luas segitiga beralas satu dan tinggi 0,20. Tanda negatif muncul karena seluruh segitiga berada di bawah sumbu.

Hasilnya $\phi=e^{-0{,}10}=0{,}905$, sehingga fugasitas gas kedua sekitar 18,1 bar. Gas pertama memberi 20 bar. Pada tekanan akhir, kedua gas mempunyai volume molar yang sama. Yang membedakan potensial kimia relatif terhadap acuan gas ideal masing-masing adalah akumulasi penyimpangan di seluruh rentang tekanan. Karena itu, satu pengukuran volume di 20 bar belum cukup untuk menentukan koreksi potensial kimia.

::: {.kuis}
**Kuis cepat 11.7** Untuk nitrogen pada 25 °C, *B* = −4,9 cm³ mol⁻¹. Tentukan φ pada 50 bar, lalu bandingkan dengan nilai acuan 0,993. Mengapa cara yang sama tidak dapat meramalkan bahwa φ nitrogen melewati satu di sekitar 200 bar?
:::
