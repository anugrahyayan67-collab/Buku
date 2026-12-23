## 1.7 Angka penting, ketidakpastian, dan grafik

Selisih yang membuat mahasiswa kita menduga ada kebocoran hanya 0,02 bar. Pada skala manometernya, jarak antara dua tanda yang berdekatan mewakili 0,01 bar. Ia memang dapat melihat jarum bergeser sejauh dua tanda. Persoalannya sekarang adalah seberapa banyak yang dapat ia simpulkan dari pergeseran sekecil itu.

Bayangkan ia memotret skala tadi dan memperbesar foto sampai memenuhi layar. Letak jarum terhadap garis di belakangnya terlihat lebih jelas. Namun, jika pada saat pembuatan alat seluruh skala bergeser sedikit ke kanan, memperbesar foto tidak akan mengungkapkan letak nol yang seharusnya. Untuk menemukan kesalahan itu, ia perlu memberi alat suatu keadaan yang hasilnya sudah ia ketahui.

### Tiga pertanyaan yang dijawab oleh tiga pemeriksaan

Bayangkan kita menaikkan tekanan sedikit demi sedikit sambil mengamati jarum. Perubahan tekanan terkecil yang masih menimbulkan perbedaan yang dapat kita kenali pada bacaan alat disebut **resolusi** alat dalam kondisi itu. Pada alat digital yang stabil, kenaikan satu angka terakhir sering memberi gambaran pertama tentang resolusinya. Pada jarum yang bergetar, kemampuan kita membedakan dua kedudukan dapat lebih buruk daripada yang disiratkan jarak antargaris.

Selanjutnya baca alat beberapa kali pada kondisi yang dipertahankan sama. Angka yang sedikit berbeda dari satu ulangan ke ulangan lain memberi informasi tentang **penyebaran** pembacaan. Untuk menilai seberapa baik kita dapat mengulangi pengukuran, kita harus menyebutkan apa yang sungguh-sungguh diulang. Lima orang membaca ulang foto yang sama dapat memberi tahu kita tentang perbedaan cara membaca. Lima kali memasang ulang alat dan mengulangi pengukuran mencakup pula pengaruh pemasangan.

Pemeriksaan ketiga memerlukan pembanding. Pada alat yang mengukur selisih tekanan, kita dapat membayangkan kedua sisinya terkena udara yang sama. Jika setiap kali diuji jarum berhenti di +0,04 bar, kita sudah menemukan penyimpangan yang berulang pada keadaan ketika bacaan seharusnya nol. Selisih yang bertahan dengan arah tertentu pada kondisi yang sama merupakan tanda **galat sistematis**. Pengulangan yang sangat seragam justru bisa membantu kita melihatnya, asalkan ada acuan.

::: {.contoh}
**Contoh 1.14 · Lima angka yang berdekatan**

Dua kelompok menguji sensor pada tekanan acuan 2,000 bar yang diketahui jauh lebih teliti daripada bacaan kedua sensor. Angka dalam tabel dinyatakan dalam bar. Sensor mana yang lebih konsisten ketika pengukuran diulang? Rata-rata sensor mana yang lebih dekat ke acuan?

| Sensor | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| A | 2,04 | 2,03 | 2,04 | 2,05 | 2,04 |
| B | 1,97 | 2,01 | 2,03 | 1,99 | 2,00 |

**Perkiraan.** Bacaan A berkumpul di atas acuan. Bacaan B ada di kedua sisinya, dengan jarak antara bacaan tertinggi dan terendah yang lebih lebar.

**Rencana.** Untuk membandingkan penyebaran secara cepat, ambil rentang dari nilai terkecil ke terbesar. Untuk mengetahui di mana pusat kelima bacaan berada, kita gunakan rata-rata aritmetika.

**Penyelesaian.** Rentang A lebarnya $2{,}05-2{,}03=0{,}02$ bar dan rentang B lebarnya $2{,}03-1{,}97=0{,}06$ bar. Pada lima ulangan ini A lebih konsisten. Jumlah bacaan A sebesar 10,20 bar dan jumlah bacaan B sebesar 10,00 bar. Dibagi lima, masing-masing memberi 2,04 bar dan 2,00 bar. Rata-rata B lebih dekat ke acuan.

