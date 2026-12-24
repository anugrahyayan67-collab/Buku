<!-- PEMBUKA Bab 11 Edisi 1 -->
# Bab 11 Kesetimbangan Fasa Dua dan Tiga Komponen

Di kilang minyak, menara setinggi gedung sepuluh lantai memisahkan minyak mentah menjadi gas, bensin, minyak tanah, solar, dan aspal, tanpa satu pun reaksi kimia. Di laboratorium, etanol hasil fermentasi dapat dipekatkan dengan distilasi sampai 95,6%, tetapi tidak setetes pun lebih; distilasi berikutnya, berapa kali pun diulang, berhenti di angka yang sama. Di Jawa dan Sumatra, daun nilam dan serai wangi disuling dengan uap air untuk menghasilkan minyak atsiri, padahal minyak itu mendidih jauh di atas 100 °C. Dan solder elektronik meleleh pada 183 °C, lebih rendah daripada timah maupun timbal yang menyusunnya.

Keempat gejala ini adalah bagian dari satu cerita: kesetimbangan fasa campuran. Bab 8 menggambarkan kesetimbangan fasa zat murni pada bidang tekanan–suhu. Bab 10 memberi rumus potensial kimia zat dalam larutan. Bab ini menggabungkan keduanya. Untuk campuran dua komponen, komposisi menjadi variabel ketiga, dan diagram fasa harus memperlihatkannya. Kita akan membaca **diagram tekanan–komposisi** dan **diagram suhu–komposisi** untuk campuran cair–uap, memahami distilasi fraksional dan batasnya pada **azeotrop**, lalu beralih ke cairan yang bercampur sebagian, campuran padat–cair dengan **titik eutektik**, dan akhirnya diagram **segitiga** untuk tiga komponen, dasar ekstraksi pelarut.

Satu alat dipakai di seluruh bab: **aturan tuas**, yang memberi tahu berapa banyak setiap fasa terbentuk ketika campuran terpisah menjadi dua fasa. Dengan aturan fasa Gibbs dan aturan tuas, setiap diagram fasa dapat dibaca seperti peta.

::: {.strategi}
**Pertanyaan pembuka**

1. Berapa banyak variabel yang dapat diubah bebas dalam campuran dua fasa dua komponen?
2. Mengapa campuran dua cairan mendidih dalam rentang suhu, bukan pada satu suhu?
3. Bagaimana kolom distilasi memisahkan dua cairan yang titik didihnya berdekatan?
4. Mengapa etanol tidak dapat dimurnikan melewati 95,6% dengan distilasi biasa?
5. Mengapa minyak atsiri dapat disuling dengan uap air di bawah 100 °C?
6. Mengapa campuran dua padatan dapat meleleh pada suhu yang lebih rendah daripada keduanya?
7. Mengapa ekstraksi berulang dengan sedikit pelarut lebih baik daripada sekali dengan banyak pelarut?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Menurunkan aturan fasa Gibbs dan menghitung banyaknya komponen dan derajat kebebasan.
2. Membaca diagram tekanan–komposisi dan suhu–komposisi serta memakai aturan tuas.
3. Menjelaskan distilasi fraksional dengan langkah-langkah kesetimbangan pada diagram suhu–komposisi.
4. Menjelaskan azeotrop dan hubungannya dengan penyimpangan dari hukum Raoult.
5. Memakai model larutan reguler untuk menjelaskan cairan yang bercampur sebagian dan menghitung suhu kritis kelarutannya.
6. Menghitung kelarutan ideal dan titik eutektik dari entalpi peleburan, serta membaca kurva pendinginan.
7. Membaca diagram segitiga dan menghitung hasil ekstraksi pelarut.
:::

::: {.mat}
**Prasyarat**

Dari Bab 8: aturan fasa untuk satu komponen, diagram fasa zat murni. Dari Bab 10: hukum Raoult, potensial kimia larutan ideal, aktivitas, dan model larutan reguler (subbab 10.7). Dari Bab 9: Gibbs–Duhem. Dari matematika: menyelesaikan persamaan tak linear secara numerik (bisa dengan kalkulator atau beberapa kali coba-coba).
:::


## 11.1 Aturan fasa Gibbs

Di subbab 8.8 kita menurunkan aturan fasa untuk zat murni dengan menghitung variabel dan persamaan pengikat. Kini kita melakukan hal yang sama untuk campuran.

Lebih dulu, apa yang dimaksud **komponen**? Banyaknya komponen *C* adalah banyaknya **minimum** zat yang diperlukan untuk menyusun semua fasa dalam sistem, dengan memperhitungkan reaksi yang setimbang di dalamnya. Ini berbeda dari banyaknya zat (spesies) yang ada. Air murni berisi H₂O, H₃O⁺, dan OH⁻, tetapi hanya satu komponen, karena semua spesies itu dibentuk dari H₂O dan jumlahnya ditentukan oleh kesetimbangan autoionisasi. Aturannya: *C* = banyaknya spesies dikurangi banyaknya reaksi yang setimbang dan banyaknya syarat tambahan (seperti netralitas listrik atau perbandingan tetap yang dipaksakan cara pembuatan sistem).

Sekarang hitung variabel. Dalam setiap fasa, komposisi ditentukan oleh *C* − 1 fraksi mol (yang terakhir ditentukan karena jumlahnya satu). Dengan *P* fasa, ada $P(C - 1)$ variabel komposisi, ditambah suhu dan tekanan yang sama di semua fasa: total $P(C - 1) + 2$ variabel intensif.

Persamaan pengikatnya berasal dari kesetimbangan: potensial kimia setiap komponen harus sama di semua fasa. Untuk satu komponen di *P* fasa, ada *P* − 1 persamaan ($\mu_\text{J}(\alpha) = \mu_\text{J}(\beta) = \cdots$). Untuk *C* komponen, ada $C(P - 1)$ persamaan. Derajat kebebasan adalah selisihnya:

$$
F = P(C - 1) + 2 - C(P - 1) = C - P + 2 .
$$

::: {.inti}
$$
F = C - P + 2 . \qquad \text{(11.1)}
$$
**Aturan fasa Gibbs.** Untuk dua komponen, $F = 4 - P$: paling banyak empat fasa dapat setimbang bersama, dan diagram fasa lengkapnya memerlukan tiga sumbu (*p*, *T*, dan komposisi). Bila tekanan atau suhu ditetapkan, satu derajat kebebasan terpakai, dan $F' = 3 - P$.
:::

Karena diagram tiga dimensi sukar digambar di atas kertas, diagram fasa dua komponen biasanya digambar dengan salah satu variabel ditetapkan. Bila suhu tetap, diperoleh **diagram tekanan–komposisi** (subbab 11.2). Bila tekanan tetap, biasanya 1 atm, diperoleh **diagram suhu–komposisi** (subbab 11.3), yang paling berguna di laboratorium karena kebanyakan proses berlangsung pada tekanan udara.

::: {.contoh}
**Contoh 11.1 · Menghitung derajat kebebasan**

Tentukan *C*, *P*, dan *F* untuk: (a) larutan garam dapur dalam air yang setimbang dengan uap air; (b) larutan garam jenuh dengan endapan NaCl dan uap air; (c) campuran es, NaCl padat, larutan garam, dan uap air.

**Penyelesaian.** (a) *C* = 2 (NaCl, H₂O), *P* = 2 (larutan, uap): *F* = 2. Misalnya suhu dan konsentrasi dapat dipilih bebas, lalu tekanan uap sudah tertentu.

(b) *C* = 2, *P* = 3 (larutan, padatan, uap): *F* = 1. Bila suhu dipilih, konsentrasi larutan jenuh dan tekanan uapnya sudah tertentu. Kelarutan adalah fungsi suhu saja.

(c) *C* = 2, *P* = 4: *F* = 0. Keempat fasa hanya dapat setimbang pada satu suhu dan satu tekanan, yaitu titik eutektik NaCl–air (−21,1 °C) dengan tekanan uapnya.

**Memahami hasil.** Setiap tambahan fasa mengurangi satu kebebasan. Pada (b), "jenuh" bukan pilihan kita tetapi akibat hadirnya fasa padat: begitu endapan ada, konsentrasi tidak bebas lagi. Pada (c), sistem menjadi "termometer alami" yang suhunya tetap selama keempat fasa ada, seperti campuran es–air pada 0 °C.
:::

::: {.contoh}
**Contoh 11.2 · Komponen bila ada reaksi**

Tentukan banyaknya komponen dalam: (a) CaCO₃(s) yang dipanaskan dalam wadah tertutup sampai setimbang dengan CaO(s) dan CO₂(g); (b) NH₄Cl(s) yang dipanaskan sampai setimbang dengan NH₃(g) dan HCl(g); (c) seperti (b), tetapi ke dalam wadah ditambahkan NH₃ berlebih.

**Penyelesaian.** (a) Tiga spesies, satu reaksi setimbang ($\text{CaCO}_3 \rightleftharpoons \text{CaO} + \text{CO}_2$): *C* = 2. Dengan *P* = 3 (dua padatan dan gas), *F* = 1: tekanan CO₂ hanya bergantung pada suhu.

