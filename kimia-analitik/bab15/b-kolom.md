## 15.4 Distilasi sederhana

Pada Contoh 15.3 kita mengembunkan uap pertama dan memperoleh cairan dengan fraksi mol benzena 0,714. Misalkan kita membiarkan tetes demi tetes masuk ke dalam botol yang sama sampai separuh isi labu berpindah. Untuk menentukan komposisi isi botol, kita perlu tahu bagaimana komposisi tetesan berubah selama penampungan.

Pada **distilasi sederhana**, uap yang meninggalkan labu langsung diembunkan di pendingin. Cairan hasil pengembunan disebut **distilat**, sedangkan cairan yang masih ada di labu disebut **residu**. Karena distilat tidak dikembalikan ke labu, setiap tetes yang kaya benzena mengurangi bagian benzena dalam residu. Uap berikutnya berasal dari cairan yang sudah berubah komposisinya. Akibatnya, tetesan berikutnya pun mengandung lebih sedikit benzena. Distilasi sederhana adalah proses yang terus bergeser; tidak ada satu komposisi distilat yang mewakili seluruh proses.

**Mengikuti perubahan di labu.** Kita anggap cairan tercampur rata dan uap yang keluar setiap saat setimbang dengan cairan itu. Kita juga mengabaikan pengembunan kembali di leher labu, kehilangan uap, dan cairan yang tertahan di alat. Misalkan pada suatu saat terdapat *L* mol cairan dengan fraksi mol komponen yang lebih atsiri sebesar *x*. Jumlah komponen itu di labu adalah *Lx* mol. Ketika sedikit uap keluar, jumlah cairan berubah sebesar d*L*. Karena isinya berkurang, d*L* bernilai negatif.

Uap yang keluar berjumlah −d*L* mol. Jika fraksi mol komponen atsiri di dalam uap sebesar *y*, penampung menerima −*y* d*L* mol komponen itu. Jumlahnya di labu berkurang sebanyak yang diterima penampung. Jadi, perubahan di labu adalah $\mathrm{d}(Lx)=y\,\mathrm{d}L$. Baik *L* maupun *x* berubah. Dengan aturan turunan hasil kali, kita peroleh

$$x\,\mathrm{d}L+L\,\mathrm{d}x=y\,\mathrm{d}L,\qquad \frac{\mathrm{d}L}{L}=\frac{\mathrm{d}x}{y-x}.$$

Untuk *y* > *x*, kedua ruas negatif. Ini sesuai dengan pengamatan bahwa jumlah cairan dan fraksi mol benzena di labu sama-sama turun. Kita sekarang menjumlahkan semua perubahan kecil tadi dari keadaan awal (*L*₀, *x*₀) sampai keadaan akhir (*L*, *x*). Hasilnya disebut **persamaan Rayleigh**. Bentuk integralnya dapat memakai data kesetimbangan terukur. Untuk bentuk terakhir, kita masukkan persamaan (15.6) dan menganggap α tetap serta lebih besar daripada satu.

$$\ln\frac{L}{L_0} = \int_{x_0}^{x}\frac{\mathrm{d}x}{y - x} = \frac{1}{\alpha - 1}\left[\ln\frac{x}{x_0} + \alpha\ln\frac{1 - x_0}{1 - x}\right] \qquad \text{(15.7)}$$

Jika kamu ingin menelusuri asal dua logaritma di ruas kanan, perhatikan bahwa $1/(y-x)=[1/x+\alpha/(1-x)]/(\alpha-1)$. Integral suku pertama memberi ln *x*. Suku kedua memberi −α ln(1 − *x*) karena turunan 1 − *x* adalah −1.

Sesudah memperoleh *x*, kita dapat kembali ke botol penampung. Dari *L*₀*x*₀ mol komponen atsiri yang tersedia semula, sebanyak *Lx* mol masih di labu. Selisihnya masuk ke botol bersama komponen lain. Karena jumlah distilat *L*₀ − *L* mol, fraksi mol rata-rata komponen atsiri dalam distilat gabungan adalah

$$x_\text{D}=\frac{L_0x_0-Lx}{L_0-L}.$$

Nilai *x*D mencakup semua tetes sejak awal pengumpulan. Untuk menyatakan komposisi uap yang sedang keluar, kita tetap menggunakan *y*.

::: {.contoh}
**Contoh 15.6 · Separuh campuran didistilasi**

Campuran benzena–toluena *x*₀ = 0,50 (α = 2,5) didistilasi sederhana sampai separuh jumlah molnya tertampung. Hitung komposisi residu dan komposisi rata-rata distilat. Bandingkan dengan uap pertama (*y* = 0,714).

**Rencana.** Pilih 100 mol sebagai jumlah awal agar kita dapat mengikuti mol benzena secara langsung. Setelah 50 mol tertampung, 50 mol masih di labu. Gunakan nisbah 50/100 untuk mencari komposisi residu, lalu hitung mol benzena yang berpindah ke botol.

**Perkiraan.** Distilat pasti lebih kaya benzena daripada 0,50 tetapi kurang dari 0,714, karena uap yang keluar belakangan makin miskin. Residu pasti di bawah 0,50.

**Penyelesaian.** Ruas kiri persamaan (15.7) sama dengan ln 0,50 = −0,69315. Dengan *x*₀ = 0,50 dan α = 2,5, kita mencari nilai *x* yang memenuhi

$$\frac{\ln(x/0{,}50)+2{,}5\ln[0{,}50/(1-x)]}{1{,}5}=-0{,}69315.$$

Kita dapat mempersempit rentang jawaban dengan mencoba beberapa nilai. Pada *x* = 0,30 ruas kiri bernilai sekitar −0,901, sedangkan pada *x* = 0,40 nilainya sekitar −0,453. Karena ruas kiri naik ketika *x* naik, jawaban berada di antara keduanya. Pada *x* = 0,35 hasilnya sekitar −0,675. Kita perlu menurunkan *x* sedikit lagi. Pengulangan langkah ini memberi *x* = 0,345955 atau **0,346**.

Fraksi mol yang baru kita peroleh menyatakan komposisi cairan di dalam labu. Untuk mengetahui komposisi isi botol, kita telusuri ke mana perginya 50,00 mol benzena semula. Di dalam labu masih tersisa 50 × 0,345955 ≈ 17,30 mol benzena. Jadi, dalam 50 mol distilat terdapat sekitar 32,70 mol benzena. Fraksi mol rata-ratanya adalah 32,70/50 = **0,654**.

