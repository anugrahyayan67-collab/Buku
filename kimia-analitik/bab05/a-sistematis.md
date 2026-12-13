# Bab 5 Kesetimbangan Ganda dan Larutan Penyangga

Tuangkan 10 mL HCl 1 M ke dalam satu liter air murni, dan pH turun dari 7 ke 2: konsentrasi H⁺ naik seratus ribu kali. Tuangkan asam yang sama ke dalam satu liter darah, dan pH hampir tidak bergeser. Darah menjaga pH-nya di antara 7,35 dan 7,45; di luar rentang sempit itu enzim mulai kehilangan bentuknya, dan pH di bawah 6,8 atau di atas 7,8 sudah mengancam nyawa. Penjaga utamanya adalah pasangan asam karbonat–bikarbonat.

Di sinilah teka-tekinya. Bab ini akan menunjukkan bahwa sebuah penyangga bekerja paling baik ketika pH sama dengan p*K*a pasangannya. Pasangan CO₂–HCO₃⁻ dalam darah mempunyai p*K*a sekitar 6,1, satu setengah satuan di bawah pH darah. Pada pH 7,4 hampir semua karbon berupa HCO₃⁻: perbandingannya sekitar 20 banding 1. Menurut hitungan yang akan kita pelajari, penyangga semacam itu seharusnya lemah sekali terhadap asam. Seandainya darah adalah tabung reaksi tertutup, 10 mmol asam per liter akan menurunkan pH-nya dari 7,40 ke sekitar 6,2, angka yang mematikan. Kenyataannya, tubuh dapat menahan beban asam seperti itu dengan perubahan pH hanya beberapa persepuluh satuan. Di mana letak kekeliruan hitungan itu?

Untuk menjawabnya kita perlu melihat lebih dari satu kesetimbangan sekaligus. Di Bab 4 setiap soal hampir selalu berisi satu reaksi utama: satu asam lemah, satu garam sukar larut, atau satu kompleks. Larutan nyata jarang sesederhana itu. Garam karbonat yang melarut segera bereaksi dengan air; ion logam yang mengendap juga diikat ligan; asam fosfat melepas proton dalam tiga tahap yang saling memengaruhi. Begitu dua atau lebih kesetimbangan berbagi satu spesies, jawaban dari "satu persamaan" bisa meleset jauh, kadang lebih dari dua kali lipat.

Bab ini membangun cara yang tidak pernah gagal: tulis semua reaksi, tulis neraca massa dan neraca muatan, hitung jumlah persamaan, lalu selesaikan, dengan pendekatan yang diuji atau dengan komputer (subbab 5.1–5.3). Dengan cara itu kita membahas kelarutan yang dipengaruhi pH dan ligan (subbab 5.4–5.5), larutan penyangga dan kapasitasnya (subbab 5.6–5.7), asam poliprotik dan spesies amfoter (subbab 5.8–5.9), lalu alat untuk "melihat" seluruh sistem sekaligus: fraksi α, diagram spesiasi, dan diagram logaritma konsentrasi (subbab 5.10–5.11). Bab ditutup dengan asam amino dan penyangga biologis (subbab 5.12) serta penyelesaian kesetimbangan dengan komputer (subbab 5.13). Hampir semua bab sesudahnya, dari analisis kualitatif sampai kromatografi, berdiri di atas alat-alat ini.

::: {.kuis}
**Pertanyaan pembuka**

1. Kalsium karbonat mempunyai *K*sp = 4,5 × 10⁻⁹. Apakah kelarutannya dalam air murni sama dengan $\sqrt{K_\text{sp}}$? Jika tidak, lebih besar atau lebih kecil?
2. Mengapa gigi lebih cepat rusak oleh minuman asam, padahal email gigi "tidak larut dalam air"?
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

Bab ini menjawab satu pertanyaan: bagaimana menghitung larutan yang di dalamnya beberapa kesetimbangan berjalan bersamaan? Kuncinya ada di subbab 5.2, tempat kita menulis neraca massa dan neraca muatan, yaitu dua aturan yang tetap berlaku seberapa pun rumit reaksinya. Subbab 5.6 memakai keduanya untuk larutan penyangga, dan subbab 5.10 untuk fraksi dan diagram spesiasi yang merangkum seluruh sistem dalam satu gambar.

