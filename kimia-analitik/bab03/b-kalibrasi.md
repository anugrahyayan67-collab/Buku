## 3.6 Kalibrasi eksternal dan metode kuadrat terkecil

Larutan besi yang telah direaksikan dengan fenantrolin memberi absorbansi 0,45. Untuk memberi arti pada angka ini, kita dapat membandingkan warna larutan itu dengan warna sederet larutan besi yang konsentrasinya diketahui. Jika larutan 2 mg/L memberi absorbansi sekitar 0,40 dan larutan 3 mg/L sekitar 0,60, kita sudah punya alasan untuk menduga kadar sampel sedikit di atas 2 mg/L.

Ketika kita memetakan konsentrasi standar pada sumbu mendatar dan sinyal pada sumbu tegak, kita memperoleh **kurva kalibrasi**. Standar dalam contoh ini disiapkan terpisah dari sampel. Cara ini disebut **kalibrasi eksternal**. Prinsip yang sama digunakan untuk menghubungkan kadar dengan luas puncak kromatogram atau dengan sinyal lain yang sesuai.

Jika setiap kenaikan konsentrasi yang sama menghasilkan kenaikan sinyal yang hampir sama, kita dapat memakai model garis lurus dalam rentang tersebut. Dengan *x* sebagai konsentrasi dan *y* sebagai sinyal yang diperkirakan, modelnya adalah

$$y = mx + b$$

Kemiringan *m* menyatakan perubahan sinyal untuk setiap kenaikan satu satuan konsentrasi. Karena absorbansi tak berdimensi, kemiringan pada contoh besi bersatuan 1/(mg/L), atau L/mg. Intersep *b* menyatakan sinyal yang diperkirakan saat *x* = 0. Sebagian warna, misalnya, mungkin berasal dari pereaksi.

### Gagasan kuadrat terkecil

Untuk salah satu larutan standar, garis yang sedang kita uji memberikan perkiraan absorbansi 0,400, sedangkan alat membaca 0,397. Titik pengamatan terletak 0,003 di bawah garis. Bila kita mengurangkan nilai perkiraan dari hasil ukur, kita memperoleh **residu** $d_i=y_i-(mx_i+b)$ sebesar 0,397 − 0,400 = −0,003. Tanda negatif menunjukkan di sisi mana titik itu berada terhadap garis.

Jarak vertikal pada grafik menyatakan selisih absorbansi pada konsentrasi yang sama. Sebelum memakai konsentrasi standar sebagai patokan, kita perlu menilai seberapa besar ketidakpastian konsentrasi itu memengaruhi absorbansi yang diperkirakan. Kemiringan garis memberi kita cara untuk membandingkan keduanya dalam satuan yang sama.

Sebagai ilustrasi, misalkan kemiringannya 0,20 L/mg dan ketidakpastian baku konsentrasi standar 0,001 mg/L. Perkalian kedua angka itu menghasilkan 0,0002 pada skala absorbansi karena satuan L/mg dan mg/L saling menghapus. Jika ketidakpastian baku pembacaan absorbansi sebesar 0,002, sumbangan dari konsentrasi standar hanya sepersepuluhnya. Bila perbandingan ini berlaku di seluruh rentang kalibrasi, kita mempunyai alasan untuk mengabaikan sumbangan tersebut dalam pendekatan awal.

Jika kita menjumlahkan residu begitu saja, selisih +0,003 dan −0,003 akan saling menghapus. Padahal kedua titik sama-sama meleset. **Metode kuadrat terkecil** mengukur keseluruhan penyimpangan melalui jumlah kuadrat residu

$$S = \sum_i \left[y_i - (mx_i + b)\right]^2$$

dan memilih kemiringan serta intersep yang membuat *S* sekecil mungkin. Residu dua kali lebih besar memberi sumbangan empat kali lipat pada *S*. Dalam regresi tanpa pembobotan di sini, galat sinyal dianggap independen, berpusat di nol, dan mempunyai variansi yang sama di seluruh rentang. Bila galat itu juga normal, pilihan ini memaksimumkan kemungkinan memperoleh data yang diamati menurut model tersebut.

Bagaimana kita menemukan garis itu tanpa mencoba kemiringan dan intersep satu demi satu? Di titik minimum, perubahan yang sangat kecil pada *m* atau *b* tidak lagi menurunkan *S*. Dengan menyamakan kedua turunan parsial *S* dengan nol (kotak *Pendalaman*), kita memperoleh

$$m = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2} = \frac{S_{xy}}{S_{xx}} \qquad \text{(3.5)}$$

$$b = \bar{y} - m\bar{x} \qquad \text{(3.6)}$$

Persamaan (3.6) menunjukkan bahwa garis terbaik selalu melalui pusat data $(\bar{x}, \bar{y})$. Bayangkan kita memutar garis sedikit terhadap titik ini. Di dekat pusat, posisi garis hampir tidak berubah, sedangkan di kedua ujung perubahan itu mudah terlihat. Itulah sebabnya standar yang jauh dari pusat lebih banyak menentukan kemiringan. Dalam persamaan (3.5), bobot kemiringan dari pusat ke suatu titik sebanding dengan $(x_i - \bar{x})^2$. Titik yang konsentrasinya tepat sama dengan rerata tidak menyumbang langsung pada pembilang maupun penyebut.

Seberapa jauh titik-titik tersebar di sekitar garis diukur oleh **simpangan baku regresi** (simpangan baku residu)

$$s_y = \sqrt{\frac{\sum d_i^2}{n - 2}} \qquad \text{(3.7)}$$

Untuk dua standar berkonsentrasi berbeda, kita selalu dapat menarik satu garis tepat melalui keduanya. Kedua residunya otomatis nol, walaupun pembacaan alat mengandung galat. Kita baru memperoleh informasi tentang sebaran setelah menambahkan titik lain. Karena kita menaksir dua parameter dari *n* pengamatan, tersisa *n* − 2 derajat kebebasan.

Nilai $s_y$ mempunyai satuan sinyal. Untuk mengetahui seberapa baik kita telah menentukan kemiringan dan intersep, kita juga perlu melihat letak titik standar pada sumbu konsentrasi. Simpangan baku kedua parameter tersebut ditaksir dengan