Jika kita teruskan hingga 80 mol tertampung, nisbah *L*/*L*₀ tinggal 0,20. Dengan cara yang sama diperoleh *x* ≈ 0,1624. Di labu masih ada 20 × 0,1624 ≈ 3,25 mol benzena, sehingga fraksi mol rata-rata dalam 80 mol distilat adalah (50 − 3,25)/80 ≈ **0,584**.

**Memahami hasil.** Pada saat separuh campuran sudah tertampung, fraksi mol benzena rata-rata 0,654 memang berada di antara 0,500 dan 0,714. Jika penampungan diteruskan, jumlah benzena dalam botol naik dari 32,70 menjadi 46,75 mol. Namun, selama itu kita juga menambah cukup banyak toluena sehingga kadar benzena turun. Keputusan kapan harus mengganti botol bergantung pada apakah kita lebih memerlukan benzena sebanyak mungkin atau distilat dengan kemurnian tertentu. Ini pertukaran yang sama dengan penggabungan ekstrak di Contoh 14.16: perolehan kembali naik, kemurnian turun.
:::

Untuk membandingkan kedua tujuan itu, bagi mol benzena di botol dengan dua penyebut berbeda. Jika penyebutnya jumlah mol seluruh distilat, hasilnya fraksi mol benzena dalam distilat. Jika penyebutnya 50 mol benzena yang tersedia pada awal percobaan, hasilnya perolehan kembali benzena. Tabel berikut memakai *x*₀ = 0,50 dan α = 2,5 seperti pada Contoh 15.6. Di tabel ini, indeks B pada *x*B menyatakan benzena.

| Bagian yang tertampung | 10 % | 20 % | 30 % | 50 % | 70 % | 80 % | 90 % |
|---|---|---|---|---|---|---|---|
| *x*B rata-rata distilat | 0,705 | 0,695 | 0,683 | 0,654 | 0,613 | 0,584 | 0,547 |
| Benzena awal yang tertampung | 14 % | 28 % | 41 % | 65 % | 86 % | 94 % | 99 % |
| *x*B residu | 0,477 | 0,451 | 0,422 | 0,346 | 0,237 | 0,162 | 0,074 |

![Gambar 15.2 Fraksi benzena dalam distilat gabungan dan fraksi benzena awal yang diperoleh kembali memakai penyebut berbeda. Keduanya kebetulan sama saat separuh campuran awal tertampung karena campuran awal mengandung 50 % mol benzena.](fig/fraksi.png)

Ikuti kedua kurva di Gambar 15.2 dari kiri ke kanan. Pada awal penampungan, tetesannya kaya benzena, tetapi baru sedikit benzena yang terkumpul. Setelah 80 % campuran tertampung, kita telah memperoleh kembali sekitar 94 % benzena awal. Namun, kadar benzena dalam botol tinggal sekitar 58 % mol. Satu distilasi sederhana tidak dapat sekaligus memberi kemurnian tinggi dan perolehan kembali tinggi. Kita dapat mempertahankan kemurnian bagian awal dengan mengganti botol sebelum bagian yang lebih encer masuk.

Setiap bagian yang ditampung terpisah disebut **fraksi**. Bila sampel juga mengandung pengotor yang sangat mudah menguap, sebagian pengotor itu dapat terkumpul dalam **prafraksi** (*forerun*). Bagian yang memenuhi sasaran disebut **fraksi jantung** (*heart cut*). Fraksi terakhir atau **ekor** masih dapat mengandung zat yang berharga dan dapat dipertimbangkan untuk distilasi ulang. Suhu uap di kepala distilasi membantu kita memilih waktu pergantian penampung jika hubungan suhu dengan komposisi pada tekanan kerja sudah diketahui.

::: {.contoh}
**Contoh 15.7 · Kapan berhenti menampung?**

Dari campuran benzena–toluena *x*₀ = 0,50 (α = 2,5), seorang analis memerlukan distilat yang rata-rata mengandung paling sedikit 68 % mol benzena. (a) Berapa bagian campuran boleh ditampung, dan berapa persen benzena yang terkumpul? (b) Bila ia menampung 20 % pertama di penampung A, lalu 30 % berikutnya di penampung B, berapa komposisi isi B?

**Rencana.** Cari dahulu dua kolom tabel yang mengapit kemurnian sasaran. Untuk memperhalus batasnya, ubah sedikit demi sedikit fraksi yang tertampung. Pada bagian (b), hitung selisih mol benzena antara dua waktu penggantian botol.

**Perkiraan.** Ketika 30 % tertampung, fraksi mol benzena masih 0,683. Ketika 50 % tertampung, nilainya tinggal 0,654. Karena 0,680 lebih dekat ke 0,683, batasnya mestinya sedikit di atas 30 %. Botol B mulai diisi belakangan, sehingga kadar benzena di B mestinya lebih rendah daripada di A.

**Penyelesaian.** (a) Berdasarkan tabel saja, pilihan yang memenuhi syarat adalah menampung 30 % campuran. Saat itu sekitar 41 % benzena awal sudah diperoleh. Untuk mencari **batas maksimum**, misalkan *f* adalah fraksi jumlah mol awal yang tertampung. Untuk setiap mol campuran awal, botol berisi *f* mol distilat dan labu masih berisi 1 − *f* mol cairan. Tepat pada batas kemurnian, benzena dalam botol berjumlah 0,680*f* mol. Jika jumlah ini kita kurangkan dari jumlah benzena semula, kita memperoleh jumlah benzena yang masih berada di labu. Untuk mendapatkan fraksi molnya, kita bagi dengan jumlah mol seluruh cairan yang tersisa di labu. Dengan demikian,

$$x=\frac{0{,}500-0{,}680f}{1-f}.$$

Masukkan nilai ini dan *L*/*L*₀ = 1 − *f* ke persamaan (15.7). Kita mencari penyelesaian dalam rentang 0,30–0,50. Sebagai pemeriksaan, pada *f* = 0,324 kita mendapat *x* ≈ 0,414. Kedua ruas persamaan Rayleigh mendekati ln 0,676 ≈ −0,392. Jadi, kita boleh menampung sekitar **32,4 %** campuran. Dari 50 mol benzena semula, 32,4 × 0,680 ≈ 22,03 mol masuk botol, setara dengan perolehan kembali **44,1 %**.

(b) Gunakan lagi dasar 100 mol campuran awal. Saat 20 mol pertama tertampung, botol A berisi 20 × 0,69473 ≈ 13,895 mol benzena. Setelah 50 mol tertampung, kedua botol bersama-sama memuat sekitar 32,702 mol benzena. Selisih kedua jumlah benzena itu masuk ke botol B. Kita perlu membaginya dengan jumlah mol distilat yang tertampung sejak botol diganti, sehingga fraksi mol benzena di botol B adalah (32,702 − 13,895)/30 ≈ **0,627**.

**Memahami hasil.** Menampung 30 % memberi sedikit kelonggaran terhadap syarat kemurnian. Menampung 32,4 % memberi perolehan kembali terbesar menurut model, tetapi hampir tidak menyisakan kelonggaran. Jika semua isi A dan B dicampur, kadar rata-ratanya kembali ke 65,4 % mol, di bawah sasaran. Memisahkan botol memungkinkan kita mempertahankan bagian yang sudah memenuhi syarat sambil mengolah bagian berikutnya secara terpisah.
:::

