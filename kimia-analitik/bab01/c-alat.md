## 1.12 Alat dasar: neraca analitik dan koreksi daya apung

Untuk membakukan NaOH pada Contoh 1.15, kita memakai dua angka dari laboratorium, yaitu massa KHP 0,5105 g dan volume NaOH 24,85 mL. Untuk menghitung konsentrasi, kita membagi jumlah mol KHP yang bereaksi dengan volume larutan NaOH yang terpakai. Jika massa KHP yang tercatat terlalu besar, konsentrasi NaOH yang kita hitung juga terlalu besar. Jika justru volume NaOH yang tercatat terlalu besar, konsentrasi hasil hitungan menjadi terlalu kecil. Untuk menelusuri asal penyimpangan itu, kita mulai dengan melihat bagaimana neraca menghasilkan angka massa.

### Cara kerja neraca analitik

Pada neraca yang menampilkan 0,5105 g, perubahan satu angka pada posisi terakhir berarti 0,0001 g atau 0,1 mg. Perubahan terkecil yang dapat dibedakan pada tampilan ini disebut **resolusi**. Banyak **neraca analitik** memiliki kapasitas sekitar 100–200 g dengan resolusi 0,1 mg. Neraca **semimikro** dapat menampilkan perubahan 0,01 mg dan neraca **mikro** hingga 1 µg. Banyaknya angka yang tampil belum memberi tahu kita seberapa dekat hasil penimbangan dengan massa sebenarnya.

Pada neraca dengan **pemulihan gaya elektromagnetik**, piringan turun sedikit ketika kita meletakkan benda di atasnya. Sensor mendeteksi perubahan posisi ini. Sistem kendali kemudian mengatur arus dalam kumparan sehingga gaya magnet mengembalikan piringan ke posisi semula. Semakin besar gaya yang harus diimbangi, semakin besar arus yang diperlukan.

Untuk mengubah respons itu menjadi angka dalam gram, neraca dikalibrasi dengan anak timbangan yang massanya diketahui. Karena berat suatu benda bergantung pada percepatan gravitasi setempat, penyesuaian neraca perlu diperiksa kembali bila alat dipindahkan. Sebagian neraca memiliki anak timbangan internal untuk keperluan ini.

Ada akibat lain yang dapat kita amati sendiri. Jika arus udara memberi gaya pada piringan, sistem kendali akan menyesuaikan arusnya. Angka di layar pun dapat berubah meskipun jumlah bahan di atas piringan tetap sama.

### Galat penimbangan dan cara menghindarinya

- **Benda hangat.** Udara di sekitar cawan yang hangat ikut memanas dan bergerak naik. Arus konveksi ini dapat membuat pembacaan terlalu rendah atau tidak stabil. Setelah pemanasan, dinginkan cawan sesuai prosedur hingga mencapai suhu ruang sebelum menimbangnya.
- **Arus udara.** Jika angka berubah saat pintu kaca terbuka, tutup pintu neraca dan tunggu sampai pembacaan stabil. Aliran udara dari pendingin ruangan atau napas orang yang menimbang dapat mengganggu piringan.
- **Muatan listrik statis.** Wadah plastik atau kaca yang kering dapat bermuatan listrik. Gaya tarik atau tolak antara wadah dan bagian neraca dapat menggeser pembacaan. Jika angka terus berubah setelah aliran udara dikendalikan, periksa kemungkinan ini.
- **Penyerapan air.** Zat yang mudah menyerap uap air disebut *higroskopis*. Untuk mempersingkat waktu kontaknya dengan udara, kita dapat **menimbang dengan selisih**. Timbang botol tertutup beserta isinya, pindahkan sebagian zat ke wadah tujuan, lalu tutup dan timbang kembali botol asal. Jika massa awal 18,4723 g dan massa akhir 17,9619 g, sebanyak 0,5104 g telah keluar dari botol. Nilai ini juga menyatakan massa yang sampai ke wadah tujuan jika tidak ada bahan yang tercecer.
- **Sidik jari.** Minyak dan air dari jari ikut tertimbang bersama wadah. Pegang cawan dengan penjepit bersih agar permukaannya tetap dalam keadaan yang sama pada penimbangan awal dan akhir.

### Daya apung: mengapa udara "mengangkat" benda yang ditimbang

Bayangkan dua benda bermassa sama, satu berupa baja dan satu lagi berupa air dalam wadah yang massanya telah diperhitungkan. Air menempati volume lebih besar. Akibatnya, air memindahkan lebih banyak udara daripada baja. Menurut hukum Archimedes, udara memberikan gaya ke atas sebesar berat udara yang dipindahkan (*Fisika Umum* Bab 6). Gaya ke atas ini disebut **gaya apung**.

Anak timbangan baja yang dipakai untuk mengkalibrasi neraca juga mengalami gaya apung. Saat kita menimbang air, gaya apung per gram air lebih besar daripada gaya apung per gram baja. Karena itu, pembacaan neraca untuk air sedikit lebih rendah daripada massa sebenarnya.

Kita ingin menghitung massa sebenarnya *m* dari massa terbaca $m_\text{a}$. Misalkan kerapatan benda, anak timbangan, dan udara masing-masing $d_\text{b}$, $d_\text{a}$, dan $d_\text{u}$. Volume benda adalah $m/d_\text{b}$. Dengan mengalikannya dengan kerapatan udara, kita memperoleh massa udara yang dipindahkan. Kalikan lagi dengan percepatan gravitasi *g* untuk memperoleh gaya apung.

