## 17.5 Pemisahan berdasarkan ukuran: dialisis dan eksklusi ukuran

Misalkan kita perlu membuang NaCl dari larutan protein. Dari subbab sebelumnya, kita mungkin terpikir untuk melewatkan larutan itu melalui unggun campuran. Namun, protein juga mempunyai gugus yang dapat bermuatan. Kalau protein ikut terikat, kita justru kehilangan zat yang hendak kita pelajari. Untunglah, ada perbedaan lain yang jauh lebih mudah kita manfaatkan. Dibandingkan dengan ion Na⁺ dan Cl⁻, molekul protein umumnya jauh lebih besar. Jika muatan tidak dapat diandalkan, ukuranlah yang kita pakai sebagai pembeda.

Pada **dialisis**, larutan protein dimasukkan ke dalam kantong bermembran semipermeabel, misalnya dari selulosa terregenerasi. Kantong itu direndam dalam penyangga yang mula-mula bebas NaCl. Melalui pori membran, ion garam dapat berpindah ke penyangga di luar kantong, sedangkan protein yang cukup besar tetap di dalam. Gula sederhana dan urea juga dapat melintasi banyak membran dialisis.

Untuk memilih membran kita sering melihat angka seperti 10 kDa pada kemasannya. Angka itu menyatakan **batas massa molekul nominal** (*molecular weight cut-off*, MWCO) yang ditetapkan dengan zat uji dan kondisi tertentu. Pada salah satu cara penetapannya, sekitar 90 % zat uji dengan massa tersebut tertahan. Molekul lain yang massanya sama tetapi bentuknya lebih memanjang belum tentu menunjukkan penahanan yang sama. Karena itu, kita perlu memeriksa cara produsen menetapkan MWCO dan menguji perolehan protein yang kita minati. Sebagai patokan awal, banyak analis memilih MWCO yang jauh di bawah massa protein yang hendak ditahan.

Pada awal dialisis, garam berdifusi keluar dengan cepat karena perbedaan konsentrasinya besar. Semakin banyak garam terkumpul di luar, semakin kecil perpindahan bersihnya karena sebagian garam juga berdifusi kembali ke dalam kantong. Dalam model paling sederhana, volume tetap, garam tidak terikat, dan pengaruh muatan protein dapat diabaikan. Pada kesetimbangan, garam terbagi merata dalam gabungan volume di dalam dan di luar kantong.

Misalkan volume sampel *V*s dan volume penyangga di luar *V*d. Sebelum dialisis, jumlah garam adalah *c*₀*V*s. Sesudah setimbang, jumlah yang sama tersebar dalam volume *V*s + *V*d. Maka konsentrasi dalam kantong tinggal *c*₀*V*s/(*V*s + *V*d). Ketika penyangga luar kita buang, garam yang sudah keluar ikut terbuang. Penyangga segar kemudian mengurangi konsentrasi yang tersisa dengan faktor yang sama. Seperti pada ekstraksi berulang di Bab 16, setiap tahap dimulai dengan zat yang tersisa dari tahap sebelumnya, sehingga fraksi sisa setiap tahap dikalikan.

Kita juga dapat memisahkan protein dari garam tanpa menunggu keduanya setimbang di dalam dan di luar kantong. Pada **kromatografi eksklusi ukuran** (*size-exclusion chromatography*, SEC), yang juga dikenal sebagai filtrasi gel atau permeasi gel, sampel mengalir di antara butiran berpori. Perhatikan dua lintasan pada Gambar 17.3. Molekul besar yang tidak dapat memasuki pori hanya menjelajahi cairan di antara butiran. Volume cairan ini kita sebut *V*₀. Sementara itu, molekul kecil dapat berdifusi masuk dan keluar dari pori sehingga menjelajahi volume cairan tambahan, paling banyak sebesar *V*i.

Jika molekul hanya dapat menjangkau separuh volume cairan pori, tambahan itu menjadi ½*V*i. Secara umum, kita sebut fraksi yang terjangkau sebagai *K*SEC. Dengan mengabaikan interaksi lain dan mengoreksi volume di luar unggun, volume elusi *V*e pada pusat pita adalah

$$V_\text{e} = V_0 + K_\text{SEC}\,V_\text{i}, \qquad 0 \le K_\text{SEC} \le 1 \qquad \text{(17.5)}$$

Ketika *K*SEC = 0, puncak muncul pada *V*₀. Ketika *K*SEC = 1, puncak muncul pada *V*₀ + *V*i. Dengan demikian, justru molekul yang paling besar dapat keluar lebih dahulu. Molekul itu tidak perlu bergerak lebih cepat di dalam cairan. Volume cairan yang sempat dijelajahinya lebih kecil. Molekul kecil seolah-olah mengambil jalan memutar melalui setiap pori yang dilewatinya, sedangkan molekul besar terpaksa mengambil jalan pintas di antara butiran.

![Gambar 17.3 Molekul besar yang sepenuhnya tertolak dari pori keluar lebih awal. Molekul kecil yang menjangkau seluruh cairan pori keluar mendekati V₀ + Vᵢ. Kromatogram skematis ini mengandaikan tidak ada adsorpsi.](fig/eksklusi.png)

