# Bab 4 Gas nyata dan batas model ideal

Sebelum mengubah beban pada kedua piston, kita buat satu garis tipis pada masing-masing silinder. Di situlah, menurut perhitungan kita, piston akan berhenti. Garis itu akan memudahkan kita melihat selisih kecil yang mungkin luput bila kita hanya membandingkan kedua piston dari jauh.

Kedua silinder identik dan masing-masing berisi satu mol zat murni. Di kiri ada nitrogen, di kanan karbon dioksida. Suhu kita jaga pada 350 K dan beban kita atur hingga tekanan absolut di dalam masing-masing silinder mencapai 100 bar. Kita anggap piston bergerak tanpa gesekan dan ruang gas diukur dari dasar silinder yang datar. Karena kedua penampang sama, dua volume yang sama akan menempatkan piston pada ketinggian yang sama pula.

Untuk menentukan letak garis tadi, kita memerlukan volume yang ditempati satu mol pada suhu dan tekanan akhir. Kita sudah mengetahui keduanya sehingga dapat langsung membagi $RT$ dengan tekanan. Jika $R$ kita nyatakan dalam liter bar per mol per kelvin, perkalian dengan suhu menghilangkan kelvin dan pembagian dengan tekanan menghilangkan bar. Yang tersisa adalah liter per mol.

Dalam model gas ideal, jenis molekul tidak muncul dalam persamaan volume. Dengan $R=0{,}08314$ L bar K⁻¹ mol⁻¹, kedua piston semestinya berhenti di tanda yang sama.

$$
V_\mathrm{m,ideal}=\frac{RT}{p}=\frac{(0{,}08314\ \mathrm{L\,bar\,K^{-1}\,mol^{-1}})(350\ \mathrm K)}{100\ \mathrm{bar}}=0{,}29099\ \mathrm{L\,mol^{-1}}.
$$

Mari kita tandai posisi itu pada dinding kedua silinder, lalu bandingkan dengan volume dari persamaan acuan masing-masing zat. Persamaan acuan merangkum banyak pengukuran sifat fluida. Angka di bawah adalah hasil hitungan dengan persamaan tersebut melalui CoolProp. Kita akan memakainya sebagai pembanding saat menguji model yang lebih sederhana.

| Gas | Volume satu mol pada 350 K dan 100 bar |
|---|---:|
| N₂ | 0,2988 L |
| CO₂ | 0,1923 L |

![Gambar 4.1 Kedua silinder dibaca dari dasar yang sama. Garis putus-putus menunjukkan volume ideal. Batas atas bidang berwarna menunjukkan posisi piston menurut persamaan acuan. Tinggi bidang sebanding dengan volume.](fig/piston.png)

Piston nitrogen berhenti sedikit lebih tinggi daripada tanda kita. Piston karbon dioksida turun jauh melewatinya. Pada suhu dan tekanan yang sama, tiap mol nitrogen menempati ruang lebih besar daripada yang kita duga, sedangkan tiap mol CO₂ menempati ruang lebih kecil. Sebelum mencoba menjelaskan perbedaan arah ini, kita perlu mengukur besarnya penyimpangan dengan cara yang sama bagi kedua gas.

::: {.kuis}
**Pertanyaan pembuka**

1. Bagaimana kita membandingkan penyimpangan kedua gas dengan satu angka tanpa satuan?
2. Jika suatu gas tepat memenuhi $pV=nRT$ pada satu tekanan, apa yang perlu diperiksa sebelum memakai persamaan itu pada tekanan lain?
3. Bagaimana jarak antarmolekul menentukan apakah dua molekul saling menarik atau menolak?
4. Mengapa kita perlu mengoreksi volume dan tekanan sekaligus ketika gas makin rapat?
5. Mengapa pada suhu tertentu kita dapat mengembunkan uap dengan menekannya, sedangkan pada suhu lain cairan tidak pernah terbentuk, sekuat apa pun kita menekan?
6. Mengapa sedikit perubahan tekanan di dekat titik kritis dapat mengubah kemampuan CO₂ melarutkan kafein?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mengikuti penyelidikan dua gas ini, kamu dapat melakukan sembilan hal berikut.

