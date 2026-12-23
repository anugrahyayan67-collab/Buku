## 11.3 Metode garis singgung

Cara pada subbab 11.2 bekerja baik bila kita mengikuti satu komponen yang ditambahkan ke sejumlah tetap komponen lain. Untuk campuran etanol dan air, orang biasanya mengukur massa jenis pada banyak komposisi, dari air murni sampai etanol murni. Datanya berupa volume per mol campuran, $V_\text{m} = V/n_\text{total}$, terhadap fraksi mol. Dapatkah volume molar parsial kedua komponen dibaca langsung dari grafik seperti itu?

Ada satu jebakan. Kemiringan pada grafik ini **tidak** sama dengan volume molar parsial. Pada subbab 11.2, sumbu mendatarnya jumlah mol etanol dan jumlah air ditahan. Sekarang sumbu mendatarnya fraksi mol, dan bergeser ke kanan sepanjang sumbu itu berarti etanol bertambah sementara air berkurang supaya jumlahnya tetap satu mol. Kemiringannya menjawab pertanyaan lain, yaitu apa yang terjadi bila satu mol air **diganti** dengan satu mol etanol.

### Dari penggantian ke penambahan

Kita dapat menyambungkan keduanya. Ambil 1 mol campuran dengan fraksi mol etanol $x$ dan volume $V_\text{m}$. Tambahkan sedikit etanol sebanyak $dn$. Dua hal terjadi bersamaan.

Pertama, jumlah campurannya bertambah dari 1 menjadi $1 + dn$ mol. Seandainya volume per molnya tidak berubah, volume bertambah $V_\text{m}\,dn$.

Kedua, komposisinya bergeser. Etanolnya sekarang $x + dn$ dari jumlah $1 + dn$, sehingga fraksi molnya naik sebesar

$$
\frac{x + dn}{1 + dn} - x = \frac{(1 - x)\,dn}{1 + dn} \approx (1 - x)\,dn .
$$

Faktor $1 - x$ masuk akal. Dalam campuran yang sudah hampir seluruhnya etanol, tambahan etanol nyaris tidak menggeser komposisi. Pergeseran ini mengubah volume per mol sebesar kemiringan grafik dikali $(1 - x)\,dn$. Jumlahkan kedua sumbangan, lalu bagi dengan $dn$.

$$
V_\text{E} = V_\text{m} + (1 - x)\frac{dV_\text{m}}{dx} . \qquad \text{(11.3)}
$$

Untuk air, penambahan $dn$ mol menurunkan fraksi mol etanol sebesar $x\,dn$. Dengan jalan yang sama,

$$
V_\text{W} = V_\text{m} - x\,\frac{dV_\text{m}}{dx} . \qquad \text{(11.4)}
$$

Lihat persamaan (11.3) sebagai petunjuk menggambar. Mulai dari titik pada kurva di $x$, setinggi $V_\text{m}$. Dari sana berjalanlah ke kanan sepanjang **garis singgung** sampai $x = 1$. Jarak mendatarnya $1 - x$, sehingga ketinggiannya berubah sebesar $(1 - x)$ kali kemiringan. Ketinggian akhirnya tepat $V_\text{E}$. Persamaan (11.4) menyuruh kita berjalan ke kiri sejauh $x$ sampai $x = 0$ dan membaca $V_\text{W}$ di sana.

::: {.inti}
**Metode titik potong.** Tarik garis singgung pada kurva $V_\text{m}$ terhadap $x_\text{B}$ di komposisi yang diinginkan. Titik potongnya dengan sumbu tegak di $x_\text{B} = 0$ adalah $V_\text{A}$, dan titik potongnya di $x_\text{B} = 1$ adalah $V_\text{B}$. Keduanya berlaku untuk komposisi di titik singgung.
:::

Ada pembagian tugas yang mudah diingat. Kemiringan garis memberi **selisih** $V_\text{B} - V_\text{A}$, sedangkan titik singgungnya sendiri memberi volume rata-rata. Kedua ujung garis memberi sumbangan masing-masing komponen.

### Memperbesar bagian yang menarik

Volume per mol etanol–air naik dari 18,07 cm³ mol⁻¹ (air murni) sampai 58,68 cm³ mol⁻¹ (etanol murni). Penyimpangannya dari garis lurus hanya sekitar 1 cm³ mol⁻¹, sehingga sukar dilihat pada skala itu. Kita kurangkan saja volume yang diharapkan bila kedua cairan mempertahankan volumenya. Sisanya disebut **volume pencampuran** per mol,

