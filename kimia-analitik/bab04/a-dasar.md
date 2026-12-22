# Bab 4 Kesetimbangan Kimia untuk Analisis

Bayangkan kita menerima dua angka dari laboratorium. Satu liter sampel urine pada 25 °C mengandung 3,0 mmol kalsium dan 0,25 mmol oksalat. Kalsium oksalat adalah penyusun utama kebanyakan batu ginjal, jadi kita ingin tahu apakah kedua zat itu akan membentuk kristal. Sekilas caranya mudah. Kalikan kedua kadar itu, lalu bandingkan hasilnya dengan sebuah angka di tabel kelarutan.

Mari kita coba. Kita ubah kedua kadar ke mol per liter, lalu bagi masing-masing dengan konsentrasi acuan 1 mol/L agar angka yang dibandingkan tidak bersatuan. Hasil kalinya $(3{,}0\times10^{-3})(2{,}5\times10^{-4})=7{,}5\times10^{-7}$. Jika kita gunakan hasil kali kelarutan kalsium oksalat monohidrat (CaC₂O₄·H₂O) dari Tabel B.1, yaitu $1{,}7\times10^{-9}$, perbandingannya sekitar **440**. Dengan angka sebesar ini, kristal seolah-olah pasti terbentuk.

Namun, ada satu hal yang tadi kita lewati. Laporan laboratorium menyebut jumlah **seluruh** kalsium dalam sampel, padahal yang dapat bergabung menjadi kristal hanyalah ion Ca²⁺ yang bebas. Sebagian kalsium mungkin terikat pada sitrat, dan sebagian oksalat mungkin terikat pada magnesium. Kita belum tahu berapa bagian dari masing-masing kadar yang seharusnya masuk ke dalam perhitungan.

Masih ada dua hal lain. Ion-ion di sekitar Ca²⁺ dan C₂O₄²⁻ ikut memengaruhi kecenderungan keduanya untuk membentuk padatan, dan dalam larutan yang sudah lewat jenuh pun kristal memerlukan waktu untuk terbentuk dan tumbuh. Jadi, angka 440 belum menjawab pertanyaan kita. Gunanya justru menunjukkan apa saja yang masih harus diperiksa.

Persoalan serupa muncul ketika kita menimbang endapan di laboratorium. Kita ingin hampir semua analit masuk ke dalam padatan, sementara ion pengganggu tetap tinggal di larutan. Untuk memilih kondisi yang tepat, kita perlu tahu dalam bentuk apa analit berada, berapa banyak yang masih larut, dan bagaimana keduanya berubah ketika pereaksi ditambahkan.

Kita mulai dengan membedakan zat yang dimasukkan ke dalam air dari spesies yang akhirnya ada di dalamnya (subbab 4.1). Setelah memahami cara membaca tetapan kesetimbangan (4.2–4.3), kita akan menaksir berapa banyak zat yang larut dan kapan dua ion dapat dipisahkan melalui pengendapan (4.4–4.5). Selanjutnya kita mengatur ketersediaan ion melalui pH dan pembentukan kompleks (4.6–4.11). Di akhir bab, kita kembali ke contoh kalsium oksalat dengan memperhitungkan pengaruh lingkungan ionik (4.12–4.13).

::: {.kuis}
**Pertanyaan pembuka**

1. Jika satu liter air murni pada 25 °C mencapai kejenuhan saat mencuci endapan AgCl, berapa miligram AgCl yang hilang karena pelarutan?
2. Air murni pada 37 °C mempunyai pH sekitar 6,8. Jelaskan bagaimana air ini tetap dapat bersifat netral.
3. Perkirakan perubahan pH ketika larutan HCl terus diencerkan sampai konsentrasinya 10⁻⁸ M.
4. Mengapa 10 mL larutan amonia 1,0 M dapat melarutkan jauh lebih banyak AgCl daripada AgI?
5. Telusuri pengaruh KNO₃ terhadap kelarutan BaSO₄ meskipun keduanya tidak memiliki ion senama.
6. Bagaimana data energi bebas pembentukan dapat digunakan untuk memperkirakan kelarutan suatu garam?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. membedakan elektrolit kuat, lemah, dan nonelektrolit, serta konsentrasi analitis dan konsentrasi kesetimbangan;
2. menuliskan ungkapan tetapan kesetimbangan dan menghitung *K* dari ΔG°, serta meramalkan arah reaksi dari *Q*;
3. menggabungkan, membalik, dan menskalakan tetapan kesetimbangan, dan memakai asas Le Châtelier;
4. menghitung kelarutan molar dari *K*sp dan sebaliknya, termasuk pengaruh ion senama;
5. menentukan ambang kejenuhan, membedakannya dari kemunculan kristal dan menilai hasil pemisahan bertingkat;
6. menghitung pH larutan asam dan basa kuat, termasuk larutan yang sangat encer;
7. menghitung pH larutan asam lemah, basa lemah, dan garamnya, serta menguji setiap pendekatan yang dipakai;
8. menghitung fraksi spesies kompleks dari tetapan bertahap dan keseluruhan;
9. menggambar diagram tangga untuk asam–basa dan kompleks serta menilai kapan dua bentuk perlu diperhitungkan bersama;
10. menghitung kekuatan ion dan koefisien aktivitas, serta menjelaskan efek garam pada kesetimbangan.
:::

::: {.mat}
**Prasyarat**

Gunakan kembali konsentrasi molar dan stoikiometri dari Bab 1. Kita juga akan memakai logaritma, persamaan kuadrat, konsep kesetimbangan dinamis, perpindahan proton menurut Brønsted–Lowry dan energi Gibbs.

Kecuali dinyatakan lain, kita bekerja pada 25 °C dengan data latihan dari Lampiran B (*K*sp), C (*K*a) dan D (tetapan pembentukan kompleks). Dalam hitungan ideal, kurung siku menyatakan konsentrasi spesies dalam mol/L. Bila konsentrasi masuk ke dalam logaritma atau menggantikan aktivitas, kita memakai angka konsentrasinya setelah dibagi 1 mol/L. Dengan cara ini [Ag⁺] sebesar 0,010 M menyumbang faktor 0,010 pada hasil kali ion. Kita akan menguji pendekatan ini di subbab 4.12–4.13.
:::

