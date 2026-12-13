## 12.9 Elektrode selektif ion dan potensiometri langsung

Elektrode kaca adalah contoh pertama dan paling sukses dari keluarga besar **elektrode selektif ion** (ESI): elektrode dengan membran yang memungkinkan beda potensial bergantung pada aktivitas satu ion tertentu. Prinsipnya sama: membran berisi tempat yang mengikat ion analit secara selektif; bila aktivitas analit di kedua sisi membran berbeda, timbul beda potensial. Membran tidak perlu dilalui analit; ia cukup "membedakan" analit di kedua permukaannya.

Jenis-jenis utamanya:

- **Membran kaca**: H⁺, juga Na⁺ (kaca natrium khusus).
- **Membran kristal**: kristal tunggal LaF₃ yang didoping EuF₂ untuk F⁻ (salah satu ESI terbaik); Ag₂S untuk Ag⁺ dan S²⁻; campuran AgCl, AgBr, AgI dengan Ag₂S untuk halida.
- **Membran polimer dengan ionofor**: membran PVC yang mengandung senyawa pengikat ion yang sangat selektif, misalnya valinomisin (antibiotik siklik) untuk K⁺, ionofor kalsium untuk Ca²⁺, dan penukar ion untuk NO₃⁻. Elektrode jenis ini bekerja di alat analisis darah rumah sakit setiap hari.
- **Elektrode penginderaan gas**: elektrode pH di balik membran yang hanya dilalui gas (NH₃, CO₂), mengukur gas lewat perubahan pH lapisan tipis larutan di antaranya.

Respons ESI terhadap analit A (muatan *z*A) di hadapan ion pengganggu B (muatan *z*B) diberikan oleh **persamaan Nikolsky–Eisenman**:

$$E = \text{konstanta} + \frac{0{,}05916}{z_\text{A}}\log\left(a_\text{A} + \sum_\text{B} k_{\text{A},\text{B}}\,a_\text{B}^{\,z_\text{A}/z_\text{B}}\right) \qquad \text{(12.10)}$$

*k*A,B adalah **koefisien selektivitas**: makin kecil, makin baik elektrode menolak B. Untuk anion, tanda kemiringannya negatif (*z*A < 0).

::: {.dalam}
**Lebih dalam: dari mana 59 mV datang tanpa reaksi redoks?**

