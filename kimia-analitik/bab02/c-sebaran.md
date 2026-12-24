## 2.7 Sebaran normal: rerata, simpangan baku, derajat kebebasan

### Dari histogram ke kurva lonceng

Bayangkan kita memeriksa kadar vitamin C dalam beberapa bagian jus yang homogen. Pada setiap titrasi, warna indikator diamati kembali dan volume dibaca dari awal. Untuk melihat pola hasilnya, kita kelompokkan kadar yang berdekatan ke dalam selang dengan lebar yang sama. Tinggi setiap batang menunjukkan banyaknya hasil dalam selang itu. Gambar seperti ini disebut **histogram**.

Gambar 2.5 memakai data simulasi agar kadar vitamin C dan kondisi pengukuran dapat kita pertahankan tetap. Pada sepuluh ulangan, satu hasil tambahan saja dapat mengubah bentuk histogram cukup banyak. Pada seratus dan seribu ulangan, pola yang mendasari simulasi makin mudah dikenali. Nilai di bagian tengah lebih sering muncul daripada nilai di kedua ujung. Dalam simulasi ini kita memakai pola simetris berbentuk lonceng yang disebut **sebaran normal** atau **sebaran Gauss**. Memperbanyak ulangan membantu memperlihatkan bentuk sebaran yang ada. Data yang sejak awal menceng, misalnya, dapat tetap menceng meskipun jumlahnya sangat banyak.

![Gambar 2.5 Histogram hasil ulangan yang makin banyak (simulasi dengan μ = 48,15 dan σ = 0,40 mg/100 mL). Dengan 10 data bentuknya belum jelas; dengan 1000 data histogram mendekati kurva normal (garis).](fig/histogram.png)

Untuk menggambarkan kurva normal, kita perlu menentukan letak pusatnya dan seberapa lebar hasil tersebar di sekeliling pusat itu. Lambang $\mu$ menyatakan rerata seluruh hasil yang mungkin diperoleh pada kondisi tersebut, sedangkan $\sigma$ menyatakan simpangan bakunya. Kumpulan semua hasil yang mungkin itu disebut **populasi**. Jika *x* menyatakan salah satu nilai kadar, tinggi kurva pada posisi itu diberikan oleh fungsi kerapatan peluang berikut.

$$y = \frac{1}{\sigma\sqrt{2\pi}}\,\exp\!\left[-\frac{(x - \mu)^2}{2\sigma^2}\right] \qquad \text{(2.9)}$$

Agar bentuk persamaan ini lebih mudah dibaca, perhatikan selisih $x-\mu$. Di pusat kurva selisihnya nol dan kurva mencapai puncaknya. Dua nilai yang berjarak sama di kiri dan kanan pusat menghasilkan kuadrat selisih yang sama. Itulah sebabnya kurva simetris. Jika $\sigma$ membesar, hasil tersebar lebih lebar dan puncak kurva menjadi lebih rendah.

Rerata populasi dan simpangan baku memiliki satuan yang sama dengan hasil pengukuran, misalnya mg/100 mL. Rerata populasi menggambarkan pusat hasil yang diberikan oleh metode. Jika ada bias, pusat itu dapat bergeser dari kadar sebenarnya.

Untuk memperkirakan peluang hasil berada di antara dua kadar, kita gunakan **luas di bawah kurva** di antara kedua batas itu. Luas totalnya satu. Tinggi kurva sendiri mempunyai satuan kebalikan dari satuan *x*, sehingga luas yang kita peroleh setelah memperhitungkan lebar interval tidak bersatuan. Gambar 2.6 memperlihatkan tiga daerah yang sering kita gunakan.

- 68,3 % hasil berada dalam μ ± 1σ;
- 95,4 % hasil berada dalam μ ± 2σ (tepatnya, 95,0 % dalam μ ± 1,96σ);
- 99,7 % hasil berada dalam μ ± 3σ.

Dalam model normal, sekitar tiga dari seribu hasil berada lebih dari tiga simpangan baku dari rerata. Hasil seperti ini patut diperiksa bersama catatan percobaannya. Dalam rangkaian yang sangat panjang, beberapa hasil sejauh itu dapat muncul walaupun prosedur dijalankan dengan benar.

![Gambar 2.6 Luas di bawah kurva normal. Simpangan dinyatakan dalam satuan σ (skor *z*). Sebanyak 68,3 % hasil berada dalam ±1σ, 95,4 % dalam ±2σ, dan 99,7 % dalam ±3σ.](fig/luas-normal.png)

