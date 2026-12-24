## 12.3 Hukum Henry dan batas pengenceran

Air sungai yang jernih mengandung oksigen terlarut, dan ikan hidup darinya. Coba ramalkan banyaknya dengan hukum Raoult. Kita memerlukan tekanan uap oksigen cair murni pada 25 °C, dan di sini kita berhenti. Pada suhu itu tidak ada oksigen cair. Suhu kritisnya −119 °C. Untuk zat terlarut seperti ini kita memerlukan patokan lain.

Petunjuknya muncul bila kita memperhatikan satu campuran dari ujung ke ujung. Aseton dan kloroform dapat dicampur dalam segala perbandingan, sehingga masing-masing dapat berperan sebagai pelarut dan sebagai zat terlarut.

![Gambar 12.7 Tekanan parsial aseton dan kloroform pada 35,2 °C dari data pengukuran. Garis putus-putus adalah hukum Raoult. Garis titik-titik adalah hukum Henry untuk masing-masing komponen ketika encer. Setiap kurva menyinggung garis Raoult di ujung kaya dan garis Henry di ujung encer.](fig/aseton.png){width=80%}

Ikuti kurva aseton dari kanan. Di dekat aseton murni ia menempel pada garis Raoult. Makin banyak kloroform, makin jauh ia turun di bawah garis itu. Di ujung kiri, ketika aseton tinggal sedikit, kurvanya kembali lurus menuju nol, tetapi kemiringannya berbeda.

### Dikelilingi sepenuhnya oleh zat lain

Dalam larutan yang sangat encer, setiap molekul zat terlarut B dikelilingi pelarut A. Menambah satu molekul B tidak mengubah lingkungan molekul B yang lain, sebab jaraknya berjauhan. Peluang lepas setiap molekul B karena itu tetap, dan tekanan uapnya sebanding dengan banyaknya. Peluang itu ditentukan oleh tarikan A terhadap B, sedangkan tekanan uap B murni ditentukan oleh tarikan B terhadap B. Tetapan kesebandingannya pun berbeda.

::: {.inti}
$$
p_\text{B} = x_\text{B}\,K_\text{B} \qquad \text{(12.8)}
$$

**Hukum Henry.** Berlaku untuk zat terlarut B ketika encer. Tetapan $K_\text{B}$ bergantung pada zat terlarut, pelarut, dan suhu.
:::

Larutan encer yang pelarutnya mengikuti hukum Raoult dan zat terlarutnya mengikuti hukum Henry disebut **larutan encer ideal**. Pada larutan ideal, $K_\text{B}$ sama dengan $p_\text{B}^*$ dan kedua garisnya berimpit.

::: {.contoh}
**Contoh 12.13 · Membaca tetapan Henry dari data**

Tabel berikut memuat tekanan parsial aseton di atas campurannya dengan kloroform pada 35,2 °C. Tekanan uap aseton murni 45,9 kPa. Taksir tetapan Henry aseton.

| $x_\text{aseton}$ | 0,2003 | 0,4188 | 0,5061 | 0,8147 |
|---|---:|---:|---:|---:|
| $p_\text{aseton}$ (kPa) | 5,01 | 14,44 | 19,12 | 36,68 |
| $p/x$ (kPa) | 25,0 | 34,5 | 37,8 | 45,0 |

**Perkiraan.** Bila hukum Raoult berlaku, $p/x$ selalu 45,9. Di ujung kanan nilainya memang mendekati angka itu. Di ujung kiri nilainya masih turun, jadi tetapan Henry harus di bawah 25.

**Rencana.** Tetapan Henry adalah nilai $p/x$ ketika *x* menuju nol. Tarik garis melalui tiga titik terendah, lalu baca perpotongannya.

**Penyelesaian.** Garis lurus melalui tiga titik pertama memotong sumbu tegak di 16,6 kPa. Jadi $K_\text{aseton} \approx 17$ kPa.