1. Menghitung faktor kompresi dan menyatakan galat relatif dengan acuan yang jelas.
2. Menghubungkan tarikan dan tolakan dengan tekanan gas pada volume tetap.
3. Membedakan jarak saat gaya nol dari jarak saat energi potensial nol.
4. Menghitung tekanan dan isi tabung dengan persamaan van der Waals.
5. Menafsirkan akar persamaan kubik dan membaca daerah dua fase pada isoterm.
6. Menurunkan tetapan kritis serta membandingkan dua gas pada keadaan sehubungan.
7. Memperkirakan penyimpangan pada tekanan rendah dari koefisien virial dan suhu Boyle.
8. Menguji ketelitian beberapa persamaan keadaan terhadap nilai acuan.
9. Menentukan daerah superkritis dan menjelaskan cara tekanan memengaruhi proses ekstraksi.
:::

::: {.mat}
**Prasyarat**

Gunakan tekanan absolut dan suhu dalam kelvin. Ingat kembali volume molar $V_\mathrm{m}=V/n$ dan persamaan gas ideal di subbab 2.4 serta hubungan suhu dengan gerak molekul di subbab 3.3. Untuk membaca kurva, perhatikan arah perubahan dan kemiringannya seperti di subbab 1.7.
:::

::: {.strategi}
**Jalur baca**

**Saat pertama membaca**, ikuti 4.1, 4.2, 4.4, 4.5, lalu bagian awal 4.6 sampai kuis pertamanya. Urutan ini membawa kita dari dua piston yang berhenti di tempat berbeda ke penjelasannya, lalu ke syarat agar gas dapat mengembun. Kotak *Lebih dalam* tentang luas Maxwell dan penurunan titik kritis boleh dilewati dahulu.

**Pendalaman.** Subbab 4.3 memberi bentuk pada tarikan dan tolakan yang sudah kita bahas dengan kata-kata. Sisa 4.6 membandingkan gas pada skala kritisnya masing-masing. Subbab 4.7 memperlihatkan mengapa sebuah model dapat tepat di satu tekanan tetapi meleset di tekanan lain.

**Pencarian kembali.** Untuk menghitung isi tabung bertekanan, lihat Contoh 4.12. Untuk membandingkan keadaan pada skala kritis, lihat Contoh 4.17. Untuk koreksi pada tekanan rendah, pakai Contoh 4.19. Bila persamaan kubik memberi tiga akar, Contoh 4.14 menunjukkan cara memilihnya.

**Cek setelah contoh.** Setelah Contoh 4.2, kalikan tekanan ideal dengan faktor kompresi yang kamu peroleh. Hasilnya harus mengembalikan 40,0 bar sampai batas pembulatan. Jika hasilnya justru melebihi tekanan ideal, periksa urutan pembagian dan pastikan kedua tekanan dibandingkan pada volume yang sama.
:::

## 4.1 Faktor kompresi $Z$

Pada Gambar 4.1 kita segera melihat bahwa untuk CO₂ garis penanda kita terlalu tinggi. Namun, kita juga bisa membuat selisih ketinggian itu menjadi dua kali lebih besar tanpa mengubah sifat gas sama sekali. Caranya cukup dengan memakai silinder yang luas penampangnya setengah kali semula. Itulah sebabnya kita beralih dari tinggi ke volume. Masih ada satu pilihan lagi yang perlu kita buat sebelum membandingkan dua sampel yang ukurannya berbeda.

Selisih volume sebesar 0,01 L terasa kecil bila volume gas mencapai beberapa liter. Untuk sampel yang hanya menempati 0,02 L, selisih yang sama berarti separuh volumenya. Agar ukuran penyimpangan tidak bergantung pada banyaknya sampel, kita bagi volume molar gas dengan volume molar ideal pada suhu dan tekanan yang sama. Rasio ini disebut **faktor kompresi**.

$$
Z = \frac{V_\text{m}}{V_{\text{m,ideal}}} = \frac{pV_\text{m}}{RT} , \qquad \text{(4.1)}
$$

dengan $V_{\text{m,ideal}} = RT/p$ volume molar gas ideal. Untuk gas ideal, $Z = 1$ pada semua kondisi. Untuk gas nyata, *Z* memberi tahu kita ke arah mana gas itu menyimpang.

* Bila $Z < 1$, gas menempati volume lebih kecil daripada ramalan ideal.
* Bila $Z > 1$, gas menempati volume lebih besar daripada ramalan ideal.

Dalam kedua silinder tadi, satuan L mol⁻¹ pada pembilang dan penyebut saling menghapus. Dengan menyimpan angka sebelum pembulatan, kita memperoleh