Di permukaan membran tidak ada elektron yang berpindah; yang terjadi hanyalah ion A berpindah antara larutan dan tempat pengikatnya di membran sampai setimbang. Kesetimbangan ion bermuatan berarti **potensial elektrokimia** ion itu sama di kedua fase: μ° + *RT* ln *a* + *zF*φ. Bila tempat pengikat di permukaan membran mempunyai aktivitas tetap, beda potensial listrik di batas larutan–membran adalah Δφ = konstanta + (*RT*/*zF*) ln *a*larutan. Membran punya dua permukaan; selisih kedua beda potensial batas itu adalah (*RT*/*zF*) ln (*a*luar/*a*dalam), dan karena larutan dalam dibuat tetap, hanya *a*luar yang tersisa. Pada 25 °C, 2,303*RT*/*F* = 59,16 mV.

Jadi persamaan Nernst tidak memerlukan reaksi redoks: ia adalah pernyataan bahwa kerja listrik memindahkan muatan *zF* harus mengimbangi perbedaan energi bebas karena perbedaan aktivitas. Itulah sebabnya elektrode kaca, ESI, dan elektrode logam mematuhi kemiringan yang sama.
:::

**Potensiometri langsung.** Karena konstanta pada persamaan (12.10) tidak diketahui, analisis memakai **kurva kalibrasi** dengan larutan baku. Supaya koefisien aktivitas sama dalam baku dan sampel, keduanya diencerkan dengan larutan pengatur kekuatan ion yang sama. Untuk fluorida, larutan ini disebut **TISAB** (*total ionic strength adjustment buffer*): NaCl pekat untuk kekuatan ion tetap, bufer asetat pH 5–5,5 (pada pH rendah F⁻ menjadi HF; pada pH tinggi OH⁻ mengganggu membran LaF₃), dan zat pengompleks seperti CDTA yang membebaskan F⁻ dari kompleks Al³⁺ dan Fe³⁺.

::: {.contoh}
**Contoh 12.19 · Fluorida dalam air minum**

Larutan baku NaF dalam TISAB (1 : 1) memberi potensial berikut terhadap Ag/AgCl:

| [F⁻] (M) | 1,0 × 10⁻⁵ | 1,0 × 10⁻⁴ | 1,0 × 10⁻³ | 1,0 × 10⁻² |
|---|---|---|---|---|
| *E* (mV) | 239,1 | 180,6 | 121,5 | 62,6 |

Sampel air yang dicampur TISAB dengan cara yang sama memberi 195,0 mV. Hitung fluorida dalam mg/L.

**Perkiraan.** Kemiringan sekitar −59 mV per dekade. 195,0 mV terletak 14,4 mV di atas titik 10⁻⁴ M (180,6 mV); karena potensial turun bila [F⁻] naik, sampel lebih encer dari 10⁻⁴ M: konsentrasinya sekitar 10⁻⁴ × 10⁻⁰·²⁴ ≈ 5,7 × 10⁻⁵ M, sekitar 1,1 mg/L.

**Penyelesaian.** Regresi linear *E* terhadap log[F⁻] memberi kemiringan −58,86 mV/dekade dan intersep −55,06 mV. log[F⁻] = (195,0 + 55,06)/(−58,86) = −4,248; [F⁻] = 5,64 × 10⁻⁵ M = 5,64 × 10⁻⁵ × 18,998 × 1000 = **1,07 mg/L**. Karena baku dan sampel diencerkan dengan TISAB yang sama, faktor pengenceran saling meniadakan.

**Memahami hasil.** Nilai ini dekat dengan kadar yang biasa dituju pada fluoridasi air minum (sekitar 0,7–1,0 mg/L) dan di bawah batas WHO 1,5 mg/L. Perhatikan kemiringan 58,86 mV: 99,5 % dari nilai teoretis 59,16 mV untuk ion bermuatan satu. Bila kemiringan elektrode jauh di bawah itu, kurva kalibrasi menangkapnya, sedangkan rumus teoretis tidak.
:::

**Adisi standar.** Bila matriks sampel sulit ditiru dalam larutan baku (darah, makanan, limbah), cara yang lebih aman adalah **adisi standar**: potensial sampel diukur, lalu sejumlah kecil larutan baku pekat ditambahkan ke sampel itu sendiri, dan potensial diukur lagi. Matriksnya tetap, sehingga koefisien aktivitas dan potensial sambungan hampir tidak berubah. Untuk kation dengan kemiringan *S* = 0,05916/*z* V per dekade, kenaikan potensial Δ*E* setelah penambahan *V*s mL baku *C*s ke *V*x mL sampel memberi

$$C_x = \frac{C_s\,V_s/(V_x + V_s)}{10^{\Delta E/S} - V_x/(V_x + V_s)} \qquad \text{(12.11)}$$

::: {.contoh}
**Contoh 12.20 · Kalsium dengan adisi standar**

Elektrode Ca²⁺ dalam 50,00 mL air sumur memberi potensial tertentu; setelah ditambahkan 0,50 mL CaCl₂ 0,100 M, potensial naik 12,8 mV. Anggap kemiringan teoretis (29,58 mV/dekade). Hitung Ca²⁺ dalam mg/L.

**Perkiraan.** Baku yang ditambahkan memberi 0,05/50,5 ≈ 1,0 × 10⁻³ M. Kenaikan 12,8 mV berarti konsentrasi naik 10^(12,8/29,6) ≈ 2,7 kali, jadi baku hampir dua kali sampel: *C*x ≈ 0,6 × 10⁻³ M, sekitar 24 mg/L.

**Penyelesaian.** *C*s*V*s/(*V*x + *V*s) = 0,100 × 0,50/50,50 = 9,90 × 10⁻⁴ M; 10^(12,8/29,58) = 2,709; *V*x/(*V*x + *V*s) = 0,9901. *C*x = 9,90 × 10⁻⁴/(2,709 − 0,990) = 5,76 × 10⁻⁴ M = **23,1 mg/L**.

**Memahami hasil.** Satu milivolt galat dalam Δ*E* mengubah 10^(Δ*E*/*S*) sekitar 8 % untuk ion bermuatan dua, sehingga *C*x berubah sekitar 11 % di sini. Adisi standar menghilangkan pengaruh matriks, tetapi tidak menghilangkan batas dasar potensiometri: galat relatif konsentrasi sekitar 3,9*z* % untuk setiap milivolt ketidakpastian potensial.
:::

::: {.contoh}
**Contoh 12.21 · Seberapa selektif yang cukup?**

Elektrode K⁺ dengan membran valinomisin mempunyai *k*K,Na = 2 × 10⁻⁴. Serum darah mengandung K⁺ sekitar 4,0 × 10⁻³ M dan Na⁺ sekitar 0,14 M. Hitung galat akibat natrium (anggap aktivitas ≈ konsentrasi).

**Perkiraan.** Suku pengganggu 2 × 10⁻⁴ × 0,14 ≈ 3 × 10⁻⁵, dibandingkan 4 × 10⁻³: sekitar 0,7 %.

**Penyelesaian.** *a*K + *k*K,Na*a*Na = 4,0 × 10⁻³ + 2,8 × 10⁻⁵ = 4,028 × 10⁻³; galat **+0,70 %**.

**Memahami hasil.** Walaupun Na⁺ 35 kali lebih banyak dari K⁺, valinomisin cukup selektif sehingga galatnya kecil dan dapat dikoreksi. Elektrode K⁺ yang hanya 10 kali lebih selektif terhadap K⁺ dari Na⁺ (*k* = 0,1) akan memberi galat 350 % dan tidak berguna untuk darah. Pertanyaan selektivitas selalu: berapa *k* dikali perbandingan pengganggu terhadap analit dalam sampel?
:::