**Cek setelah contoh.** Jumlahkan fraksi semua bentuk zat yang kamu hitung; bila hasilnya tidak satu, ada spesies yang terlupa atau pendekatan yang tidak sah, dan neraca muatan adalah tempat pertama untuk memeriksanya.
:::

## 5.1 Mengapa satu persamaan tidak cukup

Mari mulai dengan soal yang tampaknya sudah kita kuasai: berapa kelarutan kalsium karbonat dalam air murni? Di Bab 4 kita akan menulis CaCO₃(s) ⇌ Ca²⁺ + CO₃²⁻, memisalkan [Ca²⁺] = [CO₃²⁻] = *s*, dan memperoleh $s = \sqrt{K_\text{sp}}$. Perhitungan itu memuat anggapan diam-diam: ion karbonat yang dilepas padatan **tetap** sebagai CO₃²⁻.

Benarkah begitu? Ion karbonat adalah basa yang cukup kuat. Begitu ia berada di dalam air, ia menarik proton:

$$\text{CO}_3^{2-} + \text{H}_2\text{O} \rightleftharpoons \text{HCO}_3^- + \text{OH}^- \qquad K_\text{b1} = \frac{K_\text{w}}{K_\text{a2}} = 2{,}1 \times 10^{-4}$$

Sekarang ada dua kesetimbangan yang berbagi satu spesies, CO₃²⁻. Setiap ion karbonat yang diubah menjadi HCO₃⁻ menurunkan [CO₃²⁻], sehingga hasil kali [Ca²⁺][CO₃²⁻] turun di bawah *K*sp, dan padatan melarut lagi untuk mengembalikannya (asas Le Châtelier). Reaksi kedua "menarik" reaksi pertama. Hasil akhirnya hanya dapat ditemukan dengan menyelesaikan keduanya **bersama-sama**.

Pertanyaan yang wajar: bukankah pengaruh semacam itu biasanya kecil? Kadang ya, kadang tidak, dan kita tidak dapat mengetahuinya sebelum memeriksa. Itulah pokok subbab ini: belajar mengenali kapan satu persamaan cukup dan kapan tidak.

::: {.contoh}
**Contoh 5.1 · Memeriksa jawaban "satu persamaan" untuk CaCO₃**

Hitung kelarutan CaCO₃ dalam air murni dengan mengabaikan reaksi karbonat dengan air, lalu periksa apakah anggapan itu masuk akal. *K*sp = 4,5 × 10⁻⁹; p*K*a₂ H₂CO₃ = 10,329.

**Perkiraan.** $\sqrt{4{,}5 \times 10^{-9}}$ sekitar $\sqrt{45} \times 10^{-5} \approx 7 \times 10^{-5}$ M.

**Penyelesaian.** Dengan satu persamaan, $s = \sqrt{4{,}5 \times 10^{-9}} = 6{,}7 \times 10^{-5}$ M. Sekarang uji: anggap larutan berisi CO₃²⁻ sebanyak itu, lalu tanyakan berapa bagian yang bereaksi dengan air. Untuk basa lemah dengan konsentrasi *F*, bagian yang terprotonasi kecil hanya bila $K_\text{b}/F \ll 1$ (subbab 4.8). Di sini

$$\frac{K_\text{b1}}{F} = \frac{2{,}1 \times 10^{-4}}{6{,}7 \times 10^{-5}} = 3{,}2$$

Angka ini lebih besar dari 1. Basa yang *K*b-nya lebih besar daripada konsentrasinya sendiri terprotonasi **sebagian besar**, bukan sedikit. Anggapan "karbonat tetap karbonat" gagal total.

**Memahami hasil.** Kita belum tahu jawaban yang benar, tetapi kita sudah tahu jawaban pertama salah, dan tahu arahnya: karena sebagian besar karbonat berubah menjadi HCO₃⁻, lebih banyak CaCO₃ harus melarut. Di subbab 5.3 akan kita peroleh *s* = 1,24 × 10⁻⁴ M, hampir dua kali jawaban satu persamaan. Uji sederhana ini (bandingkan tetapan reaksi samping dengan konsentrasi spesies) layak dijadikan kebiasaan setiap kali kita memakai *K*sp untuk garam dari asam lemah.
:::