$$
\Delta_\text{mix}V_\text{m} = V_\text{m} - \left(x_\text{A}V^*_\text{A} + x_\text{B}V^*_\text{B}\right) . \qquad \text{(11.5)}
$$

Bagian yang dikurangkan adalah garis lurus dari $V^*_\text{A}$ ke $V^*_\text{B}$. Mengurangkan garis lurus menurunkan kedua titik potong masing-masing sebesar $V^*_\text{A}$ dan $V^*_\text{B}$. Titik potong pada grafik $\Delta_\text{mix}V_\text{m}$ karena itu memberi **selisih** $V_\text{A} - V^*_\text{A}$ dan $V_\text{B} - V^*_\text{B}$.

![Gambar 11.3 Volume pencampuran etanol dan air pada 25 °C per mol campuran. Mulailah dari lingkaran besar di x = 0,30, lalu ikuti garis putus-putus sampai kedua tepi. Kedua kotak menunjukkan selisih volume molar parsial terhadap zat murninya.](fig/titik-potong.png){width=82%}

::: {.contoh}
**Contoh 11.6 · Membaca kedua ujung garis singgung**

Pada $x_\text{E} = 0{,}30$, volume pencampuran etanol–air −1,036 cm³ mol⁻¹. Garis singgung di titik itu pada Gambar 11.3 memotong sumbu kiri di −0,76 dan sumbu kanan di −1,68 cm³ mol⁻¹. Tentukan volume molar parsial air dan etanol, lalu periksa hasilnya.

**Perkiraan.** Kedua titik potong berada di bawah nol, jadi kedua volume molar parsial lebih kecil daripada volume molar zat murninya. Etanol menyimpang lebih jauh.

**Rencana.** Tambahkan setiap selisih ke volume molar murni komponen yang tepat. Sumbu kiri adalah tempat etanol tidak ada, jadi yang terbaca di sana adalah air. Untuk memeriksa, susun kembali volume satu mol campuran dengan dua cara.

**Penyelesaian.** $V_\text{W} = 18{,}07 - 0{,}76 = 17{,}31$ cm³ mol⁻¹ dan $V_\text{E} = 58{,}68 - 1{,}68 = 57{,}00$ cm³ mol⁻¹.

Dari sumbangan kedua komponen, satu mol campuran bervolume

$$
(0{,}70)(17{,}31) + (0{,}30)(57{,}00) = 12{,}12 + 17{,}10 = 29{,}22\ \text{cm}^3 .
$$

Dari zat murni dan volume pencampurannya,

$$
(0{,}70)(18{,}07) + (0{,}30)(58{,}68) - 1{,}04 = 12{,}65 + 17{,}60 - 1{,}04 = 29{,}21\ \text{cm}^3 .
$$

**Memahami hasil.** Kedua jalan bertemu sampai batas pembulatan. Titik singgung memang terletak pada garis yang menghubungkan kedua titik potong, pada jarak 0,30 dari kiri. Bila kamu keliru menukar kedua ujung, pemeriksaan ini langsung gagal, sebab air akan memperoleh selisih milik etanol.
:::

### Membaca seluruh rentang komposisi

Dengan memindahkan titik singgung sepanjang kurva, kita memperoleh volume molar parsial pada setiap komposisi. Hasilnya terlihat pada Gambar 11.4.

![Gambar 11.4 Volume molar parsial etanol (atas) dan air (bawah) dalam campurannya pada 25 °C. Kedua panel memakai panjang skala yang berbeda. Garis tegak menandai x sekitar 0,06, tempat kurva etanol mencapai nilai terendah dan kurva air mencapai nilai tertinggi.](fig/parsial.png){width=80%}

Mulailah dari ujung kanan panel bawah. Air yang sangat encer dalam etanol hanya menyumbang sekitar 14 cm³ mol⁻¹. Bejana kedua pada pembuka berada di $x_\text{E} = 0{,}90$, dan pada panel itu nilainya 14,8 cm³ mol⁻¹. Sekarang lihat ujung kiri. Di bejana pertama, $x_\text{E} = 0{,}05$ dan nilainya 18,1 cm³ mol⁻¹, bahkan sedikit di atas air murni. Kedua angka pembuka kini mempunyai tempat pada satu kurva.

