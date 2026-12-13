## 12.5 Potensial formal

Persamaan Nernst memakai aktivitas, tetapi yang kita ketahui di laboratorium adalah konsentrasi analitik: berapa mol besi yang ditimbang, bukan berapa mol Fe³⁺ "bebas" dengan aktivitas tertentu. Di antara keduanya ada dua lapis perbedaan:

- **Koefisien aktivitas** (subbab 4.13): dalam kekuatan ion 0,1 M, γ Fe³⁺ sekitar 0,18 dan γ Fe²⁺ sekitar 0,40.
- **Reaksi samping**: dalam HCl, sebagian Fe³⁺ berada sebagai FeCl²⁺ dan FeCl₂⁺; dalam asam fosfat, Fe³⁺ terikat kuat sebagai kompleks fosfat; dalam asam sulfat, sebagai kompleks sulfat. Fe²⁺ juga berkompleks, tetapi jauh lebih lemah.

Seperti tetapan bersyarat di Bab 11, kedua lapis itu dikumpulkan ke dalam satu tetapan yang berlaku untuk medium tertentu. Bila *C*Ox dan *C*Red konsentrasi analitik bentuk teroksidasi dan tereduksi, dan αOx, αRed fraksi masing-masing yang berada sebagai ion bebas, maka

$$E = \underbrace{E^\circ + 0{,}05916\log\frac{\gamma_\text{Ox}\,\alpha_\text{Ox}}{\gamma_\text{Red}\,\alpha_\text{Red}}}_{E^{\circ\prime}} - \frac{0{,}05916}{n}\log\frac{C_\text{Red}}{C_\text{Ox}} \qquad \text{(12.6)}$$

(untuk *n* = 1; secara umum faktor di depan log pertama juga dibagi *n*). *E*°′ disebut **potensial formal**: potensial yang terukur bila *C*Ox = *C*Red = 1 M dalam medium yang disebutkan. Untuk perhitungan analitik, potensial formal hampir selalu lebih baik dari potensial baku. Lampiran E.2 memuat beberapa nilai.

::: {.contoh}
**Contoh 12.9 · Mengapa besi(III) menjadi oksidator lemah dalam asam fosfat**

*E*° Fe³⁺/Fe²⁺ = 0,771 V. (a) Perkirakan pengaruh koefisien aktivitas saja pada kekuatan ion 0,1 M (γFe³⁺ = 0,18, γFe²⁺ = 0,40). (b) Dalam H₃PO₄ 0,3 M, *E*°′ = 0,44 V. Berapa perbandingan αFe³⁺/αFe²⁺ yang tersirat?

**Perkiraan.** (a) log(0,18/0,40) ≈ −0,35, jadi *E*°′ turun sekitar 0,02 V. (b) Turun 0,33 V berarti log(α₃/α₂) ≈ −0,33/0,059 ≈ −5,6.

**Penyelesaian.** (a) *E*°′ = 0,771 + 0,05916 log(0,177/0,400) = 0,771 − 0,021 = **0,750 V**. (b) log(αFe³⁺/αFe²⁺) = (0,44 − 0,771)/0,05916 = −5,60; perbandingan **2,5 × 10⁻⁶**.

**Memahami hasil.** Koefisien aktivitas hanya menggeser potensial puluhan milivolt. Kompleks dapat menggesernya ratusan milivolt: dalam asam fosfat, Fe³⁺ "bebas" sekitar 400 000 kali lebih sedikit (relatif terhadap Fe²⁺) dibandingkan dalam larutan tanpa ligan, karena fosfat mengikat Fe³⁺ jauh lebih kuat. Ini bukan kebetulan yang mengganggu, tetapi alat: di Bab 13 kita akan menambahkan asam fosfat ke titrasi besi dengan dikromat justru untuk menurunkan potensial pasangan besi, sehingga titik akhirnya cocok dengan indikator.
:::

