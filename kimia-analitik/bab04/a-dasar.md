# Bab 4 Kesetimbangan Kimia untuk Analisis

Urine orang sehat mengandung sekitar 3 mM kalsium dan 0,25 mM oksalat. Hasil kali kedua konsentrasi itu, $7{,}5 \times 10^{-7}$, sekitar 440 kali lebih besar daripada hasil kali kelarutan kalsium oksalat ($1{,}7 \times 10^{-9}$). Menurut hitungan sederhana, kalsium oksalat seharusnya mengendap di setiap kandung kemih di dunia, dan semua orang seharusnya mempunyai batu ginjal. Kenyataannya tidak begitu. Mengapa?

Jawabannya membuka hampir semua isi bab ini. Pertama, ion dalam urine tidak bergerak bebas seperti dalam larutan encer: urine kaya garam, dan ion-ion itu "terselubung" oleh ion lain yang muatannya berlawanan, sehingga keaktifannya jauh lebih kecil daripada konsentrasinya. Kedua, sebagian kalsium terikat oleh sitrat dan magnesium terikat oleh oksalat, membentuk kompleks yang larut. Ketiga, kesetimbangan memberi tahu ke arah mana reaksi berjalan, tetapi tidak memberi tahu seberapa cepat; larutan lewat jenuh dapat bertahan lama tanpa membentuk kristal. Setelah aktivitas dan kompleks diperhitungkan, urine biasanya "hanya" lewat jenuh beberapa puluh kali, dan inhibitor alami menahan kristal agar tidak tumbuh. Orang yang membentuk batu biasanya kekurangan sitrat, kelebihan oksalat, atau minum terlalu sedikit.

Bagi seorang analis, cerita ini bukan sekadar kedokteran. Setiap endapan gravimetri, setiap titik akhir titrasi, setiap pemisahan kation dalam analisis kualitatif, dan setiap pembacaan pH bergantung pada kesetimbangan yang sama: kelarutan, asam–basa, pembentukan kompleks, dan pengaruh ion-ion lain di sekitarnya. Analis yang hanya menghafal prosedur akan bingung ketika sampelnya berbeda sedikit dari buku. Analis yang memahami kesetimbangannya dapat **meramalkan** apa yang akan terjadi, menghitung seberapa sempurna suatu reaksi, dan merancang prosedur baru.

Bab ini membangun alat itu dari dasarnya. Mula-mula zat terlarut dalam air dan cara menyatakan konsentrasinya (subbab 4.1), arti tetapan kesetimbangan dan hubungannya dengan energi bebas (subbab 4.2), dan cara menggabungkan tetapan (subbab 4.3). Lalu empat jenis kesetimbangan yang paling penting bagi analisis: kelarutan (subbab 4.4–4.5), asam–basa (subbab 4.6–4.9), dan kompleks (subbab 4.10), ditambah diagram tangga untuk membaca spesies dominan sekilas (subbab 4.11). Bab ditutup dengan aktivitas: mengapa konsentrasi bukan ukuran yang tepat bagi "keefektifan" ion, dan bagaimana menghitung koreksinya (subbab 4.12–4.13). Kesetimbangan yang terjadi bersamaan dan larutan penyangga dibahas di Bab 5.

::: {.kuis}
**Pertanyaan pembuka**

1. Perak klorida "tidak larut" dalam air. Berapa miligram AgCl yang sebenarnya larut dalam satu liter air? Apakah cukup untuk mengganggu analisis gravimetri?
2. Air murni pada 37 °C mempunyai pH sekitar 6,8. Apakah air itu asam?
3. Larutan HCl 10⁻⁸ M: berapa pH-nya? Apakah 8?
4. Mengapa AgCl larut dalam amonia, tetapi AgI tidak?
5. Mengapa BaSO₄ lebih larut dalam larutan KNO₃ daripada dalam air murni, padahal KNO₃ tidak bereaksi dengan BaSO₄?
6. Tetapan kesetimbangan dapat dihitung dari tabel data termodinamika, tanpa satu percobaan pun. Bagaimana mungkin?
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

Konsentrasi molar dan stoikiometri (Bab 1). Logaritma dan penyelesaian persamaan kuadrat. Dari kimia dasar: konsep kesetimbangan dinamis, asam dan basa menurut Brønsted–Lowry, dan energi bebas Gibbs. Tetapan kesetimbangan dalam bab ini diambil dari Lampiran B (*K*sp), Lampiran C (*K*a), dan Lampiran D (tetapan pembentukan kompleks), semuanya pada 25 °C.
:::

