# Bab 4 Kesetimbangan Kimia untuk Analisis

Bayangkan kita menerima dua angka dari laboratorium. Dalam satu liter sampel urine terdapat 3,0 mmol kalsium dan 0,25 mmol oksalat. Kita ingin memperkirakan apakah kalsium oksalat akan membentuk kristal. Sekilas, yang perlu kita lakukan hanya mengalikan kedua kadar itu dan membandingkan hasilnya dengan sebuah angka di tabel kelarutan.

Mari kita coba. Setelah satuan milimol diubah menjadi mol, hasil kalinya menjadi $(3{,}0\times10^{-3})(2{,}5\times10^{-4})=7{,}5\times10^{-7}$. Jika untuk ilustrasi kita ambil hasil kali kelarutan kalsium oksalat sebesar $1{,}7\times10^{-9}$, perbandingannya sekitar **440**. Angka sebesar ini seolah-olah membuat kesimpulannya mudah.

Ada satu langkah yang tadi kita lewati. Laporan laboratorium menyebut jumlah seluruh kalsium dalam sampel. Sebagian mungkin terikat pada sitrat, sehingga hanya sebagian yang hadir sebagai ion Ca²⁺ bebas. Demikian pula, sebagian oksalat dapat terikat pada magnesium. Kita belum tahu berapa bagian dari masing-masing kadar yang seharusnya masuk ke dalam perhitungan.

Bahkan setelah kita mengetahui kadar ion bebas, masih ada pengaruh ion lain di sekitarnya. Dan kalau larutan memang lewat jenuh, pembentukan inti kristal serta pertumbuhan kristal memerlukan waktu. Jadi, angka 440 tadi berguna untuk menunjukkan asumsi yang perlu kita periksa. Angka itu sendiri belum memberi tahu apakah kristal akan tampak.

Persoalan serupa muncul ketika kita menimbang endapan di laboratorium. Kita ingin sebagian besar analit masuk ke dalam padatan, sementara ion pengganggu tetap berada dalam larutan. Untuk memilih kondisi yang sesuai, kita perlu mengetahui bentuk kimia analit, jumlah yang masih larut, dan bagaimana keduanya berubah ketika kita menambahkan pereaksi.

Kita mulai dengan membedakan zat yang dimasukkan ke dalam air dari spesies yang akhirnya ada di dalamnya (subbab 4.1). Setelah memahami cara membaca tetapan kesetimbangan (4.2–4.3), kita akan menaksir berapa banyak zat yang larut dan kapan dua ion dapat dipisahkan melalui pengendapan (4.4–4.5). Selanjutnya kita mengatur ketersediaan ion melalui pH dan pembentukan kompleks (4.6–4.11). Di akhir bab, kita kembali ke contoh kalsium oksalat dengan memperhitungkan pengaruh lingkungan ionik (4.12–4.13).

::: {.kuis}
**Pertanyaan pembuka**

1. Berapa miligram AgCl yang dapat hilang jika endapannya dicuci dengan satu liter air?
2. Air murni pada 37 °C mempunyai pH sekitar 6,8. Jelaskan bagaimana air ini tetap dapat bersifat netral.
3. Perkirakan perubahan pH ketika larutan HCl terus diencerkan sampai konsentrasinya 10⁻⁸ M.
4. Mengapa volume amonia yang sama dapat melarutkan jauh lebih banyak AgCl daripada AgI?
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
5. meramalkan apakah endapan terbentuk dan menilai kesempurnaan pengendapan bertingkat;
6. menghitung pH larutan asam dan basa kuat, termasuk larutan yang sangat encer;
7. menghitung pH larutan asam lemah, basa lemah, dan garamnya, serta menguji setiap pendekatan yang dipakai;
8. menghitung fraksi spesies kompleks dari tetapan bertahap dan keseluruhan;
9. menggambar dan membaca diagram tangga untuk asam–basa dan kompleks;
10. menghitung kekuatan ion dan koefisien aktivitas, serta menjelaskan efek garam pada kesetimbangan.
:::

::: {.mat}
**Prasyarat**

