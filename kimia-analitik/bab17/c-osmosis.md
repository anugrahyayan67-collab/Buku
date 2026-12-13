## 17.8 Osmosis balik

Bila larutan garam dan air murni dipisahkan oleh membran yang hanya meloloskan air, air mengalir ke larutan garam. Itulah **osmosis**: air bergerak ke tempat potensial kimianya lebih rendah, dan larutan mempunyai potensial kimia air yang lebih rendah daripada air murni. Aliran berhenti bila tekanan pada sisi larutan dinaikkan sebesar **tekanan osmotik** π. Untuk larutan encer, van 't Hoff memberikan:

$$\pi = i\,c\,R\,T \qquad \text{(17.11)}$$

dengan *c* konsentrasi molar zat terlarut dan *i* jumlah partikel per satuan rumus (2 untuk NaCl yang terurai sempurna). Bila tekanan pada sisi larutan dibuat **lebih besar** dari π, arah aliran berbalik: air dipaksa keluar dari larutan melewati membran, meninggalkan garam. Itulah **osmosis balik** (*reverse osmosis*, RO), dan persamaan (17.7) menunjukkan bahwa fluks hanya positif bila Δ*P* > Δπ.

![Gambar 17.4 Panah biru menunjukkan aliran bersih air. Selisih tekanan didefinisikan dari sisi larutan dikurangi sisi air murni. Pada ΔP = Δπ aliran bersih nol.](fig/osmosis.png)

Membran RO tidak memiliki pori dalam arti biasa. Air larut dalam lapisan poliamida yang sangat tipis, berdifusi menembusnya, dan keluar di sisi lain; ion terhidrasi hampir tidak larut dalam lapisan itu. Mekanisme ini disebut **difusi–larutan**, dan rejeksi garam membran RO modern mencapai 99,5–99,8 %. Molekul netral kecil seperti CO₂, NH₃, dan beberapa pelarut organik kecil larut dalam membran sama mudahnya dengan air dan ikut lolos.

::: {.contoh}
**Contoh 17.16 · Tekanan untuk mengubah air laut menjadi air tawar**

