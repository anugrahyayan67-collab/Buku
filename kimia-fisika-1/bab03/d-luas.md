## 3.4 Membaca luas di bawah kurva kelajuan

Kita telah memperoleh angka 515 m s⁻¹ untuk nitrogen. Jika sebuah kamera khayal dapat memotret semua molekul nitrogen selama dua saat yang sangat berdekatan, kita dapat menaksir kelajuan setiap molekul dari perubahan posisinya. Di mana kita akan menemukan angka 515 pada hasil rekaman itu? Ada kemungkinan tak satu pun molekul dalam cuplikan kecil kita memiliki kelajuan tepat sebesar itu.

Untuk melihat informasi yang hilang ketika ribuan kelajuan diringkas menjadi satu angka, mulailah dengan seratus partikel simulasi. Dalam latihan ini kita sengaja memilih batas kelas yang lebarnya berbeda. Sebuah partikel pada tepat 200 m s⁻¹ masuk kelas kedua. Batas bawah setiap kelas disertakan, sedangkan batas atasnya masuk kelas berikutnya. Seluruh seratus kelajuan berada di bawah 800 m s⁻¹.

| Kelajuan (m s⁻¹) | Lebar (m s⁻¹) | Partikel | Fraksi |
|---|---:|---:|---:|
| 0 sampai kurang dari 200 | 200 | 20 | 0,20 |
| 200 sampai kurang dari 300 | 100 | 30 | 0,30 |
| 300 sampai kurang dari 600 | 300 | 40 | 0,40 |
| 600 sampai kurang dari 800 | 200 | 10 | 0,10 |

Jika kita ingin mengetahui kelas yang berisi partikel terbanyak, jawabannya kelas ketiga. Namun, kelas itu menampung rentang kelajuan tiga kali selebar kelas kedua. Bayangkan kita menyalin hasil ke kartu-kartu kecil dengan lebar yang sama, masing-masing 100 m s⁻¹. Di kelas kedua seluruh 30 partikel masuk satu kartu. Di kelas ketiga 40 partikel tersebar di tiga kartu, rata-rata sekitar 13,3 per kartu. Kita belum tahu isi setiap kartu di dalam kelas ketiga, tetapi sudah tahu bahwa kepadatan rata-ratanya lebih rendah.

### Menjadikan luas sebagai bagian dari keseluruhan

Gambarlah sebuah batang selebar 100 satuan untuk kelas kedua. Kita ingin luasnya sama dengan 0,30 agar pembaca dapat menjumlahkan luas batang untuk memperoleh fraksi. Karena luas persegi panjang adalah lebar kali tinggi, kita memilih tinggi $0{,}30/100=0{,}0030$ untuk batang itu. Langkah ini berlaku untuk kelas dengan lebar berapa pun.

Jika $N_i$ dari $N$ partikel masuk kelas selebar $\Delta v_i$, ketinggian batang yang kita perlukan adalah

$$
h_i=\frac{N_i/N}{\Delta v_i},\qquad
h_i\Delta v_i=\frac{N_i}{N}. \qquad \text{(3.9)}
$$

Fraksi tidak memiliki satuan, sedangkan lebar diukur dalam m s⁻¹. Tinggi karenanya mempunyai satuan kebalikan kelajuan, yaitu s m⁻¹. Kata **kerapatan** di sini memberi tahu kita bahwa fraksi dinyatakan per satuan kelajuan. Saat tinggi dikalikan kembali dengan lebar, satuannya hilang.

![Gambar 3.5 Data yang sama ditampilkan sebagai jumlah per kelas di kiri dan histogram kerapatan di kanan. Di panel kiri setiap kategori mendapat ruang gambar sama. Di panel kanan lebar batang mengikuti selang kelajuan. Bandingkan kelas kedua dan ketiga.](fig/kelas.png){width=100%}

::: {.contoh}
**Contoh 3.10 · Memeriksa tinggi batang yang paling lebar**

Berapa tinggi batang ketiga pada panel kanan? Periksa bahwa luas keempat batang benar-benar mewakili semua partikel.

**Perkiraan.** Dibandingkan dengan kelas kedua, kelas ketiga memuat sekitar sepertiga lebih banyak partikel dalam ruang tiga kali lebih lebar. Tingginya seharusnya kurang dari setengah tinggi kelas kedua.