Dalam model ini, pembacaan neraca menyatakan massa anak timbangan yang akan memberikan gaya bersih yang sama dengan benda. Kita tuliskan gaya bersih pada benda di ruas kiri dan gaya bersih pada anak timbangan di ruas kanan. Karena gaya apung mengarah ke atas dan berat mengarah ke bawah, gaya bersih ke bawah pada masing-masing benda sama dengan beratnya dikurangi gaya apung.

$$m g - \frac{m}{d_\text{b}} d_\text{u} g = m_\text{a} g - \frac{m_\text{a}}{d_\text{a}} d_\text{u} g$$

Setelah kedua ruas dibagi dengan *g*, kumpulkan suku yang memuat *m* di sebelah kiri. Kita memperoleh $m(1-d_\text{u}/d_\text{b})=m_\text{a}(1-d_\text{u}/d_\text{a})$. Jadi,

$$m=m_\text{a}\frac{1-d_\text{u}/d_\text{a}}{1-d_\text{u}/d_\text{b}}.$$

Untuk padatan dan cairan yang biasa kita timbang, kerapatan udara jauh lebih kecil daripada kedua kerapatan lainnya. Jika *x* sangat kecil, $1/(1-x)$ mendekati $1+x$ karena $(1-x)(1+x)=1-x^2$ mendekati satu. Dengan memakai pendekatan ini untuk $x=d_\text{u}/d_\text{b}$ dan mengabaikan hasil kali dua perbandingan kecil, kita memperoleh

$$m \approx m_\text{a}\left[1 + d_\text{u}\left(\frac{1}{d_\text{b}} - \frac{1}{d_\text{a}}\right)\right] \qquad \text{(1.10)}$$

Gunakan satuan kerapatan yang sama untuk ketiga bahan. Seluruh faktor dalam kurung siku tidak bersatuan, sehingga satuan massa hasil koreksi mengikuti satuan massa terbaca. Dalam contoh berikut kita memakai 8,0 g/mL untuk baja tahan karat dan 0,0012 g/mL untuk udara. Nilai kedua merupakan pendekatan untuk udara kering pada sekitar 25 °C dan 1 atm. Kita dapat memperkirakannya dari persamaan gas ideal $d=pM/(RT)$ dengan massa molar rata-rata udara sekitar 28,96 g/mol.

![Gambar 1.5 Koreksi daya apung (dalam persen massa terbaca) sebagai fungsi kerapatan benda, untuk anak timbangan 8,0 g/mL dan udara 0,0012 g/mL. Koreksi positif berarti massa sebenarnya lebih besar daripada yang terbaca. Garis putus-putus 0,01 % menandai kira-kira batas di mana koreksi mulai berarti untuk analisis teliti.](fig/apung.png){width=78%}

Mulailah membaca Gambar 1.5 pada kerapatan 8,0 g/mL. Di titik ini kedua suku dalam tanda kurung pada persamaan (1.10) sama besar, sehingga koreksinya nol. Geser ke arah kerapatan yang lebih rendah. Koreksi untuk BaSO₄ (4,50 g/mL) sekitar +0,012 %, untuk NaCl (2,16 g/mL) +0,041 %, dan untuk KHP (1,64 g/mL) +0,058 %. Pada air dan larutan encer, koreksinya sudah mencapai sekitar +0,105 %, dan pada etanol sekitar +0,137 %. Untuk bahan yang lebih rapat daripada baja, seperti emas, tanda koreksi menjadi negatif.

::: {.contoh}
**Contoh 1.20 · Berapa massa air yang sebenarnya?**

Air dalam botol timbang terbaca 9,9814 g pada neraca yang dikalibrasi dengan anak timbangan baja tahan karat. Kerapatan air pada 25 °C 0,997 05 g/mL. Hitung massa sebenarnya.

**Perkiraan.** Untuk massa yang sama, air menempati volume lebih besar daripada baja, sehingga udara memberi gaya apung yang lebih besar pada air. Pembacaan neraca pun terlalu rendah. Dari Gambar 1.5 kita perkirakan bahwa massa yang perlu kita tambahkan sekitar 0,1 % dari 10 g, yaitu 0,010 g. Jadi, massa air seharusnya mendekati 9,991 g.

**Penyelesaian.** Kita anggap massa botol sudah diperhitungkan dalam pembacaan 9,9814 g. Masukkan kerapatan air sebagai $d_\text{b}$ dan kerapatan baja sebagai $d_\text{a}$ pada persamaan (1.10). Ketiga kerapatan dinyatakan dalam g/mL.
$$m = 9{,}9814\left[1 + 0{,}0012\left(\frac{1}{0{,}997\,05} - \frac{1}{8{,}0}\right)\right] = 9{,}9814 \times 1{,}001\,054 = 9{,}9919\ \text{g}$$

**Memahami hasil.** Selisih 9,9919 g − 9,9814 g = 0,0105 g atau 10,5 mg. Pada neraca dengan resolusi 0,1 mg, selisih ini setara dengan 105 langkah pada angka terakhir. Selama kerapatan udara, air, dan baja tetap, gaya apung memengaruhi setiap penimbangan dengan cara yang sama. Itu sebabnya selisih ini tetap ada sekalipun kita mengambil rerata dari banyak penimbangan.