Agar satu tabel peluang dapat dipakai untuk kadar dengan berbagai satuan, kita nyatakan jarak dari pusat sebagai kelipatan simpangan baku. Kurangi nilai *x* dengan rerata populasi, lalu bagi dengan simpangan baku populasi. Hasilnya disebut **skor z**.

$$z = \frac{x - \mu}{\sigma} \qquad \text{(2.10)}$$

Jika *z* = −2, hasil berada dua simpangan baku di bawah rerata. Jika *z* = +2, jaraknya sama tetapi letaknya di atas rerata. Pada tabel normal kumulatif, nilai yang dibaca untuk *z* adalah luas di sebelah kiri *z*. Untuk mencari peluang di sebelah kanan, kurangkan luas tersebut dari satu. Fungsi kumulatif ini lazim ditulis $\Phi(z)$.

::: {.contoh}
**Contoh 2.12 · Seberapa jarang sebuah hasil?**

Dalam kondisi pengukuran yang stabil, hasil titrasi vitamin C dimodelkan dengan sebaran normal yang memiliki rerata 48,15 mg/100 mL dan simpangan baku 0,40 mg/100 mL. Hitung peluang satu hasil melebihi 49,0 mg/100 mL. Hitung pula peluang hasil menyimpang lebih dari dua simpangan baku ke arah mana pun.

**Perkiraan.** Batas 49,0 berada sedikit lebih dari dua simpangan baku di atas rerata. Luas ekor kanan seharusnya hanya beberapa persen dan lebih kecil daripada luas dua ekor di luar dua simpangan baku.

**Penyelesaian.** Batas yang kita tinjau berada 49,0 − 48,15 = 0,85 mg/100 mL di atas rerata. Untuk mengetahui berapa kali simpangan baku jarak ini, gunakan persamaan (2.10). Satuan kadar saling meniadakan.
$$z=\frac{49{,}0-48{,}15}{0{,}40}=2{,}125.$$
Luas di kiri batas ini sekitar 0,9832. Jadi, peluang di kanannya adalah $1-\Phi(2{,}125)\approx0{,}0168$, atau sekitar **1,7 %**. Pada bagian kedua, kita perlu menghitung dua ekor kurva. Sebanyak 95,45 % luas kurva berada di antara −2 dan +2. Sisanya sekitar **4,55 %**, terbagi sama besar pada kedua ekor.

**Memahami hasil.** Jika kondisi ini dipertahankan dalam banyak pengulangan, kita memperkirakan sekitar 17 dari setiap 1 000 hasil melebihi 49,0 mg/100 mL. Hasil di bawah 47,30 mg/100 mL mempunyai peluang yang sama karena batas itu juga berjarak 0,85 mg/100 mL dari rerata. Gunakan kedua ekor ketika arah penyimpangan tidak ditentukan.
:::

### Dari populasi ke sampel: rerata dan simpangan baku sampel

Dalam percobaan sehari-hari kita biasanya hanya memiliki beberapa hasil. Jika kita menitrasi jus enam kali, misalnya, keenam hasil itu merupakan **sampel statistik** dari semua hasil yang mungkin kita peroleh. Di sini kata *sampel* merujuk pada kumpulan angka. Dalam pembahasan pengambilan sampel di Bab 3, kata itu juga dipakai untuk bagian bahan yang kita bawa ke laboratorium.

Untuk memperkirakan pusat sebaran, jumlahkan seluruh hasil $x_i$, lalu bagi dengan banyaknya pengamatan *N*. Huruf *i* menandai urutan pengamatan dan tanda $\sum$ menyatakan penjumlahan. Kita sebut hasilnya **rerata sampel**.

$$\bar{x} = \frac{\sum_{i=1}^{N} x_i}{N} \qquad \text{(2.11)}$$

Untuk mengukur sebaran, kita dapat mulai dengan mengurangkan rerata dari setiap pengamatan. Jika simpangan ini langsung dijumlahkan, hasil positif dan negatif selalu saling meniadakan. Karena itu, kita kuadratkan tiap simpangan sebelum menjumlahkannya. Sesudah membagi jumlah kuadrat dengan banyaknya simpangan yang bebas, kita ambil akar agar hasilnya kembali dalam satuan kadar. Inilah **simpangan baku sampel**, *s*, yang kita gunakan untuk menaksir $\sigma$.