::: {.strategi}
**Jalur baca · 4.2, 4.5, 4.12**

Untuk menilai apakah kristal dapat tumbuh dalam sampel pembuka, mulailah dari arah reaksi di subbab 4.2. Di subbab 4.5, ikuti dua larutan yang baru dicampur pada Contoh 4.8. Kita dapat menentukan apakah campuran lewat jenuh sebelum melihat satu pun kristal. Di subbab 4.12, periksa apa yang masih perlu diketahui jika laporan laboratorium hanya memuat kadar total.

**Cek setelah contoh.** Kerjakan Soal 24 dengan cara yang sama seperti Contoh 4.8. Kedua volume sama, jadi kadar setiap ion yang berasal dari satu larutan saja turun menjadi separuh. Jika hasil kali ion untuk garam 1:1 tidak turun menjadi seperempat dari hasil kali kedua kadar asal, periksa volume pembagi dan bentuk ion yang dihitung.
:::

## 4.1 Larutan elektrolit dan zat terlarut dalam air

Siapkan dua gelas air murni. Ke dalam gelas pertama kita larutkan NaCl, dan ke dalam gelas kedua sukrosa, masing-masing sampai 0,010 mol/L. Keduanya sama jernih, sehingga mata tidak dapat membedakannya. Akan tetapi, alat pengukur daya hantar dapat. Dibandingkan dengan air semula, daya hantar larutan garam meningkat tajam, sedangkan daya hantar larutan gula hampir tidak berubah.

Penyebabnya terletak pada pembawa muatan. Dalam medan listrik, ion positif dan ion negatif bergerak ke arah yang berlawanan, dan karena tanda muatannya juga berlawanan, keduanya menyumbang arus dalam arah yang sama. Molekul sukrosa netral sehingga tidak ikut membawa arus. Jadi, kedua gelas mengandung zat terlarut sama banyak, tetapi hanya satu yang mengandung ion. Untuk menaksir jumlah ion dari daya hantar, kita masih perlu mengetahui muatan setiap jenis ion dan seberapa cepat ion itu bergerak dalam medan listrik tertentu.

Ketika NaCl larut, molekul air mengelilingi Na⁺ dengan sisi oksigennya yang bermuatan parsial negatif. Di sekitar Cl⁻, sisi hidrogen yang bermuatan parsial positif lebih sering menghadap ion. Ion yang dikelilingi molekul air disebut **ion terhidrasi**. Memisahkan ion dari kisi kristal memerlukan energi, tetapi hidrasi melepaskan energi. Pelarutan berlangsung mudah bila yang kedua kira-kira dapat mengimbangi yang pertama.

Air juga mempunyai permitivitas relatif yang tinggi, sekitar 78 pada 25 °C. Dalam model medium kontinu, gaya elektrostatik antarmuatan pada jarak yang sama menjadi sekitar 1/78 gaya di ruang hampa. Itulah sebabnya ion yang sudah terpisah tidak segera bergabung kembali. Gambaran ini berlaku untuk ion yang cukup berjauhan. Di dekat permukaan ion, susunan molekul air ikut menentukan interaksinya. Permitivitas air juga sama untuk semua garam, sehingga angka itu saja tidak dapat menjelaskan mengapa NaCl mudah larut sedangkan AgCl sukar larut. Kita juga perlu menimbang perbedaan energi kisi dan hidrasi kedua garam serta perubahan entropi ion dan pelarut saat kristal melarut.

### Elektrolit kuat, elektrolit lemah, dan nonelektrolit

Zat terlarut yang menghasilkan ion dalam air disebut **elektrolit**, karena larutannya menghantarkan listrik. Ada dua golongan.

- **Elektrolit kuat** terurai hampir sempurna menjadi ion. Termasuk di sini sebagian besar garam (NaCl, KNO₃, CuSO₄), asam kuat (HCl, HNO₃, HClO₄, dan tahap pertama H₂SO₄), dan basa kuat (NaOH, KOH, Ba(OH)₂).
- **Elektrolit lemah** menghasilkan ion melalui reaksi yang berlangsung sebagian. Contohnya asam asetat, HF, dan amonia. Amonia menerima proton dari air sehingga terbentuk NH₄⁺ dan OH⁻. Fraksi yang berubah menjadi ion bergantung pada konsentrasi. Pada pengenceran yang cukup besar, fraksi itu dapat menjadi besar sekalipun zatnya tergolong elektrolit lemah.

**Nonelektrolit** seperti sukrosa, glukosa, etanol, dan urea larut sebagai molekul yang praktis tidak menghasilkan ion dalam air. Larutannya masih dapat menghantarkan arus lemah karena ion yang sudah ada di dalam air.

Jangan sampai elektrolit lemah tertukar dengan garam yang sukar larut. Larutan jenuh AgCl juga memiliki daya hantar kecil, tetapi penyebabnya berbeda. Hanya sedikit AgCl yang larut, sedangkan bagian yang larut itu hampir seluruhnya menjadi ion. Karena itu AgCl kita golongkan sebagai elektrolit kuat yang sukar larut. Sebaliknya, asam asetat bercampur dengan air dalam segala perbandingan, tetapi pada konsentrasi 0,10 M hanya sekitar 1,3 % molekulnya yang terionisasi (Contoh 4.14). Jadi, untuk menilai **kelarutan** kita menanyakan berapa banyak zat yang masuk ke larutan. Untuk menilai **kekuatan elektrolit**, kita memperhatikan sejauh mana bagian yang larut itu menghasilkan ion.

### Konsentrasi analitis dan konsentrasi kesetimbangan

Misalkan kita mengencerkan 0,1000 mol asam asetat dengan air hingga volume larutan 1,000 L. Pada label kita tulis “asam asetat 0,1000 M”. Angka pada label itu hanya menyatakan apa yang kita masukkan, bukan apa yang akhirnya ada di dalam labu. Jumlah mol yang dimasukkan dibagi dengan volume akhir larutan disebut **konsentrasi analitis** atau **konsentrasi formal**, *F*, dan dapat dihitung tanpa mengetahui satu pun tetapan kesetimbangan. Untuk asam asetat kita juga menuliskannya sebagai $c_\text{HOAc}$, dengan HOAc sebagai singkatan CH₃COOH.

