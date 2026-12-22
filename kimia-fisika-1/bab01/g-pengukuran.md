## 1.7 Angka penting, ketidakpastian, dan grafik

Bayangkan angka terakhir alat pertama sesekali berganti antara 2,00 bar dan 2,01 bar. Jika kamu hanya menulis 2 bar, pembaca tidak dapat melihat seberapa kecil perubahan yang masih terbaca. Menulis 2,0000 bar juga menimbulkan masalah karena dua tempat desimal tambahan itu tidak pernah ditampilkan alat.

Dalam 2,00 bar terdapat tiga **angka penting**. Kedua nol di belakang koma memberi informasi tentang tempat desimal terakhir yang dilaporkan. Dalam 0,02 bar, nol di depan angka 2 hanya menunjukkan letak koma. Perhatikan bedanya saat menghitung. Pada penjumlahan dan pengurangan, kita biasanya membulatkan sampai tempat desimal paling kasar setelah satuan disamakan. Pada perkalian dan pembagian, pedoman awalnya adalah mengikuti banyaknya angka penting paling sedikit dari data ukur. Faktor konversi yang tepat tidak membatasi ketelitian. Simpan angka tambahan selama perhitungan dan bulatkan hasil akhir sekali saja.

Pedoman itu belum memberi tahu kita seberapa dekat bacaan dengan nilai yang hendak diukur. Sebuah alat dapat menampilkan angka sampai 0,01 bar dan tetap menyimpang 0,05 bar jika titik nolnya bergeser. Selang terkecil yang dapat dibedakan alat disebut **resolusi**. Untuk menilai **ketidakpastian pengukuran**, kita juga perlu memperhatikan penyebaran bacaan berulang, hasil kalibrasi, dan kondisi pengukuran.

Pengulangan pada keadaan tetap membantu kita menilai sebaran acak. Jika titik nol bergeser, semua bacaan dapat bergeser searah. Merata-ratakan banyak bacaan tidak menghilangkan galat sistematik semacam itu. Periksa alat terhadap acuan yang diketahui sebelum menambah banyaknya pengulangan.

Dalam contoh berikut, tanda $\pm$ menyatakan batas simpangan yang kita andaikan untuk latihan. Jadi $(2{,}00\pm0{,}02)\ \mathrm{bar}$ mengizinkan nilai dari 1,98 bar sampai 2,02 bar. Jika sebuah laporan menyajikan ketidakpastian statistik, kita perlu membaca keterangan tentang arti selangnya sebelum menafsirkannya sebagai batas.

::: {.contoh}
**Contoh 1.8 · Seberapa dekat kedua hasil harus sesuai?**

Pada satu saat alat pertama membaca $(2{,}00\pm0{,}02)\ \mathrm{bar}$ dan barometer membaca $(1{,}00\pm0{,}01)\ \mathrm{bar}$. Alat kedua membaca $(3{,}02\pm0{,}01)\ \mathrm{bar}$. Apakah kita perlu menyimpulkan bahwa salah satu alat rusak?

**Perkiraan.** Selisih antara bacaan alat kedua dan hasil penjumlahan hanya 0,02 bar. Simpangan sebesar itu masih diizinkan pada alat pertama saja.

**Rencana.** Kita akan mencari apakah ada satu nilai tekanan yang diizinkan oleh kedua cara pengukuran. Karena soal memberi batas, kita periksa kombinasi yang menghasilkan jumlah terkecil dan terbesar.

**Penyelesaian.** Untuk mencari tekanan absolut terkecil yang diizinkan oleh pasangan alat pertama dan barometer, jumlahkan kedua batas bawah. Lakukan hal yang sama untuk batas atas.

$$
\begin{aligned}
p_\text{min}&=1{,}98\ \mathrm{bar}+0{,}99\ \mathrm{bar}=2{,}97\ \mathrm{bar},\\
p_\text{maks}&=2{,}02\ \mathrm{bar}+1{,}01\ \mathrm{bar}=3{,}03\ \mathrm{bar}.
\end{aligned}
$$

Hasilnya dapat ditulis $(3{,}00\pm0{,}03)\ \mathrm{bar}$. Alat kedua mengizinkan nilai dari 3,01 bar hingga 3,03 bar.

**Memahami hasil.** Tekanan 3,02 bar, misalnya, cocok dengan kedua selang. Selisih bacaan tadi belum cukup untuk menyatakan ada kerusakan. Kesesuaian ini pun tidak menjamin semua alat sudah terkalibrasi dengan benar.
:::

### Membaca perubahan dari grafik

Kini kita ingin mengetahui apakah bacaan alat pertama mengikuti perubahan tekanan udara seperti yang kita duga. Pertahankan keadaan gas dalam tabung dan ubah tekanan udara di sisi luar selaput. Tabel berikut berisi **hasil hitungan** dari persamaan (1.6) untuk $p=3{,}00\ \mathrm{bar}$. Angka-angka ini memberi kita prediksi untuk dibandingkan dengan pengukuran.

| Tekanan luar (bar) | Tekanan ukur (bar) | Tekanan absolut (bar) |
|---:|---:|---:|
| 0,98 | 2,02 | 3,00 |
| 1,00 | 2,00 | 3,00 |
| 1,02 | 1,98 | 3,00 |

::: {.otak}
**Otak-atik · Dua garis dari satu tabung**

Naikkan tekanan luar dari 1,00 bar menjadi 1,02 bar tanpa mengubah keadaan gas. Tutup dahulu baris terakhir tabel. Garis mana yang akan turun? Perkirakan seberapa jauh titiknya bergeser.