**Batas deteksi ESI.** Pada aktivitas analit yang sangat rendah, kurva kalibrasi ESI melengkung dan akhirnya mendatar. Penyebabnya: membran sendiri melepas sedikit ion analit (kristal LaF₃ sedikit larut; membran polimer membocorkan ion dari larutan dalam), atau ada pengganggu dengan aktivitas tetap. Respons elektrode lalu dapat ditulis

$$E = K + \frac{S}{z}\log\left(a + a_0\right) \qquad \text{(12.12)}$$

dengan *S* kemiringan Nernst dan *a*₀ aktivitas "latar" yang dilihat elektrode walaupun analit tidak ada. Menurut IUPAC, **batas deteksi** ESI adalah aktivitas pada **perpotongan** garis Nernst (ekstrapolasi bagian lurus) dengan garis datar di aktivitas rendah. Definisi ini berbeda dari batas deteksi 3*s* yang biasa (subbab 3.10), karena kurva kalibrasi ESI tidak lurus di dekat batasnya.

::: {.contoh}
**Contoh 12.22 · Di mana ESI fluorida berhenti melihat?**

Data kalibrasi ESI fluorida dalam TISAB (*a* dalam mol/L, *E* dalam mV):

| *a*F | 10⁻⁷ | 10⁻⁶ | 10⁻⁵ | 10⁻⁴ | 10⁻³ | 10⁻² |
|---|---|---|---|---|---|---|
| *E* | 255,0 | 245,8 | 210,3 | 155,5 | 96,9 | 38,0 |

(a) Tentukan garis Nernst dari tiga titik tertinggi, lalu batas deteksi sebagai perpotongannya dengan garis datar 255,0 mV. (b) Seorang analis memakai garis Nernst itu untuk dua sampel yang memberi 232,8 mV dan 210,3 mV (aktivitas sebenarnya 3,0 × 10⁻⁶ dan 1,0 × 10⁻⁵ M). Berapa hasilnya dan berapa galatnya?

**Perkiraan.** (a) Tiga titik atas turun sekitar 59 mV per dekade. Dari 155,5 mV di 10⁻⁴, garis mencapai 255 mV setelah turun (255 − 155,5)/59 ≈ 1,7 dekade lagi: sekitar 2 × 10⁻⁶ M. (b) Di dekat batas deteksi, kurva nyata lebih datar dari garis Nernst, sehingga potensial yang sama dibaca sebagai aktivitas yang lebih besar: hasil terlalu tinggi.

**Penyelesaian.** (a) Regresi tiga titik atas: *E* = −79,45 − 58,75 log *a*. Perpotongan dengan 255,0 mV: log *a* = −(255,0 + 79,45)/58,75 = −5,693; batas deteksi **2,0 × 10⁻⁶ M** (sekitar 0,04 mg/L F⁻). (b) Sampel 232,8 mV: log *a* = −(232,8 + 79,45)/58,75 = −5,315, *a* = **4,8 × 10⁻⁶ M**, galat **+61 %**. Sampel 210,3 mV: *a* = **1,17 × 10⁻⁵ M**, galat **+17 %**.

**Memahami hasil.** Kurva ini persis mengikuti persamaan (12.12) dengan *a*₀ = 2,0 × 10⁻⁶ M, dan perpotongan garis memang memberi kembali *a*₀. Pelajarannya ada dua. Pertama, batas deteksi ESI ditentukan oleh **kimia membran**, bukan oleh voltmeter; aktivitas di bawah sekitar *a*₀ tidak dapat dibedakan. Kedua, di atas batas deteksi pun, sampai sekitar sepuluh kali *a*₀, garis lurus memberi galat besar. Untuk sampel encer, kalibrasi harus memakai baku yang mengapit sampel dan dicocokkan dengan kurva lengkung (12.12), bukan dengan garis yang diekstrapolasi dari baku pekat.
:::

**Elektrode penginderaan gas.** Elektrode CO₂ jenis Severinghaus terdiri atas elektrode pH datar yang ditutup lapisan tipis larutan NaHCO₃ (sekitar 10 mM) dan membran tipis yang dilalui gas tetapi tidak dilalui ion. CO₂ dari sampel berdifusi menembus membran sampai tekanannya sama di kedua sisi, lalu mengasamkan lapisan tipis itu. Karena [HCO₃⁻] di lapisan tetap, persamaan Henderson–Hasselbalch memberi pH = p*K*a′ + log ([HCO₃⁻]/α*p*CO₂), dengan α kelarutan CO₂: pH lapisan berubah tepat satu satuan untuk setiap perubahan sepuluh kali *p*CO₂. Elektrode NH₃ bekerja dengan cara yang sama, tetapi lapisan dalamnya berisi NH₄Cl dan pH-nya **naik** dengan *p*NH₃.

::: {.contoh}
**Contoh 12.23 · Elektrode CO₂ di analisator gas darah**

Lapisan elektrolit elektrode CO₂ berisi HCO₃⁻ 10,0 mM. Pada 37 °C, p*K*a′ = 6,10 dan kelarutan CO₂ α = 0,0307 mM per mmHg. (a) Hitung pH lapisan untuk *p*CO₂ darah 20, 40 (normal), dan 80 mmHg. (b) Berapa perubahan potensial elektrode bila *p*CO₂ naik dari 40 ke 80 mmHg? (c) Mengapa ion H⁺ dalam darah tidak mengganggu, sedangkan asam asetat yang mudah menguap mengganggu?