(b) Tiga spesies, satu reaksi, ditambah satu syarat: NH₃ dan HCl terbentuk dalam jumlah sama, sehingga komposisi gas tertentu. *C* = 3 − 1 − 1 = 1. Dengan *P* = 2, *F* = 1.

(c) Syarat perbandingan sama hilang: *C* = 2, *P* = 2, *F* = 2.

**Memahami hasil.** Pada (a) dan (b), sistem berperilaku seperti zat murni yang "menyublim": tekanan gas di atas padatan tertentu oleh suhu. Itulah sebabnya kapur tohor dibuat dalam tanur yang tekanan CO₂-nya dijaga di bawah tekanan penguraian. Hasil (c) menunjukkan bahwa cara menyiapkan sistem ikut menentukan banyaknya komponen.
:::

::: {.kuis}
**Kuis cepat 11.1** Berapa paling banyak fasa yang dapat setimbang bersama dalam sistem tiga komponen?
:::


## 11.2 Diagram tekanan uap–komposisi

Kembali ke campuran benzena–toluena dari Bab 10, kini pada suhu tetap 25 °C. Untuk setiap komposisi cairan, hukum Raoult memberi tekanan uap total (persamaan (10.5)), yaitu garis lurus. Tetapi uap yang setimbang dengan cairan itu mempunyai komposisi lain, $y_\text{A} = x_\text{A}p_\text{A}^*/p$. Bila *p* dinyatakan sebagai fungsi komposisi uap, hasilnya adalah

$$
p = \frac{p_\text{A}^*p_\text{B}^*}{p_\text{A}^* + (p_\text{B}^* - p_\text{A}^*)y_\text{A}} , \qquad \text{(11.2)}
$$

kurva yang melengkung di bawah garis cair (lihat Pembahasan soal terpilih di akhir bab). Gambar 11.1 memperlihatkan kedua garis itu sekaligus.

![Gambar 11.1 Diagram tekanan–komposisi benzena–toluena pada 25 °C. Di atas garis cair hanya ada cairan; di bawah garis uap hanya ada uap. Di antara keduanya, sistem terpisah menjadi cairan dan uap. Garis datar melalui titik a (garis hubung) menghubungkan komposisi cairan $x_\text{B}$ dan uap $y_\text{B}$ yang setimbang.](fig/b11-pxy.png){width=72%}

Diagram ini dibaca dengan memakai **komposisi keseluruhan** *z*, yaitu fraksi mol benzena dalam seluruh sistem (cairan dan uap bersama), sebagai sumbu mendatar. Pada tekanan tinggi, semua zat berada dalam cairan. Pada tekanan rendah, semua menguap. Di antara keduanya, titik (*z*, *p*) jatuh di daerah dua fasa, dan sistem terpisah menjadi cairan dengan komposisi $x_\text{B}$ (dibaca pada garis cair) dan uap dengan komposisi $y_\text{B}$ (dibaca pada garis uap), keduanya pada tekanan yang sama. Garis mendatar yang menghubungkan keduanya disebut **garis hubung**.

Bayangkan cairan dengan *z* = 0,40 di dalam silinder berpiston, dan tekanan diturunkan perlahan pada suhu tetap. Pada 7,35 kPa (garis cair), gelembung uap pertama muncul; tekanan ini disebut **tekanan gelembung**. Ketika tekanan terus turun, makin banyak cairan menguap, dan komposisi kedua fasa bergeser sepanjang garis masing-masing. Pada tekanan di garis uap, tetes cairan terakhir menguap; tekanan ini disebut **tekanan embun**. Di bawahnya hanya ada uap.

Berapa banyak cairan dan uap di titik a? Banyaknya total benzena harus sama dengan jumlah benzena di kedua fasa: $nz = n_\text{l}x + n_\text{v}y$, dengan $n = n_\text{l} + n_\text{v}$. Menyusun ulang:

::: {.inti}
$$
n_\text{l}(z - x) = n_\text{v}(y - z) \qquad\text{atau}\qquad \frac{n_\text{l}}{n_\text{v}} = \frac{y - z}{z - x} . \qquad \text{(11.3)}
$$
**Aturan tuas.** Banyaknya setiap fasa berbanding terbalik dengan jarak titik keseluruhan ke garis fasa itu, seperti dua beban pada tuas yang setimbang di titik tumpu *z*. Aturan ini berlaku untuk setiap daerah dua fasa pada diagram fasa apa pun.
:::

::: {.contoh}
**Contoh 11.3 · Tekanan gelembung dan tekanan embun**

Untuk campuran benzena–toluena dengan *z* = 0,400 pada 25 °C ($p_\text{benzena}^* = 12{,}7$ kPa, $p_\text{toluena}^* = 3{,}79$ kPa), hitung tekanan gelembung dan tekanan embun, serta komposisi tetes cairan terakhir.

**Penyelesaian.** Tekanan gelembung: seluruh sistem masih cair dengan *x* = 0,400; dari Raoult, $p = (0{,}400)(12{,}7) + (0{,}600)(3{,}79) = 7{,}35$ kPa.

Tekanan embun: seluruh sistem sudah uap dengan *y* = 0,400. Dari (11.2), atau dari $1/p = y_\text{A}/p_\text{A}^* + y_\text{B}/p_\text{B}^*$:
$$
\frac{1}{p} = \frac{0{,}400}{12{,}7} + \frac{0{,}600}{3{,}79} = 0{,}1898\ \text{kPa}^{-1} , \qquad p = 5{,}27\ \text{kPa} .
$$
Tetes cairan terakhir: $x_\text{benzena} = y\,p/p^*_\text{benzena} = (0{,}400)(5{,}27)/12{,}7 = 0{,}166$.

**Memahami hasil.** Campuran menguap dalam rentang tekanan 7,35 sampai 5,27 kPa, bukan pada satu tekanan seperti zat murni. Tetes terakhir hanya berisi 17% benzena: toluena, yang kurang mudah menguap, tertinggal sampai akhir.
:::

::: {.contoh}
**Contoh 11.4 · Aturan tuas**

Campuran yang sama (*z* = 0,400) ditaruh pada 6,00 kPa dan 25 °C. Hitung komposisi cairan dan uap, serta fraksi sistem yang berupa cairan.

**Penyelesaian.** Garis cair: $6{,}00 = 3{,}79 + (12{,}7 - 3{,}79)x$, sehingga *x* = 0,248. Uap: $y = (0{,}248)(12{,}7)/6{,}00 = 0{,}525$. Aturan tuas:
$$
\frac{n_\text{l}}{n} = \frac{y - z}{y - x} = \frac{0{,}525 - 0{,}400}{0{,}525 - 0{,}248} = 0{,}451 .
$$
Jadi 45% sistem berupa cairan dan 55% uap.

**Memahami hasil.** Titik *z* = 0,400 sedikit lebih dekat ke garis uap (jarak 0,125) daripada ke garis cair (jarak 0,152), sehingga uapnya sedikit lebih banyak. Aturan tuas berlaku dalam satuan mol bila sumbunya fraksi mol, dan dalam satuan massa bila sumbunya fraksi massa.
:::

::: {.kuis}
**Kuis cepat 11.2** Pada diagram tekanan–komposisi, mengapa garis uap selalu berada di bawah garis cair?
:::


## 11.3 Diagram suhu–komposisi dan distilasi

Di laboratorium dan industri, distilasi biasanya dilakukan pada tekanan tetap. Diagram yang sesuai adalah **diagram suhu–komposisi**: untuk setiap komposisi, suhu tempat cairan mulai mendidih (**titik gelembung**) dan suhu tempat uap mulai mengembun (**titik embun**). Karena komponen yang mudah menguap mempunyai titik didih rendah, diagram ini kira-kira bayangan cermin diagram tekanan–komposisi: cairan di bawah, uap di atas.

Garis-garisnya dihitung dengan cara yang sama, tetapi kini tekanan uap murni setiap komponen bergantung pada suhu (Bab 8), sehingga setiap titik memerlukan penyelesaian numerik: cari suhu *T* tempat $x_\text{A}p_\text{A}^*(T) + x_\text{B}p_\text{B}^*(T) = 101{,}3$ kPa. Gambar 11.2 dibuat dengan cara ini dari data tekanan uap benzena dan toluena.

![Gambar 11.2 Diagram suhu–komposisi benzena–toluena pada 1 atm. Garis bawah (titik gelembung) adalah suhu mulai mendidih; garis atas (titik embun) adalah suhu mulai mengembun. Tangga menunjukkan lima langkah penguapan–pengembunan yang memperkaya benzena dari 20% menjadi lebih dari 95%.](fig/b11-txy.png){width=72%}

::: {.contoh}
**Contoh 11.5 · Titik gelembung dan titik embun**

Pada 1 atm, (a) pada suhu berapa cairan benzena–toluena dengan $x_\text{benzena} = 0{,}500$ mulai mendidih, dan apa komposisi uap pertamanya? (b) Pada suhu berapa uap dengan $y_\text{benzena} = 0{,}500$ mulai mengembun?

**Rencana.** Tekanan uap murni dihitung dengan persamaan Antoine dari tabel. Suhu dicari dengan mencoba beberapa nilai sampai syaratnya terpenuhi.