Anggap air laut setara dengan larutan NaCl 35 g/L. (a) Hitung tekanan osmotiknya pada 25 °C. (b) Bila separuh air diambil sebagai permeat, berapa tekanan osmotik konsentrat yang tertinggal? (c) Energi minimum termodinamika untuk mengambil separuh air adalah π₀ ln [1/(1 − *r*)]/*r* per satuan volume permeat, dengan *r* = 0,5. Hitung dalam kWh/m³.

**Perkiraan.** 35/58 ≈ 0,6 M NaCl, 1,2 M partikel; *RT* ≈ 25 L bar/mol: π ≈ 30 bar. Konsentrat dua kali lebih pekat: sekitar 60 bar.

**Penyelesaian.** (a) *c* = 35/58,44 = 0,599 M; π = 2 × 0,599 × 0,08314 × 298,15 = **29,7 bar**. (b) Garam yang sama dalam separuh volume: π ≈ **59,4 bar**. (c) *W* = 29,7 bar × ln 2/0,5 = 41,2 bar. Karena 1 bar = 10⁵ J/m³, *W* = 4,12 × 10⁶ J/m³ = **1,14 kWh/m³**.

**Memahami hasil.** Pompa RO harus menekan lebih tinggi daripada tekanan osmotik di **ujung keluar** modul, bukan di ujung masuk, karena air laut makin pekat sepanjang jalannya. Itulah sebabnya instalasi desalinasi bekerja pada 55–70 bar. Nilai 29,7 bar memakai van 't Hoff yang ideal; tekanan osmotik air laut sesungguhnya sedikit lebih rendah, sekitar 27 bar, karena ion tidak sepenuhnya bebas (koefisien osmotik sekitar 0,9). Energi nyata instalasi modern sekitar dua sampai tiga kali batas termodinamika ini, jauh lebih hemat daripada menyuling air laut, yang harus menguapkan air dengan kalor penguapan 2,4 MJ/kg (sekitar 670 kWh/m³ tanpa pemulihan kalor).
:::

::: {.otak}
**Otak-atik · Air yang terlalu murni tetapi asam**

Air dari depot isi ulang yang memakai RO sering memiliki daya hantar hanya beberapa µS/cm, tetapi bila pH-nya diukur, hasilnya sekitar 5,5–6. Bagaimana air yang hampir tanpa ion dapat bersifat asam? Coba jelaskan sebelum membaca.

Membran RO menahan ion, tetapi CO₂ terlarut adalah molekul netral kecil yang menembus membran bersama air. Lagi pula, begitu air disimpan terbuka, ia menyerap CO₂ dari udara sampai setimbang. Dengan tekanan parsial CO₂ sekitar 4,2 × 10⁻⁴ atm, tetapan Henry 0,034 M/atm, dan *K*a1 asam karbonat 4,45 × 10⁻⁷:

[H⁺] = √(*K*a1 × *K*H × *p*CO₂) = √(4,45 × 10⁻⁷ × 0,034 × 4,2 × 10⁻⁴) = 2,5 × 10⁻⁶ M, pH = **5,6**.

Air laut atau air tanah yang kaya bikarbonat tidak menunjukkan keasaman ini karena HCO₃⁻ menyangganya; RO justru membuang penyangga itu (HCO₃⁻ ditahan) dan meloloskan asamnya (CO₂). Dua pelajaran analitik muncul. Pertama, pH air murni sulit diukur: elektrode pH memerlukan ion, dan pembacaan pada air berdaya hantar rendah lambat dan tidak stabil. Kedua, "pH 5,6" adalah pH alami air hujan yang tidak tercemar; hujan disebut **asam** hanya bila pH-nya di bawah sekitar 5,6, bukan di bawah 7.
:::

Model difusi–larutan membuat ramalan yang terdengar janggal: menaikkan tekanan **memperbaiki** rejeksi. Alasannya, air dan garam menembus membran dengan gaya dorong yang berbeda. Fluks air mengikuti persamaan (17.7), *J*w = *A*(Δ*P* − Δπ), dan naik bila tekanan dinaikkan. Fluks garam, sebaliknya, hanya didorong oleh perbedaan konsentrasi melintasi membran, *J*s = *B*(*c*f − *c*p), dan hampir tidak dipengaruhi tekanan. Konsentrasi permeat adalah perbandingan keduanya, *c*p = *J*s/*J*w, sehingga makin banyak air yang didorong untuk garam yang sama, makin encer permeatnya. Akibat sebaliknya juga benar dan penting dalam praktik: ketika instalasi RO dimatikan atau tekanannya turun, air pertama yang keluar saat dinyalakan kembali lebih asin, dan permeat itu dibuang dulu.

::: {.contoh}
**Contoh 17.17 · Tekanan yang lebih tinggi, permeat yang lebih murni**

Air payau setara NaCl 2,0 g/L diolah dengan membran RO yang memiliki *A* = 1,0 L m⁻² h⁻¹ bar⁻¹ dan *B* = 0,15 L m⁻² h⁻¹ pada 25 °C. Hitung fluks air, konsentrasi permeat, dan rejeksi pada Δ*P* = 8, 12, dan 16 bar. Anggap *c*p jauh lebih kecil dari *c*f dan abaikan polarisasi konsentrasi.

**Rencana.** Hitung π umpan dengan persamaan (17.11), lalu *J*w = *A*(Δ*P* − π) (π permeat dapat diabaikan), *J*s ≈ *B c*f, dan *c*p = *J*s/*J*w.

**Perkiraan.** π ≈ 2 × 0,034 M × 25 L bar/mol ≈ 1,7 bar. Pada 8 bar fluks sekitar 6 LMH; *B c*f = 300 mg m⁻² h⁻¹ dibagi 6 L: sekitar 50 mg/L.

**Penyelesaian.** π = 2 × (2,0/58,44) × 0,08314 × 298,15 = 1,70 bar.

| Δ*P* (bar) | 8 | 12 | 16 |
|---|---|---|---|
| *J*w (L m⁻² h⁻¹) | 6,3 | 10,3 | 14,3 |
| *c*p (mg/L) | 48 | 29 | 21 |
| *R* | 0,976 | 0,985 | 0,990 |

**Memahami hasil.** Menggandakan tekanan dari 8 ke 16 bar lebih dari menggandakan fluks (karena π dikurangkan dulu) dan menurunkan garam di permeat lebih dari separuh. Rejeksi garam membran tidak dapat ditulis sebagai satu angka tanpa menyebut kondisinya; lembar data pabrik mencantumkan tekanan, konsentrasi umpan, perolehan, dan suhu uji. Suhu pun berpengaruh: *A* dan *B* sama-sama naik dengan suhu, tetapi *B* naik lebih cepat, sehingga air hangat memberi fluks lebih besar dengan permeat yang sedikit lebih asin.
:::

Perolehan air (*r*, bagian umpan yang menjadi permeat) dibatasi bukan hanya oleh tekanan osmotik konsentrat, tetapi juga oleh **pengerakan**. Dengan rejeksi hampir sempurna, konsentrat dipekatkan dengan faktor 1/(1 − *r*): 2 kali pada perolehan 50 %, 4 kali pada 75 %, dan 10 kali pada 90 %. Ca²⁺, SO₄²⁻, HCO₃⁻, dan silika di air tanah yang aman pada konsentrasi umpan dapat melewati hasil kali kelarutan CaCO₃, CaSO₄, atau batas kelarutan silika setelah dipekatkan empat kali, apalagi di permukaan membran yang lebih pekat lagi karena polarisasi (Contoh 17.13). Karena itu umpan RO sering diasamkan sedikit (mengubah HCO₃⁻ menjadi CO₂, yang lalu ikut lolos ke permeat seperti diterangkan di Otak-atik di atas) dan diberi zat antikerak, atau dilunakkan dulu. Perhitungan kelarutan dari Bab 4 dan Bab 5 menentukan berapa perolehan yang aman.

::: {.ilmuwan}
**Jejak ilmuwan · Loeb, Sourirajan, dan membran yang tipis di satu sisi**

Pada akhir 1950-an, para peneliti sudah tahu bahwa lapisan selulosa asetat dapat menahan garam sambil meloloskan air; Reid dan Breton di Universitas Florida menunjukkannya pada 1959. Masalahnya adalah fluks: lapisan yang cukup kuat untuk menahan tekanan puluhan bar terlalu tebal, sehingga air yang menembus terlalu sedikit untuk berguna.

Sidney Loeb dan Srinivasa Sourirajan di University of California, Los Angeles, memecahkan masalah itu sekitar tahun 1960 bukan dengan bahan baru, melainkan dengan **struktur** baru. Mereka mencetak larutan selulosa asetat dengan zat tambahan pembentuk pori, membiarkan permukaannya menguap sebentar, lalu mencelupkannya ke air dingin dan memanaskannya. Hasilnya membran asimetris: kulit padat yang sangat tipis di satu sisi, ditopang lapisan berpori yang tebal di bawahnya. Kulit tipis itu menahan garam, lapisan berpori menahan tekanan, dan fluks naik berlipat-lipat. Pada pertengahan 1960-an, instalasi RO pertama untuk air minum kota mulai beroperasi di California, dan membran komposit film tipis poliamida yang dipakai sekarang adalah keturunan langsung gagasan "tipis di tempat yang memisahkan, tebal di tempat yang menopang".

*Pelajaran untuk kita:* persamaan (17.7) mengatakan fluks berbanding terbalik dengan tebal lapisan yang memisahkan. Loeb dan Sourirajan tidak mencari bahan yang lebih selektif; mereka bertanya bagian mana dari membran yang benar-benar perlu selektif. Memecah suatu benda menjadi fungsi-fungsinya, lalu merancang setiap bagian untuk satu fungsi saja, adalah cara berpikir insinyur yang sangat berguna bagi analis yang merancang alat dan prosedur.
:::

::: {.kuis}
**Kuis cepat 17.8**

(a) Hitung tekanan osmotik air payau dengan NaCl 3000 mg/L pada 25 °C. Mengapa desalinasi air payau jauh lebih murah daripada air laut? (b) Larutan glukosa 0,20 M dan NaCl 0,10 M memiliki tekanan osmotik yang hampir sama. Mengapa?
:::

## 17.9 Elektrodialisis dan membran penukar ion

Resin penukar ion dapat dibuat berbentuk lembaran: **membran penukar kation** (bergugus sulfonat, bermuatan negatif tetap) meloloskan kation dan menolak anion; **membran penukar anion** (bergugus amonium kuaterner) meloloskan anion dan menolak kation. Penolakan ion bermuatan sama dengan gugus tetap disebut **eksklusi Donnan**.

::: {.dalam}
**Lebih dalam: dari mana eksklusi Donnan berasal?**

Bayangkan membran penukar kation dengan muatan tetap negatif *X* (mol/L volume membran), direndam dalam NaCl dengan konsentrasi *c*. Di dalam membran, kenetralan listrik menuntut [Na⁺]m = [Cl⁻]m + *X*. Di batas membran–larutan, kesetimbangan untuk NaCl yang dapat bergerak bebas menuntut hasil kali konsentrasi (tepatnya keaktifan) yang sama di kedua sisi:

[Na⁺]m[Cl⁻]m = *c*².

Kedua persamaan memberi [Cl⁻]m = (−*X* + √(*X*² + 4*c*²))/2. Bila *X* ≫ *c*, hasilnya [Cl⁻]m ≈ *c*²/*X*. Untuk *X* = 2,0 M (khas membran) dan *c* = 0,010 M, [Cl⁻]m = 5,0 × 10⁻⁵ M: klorida di dalam membran **200 kali** lebih encer daripada di larutan. Pada *c* = 0,10 M perbandingannya 20, dan pada *c* = 0,50 M hanya 4,2.

Dua kesimpulan penting. Pertama, eksklusi Donnan bekerja baik pada larutan encer dan melemah pada larutan pekat; membran penukar ion tidak dapat menahan ion bermuatan sama dengan sempurna dalam air laut pekat. Kedua, gejala yang sama berlaku pada butiran resin: elektrolit dari larutan pekat dapat masuk ke dalam resin, sedangkan dari larutan encer hampir tidak. Ini juga dasar pemisahan **eksklusi ion**, yang memisahkan asam lemah netral dari asam kuat yang terion.
:::

**Elektrodialisis** (ED) menyusun membran kation dan anion berselang-seling di antara dua elektrode, membentuk ratusan bilik sempit. Ketika arus dialirkan, kation bergerak ke katode dan anion ke anode. Di satu bilik, kation keluar melalui membran kation di satu sisi dan anion keluar melalui membran anion di sisi lain: bilik itu menjadi encer (**diluat**). Di bilik sebelahnya, ion masuk tetapi tidak dapat keluar karena terhalang membran bermuatan sama: bilik itu menjadi pekat (**konsentrat**). Satu pasangan bilik disebut **pasangan sel**.

![Gambar 17.5 Telusuri satu ion dari bilik tengah. Na⁺ keluar ke kanan melalui membran kation. Cl⁻ keluar ke kiri melalui membran anion. Kedua bilik tetangga mendapat tambahan garam dari pasangan bilik di kedua sisinya.](fig/elektrodialisis.png)

Setiap ekuivalen garam yang dipindahkan dari diluat memerlukan satu faraday muatan **per pasangan sel**. Karena arus yang sama mengalir melewati semua *n* pasangan sel secara seri, arus yang diperlukan untuk memindahkan garam dari aliran diluat dengan laju *Q* (L/s), menurunkan konsentrasinya sebesar Δ*c* (mol/L), adalah:

$$I = \frac{z\,F\,Q\,\Delta c}{n\,\eta} \qquad \text{(17.12)}$$

dengan η efisiensi arus (biasanya 0,85–0,95; sisanya hilang karena kebocoran ion bermuatan sama dan aliran air).

::: {.contoh}
**Contoh 17.18 · Arus untuk menawarkan air payau**

Air payau NaCl 0,050 M harus diturunkan menjadi 0,005 M dengan laju 1,0 m³/jam, memakai tumpukan elektrodialisis dengan 100 pasangan sel dan efisiensi arus 90 %. Hitung arus yang diperlukan.

**Perkiraan.** 1 m³/jam ≈ 0,28 L/s; garam yang dipindahkan 0,045 M × 0,28 ≈ 0,0125 mol/s; dikali 96 500 ≈ 1200 A; dibagi 100 pasangan sel dan 0,9: sekitar 13 A.

**Penyelesaian.** *Q* = 1000/3600 = 0,2778 L/s; laju garam = 0,2778 × 0,045 = 0,0125 mol/s. Dengan persamaan (17.12): *I* = 1 × 96 485 × 0,0125/(100 × 0,90) = **13,4 A**.

**Memahami hasil.** Menyusun banyak pasangan sel dalam satu tumpukan mengubah arus ribuan ampere menjadi belasan ampere dengan tegangan yang lebih tinggi; ini jauh lebih mudah dan murah dicatu. Elektrodialisis unggul untuk air payau karena energi yang diperlukan sebanding dengan jumlah garam yang dipindahkan; untuk air laut, garamnya terlalu banyak, dan RO lebih hemat. Ini kebalikan dari RO, yang memindahkan **air** dari garam, sehingga energinya lebih bergantung pada volume air.
:::

Arus bukan satu-satunya ongkos; tegangan juga. Daya listrik adalah arus kali tegangan, dan tegangan setiap pasangan sel (biasanya sekitar 0,5–1,5 V) harus melawan hambatan larutan dan membran serta potensial konsentrasi yang timbul ketika diluat dan konsentrat berbeda kepekatan. Diluat yang makin encer makin buruk menghantar listrik, sehingga elektrodialisis menjadi mahal tepat di bagian akhir penawaran. Ada pula batas arus: ion di lapisan tipis dekat permukaan membran di sisi diluat habis lebih cepat daripada yang dapat diganti oleh difusi. Pada **rapat arus batas** itu, konsentrasi ion di permukaan mendekati nol, arus tambahan tidak lagi dibawa oleh garam, tetapi oleh H⁺ dan OH⁻ dari penguraian air; pH di kedua sisi membran bergeser, dan endapan Mg(OH)₂ atau CaCO₃ dapat terbentuk di sisi konsentrat. Rapat arus batas sebanding dengan konsentrasi diluat dan koefisien perpindahan massa, gagasan yang sama dengan model film di subbab 17.6.

Dua pengembangan lahir dari pemahaman itu. **Elektrodialisis balik** (EDR) menukar kutub elektrode beberapa kali per jam, sehingga bilik diluat dan konsentrat bertukar peran dan kerak yang mulai terbentuk larut kembali. **Elektrodeionisasi** (EDI) mengisi bilik diluat dengan butiran resin penukar ion. Resin menjaga bilik tetap menghantar meskipun airnya sudah sangat murni, dan penguraian air di permukaan resin, yang tadi merupakan gangguan, kini dimanfaatkan: H⁺ dan OH⁻ yang terbentuk terus-menerus meregenerasi resin tanpa asam dan basa. Banyak alat pemurni air laboratorium memakai RO yang diikuti EDI, lalu unggun campuran kecil untuk mencapai 18,2 MΩ cm.

::: {.contoh}
**Contoh 17.19 · Energi untuk menawarkan air payau dengan elektrodialisis**

Untuk tumpukan pada Contoh 17.18 (13,4 A, 100 pasangan sel, 1,0 m³/jam), anggap tegangan rata-rata 1,0 V per pasangan sel. Hitung daya listrik dan energi per meter kubik air tawar. Bagaimana energinya bila air payau hanya perlu diturunkan dari 0,050 M menjadi 0,025 M?

**Perkiraan.** 13 A × 100 V ≈ 1,3 kW untuk 1 m³ per jam: sekitar 1,3 kWh/m³.

**Penyelesaian.** Tegangan tumpukan = 100 × 1,0 = 100 V; daya = 13,4 × 100 = **1,34 kW**; energi = 1,34 kWh untuk 1,0 m³, yaitu **1,34 kWh/m³**. Bila Δ*c* hanya 0,025 M, bukan 0,045 M, arus dan energi turun sebanding, menjadi sekitar 0,025/0,045 = 0,56 kali, sekitar **0,74 kWh/m³**, dengan anggapan tegangan per pasangan sel sama.

**Memahami hasil.** Energi elektrodialisis sebanding dengan garam yang dipindahkan; energi RO lebih ditentukan oleh volume air dan tekanan osmotik. Untuk air payau yang hanya perlu "dikurangi asinnya" sedikit, ED unggul; untuk air laut yang harus dibuang 99 % garamnya, RO unggul. Anggapan tegangan tetap sebenarnya terlalu optimistis untuk penurunan yang dalam: makin encer diluat, makin tinggi tegangan yang diperlukan untuk arus yang sama.
:::

Membran penukar ion juga menjadi jantung industri **klor-alkali**: membran perfluorosulfonat (Nafion) memisahkan ruang anode (NaCl → Cl₂) dan ruang katode (H₂O → H₂ + OH⁻), meloloskan Na⁺ tetapi menahan OH⁻ dan Cl⁻, sehingga NaOH yang dihasilkan hampir bebas klorida. Membran sejenis dipakai dalam sel bahan bakar hidrogen dan elektroliser air.

::: {.kuis}
**Kuis cepat 17.9**

(a) Mengapa membran penukar kation menolak Cl⁻ dengan baik pada NaCl 0,01 M tetapi kurang baik pada 0,5 M? (b) Bila jumlah pasangan sel dinaikkan menjadi 200 tanpa mengubah aliran dan Δ*c*, berapa arus yang diperlukan?
:::

## 17.10 Membran dalam analisis dan industri

Membran bukan hanya alat pengolahan; di dalam alat analisis, membran sering menjadi bagian yang menentukan selektivitas.

- **Elektrode selektif ion**: membran kaca (pH), kristal LaF₃ (fluorida), atau membran polimer berionofor (K⁺ dengan valinomisin) menghasilkan potensial yang bergantung pada satu ion. Prinsipnya dibahas di *Kimia Analitik 2*.
- **Difusi gas**: elektrode amonia dan CO₂, serta penganalisis aliran, memakai membran hidrofobik yang hanya meloloskan gas. Larutan sampel dibasakan sehingga NH₄⁺ menjadi NH₃ yang menembus membran; ion-ion lain tertinggal.
- **Supresor kromatografi ion**: membran atau resin penukar ion di antara kolom pemisah dan detektor konduktivitas, dibahas di contoh berikut.
- **Hemodialisis**: membran serat berongga dengan luas sekitar 1–2 m² membuang urea, kreatinin, dan kalium dari darah pasien gagal ginjal, dengan larutan dialisat yang komposisi elektrolitnya diatur agar ion yang diperlukan tidak ikut hilang.
- **Pengolahan sampel**: penyaringan membran 0,45 µm untuk analisis air, ultrafiltrasi untuk membuang protein sebelum analisis obat dalam plasma, dan dialisis mikro untuk mengambil sampel cairan antarsel dari jaringan hidup.

::: {.contoh}
**Contoh 17.20 · Mengapa kromatografi ion perlu supresor?**

Eluen kromatografi anion berisi Na₂CO₃ 3,5 mM dan NaHCO₃ 1,0 mM. Konduktivitas molar ion (S cm² mol⁻¹): Na⁺ 50,1; ½CO₃²⁻ 69,3 (jadi 138,6 per mol CO₃²⁻); HCO₃⁻ 44,5; H⁺ 349,8; Cl⁻ 76,3. (a) Hitung konduktivitas latar eluen. (b) Supresor menukar semua Na⁺ dengan H⁺, sehingga eluen menjadi H₂CO₃ 4,5 mM (*K*a1 = 4,45 × 10⁻⁷). Hitung konduktivitas latar sesudahnya. (c) Bandingkan sinyal klorida 0,10 mM sebelum supresor (sebagai NaCl) dan sesudahnya (sebagai HCl).

**Perkiraan.** Sebelum supresor, latar ratusan µS/cm. H₂CO₃ adalah asam yang sangat lemah: [H⁺] sekitar 4 × 10⁻⁵ M, latar hanya belasan µS/cm.

**Penyelesaian.** Untuk *c* dalam mM, κ (µS/cm) = Σ *c*ᵢλᵢ. (a) κ = 8,0 × 50,1 + 3,5 × 138,6 + 1,0 × 44,5 = **930 µS/cm**. (b) [H⁺] = √(4,45 × 10⁻⁷ × 4,5 × 10⁻³) = 4,47 × 10⁻⁵ M = 0,0447 mM; κ = 0,0447 × (349,8 + 44,5) = **17,6 µS/cm**, sekitar 53 kali lebih rendah. (c) Sebelum: 0,10 × (50,1 + 76,3) = 12,6 µS/cm; sesudah: 0,10 × (349,8 + 76,3) = **42,6 µS/cm**, 3,4 kali lebih besar.

**Memahami hasil.** Supresor melakukan dua hal sekaligus: latar turun 53 kali, dan sinyal analit naik 3,4 kali karena ion lawannya diganti H⁺ yang sangat lincah. Perbandingan sinyal terhadap latar membaik sekitar 180 kali. Inilah pertukaran ion dan membran yang bekerja bersama dalam satu instrumen: kolom penukar ion memisahkan anion, dan membran penukar kation mengubah eluen menjadi air yang hampir tidak menghantar.
:::

Ultrafiltrasi juga menjawab pertanyaan yang sangat penting dalam farmakologi dan toksikologi: berapa bagian obat dalam plasma yang **bebas**, tidak terikat protein? Hanya obat bebas yang dapat menembus dinding pembuluh dan mencapai tempat kerjanya, dan hanya obat bebas yang lolos membran ultrafiltrasi. Plasma disentrifus dalam tabung ultrafiltrasi berMWCO sekitar 10–30 kDa; albumin dan kompleks obat–albumin tertahan, sedangkan obat bebas lolos bersama air dengan konsentrasi yang sama dengan di plasma.

::: {.contoh}
**Contoh 17.21 · Obat bebas dalam plasma**

Plasma pasien mengandung fenitoin total 10,0 µg/mL. Ultrafiltrat yang diperoleh dengan tabung ultrafiltrasi (diambil tidak lebih dari sekitar 20 % volume plasma) mengandung 0,80 µg/mL. Dalam uji terpisah, larutan baku fenitoin dalam penyangga tanpa protein memberi filtrat dengan perolehan 100 %. Hitung fraksi bebas dan jelaskan mengapa uji penyangga itu perlu.

**Perkiraan.** 0,8/10 = 8 %; 92 % terikat protein.

**Penyelesaian.** Fraksi bebas *f*u = 0,80/10,0 = **0,080** (8,0 %), sehingga 92 % terikat protein.

**Memahami hasil.** Uji penyangga membuktikan bahwa membran dan tabung itu sendiri tidak menyerap obat; tanpa uji itu, penyerapan pada membran akan terbaca sebagai "terikat protein" dan *f*u terlalu rendah. Volume filtrat dibatasi agar protein di atas membran tidak terlalu dipekatkan, yang akan menggeser kesetimbangan pengikatan selama pengukuran. Mengapa angka 8 % penting? Fenitoin dipantau kadarnya karena rentang terapinya sempit, dan pada pasien dengan albumin rendah atau gagal ginjal fraksi bebasnya dapat naik dua kali; kadar total yang tampak "normal" lalu menyembunyikan kadar bebas yang beracun. Sekali lagi, analit yang bermakna secara biologis adalah satu bentuk tertentu (spesiasi), bukan jumlah totalnya.
:::

Penutup yang sederhana tetapi sering disalahpahami adalah alat **TDS** (*total dissolved solids*) saku yang dijual bersama pemurni air. Alat ini sebenarnya pengukur daya hantar yang mengalikan konduktivitas dengan faktor tetap, biasanya sekitar 0,5–0,7, untuk "menebak" padatan terlarut dalam mg/L; air dengan 450 µS/cm dibaca sekitar 290 mg/L pada faktor 0,65. Faktor itu hanya benar untuk campuran garam tertentu, dan yang lebih penting, alat ini sama sekali buta terhadap zat yang tidak menghantar listrik: bakteri, virus, pestisida, dan logam renik dalam jumlah yang berbahaya tetapi terlalu sedikit untuk mengubah daya hantar. Angka TDS rendah adalah tanda bahwa membran RO menahan garam, bukan bukti bahwa air aman diminum.

::: {.kuis}
**Kuis cepat 17.10**

(a) Mengapa sampel harus dibasakan sebelum NH₄⁺ dapat ditentukan dengan elektrode difusi gas amonia? (b) Pada kromatografi kation dengan eluen HCl, supresor harus mengubah eluen menjadi apa agar latarnya rendah?
:::

::: {.awas}
**Awas · Kesalahan yang sering terjadi dengan resin dan membran**

1. **Lupa satuan ekuivalen.** Satu milimol Ca²⁺ memakai 2 meq kapasitas resin. Menghitung kapasitas dalam milimol membuat kolom tampak dua kali lebih besar daripada sesungguhnya untuk ion bermuatan dua, dan tiga kali untuk Fe³⁺ atau Al³⁺.
2. **Resin kering dimasukkan langsung ke kolom.** Resin mengembang ketika basah; kolom kaca yang diisi resin kering lalu dibasahi dapat pecah. Rendam dulu resin dalam air atau eluen, baru dikemas.
3. **Bentuk ion salah.** Resin dibeli dalam bentuk Na⁺ atau Cl⁻. Untuk menentukan garam total (Contoh 17.5), resin harus diubah dulu ke bentuk H⁺ dengan HCl berlebih lalu dibilas sampai eluat netral; kalau tidak, titrasi memberi hasil terlalu rendah.
4. **Membran mengering.** Membran RO, UF, dan penukar ion yang pernah basah tidak boleh dibiarkan kering: pori runtuh dan membran retak. Simpan dalam larutan pengawet sesuai petunjuk pabrik.
5. **Menganggap filtrat bebas analit hilang.** Analit dapat terserap pada membran penyaring, terutama analit hidrofobik pada nilon dan protein pada membran yang tidak diblok. Buang beberapa mililiter filtrat pertama, atau uji perolehan kembali penyaringan.
:::

::: {.inti}
**Inti bab**

1. Resin penukar ion membawa gugus bermuatan tetap dan ion lawan yang dapat ditukar; kapasitas dihitung dalam ekuivalen, dan pertukaran selalu stoikiometrik.
2. Koefisien selektivitas (17.1) mengikuti muatan, lalu jari-jari terhidrasi. Untuk ion renik, *D*v berbanding terbalik dengan [eluen] pangkat *z*A/*z*E (17.2); volume retensi *V*R ≈ *D*v*V*b (17.4).
3. Larutan encer memihak ion bermuatan tinggi, larutan pekat memihak ion bermuatan rendah: dasar pelunakan dan regenerasi.
4. Eksklusi ukuran memisahkan tanpa interaksi kimia, *V*e = *V*₀ + *K*SEC*V*i (17.5); dialisis berulang bekerja seperti ekstraksi berulang.
5. Proses membran dibedakan menurut gaya dorong (tekanan, konsentrasi, potensial listrik) dan apa yang ditahan; fluks *J* = *L*p(Δ*P* − Δπ) (17.7), rejeksi *R* = 1 − *c*p/*c*f, pemekatan dengan kehilangan (17.9).
6. Osmosis balik harus mengalahkan tekanan osmotik (17.11) konsentrat, sekitar 60 bar untuk air laut; elektrodialisis memerlukan arus sebanding dengan garam yang dipindahkan (17.12).
7. Eksklusi Donnan membuat membran penukar ion selektif, terutama dalam larutan encer.
8. Selektivitas bergantung pada keadaan: isoterm heterovalen (17.3) menunjukkan larutan encer menaikkan faktor pemisahan Ca/Na dari sekitar 3 menjadi 90; resin asam lemah dan resin kelat bergantung pada pH; kapasitas kolom diperebutkan ion matriks.
9. Rejeksi dan fluks bukan sifat membran saja: polarisasi konsentrasi (17.8) menaikkan konsentrasi di permukaan secara eksponensial, tekanan lebih tinggi memperbaiki rejeksi RO, dan diafiltrasi (17.10) menurunkan garam dengan faktor e per diavolume.
:::

::: {.terapan}
**Terapan · Depot air minum isi ulang**

Di banyak kota di Indonesia, sebagian besar rumah tangga membeli air minum dari depot isi ulang, bukan dari air kemasan bermerek. Rangkaian alat di depot biasanya terdiri atas penyaring pasir, karbon aktif (menyerap klorin dan zat organik), pelunak penukar ion (pada sumber air yang sadah), penyaring mikro 1–5 µm dan 0,5 µm, kadang membran osmosis balik, lalu lampu ultraviolet atau ozon untuk disinfeksi. Hampir setiap bab dari Bab 14 sampai 17 muncul di rangkaian itu: penyerapan, pertukaran ion, penyaringan menurut ukuran, dan osmosis balik.

Alat pengukur TDS (*total dissolved solids*) yang sering diperlihatkan penjual sebenarnya adalah konduktometer kecil: ia mengukur konduktivitas lalu mengalikannya dengan faktor sekitar 0,5–0,7 untuk memperkirakan mg/L garam. Angka TDS rendah menunjukkan bahwa RO bekerja, tetapi tidak menunjukkan bahwa air **aman**: bakteri, virus, dan banyak zat organik tidak menghantar listrik. Keamanan mikrobiologis bergantung pada disinfeksi, kebersihan galon, dan penggantian penyaring secara teratur, dan karena itu pengawasan depot mensyaratkan uji mikrobiologi berkala, bukan hanya uji TDS.
:::

## Menuju bab berikutnya

Sekarang kita dapat menjawab teka-teki lantanida. Pada kolom penukar kation, semua ion Ln³⁺ ditahan hampir sama kuat; selisih koefisien selektivitas di antara dua lantanida bersebelahan sangat kecil. Spedding tidak mengandalkan resin saja. Eluennya, amonium sitrat, membentuk **kompleks** dengan lantanida di fase air, dan kestabilan kompleks itu naik sedikit demi sedikit dari lantanum ke lutesium karena ionnya makin kecil. Lantanida yang lebih kecil lebih banyak terikat sebagai kompleks di fase air, sehingga *D*v-nya lebih kecil, dan ia keluar lebih dulu. Persamaan (17.2) dikalikan fraksi ion bebas, persis seperti fraksi α pada ekstraksi kelat di subbab 16.5.

Selisih *D*v dua lantanida bersebelahan mungkin hanya beberapa puluh persen. Yang membuat pemisahannya bersih adalah **jumlah tahap kesetimbangan**: kolom panjang berisi ribuan lapisan resin, dan setiap lapisan mengulang pemisahan kecil itu. Inilah gagasan yang sama dengan pelat teoretis di kolom distilasi (subbab 15.5) dan tabung Craig (subbab 16.7), dan ini pula gagasan dasar semua **kromatografi**.

Sepanjang Bab 14–17, kita telah melihat bahwa satu tahap pemisahan jarang cukup, dan bahwa banyak tahap kecil yang diulang dapat memisahkan zat yang hampir kembar. Bab 18 merumuskan gagasan ini secara umum: mengapa zat bergerak dengan kecepatan berbeda di kolom, mengapa pitanya melebar, dan bagaimana mengukur serta memperbaiki pemisahannya. Kita akan memulainya dari seorang ahli botani Rusia yang, pada awal abad ke-20, menuangkan ekstrak daun ke kolom kapur dan melihat pita-pita berwarna terpisah.