Dalam gravimetri, pengaruh koreksi pada perbandingan dua massa bergantung pada kerapatan kedua bahan. Jika kerapatannya hampir sama, sebagian besar koreksi dapat saling meniadakan. Saat kita mengubah massa air menjadi volume untuk mengkalibrasi pipet, koreksi ini langsung memengaruhi volume hasil hitungan (subbab 1.13).
:::

::: {.otak}
**Otak-atik**

*Pengaruh jenis bahan.* Untuk KHP pada Contoh 1.15, faktor koreksinya sekitar $1+0{,}0012(1/1{,}64-1/8{,}0)$. Massa 0,5105 g menjadi sekitar 0,5108 g. Dengan volume NaOH yang sama, konsentrasi hasil pembakuan naik dari sekitar 0,10059 menjadi 0,10065 M. Kita sengaja menampilkan satu angka tambahan agar pengaruh koreksi terlihat.

*Pengaruh lokasi.* Di laboratorium pada tekanan 0,80 atm, kerapatan udara sekitar 20 % lebih rendah daripada pada 1 atm jika suhu dan komposisi udara sama. Karena koreksi dalam persamaan (1.10) sebanding dengan kerapatan udara, koreksi untuk air turun dari sekitar 0,105 % menjadi 0,084 %.
:::

::: {.ilmuwan}
**Jejak ilmuwan · Theodore W. Richards dan galat yang tersembunyi**

Pada awal abad ke-20, massa atom relatif unsur ditentukan dengan analisis gravimetri yang sangat teliti, misalnya mengukur berapa gram perak klorida yang terbentuk dari sejumlah perak. Theodore W. Richards dari Universitas Harvard mengulang pengukuran-pengukuran itu dan mendapati bahwa nilai yang diterima luas, termasuk nilai perak, natrium, dan klor dari ahli kimia Belgia Jean Servais Stas, sedikit menyimpang.

Untuk memahami asal penyimpangan itu, ikuti apa yang terjadi pada endapan sebelum ditimbang. Richards menunjukkan bahwa endapan yang dianggap “tak larut” ternyata dapat larut sedikit dan bahwa hampir semua zat yang dipakai mengandung sedikit air yang sulit dihilangkan. Ia pun merancang cara mengeringkan, menyimpan, dan menimbang zat tanpa membiarkannya bersentuhan dengan udara lembap.

Dalam penilaiannya, Panitia Nobel menyoroti salah satu kesimpulan Richards. Pada penentuan massa atom, galat yang timbul selama tahap *kimia* seperti pengendapan, pencucian, dan pengeringan sering kali lebih besar dan lebih sulit dikendalikan daripada galat pada tahap *mekanis* penimbangan. Richards menerima Hadiah Nobel Kimia untuk tahun 1914 "atas penentuan massa atom sejumlah besar unsur kimia secara teliti".

*Pelajaran untuk kita.* Jika endapan AgCl masih mengandung air, neraca ikut menimbang air itu. Jika sebagian AgCl larut selama pencucian, neraca hanya menimbang endapan yang tersisa. Dua sumber galat ini menggeser hasil ke arah berlawanan. Untuk menyelidikinya, kita perlu melihat kembali cara endapan disiapkan.
:::

::: {.kuis}
**Kuis cepat 1.12**

Seorang analis menimbang cawan kosong pada suhu ruang, lalu menimbang cawan berisi endapan saat masih hangat. Setiap kali diulangi, pembacaan kedua lebih rendah daripada setelah cawan mencapai suhu ruang. Jelaskan penyebabnya, jenis galatnya, dan pengaruhnya terhadap kadar analit yang dihitung dari massa endapan.
:::

## 1.13 Alat ukur volume: labu takar, pipet, buret, dan kalibrasinya

Untuk menyiapkan standar besi pada Contoh 1.14, kita sudah tahu kedua volume yang kita perlukan. Kita menggunakan pipet untuk memindahkan 10,00 mL larutan dan labu takar untuk menetapkan volume akhir pengenceran sebesar 100 mL. Pada pembakuan NaOH dalam Contoh 1.15, kita baru tahu berapa banyak larutan yang harus ditambahkan ketika titik akhir tercapai. Di sinilah kita memerlukan buret, yang memungkinkan kita menambahkan larutan sedikit demi sedikit sambil mengukur volume yang keluar.

![Gambar 1.6 Tiga alat gelas volumetrik. Labu takar dikalibrasi untuk *menampung* (TC) volume tertentu sampai tanda batas; pipet volumetrik dikalibrasi untuk *mengeluarkan* (TD) satu volume tertentu; buret mengeluarkan volume yang dapat dibaca di mana pun di antara skalanya.](fig/gelas.png){width=88%}

**Labu takar** atau labu ukur dipakai untuk menetapkan volume akhir. Tanda TC (*to contain*) atau In berarti labu dikalibrasi untuk **menampung** volume tertentu ketika permukaan cairan mencapai tanda batas pada suhu acuan. Leher yang sempit membuat penambahan sedikit cairan mudah terlihat sebagai kenaikan tinggi permukaan. Jika seluruh isi labu dituangkan, sebagian larutan tetap membasahi dindingnya. Karena itu, volume yang berpindah dapat lebih kecil daripada volume yang tertulis pada labu.