**Memahami hasil.** Jika A selalu melaporkan tekanan 0,04 bar terlalu tinggi, seratus pengulangan masih akan menyertakan kelebihan itu dalam rata-ratanya. Di sisi lain, tepatnya rata-rata B pada lima ulangan ini belum menunjukkan bahwa semua pengukuran berikutnya akan sama baiknya. Untuk mengetahui apakah selisih pada A dapat dikoreksi dengan satu angka, kita perlu mengujinya pada tekanan lain.
:::

### Berapa angka yang layak ditulis?

Pernyataan “sekitar dua bar” cukup untuk membandingkan tekanan ban dengan tekanan di dalam ruangan. Dalam penyelidikan kita, menulis 2 bar untuk 2,00 dan 1,98 bar akan menghapus perubahan yang hendak diperiksa. Sebaliknya, menyalin 2,00 bar sebagai 2,00000 bar mengesankan bahwa kita sudah membedakan pembacaan yang sebenarnya belum dapat dipisahkan oleh alat.

Pada 2,00 bar kedua nol di belakang koma menyatakan sampai tempat desimal mana nilai dilaporkan. Ada tiga **angka penting**. Pada 0,0200 bar dua nol paling akhir juga penting, sedangkan nol di depan angka 2 menempatkan koma desimal. Karena satu bar tepat seratus ribu pascal, hasil konversinya dapat ditulis $2{,}00\times10^3\ \mathrm{Pa}$. Penulisan ini menyimpan tiga angka penting semula.

Dalam penjumlahan, kita perlu mengetahui apakah semua suku memberi informasi sampai **tempat desimal** yang hendak dilaporkan. Menjumlahkan 2,0 bar dan 0,985 bar memberi 2,985 bar pada kalkulator. Suku pertama dilaporkan hanya sampai persepuluhan bar. Jika tidak ada informasi ketidakpastian lain, kita melaporkan jumlahnya sampai tempat yang sama, yakni 3,0 bar.

Dalam perkalian dan pembagian, pengaruh suatu perubahan bergantung pada besarnya dibandingkan dengan nilai semula. Perubahan 0,01 g terhadap 1,00 g jauh lebih berarti daripada 0,01 g terhadap 100,00 g. Karena itu kita lazim memakai banyaknya angka penting yang paling sedikit di antara data ukur sebagai pedoman awal untuk hasil kali atau hasil bagi. Bilangan hasil menghitung benda secara tepat dan faktor konversi yang ditetapkan tepat tidak ikut membatasi.

Coba kembali ke penimbangan nitrogen. Masing-masing angka 128,20 g dan 125,40 g mempunyai lima angka penting. Setelah dikurangkan, yang tersisa hanya 2,80 g dengan tiga angka penting. Inilah alasan menimbang selisih kecil antara dua benda berat memerlukan perhatian khusus. Bila batas simpangan setiap penimbangan diketahui, kita dapat melakukan pemeriksaan yang lebih bermakna daripada sekadar menghitung angka penting.

### Seberapa jauh dua hasil boleh berbeda?

**Ketidakpastian pengukuran** menyatakan seberapa tersebar nilai yang secara masuk akal dapat diberikan kepada besaran yang diukur berdasarkan informasi yang tersedia. Ada beberapa cara melaporkannya. Sebagai contoh, ketidakpastian baku dinyatakan dalam bentuk simpangan baku. Bila suatu laporan menyertakan tanda ±, kita perlu membaca keterangan yang menyertainya sebelum memutuskan cara menggunakannya.

Untuk latihan berikut, kita sengaja memilih arti yang sederhana. Jika alat dilaporkan memberi $(2{,}00\pm0{,}02)$ bar, kita anggap tekanan yang sesuai dengan bacaan itu berada di antara 1,98 dan 2,02 bar, termasuk kedua ujungnya. Angka 0,02 bar di sini adalah **batas simpangan** yang ditetapkan dalam model latihan. Kita tidak menafsirkan satu simpangan baku sebagai batas mutlak.