Logika yang sama menjelaskan potensial **elektrode jenis kedua**, yaitu logam yang dilapisi garamnya yang sukar larut. Elektrode perak–perak klorida adalah elektrode Ag⁺/Ag yang [Ag⁺]-nya diatur oleh *K*sp AgCl.

::: {.contoh}
**Contoh 12.10 · *E*° AgCl/Ag dari Ag⁺/Ag dan *K*sp**

Hitung *E*° untuk AgCl(s) + e⁻ ⇌ Ag(s) + Cl⁻ dari *E*° Ag⁺/Ag = 0,7996 V dan *K*sp AgCl = 1,8 × 10⁻¹⁰.

**Perkiraan.** Pada [Cl⁻] = 1, [Ag⁺] = *K*sp ≈ 10⁻⁹·⁷⁴, sehingga potensial turun 9,74 × 0,059 ≈ 0,58 V dari 0,80 V: sekitar 0,22 V.

**Penyelesaian.** *E* = 0,7996 − 0,05916 log(1/[Ag⁺]) = 0,7996 + 0,05916 log(*K*sp/[Cl⁻]). Dengan [Cl⁻] = 1: *E*° = 0,7996 + 0,05916 × (−9,745) = **0,2231 V** (tabel 0,2223 V).

**Memahami hasil.** Dengan cara yang sama, AgBr/Ag memberi 0,072 V dan AgI/Ag −0,152 V, sesuai tabel. Elektrode perak yang dilapisi AgCl tidak lagi "melihat" Ag⁺; ia melihat Cl⁻, dengan *E* = 0,2223 − 0,05916 log[Cl⁻]. Inilah dasar elektrode pembanding Ag/AgCl (subbab 12.7): bila [Cl⁻] dibuat tetap, potensialnya tetap.
:::

::: {.kuis}
**Kuis cepat 12.5**

(a) *E*°′ Ce⁴⁺/Ce³⁺ adalah 1,70 V dalam HClO₄ 1 M tetapi 1,44 V dalam H₂SO₄ 1 M. Ion mana yang lebih kuat berkompleks dengan sulfat? (b) Hitung *E*° Hg₂Cl₂/Hg dari *E*° Hg₂²⁺/Hg (0,7973 V) bila *E*° kalomel 0,2681 V, lalu hitung *K*sp Hg₂Cl₂.
:::

## 12.6 Tetapan kesetimbangan dari potensial baku

Di kesetimbangan, reaksi tidak lagi mempunyai dorongan: Δ*G* = 0, sehingga *E*sel = 0. Kedua setengah reaksi mempunyai potensial yang **sama**. Dari Δ*G*° = −*nFE*°sel dan Δ*G*° = −*RT* ln *K*:

$$\log K = \frac{n\,E^\circ_\text{sel}}{0{,}05916} = \frac{n\,(E^\circ_\text{katode} - E^\circ_\text{anode})}{0{,}05916} \quad (25\ ^\circ\text{C}) \qquad \text{(12.7)}$$

dengan *n* jumlah elektron dalam reaksi yang sudah disetarakan. Setiap 0,0592/*n* V selisih potensial bernilai satu satuan log *K*. Selisih yang tampak kecil, misalnya 0,5 V untuk *n* = 1, sudah memberi *K* = 10⁸·⁵.

::: {.contoh}
**Contoh 12.11 · Seberapa lengkap reaksi Ce⁴⁺ dengan Fe²⁺?**

Hitung *K* untuk Ce⁴⁺ + Fe²⁺ ⇌ Ce³⁺ + Fe³⁺ dalam H₂SO₄ 1 M (*E*°′ Ce 1,44 V; Fe 0,68 V), lalu hitung fraksi Fe²⁺ yang tersisa di titik ekuivalen.

**Perkiraan.** Selisih 0,76 V, *n* = 1: log *K* ≈ 0,76/0,059 ≈ 13. Di titik ekuivalen [Fe²⁺] = [Ce⁴⁺], sehingga fraksi sisa ≈ 1/√*K* ≈ 10⁻⁶·⁵.

**Penyelesaian.** log *K* = 1 × (1,44 − 0,68)/0,05916 = **12,85**. Di titik ekuivalen, [Fe³⁺] = [Ce³⁺] ≈ *C* dan [Fe²⁺] = [Ce⁴⁺] = *x*, sehingga *C*²/*x*² = *K* dan *x*/*C* = 1/√*K* = **3,8 × 10⁻⁷**.

