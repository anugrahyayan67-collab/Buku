## 5.5 Kalor dan kapasitas kalor

Sampai di sini kita sudah bisa menghitung energi yang diterima baki tanpa sekali pun mencelupkan termometer ke dalam bak air. Sekarang kita ingin mengikuti energi yang meninggalkan air menuju gas. Bayangkan kita mematikan pengatur suhu bak selama percobaan dan hanya mencatat perubahan suhu air. Agar catatan itu berguna, kita harus tahu berapa joule yang dilepas bak setiap kali suhunya turun satu kelvin.

Kita bisa menyelidikinya lebih dulu dengan memberi bak sejumlah energi yang diketahui. Misalkan dalam uji pemanasan sederhana, 420 J menaikkan suhu 100 g air hampir 1 K. Jika kita bagi energi yang sama ke dalam 200 g air, kenaikannya mendekati setengah kelvin. Bak yang lebih besar dapat kehilangan energi sebanyak bak kecil dengan penurunan suhu yang lebih sulit kita lihat. Jadi, kecilnya perubahan suhu belum menjamin sedikitnya energi yang berpindah.

### Membaca kapasitas kalor dari kemiringan grafik

Pada Gambar 5.7, sumbu mendatar menyatakan kenaikan suhu dan sumbu tegak menyatakan kalor yang diterima sampel. Ikuti garis tegak dari tanda 1 K ke kedua garis. Selisih tinggi kedua titik itu menunjukkan berapa banyak tambahan energi yang diperlukan ketika massa air dilipatduakan.

![Gambar 5.7 Hitungan untuk air dengan kalor jenis tetap 4,184 J g⁻¹ K⁻¹. Baca ke atas untuk kenaikan suhu yang sama, lalu mendatar untuk kalor yang sama.](fig/kapasitas.png)

Kemiringan grafik ini menunjukkan banyaknya kalor yang perlu diberikan per kelvin pada kondisi pemanasan yang kita tetapkan. Besaran itu disebut **kapasitas kalor**, $C$. Jika kemiringannya hampir tetap dalam selang suhu yang dipakai, kita dapat menghitung kalor dari

$$
q=C\Delta T=mc_s\Delta T=nC_\mathrm m\Delta T. \qquad \text{(5.7)}
$$

$C$ dalam J K⁻¹ berlaku untuk seluruh benda. Membaginya dengan massa memberi kalor jenis $c_s$ dalam J g⁻¹ K⁻¹ bila massa dinyatakan dalam gram. Membaginya dengan jumlah mol memberi kapasitas kalor molar $C_\mathrm m$ dalam J mol⁻¹ K⁻¹. Pilih salah satu bentuk sesuai data. Mengalikan lagi kapasitas kalor seluruh bak dengan massa air akan menghitung pengaruh banyaknya air dua kali.

Kenaikan dari 25 °C ke 26 °C sama besar dengan kenaikan dari 298,15 K ke 299,15 K. Kita boleh langsung membaca selisih pada skala Celsius sebagai banyaknya kelvin yang berubah. Untuk perbandingan suhu, seperti $T_2/T_1$ dalam persamaan gas, kita tetap perlu mengukur dari nol mutlak.

::: {.contoh}
**Contoh 5.11 · Menentukan waktu pemanasan dari daya ketel**

Kita ingin memanaskan 250 g air dari 25 °C hingga tepat mencapai 100 °C dengan ketel 800 W. Ambil kalor jenis air rata-rata 4,184 J g⁻¹ K⁻¹ sebagai pendekatan dan anggap belum ada penguapan berarti. Berapa waktu paling singkat bila ketel menjadi satu-satunya sumber energi?

**Perkiraan.** Seluruh air memerlukan sedikit lebih dari 1 kJ untuk naik 1 K. Untuk naik 75 K kita memerlukan sekitar 75 kJ. Ketel memasok kurang dari 1 kJ setiap detik, jadi kita memperkirakan waktu mendekati seratus detik.

**Penyelesaian.** Dengan air sebagai sistem, energi yang masuk dari permukaan pemanas adalah kalor. Kita hitung kebutuhan air dahulu, kemudian bagi dengan energi listrik yang tersedia tiap detik. Dalam batas terbaik ini semuanya sampai ke air.

