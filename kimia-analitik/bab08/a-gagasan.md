# Bab 8 Dasar Titrimetri

Dua analis di laboratorium yang sama diminta membakukan satu botol larutan NaOH dengan kalium hidrogen ftalat (KHP). Keduanya menimbang 0,5106 g KHP, melarutkannya, menambahkan dua tetes fenolftalein, dan menitrasi dengan NaOH dari buret yang sama jenisnya. Analis pertama melaporkan 0,1018 M. Analis kedua melaporkan 0,1012 M. Selisihnya hanya 0,6 %, tetapi untuk laboratorium yang menjanjikan ketelitian 0,1–0,2 %, selisih itu tiga sampai enam kali terlalu besar. Larutannya sama, KHP-nya sama, neracanya sama. Siapa yang benar, dan dari mana selisih itu datang?

Pertanyaan ini kecil, tetapi menyentuh semua gagasan dasar titrimetri: apa bedanya titik saat reaksi **benar-benar** habis dengan titik saat analis **melihat** perubahan warna; bagaimana sebuah larutan diketahui konsentrasinya; mengapa tidak setiap reaksi dapat dipakai untuk titrasi; dan bagaimana kita mengubah volume yang terbaca di buret menjadi kadar analit dalam sampel.

**Titrimetri** (atau analisis volumetri) menentukan analit dengan mengukur **berapa banyak pereaksi yang konsentrasinya diketahui** diperlukan untuk bereaksi tepat habis dengannya. Di Bab 7 kita menimbang hasil reaksi; di sini kita mengukur pereaksinya. Pergantian sudut pandang ini membuat analisis jauh lebih cepat (menit, bukan jam) tanpa banyak kehilangan ketelitian. Bab ini membahas dasar yang berlaku untuk semua jenis titrasi: gagasan titrasi (subbab 8.1), titik ekuivalen, titik akhir, dan galat titrasi (subbab 8.2), syarat reaksi titrasi (subbab 8.3), larutan baku (subbab 8.4), perhitungan volumetri (subbab 8.5), dan empat cara titrasi: langsung, balik, tidak langsung, dan penggantian (subbab 8.6). Kemudian kita melihat bentuk kurva titrasi (subbab 8.7), cara mendeteksi titik akhir dari indikator sampai plot Gran (subbab 8.8), dan titrasi yang menimbang titran atau dikerjakan mesin (subbab 8.9). Bab 9–13 akan menerapkan dasar ini pada reaksi asam–basa, pengendapan, kompleks, dan redoks.

Satu peringatan sejak awal. Banyak mahasiswa menganggap titrasi sebagai keterampilan tangan: memutar keran buret dan mengenali warna. Keterampilan itu penting, tetapi yang membedakan analis yang baik adalah kemampuan **meramalkan**: berapa mililiter yang akan diperlukan, seberapa tajam perubahan di titik akhir, indikator apa yang cocok, dan berapa besar galat yang dapat diharapkan. Semua itu dapat dihitung sebelum buret disentuh.

::: {.kuis}
**Pertanyaan pembuka**

1. Apa bedanya titik ekuivalen dengan titik akhir? Dapatkah keduanya tepat sama?
2. Mengapa NaOH tidak dapat dipakai sebagai larutan baku langsung dengan menimbang padatannya?
3. Asam asetat dapat dititrasi dengan NaOH dengan hasil yang baik, tetapi ion amonium tidak. Apa yang membedakan keduanya?
4. Kalsium karbonat dalam tablet antasida tidak larut dalam air. Bagaimana menitrasinya?
5. Mengapa titrasi larutan yang sepuluh kali lebih encer memberi perubahan pH yang jauh lebih landai di sekitar titik ekuivalen?
6. Dapatkah titik ekuivalen ditemukan tanpa pernah mengukur dekat titik ekuivalen itu sendiri?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. menjelaskan istilah dasar titrimetri (titran, analit, titik ekuivalen, titik akhir, galat titrasi, blanko) dan menghitung kadar dari data titrasi langsung;
2. menghitung galat titrasi dari ketidakpastian pembacaan buret, blanko indikator, dan pH titik akhir;
3. menurunkan syarat kelengkapan reaksi titrasi dan menilai apakah sebuah reaksi layak dititrasi;
4. memilih baku primer, membakukan larutan, dan merambatkan ketidakpastian ke konsentrasi larutan baku sekunder;
5. memakai mol, titer, berat faktor, dan normalitas dalam perhitungan volumetri;
6. merancang dan menghitung titrasi langsung, balik, tidak langsung, dan penggantian;
7. menghitung titik-titik kurva titrasi sigmoid dan kurva segmen garis, serta menjelaskan pengaruh konsentrasi pada lompatan di titik ekuivalen;
8. menentukan titik akhir dari indikator, data potensiometri, turunan pertama dan kedua, serta plot Gran;
9. menjelaskan titrasi gravimetri dan titrator otomatis beserta keunggulannya.
:::