Jika yang kita perlukan adalah kadar molekul CH₃COOH yang masih utuh, kita perlu mengetahui berapa banyak yang telah menyerahkan proton kepada air. Setiap bentuk kimia mempunyai **konsentrasi kesetimbangan** sendiri, yakni konsentrasi spesies itu ketika kesetimbangan tercapai. Kita memakai tanda kurung siku untuk menyatakan konsentrasi, misalnya [CH₃COOH] dan [CH₃COO⁻]. Dalam pembahasan reaksi di air kita tulis H⁺ untuk proton terhidrasi.

Kedua konsentrasi itu tidak bebas satu sama lain. Setiap molekul asam asetat yang melepaskan proton menghasilkan tepat satu ion asetat, sehingga jumlah mol gugus asetat tetap. Setelah dibagi dengan volume larutan, pernyataan itu menjadi **neraca massa** berikut.

$$c_\text{HOAc} = [\text{CH}_3\text{COOH}] + [\text{CH}_3\text{COO}^-] \qquad \text{(4.1)}$$

Neraca ini tetap dipenuhi berapa pun bagian asam yang terurai, sehingga dari neraca saja kita belum dapat menentukan kedua konsentrasi. Kita masih memerlukan tetapan kesetimbangan, yang menjadi pokok subbab berikutnya. Pada garam yang terdisosiasi sempurna, perhitungannya lebih sederhana jika ion-ionnya tidak bereaksi lebih lanjut. Dalam keadaan itu kita dapat langsung memakai perbandingan mol dalam rumus garam.

::: {.contoh}
**Contoh 4.1 · Konsentrasi ion dari garam yang larut**

Hitung konsentrasi kesetimbangan ion dalam larutan 0,020 M Al₂(SO₄)₃, dengan menganggap garam terurai sempurna dan ion tidak bereaksi lebih lanjut.

**Perkiraan.** Perhatikan angka kecil di luar tanda kurung pada Al₂(SO₄)₃. Setiap dua ion aluminium disertai tiga ion sulfat, sehingga kita mengharapkan konsentrasi sulfat satu setengah kali konsentrasi aluminium. Hasil akhirnya juga harus memenuhi keseimbangan muatan.

**Penyelesaian.** Ambil satu liter larutan sebagai dasar perhitungan. Di dalamnya terdapat 0,020 mol satuan rumus Al₂(SO₄)₃. Ketika garam terdisosiasi, setiap mol garam menyumbang dua mol Al³⁺ dan tiga mol SO₄²⁻. Karena jumlah ini terdapat dalam satu liter, kita langsung memperoleh konsentrasi dalam mol/L.

$$[\text{Al}^{3+}] = 2 \times 0{,}020 = 0{,}040\ \text{M} \qquad [\text{SO}_4^{2-}] = 3 \times 0{,}020 = 0{,}060\ \text{M}$$

**Memahami hasil.** Jumlah ion sulfat yang lebih besar tetap sesuai dengan kenetralan listrik. Setiap Al³⁺ membawa tiga muatan positif, sedangkan setiap SO₄²⁻ membawa dua muatan negatif. Dalam satu liter, jumlah muatan positif elementer adalah 3 × 0,040 = 0,12 mol dan jumlah muatan negatif elementer adalah 2 × 0,060 = 0,12 mol. Jadi, kelebihan jumlah ion sulfat tepat diimbangi oleh muatan yang lebih besar pada tiap ion aluminium.

Angka 0,040 M juga menyatakan konsentrasi total aluminium. Dalam larutan nyata, sebagian ion aluminium terhidrasi melepaskan proton dari molekul air yang terikat dan membentuk Al(OH)²⁺. Akibatnya, larutan bersifat asam dan konsentrasi Al³⁺ bebas lebih rendah daripada kadar aluminium total. Kita akan menghitung pengaruh reaksi semacam ini di subbab 4.9.
:::

### Air sebagai pelarut yang ikut bereaksi

Dalam contoh aluminium, proton berasal dari molekul air yang terikat pada logam. Pada amonia, air juga bertindak sebagai pemberi proton. Bandingkan letak air dan ion yang terbentuk pada kedua reaksi berikut.

$$\begin{aligned}
\mathrm{NH_3+H_2O}&\rightleftharpoons\mathrm{NH_4^++OH^-}\\
\mathrm{CH_3COOH+H_2O}&\rightleftharpoons\mathrm{CH_3COO^-+H_3O^+}
\end{aligned}$$

Pada baris pertama, air bertindak sebagai asam. Ia kehilangan proton dan menjadi OH⁻. Pada baris kedua, air bertindak sebagai basa. Ia menerima proton dan menjadi H₃O⁺. Dalam kedua reaksi, muatan total tetap nol walaupun jumlah ion bertambah. Kita akan menggunakan perbedaan peran air ini untuk menjelaskan pH larutan garam di subbab 4.9.

::: {.awas}
**Awas · Berapa banyak endapan yang hilang?**

AgCl yang sering digolongkan sebagai garam “tidak larut” masih dapat larut sekitar 1,9 mg per liter air murni pada 25 °C (Contoh 4.5). Jika satu liter air pencuci mencapai kejenuhan dan cairannya dibuang, dari endapan 200 mg kita kehilangan sekitar 0,95 %. Kehilangan yang sama dari endapan 2,0 g hanya sekitar 0,095 %. Jadi, kata “tidak larut” selalu perlu dilengkapi dengan pertanyaan “dibandingkan dengan apa?”. Kehilangan yang sama dapat diabaikan pada satu analisis dan merusak hasil pada analisis lain.
:::

::: {.kuis}
**Kuis cepat 4.1**

(a) Golongkan sebagai elektrolit kuat, lemah, atau nonelektrolit: KCl, HCOOH, sukrosa, HNO₃, NH₃, BaSO₄. (b) Tuliskan neraca massa untuk larutan amonia dengan konsentrasi analitis 0,050 M.
:::

## 4.2 Tetapan kesetimbangan dan hubungannya dengan ΔG°

Bayangkan kita membiarkan AgCl dalam air hingga larutan jenuh dan masih ada sedikit padatan di dasar gelas. Jika kita mengukur konsentrasi Ag⁺ dan Cl⁻ beberapa kali, hasilnya tetap. Apakah ini berarti kristal AgCl sudah berhenti melarut?