::: {.strategi}
**Jalur baca · 4.2, 4.5, 4.12**

Hampir semua metode di buku ini bergantung pada kesetimbangan dalam larutan: endapan yang terbentuk, asam yang terurai, atau kompleks yang stabil. Subbab 4.2 menghubungkan tetapan kesetimbangan dengan energi bebas, subbab 4.5 memakai perbandingan *Q* dan *K*sp untuk meramalkan kapan endapan muncul, dan subbab 4.12 menjelaskan mengapa ion lain dalam larutan menggeser semua tetapan itu. Mulailah setiap soal dengan ion yang benar-benar ada sesudah pencampuran, lalu bedakan keadaan sesaat dari keadaan setimbang.

**Cek setelah contoh.** Untuk larutan yang semula jernih, bandingkan hasil kali ion dengan *K*sp; nilai yang melewatinya berarti endapan seharusnya terbentuk, walaupun kapan kristal benar-benar muncul masih bergantung pada laju pembentukan inti.
:::

## 4.1 Larutan elektrolit dan zat terlarut dalam air

Hampir semua analisis klasik berlangsung dalam air. Air adalah pelarut yang luar biasa bagi zat ionik karena dua sifatnya. Molekul air **polar**: oksigen membawa muatan parsial negatif dan hidrogen muatan parsial positif, sehingga molekul air mengerumuni kation dengan sisi oksigennya dan mengerumuni anion dengan sisi hidrogennya. Ion yang terselubung molekul air ini disebut **ion terhidrasi**. Selain itu, air mempunyai **tetapan dielektrik** yang besar (sekitar 78 pada 25 °C), yang berarti gaya tarik antara dua ion berlawanan muatan di dalam air hanya sekitar 1/78 dari gaya tariknya di ruang hampa. Karena itu kristal ionik dapat "terurai" menjadi ion yang bergerak bebas.

### Elektrolit kuat, elektrolit lemah, dan nonelektrolit

Zat terlarut yang menghasilkan ion dalam air disebut **elektrolit**, karena larutannya menghantarkan listrik. Ada dua golongan.

- **Elektrolit kuat** terurai hampir sempurna menjadi ion. Termasuk di sini sebagian besar garam (NaCl, KNO₃, CuSO₄), asam kuat (HCl, HNO₃, HClO₄, dan tahap pertama H₂SO₄), dan basa kuat (NaOH, KOH, Ba(OH)₂).
- **Elektrolit lemah** hanya terurai sebagian; sebagian besar zat tetap dalam bentuk molekul. Termasuk asam dan basa lemah (CH₃COOH, NH₃, HF, H₂CO₃) dan beberapa garam yang membentuk pasangan atau kompleks kuat, misalnya HgCl₂ dan CdCl₂.

**Nonelektrolit** seperti glukosa, etanol, dan urea larut sebagai molekul utuh dan tidak menghantarkan listrik.

Perhatikan bahwa "kuat" dan "lemah" berbicara tentang **tingkat penguraian**, bukan tentang **kelarutan**. AgCl sangat sedikit larut, tetapi bagian yang larut hampir semuanya berupa Ag⁺ dan Cl⁻; jadi AgCl adalah elektrolit kuat yang sukar larut. Asam asetat larut dalam air dengan perbandingan berapa pun, tetapi hanya sekitar 1 % molekulnya terurai dalam larutan 0,1 M; jadi ia elektrolit lemah yang sangat mudah larut.

### Konsentrasi analitis dan konsentrasi kesetimbangan

Ketika kita melarutkan 0,1000 mol asam asetat dalam air sampai 1,000 L, kita membuat larutan "0,1000 M asam asetat". Namun di dalam larutan itu, sebagian kecil asam asetat sudah terurai menjadi H⁺ dan CH₃COO⁻. Konsentrasi molekul CH₃COOH yang sebenarnya ada sedikit di bawah 0,1000 M. Kita perlu dua istilah.