Kedua batas ini juga membantu kita membaca kromatogram yang tidak sesuai dugaan. Bila pusat pita keluar setelah *V*₀ + *V*i, penjelasan bahwa molekulnya sangat kecil sudah tidak memadai. Sekecil apa pun molekul itu, molekul tersebut tidak dapat memasuki lebih dari seluruh volume pori. Kita perlu memeriksa penaksiran volume kolom dan kemungkinan adanya tarikan elektrostatik atau adsorpsi pada bahan pengisi. Keterlambatan seperti itu menandakan bahwa kolom tidak lagi memilah berdasarkan ukuran saja.

::: {.contoh}
**Contoh 17.10 · Membuang garam dari larutan protein**

(a) Sebanyak 5,0 mL larutan protein dalam NaCl 0,50 M didialisis terhadap 500 mL penyangga bebas NaCl sampai setimbang, lalu penyangga diganti dua kali lagi. Berapa [NaCl] akhir di dalam kantong? Bandingkan dengan satu kali dialisis terhadap 1500 mL. (b) Larutan yang sama dapat juga dihilangkan garamnya dengan kolom eksklusi ukuran (*V*₀ = 8,0 mL, *V*i = 12,0 mL). Pada volume berapa protein (*K*SEC = 0) dan NaCl (*K*SEC = 1) keluar?

**Rencana.** Penyangga pertama memberi satu tahap dialisis. Sesudah dua kali penggantian, ada tiga tahap yang masing-masing kita biarkan mencapai kesetimbangan. Untuk SEC, kita ikuti kedua batas volume yang baru saja kita tentukan.

**Perkiraan.** (a) Setiap kali, NaCl diencerkan sekitar seratus kali: tiga kali menghasilkan sekitar 10⁻⁶ dari semula, sekitar 0,5 µM. Satu kali dengan 1500 mL hanya sekitar 300 kali. (b) Protein di 8 mL, garam di 20 mL.

**Penyelesaian.** (a) Pada setiap tahap, bagian garam yang tertinggal adalah 5,0/(5,0 + 500) = 1/101. Setelah tahap pertama, konsentrasi dalam kantong 0,50/101 = 4,95 × 10⁻³ M. Setelah tahap kedua nilainya tinggal 4,90 × 10⁻⁵ M. Pada akhir tahap ketiga kita peroleh 0,50/101³ = **4,9 × 10⁻⁷ M**.

Jika seluruh 1.500 mL dipakai sekaligus, konsentrasi akhirnya 0,50 × 5,0/1.505 = **1,7 × 10⁻³ M**. Konsentrasi ini sekitar 3.400 kali konsentrasi setelah tiga tahap tadi.

(b) Protein tidak memasuki pori sehingga pusat pitanya keluar pada **8,0 mL**. Garam menjangkau seluruh cairan pori sehingga pusat pitanya keluar pada 8,0 + 12,0 = **20,0 mL**.

**Memahami hasil.** Kedua cara dialisis menghabiskan volume penyangga yang sama. Keuntungan membagi penyangga muncul saat kita membuang bagian pertama. Pada saat itu 100 dari setiap 101 bagian garam sudah ikut terbuang, sehingga penyangga berikutnya hanya perlu menerima sebagian dari sisa yang sangat kecil. Setiap kali penyangga diganti, perbedaan konsentrasi garam di kedua sisi membran kembali membesar sehingga garam kembali berdifusi keluar. Keuntungan ini perlu kita timbang dengan waktu yang diperlukan untuk mencapai kesetimbangan tiga kali. Prinsipnya sama dengan ekstraksi berulang: beberapa porsi kecil lebih efektif daripada satu porsi besar dengan volume total yang sama.

Pada SEC, kita dapat segera menampung fraksi di sekitar 8 mL. Pemisahan selesai dalam satu kali aliran, tanpa menunggu kesetimbangan berulang. Berapa banyak yang boleh kita tampung sebelum garam ikut masuk bergantung pada lebar kedua pita. Fraksi yang lebih lebar dapat meningkatkan perolehan protein, tetapi juga memperbesar volume sampel dan mungkin membawa sebagian garam.
:::

Bila hasil dialisis berbeda dari hitungan, pertama-tama periksa apakah setiap tahap sudah cukup lama. Pada volume tetap, kantong yang pipih memberi luas perpindahan lebih besar daripada kantong yang menggembung. Pengadukan di luar kantong juga membantu membawa garam menjauhi permukaan. Dalam model dua ruang yang tercampur baik, selisih konsentrasi berkurang secara eksponensial. Karena itu, bagian akhir pendekatan ke kesetimbangan terasa jauh lebih lambat daripada bagian awal. Waktu untuk menutup separuh selisih yang tersisa selalu sama, sehingga menutup selisih terakhir yang kecil tetap memerlukan waktu yang panjang.