Ternyata tidak. Di permukaan kristal, ion terus lepas ke dalam air. Hanya saja, dalam selang waktu yang sama, ion dari larutan yang kembali bergabung dengan kristal sama banyaknya. Karena kedua proses berlangsung sama cepat, konsentrasi ion dalam larutan tetap. Keadaan inilah yang disebut **kesetimbangan dinamis**.

Bagaimana kita dapat mengetahuinya jika konsentrasinya tidak berubah? Salah satu caranya adalah memberi tanda pada ion. Ganti sebagian kecil klorida dalam larutan dengan klorida yang isotopnya berbeda, tanpa mengubah kadar klorida total. Beberapa waktu kemudian, angkat kristalnya, singkirkan cairan yang menempel, lalu periksa isinya. Jika isotop penanda ditemukan di dalam kristal, bukan sekadar menempel di permukaannya, ion pasti tetap berpindah meskipun kadar totalnya diam.

::: {.ilmuwan}
**Jejak ilmuwan · Guldberg dan Waage menguji kesetimbangan dari dua arah**

Dalam tulisan mereka pada 1867, Cato M. Guldberg dan Peter Waage membahas percobaan dengan dua garam barium yang sukar larut. Mereka mempertemukan barium sulfat dengan kalium karbonat, kemudian mempelajari perubahan sebaliknya dengan mempertemukan barium karbonat dengan kalium sulfat. Dalam notasi ion yang kita gunakan sekarang, hubungan kedua padatan itu dapat ditulis

$$\mathrm{BaSO_4(s)+CO_3^{2-}\rightleftharpoons BaCO_3(s)+SO_4^{2-}}.$$

Bayangkan kita mulai dengan 100 bagian barium sebagai sulfat. Jika 20 bagian berubah menjadi karbonat, tersisa 80 bagian sebagai sulfat. Untuk mencapai komposisi akhir yang sama dari arah sebaliknya, berapa bagian dari 100 bagian barium dalam karbonat harus berubah menjadi sulfat? Dengan jumlah total setiap komponen dan kondisi yang sama, kita mengharapkan 80 bagian. Guldberg dan Waage memakai ilustrasi ini untuk menerangkan cara membandingkan kedua percobaan. Mereka juga melaporkan bahwa hasil dari arah sebaliknya lebih kecil daripada yang diharapkan.

Dalam upaya meramalkan komposisi akhir dari berbagai komposisi awal, mereka menghubungkan pengaruh pereaksi dengan hasil kali besaran yang mereka sebut **massa aktif**. Gagasan ini menjadi bagian dari sejarah **hukum aksi massa**. Rumusan termodinamika yang kita pakai sekarang menggunakan aktivitas dengan definisi tersendiri.

*Pelajaran untuk kita.* Mendekati keadaan akhir dari dua arah memberi kita cara menguji dugaan bahwa kesetimbangan sudah tercapai. Bila hasilnya berbeda, salah satu langkah yang dapat kita coba adalah memperpanjang waktu kontak sambil menjaga suhu dan komposisi total tetap. Jika selisih mengecil, ada alasan untuk menyelidiki apakah perubahan yang lambat ikut memengaruhi pengukuran semula.
:::

### Ungkapan tetapan kesetimbangan

Kembali ke AgCl. Jika larutan sudah mengandung klorida sejak awal, konsentrasi Ag⁺ pada kejenuhan tidak akan sama dengan konsentrasinya dalam air murni. Yang tetap pada suhu tertentu adalah **hasil kali** aktivitas Ag⁺ dan Cl⁻. Hubungan semacam ini berlaku untuk reaksi apa pun. Tulislah reaksi umumnya sebagai berikut.

$$a\text{A} + b\text{B} \rightleftharpoons c\text{C} + d\text{D}$$

Kita kalikan aktivitas produk dan membaginya dengan hasil kali aktivitas pereaksi. Setiap aktivitas dipangkatkan dengan koefisien spesies itu dalam persamaan reaksi yang sudah setara. Huruf $a$ di depan A menyatakan koefisien stoikiometri, sedangkan $a_\mathrm{A}$ dengan indeks menyatakan aktivitas A. Nilai hasil bagi ini saat setimbang disebut **tetapan kesetimbangan** *K*.

$$K=\frac{a_\mathrm{C}^{c}\,a_\mathrm{D}^{d}}{a_\mathrm{A}^{a}\,a_\mathrm{B}^{b}}\qquad\text{(4.2)}$$

Aktivitas $a_i$ menyatakan keadaan suatu spesies dibandingkan dengan keadaan standarnya. Nilainya tak berdimensi, sehingga *K* termodinamik juga tak berdimensi. Untuk perhitungan awal kita memakai pendekatan berikut. Di subbab 4.12 kita akan melihat kapan pendekatan ini perlu diperbaiki.

- Untuk zat terlarut dalam larutan cukup encer, gunakan $a_i\approx[i]/c^\circ$ dengan $c^\circ=1$ mol/L. Karena nilai pembaginya satu, kita dapat memakai angka konsentrasi molar dalam perhitungan.
- Untuk gas yang mendekati ideal, gunakan tekanan parsial dibagi tekanan standar 1 bar.
- Aktivitas padatan murni dan cairan murni dalam keadaan standarnya bernilai satu. Untuk air sebagai pelarut dalam larutan encer, aktivitasnya mendekati satu.

Misalnya, dua gelas berisi larutan jenuh AgCl pada suhu dan komposisi pelarut yang sama. Gelas kedua menyimpan lebih banyak padatan di dasar. Selama fase padat murni yang sama masih ada, menambah massanya tidak mengubah aktivitas fase itu. Kadar ion dalam kedua gelas pun sama. Menghaluskan kristal dapat mempercepat tercapainya kesetimbangan karena luas permukaan bertambah, tetapi kadar akhirnya praktis tidak berubah. Seberapa cepat larutan menjadi jenuh dan seberapa pekat larutan jenuh itu adalah dua hal yang berbeda.