**Pipet volumetrik** atau pipet gondok dikalibrasi untuk **mengeluarkan** satu volume tertentu. Tanda TD (*to deliver*) atau Ex menunjukkan fungsi ini. Pada pipet volumetrik biasa yang dikalibrasi untuk mengalir bebas, sedikit cairan tertinggal di ujung setelah aliran berhenti. Sisa ini sudah diperhitungkan saat kalibrasi. Ikuti waktu tunggu yang ditentukan, sentuhkan ujung pipet ke dinding wadah, dan biarkan sisa tersebut di dalam pipet. Meniupnya keluar akan menambah volume yang diterima wadah. Keluarkan sisa dengan bantuan pengisi pipet hanya jika petunjuk alat memang menetapkannya. Untuk memindahkan berbagai volume, kita juga dapat memakai pipet berskala seperti pipet Mohr.

**Buret** memungkinkan kita menambahkan larutan sedikit demi sedikit melalui keran dan mengetahui volume total yang keluar. Pada buret dengan angka skala membesar ke bawah, kurangkan pembacaan awal dari pembacaan akhir. Misalnya, jika mula-mula terbaca 0,35 mL dan pada titik akhir terbaca 25,20 mL, volume titran yang keluar adalah 25,20 − 0,35 = 24,85 mL. Inilah volume yang dipakai pada Contoh 1.15.

### Toleransi

Angka 10 mL pada pipet menunjukkan volume nominalnya. Jika batas penyimpangan yang diizinkan adalah ±0,02 mL, volume yang dikeluarkan pada kondisi acuan harus berada di antara 9,98 dan 10,02 mL. Batas penyimpangan ini disebut **toleransi**. Tabel 1.1 memuat contoh toleransi kelas A yang kita gunakan dalam latihan. Untuk alat yang sedang dipakai, periksa standar dan spesifikasi pembuatnya. Toleransi kelas B sering kali sekitar dua kali toleransi kelas A.

Tabel 1.1 Toleransi alat gelas volumetrik kelas A.

| Alat | Volume (mL) | Toleransi kelas A (± mL) | Toleransi relatif (%) |
|---|---|---|---|
| Pipet volumetrik | 1 | 0,006 | 0,6 |
| | 5 | 0,01 | 0,2 |
| | 10 | 0,02 | 0,2 |
| | 25 | 0,03 | 0,12 |
| | 50 | 0,05 | 0,10 |
| Labu takar | 50 | 0,05 | 0,10 |
| | 100 | 0,08 | 0,08 |
| | 250 | 0,12 | 0,05 |
| | 1000 | 0,30 | 0,03 |
| Buret | 25 | 0,03 | — |
| | 50 | 0,05 | — |

Bandingkan pipet 1 mL dan 10 mL. Toleransi dalam mililiter lebih besar pada pipet 10 mL, tetapi jika dibagi dengan volume yang dipindahkan, nilainya hanya 0,2 %, dibandingkan dengan 0,6 % untuk pipet 1 mL. Inilah pertimbangan kita saat memilih pengenceran bertahap pada subbab 1.9.

Pada buret, volume yang keluar dapat berubah dari satu titrasi ke titrasi berikutnya. Karena itu, kolom terakhir tidak memuat satu nilai tetap untuk buret. Untuk penyimpangan absolut yang sama, pengaruh relatifnya lebih kecil pada volume titran 20–40 mL daripada pada 5 mL.

### Membaca skala: meniskus dan paralaks

Air membasahi kaca sehingga permukaannya sedikit lebih tinggi di dekat dinding daripada di tengah tabung. Permukaan melengkung ini disebut **meniskus**. Untuk larutan jernih dengan meniskus cekung, sejajarkan mata dengan titik terendah permukaan cairan. Jika kepala digeser ke atas atau ke bawah, kedudukan meniskus terhadap garis skala tampak berubah meskipun cairan tetap diam. Pergeseran semu ini disebut **paralaks** (Gambar 1.7).

Pada buret dengan jarak antargaris 0,1 mL, kita dapat menaksir satu angka lagi hingga 0,01 mL. Ketidakpastian pembacaan tetap perlu dinilai tersendiri. Misalkan ketidakpastian baku setiap pembacaan 0,02 mL dan kedua pembacaan saling bebas. Karena volume titran merupakan selisih dua pembacaan, kedua ketidakpastian ikut menyumbang. Dengan aturan rambatan ketidakpastian yang dibahas di Bab 2, hasilnya $\sqrt{(0{,}02)^2+(0{,}02)^2}\approx0{,}028$ mL. Nilai ini setara dengan sekitar 0,11 % dari 25 mL atau 0,28 % dari 10 mL.

![Gambar 1.7 Membaca meniskus. Mata sejajar dengan dasar meniskus memberi pembacaan yang benar; mata terlalu tinggi atau terlalu rendah menimbulkan galat paralaks. Kartu baca berwarna gelap di belakang buret membuat dasar meniskus tampak tegas.](fig/meniskus.png){width=72%}

### Kebersihan dan cara pakai

Setelah dibilas, perhatikan apakah air membentuk lapisan merata pada dinding kaca. Jika masih tampak tetes-tetes yang terpisah, permukaan mungkin belum bersih. Cairan yang tertahan pada dinding dapat mengurangi volume yang keluar.