$$
Z_{\mathrm{N_2}}\approx\frac{0{,}2988\ \mathrm{L\,mol^{-1}}}{0{,}2910\ \mathrm{L\,mol^{-1}}}\approx1{,}027,\qquad
Z_{\mathrm{CO_2}}\approx\frac{0{,}1923\ \mathrm{L\,mol^{-1}}}{0{,}2910\ \mathrm{L\,mol^{-1}}}\approx0{,}661.
$$

Untuk menaksir volume tabung, kita mungkin ingin tahu seberapa besar kesalahan jika memakai angka ideal. Sekarang pembaginya adalah volume acuan. Karena $V_{\mathrm{m,ideal}}/V_\mathrm{m}=1/Z$, galat relatif bertanda adalah $(1/Z-1)\times100\%$. Ramalan ideal untuk N₂ terlalu rendah 2,6%, sedangkan untuk CO₂ terlalu tinggi 51,3%. Jika toleransinya 5%, kita bisa memakai persamaan ideal untuk satu silinder saja.

::: {.contoh}
**Contoh 4.1 · Bisakah skala silinder membedakan kedua ramalan?**

Pada Gambar 4.1, misalkan luas penampang dalam tiap silinder 20,0 cm². Berapa jauh setiap piston dari garis ideal jika kita memakai hasil acuan? Skala terkecil penggaris yang tersedia 1 mm.

**Perkiraan.** Selisih untuk N₂ kurang dari 10 mL. Karena lapisan setinggi 1 cm menampung 20 mL, kita mengharapkan pergeseran kurang dari setengah sentimeter. CO₂ seharusnya bergeser beberapa sentimeter.

**Penyelesaian.** Untuk penampang seragam, perubahan volume sama dengan luas penampang dikalikan perubahan tinggi. Kita ambil arah ke atas positif dan menulis $\Delta h=(V-V_\mathrm{ideal})/A$. Selisih volume dalam cm³ dibagi luas dalam cm² memberi tinggi dalam cm. Untuk satu mol N₂ selisihnya sekitar $298{,}8-291{,}0=+7{,}8$ cm³, sehingga piston berada sekitar $7{,}8/20{,}0=0{,}39$ cm di atas garis. Untuk CO₂ selisihnya $192{,}3-291{,}0=-98{,}7$ cm³. Pistonnya sekitar 4,94 cm di bawah garis.

**Memahami hasil.** Kedua pergeseran lebih besar daripada satu pembagian skala. Untuk nitrogen selisihnya hanya sekitar empat garis kecil. Jika kedua titik nol penggaris ternyata berbeda beberapa milimeter, urutan piston nitrogen terhadap tanda ideal bisa terbaca keliru. Menyamakan acuan tinggi merupakan bagian dari percobaan.
:::

### Ketika volume sudah ditetapkan

Pada kedua silinder tadi, beban menentukan tekanan dan piston bebas mencari tempatnya. Sekarang kunci piston. Kita masih dapat membandingkan gas dengan ramalan ideal, tetapi kini besaran yang kita baca adalah tekanan. Bagi tekanan gas dengan $p_\mathrm{ideal}=RT/V_\mathrm{m}$ pada suhu dan volume molar yang sama. Hasilnya $p/(RT/V_\mathrm{m})=pV_\mathrm{m}/(RT)$. Jadi kedua percobaan menghasilkan rumus $Z$ yang sama meskipun skala alat yang kita baca berlainan.

::: {.contoh}
**Contoh 4.2 · Menghitung faktor kompresi dari data**

Satu mol CO₂ dikurung dalam wadah 0,500 L pada 300 K. Untuk latihan ini, anggap tekanannya 40,0 bar. (a) Hitung *Z*. (b) Berapa tekanan yang diramalkan persamaan gas ideal, dan berapa persen kesalahannya?

**Perkiraan.** Pada 300 K, nilai *RT* mendekati 25 L bar mol⁻¹. Membaginya dengan setengah liter per mol memberi tekanan ideal sekitar 50 bar. Tekanan yang diberikan hanya sekitar empat perlima nilai itu, sehingga kita menduga *Z* dekat 0,8.