**Memahami hasil.** Molekul aseton di dalam kloroform hanya sepertiga kali semudah lepas dibandingkan di dalam aseton murni, karena ikatan hidrogen dengan kloroform menahannya. Ekstrapolasinya jauh, dari *x* = 0,20 ke nol, sehingga angkanya dapat meleset beberapa kilopascal. Pengukuran yang baik memerlukan titik pada *x* di bawah 0,05.
:::

::: {.awas}
**Raoult dan Henry menilai komponen, dan larutan yang sama dapat memakai keduanya.** Sebutkan dahulu komponen yang sedang diikuti, lalu tanyakan siapa tetangganya. Bila tetangganya hampir semua sejenis, pakai Raoult. Bila hampir semua zat lain, pakai Henry. Di tengah-tengah keduanya meleset, dan Bab 13 menyediakan aktivitas untuk itu.
:::

### Pasangan yang tidak dapat dipisahkan

Apakah kebetulan bahwa pelarut mematuhi Raoult tepat ketika zat terlarut mematuhi Henry? Pakai Gibbs–Duhem (11.12). Dari (12.8) dan uap ideal, potensial kimia B bertambah $RT\,dx_\text{B}/x_\text{B}$ ketika komposisinya berubah sedikit. Maka

$$
d\mu_\text{A} = -\frac{x_\text{B}}{x_\text{A}}\,RT\,\frac{dx_\text{B}}{x_\text{B}} = -RT\,\frac{dx_\text{B}}{x_\text{A}} = RT\,\frac{dx_\text{A}}{x_\text{A}} .
$$

Tetapan Henry hilang ketika diturunkan. Jumlahkan dari A murni dan hasilnya $\mu_\text{A} = \mu_\text{A}^* + RT\ln x_\text{A}$, yaitu hukum Raoult. Jadi selama zat terlarut mengikuti hukum Henry mulai dari pengenceran tak hingga, pelarutnya tidak mempunyai pilihan lain, berapa pun nilai *K*.

::: {.contoh}
**Contoh 12.14 · Dari satu persen ke dua persen**

Zat terlarut yang mengikuti hukum Henry dinaikkan dari $x_\text{B} = 0{,}010$ menjadi 0,020 pada 25 °C. Hitung perubahan potensial kimia zat terlarut dan pelarutnya, lalu periksa dengan Gibbs–Duhem memakai komposisi tengah.

**Perkiraan.** Bagi B, konsentrasinya berlipat dua, jadi $RT\ln2 = 1{,}7$ kJ mol⁻¹. Bagi A, hanya 1% molekulnya yang diganti, jadi sekitar −25 J mol⁻¹.

**Penyelesaian.** $\Delta\mu_\text{B} = +1\,718$ J mol⁻¹ dan $\Delta\mu_\text{A} = RT\ln(0{,}980/0{,}990) = -25{,}2$ J mol⁻¹. Gibbs–Duhem pada $x_\text{B} = 0{,}015$ memberi $-(0{,}015/0{,}985)(1\,718) = -26{,}2$ J mol⁻¹.

**Memahami hasil.** Selisih 1 J mol⁻¹ berasal dari pemakaian satu komposisi untuk seluruh selang. Perhatikan perbedaan besarnya. Keadaan pelarut berubah tujuh puluh kali lebih sedikit daripada keadaan zat terlarut, dan perubahan kecil itulah sumber semua gejala dari 12.4 sampai 12.7.
:::

### Gas yang larut di dalam air

Kegunaan hukum Henry yang paling sering dijumpai adalah kelarutan gas. Di sini $p_\text{B}$ sudah diketahui dan yang dicari adalah komposisi cairannya.

::: {.contoh}
**Contoh 12.15 · Oksigen untuk ikan**

Tetapan Henry O₂ di dalam air pada 25 °C $4{,}34 \times 10^4$ bar. Hitung kelarutan O₂ di dalam air yang setimbang dengan udara, $p = 0{,}21$ bar, dalam mol kg⁻¹ dan mg L⁻¹.

**Perkiraan.** Fraksi molnya sekitar lima persejuta. Dikali 55 mol air per kilogram, hasilnya beberapa persepuluh milimol.