::: {.mat}
**Prasyarat**

Stoikiometri, mol, dan normalitas (subbab 1.10–1.11); alat ukur volume, kalibrasinya, dan neraca (subbab 1.12–1.13); rambatan galat (Bab 2); asam–basa kuat dan lemah, *K*w, dan larutan penyangga (subbab 4.6–4.9 dan Bab 5); *K*sp (subbab 4.4). *K*w = 1,0 × 10⁻¹⁴ dan tetapan dari Lampiran B dan C pada 25 °C.
:::

::: {.strategi}
**Jalur baca · 8.1, 8.2, 8.7**

Titrasi mengukur jumlah analit dengan menghitung berapa banyak pereaksi yang diketahui kadarnya tepat bereaksi dengannya. Subbab 8.1 memperkenalkan gagasan itu, subbab 8.2 memisahkan dua kejadian yang sering tertukar, yaitu saat jumlah pereaksi tepat setara (titik ekuivalen) dan saat pengamatan menyuruh kita berhenti (titik akhir), dan subbab 8.7 menunjukkan bentuk kurva yang menghubungkan keduanya. Semua bab titrasi berikutnya memakai kerangka ini.

**Cek setelah contoh.** Letakkan titik ekuivalen dan titik akhir pada sumbu volume; bila titik akhir jatuh di sebelah kanan, titran yang terpakai berlebih dan kadar analit terbaca terlalu tinggi, jadi telusuri akibat itu sampai hasil akhir.
:::

## 8.1 Gagasan titrasi: mengukur dengan reaksi yang diketahui

Bayangkan kamu ingin tahu berapa banyak asam asetat dalam cuka. Kamu dapat memisahkan asam itu dan menimbangnya, tetapi asam asetat mudah menguap dan sulit dipisahkan dari air. Cara yang jauh lebih sederhana: tambahkan basa yang konsentrasinya diketahui, sedikit demi sedikit, sampai semua asam tepat habis bereaksi. Bila kita tahu berapa mol basa yang ditambahkan dan tahu bahwa satu mol basa bereaksi dengan satu mol asam, kita tahu berapa mol asam yang ada.

$$\text{CH}_3\text{COOH} + \text{OH}^- \rightarrow \text{CH}_3\text{COO}^- + \text{H}_2\text{O}$$

Itulah gagasan seluruh titrimetri. Beberapa istilah perlu ditetapkan.

- **Titran**: larutan pereaksi yang konsentrasinya diketahui, ditambahkan dari **buret**. Larutan yang konsentrasinya diketahui dengan teliti disebut **larutan baku** (subbab 8.4).
- **Analit** (atau titrat): zat yang ditentukan, biasanya berada di labu Erlenmeyer.
- **Titrasi**: proses menambahkan titran sedikit demi sedikit sampai reaksi dengan analit tepat lengkap.
- **Titik ekuivalen**: keadaan ketika jumlah titran yang ditambahkan tepat setara secara stoikiometri dengan analit.
- **Titik akhir**: keadaan ketika kita **mengamati** tanda bahwa titik ekuivalen tercapai, misalnya perubahan warna indikator.

Hubungan dasarnya tidak lebih dari stoikiometri (subbab 1.10). Bila analit A bereaksi dengan titran T menurut *a*A + *t*T → produk, maka pada titik ekuivalen

$$n_\text{A} = \frac{a}{t}\, n_\text{T} = \frac{a}{t}\, c_\text{T} V_\text{T} \qquad \text{(8.1)}$$

