## 14.7 Penguapan, sublimasi, dan pembentukan zat atsiri

Pada pengendapan kita mengikuti zat yang keluar dari larutan sebagai padatan. Cara lain untuk memisahkan zat terlarut adalah mengubahnya menjadi gas. Ambil contoh ion amonium. Dalam suasana basa, sebagian besar ion itu dapat berubah menjadi NH₃ yang mudah meninggalkan larutan. Jika kita hendak mengukur amonia, gas itu perlu ditangkap. Jika amonium justru mengganggu penetapan zat lain, bagian yang kita perlukan adalah larutan yang tertinggal. Jadi, zat yang sama dapat menempuh jalur yang sama untuk dua tujuan berbeda; yang berubah hanyalah bagian mana yang kita simpan.

- **Bagian yang tertinggal diukur.** Silikat dalam batuan dihilangkan sebagai SiF₄ dengan HF dan H₂SO₄; asam berlebih (HCl, HNO₃) diusir dengan penguapan hampir kering; karbonat diusir sebagai CO₂; amonium diusir dengan pemanasan dalam basa.
- **Analit dipindahkan ke fase gas.** Amonia dari sampel Kjeldahl didistilasi ke dalam asam borat atau asam baku (Bab 15). Karbonat ditentukan dari CO₂ yang diserap atau dari kehilangan massa. Beberapa unsur lain diubah dahulu menjadi senyawa atsiri. Boron diusir sebagai trimetil borat B(OCH₃)₃, sedangkan arsen, antimon, dan timah sebagai klorida atau bromida. Dalam spektrometri hidrida, arsen dan selenium diubah menjadi AsH₃ dan H₂Se. Raksa cukup diuapkan sebagai atom.

**Pelucutan dengan gas.** Bayangkan satu gelembung helium memasuki sampel air yang mengandung benzena. Ketika gelembung masuk, belum ada benzena di dalamnya. Selama gelembung naik, sebagian benzena berpindah dari air ke gelembung. Saat gelembung keluar, air sudah sedikit lebih encer. Gelembung berikutnya pun membawa lebih sedikit benzena. Proses yang sama dapat memindahkan kloroform dan trikloroetilena dari air tanpa harus mendidihkan sampel, sehingga senyawa yang mudah terurai oleh panas tetap utuh.

Untuk menaksir berapa banyak benzena yang tertinggal, anggap setiap gelembung sempat mencapai kesetimbangan dengan air yang tercampur rata. Pada suhu tetap dan kadar rendah, hukum Henry memberi nisbah tetap antara konsentrasi zat di gas dan di cairan. Di sini kita memakai $H_\text{cc}=C_\text{gas}/C_\text{cair}$ dengan kedua konsentrasi dalam mol/L. Nisbah ini tidak bersatuan. Makin besar nilainya, makin banyak zat yang dibawa oleh setiap liter gas pada konsentrasi cairan yang sama.