$$s_m = \frac{s_y}{\sqrt{S_{xx}}} \qquad \text{(3.8)}$$

$$s_b = s_y\sqrt{\frac{\sum x_i^2}{n\sum x_i^2 - \left(\sum x_i\right)^2}} \qquad \text{(3.9)}$$

Pada persamaan (3.8), $S_{xx}$ bertambah ketika konsentrasi standar tersebar lebih jauh dari pusatnya. Dengan $s_y$ yang sama, kemiringan menjadi lebih pasti. Pilih rentang yang mencakup sampel dan masih memenuhi model linear. Menambah standar pada daerah yang mulai melengkung justru dapat menggeser garis.

::: {.dalam}
**Pendalaman: menurunkan rumus kuadrat terkecil**

Kita cari dahulu nilai *b* yang membuat *S* minimum pada suatu kemiringan *m*, lalu tentukan kemiringan yang paling sesuai. Pada pasangan nilai yang kita cari, turunan parsial terhadap *b* dan *m* sama-sama nol.
$$\frac{\partial S}{\partial b} = -2\sum (y_i - mx_i - b) = 0 \qquad \frac{\partial S}{\partial m} = -2\sum x_i(y_i - mx_i - b) = 0$$

Dari persamaan pertama kita peroleh $\sum y_i = m\sum x_i + nb$. Jika semua suku dibagi dengan jumlah titik, hasilnya $\bar{y} = m\bar{x} + b$. Inilah hubungan pada persamaan (3.6). Untuk menghilangkan intersep dari persamaan kedua, kita ganti *b* dengan $\bar{y} - m\bar{x}$ dan mengumpulkan suku yang memuat *m* di kanan.
$$\sum x_i(y_i - \bar{y}) = m\sum x_i(x_i - \bar{x})$$
Jumlah simpangan terhadap rerata selalu nol. Mengalikan semua simpangan dengan bilangan tetap seperti rerata konsentrasi tidak mengubah hasil ini. Karena $\sum \bar{x}(y_i - \bar{y}) = 0$ dan $\sum \bar{x}(x_i - \bar{x}) = 0$, kita dapat mengganti faktor pertama pada setiap hasil kali dengan $(x_i - \bar{x})$. Membagi kedua ruas dengan jumlah kuadrat simpangan konsentrasi memberi persamaan (3.5).

Mengapa hasil itu benar-benar minimum? Pada kemiringan tetap, *S* merupakan fungsi kuadrat dari *b* dengan koefisien kuadrat positif sebesar *n*. Sesudah kita memasukkan intersep terbaik untuk tiap kemiringan, *S* menjadi fungsi kuadrat dari *m*. Koefisien kuadratnya adalah jumlah kuadrat simpangan konsentrasi, yang positif selama ada sedikitnya dua konsentrasi berbeda. Jadi, kedua tahap itu masing-masing memberi nilai minimum.

Perhitungan tanpa pembobotan ini sesuai bila ketidakpastian *x* dapat diabaikan dan variansi galat *y* hampir sama di seluruh rentang. Jika sinyal pada konsentrasi tinggi jauh lebih bervariasi, residu di ujung atas dapat mendominasi jumlah kuadrat. Dalam **kuadrat terkecil berbobot**, kita dapat memberi bobot lebih kecil kepada titik yang variansinya lebih besar. Jika kedua sumbu sama-sama mengandung galat yang berarti, seperti pada perbandingan dua metode, kita perlu memakai regresi yang memperhitungkan keduanya.
:::

::: {.contoh}
**Contoh 3.8 · Kurva kalibrasi besi–fenantrolin**

Besi(II) membentuk kompleks merah jingga dengan 1,10-fenantrolin yang absorbansinya diukur pada 510 nm. Enam larutan standar memberi data berikut (absorbansi sudah dikoreksi terhadap sel kosong).

| Fe (mg/L) | 0,00 | 1,00 | 2,00 | 3,00 | 4,00 | 5,00 |
|---|---|---|---|---|---|---|
| *A* | 0,004 | 0,201 | 0,397 | 0,603 | 0,792 | 0,998 |

Hitung *m*, *b*, $s_y$, $s_m$, dan $s_b$. Apakah titik potongnya berbeda nyata dari nol?

**Perkiraan.** Dari standar pertama hingga terakhir, absorbansi bertambah hampir satu satuan, dari 0,004 menjadi 0,998, untuk kenaikan konsentrasi 5 mg/L. Jadi, setiap kenaikan 1 mg/L diperkirakan menambah absorbansi sekitar 0,20. Kemiringan garis yang dihitung dari semua titik seharusnya dekat dengan 0,20 L/mg.

**Penyelesaian.** Untuk menghitung kemiringan garis, kita perlu mengetahui seberapa jauh konsentrasi dan absorbansi tiap standar menyimpang dari rerata masing-masing. Kita mulai dengan mencari kedua rerata itu. Jumlah enam konsentrasi adalah 15,00 mg/L dan jumlah absorbansinya 2,995. Setelah masing-masing dibagi enam, kita memperoleh $\bar{x}=2{,}500$ mg/L dan $\bar{y}\approx0{,}4992$.

Ikuti baris pertama tabel. Konsentrasi nol berada 2,5 mg/L di bawah rerata, sehingga simpangannya −2,5. Absorbansinya juga di bawah rerata, sehingga kedua simpangan bertanda negatif dan hasil kalinya positif. Bandingkan dengan baris terakhir. Di sana kedua pengamatan berada di atas rerata masing-masing, sehingga hasil kali simpangannya juga positif. Kedua titik ini sama-sama mendukung garis yang menanjak. Kita jumlahkan kolom terakhir untuk memperoleh $S_{xy}$ dan kolom di sebelah kirinya untuk memperoleh $S_{xx}$. Angka pada tabel dibulatkan untuk dibaca, sedangkan perhitungan memakai nilai sebelum pembulatan.