::: {.otak}
**Otak-atik · Mana komposisi botol kedua?**

Pada Contoh 15.6, misalkan campuran awal berjumlah 100 mol. Ketika 50 mol sudah tertampung, analis mengganti botol. Ia berhenti setelah jumlah keseluruhan distilat mencapai 80 mol. Apakah botol kedua mengandung 58,4 % mol benzena?

Buat neraca mol untuk kedua botol secara terpisah. Angka 58,4 % berlaku untuk campuran keduanya. Kita perlu mengurangi **jumlah mol benzena** lalu membaginya dengan mol cairan dalam botol kedua.

Dari penyelesaian Rayleigh sebelum pembulatan, pada batas pertama tertampung 32,70 mol benzena dan pada batas kedua 46,75 mol. Botol kedua berisi 46,75 − 32,70 = 14,05 mol benzena dalam 80 − 50 = 30 mol distilat. Fraksi molnya 14,05/30 ≈ **0,468**.

Cek balik dengan mencampur kedua botol. Hasilnya (32,70 + 14,05)/80 ≈ 0,584. Fraksi terakhir lebih miskin benzena daripada campuran awal walaupun distilat gabungan masih lebih kaya. Selama proses berjalan, cairan di labu terus berubah, sehingga tetes-tetes terakhir makin didominasi toluena.
:::

::: {.kuis}
**Kuis cepat 15.4**

(a) Pada Contoh 15.6, berapa persen benzena awal yang berada di distilat ketika separuh campuran tertampung? (b) Pada kondisi contoh ini, mengapa uap yang keluar belakangan lebih miskin benzena daripada uap pertama?
:::

## 15.5 Distilasi fraksional dan pelat teoretis

Untuk mendapatkan distilat yang lebih kaya benzena, kita dapat mendidihkan kembali isi botol A dari Contoh 15.7. Uap pertamanya akan lebih kaya benzena lagi. Namun, setiap kali kita mengulangi cara itu, sebagian benzena tetap tinggal di labu sebelumnya, dan setelah beberapa ulangan sebagian besar benzena tersebar di banyak residu. Dalam **kolom fraksionasi**, cairan yang tertinggal masih berkesempatan bertukar zat dengan uap yang datang dari bawah.

Ikuti setetes cairan yang terbentuk di pendingin puncak. Sebagian kondensat diambil sebagai distilat. Sisanya dikembalikan ke kolom dan disebut **refluks**. Ketika turun melalui pelat atau membasahi bahan isian seperti cincin kaca dan spiral logam, refluks bersentuhan dengan uap yang sedang naik. Molekul kedua komponen dapat berpindah ke kedua arah. Pada kondisi pemisahan benzena–toluena, hasil bersihnya adalah sebagian toluena berpindah dari uap ke cairan dan sebagian benzena berpindah dari cairan ke uap. Kalor pengembunan membantu menyediakan energi bagi penguapan. Akibatnya, uap makin kaya benzena ke arah puncak dan cairan makin kaya toluena ke arah dasar. Kolom melakukan sendiri apa yang pada Gambar 15.1 kita lakukan dengan mendidihkan ulang, tanpa harus memindahkan cairan dari satu labu ke labu lain.

**Apa yang dihitung sebagai satu pelat?** Bayangkan kita dapat mengambil sampel cairan dan uap yang meninggalkan satu bagian kolom. Bila komposisi keduanya sesuai dengan pasangan yang setimbang pada tekanan dan suhu bagian itu, kontak tadi setara dengan satu **pelat teoretis**. Pada kolom isian, kita tidak melihat pelat secara fisik. Kita mengukur panjang isian aktif dan menentukan berapa tahap setimbang yang akan memberi pemisahan yang sama. Panjang isian yang mewakili satu tahap disebut **tinggi setara satu pelat teoretis** atau HETP (*height equivalent to a theoretical plate*).

$$\text{HETP} = \frac{\text{panjang isian aktif}}{\text{jumlah pelat teoretis}}$$

Jika panjang dinyatakan dalam cm, HETP juga dinyatakan dalam cm. Untuk panjang yang sama, makin kecil HETP, makin banyak tahap yang tersedia. Kolom Vigreux memiliki tonjolan kaca di dinding dalamnya, sedangkan kolom isian menyediakan permukaan kontak melalui butiran, cincin atau spiral. Pada kolom pita berputar (*spinning band*), pita yang bergerak membantu memperbarui kontak uap dan cairan. Dalam kondisi yang sesuai, HETP isian yang efisien dapat berorde beberapa sentimeter dan pada kolom pita berputar dapat kurang dari 1 cm. Nilai untuk perhitungan sebaiknya berasal dari uji kolom pada kondisi yang mewakili pemakaian. Dalam kromatografi (Bab 18) kita juga memakai tinggi pelat untuk membandingkan efisiensi kolom, dengan cara penentuan yang berbeda.

::: {.contoh}
**Contoh 15.8 · Berapa panjang kolom yang diperlukan?**

Uji kolom dengan campuran baku menunjukkan bahwa kolom isian 60 cm setara 6 pelat teoretis. (a) Hitung HETP. (b) Bila suatu pemisahan memerlukan 20 pelat teoretis, berapa panjang kolom isian yang sama?

**Rencana.** Gunakan hasil uji untuk mencari panjang isian yang setara dengan satu tahap. Kemudian kalikan panjang ini dengan jumlah tahap yang harus disediakan oleh isian. Kita anggap susunan isian dan kondisi aliran tetap sebanding.

**Perkiraan.** Jika kolom sepanjang 60 cm menghasilkan enam pelat teoretis, setiap pelat mewakili panjang kolom sekitar 10 cm. Dengan efisiensi yang sama, dua puluh pelat memerlukan kolom sepanjang kira-kira 200 cm atau 2 m.

**Penyelesaian.** (a) HETP menyatakan panjang isian yang setara dengan satu pelat teoretis. Dengan membagi panjang isian yang diuji dengan jumlah pelat yang dihasilkannya, kita peroleh HETP = 60 cm/6 = **10 cm**.

(b) Untuk menyediakan 20 tahap dengan isian yang sama, kita kalikan jumlah tahap dengan panjang isian per tahap. Panjang yang diperlukan adalah 20 × 10 cm = **200 cm** atau **2,0 m**.

**Memahami hasil.** Jika ruang di meja terbatas, kita dapat mempertimbangkan isian lain. Misalnya, isian dengan HETP 1,5 cm hanya memerlukan panjang 30 cm untuk 20 tahap yang sama. Sebelum memilihnya, periksa apakah HETP itu dicapai pada laju aliran yang sesuai untuk sampel kita. Uap yang bergerak terlalu cepat atau pembasahan yang tidak merata dapat memperbesar HETP. HETP adalah sifat kolom *pada kondisi kerja tertentu*, bukan sifat tetap bahan isian.
:::

