# Bab 11 Potensial kimia dan komposisi

Dua bejana berleher sempit masing-masing berisi 10,0 L campuran etanol dan air pada 25 °C. Dalam bejana pertama, 95% molekulnya adalah air. Dalam bejana kedua hanya 10%. Ke dalam setiap bejana kita tuangkan 18 g air, yaitu satu mol, lalu kita tunggu sampai campurannya merata dan suhunya kembali 25 °C. Pada bejana pertama, volume bertambah 18,1 mL. Pada bejana kedua, pertambahannya hanya 14,8 mL.

![Gambar 11.1 Satu mol air ditambahkan ke dua campuran yang volumenya sama. Bandingkan pertambahan volume di leher kedua bejana. Angkanya dihitung dari tabel massa jenis campuran etanol dan air pada 25 °C. Tinggi cairan di leher digambar tanpa skala.](fig/dua-bejana.png){width=82%}

Hasil pada bejana pertama terasa wajar. Satu mol air murni menempati 18,07 mL, dan di sana air masuk ke lingkungan yang hampir seluruhnya air. Dari hasil itu saja kita mungkin menyimpulkan bahwa satu mol air selalu membawa sekitar 18 mL ke mana pun ia dituang. Bejana kedua menolak kesimpulan itu. Air yang ditambahkan berasal dari botol yang sama dan jumlahnya juga sama. Tidak ada cairan yang tumpah, dan massanya dapat kita periksa dengan neraca. Yang berbeda adalah molekul-molekul yang sudah ada di dalam bejana.

Jadi, untuk meramalkan volume campuran, angka dari tabel zat murni tidak cukup. Kita memerlukan besaran yang menyatakan apa yang terjadi ketika sedikit zat ditambahkan **ke campuran tertentu**. Di bab ini kita membangunnya dari volume, karena volume dapat dilihat dan diukur. Sesudah itu kita memakai cara baca yang sama untuk energi Gibbs. Hasilnya adalah potensial kimia dalam campuran, yang menentukan ke mana setiap zat berpindah.

::: {.kuis}
**Pertanyaan pembuka**

1. Berapa keterangan yang diperlukan supaya orang lain dapat menyiapkan campuran yang sama?
2. Mengapa satu mol air menambah volume yang berbeda pada kedua bejana?
3. Bagaimana satu garis lurus pada grafik dapat memberi sumbangan kedua komponen sekaligus?
4. Apa beda energi Gibbs rata-rata per mol campuran dengan potensial kimia salah satu komponennya?
5. Bila sumbangan satu komponen naik, dapatkah sumbangan komponen lain ikut naik?
6. Mengapa rumus gas ideal masih berguna untuk gas yang tidak ideal?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Menyatakan komposisi dalam fraksi mol, molalitas, dan konsentrasi, serta memilih skala yang sesuai dengan percobaan.
2. Menjelaskan volume molar parsial sebagai kemiringan dan menyebutkan apa yang dijaga tetap.
3. Membaca volume molar parsial kedua komponen dari satu garis singgung.
4. Membedakan potensial kimia dari energi Gibbs rata-rata per mol dan memakainya untuk menentukan arah perpindahan zat.
5. Menghitung besaran total campuran dari besaran molar parsial dan menjelaskan mengapa penjumlahannya berlaku.
6. Memakai persamaan Gibbs–Duhem untuk memeriksa data dan menghitung perubahan potensial kimia komponen lain.
7. Menghitung potensial kimia gas ideal, energi Gibbs pencampuran, dan koefisien fugasitas, serta menilai ketelitian modelnya.
8. Membedakan kalor pelarutan integral dari kalor pelarutan diferensial.
9. Menuliskan syarat kesetimbangan ketika ada medan gravitasi, sentrifugal, atau listrik.
:::

::: {.mat}
**Prasyarat**