$$
q=(250\ \mathrm g)(4{,}184\ \mathrm{J\,g^{-1}K^{-1}})(75\ \mathrm K)=78\,450\ \mathrm J.
$$

Karena 1 W berarti 1 J s⁻¹, waktu pemanasannya $78\,450\ \mathrm J/(800\ \mathrm{J\,s^{-1}})=98{,}1$ s.

**Memahami hasil.** Andaikan pengukuran menghasilkan 120 s. Dalam waktu itu ketel menerima 96 000 J. Kebutuhan air hanya sekitar 81,7% dari energi tersebut. Selisih 17,6 kJ dapat mencakup pemanasan badan ketel maupun energi yang sampai ke udara. Satu pengukuran waktu belum memisahkan keduanya.
:::

Jika pemanasan kita teruskan saat air mendidih pada tekanan tetap, termometer dapat bertahan pada suhu yang hampir sama sementara jumlah uap terus bertambah. Pada tahap itu mengalikan 0 K dengan kalor jenis air akan mengabaikan perubahan yang paling mudah dilihat, yakni berubahnya cairan menjadi uap. Persamaan (5.7) kita gunakan pada bagian pemanasan yang tidak disertai perubahan fase, reaksi, atau masukan kerja lain yang belum diperhitungkan.

### Ketika kemiringan grafik berubah

Bayangkan garis pada Gambar 5.7 makin curam ke kanan. Untuk menaikkan suhu satu kelvin terakhir kita memerlukan lebih banyak energi daripada untuk kelvin pertama. Kita dapat menjumlahkan kebutuhan kalor pada selang-selang pendek seperti ketika menghitung kerja. Bedanya, yang sekarang kita kalikan adalah kapasitas kalor pada tiap selang dengan lebar selang suhu. Pada grafik $C$ terhadap $T$, jumlah itu menjadi luas.

$$
q=\int_{T_1}^{T_2} C(T)\,dT. \qquad \text{(5.8)}
$$

Pada grafik $q$ terhadap $\Delta T$ tadi kita membaca **kemiringan** untuk memperoleh $C$. Pada grafik $C$ terhadap $T$ kita membaca **luas** untuk memperoleh $q$. Satuan sumbu dapat membantu kita memilih operasi sebelum satu angka pun dihitung.

::: {.contoh}
**Contoh 5.12 · Memeriksa pendekatan kapasitas kalor tetap**

Untuk sebuah sampel padat pada tekanan tetap, data latihan menyatakan $C$ naik lurus dari 20,0 J K⁻¹ pada 300 K ke 24,0 J K⁻¹ pada 400 K. Berapa galat jika kita memakai nilai awal untuk seluruh pemanasan?

**Perkiraan.** Karena nilai awal paling kecil, kalor yang kita ramalkan akan terlalu rendah. Selisih rata-rata dengan nilai awal sekitar 2 J K⁻¹ selama 100 K, sehingga kekurangannya sekitar 200 J.

**Penyelesaian.** Garis lurus memberi luas trapesium. Tinggi rata-ratanya $(20{,}0+24{,}0)/2=22{,}0$ J K⁻¹, sehingga kalornya 2 200 J. Nilai awal saja memberi 2 000 J. Kita pakai integral model sebagai acuan dan memperoleh galat relatif $(2\,000-2\,200)/2\,200=-0{,}0909$, atau −9,09%.

**Memahami hasil.** Pada rentang 300–310 K, model yang sama hanya mencapai 20,4 J K⁻¹. Kini nilai awal memberi 200 J dibandingkan dengan 202 J, atau sekitar −0,99%. Pendekatan yang gagal untuk toleransi 1% pada rentang pertama dapat diterima pada rentang kedua.
:::

### Mengukur kapasitas kalor seluruh alat

Di dalam kalorimeter, sebagian energi yang ingin kita ukur dapat menghangatkan dinding, tutup, dan sensor. Kita dapat menimbang setiap bagian lalu mencari kalor jenisnya masing-masing. Ada cara lain yang sering lebih mudah. Kita biarkan semua bagian yang kelak ikut menghangat terpasang, lalu ukur tanggapan alat sebagai satu kesatuan.

