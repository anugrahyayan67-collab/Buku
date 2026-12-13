# Bab 7 Gravimetri

Sebuah laboratorium penguji menerima bahan acuan bersertifikat: serbuk garam yang kadar sulfatnya sudah ditetapkan dengan sangat teliti oleh lembaga metrologi. Tiga analis diminta menentukan sulfat itu dengan cara yang sama, yaitu mengendapkannya sebagai barium sulfat, menyaring, memijarkan, lalu menimbang. Mereka memakai neraca yang sama, krus yang sama jenisnya, dan rumus yang sama. Hasilnya berbeda. Analis pertama memperoleh kadar sekitar setengah persen **terlalu rendah**. Analis kedua memperoleh kadar sekitar 0,4 % **terlalu tinggi**. Hanya analis ketiga yang hasilnya cocok dengan sertifikat.

Ketiganya tidak salah menimbang dan tidak salah menghitung. Perbedaan mereka ada pada hal yang tidak tercatat di rumus: seberapa pekat larutan ketika barium klorida dituangkan, seberapa cepat, apakah larutan dipanaskan, apakah endapan dibiarkan "matang" sebelum disaring, dan apakah besi yang ikut dalam sampel sudah disingkirkan. Bab ini menjelaskan mengapa hal-hal kecil itu menentukan, dan mengapa galatnya bisa bertanda positif atau negatif.

**Gravimetri** adalah cara analisis kuantitatif yang paling langsung: analit diubah menjadi zat yang komposisinya diketahui, zat itu dipisahkan dan ditimbang, lalu massa analit dihitung dari stoikiometri. Tidak ada kurva kalibrasi dan tidak ada larutan baku. Yang diperlukan hanyalah neraca, massa molar, dan **endapan yang baik**. Kalimat terakhir itulah inti bab ini. Kita mulai dari syarat endapan yang baik (subbab 7.1), lalu bertanya bagaimana partikel endapan lahir dan tumbuh (subbab 7.2), mengapa sebagian endapan menjadi koloid yang sulit disaring (subbab 7.3), dan bagaimana membuat endapan kristal yang besar, termasuk dengan membangkitkan pengendap di dalam larutan (subbab 7.4). Subbab 7.5 membahas musuh utama gravimetri, yaitu **kopresipitasi**. Setelah itu kita mengikuti endapan dari corong sampai krus (subbab 7.6), menghitung hasil dengan faktor gravimetri (subbab 7.7), mengenal pengendap anorganik dan organik (subbab 7.8), dan memperluas gagasan menimbang ke zat yang menguap: air, karbon dioksida, dan unsur-unsur senyawa organik (subbab 7.9). Bab ditutup dengan penerapan dan batas gravimetri (subbab 7.10).

Satu peringatan sejak awal. Gravimetri sering dianggap metode "kuno" karena lambat. Anggapan itu menyembunyikan dua hal. Pertama, gravimetri yang dikerjakan dengan baik termasuk metode **paling akurat** yang dimiliki kimia; selama lebih dari satu abad massa atom unsur ditentukan dengan cara ini. Kedua, cara berpikir gravimetri (bagaimana endapan terbentuk, mengapa ia membawa pengotor, bagaimana pengotor itu dibersihkan) dipakai lagi di mana-mana: dalam pemurnian obat dengan kristalisasi, dalam sintesis nanopartikel, dalam pengolahan air, dan dalam titrasi pengendapan di Bab 10.

::: {.kuis}
**Pertanyaan pembuka**