**Penyelesaian.** (a) Pada 92,1 °C, $p_\text{benzena}^* = 144{,}6$ kPa dan $p_\text{toluena}^* = 58{,}0$ kPa, sehingga $(0{,}5)(144{,}6) + (0{,}5)(58{,}0) = 101{,}3$ kPa. Titik gelembung 92,1 °C. Uap pertama: $y = (0{,}5)(144{,}6)/101{,}3 = 0{,}714$.

(b) Syaratnya $1/101{,}3 = 0{,}5/p_\text{benzena}^* + 0{,}5/p_\text{toluena}^*$, dipenuhi pada 98,8 °C. Tetes embun pertama mempunyai $x_\text{benzena} = 0{,}291$.

**Memahami hasil.** Campuran 50:50 mendidih pada 92,1 °C, di antara titik didih benzena (80,1 °C) dan toluena (110,6 °C), dan uap pertamanya berisi 71% benzena. Bila uap itu diembunkan dan dididihkan lagi, uap berikutnya lebih kaya lagi.
:::

Itulah prinsip **distilasi fraksional**. Pada Gambar 11.2, mulai dari cairan dengan 20% benzena. Ia mendidih pada 102,1 °C dan menghasilkan uap dengan 37,6% benzena (langkah 1, garis mendatar ke garis embun). Uap itu diembunkan (garis tegak ke garis gelembung), menjadi cairan dengan 37,6% benzena, yang mendidih pada 95,9 °C dan menghasilkan uap dengan 59,7% benzena (langkah 2). Setiap langkah adalah satu kesetimbangan cair–uap, disebut satu **pelat teoretis**. Lima pelat membawa komposisi dari 20% ke 96%.

::: {.contoh}
**Contoh 11.6 · Berapa pelat yang diperlukan?**

Dengan langkah-langkah pada Gambar 11.2, berapa pelat teoretis yang diperlukan untuk memperoleh benzena 99% dari campuran berisi 20% benzena?

**Penyelesaian.** Mengikuti tangga dengan perhitungan yang sama seperti Contoh 11.5: 0,200 → 0,376 → 0,597 → 0,789 → 0,905 → 0,961 → 0,985 → 0,994. Komposisi 99% dilampaui pada langkah ke-7.

**Memahami hasil.** Langkah-langkah awal memberi kemajuan besar; langkah-langkah akhir makin kecil, karena di dekat benzena murni kedua garis saling mendekat. Di kolom distilasi nyata, cairan yang turun dan uap yang naik bertukar zat terus-menerus pada setiap pelat atau di sepanjang bahan isian, sehingga satu kolom melakukan banyak langkah tanpa perlu diembunkan dan didihkan ulang secara terpisah. Kolom laboratorium yang baik setara 10–30 pelat teoretis; kolom industri dapat lebih dari seratus. Makin dekat titik didih kedua komponen, makin rapat kedua garis, dan makin banyak pelat yang diperlukan.
:::

::: {.terapan}
**Kilang minyak.** Minyak mentah adalah campuran ribuan hidrokarbon. Di kilang, minyak dipanaskan sampai sekitar 350–400 °C dan dimasukkan ke bagian bawah menara distilasi. Uap naik melewati puluhan pelat, makin ke atas makin dingin; setiap pelat setimbang pada suhunya sendiri, dan cairan yang terkumpul di setiap ketinggian diambil sebagai fraksi: gas (C₁–C₄) di puncak, nafta dan bensin (C₅–C₁₀), kerosin (C₁₀–C₁₆), solar (C₁₄–C₂₀), lalu minyak berat dan residu di dasar. Prinsipnya tepat seperti Gambar 11.2, diperluas ke banyak komponen. Residu yang terlalu berat untuk diuapkan pada 1 atm tanpa terurai disuling lagi pada tekanan rendah (distilasi vakum), memanfaatkan turunnya titik didih bersama tekanan yang kita pelajari di Bab 8.
:::

::: {.kuis}
**Kuis cepat 11.3** Ketika campuran benzena–toluena didistilasi sederhana (tanpa kolom), mengapa suhu di labu terus naik selama distilasi?
:::


## 11.4 Azeotrop

Benzena dan toluena hampir ideal, sehingga kedua garis pada Gambar 11.2 hanya bertemu di ujung-ujungnya. Apa yang terjadi bila campurannya menyimpang jauh dari hukum Raoult?

Pada **penyimpangan positif** yang cukup besar, tekanan uap total campuran dapat melampaui tekanan uap kedua komponen murni pada suatu komposisi. Kurva tekanan uap mempunyai **maksimum**, dan karena tekanan uap tinggi berarti titik didih rendah, kurva titik didih mempunyai **minimum**. Pada komposisi itu, garis titik gelembung dan garis titik embun bersentuhan: cairan dan uapnya mempunyai komposisi yang **sama**. Campuran seperti itu disebut **azeotrop** (dari bahasa Yunani: "mendidih tanpa berubah"). Gambar 11.3 memperlihatkan contoh paling terkenal, etanol–air.

![Gambar 11.3 Diagram suhu–komposisi etanol–air pada 1 atm, dihitung dari tekanan uap kedua zat dan koefisien aktivitas model van Laar. Kedua garis bersentuhan di azeotrop bertitik didih minimum, sekitar 78,2 °C. Distilasi dari sisi kiri (larutan encer) hanya dapat mencapai azeotrop, tidak melewatinya.](fig/b11-azeotrop.png){width=72%}

Mengapa azeotrop membatasi distilasi? Ikuti tangga distilasi seperti Gambar 11.2, mulai dari larutan etanol encer di sisi kiri. Setiap langkah memperkaya etanol, tetapi langkah-langkahnya makin kecil ketika mendekati azeotrop, dan berhenti di sana, karena di titik itu uap tidak lagi berbeda dari cairan. Tidak ada jumlah pelat yang dapat membawa komposisi melewati azeotrop. Yang keluar dari puncak kolom adalah azeotrop, dan yang tertinggal di dasar adalah air.

::: {.contoh}
**Contoh 11.7 · Batas 95,6%**

Azeotrop etanol–air pada 1 atm berisi 95,6% massa etanol dan mendidih pada 78,15 °C. (a) Hitung fraksi molnya. (b) Model pada Gambar 11.3 meramalkan azeotrop pada $x_\text{etanol} = 0{,}915$ dan 78,2 °C. Seberapa baik ramalan itu?

**Penyelesaian.** (a) Dalam 100 g: etanol $95{,}6/46{,}07 = 2{,}075$ mol, air $4{,}4/18{,}02 = 0{,}244$ mol. $x_\text{etanol} = 2{,}075/2{,}319 = 0{,}895$.

(b) Suhu tepat sampai 0,1 °C; komposisinya meleset 0,02 dalam fraksi mol.

**Memahami hasil.** Azeotrop terletak sangat dekat dengan etanol murni, dan titik didihnya hanya 0,2 °C di bawah etanol murni (78,3 °C). Karena kedua garis begitu rapat di daerah itu, kesalahan kecil pada koefisien aktivitas menggeser letak azeotrop cukup jauh. Model van Laar dua parameter menangkap gambaran keseluruhan dengan baik, tetapi untuk merancang kolom industri dipakai model dengan lebih banyak parameter.
:::

::: {.terapan}
**Membuat etanol absolut.** Etanol untuk campuran bensin harus hampir bebas air, karena air memisah dari bensin dan merusak mesin. Ada beberapa cara melewati azeotrop. Cara lama adalah **distilasi azeotropik**: tambahkan zat ketiga seperti sikloheksana, yang membentuk azeotrop baru tiga komponen dengan titik didih lebih rendah lagi dan membawa air keluar dari puncak kolom, sementara etanol murni turun ke dasar. Cara modern yang lebih hemat energi adalah **saringan molekul** (zeolit 3A), kristal berpori dengan lubang 0,3 nm yang cukup besar untuk molekul air tetapi terlalu kecil untuk etanol. Karena batas azeotrop adalah sifat kesetimbangan cair–uap, cara apa pun yang tidak bergantung pada kesetimbangan itu dapat melewatinya.
:::

Penyimpangan **negatif** yang besar menghasilkan kebalikannya: tekanan uap minimum, sehingga **azeotrop bertitik didih maksimum**. Contohnya asam klorida dan air, yang membentuk azeotrop berisi 20,2% massa HCl dan mendidih pada 108,6 °C, lebih tinggi daripada air. Bila larutan HCl encer didistilasi, air lebih dulu keluar dan larutan di labu makin pekat sampai mencapai azeotrop; bila larutan pekat didistilasi, HCl lebih dulu keluar. Kedua arah berakhir pada komposisi yang sama di labu. Komposisi azeotrop ini begitu tertentu pada tekanan tertentu sehingga dulu dipakai sebagai larutan baku untuk titrasi. Aseton–kloroform, yang ikatan hidrogennya kita bahas di subbab 10.7, juga membentuk azeotrop bertitik didih maksimum (64,5 °C).

Kapan azeotrop terbentuk? Di azeotrop, *x* = *y*, sehingga $\gamma_\text{A}p_\text{A}^* = \gamma_\text{B}p_\text{B}^*$ (keduanya sama dengan tekanan total). Model larutan reguler membuat syarat ini dapat dihitung.