Sebelum dipakai, bilas pipet dan buret dua atau tiga kali dengan sedikit larutan yang akan diukur. Dengan demikian, sisa air bilasan tidak mengencerkan larutan tersebut. Sebaliknya, labu takar yang masih basah oleh air murni dapat dipakai untuk membuat larutan berpelarut air selama volume akhirnya diatur sampai tanda batas.

Periksa ujung buret sebelum mencatat pembacaan awal. Jika ujungnya masih berisi gelembung, sebagian titran akan mengisi ruang itu ketika gelembung keluar. Skala mencatat penurunan volume dalam tabung, padahal sebagian cairan belum mencapai labu titrasi. Akibatnya, volume yang kita catat terlalu besar.

### Kalibrasi dengan air

Untuk memeriksa volume yang dikeluarkan pipet, timbang wadah penerima sebelum dan sesudah air dimasukkan. Untuk labu takar, timbang labu kosong dan labu yang terisi sampai tanda batas. Selisih kedua penimbangan memberi massa air terbaca. Setelah koreksi daya apung, kita memperoleh massa air *m*. Karena kerapatan menyatakan massa per satuan volume, volume yang kita cari adalah $V=m/d_\text{air}$. Pembagian gram dengan gram per mililiter menghasilkan mililiter.

Di sini $d_\text{air}$ menyatakan kerapatan **air cair** pada suhu pengukuran, yaitu 0,99820 g/mL pada 20 °C dan 0,99705 g/mL pada 25 °C. Kerapatan **udara** di dalam koreksi daya apung tetap kita lambangkan dengan $d_\text{u}$. Bayangkan neraca menunjukkan tepat satu gram. Kita koreksi dahulu angka itu terhadap daya apung, kemudian kita bagi massa terkoreksi dengan kerapatan air pada suhu pengukuran. Dengan cara ini kita memperoleh faktor konversi sekitar 1,00286 mL per gram terbaca pada 20 °C dan 1,00402 mL per gram terbaca pada 25 °C.

Dalam dua latihan berikut, kita abaikan pemuaian kaca dan menilai hasil terhadap toleransi nominal sebagai pemeriksaan awal. Kalibrasi formal juga memperhitungkan suhu acuan, pengulangan pengukuran, serta ketidakpastian hasil.

::: {.contoh}
**Contoh 1.21 · Mengkalibrasi pipet 10 mL**

Pipet volumetrik 10 mL mengeluarkan air pada 25 °C. Selisih penimbangan wadah sebelum dan sesudah menerima air sebesar 9,9772 g. Hitung volume yang keluar dan bandingkan penyimpangannya dengan toleransi kelas A pada Tabel 1.1. Gunakan pendekatan suhu yang dijelaskan di atas.

**Perkiraan.** Massa air yang terbaca sekitar 9,98 g. Pada 25 °C setiap gram air yang terbaca mewakili sekitar 1,004 mL, sehingga untuk hampir 10 g air kita perlu menambahkan kira-kira 0,04 mL pada taksiran awal 9,98 mL. Volume yang keluar diperkirakan 10,02 mL, begitu dekat dengan batas toleransi sehingga kita perlu menyimpan angka tambahan dalam hitungan berikutnya.

**Penyelesaian.** Pertama kita koreksi massa air dengan faktor pada Contoh 1.20 karena suhu serta kerapatan yang dipakai sama. Massa terkoreksi adalah 9,9772 g × 1,001054 ≈ 9,9877 g. Untuk mencari berapa mililiter air yang bermassa sebesar itu, kita bagi massa terkoreksi dengan massa tiap mililiter air pada 25 °C.

$$V=\frac{9{,}9877\ \text{g}}{0{,}99705\ \text{g/mL}}\approx10{,}017\ \text{mL}.$$

Volume ini melebihi nominal sebesar 10,017 − 10,000 = 0,017 mL. Dalam pendekatan latihan, selisih itu masih di dalam toleransi ±0,020 mL, dengan jarak hanya 0,003 mL dari batas atas.

**Memahami hasil.** Jika kita hanya membagi pembacaan neraca dengan kerapatan air, hasilnya 10,007 mL. Mengabaikan daya apung menggeser hasil sekitar 0,010 mL, separuh toleransi pipet. Jika kita juga menganggap kerapatan air tepat 1 g/mL, hasilnya menjadi 9,977 mL. Kita bahkan akan menyimpulkan bahwa pipet mengeluarkan terlalu sedikit air. Mengingat dekatnya hasil terkoreksi dengan batas atas, satu pengukuran ini belum cukup untuk menyatakan kesesuaian formal pipet.
:::

::: {.contoh}
**Contoh 1.22 · Tabel koreksi buret**

Sebuah buret 50 mL dikalibrasi pada 25 °C dengan mengeluarkan air dari 0,00 mL ke beberapa pembacaan dan menimbangnya. Hasilnya: sampai 10,00 mL terbaca 9,9600 g; 20,00 mL, 19,9290 g; 30,00 mL, 29,8680 g; 40,00 mL, 39,8110 g; 50,00 mL, 49,7820 g. Buatlah tabel koreksi, lalu koreksi volume titran bila pembacaan awal 0,00 mL dan akhir 35,00 mL.