1. Mengapa endapan AgCl dicuci dengan asam nitrat encer, tidak dengan air murni?
2. Jika barium sulfat dituangkan cepat ke larutan sulfat yang pekat dan dingin, endapannya halus seperti tepung dan menembus kertas saring. Mengapa endapan yang terbentuk lambat dari larutan encer dan panas lebih kasar?
3. Endapan barium sulfat menyeret sedikit besi(III) sulfat. Apakah hasil analisis sulfat menjadi terlalu tinggi atau terlalu rendah?
4. Kalsium oksalat monohidrat dipanaskan perlahan sampai 1000 °C sambil ditimbang terus-menerus. Berapa kali massanya turun, dan zat apa yang lepas setiap kali?
5. Nikel dapat ditimbang sebagai Ni(DMG)₂ atau, setelah pemijaran, sebagai NiO. Mana yang lebih menguntungkan bagi ketelitian, dan mengapa?
6. Bagaimana cara "menimbang" karbon dalam vitamin C, padahal karbon itu tidak pernah dipisahkan sebagai padatan?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. menyebutkan syarat endapan untuk gravimetri dan menghitung kehilangan analit karena kelarutan, termasuk pengaruh ion senama dan pH;
2. menjelaskan hubungan supersaturasi relatif dengan ukuran partikel melalui persaingan pengintian dan pertumbuhan, dan memilih kondisi pengendapan yang tepat;
3. menjelaskan lapisan listrik ganda pada partikel koloid, koagulasi, peptisasi, dan pencernaan;
4. merancang pengendapan dari larutan homogen dan menghitung pereaksi yang dibangkitkan;
5. membedakan jenis kopresipitasi, meramalkan tanda galatnya, dan memilih cara mengatasinya;
6. memilih alat penyaring, cairan pencuci, dan suhu pengeringan atau pemijaran, serta membaca kurva termogravimetri;
7. menghitung faktor gravimetri dan kadar analit, termasuk analisis tidak langsung untuk campuran dua komponen;
8. menjelaskan keunggulan pengendap organik seperti dimetilglioksim dan 8-hidroksikuinolin;
9. menghitung hasil gravimetri penguapan: kadar air, karbon dioksida, dan rumus empiris dari analisis pembakaran;
10. menilai kapan gravimetri menjadi pilihan yang tepat dan apa batasnya.
:::

::: {.mat}
**Prasyarat**

Stoikiometri dan faktor gravimetri sederhana (subbab 1.10, Contoh 1.17); galat sistematik dan acak (Bab 2); *K*sp, kelarutan, dan pengaruh ion senama (subbab 4.4–4.5); kelarutan yang dipengaruhi pH dan pembentukan kompleks (subbab 5.4–5.5); fraksi α (subbab 5.10); teknik pencucian endapan (subbab 6.2). Tetapan dari Lampiran B dan C pada 25 °C; massa atom dari Lampiran A.
:::

::: {.strategi}
**Jalur baca · 7.1, 7.5, 7.7**

Gravimetri adalah cara tertua dan paling langsung untuk mengukur jumlah zat: ubah analit menjadi endapan murni, lalu timbang. Subbab 7.1 menjelaskan sifat endapan yang kita inginkan, subbab 7.5 membahas pengotor yang ikut terbawa ke dalam endapan dan menjadi sumber galat utama, dan subbab 7.7 mengubah massa endapan menjadi massa analit. Setiap kali menghitung, tuliskan rumus zat yang ditimbang dan tandai unsur yang ingin dilaporkan.

**Cek setelah contoh.** Pakai perbandingan mol untuk mengubah massa endapan menjadi massa analit, lalu tanyakan ke arah mana hasilnya bergeser bila endapan masih menyimpan air atau pengotor: keduanya menambah massa, sehingga kadar terbaca terlalu tinggi.
:::

## 7.1 Prinsip gravimetri dan sifat endapan yang diinginkan

Gagasan gravimetri dapat ditulis dalam satu kalimat: **ubah analit menjadi padatan murni yang rumusnya diketahui, lalu timbang padatan itu**. Contoh yang sudah kita temui di Bab 1 adalah sulfat dalam pupuk yang diendapkan sebagai BaSO₄. Contoh tertua dan paling terkenal adalah klorida yang diendapkan sebagai perak klorida:

$$\text{Ag}^+(aq) + \text{Cl}^-(aq) \rightarrow \text{AgCl}(s)$$

Endapan disaring, dicuci, dikeringkan, dan ditimbang. Karena setiap mol AgCl mengandung tepat satu mol Cl, massa klorida dalam sampel adalah

$$m_\text{Cl} = m_\text{AgCl} \times \frac{M_\text{Cl}}{M_\text{AgCl}} \qquad \text{(7.1)}$$

Perbandingan massa molar di persamaan (7.1) disebut **faktor gravimetri** dan akan kita bahas lengkap di subbab 7.7. Untuk sekarang, perhatikan apa yang **tidak** ada dalam persamaan itu: tidak ada konsentrasi pereaksi, tidak ada volume, tidak ada tetapan kesetimbangan, tidak ada kalibrasi. Massa endapan dan massa molar sudah cukup. Itulah sebabnya gravimetri disebut metode **absolut**: hasilnya dihubungkan langsung ke satuan massa (kilogram) dan ke massa atom, tanpa perantara bahan acuan.