Seluruh pekerjaan analis titrimetri berputar pada tiga besaran di ruas kanan: perbandingan stoikiometri *a*/*t* (harus diketahui dan tetap), konsentrasi titran *c*T (harus diketahui dengan teliti), dan volume titran *V*T pada titik ekuivalen (harus diukur dengan teliti dan **dikenali dengan benar**). Tiga subbab berikutnya membahas ketiganya satu per satu.

Titrasi digolongkan menurut jenis reaksinya. **Titrasi asam–basa** (netralisasi) memakai reaksi H⁺ dengan OH⁻ atau dengan basa lemah (Bab 9). **Titrasi pengendapan** memakai reaksi yang membentuk endapan, terutama dengan Ag⁺ (Bab 10). **Titrasi kompleksometri** memakai pembentukan kompleks, terutama dengan EDTA (Bab 11). **Titrasi redoks** memakai reaksi transfer elektron, misalnya dengan permanganat, dikromat, atau iodin (Bab 12–13).

::: {.contoh}
**Contoh 8.1 · Asam asetat dalam cuka dapur**

Sebanyak 25,00 mL cuka dapur dipipet ke labu takar 250,0 mL dan diencerkan sampai tanda. Alikuot 25,00 mL dari larutan encer itu dititrasi dengan NaOH 0,1012 M dan memerlukan 21,36 mL sampai titik akhir fenolftalein. Hitung kadar asam asetat dalam cuka sebagai % b/v (gram per 100 mL).

**Perkiraan.** Sekitar 21 mL × 0,1 M ≈ 2 mmol asam dalam alikuot. Alikuot adalah sepersepuluh dari larutan encer yang berasal dari 25 mL cuka, jadi cuka mengandung sekitar 20 mmol, atau 20 × 60 mg ≈ 1,2 g asam per 25 mL: sekitar 5 % b/v. Cuka dapur memang biasanya sekitar 4–6 %.

**Penyelesaian.** Mol NaOH = 21,36 mL × 0,1012 mmol/mL = 2,1616 mmol = mol asam asetat dalam alikuot (perbandingan 1 : 1). Larutan encer 250,0 mL berisi 2,1616 × 250,0/25,00 = 21,616 mmol, semuanya berasal dari 25,00 mL cuka. Massa = 21,616 mmol × 60,05 mg/mmol = 1298,1 mg = 1,2981 g. Kadar = 1,2981 g/25,00 mL × 100 = 5,19 % b/v.

**Memahami hasil.** Perhatikan mengapa cuka diencerkan dulu. Tanpa pengenceran, 25 mL cuka memerlukan sekitar 214 mL NaOH 0,1 M, lebih dari empat kali isi buret 50 mL. Analis dapat memipet volume cuka yang lebih kecil, misalnya 2,50 mL, tetapi pipet 2,5 mL mempunyai galat relatif jauh lebih besar dari pipet 25 mL. Pengenceran dengan labu takar lalu mengambil alikuot dengan pipet besar mempertahankan galat relatif tetap kecil (sekitar 0,1 %) di setiap langkah. Merencanakan volume titran supaya jatuh di sekitar 20–40 mL adalah langkah pertama setiap titrasi.
:::

::: {.ilmuwan}
**Jejak ilmuwan · Mohr dan buret yang dapat dipercaya**

Titrasi sudah dipakai sejak akhir abad ke-18 untuk menguji bahan industri seperti pemutih dan soda, dan Gay-Lussac telah membuatnya jauh lebih teliti (Bab 1). Namun pada pertengahan abad ke-19 kebanyakan kimiawan masih menganggap titrasi sebagai cara cepat yang "kurang ilmiah" dibandingkan gravimetri. Salah satu alasannya sangat praktis: buret pada masa itu dituang dengan memiringkan tabung atau memakai keran kaca yang mudah macet dan bocor oleh larutan basa. Mengatur penambahan sampai setetes demi setetes, sambil tangan yang lain menggoyang labu, adalah pekerjaan yang canggung.

Karl Friedrich Mohr (1806–1879), seorang apoteker di Koblenz, memperbaiki alat itu dengan cara yang tampak sepele: ujung buret disambung dengan **selang karet** yang dijepit **penjepit pegas**. Dengan menekan penjepit, analis dapat meneteskan larutan sedikit demi sedikit dengan satu tangan, dan alatnya tahan terhadap larutan basa. Mohr menggambarkan buretnya dan seluruh praktik titrasi pada masanya dalam *Lehrbuch der chemisch-analytischen Titrirmethode* (Braunschweig, 1855–1856). Buku itu disusun secara sistematis menurut jenis reaksi, menyajikan prosedur dengan rinci, dan dicetak ulang dalam banyak edisi, sehingga menjadi rujukan baku titrimetri selama puluhan tahun. Namanya masih kita jumpai pada pipet Mohr, garam Mohr (besi(II) amonium sulfat, baku redoks yang stabil), dan metode Mohr untuk klorida (Bab 10).

*Pelajaran untuk kita:* metode analisis tidak hanya maju oleh teori atau pereaksi baru, tetapi juga oleh **alat yang membuat langkah kritis mudah dikendalikan**. Ketika sebuah langkah eksperimen sulit diulang dengan tepat, tanyakan apakah kesulitannya ada pada kimianya atau pada alatnya. Sering yang kedua lebih mudah diperbaiki.
:::

::: {.kuis}
**Kuis cepat 8.1**

(a) Sebanyak 20,00 mL HCl 0,1000 M memerlukan 24,10 mL NaOH. Berapa konsentrasi NaOH? (b) Sebutkan dua keunggulan titrimetri dibandingkan gravimetri.
:::

## 8.2 Titik ekuivalen, titik akhir, dan galat titrasi

Titik ekuivalen adalah konsep **teoretis**: ia ditentukan oleh stoikiometri dan jumlah analit, dan tidak dapat dilihat langsung. Yang dapat kita amati adalah titik akhir: perubahan warna, lonjakan potensial, perubahan kekeruhan. Perbedaan volume keduanya disebut **galat titrasi**:

$$E_\text{t} = V_\text{akhir} - V_\text{ekuivalen} \qquad \text{(8.2)}$$

Galat titrasi mempunyai beberapa sumber, dan analis yang baik memisahkannya.

1. **Galat kimia titik akhir.** Indikator berubah warna pada keadaan larutan tertentu (misalnya pH 8–10 untuk fenolftalein), yang belum tentu sama dengan keadaan di titik ekuivalen. Galat ini sistematik dan dapat dihitung (Contoh 8.4, dan lebih rinci di Bab 9).
2. **Indikator mengonsumsi titran.** Indikator sendiri adalah asam atau basa lemah (atau pereduksi, atau pengompleks) yang ikut bereaksi. Jumlahnya kecil tetapi tidak selalu dapat diabaikan, dan dapat dikoreksi dengan **titrasi blanko**: titrasi yang dikerjakan tanpa analit, dengan volume larutan dan jumlah indikator yang sama.
3. **Pengamatan visual.** Mata memerlukan perubahan warna tertentu sebelum "melihat" titik akhir. Analis yang menunggu warna kuat menambah titran berlebih secara sistematik.
4. **Ketidakpastian pembacaan volume.** Pembacaan buret mempunyai ketidakpastian sekitar ±0,02 mL pada setiap pembacaan (awal dan akhir), dan setetes titran bervolume sekitar 0,03–0,05 mL. Ini galat acak.

::: {.contoh}
**Contoh 8.2 · Berapa volume titran yang cukup?**

Pembacaan buret 50 mL mempunyai ketidakpastian ±0,02 mL. Volume titran adalah selisih dua pembacaan. Hitung ketidakpastian relatif volume bila volume titran 5, 10, 25, dan 40 mL.

**Perkiraan.** Dua pembacaan dengan ketidakpastian bebas bergabung menjadi sekitar 0,03 mL. Pada 25 mL itu sekitar 0,1 %.

**Penyelesaian.** Ketidakpastian selisih = √(0,02² + 0,02²) = 0,028 mL (rambatan galat, Bab 2).

| Volume titran (mL) | Ketidakpastian relatif |
|---|---|
| 5 | 0,57 % |
| 10 | 0,28 % |
| 25 | 0,11 % |
| 40 | 0,071 % |

**Memahami hasil.** Titrasi yang hanya memakai 5 mL titran tidak dapat lebih baik dari sekitar 0,6 %, berapa pun telitinya bagian lain. Inilah alasan aturan praktis "rencanakan volume titran 20–40 mL untuk buret 50 mL". Melebihi isi buret juga buruk, karena mengisi ulang buret menambah dua pembacaan lagi. Bila sampel sedikit dan titran harus sedikit, gunakan buret mikro (5 atau 10 mL dengan skala 0,01 mL) atau titran yang lebih encer.
:::

::: {.contoh}
**Contoh 8.3 · Blanko indikator**

Titrasi sampel memerlukan 24,56 mL titran. Titrasi blanko (air suling dengan volume dan jumlah indikator yang sama) memerlukan 0,04 mL sampai warna yang sama. Berapa volume yang dipakai untuk perhitungan, dan berapa galatnya bila blanko diabaikan?

**Perkiraan.** Sebagian kecil titran diperlukan untuk mencapai warna indikator pada blangko. Volume yang mewakili reaksi dengan analit mestinya sedikit di bawah 24,56 mL.

**Penyelesaian.** Volume terkoreksi = 24,56 − 0,04 = 24,52 mL. Bila blanko diabaikan, hasil terlalu tinggi sebesar 0,04/24,52 × 100 = 0,16 %.

**Memahami hasil.** Satu tetes kecil sudah sebesar galat yang biasanya dapat diterima untuk seluruh titrasi. Blanko menangkap tiga hal sekaligus: titran yang dikonsumsi indikator, titran yang diperlukan untuk memberi warna yang cukup terlihat, dan pengotor dalam air atau pereaksi lain. Tetapi blanko hanya sah bila kondisinya sama dengan sampel: volume, jumlah indikator, dan warna akhir yang dicari.
:::

### Galat kimia: pH titik akhir yang tidak tepat di titik ekuivalen

Seberapa besar galat bila indikator berubah warna sedikit sebelum atau sesudah titik ekuivalen? Ambil titrasi asam kuat dengan basa kuat. Di titik ekuivalen pH = 7,00. Bila titik akhir terjadi pada pH 5 (sebelum ekuivalen), masih ada H⁺ 10⁻⁵ M yang belum dititrasi; bila pada pH 9 (sesudah ekuivalen), ada OH⁻ berlebih 10⁻⁵ M. Galat volumenya bergantung pada berapa besar 10⁻⁵ M itu dibandingkan konsentrasi analit.

::: {.contoh}
**Contoh 8.4 · Galat titik akhir pada titrasi HCl dengan NaOH**

Sebanyak 50,00 mL HCl dititrasi dengan NaOH yang konsentrasinya sama dengan HCl. Titik akhir diamati pada pH 5,00 atau pada pH 9,00. Hitung galat titrasi (mL dan %) untuk konsentrasi 0,1 M, 0,01 M, dan 0,001 M.

**Perkiraan.** Pada pH 5, H⁺ yang tersisa 10⁻⁵ M dalam sekitar 100 mL, yaitu 10⁻³ mmol. Untuk HCl 0,1 M, analitnya 5 mmol: galat 0,02 %. Untuk 0,001 M, analitnya 0,05 mmol: galat 2 %.

**Penyelesaian.** Sebelum ekuivalen, [H⁺] = (*c* × 50,00 − *c* × *V*)/(50,00 + *V*). Menetapkan [H⁺] = 10⁻⁵ memberi *V* = 50,00(*c* − 10⁻⁵)/(*c* + 10⁻⁵). Sesudah ekuivalen, [OH⁻] = (*cV* − 50,00*c*)/(50,00 + *V*) = 10⁻⁵ memberi *V* = 50,00(*c* + 10⁻⁵)/(*c* − 10⁻⁵).

| *c* (M) | *V* pada pH 5 | Galat | *V* pada pH 9 | Galat |
|---|---|---|---|---|
| 0,1 | 49,99 mL | −0,02 % | 50,01 mL | +0,02 % |
| 0,01 | 49,90 mL | −0,20 % | 50,10 mL | +0,20 % |
| 0,001 | 49,01 mL | −1,98 % | 51,01 mL | +2,02 % |

**Memahami hasil.** Untuk larutan 0,1 M, indikator apa pun yang berubah warna di antara pH 5 dan 9 memberi galat kimia yang dapat diabaikan. Untuk 0,001 M, rentang yang sama memberi galat sampai 2 %, dan indikator harus dipilih jauh lebih hati-hati (atau titik akhir ditentukan dengan cara lain). Galat kimia titik akhir bergantung pada **perbandingan** konsentrasi "sisa" di titik akhir dengan konsentrasi analit; mengencerkan analit sepuluh kali memperbesar galat sepuluh kali. Kita akan melihat hal yang sama dari sisi kurva titrasi di subbab 8.7.
:::

::: {.awas}
**Titik akhir yang "tepat" bukan titik akhir yang "terlihat jelas".** Fenolftalein berubah dari tidak berwarna ke merah muda samar sekitar pH 8,2, lalu menjadi merah tua sekitar pH 10. Analis yang berhenti pada merah muda samar yang bertahan sekitar 30 detik bekerja dekat titik ekuivalen. Analis yang menunggu merah muda yang "meyakinkan" sudah menambahkan titran berlebih, sering 0,05–0,1 mL. Bila larutan baku dibakukan dengan satu kebiasaan lalu dipakai dengan kebiasaan lain, galatnya tidak saling meniadakan. Konsistensi warna titik akhir antara pembakuan, blanko, dan sampel lebih penting daripada warna mana yang dipilih.
:::

::: {.kuis}
**Kuis cepat 8.2**

(a) Hitung ketidakpastian relatif volume titran 15,00 mL bila setiap pembacaan buret ±0,02 mL. (b) Jelaskan mengapa titik akhir dapat diukur, tetapi titik ekuivalen tidak.
:::

## 8.3 Syarat reaksi titrasi

Tidak setiap reaksi yang kita kenal dapat dipakai untuk titrasi. Reaksi yang baik harus memenuhi empat syarat.

1. **Stoikiometri pasti dan tunggal.** Reaksi berjalan menurut satu persamaan yang diketahui, tanpa reaksi samping. Permanganat dalam asam sulfat bereaksi dengan Fe²⁺ menurut MnO₄⁻ + 5Fe²⁺ + 8H⁺ → Mn²⁺ + 5Fe³⁺ + 4H₂O; dalam larutan yang mengandung banyak klorida, sebagian permanganat mengoksidasi Cl⁻ juga, dan stoikiometrinya rusak.
2. **Cepat.** Setiap tetes titran harus bereaksi dalam beberapa detik, sebelum tetes berikutnya. Reaksi yang lambat dapat dipercepat dengan panas atau katalis (oksalat dengan permanganat dititrasi panas), atau diubah menjadi titrasi balik (subbab 8.6).
3. **Lengkap.** Di titik ekuivalen, analit yang tidak bereaksi harus cukup sedikit sehingga galatnya dapat diabaikan. Ini syarat tentang **tetapan kesetimbangan**.
4. **Titik akhirnya dapat dideteksi.** Harus ada perubahan yang dapat diamati di dekat titik ekuivalen: indikator, potensial elektrode, konduktivitas, absorbans, suhu (subbab 8.8).

Syarat ketiga dapat dibuat kuantitatif. Misalkan analit A dan titran T bereaksi 1 : 1 membentuk produk P yang terlarut, dengan tetapan *K* = [P]/([A][T]). Di titik ekuivalen, A dan T dicampur dalam jumlah setara, sehingga yang tidak bereaksi [A] = [T] = *f* × *C*, dengan *C* konsentrasi analit total pada titik ekuivalen (setelah pengenceran) dan *f* fraksi yang tidak bereaksi. Produk [P] = (1 − *f*)*C*. Maka

$$K = \frac{(1 - f)C}{(fC)^2} \quad\Rightarrow\quad K \ge \frac{1 - f}{f^2 C} \qquad \text{(8.3)}$$

Untuk reaksi yang produknya **air atau endapan** (konsentrasi produk tidak muncul dalam *K*), tetapannya *K* = 1/([A][T]) dan syaratnya menjadi

$$K \ge \frac{1}{(fC)^2} \qquad \text{atau} \qquad K_\text{sp} \le (fC)^2 \qquad \text{(8.4)}$$

::: {.contoh}
**Contoh 8.5 · Seberapa besar *K* yang diperlukan?**

Kita menuntut fraksi analit yang tidak bereaksi di titik ekuivalen tidak lebih dari *f* = 0,001 (0,1 %). (a) Berapa *K* paling kecil untuk reaksi 1 : 1 dengan produk terlarut bila *C* = 0,050 M dan 0,0050 M? Berapa *K*sp paling besar untuk titrasi pengendapan 1 : 1 pada *C* = 0,050 M? (b) Hitung *f* di titik ekuivalen untuk HCl dengan NaOH, asam asetat dengan NaOH, NH₄⁺ dengan NaOH, dan asam borat dengan NaOH, semuanya pada *C* = 0,050 M. (c) Hitung *f* untuk pengendapan AgCl, BaSO₄, dan PbSO₄ pada *C* = 0,050 M.

**Perkiraan.** Untuk produk terlarut, *K* ≈ 1/(*f*²*C*) = 1/(10⁻⁶ × 0,05) = 2 × 10⁷.

**Penyelesaian.** (a) *K* ≥ 0,999/(10⁻⁶ × 0,050) = 2,0 × 10⁷; pada *C* = 0,0050 M, 2,0 × 10⁸. Untuk pengendapan, *K*sp ≤ (0,001 × 0,050)² = 2,5 × 10⁻⁹.

(b) HCl + NaOH: di titik ekuivalen [H⁺] = [OH⁻] = 10⁻⁷ M, sehingga *f* = 10⁻⁷/0,050 = 2 × 10⁻⁶. Asam asetat + OH⁻: *K* = *K*a/*K*w = 1,75 × 10⁻⁵/10⁻¹⁴ = 1,75 × 10⁹; di titik ekuivalen asetat terhidrolisis sedikit, [HOAc] = [OH⁻] = √(*K*b*C*) = √(5,71 × 10⁻¹⁰ × 0,050) = 5,35 × 10⁻⁶ M, sehingga *f* = 1,07 × 10⁻⁴. NH₄⁺ + OH⁻ → NH₃ + H₂O: *K* = 1/*K*b(NH₃) = *K*a(NH₄⁺)/*K*w = 5,7 × 10⁴, sehingga *f* = 0,0186. Asam borat (*K*a = 5,75 × 10⁻¹⁰): *K* = 5,75 × 10⁴, *f* = 0,0184.

(c) [Ag⁺] = [Cl⁻] = √*K*sp di titik ekuivalen: AgCl *f* = √(1,8 × 10⁻¹⁰)/0,050 = 2,7 × 10⁻⁴; BaSO₄ 2,1 × 10⁻⁴; PbSO₄ √(1,6 × 10⁻⁸)/0,050 = 2,5 × 10⁻³.

**Memahami hasil.** Asam asetat lolos syarat dengan mudah (*f* sekitar 0,01 %), sedangkan ion amonium dan asam borat gagal: hampir 2 % analit masih belum bereaksi di titik ekuivalen, dan perubahan pH di sekitarnya terlalu landai untuk indikator mana pun. Ini menjawab pertanyaan pembuka ketiga. Asam borat dapat dititrasi setelah diubah menjadi asam yang lebih kuat dengan manitol atau gliserol (Bab 9), dan amonium dapat ditentukan setelah disuling sebagai NH₃ (metode Kjeldahl). Untuk pengendapan, AgCl memenuhi syarat dan menjadi dasar argentometri (Bab 10); PbSO₄ tidak. BaSO₄ memenuhi syarat kelengkapan, tetapi gagal di syarat lain: pengendapannya lambat dan kopresipitasinya besar (Bab 7), sehingga sulfat lebih baik ditimbang daripada dititrasi.
:::

::: {.otak}
**Otak-atik: makin encer, makin sulit**

Persamaan (8.3) mengandung *C* di penyebut: syarat kelengkapan bergantung pada konsentrasi. Ambil titrasi asam asetat dengan NaOH dan ubah konsentrasi di titik ekuivalen:

| *C* di titik ekuivalen (M) | *f* = √(*K*b*C*)/*C* = √(*K*b/*C*) |
|---|---|
| 0,1 | 7,6 × 10⁻⁵ |
| 0,01 | 2,4 × 10⁻⁴ |
| 0,001 | 7,6 × 10⁻⁴ |
| 0,0001 | 2,4 × 10⁻³ |

Setiap pengenceran seratus kali menaikkan *f* sepuluh kali (*f* ∝ 1/√*C*). Asam asetat 10⁻⁴ M sudah melewati batas 0,1 %, padahal *K* reaksinya 10⁹. Untuk pengendapan, ketergantungannya lebih tajam: *f* = √*K*sp/*C* ∝ 1/*C*. Klorida 10⁻⁴ M dengan AgNO₃ memberi *f* = 0,13, yaitu 13 % klorida belum mengendap di titik ekuivalen. Inilah mengapa titrasi klasik bekerja paling baik pada konsentrasi 10⁻³ M ke atas, dan analit kelumit memerlukan metode lain. Kebalikannya juga berguna: bila sebuah titrasi tampak "tidak tajam", menaikkan konsentrasi (sampel lebih banyak, titran lebih pekat) sering menolong lebih banyak daripada mencari indikator baru.
:::

**Syarat "cepat" dibuat kuantitatif.** Syarat kedua juga dapat dihitung. Kebanyakan reaksi titrasi berorde dua: laju = *k*[A][T]. Bila A dan T bersisa dalam jumlah sama *c*, waktu paruhnya

$$t_{1/2} = \frac{1}{k\,c} \qquad \text{(8.5)}$$

Perhatikan apa yang terjadi di sepanjang titrasi. Di awal, titran yang masuk bertemu analit berlebih yang pekat, dan reaksinya selesai seketika. Di dekat titik ekuivalen, analit tinggal sangat sedikit dan setetes titran hanya menambah sekitar 10⁻⁵–10⁻⁴ M: *c* di persamaan (8.5) turun seribu kali, dan waktu paruh naik seribu kali. **Reaksi yang tampak cepat di awal titrasi dapat menjadi lambat tepat di tempat yang paling penting.**

::: {.contoh}
**Contoh 8.6 · Seberapa cepat reaksi titrasi harus berjalan?**

Misalkan reaksi titrasi berorde dua dengan tetapan laju *k* = 1,4 × 10¹¹ M⁻¹ s⁻¹ (seperti H⁺ + OH⁻, salah satu reaksi tercepat dalam air), 10⁶, 10⁴, dan 10² M⁻¹ s⁻¹. Hitung waktu paruh (a) di awal titrasi, dengan *c* = 0,050 M; (b) di dekat titik ekuivalen, dengan *c* = 5 × 10⁻⁵ M (kira-kira satu tetes titran 0,1 M dalam 100 mL). (c) Di dekat titik ekuivalen, berapa lama sampai 99,9 % tetes itu bereaksi?

**Perkiraan.** Untuk *k* = 10² M⁻¹ s⁻¹: di awal 1/(10² × 0,05) = 0,2 s, terasa seketika; di dekat titik ekuivalen 1/(10² × 5 × 10⁻⁵) = 200 s, lebih dari tiga menit untuk separuh tetes saja.

**Penyelesaian.** Untuk orde dua dengan konsentrasi sama, fraksi yang tersisa setelah waktu *t* adalah 1/(1 + *kct*), sehingga 99,9 % bereaksi pada *t* = 999/(*kc*).

| *k* (M⁻¹ s⁻¹) | *t*½ awal | *t*½ dekat TE | 99,9 % dekat TE |
|---|---|---|---|
| 1,4 × 10¹¹ | 1,4 × 10⁻¹⁰ s | 1,4 × 10⁻⁷ s | 1,4 × 10⁻⁴ s |
| 10⁶ | 2 × 10⁻⁵ s | 0,02 s | 20 s |
| 10⁴ | 0,002 s | 2 s | 33 menit |
| 10² | 0,2 s | 200 s | 2,3 hari |

**Memahami hasil.** Reaksi asam–basa tidak pernah menjadi masalah. Reaksi dengan *k* sekitar 10⁶ masih cocok, asalkan titran ditambahkan pelan-pelan dan larutan diaduk di dekat titik akhir. Reaksi dengan *k* 10⁴ atau lebih kecil menimbulkan gejala yang khas: warna titik akhir muncul, lalu **memudar** setelah beberapa detik karena reaksi yang tertinggal masih berjalan, dan analis yang menambah titran lagi akan melewati titik ekuivalen. Ada tiga jalan keluar, semuanya menaikkan *k* atau *c*: memanaskan (permanganat dengan oksalat dititrasi pada sekitar 60 °C), menambah katalis (ion Mn²⁺ yang terbentuk sendiri mempercepat reaksi itu, sehingga tetes-tetes pertama lambat lalu reaksi makin cepat), atau beralih ke titrasi balik, tempat pereaksi berlebih yang pekat menjaga *c* tetap besar sampai reaksi selesai (subbab 8.6). Angka *k* di sini dipilih untuk ilustrasi; yang penting adalah ketergantungan *t*½ pada 1/*c*.
:::

::: {.kuis}
**Kuis cepat 8.3**

(a) Berapa *K* paling kecil untuk reaksi 1 : 1 dengan produk terlarut bila *f* = 0,001 dan *C* = 0,010 M? (b) Mengapa reaksi yang lambat tidak cocok untuk titrasi langsung, walaupun tetapan kesetimbangannya sangat besar?
:::
