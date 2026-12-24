# Bab 5 Kesetimbangan Ganda dan Larutan Penyangga

Di meja ada dua gelas. Gelas pertama berisi satu liter air murni, sedangkan gelas kedua berisi satu liter larutan yang mengandung 100 mmol asam asetat dan 100 mmol natrium asetat. Bayangkan kita menambahkan 10 mmol HCl ke setiap gelas. Bila perubahan volume diabaikan, pH air turun dari 7 menjadi 2, sedangkan pH di gelas kedua hanya bergeser dari 4,76 menjadi sekitar 4,67.

Selisih sebesar itu dapat dipahami dengan menelusuri ke mana proton tambahan pergi. Di gelas pertama, proton itu tetap bebas. Di gelas kedua, hampir seluruh 10 mmol proton diterima oleh ion asetat, sehingga asetat berkurang dari 100 menjadi sekitar 90 mmol dan asam asetat bertambah menjadi sekitar 110 mmol. Komposisi larutan berubah cukup besar, tetapi karena yang menentukan pH adalah *perbandingan* kedua bentuk itu, pH hanya bergeser sedikit.

Hitungan tadi mudah karena asetat dan asam asetat tetap berada di dalam gelas, sehingga jumlah keduanya tidak berubah. Bila salah satu bentuk dapat meninggalkan larutan sebagai gas, seperti CO₂ pada sistem bikarbonat, kita perlu meninjau ulang besaran apa yang sebenarnya tetap. Di akhir bab kita akan membandingkan kedua keadaan itu.

Kita mulai dari sebutir padatan yang larut dalam air, contoh yang memperlihatkan mengapa jumlah zat yang larut bisa berbeda dari jumlah ion bebas yang terukur. Setelah belajar mencatat jumlah zat dan muatan (5.1–5.3), kita akan melihat bagaimana pH dan pembentukan kompleks mengubah kelarutan (5.4–5.5). Kita lalu kembali ke kedua gelas tadi untuk menghitung pH dan daya tahan penyangga (5.6–5.7). Bagian berikutnya memperluas cara berpikir yang sama ke zat yang dapat bertukar beberapa proton (5.8–5.10). Di bagian akhir, kita membaca diagram konsentrasi, menelaah asam amino dan penyangga biologis, lalu memeriksa hasil hitungan dengan komputer (5.11–5.13).

Kecuali disebutkan lain, kita memakai model larutan ideal pada 25 °C, dan tanda kurung siku menyatakan konsentrasi dalam mol/L. Pada larutan pekat, hasil hitungan model ini masih menunjukkan arah perubahan dengan benar, tetapi untuk menaksir nilai eksperimen kita perlu memperhitungkan aktivitas seperti di Bab 4.

::: {.kuis}
**Pertanyaan pembuka**

1. Kalsium karbonat mempunyai *K*sp = 4,5 × 10⁻⁹. Apakah kelarutannya dalam air murni sama dengan $\sqrt{K_\text{sp}}$? Jika tidak, lebih besar atau lebih kecil?
2. Bagaimana penurunan pH memengaruhi kejenuhan cairan di sekitar mineral email gigi?
3. Larutan penyangga asetat 0,1 M diencerkan sepuluh kali. Apakah pH-nya berubah? Apakah kemampuannya menahan asam berubah?
4. Larutan NaHCO₃ 0,1 M dan 0,001 M mempunyai pH hampir sama, sekitar 8,3. Mengapa pH garam ini hampir tidak bergantung pada konsentrasinya?
5. Penyangga Tris dibuat pH 8,00 pada suhu kamar lalu dipakai pada 37 °C. Apakah pH-nya tetap 8,00?
6. Mengapa seng hidroksida tidak mengendap dari larutan yang mengandung amonia pekat, padahal besi(III) hidroksida mengendap?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. menjelaskan mengapa perhitungan "satu persamaan" gagal bila beberapa kesetimbangan berbagi spesies, dan mengenali tanda-tandanya;
2. menuliskan neraca massa dan neraca muatan untuk larutan apa pun, dan memakainya untuk memeriksa data analisis;
3. menyelesaikan masalah kesetimbangan ganda dengan metode sistematis: reaksi, ungkapan *K*, neraca, hitung persamaan, pendekatan, uji;
4. menghitung kelarutan garam yang anionnya basa atau kationnya membentuk kompleks, sebagai fungsi pH dan konsentrasi ligan;
5. menghitung pH larutan penyangga dengan persamaan Henderson–Hasselbalch, menguji kapan persamaan itu gagal, dan menghitung perubahan pH bila asam atau basa ditambahkan;
6. menghitung kapasitas penyangga dan merancang resep penyangga dengan pH dan konsentrasi tertentu;
7. menghitung pH larutan asam poliprotik, basanya, dan bentuk amfoternya (NaHA);
8. menghitung fraksi α setiap spesies dan membaca diagram spesiasi serta diagram logaritma konsentrasi;
9. menjelaskan sifat asam–basa asam amino, titik isoelektrik, dan pemilihan penyangga biologis;
10. menyusun persamaan induk dari neraca muatan dan menyelesaikannya dengan lembar kerja atau program sederhana.
:::

