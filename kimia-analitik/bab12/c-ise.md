## 12.9 Elektrode selektif ion dan potensiometri langsung

Pada Contoh 12.17, sedikit kepekaan kaca terhadap Na⁺ menimbulkan galat ketika kita ingin mengukur pH. Sekarang bayangkan kita justru ingin mengukur natrium. Dengan memilih komposisi kaca yang lebih peka terhadap Na⁺, kita dapat memanfaatkan pertukaran ion di permukaan kaca untuk tujuan itu.

Elektrode kaca termasuk keluarga **elektrode selektif ion** (ESI). Pada setiap jenis membran, ada ion yang lebih mudah masuk, bertukar atau berikatan daripada ion lain. Akibatnya, satu jenis ion dapat memberi sumbangan terbesar pada perubahan potensial meskipun di dalam larutan ada banyak ion lain. Kita memilih membran sesuai dengan ion yang hendak diukur.

- **Membran kaca**: H⁺, juga Na⁺ (kaca natrium khusus).
- **Membran kristal**: kristal tunggal LaF₃ yang didoping EuF₂ untuk F⁻ (salah satu ESI terbaik); Ag₂S untuk Ag⁺ dan S²⁻; campuran AgCl, AgBr, AgI dengan Ag₂S untuk halida.
- **Membran polimer dengan ionofor**: membran PVC yang mengandung senyawa pengikat ion yang sangat selektif, misalnya valinomisin (antibiotik siklik) untuk K⁺, ionofor kalsium untuk Ca²⁺, dan penukar ion untuk NO₃⁻. Elektrode jenis ini bekerja di alat analisis darah rumah sakit setiap hari.
- **Elektrode penginderaan gas**: elektrode pH di balik membran yang hanya dilalui gas (NH₃, CO₂), mengukur gas lewat perubahan pH lapisan tipis larutan di antaranya.

Misalkan A ion yang hendak kita ukur dan B ion pengganggu yang muatannya bertanda sama. Kita gunakan bilangan muatan beserta tandanya, misalnya *z*A = −1 untuk F⁻ dan +2 untuk Ca²⁺. Koefisien selektivitas *k*A,B menyatakan seberapa besar sumbangan B dalam respons terhadap A. Pada 25 °C, salah satu model untuk menaksir potensial dalam volt ialah **persamaan Nikolsky–Eisenman**.

$$E = \text{konstanta} + \frac{0{,}05916}{z_\text{A}}\log\left(a_\text{A} + \sum_\text{B} k_{\text{A},\text{B}}\,a_\text{B}^{\,z_\text{A}/z_\text{B}}\right) \qquad \text{(12.10)}$$