Dari Bab 10 kita membawa syarat kesetimbangan dua fase zat murni, yaitu potensial kimia yang sama (subbab 10.2). Dari Bab 9 kita memakai $dG = -S\,dT + V\,dp$ untuk jumlah zat yang tetap (subbab 9.4) dan perubahan energi Gibbs gas ideal dengan tekanan (subbab 9.9). Dari Bab 2 kita memakai fraksi mol dan tekanan parsial (subbab 2.6), sedangkan dari Bab 4 faktor kompresi dan koefisien virial (subbab 4.1 dan 4.7).

**Kemiringan dengan beberapa hal yang ditahan.** Volume campuran bergantung pada suhu, tekanan, jumlah mol etanol, dan jumlah mol air. Tulisan

$$
\left(\frac{\partial V}{\partial n_\text{E}}\right)_{T,\,p,\,n_\text{W}}
$$

dibaca sebagai berikut. Ubah sedikit jumlah etanol $n_\text{E}$, tahan ketiga besaran di kaki tanda kurung, lalu bagi perubahan volume dengan perubahan jumlah etanol itu. Seandainya 0,010 mol etanol menambah 0,55 cm³, kemiringannya sekitar 55 cm³ mol⁻¹. Tanda ∂ hanya mengingatkan bahwa ada variabel lain yang sedang ditahan.

**Perubahan hasil kali.** Bila dua besaran $n$ dan $\mu$ sama-sama berubah sedikit, hasil kalinya berubah sebesar $n\,d\mu + \mu\,dn$. Bayangkan persegi panjang dengan sisi *n* dan μ. Luasnya bertambah oleh satu lajur di setiap sisi, sedangkan pojok kecil $dn\,d\mu$ dapat diabaikan. Kita memakainya di subbab 11.6.
:::

::: {.strategi}
**Jalur baca**

**Pembacaan pertama.** Ikuti subbab 11.1 sampai 11.6 berurutan, lalu baca subbab 11.7 sampai *Energi Gibbs pencampuran*. Bila arti kemiringan dan rata-rata masih tertukar, berhentilah di Contoh 11.8 dan kembali ke Gambar 11.5 sebelum melanjutkan. Kotak *Lebih dalam* boleh dilewati.

**Pendalaman.** Fugasitas di bagian akhir 11.7 diperlukan ketika gas bertekanan tinggi ikut bereaksi, misalnya di Bab 15. Subbab 11.8 menghubungkan kemiringan dengan kalor pelarutan. Subbab 11.9 boleh ditunda sampai kamu memerlukan potensial listrik di Bab 16. Bab 12 tidak memerlukan ketiganya.

**Pencarian kembali.** Untuk membaca volume molar parsial dari grafik, lihat Contoh 11.6. Untuk menentukan arah perpindahan, lihat Contoh 11.9. Untuk memeriksa apakah dua set data saling cocok, lihat Contoh 11.14.

**Cek setelah contoh.** Setiap kali memperoleh dua besaran molar parsial, kalikan masing-masing dengan jumlah molnya lalu jumlahkan. Hasilnya harus kembali ke besaran total yang diukur. Bila tidak, periksa apakah kedua nilai itu benar-benar berasal dari komposisi yang sama.
:::

## 11.1 Komposisi dan variabel bebas

Seorang rekan ingin menyiapkan ulang isi bejana kedua di laboratorium lain. Keterangan apa saja yang harus kita kirimkan? Suhu dan tekanan jelas diperlukan, karena volume cairan berubah bersama keduanya. Kita juga harus menyebut isinya. Untuk itu ada beberapa cara, dan setiap cara membagi dengan sesuatu yang berbeda.

**Fraksi mol** membandingkan jumlah mol satu komponen dengan jumlah mol seluruh campuran,

$$
x_\text{J} = \frac{n_\text{J}}{n_\text{total}} . \qquad \text{(11.1)}
$$

Skala ini memperlakukan semua komponen setara dan berlaku dari zat murni sampai larutan sangat encer. Karena yang dibandingkan adalah banyaknya molekul, kita akan paling sering memakainya untuk teori. **Molalitas** *b* membagi jumlah mol zat terlarut dengan massa pelarut dalam kilogram. **Konsentrasi** *c* membagi jumlah mol zat terlarut dengan volume larutan. Pelarut adalah komponen yang kita pilih sebagai medium, biasanya yang terbanyak.