Kurva etanol di panel atas tidak naik terus. Nilainya turun lebih dahulu sampai sekitar 53 cm³ mol⁻¹ di dekat $x_\text{E} = 0{,}06$, lalu naik kembali. Tepat di sana kurva air mencapai puncaknya. Kebetulan seperti itu patut dicurigai. Kita akan menjelaskannya di subbab 11.6.

::: {.contoh}
**Contoh 11.7 · Menyiapkan satu liter campuran**

Kita memerlukan 1000 cm³ campuran etanol–air dengan $x_\text{E} = 0{,}500$ pada 25 °C. Pada komposisi itu $V_\text{E} = 57{,}86$ dan $V_\text{W} = 16{,}76$ cm³ mol⁻¹. Berapa volume etanol murni dan air murni yang harus diambil?

**Perkiraan.** Campuran ini menyusut, jadi jumlah kedua volume awal harus lebih dari 1000 cm³.

**Rencana.** Volume akhir menentukan jumlah mol, dan untuk itu dipakai volume molar parsial **di dalam campuran**. Sesudah jumlah molnya diketahui, volume yang ditakar dihitung dengan volume molar **murni**, karena kedua cairan ditakar sebelum bercampur.

**Penyelesaian.** Jumlah mol keduanya sama, sebut $n$. Dari $1000\ \text{cm}^3 = n(57{,}86 + 16{,}76)\ \text{cm}^3\,\text{mol}^{-1}$ kita peroleh $n = 13{,}40$ mol. Volume yang ditakar adalah

$$
13{,}40 \times 58{,}68 = 786\ \text{cm}^3\ \text{etanol},\qquad 13{,}40 \times 18{,}07 = 242\ \text{cm}^3\ \text{air}.
$$

**Memahami hasil.** Jumlahnya 1028 cm³ untuk menghasilkan 1000 cm³. Inilah alasan kadar alkohol dalam persen volume didefinisikan terhadap volume larutan **akhir**. Prosedur pengenceran yang menyebut "tambahkan air sampai tanda batas" juga berbeda dari prosedur yang menyebut "tambahkan 242 mL air". Yang pertama menetapkan volume akhir, sedangkan yang kedua menetapkan jumlah air.
:::

::: {.otak}
**Otak-atik · Mendorong titik singgung ke tepi**

Pada Gambar 11.3, geser titik singgung ke kiri sampai hampir menyentuh $x_\text{E} = 0$. Duga ke mana kedua titik potong menuju sebelum membaca lanjutannya.

Titik potong kiri mendekati nol, karena titik singgungnya sendiri hampir berada di sumbu kiri. Air yang hampir murni bervolume molar parsial sama dengan air murni. Titik potong kanan tidak menuju nol. Di sana kita membaca etanol yang sangat encer, yang setiap molekulnya hanya bertetangga dengan air. Nilai seperti ini disebut volume molar parsial pada **pengenceran tak hingga**. Pada data ini nilainya sukar ditentukan dengan teliti, sebab garis singgung yang ditarik dari titik di tepi kiri harus dibaca di tepi kanan, dan sedikit kesalahan kemiringan membesar sepanjang jalan.
:::

### Menguji garis singgung dengan satu campuran kecil

Untuk melihat apa arti kedua ujung garis singgung, kita gunakan campuran rekaan yang seluruh kurvanya diketahui. Tuliskan $x=x_\text{B}$. Volume per mol dalam cm³ mol⁻¹ mengikuti

$$
V_\text{m}=40(1-x)+60x-8x(1-x).
$$

Dua suku pertama memberi volume yang akan kita peroleh bila volume zat murni cukup dijumlahkan. Suku terakhir menyatakan penyusutan yang lenyap di kedua ujung karena di sana hanya ada satu zat.

Kita pilih $x=0{,}25$. Kurva memberi $V_\text{m}=43{,}5$ cm³ mol⁻¹. Dengan menulis ruas kanan sebagai $40+12x+8x^2$, kita mendapat kemiringan $12+16x=16$. Dari titik ini, mundur 0,25 satuan sepanjang garis singgung menurunkan ketinggiannya sebesar $0{,}25(16)=4$. Maju 0,75 satuan menaikkannya sebesar 12. Kedua ujung garis singgung memberi $V_\text{A}=39{,}5$ dan $V_\text{B}=55{,}5$ cm³ mol⁻¹.