**Perkiraan.** Pada 25 °C, faktor konversinya kira-kira 1,004 mL/g. Jadi, untuk pembacaan pertama, kita memperkirakan volume sekitar 9,96 mL ditambah 0,04 mL, atau 10,00 mL. Pada pembacaan terakhir, tambahan volumenya sekitar 0,20 mL, sehingga hasilnya mendekati 49,98 mL. Kedua taksiran itu memberi gambaran bahwa kita perlu memperhatikan selisih hingga seperseratus mililiter.

**Penyelesaian.** Kita ingin menyusun tabel yang dapat langsung dipakai untuk mengoreksi pembacaan buret. Karena itu, kita definisikan **koreksi** sebagai volume hasil kalibrasi dikurangi pembacaan skala, keduanya diukur dari nol. Jika koreksi negatif, volume yang keluar lebih kecil daripada angka pada skala.

Kita dapat menggabungkan dua langkah pada contoh pipet tadi karena semua penimbangan ini dilakukan pada suhu yang sama. Faktor koreksi daya apung kita bagi dengan kerapatan air. Pada 25 °C, faktor konversi dari massa terbaca ke volume adalah $[1+0{,}0012(1/0{,}99705-1/8)]/0{,}99705\approx1{,}0040154$ mL/g. Sebagai contoh, pada tanda 30,00 mL kita memperoleh 29,8680 g × 1,0040154 mL/g ≈ 29,98793 mL. Koreksinya 29,98793 − 30,00 = −0,01207 mL. Dengan mengulangi perhitungan ini untuk tiap tanda, kita memperoleh tabel berikut.

| Pembacaan (mL) | Volume sebenarnya (mL) | Koreksi (mL) |
|---|---|---|
| 10,00 | 10,000 | 0,000 |
| 20,00 | 20,009 | +0,009 |
| 30,00 | 29,988 | −0,012 |
| 40,00 | 39,971 | −0,029 |
| 50,00 | 49,982 | −0,018 |

Tanda 35,00 mL berada tepat di tengah antara 30,00 dan 40,00 mL. Jika kita menganggap koreksi berubah secara linear di sepanjang bagian ini, koreksi di titik tengah sama dengan rata-rata kedua koreksi, yaitu (−0,012 − 0,029)/2 = −0,0205 mL. Cara memperkirakan nilai di antara dua titik yang diketahui ini disebut **interpolasi linear**. Karena pembacaan awal nol, volume terkoreksi adalah 35,00 mL − 0,0205 mL ≈ **34,98 mL**.

**Memahami hasil.** Pada 20 mL koreksinya positif, sedangkan pada 30 mL koreksinya negatif. Perbedaan kecil pada luas penampang tabung sepanjang buret dapat menimbulkan pola ini. Semua penyimpangan pada titik yang diperiksa masih berada dalam ±0,05 mL. Ingat bahwa setiap koreksi dalam tabel berlaku untuk volume yang diukur dari tanda nol. Jika kita mulai menitrasi dari tanda lain, sebagian volume yang dihitung dari nol itu sudah keluar sebelum titrasi dimulai. Itulah sebabnya kita perlu mengoreksi kedua pembacaan, lalu mengurangkan pembacaan awal terkoreksi dari pembacaan akhir terkoreksi.
:::

### Pengaruh suhu

Misalkan kita membuat satu liter larutan encer pada 20 °C, menutup botolnya rapat, lalu menggunakannya pada 30 °C. Jumlah zat di dalam botol tetap sama. Namun, larutan memuai dan jumlah zat terlarut per mililiter kini sedikit berkurang.

Untuk memperkirakan perubahannya, anggap kerapatan larutan sama dengan kerapatan air. Pada 20 °C, massa 1 000 mL larutan adalah 1 000 mL × 0,99820 g/mL = 998,20 g. Pada 30 °C, massa yang sama menempati volume 998,20 g ÷ 0,99565 g/mL ≈ 1 002,6 mL. Karena jumlah mol tetap, molaritasnya menjadi sekitar 1 000/1 002,6 kali semula, atau turun sekitar 0,26 %.

Kapasitas alat gelas juga berubah dari nilai pada suhu acuan, biasanya 20 °C. Untuk kaca borosilikat, perubahan volumenya sekitar 0,001 % per derajat, jauh lebih kecil daripada perubahan volume air di sekitar suhu kamar. Jika diperlukan ketelitian tinggi, usahakan suhu saat pembakuan dan pemakaian larutan berdekatan serta catat keduanya.

::: {.awas}
**Awas: alat ukur kasar untuk pekerjaan teliti**

Dalam pembuatan larutan Na₂CO₃ pada Contoh 1.12, air untuk melarutkan padatan boleh ditakar sekitar 200 mL dengan gelas ukur. Kita masih akan menambahkan air sampai tanda pada labu takar. Sebaliknya, volume akhir 500,0 mL masuk langsung ke perhitungan konsentrasi. Untuk langkah ini, skala perkiraan pada gelas kimia atau erlenmeyer tidak memadai. Pilih alat berdasarkan pengaruh volume tersebut terhadap hasil akhir.
:::

::: {.kuis}
**Kuis cepat 1.13**

Sebuah labu takar 250 mL kelas A dan sebuah pipet 25 mL kelas A dipakai untuk mengencerkan sampel sepuluh kali. Berapa galat relatif paling besar dari masing-masing alat? Alat mana yang menyumbang lebih besar?
:::