::: {.contoh}
**Contoh 11.8 · Syarat azeotrop pada larutan reguler**

Dua cairan dengan $p_\text{A}^*/p_\text{B}^* = 1{,}50$ pada suatu suhu membentuk larutan reguler dengan β = 1,20. (a) Apakah terbentuk azeotrop? Bila ya, pada komposisi berapa? (b) Secara umum, berapa β minimum agar azeotrop terbentuk?

**Penyelesaian.** (a) Dengan $\ln\gamma_\text{A} = \beta x_\text{B}^2$ dan $\ln\gamma_\text{B} = \beta x_\text{A}^2$, syarat $\gamma_\text{A}p_\text{A}^* = \gamma_\text{B}p_\text{B}^*$ menjadi
$$
\ln\frac{p_\text{A}^*}{p_\text{B}^*} = \beta(x_\text{A}^2 - x_\text{B}^2) = \beta(x_\text{A} - x_\text{B}) = \beta(2x_\text{A} - 1) ,
$$
karena $x_\text{A} + x_\text{B} = 1$. Maka $x_\text{A} = \tfrac12 + \ln1{,}50/(2 \times 1{,}20) = 0{,}5 + 0{,}169 = 0{,}669$. Komposisi ini di antara 0 dan 1, sehingga azeotrop terbentuk.

(b) Penyelesaian berada di antara 0 dan 1 bila $|\ln(p_\text{A}^*/p_\text{B}^*)| < |\beta|$. Untuk pasangan ini, $|\beta| > \ln1{,}50 = 0{,}405$.

**Memahami hasil.** Azeotrop terbentuk bila penyimpangan dari Raoult (diukur oleh β) lebih besar daripada perbedaan kemudahan menguap kedua komponen (diukur oleh $\ln(p_\text{A}^*/p_\text{B}^*)$). Etanol dan air mempunyai tekanan uap yang cukup dekat dan penyimpangan yang cukup besar, sehingga azeotrop tidak terhindarkan. Benzena dan toluena mempunyai tekanan uap yang berbeda tiga kali lipat dan β hampir nol, sehingga tidak ada azeotrop.
:::

::: {.kuis}
**Kuis cepat 11.4** Larutan HCl 10% massa didistilasi pada 1 atm. Apa yang keluar lebih dulu, dan bagaimana komposisi larutan di labu berubah?
:::


## 11.5 Cairan yang tidak bercampur sempurna

Penyimpangan positif yang **sangat** besar membawa akibat yang lebih dramatis: kedua cairan berhenti bercampur. Fenol dan air pada suhu kamar, atau anilina dan heksana, membentuk dua lapisan cair. Di Bab 10 kita mencatat bahwa model larutan reguler meramalkan pemisahan bila β > 2. Kini kita dapat melihat mengapa.

Energi Gibbs pencampuran per mol larutan reguler adalah

$$
\frac{\Delta_\text{mix}G_\text{m}}{RT} = x\ln x + (1 - x)\ln(1 - x) + \beta x(1 - x) , \qquad \text{(11.4)}
$$

dengan *x* fraksi mol B. Suku logaritma (entropi) selalu negatif dan paling dalam di *x* = 0,5. Suku β (entalpi) positif bila β > 0 dan paling besar di tengah juga. Bila β kecil, entropi menang dan kurvanya cekung ke atas di mana-mana: satu fasa. Bila β besar, entalpi "menggembungkan" bagian tengah kurva ke atas, sehingga kurva mempunyai dua lembah. Campuran di antara kedua lembah dapat menurunkan *G* dengan terpisah menjadi dua fasa yang komposisinya di dasar lembah-lembah itu.

Batasnya adalah ketika kelengkungan di tengah tepat nol. Turunan kedua (11.4) adalah $1/x + 1/(1 - x) - 2\beta$, yang di *x* = 0,5 bernilai $4 - 2\beta$. Kelengkungan hilang bila β = 2. Karena β = *w*/*RT*, pemisahan terjadi di bawah suatu suhu:

::: {.inti}
$$
T_\text{c} = \frac{w}{2R} . \qquad \text{(11.5)}
$$
**Suhu kritis kelarutan atas** menurut model larutan reguler. Di atas $T_\text{c}$, kedua cairan bercampur dalam segala perbandingan; di bawahnya, campuran dengan komposisi menengah terpisah menjadi dua fasa cair.
:::

Komposisi kedua fasa pada suhu tertentu ditentukan oleh syarat kesetimbangan fasa yang sudah kita kenal: potensial kimia setiap komponen sama di kedua fasa. Untuk model reguler yang simetris, kedua fasa mempunyai komposisi *x* dan 1 − *x*. Potensial kimia B dalam larutan reguler adalah $\mu_\text{B} = \mu_\text{B}^* + RT\ln x_\text{B} + w\,x_\text{A}^2$ (dari (10.15)). Menyamakannya di kedua lapisan, $RT\ln x + w(1 - x)^2 = RT\ln(1 - x) + w\,x^2$, lalu membagi dengan *RT* dan memakai $x^2 - (1 - x)^2 = 2x - 1$, memberi

$$
\ln\frac{x}{1 - x} = \beta(2x - 1) . \qquad \text{(11.6)}
$$

Menyelesaikan (11.6) untuk berbagai β memberi **kurva kelarutan** pada Gambar 11.4.

![Gambar 11.4 Kurva kelarutan menurut model larutan reguler, dengan suhu dinyatakan relatif terhadap suhu kritis kelarutan. Di bawah kurva, campuran terpisah menjadi dua fasa cair; garis hubung menghubungkan komposisi kedua lapisan. Di puncak kurva, $T = T_\text{c}$, kedua lapisan menjadi sama.](fig/b11-larut.png){width=70%}

::: {.contoh}
**Contoh 11.9 · Dua lapisan dari model reguler**

Campuran dua cairan mempunyai *w* = 5,00 kJ mol⁻¹. (a) Hitung suhu kritis kelarutannya. (b) Pada suhu berapa β = 2,5, dan berapa komposisi kedua lapisan pada suhu itu?

**Penyelesaian.** (a) $T_\text{c} = 5000/(2 \times 8{,}314) = 301$ K, atau 28 °C.

(b) $T = w/(2{,}5R) = 241$ K, yaitu $0{,}80\,T_\text{c}$. Persamaan (11.6) dengan β = 2,5 diselesaikan dengan mencoba nilai: pada *x* = 0,145, ruas kiri $\ln(0{,}145/0{,}855) = -1{,}775$ dan ruas kanan $2{,}5(0{,}290 - 1) = -1{,}775$. Kedua lapisan berisi $x_\text{B} = 0{,}145$ dan 0,855.

**Memahami hasil.** Pada 20% di bawah suhu kritis, kedua lapisan sudah cukup berbeda: satu kaya A dengan 14,5% B, yang lain kaya B dengan 14,5% A. Makin rendah suhu, makin "murni" setiap lapisan. Di dekat $T_\text{c}$, kedua lapisan hampir sama, dan seperti pada titik kritis cair–gas di Bab 8, campuran tampak keruh berkilau karena fluktuasi komposisi.
:::

Campuran nyata jarang simetris, tetapi gambarannya sama. Fenol–air mempunyai suhu kritis kelarutan atas 66,8 °C pada sekitar 34% massa fenol. Di bawah suhu itu, campuran dengan komposisi menengah terpisah menjadi lapisan kaya air dan lapisan kaya fenol.

::: {.contoh}
**Contoh 11.10 · Fenol dan air pada 50 °C**

Pada 50 °C, campuran fenol–air terpisah menjadi lapisan berisi 11% massa fenol dan lapisan berisi 62% massa fenol. Sebanyak 40 g fenol dicampur dengan 60 g air pada suhu itu. Berapa massa setiap lapisan, dan berapa fenol di setiap lapisan?

**Penyelesaian.** Komposisi keseluruhan 40% massa. Aturan tuas dalam satuan massa:
$$
\frac{m_\text{kaya fenol}}{m_\text{total}} = \frac{0{,}40 - 0{,}11}{0{,}62 - 0{,}11} = 0{,}569 .
$$
Lapisan kaya fenol 56,9 g (berisi $0{,}62 \times 56{,}9 = 35{,}3$ g fenol); lapisan kaya air 43,1 g (berisi $0{,}11 \times 43{,}1 = 4{,}7$ g fenol). Jumlah fenol 40,0 g, cocok.

**Memahami hasil.** Bila campuran ini dipanaskan, kedua lapisan makin mirip, dan di atas 66,8 °C (untuk komposisi dekat 34%) mereka menyatu menjadi satu. Cara ini dipakai di laboratorium untuk menentukan suhu kritis: campuran dengan berbagai komposisi dipanaskan perlahan, dan dicatat suhu ketika kekeruhan hilang.
:::

Tidak semua pasangan mengikuti pola "bercampur bila panas". Trietilamina dan air bercampur sempurna di **bawah** 18,5 °C dan terpisah di atasnya: mereka mempunyai **suhu kritis kelarutan bawah**. Pada suhu rendah, molekul amina dan air membentuk kompleks berikatan hidrogen yang membuat mereka saling suka; pada suhu tinggi, gerak termal memutus ikatan hidrogen itu, dan ketidakcocokan dasar kedua molekul muncul kembali. Nikotina–air bahkan mempunyai keduanya: bercampur di bawah 61 °C dan di atas 210 °C, terpisah di antaranya, membentuk "pulau" dua fasa yang tertutup.

### Distilasi uap

Kasus ekstrem cairan yang tidak bercampur adalah cairan yang **sama sekali tidak saling melarutkan**, seperti air dan banyak minyak. Dalam campuran seperti itu, setiap cairan berperilaku seolah-olah ia sendirian: masing-masing memberikan tekanan uap murninya, tidak dikurangi oleh yang lain. Tekanan uap total adalah

$$
p = p_\text{A}^* + p_\text{B}^* , \qquad \text{(11.7)}
$$

lebih besar daripada tekanan uap masing-masing. Campuran mendidih ketika jumlah itu mencapai 1 atm, yaitu pada suhu **lebih rendah** daripada titik didih kedua cairan, berapa pun perbandingan jumlahnya (selama keduanya ada). Uap yang keluar berisi kedua zat dengan perbandingan mol $p_\text{A}^*/p_\text{B}^*$.