**Penyelesaian.** Dengan (3.9), tinggi kelas ketiga adalah $0{,}40/300=0{,}001333\ldots$ s m⁻¹. Untuk kelas pertama, kedua dan keempat kita memperoleh 0,0010, 0,0030 dan 0,00050 s m⁻¹. Mengalikan setiap tinggi dengan lebar kelasnya menghasilkan luas total

$$
(0{,}0010)(200)+(0{,}0030)(100)+\frac{0{,}40}{300}(300)
+(0{,}00050)(200)=1.
$$

**Memahami hasil.** Kelas ketiga mempunyai luas terbesar dan kelas kedua mempunyai batang tertinggi. Kedua jawaban itu sesuai karena pertanyaan pertama menyangkut jumlah anggota dan pertanyaan kedua menyangkut fraksi rata-rata per satuan kelajuan.
:::

::: {.otak}
**Otak-atik · Angka kerapatan yang lebih besar daripada satu**

Ganti satuan kelajuan pada kelas kedua dengan km s⁻¹. Selang 200 sampai 300 m s⁻¹ menjadi 0,200 sampai 0,300 km s⁻¹. Jika angka di sumbu mendatar mengecil seribu kali, bagaimana tinggi batangnya harus berubah agar tiga puluh partikel tadi tetap terhitung?

Lebarnya kini 0,100 km s⁻¹, sehingga tingginya $0{,}30/0{,}100=3{,}00$ s km⁻¹. Angka tiga ini masuk akal. Setelah dikalikan lebar 0,100 km s⁻¹, luasnya kembali 0,30. Yang dibatasi oleh satu adalah peluang dalam suatu selang. Tinggi suatu kerapatan bergantung pada satuan di sumbu mendatar.
:::

::: {.contoh}
**Contoh 3.11 · Ketika batas pertanyaan memotong sebuah batang**

Seorang pembaca ingin mengetahui berapa partikel yang mempunyai kelajuan 200 sampai kurang dari 450 m s⁻¹. Seberapa jauh kita dapat menjawabnya hanya dari tabel?

**Perkiraan.** Kita pasti memperoleh 30 partikel dari kelas kedua. Dari kelas ketiga kita mengambil separuh lebar batang. Jika partikel di dalam kelas itu tersebar merata, ada sekitar 20 tambahan.

**Penyelesaian.** Untuk histogram yang tingginya dibuat tetap dalam setiap kelas, luas yang dipilih adalah $0{,}30+(150/300)(0{,}40)=0{,}50$. Hasilnya setara dengan taksiran 50 partikel. Sekarang bayangkan semua 40 anggota kelas ketiga sebenarnya berada di atas 450 m s⁻¹. Tabel tetap sama, tetapi hitungan sebenarnya hanya 30. Jika semuanya berada di bawah 450 m s⁻¹, hitungannya menjadi 70.

**Memahami hasil.** Berdasarkan tabel saja, jawaban tepatnya berada di antara 30 dan 70, termasuk kedua batas. Taksiran 50 bergantung pada cara kita menyebarkan kembali isi kelas. Jika keputusan penting terletak di angka 450, simpan data asli atau letakkan salah satu batas kelas di sana.
:::

### Dari kumpulan batang ke fungsi kelajuan

Kita dapat mempersempit kelas jika tersedia banyak sekali pengamatan. Untuk sampel kecil, batang yang sangat sempit justru sering kosong, sementara batang tetangganya terisi satu atau dua partikel. Agar bentuk sebaran terlihat, banyaknya pengamatan perlu bertambah seiring dengan penyempitan kelas. Kurva halus yang akan kita gunakan selanjutnya adalah model untuk populasi gas dalam kesetimbangan.

Tinggi kurva pada kelajuan $v$ kita sebut $f(v)$. Untuk selang yang cukup sempit sehingga tinggi hampir tetap, luasnya mendekati $f(v)\Delta v$. Pada selang yang lebih lebar, kita dapat membaginya menjadi banyak persegi panjang sempit yang mengikuti perubahan tinggi. Penjumlahan luas dalam batas lebar yang makin kecil ditulis sebagai **integral**.