Konsentrasi molar dan stoikiometri (Bab 1). Logaritma dan penyelesaian persamaan kuadrat. Dari kimia dasar: konsep kesetimbangan dinamis, asam dan basa menurut Brønsted–Lowry, dan energi bebas Gibbs. Tetapan kesetimbangan dalam bab ini diambil dari Lampiran B (*K*sp), Lampiran C (*K*a), dan Lampiran D (tetapan pembentukan kompleks), pada 25 °C kecuali jika dinyatakan lain.
:::

::: {.strategi}
**Jalur baca · 4.2, 4.5, 4.12**

Dua larutan jernih bisa menghasilkan endapan ketika dicampur. Untuk meramalkan apakah pengendapan menguntungkan secara termodinamika, kita perlu membandingkan keadaan larutan sesaat setelah pencampuran dengan keadaan setimbangnya. Hubungan antara energi bebas dan tetapan kesetimbangan di subbab 4.2 memberi dasar bagi perbandingan *Q* dan *K*sp di subbab 4.5. Subbab 4.12 menjelaskan mengapa penambahan garam lain dapat mengubah kelarutan meskipun nilai *K*sp termodinamik pada suhu yang sama tetap.

**Cek setelah contoh.** Hitung konsentrasi setiap ion dengan volume total setelah pencampuran, lalu tentukan *Q*. Jika *Q* melebihi *K*sp, larutan lewat jenuh dan pembentukan inti kristal mungkin memerlukan waktu.
:::

## 4.1 Larutan elektrolit dan zat terlarut dalam air

Dua gelas berisi air jernih. Ke dalam gelas pertama kita larutkan garam dapur dan ke dalam gelas kedua kita larutkan gula. Setelah diaduk, kedua zat seolah menghilang. Namun, bila kita mengukur daya hantar listriknya, larutan garam menghantarkan arus jauh lebih baik. Perbedaan itu memberi petunjuk tentang partikel yang bergerak di dalam air.

Ketika NaCl larut, molekul air mengelilingi Na⁺ dengan sisi oksigennya yang bermuatan parsial negatif. Di sekitar Cl⁻, sisi hidrogen yang bermuatan parsial positif lebih sering menghadap ion. Ion yang dikelilingi molekul air disebut **ion terhidrasi**. Interaksi ini menstabilkan ion dalam larutan. Air juga mempunyai permitivitas relatif yang tinggi, sekitar 78 pada 25 °C. Dalam model medium kontinu, gaya elektrostatik antarmuatan pada jarak yang sama menjadi sekitar 1/78 gaya di ruang hampa. Untuk menilai pelarutan kristal, kita perlu memperhitungkan pula energi untuk memisahkan ion dalam kisi dan perubahan entropi.

### Elektrolit kuat, elektrolit lemah, dan nonelektrolit

Zat terlarut yang menghasilkan ion dalam air disebut **elektrolit**, karena larutannya menghantarkan listrik. Ada dua golongan.

- **Elektrolit kuat** terurai hampir sempurna menjadi ion. Termasuk di sini sebagian besar garam (NaCl, KNO₃, CuSO₄), asam kuat (HCl, HNO₃, HClO₄, dan tahap pertama H₂SO₄), dan basa kuat (NaOH, KOH, Ba(OH)₂).
- **Elektrolit lemah** menghasilkan ion melalui reaksi yang berlangsung sebagian. Contohnya asam asetat, HF, dan amonia. Amonia menerima proton dari air sehingga terbentuk NH₄⁺ dan OH⁻. Fraksi yang berubah menjadi ion bergantung pada konsentrasi. Pada pengenceran yang cukup besar, fraksi itu dapat menjadi besar sekalipun zatnya tergolong elektrolit lemah.

**Nonelektrolit** seperti glukosa, etanol, dan urea larut sebagai molekul utuh dan tidak menghantarkan listrik.

Perhatikan bahwa "kuat" dan "lemah" berbicara tentang **tingkat penguraian**, bukan tentang **kelarutan**. AgCl sangat sedikit larut, tetapi bagian yang larut hampir semuanya berupa Ag⁺ dan Cl⁻; jadi AgCl adalah elektrolit kuat yang sukar larut. Asam asetat larut dalam air dengan perbandingan berapa pun, tetapi hanya sekitar 1 % molekulnya terurai dalam larutan 0,1 M; jadi ia elektrolit lemah yang sangat mudah larut.