### Tanda-tanda bahwa satu persamaan tidak cukup

Dari contoh itu kita dapat menyusun daftar tanda bahaya. Satu persamaan biasanya **tidak** cukup bila:

- **anion garam sukar larut adalah basa** (karbonat, fosfat, sulfida, oksalat, fluorida, hidroksida) dan pH tidak dikendalikan, atau larutan bersifat asam;
- **kation dapat membentuk kompleks** dengan sesuatu yang ada di larutan, termasuk dengan anion garamnya sendiri atau dengan OH⁻;
- **dua asam atau basa** berada bersama, atau satu asam melepas proton dalam beberapa tahap dengan *K*a yang tidak terpaut jauh;
- **konsentrasi sangat kecil**, sehingga sumbangan air (10⁻⁷ M H⁺ dan OH⁻) sebanding dengan sumbangan zat terlarut;
- hasil hitungan **melanggar akal sehat**: larutan asam dengan pH di atas 7, konsentrasi negatif, atau spesies yang "dianggap kecil" ternyata lebih besar dari yang lain.

Pada semua kasus itu kita memerlukan cara yang memasukkan setiap reaksi tanpa pilih kasih. Cara itu memerlukan dua persamaan yang tidak berasal dari tetapan kesetimbangan, yaitu neraca massa dan neraca muatan.

::: {.kuis}
**Kuis cepat 5.1**

Untuk setiap garam berikut, nyatakan apakah perhitungan kelarutan dengan $K_\text{sp}$ saja (dalam air murni) kemungkinan besar memadai: (a) AgCl; (b) Ag₂CO₃; (c) BaSO₄; (d) Ag₃PO₄. Beri alasan singkat.
:::

## 5.2 Neraca massa dan neraca muatan

### Neraca massa

**Neraca massa** menyatakan kekekalan atom: jumlah suatu unsur atau gugus yang dimasukkan ke larutan sama dengan jumlah semua bentuk yang ia ambil di dalam larutan. Kita sudah memakainya di Bab 4 untuk asam asetat, $c_\text{HOAc} = [\text{HOAc}] + [\text{OAc}^-]$. Untuk asam fosfat dengan konsentrasi analitis *F*:

$$F = [\text{H}_3\text{PO}_4] + [\text{H}_2\text{PO}_4^-] + [\text{HPO}_4^{2-}] + [\text{PO}_4^{3-}]$$

Bila sumber suatu unsur adalah padatan yang melarut, neraca massa ditulis dari **stoikiometri pelarutan**. Untuk CaCO₃ yang larut dalam air: setiap Ca²⁺ yang masuk larutan disertai tepat satu atom karbon, apa pun bentuknya, sehingga

$$[\text{Ca}^{2+}] = [\text{CO}_3^{2-}] + [\text{HCO}_3^-] + [\text{H}_2\text{CO}_3] \qquad \text{(5.1)}$$

Untuk Ag₂S yang larut, setiap atom belerang disertai dua ion perak, sehingga $[\text{Ag}^+] = 2([\text{S}^{2-}] + [\text{HS}^-] + [\text{H}_2\text{S}])$. Perhatikan letak faktor 2: perak dua kali lebih banyak, jadi jumlah spesies belerang dikalikan 2 agar sama dengan perak. Kesalahan letak faktor ini adalah kesalahan neraca massa yang paling sering.

### Neraca muatan

Larutan selalu **netral secara listrik**. Jumlah muatan positif dalam satu liter sama dengan jumlah muatan negatif. Bila tidak, gaya listrik yang sangat besar akan segera memindahkan ion sampai netral kembali. Dalam bentuk persamaan:

$$\sum_i z_i[\text{C}_i] = \sum_j |z_j|[\text{A}_j] \qquad \text{(5.2)}$$

dengan C kation dan A anion. Setiap konsentrasi **dikalikan besar muatannya**, karena yang dihitung adalah mol muatan, bukan mol ion. Larutan 0,010 M Na₂SO₄ mengandung 0,020 mol muatan positif dan 0,020 mol muatan negatif per liter: $[\text{Na}^+] = 2[\text{SO}_4^{2-}]$, bukan $[\text{Na}^+] = [\text{SO}_4^{2-}]$.