::: {.contoh}
**Contoh 11.1 · Satu larutan, empat angka**

Suatu larutan mengandung 40,0% massa etanol. Pada 25 °C massa jenisnya 0,9315 g mL⁻¹. Massa molar etanol 46,07 g mol⁻¹ dan air 18,02 g mol⁻¹. Hitung (a) fraksi mol etanol, (b) molalitas etanol dalam air, (c) konsentrasinya, dan (d) kadar etanol dalam persen volume, yaitu volume etanol murni (massa jenis 0,7850 g mL⁻¹) per 100 mL larutan.

**Perkiraan.** Satu molekul etanol sekitar dua setengah kali lebih berat daripada satu molekul air. Karena itu 40% massa etanol harus berarti jauh kurang dari 40% molekul. Sebaliknya, etanol lebih ringan per mililiter daripada air, sehingga persen volumenya akan lebih dari 40.

**Rencana.** Ambil 1000 g larutan. Di dalamnya ada 400 g etanol dan 600 g air. Setiap skala tinggal memilih pembaginya.

**Penyelesaian.** Jumlah molnya $400/46{,}07 = 8{,}683$ mol etanol dan $600/18{,}02 = 33{,}30$ mol air.

(a) $x_\text{E} = 8{,}683/(8{,}683 + 33{,}30) = 0{,}207$.

(b) Pelarutnya 0,600 kg air, sehingga $b = 8{,}683/0{,}600 = 14{,}5$ mol kg⁻¹.

(c) Volume larutan $1000/0{,}9315 = 1073{,}5$ mL, sehingga $c = 8{,}683/1{,}0735 = 8{,}09$ mol L⁻¹.

(d) Etanol sebanyak 400 g bervolume $400/0{,}7850 = 509{,}6$ mL ketika murni. Kadarnya $509{,}6/1073{,}5 = 47{,}5\%$ volume.

**Memahami hasil.** Larutan yang sama disebut 40%, 21%, atau 47% bergantung pada pembaginya. Tidak ada yang keliru, asalkan skalanya ditulis. Perhatikan juga bagian (d). Bila 600 g air dihitung dengan cara yang sama, volumenya 601,8 mL. Jumlah volume kedua zat murni 1111 mL, sedangkan larutannya hanya 1074 mL. Penyusutan itu sudah tersimpan di dalam data massa jenis.
:::

### Skala mana yang tahan terhadap pemanasan?

Bayangkan larutan etanol 20% massa dalam labu tertutup dihangatkan dari 20 ke 30 °C. Massa kedua zat tidak berubah, jadi fraksi mol dan molalitasnya juga tidak berubah. Volume larutannya memuai. Konsentrasi, yang dibagi dengan volume, karena itu turun walaupun tidak satu molekul pun keluar.

::: {.contoh}
**Contoh 11.2 · Konsentrasi yang turun tanpa kehilangan zat**

Massa jenis larutan etanol 20,0% massa adalah 0,96864 g mL⁻¹ pada 20 °C dan 0,96395 g mL⁻¹ pada 30 °C. Hitung molalitas dan konsentrasinya pada kedua suhu.

**Perkiraan.** Massa jenis turun sekitar setengah persen. Konsentrasi seharusnya turun dengan persentase yang sama.

**Penyelesaian.** Dalam 1000 g larutan ada $200/46{,}07 = 4{,}341$ mol etanol dan 0,800 kg air. Molalitasnya 5,43 mol kg⁻¹ pada kedua suhu.

Volume larutan 1032,4 mL pada 20 °C dan 1037,4 mL pada 30 °C, sehingga konsentrasinya 4,205 dan 4,185 mol L⁻¹.