| *x*ᵢ | *y*ᵢ | *x*ᵢ − *x̄* | *y*ᵢ − *ȳ* | (*x*ᵢ − *x̄*)² | (*x*ᵢ − *x̄*)(*y*ᵢ − *ȳ*) |
|---|---|---|---|---|---|
| 0 | 0,004 | −2,5 | −0,4952 | 6,25 | 1,2379 |
| 1 | 0,201 | −1,5 | −0,2982 | 2,25 | 0,4472 |
| 2 | 0,397 | −0,5 | −0,1022 | 0,25 | 0,0511 |
| 3 | 0,603 | 0,5 | 0,1038 | 0,25 | 0,0519 |
| 4 | 0,792 | 1,5 | 0,2928 | 2,25 | 0,4392 |
| 5 | 0,998 | 2,5 | 0,4988 | 6,25 | 1,2471 |
| Jumlah | | | | 17,50 | 3,4745 |

$$m = \frac{3{,}4745}{17{,}50} = 0{,}198\,54\ \text{L/mg} \qquad b = 0{,}4992 - 0{,}198\,54 \times 2{,}500 = 0{,}0028$$

Sebagai pemeriksaan, masukkan 4,00 mg/L ke persamaan garis. Absorbansi yang diperkirakan sekitar 0,7970. Pengamatan 0,792 memberi residu −0,0050. Dengan urutan konsentrasi seperti pada tabel, keenam residunya adalah +0,0012, −0,0004, −0,0029, +0,0046, −0,0050, dan +0,0025. Jumlah kuadrat residu sebelum pembulatan sekitar 6,17 × 10⁻⁵. Untuk persamaan (3.9), jumlah konsentrasi adalah 15 dan jumlah kuadratnya 55 bila dinyatakan dalam satuan tabel.
$$s_y=\sqrt{\frac{6{,}17\times10^{-5}}{6-2}}\approx0{,}00393$$

$$s_m=\frac{0{,}00393}{\sqrt{17{,}50}}\approx0{,}00094\ \text{L/mg}$$

$$s_b=0{,}00393\sqrt{\frac{55}{6\times55-15^2}}\approx0{,}00284$$

Garis kalibrasi: $A = (0{,}1985 \pm 0{,}0009)\,c + (0{,}0028 \pm 0{,}0028)$, dengan ketidakpastian berupa simpangan baku.

Untuk menguji apakah intersep berbeda dari nol, ukur jaraknya dari nol dalam satuan simpangan bakunya. Kita memperoleh $t=|b|/s_b\approx0{,}99$. Pada uji dua sisi dengan taraf 5 % dan empat derajat kebebasan, nilai kritisnya 2,776. Data ini belum memberi bukti cukup bahwa intersep berbeda dari nol.

**Memahami hasil.** Kemiringan 0,1985 L/mg sesuai dengan perkiraan awal 0,20 L/mg. Simpangan baku relatif kemiringannya sekitar 0,5 %. Pada panel bawah Gambar 3.4, titik dengan residu paling negatif berada pada 4 mg/L, sesuai dengan pemeriksaan kita. Keenam residu masih berada di antara garis ±2$s_y$ dan tidak memperlihatkan lengkungan yang jelas.

Kita tetap mempertahankan intersep. Bila garis dipaksa melalui titik asal, kemiringannya ikut berubah. Keputusan untuk menetapkan *b* = 0 memerlukan alasan kimia dan bukti dari pengukuran blangko.
:::

![Gambar 3.4 Kurva kalibrasi besi–fenantrolin dari Contoh 3.8 (atas) dan residunya (bawah). Residu yang tersebar acak dan kecil adalah tanda model garis lurus memadai. Garis putus-putus di panel bawah menandai ±2$s_y$.](fig/kalibrasi.png)

### Koefisien korelasi bukan bukti kelurusan

Pada Contoh 3.8, **koefisien korelasi** *r* = 0,999 96. Program pengolah data juga sering menampilkan **koefisien determinasi** *R*². Sebelum menerima garis kalibrasi hanya karena *r* mendekati 1, perhatikan rentang sinyal dari standar pertama sampai standar terakhir. Jika kenaikannya besar, penyimpangan yang kecil dibandingkan dengan kenaikan itu masih mungkin cukup besar untuk memengaruhi kadar yang kita laporkan. Bahkan kurva yang melengkung dapat memberi *r* = 0,995 atau lebih.

Untuk melihat penyimpangan itu dengan lebih jelas, **periksa residunya**. Jika residu di kedua ujung positif dan residu di tengah negatif, garis terletak di bawah titik-titik ujung dan di atas titik-titik tengah. Pola ini atau kebalikannya mengisyaratkan kelengkungan. Jika sebaran residu makin lebar pada konsentrasi tinggi, periksa apakah variansi galat berubah. Satu residu yang sangat besar memberi alasan untuk menelusuri kembali pengamatan itu sebelum memutuskan apakah titiknya merupakan pencilan.

::: {.awas}
**Awas: empat data, satu persamaan garis**

Pada tahun 1973, ahli statistik F. J. Anscombe membuat empat himpunan data yang rerata, variansi, garis regresi, dan koefisien korelasinya praktis sama. Setelah digambar, bentuknya ternyata sangat berbeda. Himpunan pertama tersebar acak di sekitar garis dan yang kedua jelas melengkung. Himpunan ketiga lurus sempurna kecuali satu pencilan. Pada himpunan keempat, hampir semua titik berada pada satu nilai *x* dan garisnya ditentukan oleh satu titik yang letaknya jauh. Pelajarannya sederhana: **gambar dahulu datamu**. Jangan menerima persamaan garis dan *r* dari perangkat lunak tanpa melihat grafiknya dan grafik residunya.
:::

::: {.ilmuwan}
**Jejak ilmuwan · Gauss, Legendre, dan planet yang hilang, 1801**

Pada 1 Januari 1801, astronom Giuseppe Piazzi di Palermo menemukan sebuah benda langit kecil yang bergerak di antara bintang-bintang. Benda itu kelak dinamai Ceres. Piazzi mengamatinya selama beberapa minggu sebelum Ceres menghilang di dekat cahaya Matahari. Karena lintasan yang teramati sangat pendek, para astronom tidak tahu harus mencari ke mana ketika benda itu muncul kembali.

Carl Friedrich Gauss, saat itu berusia 24 tahun, menghitung orbitnya dari pengamatan yang sedikit dan tidak teliti itu. Pada akhir Desember 1801, Franz Xaver von Zach menemukan Ceres kembali sangat dekat dengan posisi yang diramalkan Gauss. Belakangan Gauss menjelaskan bahwa ia meminimalkan jumlah kuadrat selisih antara pengamatan dan perhitungan. Menurut pengakuannya, metode itu sudah ia pakai sejak 1795.