**Perkiraan.** (a) Pada 40 mmHg, CO₂ terlarut sekitar 1,2 mM; perbandingan 10/1,2 ≈ 8, log 8 ≈ 0,9; pH sekitar 7,0. Setiap penggandaan *p*CO₂ menurunkan pH 0,3. (b) 0,3 × 61,5 ≈ 18 mV.

**Penyelesaian.** (a) CO₂ terlarut = 0,614; 1,228; 2,456 mM. pH = 6,10 + log (10,0/0,614) = **7,31**; 6,10 + log (10,0/1,228) = **7,01**; 6,10 + log (10,0/2,456) = **6,71**. (b) ΔpH = log 2 = 0,301; kemiringan pada 37 °C 61,54 mV; Δ*E* = **18,5 mV**. (c) Membran hanya dilalui molekul netral bertekanan uap; H⁺, HCO₃⁻, dan ion lain dalam darah tertahan. Asam lemah yang mudah menguap (asam asetat, SO₂, H₂S) dapat menembus membran dan mengubah pH lapisan, sehingga mengganggu.

**Memahami hasil.** Elektrode gas adalah contoh cara berpikir yang sangat berguna: bila tidak ada elektrode yang selektif untuk suatu zat, **ubah zat itu** menjadi sesuatu yang dapat diukur dengan baik (di sini perubahan pH), dan pakai membran untuk membuang pengganggu. Harga yang dibayar adalah waktu tanggap: gas harus berdifusi menembus membran dan lapisan tipis, sehingga elektrode CO₂ memerlukan sekitar satu menit untuk mencapai keadaan tunak, jauh lebih lambat dari elektrode kaca telanjang. Kemiringan yang hanya 61 mV per dekade *p*CO₂ juga berarti galat 0,1 mV setara 0,4 % *p*CO₂, cukup untuk keperluan klinis.
:::

::: {.awas}
**Awas: ESI mengukur aktivitas ion bebas**

ESI kalsium dalam darah melihat Ca²⁺ **bebas**, bukan kalsium yang terikat pada protein atau sitrat. ESI fluorida tidak melihat F⁻ yang terikat sebagai AlF₆³⁻ atau HF. Kadang inilah yang diinginkan (dokter memang ingin tahu kalsium bebas yang aktif secara fisiologis), kadang tidak (analis air ingin fluorida total, sehingga perlu CDTA dan pH 5,5 dalam TISAB). Tentukan dulu apa yang ingin diukur, lalu atur larutan supaya elektrode melihat yang itu.
:::

::: {.kuis}
**Kuis cepat 12.9**

(a) Pada pH 3, mengapa ESI fluorida memberi hasil terlalu rendah? (b) Hitung galat relatif konsentrasi untuk ketidakpastian potensial 0,5 mV pada ESI Ca²⁺ dan ESI F⁻.
:::

## 12.10 Elektrogravimetri dan pemisahan elektrolitik

Sekarang arus dialirkan. Pada **elektrogravimetri**, analit diendapkan secara kuantitatif pada elektrode, biasanya sebagai logam di katode (Cu, Ni, Ag, Cd, Zn) atau sebagai oksida di anode (PbO₂), lalu elektrode ditimbang. Ini gravimetri tanpa penyaringan: elektrode kasa platina menjadi "kertas saring" dan "endapan" sekaligus.

Untuk menjalankan elektrolisis, tegangan yang diberikan pada sel harus lebih besar dari potensial kesetimbangannya, karena tiga hal:

$$E_\text{diberikan} = E_\text{katode} - E_\text{anode} - IR - \eta \qquad \text{(12.13)}$$

- *E*katode − *E*anode: potensial sel dari persamaan Nernst (negatif untuk sel elektrolisis).
- ***IR***: **penurunan ohmik**, arus dikali hambatan larutan. Untuk arus 0,5 A melalui hambatan 1,2 Ω, sudah 0,6 V.
- ***η***: **lewat-tegangan** (overpotential), potensial tambahan yang diperlukan supaya reaksi elektrode berlangsung dengan laju tertentu. Pengendapan logam di katode biasanya memerlukan lewat-tegangan kecil; pembentukan gas, terutama O₂ di anode dan H₂ di logam selain platina, memerlukan lewat-tegangan besar.

**Mengatur potensial katode, bukan tegangan sel.** Bila tegangan sel dibuat tetap, arus turun sementara analit habis, *IR* mengecil, dan potensial katode bergeser makin negatif dengan sendirinya, sampai logam lain atau hidrogen ikut terendapkan. Cara yang selektif adalah **elektrolisis potensial katode terkendali**: elektrode ketiga (pembanding) ditempatkan di dekat katode, dan sebuah **potensiostat** mengatur tegangan sel terus-menerus sehingga potensial katode terhadap pembanding tetap. Untuk analit tunggal tanpa pengganggu, elektrolisis arus tetap yang lebih sederhana sudah cukup.