Tetapi kesederhanaan rumus itu dibayar dengan tuntutan berat pada endapan. Persamaan (7.1) hanya benar bila tiga hal terpenuhi sekaligus: **semua** klorida berada dalam endapan, endapan berisi **hanya** AgCl, dan yang ditimbang benar-benar AgCl, bukan AgCl yang masih basah atau yang sebagian sudah berubah. Mari kita uraikan tuntutan itu menjadi daftar sifat.

### Lima sifat endapan yang baik

1. **Cukup sukar larut.** Analit yang tertinggal di larutan (dan di air pencuci) harus terlalu sedikit untuk terdeteksi neraca, biasanya kurang dari 0,1 mg. Kelarutan dihitung dari *K*sp, dengan memperhitungkan ion senama, pH, dan kompleks (Bab 4–5).
2. **Mudah disaring dan dicuci.** Partikelnya cukup besar untuk tertahan kertas saring atau krus kaca masir, dan permukaannya cukup kecil sehingga pengotor yang menempel mudah dicuci.
3. **Murni.** Endapan tidak membawa zat lain dari larutan. Sifat ini paling sulit dipenuhi; subbab 7.5 seluruhnya membahasnya.
4. **Komposisinya diketahui dan tetap** setelah dikeringkan atau dipijarkan. Endapan tidak harus ditimbang dalam bentuk ketika ia mengendap; yang penting, bentuk yang **ditimbang** rumusnya pasti. Fe(OH)₃ yang mengendap, misalnya, mengandung air dalam jumlah tidak tentu dan ditulis Fe₂O₃·*x*H₂O; setelah dipijarkan pada sekitar 1000 °C ia menjadi Fe₂O₃ yang rumusnya pasti.
5. **Tidak bereaksi dengan udara** selama ditimbang: tidak menyerap air atau CO₂, tidak teroksidasi. CaO hasil pemijaran, misalnya, menyerap air dan CO₂ sehingga harus ditimbang cepat dalam botol timbang tertutup.

Ada sifat keenam yang tidak wajib tetapi sangat disukai: **massa molar bentuk timbang besar** dibanding massa analit. Bila 1 mg analit menghasilkan 5 mg endapan, galat penimbangan 0,1 mg hanya berarti 0,02 mg analit. Pengendap organik unggul dalam hal ini (subbab 7.8).

::: {.contoh}
**Contoh 7.1 · Klorida dalam garam dapur sebagai AgCl**

Sebanyak 0,2500 g garam dapur dilarutkan dalam air, diasamkan dengan HNO₃, lalu klorida diendapkan dengan AgNO₃ berlebih. Endapan AgCl yang sudah dicuci dan dikeringkan bermassa 0,6012 g. Hitung kadar klorida dan, dengan menganggap semua klorida berasal dari NaCl, kemurnian garam itu.

**Perkiraan.** Klorida kira-kira seperempat massa AgCl (35/143 ≈ 0,25). Jadi klorida ≈ 0,60 × 0,25 = 0,15 g dari 0,25 g sampel, sekitar 60 %. NaCl murni mengandung 35,45/58,44 ≈ 61 % klorida, jadi garam ini hampir murni.

**Penyelesaian.** Dengan massa molar dari Lampiran A, *M*(AgCl) = 143,32 g/mol dan *M*(Cl) = 35,45 g/mol:

$$m_\text{Cl} = 0{,}6012 \times \frac{35{,}45}{143{,}32} = 0{,}6012 \times 0{,}24735 = 0{,}14871\ \text{g}$$

$$\%\text{Cl} = \frac{0{,}14871}{0{,}2500} \times 100 = 59{,}48\ \%$$

NaCl murni mengandung 35,45/58,44 × 100 = 60,66 % Cl, sehingga kemurnian garam = 59,48/60,66 × 100 = 98,06 % NaCl.

**Memahami hasil.** Sisa sekitar 2 % adalah air, kalsium dan magnesium sulfat, serta zat antigumpal yang lazim dalam garam meja. Perhatikan bahwa kemurnian 98,06 % hanya benar bila **semua** klorida berasal dari NaCl. Jika garam itu mengandung MgCl₂, klorida dari magnesium ikut dihitung sebagai NaCl, dan kemurnian NaCl tampak lebih tinggi dari kenyataan. Gravimetri mengukur klorida dengan sangat baik; menafsirkan klorida itu sebagai NaCl adalah langkah terpisah yang memerlukan asumsi.
:::

### Kelarutan: berapa analit yang hilang?