## 1.14 Pengeringan, penimbangan, dan buku catatan laboratorium

### Bobot tetap dan pengeringan

Misalkan satu bagian tepung ditimbang segera setelah kemasannya dibuka. Bagian lain dibiarkan di ruangan lembap sebelum ditimbang. Jika tepung menyerap air, bagian kedua akan bertambah massa meskipun jumlah protein di dalamnya tetap. Sebelum membandingkan kadar protein kedua bagian itu, kita perlu menyepakati apakah air ikut dihitung dalam massa pembanding.

Jika metode mensyaratkan pengeringan, panaskan bahan pada suhu dan selama waktu yang ditetapkan. Selanjutnya, dinginkan bahan dalam **desikator**, yaitu wadah tertutup yang berisi zat pengering seperti silika gel atau kalsium klorida anhidrat. Dengan cara ini bahan dapat mencapai suhu ruang tanpa banyak menyerap kembali uap air. Timbang bahan, lalu ulangi satu siklus pengeringan, pendinginan, dan penimbangan.

Setelah setiap siklus, bandingkan massa yang baru saja diperoleh dengan massa pada akhir siklus sebelumnya. Bahan telah mencapai **bobot tetap** jika selisih dua penimbangan berturut-turut tidak melebihi batas yang ditetapkan prosedur, misalnya 0,2 atau 0,3 mg. Jika batasnya 0,3 mg dan massa terakhir turun dari 1,4674 g menjadi 1,4672 g, selisihnya 0,0002 g atau 0,2 mg. Bahan itu sudah memenuhi kriteria meskipun masih mungkin mengandung air yang terikat kuat.

Penafsiran kehilangan massa bergantung pada sifat bahan. Jika komponen lain ikut menguap atau bahan terurai, menyamakan seluruh kehilangan massa dengan air akan memberi kadar air yang terlalu tinggi. Sebaliknya, air yang masih tertahan setelah pengeringan dapat membuat hasil terlalu rendah. Beberapa bahan memerlukan suhu lebih rendah atau pengeringan dalam vakum. Dalam gravimetri, kita kadang justru memijarkan endapan untuk mengubahnya menjadi senyawa stabil dengan komposisi yang diketahui (Bab 7).

### Basis hasil: sebagaimana diterima atau kering

Ambil 100 g bahan yang mengandung 8 g air dan 23 g protein. Jika kita menyertakan air dalam massa pembanding, kadar protein adalah 23 g per 100 g bahan, atau 23 % **sebagaimana diterima**. Jika kita mengeluarkan air dari perhitungan, masih ada 23 g protein dalam 92 g bahan kering. Pada **basis kering**, kadar proteinnya menjadi 23/92 × 100 % = 25 %.

Secara umum, jika fraksi massa air pada bahan semula adalah $w_\text{air}$, bagian yang berupa bahan kering adalah $1-w_\text{air}$. Selama jumlah analit yang diperhitungkan tetap sama, kita dapat mengubah kadar sebagaimana diterima menjadi kadar pada basis kering dengan membaginya dengan fraksi bahan kering.

$$P_\text{kering} = \frac{P_\text{diterima}}{1 - w_\text{air}} \qquad \text{(1.11)}$$

Masukkan kadar air sebagai fraksi, misalnya 0,08 untuk 8 %. Penyebutnya tidak bersatuan. Jadi, jika kadar semula dinyatakan dalam persen, hasilnya juga dalam persen. Jika kadar air nol, kedua cara menyatakan kadar memberikan angka yang sama.

::: {.contoh}
**Contoh 1.23 · Kadar air dan basis kering**

Setelah dikeringkan hingga bobot tetap, massa 1,5034 g tepung turun menjadi 1,4672 g. Bagian lain yang mewakili tepung yang sama dianalisis tanpa pengeringan dan mengandung 18,6 % protein. Anggap seluruh massa yang hilang saat pengeringan berupa air dan kedua bagian mempunyai kadar air awal yang sama. Hitung (a) persentase air pada tepung semula dan (b) kadar protein pada basis kering.

**Perkiraan.** Tepung kehilangan sekitar 0,04 g air dari massa awal 1,5 g, atau hanya beberapa persen. Massa protein tetap, sedangkan massa tepung yang menjadi pembanding sedikit berkurang. Jadi, kadar protein pada basis kering seharusnya sedikit lebih tinggi.

**Penyelesaian.** (a) Massa air yang hilang adalah 1,5034 g − 1,4672 g = 0,0362 g. Karena kita mencari kadar air tepung semula, massa pembandingnya adalah massa sebelum pengeringan.

$$w_\text{air}=\frac{0{,}0362\ \text{g}}{1{,}5034\ \text{g}}\approx0{,}02408.$$

Jadi, kadar air tepung sebesar 2,41 % massa.

(b) Dari setiap gram tepung semula, sekitar 1 − 0,02408 = 0,97592 g berupa bahan kering. Karena kedua bagian tepung mempunyai kadar air awal yang sama, fraksi bahan kering ini juga berlaku untuk bagian yang kita gunakan dalam analisis protein. Agar massa protein kini dibandingkan dengan massa bahan kering saja, kita bagi kadar protein semula dengan fraksi bahan kering sesuai persamaan (1.11).