::: {.contoh}
**Contoh 12.24 · Memisahkan tembaga dari timbal**

Larutan mengandung Cu²⁺ 0,10 M dan Pb²⁺ 0,010 M dalam asam. Tembaga dianggap terendapkan tuntas bila [Cu²⁺] tinggal 1,0 × 10⁻⁶ M (99,999 %). (a) Pada potensial katode berapa tembaga mulai dan selesai mengendap? (b) Pada potensial berapa timbal mulai mengendap? (c) Rentang potensial katode mana yang dapat dipakai? Abaikan lewat-tegangan logam.

**Perkiraan.** Pengurangan Cu²⁺ 10⁵ kali menggeser potensial 5 × 0,0296 ≈ 0,15 V dari sekitar 0,31 V ke 0,16 V. Timbal di sekitar −0,13 − 0,06 = −0,19 V. Ada celah sekitar 0,35 V.

**Penyelesaian.** (a) *E* = 0,3419 + 0,02958 log[Cu²⁺]: mulai pada [Cu²⁺] = 0,10 M, **0,312 V**; selesai pada 1,0 × 10⁻⁶ M, **0,164 V**. (b) *E* = −0,126 + 0,02958 log(0,010) = **−0,185 V**. (c) Potensial katode di antara sekitar +0,16 dan −0,18 V terhadap SHE, misalnya **0,0 V** terhadap SHE (−0,24 V terhadap SCE), memisahkan keduanya, dengan cadangan aman di kedua sisi.

**Memahami hasil.** Aturan praktisnya: dua ion bermuatan dua dapat dipisahkan secara elektrolitik bila *E*° atau *E*°′ keduanya berbeda lebih dari sekitar 0,15–0,2 V, disesuaikan dengan konsentrasinya. Bila larutan berada pada pH 0, hidrogen mulai terbentuk sekitar 0 V di platina; di permukaan tembaga yang baru, lewat-tegangan hidrogen cukup besar sehingga tidak mengganggu. Asam nitrat sering ditambahkan sebagai **depolarisator katode**: nitrat direduksi lebih dahulu dari H⁺, sehingga gas hidrogen tidak membuat endapan tembaga berpori.
:::

::: {.contoh}
**Contoh 12.25 · Analisis kuningan bertimbal**

Sebanyak 0,5000 g kuningan dilarutkan dalam HNO₃ dan dielektrolisis dengan kasa platina. Katode bertambah 0,3214 g (Cu), dan anode bertambah 0,0142 g (PbO₂). Hitung % Cu dan % Pb.

**Perkiraan.** Cu sekitar 64 %; Pb sekitar 0,014 × (207/239)/0,5 ≈ 2,5 %.

**Penyelesaian.** % Cu = 0,3214/0,5000 × 100 = **64,28 %**. % Pb = 0,0142 × (207,2/239,2)/0,5000 × 100 = **2,46 %**.

**Memahami hasil.** Satu elektrolisis memberi dua analit sekaligus: tembaga direduksi di katode, timbal(II) dioksidasi di anode menjadi PbO₂. Endapan PbO₂ cenderung menahan sedikit air, sehingga beberapa laboratorium memakai faktor gravimetri empiris yang sedikit lebih kecil dari 207,2/239,2 = 0,8662; inilah contoh kecil bahwa "endapan dengan komposisi tetap" dari Bab 8 tetap harus diperiksa.
:::

::: {.kuis}
**Kuis cepat 12.10**

(a) Mengapa elektrolisis dengan tegangan sel tetap kurang selektif dari elektrolisis potensial katode terkendali? (b) Apa fungsi HNO₃ pada elektrogravimetri tembaga?
:::

## 12.11 Kulometri

Pada **kulometri**, yang diukur adalah muatan listrik yang diperlukan untuk mengubah analit secara tuntas. Hubungannya diberikan oleh **hukum Faraday**:

$$Q = n F N, \qquad Q = I t \ \text{(arus tetap)} \qquad \text{(12.14)}$$

dengan *Q* muatan (coulomb), *n* elektron per molekul analit, dan *N* mol analit. Satu faraday, 96 485 C, mengubah satu mol elektron. Kulometri adalah **metode absolut**: tidak ada larutan baku yang perlu dibakukan; "titrannya" adalah elektron, dan arus serta waktu dapat diukur dengan ketelitian sangat tinggi. Syaratnya, efisiensi arus harus 100 %: setiap elektron harus dipakai untuk reaksi yang dimaksud, tidak untuk reaksi samping.

::: {.ilmuwan}
**Jejak ilmuwan · Faraday menamai elektrode**

Michael Faraday (1791–1867) memulai karier sebagai pembantu laboratorium Humphry Davy di Royal Institution, tanpa pendidikan matematika formal. Pada 1833–1834 ia menunjukkan dengan percobaan yang sangat teliti bahwa jumlah zat yang diuraikan oleh listrik sebanding dengan jumlah listrik yang dialirkan, dan bahwa jumlah listrik yang sama menguraikan "ekuivalen kimia" yang sama dari zat yang berbeda. Untuk menjelaskannya tanpa terikat teori yang belum pasti, ia meminta bantuan William Whewell untuk membuat kata-kata baru yang netral: *electrode*, *anode*, *cathode*, *electrolyte*, *ion*, *anion*, *cation*. Kata-kata itu masih kita pakai, termasuk di bab ini.