::: {.contoh}
**Contoh 11.11 · Distilasi uap klorobenzena**

Klorobenzena (*M* = 112,6 g mol⁻¹) mendidih pada 131,7 °C dan hampir tidak larut dalam air. Pada 90,9 °C, tekanan uap air 72,4 kPa dan klorobenzena 28,9 kPa. (a) Tunjukkan bahwa campuran keduanya mendidih pada 90,9 °C di bawah 1 atm. (b) Berapa gram klorobenzena tersuling per gram air?

**Penyelesaian.** (a) $72{,}4 + 28{,}9 = 101{,}3$ kPa. Campuran mendidih pada 90,9 °C.

(b) Perbandingan mol di uap sama dengan perbandingan tekanan parsial; perbandingan massa:
$$
\frac{m_\text{klorobenzena}}{m_\text{air}} = \frac{p^*_\text{klorobenzena}M_\text{klorobenzena}}{p^*_\text{air}M_\text{air}} = \frac{(28{,}9)(112{,}6)}{(72{,}4)(18{,}02)} = 2{,}49 .
$$

**Memahami hasil.** Zat yang mendidih pada 131,7 °C tersuling di bawah 91 °C, dan walaupun tekanan uapnya kurang dari separuh tekanan uap air, massa yang tersuling dua setengah kali massa air, karena molekulnya enam kali lebih berat. Distilasi uap memungkinkan zat bertitik didih tinggi yang mudah rusak oleh panas dipisahkan pada suhu di bawah 100 °C.
:::

::: {.terapan}
**Penyulingan minyak atsiri.** Indonesia adalah penghasil terbesar minyak nilam dunia, dan juga penghasil penting minyak serai wangi, cengkih, dan kenanga. Minyak-minyak ini adalah campuran senyawa terpena yang mendidih antara 150 dan 300 °C dan mudah rusak bila dipanaskan sampai suhu itu. Di penyulingan rakyat, daun atau bunga ditaruh di atas air yang dididihkan, atau uap dialirkan melewatinya. Minyak atsiri menguap bersama air pada suhu sedikit di bawah 100 °C, sesuai persamaan (11.7), lalu diembunkan. Karena minyak dan air tidak bercampur, hasil embunan memisah menjadi dua lapisan di bejana pemisah, dan minyak diambil dari lapisan atas. Tekanan uap minyak atsiri yang kecil membuat setiap kilogram minyak memerlukan banyak uap air, sehingga penyulingan berlangsung berjam-jam dan bahan bakarnya menjadi bagian besar biaya produksi.
:::

::: {.kuis}
**Kuis cepat 11.5** Mengapa titik didih campuran dua cairan yang tidak saling melarutkan tidak bergantung pada perbandingan jumlah keduanya?
:::


## 11.6 Kesetimbangan cair–padat dan eutektik

Sekarang turunkan suhu. Pada campuran dua cairan yang bercampur sempurna, salah satu komponen akhirnya mulai membeku. Kita sudah menghitung penurunan titik beku untuk larutan encer (subbab 10.5). Kini kita perluas ke seluruh rentang komposisi.

Bayangkan B padat murni yang setimbang dengan larutan cair ideal berisi B. Syarat kesetimbangannya: potensial kimia B padat sama dengan potensial kimia B di dalam larutan,
$$
\mu_\text{B}^*(s) = \mu_\text{B}^*(l) + RT\ln x_\text{B} \quad\Rightarrow\quad \ln x_\text{B} = -\frac{\mu_\text{B}^*(l) - \mu_\text{B}^*(s)}{RT} = -\frac{\Delta_\text{fus}G}{RT} .
$$
Dengan persamaan Gibbs–Helmholtz, persis seperti penurunan subbab 10.5, tetapi kini tanpa pendekatan larutan encer:

::: {.inti}
$$
\ln x_\text{B} = -\frac{\Delta_\text{fus}H}{R}\left(\frac{1}{T} - \frac{1}{T_\text{f}^*}\right) . \qquad \text{(11.8)}
$$
**Kelarutan ideal.** Fraksi mol B dalam larutan jenuh pada suhu *T*, dengan $T_\text{f}^*$ titik leleh B murni. Persamaan yang sama, dibaca terbalik, memberi suhu mulai membeku larutan dengan komposisi $x_\text{B}$.
:::

Persamaan (11.8) mengandung kejutan: **pelarut tidak muncul di dalamnya**. Dalam pendekatan larutan ideal, kelarutan suatu padatan hanya bergantung pada titik leleh dan entalpi peleburannya sendiri. Padatan dengan titik leleh rendah dan entalpi peleburan kecil mudah larut; padatan dengan titik leleh tinggi sukar larut. Ini menjelaskan aturan praktis kimia organik: di antara isomer, yang titik lelehnya paling tinggi biasanya paling sukar larut.

::: {.contoh}
**Contoh 11.12 · Kelarutan naftalena**

Naftalena meleleh pada 80,2 °C (353,4 K) dengan $\Delta_\text{fus}H = 19{,}0$ kJ mol⁻¹. Hitung kelarutan idealnya pada 25 °C. Nilai terukur dalam benzena adalah $x = 0{,}296$; dalam heksana $x = 0{,}12$.

**Penyelesaian.**
$$
\ln x = -\frac{19\,010}{8{,}314}\left(\frac{1}{298{,}15} - \frac{1}{353{,}4}\right) = -(2286)(5{,}243 \times 10^{-4}) = -1{,}199 , \qquad x = 0{,}302 .
$$

**Memahami hasil.** Dalam benzena, yang molekulnya juga aromatik dan datar seperti naftalena, kelarutan terukur hampir tepat sama dengan ramalan ideal: larutannya hampir ideal. Dalam heksana, kelarutannya hanya 40% nilai ideal, karena naftalena dan heksana menyimpang positif dari Raoult (γ ≈ 2,5). Kelarutan ideal adalah batas atas yang baik untuk pelarut yang "mirip"; pelarut yang tidak mirip melarutkan lebih sedikit. Itulah wujud termodinamika dari aturan "*like dissolves like*".
:::

Bila kedua komponen dapat membeku, dan padatannya tidak saling melarutkan, diagram suhu–komposisinya mempunyai dua garis: garis tempat A mulai membeku (dari sisi kaya A) dan garis tempat B mulai membeku (dari sisi kaya B). Keduanya turun dari titik leleh murni masing-masing dan bertemu di satu titik: **titik eutektik** (dari bahasa Yunani: "mudah meleleh"). Gambar 11.5 memperlihatkan diagram seperti itu untuk benzena dan naftalena, dihitung seluruhnya dari (11.8).

![Gambar 11.5 Diagram fasa padat–cair benzena–naftalena, dihitung dengan persamaan kelarutan ideal (11.8). Garis kiri: benzena mulai membeku; garis kanan: naftalena mulai membeku. Keduanya bertemu di titik eutektik. Di bawah garis eutektik, campuran berupa dua padatan.](fig/b11-eutektik.png){width=72%}

::: {.contoh}
**Contoh 11.13 · Titik eutektik benzena–naftalena**

Benzena: $T_\text{f}^* = 278{,}7$ K, $\Delta_\text{fus}H = 9{,}87$ kJ mol⁻¹. Naftalena: data Contoh 11.12. Tentukan suhu dan komposisi eutektik.

**Rencana.** Di titik eutektik, kedua padatan setimbang dengan larutan yang sama, sehingga (11.8) berlaku untuk keduanya sekaligus, dan $x_\text{benzena} + x_\text{naftalena} = 1$. Cari *T* yang memenuhi syarat itu dengan mencoba nilai.

**Penyelesaian.** Pada 269,6 K: dari (11.8), $x_\text{benzena} = \exp[-(9870/8{,}314)(1/269{,}6 - 1/278{,}7)] = 0{,}866$ dan $x_\text{naftalena} = \exp[-(19\,010/8{,}314)(1/269{,}6 - 1/353{,}4)] = 0{,}134$. Jumlahnya 1,000. Titik eutektik: 269,6 K (−3,5 °C), dengan $x_\text{naftalena} = 0{,}134$.