### Konsentrasi analitis dan konsentrasi kesetimbangan

Ketika kita melarutkan 0,1000 mol asam asetat dalam air sampai 1,000 L, kita membuat larutan "0,1000 M asam asetat". Namun di dalam larutan itu, sebagian kecil asam asetat sudah terurai menjadi H⁺ dan CH₃COO⁻. Konsentrasi molekul CH₃COOH yang sebenarnya ada sedikit di bawah 0,1000 M. Kita perlu dua istilah.

- **Konsentrasi analitis** (atau **konsentrasi formal**, *F*) adalah jumlah mol zat yang dilarutkan per liter larutan, tanpa memedulikan bentuk apa yang ia ambil di dalam larutan. Ia ditulis $c_\text{HA}$, $c_\text{HOAc}$, atau *F*.
- **Konsentrasi kesetimbangan** adalah konsentrasi molar satu spesies tertentu yang sungguh-sungguh ada setelah kesetimbangan tercapai. Ia ditulis dengan kurung siku: [CH₃COOH], [CH₃COO⁻], [H⁺].

Setiap molekul asam asetat yang melepaskan satu proton menghasilkan satu ion asetat. Jika satu bentuk berkurang satu mol, bentuk lainnya bertambah satu mol. Selama hanya dua bentuk ini yang diperhitungkan, jumlah mol gugus asetat tetap. Dengan membagi jumlah tersebut dengan volume larutan, kita memperoleh **neraca massa** berikut.

$$c_\text{HOAc} = [\text{CH}_3\text{COOH}] + [\text{CH}_3\text{COO}^-] \qquad \text{(4.1)}$$

Untuk elektrolit kuat, konsentrasi kesetimbangan ion dapat dibaca langsung dari stoikiometri.

::: {.contoh}
**Contoh 4.1 · Konsentrasi ion dari garam yang larut**

Hitung konsentrasi kesetimbangan ion dalam larutan 0,020 M Al₂(SO₄)₃, dengan menganggap garam terurai sempurna dan ion tidak bereaksi lebih lanjut.

**Perkiraan.** Perhatikan angka kecil di luar tanda kurung pada Al₂(SO₄)₃. Setiap dua ion aluminium disertai tiga ion sulfat. Kita mengharapkan konsentrasi sulfat satu setengah kali konsentrasi aluminium. Hasil akhirnya juga harus memenuhi keseimbangan muatan.

**Penyelesaian.** Ambil satu liter larutan sebagai dasar perhitungan. Di dalamnya terdapat 0,020 mol satuan rumus Al₂(SO₄)₃. Ketika garam terdisosiasi, setiap mol garam menyumbang dua mol Al³⁺ dan tiga mol SO₄²⁻. Karena jumlah ini terdapat dalam satu liter, kita langsung memperoleh konsentrasi dalam mol/L.

$$[\text{Al}^{3+}] = 2 \times 0{,}020 = 0{,}040\ \text{M} \qquad [\text{SO}_4^{2-}] = 3 \times 0{,}020 = 0{,}060\ \text{M}$$

**Memahami hasil.** Larutan ini mengandung lebih banyak ion sulfat daripada ion aluminium. Bagaimana muatannya dapat seimbang? Setiap Al³⁺ membawa tiga muatan positif, sedangkan setiap SO₄²⁻ membawa dua muatan negatif. Dalam satu liter, jumlah muatan positif elementer ialah 3 × 0,040 = 0,120 mol dan jumlah muatan negatif elementer ialah 2 × 0,060 = 0,120 mol. Jadi, kelebihan jumlah ion sulfat tepat diimbangi oleh muatan yang lebih besar pada tiap ion aluminium.

Angka 0,040 M juga menyatakan konsentrasi total aluminium. Dalam larutan nyata, sebagian ion aluminium terhidrasi melepaskan proton dari molekul air yang terikat dan membentuk Al(OH)²⁺. Akibatnya, larutan bersifat asam dan konsentrasi Al³⁺ bebas lebih rendah daripada kadar aluminium total. Kita akan menghitung pengaruh reaksi semacam ini di subbab 4.9.
:::

### Air sebagai pelarut yang ikut bereaksi