**Memahami hasil.** Hanya empat dari sepuluh juta Fe²⁺ yang belum bereaksi: reaksi ini jauh lebih lengkap dari syarat 0,1 % untuk titrasi. Bandingkan dengan permanganat (*n* = 5, log *K* = 62,2) dan dikromat (*n* = 6, log *K* = 56,7) terhadap besi: bila *n* besar, selisih potensial yang sama memberi *K* yang sangat besar. Bab 13 akan memakai angka ini untuk memilih titran dan indikator.
:::

Hubungan (12.7) bekerja dua arah. Potensial yang diukur dengan teliti adalah salah satu cara terbaik menentukan tetapan kesetimbangan yang sangat kecil atau sangat besar, yang tidak dapat diukur dengan analisis langsung.

::: {.contoh}
**Contoh 12.12 · *K*sp AgCl dari dua potensial**

Hitung *K*sp AgCl dari *E*° Ag⁺/Ag = 0,7996 V dan *E*° AgCl/Ag = 0,2223 V.

**Perkiraan.** Kebalikan Contoh 12.10: selisih 0,577 V setara dengan 9,75 satuan log.

**Penyelesaian.** Reaksi pelarutan AgCl(s) ⇌ Ag⁺ + Cl⁻ adalah (AgCl + e⁻ → Ag + Cl⁻) dikurangi (Ag⁺ + e⁻ → Ag). log *K*sp = (0,2223 − 0,7996)/0,05916 = −9,758; *K*sp = **1,74 × 10⁻¹⁰**.

**Memahami hasil.** Nilai ini cocok dengan *K*sp dari Lampiran B (1,8 × 10⁻¹⁰) dalam batas 3 %. Banyak nilai *K*sp dan tetapan kompleks dalam tabel justru diperoleh dengan cara ini: kelarutan AgCl hanya 1,3 × 10⁻⁵ M, sulit ditimbang, tetapi beda potensial 0,577 V mudah diukur sampai sepersepuluh milivolt.
:::

::: {.kuis}
**Kuis cepat 12.6**

(a) Hitung log *K* untuk Sn²⁺ + 2Fe³⁺ ⇌ Sn⁴⁺ + 2Fe²⁺ dari potensial baku. (b) Mengapa *K* reaksi redoks dengan *n* besar biasanya sangat besar walaupun selisih potensialnya sedang?
:::

## 12.7 Elektrode pembanding dan elektrode indikator

Dalam potensiometri, sel selalu terdiri atas dua elektrode:

$$\text{elektrode pembanding}\,\|\,\text{larutan analit}\,|\,\text{elektrode indikator}$$

**Elektrode pembanding** mempunyai potensial yang tetap dan diketahui, tidak bergantung pada larutan analit. **Elektrode indikator** mempunyai potensial yang bergantung pada aktivitas analit. Potensial sel adalah *E*indikator − *E*pembanding (+ potensial sambungan cair, dibahas di bawah).

**Elektrode pembanding.** SHE tidak praktis untuk pekerjaan sehari-hari: perlu gas hidrogen, platina yang bersih, dan larutan beraktivitas satu. Dua elektrode jenis kedua menggantikannya:

- **Elektrode kalomel jenuh (SCE)**: Hg | Hg₂Cl₂(s) | KCl jenuh, *E* = 0,241 V terhadap SHE pada 25 °C. Karena mengandung merkuri, penggunaannya kini dikurangi.
- **Elektrode perak–perak klorida**: Ag | AgCl(s) | KCl jenuh (*E* = 0,197 V) atau KCl 3 M (0,210 V). Ini elektrode pembanding yang paling banyak dipakai sekarang, termasuk di dalam elektrode pH kombinasi.