Untuk CaCO₃ dalam air:

$$2[\text{Ca}^{2+}] + [\text{H}^+] = 2[\text{CO}_3^{2-}] + [\text{HCO}_3^-] + [\text{OH}^-]$$

Dua kesalahan umum perlu dihindari. Pertama, **H⁺ dan OH⁻ dari air selalu ada** dan selalu masuk neraca muatan, sekecil apa pun. Kedua, ion yang **netral** (H₂CO₃, NH₃, HOAc) tidak masuk neraca muatan sama sekali.

::: {.awas}
**Awas: neraca muatan tidak berlaku untuk aktivitas, dan tidak berlaku sebagian.** Neraca muatan berlaku untuk konsentrasi, bukan aktivitas: kenetralan adalah soal jumlah muatan, bukan "keefektifan" ion. Neraca ini juga harus memuat **semua** ion, termasuk ion yang "tidak ikut bereaksi" seperti Na⁺ dari NaOH atau Cl⁻ dari HCl. Ion-ion penonton itu justru sering menjadi kunci, karena konsentrasinya diketahui pasti.
:::

### Neraca sebagai alat pemeriksa data

Neraca muatan tidak hanya dipakai untuk menghitung. Laboratorium air memakainya setiap hari untuk **memeriksa** hasil analisis. Kation dan anion utama air alam diukur dengan metode yang berbeda-beda (titrasi, kromatografi ion, spektrometri). Bila semuanya benar, jumlah miliekuivalen kation harus sama dengan jumlah miliekuivalen anion. Selisih yang besar berarti ada ion yang terlewat atau ada pengukuran yang salah.

::: {.contoh}
**Contoh 5.2 · Neraca ion hasil analisis air sumur**

Hasil analisis air sumur (mg/L): Ca²⁺ 48,1; Mg²⁺ 14,6; Na⁺ 18,4; K⁺ 3,9; HCO₃⁻ 195; Cl⁻ 28,4; SO₄²⁻ 43,2; NO₃⁻ 6,2. Hitung galat neraca ion, $(\Sigma_\text{kat} - \Sigma_\text{an})/(\Sigma_\text{kat} + \Sigma_\text{an}) \times 100\%$, dan nilailah apakah data dapat diterima. Untuk jumlah anion antara 3 dan 10 meq/L, kriteria penerimaan yang lazim adalah ± 2 %.

**Rencana.** Ubah mg/L menjadi meq/L: bagi dengan massa molar (mmol/L), lalu kalikan dengan besar muatan.

**Perkiraan.** Kation terbesar adalah Ca²⁺, sekitar 2,4 meq/L, dan anion terbesar HCO₃⁻, sekitar 195/61 ≈ 3,2 meq/L. Karena ion lain kecil, jumlah kation mestinya sekitar 4,5 meq/L dan anion sekitar 5 meq/L. Kita sudah bisa menduga neraca ini meleset beberapa persen, bukan mendekati nol.

**Penyelesaian.**

| Ion | mg/L | *M* (g/mol) | meq/L | Ion | mg/L | *M* (g/mol) | meq/L |
|---|---|---|---|---|---|---|---|
| Ca²⁺ | 48,1 | 40,078 | 2,400 | HCO₃⁻ | 195 | 61,017 | 3,196 |
| Mg²⁺ | 14,6 | 24,305 | 1,201 | Cl⁻ | 28,4 | 35,45 | 0,801 |
| Na⁺ | 18,4 | 22,990 | 0,800 | SO₄²⁻ | 43,2 | 96,06 | 0,899 |
| K⁺ | 3,9 | 39,098 | 0,100 | NO₃⁻ | 6,2 | 62,004 | 0,100 |
| **Jumlah** | | | **4,502** | **Jumlah** | | | **4,996** |

Galat = (4,502 − 4,996)/(4,502 + 4,996) × 100 % = −5,2 %.