- **Konsentrasi analitis** (atau **konsentrasi formal**, *F*) adalah jumlah mol zat yang dilarutkan per liter larutan, tanpa memedulikan bentuk apa yang ia ambil di dalam larutan. Ia ditulis $c_\text{HA}$, $c_\text{HOAc}$, atau *F*.
- **Konsentrasi kesetimbangan** adalah konsentrasi molar satu spesies tertentu yang sungguh-sungguh ada setelah kesetimbangan tercapai. Ia ditulis dengan kurung siku: [CH₃COOH], [CH₃COO⁻], [H⁺].

Kedua konsentrasi dihubungkan oleh **neraca massa**: atom asetat tidak dapat hilang, hanya berganti bentuk, sehingga

$$c_\text{HOAc} = [\text{CH}_3\text{COOH}] + [\text{CH}_3\text{COO}^-] \qquad \text{(4.1)}$$

Untuk elektrolit kuat, konsentrasi kesetimbangan ion dapat dibaca langsung dari stoikiometri.

::: {.contoh}
**Contoh 4.1 · Konsentrasi ion dari garam yang larut**

Hitung konsentrasi kesetimbangan ion dalam larutan 0,020 M Al₂(SO₄)₃, dengan menganggap garam terurai sempurna dan ion tidak bereaksi lebih lanjut.

**Perkiraan.** Setiap satuan garam menghasilkan dua kation dan tiga anion. Jumlah partikel bermuatan negatif lebih banyak, tetapi besar muatan total kedua kelompok harus sama.

**Penyelesaian.** Setiap satuan rumus Al₂(SO₄)₃ menghasilkan 2 Al³⁺ dan 3 SO₄²⁻:

$$[\text{Al}^{3+}] = 2 \times 0{,}020 = 0{,}040\ \text{M} \qquad [\text{SO}_4^{2-}] = 3 \times 0{,}020 = 0{,}060\ \text{M}$$

**Memahami hasil.** Konsentrasi analitis garamnya 0,020 M, tetapi tidak ada satu pun "molekul Al₂(SO₄)₃" di dalam larutan. Anggapan "ion tidak bereaksi lebih lanjut" sebenarnya tidak benar untuk Al³⁺: ion ini cukup asam sehingga sebagian bereaksi dengan air membentuk Al(OH)²⁺ dan H⁺ (subbab 4.9). Larutan aluminium sulfat terasa asam karena itu. Konsentrasi yang dihitung dari stoikiometri adalah **titik awal**, dan kesetimbangan lain dapat menggesernya.
:::

### Air sebagai pelarut yang ikut bereaksi

Air tidak hanya menjadi panggung; ia ikut bermain. Ia dapat memberi proton (sebagai asam) dan menerima proton (sebagai basa), membentuk ikatan dengan ion logam (ion logam terhidrasi seperti Fe(H₂O)₆³⁺), dan memisahkan pasangan ion. Ion hidrogen dalam air tidak pernah berupa proton telanjang; ia terikat pada molekul air sebagai H₃O⁺ dan lebih jauh lagi sebagai gugus seperti H₅O₂⁺ dan H₉O₄⁺. Dalam buku ini ion itu ditulis singkat H⁺ atau H₃O⁺, keduanya berarti hal yang sama.

::: {.awas}
**Awas: "tidak larut" tidak pernah berarti nol**

Tabel kelarutan di buku kimia dasar menggolongkan zat menjadi "larut" dan "tidak larut". Bagi analis, penggolongan itu terlalu kasar. AgCl yang "tidak larut" masih melepas sekitar 1,9 mg per liter air murni. Dalam gravimetri yang menimbang endapan beberapa ratus miligram, 2 mg yang hilang bisa berarti galat 1 %. Yang kita perlukan selalu angkanya, yaitu tetapan kesetimbangan, bukan labelnya.
:::

::: {.kuis}
**Kuis cepat 4.1**

(a) Golongkan sebagai elektrolit kuat, lemah, atau nonelektrolit: KCl, HCOOH, sukrosa, HNO₃, NH₃, BaSO₄. (b) Tuliskan neraca massa untuk larutan amonia dengan konsentrasi analitis 0,050 M.
:::

## 4.2 Tetapan kesetimbangan dan hubungannya dengan ΔG°

Pada pertengahan abad ke-19, para kimiawan tahu bahwa beberapa reaksi berjalan "sampai habis" dan yang lain berhenti di tengah jalan, tetapi mereka belum mempunyai hukum yang menjelaskan di mana reaksi berhenti. Hukum itu ditemukan oleh dua ilmuwan Norwegia.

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

hukum aksi massa menyatakan bahwa pada kesetimbangan