Misalkan konsentrasi dalam air saat ini *C* dan volume air tetap *V*c liter. Gelembung kecil bervolume d*V*g liter membawa keluar $H_\text{cc}C\,dV_\text{g}$ mol zat. Jumlah dalam air berkurang sebanyak itu, sehingga $V_\text{c}\,dC=-H_\text{cc}C\,dV_\text{g}$. Tanda negatif menyatakan bahwa setiap tambahan volume gas mengurangi konsentrasi di air. Setelah kedua ruas dibagi dengan *V*c*C*, kita jumlahkan perubahan kecil itu dari konsentrasi awal *C*₀ hingga *C*. Ruas kiri menjadi ln(*C*/*C*₀) dan ruas kanan menjadi −*H*cc*V*g/*V*c, dengan *V*g volume total gas yang telah lewat. Fraksi yang masih tertinggal di air dengan demikian adalah

$$\frac{C}{C_0} = \exp\left(-\frac{H_\text{cc}\,V_\text{g}}{V_\text{c}}\right) \qquad \text{(14.8)}$$

Bila kita ingin mengukur zat yang keluar, kita perlu mengikutinya satu langkah lagi. Pada teknik **purge-and-trap**, gas pembawa mengalir melalui perangkap berisi sorben yang menahan senyawa organik atsiri. Pada teknik **uap dingin** untuk raksa, Hg²⁺ direduksi, misalnya dengan SnCl₂, dan uap Hg dibawa ke sel pengukuran serapan atom. Dalam kedua cara ini, jumlah yang meninggalkan air baru merupakan batas atas jumlah yang sampai ke alat, karena sebagian zat dapat lolos dari perangkap atau tertahan di saluran. Di subbab 14.9 kita akan melihat mengapa pembaruan gas sedikit demi sedikit ini menghasilkan bentuk matematika yang sama dengan ekstraksi berulang.

::: {.contoh}
**Contoh 14.11 · Berapa banyak zat yang meninggalkan air?**

Misalkan sampel air 5,00 mL dilucuti dengan helium 40 mL/menit selama 11 menit. Tetapan Henry tak berdimensi pada 25 °C (data pendekatan untuk latihan): benzena 0,23; kloroform 0,15; metil *tert*-butil eter (MTBE) 0,024; nitrobenzena 0,000 98. (a) Berapa fraksi masing-masing yang tersisa di air? (b) Berapa lama pelucutan diperlukan agar 99 % MTBE terambil?

**Rencana.** Tentukan volume total helium dari laju alir dan waktu. Karena keempat zat mengalami aliran yang sama, kita cukup menghitung nisbah volume satu kali. Untuk MTBE, sasaran 99 % keluar berarti hanya 1 % boleh tertinggal.

**Perkiraan.** Selama 11 menit, volume helium mencapai 440 mL atau 88 kali volume air. Untuk benzena, 0,23 × 88 mendekati 20 sehingga sisanya sangat kecil. Untuk MTBE hasil kalinya sekitar 2 dan sisa sekitar 14 %. Untuk nitrobenzena hasilnya kurang dari 0,1 sehingga sebagian besar tetap di air.

**Penyelesaian.** (a) Volume gas adalah (40 mL/menit)(11 menit) = 440 mL. Sebagai contoh, untuk MTBE kita memperoleh 0,024 × 440/5,00 = 2,112. Fraksi yang masih ada di air adalah exp(−2,112) = 0,121. Komplemennya, 1 − 0,121 = 0,879, memberi fraksi yang terambil. Kolom terakhir menyatakannya dalam persen.

| Zat | *H*cc*V*g/*V*c | Fraksi tersisa | Terambil |
|---|---|---|---|
| Benzena | 20,2 | 1,6 × 10⁻⁹ | ≈ 100 % |
| Kloroform | 13,2 | 1,9 × 10⁻⁶ | ≈ 100 % |
| MTBE | 2,11 | 0,121 | 88 % |
| Nitrobenzena | 0,086 | 0,917 | 8 % |

(b) Sekarang kita mencari volume helium yang membuat fraksi MTBE tersisa hanya 1 %. Karena volume gas muncul dalam pangkat pada fungsi eksponensial, kita ambil logaritma natural kedua ruas. Hasilnya ln(0,01) = −0,024*V*g/5,00. Karena −ln(0,01) = ln 100, kita memperoleh *V*g = 5,00 ln 100/0,024 = 959 mL. Dengan membagi volume ini dengan laju alir helium, kita memperoleh waktu sekitar **24 menit** pada 40 mL/menit.

**Memahami hasil.** Mengapa MTBE baru terambil sekitar 88 % walaupun volume gas 88 kali volume air? Setiap gelembung yang lewat membawa zat lebih sedikit karena konsentrasi dalam air terus turun. Yang menentukan fraksi terambil adalah hasil kali *H*cc dengan perbandingan volume gas terhadap volume air, bukan volume gas saja. Karena itu satu waktu pelucutan yang sama dapat menuntaskan benzena tetapi hampir tidak menyentuh nitrobenzena. Angka ini juga bergantung pada suhu melalui *H*cc. Hasil model menyatakan bagian yang meninggalkan air. Untuk mengetahui berapa banyak yang terukur, periksa pula penangkapan, pelepasan kembali, serta respons alat dengan standar yang diperlakukan seperti sampel.
:::

::: {.otak}
**Otak-atik · Bisakah zat dengan rasio kecil ikut terambil?**

Pertahankan volume sampel 5,00 mL dan volume gas 440 mL. Ganti zatnya dengan zat yang memiliki *H*cc = 0,009. Coba duga apakah helium sebanyak itu sanggup mengambil separuh zat. Sebagai petunjuk, separuh zat akan tersisa bila besar eksponen sama dengan ln 2 ≈ 0,693.

Di sini kita memperoleh 0,009 × 88 = 0,792. Angka itu sedikit melebihi ln 2 sehingga yang terambil sedikit lebih dari separuh, yaitu 1 − exp(−0,792) = **54,7 %**. Jika volume gas dilipatduakan, fraksi yang masih tertinggal menjadi 0,453² ≈ 0,205. Berarti sekitar 79,5 % sudah keluar. Periksa pula kedua ujung kurva. Tanpa aliran gas seluruh zat masih di air. Saat volume gas terus bertambah dan *H*cc positif, fraksi tersisa mendekati nol.
:::

![Gambar 14.1 Persentase analit yang meninggalkan air menurut persamaan (14.8). Huruf H pada legenda menyatakan Hcc. Pada garis vertikal di rasio volume 88, baca titik dari bawah ke atas. Sekitar 8,4 %, 54,7 %, dan 87,9 % analit telah keluar. Kurva paling bawah memakai 0,001, sedikit berbeda dari 0,000 98 untuk nitrobenzena pada Contoh 14.11.](fig/terambil.png)

**Pengabuan.** Pada analisis logam dalam tepung, justru sebagian besar bahan sampel yang ingin kita singkirkan. Jika tepung dipanaskan dalam udara, sebagian besar karbon dan hidrogennya meninggalkan krus sebagai CO₂ dan uap air. Residu anorganik yang tertinggal disebut abu. Dalam **pengabuan kering**, suhu tanur disesuaikan dengan metode, misalnya 450–550 °C. Bentuk kimia unsur ikut menentukan apakah unsur itu tertahan. Raksa, arsen, selenium, serta sebagian kadmium dan timbal dapat hilang sebagai spesies atsiri, sehingga hasilnya terlalu rendah tanpa ada tanda yang terlihat.

Untuk mengurangi risiko kehilangan itu, kita dapat menggunakan **destruksi basah**. Dalam cara ini bahan organik dioksidasi dalam larutan, misalnya dengan asam nitrat dan hidrogen peroksida. Pemanasan gelombang mikro dalam bejana tertutup dapat membatasi lepasnya zat atsiri. Kita tetap perlu menguji perolehan kembali setelah bejana didinginkan, dibuka, dan larutan dipindahkan. Beberapa metode lama memakai asam perklorat. Kontak asam perklorat panas dengan bahan organik berisiko ledakan dan memerlukan fasilitas serta prosedur khusus.

**Sublimasi.** Ada pula padatan yang dapat berpindah langsung ke fase gas tanpa melalui fase cair. Iodin, naftalena, kafein dan asam benzoat mempunyai tekanan uap yang cukup berarti pada kondisi yang sesuai di bawah titik lelehnya. Bila uap dikumpulkan pada permukaan dingin, terbentuk kembali kristal yang terpisah dari pengotor sukar menguap. Untuk pemurnian, sejumlah kecil kristal yang menempel di dinding mungkin tidak menjadi masalah. Untuk penetapan kadar, kehilangan sekecil itu ikut menentukan hasil. Tujuan yang berbeda menuntut ukuran keberhasilan yang berbeda: pemurnian menilai kemurnian, penetapan kadar menilai perolehan kembali.

::: {.contoh}
**Contoh 14.12 · Silika dengan penguapan HF**

Silika tak murni yang diperoleh dari 1,0000 g batuan dipijarkan dalam krus platina: krus + silika tak murni 20,4562 g, krus kosong 19,9874 g. Setelah diberi HF dan beberapa tetes H₂SO₄, diuapkan, dan dipijarkan lagi, massanya 19,9986 g. Hitung % SiO₂.

**Rencana.** Kedua penimbangan memakai krus yang sama. Kurangi massa krus agar terlihat berapa banyak padatan yang hilang dan berapa banyak pengotor yang tertinggal. Untuk menghitung kadar, gunakan massa batuan asal sebagai penyebut.

**Perkiraan.** Massa awal isi krus sekitar 0,47 g. Karena sekitar 0,01 g masih tertinggal setelah perlakuan dengan HF, massa yang hilang mendekati 0,46 g. Untuk satu gram batuan, ini berarti sekitar 46 % SiO₂.

**Penyelesaian.** Massa residu awal adalah 20,4562 − 19,9874 = 0,4688 g. Setelah perlakuan dengan HF masih tersisa 19,9986 − 19,9874 = 0,0112 g padatan. Jika hanya SiO₂ yang hilang, massanya 0,4688 − 0,0112 = 0,4576 g. Jadi, kadar SiO₂ dalam batuan adalah (0,4576 g/1,0000 g) × 100 % = **45,76 %**.

**Memahami hasil.** Selisih langsung kedua massa krus berisi residu juga memberi 0,4576 g. Selisih ini mewakili SiO₂ yang bereaksi menurut persamaan bersih SiO₂ + 4HF → SiF₄↑ + 2H₂O. Kita boleh menafsirkannya demikian hanya jika silika sudah terpisah secara kuantitatif dari batuan dan pengotor seperti oksida Fe, Al dan Ti kembali ke bentuk timbang yang sama. H₂SO₄ membantu menekan hilangnya unsur pengotor sebagai fluorida atsiri. Bila krus ikut terkikis, kita akan keliru menghitung kehilangan massa krus sebagai silika. Karena HF menyerang bahan bersilikat seperti kaca dan porselen, penimbangan dan pemijaran ini memakai krus platina.
:::

**Memilih cara menghilangkan bahan organik.** Pertimbangan serupa berlaku saat menyiapkan sampel pangan. Jika kita hendak mengukur sedikit sekali logam, pengabuan kering memungkinkan kita memulai dengan sampel cukup besar dan hanya sedikit pereaksi, sehingga sumbangan blangko pereaksi dapat ditekan. Namun, selain berisiko menguap, analit dapat melekat pada krus atau membentuk silikat yang sukar dilarutkan kembali. Tidak ada cara yang unggul untuk semua analit; pilihan bergantung pada unsur yang dicari dan kadar yang diharapkan.

Pada destruksi basah dalam bejana tertutup, kapasitas bejana dan banyaknya gas yang terbentuk membatasi massa sampel. Kemurnian asam juga menentukan berapa banyak logam yang ikut masuk. Untuk raksa, misalnya, kita perlu memilih prosedur yang sudah terbukti menahan atau menangkapnya. Jika yang dicari justru massa residu setelah pemijaran, kita harus mempertahankan kondisi pemijaran yang ditentukan metode. Massa residu inilah yang dipakai untuk melaporkan **kadar abu**.

::: {.contoh}
**Contoh 14.13 · Kadar abu tepung terigu**

Krus porselen yang sudah dipijarkan sampai bobot tetap: 25,4312 g. Krus + tepung: 30,4318 g. Setelah diarangkan perlahan di atas pembakar, lalu dipijarkan di tanur 550 °C sampai abu putih keabu-abuan dan bobot tetap, krus + abu: 25,4583 g. Hitung kadar abu.

**Rencana.** Pada kedua penimbangan, krus ikut ditimbang bersama isinya. Kurangi masing-masing dengan massa krus kosong, lalu bandingkan massa abu dengan massa tepung sebelum pemijaran.

**Perkiraan.** Massa abu yang tersisa sekitar 27 mg, sedangkan massa awal sampel sekitar 5,0 g atau 5000 mg. Setelah keduanya dinyatakan dalam satuan yang sama, terlihat bahwa abu hanya menyumbang sekitar 27/5000 dari massa awal, yaitu 0,54 %.

**Penyelesaian.** Sebelum pemijaran, massa tepung adalah 30,4318 − 25,4312 = 5,0006 g. Sesudah pemijaran, massa yang tertinggal di dalam krus adalah 25,4583 − 25,4312 = 0,0271 g. Dibandingkan dengan massa tepung semula, kadar abu menjadi (0,0271/5,0006) × 100 % ≈ **0,54 %**.

**Memahami hasil.** Dari 5,0006 g tepung kita memperoleh 27,1 mg abu. Jika ketidakpastian massa bersih abu sekitar 0,2 mg, kontribusi relatifnya sudah sekitar 0,2/27,1 × 100 % = 0,74 %. Jika massa tepung kita kurangi menjadi sepersepuluhnya, massa abu yang diperoleh juga tinggal sepersepuluh. Selama ketidakpastian mutlak penimbangan tetap, ketidakpastian yang sama kini harus dibandingkan dengan massa abu yang jauh lebih kecil. Akibatnya, ketidakpastian relatif dari penimbangan menjadi sekitar sepuluh kali lebih besar, sekitar 7 %. Inilah alasan penetapan abu memakai beberapa gram sampel.

Kadar abu menyatakan banyaknya residu pada kondisi pemijaran yang ditentukan. Sebagian mineral tertinggal sebagai oksida, karbonat atau fosfat. Karena lapisan dedak gandum lebih kaya mineral daripada bagian dalam biji, kadar abu dapat membantu menilai seberapa banyak dedak yang ikut ke dalam tepung sewaktu penggilingan. Perbandingan antartepung memerlukan dasar kadar air dan kondisi pemijaran yang sama.

Jika abu masih hitam karena karbon tersisa, hasilnya dapat terlalu tinggi. Sebaliknya, partikel yang terpercik saat pengarangan atau garam yang menguap pada suhu terlalu tinggi membuat hasil terlalu rendah. Itulah alasan pengarangan dilakukan perlahan dan massa diperiksa kembali sesudah siklus pemijaran dan pendinginan.
:::

::: {.kuis}
**Kuis cepat 14.7**

(a) Unsur apa saja yang berisiko hilang pada pengabuan kering, dan cara apa yang lebih aman? (b) Mengapa krus porselen tidak dapat dipakai untuk penguapan HF?
:::

## 14.8 Pemisahan sebagai pemekatan

Massa abu pada Contoh 14.13 cukup besar untuk ditimbang karena kita mulai dengan beberapa gram tepung. Pada analisis air, kita juga dapat memulai dengan sampel lebih banyak agar tersedia cukup analit. Namun, bila alat mengukur konsentrasi, mengambil satu liter air sebagai ganti sepuluh mililiter belum mengubah pembacaannya. Kita baru memperoleh keuntungan bila analit dari satu liter tadi dapat kita kumpulkan dalam volume yang lebih kecil. Pemekatan adalah pemisahan yang tujuannya mengubah volume, bukan hanya membuang pengganggu.

Misalkan konsentrasi awal *C*₀ dalam μg/L dan volume sampel *V*sampel dalam liter. Jumlah analit yang tersedia adalah *C*₀*V*sampel dalam μg. Jika fraksi yang berhasil dipindahkan sebesar *R*A, jumlah yang masuk ke larutan ukur tinggal *R*A*C*₀*V*sampel. Bagilah jumlah itu dengan volume akhir untuk mendapatkan konsentrasi yang dibaca alat. Perbandingan konsentrasi akhir dengan konsentrasi awal disebut **faktor pemekatan** *F*.

$$F=\frac{C_\text{akhir}}{C_0}=R_\text{A}\,\frac{V_\text{sampel}}{V_\text{akhir}}$$

Karena kedua volume muncul sebagai nisbah, keduanya boleh dinyatakan dalam mL asalkan satuannya sama. Jika *F* = 100, setiap 1 μg/L dalam sampel menghasilkan 100 μg/L dalam larutan ukur. Untuk menyatakan batas deteksi alat pada skala sampel awal, kita menempuh arah sebaliknya dengan membaginya dengan *F*. Hasil ini baru taksiran ideal, dengan anggapan preparasi tidak menambah variasi yang berarti dan respons alat sesuai dengan kalibrasi. Dalam praktik, pemekatan juga memekatkan pengotor dari pereaksi dan wadah, sehingga batas yang sebenarnya hampir selalu lebih tinggi.

Cara-cara pemekatan yang umum:

- **Penguapan** pelarut: sederhana tetapi ikut memekatkan semua garam matriks.
- Pada **kopresipitasi dengan pengumpul**, sedikit pengendap pembawa, misalnya Fe(OH)₃ atau Al(OH)₃, diendapkan dalam sampel besar. Analit renik ikut terseret ke dalam endapan, yang kemudian dilarutkan dalam sedikit asam. Gejala yang merugikan pada gravimetri (Bab 7) di sini justru kita manfaatkan.
- **Ekstraksi cair–cair** memindahkan analit ke pelarut organik yang volumenya kecil (Bab 16).
- Pada **ekstraksi fase padat** (SPE), sampel dialirkan melalui kartrid berisi sorben yang menahan analit, lalu analit dielusi dengan sedikit pelarut (Bab 16).
- Pada **pertukaran ion**, logam renik ditahan resin kelat lalu dielusi dengan asam (Bab 17).

::: {.contoh}
**Contoh 14.14 · Timbal dalam air minum**

Alat yang tersedia mempunyai batas deteksi Pb 5 μg/L dalam larutan ukur. Sebanyak 1,000 L air dipekatkan dengan kopresipitasi pada Fe(OH)₃, endapan dilarutkan dan diencerkan menjadi 10,00 mL, dengan perolehan kembali 95 %. (a) Hitung faktor pemekatan dan taksiran batas deteksi berdasarkan alat. (b) Jika batas Pb dalam latihan ini 10 μg/L, apakah data itu cukup untuk menilai kepatuhan sampel?

**Rencana.** Ikuti dahulu jumlah Pb yang berpindah dari satu liter air ke larutan ukur. Gunakan faktor yang diperoleh untuk mengubah batas deteksi alat ke skala sampel, lalu periksa respons yang diharapkan tepat pada kadar batas.

**Perkiraan.** Andaikan tidak ada Pb yang hilang, perubahan volume dari 1000 menjadi 10 mL akan menaikkan konsentrasi seratus kali. Dengan sedikit kehilangan, batas deteksi pada skala sampel seharusnya sedikit lebih tinggi daripada 5/100 = 0,05 μg/L.

**Penyelesaian.** (a) Hanya sebagian Pb yang berhasil kita pindahkan. Karena itu, untuk memperoleh faktor pemekatan kita kalikan fraksi Pb yang diperoleh kembali dengan perbandingan volume awal dan akhir dalam mililiter. Hasilnya 0,95 × 1000/10,00 = **95**. Konsentrasi Pb dalam larutan ukur merupakan hasil kali konsentrasi awal dengan faktor pemekatan. Jadi, ketika kita ingin mengetahui konsentrasi awal yang tepat menghasilkan bacaan pada batas deteksi alat, kita bagi batas deteksi itu dengan faktor pemekatan. Hasilnya 5/95 ≈ **0,053 μg/L** dalam sampel awal.

(b) Satu liter air tepat pada kadar batas memuat 10 μg Pb. Sebanyak 9,5 μg sampai ke larutan akhir 0,01000 L, sehingga konsentrasinya 950 μg/L. Alat seharusnya mampu mendeteksi Pb pada kadar itu. Namun, kita belum tahu apakah 950 μg/L masih berada dalam rentang kalibrasi. Jika terlalu tinggi, kita perlu mengencerkan larutan ukur dan memperhitungkan pengenceran tersebut. Pemekatan yang berguna untuk kadar rendah dapat berlebihan untuk kadar yang mendekati batas.

**Memahami hasil.** Membedakan air yang mengandung 9,9 μg/L dari air yang mengandung 10,1 μg/L jauh lebih menuntut daripada sekadar mendeteksi Pb. Untuk menilai kepatuhan, kita masih memerlukan data batas kuantitasi, bias, presisi dan ketidakpastian di sekitar 10 μg/L serta aturan keputusan. Kita juga perlu memeriksa berapa banyak Pb yang masuk dari pereaksi dan wadah selama pemekatan.
:::

**Mengikuti blangko sepanjang prosedur.** Jika sedikit Pb berasal dari asam yang dipakai untuk melarutkan endapan, alat akan membacanya bersama Pb dari sampel. Untuk memperkirakan sumbangan ini, kita mengganti sampel dengan air murni dan menjalankan seluruh langkah yang sama. Hasil rata-rata beberapa **blangko prosedur** membantu kita menaksir koreksi latar. Sebaran hasilnya menjawab pertanyaan lain, yakni seberapa jauh sinyal sampel harus melebihi latar agar dapat kita bedakan dari variasi blangko.

::: {.contoh}
**Contoh 14.15 · Mengapa kita mengukur blangko berulang kali?**

Pada prosedur Contoh 14.14, tujuh blangko prosedur (1 L air murni yang dipekatkan dengan cara sama) memberi Pb dalam larutan ukur rata-rata 4,0 μg/L dengan simpangan baku 3,0 μg/L. (a) Hitung batas deteksi metode memakai 3*s* blangko. (b) Bandingkan dengan 0,053 μg/L dari Contoh 14.14. (c) Berapa yang harus dikurangkan dari hasil setiap sampel?

**Rencana.** Rata-rata blangko memberi tahu kita seberapa besar sumbangan latar yang perlu dikurangkan dari pembacaan sampel. Untuk menilai seberapa jauh sinyal sampel harus melampaui latar itu agar dapat dibedakan, kita perlu mengetahui seberapa besar bacaan blangko berubah dari satu ulangan ke ulangan berikutnya. Besaran ini kita taksir dengan simpangan baku. Keduanya masih mengacu pada larutan ukur, sehingga kita membaginya dengan *F* untuk menyatakannya pada skala sampel.

**Perkiraan.** Tiga kali simpangan baku memberi 9 μg/L dalam larutan ukur, hampir dua kali batas deteksi alat. Karena pemekatan mendekati seratus kali, kita mengharapkan batas sekitar 0,09 μg/L dalam sampel awal.

**Penyelesaian.** (a) Menurut kriteria latihan, sinyal bersih yang kita perlukan setara dengan 3 × 3,0 = 9,0 μg/L dalam larutan ukur. Pada skala sampel, taksirannya 9,0/95 ≈ **0,095 μg/L**.

(b) Kedua taksiran memakai pembagi yang sama. Jadi, batas berdasarkan sebaran blangko prosedur sekitar 9/5 = **1,8 kali** taksiran berdasarkan alat saja.

(c) Jika pembacaan belum dikoreksi dan blangko mewakili sampel, kurangkan 4,0 μg/L dari konsentrasi dalam larutan ukur sebelum membagi dengan 95. Cara yang setara adalah mengurangkan 4,0/95 ≈ **0,042 μg/L** dari hasil yang sudah dikonversi ke skala sampel. Lakukan koreksi hanya sekali; mengurangkan blangko dua kali adalah kesalahan yang sering terjadi.

**Memahami hasil.** Jika setiap blangko selalu memberi hasil yang sama, kita dapat mengoreksi rata-ratanya dengan baik. Di sini hasilnya berfluktuasi sehingga pengurangan rata-rata masih menyisakan ketidakpastian. Bandingkan pengulangan pembacaan satu larutan dengan pengulangan seluruh preparasi untuk menelusuri sumber variasi. Jika variasi terutama timbul selama preparasi, periksa kemurnian asam, pengendap pembawa, dan kebersihan wadah. Pendekatan tiga simpangan baku ini berguna untuk latihan. Validasi batas deteksi mengikuti metode yang dipakai dan dapat pula memerlukan pengulangan sampel berkadar rendah.
:::

::: {.kuis}
**Kuis cepat 14.8**

(a) Berapa volume sampel yang harus dipekatkan ke 5,00 mL (*R*A = 0,90) agar taksiran ideal batas deteksi 0,10 μg/L dengan alat yang batas deteksinya 2,0 μg/L? (b) Mengapa blangko menjadi lebih penting setelah pemekatan?
:::

## 14.9 Satu gambaran untuk semua pemisahan: kesetimbangan dan perpindahan

Saat mencuci endapan, kita menghitung bagian pengotor yang masih tertahan setiap kali cairan meniris. Saat melucuti benzena, kita mengikuti bagian yang masih ada di air setelah setiap gelembung lewat. Dalam kedua perhitungan itu, yang berpindah pada langkah berikutnya selalu berasal dari jumlah yang masih tersisa. Sekarang kita gunakan gagasan yang sama untuk dua cairan yang tidak saling bercampur.

Bayangkan zat A mula-mula berada di dalam air. Setelah kita menambahkan pelarut organik dan kedua cairan mencapai kesetimbangan, sebagian A berada dalam air dan sebagian lagi dalam pelarut organik. Sebut air sebagai fase 1 dan pelarut organik sebagai fase 2. Jika *C*₁ dan *C*₂ menyatakan konsentrasi total A dalam semua bentuknya di masing-masing fase dengan satuan yang sama, **nisbah distribusi** *D* didefinisikan sebagai

$$D = \frac{C_2}{C_1}$$

Bila *D* = 10, setiap mL fase 2 memuat A sepuluh kali sebanyak setiap mL fase 1. Untuk mengetahui jumlah A dalam seluruh fase, kita masih perlu mengalikan konsentrasi dengan volumenya. Jika volume masing-masing *V*₁ dan *V*₂, jumlah total A adalah *C*₁*V*₁ + *DC*₁*V*₂. Dengan membagi jumlah A di fase 1 dengan jumlah total ini, faktor *C*₁ saling menghapus. Kita memperoleh fraksi yang tertinggal, *q*, dan fraksi sisa setelah *n* kali kontak, *qₙ*.

$$q = \frac{V_1}{V_1 + D V_2}, \qquad q_n = q^n \qquad \text{(14.9)}$$

Setiap kali kita mengambil fase 2 dan menggantinya dengan porsi baru yang bebas A, hanya *q* bagian dari sisa sebelumnya yang kembali tertinggal. Itulah asal pangkat *n* dalam persamaan (14.9). Kita mengandaikan kesetimbangan tercapai setiap kali, *D* tetap, volume fase 1 tetap, dan setiap porsi fase 2 sama besar. Jika semua porsi fase 2 dikumpulkan tanpa kehilangan, fraksi A yang kita peroleh adalah 1 − *qₙ*. Untuk mengetahui kemurnian kumpulan itu, kita perlu melakukan perhitungan yang sama bagi setiap pengganggu.

::: {.contoh}
**Contoh 14.16 · Mengulang tidak sama dengan memurnikan**

Dua zat A (*D* = 10) dan B (*D* = 0,10), masing-masing 1 mmol, terbagi antara fase 1 dan fase 2 dengan volume sama. (a) Hitung fraksi A dan B yang berpindah ke fase 2 setelah 1, 2, 3, dan 5 kali kesetimbangan dengan fase 2 yang baru (fase-fase 2 digabung). (b) Bagaimana kemurnian A dalam gabungan fase 2 setelah 1 dan 3 kali?

**Rencana.** Gunakan persamaan (14.9) secara terpisah untuk A dan B. Setelah mendapatkan jumlah masing-masing zat dalam seluruh ekstrak, bagi mol A dengan jumlah mol A dan B. Dalam contoh ini kemurnian dinyatakan sebagai persen mol A di antara kedua zat terlarut itu.

**Perkiraan.** Karena volume kedua fase sama, pada ekstraksi pertama kita mengambil 10/11 ≈ 91 % A dan 0,1/1,1 ≈ 9 % B. Setiap ulangan mengambil lagi 91 % dari sisa A, tetapi juga 9 % dari sisa B. Setelah ekstraksi pertama, yang tersisa di dalam air sebagian besar B. Jadi, kita perkirakan kemurnian A akan turun jika ekstrak berikutnya digabungkan dengan ekstrak pertama.

**Penyelesaian.** (a) Karena kedua volume sama, kita dapat membagi pembilang dan penyebut persamaan untuk *q* dengan volume yang sama itu. Penyebutnya kini tinggal satu ditambah nisbah distribusi masing-masing zat. Fraksi yang tertinggal setelah satu kali ekstraksi adalah *q*A = 1/11 dan *q*B = 1/1,1.

Pada ekstraksi kedua, hanya sebagian dari sisa itu yang kembali tertinggal. Untuk memperoleh fraksi yang terkumpul dalam kedua ekstrak, kita kurangkan kuadrat fraksi sisa tadi dari satu. Jadi, fraksi A yang terambil adalah 1 − (1/11)² = 0,9917. Fraksi B yang terambil adalah 1 − (1/1,1)² = 0,1736. Dengan cara yang sama kita memperoleh tabel berikut.

| *n* | A ke fase 2 | B ke fase 2 |
|---|---|---|
| 1 | 90,9 % | 9,1 % |
| 2 | 99,2 % | 17,4 % |
| 3 | 99,92 % | 24,9 % |
| 5 | 99,9994 % | 37,9 % |

(b) Karena kita mulai dengan satu milimol masing-masing zat, angka fraksi yang terambil juga menyatakan jumlah milimol dalam ekstrak. Kemurnian A kita hitung dengan membagi jumlah A dengan jumlah kedua zat. Untuk ekstrak pertama kita peroleh 0,909/(0,909 + 0,091) = **90,9 %**. Setelah tiga ekstrak digabung, kemurnian A turun menjadi 0,9992/(0,9992 + 0,2487) = **80,1 %**.

**Memahami hasil.** Ekstrak pertama sudah mengambil sekitar 0,909 mmol A. Jadi, untuk semua ekstraksi berikutnya hanya tersisa sekitar 0,091 mmol A di fase 1, sementara B masih sekitar 0,909 mmol. Walaupun fraksi A yang berpindah ke pelarut organik lebih besar daripada fraksi B, jumlah A yang tersedia kini jauh lebih kecil. Akibatnya, pada ekstraksi kedua kita mengambil A dan B sama banyak, masing-masing sekitar 0,083 mmol. Mencampurkan ekstrak yang hanya memuat 50 % A itu ke ekstrak pertama tentu menurunkan kemurniannya. Perolehan kembali dan kemurnian sering bergerak berlawanan arah, dan kita harus memutuskan mana yang lebih penting bagi tujuan analisis.

Jika kita ingin mempertahankan kemurnian, kita dapat menampung fraksi belakangan secara terpisah atau mencuci ekstrak kaya A dengan fase 1 yang baru. Sebagian B akan kembali ke fase 1 bersama sedikit A. Agar A yang ikut berpindah tidak langsung terbuang, kita dapat mempertemukan kedua aliran secara bertahap dalam arah berlawanan. Inilah gagasan ekstraksi lawan arus. Dalam kristalisasi bertingkat Marie Curie, larutan induk yang masih mengandung radium juga diolah lagi.
:::

::: {.contoh}
**Contoh 14.17 · Berapa tahap untuk memperkaya radium?**

Andaikan setiap tahap ideal menghasilkan fraksi kristal dengan nisbah Ra/Ba sebesar α kali nisbah dalam bahan yang masuk ke tahap itu. Kristal terpilih dilarutkan kembali untuk menjadi umpan berikutnya. Berapa tahap utuh paling sedikit yang diperlukan untuk menaikkan nisbah Ra/Ba seribu kali dan sejuta kali jika α bernilai 1,1, 1,5, atau 2,0? Nilai α ini adalah data rekaan untuk membandingkan skenario.

**Rencana.** Ikuti nisbah Ra/Ba dalam fraksi yang kita teruskan. Jika setelah satu tahap nisbahnya menjadi α kali semula, setelah dua tahap nisbahnya menjadi α² kali semula. Misalkan pengayaan yang dituju *G*. Kita mencari bilangan bulat terkecil *n* yang memenuhi αⁿ ≥ *G*.

**Perkiraan.** Untuk α = 2, sepuluh tahap cukup untuk mencapai 2¹⁰ = 1024 kali. Jika setiap tahap hanya menaikkan nisbah 10 %, kita memerlukan jauh lebih banyak tahap. Karena sejuta adalah kuadrat seribu, sasaran kedua memerlukan kira-kira dua kali jumlah tahap pertama.

**Penyelesaian.** Ambil logaritma kedua ruas. Karena α > 1, log α positif sehingga *n* ≥ log *G*/log α. Untuk α = 1,5 dan *G* = 1000, kita memperoleh 17,0366. Walaupun sangat dekat dengan 17, pengayaan 1,5¹⁷ hanya sekitar 985 kali. Kita harus meneruskan ke tahap ke-18.

| α | 10³ kali | 10⁶ kali |
|---|---|---|
| 1,1 | 72,48 → **73** | 144,95 → **145** |
| 1,5 | 17,04 → **18** | 34,07 → **35** |
| 2,0 | 9,97 → **10** | 19,93 → **20** |

**Memahami hasil.** Ketika α mendekati satu, log α mendekati nol. Karena itulah penurunan α dari 2,0 menjadi 1,1 menaikkan kebutuhan dari 10 menjadi 73 tahap untuk sasaran pertama. Pemisahan zat yang sangat mirip, seperti radium dan barium, menuntut kesabaran luar biasa. Hitungan ini hanya mengikuti satu rangkaian fraksi yang makin kaya radium. Kita belum menghitung pengolahan larutan induk, kehilangan saat pemindahan, atau perubahan komposisi antartahap. Tanpa data itu, tabel tidak dapat dipakai untuk menghitung jumlah kristalisasi yang benar-benar dilakukan Curie. Di Bab 15 kita akan menjumpai bentuk logaritmik serupa pada persamaan Fenske.
:::

**Bagaimana radium masuk ke kristal barium?** Untuk mengetahui dari mana pengayaan per tahap berasal, bayangkan satu kristal garam barium yang tumbuh dalam larutan dengan sedikit sekali radium. Ion Ra²⁺ dapat menggantikan sebagian Ba²⁺ dalam kisi tanpa mengubah keseimbangan muatan. Jika seluruh kristal terus bertukar zat dengan larutan sampai setimbang, komposisi bagian dalam maupun permukaan mengikuti komposisi larutan akhir. Keadaan ini disebut **distribusi homogen**.

Kita sekarang membandingkan nisbah mol Ra/Ba dalam kristal dengan nisbah mol Ra/Ba dalam larutan induk. Koefisien perbandingan itu lazim juga ditulis *D*. Dalam persamaan (14.10), *D* membandingkan dua nisbah komposisi. Bedakan dengan *D* pada ekstraksi yang membandingkan dua konsentrasi dan α pada Contoh 14.17 yang membandingkan hasil dengan umpan.

$$\left(\frac{\text{Ra}}{\text{Ba}}\right)_\text{kristal} = D\left(\frac{\text{Ra}}{\text{Ba}}\right)_\text{larutan} \qquad \text{(14.10)}$$

Sekarang bayangkan bagian dalam kristal tidak lagi bertukar ion dengan larutan. Hanya lapisan yang sedang terbentuk yang menyesuaikan diri dengan komposisi larutan saat itu. Setelah tertutup lapisan baru, komposisinya tetap. Seperti lapisan bawang, bagian dekat inti dan bagian dekat permukaan dapat berbeda komposisinya.

Misalkan *u* dan *v* adalah mol Ra dan Ba yang masih di larutan. Selama satu lapisan sangat tipis terbentuk, jumlah yang masuk ke lapisan itu masing-masing −d*u* dan −d*v*. Jika nisbah keduanya λ kali nisbah di larutan saat itu, maka $(-du)/(-dv)=\lambda u/v$. Setelah disusun ulang kita memperoleh $du/u=\lambda\,dv/v$. Penjumlahan perubahan relatif ini dari jumlah awal hingga jumlah akhir, dengan λ tetap, memberi **distribusi logaritmik** atau hukum Doerner–Hoskins.

$$\ln\frac{\text{Ra}_0}{\text{Ra}_\text{larutan}} = \lambda\,\ln\frac{\text{Ba}_0}{\text{Ba}_\text{larutan}} \qquad \text{(14.11)}$$

Ra₀ dan Ba₀ menyatakan mol masing-masing unsur sebelum pengkristalan. Dengan membalik kedua nisbah dan menghilangkan logaritma, kita memperoleh cara baca yang sederhana. Jika fraksi Ba yang masih terlarut sebesar *q*, fraksi Ra yang masih terlarut adalah $q^\lambda$. Karena *q* < 1, pangkat λ > 1 membuat fraksi Ra yang tertinggal jauh lebih kecil daripada fraksi Ba. Koefisien λ untuk pertumbuhan lapisan dan *D* untuk kristal yang setimbang seluruhnya kita beri nilai sama dalam latihan agar pengaruh kedua anggapan mudah dibandingkan.

::: {.contoh}
**Contoh 14.18 · Bawang atau adonan rata?**

Larutan mengandung Ba²⁺ dengan Ra²⁺ renik; gunakan nilai ilustratif *D* = λ = 5. (a) Bila 50 % dan 90 % Ba dikristalkan, berapa fraksi Ra yang masuk kristal menurut distribusi homogen dan menurut distribusi logaritmik? (b) Dalam pemekatan dengan pengumpul (subbab 14.8), berapa fraksi pembawa yang harus diendapkan agar 99,9 % renik terkumpul, bila λ = 5 dan bila λ = 20? Berapa yang terkumpul bila jumlah pembawa yang sama mengendap dengan distribusi homogen (*D* = 5)?

**Rencana.** Nyatakan fraksi Ba yang masuk kristal sebagai *f*. Dari setiap satu mol Ba semula, *f* mol ada di kristal dan 1 − *f* mol masih di larutan. Gunakan kedua jumlah ini untuk menghitung nisbah pada model homogen dan fraksi yang tertinggal pada model logaritmik.

**Perkiraan.** Bila separuh Ba mengkristal, model logaritmik menyisakan 0,5⁵ atau sekitar 3 % Ra dalam larutan. Pada model homogen, Ba terbagi rata sehingga nisbah Ra dalam kristal terhadap Ra dalam larutan langsung sama dengan 5 banding 1. Jadi, sekitar lima perenam atau 83 % Ra masuk kristal. Kita menduga model berlapis akan memberi perolehan kembali lebih tinggi.

**Penyelesaian.** (a) Menurut persamaan (14.10), nisbah mol Ra di kristal terhadap mol Ra di larutan adalah $r=Df/(1-f)$. Jika ada *r* bagian Ra di kristal untuk setiap satu bagian di larutan, fraksi Ra dalam kristal adalah $r/(1+r)$. Dalam model logaritmik, kita cukup mengurangkan fraksi yang tertinggal dari satu.

| Ba mengkristal | *r* | Ra di kristal, homogen | Ra di kristal, logaritmik |
|---|---|---|---|
| 50 % | 5 × 0,50/0,50 = 5 | 5/6 = **83,3 %** | 1 − 0,50⁵ = **96,9 %** |
| 90 % | 5 × 0,90/0,10 = 45 | 45/46 = **97,8 %** | 1 − 0,10⁵ = **99,999 %** |

(b) Untuk menangkap 99,9 % unsur renik, paling banyak 0,001 bagian boleh tertinggal. Dari $(1-f)^\lambda=0{,}001$ kita peroleh $f=1-0{,}001^{1/\lambda}$. Untuk λ = 5 diperlukan **74,9 %** pembawa, sedangkan untuk λ = 20 cukup **29,2 %** pembawa.

Jika kristal setimbang seluruhnya dengan *D* = 5, kedua fraksi pembawa itu memberi hasil berbeda. Untuk *f* = 0,74881 diperoleh *r* ≈ 14,91 sehingga fraksi terkumpul 14,91/15,91 ≈ **93,7 %**. Untuk *f* = 0,29205, *r* ≈ 2,06 sehingga hanya **67,3 %** yang terkumpul.

**Memahami hasil.** Ketika λ > 1, lapisan pertama mengambil Ra dalam proporsi lebih besar daripada Ba. Larutan yang tersisa makin miskin Ra. Jika lapisan awal tidak bertukar lagi, Ra yang sudah masuk tetap tertahan. Bila seluruh kristal sempat menyesuaikan diri dengan larutan akhir, sebagian Ra dapat kembali ke larutan. Itu sebabnya kedua model memberi hasil berbeda meskipun koefisiennya sama.

Untuk mengumpulkan unsur renik, kita ingin mempertahankannya dalam padatan. Dalam gravimetri, bila unsur renik itu pengotor, kita justru ingin menyingkirkannya. Pengaruh pencernaan perlu dinilai dari arah distribusi dan kemampuan ion bertukar kembali. Pembentukan pereaksi secara merata di seluruh larutan (14.6) disebut pengendapan homogen. Istilah itu menerangkan tempat terbentuknya pereaksi dan belum memberi tahu kita apakah bagian dalam kristal seragam.
:::

::: {.otak}
**Otak-atik: sekali banyak atau berkali-kali sedikit?**

Kamu mempunyai 100 mL pelarut untuk mengambil A dengan *D* = 10 dari 100 mL air. Sebelum menghitung, tentukan apa yang berubah bila pelarut dibagi menjadi lima porsi. Tiap porsi kini hanya 20 mL, tetapi setiap kali kita mempertemukan air dengan pelarut yang masih bebas A.

Jika semua pelarut dipakai sekaligus, *q* = 100/(100 + 10 × 100) = 1/11. Jadi, 90,9 % A terambil. Dengan porsi 20 mL, setiap kontak menyisakan 100/(100 + 10 × 20) = 1/3 dari jumlah yang masuk. Sesudah lima kali, sisa (1/3)⁵ ≈ 0,41 %, sehingga **99,59 %** A terambil.

Coba lanjutkan dengan seratus porsi masing-masing 1 mL. Setiap kontak menyisakan 1/1,1 bagian, sehingga setelah seratus kali fraksi sisa sekitar 7,26 × 10⁻⁵. Jika volume total pelarut *V*₂ dibagi menjadi *n* porsi yang sama, sisa akhirnya adalah $(1+DV_2/(nV_1))^{-n}$. Saat *n* makin besar, nilai ini mendekati $\exp(-DV_2/V_1)$, di sini 4,54 × 10⁻⁵. Bentuk yang sama muncul pada pelucutan gas dalam persamaan (14.8). Dengan volume total tetap, keuntungan setiap pembagian tambahan makin kecil, sementara kesempatan kehilangan zat selama pemindahan terus bertambah.
:::

::: {.ilmuwan}
**Jejak ilmuwan · Martin dan Synge: dari mesin ekstraksi ke kromatografi**

Pada akhir 1930-an, Archer Martin dan Richard Synge ingin memisahkan asam amino yang diperoleh dari hidrolisis wol. Mereka memakai turunan asetil asam amino dan membuat mesin yang mempertemukan dua pelarut dalam aliran berlawanan. Mesin itu membantu mereka menganalisis wol, tetapi selama berhari-hari mereka harus bergantian mengawasinya siang dan malam.

Martin kemudian mencoba menata serat wol dan kapas sejajar dalam sebuah tabung. Kapas lebih mudah dibasahi air, sedangkan wol lebih mudah dibasahi kloroform. Harapannya, kedua cairan dapat mengalir berlawanan arah di sepanjang serat. Percobaan itu tidak berjalan seperti yang diharapkan. Namun, ketika memikirkan penyebab kegagalannya, Martin menyadari bahwa satu cairan dapat dibiarkan diam selama cairan yang lain terus bergerak.

Dalam kolom yang mereka kembangkan, air tertahan pada gel silika dan pelarut organik mengalir melewatinya. Zat yang banyak berada dalam air menempuh jarak lebih pendek daripada zat yang lebih banyak berada dalam pelarut yang mengalir. Semakin jauh kedua zat menempuh kolom, semakin jelas perbedaan posisi keduanya. Pada 1941 Martin dan Synge menerbitkan uraian **kromatografi partisi** ini dalam *Biochemical Journal*. Mereka juga mengemukakan kemungkinan memakai gas sebagai fase gerak. Penemuan kromatografi partisi mengantarkan keduanya meraih Hadiah Nobel Kimia 1952.

*Pelajaran untuk kita.* Pada Contoh 14.16 semua ekstrak akhirnya digabungkan. Dalam kolom, perbedaan waktu tempuh memungkinkan kita menampung zat yang keluar lebih dahulu secara terpisah. Satu kolom dapat memberi efek banyak tahap kesetimbangan. Jumlah tahap itu mengukur kinerja kolom dan tidak dapat diperoleh dengan menghitung butiran silika.
:::

::: {.dalam}
**Lebih dalam: dari mana persamaan (14.9) berasal?**

Misalkan jumlah zat semula *Q*. Setelah setimbang, *C*₂ = *DC*₁, dan neraca massa memberi *Q* = *C*₁*V*₁ + *C*₂*V*₂ = *C*₁(*V*₁ + *DV*₂). Fraksi di fase 1 adalah *C*₁*V*₁/*Q* = *V*₁/(*V*₁ + *DV*₂) = *q*. Bila fase 2 dibuang dan diganti yang baru, fase 1 kini berisi *qQ*, dan langkah yang sama memberi *q*²*Q*; setelah *n* kali, *qⁿQ*. Setiap porsi baru bebas zat yang diekstraksi, volume kedua fase tetap antartahap, kesetimbangan tercapai dan *D* tetap. Syarat terakhir perlu mendapat perhatian khusus karena jika zat berdimer, terion, atau berkompleks secara berbeda di kedua fase, *D* bergantung pada konsentrasi dan pada pH, dan Bab 16 akan menunjukkan bagaimana memanfaatkan ketergantungan itu untuk memilih zat yang diekstraksi.

Untuk A dan B dengan $D_\mathrm{A}>D_\mathrm{B}>0$, fraksi yang masuk fase 2 masing-masing berbentuk $1-q=DV_2/(V_1+DV_2)$. Membagi fraksi A dengan fraksi B memberi faktor pengayaan A terhadap B dalam ekstrak dibandingkan dengan umpan.

$$G=\frac{D_\mathrm{A}}{D_\mathrm{B}}\frac{V_1+D_\mathrm{B}V_2}{V_1+D_\mathrm{A}V_2}$$

Pada pecahan kedua, pembilang lebih kecil daripada penyebut. Jadi, pengayaan satu tahap dibatasi oleh *D*A/*D*B. Jika volume fase 2 sangat kecil, pecahan kedua mendekati satu, tetapi jumlah A yang terambil pun kecil. Sebaliknya, volume fase 2 yang sangat besar dapat mengambil hampir semua A sekaligus hampir semua B. Pengayaannya lalu mendekati satu. Dua batas ini menjelaskan mengapa kita perlu memeriksa kembali tujuan pemisahan sebelum memilih volume pelarut.
:::

::: {.kuis}
**Kuis cepat 14.9**

(a) Zat dengan *D* = 4 diekstraksi dari 50 mL air dengan 25 mL pelarut organik. Berapa persen terambil dalam satu kali, dan dalam tiga kali dengan 25 mL baru? (b) Mengapa satu tahap kesetimbangan tidak dapat memperkaya A terhadap B lebih dari *D*A/*D*B?
:::

::: {.inti}
**Inti bab**

- Dalam model sinyal aditif, pengaruh I ditentukan oleh kepekaan relatif *k*I dan nisbah kadar I terhadap A. Bila matriks mengubah kemiringan kalibrasi, periksa kecocokan matriks atau gunakan adisi standar dengan syarat yang sesuai.
- Bandingkan jumlah analit yang diperoleh dengan jumlah awal untuk mendapatkan *R*A. Perubahan nisbah I/A dinyatakan oleh *S*I,A = *R*I/*R*A. Sebelum koreksi perolehan kembali, galat relatif adalah $E=R_\mathrm{A}-1+k_\mathrm{I}R_\mathrm{I}C_\mathrm{I}^\circ/C_\mathrm{A}^\circ$.
- Untuk tahap yang berurutan, kalikan fraksi yang diteruskan. Bila beberapa fraksi digabung, jumlahkan mol atau massa yang terdapat di setiap fraksi.
- Pilih sifat yang membedakan komponen, misalnya ukuran, kerapatan, kelarutan, keatsirian atau afinitas terhadap fase lain. Tentukan apakah pemisahan memanfaatkan pembagian saat setimbang atau perbedaan laju perpindahan.
- Kecepatan Stokes sebanding dengan kuadrat jari-jari. RCF = 1,118 × 10⁻⁵ *rN*² untuk *r* dalam cm dan *N* dalam rpm. Tinggi skala *H* menentukan sebaran pada kesetimbangan. Koloid yang lolos membran 0,45 μm dapat ikut terukur sebagai zat terlarut.
- Bandingkan pH saat ion pertama mencapai batas sisa dengan pH saat ion kedua mulai jenuh. Periksa kemungkinan kompleksasi, perubahan bilangan oksidasi, kopresipitasi, dan pelarutan kembali hidroksida amfoter.
- Jika konsentrasi H₂S molekuler tetap, setiap kenaikan satu satuan pH menaikkan [S²⁻] seratus kali. Pembentukan pereaksi secara merata membantu mengendalikan kejenuhan setempat.
- Pada penguapan, sublimasi dan pengabuan, tentukan apakah kita mengikuti zat yang keluar, residu, atau selisih massa. Pada pelucutan ideal, fraksi yang tertinggal di air adalah $\exp(-H_\mathrm{cc}V_\mathrm{g}/V_\mathrm{c})$.
- Faktor pemekatan *F* memperhitungkan perolehan kembali dan perubahan volume. Membagi batas deteksi alat dengan *F* memberi taksiran ideal. Periksa variasi blangko prosedur dan hasil pengukuran sampel berkadar rendah.
- Dalam ekstraksi berulang dengan porsi baru yang sama, fraksi tersisa adalah *q*ⁿ. Pencucian endapan mengikuti pola serupa untuk pengotor di dalam cairan yang tertahan. Penggabungan ekstrak dapat mengurangi kemurnian walaupun perolehan kembali naik.
- Jika pengayaan tiap tahap tetap sebesar α > 1, jumlah tahap utuh untuk mencapai *G* diperoleh dengan membulatkan log *G*/log α ke atas.
- Dalam kristal campuran, periksa apakah seluruh kristal setimbang dengan larutan akhir atau hanya lapisan yang sedang tumbuh yang setimbang dengan larutan saat itu. Kedua anggapan menghasilkan distribusi homogen dan logaritmik.
:::

::: {.terapan}
**Terapan: pemisahan di industri nikel Indonesia**

Pada pengolahan bijih laterit di Indonesia, misalnya di Pulau Obi, nikel dan kobalt dapat diperoleh bersama sebagai **endapan hidroksida campuran** (*mixed hydroxide precipitate*, MHP). Mengapa kedua logam justru dikumpulkan bersama padahal tujuan kita memisahkan zat? Jawabannya terletak pada pengganggu yang ingin disingkirkan: dalam bijih laterit, besi, aluminium dan magnesium umumnya jauh lebih banyak daripada nikel dan kobalt.

Pada salah satu jalur pengolahan, pelindian dengan asam sulfat pada suhu dan tekanan tinggi (*high pressure acid leaching*, HPAL) memindahkan nikel dan kobalt ke larutan. Sebagian besar besi dapat tertinggal dalam residu sebagai hematit. Ketika larutan dinetralkan bertahap, misalnya dengan batu kapur, besi dan aluminium yang masih terlarut dapat dikurangi sebelum pH dinaikkan lebih lanjut untuk mengendapkan nikel dan kobalt. Pada tahap ini kita ingin sebanyak mungkin magnesium tetap di dalam larutan.

Bagi analis, rendahnya kadar besi dalam MHP baru menjawab separuh persoalan. Kita juga perlu memeriksa berapa banyak nikel yang ikut ke residu besi dan berapa banyak yang tertinggal di larutan akhir. Untuk menyusun neraca, kalikan kadar tiap logam dengan massa padatan atau volume larutan yang bersangkutan. Jika produk berikutnya memerlukan nikel dan kobalt terpisah, perbedaan distribusi keduanya dalam ekstraksi pelarut dapat dimanfaatkan pada tahap lanjutan (Bab 16).
:::

## Menuju bab berikutnya

Saat Marie Curie memisahkan kristal dari larutan induknya, ia memperoleh dua bagian yang sama-sama masih mengandung radium. Dengan melarutkan kembali kristal yang lebih kaya radium, ia dapat menaikkan nisbah Ra/Ba sedikit demi sedikit. Dengan mengolah kembali larutan induk, ia dapat menyelamatkan sebagian radium yang belum ikut mengkristal. Kedua pekerjaan itu menjawab dua pertanyaan yang juga kita ajukan pada tablet di awal bab. Seberapa banyak pengganggu yang masih menyertai analit, dan seberapa banyak analit yang tertinggal di bagian lain?

Sekarang bayangkan kita memanaskan campuran dua cairan. Jika uap yang terbentuk lebih kaya akan salah satu komponen, kita dapat mengembunkannya dan mendapatkan cairan dengan komposisi berbeda dari campuran semula. Cairan hasil pengembunan itu dapat diuapkan lagi, seperti kristal yang tadi kita larutkan dan kristalkan kembali. Di Bab 15 kita akan melihat bagaimana tekanan uap dan hukum Raoult membantu kita memperkirakan komposisi uap pertama, lalu bagaimana kolom **distilasi** mempertemukan uap yang naik dengan cairan yang turun sehingga pengayaan dapat berlangsung berkali-kali.