**Penyelesaian.** $x = 0{,}21/(4{,}34 \times 10^4) = 4{,}84 \times 10^{-6}$. Banyaknya per kilogram air $(4{,}84 \times 10^{-6})(55{,}51) = 2{,}69 \times 10^{-4}$ mol, atau $(2{,}69 \times 10^{-4})(32{,}0) = 8{,}6$ mg L⁻¹.

**Memahami hasil.** Bila udaranya jenuh uap air, tekanan parsial O₂ sedikit lebih kecil dan hasilnya 8,4 mg L⁻¹. Bandingkan dengan udara di atasnya, yang mengandung sekitar 270 mg O₂ per liter. Ikan harus mengalirkan air dalam jumlah besar melewati insangnya untuk memperoleh oksigen yang sama dengan satu tarikan napas kita.
:::

::: {.contoh}
**Contoh 12.16 · Udara yang larut berbeda dari udara**

Udara kering berisi 78,1% N₂, 20,9% O₂, dan 0,93% Ar. Tetapan Henry pada 25 °C berturut-turut $8{,}68 \times 10^4$, $4{,}34 \times 10^4$, dan $4{,}05 \times 10^4$ bar. Berapa komposisi gas yang larut di dalam air pada tekanan 1 bar?

**Perkiraan.** Tetapan N₂ dua kali tetapan O₂, jadi N₂ separuh lebih sukar larut. Perbandingan N₂ terhadap O₂ turun dari 3,7 menjadi sekitar 1,9.

**Penyelesaian.** Banyaknya per kilogram air $4{,}99 \times 10^{-4}$ mol N₂, $2{,}68 \times 10^{-4}$ mol O₂, dan $1{,}3 \times 10^{-5}$ mol Ar. Bagiannya 64%, 34%, dan 1,6%.

**Memahami hasil.** Gas yang diusir dari air dengan mendidihkannya mengandung oksigen lebih banyak daripada udara. Setiap gas mengikuti tekanan parsialnya sendiri, seolah-olah gas lain tidak ada, karena larutannya sangat encer.
:::

::: {.ilmuwan}
**Jejak ilmuwan · Henry dan air yang ditekan**

William Henry melaporkan pengukurannya kepada Royal Society pada akhir 1802, dan laporannya terbit pada 1803. Ia mengguncang air dengan gas pada beberapa suhu dan tekanan, lalu mengukur volume gas yang hilang. Hasilnya ia nyatakan dalam volume. Air yang bersentuhan dengan gas yang dimampatkan satu, dua, atau lebih banyak atmosfer tambahan mengambil gas yang, setelah dikembalikan ke tekanan biasa, volumenya dua kali, tiga kali, dan seterusnya dari volume semula.

Ia tidak menuliskan fraksi mol maupun potensial kimia. Bila volume gas terlarut diukur pada tekanan yang sedang bekerja, volumenya malah tetap, sebab gas yang dua kali lebih banyak dimampatkan menjadi setengahnya.

*Pelajaran untuk kita.* Hasil yang sama dapat terdengar seperti "tetap" atau "sebanding", bergantung pada besaran yang dipilih. Sebelum membandingkan dua laporan, samakan dahulu apa yang diukur.
:::

::: {.contoh}
**Contoh 12.17 · Mengapa minuman bersoda berbuih**

Minuman ringan dikemas di bawah CO₂ 4,0 bar. Tetapan Henry CO₂ pada 25 °C $1{,}67 \times 10^3$ bar. (a) Berapa gram CO₂ larut per liter? (b) Berapa volumenya sebagai gas pada 1 bar? (c) Berapa yang tertinggal bila minuman setimbang dengan udara, $p_{\text{CO}_2} = 4{,}2 \times 10^{-4}$ bar?

**Perkiraan.** CO₂ sekitar 26 kali lebih mudah larut daripada O₂ dan tekanannya 19 kali lebih besar daripada O₂ di udara. Dari 0,27 mmol kita menuju 0,13 mol.