Air dapat menyumbangkan proton kepada amonia dan menerima proton dari asam asetat. Dalam kedua peristiwa itu, air ikut bereaksi. Kita akan memakai kemampuan air ini untuk menjelaskan pH larutan garam.

::: {.awas}
**Awas: "tidak larut" tidak pernah berarti nol**

Tabel kelarutan di buku kimia dasar menggolongkan zat menjadi "larut" dan "tidak larut". Bagi analis, penggolongan itu terlalu kasar. AgCl yang "tidak larut" masih melepas sekitar 1,9 mg per liter air murni. Dalam gravimetri yang menimbang endapan beberapa ratus miligram, 2 mg yang hilang bisa berarti galat 1 %. Yang kita perlukan selalu angkanya, yaitu tetapan kesetimbangan, bukan labelnya.
:::

::: {.kuis}
**Kuis cepat 4.1**

(a) Golongkan sebagai elektrolit kuat, lemah, atau nonelektrolit: KCl, HCOOH, sukrosa, HNO₃, NH₃, BaSO₄. (b) Tuliskan neraca massa untuk larutan amonia dengan konsentrasi analitis 0,050 M.
:::

## 4.2 Tetapan kesetimbangan dan hubungannya dengan ΔG°

Bayangkan kita membiarkan AgCl dalam air hingga larutan jenuh dan masih ada sedikit padatan di dasar gelas. Jika kita mengukur konsentrasi Ag⁺ dan Cl⁻ beberapa kali, hasilnya tetap. Apakah ini berarti kristal AgCl sudah berhenti melarut?

Di permukaan kristal, ion terus lepas ke dalam air. Dalam selang waktu yang sama, rata-rata ada sama banyak ion dari larutan yang kembali bergabung dengan kristal. Karena kedua proses berlangsung sama cepat, konsentrasi ion dalam larutan tetap. Keadaan inilah yang disebut **kesetimbangan dinamis**.

Jika percobaan diulang dengan massa padatan awal yang berbeda, kita dapat memperoleh konsentrasi ion yang sama. Keteraturan semacam inilah yang mendorong kimiawan mencari hubungan kuantitatif antara komposisi dan kesetimbangan.

::: {.ilmuwan}
**Jejak ilmuwan · Guldberg dan Waage: "massa aktif"**

Cato Maximilian Guldberg, seorang matematikawan, dan Peter Waage, seorang kimiawan, adalah ipar dan rekan di Christiania (kini Oslo). Pada Maret 1864 mereka menyampaikan kepada akademi ilmu pengetahuan Norwegia hasil percobaan yang mengukur sejauh mana berbagai reaksi berlangsung bila jumlah zat pereaksi diubah-ubah. Mereka mengusulkan bahwa "gaya" yang mendorong reaksi sebanding dengan **massa aktif** (yang kini kita sebut konsentrasi, atau lebih tepat aktivitas) zat-zat yang bereaksi, dan bahwa kesetimbangan tercapai ketika gaya reaksi maju sama dengan gaya reaksi balik.

Tulisan pertama mereka dalam bahasa Norwegia hampir tidak dibaca di luar negeri. Pada 1867 mereka menerbitkan versi Prancis, *Études sur les affinités chimiques*, dan pada 1879 versi yang lebih matang dalam jurnal Jerman. Sementara itu ilmuwan lain menemukan hukum yang sama secara terpisah. Kini hukum itu dikenal sebagai **hukum aksi massa**.

Yang menarik adalah cara kerja mereka. Guldberg membawa ketelitian matematika, Waage membawa ratusan pengukuran. Mereka tidak puas dengan pengamatan bahwa "reaksi kadang berhenti"; mereka mengubah jumlah pereaksi secara sistematis, mengukur hasilnya, lalu mencari satu rumus yang menjelaskan semuanya.

*Pelajaran untuk kita:* hukum yang kuat lahir dari pertanyaan kuantitatif ("seberapa banyak, bila diubah berapa?"), bukan dari pertanyaan ya–tidak ("apakah bereaksi?"). Analis bekerja dengan semangat yang sama setiap kali ia bertanya *seberapa sempurna* suatu pengendapan atau titrasi.
:::

### Ungkapan tetapan kesetimbangan

Untuk reaksi umum

$$a\text{A} + b\text{B} \rightleftharpoons c\text{C} + d\text{D}$$