**Memahami hasil.** Penurunannya 0,48%, sesuai dengan dugaan. Untuk titrasi pada suhu kamar perbedaan ini sering dapat diabaikan. Untuk percobaan yang suhunya memang diubah, misalnya pengukuran titik beku dan titik didih di Bab 12, kita memilih molalitas atau fraksi mol. Dengan begitu perubahan yang kita amati berasal dari larutannya dan tidak bercampur dengan pemuaian.
:::

### Berapa banyak yang boleh dipilih?

Fraksi mol semua komponen berjumlah satu. Untuk campuran dua komponen, begitu kita menyebut $x_\text{E} = 0{,}90$, fraksi mol air sudah pasti 0,10. Dari *C* komponen hanya *C* − 1 fraksi mol yang dapat dipilih bebas. Bersama suhu dan tekanan, keadaan **intensif** satu fase campuran ditentukan oleh *C* + 1 angka. Untuk zat murni jumlahnya dua, sesuai dengan aturan fase di subbab 10.7.

Rekan kita masih memerlukan satu angka lagi bila ingin meniru ukuran sampelnya, misalnya jumlah mol seluruhnya. Volume 10,0 L dan volume 1,00 L dari campuran yang sama mempunyai suhu, tekanan, dan fraksi mol yang sama. Yang berbeda hanya ukurannya.

Ada dua cara mengubah campuran yang perlu kita bedakan sejak sekarang. Kita dapat menuangkan campuran yang **sama** ke dalam bejana. Jumlah etanol dan air bertambah bersama-sama, dan komposisinya tetap. Kita juga dapat menuangkan air saja. Jumlah etanol tetap, tetapi fraksi molnya turun. Pada cara pertama volume bertambah sebanding dengan jumlah campuran yang dituang. Pada cara kedua, setiap mol air masuk ke lingkungan yang sedikit berbeda dari sebelumnya. Kedua bejana pada pembuka mengalami cara kedua.

::: {.contoh}
**Contoh 11.3 · Cukupkah keterangannya?**

Berapa angka yang diperlukan untuk menetapkan (a) keadaan intensif udara yang dianggap terdiri atas N₂, O₂, dan Ar; (b) volume sampel udara itu; (c) keadaan intensif larutan garam dalam air, bila garamnya dihitung sebagai satu komponen?

**Perkiraan.** Setiap komponen tambahan seharusnya menambah satu pilihan, sebab kita dapat mengubah kadarnya sendiri.

**Penyelesaian.** (a) Ada tiga komponen, jadi dua fraksi mol bebas. Ditambah suhu dan tekanan, jumlahnya empat angka. (b) Volume bersifat ekstensif, jadi perlu satu angka lagi tentang ukuran sampel, misalnya jumlah mol. Jumlahnya lima. (c) Dua komponen memberi satu fraksi mol bebas. Bersama suhu dan tekanan, jumlahnya tiga.

**Memahami hasil.** Pada bagian (c) kita menghitung garam sebagai satu komponen meskipun di dalam air ia terurai menjadi dua jenis ion. Jumlah kation dan anion terikat oleh kenetralan muatan, sehingga keduanya tidak dapat dipilih sendiri-sendiri. Yang dihitung adalah banyaknya kadar yang benar-benar dapat kita ubah secara terpisah.
:::

### Dua label untuk larutan yang sama

Pada satu botol tertulis “10,0% massa zat terlarut”. Pada lembar kerja, kita diminta mencatat jumlah mol zat terlarut per kilogram pelarut. Andaikan massa molar zat itu 50,0 g per mol. Tidak ada keterangan tentang volume isi botol. Kita dapat menyelesaikan perhitungan ini bahkan tanpa membuka tutupnya.

Pilih 100 g larutan sebagai dasar hitung. Pilihan ini memudahkan kita membaca persen massa langsung dalam gram. Dari 100 g tadi, sebanyak 10,0 g adalah zat terlarut dan sisanya 90,0 g pelarut. Ada $10{,}0/50{,}0=0{,}200$ mol zat terlarut. Karena setiap kilogram yang dimaksud pada lembar kerja hanya mencakup pelarut, kita membagi jumlah itu dengan 0,0900 kg. Molalitasnya 2,22 mol per kilogram pelarut.