::: {.contoh}
**Contoh 1.15 · Apakah kedua alat perlu diperbaiki?**

Pada pengujian terpisah, manometer terhadap udara membaca $(2{,}00\pm0{,}02)$ bar dan barometer membaca $(1{,}00\pm0{,}01)$ bar. Alat absolut pada saat yang sama membaca $(3{,}02\pm0{,}01)$ bar. Dapatkah ketiga bacaan itu berasal dari satu tekanan gas yang sama?

**Perkiraan.** Dua alat pertama memberi jumlah 3,00 bar, hanya 0,02 bar di bawah bacaan alat absolut. Selisih sebesar ini masih sebanding dengan batas salah satu alat.

**Rencana.** Kita ubah semua hasil ke tekanan absolut. Untuk jumlah dua bacaan, nilai terkecil diperoleh jika kedua suku berada di ujung bawah masing-masing. Kita izinkan kedua simpangan mencapai batas searah karena tidak ada informasi yang melarangnya.

**Penyelesaian.** Dengan persamaan (1.6) diperoleh rentang berikut.

$$
\begin{aligned}
p_\text{min}&=1{,}98\ \mathrm{bar}+0{,}99\ \mathrm{bar}=2{,}97\ \mathrm{bar},\\
p_\text{maks}&=2{,}02\ \mathrm{bar}+1{,}01\ \mathrm{bar}=3{,}03\ \mathrm{bar}.
\end{aligned}
$$

Alat absolut memberi rentang 3,01 sampai 3,03 bar. Jadi setiap nilai dari 3,01 sampai 3,03 bar masih diizinkan oleh kedua cara pengukuran.

**Memahami hasil.** Kita dapat menunjukkan satu kemungkinan secara langsung. Tekanan udara sebenarnya mungkin 1,00 bar dan selisih tekanan sebenarnya 2,02 bar. Jumlahnya 3,02 bar, tepat di pusat bacaan alat absolut. Kecocokan ini cukup untuk menjelaskan bahwa data masih dapat berasal dari satu keadaan. Untuk memutuskan apakah ada alat yang perlu disetel, kita memerlukan pengujian terhadap acuan tersendiri.
:::

![Gambar 1.9 Garis atas memuat semua jumlah yang diizinkan oleh manometer dan barometer pada Contoh 1.15. Garis bawah memuat rentang alat absolut. Daerah yang diarsir memberi tekanan gas yang masih sesuai dengan keduanya.](fig/selang.png){width=96%}

Ada cara lain untuk memahami batas pemeriksaan ini. Andaikan kedua alat pada tabung pernah disetel memakai acuan yang sama dan akibatnya keduanya membaca 0,05 bar terlalu tinggi. Manometer sekarang menunjukkan 2,05 bar, sedangkan alat absolut menunjukkan 3,07 bar. Jika barometer tetap 1,00 bar, selisih antara kedua cara masih $3{,}07-(2{,}05+1{,}00)=0{,}02$ bar. Kesalahan bersama itu luput dari uji selisih. Untuk mendeteksinya kita perlu acuan yang bebas dari kesalahan tadi.

### Meramalkan garis sebelum menempatkan hasil percobaan

Kita sebenarnya dapat menguji gagasan tentang acuan tekanan lebih jauh daripada sekadar menjumlahkan dua angka. Misalkan tekanan absolut gas dipertahankan pada 3,00 bar sementara tekanan udara di sekitar manometer diubah. Setiap tambahan 0,01 bar dari udara mengambil 0,01 bar dari selisih yang ditunjukkan jarum. Dari penalaran itu kita dapat mengisi seluruh tabel berikut sebelum membaca hasil percobaan.

| Tekanan luar (bar) | Prediksi tekanan ukur (bar) | Prediksi tekanan absolut (bar) |
|---:|---:|---:|
| 0,98 | 2,02 | 3,00 |
| 1,00 | 2,00 | 3,00 |
| 1,02 | 1,98 | 3,00 |