Keduanya tetap karena [Cl⁻] dibuat tetap (biasanya jenuh). Elektrolitnya merembes perlahan ke larutan sampel melalui **sambungan cair** berupa keramik berpori atau serat, yang sekaligus berfungsi sebagai jembatan garam.

**Potensial sambungan cair.** Di batas antara dua larutan yang berbeda, ion berdifusi dengan laju berbeda (H⁺ jauh lebih cepat dari Cl⁻; K⁺ dan Cl⁻ hampir sama cepat). Muatan sedikit terpisah dan menimbulkan beda potensial beberapa milivolt yang tidak dapat diukur atau dihitung dengan tepat. KCl pekat dipakai karena K⁺ dan Cl⁻ bergerak hampir sama cepat, sehingga potensial sambungannya kecil, tetapi tidak nol. Potensial sambungan cair adalah batas dasar ketelitian potensiometri langsung: 1 mV yang tidak diketahui setara dengan 0,017 satuan pH, atau 4 % konsentrasi untuk ion bermuatan satu.

**Seberapa besar, dan mengapa KCl pekat menolong?** Untuk kasus paling sederhana, dua larutan elektrolit 1 : 1 dengan konsentrasi sama dan satu ion bersama (misalnya HCl | KCl), Lewis dan Sargent memberi perkiraan

$$E_j \approx \frac{RT}{F}\ln\frac{\Lambda_1}{\Lambda_2} \qquad \text{(12.8)}$$

dengan Λ daya hantar molar kedua larutan. Gagasannya: ion yang bergerak lebih cepat "berlari mendahului" pasangannya, dan beda potensial terbentuk sampai cukup besar untuk memperlambat ion cepat dan mempercepat ion lambat, sehingga keduanya bergerak bersama. Jembatan KCl pekat bekerja karena dua hal sekaligus: K⁺ dan Cl⁻ hampir sama cepat, dan konsentrasinya jauh lebih besar dari larutan sampel, sehingga **ion jembatanlah** yang membawa hampir seluruh arus difusi di batas itu. Pengaruh ion sampel yang cepat seperti H⁺ dan OH⁻ menjadi kecil.

::: {.contoh}
**Contoh 12.13 · Milivolt tersembunyi di sambungan**

(a) Perkirakan potensial sambungan HCl 0,1 M | KCl 0,1 M dan HCl 0,1 M | NaCl 0,1 M dengan persamaan (12.8). Daya hantar molar ionik (S cm² mol⁻¹, pengenceran tak hingga): H⁺ 349,8; K⁺ 73,5; Na⁺ 50,1; Cl⁻ 76,3. (b) Dengan jembatan KCl jenuh (sekitar 3,5 M), potensial sambungan terhadap HCl 0,1 M tinggal sekitar 3 mV. Bila sampel HCl 0,1 M diukur dengan elektrode yang dikalibrasi dalam bufer yang sambungannya hampir nol, berapa galat pH dan galat aktivitas H⁺ yang ditimbulkan 3,1 mV itu?

**Perkiraan.** (a) Λ(HCl) ≈ 426, Λ(KCl) ≈ 150, perbandingan hampir 3; ln 3 ≈ 1,1; dikali 25,7 mV ≈ 28 mV. Untuk NaCl perbandingannya 3,4: sekitar 31 mV. (b) 3 mV/59 ≈ 0,05 satuan pH, sekitar 12 % aktivitas.

**Penyelesaian.** (a) Λ(HCl) = 426,1; Λ(KCl) = 149,8; Λ(NaCl) = 126,4. *E*j(KCl) = 25,69 × ln (426,1/149,8) = **26,8 mV**; *E*j(NaCl) = 25,69 × ln (426,1/126,4) = **31,2 mV**. (b) 3,1/59,16 = **0,052 satuan pH**; 10^0,052^ − 1 = **13 %** galat aktivitas.