**Penyelesaian.** (a) Kita gunakan bentuk $pV_\mathrm{m}/(RT)$ dengan $R = 0{,}083\,14$ L bar K⁻¹ mol⁻¹. Pembilang dan penyebut kini sama-sama bersatuan L bar mol⁻¹.
$$
Z = \frac{(40{,}0\ \text{bar})(0{,}500\ \text{L mol}^{-1})}{(0{,}083\,14\ \text{L bar K}^{-1}\text{mol}^{-1})(300\ \text{K})} = 0{,}802 .
$$
(b) Pada volume yang dikunci, tekanan ideal $p=RT/V_\mathrm{m}=24{,}942/0{,}500=49{,}884$ bar. Dibandingkan dengan angka ilustrasi, galatnya $(49{,}884-40{,}0)/40{,}0\times100\%\approx24{,}7\%$.

**Memahami hasil.** Dua persentase muncul karena pembaginya berbeda. Dibandingkan dengan 49,9 bar, tekanan 40,0 bar lebih rendah sekitar 20%. Untuk menilai kesalahan ramalan, kita memakai 40,0 bar sebagai acuan. Selisih 9,9 bar itu sekarang merupakan sekitar 25% dari nilai acuan.
:::

### Dua orang memakai nilai yang sama dan membuat kesalahan yang berbeda

Misalkan pada suatu suhu dan tekanan, satu mol gas ideal akan menempati 25,0 L. Pengukuran pada gas yang kita pelajari memberi 20,0 L untuk satu mol. Dalam ilustrasi ini faktor kompresinya $Z=20{,}0/25{,}0=0{,}800$. Kita akan mengikuti angka 0,800 itu dari meja seorang peneliti ke meja rekannya.

Peneliti pertama sudah mengetahui bahwa jumlah gasnya satu mol. Ia perlu memperkirakan volume satu mol gas untuk memilih skala alat ukur. Karena menganggap gasnya ideal, ia memilih alat dengan skala sampai sekitar 25,0 L. Ketika volume yang diukur ternyata hanya 20,0 L, ramalannya kelebihan 5,0 L. Untuk menyatakan besar kesalahan ramalan terhadap hasil pengukuran, ia membagi 5,0 L dengan **20,0 L yang terukur**. Hasilnya 25%.

Rekannya menghadapi persoalan terbalik. Di dalam bejana 20,0 L sudah ada gas pada suhu dan tekanan tadi. Ia perlu melaporkan jumlah molnya. Karena mengira setiap mol memerlukan 25,0 L, ia membagi 20,0 L dengan 25,0 L mol⁻¹ dan melaporkan 0,800 mol. Padahal menurut pengukuran pertama, ruang itu memuat tepat 1,00 mol pada ketelitian yang kita pakai. Laporannya kekurangan 0,200 mol dari 1,00 mol, atau 20%.

Kedua hasil itu dapat kita periksa langsung melalui definisi $Z$. Peneliti pertama mengetahui jumlah gasnya. Perbandingan volume ideal terhadap volume nyata yang ia peroleh adalah

$$
\frac{V_\text{ideal}}{V_\text{nyata}}=\frac{nRT/p}{V_\text{nyata}}=\frac{1}{Z}.
$$

Rekannya mengetahui volumenya. Perbandingan jumlah mol ideal terhadap jumlah mol nyata justru sama dengan *Z*.

$$
\frac{n_\text{ideal}}{n_\text{nyata}}=\frac{pV/(RT)}{n_\text{nyata}}=Z.
$$

Bila gas mendekati perilaku ideal, kedua perbandingan itu sama-sama mendekati satu. Selama penyimpangannya kecil, kedua galat relatif tampak hampir sama besar sehingga kita mudah melewatkan perbedaannya. Angka 0,800 sengaja dipilih agar perbedaan itu terlihat. Saat membaca laporan bahwa suatu gas menyimpang sekian persen, tanyakan dua hal, yaitu besaran apa yang diramalkan dan angka mana yang dijadikan pembagi.

### Satu titik pertemuan dan dua macam pembanding

Gambar 4.2 mempertahankan suhu 350 K sambil mengubah tekanan. Garis-garisnya dihitung dengan **model van der Waals** yang akan kita bangun di subbab 4.4. Perhatikan dahulu ujung kirinya. Ketika tekanan mendekati nol, semua kurva menuju satu. Interaksi antarmolekul makin jarang berpengaruh karena molekul makin berjauhan. Pada 100 bar, baca juga letak kedua tanda silang. Itulah nilai acuan dari pembuka. Jarak vertikal tanda silang dari kurva gas yang sama menunjukkan keterbatasan model.