**Penyelesaian.** (a) $x = 2{,}40 \times 10^{-3}$, sehingga ada 0,133 mol atau 5,9 g per liter. (b) $V = nRT/p = 3{,}3$ L. (c) Tekanannya hampir sepuluh ribu kali lebih kecil, jadi tinggal 0,61 mg L⁻¹.

**Memahami hasil.** Satu liter minuman menyimpan lebih dari tiga liter gas. Ketika tutup dibuka, larutannya mendadak lewat jenuh. Gelembung tumbuh pada goresan dan serat di dinding gelas karena di sana sudah ada kantong gas kecil. Gelembung yang harus lahir di tengah cairan jauh lebih sukar terbentuk, dan sebabnya dibahas di 18.5. Hitungan ini mengabaikan sebagian kecil CO₂ yang bereaksi menjadi ion.
:::

::: {.contoh}
**Contoh 12.18 · Botol yang sudah dibuka separuh**

Botol 0,53 L berisi 0,50 L minuman bersoda dengan CO₂ 4,0 bar. Separuh minuman dituang, lalu botol ditutup lagi. Anggap ruang kosongnya mula-mula tidak berisi CO₂. Berapa tekanan CO₂ setelah setimbang pada 25 °C, dan berapa bagian CO₂ yang tersisa di dalam cairan?

**Perkiraan.** Pada kesetimbangan, satu liter gas pada tekanan *p* menyimpan $p/RT = 0{,}040p$ mol, sedangkan satu liter air menyimpan $0{,}033p$ mol. Volume keduanya hampir sama, jadi gas terbagi kira-kira separuh-separuh.

**Rencana.** Banyaknya CO₂ di dalam 0,25 L cairan tersisa dibagi ke cairan dan ke ruang kosong 0,28 L pada tekanan yang sama.

**Penyelesaian.** Cairan tersisa memuat $(4{,}0)(0{,}0332)(0{,}25) = 0{,}0332$ mol. Pada tekanan akhir *p*,

$$
0{,}0332 = p\left[(0{,}0332)(0{,}25) + \frac{0{,}28}{24{,}8}\right] \quad\Rightarrow\quad p = 1{,}70\ \text{bar} .
$$

Kelarutannya sebanding dengan tekanan, sehingga tersisa 42%.

**Memahami hasil.** Menutup botol tidak menyelamatkan minuman, karena ruang di atasnya ikut minta diisi. Memindahkan sisa minuman ke botol kecil yang hampir penuh jauh lebih berguna. Teknik *headspace* dalam kromatografi gas memakai pembagian yang sama dengan arah sebaliknya. Yang dianalisis adalah gasnya, lalu isi cairannya dihitung.
:::

![Gambar 12.8 Pembagian CO₂ antara cairan dan ruang gas dalam botol 0,53 L yang ditutup kembali, dihitung seperti pada Contoh 12.18. Makin banyak yang sudah dituang, makin besar bagian CO₂ yang pindah ke ruang gas.](fig/botol.png){width=68%}

### Mengapa air hangat menyimpan lebih sedikit oksigen

Melarutkan O₂ di dalam air melepaskan sekitar 12,5 kJ mol⁻¹. Pemanasan menggeser kesetimbangan ke arah gas. Hubungannya mengikuti Gibbs–Helmholtz (subbab 9.8),

$$
\ln\frac{K_\text{B}(T_2)}{K_\text{B}(T_1)} = \frac{\Delta_\text{lar}H}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right) , \qquad \text{(12.9)}
$$

dengan $\Delta_\text{lar}H$ entalpi pelarutan gas, negatif untuk kebanyakan gas di dalam air dingin.

::: {.contoh}
**Contoh 12.19 · Sungai pada siang hari**

Dengan $\Delta_\text{lar}H = -12{,}5$ kJ mol⁻¹, hitung tetapan Henry O₂ pada 35 °C dan kelarutannya dari udara.