**Memahami hasil.** Puluhan milivolt di sambungan antara dua larutan encer adalah besar, setara hampir setengah satuan pH. Jembatan KCl pekat menurunkannya sekitar sepuluh kali, tetapi tidak menghilangkannya, dan sisa beberapa milivolt itu **berbeda** untuk setiap jenis sampel. Karena itulah pengukuran pH yang paling teliti pun jarang lebih baik dari ±0,02 satuan pH, dan larutan sangat asam, sangat basa, atau berkekuatan ion sangat tinggi memberi galat paling besar: di sanalah ion H⁺ atau OH⁻ yang sangat cepat masih ikut berperan di sambungan. Persamaan (12.8) sendiri hanya perkiraan kasar (memakai daya hantar pengenceran tak hingga dan mengabaikan aktivitas), tetapi ia cukup untuk menunjukkan **arah** dan **ukuran** masalahnya.
:::

::: {.contoh}
**Contoh 12.14 · Berpindah antara skala potensial**

(a) Potensial formal Fe³⁺/Fe²⁺ dalam HCl 1 M adalah 0,70 V terhadap SHE. Berapa nilainya terhadap SCE dan terhadap Ag/AgCl (KCl jenuh)? (b) Suatu elektrode terukur −0,367 V terhadap SCE. Berapa terhadap SHE?

**Perkiraan.** Skala SCE "dimulai" 0,241 V di atas SHE, jadi semua potensial terhadap SCE lebih kecil 0,241 V.

**Penyelesaian.** (a) Terhadap SCE: 0,70 − 0,241 = **0,46 V**; terhadap Ag/AgCl: 0,70 − 0,197 = **0,50 V**. (b) *E*(SHE) = −0,367 + 0,241 = **−0,126 V** (pasangan Pb²⁺/Pb baku).

**Memahami hasil.** Gambarkan sebuah garis bilangan potensial dengan SHE di 0, Ag/AgCl di 0,197, dan SCE di 0,241. Potensial suatu elektrode terhadap pembanding tertentu adalah jaraknya dari titik pembanding itu. Kebiasaan yang baik: selalu tuliskan "terhadap apa" setiap kali menulis potensial.
:::

**Elektrode indikator logam.**

- **Jenis pertama**: logam dalam larutan ionnya sendiri, misalnya kawat perak untuk Ag⁺ (*E* = 0,7996 − 0,05916 pAg). Hanya sedikit logam yang berperilaku baik (Ag, Cu, Hg, Pb, Cd); banyak logam lain terlapisi oksida atau bereaksi dengan asam.
- **Jenis kedua**: logam yang dilapisi garamnya, merespons anion: Ag/AgCl untuk Cl⁻ (Contoh 12.10).
- **Elektrode inert** (redoks): platina atau emas yang tidak ikut bereaksi, hanya menyerahkan atau menerima elektron. Potensialnya ditentukan oleh perbandingan bentuk teroksidasi dan tereduksi dalam larutan, misalnya Fe³⁺/Fe²⁺ atau Ce⁴⁺/Ce³⁺. Inilah elektrode untuk titrasi redoks potensiometri di Bab 13.

::: {.contoh}
**Contoh 12.15 · Melihat kurva titrasi Bab 10 dengan voltmeter**

Titrasi 50,00 mL NaCl 0,0500 M dengan AgNO₃ 0,1000 M (Contoh 10.5) diikuti dengan kawat perak terhadap SCE. Hitung potensial sel pada pAg 8,31; 5,87; 4,87; 3,87; dan 2,20.

**Perkiraan.** *E* = 0,7996 − 0,0592 pAg − 0,241 = 0,559 − 0,0592 pAg. Lompatan pAg dua satuan di dekat titik ekuivalen menjadi sekitar 0,12 V.

**Penyelesaian.** *E*sel = 0,5586 − 0,05916 pAg:

| pAg | 8,31 | 5,87 | 4,87 | 3,87 | 2,20 |
|---|---|---|---|---|---|
| *E*sel (V) | 0,067 | 0,211 | 0,270 | 0,330 | 0,428 |