::: {.mat}
**Prasyarat**

Seluruh Bab 4, terutama tetapan kesetimbangan dan aljabarnya (subbab 4.2–4.3), kelarutan (subbab 4.4–4.5), asam–basa lemah dan pasangan konjugat (subbab 4.8–4.9), kompleks (subbab 4.10), dan diagram tangga (subbab 4.11). Tetapan diambil dari Lampiran B, C, dan D pada 25 °C dengan *K*w = 1,0 × 10⁻¹⁴. Aktivitas diabaikan kecuali disebut lain; akibat mengabaikannya dibahas di akhir subbab 5.6.
:::

::: {.strategi}
**Jalur baca · 5.2, 5.6, 5.10**

Ketika sebagian asam asetat melepaskan proton, jumlah molekul CH₃COOH berkurang sebanyak jumlah ion CH₃COO⁻ yang terbentuk. Jadi, sebelum tahu berapa banyak yang terurai, kita sudah tahu apa yang tetap. Di subbab 5.2 kita menggunakan kekekalan jumlah setiap komponen dan keseimbangan muatan untuk menyusun persamaan ketika beberapa reaksi berlangsung bersamaan. Kedua neraca ini membantu kita memahami larutan penyangga di subbab 5.6 dan membaca perubahan komposisi larutan terhadap pH pada diagram spesiasi di subbab 5.10.

**Cek setelah contoh.** Jumlahkan fraksi semua bentuk dari satu komponen. Jika hasilnya jauh dari satu, periksa apakah ada bentuk yang terlewat atau ada fraksi yang dihitung dengan penyebut berbeda.
:::

## 5.1 Mengapa satu persamaan tidak cukup

Berapa banyak kalsium karbonat yang dapat larut dalam air murni? Dengan cara paling sederhana dari Bab 4, kita menulis reaksi CaCO₃(s) ⇌ Ca²⁺ + CO₃²⁻. Karena setiap satuan rumus melepaskan satu ion dari masing-masing jenis, tampak wajar untuk menuliskan [Ca²⁺] = [CO₃²⁻] = *s*, dan bila kedua konsentrasi itu dimasukkan ke ungkapan hasil kali kelarutan, kita memperoleh $s = \sqrt{K_\text{sp}}$.

Langkah tadi diam-diam menyamakan jumlah ion yang dilepaskan kristal dengan jumlah ion bebas pada kesetimbangan. Untuk karbonat, ini berarti kita menganggap setiap ion yang dilepaskan **tetap** berupa CO₃²⁻.

Anggapan itu perlu diperiksa, karena ion karbonat dapat menerima proton dari air. Bila hal ini terjadi, atom karbon yang semula berada dalam CO₃²⁻ kini berada dalam HCO₃⁻, sedangkan ion Ca²⁺ yang dilepaskan bersamanya tetap berada di dalam larutan sebagai Ca²⁺.

$$\text{CO}_3^{2-} + \text{H}_2\text{O} \rightleftharpoons \text{HCO}_3^- + \text{OH}^- \qquad K_\text{b1} = \frac{K_\text{w}}{K_\text{a2}} = 2{,}1 \times 10^{-4}$$

Seandainya sepuluh satuan rumus CaCO₃ larut, larutan menerima sepuluh ion kalsium dan sepuluh atom karbon. Jika tiga ion karbonat kemudian menerima proton, kita masih memiliki sepuluh atom karbon, tetapi hanya tujuh yang tersisa dalam bentuk CO₃²⁻. Tiga lainnya kini berada dalam HCO₃⁻. Angka-angka ini hanya ilustrasi untuk membedakan **jumlah karbon terlarut** dari **jumlah karbonat bebas**.

Perbedaan itu menentukan berapa banyak padatan yang dapat larut, karena hanya CO₃²⁻ bebas yang masuk ke hasil kali [Ca²⁺][CO₃²⁻]. Ketika sebagian karbonat berubah menjadi bikarbonat, hasil kali itu turun di bawah *K*sp, sehingga padatan yang masih ada akan larut lagi. Pelarutan tambahan ini memasok karbonat baru, yang sebagian juga menerima proton dari air. Karena kedua reaksi saling terkait melalui CO₃²⁻, keadaan akhir harus memenuhi kedua kesetimbangan sekaligus.