$$
\Pr(a\le v<b)=\int_a^b f(v)\,dv,\qquad
\int_0^\infty f(v)\,dv=1. \qquad \text{(3.10)}
$$

Tanda $\Pr$ menyatakan peluang jika kita memilih satu partikel secara acak. Batas bawah nol sesuai dengan kelajuan yang selalu tak negatif. Batas atas tak hingga memberi tempat bagi ekor kurva model klasik. Luas satu berarti bahwa setiap partikel yang kita pilih akan memiliki suatu kelajuan. Pada model kontinu, satu garis tegak di satu nilai tepat tidak memiliki lebar sehingga luasnya nol. Sebuah alat yang menampilkan 400 m s⁻¹ biasanya mewakili suatu selang kecil yang dibulatkan ke angka itu.

::: {.ilmuwan}
**Jejak ilmuwan · James Clerk Maxwell, 1860**

Bayangkan kita berusaha menjelaskan suhu dengan memberi setiap molekul satu kelajuan yang sama. Dua molekul yang bertumbukan miring dapat saling memindahkan energi, sehingga setelah tumbukan salah satunya dapat melaju lebih cepat dan yang lain lebih lambat. Bagaimana gas masih dapat memiliki sifat tetap jika kelajuan penyusunnya berubah terus?

Maxwell mengembangkan cara untuk menjawabnya dengan mencari sebaran kecepatan yang sesuai bagi kumpulan molekul. Pada suatu saat sebuah molekul meninggalkan kelas kelajuan tertentu, sementara molekul lain bisa masuk ke kelas itu. Dalam kesetimbangan, fraksi yang menempati sebuah selang tetap secara statistik walaupun identitas anggotanya berubah.

*Pelajaran untuk kita.* Jika dua rekaman memberikan histogram yang hampir sama, kita mempunyai bukti tentang kestabilan sebarannya. Untuk mengetahui apakah molekul tertentu berganti kelas, kita masih perlu mengikuti identitasnya pada kedua rekaman.
:::

### Bentuk sebaran Maxwell–Boltzmann

Pada Gambar 3.6, ikuti kurva dari kiri. Mula-mula tingginya naik, mencapai puncak, lalu turun perlahan di sebelah kanan. Untuk memahami bentuknya, bayangkan tiga angka yang diperlukan untuk menentukan kecepatan satu partikel, yaitu $v_x$, $v_y$ dan $v_z$. Ketiga angka itu menentukan sebuah titik dalam ruang yang sumbunya adalah komponen kecepatan. Jarak titik tersebut dari pusat adalah kelajuannya.

Semua titik yang jaraknya antara $v$ dan $v+\Delta v$ membentuk selubung bola tipis. Pada ketebalan yang sama, selubung berjari-jari besar mempunyai volume lebih besar karena luas permukaannya $4\pi v^2$. Ada lebih banyak kombinasi komponen dalam selubung itu. Pada saat yang sama, kombinasi yang sangat jauh dari pusat memerlukan energi besar dan masing-masing makin jarang ditemui dalam gas setimbang. Pengaruh pertama membuat kurva naik dekat nol. Pengaruh kedua akhirnya mendominasi sehingga terbentuk ekor yang turun.

Untuk gas klasik setimbang pada suhu mutlak $T$, tanpa gerak aliran dalam kerangka pengamat, kedua pengaruh itu dinyatakan oleh sebaran **Maxwell–Boltzmann**. Kita memakai massa molar $M$ dalam kg mol⁻¹ dan $R$ dalam J mol⁻¹ K⁻¹, sehingga $Mv^2/(2RT)$ tidak memiliki satuan.

$$
f(v)=4\pi\left(\frac{M}{2\pi RT}\right)^{3/2}v^2
\exp\left(-\frac{Mv^2}{2RT}\right),\quad v\ge0. \qquad \text{(3.11)}
$$

Fungsi $\exp(x)$ berarti $e^x$. Bagian eksponensial itu adalah faktor Boltzmann untuk energi translasi. Pada $v=0$ nilainya satu, tetapi faktor $v^2$ nol. Peluang di dalam bola kecil dekat pusat justru tumbuh kira-kira seperti volume bola, sebanding dengan pangkat tiga batas kelajuannya. Faktor di depan $v^2$ memastikan bahwa seluruh luas kurva sama dengan satu.