**Memahami hasil.** Voltmeter memberi kurva pAg yang sama dengan Bab 10, terbalik arahnya dan berskala 59 mV per satuan. Titik akhir dapat diambil dari titik belok kurva tanpa indikator warna apa pun, dalam larutan keruh atau berwarna. Ini salah satu jawaban untuk pertanyaan sampel limbah gelap di Bab 10 (subbab 10.8).
:::

::: {.kuis}
**Kuis cepat 12.7**

(a) Potensial elektrode Ag/AgCl dalam Cl⁻ 0,0010 M terhadap SCE? (b) Mengapa jembatan garam elektrode pembanding diisi KCl pekat, dan mengapa elektrode itu tidak baik dipakai untuk mengukur sampel yang mengandung Ag⁺ atau ion perklorat?
:::

## 12.8 Elektrode kaca dan pengukuran pH

**Elektrode kaca** adalah tabung dengan ujung berupa bola kaca khusus setipis 0,03–0,1 mm. Di dalamnya ada larutan dengan pH tetap (biasanya HCl 0,1 M atau bufer berklorida) dan elektrode Ag/AgCl dalam. Elektrode modern hampir selalu berupa **elektrode kombinasi**: elektrode kaca dan elektrode pembanding Ag/AgCl dalam satu badan, dengan sambungan cair berupa cincin keramik di dekat bola.

**Mengapa kaca merespons H⁺.** Kaca pH terbuat dari jaringan silikat dengan ion logam (Na⁺, Li⁺, Ca²⁺) di celahnya. Permukaan kaca yang terhidrasi membentuk lapisan gel setebal sekitar 10–100 nm dengan gugus ≡Si–O⁻ yang dapat mengikat H⁺. Di kedua permukaan bola, H⁺ dari larutan bertukar dengan ion logam kaca sampai setimbang. Bila aktivitas H⁺ di luar dan di dalam berbeda, muatan yang terikat di kedua permukaan berbeda, dan timbul beda potensial melintasi membran. Bagian dalam kaca yang kering menghantarkan arus melalui Na⁺ atau Li⁺ yang berpindah dari celah ke celah; **H⁺ tidak menembus kaca**. Membran kaca bekerja seperti dua elektrode H⁺ yang saling berhadapan.

Hasilnya, potensial sel pH meter adalah

$$E_\text{sel} = \text{konstanta} - \beta\,(0{,}05916)\,\text{pH} \quad (25\ ^\circ\text{C}) \qquad \text{(12.9)}$$

dengan β, **efisiensi elektrode**, biasanya 0,98–1,00. Konstanta memuat potensial elektrode pembanding dalam dan luar, potensial sambungan cair, dan **potensial asimetri** (beda kecil antara permukaan dalam dan luar kaca yang berubah dengan umur dan perlakuan elektrode). Karena konstanta dan β tidak diketahui dari teori, **setiap elektrode harus dikalibrasi** dengan bufer yang pH-nya diketahui.

::: {.ilmuwan}
**Jejak ilmuwan · Beckman dan kotak penguat**

Elektrode kaca sudah ditemukan jauh sebelum Arnold Beckman (1900–2004). Max Cremer mengamati beda potensial melintasi membran kaca tipis pada 1906, dan Fritz Haber bersama muridnya Zygmunt Klemensiewicz memakainya untuk titrasi asam–basa pada 1909, menunjukkan bahwa potensialnya mengikuti logaritma aktivitas proton. Masalahnya listrik, bukan kimia: hambatan bola kaca puluhan sampai ratusan megaohm, sehingga voltmeter biasa yang menarik sedikit arus saja membuat potensialnya runtuh. Beckman, yang pernah bekerja di laboratorium telepon Western Electric, memakai tabung hampa sebagai penguat yang hampir tidak menarik arus dari elektrode. Alat pertamanya, yang ia buat untuk sari lemon Glen Joseph pada 1934, ditempatkan dalam kotak kayu dengan baterai di dalamnya. Ia lalu mendirikan perusahaan kecil di Pasadena dan memasarkannya.