$$s = \sqrt{\frac{\sum_{i=1}^{N} (x_i - \bar{x})^2}{N - 1}} \qquad \text{(2.12)}$$

Besaran di bawah akar, $s^2$, disebut **variansi sampel**. Untuk data dalam mg/100 mL, satuan variansinya (mg/100 mL)². Bila kita hendak melihat besar sebaran dibandingkan dengan kadar yang diukur, kita dapat membagi *s* dengan rerata positif yang cukup jauh dari nol. Perbandingan dalam persen ini disebut **simpangan baku relatif** atau RSD.

$$\text{RSD} = \frac{s}{\bar{x}} \times 100\,\% \qquad \text{(2.13)}$$

Untuk memahami pembagi *N* − 1, ambil tiga hasil dengan rerata 10. Jika dua hasil pertama 9 dan 11, jumlah keduanya 20. Jumlah ketiga hasil harus 30, sehingga hasil terakhir harus 10. Begitu rerata dan dua hasil pertama diketahui, tidak ada lagi pilihan bebas untuk hasil terakhir.

Hal yang sama berlaku pada simpangan dari rerata. Karena jumlah semua simpangan harus nol, hanya *N* − 1 simpangan yang bebas. Jumlah simpangan yang bebas ini disebut **derajat kebebasan**, dilambangkan dengan $\nu$. Untuk pengamatan independen dari populasi yang sama dengan variansi berhingga, pembagian dengan *N* − 1 membuat $s^2$ menjadi penaksir tak bias bagi variansi populasi. Dengan satu pengamatan saja, kita belum dapat memperkirakan sebaran dari pengulangan.

::: {.contoh}
**Contoh 2.13 · Rerata, simpangan baku, dan RSD**

Kadar vitamin C sebuah jus jeruk dititrasi enam kali dengan 2,6-diklorofenolindofenol. Hasilnya (mg/100 mL): 48,2; 47,6; 48,9; 48,0; 47,8; 48,4. Hitung rerata, simpangan baku, variansi, dan RSD.

**Perkiraan.** Keenam kadar berkisar antara 47,6 dan 48,9 dengan pusat sekitar 48,2. Dari rentang sebesar 1,3 kita dapat menaksir secara kasar seberapa jauh hasil individual menyebar di sekitar rerata. Untuk 6 pengamatan dari sebaran normal, rentang rata-rata kira-kira 2,5 kali simpangan bakunya. Dengan membagi rentang yang kita amati dengan faktor itu, kita memperoleh taksiran awal sekitar 0,5.

**Penyelesaian.** Mula-mula tentukan kadar yang menjadi pusat keenam hasil. Semua kadar dalam hitungan berikut dinyatakan dalam mg/100 mL.
$$\bar{x} = \frac{48{,}2 + 47{,}6 + 48{,}9 + 48{,}0 + 47{,}8 + 48{,}4}{6} = \frac{288{,}9}{6} = 48{,}15$$


Pada kolom data pertama setelah kolom label, hasil 48,2 berada 0,05 di atas rerata. Pada kolom berikutnya, hasil 47,6 berada 0,55 di bawah rerata. Setelah dikuadratkan, keduanya memberi sumbangan positif. Lakukan langkah yang sama untuk keempat hasil lain.


| $x_i$ | 48,2 | 47,6 | 48,9 | 48,0 | 47,8 | 48,4 |
|---|---|---|---|---|---|---|
| $x_i - \bar{x}$ | 0,05 | −0,55 | 0,75 | −0,15 | −0,35 | 0,25 |
| $(x_i - \bar{x})^2$ | 0,0025 | 0,3025 | 0,5625 | 0,0225 | 0,1225 | 0,0625 |

Jumlah enam simpangan pada baris kedua adalah nol. Ini cara cepat memeriksa pengurangan sebelum memakai baris ketiga. Jumlah kuadrat simpangan adalah 1,0750 (mg/100 mL)². Karena satu rerata diperkirakan dari enam data, kita membagi dengan 6 − 1 = 5. Variansinya 0,2150 (mg/100 mL)². Akar variansi memberi *s*, lalu kita hitung RSD dengan menyimpan angka tambahan.
$$s=\sqrt{0{,}2150}\approx0{,}464\ \text{mg/100 mL},\qquad \text{RSD}\approx\frac{0{,}46368}{48{,}15}\times100\,\%=0{,}96\,\%.$$