Nilai *K* yang besar berarti kesetimbangan condong ke produk. Namun, *K* tidak langsung menyatakan berapa persen pereaksi yang berubah, karena itu bergantung pula pada komposisi awal dan stoikiometri. *K* juga tidak menyatakan berapa lama reaksi berlangsung. Untuk itu kita memerlukan informasi tentang laju reaksi.

### Energi bebas dan arah reaksi

Misalkan kita menaikkan kadar Ag⁺ dalam larutan jenuh AgCl dengan menambahkan sedikit larutan AgNO₃ pekat. Sesaat setelah pencampuran, hasil kali aktivitas ion dapat berbeda dari nilai pada kesetimbangan. Untuk menyatakan keadaan saat itu, kita gunakan **kuosien reaksi** *Q*. Bentuknya sama dengan ruas kanan persamaan (4.2), tetapi aktivitas yang kita masukkan adalah aktivitas pada saat yang sedang ditinjau. Untuk reaksi pelarutan AgCl, $Q=a_{\mathrm{Ag^+}}a_{\mathrm{Cl^-}}$ karena aktivitas padatan murni dalam keadaan standarnya sama dengan satu.

Pada suhu dan tekanan tetap, tanpa kerja lain selain kerja pemuaian, perubahan spontan menurunkan energi Gibbs sistem. Apakah pelarutan akan menurunkannya? Bayangkan sejumlah kecil AgCl berpindah dari kristal ke larutan. Perubahan energi Gibbs per mol reaksi dalam batas perpindahan yang sangat kecil itu disebut **energi Gibbs reaksi**, $\Delta_\mathrm{r}G$, yang kita singkat ΔG. Besaran ini bergantung pada komposisi saat itu.

$$\Delta G = \Delta G^\circ + RT\ln Q \qquad \text{(4.3)}$$

ΔG° adalah energi Gibbs reaksi standar. Suku $RT\ln Q$ memperhitungkan pengaruh komposisi. Karena *Q* tak berdimensi, logaritma naturalnya juga tak berdimensi. Dengan tetapan gas *R* ≈ 8,314 J mol⁻¹ K⁻¹ dan suhu *T* dalam kelvin, kedua suku di ruas kanan dinyatakan dalam J/mol.

::: {.dalam}
**Lebih dalam · Mengapa koefisien reaksi menjadi pangkat?**

Untuk memisahkan sumbangan tiap zat, kita gunakan **potensial kimia** $\mu_i$. Besaran ini menyatakan perubahan energi Gibbs per mol penambahan yang sangat kecil dari zat *i* pada suhu, tekanan, dan jumlah zat lain yang tetap. Aktivitas didefinisikan melalui hubungan $\mu_i-\mu_i^\circ=RT\ln a_i$, dengan $\mu_i^\circ$ potensial kimia standar. Simbol μ tanpa indeks di subbab 4.12 akan menyatakan besaran lain, yaitu kekuatan ion.

Untuk reaksi yang mendasari persamaan (4.2), setiap kali terbentuk *c* mol C, terbentuk pula *d* mol D dan terpakai *a* mol A serta *b* mol B. Karena itu, sumbangan C terhadap ΔG adalah $c\mu_\mathrm{C}$ dan sumbangan A adalah $-a\mu_\mathrm{A}$. Setelah memisahkan bagian standar dari keempat sumbangan, kita memperoleh

$$\frac{\Delta G-\Delta G^\circ}{RT}
=c\ln a_\mathrm{C}+d\ln a_\mathrm{D}-a\ln a_\mathrm{A}-b\ln a_\mathrm{B}.$$

Gunakan $c\ln a_\mathrm{C}=\ln(a_\mathrm{C}^c)$ dan lakukan hal serupa untuk tiga suku lainnya. Penjumlahan logaritma menghasilkan logaritma hasil kali, sedangkan pengurangan menempatkan aktivitas pereaksi di penyebut. Seluruh ruas kanan kini menjadi $\ln Q$, tepat seperti dalam persamaan (4.3).
:::

Pada kesetimbangan yang dapat dicapai dari kedua arah, perubahan kecil ke arah mana pun tidak lagi menurunkan energi Gibbs. Dengan memasukkan ΔG = 0 dan *Q* = *K* ke persamaan (4.3), kita memperoleh $0=\Delta G^\circ+RT\ln K$. Jadi,

$$\Delta G^\circ = -RT\ln K \qquad\text{atau}\qquad K = e^{-\Delta G^\circ/RT} \qquad \text{(4.4)}$$

Untuk menilai keadaan sebelum setimbang, gantikan ΔG° pada persamaan (4.3) dengan $-RT\ln K$. Selisih dua logaritma memberi $\Delta G=RT\ln(Q/K)$. Karena *RT* positif, kita cukup membandingkan *Q* dengan *K*.

- Bila *Q* < *K*, logaritmanya negatif. Reaksi maju menurunkan energi Gibbs. Dalam contoh kita, AgCl dapat larut selama padatannya tersedia.
- Bila *Q* > *K*, logaritmanya positif. Reaksi balik, yaitu pengendapan AgCl, menurunkan energi Gibbs.
- Bila *Q* = *K*, logaritmanya nol. Larutan tepat jenuh terhadap AgCl.

Jika penambahan AgNO₃ tadi menaikkan aktivitas Ag⁺ sementara aktivitas Cl⁻ hampir tetap, *Q* akan melampaui *K*. Kita pun memperkirakan bahwa sebagian perak akan berpindah ke fase padat.

Dengan cara ini kita mendapat pembagian tugas yang jelas. Data energi Gibbs standar memberi kita *K*, yaitu tujuan reaksi. Komposisi larutan memberi kita *Q*, yaitu posisi reaksi saat ini. Selisih keduanya menentukan arah.

::: {.contoh}
**Contoh 4.2 · Hasil kali kelarutan AgCl dari tabel termodinamika**

Gunakan data energi Gibbs pembentukan standar berikut pada 25 °C untuk latihan ini. Ag⁺(aq) +77,11 kJ/mol; Cl⁻(aq) −131,23 kJ/mol; AgCl(s) −109,79 kJ/mol. Hitung *K* untuk AgCl(s) ⇌ Ag⁺(aq) + Cl⁻(aq).