Sebelum menyelesaikan seluruh sistem, kita dapat menaksir seberapa jauh reaksi kedua berlangsung. Hasil hitungan paling sederhana kita pakai sebagai dugaan awal, lalu kita periksa apakah dugaan itu cocok dengan sifat ion karbonat.

::: {.contoh}
**Contoh 5.1 · Memeriksa jawaban "satu persamaan" untuk CaCO₃**

Hitung kelarutan CaCO₃ dalam air murni dengan mengabaikan reaksi karbonat dengan air, lalu periksa apakah anggapan itu masuk akal. *K*sp = 4,5 × 10⁻⁹; p*K*a₂ H₂CO₃ = 10,329.

**Perkiraan.** Jika karbonat tidak bereaksi lebih lanjut, setiap satuan CaCO₃ yang larut menghasilkan satu ion Ca²⁺ dan satu ion CO₃²⁻, sehingga kelarutannya adalah akar dari hasil kali kelarutan, $\sqrt{4{,}5 \times 10^{-9}}$ sekitar $\sqrt{45} \times 10^{-5} \approx 7 \times 10^{-5}$ M.

**Penyelesaian.** Bila semua karbonat tetap sebagai ion bebas, hasil kali konsentrasinya *s*², dan pada keadaan jenuh $s=\sqrt{4{,}5\times10^{-9}}=6{,}7\times10^{-5}$ M. Nilai ini kita pakai sebagai konsentrasi awal karbonat, *F*, untuk menguji seberapa jauh karbonat bereaksi dengan air.

Ketika CO₃²⁻ menerima satu proton, terbentuk HCO₃⁻, sehingga asam konjugatnya ialah HCO₃⁻ dengan tetapan *K*a₂. Dari $K_\mathrm{b1}=K_\mathrm{w}/K_\mathrm{a2}$ kita memperoleh $10^{-14}/10^{-10{,}329}=2{,}13\times10^{-4}$. Jika hanya sedikit karbonat yang bereaksi, perbandingan berikut harus jauh lebih kecil dari satu.

$$\frac{K_\text{b1}}{F} = \frac{2{,}1 \times 10^{-4}}{6{,}7 \times 10^{-5}} = 3{,}2$$

Perbandingan ini justru lebih besar dari satu, jadi anggapan kita jelas gagal. Untuk melihat seberapa jauh, misalkan bagian karbonat yang menerima proton adalah *f*. Dalam uji sederhana ini [HCO₃⁻] dan [OH⁻] masing-masing menjadi *fF*, sedangkan [CO₃²⁻] tinggal (1 − *f*)*F*, sehingga $K_\mathrm{b1}/F=f^2/(1-f)$. Nilai 3,2 memberi *f* sekitar 0,80: bila jumlah karbonat ditahan pada nilai dugaan awal, sekitar empat perlimanya akan berubah menjadi bikarbonat.

**Memahami hasil.** Begitu [CO₃²⁻] turun, hasil kali [Ca²⁺][CO₃²⁻] menjadi lebih kecil daripada *K*sp, sehingga padatan yang masih tersedia larut lagi dan jumlah karbonat total ikut berubah. Karena itu, angka 80 % tadi hanya berlaku untuk uji awal. Ketika pelarutan dan hidrolisis dihitung bersama dalam Contoh 5.3, kita akan mendapatkan kelarutan yang lebih besar dan persentase yang berbeda.
:::

### Tanda-tanda bahwa satu persamaan tidak cukup

Contoh itu membantu kita menyusun daftar tanda bahaya. Satu persamaan biasanya **tidak** cukup bila:

- **anion garam sukar larut adalah basa** (karbonat, fosfat, sulfida, oksalat, fluorida, hidroksida) dan pH tidak dikendalikan, atau larutan bersifat asam;
- **kation dapat membentuk kompleks** dengan sesuatu yang ada di larutan, termasuk dengan anion garamnya sendiri atau dengan OH⁻;
- **dua asam atau basa** berada bersama, atau satu asam melepas proton dalam beberapa tahap dengan *K*a yang tidak terpaut jauh;
- **konsentrasi sangat kecil**, sehingga sumbangan air (10⁻⁷ M H⁺ dan OH⁻) sebanding dengan sumbangan zat terlarut;
- hasil hitungan **melanggar akal sehat**: larutan asam dengan pH di atas 7, konsentrasi negatif, atau spesies yang "dianggap kecil" ternyata lebih besar dari yang lain.

Pada semua kasus itu kita memerlukan cara yang memasukkan setiap reaksi tanpa pilih kasih. Selain ungkapan tetapan kesetimbangan, cara itu memerlukan dua jenis persamaan lain yang tidak bergantung pada nilai tetapan, yaitu neraca massa dan neraca muatan.