**Perkiraan.** Tetapannya naik, mungkin belasan persen, sehingga kelarutannya turun dari 8,6 ke sekitar 7 mg L⁻¹.

**Penyelesaian.**

$$
\ln\frac{K}{4{,}34 \times 10^4} = \frac{-12\,500}{8{,}314}\left(\frac{1}{308{,}15} - \frac{1}{298{,}15}\right) = +0{,}164 , \qquad K = 5{,}11 \times 10^4\ \text{bar} .
$$

Kelarutannya $8{,}6 \times 4{,}34/5{,}11 = 7{,}3$ mg L⁻¹.

**Memahami hasil.** Turunnya hanya 15%, tetapi ikan memerlukan oksigen lebih banyak ketika tubuhnya hangat, dan bakteri pengurai juga bekerja lebih cepat. Kedua kebutuhan naik ketika persediaannya turun. Karena itu buangan air pendingin pabrik diperlakukan sebagai pencemar walaupun airnya bersih.
:::

![Gambar 12.9 Kelarutan oksigen dari udara menurut persamaan (12.9). Kurva dihitung dengan entalpi pelarutan yang tetap, sehingga paling dapat dipercaya di sekitar 25 °C. Pada 0 °C nilai terukurnya sekitar 14,6 mg per liter.](fig/oksigen.png){width=68%}

### Penyelam dan gas yang tidak dipakai

::: {.contoh}
**Contoh 12.20 · Nitrogen setelah menyelam lama**

Pada kedalaman 30 m tekanan parsial N₂ di paru-paru penyelam sekitar 3,2 bar. Bila cairan tubuhnya setimbang dengan tekanan itu, berapa kelebihan N₂ per liter dibandingkan keadaan di permukaan? Berapa volumenya pada 37 °C dan 1 bar? Pakai tetapan N₂ di dalam air sebagai pendekatan.

**Perkiraan.** Kelebihan tekanannya 2,4 bar. Kelarutan N₂ sekitar 0,64 mmol per liter per bar, jadi sekitar 1,5 mmol atau 40 mL.

**Penyelesaian.** $n = (2{,}42/8{,}68 \times 10^4)(55{,}51) = 1{,}55 \times 10^{-3}$ mol. Volumenya $nRT/p = (1{,}55 \times 10^{-3})(8{,}314)(310{,}15)/10^5 = 4{,}0 \times 10^{-5}$ m³ = 40 mL.

**Memahami hasil.** Oksigen dipakai oleh sel, sedangkan nitrogen hanya menumpuk. Bila penyelam naik perlahan, kelebihannya keluar lewat paru-paru. Bila terlalu cepat, sebagian keluar sebagai gelembung di jaringan dan pembuluh darah, dan inilah penyakit dekompresi. Lemak melarutkan nitrogen lebih banyak daripada air, sehingga angka ini hanya menunjukkan orde besarnya.
:::

::: {.terapan}
**Mengusir gas dari pelarut.** Larutan untuk elektrokimia dan kromatografi sering harus bebas oksigen. Hukum Henry memberi tiga jalan. Turunkan tekanan di atas cairan dengan pompa vakum, naikkan suhunya, atau alirkan gas lain seperti nitrogen atau argon. Pada cara ketiga tekanan total tetap 1 bar, tetapi tekanan parsial oksigen di dalam gelembung nol. Setiap gelembung menjadi tempat oksigen berpindah, lalu membawanya pergi.
:::

### Keadaan acuan yang tidak pernah ada

Masukkan (12.8) ke dalam potensial kimia uap untuk memperoleh potensial kimia zat terlarut encer,

$$
\mu_\text{B} = \underbrace{\mu_\text{B}^\circ(g) + RT\ln\frac{K_\text{B}}{p^\circ}}_{\mu_\text{B}^\dagger} + RT\ln x_\text{B} . \qquad \text{(12.10)}
$$