**Perkiraan.** Pada 25 °C, *RT* ln 10 sekitar 5,7 kJ/mol. Jadi setiap kenaikan ΔG° sebesar 5,7 kJ/mol menurunkan *K* dengan faktor sepuluh. Dari angka pembentukan di atas, energi kedua ion berjumlah sekitar −54 kJ/mol, sedangkan padatannya sekitar −110 kJ/mol. Selisihnya mendekati +56 kJ/mol. Kita mengharapkan *K* sekitar 10⁻¹⁰.

**Penyelesaian.** Untuk satu mol AgCl yang larut, kita memperoleh satu mol Ag⁺ dan satu mol Cl⁻. Energi Gibbs adalah fungsi keadaan, jadi ΔG° reaksi sama dengan jumlah energi Gibbs pembentukan produk dikurangi energi Gibbs pembentukan pereaksi, apa pun jalurnya. Perhatikan tandanya. Nilai untuk padatan negatif, sehingga pengurangannya menambah 109,79 kJ/mol.

$$\Delta G^\circ = (77{,}11 - 131{,}23) - (-109{,}79) = +55{,}67\ \text{kJ/mol}$$
Agar satuannya sesuai dengan *R*, ubah 55,67 kJ/mol menjadi 55 670 J/mol. Suhu pada persamaan (4.4) adalah 25 + 273,15 = 298,15 K. Kita simpan beberapa angka tambahan pada *R* karena pembulatan pada pangkat dapat memengaruhi angka terakhir *K*.

$$K = \exp\left(-\frac{55\,670}{8{,}31446 \times 298{,}15}\right) \approx 1{,}77 \times 10^{-10}$$

**Memahami hasil.** Untuk reaksi pelarutan garam ini, *K* disebut hasil kali kelarutan dan ditulis *K*sp. Hasil ini dekat dengan nilai Lampiran B, yaitu $1{,}8\times10^{-10}$. Tanda positif ΔG° menghasilkan pangkat negatif pada fungsi eksponensial, sesuai dengan kelarutan AgCl yang kecil. Karena hubungannya eksponensial, perubahan 1 kJ/mol pada ΔG° pada suhu ini mengubah *K* dengan faktor sekitar 1,50 atau kebalikannya, bergantung pada arah perubahan.
:::

Telusuri Gambar 4.1 mulai dari log *Q* = −12, lalu bandingkan dengan titik pada log *Q* = −8. Kedua titik itu berada di sisi yang berlawanan dari *K*sp. Bila [Ag⁺] dan [Cl⁻] masing-masing 10⁻⁶ M, *Q* = 10⁻¹². Nilai ini di bawah *K* dan ΔG pelarutan sekitar −12,8 kJ/mol. AgCl yang dimasukkan cenderung larut. Bila kedua konsentrasi 10⁻⁴ M, *Q* menjadi 10⁻⁸ dan ΔG pelarutan sekitar +10,0 kJ/mol. Kini pengendapan lebih menguntungkan. Kapan kristal pertama tampak masih bergantung pada proses pembentukan inti kristal.

![Gambar 4.1 Energi Gibbs reaksi pelarutan AgCl pada 25 °C, dihitung dari persamaan (4.3). Karena ln *Q* = (ln 10) log *Q*, setiap langkah satu satuan ke kanan menaikkan ΔG sekitar 5,71 kJ/mol. Garis memotong sumbu mendatar pada log *K*sp ≈ −9,75. Tanda ΔG menunjukkan arah yang diunggulkan secara termodinamika.](fig/energi-bebas.png)

### Pengaruh suhu

Sejauh ini kita mengubah komposisi pada suhu tetap. Jika air pencuci dipanaskan, apakah jumlah AgCl yang dapat larut dalam satu liter air ikut bertambah? Kita tidak dapat menjawabnya hanya dengan mengganti suhu pada persamaan (4.4), karena ΔG° sendiri dapat berubah dengan suhu.

Untuk memperkirakan perubahan *K* dari suhu $T_1$ ke $T_2$, kita memerlukan entalpi reaksi standar ΔH°. Persamaan **van ’t Hoff** menyatakan bahwa kemiringan grafik ln *K* terhadap $1/T$ adalah $-\Delta H^\circ/R$. Jika ΔH° hampir tetap sepanjang selang suhu itu, grafiknya mendekati garis lurus. Kalikan kemiringan tadi dengan perubahan $1/T$ untuk memperoleh perubahan ln *K*, yaitu $\ln K_2-\ln K_1=\ln(K_2/K_1)$. Nyatakan suhu dalam kelvin dan gunakan satuan energi yang sama untuk ΔH° dan *R*.

$$\ln\frac{K_2}{K_1} = -\frac{\Delta H^\circ}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right) \qquad \text{(4.5)}$$

Periksa tanda kedua ruas. Ketika suhu naik, $1/T_2$ lebih kecil daripada $1/T_1$. Untuk pelarutan endotermik seperti pelarutan AgCl (ΔH° ≈ +65,4 kJ/mol), ruas kanan menjadi positif. Jadi $K_2/K_1$ lebih besar daripada satu. Dengan nilai awal pada Contoh 4.2, kita peroleh *K*sp sekitar $1{,}4\times10^{-9}$ pada 50 °C dan $3{,}6\times10^{-8}$ pada 100 °C. Makin jauh suhu dari 25 °C, makin penting memeriksa kembali anggapan bahwa ΔH° tetap.

Dalam air yang mula-mula murni, tiap mol AgCl yang larut memberikan jumlah mol Ag⁺ dan Cl⁻ yang sama. Jika kita abaikan reaksi samping dan memakai pendekatan ideal, kedua konsentrasi sama dengan kelarutan molar *s*. Jadi angka *s* dalam mol/L adalah akar kuadrat *K*sp. Kenaikan *K*sp sekitar 200 kali dari 25 ke 100 °C berarti kelarutan naik sekitar $\sqrt{200}$ atau 14 kali.

Karena itu, untuk mengurangi kehilangan, AgCl sebaiknya dicuci dengan cairan dingin. Pada tahap pematangan endapan pertimbangannya berbeda. Di sana kelarutan yang sedikit lebih besar justru membantu kristal besar tumbuh (Bab 7). Suhu juga memengaruhi kesetimbangan air sendiri, sehingga pH air netral ikut berubah (subbab 4.6).