Perhatikan bahwa di ujung kanan **kurva** kita menemukan 60, sedangkan di ujung kanan **garis singgung** kita menemukan 55,5. Untuk memutuskan angka mana yang menggambarkan penambahan B, ambil 3 mol A dan 1 mol B. Volume awalnya $4(43{,}5)=174$ cm³. Setelah ditambah 0,010 mol B, masukkan $x=1{,}010/4{,}010$ ke persamaan kurva, lalu kalikan dengan 4,010 mol. Volume akhirnya sekitar 174,5551 cm³.

Pertambahannya hampir tepat $0{,}010(55{,}5)=0{,}555$ cm³. Sepanjang perhitungan itu, komposisi hanya bergeser dari 0,2500 ke sekitar 0,2519. Inilah alasan kita memperpanjang garis yang menyentuh kurva di 0,25. Mengikuti kurva sampai ke 1 akan membawa kita ke lingkungan molekul yang sama sekali berbeda.

::: {.kuis}
**Kuis cepat 11.3** Pada suatu komposisi, garis singgung kurva $V_\text{m}$ terhadap $x_\text{B}$ kebetulan mendatar. Apa yang dapat kamu simpulkan tentang $V_\text{A}$ dan $V_\text{B}$ pada komposisi itu? Apakah volume campurannya pasti sama dengan jumlah volume zat murninya?
:::

## 11.4 Potensial kimia

Di Bab 10 kita memindahkan sedikit zat dari es ke air dan memeriksa perubahan energi Gibbs seluruh sistem. Karena zatnya murni, setiap mol membawa energi Gibbs sebesar $G_\text{m}$. Bab itu ditutup dengan air laut. Di dalamnya, air berbagi tempat dengan garam, sehingga energi Gibbs per mol **larutan** jelas berbeda dari energi Gibbs yang dibawa oleh satu mol **air**. Yang kita perlukan adalah perubahan energi Gibbs larutan ketika hanya air yang keluar atau masuk. Bentuk pertanyaannya sama dengan pertanyaan tentang volume di subbab 11.2.

::: {.inti}
**Potensial kimia** komponen J dalam campuran adalah kemiringan energi Gibbs campuran terhadap jumlah mol J, dengan suhu, tekanan, dan jumlah mol komponen lain ditahan,