::: {.kuis}
**Kuis cepat 5.1**

Untuk setiap garam berikut, nyatakan apakah perhitungan kelarutan dengan $K_\text{sp}$ saja (dalam air murni) kemungkinan besar memadai: (a) AgCl; (b) Ag₂CO₃; (c) BaSO₄; (d) Ag₃PO₄. Beri alasan singkat.
:::

## 5.2 Neraca massa dan neraca muatan

### Neraca massa

**Neraca massa** menyatakan kekekalan atom: jumlah suatu unsur atau gugus yang dimasukkan ke larutan sama dengan jumlah semua bentuk tempat unsur atau gugus itu berada di dalam larutan. Kita sudah memakainya di Bab 4 untuk asam asetat, $c_\text{HOAc} = [\text{HOAc}] + [\text{OAc}^-]$. Untuk asam fosfat dengan konsentrasi analitis *F*:

$$F = [\text{H}_3\text{PO}_4] + [\text{H}_2\text{PO}_4^-] + [\text{HPO}_4^{2-}] + [\text{PO}_4^{3-}]$$

Bila sumber suatu unsur adalah padatan yang melarut, neraca massa ditulis dari **stoikiometri pelarutan**. Untuk CaCO₃ yang larut dalam air, setiap Ca²⁺ yang masuk ke larutan disertai tepat satu atom karbon, apa pun bentuk karbon itu kemudian, sehingga

$$[\text{Ca}^{2+}] = [\text{CO}_3^{2-}] + [\text{HCO}_3^-] + [\text{H}_2\text{CO}_3] \qquad \text{(5.1)}$$

Untuk Ag₂S yang larut, setiap atom belerang disertai dua ion perak, sehingga $[\text{Ag}^+] = 2([\text{S}^{2-}] + [\text{HS}^-] + [\text{H}_2\text{S}])$. Perhatikan letak faktor 2: karena perak dua kali lebih banyak, jumlah spesies belerang harus dikalikan 2 agar sama dengan perak. Salah meletakkan faktor ini adalah kesalahan neraca massa yang paling sering.

### Neraca muatan

Larutan selalu **netral secara listrik**: jumlah muatan positif dalam satu liter sama dengan jumlah muatan negatifnya. Seandainya tidak, gaya listrik yang sangat besar akan segera memindahkan ion sampai larutan netral kembali. Dalam bentuk persamaan:

$$\sum_i z_i[\text{C}_i] = \sum_j |z_j|[\text{A}_j] \qquad \text{(5.2)}$$

dengan C kation dan A anion. Setiap konsentrasi **dikalikan besar muatannya**, karena yang dihitung adalah mol muatan, bukan mol ion. Larutan 0,010 M Na₂SO₄ mengandung 0,020 mol muatan positif dan 0,020 mol muatan negatif per liter: $[\text{Na}^+] = 2[\text{SO}_4^{2-}]$, bukan $[\text{Na}^+] = [\text{SO}_4^{2-}]$.

Untuk CaCO₃ dalam air:

$$2[\text{Ca}^{2+}] + [\text{H}^+] = 2[\text{CO}_3^{2-}] + [\text{HCO}_3^-] + [\text{OH}^-]$$

Dua kesalahan umum perlu dihindari. Pertama, **H⁺ dan OH⁻ dari air selalu ada**, sehingga keduanya selalu masuk neraca muatan, sekecil apa pun konsentrasinya. Kedua, spesies yang **tidak bermuatan** (H₂CO₃, NH₃, HOAc) tidak masuk neraca muatan sama sekali, meskipun tetap masuk neraca massa.

::: {.awas}
**Awas saat memakai data aktivitas.** Neraca muatan menghitung banyaknya muatan dalam satu liter larutan, dan satu milimol Ca²⁺ tetap membawa dua milimol muatan positif berapa pun koefisien aktivitasnya. Karena itu, neraca muatan selalu ditulis dengan konsentrasi, bukan aktivitas, dan harus memuat setiap ion, termasuk ion penonton seperti Na⁺ dari NaOH atau Cl⁻ dari HCl yang tidak tampak dalam persamaan ion neto.
:::

### Neraca sebagai alat pemeriksa data

Neraca muatan tidak hanya dipakai untuk menghitung; laboratorium air memakainya setiap hari untuk **memeriksa** hasil analisis. Kation dan anion utama air alam diukur dengan metode yang berbeda-beda (titrasi, kromatografi ion, spektrometri), sehingga neraca muatan menjadi pemeriksaan silang yang bebas. Bila semua pengukuran benar, jumlah miliekuivalen kation harus sama dengan jumlah miliekuivalen anion; selisih yang besar berarti ada ion yang terlewat atau ada pengukuran yang salah.