Jika arus $I$ mengalir pada beda potensial $\mathcal E$ yang tetap, setiap detik ada $I$ coulomb muatan yang melewati beda potensial sebesar $\mathcal E$ joule per coulomb. Selama $t$ detik, energi listrik yang tiba di hambatan adalah

$$
w_\mathrm{listrik}=\mathcal E I t. \qquad \text{(5.9)}
$$

Untuk memakai energi ini sebagai ukuran tanggapan alat, kita perlu memastikan berapa bagian yang tertahan di dalamnya. Ikuti batas putus-putus Gambar 5.8. Saat kalibrasi, baterai berada di luar batas dan hambatan di dalam. Saat mengamati reaksi, kita ingin mengetahui energi yang menyeberang dari campuran ke bagian alat yang menjadi penerima.

![Gambar 5.8 Sketsa kalibrasi listrik dan pengukuran reaksi. Garis putus-putus mengelilingi bagian yang tanggapan suhunya dipakai. Pertukaran energi dengan ruangan diabaikan.](fig/batas.png)

::: {.contoh}
**Contoh 5.13 · Dari arus listrik ke kalor reaksi**

Arus 2,00 A pada 12,0 V selama 300 s menaikkan suhu perangkat penerima 2,85 K. Pada percobaan terpisah, reaksi dalam kapsul kaku memanaskan perangkat yang sama sebesar 1,62 K. Kapasitas kalor efektif bagian penerima tetap sama dan tak ada energi yang hilang ke ruangan. Berapa kalor yang dilepas campuran reaksi?

**Perkiraan.** Pemanas memasok 24 J per detik selama 300 s, kira-kira 7 kJ. Kenaikan suhu oleh reaksi sedikit lebih dari separuh kenaikan saat kalibrasi. Jadi, campuran melepaskan sekitar 4 kJ.

**Penyelesaian.** Pada kalibrasi kita membagi energi yang tertahan dengan kenaikan suhu untuk memperoleh berapa joule yang diperlukan setiap kelvin.

$$
C_\mathrm{alat}=\frac{(12{,}0\ \mathrm V)(2{,}00\ \mathrm A)(300\ \mathrm s)}{2{,}85\ \mathrm K}
=2\,526{,}3\ \mathrm{J\,K^{-1}}.
$$

Pada pengukuran kedua, alat menerima $(2\,526{,}3\ \mathrm{J\,K^{-1}})(1{,}62\ \mathrm K)=4{,}09$ kJ. Karena energi ini melintasi dinding kapsul dari campuran ke alat, $q_\mathrm{campuran}=-4{,}09$ kJ.

**Memahami hasil.** Termometer mencatat kenaikan pada penerima. Kalau kita menulis +4,09 kJ untuk campuran juga, kedua pihak sama-sama memperoleh energi. Dalam percobaan kedua baterai sudah dilepas, sehingga tidak ada sumber untuk kenaikan ganda itu.
:::

::: {.awas}
**Suhu dapat berubah pada dinding adiabatik.** Dinding yang memungkinkan pertukaran kalor disebut diatermik. Dinding adiabatik menghalangi pertukaran itu. Poros pengaduk atau kawat masih dapat membawa energi melewati batas adiabatik sebagai kerja. Jadi, pada pengukuran yang melibatkan alat seperti itu, kenaikan suhu saja belum menentukan banyaknya kalor masuk.
:::

Masih ada satu pilihan yang belum kita buat untuk gas. Selama pemanasan, kita dapat mengunci piston agar volume tetap, atau membiarkannya terangkat di bawah beban tetap agar tekanan tetap pada pemanasan perlahan. Hasil pengukuran pertama memberi kapasitas kalor pada volume tetap, $C_V$, dan yang kedua pada tekanan tetap, $C_p$. Untuk melihat mengapa hasilnya berbeda kita perlu mencatat kerja dan kalor bersama-sama.

::: {.kuis}
**Kuis cepat 5.5** Dua gelas identik masing-masing berisi 100 g air dan 100 g etanol. Kalor jenisnya 4,184 dan 2,44 J g⁻¹ K⁻¹. Keduanya menerima energi yang sama. Hitung rasio kenaikan suhu etanol terhadap air jika kapasitas kalor gelas diabaikan, lalu jika setiap gelas ikut menghangat dengan kapasitas kalor 50 J K⁻¹.
:::