**Mengikuti aliran di bagian atas kolom.** HETP membantu kita mengubah jumlah tahap menjadi panjang kolom. Untuk menentukan jumlah tahap tersebut, kita perlu menghubungkan komposisi pada satu pelat dengan pelat berikutnya. Nomori pelat dari puncak ke bawah. Bayangkan sebuah batas yang mengelilingi pendingin total dan semua pelat sampai pelat ke-*n*, di atas tempat masuknya umpan.

Uap dari pelat *n* + 1 masuk melintasi batas itu. Ada dua aliran yang keluar, yaitu cairan yang turun dari pelat *n* dan distilat yang diambil di puncak. Di bagian ini *V*, *L*, dan *D* menyatakan **laju alir molar** uap, cairan dan distilat, misalnya dalam mol/menit. Pada keadaan tunak tidak ada penumpukan bahan, sehingga *V* = *L* + *D*. Jika kita hanya menghitung komponen yang lebih atsiri, setiap laju alir dikalikan dengan fraksi molnya.

$$Vy_{n+1}=Lx_n+Dx_\text{D}.$$

Kita nyatakan banyaknya cairan yang dikembalikan untuk setiap mol distilat sebagai **perbandingan refluks** *R* = *L*/*D*. Di sini *R* tidak bersatuan dan berbeda dari tetapan gas pada persamaan (15.1). Membagi neraca komponen dengan *V* = (*R* + 1)*D* menghasilkan hubungan berikut.

$$y_{n+1} = \frac{R}{R + 1}\,x_n + \frac{x_\text{D}}{R + 1} \qquad \text{(15.8)}$$

Jika laju alir molar cairan dan uap masing-masing praktis tetap di sepanjang bagian atas kolom, kita dapat memakai satu **garis operasi** untuk seluruh bagian itu. Perhatikan indeks dalam persamaan (15.8). Cairan *xₙ* dan uap $y_{n+1}$ melintas di antara **dua pelat yang bersebelahan**. Sebaliknya, persamaan kesetimbangan (15.6) menghubungkan cairan *xₙ* dan uap *yₙ* yang **meninggalkan pelat yang sama**.

Perbedaan ini penting karena menentukan urutan perhitungan. Dari uap puncak, kita gunakan kesetimbangan untuk mencari cairan di pelat pertama. Setelah komposisi cairan itu diketahui, neraca aliran memberi komposisi uap dari pelat kedua. Kita kembali memakai kesetimbangan untuk mencari cairan di pelat kedua, dan seterusnya. Pada grafik *y* terhadap *x*, langkah ini membentuk tangga di antara kurva kesetimbangan dan garis operasi. Inilah dasar **metode McCabe–Thiele** (1925). Jika kita melewati pelat umpan, neraca berubah dan bagian bawah kolom memerlukan garis operasi tersendiri.

Ketika semua kondensat dikembalikan, *D* mendekati nol untuk laju kondensasi yang tetap. Dalam batas **refluks total** ini, *R* menuju tak hingga, koefisien *xₙ* mendekati satu dan suku terakhir mendekati nol. Garis operasi menjadi $y_{n+1}=x_n$. Kondisi inilah yang digambarkan oleh pengayaan berturut-turut pada Gambar 15.1. Refluks total memberi pemisahan terbaik untuk jumlah pelat tertentu, tetapi tidak menghasilkan distilat sama sekali.

::: {.contoh}
**Contoh 15.9 · Menghitung pelat dari puncak ke bawah**

Distilat benzena–toluena *x*D = 0,95 diambil dengan perbandingan refluks *R* = 3 (α = 2,5). Hitung komposisi cairan di setiap pelat, mulai dari pelat puncak, sampai fraksi benzena di cairan turun di bawah 0,50. Bandingkan dengan refluks total dan dengan *R* = 1,5.

**Rencana.** Mulai dari komposisi uap yang masuk ke pendingin total. Balik persamaan (15.6) untuk mencari *x* dari *y*. Setelah itu, gunakan persamaan (15.8) untuk berpindah satu pelat ke bawah. Anggap semua pelat yang kita periksa masih berada di bagian pengayaan.

**Perkiraan.** Pada refluks total, nisbah benzena terhadap toluena harus turun dari 19 ke bawah 1 jika kita menelusuri kolom dari atas. Karena 2,5³ = 15,625 dan 2,5⁴ ≈ 39, kita akan melewati sasaran pada pelat keempat. Bila sebagian distilat diambil, kita menduga perlu lebih banyak pelat.

**Penyelesaian.** Karena seluruh uap yang meninggalkan pelat teratas mengembun di pendingin, komposisinya sama dengan komposisi distilat, yakni *y*₁ = *x*D = 0,95. Dari komposisi uap ini kita dapat menghitung komposisi cairan yang meninggalkan pelat yang sama, yaitu *x*₁ = *y*/(α − (α − 1)*y*) = 0,95/(2,5 − 1,5 × 0,95) = 0,884.

Cairan itu turun dan berpapasan dengan uap dari pelat 2. Kedua aliran ini meninggalkan pelat yang berbeda, sehingga komposisinya tidak dapat kita hubungkan langsung dengan persamaan kesetimbangan. Untuk mencari komposisi uap tersebut, kita masukkan *x*₁ ke garis operasi. Hasilnya *y*₂ = 0,75 × 0,88372 + 0,2375 ≈ 0,90029, sehingga dari hubungan kesetimbangan pada pelat kedua kita peroleh *x*₂ = 0,783.

Untuk *R* = 1,5, persamaan yang sama memberi *y*₂ = 0,60 × 0,88372 + 0,38 ≈ 0,91023. Pada refluks total kita langsung memakai *y*₂ = *x*₁. Tabel berikut mempertahankan angka penjaga selama perhitungan dan membulatkan hasil tiap pelat saat ditampilkan.

| Pelat | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| *x* (refluks total) | 0,884 | 0,752 | 0,549 | 0,327 | | |
| *x* (*R* = 3) | 0,884 | 0,783 | 0,653 | 0,516 | 0,400 | |
| *x* (*R* = 1,5) | 0,884 | 0,802 | 0,713 | 0,627 | 0,554 | 0,498 |

Untuk mencapai cairan di bawah 0,50 diperlukan **4** tahap pada refluks total, **5** pada *R* = 3, dan **6** pada *R* = 1,5.

**Memahami hasil.** Dengan *R* = 3, dari setiap empat mol kondensat kita mengambil satu mol dan mengembalikan tiga mol. Jika laju kondensasi tetap dan *R* diturunkan menjadi 1,5, bagian yang kita ambil naik dari 25 % ke 40 %. Tabel memperlihatkan akibatnya. Komposisi cairan pelat pertama tetap sama karena kita menetapkan kemurnian puncak yang sama. Perbedaan baru tampak di pelat kedua, setelah kita memperhitungkan berapa banyak kondensat yang kembali. Jumlah tahap di sini berlaku sampai batas komposisi yang ditanyakan, belum mencakup seluruh kolom. Polanya jelas: makin banyak distilat yang kita ambil, makin banyak pelat yang diperlukan untuk kemurnian yang sama.
:::