::: {.contoh}
**Contoh 5.2 · Neraca ion hasil analisis air sumur**

Hasil analisis air sumur (mg/L): Ca²⁺ 48,1; Mg²⁺ 14,6; Na⁺ 18,4; K⁺ 3,9; HCO₃⁻ 195; Cl⁻ 28,4; SO₄²⁻ 43,2; NO₃⁻ 6,2. Hitung galat neraca ion, $(\Sigma_\text{kat} - \Sigma_\text{an})/(\Sigma_\text{kat} + \Sigma_\text{an}) \times 100\%$, dan nilailah apakah data dapat diterima. Untuk jumlah anion antara 3 dan 10 meq/L, kriteria penerimaan yang lazim adalah ± 2 %.

**Rencana.** Semua kadar perlu dinyatakan dalam satuan muatan yang sama. Massa molar Ca, 40,078 g/mol, dapat juga ditulis 40,078 mg/mmol, sehingga 48,1 mg Ca²⁺ per liter setara dengan 48,1/40,078 = 1,200 mmol/L. Karena setiap ion Ca²⁺ membawa dua muatan positif, sumbangannya 2 × 1,200 = 2,400 meq/L. Untuk ion bermuatan tunggal, angka dalam mmol/L langsung sama dengan angka dalam meq/L.

**Perkiraan.** Kation terbesar adalah Ca²⁺, sekitar 2,4 meq/L, dan anion terbesar HCO₃⁻, sekitar 195/61 ≈ 3,2 meq/L. Dengan menambahkan ion-ion yang lebih kecil, jumlah kation mestinya sekitar 4,5 meq/L dan anion sekitar 5 meq/L. Dari sini kita sudah dapat menduga bahwa neraca ini meleset beberapa persen, bukan mendekati nol.

**Penyelesaian.** Sumbangan tiap ion dihitung seperti pada Ca²⁺, lalu muatan positif dan negatif dijumlahkan secara terpisah. Karena angka di kolom meq/L sudah memperhitungkan besar muatan ion, kedua kolom itu dapat langsung dibandingkan.

| Ion | mg/L | *M* (g/mol) | meq/L | Ion | mg/L | *M* (g/mol) | meq/L |
|---|---|---|---|---|---|---|---|
| Ca²⁺ | 48,1 | 40,078 | 2,400 | HCO₃⁻ | 195 | 61,017 | 3,196 |
| Mg²⁺ | 14,6 | 24,305 | 1,201 | Cl⁻ | 28,4 | 35,45 | 0,801 |
| Na⁺ | 18,4 | 22,990 | 0,800 | SO₄²⁻ | 43,2 | 96,06 | 0,899 |
| K⁺ | 3,9 | 39,098 | 0,100 | NO₃⁻ | 6,2 | 62,004 | 0,100 |
| **Jumlah** | | | **4,502** | **Jumlah** | | | **4,996** |

Jumlah dihitung sebelum pembulatan tiap baris. Galat = (4,502 − 4,996)/(4,502 + 4,996) × 100 % = −5,2 %.

**Memahami hasil.** Tanda negatif menunjukkan bahwa muatan negatif yang tercatat lebih besar sekitar 0,5 meq/L. Galat −5,2 % jauh melampaui batas ±2 %, sehingga data ini belum dapat diterima dan perlu diperiksa. Mulailah dari satuan, faktor muatan, dan kemungkinan ada ion yang belum dicatat. Jika semuanya sesuai, lihat kembali dua penyumbang terbesar. Basa lain yang ikut tertitrasi dapat membuat taksiran bikarbonat terlalu tinggi. Sebaliknya, bila CaCO₃ mengendap di botol sebelum pengukuran kalsium terlarut, hasil untuk Ca²⁺ bisa terlalu rendah. Kedua kejadian itu memberi tanda galat yang sama, sehingga kita memerlukan pemeriksaan tambahan untuk membedakannya.
:::

::: {.kuis}
**Kuis cepat 5.2**

Tuliskan neraca massa dan neraca muatan untuk (a) larutan 0,050 M NH₄Cl; (b) larutan jenuh Ag₂CO₃ dalam air.
:::

## 5.3 Metode sistematis langkah demi langkah

Sekarang kita mempunyai tiga jenis persamaan, yaitu ungkapan tetapan kesetimbangan, neraca massa, dan neraca muatan. **Metode sistematis** menggabungkan ketiganya menurut urutan tetap sehingga tidak ada reaksi yang terlupa:

