## 1.7 Angka penting, ketidakpastian, dan grafik

Sesudah kita menunggu cukup lama, angka terakhir alat pertama sesekali masih berganti antara 2,00 dan 2,01 bar. Kita sudah melihat bahwa angka yang terus berubah bisa menandakan gas belum setimbang. Kali ini perubahannya hanya satu langkah terkecil pada layar. Sebelum menyimpulkan bahwa keadaan gas berubah, kita perlu mengenal kemampuan alat membedakan dua tekanan yang berdekatan. Jika di buku kerja hanya tertulis 2 bar, bahkan besar langkah tadi sudah tidak terlihat. Sebaliknya, menuliskan 2,0000 bar akan memberi kesan bahwa kita sempat membaca dua angka tambahan yang tak pernah muncul di layar.

Dalam 2,00 bar terdapat tiga **angka penting**. Kedua nol di belakang koma memberi informasi tentang tempat desimal terakhir yang dilaporkan. Dalam 0,02 bar, nol di depan angka 2 hanya menunjukkan letak koma. Perhatikan bedanya saat menghitung. Pada penjumlahan dan pengurangan, kita biasanya membulatkan sampai tempat desimal paling kasar setelah satuan disamakan. Pada perkalian dan pembagian, pedoman awalnya adalah mengikuti banyaknya angka penting paling sedikit dari data ukur. Faktor konversi yang tepat tidak membatasi ketelitian. Simpan angka tambahan selama perhitungan dan bulatkan hasil akhir sekali saja.

Pedoman itu belum memberi tahu kita seberapa dekat bacaan dengan nilai yang hendak diukur. Sebuah alat dapat menampilkan angka sampai 0,01 bar dan tetap menyimpang 0,05 bar jika titik nolnya bergeser. Selang terkecil yang dapat dibedakan alat disebut **resolusi**. Untuk menilai **ketidakpastian pengukuran**, kita juga perlu memperhatikan penyebaran bacaan berulang, hasil kalibrasi, dan kondisi pengukuran.

Bayangkan kita menguji alat pada tekanan acuan 2,00 bar. Hasilnya berkumpul rapat di sekitar 2,05 bar. Mengulangi pengukuran akan membantu kita menilai seberapa lebar sebaran bacaan, tetapi makin banyak pengulangan justru dapat membuat kita makin yakin bahwa rata-ratanya memang dekat 2,05 bar. Selisih yang menetap terhadap acuan itulah yang perlu diselidiki. Titik nol yang bergeser, misalnya, menimbulkan **galat sistematik** yang tetap terbawa dalam rata-rata.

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

**Memahami hasil.** Ada cara sederhana untuk membaca kedua selang ini. Bayangkan tekanan gas sebenarnya 3,02 bar. Nilai itu berada di dalam selang 2,97–3,03 bar yang kita peroleh dari alat pertama dan barometer. Nilai yang sama juga masuk ke dalam selang 3,01–3,03 bar dari alat kedua. Jadi kedua hasil pengukuran masih dapat dijelaskan oleh satu keadaan gas.

Perhatikan batas kesimpulan ini. Andaikan acuan yang dipakai saat mengalibrasi kedua pengukur gas keliru sehingga kedua pengukur membaca 0,05 bar terlalu tinggi, sedangkan barometer benar. Kedua taksiran tekanan absolut ikut bergeser sebesar 0,05 bar. Selisih di antara keduanya tetap sama sehingga perbandingan tadi tidak akan mengungkap kesalahan bersama itu. Kita memerlukan pemeriksaan dengan acuan yang independen.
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

![Gambar 1.4 Hasil hitungan untuk gas bertekanan absolut tetap 3,00 bar. Di kiri, segitiga dan lingkaran menunjukkan prediksi bagi kedua alat. Di kanan, skala vertikal diperbesar di sekitar garis tekanan ukur. Persegi beserta ruas tegak adalah satu hasil uji ilustratif, terpisah dari titik hitungan.](fig/grafik-tekanan.png){width=100%}

Garis segitiga mendatar. Garis lingkaran turun, meskipun pada skala ini penurunannya tampak kecil. Untuk membaca **gradien** atau kemiringan, bagi perubahan nilai pada sumbu tegak dengan perubahan nilai pada sumbu mendatar. Gunakan urutan titik yang sama pada kedua sumbu. Untuk alat pertama, kita kurangi nilai pada titik terakhir dengan nilai pada titik pertama pada masing-masing sumbu.

$$
\frac{\Delta p_\text{ukur}}{\Delta p_\text{luar}}
=\frac{1{,}98\ \mathrm{bar}-2{,}02\ \mathrm{bar}}{1{,}02\ \mathrm{bar}-0{,}98\ \mathrm{bar}}
=\frac{-0{,}04\ \mathrm{bar}}{0{,}04\ \mathrm{bar}}=-1.
$$

Satuan bar saling menghapus. Setiap kenaikan tekanan luar sebesar 0,01 bar menurunkan tekanan ukur sebesar 0,01 bar selama tekanan absolut tetap. Jika kamu memperbesar skala tegak, garis itu tampak lebih curam, tetapi gradien yang dihitung dari angka pada sumbu tetap sama.

Kedua panel memakai skala linear. Selang angka yang sama pada satu sumbu menempati jarak yang sama di sepanjang sumbu itu. Pada panel kanan Gambar 1.4, ikuti garis tegak khayal dari angka 1,02 bar pada sumbu mendatar. Kamu akan menjumpai lingkaran, lalu ujung bawah ruas uji, dan akhirnya persegi. Kita membandingkan ketinggian titik-titik pada tekanan luar yang sama. Jarak mendatar ke titik lain tidak ikut dihitung.