Bahkan sesudah setimbang, konsentrasi setiap ion belum tentu sama di kedua sisi. Jika protein bermuatan negatif tertahan di dalam kantong, cairan di sana memerlukan kelebihan kation agar tetap netral. Akibatnya, pada larutan NaCl sederhana, konsentrasi Na⁺ di dalam lebih tinggi dan konsentrasi Cl⁻ lebih rendah daripada di luar. Membran tidak menahan Na⁺ maupun Cl⁻, tetapi protein yang tertahan memaksa kedua ion terbagi tidak merata. Perbedaan ini disebut **efek Donnan**. Ketika kadar garam luar sangat rendah, muatan protein menjadi penting dibandingkan dengan muatan ion yang bergerak. Pada keadaan itu pH, kekuatan ion, bahkan volume cairan dalam kantong dapat berubah. Kita akan menghitung pembagian ion seperti ini di subbab 17.9.

Mari kembali ke kolom SEC. Untuk membuang garam, kita sengaja memilih pori yang sama sekali tidak dapat dimasuki protein. Jika dua protein hendak dibedakan, pilihan itu justru membuat keduanya keluar bersama pada *V*₀. Kita perlu memilih gel yang sebagian porinya dapat dimasuki salah satu protein lebih leluasa daripada protein lainnya. Di dalam rentang pemisahan seperti ini, grafik logaritma desimal massa molar terhadap *K*SEC sering mendekati garis lurus. Dengan *M* menyatakan nilai numerik massa molar dalam g/mol, intersep *a*, dan kemiringan −*b*, kita tulis

$$\log M = a - b\,K_\text{SEC} \qquad \text{(17.6)}$$

Tetapan *a* dan *b* ditentukan dari baku. Satu hal harus diingat: yang sebenarnya dipilah kolom adalah **ukuran** molekul dalam larutan (volume hidrodinamik), bukan massanya. Protein globular yang padat dan protein yang memanjang dengan massa sama keluar pada volume berbeda; polistirena dan polimer lain dengan massa sama pun begitu. Karena itu, massa molar dari SEC hanya tepercaya bila bakunya berbentuk sama dengan sampel.

Pada 1967, Benoit dan rekan-rekannya mengamati bahwa banyak polimer berbeda jatuh pada satu kurva bila yang digambarkan adalah log([η]*M*). Hasil kali viskositas intrinsik dan massa molar ini sebanding dengan volume hidrodinamik. Pengamatan itu melahirkan **kalibrasi universal**: kolom dikalibrasi dengan satu jenis baku, lalu dipakai untuk polimer lain yang viskositasnya diukur.

::: {.contoh}
**Contoh 17.11 · Menaksir massa molar protein dengan SEC**

Kolom SEC dengan *V*₀ = 8,0 mL dan *V*i = 12,0 mL dikalibrasi dengan dua baku protein globular: imunoglobulin G (150 kDa) keluar pada 11,0 mL dan ribonuklease A (13,7 kDa) pada 15,8 mL. Protein yang belum dikenal keluar pada 13,4 mL. Taksir massa molarnya.

**Rencana.** Dengan persamaan (17.5) kita hitung bagian volume pori yang dapat dimasuki masing-masing baku. Dari kedua titik ini kita tentukan garis kalibrasi pada persamaan (17.6). Kita kemudian gunakan letak puncak sampel untuk membaca massa molarnya pada garis tersebut.

**Perkiraan.** Volume 13,4 mL terletak tepat di tengah 11,0 dan 15,8 mL. Karena kalibrasinya logaritmik, *M* sampel kira-kira rata-rata geometrik kedua baku: √(150 × 13,7) ≈ 45 kDa.

**Penyelesaian.** Untuk imunoglobulin G, *K*SEC = (11,0 − 8,0)/12,0 = 0,25. Untuk ribonuklease A kita peroleh (15,8 − 8,0)/12,0 = 0,65. Jadi, *b* = (log 150 000 − log 13 700)/(0,65 − 0,25) ≈ 2,598 dan *a* ≈ 5,826. Tanda kemiringan garisnya negatif karena protein yang lebih kecil memasuki lebih banyak pori.

Untuk sampel, *K*SEC = (13,4 − 8,0)/12,0 = 0,45. Dengan menyimpan angka sebelum pembulatan, kita peroleh log *M* ≈ 4,6564 atau massa molar sekitar **4,53 × 10⁴ g/mol**. Massa molekul yang bersesuaian sekitar **45 kDa**.

**Memahami hasil.** Karena 0,45 tepat di tengah kedua nilai baku, log *M* sampel juga tepat di tengah kedua logaritma. Kita dapat memeriksanya tanpa menyusun persamaan garis. Akar dari 150 × 13,7 adalah 45,3, sesuai dengan taksiran dalam kDa. Rata-rata aritmetika 81,85 kDa akan menempatkan sampel terlalu dekat dengan baku besar pada skala logaritmik.

Ketelitian membaca volume pun berpengaruh. Pergeseran 0,1 mL mengubah *K*SEC sebesar 0,1/12,0 ≈ 0,0083 dan log *M* sebesar 2,598 × 0,0083 ≈ 0,022. Faktor 10⁰·⁰²² ≈ 1,05 berarti pergeseran massa sekitar 5 %. Kesalahan karena bentuk baku yang tidak sesuai dapat lebih besar lagi. Protein memanjang dapat tampak terlalu berat pada kalibrasi protein globular. Untuk membedakan pengaruh bentuk dari penggabungan beberapa molekul, kita dapat membandingkan SEC dengan spektrometri massa atau dengan taksiran massa subunit dari elektroforesis SDS.
:::