1. **Tulis semua reaksi** yang relevan, termasuk autoionisasi air.
2. **Tulis ungkapan tetapan** untuk setiap reaksi.
3. **Tulis neraca massa** untuk setiap unsur atau gugus yang dimasukkan.
4. **Tulis neraca muatan.**
5. **Hitung**: jumlah persamaan bebas harus sama dengan jumlah konsentrasi yang tidak diketahui. Bila kurang, ada reaksi atau neraca yang terlupa.
6. **Selesaikan**, baik dengan pendekatan yang kemudian diuji maupun dengan komputer.

Langkah 5 sering diremehkan, padahal langkah inilah jaring pengaman terbaik: ia memastikan masalahnya memang dapat diselesaikan sebelum kita menghabiskan waktu untuk aljabarnya.

::: {.inti}
**Inti metode sistematis.** Kimia menentukan *persamaan apa* yang ditulis (reaksi mana yang ada, sistem tertutup atau terbuka, ion mana yang ikut); matematika hanya menentukan *bagaimana* persamaan itu diselesaikan. Jumlah persamaan bebas harus sama dengan jumlah konsentrasi yang tidak diketahui. Setiap pendekatan dicatat, lalu diuji dengan hasil akhirnya.
:::

Mengapa tidak selalu langsung memakai komputer? Karena langkah 1–5 adalah bagian *kimia*-nya, yaitu memilih reaksi mana yang ada dan mana yang dapat diabaikan, sedangkan komputer hanya mengerjakan aljabarnya. Analis yang terbiasa dengan metode ini juga cepat melihat pendekatan yang aman, misalnya bahwa [H₂CO₃] dapat diabaikan pada larutan basa, sehingga sistem enam persamaan menyusut menjadi dua atau tiga.

::: {.contoh}
**Contoh 5.3 · Kelarutan CaCO₃ dengan metode sistematis**

Hitung kelarutan CaCO₃ dalam air murni dan pH larutan jenuhnya. Anggap larutan tertutup (tidak bertukar CO₂ dengan udara). *K*sp = 4,5 × 10⁻⁹; p*K*a₁ = 6,351 dan p*K*a₂ = 10,329.

**Perkiraan.** Karbonat menerima proton dari air sehingga larutan menjadi basa, sekitar pH 10. Karena konsentrasi karbonat bebas turun, lebih banyak padatan dapat larut; dari Contoh 5.1 kita menduga kelarutannya beberapa kali 10⁻⁴ M, lebih besar daripada 6,7 × 10⁻⁵ M.

**Penyelesaian.** *Langkah 1–2.* Reaksi dan tetapannya:

$$\begin{aligned}
\text{CaCO}_3(s) &\rightleftharpoons \text{Ca}^{2+} + \text{CO}_3^{2-} & K_\text{sp} &= [\text{Ca}^{2+}][\text{CO}_3^{2-}] = 4{,}5 \times 10^{-9}\\
\text{CO}_3^{2-} + \text{H}_2\text{O} &\rightleftharpoons \text{HCO}_3^- + \text{OH}^- & K_\text{b1} &= 2{,}1 \times 10^{-4}\\
\text{HCO}_3^- + \text{H}_2\text{O} &\rightleftharpoons \text{H}_2\text{CO}_3 + \text{OH}^- & K_\text{b2} &= 2{,}2 \times 10^{-8}\\
\text{H}_2\text{O} &\rightleftharpoons \text{H}^+ + \text{OH}^- & K_\text{w} &= 1{,}0 \times 10^{-14}
\end{aligned}$$

*Langkah 3.* Neraca massa: persamaan (5.1). *Langkah 4.* Neraca muatan: $2[\text{Ca}^{2+}] + [\text{H}^+] = 2[\text{CO}_3^{2-}] + [\text{HCO}_3^-] + [\text{OH}^-]$.

*Langkah 5.* Ada enam konsentrasi yang tidak diketahui: [Ca²⁺], [CO₃²⁻], [HCO₃⁻], [H₂CO₃], [H⁺], dan [OH⁻]. Persamaannya juga enam: empat ungkapan tetapan, satu neraca massa, dan satu neraca muatan. Jadi masalah ini dapat diselesaikan.

*Langkah 6.* Sebut *s* jumlah mol CaCO₃ yang larut per liter. Seluruh kalsium terlarut kita anggap berupa Ca²⁺, sedangkan karbonnya terbagi di antara tiga bentuk. Untuk menaksir bagian yang masih berupa CO₃²⁻, kita pilih satu pH percobaan dan menulis $h=[\mathrm{H}^+]$. Dari kedua tetapan asam, untuk setiap satu bagian CO₃²⁻ terdapat $h/K_{\mathrm{a2}}$ bagian HCO₃⁻ dan $h^2/(K_{\mathrm{a1}}K_{\mathrm{a2}})$ bagian H₂CO₃. Di sini H₂CO₃ mencakup CO₂ terlarut dan asam karbonat, sesuai dengan p*K*a₁ = 6,351.