*Pelajaran untuk kita:* penemuan kimia sering menunggu alat ukur yang tepat. Haber dan Klemensiewicz sudah memiliki elektrode yang benar; Beckman memberi cara membacanya tanpa mengganggunya. Ini juga pelajaran potensiometri secara umum: ukurlah potensial dengan arus yang praktis nol, kalau tidak yang kamu ukur bukan lagi potensial kesetimbangan.
:::

**Definisi operasional pH.** Karena aktivitas satu ion tidak dapat diukur tersendiri, pH yang dilaporkan pH meter didefinisikan secara operasional terhadap bufer baku *S*:

$$\text{pH}(X) = \text{pH}(S) + \frac{(E_S - E_X)\,F}{RT\ln 10}$$

Bufer baku primer yang umum (25 °C): kalium hidrogen ftalat 0,05 mol/kg (pH 4,005), fosfat ekuimolar KH₂PO₄–Na₂HPO₄ 0,025 mol/kg (pH 6,865), dan boraks 0,01 mol/kg (pH 9,180).

::: {.contoh}
**Contoh 12.16 · Kalibrasi dua titik**

Elektrode kombinasi memberi +176,4 mV dalam bufer pH 4,005 dan +9,4 mV dalam bufer pH 6,865 (25 °C). Hitung kemiringan dan efisiensinya, lalu pH sampel yang memberi −112,3 mV.

**Perkiraan.** Selisih 167 mV untuk 2,86 satuan pH, sekitar 58 mV/pH. Dari bufer 6,865, sampel lebih rendah 122 mV, sekitar 2,1 satuan pH lebih tinggi: pH sekitar 8,95.

**Penyelesaian.** Kemiringan = (176,4 − 9,4)/(6,865 − 4,005) = 167,0/2,860 = **58,39 mV/pH**; efisiensi 58,39/59,16 = **98,7 %**. pH sampel = 6,865 + (9,4 − (−112,3))/58,39 = 6,865 + 2,084 = **8,95**.

**Memahami hasil.** Sampel berada di luar rentang kedua bufer, sehingga hasilnya bergantung pada asumsi bahwa kemiringan tetap sampai pH 9. Kalibrasi yang baik memakai dua bufer yang **mengapit** pH sampel (misalnya 6,865 dan 9,180 untuk sampel ini). Kemiringan di bawah sekitar 95 % biasanya tanda elektrode kotor, bola kaca kering, atau sambungan cair tersumbat.
:::

**Sumber galat pengukuran pH.**

- **Galat alkali (galat natrium)**: pada pH sangat tinggi, [H⁺] begitu kecil sehingga Na⁺ (dan Li⁺, K⁺) ikut "terbaca" sebagai H⁺, dan pH yang terbaca terlalu **rendah**.
- **Galat asam**: dalam asam sangat kuat (pH < 0,5) pH terbaca terlalu tinggi.
- **Potensial sambungan cair**: berbeda antara bufer kalibrasi dan sampel (terutama untuk sampel dengan kekuatan ion sangat berbeda, suspensi, atau pelarut bukan air), dengan galat sekitar 0,01–0,02 satuan pH atau lebih.
- **Suhu**: kemiringan 54,2 mV/pH pada 0 °C dan 61,5 mV/pH pada 37 °C; pH bufer dan sampel juga berubah dengan suhu. pH meter mengoreksi kemiringan, bukan pH sampel.
- **Bufer kalibrasi yang tercemar** atau kedaluwarsa (bufer basa menyerap CO₂), dan **waktu kesetimbangan** yang terlalu pendek pada sampel encer atau tidak berbufer.

::: {.contoh}
**Contoh 12.17 · Galat natrium pada pH tinggi**