Andaikan kita tadi membagi dengan 0,100 kg. Hasilnya 2,00 mol per kilogram **larutan**. Angka itu juga berguna. Bila seluruh larutan dalam botol bermassa setengah kilogram, kita langsung tahu bahwa di dalamnya ada 1,00 mol zat terlarut. Menuliskan apa yang ditimbang sesudah kata “kilogram” mencegah kedua angka ini tertukar.

Sekarang coba isi kolom yang meminta mol per liter larutan. Kita tahu jumlah mol dalam 100 g tadi, tetapi belum tahu sampai tanda berapa 100 g itu akan mengisi gelas ukur. Di sinilah massa jenis pada suhu pengukuran dibutuhkan. Jika nilainya 1,05 g per mililiter, volume 100 g larutan adalah 95,2 mL dan konsentrasinya 2,10 mol per liter. Setiap perubahan penyebut mengharuskan kita mengenali kembali bagian sampel yang dijadikan pembanding.

::: {.kuis}
**Kuis cepat 11.1** Sebotol larutan gula dibekukan sebagian. Es yang terbentuk hampir murni dan dikeluarkan dari botol. Apa yang terjadi pada fraksi mol gula di dalam cairan yang tersisa? Apakah jumlah mol gulanya berubah?
:::

## 11.2 Volume molar parsial

Untuk memahami selisih antara kedua bejana, ambil campuran yang lebih kecil supaya setiap tambahan mudah diikuti. Sebuah labu berisi 10,0 mol air dan 2,00 mol etanol pada 25 °C dan 1 bar. Volumenya 288,55 cm³. Kita menambahkan etanol sedikit demi sedikit sambil menahan jumlah air tetap 10,0 mol, lalu mencatat pertambahan volumenya.

Percobaan pertama menambahkan 2,00 mol etanol. Volumenya bertambah 112,57 cm³, atau 56,28 cm³ untuk setiap mol yang ditambahkan. Etanol murni menempati 58,68 cm³ mol⁻¹, jadi pertambahannya memang lebih kecil daripada yang diharapkan dari zat murninya. Apakah 56,28 cm³ mol⁻¹ adalah sifat campuran awal kita? Belum tentu. Selama penambahan sebanyak itu, fraksi mol etanol berubah dari 0,167 menjadi 0,286. Tetes terakhir masuk ke campuran yang sudah berbeda dari campuran yang diterima tetes pertama. Angka tadi merupakan rata-rata sepanjang perubahan itu.

Kita dapat mengurangi masalahnya dengan menambahkan etanol lebih sedikit.

| Etanol yang ditambahkan, Δ*n* (mol) | Pertambahan volume, Δ*V* (cm³) | Δ*V*/Δ*n* (cm³ mol⁻¹) |
|---:|---:|---:|
| 2,00 | 112,57 | 56,28 |
| 1,00 | 55,89 | 55,89 |
| 0,100 | 5,534 | 55,34 |
| 0,0100 | 0,5527 | 55,27 |

Pembilang dan penyebutnya sama-sama mengecil, tetapi perbandingannya mendekati satu nilai, 55,26 cm³ mol⁻¹. Nilai itulah yang menjadi milik campuran dengan 10,0 mol air dan 2,00 mol etanol, karena tambahan yang sangat sedikit tidak sempat mengubah komposisinya. Pada grafik volume terhadap jumlah etanol, nilai itu adalah kemiringan garis singgung di titik awal.

![Gambar 11.2 Kiri: volume campuran terhadap jumlah etanol, dengan 10,0 mol air yang tidak berubah. Kelengkungannya terlalu kecil untuk terlihat pada skala ini. Kanan: pertambahan volume per mol untuk tambahan yang makin kecil. Ikuti titik-titiknya ke kiri sampai mendekati garis putus-putus. Dihitung dari tabel massa jenis.](fig/tambahan.png){width=100%}