::: {.kuis}
**Kuis cepat 17.5**

(a) Suatu protein keluar dari kolom pada *V*e = 14,0 mL (dengan *V*₀ dan *V*i seperti Contoh 17.10). Berapa *K*SEC-nya? (b) Mengapa dialisis protein dalam air murni (tanpa garam penyangga) dapat menyebabkan sebagian protein mengendap?
:::

## 17.6 Membran: jenis dan gaya dorong

Pada dialisis, kita mengikuti perjalanan garam menembus membran. Dalam penyaringan dengan tekanan, yang paling mudah kita ukur justru volume cairan yang menetes di sisi seberang. Cairan yang datang kita sebut **umpan**, yang menembus membran disebut **permeat**, dan yang tertinggal di sisi umpan disebut **retentat**. Jika zat terlarut tertahan, retentat makin pekat sehingga sering disebut konsentrat. Bergantung pada tujuan, yang kita simpan dapat berupa permeat (air bersih) atau retentat (protein yang dipekatkan).

Sebelum membandingkan membran, perhatikan apa yang mendorong perpindahan dan apa yang menghambat zat tertentu. Pada tabel berikut, kisaran tekanan dan ukuran hanya memberi gambaran umum. Batas antarmetode dapat bertumpang tindih, dan beberapa jenis membran lebih tepat dijelaskan melalui muatan atau kelarutan zat di dalamnya.

| Proses | Gaya dorong | Zat yang cenderung tertahan | Pori atau lapisan pemisah |
|---|---|---|---|
| Mikrofiltrasi | tekanan, 0,1–2 bar | partikel, bakteri | 0,1–10 µm |
| Ultrafiltrasi | tekanan, 1–10 bar | protein besar dan koloid | 2–100 nm |
| Nanofiltrasi | tekanan, 5–20 bar | banyak garam multivalen dan molekul organik tertentu | sekitar 1 nm |
| Osmosis balik | tekanan, 10–80 bar | sebagian besar garam | lapisan rapat |
| Dialisis | perbedaan konsentrasi | makromolekul | 1–10 nm |
| Elektrodialisis | beda potensial listrik | ion yang tandanya sama dengan muatan tetap membran | membran penukar ion |
| Pemisahan gas | perbedaan tekanan parsial | gas yang larut dan berdifusi lambat | tanpa pori tetap |

Membran dapat bersifat **simetris** (struktur sama di seluruh tebal) atau **asimetris**: lapisan tipis yang selektif setebal 0,1–1 µm di atas lapisan penyangga berpori yang tebal. Lapisan tipis itulah yang memisahkan; lapisan penyangga hanya memberi kekuatan mekanis agar lapisan tipis itu tidak robek oleh tekanan. Membran osmosis balik modern adalah **komposit film tipis**: lapisan poliamida setebal sekitar 0,2 µm di atas polisulfon berpori.

Agar dua membran yang luasnya berbeda dapat dibandingkan, volume permeat kita bagi dengan luas aktif dan waktu pengumpulan. Hasilnya disebut **fluks** *J*, lazim dinyatakan dalam liter per meter persegi per jam (L m⁻² h⁻¹ atau LMH). Jika selisih tekanan hidraulik antara sisi umpan dan permeat adalah Δ*P*, sebagian dorongan itu harus mengimbangi kecenderungan air bergerak ke sisi yang lebih pekat. Kita nyatakan hambatan osmotik efektif tersebut sebagai Δπ. Dengan *L*p menyatakan permeansi hidraulik membran dalam LMH per bar, bentuk linear hubungan ini adalah

$$J = L_\text{p}\,(\Delta P - \Delta\pi) \qquad \text{(17.7)}$$

Untuk membran yang hampir sepenuhnya menahan garam, Δπ dapat didekati dengan selisih tekanan osmotik kedua larutan. Jika suatu garam mudah lewat, sumbangan efektifnya lebih kecil. Itu sebabnya garam terlarut yang mudah melewati mikrofilter hanya sedikit menghambat aliran air. Hanya zat yang benar-benar ditahan membran yang menimbulkan perbedaan tekanan osmotik di kedua sisi. Pada ultrafiltrasi larutan protein encer kita juga sering mengabaikan Δπ, tetapi pendekatan ini perlu ditinjau kembali setelah protein terkumpul di permukaan.