koefisien di depan setiap zat menjadi pangkat dalam ungkapan kesetimbangan. Tuliskan aktivitas produk di pembilang dan aktivitas pereaksi di penyebut. Pada kesetimbangan, hasil bagi itu sama dengan *K*.

$$K=\frac{a_\mathrm{C}^{c}\,a_\mathrm{D}^{d}}{a_\mathrm{A}^{a}\,a_\mathrm{B}^{b}}\qquad\text{(4.2)}$$

Aktivitas $a_i$ menyatakan keadaan suatu spesies dibandingkan dengan keadaan standarnya. Nilainya tak berdimensi, sehingga *K* termodinamik juga tak berdimensi. Untuk perhitungan awal kita memakai pendekatan berikut. Di subbab 4.12 kita akan melihat kapan pendekatan ini perlu diperbaiki.

- Untuk zat terlarut dalam larutan cukup encer, gunakan $a_i\approx[i]/c^\circ$ dengan $c^\circ=1$ mol/L. Karena nilai pembaginya satu, kita dapat memakai angka konsentrasi molar dalam perhitungan.
- Untuk gas yang mendekati ideal, gunakan tekanan parsial dibagi tekanan standar 1 bar.
- Aktivitas padatan murni dan cairan murni dalam keadaan standarnya bernilai satu. Untuk air sebagai pelarut dalam larutan encer, aktivitasnya mendekati satu.

Misalnya, dua gelas berisi larutan jenuh AgCl pada suhu dan komposisi pelarut yang sama. Gelas kedua menyimpan lebih banyak padatan di dasar. Selama fase padat murni yang sama masih ada, menambah massanya tidak mengubah aktivitas fase itu. Menghaluskan kristal dapat mempercepat tercapainya kesetimbangan karena luas permukaan bertambah. Itulah sebabnya kita perlu membedakan waktu yang dibutuhkan untuk mencapai kejenuhan dari kadar ketika larutan sudah jenuh.

Nilai *K* yang besar menunjukkan bahwa pada kesetimbangan hasil bagi aktivitas produk terhadap pereaksi, dengan pangkat sesuai reaksi, bernilai besar. Untuk mengetahui berapa persen pereaksi yang berubah, kita masih memerlukan komposisi awal dan stoikiometri. Untuk mengetahui berapa lama perubahan berlangsung, kita memerlukan informasi tentang laju reaksi.

### Energi bebas dan arah reaksi

Sekarang bayangkan konsentrasi Ag⁺ tiba-tiba dinaikkan. Kita ingin mengetahui apakah perubahan berikutnya lebih menguntungkan pelarutan atau pengendapan. Pada suhu dan tekanan tetap, perubahan spontan berlangsung ke arah yang menurunkan energi Gibbs sistem. Untuk reaksi sebagaimana ditulis, energi Gibbs reaksi ΔG bergantung pada komposisi saat itu.

$$\Delta G = \Delta G^\circ + RT\ln Q \qquad \text{(4.3)}$$

Hitung **kuosien reaksi** *Q* dengan bentuk yang sama seperti persamaan (4.2), tetapi gunakan aktivitas pada saat yang sedang kita tinjau. ΔG° menyatakan energi Gibbs reaksi standar. Jika *R* = 8,314 J mol⁻¹ K⁻¹ dan suhu *T* dalam kelvin, maka *RT* bersatuan J/mol. Logaritma natural ln *Q* tak berdimensi. Kita dapat menentukan arah perubahan dengan membandingkan *Q* terhadap *K*.

- *Q* < *K*: ΔG < 0, reaksi berjalan ke kanan (membentuk hasil);
- *Q* > *K*: ΔG > 0, reaksi berjalan ke kiri;
- *Q* = *K*: ΔG = 0, kesetimbangan.

Pada kesetimbangan, ΔG = 0 dan *Q* = *K*. Pindahkan suku *RT* ln *K* ke ruas kiri, lalu gunakan fungsi eksponensial untuk memperoleh *K* dari ΔG°.

$$\Delta G^\circ = -RT\ln K \qquad\text{atau}\qquad K = e^{-\Delta G^\circ/RT} \qquad \text{(4.4)}$$