*Pelajaran untuk kita:* Faraday mengukur dahulu, lalu menamai dengan hati-hati, dan baru kemudian berteori. Hukum yang ia temukan dengan neraca dan galvanometer kini menjadi dasar metode analisis yang paling teliti, karena muatan listrik dapat diukur jauh lebih teliti dari volume buret.
:::

Dua jenis kulometri:

- **Kulometri potensial terkendali**: analit dielektrolisis pada potensial tetap sampai arus turun ke hampir nol; muatan dihitung dengan mengintegralkan arus terhadap waktu.
- **Titrasi kulometri** (arus tetap): titran **dibangkitkan secara elektrolitik** di dalam sel dengan arus tetap, dan waktu sampai titik akhir diukur. Contoh titran yang dibangkitkan: I₂ dari I⁻, Br₂ dari Br⁻, Ag⁺ dari anode perak, OH⁻ dan H⁺ dari air, Ce⁴⁺ dari Ce³⁺. Titran yang tidak stabil (Br₂, Cu⁺, Ti³⁺) pun dapat dipakai, karena dibuat tepat saat dibutuhkan.

::: {.otak}
**Otak-atik: kapan elektrolisis "selesai"?**

Pada potensial terkendali, arus sebanding dengan konsentrasi analit yang tersisa, dan analit berkurang sebanding dengan arus. Akibatnya arus meluruh secara eksponensial: *I* = *I*₀ e^(−*kt*), dengan *k* bergantung pada luas elektrode, volume larutan, dan kecepatan pengadukan. Coba hitung: bila *k* = 0,010 s⁻¹, berapa lama sampai 99,99 % analit habis? Jawabannya ln (10⁴)/*k* = 9,21/0,010 = 921 s, sekitar 15 menit. Setiap tambahan "angka 9" (99,999 %) memerlukan ln 10/*k* = 230 s lagi, tidak peduli berapa banyak analit di awal. Sekarang ubah satu hal: gandakan luas elektrode atau kecepatan pengadukan. Apa yang terjadi pada waktu itu, dan mengapa elektrode kasa dan pengaduk cepat menjadi ciri khas sel kulometri?
:::

**Dari mana tetapan laju itu?** Pada elektrolisis potensial terkendali dengan pengadukan, analit hanya dapat mencapai elektrode dengan berdifusi menembus **lapisan difusi** setebal δ di dekat permukaan, sedangkan di luar lapisan itu larutan teraduk rata. Pada potensial yang cukup jauh, konsentrasi di permukaan elektrode nol, sehingga arus sebanding dengan konsentrasi ruah. Neraca massa larutan bervolume *V* lalu memberi

$$I = I_0\,e^{-kt}, \qquad k = \frac{DA}{V\delta}, \qquad Q = \int_0^\infty I\,dt = \frac{I_0}{k} \qquad \text{(12.15)}$$

dengan *D* koefisien difusi dan *A* luas elektrode. Muatan total dapat diperoleh dengan mengintegralkan arus secara elektronik, atau dari dua titik pada kurva peluruhan tanpa menunggu elektrolisis selesai.

::: {.contoh}
**Contoh 12.26 · Tembaga dengan kulometri potensial terkendali**

Tembaga dalam 200 mL larutan direduksi di katode kasa platina (luas 150 cm²) pada potensial tetap. Arus terukur 120,0 mA pada *t* = 60 s dan 48,0 mA pada *t* = 300 s. (a) Hitung *k*, *I*₀, muatan total, dan massa tembaga. (b) Berapa lama sampai 99,9 % tembaga tereduksi? (c) Bila *D* Cu²⁺ = 7 × 10⁻⁶ cm²/s, berapa tebal lapisan difusi?

**Perkiraan.** Arus turun 2,5 kali dalam 240 s; ln 2,5 ≈ 0,9, jadi *k* ≈ 0,004 s⁻¹. *I*₀ sedikit di atas 120 mA, sekitar 150 mA. *Q* ≈ 0,15/0,004 ≈ 40 C ≈ 2 × 10⁻⁴ mol Cu ≈ 13 mg.

**Penyelesaian.** (a) *k* = ln (120,0/48,0)/240 = **3,82 × 10⁻³ s⁻¹**; *I*₀ = 120,0 e^(*k*·60)^ = **150,9 mA**; *Q* = 0,1509/3,818 × 10⁻³ = **39,52 C**; Cu = 39,52/(2 × 96 485) = 2,048 × 10⁻⁴ mol = **13,01 mg**. (b) *t* = ln 1000/*k* = **1809 s**, sekitar 30 menit. (c) δ = *DA*/(*Vk*) = 7 × 10⁻⁶ × 150/(200 × 3,818 × 10⁻³) = 1,4 × 10⁻³ cm, sekitar **14 μm**.