Respons elektrode kaca terhadap campuran H⁺ dan Na⁺ dapat ditulis seolah-olah aktivitasnya *a*H + *k*H,Na*a*Na, dengan *k*H,Na koefisien selektivitas (subbab 12.9). Untuk sebuah elektrode serbaguna, *k*H,Na = 10⁻¹². Berapa pH yang terbaca untuk larutan pH 12,50 yang mengandung Na⁺ 1,0 M?

**Perkiraan.** *a*H = 10⁻¹²·⁵ = 3 × 10⁻¹³; suku natrium 10⁻¹² × 1 = 10⁻¹², lebih besar. pH terbaca dekat 12, jauh di bawah 12,5.

**Penyelesaian.** Aktivitas tampak = 3,16 × 10⁻¹³ + 1,0 × 10⁻¹² = 1,32 × 10⁻¹²; pH terbaca = **11,88**; galat −0,62 satuan pH.

**Memahami hasil.** Selektivitas 10¹² kali terdengar luar biasa, tetapi pada pH 12,5 dalam NaOH 1 M, Na⁺ lebih banyak 10¹² kali dari H⁺. Untuk pengukuran di atas pH sekitar 11, dipakai kaca khusus berbasis litium dengan *k*H,Na jauh lebih kecil. Pelajaran umumnya: selektivitas suatu elektrode selalu harus dibandingkan dengan **perbandingan aktivitas** pengganggu dan analit dalam sampel.
:::

**Kompensasi suhu.** Kemiringan elektrode sebanding dengan suhu mutlak, 0,1984*T* mV per satuan pH. Hampir semua elektrode pH dirancang sehingga garis kalibrasi pada berbagai suhu berpotongan di sekitar pH 7, **titik isopotensial**. Pengukur pH dengan kompensasi suhu otomatis (ATC) membaca suhu dengan sensor dan mengganti kemiringan; yang **tidak** dapat dikoreksinya adalah perubahan pH sampel sendiri karena suhu (kesetimbangan asam–basa dan *K*w bergantung suhu).

::: {.contoh}
**Contoh 12.18 · Mengukur pH pada 37 °C dengan kalibrasi 25 °C**

Sebuah pH meter dikalibrasi pada 25 °C dan tidak mempunyai kompensasi suhu. Elektrodenya ideal dengan titik isopotensial pH 7,00. Dua sampel diukur pada 37 °C: pH sebenarnya 4,00 dan 9,50. Berapa pH yang terbaca?

**Perkiraan.** Kemiringan sebenarnya 61,5 mV, sedangkan meter menganggap 59,2 mV: perbandingan 1,04. Jarak dari pH 7 dibaca 4 % terlalu jauh: 3 × 0,04 = 0,12 untuk sampel asam, 2,5 × 0,04 = 0,10 untuk sampel basa.

**Penyelesaian.** Kemiringan pada 37 °C = 59,16 × 310,15/298,15 = 61,54 mV. pH terbaca = 7,00 + (pH − 7,00) × 61,54/59,16. Sampel pH 4,00 terbaca **3,88** (−0,12); sampel pH 9,50 terbaca **9,60** (+0,10).

**Memahami hasil.** Galat akibat suhu nol di titik isopotensial dan tumbuh sebanding dengan jarak dari pH 7. Untuk sampel netral hampir tidak ada masalah; untuk cairan lambung atau larutan basa, 0,1 satuan pH sudah lebih besar dari semua galat lain. Kompensasi suhu menghapus galat ini, tetapi ada dua catatan. Pertama, bufer kalibrasi juga harus diberi nilai pH **pada suhunya** (bufer fosfat 6,865 pada 25 °C bernilai sekitar 6,84 pada 37 °C). Kedua, pH darah yang diukur pada 37 °C tidak sama dengan pH sampel yang sama setelah didinginkan ke 25 °C; yang berubah adalah kimia sampel, bukan elektrode.
:::

::: {.kuis}
**Kuis cepat 12.8**

(a) Berapa kemiringan teoretis elektrode pH pada 37 °C? (b) Potensial sambungan cair sampel berbeda 1,5 mV dari bufer kalibrasi. Berapa galat pH yang ditimbulkannya?
:::