Persamaan (4.4) adalah jembatan antara tabel termodinamika dan dunia larutan. Setiap perubahan ΔG° sebesar 5,7 kJ/mol pada 25 °C mengubah *K* dengan faktor 10.

::: {.contoh}
**Contoh 4.2 · Hasil kali kelarutan AgCl dari tabel termodinamika**

Energi bebas pembentukan standar pada 25 °C: Ag⁺(aq) +77,11 kJ/mol; Cl⁻(aq) −131,23 kJ/mol; AgCl(s) −109,79 kJ/mol. Hitung *K* untuk AgCl(s) ⇌ Ag⁺(aq) + Cl⁻(aq).

**Perkiraan.** Pada 25 °C, *RT* ln 10 sekitar 5,7 kJ/mol. Jadi setiap kenaikan ΔG° sebesar 5,7 kJ/mol menurunkan *K* dengan faktor sepuluh. Dari angka pembentukan di atas, energi kedua ion berjumlah sekitar −54 kJ/mol, sedangkan padatannya sekitar −110 kJ/mol. Selisihnya mendekati +56 kJ/mol. Kita mengharapkan *K* sekitar 10⁻¹⁰.

**Penyelesaian.** Untuk satu mol AgCl yang larut, kita memperoleh satu mol Ag⁺ dan satu mol Cl⁻. Jumlahkan energi bebas pembentukan standar kedua produk, kemudian kurangi energi bebas pembentukan standar padatan. Nilai untuk padatan bertanda negatif, sehingga pengurangannya menambah 109,79 kJ/mol.

$$\Delta G^\circ = (77{,}11 - 131{,}23) - (-109{,}79) = +55{,}67\ \text{kJ/mol}$$
Agar satuannya sesuai dengan *R*, ubah 55,67 kJ/mol menjadi 55 670 J/mol. Suhu pada persamaan (4.4) adalah 25 + 273,15 = 298,15 K.


$$K = \exp\left(-\frac{55\,670}{8{,}314 \times 298{,}15}\right) = 1{,}77 \times 10^{-10}$$

**Memahami hasil.** Hasil ini dekat dengan nilai tabel $1{,}8\times10^{-10}$. Tanda positif ΔG° menghasilkan pangkat negatif pada fungsi eksponensial, sesuai dengan kelarutan AgCl yang kecil. Karena hubungannya eksponensial, perubahan 1 kJ/mol pada ΔG° pada suhu ini mengubah *K* dengan faktor sekitar 1,50 atau kebalikannya, bergantung pada arah perubahan.
:::

Kita dapat menguji arah perubahan dengan memakai $\Delta G=RT\ln(Q/K)$. Bila [Ag⁺] dan [Cl⁻] masing-masing 10⁻⁶ M, *Q* = 10⁻¹². Nilai ini di bawah *K* dan ΔG pelarutan sekitar −12,8 kJ/mol. AgCl yang dimasukkan cenderung larut. Bila kedua konsentrasi 10⁻⁴ M, *Q* menjadi 10⁻⁸ dan ΔG pelarutan sekitar +10,0 kJ/mol. Kini pengendapan lebih menguntungkan. Kapan kristal pertama tampak masih bergantung pada proses pembentukan inti kristal.

![Gambar 4.1 Perubahan energi bebas pelarutan AgCl, ΔG = ΔG° + *RT* ln *Q*, terhadap log *Q*. Garis memotong nol tepat pada log *K*sp = −9,75. Di kiri titik itu (larutan belum jenuh) AgCl melarut; di kanan (lewat jenuh) AgCl mengendap.](fig/energi-bebas.png)

### Pengaruh suhu

Untuk memperkirakan perubahan *K* dari suhu $T_1$ ke $T_2$, kita memerlukan entalpi reaksi standar ΔH°. Jika ΔH° dapat dianggap tetap sepanjang selang suhu itu, gunakan bentuk terintegrasi persamaan **van ’t Hoff**. Nyatakan suhu dalam kelvin dan gunakan satuan energi yang sama untuk ΔH° dan *R*.

$$\ln\frac{K_2}{K_1} = -\frac{\Delta H^\circ}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right) \qquad \text{(4.5)}$$