Syarat pertama dapat diperiksa dengan hitungan. Pertanyaan yang tepat bukan "apakah endapan larut?", karena semua endapan larut sedikit, tetapi "**berapa miligram** analit yang tertinggal di larutan dan air pencuci, dibandingkan dengan massa yang ditimbang?" Jawabannya bergantung pada volume larutan, kelebihan pengendap, dan pH.

::: {.contoh}
**Contoh 7.2 · Berapa barium sulfat yang hilang ke larutan?**

Sulfat diendapkan sebagai BaSO₄ (*K*sp = 1,1 × 10⁻¹⁰) dalam volume akhir 300 mL, dan endapan yang ditimbang sekitar 0,5 g. Hitung massa BaSO₄ yang tetap larut bila (a) larutan netral dan barium ditambahkan tepat setara; (b) Ba²⁺ berlebih 0,001 M dan 0,01 M; (c) larutan mengandung H⁺ 0,1 M (p*K*a HSO₄⁻ = 1,99), tanpa dan dengan Ba²⁺ berlebih 0,01 M.

**Perkiraan.** Akar dari 10⁻¹⁰ adalah 10⁻⁵ M. Dalam 0,3 L itu 3 × 10⁻⁶ mol, kira-kira 0,7 mg BaSO₄: cukup besar untuk terdeteksi neraca. Ion senama akan menekannya ratusan kali.

**Penyelesaian.** (a) Tanpa ion senama, *s* = √*K*sp = √(1,1 × 10⁻¹⁰) = 1,05 × 10⁻⁵ M. Massa yang larut = 1,05 × 10⁻⁵ × 0,300 × 233,39 g = 0,73 mg, yaitu 0,15 % dari 0,5 g.

(b) Dengan [Ba²⁺] ≈ 0,001 M, *s* = [SO₄²⁻] = 1,1 × 10⁻¹⁰/0,001 = 1,1 × 10⁻⁷ M, atau 0,0077 mg dalam 300 mL. Dengan 0,01 M, *s* = 1,1 × 10⁻⁸ M, atau 0,00077 mg.

(c) Dalam asam, sebagian sulfat terprotonasi menjadi HSO₄⁻. Fraksi yang tetap sebagai SO₄²⁻ (subbab 5.10) adalah

$$\alpha_{\text{SO}_4^{2-}} = \frac{K_\text{a}}{K_\text{a} + [\text{H}^+]} = \frac{1{,}02 \times 10^{-2}}{1{,}02 \times 10^{-2} + 0{,}10} = 0{,}0928$$

Tanpa barium berlebih, *K*sp = *s* · α*s*, sehingga *s* = √(*K*sp/α) = √(1,1 × 10⁻¹⁰/0,0928) = 3,44 × 10⁻⁵ M, yaitu 3,3 kali kelarutan dalam air, atau 2,41 mg dalam 300 mL (hampir 0,5 % dari 0,5 g). Dengan Ba²⁺ berlebih 0,01 M, *s* = *K*sp/(0,01 α) = 1,19 × 10⁻⁷ M, atau 0,0083 mg.

**Memahami hasil.** Kehilangan karena kelarutan BaSO₄ dalam larutan netral tanpa ion senama (0,15 %) sudah melewati ketelitian yang diharapkan dari gravimetri (sekitar 0,1 %). Kelebihan barium yang kecil saja (0,001 M) menurunkan kehilangan hampir seratus kali. Pengendapan BaSO₄ biasanya dilakukan dalam asam encer (alasannya di subbab 7.2 dan 7.5); asam menaikkan kelarutan, tetapi kelebihan barium memulihkannya. Ini pola umum: **ion senama berlebih** adalah obat paling murah untuk kehilangan karena kelarutan, asalkan tidak berlebihan sampai membentuk kompleks yang melarutkan kembali (seperti AgCl₂⁻ pada klorida sangat berlebih, subbab 5.5) atau menambah kopresipitasi.
:::

::: {.awas}
**Kelarutan tidak hanya di larutan induk.** Analis sering menghitung kehilangan dalam larutan induk lalu lupa pada **air pencuci**. Endapan BaSO₄ yang dicuci lima kali dengan 20 mL air panas berkontak dengan 100 mL cairan tanpa ion senama; pada suhu tinggi kelarutannya pun lebih besar. Karena itu cairan pencuci dipilih dengan sengaja (subbab 7.6): air dingin, larutan elektrolit yang mudah menguap, atau larutan yang mengandung ion senama dalam jumlah kecil, dan volumenya sekecil yang masih membersihkan.
:::

::: {.kuis}
**Kuis cepat 7.1**