::: {.otak}
**Otak-atik · Pengaruh selisih energi pada tetapan**

Misalkan reaksi kedua memiliki ΔG° yang lebih rendah sebesar 5,71 kJ/mol daripada reaksi pertama pada 25 °C. Tetapan mana yang lebih besar, dan kira-kira berapa kali? Coba perkirakan sebelum membaca. Dengan mengurangkan dua bentuk persamaan (4.4) pada suhu yang sama, kita memperoleh

$$\ln\frac{K_2}{K_1}=-\frac{\Delta G_2^\circ-\Delta G_1^\circ}{RT}
\approx\frac{5\,710}{8{,}314\times298{,}15}\approx2{,}30.$$

Karena ln 10 ≈ 2,30, tetapan kedua sekitar sepuluh kali tetapan pertama. Selisih 20 kJ/mol dengan arah yang sama memberi faktor sekitar $10^{20/5{,}71}$, lebih dari tiga ribu. Jadi, selisih energi yang tampak kecil sudah cukup untuk mengubah tetapan berkali-kali lipat. Ingatlah bahwa yang dipakai di sini adalah selisih **energi Gibbs reaksi standar**, bukan energi satu ikatan saja. Ketika ligan berikatan dengan ion logam, misalnya, interaksi keduanya dengan pelarut serta entropi sistem juga berubah.
:::

::: {.kuis}
**Kuis cepat 4.2**

(a) Tuliskan ungkapan *K* untuk CaCO₃(s) + 2H⁺ ⇌ Ca²⁺ + CO₂(g) + H₂O. (b) Suatu reaksi mempunyai ΔG° = −11,4 kJ/mol pada 25 °C. Berapa *K*-nya?
:::

## 4.3 Memanipulasi tetapan kesetimbangan; asas Le Châtelier

Bayangkan dua tabung yang masing-masing berisi sedikit endapan putih AgCl. Jika kita menambahkan air pada tabung pertama dan larutan amonia dengan volume yang sama pada tabung kedua, endapan di tabung kedua dapat habis sementara sebagian besar endapan di tabung pertama masih tampak. Apa yang membuat amonia begitu berbeda dari air? Ikuti satu ion perak yang baru lepas dari kristal.

Di dalam larutan amonia, ion Ag⁺ dapat mengikat dua molekul NH₃ membentuk ion kompleks Ag(NH₃)₂⁺. Perak itu masih terlarut, tetapi kini hadir dalam bentuk lain. Untuk menghitung pengaruhnya, kita perlu menggabungkan dua reaksi, yaitu pelarutan AgCl dan pembentukan kompleks, yang dihubungkan oleh satu spesies bersama, Ag⁺.

Cara menggabungkan tetapan bergantung pada apa yang kita lakukan terhadap persamaan reaksinya. Tiga aturan berikut juga berlaku bila salah satu reaksi yang terlibat adalah penguraian asam dengan tetapan *K*a.