Bila reaksi endoterm (ΔH° > 0), *K* naik dengan suhu. Pelarutan AgCl endoterm dengan ΔH° = +65,4 kJ/mol. Dengan persamaan (4.5), *K*sp pada 50 °C sekitar $1{,}4 \times 10^{-9}$, dan pada 100 °C sekitar $3{,}6 \times 10^{-8}$, sehingga kelarutan pada 100 °C sekitar 14 kali kelarutan pada 25 °C. Inilah sebabnya endapan AgCl dalam gravimetri dicuci dengan larutan **dingin**, dan sebaliknya, sebagian endapan sengaja dibuat atau dimatangkan dalam larutan panas agar kristalnya tumbuh besar (Bab 7). Air juga mengikuti aturan yang sama: *K*w naik dengan suhu, sehingga pH air netral bergeser (subbab 4.6).

::: {.otak}
**Otak-atik: berapa harga sepuluh kali lipat?**

Dari $\Delta G^\circ = -RT\ln K$, menaikkan *K* sepuluh kali sama dengan menurunkan ΔG° sebesar $RT\ln 10 = 8{,}314 \times 298{,}15 \times 2{,}303 = 5{,}71$ kJ/mol pada 25 °C. Angka ini kecil. Satu ikatan hidrogen bernilai sekitar 20 kJ/mol, kira-kira 3,5 kali "harga" tersebut, sehingga satu ikatan hidrogen tambahan antara ligan dan ion logam, atau antara obat dan protein, dapat menaikkan tetapan ikatan sekitar 3000 kali. Sebaliknya, untuk mengubah *K* dari 10⁻¹⁰ (endapan sukar larut) menjadi 10¹⁰ (reaksi praktis sempurna) cukup diperlukan beda ΔG° sekitar 114 kJ/mol, kurang dari energi satu ikatan kovalen. Seluruh rentang kimia analitik, dari "tidak terjadi apa-apa" sampai "habis bereaksi", termuat dalam selisih energi sebesar itu.
:::

::: {.kuis}
**Kuis cepat 4.2**

(a) Tuliskan ungkapan *K* untuk CaCO₃(s) + 2H⁺ ⇌ Ca²⁺ + CO₂(g) + H₂O. (b) Suatu reaksi mempunyai ΔG° = −11,4 kJ/mol pada 25 °C. Berapa *K*-nya?
:::

## 4.3 Memanipulasi tetapan kesetimbangan; asas Le Châtelier

Misalkan kita ingin mengetahui seberapa mudah AgCl larut dalam amonia. Dalam tabel kita menemukan *K*sp untuk pelarutan AgCl dalam air dan tetapan pembentukan kompleks perak dengan amonia. Kedua reaksi itu melibatkan Ag⁺, sehingga kita dapat menggabungkannya untuk memperoleh reaksi yang kita perlukan.

Cara menggabungkan tetapan bergantung pada apa yang kita lakukan terhadap persamaan reaksinya. Tiga aturan berikut juga berlaku bila salah satu reaksi yang terlibat ialah penguraian asam dengan tetapan *K*a.