Fluks memberi tahu kita seberapa cepat gelas penampung terisi. Untuk mengetahui apakah cairan yang tertampung memenuhi tujuan pemisahan, kita perlu mengukur kadar zat di dalamnya. Jika konsentrasi zat dalam permeat *c*p dan dalam umpan *c*f, nisbah *c*p/*c*f menyatakan konsentrasi relatif yang lolos. Selisihnya dari satu disebut **rejeksi** terhadap zat itu. Rejeksi 1 berarti zat tertahan seluruhnya, sedangkan rejeksi 0 berarti zat lewat bebas seperti pelarutnya.

$$R = 1 - \frac{c_\text{p}}{c_\text{f}}$$

Misalnya, *R* = 0,90 berarti kadar zat dalam permeat sepersepuluh kadar dalam umpan. Untuk menentukan berapa miligram zat yang lolos, kita masih harus mengetahui volume permeat. Perbedaan antara nisbah konsentrasi dan perolehan massa ini akan kita gunakan pada subbab 17.7.

::: {.contoh}
**Contoh 17.12 · Fluks dan rejeksi**

Dalam uji laboratorium, membran nanofiltrasi seluas 50 cm² menghasilkan 120 mL permeat dalam 30 menit. Umpan mengandung sulfat 200 mg/L; permeat 12 mg/L. Hitung fluks dalam LMH dan rejeksi sulfat.

**Rencana.** Untuk menghitung fluks, kita ubah 50 cm² menjadi 50/10.000 = 0,0050 m² dan 30 menit menjadi 0,50 jam. Untuk rejeksi, kedua kadar sulfat sudah dinyatakan dalam satuan yang sama sehingga dapat langsung dibandingkan.

**Perkiraan.** 0,12 L dalam setengah jam dari 0,005 m²: 0,24 L/h dibagi 0,005 ≈ 50 LMH. Rejeksi sekitar 94 %.

**Penyelesaian.** *J* = 0,120 L/(0,0050 m² × 0,50 h) = **48 L m⁻² h⁻¹**. *R* = 1 − 12/200 = **0,94** (94 %).

**Memahami hasil.** Setiap liter permeat mengandung 6 % dari banyaknya sulfat dalam satu liter umpan. Dalam 120 mL yang benar-benar kita tampung ada 12 mg/L × 0,120 L = 1,44 mg sulfat. Kita belum dapat menyatakan berapa persen dari seluruh massa sulfat awal yang lolos karena volume awal tidak diberikan. Rejeksi adalah nisbah konsentrasi, bukan nisbah massa.

Angka 94 % tadi diperoleh dengan mengambil sampel dari bagian umpan yang tercampur baik. Kita menyebutnya **rejeksi semu** atau rejeksi teramati. Untuk mengetahui **rejeksi sejati** pada antarmuka, kita perlu membandingkan kadar permeat dengan kadar larutan tepat di permukaan membran. Kedua kadar itu tidak selalu sama, seperti yang akan kita lihat berikut ini.
:::

Selama air mengalir ke arah membran, air membawa serta sulfat. Karena hanya sebagian kecil sulfat yang menembus membran, konsentrasinya di dekat permukaan meningkat. Perbedaan konsentrasi ini mendorong sulfat berdifusi kembali ke bagian umpan yang lebih encer. Terbentuklah lapisan dengan konsentrasi yang berubah sepanjang jaraknya dari permukaan. Gejala ini disebut **polarisasi konsentrasi**. Membran sebenarnya "melihat" larutan yang lebih pekat daripada larutan yang kita ambil dari tangki.

Dalam **model film**, kita anggap lapisan itu setebal δ dengan koefisien difusi *D* tetap. Ambil koordinat *s* dari larutan yang tercampur baik menuju permukaan. Di setiap bidang dalam lapisan, aliran membawa zat sebesar *Jc* per satuan luas per waktu, sementara difusi mengembalikan sebesar $D\,dc/ds$. Pada keadaan tunak selisih keduanya harus sama dengan laju zat yang keluar bersama permeat, yaitu *Jc*p. Hanya bila *c*p = 0 kedua laju itu tepat berimbang.

Dengan memindahkan suku *Jc*p ke kiri, kita peroleh $dc/(c-c_\mathrm p)=(J/D)\,ds$. Kita jumlahkan perubahan kecil ini dari konsentrasi larutan induk *c*b sampai konsentrasi permukaan *c*m. Integral ruas kiri memberi logaritma alami nisbah kedua selisih konsentrasi. Ruas kanan memberi *J*δ/*D*. Jika *k* = *D*/δ menyatakan koefisien perpindahan massa, mengambil eksponensial kedua ruas menghasilkan

$$\frac{c_\text{m} - c_\text{p}}{c_\text{b} - c_\text{p}} = \exp\!\left(\frac{J}{k}\right) \qquad \text{(17.8)}$$

Karena *J* dibagi *k* di dalam eksponen, keduanya harus dinyatakan dalam satuan kecepatan yang sama. Misalnya, 1 L yang tersebar pada 1 m² membentuk lapisan setebal 0,001 m. Jadi, untuk mengubah LMH menjadi m/s, kita kalikan dengan 0,001 lalu kita bagi dengan 3.600. Pada *k* tetap, menggandakan fluks menguadratkan faktor pada ruas kanan. Sebaliknya, aliran silang yang lebih deras dapat menipiskan lapisan batas sehingga *k* naik dan faktor itu mendekati satu. Itulah sebabnya alat membran industri hampir selalu mengalirkan umpan sejajar permukaan, bukan tegak lurus seperti pada penyaringan biasa.

::: {.contoh}
**Contoh 17.13 · Rejeksi sejati di balik rejeksi semu**

Pada uji Contoh 17.12 (fluks 48 LMH, sulfat 200 mg/L di umpan dan 12 mg/L di permeat), koefisien perpindahan massa sel uji diperkirakan 2,0 × 10⁻⁵ m/s. Hitung konsentrasi sulfat di permukaan membran dan rejeksi sejatinya.