**Bila sampelnya hanya beberapa mililiter.** Untuk mempertahankan kontak dengan uap, permukaan isian harus terbasahi. Cairan yang membasahi isian dan mengisi ruang di dalam kolom disebut **cairan tertahan** (*holdup*). Jika 3 mL tertahan dari sampel 10 mL, hampir sepertiga sampel belum berada di labu ataupun penampung, dan bagian ini tidak ikut terukur bila kita hanya menganalisis distilat. Pada mikrodistilasi, kita perlu memperhitungkan bagian ini dalam neraca dan dapat memilih kolom pendek atau pita berputar dengan volume tertahan kecil.

Laju pendidihan memengaruhi jumlah cairan yang tertahan. Bila laju terlalu rendah, sebagian isian dapat tetap kering. Bila laju terlalu tinggi, aliran uap menghambat turunnya cairan. Cairan menumpuk dan kolom mengalami **banjir** (*flooding*). Dalam kedua keadaan itu, kontak uap dengan cairan tidak lagi merata. Suhu sepanjang kolom, keteraturan tetesan kondensat dan hasil uji pemisahan membantu kita menilai apakah kondisi kerja masih sesuai dengan kondisi saat HETP ditentukan.

::: {.kuis}
**Kuis cepat 15.5**

(a) Kolom pita berputar 50 cm setara 100 pelat teoretis. Berapa HETP-nya? (b) Mengapa mendistilasi terlalu cepat menurunkan jumlah pelat teoretis efektif?
:::

## 15.6 Jumlah pelat minimum dan perbandingan refluks

Pada Contoh 15.9 kita bisa menghitung tahap satu demi satu. Jika kita baru hendak menilai apakah kolom yang ada cukup panjang, ada cara yang lebih singkat. Kita mulai dari keadaan yang paling menguntungkan bagi pengayaan, yaitu refluks total.

Misalkan *x*W adalah fraksi mol komponen yang lebih atsiri di cairan dasar dan *x*D adalah fraksi molnya dalam kondensat di puncak. Meskipun tidak ada produk yang diambil pada refluks total, komposisi di kedua ujung kolom tetap dapat dibandingkan. Di dasar, nisbah mol A/B adalah *x*W/(1 − *x*W). Setiap tahap setimbang ke arah puncak mengalikan nisbah itu dengan α. Untuk memperoleh nisbah sasaran *x*D/(1 − *x*D), kita perlu mengetahui berapa kali perkalian tersebut harus dilakukan.

Dengan menganggap α tetap, kita bagi nisbah di puncak dengan nisbah di dasar, lalu mengambil logaritma hasil baginya. Jumlah tahap minimum, *N*min, dinyatakan oleh **persamaan Fenske**.

$$N_\text{min} = \frac{\ln\left[\dfrac{x_\text{D}}{1 - x_\text{D}}\cdot\dfrac{1 - x_\text{W}}{x_\text{W}}\right]}{\ln\alpha} \qquad \text{(15.9)}$$

Dalam hitungan kita, labu pendidih atau pendidih ulang parsial menyumbang satu tahap jika uapnya setimbang dengan cairan yang tertinggal. Pendingin total hanya mengembunkan seluruh uap menjadi cairan dengan komposisi keseluruhan yang sama, sehingga tidak menambah tahap pemisahan. Untuk menentukan jumlah tahap utuh yang memenuhi sasaran, bulatkan hasil ke atas. Untuk perhitungan lanjutan dengan korelasi empiris, pertahankan nilai sebelum pembulatan. Persamaan Fenske tidak bergantung pada komposisi umpan; hanya kedua ujung kolom dan α yang menentukannya.

**Batas lain ketika distilat diambil.** Jika laju uap tetap, kita dapat mengambil lebih banyak distilat dengan mengurangi refluks. Pada grafik *y* terhadap *x*, garis operasi bagian atas lalu mendekati kurva kesetimbangan. Di daerah tempat kedua garis hampir bertemu, setiap langkah hanya sedikit mengubah komposisi. Bila keduanya tepat bertemu di jalur pemisahan, langkah berikutnya akan mengembalikan kita ke titik yang sama. Kita mencapai **perbandingan refluks minimum**, *R*min. Untuk pemisahan yang dibatasi oleh titik ini, jumlah tahap yang dibutuhkan mendekati tak hingga saat *R* turun mendekati *R*min dari atas. Jadi, ada dua batas yang saling berlawanan: refluks total memberi tahap paling sedikit tanpa produk, refluks minimum memberi produk terbanyak dengan tahap tak hingga.

Untuk melihat asal batas itu, pilih campuran biner dengan α tetap dan umpan berupa **cairan jenuh**, yaitu cairan pada titik gelembungnya. Misalkan fraksi mol A dalam umpan *x*F. Untuk kurva kesetimbangan biasa dengan α > 1 dan sasaran distilat lebih kaya daripada uap setimbang umpan, titik pertemuan pembatas berada pada *x*F. Sebut fraksi mol uap setimbang di titik itu *y*F. Masukkan pasangan ini ke garis operasi (15.8) dan susun ulang. Kita memperoleh $R_\text{min}=(x_\text{D}-y_\text{F})/(y_\text{F}-x_\text{F})$. Dengan mengganti *y*F melalui (15.6), kita sampai pada bentuk khusus persamaan Underwood berikut.

$$R_\text{min} = \frac{1}{\alpha - 1}\left[\frac{x_\text{D}}{x_\text{F}} - \frac{\alpha(1 - x_\text{D})}{1 - x_\text{F}}\right] \qquad \text{(15.10)}$$

Sebagai langkah awal membandingkan rancangan, kita dapat mencoba *R* sebesar 1,2–1,5 kali *R*min. Pilihan akhirnya bergantung pada biaya pemanasan, pendinginan, dan jumlah pelat yang tersedia. Di laboratorium, kepala distilasi dapat membagi kondensat antara jalur balik dan penampung. Jika ukuran tetes sama, mengembalikan sepuluh tetes untuk setiap satu tetes yang diambil memberi *R* sekitar 10.

::: {.contoh}
**Contoh 15.10 · Merancang pemisahan benzena–toluena**

Umpan cair jenuh dengan *x*F = 0,50 akan dipisahkan menjadi distilat *x*D = 0,95 dan residu *x*W = 0,05, dengan α = 2,5. Hitung (a) jumlah pelat minimum, (b) perbandingan refluks minimum, dan (c) jumlah pelat minimum bila kemurnian dinaikkan menjadi 0,99/0,01.

**Rencana.** Gunakan komposisi di kedua ujung kolom untuk menghitung *N*min. Untuk *R*min, kita perlu mengetahui pula komposisi dan keadaan termal umpan. Sesudah itu kita dapat mengubah sasaran kemurnian tanpa mengubah α.