![Gambar 1.10 Di kiri, lingkaran dan segitiga adalah hasil hitungan untuk kedua alat. Panel kanan memperbesar bagian di sekitar garis lingkaran. Persegi adalah satu pengamatan uji yang terpisah dari catatan Senin dan Selasa. Ruas tegak menunjukkan batas simpangannya.](fig/grafik-tekanan.png){width=100%}

Ikuti lingkaran dari kiri ke kanan. Untuk menyatakan seberapa cepat bacaan berubah, kita bagi perubahan nilai pada sumbu tegak dengan perubahan yang menyertainya pada sumbu mendatar. Hasil bagi ini disebut **gradien** atau kemiringan garis. Ambil dua titik terluar dan gunakan urutan akhir dikurangi awal yang sama untuk kedua sumbu.

$$
\frac{\Delta p_\text{ukur}}{\Delta p_\text{luar}}
=\frac{(1{,}98-2{,}02)\ \mathrm{bar}}{(1{,}02-0{,}98)\ \mathrm{bar}}
=-1.
$$

Tanda negatif menunjukkan bahwa bacaan jarum turun ketika tekanan luar naik. Besarnya satu berarti setiap kenaikan satu satuan tekanan luar disertai penurunan satu satuan tekanan ukur. Kedua sumbu memakai bar sehingga satuannya saling menghapus. Pada grafik tekanan terhadap suhu di subbab 1.4, kemiringannya justru mempunyai satuan kPa per kelvin.

Garis di kanan tampak lebih curam karena pada kertas yang sama kita memakai lebih banyak ruang untuk setiap perubahan 0,01 bar pada sumbu tegak. Ambil kembali dua titik terluar pada panel kanan dan bacalah nilai pada sumbunya. Selisih yang kita gunakan untuk menghitung gradien tidak berubah.

Titik-titik lingkaran tepat berada di garis karena keduanya dibuat dari persamaan yang sama. Kita baru memperoleh ujian terhadap persamaan beserta anggapannya ketika menempatkan hasil pengamatan yang terpisah. Itulah peran persegi pada panel kanan. Kita akan memeriksa letaknya dalam kuis di akhir subbab.

### Ketika dua sensor sama-sama meleset 0,05 bar

::: {.contoh}
**Contoh 1.16 · Memilih koreksi dari tiga titik**

Seorang teknisi menguji dua sensor lain terhadap alat acuan. Pada 1,00 bar keduanya menunjukkan 1,05 bar. Ia berniat mengurangi semua bacaan sebesar 0,05 bar. Sebelum melakukannya ia menguji dua tekanan lain. Nilai berikut disederhanakan agar pola perubahannya mudah diikuti.

| Acuan (bar) | Sensor A (bar) | Sensor B (bar) |
|---:|---:|---:|
| 1,00 | 1,05 | 1,05 |
| 2,00 | 2,05 | 2,10 |
| 3,00 | 3,05 | 3,15 |

**Perkiraan.** Bila titik nol saja yang bergeser, selisih antara bacaan sensor dan acuan seharusnya tetap. Kenaikan satu bar pada acuan masih akan dibaca sebagai kenaikan satu bar.

**Rencana.** Kurangi setiap bacaan dengan tekanan acuan pada baris yang sama. Selisih bertanda itu kita sebut residu terhadap acuan. Residu positif berarti alat membaca terlalu tinggi.

**Penyelesaian.** Pada A kita selalu memperoleh +0,05 bar. Pada B residunya berturut-turut +0,05, +0,10 dan +0,15 bar. Setiap kenaikan acuan satu bar terbaca sebagai kenaikan 1,05 bar oleh B. Dalam rentang ini bacaan B sesuai dengan tekanan acuan yang dikalikan 1,05. Untuk memperoleh tekanan yang dikoreksi kita kurangi bacaan A dengan 0,05 bar, sedangkan bacaan B kita bagi dengan **faktor tanpa satuan** 1,05.