Pada kertas berpetak, tempatkan tekanan luar pada sumbu mendatar dan bacaan alat pada sumbu tegak, keduanya dalam bar. Gunakan rentang 0,97 hingga 1,03 bar pada sumbu mendatar dan 1,90 hingga 3,10 bar pada sumbu tegak. Untuk setiap tekanan luar, tandai bacaan alat pertama dengan lingkaran dan bacaan alat kedua dengan segitiga. Tarik garis lurus melalui tiap kelompok titik. Ikuti kedua garis dari kiri ke kanan.

Periksa titik terakhir. Tekanan ukur menjadi $3{,}00\ \mathrm{bar}-1{,}02\ \mathrm{bar}=1{,}98\ \mathrm{bar}$, turun 0,02 bar. Tekanan absolut tetap 3,00 bar. Jika garis kedua ikut turun, periksa apakah kamu mengurangkan tekanan luar dua kali.
:::

![Gambar 1.3 Hasil hitungan untuk gas bertekanan absolut tetap 3,00 bar. Di kiri, segitiga dan lingkaran menunjukkan prediksi bagi kedua alat. Di kanan, skala vertikal diperbesar di sekitar garis tekanan ukur. Persegi beserta ruas tegak adalah satu hasil uji ilustratif, terpisah dari titik hitungan.](fig/grafik-tekanan.png){width=100%}

Garis segitiga mendatar. Garis lingkaran turun, meskipun pada skala ini penurunannya tampak kecil. Untuk membaca **gradien** atau kemiringan, bagi perubahan nilai pada sumbu tegak dengan perubahan nilai pada sumbu mendatar. Gunakan urutan titik yang sama pada kedua sumbu. Untuk alat pertama, kita kurangi nilai pada titik terakhir dengan nilai pada titik pertama pada masing-masing sumbu.

$$
\frac{\Delta p_\text{ukur}}{\Delta p_\text{luar}}
=\frac{1{,}98\ \mathrm{bar}-2{,}02\ \mathrm{bar}}{1{,}02\ \mathrm{bar}-0{,}98\ \mathrm{bar}}
=\frac{-0{,}04\ \mathrm{bar}}{0{,}04\ \mathrm{bar}}=-1.
$$

Satuan bar saling menghapus. Setiap kenaikan tekanan luar sebesar 0,01 bar menurunkan tekanan ukur sebesar 0,01 bar selama tekanan absolut tetap. Jika kamu memperbesar skala tegak, garis itu tampak lebih curam, tetapi gradien yang dihitung dari angka pada sumbu tetap sama.

Kedua panel memakai skala linear. Selang angka yang sama pada satu sumbu menempati jarak yang sama di sepanjang sumbu itu. Pada panel kanan Gambar 1.3, ikuti garis tegak khayal dari angka 1,02 bar pada sumbu mendatar. Kamu akan menjumpai lingkaran, lalu ujung bawah ruas uji, dan akhirnya persegi. Kita membandingkan ketinggian titik-titik pada tekanan luar yang sama. Jarak mendatar ke titik lain tidak ikut dihitung.

Untuk menguji prediksi, tambahkan bacaan percobaan pada grafik dengan lambang berbeda. Jika tekanan luar diketahui cukup teliti, gambarkan selang ketidakpastian bacaan sebagai ruas tegak melalui setiap titik. Perhatikan apakah garis prediksi melewati ruas-ruas itu. Bila seluruh titik terletak di atas garis dan selangnya pun tidak mencapai garis, kita perlu memeriksa titik nol alat dan memastikan keadaan gas benar-benar tetap.

::: {.kuis}
**Kuis cepat 1.7** Pada tekanan luar 1,02 bar, alat pertama memberikan hasil $(2{,}01\pm0{,}01)\ \mathrm{bar}$. Anggap ketidakpastian tekanan luar dan tekanan absolut dapat diabaikan. Apakah ruas tegak hasil ini memotong garis prediksi? Berapa jarak batas terdekatnya dari garis pada tekanan luar tersebut?
:::

## Menuju bab berikutnya

Pada tabung yang sama, 2,00 bar memberi tahu kita seberapa besar tekanan gas melebihi tekanan udara, sedangkan 3,00 bar memberi tahu kita tekanan gas terhadap vakum. Bahkan ketika kedua sisi selaput pertama saling mengimbangi dan jarumnya menunjuk nol, alat kedua masih dapat menunjukkan tekanan gas.

Batas sampel mengikuti saluran sampai ke kedua selaput. Jika kita membagi gas yang sudah seragam, jumlah zat dan volume terbagi, sedangkan suhu dan tekanan tetap. Kita menunggu hingga suhu merata sebelum mengandalkan satu termometer. Untuk membandingkan kedua alat, kita menyamakan acuan dan memeriksa apakah selang hasilnya beririsan. Seberapa besar selisih yang masih dapat diterima bergantung pada batas ketidakpastian masing-masing alat.

Sekarang bayangkan tabung itu dilengkapi piston yang dapat digeser. Kita menutup katup, memperkecil volume gas, lalu menunggu sampai suhunya kembali seperti semula. Jika volumenya tinggal separuh, bacaan alat manakah yang kita perkirakan menjadi dua kali lipat? Di subbab 2.1 kita akan menyelidikinya dengan membandingkan tekanan dan volume untuk jumlah gas dan suhu yang dijaga tetap.