**Perkiraan.** Perbandingan A/B harus naik dari 0,05/0,95 ≈ 1/19 ke 19, yaitu faktor 361. Dengan 2,5 per tahap: 2,5⁶ ≈ 244, 2,5⁷ ≈ 610. Jadi sekitar 6–7 tahap.

**Penyelesaian.** (a) Nisbah benzena terhadap toluena di dasar adalah 0,05/0,95 = 1/19. Di puncak nisbahnya 0,95/0,05 = 19. Jadi, pengayaan yang diperlukan sebesar 19² = 361. Dari persamaan Fenske kita memperoleh *N*min = ln 361/ln 2,5 ≈ **6,43 tahap**. Jika tahap harus utuh, diperlukan tujuh tahap, terdiri atas satu pendidih setimbang dan enam pelat teoretis dalam kolom.

(b) Dari persamaan (15.10), *R*min = [0,95/0,50 − 2,5 × 0,05/0,50]/1,5 = (1,90 − 0,25)/1,5 = **1,10**. Sebagai pemeriksaan, uap setimbang umpan mengandung 0,71429 bagian mol benzena. Nisbah (0,95 − 0,71429)/(0,71429 − 0,50) memberi nilai yang sama. Jika dipilih 1,3 kali batas itu, *R* kerja = 1,43.

(c) Untuk sasaran baru, nisbah di dasar 1/99 dan di puncak 99. Jadi, *N*min = ln(99²)/ln 2,5 ≈ **10,03 tahap**. Sepuluh tahap hanya memberi pengayaan 2,5¹⁰ ≈ 9537, masih di bawah 9801. Diperlukan **11 tahap utuh**.

**Memahami hasil.** Perubahan sasaran dari 95 % menjadi 99 % pada kedua ujung menambah sekitar 3,60 tahap teoretis pada refluks total. Sekarang pertahankan sasaran 99/1 dan kecilkan α. Pada α = 1,2 diperlukan 50,41 tahap teoretis dan pada α = 1,05 diperlukan sekitar 188,36 tahap. Karena *N*min berbanding terbalik dengan ln α, dan ln α mendekati α − 1 bila α dekat satu, menurunkan α − 1 dari 0,2 ke 0,05 hampir melipatempatkan jumlah tahap. Hitungan ini menjelaskan mengapa untuk dua isomer dengan keatsirian sangat mirip kita dapat mempertimbangkan sifat lain, seperti perbedaan afinitas terhadap fase diam dalam kromatografi.
:::

::: {.dalam}
**Lebih dalam: dari mana persamaan Fenske berasal?**

Kita pertahankan penomoran dari atas seperti pada Contoh 15.9. Pada pelat *n*, nisbah A/B dalam uap yang meninggalkan pelat sama dengan α kali nisbah dalam cairan yang meninggalkan pelat itu. Pada refluks total, neraca untuk bagian kolom di atas pelat tersebut memberi $x_{n-1}=y_n$. Jadi, jika kita bergerak satu tahap ke atas,

$$\frac{x_{n-1}}{1-x_{n-1}}=\frac{y_n}{1-y_n}=\alpha\frac{x_n}{1-x_n}.$$

Kesamaan komposisi dua aliran yang berpapasan berasal dari neraca komponen. Di dalam kolom, hanya sebagian uap yang perlu mengembun selama kontak dengan cairan. Pengembunan seluruh uap berlangsung di pendingin total di puncak.

Setelah *N* tahap dari dasar ke puncak, diperoleh $x_\mathrm{D}/(1-x_\mathrm{D})=\alpha^N x_\mathrm{W}/(1-x_\mathrm{W})$. Ambil logaritma untuk memperoleh persamaan (15.9). Pola ini serupa dengan pengayaan bertingkat dalam Contoh 14.17. Jika α berbeda antartahap, gantikan αⁿ dengan hasil kali seluruh nilai α. Rata-rata geometris semua nilai itu memberi faktor efektif per tahap. Memakai rata-rata geometris nilai puncak dan dasar saja merupakan pendekatan.

Untuk garis operasi lurus pada refluks terbatas, kita menganggap aliran molar dalam masing-masing bagian kolom praktis tetap. Asumsi ini lebih masuk akal bila entalpi penguapan molar kedua komponen mirip dan kehilangan panas kecil. Pada refluks total, kesamaan komposisi aliran yang berpapasan sudah mengikuti neraca pada keadaan tunak tanpa aliran produk atau umpan.
:::

**Menaksir jumlah tahap pada refluks kerja.** Sekarang kita mengetahui dua batas. Pada refluks total jumlah tahap paling sedikit, tetapi tidak ada distilat yang diambil. Di dekat refluks minimum, jumlah tahap menjadi sangat besar. Untuk menaksir kebutuhan di antara keduanya, kita dapat memakai korelasi empiris **Gilliland** (1940). Tulis $X=(R-R_\text{min})/(R+1)$ untuk menyatakan seberapa jauh refluks kerja dari batas minimumnya dan $Y=(N-N_\text{min})/(N+1)$ untuk menyatakan tambahan tahap relatif. Keduanya tidak bersatuan. Salah satu pendekatan aljabar untuk korelasi ini diberikan oleh Eduljee.

$$\frac{N - N_\text{min}}{N + 1} = 0{,}75\left[1 - \left(\frac{R - R_\text{min}}{R + 1}\right)^{0{,}5668}\right] \qquad \text{(15.11)}$$

Sesudah menghitung *X* dan *Y*, kita peroleh $N=(N_\text{min}+Y)/(1-Y)$. Periksa dahulu batas penggunaannya. Jika *R* sangat besar, *X* mendekati satu dan *Y* mendekati nol. Hasilnya sesuai dengan Fenske. Namun, jika kita memasukkan *R* = *R*min, persamaan pendekatan ini memberi *Y* = 0,75, padahal secara fisik *Y* harus mendekati satu ketika jumlah tahap menuju tak hingga. Karena itu gunakan persamaan (15.11) untuk membandingkan pilihan refluks kerja dan hindari ekstrapolasi tepat ke batas minimum.

::: {.contoh}
**Contoh 15.11 · Membayar dengan refluks atau dengan pelat**