**Memahami hasil.** Campuran eutektik membeku pada suhu terendah dari semua campuran, 9 K di bawah titik beku benzena murni dan 84 K di bawah naftalena. Pada titik eutektik ada tiga fasa (dua padatan, satu larutan) dalam sistem dua komponen pada tekanan tetap, sehingga $F' = 2 - 3 + 1 = 0$: suhu dan komposisi tertentu sepenuhnya. Komposisi eutektik terletak dekat komponen yang titik lelehnya lebih rendah, karena komponen itulah yang lebih mudah "menampung" yang lain.
:::

Bagaimana diagram seperti itu ditentukan di laboratorium? Dengan **kurva pendinginan**. Leburan dengan komposisi tertentu didinginkan perlahan dan suhunya dicatat terhadap waktu. Selama hanya cairan, suhu turun mulus. Ketika satu komponen mulai membeku, kalor peleburan yang dilepaskan memperlambat pendinginan, dan kurva **patah** (berubah kemiringan). Ketika suhu eutektik tercapai, kedua komponen membeku bersama pada suhu tetap, dan kurva menjadi **datar** sampai semua cairan habis. Panjang bagian datar itu sebanding dengan banyaknya cairan eutektik. Campuran yang tepat berkomposisi eutektik tidak mempunyai patahan, hanya bagian datar, seperti zat murni.

::: {.contoh}
**Contoh 11.14 · Kurva pendinginan solder**

Timah meleleh pada 232 °C dan timbal pada 327 °C. Paduan timah–timbal mempunyai titik eutektik pada 183 °C dan 61,9% massa timah. (a) Gambarkan kurva pendinginan untuk paduan 30% timah, yang mulai membeku pada sekitar 255 °C. (b) Mengapa solder elektronik klasik dibuat dengan komposisi sekitar 63% timah?

**Penyelesaian.** (a) Dari suhu tinggi, suhu turun mulus sampai 255 °C. Di sana kurva patah: padatan kaya timbal mulai mengendap dan cairan yang tersisa makin kaya timah, sehingga suhu terus turun tetapi lebih lambat. Pada 183 °C cairan sudah mencapai komposisi eutektik dan kurva datar sampai seluruh cairan membeku. Setelah itu suhu turun mulus lagi.

(b) Paduan eutektik meleleh dan membeku pada satu suhu, tanpa rentang "lembek" di antara padat dan cair. Solder yang membeku tajam tidak bergeser ketika komponen digerakkan sedikit selama pendinginan, sehingga sambungannya lebih andal. Suhu lelehnya juga yang terendah dari semua paduan timah–timbal, sehingga komponen elektronik tidak kepanasan.

**Memahami hasil.** Pada paduan logam nyata, kedua logam saling melarutkan sedikit dalam keadaan padat, sehingga fasa padatnya bukan timbal atau timah murni tetapi larutan padat kaya timbal dan kaya timah. Diagramnya sedikit lebih rumit, tetapi bentuk dasarnya, dua garis yang turun ke titik eutektik, tetap sama.
:::

::: {.terapan}
**Dari solder ke silikon murni.** Karena timbal beracun, solder elektronik modern memakai paduan timah–perak–tembaga (sekitar 96,5% Sn, 3% Ag, 0,5% Cu), yang juga hampir eutektik dan meleleh pada 217 °C. Prinsip kesetimbangan padat–cair juga dipakai sebaliknya, untuk **memurnikan**. Garis-garis pada Gambar 11.5 menunjukkan bahwa padatan yang mengendap dari cairan lebih murni daripada cairannya. Dalam **pemurnian zona**, batang silikon dilewatkan perlahan melalui pemanas yang melelehkan hanya satu zona tipis. Ketika zona leleh bergerak sepanjang batang, padatan yang membeku di belakangnya lebih murni, dan pengotor terbawa bersama zona leleh ke ujung batang. Setelah beberapa kali lewat, silikon untuk chip komputer mencapai kemurnian sembilan angka sembilan (99,9999999%).
:::

Diagram air–garam yang dipakai untuk menjelaskan garam di jalan (subbab 10.5) juga diagram eutektik. Garis kiri adalah garis beku es, yang turun dari 0 °C ketika garam ditambahkan; garis kanan adalah garis kelarutan garam (sebagai NaCl·2H₂O pada suhu rendah).

::: {.contoh}
**Contoh 11.15 · Eutektik air–garam**

Titik eutektik NaCl–air terletak pada −21,1 °C dan 23,3% massa NaCl. (a) Berapa molalitas NaCl larutan eutektik? (b) Berapa titik beku yang diramalkan rumus penurunan titik beku ideal untuk molalitas itu?

**Penyelesaian.** (a) Dalam 100 g larutan: 23,3 g NaCl (0,399 mol) dalam 76,7 g air. $b = 0{,}399/0{,}0767 = 5{,}20$ mol kg⁻¹.

(b) Dengan dua ion per satuan rumus: $\Delta T_\text{f} = (1{,}86)(2)(5{,}20) = 19{,}3$ K, titik beku −19,3 °C.

**Memahami hasil.** Rumus larutan encer ideal meleset hanya 2 K, walaupun larutannya sangat pekat. Kebetulan ini terjadi karena dua penyimpangan saling mengimbangi sebagian: ion-ion menurunkan aktivitas satu sama lain (Debye–Hückel), tetapi hidrasi ion yang kuat "mengikat" sebagian air sehingga air bebasnya lebih sedikit. Di bawah −21,1 °C, tidak ada larutan garam yang tetap cair; inilah batas bawah garam untuk mencairkan es di jalan. Untuk daerah yang lebih dingin dipakai CaCl₂, yang eutektiknya −51 °C.
:::

Tidak semua campuran padat–cair sesederhana ini. Bila A dan B membentuk **senyawa** padat, misalnya hidrat garam atau senyawa antarlogam, diagramnya tampak seperti dua diagram eutektik yang ditempel berdampingan, dengan senyawa itu di tengah sebagai "komponen" ketiga yang meleleh pada suhunya sendiri (peleburan **kongruen**). Beberapa senyawa terurai sebelum meleleh menjadi padatan lain dan cairan (peleburan **inkongruen**). Diagram fasa logam dan keramik yang dipakai dalam metalurgi dapat sangat rumit, tetapi semuanya disusun dari unsur-unsur yang sama: daerah satu fasa, daerah dua fasa dengan garis hubung, dan titik-titik tiga fasa tempat *F*′ = 0.

::: {.kuis}
**Kuis cepat 11.6** Mengapa kurva pendinginan campuran eutektik tidak mempunyai patahan, hanya bagian datar?
:::


## 11.7 Diagram segitiga tiga komponen

Untuk tiga komponen, aturan fasa memberi $F = 5 - P$. Pada suhu dan tekanan tetap, $F'' = 3 - P$: satu fasa mempunyai dua derajat kebebasan (dua fraksi mol bebas), sehingga komposisinya dapat digambarkan pada bidang. Cara yang paling praktis adalah **diagram segitiga sama sisi**.

Setiap sudut segitiga menyatakan satu komponen murni. Setiap sisi menyatakan campuran dua komponen yang berada di kedua ujungnya. Setiap titik di dalam segitiga menyatakan campuran ketiganya, dan fraksi setiap komponen dibaca sebagai jarak titik itu dari sisi di **seberang** sudut komponen tersebut: di sudut, fraksinya 1; di sisi seberangnya, 0. Garis-garis yang sejajar dengan satu sisi adalah garis dengan fraksi tetap untuk komponen di sudut seberangnya. Sifat geometris segitiga sama sisi menjamin bahwa ketiga fraksi selalu berjumlah satu.

![Gambar 11.6 Diagram segitiga air–kloroform–asam asetat pada suhu dan tekanan tetap (skematis). Air dan kloroform hampir tidak bercampur (sisi bawah), tetapi asam asetat larut dalam keduanya. Di bawah kurva, campuran terpisah menjadi dua lapisan; garis hubung menghubungkan komposisi lapisan yang setimbang. Titik P berisi 20% air, 30% kloroform, dan 50% asam asetat.](fig/b11-segitiga.png){width=66%}

Gambar 11.6 memperlihatkan sistem yang khas untuk ekstraksi. Air dan kloroform hampir tidak saling melarutkan, sehingga hampir seluruh sisi bawah adalah daerah dua fasa. Asam asetat larut dalam keduanya. Ketika asam asetat ditambahkan, kedua lapisan saling melarutkan makin banyak, daerah dua fasa menyempit, dan akhirnya, di atas kurva, ketiganya bercampur menjadi satu fasa. Garis hubung di daerah dua fasa miring: asam asetat tidak terbagi sama rata di antara kedua lapisan.

::: {.contoh}
**Contoh 11.16 · Membaca dan mencampur**

(a) Jelaskan bagaimana titik P pada Gambar 11.6 menyatakan 20% air, 30% kloroform, dan 50% asam asetat. (b) Sebanyak 50 g campuran P dicampur dengan 50 g asam asetat murni. Di mana letak campuran baru pada diagram?