**Memahami hasil.** Simpangan baku sekitar 0,46 mg/100 mL menyatakan ukuran sebaran hasil titrasi individual. Dibandingkan dengan rerata 48,15 mg/100 mL, sebaran ini sedikit di bawah 1 %. Kita belum mengetahui apakah rerata itu dekat dengan kadar sebenarnya. Untuk menilai kemungkinan bias, kita perlu pembanding, misalnya bahan acuan.
:::

### Menggabungkan data: simpangan baku gabungan

Misalkan tiga pupuk memiliki kadar kalium yang berbeda. Kita ingin menilai seberapa konsisten pengukuran berulang pada masing-masing pupuk. Jika semua data dibandingkan dengan satu rerata besar, perbedaan komposisi pupuk akan ikut terhitung sebagai variasi pengukuran. Karena itu, kita hitung simpangan setiap pengamatan dari rerata kelompoknya sendiri.

Apabila kelompok-kelompok tersebut independen dan mempunyai variansi pengukuran yang dapat dianggap sama, kita dapat menggabungkan jumlah kuadrat simpangannya. Penyebutnya adalah jumlah derajat kebebasan seluruh kelompok. Jika ada $N_\text{set}$ kelompok, kita telah menghitung sebanyak itu pula rerata.

$$s_\text{gab} = \sqrt{\frac{\sum_{i} (x_i - \bar{x}_1)^2 + \sum_{j} (x_j - \bar{x}_2)^2 + \cdots}{N_1 + N_2 + \cdots - N_\text{set}}} \qquad \text{(2.14)}$$

Pada pembilang, setiap kelompok menyumbang jumlah kuadrat simpangan dari reratanya sendiri. Pada penyebut, setiap kelompok menyumbang banyaknya pengamatan dikurangi satu. Karena itu, kelompok dengan lebih banyak ulangan ikut menentukan hasil gabungan dengan bobot lebih besar.

::: {.contoh}
**Contoh 2.14 · Simpangan baku gabungan dari tiga sampel pupuk**

Kadar kalium (% K) tiga sampel pupuk ditentukan dengan metode yang sama: sampel 1: 2,31; 2,27; 2,35. Sampel 2: 4,82; 4,90; 4,85; 4,87. Sampel 3: 1,12; 1,09; 1,15. Hitung simpangan baku gabungan.

**Perkiraan.** Bayangkan kita membandingkan dua hasil dari pupuk yang berbeda. Selisihnya dapat mencerminkan perbedaan kadar kalium dalam kedua pupuk, padahal yang kita cari adalah seberapa jauh hasil berubah ketika pupuk yang sama diukur berulang kali. Karena itu, kita menilai sebaran hasil di sekitar rerata masing-masing pupuk dahulu. Simpangan baku gabungannya harus berada di antara simpangan baku terkecil dan terbesar.

**Penyelesaian.** Untuk pupuk pertama, rerata kadar K adalah 2,310 %. Ketiga simpangan dari rerata itu, dalam poin persentase, adalah 0, −0,04, dan +0,04. Jumlah kuadratnya 0² + (−0,04)² + 0,04² = 0,0032. Dengan cara yang sama, kita memperoleh hasil untuk ketiga pupuk.

| Pupuk | Banyak hasil | Rerata K (%) | Jumlah kuadrat simpangan (poin persentase)² | Derajat kebebasan |
|---|---|---|---|---|
| 1 | 3 | 2,310 | 0,0032 | 2 |
| 2 | 4 | 4,860 | 0,0034 | 3 |
| 3 | 3 | 1,120 | 0,0018 | 2 |

Jumlah kuadrat simpangan seluruh kelompok 0,0084. Dari sepuluh pengamatan kita telah menghitung tiga rerata, sehingga tersedia tujuh derajat kebebasan. Gunakan kedua jumlah ini pada persamaan (2.14).
$$s_\text{gab} = \sqrt{\frac{0{,}0084}{7}} = 0{,}035\ \%\,\text{K}$$

**Memahami hasil.** Simpangan baku gabungan sekitar 0,035 poin persentase menggambarkan variasi pengulangan pada pupuk yang sama. Angka ini jauh lebih kecil daripada perbedaan kadar antarpupuk. Jika sebaran pengukuran ternyata meningkat tajam pada kadar yang lebih tinggi, periksa kembali asumsi kesamaan variansi sebelum memakai satu simpangan baku untuk seluruh rentang.
:::

### Rerata lebih pasti daripada satu hasil