Untuk pemisahan Contoh 15.10 (*N*min = 6,4, *R*min = 1,10), perkirakan jumlah tahap yang diperlukan pada *R*/*R*min = 1,1; 1,3; 1,5; 2; dan 3.

**Rencana.** Pertahankan *N*min = 6,42687 dari hitungan sebelum pembulatan. Soal memberi perbandingan refluks kerja terhadap refluks minimum. Kita kalikan setiap nilai perbandingan itu dengan refluks minimum untuk memperoleh *R* yang diperlukan dalam rumus *X*. Dari *X* kita dapat menaksir *Y*, lalu menentukan berapa tahap yang perlu ditambahkan di atas jumlah minimum.

**Perkiraan.** Pada kelipatan 1,1, garis operasi masih dekat dengan kurva kesetimbangan di sekitar umpan. Karena itu, kita memperkirakan kebutuhan tahap terbesar pada pilihan pertama. Ketika refluks diperbesar, pengurangan tahap akan makin kecil.

**Penyelesaian.** Ambil pilihan *R*/*R*min = 1,3. Dengan mengalikan nisbah ini dengan refluks minimum, kita peroleh *R* = 1,43. Selisih refluks kerja dan refluks minimum kita bagi dengan refluks kerja ditambah satu, sehingga *X* = (1,43 − 1,10)/2,43 = 0,136.

Dalam korelasi Eduljee, $X^{0{,}5668}$ = 0,323. Jika hasil ini kita kurangkan dari satu, kita peroleh faktor pengali dalam *Y* = 0,75 × 0,677 = 0,508. Sekarang kita dapat menghitung jumlah tahap dari hubungan *N* = (*N*min + *Y*)/(1 − *Y*) = (6,43 + 0,508)/0,492 = **14,1 tahap**. Perhitungan yang sama untuk empat pilihan lain memberi hasil berikut.