**Memahami hasil.** Muatan total dapat dihitung dari dua pengukuran arus pada lima menit pertama, jauh sebelum elektrolisis selesai, asalkan peluruhannya benar-benar eksponensial; kelengkungan pada grafik ln *I* terhadap *t* adalah tanda arus latar (misalnya reduksi O₂ terlarut atau pengotor) yang harus dikurangkan. Persamaan *k* = *DA*/(*V*δ) menjelaskan rancangan sel kulometri: elektrode kasa yang luas, volume larutan kecil, dan pengadukan kuat yang menipiskan δ. Lapisan difusi belasan mikrometer adalah ukuran khas larutan yang diaduk kuat; dalam larutan diam ia tumbuh sampai ratusan mikrometer dalam beberapa detik, dan elektrolisis menjadi sangat lambat.
:::

::: {.contoh}
**Contoh 12.27 · Arsen(III) dengan iodin yang dibangkitkan**

Larutan As(III) dalam bufer hidrogenkarbonat yang mengandung KI dititrasi dengan I₂ yang dibangkitkan di anode platina dengan arus tetap 10,00 mA. Titik akhir (warna biru amilum, atau secara amperometri) tercapai setelah 245,6 s. Reaksi: 2I⁻ → I₂ + 2e⁻; H₃AsO₃ + I₂ + H₂O → H₃AsO₄ + 2I⁻ + 2H⁺. Hitung massa As₂O₃ dalam sampel.

**Perkiraan.** *Q* ≈ 2,5 C ≈ 2,5 × 10⁻⁵ mol e⁻; As(III) memerlukan 2 e⁻, jadi 1,3 × 10⁻⁵ mol As, sekitar 0,6 × 10⁻⁵ mol As₂O₃ × 198 ≈ 1,3 mg.

**Penyelesaian.** *Q* = 0,01000 × 245,6 = 2,456 C; mol As = 2,456/(2 × 96 485) = 1,273 × 10⁻⁵ mol; As₂O₃ = 1,273 × 10⁻⁵/2 × 197,84 = **1,259 mg**.

**Memahami hasil.** Satu miligram lebih sedikit dititrasi dengan ketelitian yang sulit dicapai buret: 1,3 × 10⁻⁵ mol I₂ setara dengan hanya 0,25 mL larutan I₂ 0,05 M. Itulah keunggulan kulometri untuk jumlah kecil. Timer dan sumber arus yang baik dengan mudah memberi ketelitian 0,1 %.
:::

**Titrasi Karl Fischer kulometri.** Penerapan kulometri yang paling luas adalah penentuan air. Dalam pereaksi Karl Fischer (iodida, belerang dioksida, dan basa dalam metanol), iodin bereaksi dengan air dengan perbandingan 1 : 1: I₂ + SO₂ + H₂O + CH₃OH + 3 basa → 2 basa·HI + basa·HSO₄CH₃. Iodin dibangkitkan dari iodida dengan dua elektron, sehingga setiap mol air memerlukan 2 *F*: **10,71 C per miligram air**.

::: {.contoh}
**Contoh 12.28 · Air dalam minyak transformator**

Sebanyak 0,5012 g minyak disuntikkan ke sel Karl Fischer kulometri. Sampai titik akhir dialirkan 12,43 C. Hitung kadar air dalam ppm (μg/g).

**Perkiraan.** 12,4/10,7 ≈ 1,16 mg air dalam 0,5 g, sekitar 2300 ppm.

**Penyelesaian.** Muatan per mg air = 2 × 96 485/18,015/1000 = 10,712 C/mg. Air = 12,43/10,712 = 1,160 mg; kadar = 1,160 mg/0,5012 g = **2315 ppm** (0,23 %).

**Memahami hasil.** Kadar ini terlalu tinggi untuk minyak transformator yang baik (biasanya puluhan ppm), sehingga minyak harus dikeringkan. Kulometri Karl Fischer dapat mendeteksi sampai beberapa mikrogram air, yang sangat sulit dengan cara lain; ia adalah salah satu analisis paling sering dikerjakan di industri farmasi, minyak, dan pangan.
:::

::: {.kuis}
**Kuis cepat 12.11**

(a) Berapa gram perak mengendap oleh arus 1,00 A selama 1,00 jam? (b) Mengapa efisiensi arus 100 % merupakan syarat mutlak kulometri tetapi tidak untuk elektrogravimetri?
:::

::: {.inti}
**Inti bab**