Untuk menguji prediksi, kita perlu menambahkan hasil pengamatan yang benar-benar terpisah dari perhitungan. Di panel kanan, persegi mewakili satu bacaan uji ilustratif. Jika tekanan luar diketahui cukup teliti, ruas tegak melalui persegi menunjukkan rentang nilai yang masih sesuai dengan bacaan alat. Pada tekanan luar yang sama, garis prediksi hanya perlu mencapai salah satu titik di sepanjang ruas itu agar kedua keterangan masih cocok menurut aturan batas yang kita pakai.

Seandainya sebuah ruas terletak seluruhnya di atas garis, kita sudah menemukan sesuatu yang perlu diselidiki. Kita masih harus membedakan beberapa kemungkinan. Suhu gas mungkin ikut naik selama percobaan, atau titik nol alat mungkin bergeser. Mencatat suhu gas dan memeriksa alat dengan tekanan acuan akan memberi bukti berbeda untuk kedua dugaan itu.

::: {.kuis}
**Kuis cepat 1.7** Pada tekanan luar 1,02 bar, alat pertama memberikan hasil $(2{,}01\pm0{,}01)\ \mathrm{bar}$. Anggap ketidakpastian tekanan luar dan tekanan absolut dapat diabaikan. Apakah ruas tegak hasil ini memotong garis prediksi? Berapa jarak batas terdekatnya dari garis pada tekanan luar tersebut?
:::

::: {.otak}
**Otak-atik · Tiga catatan tanpa nama alat**

Di samping sebuah sketsa tabung tertutup, kita menemukan catatan A sebesar 1,02 bar, B sebesar 1,98 bar dan C sebesar 3,00 bar. Waktu pembacaannya sama. Kita tahu satu alat mengukur tekanan udara, satu alat mengukur tekanan gas terhadap udara, dan satu lagi mengukur tekanan gas terhadap vakum. Dapatkah kita mengembalikan nama ketiga alat dari angkanya saja?

Mulailah dari hubungan yang masih kita ingat. Tekanan udara ditambah tekanan ukur harus menghasilkan tekanan absolut gas. Di sini 1,02 bar ditambah 1,98 bar tepat 3,00 bar. Kita sudah bisa mengenali C. Akan tetapi, menukar A dan B tidak mengubah hasil penjumlahan. Mungkin kita menduga 1,02 bar lebih masuk akal sebagai tekanan udara di ruang praktikum biasa. Dugaan itu memakai pengetahuan tentang ruangan yang belum tercantum dalam tiga angka tadi.

Lalu kita menemukan catatan kedua. Tekanan gas terhadap vakum dijaga tetap, sedangkan tekanan udara di sekitar alat dinaikkan sedikit. A berubah menjadi 1,04 bar, B menjadi 1,96 bar, dan C tetap 3,00 bar. Sekarang kita punya keterangan yang tadi kurang. A mengikuti kenaikan tekanan udara, sedangkan B turun sebesar kenaikan itu.

Kita dapat menulis ulang hasil pertama dalam satu kalimat yang bisa diperiksa orang lain. “Pada pembacaan serentak, tekanan gas 1,98 bar di atas tekanan udara 1,02 bar, sesuai dengan tekanan absolut 3,00 bar yang dibaca alat C.” Untuk laporan pengukuran sesungguhnya, lengkapi pula identitas alat dan keterangan ketidakpastiannya.
:::

## Menuju bab berikutnya

Kita akhirnya bisa melengkapi kolom kosong di buku praktikum. Untuk keadaan awal pada Gambar 1.1, tuliskan “3,00 bar absolut” dan simpan pula pembacaan serentak dari alat pertama serta barometer. Ada manfaatnya menyimpan tiga angka itu. Keesokan hari, jika alat pertama menunjukkan 2,02 bar, kita tahu pengamatan apa yang perlu dilakukan sebelum menyimpulkan bahwa keadaan gas berubah.

Misalkan barometer kini membaca 0,98 bar. Jika kedua bacaan itu kita gabungkan, tekanan absolut tetap 3,00 bar. Jika barometer tetap di 1,00 bar, gabungan kedua bacaan justru memberi 3,02 bar. Barulah pada kemungkinan kedua kita perlu menilai apakah selisih 0,02 bar itu cukup besar dibandingkan dengan ketidakpastian pengukuran. Satu angka yang sama pada alat pertama bisa membawa kita ke dua penyelidikan berbeda.

Catatan tekanan yang sudah rapi itu pun belum memberi tahu kita berapa mol gas yang ada di dalam tabung. Dua tabung yang sama-sama bertekanan 3,00 bar dapat berisi jumlah gas yang berbeda bila volumenya atau suhunya berbeda. Karena itu, di sebelah kolom tekanan kita sediakan kolom untuk volume dan suhu. Di subbab 2.4 ketiga bacaan tersebut akan kita gabungkan untuk menghitung jumlah gas.

Sejauh ini perubahan pada alat pertama bisa berasal dari udara di luar tabung. Pada percobaan berikutnya kita akan menjaga tekanan udara tetap dan sengaja mengubah ruang yang ditempati gas. Salah satu dinding tabung kita ganti dengan piston. Setelah katup ditutup, piston digeser sampai volume tinggal separuh dan kita menunggu hingga suhu gas kembali seperti semula. Kedua alat akan mencatat kenaikan tekanan yang sama besar. Apakah itu juga berarti bacaan keduanya bertambah dengan faktor yang sama?