1. **Membalik reaksi** membalik *K*: bila A ⇌ B mempunyai *K*, maka B ⇌ A mempunyai 1/*K*.
2. **Mengalikan reaksi dengan *n*** memangkatkan *K* dengan *n*: 2A ⇌ 2B mempunyai *K*². (Mengalikan dengan ½ memberi $\sqrt{K}$.)
3. **Menjumlahkan reaksi** mengalikan tetapannya: bila reaksi 1 mempunyai *K*₁ dan reaksi 2 mempunyai *K*₂, reaksi jumlahnya mempunyai *K*₁*K*₂.

Ketiga aturan itu dapat kita telusuri ke hubungan $\ln K=-\Delta G^\circ/(RT)$ pada persamaan (4.4). Membalik reaksi mengubah tanda ΔG°, sedangkan mengalikan semua koefisien dengan *n* mengalikan ΔG° dengan *n*. Jika dua reaksi dijumlahkan, perubahan energi Gibbs standarnya juga dijumlahkan. Dengan demikian,

$$\ln K=\frac{-(\Delta G_1^\circ+\Delta G_2^\circ)}{RT}=\ln K_1+\ln K_2=\ln(K_1K_2).$$

Inilah alasan kita dapat menjumlahkan angka log *K* yang tercantum di tabel. Aturan penjumlahan logaritma juga berlaku untuk logaritma basis sepuluh, asalkan semua nilai memakai basis yang sama.

::: {.contoh}
**Contoh 4.3 · Melarutkan AgCl dengan amonia**

Hitung *K* untuk AgCl(s) + 2NH₃ ⇌ Ag(NH₃)₂⁺ + Cl⁻. Data: *K*sp AgCl = $1{,}8 \times 10^{-10}$; Ag⁺ + 2NH₃ ⇌ Ag(NH₃)₂⁺, $\beta_2 = 10^{7{,}22}$.

**Perkiraan.** Pada skala logaritma, pelarutan menyumbang sekitar −10 dan pembentukan kompleks sekitar +7. Jumlah kedua logaritma itu sekitar −3, sehingga hasil kali tetapannya berada di sekitar 10⁻³.

**Penyelesaian.** Tulis kedua reaksi dengan Ag⁺ di sisi berlawanan. Satu mol Ag⁺ dilepaskan oleh AgCl dan satu mol yang sama dipakai untuk membentuk kompleks, sehingga Ag⁺ saling menghapus ketika kedua reaksi dijumlahkan. Tetapannya tinggal dikalikan.

$$\begin{aligned}
\text{AgCl(s)} &\rightleftharpoons \text{Ag}^+ + \text{Cl}^- & K_\text{sp} &= 1{,}8 \times 10^{-10}\\
\text{Ag}^+ + 2\text{NH}_3 &\rightleftharpoons \text{Ag(NH}_3)_2^+ & \beta_2 &= 1{,}66 \times 10^{7}\\
\hline
\text{AgCl(s)} + 2\text{NH}_3 &\rightleftharpoons \text{Ag(NH}_3)_2^+ + \text{Cl}^- & K &= K_\text{sp}\beta_2 = 3{,}0 \times 10^{-3}
\end{aligned}$$

**Memahami hasil.** Nilai *K* gabungan masih di bawah satu. Apakah ini berarti AgCl tidak larut? Belum tentu. Arah reaksi ditentukan oleh perbandingan *K* dengan *Q*. Dalam larutan amonia yang mula-mula bebas perak dan klorida, aktivitas kedua produk pada awal pelarutan sangat kecil. Karena itu *Q* jauh di bawah 3,0 × 10⁻³ dan AgCl cenderung larut.

Proses yang sama dapat dilihat dari sudut pandang kristal. Ketika Ag⁺ berikatan dengan amonia, aktivitas Ag⁺ bebas turun. Jika semula larutan tepat jenuh, hasil kali aktivitas Ag⁺ dan Cl⁻ kini berada di bawah *K*sp. Selama masih ada padatan, AgCl dapat larut lagi. Untuk menaksir banyaknya AgCl yang larut, kita perlu memperhitungkan pula amonia yang terpakai. Dalam model pada Contoh 4.18, kelarutan AgCl dalam amonia 1,0 M sekitar 3.700 kali kelarutannya dalam air. Di subbab 6.5 kita akan melihat bagaimana pelarutan ini membantu memisahkan perak dari merkuri(I) setelah pemisahan timbal(II).
:::

::: {.contoh}
**Contoh 4.4 · Seberapa sempurna reaksi asam asetat dengan amonia?**

Hitung *K* untuk CH₃COOH + NH₃ ⇌ CH₃COO⁻ + NH₄⁺. Data: *K*a asam asetat = $1{,}75 \times 10^{-5}$; *K*a NH₄⁺ = $5{,}70 \times 10^{-10}$.

**Perkiraan.** Asam asetat lebih mudah melepaskan proton daripada amonium. Perbandingan kedua tetapan asam melebihi sepuluh ribu, sehingga produk diunggulkan.

**Penyelesaian.** Asam asetat melepaskan proton, sedangkan NH₃ menerimanya. Tabel memuat reaksi NH₄⁺ yang melepaskan proton. Balik reaksi itu agar NH₃ berada di ruas kiri. Tetapannya menjadi $1/K_{\mathrm{a,NH_4^+}}$. Ketika kedua reaksi dijumlahkan, H⁺ saling menghapus.

$$K=\frac{K_{\mathrm{a,HOAc}}}{K_{\mathrm{a,NH_4^+}}}=\frac{1{,}75\times10^{-5}}{5{,}70\times10^{-10}}\approx3{,}07\times10^4$$

**Memahami hasil.** Nilai log *K* ≈ 4,49 diperoleh dari tetapan sebelum pembulatan. Bila kita memakai angka p*K*a yang sudah dibulatkan, 9,24 − 4,76 memberi 4,48. Kedua cara mendukung perkiraan bahwa reaksi mengarah kuat ke produk.

Untuk melihat seberapa jauh reaksinya, misalkan kedua pereaksi mula-mula berkonsentrasi sama, produk belum ada, dan kita hanya memperhitungkan perpindahan proton ini. Jika fraksi yang bereaksi *f*, fraksi yang tersisa 1 − *f*. Karena ada dua produk dan dua pereaksi dengan koefisien satu, $K=f^2/(1-f)^2$. Dengan mengambil akar positif, kita peroleh $f=\sqrt{K}/(1+\sqrt{K})\approx0{,}9943$. Sekitar 99,43 % bereaksi. Dalam titrasi, kita juga perlu menilai tajamnya perubahan pH di sekitar titik ekuivalen (Bab 9).
:::

### Asas Le Châtelier

Sekarang ambil dua tabung yang keduanya berisi larutan AgCl jenuh yang dibuat dengan air murni dan sedikit kristal di dasar. Pada suhu tetap, tambahkan sedikit NaCl ke tabung pertama dan amonia ke tabung kedua. Untuk sementara, abaikan perubahan volume, pembentukan kompleks klorida dan penyimpangan dari perilaku ideal.

Di tabung pertama, tambahan Cl⁻ menaikkan hasil kali [Ag⁺][Cl⁻] di atas *K*sp. Ketika AgCl mengendap, setiap mol AgCl yang terbentuk mengurangi jumlah Ag⁺ dan Cl⁻ masing-masing satu mol. Kedua konsentrasi turun bersama sampai hasil kalinya kembali sama dengan *K*sp. Hasil kalinya kembali, tetapi konsentrasi masing-masing tidak. Selisih [Cl⁻] − [Ag⁺] tetap sebesar konsentrasi NaCl yang ditambahkan karena pengendapan mengurangi kedua kadar sama banyak. Jadi pada kesetimbangan baru, kadar Cl⁻ lebih tinggi dan kadar Ag⁺ lebih rendah daripada sebelum penambahan.

Di tabung kedua, pengikatan Ag⁺ oleh amonia justru menurunkan hasil kali ion. Sebagian AgCl larut dan memasok kembali Ag⁺. Jika semua kristal habis sebelum larutan jenuh, hasil kali ion dapat tetap di bawah *K*sp.

Kedua perubahan ini menggambarkan **asas Le Châtelier**. Bila kesetimbangan diganggu, sistem bergeser ke arah yang mengurangi pengaruh gangguan itu. Dalam praktik, asas ini paling aman dipakai dengan bertanya ke mana gangguan menggeser *Q*. Sedikit kelebihan pereaksi pengendap dapat menekan kadar ion yang ingin kita pisahkan. Sebaliknya, untuk melarutkan karbonat kita dapat menurunkan kadar CO₃²⁻ bebas melalui protonasi. Cara serupa berlaku pada titrasi bila salah satu produk dapat diikat oleh pereaksi lain.

Pada suhu tetap, kedua tabung tadi mempunyai *K*sp yang sama meskipun komposisi akhirnya berbeda. Katalis dapat mempercepat tercapainya kesetimbangan tanpa mengubah nilai *K*. Untuk memahami pengaruh perubahan suhu terhadap *K* kita kembali ke persamaan (4.5).

::: {.kuis}
**Kuis cepat 4.3**

Diketahui *K*sp CaF₂ = $3{,}9 \times 10^{-11}$ dan *K*a HF = $6{,}8 \times 10^{-4}$. Hitung *K* untuk CaF₂(s) + 2H⁺ ⇌ Ca²⁺ + 2HF. Apa artinya bagi pelarutan CaF₂ dalam asam?
:::