**Memahami hasil.** Galat −5,2 % jauh di luar ± 2 %: anion "kelebihan" sekitar 0,5 meq/L. Neraca tidak memberi tahu ion mana yang salah, tetapi memberi petunjuk. Ion besar yang kadarnya paling menentukan adalah HCO₃⁻ dan Ca²⁺. Bikarbonat dihitung dari titrasi alkalinitas, yang dapat terlalu tinggi bila ada basa lain (borat, silikat, atau ion organik); kalsium dapat terlalu rendah bila sampel tidak diasamkan dan CaCO₃ mengendap di botol sebelum diukur. Analis akan mengulang dua pengukuran itu lebih dulu. Inilah cara berpikir neraca: hukum kekekalan dipakai sebagai "polisi" bagi data.
:::

::: {.kuis}
**Kuis cepat 5.2**

Tuliskan neraca massa dan neraca muatan untuk (a) larutan 0,050 M NH₄Cl; (b) larutan jenuh Ag₂CO₃ dalam air.
:::

## 5.3 Metode sistematis langkah demi langkah

Sekarang kita mempunyai tiga jenis persamaan: ungkapan tetapan kesetimbangan, neraca massa, dan neraca muatan. **Metode sistematis** menggabungkannya menurut urutan tetap, sehingga tidak ada reaksi yang terlupa:

1. **Tulis semua reaksi** yang relevan, termasuk autoionisasi air.
2. **Tulis ungkapan tetapan** untuk setiap reaksi.
3. **Tulis neraca massa** untuk setiap unsur atau gugus yang dimasukkan.
4. **Tulis neraca muatan.**
5. **Hitung**: jumlah persamaan bebas harus sama dengan jumlah konsentrasi yang tidak diketahui. Bila kurang, ada reaksi atau neraca yang terlupa.
6. **Selesaikan.** Dengan pendekatan (lalu diuji) atau dengan komputer.

Langkah 5 sering diremehkan, padahal ia adalah jaring pengaman terbaik. Ia memastikan masalah itu dapat diselesaikan sebelum kita menghabiskan waktu mengaturnya.

::: {.inti}
**Inti metode sistematis.** Kimia menentukan *persamaan apa* yang ditulis (reaksi mana yang ada, sistem tertutup atau terbuka, ion mana yang ikut); matematika hanya menentukan *bagaimana* persamaan itu diselesaikan. Jumlah persamaan bebas harus sama dengan jumlah konsentrasi yang tidak diketahui. Setiap pendekatan dicatat, lalu diuji dengan hasil akhirnya.
:::

Mengapa tidak selalu langsung ke komputer? Karena langkah 1–5 adalah bagian *kimia*-nya: memilih reaksi mana yang ada dan mana yang dapat diabaikan. Komputer hanya mengerjakan aljabarnya. Seorang analis yang terbiasa dengan metode ini juga cepat melihat pendekatan yang aman, misalnya bahwa [H₂CO₃] dapat diabaikan pada larutan basa, sehingga sistem enam persamaan menyusut menjadi dua atau tiga.

::: {.contoh}
**Contoh 5.3 · Kelarutan CaCO₃ dengan metode sistematis**

Hitung kelarutan CaCO₃ dalam air murni dan pH larutan jenuhnya. Anggap larutan tertutup (tidak bertukar CO₂ dengan udara). *K*sp = 4,5 × 10⁻⁹; p*K*a₁ = 6,351 dan p*K*a₂ = 10,329.

**Perkiraan.** Karbonat menerima proton dari air sehingga larutan menjadi basa. Konsentrasi karbonat bebas turun, memberi ruang bagi lebih banyak padatan untuk larut.

**Penyelesaian.** *Langkah 1–2.* Reaksi dan tetapannya:

$$\begin{aligned}
\text{CaCO}_3(s) &\rightleftharpoons \text{Ca}^{2+} + \text{CO}_3^{2-} & K_\text{sp} &= [\text{Ca}^{2+}][\text{CO}_3^{2-}] = 4{,}5 \times 10^{-9}\\
\text{CO}_3^{2-} + \text{H}_2\text{O} &\rightleftharpoons \text{HCO}_3^- + \text{OH}^- & K_\text{b1} &= 2{,}1 \times 10^{-4}\\
\text{HCO}_3^- + \text{H}_2\text{O} &\rightleftharpoons \text{H}_2\text{CO}_3 + \text{OH}^- & K_\text{b2} &= 2{,}2 \times 10^{-8}\\
\text{H}_2\text{O} &\rightleftharpoons \text{H}^+ + \text{OH}^- & K_\text{w} &= 1{,}0 \times 10^{-14}
\end{aligned}$$