$$
\mu_\text{J} = \left(\frac{\partial G}{\partial n_\text{J}}\right)_{T,\,p,\,n'} . \qquad \text{(11.6)}
$$

Satuannya J mol⁻¹. Untuk zat murni, $\mu = G_\text{m}$ seperti di Bab 10.
:::

Volume dapat dibaca di leher bejana, sedangkan energi Gibbs tidak. Angka mutlaknya pun tidak kita ketahui. Yang dapat kita bandingkan adalah selisihnya terhadap keadaan acuan yang dipilih, misalnya kedua zat murni pada suhu dan tekanan yang sama. Untuk perpindahan zat hal itu sudah cukup, karena yang menentukan hanya selisih.

::: {.contoh}
**Contoh 11.8 · Rata-rata per mol dan kemiringan**

Tiga mol A dan satu mol B bercampur pada 25 °C. Energi Gibbs campuran terhadap kedua zat murni *G* = −5,576 kJ. Ketika jumlah A ditahan 3,000 mol, nilainya berubah seperti berikut. Angka-angka ini dihitung dari model campuran ideal yang akan kita peroleh di subbab 11.7.

| $n_\text{B}$ (mol) | 0,900 | 1,000 | 1,100 |
|---|---:|---:|---:|
| *G* (kJ) | −5,223 | −5,576 | −5,911 |

(a) Berapa energi Gibbs rata-rata per mol campuran? (b) Taksir potensial kimia B terhadap B murni. (c) Apakah hasil (a) dapat dipakai untuk meramalkan perubahan *G* bila 0,010 mol B ditambahkan?

**Perkiraan.** Menambah 0,1 mol B menurunkan *G* sekitar 0,34 kJ, jadi kemiringannya sekitar −3,4 kJ per mol B. Jika −5,6 kJ dibagi rata di antara empat mol campuran, kita memperoleh sekitar −1,4 kJ per mol. Besar penurunan per mol pada perhitungan kedua ini kurang dari separuh besar kemiringan tadi.

**Penyelesaian.** (a) $-5{,}576\ \text{kJ}/4{,}000\ \text{mol} = -1{,}394$ kJ mol⁻¹.

(b) Dengan titik yang mengapit 1,000 mol,

$$
\mu_\text{B} - \mu^*_\text{B} \approx \frac{(-5{,}911) - (-5{,}223)}{1{,}100 - 0{,}900}\ \text{kJ mol}^{-1} = -3{,}44\ \text{kJ mol}^{-1} .
$$

(c) Tidak. Perubahan *G* terhadap zat murninya mengikuti kemiringan, $(-3{,}44)(0{,}010) = -0{,}034$ kJ. Rata-rata akan memberi −0,014 kJ, kurang dari separuhnya.

**Memahami hasil.** Pada Gambar 11.5, rata-rata diperoleh dari **ketinggian** titik dibagi jumlah mol, sedangkan potensial kimia dibaca dari **kemiringan** di titik itu. Kesimpulan tentang perpindahan zat memerlukan yang kedua. Kemiringan itu mengikuti penambahan B yang sangat sedikit ke dalam campuran yang tiga perempat jumlah molekulnya berupa A.
:::

![Gambar 11.5 Energi Gibbs campuran 3 mol A dengan berbagai jumlah B, dihitung dengan model campuran ideal pada 25 °C. Ketinggian titik memberi energi Gibbs pencampuran terhadap zat murni yang jumlahnya sesuai dengan titik itu. Kemiringan garis putus-putus memberi potensial kimia B terhadap B murni.](fig/gibbs-total.png){width=80%}

### Menjaga acuan ketika jumlah mol berubah

Ada alasan kita berkali-kali menyebut “terhadap B murni” pada Contoh 11.8. Bayangkan meja laboratorium memuat sebuah bejana campuran dan sebuah tabung persediaan B murni pada suhu dan tekanan yang sama. Kita hendak memindahkan 0,010 mol B dari tabung ke bejana. Agar semua zat terhitung, ikuti kedua wadah bersama-sama.

Di bejana, pertambahan energi Gibbs mendekati $\mu_\text{B}\,dn_\text{B}$. Di tabung persediaan, jumlah B berkurang sebanyak yang masuk ke bejana. Perubahan energi Gibbs tabung itu adalah $-\mu^*_\text{B}\,dn_\text{B}$. Jika kita menjumlahkan kedua catatan, yang tersisa adalah

$$
dG_\text{kedua wadah}=(\mu_\text{B}-\mu^*_\text{B})\,dn_\text{B}.
$$

Dengan cara inilah kita dapat membaca kemiringan −3,44 kJ per mol di Gambar 11.5. Angka itu sudah memperhitungkan B yang diambil dari persediaan murni. Untuk perpindahan kecil tadi, energi Gibbs kedua wadah turun kira-kira 34 J. Jika kita hendak melaporkan perubahan energi Gibbs isi bejana saja pada acuan lain, kita juga perlu mengetahui nilai $\mu^*_\text{B}$ pada acuan tersebut.

Sekarang ganti tabung B murni dengan bejana kedua yang juga berisi campuran. Perhitungan tetap berjalan. Kita kurangi potensial kimia B di tujuan dengan nilainya di tempat asal, lalu kalikan dengan jumlah yang dipindahkan. Dengan menulis nama kedua wadah di samping setiap suku, arah perpindahan tetap jelas sekalipun kedua angka potensial kimia bertanda negatif.

### Persamaan untuk komposisi yang berubah

Bab 9 memberi $dG = -S\,dT + V\,dp$ untuk sistem yang jumlah zatnya tetap. Sekarang jumlah setiap komponen juga boleh berubah. Setiap perubahan kecil $dn_\text{J}$ mengubah *G* sebesar kemiringannya dikali $dn_\text{J}$, sehingga kita menambahkan satu suku untuk setiap komponen,

::: {.inti}
$$
dG = -S\,dT + V\,dp + \sum_\text{J}\mu_\text{J}\,dn_\text{J} . \qquad \text{(11.7)}
$$
:::

Lambang Σ berarti menjumlahkan semua komponen. Untuk etanol dan air, suku terakhirnya $\mu_\text{E}\,dn_\text{E} + \mu_\text{W}\,dn_\text{W}$. Pada suhu dan tekanan tetap hanya suku inilah yang tersisa. Karena $-dG$ adalah kerja maksimum selain kerja pemuaian (subbab 9.3), perubahan komposisi dapat dipakai untuk menghasilkan kerja. Sel elektrokimia di Bab 16 memanfaatkannya.

### Ke mana setiap zat berpindah?

Misalkan zat J dapat berpindah antara dua tempat, α dan β, pada suhu dan tekanan yang sama. Keduanya dapat berupa dua fase atau dua larutan yang dipisahkan membran. Ketika $dn$ mol J meninggalkan α, energi Gibbs α berubah sebesar $-\mu_\text{J}(\alpha)\,dn$. Ketika zat itu tiba di β, energi Gibbs β berubah sebesar $+\mu_\text{J}(\beta)\,dn$. Jumlahnya

$$
dG = \left[\mu_\text{J}(\beta) - \mu_\text{J}(\alpha)\right]dn . \qquad \text{(11.8)}
$$

Persamaan ini sama dengan persamaan untuk es dan air di subbab 10.2, tetapi $G_\text{m}$ kini diganti dengan potensial kimia J di dalam campuran masing-masing. Perpindahan yang menurunkan *G* berlangsung spontan.

::: {.inti}
**Arah perpindahan.** Pada suhu dan tekanan yang sama, setiap zat cenderung berpindah dari tempat dengan potensial kimia lebih tinggi ke tempat dengan potensial kimia lebih rendah. Kesetimbangan tercapai ketika potensial kimia **setiap** zat sama di semua tempat yang dapat dicapainya.
:::

Syarat itu diperiksa untuk setiap zat secara terpisah. Dua zat dapat melewati membran yang sama ke arah yang berlawanan, karena masing-masing mempunyai selisih potensial kimianya sendiri. Kata cenderung juga perlu diperhatikan. Selisih potensial kimia menentukan arah, sedangkan kecepatannya bergantung pada jalan yang tersedia. Membran yang rapat dapat menahan zat meskipun selisihnya besar.

::: {.contoh}
**Contoh 11.9 · Arah dan besarnya penurunan energi Gibbs**

Potensial kimia zat J di larutan α −20,0 kJ mol⁻¹ dan di larutan β −22,5 kJ mol⁻¹, keduanya terhadap acuan yang sama. (a) Ke arah mana J berpindah? (b) Berapa perubahan *G* bila 0,010 mol berpindah dan kedua larutan sangat banyak? (c) Seorang mahasiswa mengalikan selisih yang sama dengan seluruh 2,0 mol J yang ada di α. Apakah hasilnya dapat dipercaya?

**Perkiraan.** Nilai −22,5 lebih rendah daripada −20,0, meskipun angkanya tampak lebih besar bila tandanya diabaikan. J bergerak menuju β.

**Penyelesaian.** (a) Dari α ke β. (b) $\Delta G = (-22{,}5 + 20{,}0)(0{,}010) = -0{,}025$ kJ. (c) Tidak dapat, kecuali kedua larutan demikian banyak sehingga komposisinya hampir tetap. Bila seluruh J meninggalkan α, kadarnya di α turun dan kadarnya di β naik. Kedua potensial kimia ikut berubah selama perpindahan.

**Memahami hasil.** Selisih 2,5 kJ mol⁻¹ adalah kemiringan pada keadaan awal. Kemiringan itu mengecil selama J berpindah, dan perpindahan bersih dapat berhenti sebelum α kosong. Untuk mengetahui letak berhentinya, kita perlu tahu bagaimana μ bergantung pada komposisi. Itulah tugas subbab 11.7 untuk gas dan Bab 12 untuk larutan.
:::

::: {.contoh}
**Contoh 11.10 · Iodin di antara dua cairan**

Larutan iodin dalam air dikocok bersama tetraklorometana, CCl₄, yang tidak bercampur dengan air. Mula-mula CCl₄ tidak mengandung iodin. Sesudah setimbang, konsentrasi iodin dalam CCl₄ sekitar 85 kali konsentrasinya dalam air. (a) Apa yang sama pada kedua cairan? (b) Dari 50,0 mL larutan air, berapa bagian iodin yang tersisa setelah dikocok sekali dengan 10,0 mL CCl₄? (c) Bagaimana bila dikocok dua kali, masing-masing dengan 5,0 mL CCl₄ baru?

**Perkiraan.** Volume CCl₄ lima kali lebih kecil, tetapi konsentrasinya 85 kali lebih besar. Jumlah iodin di sana sekitar 17 kali jumlah yang tersisa di air. Yang tersisa kira-kira seperdelapan belas.

**Penyelesaian.** (a) Potensial kimia iodin. Suhu dan tekanannya juga sama.

(b) Sebut konsentrasi akhir dalam air *c*. Jumlah iodin dalam air $50{,}0c$ dan dalam CCl₄ $10{,}0(85c) = 850c$, dalam satuan mL dikali konsentrasi. Bagian yang tersisa

$$
\frac{50{,}0}{50{,}0 + 850} = 0{,}056 .
$$

(c) Pada setiap pengocokan, bagian yang tersisa $50{,}0/(50{,}0 + 425) = 0{,}105$. Sesudah dua kali, $0{,}105^2 = 0{,}011$.

**Memahami hasil.** Konsentrasi yang tidak sama tidak menandakan sistem belum setimbang. Pada konsentrasi yang sama, iodin yang nonpolar mempunyai potensial kimia lebih rendah di CCl₄ daripada di air. Karena itu konsentrasinya di CCl₄ harus naik jauh sebelum kedua potensial kimia bertemu. Bagian (c) memakai jumlah CCl₄ yang sama, tetapi menyisakan seperlima dari hasil (b). Pada pengocokan kedua, CCl₄ yang baru kembali bebas iodin.
:::

### Suhu dan tekanan mengubah potensial kimia

Di Bab 9, kemiringan $G_\text{m}$ terhadap suhu adalah $-S_\text{m}$ dan kemiringannya terhadap tekanan adalah $V_\text{m}$. Untuk komponen campuran, bentuknya sama dengan besaran molar parsial sebagai pengganti besaran molar,

$$
\left(\frac{\partial\mu_\text{J}}{\partial p}\right)_{T,\,n} = V_\text{J} ,\qquad \left(\frac{\partial\mu_\text{J}}{\partial T}\right)_{p,\,n} = -S_\text{J} . \qquad \text{(11.9)}
$$

Alasannya adalah hubungan Maxwell yang sudah kita kenal di subbab 9.6. Kemiringan *G* terhadap *p* adalah *V*. Bila kita lebih dahulu mengambil kemiringan terhadap $n_\text{J}$ lalu terhadap *p*, hasilnya sama dengan urutan sebaliknya. Urutan pertama memberi perubahan $\mu_\text{J}$ terhadap *p*, dan urutan kedua memberi perubahan *V* terhadap $n_\text{J}$, yaitu $V_\text{J}$. Besaran yang kita ukur dengan susah payah di subbab 11.2 ternyata menentukan bagaimana tekanan mengubah potensial kimia.

::: {.contoh}
**Contoh 11.11 · Menahan air agar tidak masuk ke air laut**

Pada 25 °C, potensial kimia air di dalam air laut 46,8 J mol⁻¹ lebih rendah daripada air murni. Nilai ini diperoleh dari pengukuran sifat air laut, dan cara menghitungnya dari komposisi dibahas di Bab 12 dan 13. Air laut dan air murni dipisahkan oleh membran yang hanya dapat dilewati air. (a) Ke arah mana air mengalir? (b) Berapa tekanan tambahan pada air laut supaya aliran bersihnya berhenti? Pakai volume molar parsial air 18,07 cm³ mol⁻¹.

**Perkiraan.** Tekanan 1 bar pada volume 18 cm³ setara dengan $10^5 \times 18\times10^{-6} = 1{,}8$ J per mol. Untuk menutup hampir 47 J mol⁻¹ diperlukan sekitar 26 bar.

**Penyelesaian.** (a) Air berpindah dari air murni, tempat μ lebih tinggi, ke air laut.

(b) Volume molar parsial air hampir tidak berubah pada rentang tekanan ini, jadi kenaikan potensial kimianya $V_\text{W}\,\Delta p$. Samakan dengan selisihnya,

$$
\Delta p = \frac{46{,}8\ \text{J mol}^{-1}}{18{,}07\times10^{-6}\ \text{m}^3\,\text{mol}^{-1}} = 2{,}59\times10^{6}\ \text{Pa} = 25{,}9\ \text{bar} .
$$

**Memahami hasil.** Tekanan ini disebut **tekanan osmotik**. Selisih potensial kimia yang tampak kecil perlu dilawan dengan tekanan setara kolom air sekitar 265 m, karena satu mol air hanya menempati 18 cm³. Perhatikan apa yang setimbang ketika aliran berhenti. Potensial kimia air di kedua sisi sudah sama, sedangkan tekanannya jelas berbeda. Membran yang kaku dapat menahan perbedaan tekanan itu.
:::

Bila tekanan pada air laut dinaikkan melebihi 25,9 bar, potensial kimia airnya menjadi lebih tinggi daripada air murni dan arah alirannya berbalik. Pada 60 bar, kenaikannya $60\times10^5 \times 18{,}07\times10^{-6} = 108$ J mol⁻¹, jauh di atas selisih awal. Cara ini disebut **osmosis balik** dan dipakai untuk memperoleh air tawar dari air laut.

::: {.dalam}
**Lebih dalam: empat cara menulis potensial kimia.** Energi Gibbs didefinisikan sebagai $G = U + pV - TS$ (subbab 9.2). Bila persamaan (11.7) digabungkan dengan perubahan $pV$ dan $TS$, diperoleh $dU = T\,dS - p\,dV + \sum\mu_\text{J}\,dn_\text{J}$. Suku komposisinya sama. Hal yang serupa terjadi untuk *H* dan *A*, sehingga

$$
\mu_\text{J} = \left(\frac{\partial U}{\partial n_\text{J}}\right)_{S,V,n'} = \left(\frac{\partial H}{\partial n_\text{J}}\right)_{S,p,n'} = \left(\frac{\partial A}{\partial n_\text{J}}\right)_{T,V,n'} = \left(\frac{\partial G}{\partial n_\text{J}}\right)_{T,p,n'} .
$$

Keempatnya adalah besaran yang sama, tetapi yang ditahan berbeda. Hanya yang terakhir merupakan besaran molar **parsial**, karena besaran molar parsial selalu diambil pada suhu dan tekanan tetap. Entalpi molar parsial $(\partial H/\partial n_\text{J})_{T,p,n'}$ di subbab 11.8, misalnya, tidak sama dengan $\mu_\text{J}$.
:::

::: {.ilmuwan}
**Jejak ilmuwan · J. Willard Gibbs, 1875–1878**

Pada masa itu, termodinamika terutama dipakai untuk mesin dan zat murni. Gibbs, yang bekerja di Universitas Yale, bertanya bagaimana syarat kesetimbangan harus ditulis bila sistemnya memuat banyak zat dan banyak fase sekaligus. Kesulitannya terletak pada banyaknya cara zat dapat berpindah atau bereaksi. Ia tidak menelaah cara itu satu per satu. Ia menuliskan perubahan energi sistem bila jumlah setiap zat berubah sedikit, lalu meminta agar tidak ada perubahan kecil yang masih dapat menurunkannya.

Koefisien yang muncul di depan perubahan jumlah setiap zat ia sebut *potential*. Nama potensial kimia baru dipakai orang sesudahnya. Hasil kerjanya terbit bertahap di jurnal sebuah akademi di Connecticut yang tidak banyak dibaca. Karya itu dikenal lebih luas setelah Wilhelm Ostwald menerjemahkannya ke dalam bahasa Jerman pada tahun 1891 dan Henry Le Châtelier ke dalam bahasa Prancis pada tahun 1899.

*Pelajaran untuk kita:* syarat kesetimbangan yang umum dapat ditemukan dengan memeriksa perubahan kecil yang mungkin. Kita memakai cara yang sama setiap kali memindahkan $dn$ mol dari satu tempat ke tempat lain.
:::

::: {.kuis}
**Kuis cepat 11.4** Potensial kimia oksigen lebih tinggi di tabung A daripada di tabung B, sedangkan potensial kimia nitrogen lebih tinggi di B. Kedua tabung bersuhu sama dan dihubungkan melalui membran berpori halus pada tekanan yang sama. Ke mana masing-masing gas berpindah? Bagaimana jawabanmu bila membrannya hanya dapat dilewati oksigen?
:::