**Memahami hasil.** Pada baris terakhir, koreksi awal yang diusulkan teknisi akan memberi $3{,}15-0{,}05=3{,}10$ bar untuk B. Dengan pembagian kita memperoleh $3{,}15/1{,}05=3{,}00$ bar. Di baris pertama kedua cara memberi hasil yang sama. Satu pengukuran acuan itu saja belum dapat memisahkan dua penyebab kesalahan.
:::

![Gambar 1.11 Residu dua sensor pada tiga tekanan acuan. Pada tekanan pertama kedua titik berimpit. Garis mendatar menunjukkan selisih tetap, sedangkan garis menanjak menunjukkan selisih yang bertambah bersama tekanan.](fig/residu.png){width=90%}

Kita dapat meminta teknisi menyimpan satu tekanan baru untuk menguji koreksinya. Jika acuan menunjukkan 2,50 bar, model A meramalkan 2,55 bar dan model B meramalkan 2,625 bar sebelum pembulatan. Pengujian pada keadaan yang tidak dipakai untuk memilih koreksi jauh lebih berguna daripada mengulang perhitungan pada tiga baris yang sama. Pada data nyata, ketelitian alat acuan dan penyebaran ulangan juga perlu disertakan.

::: {.otak}
**Otak-atik · Tiga kolom tanpa nama**

Sebuah catatan berisi tiga angka serentak, A sebesar 1,02 bar, B sebesar 1,98 bar dan C sebesar 3,00 bar. Kita tahu ada barometer, manometer terhadap udara dan alat absolut. Di antara tiga angka positif ini, hanya 3,00 bar yang sama dengan jumlah dua lainnya. Jadi C dapat kita kenali. Mengapa identitas A dan B masih dapat dipertukarkan dalam hitungan?

Coba jumlahkan kembali kedua angka itu dalam urutan terbalik. Jumlahnya tetap. Sekarang ada catatan kedua yang dibuat ketika tekanan udara di sekitar alat dinaikkan sementara tekanan absolut gas dipertahankan. A berubah menjadi 1,04 bar, B menjadi 1,96 bar dan C tetap 3,00 bar. Kita kini dapat mengenali A sebagai barometer karena A mengikuti perubahan yang sengaja kita berikan. B bergerak dalam arah berlawanan seperti garis di Gambar 1.10.
:::

### Membuka catatan barometer

Akhirnya kita memperoleh catatan barometer dari laboratorium. Jamnya telah dicocokkan dengan jam alat perekam. Pada dua saat yang ingin kita bandingkan, kedua sensor suhu pada tabung sudah memberi hasil sama dalam ketelitian alat. Baris berikut memadukan pembacaan lama dengan data yang baru diperoleh.

| Waktu | Manometer (bar) | Barometer (bar) | Jumlah (bar) | Perekam absolut (bar) |
|---|---:|---:|---:|---:|
| Senin, 16.00 | 2,00 | 1,00 | 3,00 | 3,00 |
| Selasa, 08.00 | 1,98 | 1,02 | 3,00 | 3,00 |

Catatan yang tadinya hilang ternyata sesuai dengan ramalan Contoh 1.10. Ketika udara menekan lebih kuat sebesar 0,02 bar, manometer memperlihatkan penurunan yang sama besar. Kita telah menjelaskan gerak jarum tanpa perlu mengandaikan bahwa gas berkurang. Namun, mahasiswa tadi masih ingin menulis bahwa tabungnya kedap. Seberapa jauh data dapat mendukung pernyataan itu?

::: {.contoh}
**Contoh 1.17 · Seberapa kecil kehilangan gas yang dapat luput?**

Seluruh tabung beserta katup, saluran dan sensor dapat ditimbang sebagai satu perangkat. Pada kedua waktu massanya terbaca 846,20 g. Setelah koreksi pengaruh udara dan pengendalian kondisi permukaan, anggap batas simpangan setiap hasil ±0,02 g. Selama semalam hanya gas yang mungkin keluar dan tidak ada zat yang masuk. Berapa kehilangan massa terbesar yang masih sesuai dengan kedua bacaan?