**Penyelesaian.** (a) P terletak pada garis mendatar setengah jalan ke puncak (asam asetat 50%), pada garis sejajar sisi kanan yang berjarak 0,2 dari sisi kanan menuju sudut air (air 20%), dan sisanya kloroform 30%.

(b) Komposisi baru, dalam 100 g: asam asetat $25 + 50 = 75$ g, air 10 g, kloroform 15 g, yaitu 10% air, 15% kloroform, 75% asam asetat. Titik ini terletak pada garis lurus dari P ke sudut asam asetat, tepat di tengahnya.

**Memahami hasil.** Mencampur dua campuran selalu memberi titik pada garis lurus yang menghubungkan keduanya, dan letaknya ditentukan oleh aturan tuas. Menambahkan satu komponen murni menggerakkan titik lurus menuju sudut komponen itu. Kedua sifat ini membuat diagram segitiga sangat berguna untuk merancang ekstraksi: setiap langkah pencampuran dan pemisahan dapat diikuti dengan penggaris.
:::

::: {.kuis}
**Kuis cepat 11.7** Pada diagram segitiga, di mana letak semua campuran yang perbandingan air terhadap kloroformnya 1 : 1?
:::


## 11.8 Ekstraksi dan sistem tiga komponen dalam praktik

**Ekstraksi pelarut** memanfaatkan sistem tiga komponen yang paling sederhana: zat terlarut B yang terbagi di antara dua pelarut yang tidak bercampur, misalnya air dan pelarut organik. Pada kesetimbangan, potensial kimia B sama di kedua lapisan. Bila keduanya larutan encer ideal, $\mu_\text{B} = \mu_\text{B}^\circ + RT\ln(c_\text{B}/c^\circ)$ di setiap lapisan, dengan $\mu_\text{B}^\circ$ yang berbeda untuk setiap pelarut. Menyamakan keduanya:

::: {.inti}
$$
K = \frac{c_\text{B}(\text{org})}{c_\text{B}(\text{air})} = \exp\left(-\frac{\mu_\text{B}^\circ(\text{org}) - \mu_\text{B}^\circ(\text{air})}{RT}\right) . \qquad \text{(11.9)}
$$
**Hukum distribusi Nernst.** Perbandingan konsentrasi zat terlarut di kedua lapisan tetap pada suhu tertentu, dan ditentukan oleh selisih potensial kimia standarnya di kedua pelarut.
:::

Inilah penjelasan kuantitatif dari Contoh 9.6: iodin terbagi dengan $K = 85$ antara CCl₄ dan air, yang berarti potensial kimia standarnya di dalam CCl₄ lebih rendah $RT\ln85 = 11{,}0$ kJ mol⁻¹ daripada di dalam air.

Berapa banyak zat terambil dalam satu kali ekstraksi? Misalkan $n_0$ mol B mula-mula ada dalam volume $V_\text{a}$ air, dan dikocok dengan volume $V_\text{o}$ pelarut organik. Bila $n$ mol tertinggal di air, maka $n_0 - n$ pindah ke pelarut organik, dan $K = [(n_0 - n)/V_\text{o}]/(n/V_\text{a})$. Fraksi yang tertinggal:

$$
\frac{n}{n_0} = \frac{1}{1 + KV_\text{o}/V_\text{a}} . \qquad \text{(11.10)}
$$

Bila ekstraksi diulang *k* kali dengan pelarut segar setiap kali, fraksi yang tertinggal dipangkatkan *k*.

::: {.contoh}
**Contoh 11.17 · Sekali banyak atau berkali-kali sedikit?**

Iodin dalam 100 mL air diekstraksi dengan total 50 mL CCl₄ (*K* = 85). Bandingkan fraksi iodin yang tertinggal di air bila pelarut dipakai (a) sekaligus, (b) dalam dua bagian 25 mL, (c) dalam tiga bagian 16,7 mL.

**Penyelesaian.** (a) $KV_\text{o}/V_\text{a} = (85)(50/100) = 42{,}5$: tertinggal $1/43{,}5 = 0{,}023$, atau 2,3%.

(b) $KV_\text{o}/V_\text{a} = 21{,}25$ setiap kali: tertinggal $(1/22{,}25)^2 = 0{,}0020$, atau 0,20%.

(c) $KV_\text{o}/V_\text{a} = 14{,}2$: tertinggal $(1/15{,}2)^3 = 0{,}000\,29$, atau 0,03%.

**Memahami hasil.** Dengan pelarut yang sama banyaknya, membaginya menjadi tiga bagian mengurangi sisa delapan puluh kali lipat. Ini aturan praktis yang diajarkan di setiap laboratorium organik: ekstraksi berulang dengan sedikit pelarut selalu lebih efisien. Alasannya matematis: setiap ekstraksi mengambil **fraksi** tetap dari yang tersisa, sehingga pengulangan memberi penurunan eksponensial.
:::

Ekstraksi sangat penting ketika *K* tidak besar. Untuk zat dengan *K* = 2, satu kali ekstraksi dengan volume pelarut sama hanya mengambil dua pertiga; untuk memperoleh 99% diperlukan lima kali ekstraksi. Dalam industri, ekstraksi dilakukan **berlawanan arah** di kolom atau rangkaian bejana: pelarut segar masuk dari satu ujung dan larutan umpan dari ujung lain, sehingga pada setiap tahap pelarut bertemu larutan yang komposisinya paling cocok. Prinsipnya sama dengan pelat-pelat distilasi: sederet tahap kesetimbangan yang masing-masing memperkaya sedikit.

::: {.terapan}
**Ekstraksi dalam industri dan analisis.** Penisilin dimurnikan dari kaldu fermentasi dengan ekstraksi ke butil asetat pada pH rendah, tempat penisilin tidak bermuatan dan lebih suka pelarut organik, lalu dikembalikan ke air pada pH tinggi, tempat ia bermuatan. Mengubah pH mengubah μ° efektif zat terlarut di dalam air, sehingga *K* dapat "dinyalakan" dan "dimatikan". Cara yang sama dipakai untuk memisahkan logam: ion uranium dan logam tanah jarang diekstraksi ke kerosin dengan bantuan senyawa pengompleks seperti tributil fosfat. Di laboratorium analisis, ekstraksi fase padat (SPE) memakai prinsip yang sama dengan fase organik yang terikat pada butir silika.
:::

Penambahan zat ketiga juga dapat **mengurangi** kelarutan. Bila garam dilarutkan dalam campuran air dan pelarut organik yang bercampur, seperti air dan aseton atau air dan etanol, ion-ion garam mengikat air begitu kuat sehingga potensial kimia pelarut organik di dalam air naik, dan campuran terpisah menjadi dua lapisan. Gejala ini disebut ***salting out***, dan dipakai untuk memisahkan pelarut organik dari air, serta untuk mengendapkan protein dengan amonium sulfat di laboratorium biokimia.

::: {.kuis}
**Kuis cepat 11.8** Suatu zat mempunyai *K* = 1 di antara eter dan air. Berapa kali ekstraksi dengan volume eter sama dengan volume air diperlukan agar 99% zat itu terambil?
:::


## 11.9 Larutan padat dan pemurnian zona

Diagram eutektik di subbab 11.6 menganggap kedua komponen sama sekali tidak saling melarutkan dalam keadaan padat: kristal A hanya berisi A, kristal B hanya berisi B. Untuk benzena dan naftalena anggapan itu baik, karena molekulnya terlalu berbeda untuk saling menggantikan di kisi kristal. Tetapi tembaga dan nikel, misalnya, mempunyai jari-jari atom yang hampir sama (128 dan 125 pm) dan kisi kristal yang sama (kubus berpusat muka). Atom nikel dapat menempati kedudukan atom tembaga di kisi tanpa merusaknya. Paduan Cu–Ni dengan komposisi berapa pun membentuk satu fasa padat yang homogen, yang disebut **larutan padat**. Seperti apa diagram fasanya?

### Diagram lensa

Bila larutan cair maupun larutan padat keduanya ideal, syarat kesetimbangan untuk setiap komponen *i* adalah kesamaan potensial kimianya di kedua fasa. Dengan cara yang sama seperti penurunan kelarutan ideal (11.8), syarat itu memberi
$$
\frac{x_i^\text{cair}}{x_i^\text{padat}} = \exp\left[-\frac{\Delta_\text{fus}H_i}{R}\left(\frac{1}{T} - \frac{1}{T_{\text{f},i}}\right)\right] \equiv K_i . \qquad \text{(11.11)}
$$
Pada suhu tertentu, $K_\text{Cu}$ dan $K_\text{Ni}$ dapat dihitung, dan dua persamaan $x_\text{Cu}^\text{padat} + x_\text{Ni}^\text{padat} = 1$ serta $K_\text{Cu}x_\text{Cu}^\text{padat} + K_\text{Ni}x_\text{Ni}^\text{padat} = 1$ menentukan komposisi kedua fasa. Hasilnya, untuk setiap suhu antara titik leleh kedua logam, adalah dua titik: komposisi cairan (pada **likuidus**) dan komposisi padatan (pada **solidus**) yang setimbang. Kedua kurva membentuk diagram berbentuk lensa (Gambar 11.7).