**Rencana.** Ubah fluks ke m/s agar satuannya sama dengan *k*, hitung faktor eksponensial, lalu selesaikan persamaan (17.8) untuk *c*m.

**Perkiraan.** Fluks 48 L m⁻² h⁻¹ sama dengan 0,048 m/h atau sekitar 1,3 × 10⁻⁵ m/s. Jadi, *J*/*k* ≈ 0,67 dan e⁰·⁶⁷ ≈ 2. Kadar di permukaan diperkirakan hampir dua kali kadar dalam umpan.

**Penyelesaian.** Fluks 48 LMH setara dengan 0,048/3.600 = 1,333 × 10⁻⁵ m/s. Ketika nilai ini kita bagi dengan *k* = 2,0 × 10⁻⁵ m/s, kita peroleh *J*/*k* = 0,6667. Faktor polarisasinya exp(0,6667) ≈ 1,948.

Selisih kadar dalam umpan dan permeat adalah 200 − 12 = 188 mg/L. Di permukaan membran, selisih itu menjadi 188 × 1,948 ≈ 366 mg/L. Dengan menambahkan kembali kadar permeat, kita peroleh *c*m = 12 + 366 = **378 mg/L**. Rejeksi sejatinya 1 − 12/378 ≈ **0,968**.

**Memahami hasil.** Perhatikan bahwa pembilang dalam kedua hitungan tetap 12 mg/L. Yang berubah hanya larutan pembandingnya. Dibandingkan dengan 200 mg/L di bagian umpan yang tercampur, kadarnya 6 %. Dibandingkan dengan 378 mg/L tepat di permukaan, kadarnya tinggal 3,2 %. Jika kita ingin menilai seberapa jauh kadar sulfat turun dari umpan ke permeat, gunakan konsentrasi dalam umpan yang tercampur. Jika kita ingin menilai kemampuan membran menahan sulfat yang sampai ke permukaannya, gunakan konsentrasi tepat di permukaan itu.

Untuk memperkirakan kemungkinan terbentuknya kerak, justru kadar setempat yang kita perlukan. Jika Ca²⁺ juga terkumpul di permukaan, hasil kali keaktifan Ca²⁺ dan SO₄²⁻ di sana dapat melampaui hasil kali kelarutan CaSO₄ meskipun larutan yang kita ambil dari tangki masih belum jenuh.
:::

::: {.kuis}
**Kuis cepat 17.6**

(a) Bila tekanan dinaikkan dua kali pada ultrafiltrasi dengan Δπ ≈ 0, bagaimana fluks berubah menurut persamaan (17.7)? Mengapa dalam praktik kenaikannya lebih kecil? (b) Mengapa membran asimetris dibuat dengan lapisan selektif yang sangat tipis?
:::

## 17.7 Mikrofiltrasi, ultrafiltrasi, dan nanofiltrasi

**Mikrofiltrasi** (MF) sering menjadi tahap pertama ketika kita menyiapkan sampel air. Jika sebagian besi melekat pada partikel lempung, kadar besi yang terukur sesudah penyaringan dapat lebih rendah daripada kadar dalam sampel utuh. Dalam banyak metode analisis air, besi yang lolos membran 0,45 µm dilaporkan sebagai besi terlarut. Istilah ini menjelaskan cara kita memperoleh fraksi tersebut. Koloid kecil dapat ikut lolos, sedangkan sebagian besi yang semula larut dapat teradsorpsi pada membran. Seperti pada penetapan lemak kasar di Bab 16, prosedur ikut menentukan arti hasil pengukuran.

Kalau yang perlu kita pisahkan dari garam adalah makromolekul yang masih lolos mikrofilter, kita beralih ke **ultrafiltrasi** (UF). Pada pemekatan protein, pelarut bersama sebagian besar garam sederhana keluar sebagai permeat. Protein yang tertinggal menempati volume yang makin kecil. Di laboratorium, perubahan volume ini mudah diikuti pada tabung ultrafiltrasi. Dalam skala lebih besar, prinsip serupa dipakai untuk memekatkan protein whey dan menjernihkan sari buah.

Misalkan kita memekatkan satu sampel dari volume *V*₀ menjadi *V* tanpa menambah pelarut. Konsentrasi awalnya *c*₀. Retentat selalu tercampur baik sehingga pada setiap saat konsentrasinya *c* menjadi pembanding untuk menghitung rejeksi. Jika *R* tetap, konsentrasi dalam tetes permeat yang keluar saat itu adalah (1 − *R*)*c*. Rejeksi kita kaitkan dengan konsentrasi saat itu, bukan dengan konsentrasi awal. Meskipun *R* tetap, tetes terakhir bisa membawa lebih banyak protein daripada tetes pertama karena *c* terus naik.

Ketika volume retentat berubah sebesar *dV* yang bernilai negatif, volume permeat yang terkumpul adalah −*dV*. Perubahan massa zat dalam retentat sama dengan negatif massa yang terbawa tetesan itu. Dengan mengabaikan adsorpsi dan penguraian, neraca kita menjadi