**Perkiraan.** Dengan mengambil angka tengah kita memperoleh nol. Untuk mencari kehilangan terbesar yang dapat tersembunyi, bayangkan massa awal sedikit lebih tinggi daripada angka yang ditampilkan dan massa akhir sedikit lebih rendah.

**Rencana.** Karena kita mengurangkan massa akhir dari massa awal, kehilangan terbesar memerlukan ujung atas selang awal dan ujung bawah selang akhir. Kita izinkan simpangan berlawanan arah pada kedua waktu.

**Penyelesaian.** Massa awal tertinggi 846,22 g dan massa akhir terendah 846,18 g. Kehilangan terbesar yang masih sesuai dengan batas ini adalah

$$
846{,}22\ \mathrm g-846{,}18\ \mathrm g=0{,}04\ \mathrm g.
$$

Jika tidak ada kehilangan sama sekali, kedua massa juga dapat berada tepat di 846,20 g. Dengan anggapan soal, hasil penimbangan masih sesuai dengan kehilangan antara nol dan 0,04 g.

**Memahami hasil.** Bila tujuan pemeriksaan adalah mengenali setiap kehilangan 0,10 g atau lebih, hasil ini sudah berguna. Bila kehilangan 0,01 g pun penting, neraca dan prosedur tadi belum dapat menyingkirkannya. Batas 0,04 g berasal dari informasi penimbangan saja. Untuk memakai tekanan sebagai batas tambahan kita perlu mengetahui hubungan tekanan dengan jumlah gas pada suhu dan volume yang diketahui.
:::

::: {.kuis}
**Kuis cepat 1.7** Pada tekanan luar 1,02 bar, hasil uji terpisah pada panel kanan Gambar 1.10 adalah $(2{,}01\pm0{,}01)\ \mathrm{bar}$. Anggap tekanan luar dan garis prediksi diketahui tepat. Apakah ruas tegak hasil ini memotong garis prediksi? Berapa jarak batas terdekatnya dari garis?
:::

## Menuju bab berikutnya

Kalimat pertama dalam buku praktikum tadi berbunyi, “Selama satu malam, sebagian gas keluar dari tabung.” Sesudah menelusuri kedua saluran, memeriksa barometer dan menimbang kembali seluruh perangkat, kita dapat menggantinya dengan catatan yang bisa diuji oleh orang lain.

> Dari Senin pukul 16.00 sampai Selasa pukul 08.00, tekanan gas terhadap udara turun dari 2,00 menjadi 1,98 bar. Pada saat yang sama tekanan udara naik dari 1,00 menjadi 1,02 bar. Kedua pembacaan tekanan absolut gas adalah 3,00 bar. Kenaikan tekanan udara cukup untuk menjelaskan penurunan bacaan manometer. Dengan batas simpangan penimbangan yang digunakan, kehilangan gas hingga 0,04 g masih mungkin luput.

Keterangan tentang acuan itu tetap diperlukan kalau besok arah gerak jarum berbalik. Bila manometer menunjukkan 2,02 bar dan barometer turun ke 0,98 bar, tekanan absolut gas masih 3,00 bar. Jika barometer tetap di 1,00 bar, hasil penjumlahannya 3,02 bar. Pada kemungkinan kedua kita harus memeriksa apakah kenaikan tersebut cukup besar dibandingkan dengan ketidakpastian, kemudian meninjau suhu, volume dan jumlah gas.

Sekarang kita punya alasan untuk membuat percobaan baru. Selama ini kita menunggu udara luar berubah dan mengamati akibatnya pada alat. Kali ini kita akan mempertahankan tekanan udara luar, mengunci jumlah gas di dalam silinder, lalu mengubah volumenya dengan piston. Ketika ruang gas diperkecil sampai separuh dan suhunya sudah kembali seperti semula, berapa bacaan yang akan ditunjukkan masing-masing alat? Jawaban kita akan bergantung pada cara tekanan berubah ketika kita memperkecil ruang gerak molekul.