(a) Sebanyak 0,6000 g pupuk menghasilkan 0,4000 g BaSO₄. Hitung kadar belerang (S) dalam pupuk itu. (b) Sebutkan dua alasan mengapa Fe(OH)₃ tidak ditimbang dalam bentuk ketika ia mengendap.
:::

## 7.2 Ukuran partikel dan supersaturasi relatif

Dua analis mengendapkan sulfat yang sama dengan barium klorida. Analis A menuangkan BaCl₂ pekat sekaligus ke larutan sulfat pekat yang dingin; endapannya seputih susu, butirannya sangat halus, dan sebagian menembus kertas saring sehingga filtratnya keruh. Analis B mengencerkan larutan, memanaskannya hampir mendidih, lalu meneteskan BaCl₂ encer perlahan sambil diaduk; endapannya berupa butiran kristal yang cepat mengendap ke dasar gelas dan tersaring bersih. Zatnya sama, *K*sp-nya sama. Mengapa ukurannya berbeda seribu kali?

### Dua proses yang bersaing: pengintian dan pertumbuhan

Ketika hasil kali ion melampaui *K*sp, larutan berada dalam keadaan **lewat jenuh** dan endapan dapat terbentuk. Tetapi "terbentuk" melibatkan dua proses yang berbeda:

- **Pengintian** (*nukleasi*): beberapa ion atau molekul (mungkin hanya beberapa puluh) bergabung membentuk partikel padat terkecil yang stabil, yang disebut **inti**. Pengintian dapat terjadi pada permukaan pengotor padat (debu, goresan kaca), atau langsung di dalam larutan.
- **Pertumbuhan partikel**: ion-ion dari larutan menempel pada inti yang sudah ada, sehingga partikel membesar.

Kedua proses bersaing untuk ion yang sama. Bila pengintian menang, terbentuk sangat banyak inti dan masing-masing tidak sempat tumbuh: hasilnya banyak partikel kecil. Bila pertumbuhan menang, sedikit inti terbentuk dan masing-masing tumbuh besar. Ukuran akhir partikel ditentukan oleh **berapa banyak inti** yang lahir, karena massa endapan total sudah tetap (ditentukan oleh jumlah analit).

Kunci pengaturnya adalah seberapa jauh larutan melampaui kejenuhan. Laju pengintian meningkat **sangat tajam** (kira-kira eksponensial) dengan tingkat lewat jenuh, sedangkan laju pertumbuhan meningkat jauh lebih landai (kira-kira sebanding). Pada tingkat lewat jenuh yang kecil, pertumbuhan dominan; pada tingkat lewat jenuh yang besar, pengintian meledak.

### Supersaturasi relatif

Pada awal abad ke-20, kimiawan Rusia P. P. von Weimarn mengamati bahwa ukuran partikel berbanding terbalik dengan besaran yang sekarang disebut **supersaturasi relatif** (*relative supersaturation*, RSS):

$$\text{RSS} = \frac{Q - S}{S} \qquad \text{(7.2)}$$

dengan *Q* konsentrasi zat terlarut sesaat (di titik tempat pengendap baru masuk) dan *S* kelarutan kesetimbangannya. Persamaan (7.2) tidak dimaksudkan untuk menghitung diameter partikel dengan tepat; ia adalah **pedoman**: makin besar RSS, makin kecil partikel. Bila RSS besar, endapan cenderung koloid (partikel sekitar 1 nm sampai 1 µm, tidak tertahan kertas saring biasa). Bila RSS kecil, endapan cenderung kristal (partikel sepersepuluh milimeter atau lebih).

Rumus itu langsung memberi tahu kita **tiga tuas** untuk memperkecil RSS:

1. **Perkecil *Q***: larutan encer, pengendap encer, ditambahkan perlahan sambil diaduk kuat sehingga tidak ada titik dengan konsentrasi lokal tinggi.
2. **Perbesar *S***: endapkan pada suhu tinggi (kelarutan kebanyakan garam naik dengan suhu), atau dalam pH yang sedikit menaikkan kelarutan, lalu kembalikan pH secara perlahan setelah inti terbentuk.
3. **Bangkitkan pengendap perlahan di dalam larutan** sehingga *Q* tidak pernah melonjak (pengendapan dari larutan homogen, subbab 7.4).

Tuas kedua menjelaskan mengapa BaSO₄ diendapkan dari larutan **asam encer yang panas**: asam menaikkan kelarutan (Contoh 7.2 menunjukkan 3,3 kali pada H⁺ 0,1 M) dan panas menaikkannya lagi. Kerugian berupa kehilangan karena kelarutan diatasi kemudian dengan kelebihan barium dan pendinginan sebelum penyaringan.