$$d(cV)=(1-R)c\,dV,\qquad V\,dc+c\,dV=(1-R)c\,dV.$$

Sesudah mengurangi kedua ruas dengan *c dV*, kita mendapatkan $dc/c=-R\,dV/V$. Integrasi dari keadaan awal ke keadaan akhir memberi $\ln(c_\mathrm r/c_0)=R\ln(V_0/V)$. Untuk memperoleh bagian massa yang masih tersisa, kalikan nisbah konsentrasi dengan *V*/*V*₀. Dengan demikian,

$$c_\text{r} = c_0\left(\frac{V_0}{V}\right)^R \qquad \text{dan perolehan} = \left(\frac{V}{V_0}\right)^{1-R} \qquad \text{(17.9)}$$

Ujilah kedua batasnya. Jika *R* = 1, seluruh zat tertahan dan konsentrasinya naik sebesar faktor pemekatan volume. Jika *R* = 0, kadar dalam setiap tetes yang keluar sama dengan kadar di dalam tabung. Konsentrasi yang tertinggal tidak berubah, tetapi massanya turun sebanding dengan volumenya. Kedua batas ini sesuai dengan akal sehat, sehingga kita lebih percaya pada bentuk umum persamaan (17.9).

Untuk memisahkan garam satu dari yang lain, kita dapat memakai **nanofiltrasi** (NF). Pada banyak membran NF, garam seperti MgSO₄ lebih kuat tertahan daripada NaCl. Selain ukuran ion terhidrasi, muatan lapisan pemisah ikut berperan. Contohnya, permukaan negatif cenderung menolak SO₄²⁻ lebih kuat daripada Cl⁻. Karena permeat tetap harus hampir netral secara listrik, penolakan anion sekaligus membatasi perpindahan kation pasangannya. Itulah sebabnya rejeksi Ca²⁺ dalam larutan CaCl₂ belum tentu sama dengan rejeksinya dalam campuran yang kaya sulfat. Pemilihan membran untuk pelunakan perlu mempertimbangkan seluruh komposisi air. Rejeksi suatu ion bukan sifat membran semata, melainkan sifat pasangan membran dan larutan.

Selama penyaringan, fluks yang semula tinggi dapat berangsur turun. Bila penyebabnya penumpukan zat terlarut di lapisan batas, mempercepat aliran sejajar permukaan dapat mengurangi polarisasi. Bila protein sudah menempel, partikel menyumbat pori, atau kristal mengendap, penurunan fluks dapat bertahan meskipun larutan pekat sudah diganti. Keadaan kedua ini disebut **pengotoran membran** (*fouling*). Membandingkan fluks air bersih pada tekanan dan suhu yang sama sebelum dan sesudah pemakaian membantu kita menilai apakah masih ada hambatan tambahan. Polarisasi hilang begitu umpan diganti, sedangkan pengotoran tetap tertinggal dan perlu dibersihkan.

::: {.contoh}
**Contoh 17.14 · Memekatkan protein dengan ultrafiltrasi**

Sebanyak 100 mL larutan enzim 0,50 mg/mL dipekatkan dengan tabung ultrafiltrasi menjadi 5,0 mL. Rejeksi enzim 0,98. (a) Hitung konsentrasi akhir dan perolehan enzim. (b) Bagaimana bila membran yang dipilih MWCO-nya terlalu dekat dengan ukuran enzim sehingga *R* = 0,90?

**Rencana.** Dalam kedua percobaan, faktor pemekatan volume sama, yaitu 100/5,0 = 20. Kita gunakan pangkat *R* untuk kenaikan konsentrasi dan pangkat 1 − *R* untuk bagian massa yang tersisa. Sebagai pemeriksaan, mula-mula kita mempunyai 100 × 0,50 = 50 mg enzim.

**Perkiraan.** Pemekatan volume 20 kali. Dengan *R* hampir 1, konsentrasi hampir 10 mg/mL dan perolehan sedikit di bawah 100 %.

**Penyelesaian.** (a) Dengan persamaan (17.9): *c*r = 0,50 × 20⁰·⁹⁸ = **9,4 mg/mL**; perolehan = (1/20)⁰·⁰² = **0,942** (94,2 %). (b) *c*r = 0,50 × 20⁰·⁹⁰ = **7,4 mg/mL**; perolehan = (1/20)⁰·¹⁰ = **0,741** (74,1 %).

**Memahami hasil.** Pada membran pertama, dari 50 mg semula kita memperoleh kembali sekitar 47 mg. Pada membran kedua tinggal 37 mg. Selisih 10 mg ini mudah terlewat kalau kita hanya membandingkan angka rejeksi 98 % dan 90 %. Perbedaan delapan poin rejeksi berubah menjadi perbedaan dua puluh poin perolehan karena kehilangan menumpuk sepanjang pemekatan. Selama penyaringan, enzim yang tertahan makin pekat karena volume larutan terus menyusut. Pada rejeksi yang tetap, kadar enzim dalam permeat pun ikut naik. Dari 95 mL permeat yang kita tampung, mililiter terakhir membawa lebih banyak enzim daripada mililiter pertama. Karena itu, untuk pemekatan yang besar, kita biasanya mulai menguji membran dengan MWCO cukup jauh di bawah massa molekul protein. Pilihan akhirnya perlu mempertimbangkan perolehan yang terukur dan waktu penyaringan.
:::

Sekarang bayangkan volume protein yang kita inginkan sudah tercapai, tetapi kadar garamnya masih terlalu tinggi. Jika garam lolos bebas, meneruskan pemekatan tidak akan menurunkan kadarnya. Kita dapat melihat alasannya dari batas *R* = 0 pada persamaan (17.9). Garam keluar bersama permeat, tetapi kadarnya di retentat sama dengan kadar di permeat sehingga perbandingannya tidak berubah. Agar kadar garam turun, setiap mililiter permeat yang keluar perlu kita ganti dengan satu mililiter penyangga bebas garam yang hendak dibuang. Proses ini disebut **diafiltrasi pada volume tetap**.

Untuk retentat bervolume *V*, satu **diavolume** berarti kita sudah menambahkan penyangga sebanyak *V*. Jika total volume penyangga yang masuk *V*d, banyaknya diavolume adalah *N* = *V*d/*V*. Selama retentat tercampur baik, penambahan kecil *dV*d disertai keluarnya massa zat sebesar (1 − *R*)*c dV*d. Karena *V* tetap, perubahan massa di dalam tabung adalah $V\,dc=-(1-R)c\,dV_\mathrm d$. Setelah kedua ruas dibagi dengan *Vc*, kita peroleh $dc/c=-(1-R)\,dN$. Untuk *R* tetap, integrasinya memberi

$$\frac{c}{c_0} = \exp\left[-N(1 - R)\right] \qquad \text{(17.10)}$$

Untuk garam (*R* ≈ 0), konsentrasinya turun dengan faktor e setiap satu diavolume. Untuk protein (*R* mendekati 1), eksponennya hampir nol dan protein hampir tidak berkurang. Perbedaan rejeksi inilah yang membuat garam dapat dicuci keluar sementara protein tetap tinggal.

::: {.contoh}
**Contoh 17.15 · Berapa diavolume untuk mengganti penyangga?**

Larutan protein 50 mL dalam penyangga fosfat berisi NaCl 0,50 M harus dipindahkan ke penyangga tanpa NaCl dengan diafiltrasi pada volume tetap. Rejeksi NaCl 0, rejeksi protein 0,99. Hitung fraksi NaCl yang tersisa dan perolehan protein setelah 3, 5, dan 7 diavolume.

**Rencana.** Masukkan *N* yang sama ke persamaan (17.10) dua kali. Untuk NaCl, 1 − *R* = 1 sehingga fraksi tersisa adalah exp(−*N*). Untuk protein, 1 − *R* = 0,01 sehingga fraksi tersisa adalah exp(−0,01*N*). Pada volume tetap, fraksi konsentrasi yang tersisa juga menyatakan fraksi massa.

**Perkiraan.** e⁻³ ≈ 0,05, e⁻⁵ ≈ 0,007, e⁻⁷ ≈ 0,001. Protein kehilangan sekitar 1 % per diavolume.

**Penyelesaian.** Setelah tiga diavolume, sebanyak 3 × 50 = 150 mL penyangga telah ditambahkan. Kadar NaCl menjadi 500 × exp(−3) = 24,9 mM, sedangkan bagian protein yang tersisa adalah exp(−0,03) = 0,970. Hasil setelah penambahan lebih lanjut dapat kita bandingkan pada tabel berikut.

| Diavolume *N* | 3 | 5 | 7 |
|---|---|---|---|
| NaCl tersisa | 5,0 % (25 mM) | 0,67 % (3,4 mM) | 0,091 % (0,46 mM) |
| perolehan protein | 97,0 % | 95,1 % | 93,2 % |

**Memahami hasil.** Misalkan tahap analisis berikutnya mensyaratkan NaCl kurang dari 1 mM. Lima diavolume masih menyisakan 3,4 mM. Pada tujuh diavolume, kadarnya tinggal 0,46 mM dan kita memperoleh kembali 93,2 % protein. Jika 5 mM sudah dapat diterima, kita dapat berhenti pada lima diavolume. Dengan begitu kita menghemat 100 mL penyangga sekaligus mempertahankan hampir dua persen tambahan dari massa protein awal.

Pada dialisis di Contoh 17.10, garam bergerak karena perbedaan konsentrasi. Di sini garam ikut terbawa oleh aliran pelarut yang kita ganti terus-menerus. Perbedaan ini penting bagi zat yang mudah teradsorpsi atau sukar melewati membran. Untuk memilih metode, bandingkan waktu, volume penyangga, dan perolehan pada kadar garam akhir yang sama. Diafiltrasi umumnya lebih cepat karena tidak menunggu difusi, sedangkan dialisis lebih sederhana dan hampir tanpa peralatan.
:::

::: {.kuis}
**Kuis cepat 17.7**

(a) Apakah semua besi yang lolos membran 0,45 µm pasti berupa ion bebas? Berikan dua kemungkinan lain. (b) Dengan *R* = 0,98, berapa perolehan bila 100 mL dipekatkan menjadi 1,0 mL?
:::