*Langkah 3.* Neraca massa: persamaan (5.1). *Langkah 4.* Neraca muatan: $2[\text{Ca}^{2+}] + [\text{H}^+] = 2[\text{CO}_3^{2-}] + [\text{HCO}_3^-] + [\text{OH}^-]$.

*Langkah 5.* Tak diketahui: [Ca²⁺], [CO₃²⁻], [HCO₃⁻], [H₂CO₃], [H⁺], [OH⁻], enam buah. Persamaan: empat tetapan, satu neraca massa, satu neraca muatan, enam buah. Masalah dapat diselesaikan.

*Langkah 6.* Cara paling ringkas adalah memilih [H⁺] sebagai satu-satunya peubah. Untuk setiap nilai [H⁺], fraksi karbonat yang berupa CO₃²⁻, yaitu $\alpha_{\text{CO}_3}$, dapat dihitung dari *K*a₁ dan *K*a₂ (cara ini dirumuskan di subbab 5.10). Karena total karbon terlarut sama dengan *s*, maka $[\text{CO}_3^{2-}] = \alpha_{\text{CO}_3}s$ dan $K_\text{sp} = s \cdot \alpha_{\text{CO}_3}s$, sehingga $s = \sqrt{K_\text{sp}/\alpha_{\text{CO}_3}}$. Nilai ini dimasukkan ke neraca muatan; [H⁺] dicari sampai kedua ruas sama. Hasilnya (dengan lembar kerja atau program, subbab 5.13):

$$\text{pH} = 9{,}94 \qquad s = 1{,}24 \times 10^{-4}\ \text{M} \qquad (12{,}4\ \text{mg CaCO}_3\text{/L})$$

dengan sebaran karbon: 70,8 % HCO₃⁻, 29,2 % CO₃²⁻, dan hanya 0,02 % H₂CO₃.

**Memahami hasil.** Kelarutan sebenarnya 1,85 kali jawaban satu persamaan, sesuai ramalan Contoh 5.1. Sebagian besar karbonat yang melarut berubah menjadi bikarbonat, dan larutan menjadi basa (pH 9,9). Sebaran spesies juga menunjukkan pendekatan yang aman bila dikerjakan dengan tangan: [H₂CO₃] dan [H⁺] dapat diabaikan, karena keduanya ribuan kali lebih kecil daripada spesies lain.

Hasil ini hanya berlaku untuk larutan tertutup. Air yang bersentuhan dengan udara melarutkan CO₂, yang mengasamkan larutan dan menaikkan kelarutan CaCO₃ beberapa kali lipat lagi. Itulah sebabnya air hujan yang mengandung CO₂ dapat melarutkan batu kapur dan membentuk gua, dan itulah pula asal kesadahan air sumur di daerah kapur.
:::

![Gambar 5.1 Kelarutan CaCO₃ menurut tiga model (kiri): perhitungan satu persamaan, metode sistematis dalam wadah tertutup (Contoh 5.3), dan larutan terbuka ke udara (Otak-atik). Kanan: sebaran karbon terlarut pada larutan jenuh tertutup, pH 9,94; sebagian besar karbonat yang melarut berubah menjadi HCO₃⁻.](fig/caco3.png)

::: {.otak}
**Otak-atik: bila CO₂ udara ikut bermain**

Bagaimana kalau larutan jenuh CaCO₃ dibiarkan terbuka ke udara? Sekarang [H₂CO₃] (lebih tepat CO₂ terlarut) tidak lagi ditentukan oleh padatan, melainkan oleh tekanan parsial CO₂ di udara, sekitar 4,2 × 10⁻⁴ atm. Dengan tetapan Henry 0,034 M/atm, $[\text{CO}_2(aq)] = 0{,}034 \times 4{,}2 \times 10^{-4} = 1{,}4 \times 10^{-5}$ M, tetap, apa pun yang terjadi di larutan. Satu tak diketahui (H₂CO₃) kini menjadi tetapan, dan neraca massa (5.1) tidak lagi berlaku, karena karbon dapat keluar-masuk lewat permukaan. Jumlah persamaan tetap sama dengan jumlah tak diketahui, tetapi jawabannya lain: pH turun ke 8,2 dan kelarutan naik menjadi 5,4 × 10⁻⁴ M (54 mg CaCO₃/L), empat kali lebih besar daripada larutan tertutup. Pelajaran umumnya: "sistem tertutup atau terbuka?" adalah pertanyaan kimia yang harus dijawab di langkah 1, sebelum aljabar mana pun. Pertanyaan yang sama adalah kunci teka-teki darah di awal bab.
:::