Panel kiri Gambar 11.2 hampir lurus, sehingga garis singgungnya nyaris menutupi kurvanya. Panel kanan memperlihatkan informasi yang tersembunyi di sana. Titik paling kanan berasal dari tambahan 4 mol. Makin ke kiri, tambahannya makin sedikit dan hasilnya makin dekat ke 55,26.

::: {.inti}
**Volume molar parsial** komponen J adalah kemiringan volume campuran terhadap jumlah mol J, dengan suhu, tekanan, dan jumlah mol semua komponen lain ditahan,

$$
V_\text{J} = \left(\frac{\partial V}{\partial n_\text{J}}\right)_{T,\,p,\,n'} . \qquad \text{(11.2)}
$$

Lambang $n'$ berarti jumlah mol semua komponen selain J.
:::

Satuannya cm³ mol⁻¹, sama dengan satuan volume molar. Artinya berbeda. Volume molar zat murni, yang kita tulis $V^*_\text{J}$ dengan tanda bintang, adalah volume seluruh sampel dibagi jumlah molnya. Volume molar **parsial** adalah perubahan volume campuran per mol J yang ditambahkan. Bila campurannya hanya berisi J, kedua pengertian itu bertemu, karena setiap mol tambahan membawa volume yang sama dengan mol sebelumnya.

Bandingkan pula dengan volume rata-rata per mol campuran. Untuk labu tadi nilainya $288{,}55/12{,}0 = 24{,}05$ cm³ mol⁻¹. Angka itu menjawab berapa ruang yang tersedia untuk satu mol molekul tanpa membedakan jenisnya. Menambahkan satu mol etanol tentu tidak menambah 24 cm³. Volume molar parsial menjawab pertanyaan yang diajukan oleh percobaan penambahan.

### Mengapa lingkungan berpengaruh?

Dalam air murni, molekul air saling terikat oleh ikatan hidrogen dalam susunan yang cukup terbuka. Susunan itu menyisakan ruang kosong, sehingga satu mol air menempati ruang lebih besar daripada yang diperlukan bila molekulnya disusun serapat mungkin. Di bejana pertama, air tambahan bergabung ke dalam susunan seperti itu dan volumenya bertambah sekitar 18 mL. Di bejana kedua, hampir setiap molekul air dikelilingi etanol. Molekul air yang kecil dapat mengisi sela di antara molekul etanol, dan susunan terbuka yang biasa terbentuk di antara sesama air tidak ada. Pertambahan volumenya lebih kecil.

Gambaran ini membantu, tetapi data volume saja tidak membuktikan susunan molekulnya. Penyusutan yang sama dapat timbul dari beberapa susunan. Untuk membedakannya diperlukan pengukuran struktur, misalnya hamburan neutron atau sinar-X. Yang sudah pasti dari pengukuran volume adalah besar perubahannya.

### Ketika tambahan zat justru mengecilkan volume

Larutkan garam dapur dalam air. Ion Na⁺ dan Cl⁻ menarik molekul air di sekitarnya sehingga air di dekat ion tersusun lebih rapat daripada air biasa. Gejala ini disebut **elektrostriksi**. Volume larutan bertambah karena ion memerlukan ruang, tetapi berkurang karena air di sekelilingnya merapat. Volume molar parsial mencatat hasil bersih keduanya.

::: {.contoh}
**Contoh 11.4 · Dua mol yang tidak sama di dalam larutan garam**

Pada 25 °C, volume larutan yang dibuat dari 1,000 kg air dan *n* mol NaCl mengikuti rumus yang dicocokkan pada data,

$$
V/\text{cm}^3 = 1002{,}96 + 16{,}62\,n + 1{,}77\,n^{3/2} + 0{,}12\,n^2 ,
$$

dengan *n* dalam mol. Hitung volume molar parsial NaCl ketika *n* mendekati nol dan ketika *n* = 1,000 mol. Bandingkan dengan volume molar NaCl padat, 27,0 cm³ mol⁻¹.

**Perkiraan.** Untuk *n* yang sangat kecil hanya suku kedua yang penting, jadi kemiringannya sekitar 16,6. Suku lain positif dan membesar, sehingga kemiringan pada 1 mol harus lebih besar.

**Penyelesaian.** Jumlah air tetap, jadi kemiringan yang kita cari adalah turunan rumus itu terhadap *n*,

$$
V_\text{NaCl} = \left(16{,}62 + 2{,}655\,n^{1/2} + 0{,}24\,n\right)\ \text{cm}^3\,\text{mol}^{-1} .
$$

Ketika *n* → 0, nilainya 16,62 cm³ mol⁻¹. Pada *n* = 1,000 mol, nilainya $16{,}62 + 2{,}655 + 0{,}24 = 19{,}52$ cm³ mol⁻¹.

**Memahami hasil.** Satu mol garam padat menempati 27,0 cm³, tetapi melarutkannya hanya menambah 17 sampai 20 cm³. Selisihnya menunjukkan bahwa air di sekitar ion merapat. Pada larutan yang lebih pekat, pengaruh itu per mol garam mengecil. Salah satu sebabnya adalah daerah air di sekitar ion yang berdekatan mulai tumpang tindih, sehingga air yang sama tidak dapat dirapatkan dua kali.
:::

Pada garam yang ionnya kecil dan bermuatan besar, perapatan air dapat melebihi ruang yang ditempati ion. Untuk MgSO₄ dalam larutan yang sangat encer pada 25 °C, volume molar parsialnya sekitar −7,4 cm³ mol⁻¹. Bila 0,010 mol MgSO₄ dilarutkan dalam banyak air, volume larutannya **berkurang** sekitar 0,07 cm³.

::: {.awas}
**Volume molar parsial tidak mengukur besarnya molekul.** Tidak ada ion yang bervolume negatif. Tanda negatif pada MgSO₄ berarti volume **seluruh larutan** berkurang ketika garam ditambahkan. Yang diukur mencakup zat yang masuk beserta perubahan susunan semua molekul di sekitarnya. Karena itu nilainya milik campuran pada komposisi tertentu, dan dapat berubah tanpa ada molekul yang berubah ukuran.
:::

::: {.contoh}
**Contoh 11.5 · Seberapa teliti volume harus diukur?**

Di laboratorium kita tidak mempunyai rumusnya. Kita hanya mempunyai tiga larutan NaCl, masing-masing dengan 1,000 kg air pada 25 °C.

| *n*(NaCl) (mol) | 0,900 | 1,000 | 1,100 |
|---|---:|---:|---:|
| *V* (cm³) | 1019,53 | 1021,47 | 1023,43 |

(a) Taksir volume molar parsial NaCl pada 1,000 mol. (b) Bila setiap volume dapat meleset sampai 0,01 cm³, berapa batas simpangan hasilnya? (c) Bagaimana bila simpangannya 0,5 cm³, seperti pada gelas ukur?

**Perkiraan.** Kenaikan volume antara larutan pertama dan terakhir sekitar 4 cm³ untuk 0,2 mol garam. Hasilnya sekitar 20 cm³ mol⁻¹.

**Rencana.** Titik yang kita minati berada di tengah. Kemiringan antara kedua titik yang mengapitnya adalah taksiran yang wajar untuk kemiringan di tengah.

**Penyelesaian.** (a)

$$
V_\text{NaCl} \approx \frac{(1023{,}43 - 1019{,}53)\ \text{cm}^3}{(1{,}100 - 0{,}900)\ \text{mol}} = 19{,}5\ \text{cm}^3\,\text{mol}^{-1} .
$$

(b) Simpangan terburuk terjadi ketika satu volume terlalu tinggi 0,01 dan yang lain terlalu rendah 0,01 cm³. Selisihnya meleset 0,02 cm³, dan hasilnya meleset $0{,}02/0{,}200 = 0{,}1$ cm³ mol⁻¹.

(c) Dengan cara yang sama, simpangannya $1{,}0/0{,}200 = 5$ cm³ mol⁻¹.

**Memahami hasil.** Taksiran (a) cocok dengan 19,52 dari Contoh 11.4. Pada bagian (c), ketidakpastiannya hampir seperempat nilai yang dicari, sehingga gelas ukur tidak dapat menunjukkan perbedaan antara larutan encer dan larutan pekat. Kita sedang mengurangkan dua angka yang hampir sama besar, dan galat kecil pada keduanya menjadi galat besar pada selisihnya. Itulah sebabnya data semacam ini diperoleh dengan mengukur massa jenis sampai lima atau enam angka penting.
:::

::: {.otak}
**Otak-atik · Menambah semuanya sekaligus**

Labu berisi 10,0 mol air dan 2,00 mol etanol bervolume 288,55 cm³. Duga volume setelah kita menambahkan 10,0 mol air **dan** 2,00 mol etanol. Bandingkan dengan menambahkan 1,00 mol air saja.

Pada percobaan pertama komposisinya tidak berubah. Isi labu menjadi dua kali lipat dan volumenya juga tepat dua kali lipat, 577,10 cm³. Pada percobaan kedua hanya air yang bertambah. Volumenya naik 17,83 cm³, dekat dengan volume molar parsial air pada komposisi awal, 17,80 cm³ mol⁻¹. Sedikit perbedaannya muncul karena 1,00 mol air sudah menggeser komposisi. Bila kamu membagi volume awal dengan 12 mol lalu memakainya untuk meramalkan percobaan kedua, hasilnya 24 cm³, meleset sepertiga.
:::

### Seberapa kecil tambahan yang masih bisa terbaca?

Dua mahasiswa sepakat bahwa mereka perlu menambahkan sesedikit mungkin B agar komposisi larutan hampir tetap. Mahasiswa pertama menambahkan 0,0100 mol, yang kedua 0,00100 mol ke sampel awal yang identik. Keduanya membaca volume sebelum dan sesudah penambahan pada suhu dan tekanan yang sama. Anggap jumlah mol diketahui dengan teliti dan setiap pembacaan volume bisa meleset sampai 0,01 cm³ ke salah satu arah.

Misalkan volume bertambah 0,500 cm³ pada percobaan pertama dan 0,050 cm³ pada percobaan kedua. Kedua hasil bagi sama-sama memberi 50 cm³ per mol. Namun pertambahan volume diperoleh dari selisih dua bacaan. Dalam keadaan yang paling merugikan, bacaan akhir terlalu tinggi 0,01 cm³ dan bacaan awal terlalu rendah 0,01 cm³. Akibatnya, selisih yang kita peroleh terlalu besar 0,02 cm³.

Pada percobaan pertama, batas kesalahan ini setara dengan $0{,}02/0{,}0100=2$ cm³ per mol. Pada percobaan kedua, batasnya mencapai **20 cm³ per mol**. Memperkecil penambahan sepuluh kali sekaligus memperbesar pengaruh kesalahan baca pada hasil bagi sepuluh kali.

Jadi ada dua hal yang perlu dijaga. Penambahan yang besar dapat membawa kita ke bagian kurva yang kemiringannya sudah berlainan. Penambahan yang terlalu kecil membuat selisih volume sulit dibedakan dari galat bacaan. Salah satu jalan keluarnya adalah menyiapkan beberapa sampel di sekitar komposisi yang diinginkan, mempertahankan jumlah A yang sama, lalu mencocokkan garis pada bagian kurva yang masih hampir lurus. Persempit rentangnya dan periksa apakah kemiringan yang diperoleh masih sesuai dalam batas ketelitian pengukuran.

::: {.kuis}
**Kuis cepat 11.2** Volume molar parsial etanol dalam suatu campuran 57,0 cm³ mol⁻¹. Seorang teman menambahkan 0,0200 mol etanol ke dalam 5 L campuran itu. Taksir pertambahan volumenya. Mengapa taksiran yang sama tidak boleh dipakai untuk 50 mol etanol?
:::