| *R*/*R*min | 1,1 | 1,3 | 1,5 | 2 | 3 |
|---|---|---|---|---|---|
| *R* | 1,21 | 1,43 | 1,65 | 2,20 | 3,30 |
| *N* (tahap, termasuk labu) | 18,2 | 14,1 | 12,3 | 10,3 | 8,7 |

**Memahami hasil.** Dari kelipatan 1,1 ke 1,3, kenaikan refluks sekitar 18 % menghemat sekitar empat tahap. Dari kelipatan 2 ke 3, kenaikan 50 % hanya menghemat sekitar satu setengah tahap. Jika laju produksi distilat dipertahankan, lebih banyak kondensat harus diuapkan dan diembunkan kembali pada refluks tinggi. Untuk memilih titik kerja, bandingkan penghematan panjang kolom dengan tambahan kebutuhan energi ini. Di dekat *R*min, sedikit tambahan refluks sangat menguntungkan; jauh di atasnya, tambahan refluks hampir sia-sia. Untuk kolom yang sudah tersedia, periksa pula apakah laju uap yang diperlukan masih dapat ditangani tanpa banjir.
:::

::: {.kuis}
**Kuis cepat 15.6**

(a) Berapa *N*min untuk *x*D = 0,999 dan *x*W = 0,001 dengan α = 2,5? (b) Mengapa hasil persamaan (15.11) tepat pada *R*min tidak dapat dipakai untuk memilih jumlah pelat?
:::

## 15.7 Azeotrop dan cara melampauinya

Di subbab sebelumnya kita menganggap setiap tahap masih mampu memperbesar nisbah A terhadap B. Anggapan ini perlu diperiksa ketika kita menyuling campuran etanol dan air. Dari larutan encer, kita memang memperoleh uap yang lebih kaya etanol. Akan tetapi, makin dekat komposisi cairan ke sekitar 95,6 % massa etanol pada 1 atm, makin kecil perbedaan komposisi uap dan cairan. Akhirnya, cairan yang kita peroleh dengan mengembunkan seluruh uap memiliki komposisi yang sama dengan cairan yang kita didihkan, dan pengayaan berhenti.

Campuran yang mendidih tanpa mengalami perubahan komposisi pada tekanan tertentu disebut **azeotrop**. Pada grafik *y* terhadap *x*, carilah titik di antara kedua zat murni tempat kurva kesetimbangan bertemu garis *y* = *x*. Di sana nisbah A/B sama di kedua fase sehingga α = 1. Jika cairan itu diuapkan dan diembunkan lagi pada tekanan yang sama, kita kembali ke komposisi semula.

**Azeotrop titik didih minimum.** Penyimpangan positif yang cukup besar dari hukum Raoult dapat membuat tekanan uap total mencapai maksimum pada suatu komposisi. Pada tekanan luar tetap, campuran di sekitar komposisi itu lebih mudah mendidih daripada kedua cairan murninya. Pada 1 atm, azeotrop etanol–air mengandung sekitar 95,6 % etanol menurut massa dan mendidih sekitar 78,2 °C, sedikit di bawah titik didih etanol murni. Ketika larutan etanol encer didistilasi dalam kolom, distilat di puncak mendekati komposisi azeotrop.

**Azeotrop titik didih maksimum.** Jika penyimpangan negatif cukup kuat, campuran tertentu justru paling sukar menguap. Pada 1 atm, larutan sekitar 20,2 % massa HCl mendidih sekitar 108,6 °C. Bila kita mulai dengan larutan lebih encer, uap yang keluar relatif kaya air sehingga kadar HCl di labu naik. Jika kita mulai dari sisi yang lebih pekat, uap relatif kaya HCl sehingga kadarnya di labu turun. Dari kedua arah itu, **residu** mendekati komposisi azeotrop selama masih ada cairan di labu.

::: {.contoh}
**Contoh 15.12 · Membaca azeotrop dengan satuan yang tepat**

(a) Nyatakan azeotrop etanol–air 95,6 % massa dalam fraksi mol etanol. (b) HCl bertitik didih tetap mengandung 20,22 % massa HCl dan bermassa jenis 1,098 g/mL. Hitung molaritasnya.

**Rencana.** Pilih 100 g untuk campuran etanol–air karena datanya dalam persen massa. Untuk HCl kita ingin mengetahui mol per liter larutan. Mulailah dari satu liter dan gunakan massa jenis untuk mengubah volume itu menjadi massa.

**Perkiraan.** (a) Karena satu mol air (18 g) jauh lebih ringan daripada satu mol etanol (46 g), 4,4 % massa air mewakili bagian mol yang lebih besar, sehingga fraksi mol etanol mungkin sekitar 0,9. (b) 1 L ≈ 1100 g, seperlimanya ≈ 220 g HCl ≈ 6 mol.

**Penyelesaian.** (a) Dari 100 g larutan, terdapat 95,6 g etanol dan 4,4 g air. Dengan massa molar masing-masing 46,07 dan 18,015 g/mol, kita memperoleh 95,6/46,07 ≈ 2,075 mol etanol dan 4,4/18,015 ≈ 0,244 mol air. Jadi, fraksi mol etanol adalah 2,075/(2,075 + 0,244) ≈ **0,895**.

(b) Satu liter larutan bermassa 1000 mL × 1,098 g/mL = 1098 g. Sebanyak 0,2022 × 1098 ≈ 222,0 g di antaranya berupa HCl. Dengan massa molar 36,46 g/mol, kita memperoleh 222,0/36,46 ≈ 6,09 mol HCl dalam satu liter, sehingga molaritasnya **6,09 M**.

**Memahami hasil.** Air yang hanya menyumbang 4,4 % massa ternyata menyumbang sekitar 10,5 % jumlah mol. Perbedaan ini masuk akal karena massa molar air lebih kecil daripada massa molar etanol. Untuk massa yang sama, kita memperoleh lebih banyak mol air daripada mol etanol. Jika hendak menempatkan azeotrop pada diagram dengan sumbu fraksi mol etanol, kita gunakan 0,895. Pada larutan HCl kita memerlukan satu data tambahan, yaitu massa jenis pada suhu pengukuran. Komposisi HCl bertitik didih tetap pernah dimanfaatkan untuk membuat larutan baku dengan merujuk pada tabel komposisi terhadap tekanan barometer. Angka 20,22 % dari latihan ini tidak dapat langsung dipakai untuk semua tekanan.
:::

::: {.awas}
**Awas · Azeotrop bukan kekurangan alat**

Jika distilat berhenti bertambah pekat, periksa dahulu satuan kadar yang dilaporkan. Angka 96 % menurut volume mempunyai arti berbeda dari 96 % menurut massa. Setelah satuannya sesuai, bandingkan hasil dengan komposisi azeotrop pada tekanan kerja.

1. **Menambah tinggi kolom** dapat membantu bila kita masih jauh dari komposisi azeotrop. Tepat pada azeotrop, setiap tahap memberi *y* = *x* sehingga penambahan tahap tidak memperkaya distilat.
2. **Mengubah tekanan** dapat memindahkan komposisi azeotrop. Bila kita memakai data pada 1 atm untuk menafsirkan hasil pada tekanan rendah, kita bisa keliru menyimpulkan bahwa kolom tidak bekerja dengan baik.
3. **Periksa bagian yang dianalisis.** Pada etanol–air dari sisi encer, distilat mendekati azeotrop minimum. Pada HCl–air, cairan yang tertinggal di labu mendekati azeotrop maksimum.
:::

**Mengapa titik azeotrop berimpit dengan ekstrem kurva?** Bayangkan bergerak sepanjang kurva titik gelembung pada tekanan tetap. Menurut **aturan Konovalov** untuk campuran biner homogen, uap lebih kaya akan komponen yang penambahannya menurunkan suhu didih. Di sisi kiri suatu minimum, penambahan A menurunkan suhu didih sehingga *y*A > *x*A. Di sisi kanan, penambahan A menaikkan suhu didih sehingga *y*A < *x*A. Di antara kedua sisi itu selisihnya melewati nol. Tepat di minimum, kemiringan kurva nol dan komposisi kedua fase sama. Pada maksimum, arah perubahan di kedua sisi terbalik dan kesimpulannya tetap sama.

**Mengubah kesetimbangan.** Jika posisi azeotrop cukup peka terhadap tekanan, kita dapat memakai dua kolom yang bekerja pada tekanan berbeda. Distilat yang mendekati azeotrop pada tekanan pertama dapat berada di sisi lain dari azeotrop pada tekanan kedua. Di sana pengayaan dapat berlangsung lagi. Kelayakan **distilasi tekanan berubah** (*pressure-swing distillation*) bergantung pada besarnya pergeseran, kebutuhan energi, dan aliran yang harus dikembalikan ke kolom pertama. Campuran tetrahidrofuran–air merupakan salah satu contoh yang telah diteliti dengan cara ini.

Pilihan lain adalah menambahkan komponen ketiga. Pada **distilasi azeotrop**, zat tambahan seperti sikloheksana dapat membentuk campuran bertitik didih rendah yang membawa air ke distilat. Pada **distilasi ekstraktif**, pelarut bertitik didih tinggi seperti etilena glikol mengubah koefisien aktivitas dan volatilitas relatif kedua komponen. Dalam kedua cara itu, pemilihan zat tambahan juga perlu memperhitungkan bagaimana kita akan memisahkannya kembali.

**Memanfaatkan ukuran molekul.** Untuk memisahkan air yang tersisa dalam etanol, kita juga dapat memakai zeolit dengan bukaan pori sekitar 3 Å atau 0,3 nm. Molekul air dapat memasuki pori dan terjerap di dalamnya, sedangkan molekul etanol terlalu besar untuk masuk dengan mudah. Karena pemisahan ini bergantung pada ukuran dan penjerapan, kita dapat melanjutkan pengeringan sekalipun komposisi uap dan cairan sudah sama. Banyaknya air yang perlu dijerap kini menentukan berapa banyak penyaring molekul yang kita butuhkan.

::: {.contoh}
**Contoh 15.13 · Mengeringkan satu liter etanol azeotrop**

Etanol 95,6 % massa bermassa jenis sekitar 0,804 g/mL. Untuk latihan ini anggap setiap gram penyaring molekul 3 Å yang kering dapat menjerap 0,20 g air. Berapa gram penyaring molekul minimum untuk mengeringkan 1,00 L etanol itu?

**Rencana.** Ubah volume larutan menjadi massa, kemudian kurangi bagian etanol untuk mendapatkan massa air. Karena kapasitas dinyatakan per gram penyaring kering, bagi massa air dengan kapasitas tersebut.

**Perkiraan.** Satu liter larutan etanol ini bermassa sekitar 800 g. Air menyumbang 4,4 % dari massa itu, atau sekitar 35 g. Karena penyaring molekul hanya mampu menjerap air hingga seperlima massanya sendiri, diperlukan paling sedikit sekitar lima kali massa air, yaitu 175 g penyaring.

**Penyelesaian.** Satu liter larutan bermassa 1000 mL × 0,804 g/mL = 804 g. Fraksi massa air adalah 1 − 0,956 = 0,044 sehingga ada 0,044 × 804 = 35,376 g air. Dengan kapasitas 0,20 g air per gram penyaring, kita memerlukan 35,376/0,20 = 176,88 g atau sekitar **177 g penyaring kering**.

**Memahami hasil.** Sebagai pemeriksaan, 177 g penyaring dengan kapasitas tersebut dapat menahan sekitar 35,4 g air. Angka ini mengandaikan bahwa setiap gram penyaring dapat digunakan sampai kapasitas yang disebutkan dalam soal. Jadi, massa penyaring yang kita hitung merupakan batas bawah menurut neraca massa. Saat kadar air makin kecil, kapasitas yang dapat dipakai pada kesetimbangan bisa lebih rendah. Kandungan air awal pada penyaring, waktu kontak, suhu dan sasaran kadar air akhir juga memengaruhi kebutuhan sebenarnya. Regenerasi dengan pemanasan atau penurunan tekanan mengikuti ketentuan bahan dan alat yang digunakan.
:::

::: {.kuis}
**Kuis cepat 15.7**

(a) Untuk kedua contoh di subbab ini, campuran mana yang mendekati komposisi azeotrop di puncak dan mana yang mendekatinya di labu? (b) Mengapa penyaring molekul dapat mengeringkan etanol azeotrop, padahal distilasi tidak dapat?
:::