1. **Membalik reaksi** membalik *K*: bila A ⇌ B mempunyai *K*, maka B ⇌ A mempunyai 1/*K*.
2. **Mengalikan reaksi dengan *n*** memangkatkan *K* dengan *n*: 2A ⇌ 2B mempunyai *K*². (Mengalikan dengan ½ memberi $\sqrt{K}$.)
3. **Menjumlahkan reaksi** mengalikan tetapannya: bila reaksi 1 mempunyai *K*₁ dan reaksi 2 mempunyai *K*₂, reaksi jumlahnya mempunyai *K*₁*K*₂.

Aturan 3 adalah akibat langsung dari persamaan (4.4): ΔG° bersifat aditif, dan eksponen dari jumlah adalah hasil kali eksponen. Dalam bentuk logaritma, aturan-aturan ini menjadi penjumlahan dan pengurangan log *K*, yang lebih mudah dikerjakan di kepala.

::: {.contoh}
**Contoh 4.3 · Melarutkan AgCl dengan amonia**

Hitung *K* untuk AgCl(s) + 2NH₃ ⇌ Ag(NH₃)₂⁺ + Cl⁻. Data: *K*sp AgCl = $1{,}8 \times 10^{-10}$; Ag⁺ + 2NH₃ ⇌ Ag(NH₃)₂⁺, $\beta_2 = 10^{7{,}22}$.

**Perkiraan.** Pada skala logaritma, pelarutan menyumbang sekitar −10 dan pembentukan kompleks sekitar +7. Hasil kali keduanya berada di sekitar 10⁻³.

**Penyelesaian.** Tulis dahulu dua reaksi yang memiliki Ag⁺ di sisi berlawanan. Satu mol Ag⁺ dilepaskan oleh AgCl dan satu mol Ag⁺ dipakai untuk membentuk kompleks. Ketika kedua reaksi dijumlahkan, Ag⁺ saling menghapus. Pada ungkapan tetapan, faktor aktivitas Ag⁺ juga saling menghapus ketika kedua tetapan dikalikan.

$$\begin{aligned}
\text{AgCl(s)} &\rightleftharpoons \text{Ag}^+ + \text{Cl}^- & K_\text{sp} &= 1{,}8 \times 10^{-10}\\
\text{Ag}^+ + 2\text{NH}_3 &\rightleftharpoons \text{Ag(NH}_3)_2^+ & \beta_2 &= 1{,}66 \times 10^{7}\\
\hline
\text{AgCl(s)} + 2\text{NH}_3 &\rightleftharpoons \text{Ag(NH}_3)_2^+ + \text{Cl}^- & K &= K_\text{sp}\beta_2 = 3{,}0 \times 10^{-3}
\end{aligned}$$

**Memahami hasil.** *K* masih lebih kecil dari 1, tetapi jauh lebih besar daripada *K*sp. Ketika Ag⁺ berikatan dengan amonia, konsentrasi Ag⁺ bebas berkurang. Akibatnya, hasil kali aktivitas Ag⁺ dan Cl⁻ dalam larutan yang semula jenuh turun ke bawah *K*sp. Selama masih ada padatan, AgCl dapat larut lagi hingga larutan kembali jenuh. Di subbab 4.10 kita akan menghitung bahwa dalam amonia 1 M, kelarutan AgCl naik hampir 4000 kali. Reaksi ini adalah dasar pemisahan Ag⁺ dari Hg₂²⁺ dan Pb²⁺ dalam analisis kualitatif golongan I (Bab 6).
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

Bila suatu sistem dalam kesetimbangan diganggu, sistem bergeser ke arah yang mengurangi gangguan itu. Pernyataan kualitatif yang dirumuskan Henri Le Châtelier pada 1884 ini adalah akibat langsung dari perbandingan *Q* dengan *K*. Menambah Cl⁻ ke larutan jenuh AgCl membuat *Q* > *K*sp, sehingga AgCl mengendap sampai *Q* kembali sama dengan *K*sp. Menambah amonia menurunkan [Ag⁺], *Q* < *K*sp, dan AgCl melarut.

Bagi analis, asas ini adalah alat merancang:

- Untuk mengendapkan suatu ion **sesempurna mungkin**, tambahkan pereaksi pengendap secara berlebih (ion senama, subbab 4.4).
- Untuk **melarutkan** endapan, buang salah satu ionnya: dengan asam (bila anionnya basa, seperti CO₃²⁻, OH⁻, S²⁻, C₂O₄²⁻), dengan pengompleks (NH₃ untuk AgCl), atau dengan oksidator (HNO₃ melarutkan CuS dengan mengoksidasi S²⁻).
- Untuk **menggeser** reaksi titrasi agar lebih sempurna, ubah pH atau tambahkan zat yang mengikat hasil reaksi.

Untuk reaksi dan keadaan standar yang sama, perubahan konsentrasi pada suhu tetap dapat mengubah *Q*. Sistem kemudian menyesuaikan komposisi sampai *Q* kembali sama dengan *K* jika semua fase yang diperlukan masih ada. Katalis mempercepat tercapainya kesetimbangan. Perubahan suhu dapat mengubah nilai *K* itu sendiri.

::: {.kuis}
**Kuis cepat 4.3**

Diketahui *K*sp CaF₂ = $3{,}9 \times 10^{-11}$ dan *K*a HF = $6{,}8 \times 10^{-4}$. Hitung *K* untuk CaF₂(s) + 2H⁺ ⇌ Ca²⁺ + 2HF. Apa artinya bagi pelarutan CaF₂ dalam asam?
:::