![Gambar 11.7 Diagram fasa Cu–Ni yang dihitung dari model larutan ideal untuk fasa cair dan padat, dengan titik leleh dan entalpi peleburan kedua logam murni. Di antara likuidus dan solidus, cairan dan larutan padat berada bersama; garis mendatar pada 1500 K menghubungkan komposisi kedua fasa itu.](fig/b11-lensa.png){width=72%}

Bentuk ini sama dengan diagram suhu–komposisi untuk distilasi campuran ideal (subbab 11.3), dan itu bukan kebetulan: matematikanya sama, hanya peran "cair dan uap" diganti "padat dan cair". Padatan yang membeku selalu lebih kaya akan komponen dengan titik leleh lebih tinggi, sebagaimana uap selalu lebih kaya akan komponen yang lebih mudah menguap. Aturan tuas (subbab 11.2) berlaku tanpa perubahan untuk menghitung banyaknya kedua fasa.

::: {.contoh}
**Contoh 11.18 · Membekukan paduan Cu–Ni**

Untuk tembaga, $T_\text{f}$ = 1357,8 K dan Δ$_\text{fus}$*H* = 13,26 kJ mol⁻¹; untuk nikel, 1728,3 K dan 17,48 kJ mol⁻¹. Anggap kedua fasa ideal. (a) Pada 1500 K, berapa komposisi cairan dan padatan yang setimbang? (b) Lelehan paduan dengan $x_\text{Ni}$ = 0,38 didinginkan perlahan sampai 1500 K. Berapa fraksi mol bahan yang sudah membeku?

**Penyelesaian.** (a) Dari (11.11) pada 1500 K:
$$
K_\text{Cu} = \exp\left[-\frac{13\,260}{8{,}314}\left(\frac{1}{1500} - \frac{1}{1357{,}8}\right)\right] = 1{,}118 , \qquad K_\text{Ni} = \exp\left[-\frac{17\,480}{8{,}314}\left(\frac{1}{1500} - \frac{1}{1728{,}3}\right)\right] = 0{,}831 .
$$
Maka $x_\text{Cu}^\text{padat} = (1 - K_\text{Ni})/(K_\text{Cu} - K_\text{Ni}) = 0{,}589$, sehingga padatan berisi $x_\text{Ni}$ = 0,411. Cairannya berisi $x_\text{Cu}^\text{cair} = K_\text{Cu}(0{,}589) = 0{,}659$, yaitu $x_\text{Ni}$ = 0,341.

(b) Dengan aturan tuas, fraksi padat $= (0{,}38 - 0{,}341)/(0{,}411 - 0{,}341) = 0{,}56$.

**Memahami hasil.** Pada 1500 K, lebih dari separuh bahan sudah membeku, dan padatan yang terbentuk berisi nikel 7 poin persen lebih banyak daripada cairan di sekitarnya. Bila pendinginan berlangsung cepat, atom di dalam butir kristal tidak sempat berdifusi untuk menyamakan komposisi, sehingga pusat setiap butir kaya nikel dan tepinya kaya tembaga. Gejala ini, yang disebut **segregasi**, membuat paduan cor sering harus dipanaskan ulang (anil) supaya komposisinya merata. Model ideal ini hanya pendekatan; diagram Cu–Ni yang terukur sedikit lebih lebar, karena kedua larutan tidak sepenuhnya ideal.
:::

### Senyawa yang meleleh kongruen dan tak kongruen

Subbab 11.6 menyinggung bahwa A dan B dapat membentuk senyawa padat. Bila senyawa itu meleleh menjadi cairan yang komposisinya sama dengan senyawa itu sendiri, peleburannya disebut **kongruen**, dan diagramnya berupa dua diagram eutektik berdampingan dengan maksimum di komposisi senyawa. Contohnya Mg₂Si, yang meleleh kongruen pada sekitar 1100 °C.

Tidak semua senyawa sebaik itu. Natrium sulfat dekahidrat (garam Glauber, Na₂SO₄·10H₂O) tidak meleleh pada 32,4 °C, melainkan **terurai** menjadi padatan lain (Na₂SO₄ anhidrat) dan larutan jenuh yang komposisinya berbeda. Peleburan semacam ini disebut **tak kongruen**, dan suhu tempat tiga fasa itu berada bersama disebut **titik peritektik**. Pada titik itu, menurut aturan fasa untuk dua komponen pada tekanan tetap ($F' = C - P + 1 = 2 - 3 + 1 = 0$), suhu tertentu tunggal, sehingga kurva pendinginan memperlihatkan bagian datar, seperti pada titik eutektik. Garam Glauber dipakai sebagai bahan penyimpan kalor di bangunan justru karena titik peritektiknya dekat suhu ruang: ia menyerap kalor besar ketika "meleleh" pada siang hari dan melepasnya kembali pada malam hari.

### Pemurnian zona

Diagram lensa mempunyai akibat praktis yang sangat penting: bila sedikit kotoran B terdapat dalam A, padatan yang membeku dari lelehan **tidak** mempunyai komposisi yang sama dengan lelehannya. Perbandingan konsentrasi kotoran di padatan terhadap di cairan yang setimbang disebut **koefisien distribusi** *k*:
$$
k = \frac{C_\text{padat}}{C_\text{cair}} .
$$
Untuk kebanyakan kotoran dalam silikon, *k* jauh lebih kecil dari 1 (untuk besi dalam silikon sekitar 10⁻⁵, untuk fosfor 0,35). Kotoran lebih suka tinggal di cairan.

W. G. Pfann (1952) memanfaatkan hal ini dalam **pemurnian zona**. Batang padat dilewatkan perlahan melalui pemanas cincin, sehingga hanya satu zona sempit sepanjang *L* yang meleleh. Ketika zona itu bergerak sepanjang batang, padatan yang membeku di belakangnya mengambil kotoran sebanyak *k* kali kadar di cairan, dan sisanya terbawa maju oleh zona. Setelah satu lintasan, kadar kotoran pada jarak *x* dari ujung awal adalah
$$
\frac{C(x)}{C_0} = 1 - (1 - k)\,e^{-kx/L} , \qquad \text{(11.12)}
$$
dengan $C_0$ kadar awal yang seragam. Kotoran menumpuk di ujung akhir batang, yang kemudian dipotong dan dibuang.

![Gambar 11.8 Kadar kotoran sepanjang batang setelah satu lintasan pemurnian zona, menurut (11.12). Makin kecil koefisien distribusi *k*, makin bersih bagian awal batang. Lintasan berulang menurunkan kadar lebih jauh.](fig/b11-zona.png){width=76%}

::: {.contoh}
**Contoh 11.19 · Satu lintasan pemurnian zona**

Batang silikon mengandung kotoran dengan *k* = 0,10 secara seragam. Setelah satu lintasan zona, berapa kadar kotoran relatif di ujung awal (*x* = 0), pada *x* = *L*, dan pada *x* = 5*L*? Bagaimana bila *k* = 0,50?

**Penyelesaian.** Untuk *k* = 0,10: pada *x* = 0, $C/C_0 = 1 - 0{,}90 = 0{,}10$; pada *x* = *L*, $1 - 0{,}90\,e^{-0{,}10} = 0{,}19$; pada *x* = 5*L*, $1 - 0{,}90\,e^{-0{,}50} = 0{,}45$. Untuk *k* = 0,50: 0,50; 0,70; 0,96.

**Memahami hasil.** Satu lintasan sudah menurunkan kotoran sepuluh kali di ujung awal bila *k* = 0,1, tetapi hanya dua kali bila *k* = 0,5. Dengan puluhan lintasan, kotoran dengan *k* kecil dapat diturunkan sampai tingkat bagian per miliar, kemurnian yang diperlukan silikon untuk transistor. Prinsipnya sama dengan distilasi bertingkat (subbab 11.3): setiap lintasan adalah satu "pelat teoretis", dan pemisahan menumpuk karena satu fasa selalu sedikit lebih kaya akan satu komponen daripada fasa lainnya.
:::

::: {.kuis}
**Kuis cepat 11.9** Mengapa garam dapur dan air membentuk diagram eutektik, sedangkan tembaga dan nikel membentuk larutan padat? Petunjuk: bandingkan ukuran dan jenis partikelnya.
:::

### Menuju bab berikutnya

Dalam tiga bab terakhir, potensial kimia menjelaskan semua kesetimbangan **fisika**: zat murni yang berubah fasa, pelarut yang bergerak melewati membran, campuran yang mendidih, membeku, atau terpisah menjadi lapisan. Dalam setiap kasus, zat berpindah dari satu fasa ke fasa lain sampai potensial kimianya sama di mana-mana.

Kesetimbangan **kimia** mengikuti prinsip yang sama dengan satu perubahan: kini zat tidak hanya berpindah tempat, tetapi berubah menjadi zat lain. Reaksi berlangsung sampai jumlah potensial kimia pereaksi, ditimbang dengan koefisien stoikiometri, sama dengan jumlah potensial kimia hasil. Bab 12 menunjukkan bahwa dari syarat sederhana itu, dan dari rumus $\mu = \mu^\circ + RT\ln a$ yang kita kumpulkan di Bab 9 dan 10, muncul tetapan kesetimbangan dan hubungan terkenal $\Delta_\text{r}G^\circ = -RT\ln K$.