### Pendekatan yang mempercepat dan cara mengujinya

Metode sistematis tidak melarang pendekatan. Ia justru membuat pendekatan **dapat diuji**. Polanya selalu sama:

1. Tebak spesies mana yang kecil berdasarkan kimia (asam atau basa? spesies mana dominan menurut diagram tangga?).
2. Hapus spesies kecil itu dari neraca, selesaikan sistem yang lebih sederhana.
3. Hitung kembali spesies yang dihapus dengan nilai yang diperoleh. Bila memang kecil (misalnya kurang dari 5 % spesies lain dalam persamaan yang sama), pendekatan diterima; bila tidak, ulangi tanpa menghapusnya.

::: {.contoh}
**Contoh 5.4 · Kelarutan Mg(OH)₂: kapan air boleh diabaikan**

Hitung kelarutan Mg(OH)₂ dalam air murni dan pH larutan jenuhnya, dengan metode sistematis. *K*sp = 7,1 × 10⁻¹².

**Perkiraan.** Garam tipe MX₂: $s \approx (K_\text{sp}/4)^{1/3} = (1{,}8 \times 10^{-12})^{1/3} \approx 1 \times 10^{-4}$ M; [OH⁻] sekitar 2 × 10⁻⁴ M, pH sekitar 10,3.

**Penyelesaian.** Reaksi: Mg(OH)₂(s) ⇌ Mg²⁺ + 2OH⁻ dan H₂O ⇌ H⁺ + OH⁻. Tak diketahui: [Mg²⁺], [OH⁻], [H⁺]. Persamaan: *K*sp, *K*w, dan neraca muatan $2[\text{Mg}^{2+}] + [\text{H}^+] = [\text{OH}^-]$. (Neraca massa tidak memberi persamaan baru: OH⁻ berasal dari dua sumber, dan neraca muatan sudah memuat keduanya.) Tiga persamaan, tiga tak diketahui.

*Pendekatan:* larutan basa, jadi [H⁺] ≪ 2[Mg²⁺]. Neraca muatan menjadi [OH⁻] = 2[Mg²⁺] = 2*s*, dan $s(2s)^2 = K_\text{sp}$:

$$s = \left(\frac{7{,}1 \times 10^{-12}}{4}\right)^{1/3} = 1{,}21 \times 10^{-4}\ \text{M}$$

[OH⁻] = 2,42 × 10⁻⁴ M, pH 10,38. *Uji:* [H⁺] = 4,1 × 10⁻¹¹ M, sepuluh juta kali lebih kecil daripada 2[Mg²⁺]. Pendekatan sangat aman.

**Memahami hasil.** Langkah sistematis di sini tampak berlebihan, karena jawabannya sama dengan cara Bab 4. Justru itu gunanya: metode yang sama **membuktikan** bahwa cara singkat sah, bukan sekadar berharap. Bandingkan dengan HCl 1,0 × 10⁻⁸ M di Bab 4 (subbab 4.7), ketika langkah uji yang sama menunjukkan bahwa air *tidak* boleh diabaikan dan [H⁺] = 1,05 × 10⁻⁷ M, bukan 10⁻⁸ M. Kita juga mengabaikan pembentukan MgOH⁺; untuk perhitungan yang lebih teliti, kompleks hidrokso itu masuk sebagai reaksi tambahan, dan metode sistematis menampungnya tanpa perubahan cara.
:::

::: {.kuis}
**Kuis cepat 5.3**

Untuk larutan jenuh CaF₂ dalam air murni: (a) tuliskan semua reaksi; (b) hitung jumlah tak diketahui dan jumlah persamaan; (c) dengan *K*sp = 3,9 × 10⁻¹¹ dan p*K*a HF = 3,17, apakah protonasi F⁻ dapat diabaikan? Uji dengan *K*b/*F*.
:::