$$K = \frac{[\text{C}]^c[\text{D}]^d}{[\text{A}]^a[\text{B}]^b} \qquad \text{(4.2)}$$

Secara tepat, setiap suku dalam persamaan (4.2) adalah **aktivitas**, yaitu konsentrasi relatif terhadap keadaan standar yang dikoreksi oleh "keefektifan" zat itu. Untuk sementara kita memakai aturan sederhana berikut, dan baru di subbab 4.12 kembali ke aktivitas:

- zat terlarut: konsentrasi molar (M), dibagi konsentrasi standar 1 M sehingga menjadi bilangan tanpa satuan;
- gas: tekanan parsial dalam bar, dibagi 1 bar;
- padatan murni, cairan murni, dan pelarut (air dalam larutan encer): aktivitasnya 1, sehingga tidak ditulis.

Aturan terakhir sering menimbulkan pertanyaan. Mengapa banyaknya endapan AgCl tidak memengaruhi kesetimbangan kelarutannya? Karena yang berinteraksi dengan larutan hanyalah permukaan kristal, dan "kerapatan" Ag⁺ dan Cl⁻ di permukaan kristal murni sama, berapa pun besarnya kristal. Satu butir atau satu kilogram AgCl menghasilkan [Ag⁺] yang sama dalam larutan jenuh, asalkan padatannya ada. Yang penting adalah **keberadaan** padatan, bukan jumlahnya.

*K* yang besar (misalnya 10¹⁰) berarti pada kesetimbangan hasil reaksi jauh lebih banyak daripada pereaksi: reaksi "berjalan sempurna". *K* yang kecil (10⁻¹⁰) berarti reaksi hampir tidak berjalan. Namun *K* tidak berbicara tentang **laju**. Reaksi dengan *K* sangat besar dapat berjalan sangat lambat, seperti urine yang lewat jenuh kalsium oksalat dalam cerita pembuka.

### Energi bebas dan arah reaksi

Mengapa reaksi berhenti di titik tertentu? Termodinamika menjawab: reaksi berjalan ke arah yang menurunkan energi bebas Gibbs sistem, dan berhenti ketika energi bebas mencapai minimum. Perubahan energi bebas untuk reaksi dengan komposisi sembarang adalah

$$\Delta G = \Delta G^\circ + RT\ln Q \qquad \text{(4.3)}$$

dengan *Q* **kuosien reaksi**, yaitu ungkapan yang sama dengan *K* tetapi diisi konsentrasi saat itu (belum tentu kesetimbangan). ΔG° adalah perubahan energi bebas bila semua zat dalam keadaan standarnya. Tiga kemungkinan muncul:

- *Q* < *K*: ΔG < 0, reaksi berjalan ke kanan (membentuk hasil);
- *Q* > *K*: ΔG > 0, reaksi berjalan ke kiri;
- *Q* = *K*: ΔG = 0, kesetimbangan.

Dengan memasukkan ΔG = 0 dan *Q* = *K* ke persamaan (4.3):

$$\Delta G^\circ = -RT\ln K \qquad\text{atau}\qquad K = e^{-\Delta G^\circ/RT} \qquad \text{(4.4)}$$

Persamaan (4.4) adalah jembatan antara tabel termodinamika dan dunia larutan. Setiap perubahan ΔG° sebesar 5,7 kJ/mol pada 25 °C mengubah *K* dengan faktor 10.

::: {.contoh}
**Contoh 4.2 · Hasil kali kelarutan AgCl dari tabel termodinamika**

Energi bebas pembentukan standar pada 25 °C: Ag⁺(aq) +77,11 kJ/mol; Cl⁻(aq) −131,23 kJ/mol; AgCl(s) −109,79 kJ/mol. Hitung *K* untuk AgCl(s) ⇌ Ag⁺(aq) + Cl⁻(aq).

**Perkiraan.** AgCl sukar larut, jadi ΔG° harus positif dan cukup besar. Untuk *K* sekitar 10⁻¹⁰ diperlukan ΔG° sekitar 10 × 5,7 = 57 kJ/mol.

**Penyelesaian.**

$$\Delta G^\circ = (77{,}11 - 131{,}23) - (-109{,}79) = +55{,}67\ \text{kJ/mol}$$

$$K = \exp\left(-\frac{55\,670}{8{,}314 \times 298{,}15}\right) = 1{,}77 \times 10^{-10}$$