$$P_\text{kering}=\frac{18{,}6\,\%}{0{,}97592}\approx19{,}1\,\%.$$

**Memahami hasil.** Dalam 100 g tepung yang kita terima terdapat sekitar 18,6 g protein dan 97,59 g bahan kering. Untuk memperoleh 100 g bahan kering, kita perlu mengambil sedikit lebih banyak tepung dari kemasannya. Massa protein dalam porsi yang lebih besar itu pun bertambah. Nilai 19,1 % sesuai dengan perkiraan itu. Untuk mengetahui berapa gram protein yang diperoleh dari satu kemasan tepung, gunakan kadar sebagaimana diterima. Untuk membandingkan tepung yang kadar airnya berbeda, gunakan kadar pada basis kering.
:::

### Buku catatan laboratorium

Bayangkan kamu menemukan angka “19,1 % protein” di halaman terakhir laporan. Untuk memeriksanya, kamu perlu mengetahui bagian tepung yang dianalisis, dua hasil penimbangan, serta dasar pelaporan kadar protein. **Buku catatan laboratorium** memungkinkan orang lain menelusuri angka akhir itu kembali sampai ke pengamatan awal. Untuk catatan di atas kertas, gunakan kebiasaan berikut.

1. Gunakan buku berjilid dengan halaman bernomor. Pertahankan semua halaman, termasuk halaman percobaan yang perlu diulang.
2. Catat hasil dengan tinta segera setelah diperoleh. Salinan dari kertas lepas dapat kehilangan angka, satuan, atau tanda desimal.
3. Cantumkan tanggal, identitas sampel, tujuan, dan langkah kerja atau rujukan prosedurnya. Jika dua bagian tepung digunakan untuk penentuan berbeda, beri masing-masing identitas yang dapat ditelusuri ke sampel asal.
4. Jika salah menulis, coret satu kali agar catatan awal tetap terbaca. Tuliskan nilai pengganti, alasan perubahan, tanggal, dan paraf sesuai aturan laboratorium.
5. Sertakan satuan dan identitas alat. Untuk titrasi, simpan pembacaan buret awal dan akhir agar volume terpakai serta koreksi masing-masing pembacaan dapat diperiksa kembali.
6. Tunjukkan cara menghitung hasil dan catat pengamatan yang mungkin memengaruhinya. Misalnya, catatan bahwa ujung buret sempat berisi gelembung dapat membantu menjelaskan mengapa satu titrasi memerlukan volume lebih besar.

Untuk Contoh 1.23, catatan perhitungan dapat disusun seperti berikut. Tambahkan tanggal, identitas sampel dan alat yang sebenarnya, serta riwayat tiap siklus pengeringan ketika melakukan percobaan.

| Bagian tepung | Data yang dicatat | Hasil yang diturunkan |
|---|---|---|
| A, penentuan air | Massa awal 1,5034 g dan massa tetap 1,4672 g | Kehilangan massa 0,0362 g, setara dengan 2,41 % air berdasarkan asumsi soal |
| B, penentuan protein | Kadar protein 18,6 % sebagaimana diterima | Dengan fraksi kering bagian A, kadar protein menjadi 19,1 % pada basis kering |

Dalam buku catatan elektronik, simpan data asli beserta riwayat perubahan. Pembaca perlu dapat membedakan hasil yang diperoleh langsung dari alat, nilai yang dihitung, dan asumsi yang menghubungkan keduanya.

::: {.kuis}
**Kuis cepat 1.14**

Sebuah sampel pupuk mengandung 3,5 % air dan 45,2 % nitrogen pada basis sebagaimana diterima. Berapa kadar nitrogen pada basis kering? Apakah masuk akal bila nilainya melebihi 46,6 % (kadar nitrogen urea murni)?
:::

## Menuju bab berikutnya

Pada awal bab, kita mengikuti Patterson yang ingin mengetahui berapa banyak timbal dalam butiran mineral. Sekarang kita dapat membayangkan dua larutan di meja kerjanya. Larutan pertama berasal dari mineral yang telah diolah. Larutan kedua, blangko prosedur, mengalami perlakuan yang sama tanpa mineral. Ketika timbal juga terdeteksi dalam blangko, Patterson memperoleh alasan untuk memeriksa pereaksi, wadah, dan udara di ruang kerja.

Ada persoalan yang masih tersisa meskipun sumber pencemaran sudah dikendalikan. Andaikan hari ini blangko memberi sinyal sedikit lebih besar daripada kemarin. Untuk sinyal sampel yang sama, mengurangkan sinyal blangko yang lebih besar akan membuat kadar timbal yang kita hitung hari ini sedikit lebih rendah. Semakin kecil sumbangan timbal dari mineral, semakin besar pengaruh perubahan itu terhadap kadar yang kita laporkan.

Persoalan yang sama muncul pada bijih besi dalam Contoh 1.16. Kita memperoleh kadar besi 35,24 %. Jika analis lain melaporkan 35,41 % untuk bahan yang sama, selisihnya 0,17 poin persentase. Untuk menilai apakah selisih itu lebih besar daripada variasi yang lazim terjadi saat analisis diulang, kita perlu mengetahui **ketidakpastian** kedua hasil. Di Bab 2 kita akan menggunakan data pengulangan dan menelusuri bagaimana ketidakpastian penimbangan, pemipetan, serta pembacaan buret memengaruhi kadar akhir.