Bayangkan kita mengambil empat hasil titrasi, menghitung reratanya, lalu mengulang seluruh rangkaian dengan empat titrasi baru. Dari banyak rangkaian seperti ini kita akan memperoleh sebaran *rerata*. Gambar 2.7 memperlihatkan bahwa sebaran tersebut lebih sempit daripada sebaran hasil individual.

Untuk *N* pengamatan independen dengan variansi sama, variansi jumlahnya adalah $N\sigma^2$. Rerata diperoleh dengan membagi jumlah tersebut dengan *N*. Karena variansi memuat kuadrat simpangan, pembaginya menjadi $N^2$. Jadi, variansi rerata adalah $\sigma^2/N$. Setelah diambil akarnya, kita memperoleh

$$\sigma_{\bar{x}} = \frac{\sigma}{\sqrt{N}} \qquad s_{\bar{x}} = \frac{s}{\sqrt{N}} \qquad \text{(2.15)}$$

Simpangan baku rerata disebut **galat baku rerata**. Pada Contoh 2.13, simpangan baku satu titrasi sekitar 0,464 mg/100 mL. Galat baku rerata enam titrasi diperkirakan sebesar 0,464/√6 ≈ 0,189 mg/100 mL. Keduanya mempunyai satuan yang sama, tetapi menjelaskan variasi pada dua jenis hasil yang berbeda.

Empat ulangan memberi galat baku separuh simpangan baku satu hasil. Agar galat baku turun menjadi separuhnya lagi, kita memerlukan enam belas ulangan independen. Jika semua titrasi memakai larutan baku yang konsentrasinya keliru, kesalahan bersama itu tetap memengaruhi setiap rerata.

![Gambar 2.7 Sebaran hasil tunggal dibandingkan dengan sebaran rerata 4 hasil dan rerata 16 hasil (σ = 0,40). Rerata *N* hasil tersebar dengan lebar σ/√*N*: empat kali lebih banyak ulangan membuat sebaran dua kali lebih sempit.](fig/rerata.png)

::: {.kuis}
**Kuis cepat 2.7**

Hasil penentuan klorida (%): 20,15; 20,18; 20,22; 20,19. Hitung rerata, *s*, RSD, dan $s_{\bar{x}}$. Berapa ulangan diperlukan supaya $s_{\bar{x}}$ menjadi separuhnya?
:::

## 2.8 Selang kepercayaan dan t Student

Dari enam titrasi jus kita memperoleh rerata 48,15 mg/100 mL dan galat baku sekitar 0,189 mg/100 mL. Sekarang kita ingin melaporkan rentang taksiran untuk rerata populasi $\mu$. Lebarnya bergantung pada besar galat baku dan tingkat kepercayaan yang kita pilih. Untuk memahami hubungan itu, kita akan membedakan dua keadaan berdasarkan asal informasi tentang presisi metode.

### Bila σ diketahui

Misalkan pengamatan independen berasal dari populasi normal dan simpangan baku populasi $\sigma$ sudah diketahui. Rerata pengulangan mempunyai simpangan baku $\sigma/\sqrt{N}$. Dalam jangka panjang, sekitar 95 % rerata seperti ini berada dalam jarak 1,96 galat baku dari $\mu$. Kita dapat menggunakan jarak yang sama di kedua sisi rerata teramati untuk membentuk **selang kepercayaan dua sisi**. Tanda ± di bawah menyatakan dua batas, yaitu rerata dikurangi dan ditambah jarak tersebut.

$$\bar{x}\ \pm\ z\,\frac{\sigma}{\sqrt{N}}\qquad\text{(2.16)}$$

Untuk selang dua sisi 90 %, 95 %, dan 99 %, nilai kritis *z* berturut-turut sekitar 1,645, 1,960, dan 2,576. Angka ini tidak bersatuan, sehingga setengah lebar selang mempunyai satuan yang sama dengan rerata.

### Bila σ tidak diketahui: t Student

Jika hanya enam titrasi tadi yang tersedia, kita harus menaksir $\sigma$ dengan *s*. Enam hasil dari rangkaian lain dapat memberi nilai *s* yang cukup berbeda. Untuk memperhitungkan ketidakpastian tambahan ini, kita gunakan nilai kritis dari **sebaran t Student**. Pada pengamatan independen dari populasi normal, cara ini memberi selang kepercayaan untuk rerata dengan derajat kebebasan *N* − 1.

$$\bar{x}\ \pm\ t\,\frac{s}{\sqrt{N}}\qquad\text{(2.17)}$$