- Reaksi redoks dipecah menjadi setengah reaksi yang dapat dikerjakan di elektrode terpisah. Sel galvani: spontan, *E* > 0; sel elektrolisis: digerakkan dari luar. Δ*G* = −*nFE*.
- *E*° diukur terhadap SHE (0 V); setengah reaksi digabung lewat Δ*G*, bukan *E*. Makin positif *E*°, makin kuat oksidator.
- Persamaan Nernst *E* = *E*° − (0,05916/*n*) log *Q*: 59/*n* mV per dekade; H⁺ dalam setengah reaksi membuat potensial bergantung pH.
- Potensial formal *E*°′ memasukkan koefisien aktivitas dan reaksi samping (kompleks, endapan); kompleks dapat menggeser ratusan milivolt (Fe³⁺/Fe²⁺: 0,771 → 0,44 V dalam fosfat).
- log *K* = *nE*°sel/0,05916; potensial adalah cara mengukur *K* yang sangat besar atau kecil (*K*sp AgCl).
- Potensiometri: elektrode pembanding (SCE 0,241 V, Ag/AgCl 0,197 V) + elektrode indikator (jenis pertama, kedua, inert); potensial sambungan cair membatasi ketelitian (1 mV ≈ 0,017 pH ≈ 3,9*z* % konsentrasi).
- Elektrode kaca: pertukaran H⁺ di dua permukaan, bukan H⁺ menembus kaca; kalibrasi dua bufer yang mengapit sampel; galat alkali, asam, sambungan, suhu.
- ESI: persamaan Nikolsky–Eisenman, koefisien selektivitas, TISAB, kurva kalibrasi, adisi standar; ESI mengukur ion bebas.
- Elektrogravimetri: *E* = *E*katode − *E*anode − *IR* − η; potensial katode terkendali untuk pemisahan (selisih *E* ≳ 0,15–0,2 V).
- Kulometri: *Q* = *nFN*, metode absolut; titrasi kulometri dengan titran yang dibangkitkan; Karl Fischer 10,71 C per mg air.
- Voltmeter sebagai alat termodinamika: (∂*E*/∂*T*) = Δ*S*/*nF*, Δ*H* dari *E* dan koefisien suhunya; jendela air *E* = 1,229 − 0,05916 pH dan −0,05916 pH. Tabel potensial menjawab "mungkinkah", kinetika menjawab "seberapa cepat" (Ce⁴⁺ dan MnO₄⁻ stabil dalam air walaupun log *K* oksidasi air positif).
- Batas nyata potensiometri dan elektrolisis: potensial sambungan (Lewis–Sargent: puluhan mV antara larutan encer, beberapa mV dengan KCl pekat), kemiringan bergantung suhu (galat tumbuh dengan jarak dari titik isopotensial), batas deteksi ESI di perpotongan garis Nernst dan garis datar (*a*₀), elektrode gas (pH lapisan tipis, satu satuan per dekade *p*CO₂); kulometri potensial terkendali *I* = *I*₀e^−*kt*^, *k* = *DA*/(*V*δ), *Q* = *I*₀/*k*.
:::

::: {.terapan}
**Terapan: elektrokimia di sekitar kita**

Glukometer yang dipakai penderita diabetes adalah sel elektrokimia kecil: enzim glukosa oksidase pada strip mengoksidasi glukosa, dan elektron yang dihasilkan diukur sebagai arus pada potensial tetap. Analisator gas darah di rumah sakit memuat elektrode kaca untuk pH, ESI untuk Na⁺, K⁺, Ca²⁺, dan Cl⁻, serta elektrode CO₂ dan O₂, semuanya dalam satu kartrid kecil. Sensor oksigen di knalpot mobil adalah sel galvani zirkonia yang potensialnya mengikuti persamaan Nernst untuk tekanan O₂. Dan setiap baterai litium di ponselmu adalah sel galvani yang dapat diisi ulang sebagai sel elektrolisis. Persamaan yang sama, Δ*G* = −*nFE* dan Nernst, bekerja di semuanya.
:::

## Menuju bab berikutnya

Sekarang kita dapat menjawab pertanyaan di awal bab. Membran kaca menghasilkan beda potensial karena permukaannya bertukar H⁺ dengan larutan di kedua sisi, dan potensial yang timbul adalah bentuk listrik dari Δ*G* pemindahan H⁺ dari satu aktivitas ke aktivitas lain: tepat (*RT* ln 10)/*F* = 59,16 mV per satuan pH pada 25 °C, karena muatannya satu. Elektrode tetap harus dikalibrasi karena "konstanta" dalam persamaannya memuat potensial asimetri dan potensial sambungan cair yang tidak dapat dihitung dan berubah dari hari ke hari, dan karena efisiensinya tidak pernah persis 100 %. Batas 0,02 satuan pH adalah batas potensial sambungan cair, bukan batas voltmeter. Dan masalah Glen Joseph, sari lemon yang memucatkan indikator, terjawab karena elektrode kaca tidak peduli warna dan tidak bereaksi dengan SO₂; ia hanya bertukar proton.

Ada satu hal yang baru kita sentuh sekilas. Di subbab 12.6 kita menghitung bahwa reaksi Ce⁴⁺ dengan Fe²⁺ begitu lengkap sehingga hanya empat dari sepuluh juta Fe²⁺ yang tersisa di titik ekuivalen, dan di Contoh 12.15 kita melihat voltmeter mengikuti kurva titrasi pengendapan. Gabungkan keduanya, dan kamu mendapat **titrasi redoks**: titrasi yang kurvanya adalah potensial elektrode platina terhadap volume titran, yang titik ekuivalennya dapat dihitung dari potensial formal, dan yang indikatornya adalah zat warna yang berubah warna pada potensial tertentu. Itulah Bab 13: permanganometri, dikromatometri, serimetri, dan iodometri.