![Gambar 3.6 Sebaran hitungan N₂ dengan M sebesar 28,0 g mol⁻¹. Kedua arsiran mempunyai batas 400 dan 500 m s⁻¹. Angka pada sumbu tegak dinyatakan dalam kelipatan 10⁻³ s m⁻¹. Luas total masing-masing sebaran adalah satu.](fig/arsir.png){width=100%}

::: {.contoh}
**Contoh 3.12 · Dua suhu dan satu jendela kelajuan**

Pada suhu mana kita berharap menjumpai lebih banyak molekul N₂ dalam selang 400–500 m s⁻¹ jika masing-masing sampel berisi 10 000 molekul, pada 300 K atau 600 K?

**Perkiraan.** Arsiran di bawah kurva 300 K lebih tinggi hampir di sepanjang selang yang sama lebarnya. Di dekat 450 m s⁻¹, tinggi kurva itu kira-kira 0,002 s m⁻¹. Dikalikan lebar 100 m s⁻¹, luas kasarnya sekitar 0,20.

**Penyelesaian.** Kita hitung luas menggunakan (3.10) dan (3.11). Salah satu caranya adalah membagi selang menjadi potongan selebar 1 m s⁻¹, menghitung tinggi pada kedua ujung setiap potongan, lalu mengalikan tinggi rata-ratanya dengan lebar. Jumlah luas trapesium itu sekitar 0,19334 pada 300 K dan 0,12112 pada 600 K. Mengalikan dengan 10 000 menghasilkan harapan sekitar 1 933 dan 1 211 molekul.

**Memahami hasil.** Taksiran 0,20 pada suhu pertama sekitar 3,4% lebih tinggi daripada hasil penjumlahan terperinci. Saat suhu dinaikkan, molekul secara umum melaju lebih cepat, tetapi kelas 400–500 m s⁻¹ justru kehilangan anggota. Sebagian luas yang semula di tengah berpindah ke kelajuan yang lebih tinggi. Untuk sampel terbatas, jumlah yang teramati dapat berfluktuasi di sekitar nilai harapan.
:::

::: {.dalam}
**Lebih dalam · Dari tiga komponen ke satu kurva**

Kita dapat menurunkan (3.11) dengan mengambil sebagai titik awal bobot Boltzmann untuk gerak bebas dalam kesetimbangan termal. Penjelasan statistik tentang asal bobot itu dibahas di Bab 17. Karena energi sebanding dengan $v_x^2+v_y^2+v_z^2$, bobotnya terpisah menjadi hasil kali tiga fungsi sejenis. Tuliskan $a=M/(2RT)$. Untuk satu komponen, baik tanda positif maupun negatif diperbolehkan.

$$
g(v_x)=C e^{-av_x^2},\qquad
1=C\int_{-\infty}^{\infty}e^{-av_x^2}dv_x=C\sqrt{\frac{\pi}{a}}.
$$

Langkah terakhir memakai integral Gauss. Kita dapat memeriksanya dengan menguadratkan integral satu dimensi sehingga diperoleh integral dua dimensi atas seluruh bidang. Dalam koordinat polar, gelang berjari-jari $r$ memiliki luas $2\pi r\,dr$. Dengan mengganti $u=ar^2$, integral kuadrat tadi menjadi $(\pi/a)\int_0^\infty e^{-u}du=\pi/a$. Akar positifnya memberi hasil di atas.

Jadi $C=\sqrt{a/\pi}$. Mengalikan kerapatan untuk ketiga komponen memberi $(a/\pi)^{3/2}e^{-av^2}$. Pada satu selubung tipis semua titik mempunyai bobot yang hampir sama. Kalikan dengan volumenya, $4\pi v^2dv$, dan kita memperoleh $f(v)dv$. Luas di bawah kurva kelajuan adalah cara menjumlahkan peluang semua arah yang memiliki besar kecepatan dalam selang pilihan kita.
:::

::: {.kuis}
**Kuis cepat 3.4** Sebuah batang histogram kerapatan setinggi 0,0015 s m⁻¹ membentang dari 600 sampai 800 m s⁻¹. Berapa fraksi yang diwakilinya? Jika batang itu dipecah tepat di tengah tanpa mengubah tingginya, apa yang terjadi pada jumlah luasnya?
:::