Perhatikan kolom 95 % pada Tabel 2.1. Dengan hanya dua hasil, kita memiliki satu derajat kebebasan (ν = 1). Nilai kritis *t* untuk selang dua sisi 95 % mencapai 12,7. Artinya, untuk membentuk selang kita perlu menjangkau 12,7 galat baku ke setiap sisi rerata.

Ikuti kolom itu ke bawah. Ketika derajat kebebasan ν = *N* − 1 bertambah, taksiran *s* umumnya makin stabil dan nilai kritis *t* mendekati *z*. Baris ν = ∞ menunjukkan nilai batasnya, yaitu *t* = *z* = 1,96 untuk 95 %. Kolom lain menunjukkan bagaimana nilai kritis berubah jika kita memilih tingkat kepercayaan yang berbeda (lihat juga Lampiran F).

Tabel 2.1 Nilai *t* Student untuk selang kepercayaan dua sisi (ν = *N* − 1). Tabel lebih lengkap di Lampiran F.

| ν | 90 % | 95 % | 99 % |
|---|---|---|---|
| 1 | 6,314 | 12,706 | 63,657 |
| 2 | 2,920 | 4,303 | 9,925 |
| 3 | 2,353 | 3,182 | 5,841 |
| 4 | 2,132 | 2,776 | 4,604 |
| 5 | 2,015 | 2,571 | 4,032 |
| 6 | 1,943 | 2,447 | 3,707 |
| 7 | 1,895 | 2,365 | 3,499 |
| 8 | 1,860 | 2,306 | 3,355 |
| 9 | 1,833 | 2,262 | 3,250 |
| 10 | 1,812 | 2,228 | 3,169 |
| 20 | 1,725 | 2,086 | 2,845 |
| ∞ | 1,645 | 1,960 | 2,576 |

![Gambar 2.8 Sebaran *t* untuk ν = 2 dan ν = 5 dibandingkan dengan sebaran normal (ν = ∞). Sebaran *t* lebih pendek dan berekor lebih tebal, sehingga batas yang memuat 95 % luasnya (garis tegak) lebih jauh dari pusat: 4,30 untuk ν = 2, 2,57 untuk ν = 5, dan 1,96 untuk sebaran normal.](fig/sebaran-t.png)

::: {.contoh}
**Contoh 2.15 · Selang kepercayaan vitamin C**

Dari data Contoh 2.13 ($\bar{x}$ = 48,15; *s* = 0,464; *N* = 6), hitung selang kepercayaan 90 %, 95 %, dan 99 % untuk μ.

**Perkiraan.** Kita menggunakan data yang sama untuk ketiga selang, sehingga pusatnya tetap di 48,15. Bayangkan kita mengulangi seluruh percobaan berkali-kali dan membuat selang baru dari setiap rangkaian hasil. Agar lebih banyak selang mencakup rerata populasi, kita perlu menjangkau lebih jauh di kedua sisi rerata sampel. Jadi, selang kepercayaan 99 % akan paling lebar.

**Penyelesaian.** Enam pengamatan memberi $\nu=6-1=5$. Pada baris 5 Tabel 2.1, pilih kolom 90 %, 95 %, dan 99 %. Nilai kritis *t* yang sesuai adalah 2,015, 2,571, dan 4,032. Galat bakunya sama untuk ketiga perhitungan, yaitu 0,464/√6 ≈ 0,189 mg/100 mL. Kalikan nilai ini dengan tiap nilai kritis untuk memperoleh setengah lebar selang. Semua kadar dalam tabel berikut dinyatakan dalam mg/100 mL.

| Tingkat kepercayaan | $t\,s/\sqrt{N}$ | Selang kepercayaan |
|---|---|---|
| 90 % | 2,015 × 0,189 = 0,38 | 48,15 ± 0,38 |
| 95 % | 2,571 × 0,189 = 0,49 | 48,15 ± 0,49 |
| 99 % | 4,032 × 0,189 = 0,76 | 48,15 ± 0,76 |

**Memahami hasil.** Untuk tingkat kepercayaan 95 %, batas bawahnya 48,15 − 0,49 = 47,66 mg/100 mL dan batas atasnya 48,64 mg/100 mL. Pada tingkat 99 %, kita perlu menjangkau lebih jauh di kedua sisi rerata agar prosedur ini mencakup rerata populasi lebih sering. Data dan rerata sampel tetap sama.