Namun, yang pertama kali **menerbitkan** metode kuadrat terkecil adalah Adrien-Marie Legendre, pada 1805, dalam lampiran karyanya tentang orbit komet. Ia menyajikannya sebagai cara yang praktis dan adil untuk menyelesaikan persamaan yang jumlahnya lebih banyak daripada besaran yang dicari. Gauss menerbitkannya pada 1809 dalam *Theoria Motus* dengan tambahan yang penting, yaitu pembenaran dari teori peluang. Bila galat pengamatan tersebar menurut kurva lonceng, yang kini kita sebut sebaran normal atau Gauss, garis kuadrat terkecil adalah garis yang paling mungkin. Perselisihan tentang siapa yang lebih dahulu menemukannya tidak pernah benar-benar selesai.

*Pelajaran untuk kita.* Dari beberapa posisi yang sudah tercatat, Gauss meramalkan posisi Ceres yang belum teramati. Dari beberapa standar, kita meramalkan sinyal pada konsentrasi yang belum kita ukur. Dalam kedua persoalan itu, garis atau orbit terbaik baru dapat dipercaya bila kita juga memahami sifat galat pengamatannya.
:::

::: {.kuis}
**Kuis cepat 3.6**

Tiga standar memberi titik (1,0; 2,1), (2,0; 3,9), (3,0; 6,0). Hitung *m* dan *b* dengan persamaan (3.5) dan (3.6).
:::

## 3.7 Ketidakpastian hasil dari kurva kalibrasi

Saat menyusun kalibrasi, kita mengetahui konsentrasi standar lalu mengukur sinyalnya. Sekarang kita menempuh arah sebaliknya. Dari rerata *k* pembacaan sampel, $\bar{y}_\mathrm{s}$, kita kurangi sinyal latar yang diwakili intersep. Sisanya kita bagi dengan perubahan sinyal per satuan konsentrasi. Untuk absorbansi dan kemiringan dalam L/mg, hasil pembagian ini bersatuan mg/L.

$$x = \frac{\bar{y}_\text{s} - b}{m}$$

Andaikan kita mengukur larutan yang sama berulang kali sampai rerata sinyalnya sangat teliti. Garis kalibrasi masih dapat sedikit bergeser atau berputar jika kita menyiapkan deret standar baru. Kemiringan dan intersep juga saling berkaitan karena garis harus melalui pusat data.

Persamaan berikut menaksir simpangan baku konsentrasi dengan memperhitungkan hubungan itu. Kita memakai model linear di subbab 3.6, menganggap pengukuran sampel independen dari kalibrasi, serta menganggap variansi sinyal sampel sama dengan variansi sinyal standar. Pendekatan ini cocok bila kemiringan terukur cukup pasti dan jauh dari nol.

$$s_x = \frac{s_y}{\lvert m\rvert}\sqrt{\frac{1}{k} + \frac{1}{n} + \frac{(\bar{y}_\text{s} - \bar{y})^2}{m^2 S_{xx}}} \qquad \text{(3.10)}$$

Di sini *n* menyatakan banyaknya pengamatan kalibrasi dan $\bar{y}$ rerata sinyal standar. Faktor $s_y/|m|$ mengubah sebaran sinyal menjadi sebaran konsentrasi. Semua suku di bawah akar tak berdimensi. Untuk galat normal, selang kepercayaan pendekatan adalah $x\pm t s_x$. Kita menggunakan *n* − 2 derajat kebebasan karena $s_y$ ditaksir dari garis kalibrasi.

Perhatikan bagaimana masing-masing suku di bawah akar berubah jika kita mengulang sebagian pekerjaan di laboratorium.