**Memahami hasil.** Nilai yang diukur langsung dari kelarutan AgCl adalah $1{,}8 \times 10^{-10}$. Kecocokan ini bukan kebetulan: tabel energi bebas dan tabel *K*sp adalah dua wajah dari besaran yang sama. Perhatikan pula betapa peka *K* terhadap ΔG°: galat 1 kJ/mol pada ΔG° mengubah *K* sekitar 50 %. Itu sebabnya tetapan kesetimbangan dari sumber yang berbeda sering berbeda beberapa puluh persen, dan untuk *K*sp yang sangat kecil bahkan beberapa kali lipat.
:::

Persamaan (4.3) juga menunjukkan apa yang terjadi bila larutan belum jenuh. Bila Ag⁺ dan Cl⁻ masing-masing $10^{-6}$ M, *Q* = 10⁻¹², sehingga ΔG = 55,67 + 8,314 × 298,15 × ln 10⁻¹² /1000 = −12,8 kJ/mol untuk pelarutan. Tanda negatif berarti AgCl padat yang dimasukkan ke larutan itu akan melarut. Bila keduanya $10^{-4}$ M, *Q* = 10⁻⁸ dan ΔG = +10,0 kJ/mol: pelarutan tidak mungkin, malah AgCl akan mengendap.

![Gambar 4.1 Perubahan energi bebas pelarutan AgCl, ΔG = ΔG° + *RT* ln *Q*, terhadap log *Q*. Garis memotong nol tepat pada log *K*sp = −9,75. Di kiri titik itu (larutan belum jenuh) AgCl melarut; di kanan (lewat jenuh) AgCl mengendap.](fig/energi-bebas.png)

### Pengaruh suhu

Tetapan kesetimbangan berubah dengan suhu menurut persamaan **van 't Hoff**:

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

Reaksi analitik jarang muncul dalam bentuk yang sama dengan tabel. Tabel memberi *K*sp, *K*a, dan tetapan pembentukan kompleks secara terpisah, sedangkan reaksi yang kita pedulikan sering merupakan gabungannya. Tiga aturan cukup untuk semua kebutuhan.