Kita sekarang juga dapat memeriksa angka pembuka di subbab 2.1. Enam titrasi asam memberi rerata 24,8717 mL dan *s* ≈ 0,0462 mL. Dengan *t* = 2,571, setengah lebar selang 95 % adalah 2,571 × 0,0462/√6 ≈ 0,0485 mL. Setelah pembulatan, kita memperoleh kembali (24,87 ± 0,05) mL.
:::

### Apa arti "95 %" sebenarnya?

Bayangkan lima puluh kelompok mahasiswa mengambil sampel statistik secara independen dari populasi yang sama. Setiap kelompok menghitung satu selang kepercayaan 95 %. Pusat dan lebar selang dapat berubah dari kelompok ke kelompok, sedangkan rerata populasi $\mu$ tetap sama. Pada Gambar 2.9, ikuti garis yang menunjukkan $\mu$ dan perhatikan selang mana saja yang memotongnya.

Jika percobaan ini diulang sangat banyak kali dengan asumsi model terpenuhi, sekitar 95 % selang yang dihasilkan akan memuat $\mu$. Angka 95 % menyatakan frekuensi keberhasilan **cara membentuk selang** dalam pengulangan itu. Untuk satu selang yang sudah dihitung, kita belum tahu apakah selang itu termasuk yang memuat $\mu$. Selain itu, jika metode memiliki bias, selang untuk rerata metode belum tentu mencakup kadar sebenarnya.

![Gambar 2.9 Lima puluh selang kepercayaan 95 % dari simulasi (setiap selang dari 6 hasil, μ = 48,15, σ = 0,40). Selang yang tidak memuat μ (garis tegak) ditandai jingga. Lebar selang berbeda-beda karena *s* setiap percobaan berbeda.](fig/selang.png)

::: {.ilmuwan}
**Jejak ilmuwan · William S. Gosset, "Student", 1908**

Di awal abad ke-20, pabrik bir Guinness di Dublin mempekerjakan lulusan kimia dan matematika untuk mengendalikan mutu bahan bakunya, yaitu barli, hop, dan ragi. Salah satunya adalah William Sealy Gosset. Persoalan yang ia hadapi sangat praktis. Setiap percobaan di ladang atau di tempat pembuatan bir mahal dan lambat, sehingga ia sering hanya mempunyai empat atau lima hasil. Padahal, statistika pada masa itu dibangun untuk data yang banyak. Simpangan baku dari beberapa data saja diperlakukan seolah-olah sama dengan simpangan baku populasi. Gosset menyadari bahwa untuk sampel kecil cara ini terlalu optimistis. Selang yang dihitung terlalu sempit, sehingga orang terlalu sering menyimpulkan bahwa dua hasil berbeda nyata.

Ia lalu mencari sebaran yang tepat untuk perbandingan $(\bar{x} - \mu)/(s/\sqrt{N})$ bila *s* dihitung dari data yang sama, dan mengujinya dengan percobaan acak yang ia kerjakan dengan tangan. Hasilnya terbit pada 1908 di jurnal *Biometrika* dengan judul "The probable error of a mean". Guinness tidak mengizinkan karyawannya menerbitkan hasil kerja perusahaan atas nama mereka, sehingga Gosset memakai nama samaran "Student". Ronald Fisher kemudian mengembangkan dan menyebarluaskan karya itu. Sampai sekarang kita mengenalnya sebagai sebaran *t* Student.

*Pelajaran untuk kita.* Bayangkan kita hanya mempunyai lima hasil seperti yang sering dihadapi Gosset. Kelima angka itu kita pakai sekaligus untuk menaksir rerata dan sebarannya. Karena taksiran sebaran dari lima hasil masih mudah berubah, nilai kritis yang kita pakai harus lebih besar daripada nilai untuk data yang banyak.
:::

### Merencanakan jumlah ulangan

Misalkan pelanggan menetapkan jarak maksimum *E* antara rerata dan masing-masing batas selang. Jika $\sigma$ diketahui, kita memerlukan $z\sigma/\sqrt{N}\leq E$. Kalikan kedua ruas dengan $\sqrt{N}$ lalu bagi dengan *E*. Kita memperoleh $\sqrt{N}\geq z\sigma/E$. Kuadratkan kedua ruas untuk mendapatkan syarat jumlah ulangan.

$$N\geq\left(\frac{z\,\sigma}{E}\right)^2\qquad\text{(2.18)}$$