Bentuknya sama dengan (12.3), tetapi acuannya berbeda. $\mu_\text{B}^\dagger$ diperoleh dengan memperpanjang garis Henry sampai $x_\text{B} = 1$. Di sana B murni, tetapi setiap molekulnya masih merasakan lingkungan pelarut. Keadaan seperti itu tidak dapat dibuat. Ia tetap berguna karena letaknya jelas dan semua larutan encer dapat diukur darinya, sama seperti gas ideal pada 1 bar yang dipakai sebagai patokan di 11.7.

::: {.contoh}
**Contoh 12.21 · Dua acuan untuk aseton**

Dengan $K \approx 17$ kPa dan $p^* = 45{,}9$ kPa pada 35,2 °C (308,35 K), hitung selisih $\mu^\dagger - \mu^*$ aseton di dalam kloroform. Apa arti tandanya?

**Perkiraan.** Kloroform menahan aseton, jadi acuan Henry harus lebih rendah. Besarnya $RT$ dikali logaritma dari sekitar 0,4.

**Penyelesaian.** $\mu^\dagger - \mu^* = (8{,}314)(308{,}35)\ln(17/45{,}9) = -2{,}5$ kJ mol⁻¹.

**Memahami hasil.** Potensial kimia aseton di dalam larutan tertentu hanya satu. Yang berubah ketika kita berpindah acuan adalah cara membaginya menjadi suku acuan dan suku komposisi. Memindahkan satu mol aseton dari lingkungan aseton ke lingkungan kloroform, di luar pengaruh pengenceran, menurunkan energi Gibbs 2,5 kJ.
:::

Kimiawan yang bekerja dengan larutan encer jarang memakai fraksi mol. Untuk larutan encer $x_\text{B} \approx b_\text{B}M_\text{A}$, dengan $M_\text{A}$ massa molar pelarut dalam kg mol⁻¹. Faktor yang tetap dimasukkan ke dalam suku acuan, sehingga

$$
\mu_\text{B} = \mu_\text{B}^\circ + RT\ln\frac{b_\text{B}}{b^\circ} , \qquad b^\circ = 1\ \text{mol kg}^{-1} . \qquad \text{(12.11)}
$$

Bentuk dengan konsentrasi molar diperoleh dengan cara yang sama. Persamaan inilah yang sudah kita pinjam untuk ion dan protein di 11.9, dan yang akan dipakai untuk reaksi dalam larutan di Bab 15. Nilai $\mu_\text{B}^\circ$ berganti setiap kali skala komposisinya diganti, jadi skala itu harus selalu disebutkan.

::: {.contoh}
**Contoh 12.22 · Tiga wajah satu tetapan**

Tetapan Henry O₂ di dalam air $4{,}34 \times 10^4$ bar dalam skala fraksi mol. Nyatakan sebagai (a) tekanan per molalitas dan (b) kelarutan per tekanan. (c) Sebuah tabel mencantumkan "$1{,}3 \times 10^{-3}$" untuk O₂ dan "$3{,}4 \times 10^{-2}$" untuk CO₂. Mana yang lebih mudah larut?

**Perkiraan.** Pada (c) satuannya belum disebut. Besarnya cocok dengan mol per liter per atmosfer, yaitu kelarutan. Angka besar berarti mudah larut.

**Penyelesaian.** (a) $p = xK = (b/55{,}51)K$, jadi tetapannya $4{,}34 \times 10^4/55{,}51 = 782$ bar kg mol⁻¹. (b) Kebalikannya $1{,}28 \times 10^{-3}$ mol kg⁻¹ bar⁻¹. (c) CO₂, sekitar 26 kali.

**Memahami hasil.** Pada bentuk (a) tetapan besar berarti sukar larut, pada bentuk (b) sebaliknya. Dua tabel yang sama-sama benar dapat tampak bertentangan. Tulis satuannya sebelum mengambil kesimpulan.
:::

::: {.kuis}
**Kuis cepat 12.3** Air murni diguncang dengan O₂ pada 1 bar. Komponen mana yang mengikuti Raoult dan mana yang mengikuti Henry? Berapa kali kelarutannya dibandingkan air yang diguncang dengan udara?
:::