Fraksi CO₃²⁻ diperoleh dengan membagi satu bagian itu dengan jumlah seluruh bagian:

$$\alpha_2=\frac{1}{1+h/K_{\mathrm{a2}}+h^2/(K_{\mathrm{a1}}K_{\mathrm{a2}})}.$$

Dengan demikian [CO₃²⁻] = α₂*s*, dan pada keadaan jenuh $K_\mathrm{sp}=s(\alpha_2s)$, sehingga $s=\sqrt{K_\mathrm{sp}/\alpha_2}$. Persamaan ini memberi *s* untuk setiap pH percobaan, tetapi pH yang benar hanyalah pH yang juga memenuhi neraca muatan.

Misalnya, pada pH 9,90 diperoleh α₂ = 0,2713 dan *s* = 1,288 × 10⁻⁴ M. Bila semua konsentrasi dimasukkan ke neraca muatan, muatan positif melebihi muatan negatif sebesar 1,44 × 10⁻⁵ mol muatan/L. Pada pH 10,00 selisihnya berbalik tanda menjadi −1,91 × 10⁻⁵ mol muatan/L, sehingga pasti ada pH di antara kedua nilai itu yang membuat selisihnya nol. Dengan mempersempit selang tersebut seperti di subbab 5.13, kita memperoleh pH 9,9442 sebelum pembulatan.

$$\text{pH} = 9{,}94 \qquad s = 1{,}24 \times 10^{-4}\ \text{M} \qquad (12{,}4\ \text{mg CaCO}_3\text{/L})$$

Pada pH itu, sekitar 70,8 % karbon terlarut berada sebagai HCO₃⁻, 29,2 % sebagai CO₃²⁻, dan 0,02 % sebagai H₂CO₃ (masing-masing dibulatkan secara terpisah).

**Memahami hasil.** Jawabannya dapat dicek langsung. Konsentrasi CO₃²⁻ bebas hanya 0,292 × 1,24 × 10⁻⁴ = 3,62 × 10⁻⁵ M; bila dikalikan dengan [Ca²⁺] = 1,24 × 10⁻⁴ M, kita memperoleh kembali 4,49 × 10⁻⁹, sesuai dengan *K*sp dalam batas pembulatan. Kelarutan totalnya 1,85 kali dugaan awal, karena sebagian besar karbonat yang larut segera berubah menjadi bikarbonat.

Hasil ini hanya berlaku untuk larutan tertutup. Air yang bersentuhan dengan udara melarutkan CO₂, sehingga larutan menjadi lebih asam dan kelarutan CaCO₃ naik beberapa kali lipat lagi. Itulah sebabnya air hujan yang mengandung CO₂ dapat melarutkan batu kapur dan membentuk gua, dan itulah pula asal kesadahan air sumur di daerah kapur.
:::

![Gambar 5.1 Kelarutan CaCO₃ menurut tiga model (kiri): perhitungan satu persamaan, metode sistematis dalam wadah tertutup (Contoh 5.3), dan larutan terbuka ke udara (Otak-atik). Kanan: sebaran karbon terlarut pada larutan jenuh tertutup, pH 9,94; sebagian besar karbonat yang melarut berubah menjadi HCO₃⁻.](fig/caco3.png)

::: {.otak}
**Otak-atik: bila CO₂ udara ikut bermain**

Misalkan air bersentuhan dengan udara yang tekanan parsial CO₂-nya tetap 4,2 × 10⁻⁴ atm. Pada kesetimbangan, hukum Henry memberi konsentrasi CO₂ terlarut sebesar (0,034 mol L⁻¹ atm⁻¹)(4,2 × 10⁻⁴ atm) = 1,43 × 10⁻⁵ M. Jika sebagian CO₂ berubah menjadi HCO₃⁻, CO₂ tambahan masuk dari udara untuk menggantinya. Karena karbon terlarut kini berasal dari dua sumber, kadar karbon total tidak lagi sama dengan [Ca²⁺], dan neraca massa (5.1) diganti oleh syarat [CO₂(aq)] tetap.