::: {.contoh}
**Contoh 7.3 · Mengapa sebagian endapan selalu koloid**

Hitung RSS sesaat untuk keadaan berikut, dengan anggapan konsentrasi lokal di titik masuknya pengendap kira-kira sama dengan konsentrasi analit 0,010 M (atau 0,0020 M bila disebut): (a) BaSO₄ dalam larutan netral dingin; (b) BaSO₄ 0,0020 M dalam HCl 0,1 M; (c) AgCl; (d) Fe(OH)₃ pada pH 7. Untuk *S* pakai kelarutan dalam air murni (BaSO₄ di HCl 0,1 M: 3,44 × 10⁻⁵ M dari Contoh 7.2), AgCl dari *K*sp 1,8 × 10⁻¹⁰, dan untuk Fe(OH)₃ pada pH 7 kelarutan bersyarat *K*sp/[OH⁻]³ dengan *K*sp = 2 × 10⁻³⁹.

**Perkiraan.** RSS ≈ *Q*/*S* bila *Q* ≫ *S*. Untuk BaSO₄, 0,01/10⁻⁵ ≈ 10³. Untuk Fe(OH)₃, *S* sangat kecil sehingga RSS akan luar biasa besar.

**Penyelesaian.**

| Keadaan | *Q* (M) | *S* (M) | RSS |
|---|---|---|---|
| (a) BaSO₄, netral, dingin | 0,010 | 1,05 × 10⁻⁵ | 951 |
| (b) BaSO₄, encer, dalam HCl 0,1 M | 0,0020 | 3,44 × 10⁻⁵ | 57 |
| (c) AgCl | 0,010 | 1,34 × 10⁻⁵ | 744 |
| (d) Fe(OH)₃, pH 7 | 0,010 | 2 × 10⁻¹⁸ | 5 × 10¹⁵ |

Untuk (d): [OH⁻] = 10⁻⁷ M, *S* = 2 × 10⁻³⁹/(10⁻⁷)³ = 2 × 10⁻¹⁸ M.

**Memahami hasil.** Pengenceran lima kali dan asam saja sudah menurunkan RSS BaSO₄ dari sekitar 950 menjadi sekitar 57, dan pemanasan menurunkannya lagi. Untuk AgCl, RSS tidak dapat diturunkan banyak dengan cara yang sama, dan memang AgCl hampir selalu mengendap sebagai koloid yang kemudian **digumpalkan** (subbab 7.3). Untuk oksida terhidrat seperti Fe(OH)₃, tidak ada pengaturan praktis yang dapat menurunkan RSS 10¹⁵ ke angka puluhan: kelarutannya terlalu kecil. Endapan semacam ini **pasti** koloid. Pelajarannya: kita tidak dapat memilih ukuran partikel untuk setiap zat; untuk sebagian zat kita mengatur RSS, untuk sebagian yang lain kita harus pandai menangani koloid.
:::

::: {.dalam}
**Mengapa laju pengintian begitu peka terhadap lewat jenuh?** Inti yang sangat kecil mempunyai bagian permukaan yang besar dibanding volumenya, dan ion di permukaan berenergi lebih tinggi daripada ion di dalam kristal. Akibatnya partikel yang sangat kecil **lebih mudah larut** daripada kristal besar. Untuk setiap tingkat lewat jenuh ada ukuran kritis: partikel lebih kecil dari ukuran itu cenderung larut kembali, yang lebih besar cenderung tumbuh. Makin tinggi lewat jenuh, makin kecil ukuran kritis, dan makin mudah fluktuasi acak menghasilkan gugus seukuran itu. Teori pengintian klasik memberi laju yang bergantung secara eksponensial pada 1/(ln *Q*/*S*)², sehingga kenaikan lewat jenuh yang moderat dapat menaikkan laju pengintian berlipat-lipat orde. Persamaan von Weimarn adalah ringkasan praktis dari perilaku ini. Kelarutan partikel kecil yang lebih besar juga menjelaskan pematangan Ostwald di subbab 7.4.
:::

::: {.kuis}
**Kuis cepat 7.2**

(a) Hitung RSS bila *Q* sesaat 0,050 M dan *S* = 1,0 × 10⁻⁵ M. (b) Sebutkan tiga perubahan prosedur yang menurunkan RSS, dan untuk masing-masing katakan apakah ia bekerja pada *Q* atau pada *S*.
:::