- **1/*k*** mengecil jika kita menambah pembacaan sampel yang independen. Rerata sinyal sampel menjadi lebih pasti, sedangkan garis kalibrasi tetap sama.
- **1/*n*** mengecil jika kita menambah pengamatan standar yang independen. Dengan lebih banyak data, kita dapat menaksir rerata sinyal standar dengan lebih teliti.
- **Suku ketiga** mengukur pengaruh jarak sinyal sampel dari pusat data. Tepat di pusat, suku ini nol. Di kedua ujung, perubahan kecil pada kemiringan lebih terasa pengaruhnya. Jika sinyal sampel berada di luar rentang yang sudah diuji, sesuaikan pengenceran atau buat kalibrasi baru yang sesuai.

::: {.contoh}
**Contoh 3.9 · Konsentrasi besi dalam air sumur**

Sampel air sumur yang diperlakukan sama dengan standar Contoh 3.8 diukur tiga kali: *A* = 0,452; 0,447; 0,455. Hitung konsentrasi besi dan selang kepercayaan 95 %-nya. Bandingkan dengan ketidakpastian bila sampel hanya diukur sekali.

**Perkiraan.** Ketiga pembacaan absorbansi mendekati 0,45. Karena setiap kenaikan kadar besi satu miligram per liter menambah absorbansi sekitar 0,2, dengan mengabaikan intersep yang kecil kita perkirakan kadar besi sekitar 0,45/0,2 ≈ 2,2 mg/L. Kadar ini dekat dengan pusat deret standar, tempat ketidakpastian akibat kalibrasi paling kecil. Dengan merata-ratakan tiga pembacaan, kita juga memperkecil pengaruh variasi acak sinyal sampel.

**Penyelesaian.** Rerata tiga pembacaan adalah (0,452 + 0,447 + 0,455)/3 = 0,45133. Nilai ini berada di antara absorbansi standar 2 dan 3 mg/L. Pada garis kalibrasi, intersep menyatakan absorbansi yang diperkirakan saat kadar besi nol. Kita kurangkan dahulu intersep dari rerata pembacaan agar yang tersisa hanya kenaikan absorbansi yang kita kaitkan dengan besi. Karena kemiringan menyatakan kenaikan absorbansi per satuan kadar, kita bagi selisih tadi dengan kemiringan dari Contoh 3.8.
$$x = \frac{0{,}4513 - 0{,}0028}{0{,}198\,54} = 2{,}259\ \text{mg/L}$$

Ada tiga pembacaan sampel (*k* = 3) dan enam titik kalibrasi (*n* = 6). Perhatikan bahwa 0,4513 adalah rerata sampel, sedangkan 0,4992 adalah rerata standar. Selisih kedua angka inilah yang masuk ke suku terakhir persamaan (3.10).
$$\frac{(0{,}4513-0{,}4992)^2}{0{,}19854^2\times17{,}50}\approx0{,}0033$$

$$s_x=\frac{0{,}00393}{0{,}19854}\sqrt{\frac{1}{3}+\frac{1}{6}+0{,}0033}\approx0{,}0140\ \text{mg/L}$$

Untuk memilih pengali *t*, kita kembali ke enam titik standar yang dipakai untuk menaksir kemiringan dan intersep. Setelah dua parameter itu ditaksir, tersisa ν = 4 derajat kebebasan. Pada tingkat kepercayaan 95 %, *t* = 2,776. Jadi, batas selang berada pada jarak $\pm 2{,}776 \times 0{,}0140 = \pm 0{,}039$ mg/L dari taksiran kadar.

Setelah pembulatan, kita laporkan **Fe = 2,26 ± 0,04 mg/L** (95 %).

Untuk membandingkan pengaruh jumlah ulangan saja, pertahankan sinyal di sekitar 0,4513 dan ganti 1/3 dengan 1 di bawah akar. Kini $s_x$ menjadi 0,0214 mg/L, sekitar 50 % lebih besar. Dua suku lain tetap sama karena deret standar yang kita pakai tetap sama.

**Memahami hasil.** Sinyal sampel berada dekat pusat kurva, sehingga suku ketiga hanya 0,0033, sangat kecil dibandingkan dengan 1/*k* + 1/*n* = 0,500. Jadi, ketidakpastiannya terutama ditentukan oleh banyaknya pembacaan sampel dan banyaknya standar. Seandainya sampel memberi *A* = 0,95, di dekat ujung atas, $s_x$ akan menjadi 0,0176 mg/L, sekitar 25 % lebih besar.

Pada Gambar 3.5, temukan titik gelap di panel kanan. Ikuti kurvanya ke kedua ujung rentang standar. Kenaikan kurva menunjukkan bagaimana ketidakpastian bertambah ketika hasil makin jauh dari pusat. Panel kiri memperlihatkan gejala serupa untuk rerata respons, tetapi lebar pita di sana sengaja diperbesar.

Selang yang kita hitung di sini hanya memuat galat acak kalibrasi dan pengukuran. Pengaruh pengenceran sampel, kemurnian bahan standar, dan efek matriks perlu dinilai secara terpisah (subbab 2.6).
:::

![Gambar 3.5 Panel kiri memperlihatkan pita kepercayaan 95 % untuk rerata respons dari Contoh 3.8. Lebar pita diperbesar 20 kali agar terlihat. Panel kanan menunjukkan simpangan baku konsentrasi untuk tiga pembacaan sampel. Titik gelap menandai air sumur dari Contoh 3.9. Daerah berarsir abu-abu menunjukkan rentang standar.](fig/pita.png)

::: {.kuis}
**Kuis cepat 3.7**

Dalam persamaan (3.10), suku mana yang tidak dapat diperkecil dengan menambah ulangan pengukuran sampel? Bagaimana cara memperkecilnya?
:::

## 3.8 Adisi standar

Dalam kalibrasi eksternal, kita mengharapkan kenaikan konsentrasi analit yang sama menghasilkan kenaikan sinyal yang sama pada standar dan sampel. Bagaimana jika komponen lain dalam sampel mengubah respons alat? Pada AAS nyala, misalnya, kadar garam yang tinggi dapat mengubah kekentalan larutan. Akibatnya, pengabutan larutan berubah dan jumlah analit yang mencapai nyala pun dapat berubah meskipun konsentrasinya tetap.

Komponen lain dalam sampel membentuk **matriks**. Fosfat dapat mengikat kalsium menjadi senyawa yang sukar teratomisasi, protein dalam serum dapat mengubah respons elektrode, dan komponen yang terelusi bersama analit dapat menekan ionisasi pada spektrometri massa. Dalam contoh-contoh ini, **efek matriks** dapat mengubah kemiringan kurva kalibrasi meskipun komponen matriks sendiri tidak menghasilkan sinyal pada pengukuran analit.

Cobalah membandingkan dua larutan dengan kadar tembaga sama, satu dibuat dengan air suling dan satu lagi dengan air yang banyak mengandung garam. Jika larutan kedua memberi sinyal lebih kecil, kurva dalam air suling akan membuat kita menaksir kadar tembaga terlalu rendah. Kita dapat menyiapkan standar dalam matriks yang menyerupai sampel (*matrix matching*), misalnya air laut buatan.

Bila komposisi matriks sulit ditiru, kita dapat menambahkan tembaga dalam jumlah yang diketahui langsung ke beberapa porsi sampel. Perubahan sinyal lalu menunjukkan respons tembaga dalam lingkungan kimia sampel itu sendiri. Inilah dasar **adisi standar**. Cara ini mensyaratkan agar analit tambahan dan analit asli memberikan respons yang sama per satuan konsentrasi.

### Adisi standar ganda

Masukkan volume sampel yang sama ke setiap labu. Sisakan satu labu tanpa tambahan standar, beri labu lainnya tambahan yang berbeda, lalu encerkan semuanya sampai volume akhir yang sama. Dengan begitu, setiap labu mempunyai konsentrasi analit asli dan kadar komponen matriks yang sama.

Pada sumbu mendatar kita catat konsentrasi tambahan setelah pengenceran. Titik nol pada sumbu ini berarti tidak ada standar yang ditambahkan. Labu itu tetap mengandung analit dari sampel. Jika respons linear dan sinyal latar aditif telah dikoreksi, sinyal mengikuti hubungan

$$y = m\,(x_\text{tambah} + x_\text{labu}) = m x_\text{tambah} + b$$

Suku tetapnya adalah $b=m x_\mathrm{labu}$. Di sini $x_\mathrm{labu}$ menyatakan konsentrasi yang berasal dari sampel setelah pengenceran. Karena *b* adalah respons analit asli dan *m* adalah respons per satuan konsentrasi, kita memperoleh

$$x_\text{labu} = \frac{b}{m} \qquad \text{(3.11)}$$

Ada dua titik potong pada grafik adisi standar yang mudah tertukar. Untuk membaca titik potong pada sumbu tegak, perhatikan labu tanpa tambahan standar. Sinyalnya sebesar *b* karena analit dari sampel sudah ada di dalamnya.

Untuk melihat konsentrasi analit asal pada grafik, ikuti garis ke kiri sampai respons yang diperkirakan oleh model menjadi nol. Dari $0=m x_\mathrm{tambah}+b$ kita peroleh $x_\mathrm{tambah}=-b/m$. Untuk kemiringan positif, tanda negatif memberi tahu kita bahwa titik potong terletak di sebelah kiri titik awal penambahan baku. **Jarak** dari titik potong ke nol itulah yang menyatakan konsentrasi analit asal dalam labu, sesuai dengan persamaan (3.11).

Karena titik potong berada di luar rentang pengukuran, sedikit perubahan kemiringan dapat menggeser letaknya. Untuk memperkirakan seberapa besar pergeseran itu, kita gunakan pendekatan berikut untuk simpangan baku koordinat titik potong.

$$s_{x_\text{E}} = \frac{s_y}{\lvert m\rvert}\sqrt{\frac{1}{n} + \frac{\bar{y}^2}{m^2 S_{xx}}} \qquad \text{(3.12)}$$

Bandingkan persamaan (3.12) dengan persamaan (3.10). Kali ini kita mencari posisi pada garis ketika $\bar{y}_\text{s}$ = 0. Nilai nol ini kita tetapkan untuk mencari titik potong, sehingga tidak ada pengukuran sampel terpisah yang menyumbang suku 1/*k*. Karena titik potong terletak di luar rentang pengamatan, ketidakpastian hasil adisi standar umumnya lebih besar daripada hasil kalibrasi eksternal dengan jumlah titik yang sama. Keuntungannya, kita mengukur kemiringan dalam matriks sampel. Jika ada zat lain yang ikut menyumbang sinyal tetap, sumbangannya masih perlu dikoreksi.

::: {.contoh}
**Contoh 3.10 · Tembaga dalam limbah industri yang kaya garam**

Sampel limbah cair dari industri pelapisan logam dianalisis dengan AAS nyala. Ke dalam lima labu takar 25,00 mL masing-masing dimasukkan 10,00 mL sampel, lalu 0; 1,00; 2,00; 3,00; dan 4,00 mL larutan standar Cu 10,0 mg/L, dan semuanya diencerkan sampai tanda. Setelah koreksi latar, absorbansinya 0,218; 0,316; 0,415; 0,509; 0,611. (a) Hitung kadar Cu dalam sampel limbah beserta selang kepercayaan 95 %. (b) Kurva kalibrasi eksternal dalam air suling mempunyai kemiringan 0,2950 L/mg. Berapa hasil yang akan diperoleh dengan kalibrasi eksternal, dan apa artinya?

**Perkiraan.** Bandingkan dua labu pertama. Tambahan Cu sebesar 0,4 mg/L dari 1 mL larutan standar dalam volume akhir 25 mL menaikkan absorbansi sekitar 0,098. Tanpa penambahan standar pun, Cu dari sampel sudah menghasilkan absorbansi 0,218, sedikit lebih dari dua kali kenaikan tadi. Jadi, kita perkirakan kadar Cu dari sampel dalam labu sebesar 0,218/0,098 × 0,4 ≈ 0,89 mg/L.

**Penyelesaian.** (a) Dalam labu kedua, 1,00 mL larutan standar menyumbang 1,00/25,00 dari konsentrasi stok, yaitu 0,400 mg/L. Dengan cara yang sama kita memperoleh pasangan data berikut.

| Standar yang ditambahkan (mL) | Cu tambahan dalam labu (mg/L) | Absorbansi |
|---:|---:|---:|
| 0,00 | 0,000 | 0,218 |
| 1,00 | 0,400 | 0,316 |
| 2,00 | 0,800 | 0,415 |
| 3,00 | 1,200 | 0,509 |
| 4,00 | 1,600 | 0,611 |

Gunakan kolom kedua untuk *x* dan kolom terakhir untuk *y*. Regresi memberi *m* = 0,24475 L/mg, *b* = 0,2180 dan $s_y$ = 0,001889. Saat konsentrasi Cu tambahan sama dengan nol, garis memotong sumbu absorbansi pada *b*. Karena semua labu mengandung volume sampel yang sama dan diencerkan sampai tanda yang sama, absorbansi ini mewakili sumbangan Cu dari sampel di setiap labu. Kita anggap Cu dari sampel dan dari standar memberi respons yang sama per satuan konsentrasi. Jadi, untuk mencari konsentrasi Cu dari sampel dalam labu, kita bagi intersep itu dengan kemiringan garis.

$$x_\mathrm{labu}=\frac{0{,}2180}{0{,}24475}=0{,}8907\ \text{mg/L}.$$

Dengan lima titik, $\bar{y}=0{,}4138$ dan $S_{xx}=1{,}600$ (mg/L)². Dari persamaan (3.12) kita peroleh

$$s_{x_\mathrm{E}}=\frac{0{,}001889}{0{,}24475}\sqrt{\frac{1}{5}+\frac{0{,}4138^2}{0{,}24475^2\times1{,}600}}=0{,}0109\ \text{mg/L}.$$

Dengan tiga derajat kebebasan, setengah lebar selang 95 % sekitar 3,182 × 0,0109 = 0,035 mg/L. Tembaga dalam 25,00 mL larutan berasal dari 10,00 mL limbah. Dengan mengabaikan ketidakpastian volume, kita kalikan kadar dan setengah lebar selangnya dengan 25,00/10,00.

$$c_\mathrm{Cu}=2{,}5\times(0{,}891\pm0{,}035)=(2{,}23\pm0{,}09)\ \text{mg/L}$$


(b) Dengan asumsi intersep eksternal nol setelah koreksi latar, absorbansi 0,218 memberikan 0,218/0,2950 = 0,739 mg/L dalam labu. Setelah dikalikan 2,5 hasilnya menjadi 1,85 mg/L dalam limbah. Dibandingkan dengan hasil adisi standar, selisih relatifnya (1,85 − 2,23)/2,23 × 100 % ≈ −17 %.

**Memahami hasil.** Untuk kenaikan kadar Cu yang sama, kenaikan absorbansi dalam limbah hanya sekitar 0,24475/0,2950 = 83 % dari kenaikan dalam air suling. Ini menjelaskan mengapa kalibrasi eksternal menghasilkan kadar sekitar 17 % lebih rendah. Perbedaan ini konsisten dengan penekanan sinyal oleh matriks. Untuk memastikan komponen mana yang menyebabkannya, kita memerlukan percobaan tambahan.
:::

![Gambar 3.6 Garis biru memotong sumbu mendatar di −0,891 mg/L. Jarak titik itu dari nol memberi kadar Cu asal sampel dalam labu. Garis jingga memakai konsentrasi standar dalam air suling. Pada absorbansi 0,218, garis jingga memberi pembacaan hanya 0,739 mg/L.](fig/adisi.png)

### Adisi standar tunggal

Jika sampel terbatas dan hubungan linear sudah teruji, kita dapat memakai dua porsi sampel dengan volume sama. Tambahkan standar hanya pada porsi kedua, lalu encerkan keduanya hingga volume akhir yang sama. Setelah koreksi latar, nyatakan sinyal porsi pertama sebagai $I_\text{X}$ dan sinyal porsi kedua sebagai $I_\text{S+X}$. Konsentrasi analit asli setelah pengenceran sama dalam kedua labu, yaitu $[\text{X}]_\text{f}$. Hanya labu kedua yang mendapat tambahan sebesar $[\text{S}]_\text{f}$. Jika kedua larutan mempunyai kepekaan yang sama, perbandingan sinyalnya sama dengan perbandingan konsentrasi total analitnya.

$$\frac{I_\text{X}}{I_\text{S+X}} = \frac{[\text{X}]_\text{f}}{[\text{X}]_\text{f} + [\text{S}]_\text{f}} \quad\Longrightarrow\quad [\text{X}]_\text{f} = \frac{I_\text{X}\,[\text{S}]_\text{f}}{I_\text{S+X} - I_\text{X}} \qquad \text{(3.13)}$$

Ambil labu pertama dan ketiga dari Contoh 3.10. Tambahan 0,800 mg/L menghasilkan kenaikan absorbansi 0,415 − 0,218 = 0,197. Jika respons sebanding dengan kadar, absorbansi awal 0,218 setara dengan $0{,}218\times0{,}800/0{,}197=0{,}885$ mg/L. Dengan faktor pengenceran 2,5 kita memperoleh 2,21 mg/L dalam limbah. Dua titik ini memberi hasil yang dekat dengan hasil lima titik. Dengan lima titik kita juga bisa memeriksa kelengkungan melalui residu. Gangguan yang memberi sinyal tetap masih perlu diperiksa secara terpisah pada kedua cara.

::: {.kuis}
**Kuis cepat 3.8**

Mengapa adisi standar tidak dapat mengoreksi galat yang disebabkan oleh zat pengganggu yang memberi sinyal sendiri, misalnya zat lain yang juga menyerap cahaya pada panjang gelombang yang sama?
:::

## 3.9 Standar internal

Bayangkan kita menyuntikkan larutan yang sama dua kali ke dalam kromatograf gas. Puncak analit pada suntikan kedua lebih kecil. Apakah kadar analit dalam larutan berubah? Pada penyuntikan manual, volume yang kita maksudkan sebesar 1 µL dapat berbeda beberapa persen dari satu suntikan ke suntikan berikutnya. Jika volume yang masuk lebih kecil, jumlah analit yang sampai ke detektor ikut berkurang meskipun kadar dalam larutan tetap.

Kita dapat memeriksa dugaan itu dengan mengikuti puncak zat lain yang ikut masuk dalam suntikan yang sama. Jika perubahan volume merupakan satu-satunya penyebab dan respons alat linear, luas kedua puncak akan berkurang dalam proporsi yang sama.

**Standar internal** adalah zat pembanding yang kita gunakan untuk tujuan ini. Kita pilih senyawa S yang tidak ada dalam sampel dan berperilaku mirip dengan analit X, lalu menambahkannya pada kadar yang sama ke dalam setiap larutan standar dan sampel yang akan diukur. Sekarang kita dapat mengikuti **perbandingan** sinyal analit terhadap sinyal standar internal. Bila volume suntikan 5 % terlalu kecil dan kedua sinyal turun 5 %, perbandingannya tetap.

Prinsip yang sama dapat membantu ketika laju aspirasi nebulizer berubah, suhu plasma bergeser, atau sebagian zat hilang selama ekstraksi. Dalam setiap kasus, kita perlu memastikan bahwa perubahan tersebut memengaruhi kedua sinyal secara sebanding. Untuk mengikuti kehilangan selama ekstraksi, misalnya, standar internal harus sudah ada sebelum ekstraksi dimulai. Untuk melihat bagaimana pengaruh volume suntikan dapat dikoreksi, perhatikan Gambar 3.7.

Pada Gambar 3.7, suntikan kedua hanya membawa 80 % volume suntikan pertama. Bila kedua luas puncak ikut menjadi 80 %, faktor 0,80 muncul sekaligus di pembilang dan penyebut rasio luas. Rasionya tetap. Namun, konsentrasi yang sama dari dua zat belum tentu menghasilkan luas puncak yang sama. Untuk memperhitungkan perbedaan itu, kita gunakan **faktor respons relatif** *F*. Dalam buku ini, respons per satuan konsentrasi analit X dibagi dengan respons per satuan konsentrasi standar internal S.

$$\frac{A_\text{X}}{[\text{X}]} = F\,\frac{A_\text{S}}{[\text{S}]} \qquad \text{(3.14)}$$

Dalam persamaan ini, *A* menyatakan sinyal, misalnya luas puncak. Mula-mula kita mengukur campuran yang konsentrasi X dan S-nya sudah diketahui untuk menentukan *F*. Sesudah itu, kita dapat menghitung kadar X dalam sampel dari rasio sinyal dan kadar S yang kita tambahkan. Untuk rentang konsentrasi yang lebar, kita periksa hubungan ini pada beberapa campuran dengan memetakan perbandingan sinyal $A_\text{X}/A_\text{S}$ terhadap perbandingan konsentrasi.

![Gambar 3.7 Prinsip standar internal pada kromatografi gas. Dua suntikan larutan yang sama, dengan volume yang berbeda 20 %: luas setiap puncak berubah, tetapi perbandingan luas puncak etanol (X) terhadap 1-propanol (S) tetap.](fig/standar-internal.png)

::: {.contoh}
**Contoh 3.11 · Etanol dalam pembersih tangan**

Kadar etanol dalam gel pembersih tangan ditentukan dengan kromatografi gas memakai 1-propanol sebagai standar internal. (a) Campuran standar yang mengandung 5,00 % v/v etanol dan 2,00 % v/v 1-propanol memberi luas puncak 41 250 (etanol) dan 18 910 (1-propanol). (b) Sebanyak 1,00 mL sampel dicampur dengan 1-propanol lalu diencerkan sampai 10,00 mL sehingga kadar 1-propanol dalam larutan ukur 2,00 % v/v; luas puncaknya 58 900 (etanol) dan 19 475 (1-propanol). Hitung kadar etanol dalam pembersih tangan.

**Perkiraan.** Propanol di kedua larutan berkadar sama. Rasio luas etanol terhadap propanol naik dari sekitar 2,2 menjadi 3,0. Kadar etanol dalam larutan ukur diperkirakan sekitar 3,0/2,2 kali 5 %, atau hampir 7 %. Karena sampel diencerkan sepuluh kali, kadar awalnya seharusnya mendekati 70 % v/v.

**Penyelesaian.** (a) Dalam campuran standar, kadar etanol dan propanol berbeda. Jika kita langsung membandingkan luas puncaknya, kita belum tahu seberapa besar perbedaan itu berasal dari respons alat terhadap masing-masing zat. Karena itu, kita bagi dahulu luas setiap puncak dengan kadar zat yang menghasilkannya. Perbandingan kedua respons per satuan kadar ini tidak berdimensi karena kita menggunakan satuan yang sama untuk kedua zat.
$$F = \frac{A_\text{X}/[\text{X}]}{A_\text{S}/[\text{S}]} = \frac{41\,250/5{,}00}{18\,910/2{,}00} = \frac{8250}{9455} = 0{,}8726$$

(b) Pada larutan ukur, rasio luas puncak etanol terhadap propanol adalah 58 900/19 475 ≈ 3,024. Menurut persamaan (3.14), rasio ini sama dengan *F* dikalikan rasio konsentrasi. Untuk mendapatkan konsentrasi etanol, kita kalikan rasio luas dengan kadar propanol lalu membaginya dengan *F*.
$$[\text{X}] = \frac{A_\text{X}}{A_\text{S}} \times \frac{[\text{S}]}{F} = \frac{58\,900}{19\,475} \times \frac{2{,}00}{0{,}8726} = 6{,}93\,\%\ \text{v/v}$$

Sampel diencerkan 10 kali, jadi kadar etanol dalam pembersih tangan **69,3 % v/v**.

**Memahami hasil.** Hasil 69,3 % v/v sesuai dengan perkiraan awal. Coba periksa arah koreksinya. Nilai *F* lebih kecil daripada satu, sehingga pada kadar yang sama etanol memberi luas puncak lebih kecil daripada propanol. Rasio konsentrasi etanol terhadap propanol seharusnya lebih besar daripada rasio luas puncaknya. Hasil 6,93/2,00 ≈ 3,47 memang lebih besar daripada 3,024. Pemeriksaan ini membantu kita mengenali kekeliruan bila *F* tanpa sengaja dikalikan.
:::

### Memilih standar internal

Kita menginginkan zat yang mengalami perubahan serupa dengan analit selama penyiapan dan pengukuran, tetapi sinyal keduanya harus dapat dibedakan. Pada kromatografi, kita dapat memilih homolog atau isomer analit yang tidak ada dalam sampel dan menghasilkan puncak terpisah. Pada ICP, kita dapat memilih unsur yang tidak ada dalam sampel dan mempunyai energi ionisasi yang mirip dengan analit, misalnya Y, In, atau Rh.

Dalam spektrometri massa, perbedaan massa dapat membantu kita membedakan dua zat yang sifat kimianya hampir sama. Salah satu pilihan adalah **analit yang dilabel isotop**, misalnya dengan mengganti beberapa atom H dengan deuterium atau ¹²C dengan ¹³C. Jika kita menambahkan pembanding ini sebelum ekstraksi dan pemurnian, kehilangan yang sebanding pada kedua bentuk analit tidak mengubah rasionya. Prinsip ini mendasari pengenceran isotop, yang dapat memberikan hasil sangat akurat bila kedua bentuk sudah tercampur merata dan berperilaku sama selama analisis.

::: {.strategi}
**Strategi: memilih cara kalibrasi**

| Keadaan | Cara kalibrasi |
|---|---|
| Matriks sederhana atau dapat ditiru; banyak sampel sejenis | kalibrasi eksternal (standar dalam matriks yang sama bila perlu) |
| Matriks rumit, berbeda dari sampel ke sampel, atau tidak diketahui; efek matriks terbukti | adisi standar |
| Sinyal berubah karena volume suntikan, aspirasi, atau kehilangan selama penyiapan | standar internal |
| Efek matriks dan sinyal yang tidak stabil sekaligus | standar internal yang dilabel isotop, atau adisi standar dengan standar internal |

Bandingkan kemiringan eksternal dan kemiringan adisi pada beberapa sampel yang mewakili. Pertimbangkan ketidakpastian selisihnya. Dua kemiringan yang tampak serupa masih mungkin menghasilkan perbedaan kadar yang penting bagi tujuan analisis jika data pembanding terlalu sedikit.
:::

::: {.kuis}
**Kuis cepat 3.9**

Pada Contoh 3.11, analis menambahkan terlalu sedikit 1-propanol sehingga kadar sebenarnya dalam larutan ukur 1,90 % v/v. Dalam perhitungan ia tetap menggunakan 2,00 % v/v. Anggap volume akhir tepat. Tentukan besar dan arah galat relatif kadar etanol yang dilaporkan.
:::