Untuk setiap dugaan *h*, hitung [HCO₃⁻] = *K*a₁[CO₂(aq)]/*h*, kemudian [CO₃²⁻] = *K*a₂[HCO₃⁻]/*h*. Gunakan *K*sp untuk mencari [Ca²⁺], lalu periksa neraca muatan seperti sebelumnya. Hasilnya pH 8,22 dan [Ca²⁺] = 5,41 × 10⁻⁴ M, setara dengan 54 mg CaCO₃/L. Jadi, hanya dengan membuka wadah dan menunggu sampai setimbang, kelarutan dalam model ini naik lebih dari empat kali lipat.
:::

### Pendekatan yang mempercepat dan cara mengujinya

Metode sistematis tidak melarang pendekatan; ia justru membuat setiap pendekatan **dapat diuji**. Polanya selalu sama:

1. Tebak spesies mana yang kecil berdasarkan kimia (asam atau basa? spesies mana dominan menurut diagram tangga?).
2. Hapus spesies kecil itu dari neraca, selesaikan sistem yang lebih sederhana.
3. Hitung kembali spesies yang dihapus dengan nilai yang diperoleh. Bila memang kecil (misalnya kurang dari 5 % spesies lain dalam persamaan yang sama), pendekatan diterima; bila tidak, ulangi tanpa menghapusnya.

::: {.contoh}
**Contoh 5.4 · Kelarutan Mg(OH)₂: kapan air boleh diabaikan**

Hitung kelarutan Mg(OH)₂ dalam air murni dan pH larutan jenuhnya, dengan metode sistematis. *K*sp = 7,1 × 10⁻¹².

**Perkiraan.** Garam tipe MX₂: $s \approx (K_\text{sp}/4)^{1/3} = (1{,}8 \times 10^{-12})^{1/3} \approx 1 \times 10^{-4}$ M; [OH⁻] sekitar 2 × 10⁻⁴ M, pH sekitar 10,3.

**Penyelesaian.** Setiap satuan rumus Mg(OH)₂ yang larut menghasilkan dua ion OH⁻ melalui reaksi Mg(OH)₂(s) ⇌ Mg²⁺ + 2OH⁻. Air juga menyumbang OH⁻ melalui reaksi H₂O ⇌ H⁺ + OH⁻, sehingga untuk sementara kedua sumber kita perhitungkan.

Ada tiga konsentrasi yang perlu ditentukan, yaitu [Mg²⁺], [OH⁻], dan [H⁺]. Kedua reaksi tadi memberi dua persamaan melalui *K*sp dan *K*w, dan persamaan ketiga berasal dari neraca muatan. Setiap ion Mg²⁺ membawa dua muatan positif dan H⁺ membawa satu, sedangkan seluruh muatan positif itu diimbangi oleh OH⁻, sehingga $2[\text{Mg}^{2+}] + [\text{H}^+] = [\text{OH}^-]$. Neraca massa tidak memberi persamaan bebas tambahan di sini: karena OH⁻ juga berasal dari air, satu-satunya hubungan stoikiometri yang tersisa sudah tercakup dalam neraca muatan.

*Pendekatan:* Larutan ini tentu cukup basa sehingga [H⁺] ≪ 2[Mg²⁺]. Jika dugaan itu benar, neraca muatan menyederhana menjadi [OH⁻] = 2[Mg²⁺] = 2*s*, dan substitusi ke ungkapan hasil kali kelarutan memberi $s(2s)^2 = K_\text{sp}$.

$$s = \left(\frac{7{,}1 \times 10^{-12}}{4}\right)^{1/3} = 1{,}21 \times 10^{-4}\ \text{M}$$

Dari kelarutan ini kita memperoleh [OH⁻] = 2,42 × 10⁻⁴ M dan pH 10,38. *Uji:* Pada pH itu, [H⁺] = 4,1 × 10⁻¹¹ M, sekitar enam juta kali lebih kecil daripada 2[Mg²⁺], sehingga mengabaikan [H⁺] dalam neraca muatan praktis tidak mengubah hasil.

**Memahami hasil.** Hasilnya sama dengan cara singkat di Bab 4, tetapi kini kita juga dapat **membuktikan** mengapa cara singkat itu sah, cukup dengan membandingkan dua suku pada neraca muatan. Bandingkan dengan HCl 1,0 × 10⁻⁸ M di Bab 4 (subbab 4.7), ketika langkah uji yang sama menunjukkan bahwa air *tidak* boleh diabaikan dan [H⁺] = 1,05 × 10⁻⁷ M, bukan 10⁻⁸ M. Kita juga mengabaikan pembentukan MgOH⁺; untuk perhitungan yang lebih teliti, kompleks hidrokso itu masuk sebagai reaksi tambahan, dan metode sistematis menampungnya tanpa perubahan cara.
:::

::: {.kuis}
**Kuis cepat 5.3**

Untuk larutan jenuh CaF₂ dalam air murni: (a) tuliskan semua reaksi; (b) hitung jumlah tak diketahui dan jumlah persamaan; (c) dengan *K*sp = 3,9 × 10⁻¹¹ dan p*K*a HF = 3,17, apakah protonasi F⁻ dapat diabaikan? Uji dengan *K*b/*F*.
:::