Jika A dan B sama muatannya, pangkat *z*A/*z*B sama dengan satu. Sumbangan B cukup kita hitung dengan mengalikan aktivitasnya dengan *k*A,B. Bandingkan hasil perkalian itu dengan aktivitas A sebelum memutuskan apakah gangguannya kecil. Untuk ion berbeda valensi, persamaan ini perlu diuji pada rentang komposisi yang dipakai. Koefisien yang diperoleh dengan prosedur berbeda dapat memberi perkiraan yang berbeda pula.

::: {.dalam}
**Lebih dalam: dari mana 59 mV datang tanpa reaksi redoks?**

Di permukaan membran tidak ada elektron yang berpindah; yang terjadi hanyalah ion A berpindah antara larutan dan tempat pengikatnya di membran sampai setimbang. Kesetimbangan ion bermuatan berarti **potensial elektrokimia** ion itu sama di kedua fase: μ° + *RT* ln *a* + *zF*φ. Bila tempat pengikat di permukaan membran mempunyai aktivitas tetap, beda potensial listrik di batas larutan–membran adalah Δφ = konstanta + (*RT*/*zF*) ln *a*larutan. Membran punya dua permukaan; selisih kedua beda potensial batas itu adalah (*RT*/*zF*) ln (*a*luar/*a*dalam), dan karena larutan dalam dibuat tetap, hanya *a*luar yang tersisa. Pada 25 °C, 2,303*RT*/*F* = 59,16 mV.

Jadi persamaan Nernst tidak memerlukan reaksi redoks: ia adalah pernyataan bahwa kerja listrik memindahkan muatan *zF* harus mengimbangi perbedaan energi bebas karena perbedaan aktivitas. Untuk membran ideal, besar perubahan per dekade ditentukan oleh besar muatan ion. Pada elektrode redoks, jumlah elektron dan koefisien dalam hasil bagi reaksi menentukan kemiringannya.
:::

**Potensiometri langsung.** Karena konstanta pada persamaan (12.10) tidak diketahui, analisis memakai **kurva kalibrasi** dengan larutan baku. Agar koefisien aktivitas hampir sama dalam baku dan sampel, keduanya diencerkan dengan larutan pengatur kekuatan ion yang sama. Untuk fluorida, larutan ini disebut **TISAB** (*total ionic strength adjustment buffer*): NaCl pekat untuk kekuatan ion tetap, bufer asetat pH 5–5,5 (pada pH rendah F⁻ menjadi HF; pada pH tinggi OH⁻ mengganggu membran LaF₃), dan zat pengompleks seperti CDTA yang membantu membebaskan F⁻ dari kompleks Al³⁺ dan Fe³⁺.

::: {.contoh}
**Contoh 12.19 · Fluorida dalam air minum**

Kita campur satu bagian volume setiap larutan baku NaF dengan satu bagian volume TISAB. Baris pertama tabel menyatakan konsentrasi fluorida **sebelum pencampuran**. Baris kedua menunjukkan potensial terhadap Ag/AgCl sesudah pencampuran pada 25 °C.

| [F⁻] (M) | 1,0 × 10⁻⁵ | 1,0 × 10⁻⁴ | 1,0 × 10⁻³ | 1,0 × 10⁻² |
|---|---|---|---|---|
| *E* (mV) | 239,1 | 180,6 | 121,5 | 62,6 |

Sampel air yang dicampur TISAB dengan cara yang sama memberi 195,0 mV. Hitung fluorida dalam mg/L.

**Rencana.** Bandingkan dahulu potensial sampel dengan dua bacaan terdekat. Kemudian gunakan keempat baku untuk mencari garis yang paling sesuai. Kita pakai *x* = log(*c*/*c*°), dengan *c* konsentrasi sebelum pencampuran dan *c*° = 1 M.

**Perkiraan.** Kemiringan sekitar −59 mV per dekade. 195,0 mV terletak 14,4 mV di atas titik 10⁻⁴ M (180,6 mV); karena potensial turun bila [F⁻] naik, sampel lebih encer dari 10⁻⁴ M: konsentrasinya sekitar 10⁻⁴ × 10⁻⁰·²⁴ ≈ 5,7 × 10⁻⁵ M, sekitar 1,1 mg/L.

**Penyelesaian.** Keempat nilai *x* ialah −5, −4, −3 dan −2. Selisih potensial berturut-turut −58,5, −59,1 dan −58,9 mV. Selisih yang hampir tetap mendukung pemakaian satu garis pada rentang ini.

Regresi kuadrat terkecil memberi kemiringan −58,86 mV per dekade dan intersep −55,06 mV. Untuk bacaan sampel kita dapatkan *x* = (195,0 + 55,06)/(−58,86) = −4,2484. Antilogaritmanya memberi *c* = 5,644 × 10⁻⁵ mol/L. Kita kalikan dengan massa molar F, karena yang diminta ialah massa fluorida dalam satu liter air.

$$5{,}644\times10^{-5}\ \frac{\text{mol}}{\text{L}}\times18{,}998\ \frac{\text{g}}{\text{mol}}\times1000\ \frac{\text{mg}}{\text{g}}=1{,}07\ \text{mg/L}.$$

**Memahami hasil.** Hasil **1,07 mg/L** berada di antara kadar dua baku yang mengapit bacaan sampel. Besar kemiringannya 99,5 % dari nilai ideal 59,16 mV per dekade. Kita tidak perlu mengalikan hasil dengan dua karena sumbu konsentrasi sudah menyatakan kadar sebelum penambahan TISAB. Seandainya kita memakai kadar dalam campuran sebagai sumbu, kita akan memperoleh 0,536 mg/L dan baru kemudian mengalikannya dengan dua.
:::

**Adisi standar.** Air sumur dapat mengandung berbagai garam yang kadarnya belum kita ketahui. Daripada mencoba meniru seluruh komposisinya dalam larutan baku, kita dapat memakai sampel yang sama untuk dua pengukuran. Sesudah mencatat potensial awal, kita tambahkan sedikit larutan baku pekat, aduk hingga merata, lalu baca kembali potensial setelah stabil.

Misalkan volume awal *V*x dan volume baku *V*s dalam mL, sedangkan konsentrasi awal *C*x dan konsentrasi baku *C*s dalam mol/L. Perkalian mol/L dengan mL memberi mmol. Jumlah analit sekarang *C*x*V*x + *C*s*V*s mmol. Jika volume aditif, konsentrasinya menjadi *C*₂ = (*C*x*V*x + *C*s*V*s)/(*V*x + *V*s).

Kita anggap koefisien aktivitas, fraksi bebas, suhu dan potensial sambungan praktis tetap serta gangguan ion lain dapat diabaikan. Dengan kemiringan bertanda *S* dalam mV per dekade, selisih bacaan akhir dan awal dalam mV menjadi Δ*E* = *S* log(*C*₂/*C*x). Ambil antilogaritmanya, lalu pisahkan kontribusi sampel dan baku.

$$10^{\Delta E/S}=\frac{C_2}{C_x}=\frac{V_x}{V_x+V_s}+\frac{C_sV_s}{C_x(V_x+V_s)}.$$

Suku pertama menunjukkan pengenceran analit yang sudah ada. Jika kita pindahkan suku itu ke kiri dan susun kembali persamaan untuk mencari *C*x, hasilnya

$$C_x = \frac{C_s\,V_s/(V_x + V_s)}{10^{\Delta E/S} - V_x/(V_x + V_s)} \qquad \text{(12.11)}$$

::: {.contoh}
**Contoh 12.20 · Kalsium dengan adisi standar**

Elektrode Ca²⁺ dalam 50,00 mL air sumur memberi potensial tertentu; setelah ditambahkan 0,50 mL CaCl₂ 0,100 M, potensial naik 12,8 mV. Anggap kemiringan teoretis (29,58 mV/dekade). Hitung Ca²⁺ dalam mg/L.

**Rencana.** Setiap mol CaCl₂ menyumbang satu mol Ca²⁺. Karena muatan ion +2, perubahan 29,58 mV sudah menandakan perubahan aktivitas sepuluh kali. Kita anggap syarat persamaan (12.11) terpenuhi.

**Perkiraan.** Baku yang ditambahkan memberi 0,05/50,5 ≈ 1,0 × 10⁻³ M. Kenaikan 12,8 mV berarti konsentrasi naik $10^{12{,}8/29{,}6}$ ≈ 2,7 kali, jadi baku hampir dua kali sampel: *C*x ≈ 0,6 × 10⁻³ M, sekitar 24 mg/L.

**Penyelesaian.** Volume akhir 50,50 mL. Baku menyumbang 0,100 mmol/mL × 0,50 mL = 0,050 mmol Ca²⁺. Dalam volume akhir, sumbangan ini sebesar 0,050/50,50 = 9,901 × 10⁻⁴ mol/L. Bagian konsentrasi awal yang masih ada setelah pengenceran ialah 50,00/50,50 = 0,99010.

Dari perubahan potensial, rasio konsentrasi akhir terhadap konsentrasi awal adalah $10^{12{,}8/29{,}58}$ = 2,70847. Jadi,

$$C_x=\frac{9{,}901\times10^{-4}\ \text{mol/L}}{2{,}70847-0{,}99010}=5{,}762\times10^{-4}\ \text{mol/L}.$$

Dengan massa molar Ca 40,08 g/mol, hasil hitungnya 23,1 mg/L. Sesuai ketelitian volume baku 0,50 mL, kita laporkan **sekitar 23 mg/L**.

**Memahami hasil.** Dalam 50,00 mL sampel semula terdapat sekitar 0,0288 mmol Ca²⁺. Tambahan 0,050 mmol menaikkan jumlahnya menjadi 0,0788 mmol. Setelah sedikit pengenceran, konsentrasi memang naik sekitar 2,7 kali. Coba ganti Δ*E* dengan 11,8 dan 13,8 mV. Persamaan yang sama memberi 26,2 dan 20,5 mg/L. Makin besar kenaikan relatif akibat sejumlah baku yang tetap, makin kecil kadar semula. Adisi standar membantu mengurangi pengaruh matriks, tetapi selisih satu milivolt masih berpengaruh besar di sini.
:::

::: {.contoh}
**Contoh 12.21 · Seberapa selektif yang cukup?**

Elektrode K⁺ dengan membran valinomisin mempunyai *k*K,Na = 2 × 10⁻⁴. Dalam contoh ini, sampel serum mengandung K⁺ sekitar 4,0 × 10⁻³ M dan Na⁺ sekitar 0,14 M. Hitung galat akibat natrium (anggap aktivitas ≈ konsentrasi).

**Rencana.** Kedua ion bermuatan +1. Kita hitung berapa banyak K⁺ semu yang disumbangkan oleh Na⁺, lalu kita bagi sumbangan itu dengan kadar K⁺ yang sebenarnya.

**Perkiraan.** Suku pengganggu 2 × 10⁻⁴ × 0,14 ≈ 3 × 10⁻⁵, dibandingkan 4 × 10⁻³: sekitar 0,7 %.

**Penyelesaian.** Kita kalikan aktivitas Na⁺ dengan koefisien selektivitas untuk mengetahui seberapa besar sumbangannya pada bacaan kalium. Hasilnya 2 × 10⁻⁴ × 0,14 = 2,8 × 10⁻⁵. Jika seluruh respons dianggap berasal dari K⁺, aktivitas kalium yang terbaca ialah *a*K + *k*K,Na*a*Na = 4,0 × 10⁻³ + 2,8 × 10⁻⁵ = 4,028 × 10⁻³. Dibandingkan dengan aktivitas K⁺ yang sebenarnya, galat relatifnya (2,8 × 10⁻⁵)/(4,0 × 10⁻³) × 100 % = **+0,70 %**.

**Memahami hasil.** Na⁺ 35 kali lebih banyak daripada K⁺. Kita dapat memeriksa jawaban langsung dari 35 × 0,0002 = 0,007. Jika *k* = 0,1, sumbangan natrium saja setara dengan 3,5 kali kadar kalium sehingga galatnya +350 %. Kelayakan elektrode ditentukan bersama oleh komposisi sampel dan batas galat analisis.
:::

**Batas deteksi ESI.** Saat kita terus mengencerkan larutan baku, selisih bacaan untuk dua pengenceran berurutan akhirnya mengecil. Sedikit analit yang lepas dari membran atau sumbangan ion pengganggu dapat menjadi sebanding dengan aktivitas analit dalam larutan. Kita dapat menggambarkannya dengan aktivitas latar efektif *a*₀ yang ditambahkan pada aktivitas analit *a*. Dalam model sederhana ini *K* adalah konstanta potensial, *z* bilangan muatan bertanda, dan *S*₀ = 59,16 mV pada 25 °C. Kemiringan ideal *S* pada persamaan sebelumnya sama dengan *S*₀/*z*.

$$E = K + \frac{S_0}{z}\log\left(a + a_0\right) \qquad \text{(12.12)}$$

Ketika *a* jauh lebih besar daripada *a*₀, kita memperoleh bagian lurus pada grafik *E* terhadap log *a*. Ketika *a* jauh lebih kecil, potensial mendekati nilai tetap. Menurut konvensi IUPAC untuk ESI, **batas deteksi praktis** diperoleh dari perpotongan perpanjangan kedua bagian lurus. Dalam model ini, kedua garis berpotongan pada *a* = *a*₀. Kurva pengukuran sendiri melengkung di sekitar perpotongan itu karena di sana kedua sumbangan sama besar. Cara ini berbeda dari penggunaan simpangan baku blanko pada subbab 3.10.

::: {.contoh}
**Contoh 12.22 · Di mana ESI fluorida berhenti melihat?**

Kita gunakan data kalibrasi fluorida dalam TISAB berikut. Anggap koefisien aktivitas praktis tetap sehingga pengaruhnya masuk ke intersep. Kita dapat memakai *x* = log(*c*/*c*°) dengan *c*° = 1 M.

| *c* (M) | 10⁻⁷ | 10⁻⁶ | 10⁻⁵ | 10⁻⁴ | 10⁻³ | 10⁻² |
|---|---|---|---|---|---|---|
| *E* (mV) | 255,0 | 245,8 | 210,3 | 155,5 | 96,9 | 38,0 |

(a) Tentukan garis Nernst dari tiga konsentrasi tertinggi, lalu batas deteksi sebagai perpotongannya dengan garis datar 255,0 mV. (b) Seorang analis memakai garis Nernst itu untuk dua sampel yang memberi 232,8 mV dan 210,3 mV (konsentrasi sebenarnya 3,0 × 10⁻⁶ dan 1,0 × 10⁻⁵ M). Berapa hasilnya dan berapa galatnya?

**Rencana.** Untuk anion, tiga larutan paling pekat justru memberi tiga potensial paling rendah. Dari ketiganya kita tentukan garis, lalu kita periksa apa akibatnya jika garis diteruskan ke daerah yang sudah melengkung.

**Perkiraan.** (a) Tiga baku paling pekat turun sekitar 59 mV per dekade. Dari 155,5 mV di 10⁻⁴, garis mencapai 255 mV setelah turun (255 − 155,5)/59 ≈ 1,7 dekade lagi: sekitar 2 × 10⁻⁶ M. (b) Di dekat batas deteksi, kurva nyata lebih datar dari garis Nernst, sehingga potensial yang sama dibaca sebagai konsentrasi yang lebih besar: hasil terlalu tinggi.

**Penyelesaian.** (a) Nilai *x* untuk tiga baku paling pekat ialah −4, −3 dan −2. Regresi memberi *E* (mV) = −79,45 − 58,75*x*. Pada perpotongan dengan garis datar, *x* = (255,0 + 79,45)/(−58,75) = −5,693. Konsentrasi batas deteksi sekitar **2,0 × 10⁻⁶ M**, setara dengan 0,039 mg/L F⁻.

(b) Pada 232,8 mV, *x* = (232,8 + 79,45)/(−58,75) = −5,315. Konsentrasi yang terbaca 4,843 × 10⁻⁶ M. Dengan membandingkan selisih terhadap kadar sebenarnya, kita peroleh (4,843 − 3,0)/3,0 × 100 % = **+61 %**.

Pada 210,3 mV, *x* = −4,932. Konsentrasi yang terbaca 1,170 × 10⁻⁵ M. Kali ini galatnya (1,170 − 1,0)/1,0 × 100 % = **+17 %**.

**Memahami hasil.** Sampel kedua juga muncul dalam tabel sebagai baku 10⁻⁵ M. Kita dapat melihat langsung bahwa garis dari tiga baku pekat gagal mengembalikan konsentrasi baku ini. Bahkan pada sekitar lima kali batas deteksi, galatnya masih 17 %. Untuk sampel encer, tambahkan baku yang mengapit kadar sampel dan periksa kecocokan model lengkung terhadap data. Satu titik 255,0 mV saja belum cukup untuk membuktikan tercapainya bagian datar. Di sini nilainya diberikan sebagai asumsi.
:::

**Elektrode penginderaan gas.** Elektrode CO₂ jenis Severinghaus terdiri atas elektrode pH datar yang ditutup lapisan tipis larutan NaHCO₃ (sekitar 10 mM) dan membran tipis yang dilalui gas tetapi tidak dilalui ion. CO₂ dari sampel berdifusi menembus membran sampai tekanannya sama di kedua sisi, lalu mengasamkan lapisan tipis itu. Jika [HCO₃⁻] di lapisan praktis tetap, persamaan Henderson–Hasselbalch memberi pH = p*K*a′ + log ([HCO₃⁻]/α*p*CO₂), dengan α kelarutan CO₂: pH lapisan berubah tepat satu satuan untuk setiap perubahan sepuluh kali *p*CO₂. Elektrode NH₃ bekerja dengan cara yang sama, tetapi lapisan dalamnya berisi NH₄Cl dan pH-nya **naik** dengan *p*NH₃.

::: {.contoh}
**Contoh 12.23 · Elektrode CO₂ di analisator gas darah**

Lapisan elektrolit elektrode CO₂ berisi HCO₃⁻ 10,0 mM. Pada 37 °C, p*K*a′ = 6,10 dan kelarutan CO₂ α = 0,0307 mM per mmHg. (a) Hitung pH lapisan untuk *p*CO₂ darah 20, 40, dan 80 mmHg. (b) Berapa perubahan potensial elektrode bila *p*CO₂ naik dari 40 ke 80 mmHg? (c) Mengapa ion H⁺ dalam darah tidak mengganggu, sedangkan asam asetat yang mudah menguap mengganggu?

**Rencana.** Kalikan tekanan parsial dengan kelarutan untuk memperoleh konsentrasi CO₂ terlarut dalam mM. Rasio terhadap bikarbonat kemudian dapat dihitung dalam satuan yang sama. Yang kita hitung di sini ialah pH lapisan di dalam sensor.

**Perkiraan.** (a) Pada 40 mmHg, CO₂ terlarut sekitar 1,2 mM; perbandingan 10/1,2 ≈ 8, log 8 ≈ 0,9; pH sekitar 7,0. Setiap penggandaan *p*CO₂ menurunkan pH 0,3. (b) 0,3 × 61,5 ≈ 18 mV.

**Penyelesaian.** (a) Pada tekanan parsial 20 mmHg, konsentrasi CO₂ terlarut dalam lapisan elektrolit ialah 0,0307 × 20 = 0,614 mM. Karena konsentrasi bikarbonat juga dinyatakan dalam mM, kita dapat langsung memakai perbandingan keduanya dalam persamaan Henderson–Hasselbalch. Kita peroleh pH = 6,10 + log (10,0/0,614) = **7,31**.

Pada 40 dan 80 mmHg, konsentrasi CO₂ terlarut berturut-turut menjadi 1,228 dan 2,456 mM. Dengan konsentrasi bikarbonat tetap, pH lapisan turun menjadi 6,10 + log (10,0/1,228) = **7,01** dan 6,10 + log (10,0/2,456) = **6,71**.

(b) Ketika tekanan naik dua kali, penyebut rasio dalam logaritma naik dua kali. Jadi ΔpH = −log 2 = −0,301. Dengan kemiringan −61,54 mV per satuan pH, Δ*E* = (−61,54) × (−0,301) mV = **+18,5 mV**.

(c) Membran hanya dilalui molekul netral bertekanan uap; H⁺, HCO₃⁻, dan ion lain dalam darah tertahan. Asam lemah yang mudah menguap (asam asetat, SO₂, H₂S) dapat menembus membran dan mengubah pH lapisan, sehingga mengganggu.

**Memahami hasil.** Bila tekanan naik dari 20 ke 40 mmHg, perubahan potensialnya sama dengan kenaikan dari 40 ke 80 mmHg. Keduanya menggandakan tekanan. Elektrode pH di balik membran mengubah perubahan kimia lapisan tipis menjadi sinyal listrik. Karena CO₂ harus berdifusi dahulu, kita perlu menunggu bacaan stabil. Galat potensial 0,1 mV saja setara dengan perubahan tekanan relatif sekitar 0,4 % dalam model ideal ini.
:::

::: {.awas}
**Awas: ESI mengukur aktivitas ion bebas**

ESI kalsium dalam darah melihat Ca²⁺ **bebas**, bukan kalsium yang terikat pada protein atau sitrat. ESI fluorida tidak melihat F⁻ yang terikat sebagai AlF₆³⁻ atau HF. Kadang inilah yang diinginkan (dokter memang ingin tahu kalsium bebas yang aktif secara fisiologis), kadang tidak (analis air ingin fluorida yang dapat dibebaskan dalam kondisi metode, sehingga perlu mengendalikan pH dan memeriksa kecukupan pengompleks dalam TISAB). Tentukan dulu apa yang ingin diukur, lalu atur larutan supaya elektrode melihat yang itu.
:::

::: {.kuis}
**Kuis cepat 12.9**

(a) Pada pH 3, mengapa ESI fluorida memberi hasil terlalu rendah? (b) Hitung galat relatif konsentrasi untuk kenaikan semu 0,5 mV pada 25 °C dengan kemiringan ideal pada ESI Ca²⁺ dan ESI F⁻.
:::

## 12.10 Elektrogravimetri dan pemisahan elektrolitik

Sebelum elektrolisis, kita cuci, keringkan dan timbang selembar kasa platina. Setelah arus mengalir melalui larutan Cu²⁺, permukaan kasa berangsur tertutup lapisan merah kecokelatan. Bila seluruh tembaga sudah mengendap dan melekat kuat, kita dapat membilas, mengeringkan dan menimbang kembali kasa itu. Selisih kedua penimbangan memberi massa tembaga.

Inilah **elektrogravimetri**. Seperti pada gravimetri di Bab 7, kita perlu mengetahui komposisi zat yang ditimbang. Di katode, beberapa ion seperti Cu²⁺, Ni²⁺, Ag⁺, Cd²⁺ dan Zn²⁺ dapat direduksi menjadi logam dalam medium yang sesuai. Di anode, Pb²⁺ dapat dioksidasi menjadi PbO₂. Sebagian massa endapan yang terakhir ini berasal dari oksigen.

**Tegangan selama elektrolisis.** Kita tulis tegangan luar sebagai potensial terminal katode dikurangi potensial terminal anode. Dengan pilihan ini, tegangan bernilai negatif bila katode dihubungkan ke terminal negatif sumber. Mula-mula kita hitung potensial kesetimbangan kedua elektrode pada komposisi saat itu. Untuk mengalirkan arus dengan laju yang kita inginkan, kita perlu memperhitungkan dua tambahan pada besar tegangan.

- Arus sebesar *I* ampere melalui hambatan larutan *R* ohm menimbulkan **penurunan ohmik** sebesar *IR* volt. Pada 0,5 A dan 1,2 Ω, nilainya sudah 0,6 V.
- Agar reaksi berlangsung dengan laju tertentu, potensial elektrode perlu bergeser dari nilai kesetimbangannya. Pergeseran ini disebut **lewat-tegangan** (*overpotential*). Kita gunakan η sebagai jumlah besar lewat-tegangan katodik dan anodik dalam volt. Pembentukan gas seperti O₂ atau H₂ dapat memerlukan lewat-tegangan yang cukup besar, bergantung pada bahan permukaan dan rapat arus.

Kedua tambahan itu kita tulis sebagai bilangan positif. Dengan urutan terminal tadi, keduanya membuat tegangan yang diberikan makin negatif.

$$E_\text{diberikan} = E_\text{katode} - E_\text{anode} - IR - \eta \qquad \text{(12.13)}$$

Sebagai contoh, jika selisih potensial kesetimbangan −1,0 V, penurunan ohmik 0,6 V dan η sebesar 0,2 V, tegangan bertandanya −1,8 V. Besar tegangan yang perlu disediakan sumber adalah 1,8 V.

**Mengatur potensial katode.** Selama Cu²⁺ berkurang, potensial kesetimbangan pasangan Cu²⁺/Cu bergeser. Arus, penurunan ohmik dan keadaan anode pun dapat berubah. Jika kita hanya mempertahankan tegangan antara kedua terminal, potensial katode dapat memasuki daerah tempat ion lain ikut tereduksi. Dalam **elektrolisis potensial katode terkendali**, kita letakkan elektrode pembanding dekat katode. Sebuah **potensiostat** memantau selisih kedua potensial itu dan menyesuaikan tegangan sel agar selisihnya tetap. Jika tidak ada reaksi pesaing yang mengganggu penimbangan, elektrolisis arus tetap dapat menjadi pilihan yang lebih sederhana.

::: {.contoh}
**Contoh 12.24 · Memisahkan tembaga dari timbal**

Larutan mengandung Cu²⁺ 0,10 M dan Pb²⁺ 0,010 M dalam asam. Tembaga dianggap terendapkan tuntas bila [Cu²⁺] tinggal 1,0 × 10⁻⁶ M (99,999 %). (a) Pada potensial katode berapa tembaga mulai dan selesai mengendap? (b) Pada potensial berapa timbal mulai mengendap? (c) Rentang potensial katode mana yang dapat dipakai? Abaikan lewat-tegangan logam.

**Rencana.** Gunakan potensial reduksi terhadap SHE pada 25 °C. Dekati aktivitas dengan konsentrasi dibagi 1 M dan abaikan kompleksasi. Agar reduksi terus berlangsung, potensial katode perlu lebih negatif daripada potensial kesetimbangan pasangan yang kita endapkan. Untuk mencegah reduksi Pb²⁺, kita perlu tetap di sisi yang lebih positif dari batas timbal.

**Perkiraan.** Pengurangan Cu²⁺ 10⁵ kali menggeser potensial 5 × 0,0296 ≈ 0,15 V dari sekitar 0,31 V ke 0,16 V. Timbal di sekitar −0,13 − 0,06 = −0,19 V. Ada celah sekitar 0,35 V.

**Penyelesaian.** (a) Ketika Cu²⁺ mengendap sebagai logam, konsentrasinya dalam larutan berkurang. Menurut persamaan Nernst, potensial kesetimbangan tembaga dalam volt ialah *E* = 0,3419 + 0,02958 log[Cu²⁺]. Pada konsentrasi awal [Cu²⁺] = 0,10 M, nilainya **0,312 V**. Ketika [Cu²⁺] tinggal 1,0 × 10⁻⁶ M, yaitu batas yang kita tetapkan untuk pengendapan tuntas, potensial kesetimbangannya turun menjadi **0,164 V**.

(b) Selama timbal belum mengendap, kita masih dapat memakai konsentrasi awal Pb²⁺ untuk menghitung batas pengendapannya. Hasilnya *E* = −0,126 + 0,02958 log(0,010) = **−0,185 V**.

(c) Agar tembaga masih dapat mengendap ketika konsentrasinya sudah sangat rendah, potensial katode harus lebih negatif daripada 0,164 V. Agar timbal tetap dalam larutan, potensial katode harus lebih positif daripada −0,185 V. Jika kita hanya memperhitungkan kedua logam ini, selang yang memenuhi syarat ialah −0,185 V < *E*katode < +0,164 V. Kita dapat memilih **+0,100 V terhadap SHE** atau +0,100 − 0,241 = **−0,141 V terhadap SCE**.

**Memahami hasil.** Saat Cu²⁺ tinggal 10⁻⁶ M, potensial pilihan kita masih 64 mV lebih negatif daripada potensial kesetimbangan tembaga dan 285 mV lebih positif daripada batas timbal. Pada pH 0 dan tekanan hidrogen 1 bar, potensial kesetimbangan H⁺/H₂ sekitar 0 V. Pilihan +0,100 V juga berada di sisi yang lebih positif dari batas itu. Dalam percobaan nyata kita tetap perlu memeriksa pengaruh kompleksasi, laju pengendapan dan mutu lapisan. Pada prosedur tertentu, nitrat dari HNO₃ dapat ikut direduksi di katode sehingga mengurangi pembentukan gelembung H₂ yang membuat endapan berpori. Peran ini disebut depolarisasi katode.
:::

::: {.contoh}
**Contoh 12.25 · Analisis kuningan bertimbal**

Sebanyak 0,5000 g kuningan dilarutkan dalam HNO₃ dan dielektrolisis dengan kasa platina. Katode bertambah 0,3214 g (Cu), dan anode bertambah 0,0142 g (PbO₂). Hitung % Cu dan % Pb.

**Rencana.** Anggap kedua endapan murni, kering dan terbentuk kuantitatif. Di katode berlangsung Cu²⁺ + 2e⁻ → Cu. Di anode berlangsung Pb²⁺ + 2H₂O → PbO₂ + 4H⁺ + 2e⁻. Setiap mol PbO₂ mengandung satu mol Pb.

**Perkiraan.** Katode bertambah sekitar 0,32 g karena tembaga mengendap sebagai logam. Dari 0,50 g kuningan, bagian tembaga berarti sekitar 64 %. Di anode, sebagian massa endapan PbO₂ berasal dari oksigen, sehingga massa timbal hanya sekitar 207/239 dari 0,014 g atau kira-kira 2,5 % dari massa kuningan.

**Penyelesaian.** Fraksi massa Cu langsung diperoleh dari massa tambahan di katode. Kadar Cu = (0,3214 g/0,5000 g) × 100 % = **64,28 %**.

Massa molar PbO₂ ialah 207,2 + 2 × 16,00 = 239,2 g/mol. Dari 0,0142 g PbO₂, bagian timbalnya 0,0142 g × 207,2/239,2 = 0,01230 g. Jadi kadar Pb = (0,01230 g/0,5000 g) × 100 % = **2,46 %**.

**Memahami hasil.** Jika kita langsung membagi massa endapan anode dengan massa kuningan, kita akan melaporkan 2,84 % Pb. Selisih itu berasal dari oksigen yang ikut tertimbang. Air yang tertahan pada endapan pun dapat membuat hasil terlalu tinggi. Seperti dalam Bab 7, pemakaian faktor gravimetri mengandaikan komposisi endapan telah dipastikan. Selisih dari 100 % belum dapat kita nyatakan sebagai kadar satu logam lain tanpa informasi tambahan tentang paduan.
:::

::: {.kuis}
**Kuis cepat 12.10**

(a) Mengapa elektrolisis dengan tegangan sel tetap kurang selektif dari elektrolisis potensial katode terkendali? (b) Apa fungsi HNO₃ pada elektrogravimetri tembaga?
:::

## 12.11 Kulometri

Kita masih dapat menentukan jumlah Cu²⁺ meskipun massa lapisan tembaga terlalu kecil untuk ditimbang dengan baik. Untuk setiap ion Cu²⁺ yang menjadi atom Cu, dua elektron harus sampai ke ion itu. Jika kita mengetahui muatan yang dipakai khusus untuk reduksi tersebut, kita dapat menghitung mol tembaga dari mol elektron. Cara ini disebut **kulometri**.

Di sini *Q* menyatakan muatan dalam coulomb (C). Pada persamaan Nernst huruf yang sama menyatakan hasil bagi reaksi tanpa satuan. Satu mol elektron membawa muatan sebesar *F* = 96 485 C/mol. Untuk *N* mol analit dan *n* mol elektron per mol analit, muatan yang diperlukan ialah *nFN*. Arus satu ampere berarti satu coulomb per detik, sehingga untuk arus tetap kita dapat langsung memakai waktu *t* dalam sekon. Kedua hubungan ini merangkum hukum Faraday dan definisi arus.

$$Q = n F N, \qquad Q = I t \ \text{(arus tetap)} \qquad \text{(12.14)}$$

Kulometri termasuk **metode absolut** karena jumlah zat dapat ditelusuri ke pengukuran listrik dan stoikiometri tanpa membakukan larutan titran. Kita perlu memastikan bagian muatan yang dipakai oleh reaksi yang dituju. Jika efisiensi arus 98 %, misalnya, hanya 0,98 kali muatan total yang masuk ke dalam perhitungan analit. Bila efisiensi tidak diketahui dan berubah selama analisis, pengukuran arus yang teliti pun belum menjamin hasil yang benar.

::: {.ilmuwan}
**Jejak ilmuwan · Faraday menamai elektrode**

Michael Faraday (1791–1867) memulai karier sebagai pembantu laboratorium Humphry Davy di Royal Institution, tanpa pendidikan matematika formal. Pada 1833–1834 ia menunjukkan dengan percobaan yang sangat teliti bahwa jumlah zat yang diuraikan oleh listrik sebanding dengan jumlah listrik yang dialirkan, dan bahwa jumlah listrik yang sama menguraikan "ekuivalen kimia" yang sama dari zat yang berbeda. Dalam surat-menyurat dengan William Whewell, ia membahas cara menamai bagian sel dan partikel yang bergerak di dalamnya. Dalam surat 5 Mei 1834, Whewell mengusulkan istilah *anion* dan *cation*. Bersama *electrode*, *anode*, *cathode*, *electrolyte* dan *ion*, istilah itu masih kita pakai sampai sekarang.

*Pelajaran untuk kita:* Faraday mengukur dahulu, lalu menamai dengan hati-hati, dan baru kemudian berteori. Hukum yang ia temukan dengan neraca dan galvanometer kini menjadi dasar metode analisis yang paling teliti, karena muatan listrik dapat diukur jauh lebih teliti dari volume buret.
:::

Kita dapat mengukur muatan dengan dua cara, bergantung pada besaran yang kita pertahankan tetap.

- **Kulometri potensial terkendali**: analit dielektrolisis pada potensial tetap sampai arus mendekati arus latar; muatan dihitung dengan mengintegralkan arus terhadap waktu.
- **Titrasi kulometri** (arus tetap): titran **dibangkitkan secara elektrolitik** di dalam sel dengan arus tetap, dan waktu sampai titik akhir diukur. Contoh titran yang dibangkitkan: I₂ dari I⁻, Br₂ dari Br⁻, Ag⁺ dari anode perak, OH⁻ dan H⁺ dari air, Ce⁴⁺ dari Ce³⁺. Titran yang tidak stabil (Br₂, Cu⁺, Ti³⁺) pun dapat dipakai, karena dibuat tepat saat dibutuhkan.

::: {.otak}
**Otak-atik: kapan elektrolisis "selesai"?**

Pada potensial terkendali, arus sebanding dengan konsentrasi analit yang tersisa, dan analit berkurang sebanding dengan arus. Akibatnya arus meluruh secara eksponensial: $I=I_0 e^{-kt}$, dengan *k* bergantung pada luas elektrode, volume larutan, dan kecepatan pengadukan. Coba hitung: bila *k* = 0,010 s⁻¹, berapa lama sampai 99,99 % analit habis? Jawabannya ln (10⁴)/*k* = 9,21/0,010 = 921 s, sekitar 15 menit. Setiap tambahan "angka 9" (99,999 %) memerlukan ln 10/*k* = 230 s lagi, tidak peduli berapa banyak analit di awal. Sekarang ubah satu hal: gandakan luas elektrode atau kecepatan pengadukan. Apa yang terjadi pada waktu itu, dan mengapa elektrode kasa dan pengaduk cepat menjadi ciri khas sel kulometri?
:::

**Dari mana tetapan laju itu?** Di bagian utama larutan, pengadukan membuat konsentrasi *C* hampir seragam. Di dekat permukaan elektrode terdapat **lapisan difusi** dengan tebal efektif δ. Jika reaksi elektrode cukup cepat hingga konsentrasi di permukaan mendekati nol, penurunan konsentrasi per satuan jarak kira-kira *C*/δ. Anggap elektrolit pendukung cukup banyak sehingga migrasi analit dapat diabaikan.

Menurut hukum Fick, jumlah analit yang mencapai elektrode per sekon kira-kira *DAC*/δ. Di sini *D* koefisien difusi dalam cm²/s, *A* luas aktif dalam cm², δ dalam cm dan *C* dalam mol/cm³. Dalam volume tetap *V* cm³, jumlah yang tersisa *VC* mol. Setiap mol yang tiba di permukaan dan bereaksi mengurangi jumlah ini, sehingga

$$V\frac{dC}{dt}=-\frac{DA}{\delta}C.$$

Jika *D*, *A*, *V* dan δ tetap, fraksi yang hilang tiap selang waktu pendek juga tetap. Konsentrasi meluruh secara eksponensial dan arus analit mengikuti pola yang sama. Luas di bawah kurva arus terhadap waktu memberi muatan total.

$$I = I_0\,e^{-kt}, \qquad k = \frac{DA}{V\delta}, \qquad Q = \int_0^\infty I\,dt = \frac{I_0}{k} \qquad \text{(12.15)}$$

Periksa satuannya. Hasil bagi *DA*/(*V*δ) bersatuan s⁻¹, sehingga *I*₀/*k* bersatuan A s atau C. Dengan demikian, kita dapat menaksir muatan total dari arus awal dan laju penurunan arus, bahkan ketika arus pada akhir elektrolisis sudah terlalu kecil untuk diukur dengan teliti.

Untuk menggunakan hubungan ini pada data percobaan, kita perlu mengetahui *I*₀ dan *k*. Dua bacaan arus pada waktu yang berbeda sudah memberi kita cara untuk mencari keduanya, asalkan arus analit mengikuti model eksponensial di atas.

::: {.contoh}
**Contoh 12.26 · Tembaga dengan kulometri potensial terkendali**

Tembaga dalam 200 mL larutan direduksi di katode kasa platina (luas 150 cm²) pada potensial tetap. Arus terukur 120,0 mA pada *t* = 60 s dan 48,0 mA pada *t* = 300 s. (a) Hitung *k*, *I*₀, muatan total, dan massa tembaga. (b) Berapa lama sampai 99,9 % tembaga tereduksi? (c) Bila *D* Cu²⁺ = 7 × 10⁻⁶ cm²/s, berapa tebal lapisan difusi?

**Rencana.** Anggap arus latar sudah dikurangkan dan hanya Cu²⁺ yang direduksi. Kita gunakan model eksponensial sejak awal elektrolisis. Dengan membagi dua bacaan, kita dapat menghilangkan arus awal yang belum diketahui.

**Perkiraan.** Arus turun 2,5 kali dalam 240 s; ln 2,5 ≈ 0,9, jadi *k* ≈ 0,004 s⁻¹. *I*₀ sedikit di atas 120 mA, sekitar 150 mA. *Q* ≈ 0,15/0,004 ≈ 40 C ≈ 2 × 10⁻⁴ mol Cu ≈ 13 mg.

**Penyelesaian.** (a) Selang antara kedua bacaan ialah 300 − 60 = 240 s. Dari $I(60)/I(300)=e^{k(300-60)}$ kita peroleh *k* = ln(120,0/48,0)/(240 s) = **3,818 × 10⁻³ s⁻¹**.

Untuk kembali ke saat awal, kalikan arus pada 60 s dengan $e^{k(60\,\text{s})}$. Hasilnya *I*₀ = **150,9 mA**. Ubah dahulu menjadi ampere. Muatan total *Q* = (0,1509 A)/(3,818 × 10⁻³ s⁻¹) = **39,52 C**.

Setiap mol Cu memerlukan dua mol elektron. Jumlah Cu = 39,52/(2 × 96 485) mol = 2,048 × 10⁻⁴ mol. Dengan massa molar 63,546 g/mol dan angka tambahan selama perhitungan, massanya **13,01 mg**.

(b) Ketika 99,9 % telah bereaksi, fraksi yang tersisa ialah 0,001. Maka $e^{-kt}=0{,}001$ dan *t* = ln 1000/*k* = **1 809 s**, sekitar 30 menit sejak elektrolisis dimulai.

(c) Volume 200 mL sama dengan 200 cm³. Kita susun ulang persamaan untuk *k* sehingga δ = *DA*/(*Vk*). Dengan satuan sentimeter, diperoleh δ = (7 × 10⁻⁶ × 150)/(200 × 3,818 × 10⁻³) cm = 1,38 × 10⁻³ cm. Karena 1 cm = 10⁴ μm, perkiraannya sekitar **14 μm**.

**Memahami hasil.** Arus awal hasil perhitungan memang lebih besar daripada arus pada 60 s. Dua titik cukup untuk menentukan satu kurva eksponensial, tetapi belum menguji bentuk kurvanya. Ambil beberapa bacaan tambahan dan periksa apakah logaritma arus terkoreksi terhadap waktu membentuk garis lurus. Bila melengkung, periksa arus latar, misalnya dari reduksi O₂, serta kemungkinan perubahan pengadukan atau luas aktif. Mengintegralkan data arus terkoreksi selama elektrolisis mengurangi ketergantungan pada ekstrapolasi.
:::

::: {.contoh}
**Contoh 12.27 · Arsen(III) dengan iodin yang dibangkitkan**

Larutan As(III) dalam bufer hidrogenkarbonat yang mengandung KI dititrasi dengan I₂ yang dibangkitkan di anode platina dengan arus tetap 10,00 mA. Titik akhir (warna biru amilum, atau secara amperometri) tercapai setelah 245,6 s. Reaksi: 2I⁻ → I₂ + 2e⁻; H₃AsO₃ + I₂ + H₂O → H₃AsO₄ + 2I⁻ + 2H⁺. Hitung massa As₂O₃ dalam sampel.

**Rencana.** Anggap seluruh arus membangkitkan iodin dan tidak ada pereaksi lain yang mengonsumsinya. Setiap mol I₂ mengoksidasi satu mol As(III). Satu mol As₂O₃ memuat dua mol atom As, sehingga diperlukan dua mol I₂ atau empat mol elektron per mol As₂O₃.

**Perkiraan.** *Q* ≈ 2,5 C ≈ 2,5 × 10⁻⁵ mol e⁻; setiap As(III) melepas 2 e⁻, jadi 1,3 × 10⁻⁵ mol As, sekitar 0,6 × 10⁻⁵ mol As₂O₃ × 198 ≈ 1,3 mg.

**Penyelesaian.** Arus 10,00 mA sama dengan 0,01000 C/s. Muatan yang dialirkan sampai titik akhir adalah 0,01000 C/s × 245,6 s = 2,456 C. Untuk menghasilkan iodin yang mengoksidasi satu mol As₂O₃, kita memerlukan muatan sebesar empat kali tetapan Faraday. Karena itu, jumlah As₂O₃ yang terukur ialah 2,456/(4 × 96 485) = 6,364 × 10⁻⁶ mol As₂O₃. Dikalikan dengan 197,84 g/mol, hasilnya 0,001259 g atau **1,259 mg As₂O₃**.

**Memahami hasil.** Jika dipakai larutan I₂ 0,050 M, sebanyak 1,273 × 10⁻⁵ mol I₂ hanya menempati sekitar 0,25 mL. Selisih pembacaan buret 0,01 mL sudah sekitar 4 % dari volume itu. Pada arus tetap tadi, selisih waktu satu sekon hanya sekitar 0,4 % dari waktu titrasi. Keuntungan ini baru terasa bila titik akhir dan efisiensi pembangkitan iodin juga terkendali.
:::

**Titrasi Karl Fischer kulometri.** Dalam pereaksi Karl Fischer yang mengandung iodida, belerang dioksida dan basa B dalam metanol, satu mol air bereaksi dengan satu mol iodin. Kita dapat menuliskan neraca keseluruhannya dengan BH⁺ sebagai basa yang telah menerima proton.

$$\text{I}_2+\text{SO}_2+\text{H}_2\text{O}+\text{CH}_3\text{OH}+3\text{B}\longrightarrow 2\text{I}^-+\text{CH}_3\text{OSO}_3^-+3\text{BH}^+.$$

Di kanan ada tiga muatan negatif dan tiga muatan positif. Untuk membangkitkan setiap mol I₂ dari iodida, anode menerima dua mol elektron. Jadi, setiap mol air setara dengan muatan 2*F*.

::: {.contoh}
**Contoh 12.28 · Air dalam minyak transformator**

Sebanyak 0,5012 g minyak disuntikkan ke sel Karl Fischer kulometri. Sampai titik akhir dialirkan 12,43 C. Hitung kadar air dalam ppm (μg/g).

**Rencana.** Gunakan data latihan ini dengan menganggap 12,43 C sudah dikoreksi terhadap air latar dan seluruh air sampel dapat bereaksi. Kita cari dahulu muatan untuk 1 mg air, kemudian ubah massa air ke mikrogram sebelum membaginya dengan massa minyak dalam gram.

**Perkiraan.** Untuk setiap miligram air diperlukan muatan sekitar 10,7 C. Muatan 12,4 C menunjukkan bahwa setengah gram minyak mengandung sedikit lebih dari 1 mg air, kira-kira 1,16 mg. Jika dinyatakan per gram minyak, hasilnya sekitar 2300 µg/g atau 2300 ppm.

**Penyelesaian.** Massa satu mol air ialah 18 015 mg. Karena penetapan satu mol air memerlukan dua mol elektron, kita perlu menyediakan dua kali tetapan Faraday untuk setiap 18 015 mg air. Jadi muatan yang diperlukan per miligram air ialah (2 × 96 485 C/mol)/(18 015 mg/mol) = 10,7116 C/mg. Dengan membagi muatan yang terukur dengan kebutuhan muatan per miligram, kita peroleh massa air sebesar 12,43 C/(10,7116 C/mg) = 1,1604 mg atau 1 160,4 μg. Kadarnya 1 160,4 μg/0,5012 g = **2 315 μg/g**, sama dengan **2 315 ppm** atau 0,2315 % massa.

**Memahami hasil.** Periksa dengan membalik hitungan. Sekitar 0,23 % dari setengah gram ialah 0,00115 g, dekat dengan 1,16 mg tadi. Air yang terbawa oleh alat suntik atau masuk dari udara juga menghabiskan iodin. Karena itu, pengukuran latar dan keterwakilan bagian minyak yang diambil perlu diperiksa sebelum kadar ini dibandingkan dengan spesifikasi minyak.
:::

::: {.kuis}
**Kuis cepat 12.11**

(a) Berapa gram perak mengendap oleh arus 1,00 A selama 1,00 jam jika efisiensi arus 100 % dan ionnya Ag⁺? (b) Mengapa arus samping yang tidak diketahui langsung mengganggu kulometri, tetapi belum tentu mengganggu elektrogravimetri?
:::

::: {.inti}
**Inti bab**

- Kesetaraan muatan dan atom membantu kita menentukan jumlah elektron *n*. Untuk reaksi sel spontan, *E*sel positif dan Δ*G* = −*nFE*sel negatif. Bila beberapa reaksi dijumlahkan, jumlahkan perubahan energi Gibbsnya.
- Pada 25 °C, kenaikan hasil bagi reaksi *Q* sepuluh kali menurunkan potensial sebesar 59,16/*n* mV. Pangkat aktivitas H⁺ dalam *Q* menentukan kepekaan potensial terhadap pH.
- Untuk medium tetap, potensial formal menghubungkan potensial dengan konsentrasi analitik. Potensial baku memberi log *K* = *nE*°sel/0,05916 pada 25 °C. Dengan potensial formal yang sesuai, kita memperoleh tetapan bersyarat.
- Dari perubahan potensial reversibel terhadap suhu pada tekanan dan komposisi tetap, kita dapat mencari Δ*S* dan Δ*H*. Potensial juga membantu menilai kemungkinan oksidasi atau reduksi air. Laju reaksi menentukan apakah perubahan itu teramati selama percobaan.
- Dalam potensiometri, catat elektrode pembanding dan larutan pengisinya. Perubahan potensial sambungan antara bufer dan sampel sebesar 1 mV setara dengan sekitar 0,017 satuan pH pada 25 °C.
- Kalibrasikan elektrode kaca dengan bufer yang mengapit pH sampel. Periksa suhu serta kemungkinan galat asam dan alkali. Pada sensor CO₂, yang diukur ialah perubahan pH lapisan di balik membran.
- ESI merespons aktivitas ion bebas. Pengaturan medium, kalibrasi dan adisi standar membantu mengaitkan respons itu dengan konsentrasi. Periksa selektivitas dan kelengkungan kurva dekat batas deteksi.
- Pada elektrogravimetri, pilih potensial yang masih mengendapkan analit pada kadar akhir yang dituju tanpa ikut mengendapkan pengganggu. Massa yang ditimbang harus dapat dihubungkan dengan jumlah analit melalui komposisi endapan.
- Dalam kulometri, muatan reaksi analit *Q* = *nFN*. Integralkan arus terkoreksi terhadap waktu atau gunakan *It* untuk arus tetap. Pada titrasi Karl Fischer dalam metanol, setiap miligram air setara dengan sekitar 10,71 C.
:::

::: {.terapan}
**Terapan: elektrokimia di sekitar kita**

Pada sebagian strip glukometer, reaksi glukosa dengan bantuan enzim dihubungkan dengan reaksi pada elektrode. Alat membaca arus dan mengaitkannya dengan kadar glukosa melalui kalibrasi. Pada analisator gas darah, beberapa sensor dapat bekerja berdampingan, misalnya elektrode kaca untuk pH, membran selektif untuk Na⁺ dan K⁺, serta sensor CO₂. Sensor oksigen jenis zirkonia pada sistem pembuangan mobil memanfaatkan perbedaan tekanan parsial oksigen. Pada baterai isi ulang ponsel, reaksi spontan memasok arus ketika ponsel dipakai. Saat kita mengisi daya, sumber luar mendorong reaksi ke arah sebaliknya.
:::

## Menuju bab berikutnya

Kita kembali ke sari lemon Glenn Joseph. Belerang dioksida (SO₂) yang ditambahkan sebagai pengawet memudarkan warna indikator. Dengan elektrode kaca, Joseph dapat menentukan keasaman sari lemon tanpa harus mengenali perubahan warna. Yang diukur alat ialah beda potensial yang timbul ketika ion bertukar di kedua permukaan kaca yang terhidrasi.

Selama komposisi larutan di dalam elektrode tetap, kita dapat mengikuti perubahan pH sampel dari perubahan beda potensial. Misalnya, jika aktivitas H⁺ dalam sampel meningkat sepuluh kali lipat, pH sampel turun satu satuan. Kita dapat menghitung besar perubahan potensial ideal dari hubungan antara perubahan energi Gibbs Δ*G* dan kerja listrik. Karena bilangan muatan H⁺ sama dengan satu, pada 25 °C kita memperoleh (*RT* ln 10)/*F* = 59,16 mV per satuan pH.

Untuk mengubah tegangan yang terbaca menjadi pH, kita masih perlu mengalibrasi elektrode. Potensial asimetri dan potensial sambungan cair ikut memengaruhi bacaan, sedangkan kemiringan respons elektrode dapat berbeda dari nilai ideal. Bufer pertama memberi titik acuan. Dengan mencelupkan elektrode ke dalam bufer kedua yang pH-nya juga diketahui, kita dapat membagi perubahan tegangan dengan selisih pH kedua bufer untuk memperoleh kemiringan aktual. Ketika kita berpindah dari bufer ke sari lemon, perubahan potensial sambungan hanya 1,2 mV sudah setara dengan sekitar 0,02 satuan pH. Menambah angka desimal pada layar tidak menghilangkan selisih ini.

Pada Contoh 12.15, kita mengikuti titrasi klorida dengan mencatat potensial kawat perak setiap kali titran ditambahkan. Sekarang gantilah kawat itu dengan platina dan larutan klorida dengan Fe(II). Ketika kita menambahkan Ce(IV), perbandingan Fe(III) terhadap Fe(II) berubah. Sesudah titik ekuivalen, sedikit kelebihan Ce(IV) membuat pasangan serium mudah dipakai untuk menghitung potensial. Dalam Bab 13 kita akan menyusun kurva **titrasi redoks** dari kedua sisi titik ekuivalen itu, lalu mempelajari cara mengenali titik akhir pada permanganometri, dikromatometri, serimetri dan iodometri.