![Gambar 4.2 Faktor kompresi pada 350 K dari perhitungan van der Waals. Garis mendatar menandai ramalan ideal. Tanda silang menunjukkan hitungan acuan CoolProp. Tiga lingkaran pada kurva CO₂ menunjukkan keadaan yang akan kita uji.](fig/kompresi.png)

::: {.otak}
**Otak-atik · Seberapa jauh kita boleh bergeser?**

Ikuti kurva CO₂ setelah melewati titik terendahnya. Di sekitar 450 bar, kurva hampir tepat memotong garis $Z=1$. Tutup angka di bawah 400 dan 500 bar dan duga apakah kedua nilainya akan berada di sisi yang sama dari garis acuan.

| Tekanan (bar) | 400 | 450 | 500 |
|---|---:|---:|---:|
| $Z$ hitungan | 0,913 | 1,001 | 1,089 |

Misalkan kita ingin membandingkan kedua model dan hanya menerima selisih volume sampai 1% dari volume **ideal**. Ukurannya adalah $100|Z-1|\%$. Titik tengah lolos dengan selisih sekitar 0,1%. Di sebelah kiri volumenya 8,7% lebih kecil dan di sebelah kanan 8,9% lebih besar. Kita tidak dapat memakai persamaan ideal untuk menggantikan kurva van der Waals di seluruh rentang 400–500 bar dengan toleransi tadi. Untuk menentukan batas yang lebih dekat, ulangi pengujian dengan langkah tekanan yang lebih kecil.
:::

Bila langkahnya diperkecil menjadi 5 bar, model memberi $Z=0{,}99240$ pada 445 bar dan $Z=1{,}00995$ pada 455 bar. Keduanya masih memenuhi batas 1%. Pada 440 dan 460 bar, selisihnya sudah mencapai 1,64% dan 1,87%. Jadi kita telah mengapit kedua batas daerah itu dalam model.

::: {.awas}
**Garis mana yang sedang kita uji?** Lihat tanda silang pada 450 bar. Untuk CO₂, perhitungan acuan memberi $Z=0{,}7903$. Jika kita memakai persamaan ideal, volume yang kita ramalkan terlalu besar sekitar $(1/0{,}7903-1)\times100\%=26{,}5\%$. Menurut persamaan acuan itu, CO₂ pada 350 K baru kembali ke $Z=1$ di sekitar 614 bar, jauh di luar rentang gambar. Kita baru saja menemukan tempat dua persamaan sederhana hampir sepakat. Untuk memutuskan apakah salah satunya cukup teliti bagi CO₂, kita tetap memerlukan pembanding dari luar kedua persamaan itu.
:::

::: {.contoh}
**Contoh 4.3 · Dua ramalan yang nyaris berimpit**

Pada 350 K dan 450 bar sebuah laporan menyatakan bahwa model van der Waals memperbaiki taksiran volume ideal untuk CO₂. Uji pernyataan itu terhadap acuan dengan angka sebelum pembulatan, yaitu $Z=1{,}00118$ untuk model dan 0,79029 untuk acuan.

**Perkiraan.** Kedua ramalan berada di atas acuan. Karena nilai van der Waals sedikit lebih tinggi, kita menduga ia justru sedikit lebih jauh.

**Penyelesaian.** Untuk membandingkan volume molar pada suhu dan tekanan yang sama, setiap nilai $Z$ dikalikan faktor $RT/p$ yang sama. Faktor ini saling menghapus dalam rasio, sehingga galat volume model dapat dihitung sebagai $(Z_\mathrm{model}/Z_\mathrm{acuan}-1)\times100\%$. Untuk van der Waals kita peroleh $(1{,}00118/0{,}79029-1)\times100\%=26{,}7\%$. Untuk gas ideal nilainya 26,5%.

**Memahami hasil.** Pada titik ini jarak antara dua prediksi hanya sekitar 0,15 poin persentase sebelum pembulatan, sedangkan keduanya meleset lebih dari seperempat volume acuan. Dua model yang sepakat belum tentu dua model yang benar.
:::

::: {.kuis}
**Kuis cepat 4.1** Untuk suatu gas, $Z = 1{,}10$ pada kondisi tertentu. Apakah volume molarnya lebih besar atau lebih kecil daripada gas ideal pada suhu dan tekanan yang sama? Nyatakan selisihnya sebagai persentase terhadap volume ideal.
:::