Jika kita hanya memiliki taksiran *s* dari percobaan pendahuluan, gunakan nilai itu sebagai perkiraan awal simpangan baku. Mulailah dengan dua ulangan, cari nilai kritis *t* yang sesuai, lalu hitung setengah lebar selang dengan persamaan (2.17). Jika selang masih terlalu lebar, tambah satu ulangan dan perbarui nilai *t*. Ulangi sampai kita menemukan jumlah ulangan terkecil yang memenuhi sasaran. Rencana ini tetap berupa taksiran karena nilai *s* dari percobaan berikutnya dapat berubah.

::: {.contoh}
**Contoh 2.16 · Berapa ulangan yang diperlukan?**

Metode vitamin C laboratorium mempunyai σ = 0,40 mg/100 mL (dari ratusan data kendali mutu). Pelanggan meminta hasil dengan selang kepercayaan 95 % tidak lebih lebar daripada ±0,30 mg/100 mL. Berapa ulangan harus dikerjakan?

**Perkiraan.** Pada tingkat kepercayaan yang sama, lebar selang berbanding terbalik dengan akar jumlah ulangan. Jika kita ingin memperkecil lebarnya menjadi separuh, akar jumlah ulangan harus menjadi dua kali semula. Itu berarti kita perlu melakukan empat kali lebih banyak pengukuran.

**Penyelesaian.** Pelanggan mengizinkan setengah lebar selang 0,30 mg/100 mL. Karena $\sigma$ juga dinyatakan dalam mg/100 mL, perbandingannya dengan *E* tidak bersatuan. Gunakan *z* = 1,96 untuk selang dua sisi 95 %.
$$N\geq\left(\frac{1{,}96\times0{,}40}{0{,}30}\right)^2\approx6{,}83.$$
Ambil bilangan bulat terkecil yang memenuhi syarat, yaitu **7 ulangan**. Dengan tujuh ulangan, setengah lebar selang sekitar 0,296 mg/100 mL. Dengan enam ulangan, nilainya sekitar 0,320 mg/100 mL dan melampaui batas yang diminta.

**Memahami hasil.** Jika sasaran dipersempit menjadi ±0,15 mg/100 mL, nilai sebelum pembulatan menjadi empat kali semula, sekitar 27,32. Kita perlu sedikitnya 28 ulangan. Untuk menilai apakah rencana ini layak, bandingkan waktu dan biaya tambahan dengan kemungkinan menggunakan metode yang memiliki simpangan baku lebih kecil.
:::

::: {.otak}
**Otak-atik: σ diketahui atau tidak?**

Kembali ke data Contoh 2.13, tetapi kali ini anggap hanya ada tiga hasil pertama, yaitu 48,2; 47,6; dan 48,9. Reratanya 48,23 dan *s* = 0,65. Dengan nilai *t* untuk ν = 2, selang 95 % menjadi $48{,}23 \pm 4{,}303 \times 0{,}65/\sqrt{3} = 48{,}23 \pm 1{,}62$. Bila laboratorium sudah mengetahui σ = 0,40 dari pengalaman panjang, selangnya $48{,}23 \pm 1{,}96 \times 0{,}40/\sqrt{3} = 48{,}23 \pm 0{,}45$, hampir empat kali lebih sempit dengan data yang sama.

Ada dua hal yang mempersempit selang kedua. Nilai kritisnya lebih kecil, dan simpangan baku jangka panjang kebetulan lebih kecil daripada *s* dari tiga titrasi ini. Sebelum memakai data jangka panjang, periksa apakah kondisi pengukuran masih sebanding dan presisi metode tetap stabil (kartu kendali, subbab 3.12).
:::

::: {.inti}
**Inti**

Gunakan *s* untuk menggambarkan sebaran satu hasil dan $s/\sqrt{N}$ untuk memperkirakan galat baku rerata pengamatan independen. Jika simpangan baku populasi ditaksir dari rangkaian itu sendiri, kalikan galat baku dengan nilai kritis *t* yang sesuai untuk memperoleh setengah lebar selang kepercayaan. Sebutkan tingkat kepercayaan dan jumlah ulangan setiap kali melaporkannya.
:::

::: {.kuis}
**Kuis cepat 2.8**

Empat penentuan klorida memberi $\bar{x}$ = 20,185 % dan *s* = 0,029 %. Hitung selang kepercayaan 95 %. Mengapa selangnya lebih lebar daripada $\bar{x} \pm 2s/\sqrt{N}$?
:::