1. **Membalik reaksi** membalik *K*: bila A ⇌ B mempunyai *K*, maka B ⇌ A mempunyai 1/*K*.
2. **Mengalikan reaksi dengan *n*** memangkatkan *K* dengan *n*: 2A ⇌ 2B mempunyai *K*². (Mengalikan dengan ½ memberi $\sqrt{K}$.)
3. **Menjumlahkan reaksi** mengalikan tetapannya: bila reaksi 1 mempunyai *K*₁ dan reaksi 2 mempunyai *K*₂, reaksi jumlahnya mempunyai *K*₁*K*₂.

Aturan 3 adalah akibat langsung dari persamaan (4.4): ΔG° bersifat aditif, dan eksponen dari jumlah adalah hasil kali eksponen. Dalam bentuk logaritma, aturan-aturan ini menjadi penjumlahan dan pengurangan log *K*, yang lebih mudah dikerjakan di kepala.

::: {.contoh}
**Contoh 4.3 · Melarutkan AgCl dengan amonia**

Hitung *K* untuk AgCl(s) + 2NH₃ ⇌ Ag(NH₃)₂⁺ + Cl⁻. Data: *K*sp AgCl = $1{,}8 \times 10^{-10}$; Ag⁺ + 2NH₃ ⇌ Ag(NH₃)₂⁺, $\beta_2 = 10^{7{,}22}$.

**Perkiraan.** Pada skala logaritma, pelarutan menyumbang sekitar −10 dan pembentukan kompleks sekitar +7. Hasil kali keduanya berada di sekitar 10⁻³.

**Penyelesaian.** Reaksi yang dicari adalah jumlah kedua reaksi:

$$\begin{aligned}
\text{AgCl(s)} &\rightleftharpoons \text{Ag}^+ + \text{Cl}^- & K_\text{sp} &= 1{,}8 \times 10^{-10}\\
\text{Ag}^+ + 2\text{NH}_3 &\rightleftharpoons \text{Ag(NH}_3)_2^+ & \beta_2 &= 1{,}66 \times 10^{7}\\
\hline
\text{AgCl(s)} + 2\text{NH}_3 &\rightleftharpoons \text{Ag(NH}_3)_2^+ + \text{Cl}^- & K &= K_\text{sp}\beta_2 = 3{,}0 \times 10^{-3}
\end{aligned}$$

**Memahami hasil.** *K* masih lebih kecil dari 1, tetapi jauh lebih besar daripada *K*sp. Ion Ag⁺ yang dilepas AgCl segera "ditangkap" amonia, sehingga reaksi kelarutan terus ditarik ke kanan. Di subbab 4.10 kita akan menghitung bahwa dalam amonia 1 M, kelarutan AgCl naik hampir 4000 kali. Reaksi ini adalah dasar pemisahan Ag⁺ dari Hg₂²⁺ dan Pb²⁺ dalam analisis kualitatif golongan I (Bab 6).
:::

::: {.contoh}
**Contoh 4.4 · Seberapa sempurna reaksi asam asetat dengan amonia?**

Hitung *K* untuk CH₃COOH + NH₃ ⇌ CH₃COO⁻ + NH₄⁺. Data: *K*a asam asetat = $1{,}75 \times 10^{-5}$; *K*a NH₄⁺ = $5{,}70 \times 10^{-10}$.

**Perkiraan.** Asam asetat lebih mudah melepaskan proton daripada amonium. Perbandingan kedua tetapan asam melebihi sepuluh ribu, sehingga produk diunggulkan.

**Penyelesaian.** Reaksi itu adalah penguraian asam asetat (*K*a) ditambah kebalikan penguraian NH₄⁺ (1/*K*a,NH₄⁺):

$$K = \frac{K_\text{a,HOAc}}{K_\text{a,NH}_4^+} = \frac{1{,}75 \times 10^{-5}}{5{,}70 \times 10^{-10}} = 3{,}1 \times 10^{4} \qquad (\log K = 9{,}24 - 4{,}76 = 4{,}49)$$

**Memahami hasil.** Proton berpindah dari asam yang lebih kuat ke basa konjugat dari asam yang lebih lemah, dan *K* adalah perbandingan kedua *K*a. Aturan umum ini akan berguna berkali-kali: setiap reaksi asam–basa mempunyai log *K* sama dengan selisih p*K*a kedua pasangan. Dengan log *K* = 4,5, bila asam asetat dan amonia dicampur dalam jumlah mol sama, lebih dari 99 % bereaksi. Namun untuk titrasi yang tajam diperlukan *K* yang jauh lebih besar; karena itu asam lemah selalu dititrasi dengan basa kuat, tidak dengan basa lemah (Bab 9).
:::

### Asas Le Châtelier

Bila suatu sistem dalam kesetimbangan diganggu, sistem bergeser ke arah yang mengurangi gangguan itu. Pernyataan kualitatif yang dirumuskan Henri Le Châtelier pada 1884 ini adalah akibat langsung dari perbandingan *Q* dengan *K*. Menambah Cl⁻ ke larutan jenuh AgCl membuat *Q* > *K*sp, sehingga AgCl mengendap sampai *Q* kembali sama dengan *K*sp. Menambah amonia menurunkan [Ag⁺], *Q* < *K*sp, dan AgCl melarut.

Bagi analis, asas ini adalah alat merancang:

- Untuk mengendapkan suatu ion **sesempurna mungkin**, tambahkan pereaksi pengendap secara berlebih (ion senama, subbab 4.4).
- Untuk **melarutkan** endapan, buang salah satu ionnya: dengan asam (bila anionnya basa, seperti CO₃²⁻, OH⁻, S²⁻, C₂O₄²⁻), dengan pengompleks (NH₃ untuk AgCl), atau dengan oksidator (HNO₃ melarutkan CuS dengan mengoksidasi S²⁻).
- Untuk **menggeser** reaksi titrasi agar lebih sempurna, ubah pH atau tambahkan zat yang mengikat hasil reaksi.

Hanya satu "gangguan" yang mengubah nilai *K* itu sendiri: suhu. Perubahan konsentrasi, tekanan, atau penambahan katalis hanya mengubah *Q* atau laju, sedangkan *K* tetap.

::: {.kuis}
**Kuis cepat 4.3**

Diketahui *K*sp CaF₂ = $3{,}9 \times 10^{-11}$ dan *K*a HF = $6{,}8 \times 10^{-4}$. Hitung *K* untuk CaF₂(s) + 2H⁺ ⇌ Ca²⁺ + 2HF. Apa artinya bagi pelarutan CaF₂ dalam asam?
:::
