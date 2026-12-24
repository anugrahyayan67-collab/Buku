## 10.3 Garis batas dan persamaan Clapeyron

Pada Gambar 10.4 suhu dijaga tetap pada −1 °C. Garis yang kita baca menunjukkan selisih potensial kimia, dan perpotongannya dengan sumbu mendatar memberi satu tekanan lebur. Sekarang bayangkan kita mengulangi pengukuran itu pada beberapa suhu yang berdekatan. Jika setiap tekanan lebur kita pasangkan dengan suhunya, titik-titik yang terkumpul akan membentuk garis batas es dan air pada diagram fase.

Kedua grafik itu sama-sama memakai tekanan, tetapi kemiringannya menjawab dua pertanyaan berbeda. Pada grafik pertama kita melihat seberapa cepat selisih potensial kimia berkurang ketika tekanan dinaikkan. Pada diagram fase kita mencari seberapa besar tekanan harus berubah agar es dan air tetap setimbang ketika suhu berubah. Kemiringan kedua inilah yang kita tulis sebagai $dp/dT$.

Kita mulai dengan angka dan mengacu pada satu mol zat dalam setiap fase. Pada ketelitian hitungan ini kita ambil titik lebur pada 1 bar sebesar 0 °C. Di titik acuan itu es dan air setimbang, sehingga potensial kimianya sama. Sekarang turunkan suhunya 1 K tanpa mengubah tekanan. Entropi molar es sekitar 41 J K⁻¹ mol⁻¹, sedangkan entropi molar air sekitar 63 J K⁻¹ mol⁻¹. Ikuti kedua kurva potensial kimia terhadap suhu. Pada tekanan tetap, kemiringan masing-masing kurva adalah $-S_\text{m}$. Tanda negatif berarti kurva menurun ke kanan. Ketika kita mendinginkan sampel, kita justru membacanya ke kiri. Kedua potensial kimia karena itu naik, dan kurva air yang lebih curam memberi kenaikan lebih besar.

Untuk selang pendek ini, anggap kedua kemiringan tetap. Bagi air, hasil kali $(-63\ \mathrm{J\,K^{-1}\,mol^{-1}})(-1\ \mathrm{K})$ memberi kenaikan 63 J mol⁻¹. Untuk es kenaikannya hanya 41 J mol⁻¹. Air kini berada 22 J mol⁻¹ di atas es. Pada diagram fase, kita telah bergeser ke kiri dari garis batas dan masuk ke daerah es.

Supaya kembali ke garis itu, kita harus menghapus selisih 22 J mol⁻¹ dengan cara lain, dan yang tersisa adalah tekanan. Naiknya potensial kimia ketika ditekan sebanding dengan volume molar. Untuk tambahan 1 bar atau $10^5$ Pa,

$$
\begin{aligned}
\text{es:}\quad &(19{,}65\times10^{-6}\ \text{m}^3\,\text{mol}^{-1})(10^{5}\ \text{Pa}) = 1{,}965\ \text{J mol}^{-1},\\
\text{air:}\quad &(18{,}02\times10^{-6}\ \text{m}^3\,\text{mol}^{-1})(10^{5}\ \text{Pa}) = 1{,}802\ \text{J mol}^{-1} .
\end{aligned}
$$

Kedua potensial kimia naik, tetapi kenaikan untuk es lebih besar karena volume molarnya lebih besar. Untuk memulihkan kesetimbangan, yang perlu kita ikuti adalah selisih kedua kenaikan itu. Setiap tambahan satu bar memperkecil jarak semula sebesar 0,163 J mol⁻¹. Dengan menganggap volume molar tetap sepanjang selang ini, kita peroleh tambahan tekanan sebesar

$$
\frac{22\ \text{J mol}^{-1}}{0{,}163\ \text{J mol}^{-1}\,\text{bar}^{-1}} \approx 135\ \text{bar} .
$$

Periksa hasil itu pada Gambar 10.4. Garisnya mulai dari 22 J mol⁻¹ dan memotong nol di sekitar 136 bar, karena tekanan awalnya 1 bar. Jadi di sekitar titik lebur normal, untuk penurunan suhu 1 K, tekanannya harus naik sekitar 135 bar, dan kemiringan garis batasnya sekitar −135 bar K⁻¹.

Arahnya bergantung pada fase mana yang volume molarnya lebih besar. Seandainya padatannya lebih rapat, menaikkan tekanan justru akan memperbesar selisih yang ditimbulkan oleh penurunan suhu. Untuk kembali ke garis, tekanan harus diturunkan, sehingga kemiringannya positif. Hitungan ini baru berlaku di dekat 0 °C dan untuk satu zat. Sekarang kita tuliskan kedua langkahnya, geser suhu lalu geser tekanan, dalam bentuk yang berlaku untuk dua fase zat apa pun.

Mulailah dari satu titik pada garis, tempat μ(α) = μ(β). Sekarang geser suhu sebesar $dT$. Potensial kimia kedua fase berubah, tetapi besarnya tidak sama karena entropi molarnya berbeda. Supaya keduanya kembali sama, tekanan harus digeser sebesar $dp$. Pada keadaan yang baru, perubahan potensial kimia kedua fase haruslah sama besar, $d\mu(\alpha) = d\mu(\beta)$.

Untuk satu mol zat murni, diferensial total dari subbab 9.4 menjadi $d\mu = -S_\text{m}\,dT + V_\text{m}\,dp$. Terapkan pada kedua fase,

$$
-S_\text{m}(\alpha)\,dT + V_\text{m}(\alpha)\,dp = -S_\text{m}(\beta)\,dT + V_\text{m}(\beta)\,dp .
$$

Kumpulkan suku tekanan di kiri dan suku suhu di kanan,

$$
\left[V_\text{m}(\beta) - V_\text{m}(\alpha)\right]dp = \left[S_\text{m}(\beta) - S_\text{m}(\alpha)\right]dT .
$$

Kedua kurung itu adalah perubahan volume dan perubahan entropi molar untuk transisi α → β. Karena sepanjang garis kedua fase selalu setimbang, kita juga boleh mengganti $\Delta_\text{trs}S$ dengan $\Delta_\text{trs}H/T$.

::: {.inti}
**Persamaan Clapeyron.** Kemiringan garis batas dua fase zat murni adalah

$$
\frac{dp}{dT} = \frac{\Delta_\text{trs}S}{\Delta_\text{trs}V} = \frac{\Delta_\text{trs}H}{T\,\Delta_\text{trs}V} . \qquad \text{(10.3)}
$$
:::

Kita tidak memakai pendekatan apa pun dalam penurunan ini. Pendekatan baru masuk ketika kita memilih nilai $\Delta H$ dan $\Delta V$, misalnya dengan menganggap keduanya tetap sepanjang garis.

Persamaan (10.3) dapat dibaca tanpa menghitung. Pada peleburan dan penguapan, entropi bertambah, sehingga pembilangnya positif. Tanda kemiringan ditentukan oleh perubahan volumenya. Kebanyakan zat memuai ketika meleleh. Garis padat–cairnya miring ke kanan, dan tekanan yang lebih tinggi menaikkan titik lelehnya. Es menyusut ketika meleleh, sehingga garisnya miring ke kiri.

Besar kemiringan juga dapat diduga. Volume molar hanya berubah beberapa persen pada peleburan. Pembagian dengan bilangan yang kecil memberi kemiringan yang besar, sehingga garis padat–cair hampir tegak. Pada penguapan, volume molar menjadi ribuan kali lipat dan garis cair–gas jauh lebih landai.

::: {.contoh}
**Contoh 10.6 · Es yang ditekan**

Kemiringan tadi kita peroleh dari entropi dan volume molar yang sudah tersedia. Sekarang hitung dari besaran yang diukur di laboratorium. Pada 0 °C, massa jenis air cair 0,99984 g cm⁻³ dan massa jenis es 0,9167 g cm⁻³. Entalpi peleburannya 6,01 kJ mol⁻¹. (a) Hitung kemiringan garis padat–cair air. (b) Taksir titik leleh es pada 100 bar.

**Perkiraan.** Es menyusut ketika meleleh, jadi kemiringannya negatif. Perubahan volumenya hanya sekitar 1,6 cm³ mol⁻¹, sehingga angkanya akan besar.

**Penyelesaian.** (a) Dengan massa molar 18,015 g mol⁻¹,

$$
\begin{aligned}
V_\text{m}(\text{air}) &= \frac{18{,}015\ \text{g mol}^{-1}}{0{,}999\,84\ \text{g cm}^{-3}} = 18{,}018\ \text{cm}^3\,\text{mol}^{-1},\\
V_\text{m}(\text{es}) &= \frac{18{,}015\ \text{g mol}^{-1}}{0{,}9167\ \text{g cm}^{-3}} = 19{,}652\ \text{cm}^3\,\text{mol}^{-1} .
\end{aligned}
$$

Jadi $\Delta_\text{fus}V = -1{,}634$ cm³ mol⁻¹ = −1,634 × 10⁻⁶ m³ mol⁻¹, dan

$$
\frac{dp}{dT} = \frac{6010\ \text{J mol}^{-1}}{(273{,}15\ \text{K})(-1{,}634\times10^{-6}\ \text{m}^3\,\text{mol}^{-1})} = -1{,}35\times10^{7}\ \text{Pa K}^{-1} = -135\ \text{bar K}^{-1} .
$$

(b) Tekanan naik 99 bar dari 1 bar. Titik leleh bergeser sebesar $99/(-135) = -0{,}74$ K, sehingga titik lelehnya sekitar −0,7 °C.

**Memahami hasil.** Joule per meter kubik sama dengan pascal, jadi satuannya sesuai. Tekanan menggeser kesetimbangan ke arah fase yang volumenya lebih kecil, dan untuk air fase itu adalah cairannya. Pengaruhnya kecil. Tekanan seratus kali tekanan udara belum menurunkan titik leleh sampai satu derajat.
:::

::: {.otak}
**Otak-atik · Sejauh mana garisnya lurus?**

Kemiringan −135 bar K⁻¹ kita hitung di 0 °C. Bagaimana bila garis lurus itu dipanjangkan sampai −10 °C? Duga dahulu apakah galatnya kecil atau besar, lalu bandingkan dengan tekanan leleh dari persamaan rujukan IAPWS yang disusun dari data air dan es.

| Suhu (°C) | Garis lurus (bar) | IAPWS (bar) | Selisih |
|---:|---:|---:|---:|
| −1 | 136 | 132 | 3 % |
| −2 | 269 | 257 | 5 % |
| −5 | 673 | 600 | 12 % |
| −10 | 1346 | 1100 | 22 % |

Pada satu derajat pertama garis lurus sudah memadai. Pada −10 °C taksirannya seperlima terlalu tinggi, karena volume dan entropi peleburan berubah sepanjang garis. Persamaan (10.3) tetap berlaku di setiap titik. Yang gagal adalah anggapan bahwa kemiringannya tidak berubah.
:::

Mengapa air berbeda dari kebanyakan zat? Dalam es, setiap molekul air berikatan hidrogen dengan empat tetangga yang tersusun tetrahedral. Susunan ini menyisakan rongga di dalam kristal. Ketika es meleleh, sebagian jaringan itu runtuh dan sebagian rongganya terisi, sehingga volumenya mengecil. Silikon, galium, dan bismut juga menyusut ketika meleleh.

::: {.ilmuwan}
**Jejak ilmuwan · James dan William Thomson, 1849–1850**

Pada masa ketika sifat kalor sendiri masih diperdebatkan, James Thomson memakai penalaran Carnot tentang mesin kalor untuk sebuah pertanyaan yang tampak jauh dari mesin. Bila air membeku, ia memuai dan dapat mendorong beban. Supaya dorongan itu tidak dapat dipakai untuk memperoleh kerja secara cuma-cuma, titik beku air di bawah tekanan harus lebih rendah. Ia bahkan menaksir besarnya, yaitu 0,0075 °C untuk setiap tambahan satu atmosfer.

Perubahan sekecil itu sulit diukur. Saudaranya, William Thomson, menceritakan percobaannya dalam surat kepada Michael Faraday pada 10 Januari 1850. Beberapa percobaan gagal sebelum ia mempunyai termometer berisi eter yang sangat peka. Termometer itu ia segel di dalam tabung kaca, supaya tekanan tidak ikut menekan wadah eternya dan menghasilkan bacaan palsu. Pada tambahan sekitar 19 atmosfer, suhu campuran es dan air turun 0,25 derajat Fahrenheit. Ramalan saudaranya 0,256 derajat. William menulis bahwa ia sangat terkejut, dan karena alatnya kasar, ia menganggap kesesuaian sedekat itu sebagian terjadi karena kebetulan.

Kita dapat mengulangi hitungannya dengan persamaan Clapeyron. Kemiringan −135 bar K⁻¹ memberi $1{,}013/135 = 0{,}0075$ K per atmosfer, sama dengan taksiran James.

*Pelajaran untuk kita:* ramalan yang baik menyebutkan arah dan besarnya, sehingga dapat diuji. Hasil yang cocok pun masih perlu ditimbang terhadap ketelitian alat, seperti yang dilakukan William.
:::

::: {.contoh}
**Contoh 10.7 · Apakah sepatu luncur melelehkan es dengan tekanannya?**

Sebuah penjelasan yang sering dijumpai mengatakan bahwa bilah sepatu luncur menekan es sampai meleleh, lalu peluncur bergerak di atas lapisan air yang terbentuk. Ujilah penjelasan itu untuk peluncur bermassa 70 kg yang berdiri pada satu bilah dengan luas sentuh 2,0 cm².

**Perkiraan.** Luas sentuhnya kecil, jadi tekanannya mungkin mencapai puluhan bar. Contoh 10.6 menunjukkan bahwa seratus bar pun belum cukup untuk satu derajat.

**Penyelesaian.** Tekanan tambahan oleh bilah adalah

$$
\Delta p = \frac{mg}{A} = \frac{(70\ \text{kg})(9{,}81\ \text{m s}^{-2})}{2{,}0\times10^{-4}\ \text{m}^2} = 3{,}4\times10^{6}\ \text{Pa} = 34\ \text{bar} .
$$

Titik leleh turun sebesar $34/135 = 0{,}25$ K.

**Memahami hasil.** Titik leleh hanya turun seperempat derajat, padahal orang dapat meluncur pada es yang bersuhu puluhan derajat di bawah nol. Tekanan saja tidak dapat menjelaskannya. Penelitian selanjutnya menunjukkan dua hal yang lebih berperan. Permukaan es memiliki lapisan tipis yang mirip cairan bahkan di bawah 0 °C, dan gesekan bilah menghasilkan kalor yang mempertebal lapisan itu. Hitungan sederhana kita tidak menemukan penjelasan yang benar, tetapi cukup untuk menggugurkan penjelasan yang besarnya tidak masuk akal.
:::

::: {.contoh}
**Contoh 10.8 · Benzena yang ditekan**

Benzena meleleh pada 278,7 K dengan $\Delta_\text{fus}H = 9{,}87$ kJ mol⁻¹ dan $\Delta_\text{fus}V = +10{,}3$ cm³ mol⁻¹. Berapa kenaikan titik lelehnya untuk setiap bar?

**Perkiraan.** Benzena memuai ketika meleleh, sehingga titik lelehnya naik. Perubahan volumenya sekitar enam kali perubahan volume es, jadi pergeserannya per bar juga akan lebih besar daripada untuk es.

**Penyelesaian.** Karena yang ditanyakan adalah perubahan suhu per tekanan, kita membalik persamaan (10.3),

$$
\frac{dT}{dp} = \frac{T\,\Delta_\text{fus}V}{\Delta_\text{fus}H} = \frac{(278{,}7\ \text{K})(10{,}3\times10^{-6}\ \text{m}^3\,\text{mol}^{-1})}{9870\ \text{J mol}^{-1}} = 2{,}91\times10^{-7}\ \text{K Pa}^{-1} = 0{,}029\ \text{K bar}^{-1} .
$$

**Memahami hasil.** Untuk es besarnya sekitar 0,0074 K bar⁻¹ dengan tanda negatif, jadi perkiraan tadi benar. Bila kemiringan ini dianggap tetap, 100 bar menaikkan titik leleh benzena sekitar 2,9 K. Untuk ribuan bar, pelajaran dari Otak-atik di atas berlaku juga di sini.
:::

### Dari grafit ke intan

Pada kedua contoh terakhir, kita berangkat dari titik yang sudah setimbang. Bagaimana bila titik awalnya belum kita ketahui? Pada 25 °C dan 1 bar, grafit lebih stabil daripada intan. Intan lebih rapat, sehingga tekanan yang cukup tinggi seharusnya membalik keadaan itu. Untuk mencari tekanannya, kita ikuti selisih potensial kimia kedua padatan ketika tekanan dinaikkan pada suhu tetap.

::: {.contoh}
**Contoh 10.9 · Tekanan yang membuat intan stabil**

Pada 25 °C dan 1 bar, energi Gibbs molar intan 2,90 kJ mol⁻¹ lebih tinggi daripada grafit. Massa jenis grafit 2,26 g cm⁻³ dan intan 3,513 g cm⁻³. Taksir tekanan ketika keduanya setimbang pada 25 °C.

**Perkiraan.** Volume molar kedua padatan hanya beberapa sentimeter kubik, sehingga selisihnya sekitar 2 cm³ mol⁻¹. Setiap bar hanya mengubah selisih μ sebesar 0,2 J mol⁻¹. Untuk menghapus 2900 J mol⁻¹ diperlukan lebih dari sepuluh ribu bar.

**Rencana.** Kemiringan μ terhadap tekanan adalah $V_\text{m}$. Bila kedua volume molar dianggap tetap, selisih μ berubah secara lurus.

**Penyelesaian.** Volume molarnya $12{,}011/2{,}26 = 5{,}31$ cm³ mol⁻¹ untuk grafit dan $12{,}011/3{,}513 = 3{,}42$ cm³ mol⁻¹ untuk intan, sehingga $\Delta V = -1{,}90\times10^{-6}$ m³ mol⁻¹ untuk grafit → intan. Kesetimbangan tercapai ketika

$$
\Delta G(p) = 2900\ \text{J mol}^{-1} + \Delta V\,(p - p^\circ) = 0 ,
$$

yaitu

$$
p - p^\circ = \frac{2900\ \text{J mol}^{-1}}{1{,}90\times10^{-6}\ \text{m}^3\,\text{mol}^{-1}} = 1{,}53\times10^{9}\ \text{Pa} \approx 15\ \text{kbar} .
$$

**Memahami hasil.** Di atas sekitar 15 kbar, intan menjadi fase stabil pada suhu kamar. Hasil ini adalah taksiran. Kedua padatan sedikit termampatkan, dan nilai selisih energi Gibbsnya sendiri belum sepenuhnya disepakati. Sebuah pengukuran melaporkan (3,17 ± 0,15) kJ mol⁻¹. Dengan nilai itu tekanannya menjadi sekitar 17 kbar.

Menekan grafit sampai 15 kbar pada suhu kamar juga tidak menghasilkan intan. Ikatan antaratomnya harus disusun ulang, dan pada suhu itu lajunya terlalu kecil. Pembuatan intan memerlukan suhu tinggi, biasanya dengan logam cair yang membantu atom karbon berpindah. Suhu yang tinggi menaikkan juga tekanan kesetimbangannya, seperti yang akan kamu hitung pada soal.
:::

::: {.contoh}
**Contoh 10.10 · Kemiringan garis didih air**

Pada 100 °C dan 1 atm, $\Delta_\text{vap}H = 40{,}66$ kJ mol⁻¹ dan volume molar air cair 18,8 cm³ mol⁻¹. Anggap uap air sebagai gas ideal. Hitung $dp/dT$ untuk garis cair–gas.

**Perkiraan.** Volume molar uap sekitar 30 L mol⁻¹, lebih dari seribu kali volume cairannya. Kemiringannya harus jauh lebih kecil daripada 135 bar K⁻¹.

**Penyelesaian.** Volume molar uapnya

$$
V_\text{m}(\text{g}) = \frac{RT}{p} = \frac{(8{,}314)(373{,}15)}{101\,325}\ \text{m}^3\,\text{mol}^{-1} = 0{,}030\,62\ \text{m}^3\,\text{mol}^{-1} .
$$

Volume cairan 0,0000188 m³ mol⁻¹, sehingga $\Delta_\text{vap}V = 0{,}030\,60$ m³ mol⁻¹ dan

$$
\frac{dp}{dT} = \frac{40\,660\ \text{J mol}^{-1}}{(373{,}15\ \text{K})(0{,}030\,60\ \text{m}^3\,\text{mol}^{-1})} = 3{,}56\times10^{3}\ \text{Pa K}^{-1} = 3{,}56\ \text{kPa K}^{-1} .
$$

**Memahami hasil.** Perubahan 3,56 kPa sudah menggeser titik didih satu derajat. Untuk titik leleh es diperlukan hampir empat ribu kali lipatnya. Itulah sebabnya titik didih peka terhadap ketinggian tempat, sedangkan titik leleh dalam kehidupan sehari-hari tampak tetap.

Dua anggapan perlu kita uji. Volume cairan hanya 0,06 % dari volume uap, sehingga mengabaikannya hampir tidak mengubah hasil. Volume molar uap yang sebenarnya pada keadaan ini 0,03012 m³ mol⁻¹, sekitar 1,6 % lebih kecil daripada gas ideal. Dengan nilai itu kemiringannya menjadi 3,62 kPa K⁻¹. Jadi galat terbesar berasal dari anggapan gas ideal.
:::

### Garis leleh sebagai alat untuk mengukur perubahan volume

Bayangkan kita menerima dua hasil eksperimen tentang zat yang sama. Kalorimeter memberi entalpi peleburan 9,00 kJ per mol pada 300 K. Di alat lain, ketika tekanan dinaikkan 40,0 bar, suhu lelehnya naik 0,200 K. Kedua pengukuran itu tampaknya tidak bercerita tentang ukuran sampel. Namun kita dapat memakainya untuk memperkirakan perubahan volume ketika satu mol zat tersebut meleleh.

Di sepanjang garis leleh, kenaikan tekanan menguntungkan fase yang volumenya lebih kecil. Dalam percobaan ini kita perlu **menaikkan** suhu untuk mengembalikan cairan dan padatan ke kesetimbangan. Pemanasan menguntungkan cairan, jadi tambahan tekanan tadi menguntungkan padatan. Kita mengharapkan volume bertambah saat zat meleleh.

Untuk menghitungnya, susun kembali persamaan Clapeyron agar besaran yang terbaca langsung di laboratorium muncul sebagai rasio perubahan suhu terhadap perubahan tekanan. Selama garis leleh hampir lurus dalam selang kecil ini,

$$
\Delta_\text{fus}V \simeq
\frac{\Delta_\text{fus}H}{T}\frac{\Delta T}{\Delta p}
=\frac{9000\ \mathrm{J\,mol^{-1}}}{300\ \mathrm K}
\frac{0{,}200\ \mathrm K}{4{,}00\times10^6\ \mathrm{Pa}}
=1{,}50\times10^{-6}\ \mathrm{m^3\,mol^{-1}}.
$$

Satuan volume muncul karena satu joule sama dengan satu pascal meter kubik. Dengan demikian, peleburan satu mol memperbesar volume sekitar 1,50 cm³. Nilainya positif seperti yang kita duga. Data ilustrasi ini juga memperlihatkan mengapa hasil pengukuran garis leleh perlu dilaporkan bersama rentang tekanannya. Jika dilanjutkan terlalu jauh, kemiringan garis serta entalpi dan volume peleburannya dapat berubah.

::: {.kuis}
**Kuis cepat 10.3** Garis padat–cair suatu zat miring ke kanan. Fase mana yang massa jenisnya lebih besar? Cairannya berada sedikit di atas titik leleh, lalu ditekan pada suhu tetap. Apa yang terjadi?
:::

## 10.4 Pendekatan Clausius–Clapeyron

Contoh 10.10 memberi kemiringan garis didih di satu titik. Untuk mengetahui titik didih di puncak gunung, kita perlu mengikuti garis itu dari 1 atm sampai tekanan udara di sana, dan sepanjang jalan kemiringannya berubah. Kita memerlukan persamaan garisnya.

Hasil contoh tadi menunjukkan jalan yang mudah. Volume cairan begitu kecil dibandingkan dengan volume uap sehingga $\Delta_\text{vap}V \approx V_\text{m}(\text{g})$. Bila uapnya kita anggap ideal, $V_\text{m}(\text{g}) = RT/p$. Masukkan ke persamaan (10.3),

$$
\frac{dp}{dT} = \frac{\Delta_\text{vap}H}{T(RT/p)} = \frac{p\,\Delta_\text{vap}H}{RT^2} .
$$

Tekanan sekarang muncul di ruas kanan. Kemiringannya membesar bersama tekanan itu sendiri, jadi yang lebih sederhana adalah perubahan **relatifnya**, $dp/p$. Bagi kedua ruas dengan *p*. Turunan ln *p* terhadap *p* adalah 1/*p*, sehingga perubahan kecil $dp/p$ sama dengan perubahan ln *p*. Kita tulis $dp/p = d\ln p$.

::: {.inti}
**Persamaan Clausius–Clapeyron.** Bila volume fase terkondensasi diabaikan dan uap dianggap ideal,

$$
\frac{d\ln p}{dT} = \frac{\Delta_\text{vap}H}{RT^2} . \qquad \text{(10.4)}
$$

Untuk garis padat–gas, $\Delta_\text{vap}H$ diganti dengan $\Delta_\text{sub}H$.
:::

Ruas kiri menyatakan perubahan relatif tekanan uap per kelvin. Cairan dengan entalpi penguapan besar mempunyai tekanan uap yang lebih peka terhadap suhu. Alasannya dapat dibayangkan pada skala molekul. Makin besar energi yang diperlukan untuk lepas dari cairan, makin sedikit molekul yang memilikinya, dan jumlah yang sedikit itu bertambah dengan perbandingan yang besar ketika suhu naik.

::: {.mat}
**Mengintegralkan persamaan (10.4).** Pisahkan kedua variabel menjadi $d\ln p = (\Delta_\text{vap}H/R)\,dT/T^2$. Bila $\Delta_\text{vap}H$ dianggap tetap, ia dapat dikeluarkan dari integral. Karena $\int dT/T^2 = -1/T$, integral dari $(T_1, p_1)$ ke $(T_2, p_2)$ memberi

$$
\ln p_2 - \ln p_1 = \frac{\Delta_\text{vap}H}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right) .
$$
:::

Hasilnya biasa ditulis dalam dua bentuk,

$$
\ln\frac{p_2}{p_1} = -\frac{\Delta_\text{vap}H}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right) , \qquad \text{(10.5)}
$$

$$
\ln\frac{p}{p^\circ} = -\frac{\Delta_\text{vap}H}{R}\cdot\frac{1}{T} + C . \qquad \text{(10.6)}
$$

Bentuk pertama menghubungkan dua keadaan pada garis yang sama. Bila satu titik sudah diketahui, titik lain dapat dihitung. Itulah yang kita perlukan untuk pertanyaan tentang gunung tadi.

### Titik didih mengikuti tekanan luar

Cairan mendidih ketika tekanan uapnya mencapai tekanan di sekitarnya, sehingga gelembung uap dapat bertahan di dalam cairan. Di gunung, tekanan udara lebih rendah. Tekanan uap yang diperlukan juga lebih rendah, dan nilai itu sudah tercapai pada suhu yang lebih rendah.

::: {.contoh}
**Contoh 10.11 · Memasak di puncak Semeru dan di dalam panci presto**

Hitung titik didih air (a) di puncak Semeru bila tekanan udaranya 0,65 bar, dan (b) di dalam panci presto dengan tekanan absolut 2,0 bar. Pakai titik didih 373,15 K pada 1,013 bar dan $\Delta_\text{vap}H = 40{,}66$ kJ mol⁻¹.

**Perkiraan.** Kemiringan garis didih 3,6 kPa K⁻¹. Tekanan di Semeru lebih rendah 36 kPa, jadi titik didihnya turun sekitar 10 K atau lebih. Tekanan panci presto lebih tinggi 99 kPa. Di sana garisnya makin curam, sehingga kenaikannya kurang dari 28 K.

**Rencana.** Kita mencari suhu, jadi persamaan (10.5) diatur menjadi

$$
\frac{1}{T_2} = \frac{1}{T_1} - \frac{R}{\Delta_\text{vap}H}\ln\frac{p_2}{p_1} .
$$

**Penyelesaian.** (a) Suku pertama $1/373{,}15 = 2{,}6799\times10^{-3}$ K⁻¹. Karena tekanan turun, logaritmanya negatif dan 1/*T* bertambah,

$$
\frac{1}{T_2} = 2{,}6799\times10^{-3}\ \text{K}^{-1} + 0{,}0908\times10^{-3}\ \text{K}^{-1} = 2{,}7707\times10^{-3}\ \text{K}^{-1} .
$$

Jadi $T_2 = 360{,}9$ K atau 87,8 °C.

(b) Dengan cara yang sama, $1/T_2 = 2{,}5409\times10^{-3}$ K⁻¹, sehingga $T_2 = 393{,}6$ K atau 120,4 °C.

**Memahami hasil.** Kedua hasil sesuai dengan perkiraan. Air mendidih di dalam panci presto 32 °C lebih panas daripada air mendidih di puncak Semeru. Perubahan yang mematangkan makanan berlangsung lebih cepat pada suhu yang lebih tinggi, jadi waktu memasaknya berbeda jauh. Membesarkan api di puncak gunung hanya mempercepat habisnya air. Suhunya tetap 88 °C selama air masih mendidih.
:::

::: {.otak}
**Otak-atik · Data mana yang harus lebih teliti?**

Tekanan udara di puncak gunung berubah mengikuti cuaca, dan nilai $\Delta_\text{vap}H$ yang kita pakai pun tidak persis tetap. Mana yang lebih mengganggu hasil Contoh 10.11(a)? Duga dahulu, lalu bandingkan.

Bila tekanannya 0,66 bar, titik didihnya naik 0,4 °C menjadi 88,2 °C. Bila tekanannya tetap 0,65 bar tetapi $\Delta_\text{vap}H$ kita naikkan 5 %, hasilnya 88,3 °C, naik 0,6 °C. Perubahan 5 % pada entalpi hanya menggeser hasil setengah derajat karena suhu acuannya dekat. Seandainya kita berangkat dari 100 °C menuju 25 °C, galat entalpi akan terbawa sepanjang selang yang jauh lebih lebar.
:::

### Memperoleh entalpi penguapan dari tekanan uap

Sejauh ini $\Delta_\text{vap}H$ kita ambil dari tabel. Bentuk (10.6) memberi cara memperoleh entalpi penguapan tanpa kalorimeter. Ukur tekanan uap pada beberapa suhu, gambarkan logaritmanya terhadap 1/*T*, dan bacalah kemiringannya. Satuan tekanan yang dipakai di dalam logaritma hanya mengubah tetapan *C*, sehingga kemiringannya tidak berubah.

![Gambar 10.5 Logaritma tekanan uap air terhadap 1000/*T*. Titik berasal dari data uap jenuh, dan garisnya adalah garis lurus terbaik. Suhu naik dari kanan ke kiri.](fig/clausius.png){width=68%}

::: {.contoh}
**Contoh 10.12 · Entalpi penguapan air dari tekanan uapnya**

Tekanan uap air pada 20, 40, 60, 80, dan 100 °C berturut-turut 2,339; 7,385; 19,95; 47,41; dan 101,4 kPa. Tentukan $\Delta_\text{vap}H$.

**Perkiraan.** Dari Contoh 10.10 kita tahu nilainya sekitar 41 kJ mol⁻¹ pada 100 °C. Nilai rata-rata untuk suhu yang lebih rendah seharusnya tidak jauh dari itu. Kemiringan yang diharapkan sekitar −41 000/8,314, yaitu kira-kira −5000 K.

**Penyelesaian.** Ubah data menjadi 1000/*T* dan ln(*p*/kPa).

| Suhu (°C) | 20 | 40 | 60 | 80 | 100 |
|---|---|---|---|---|---|
| 1000/*T* (K⁻¹) | 3,411 | 3,193 | 3,002 | 2,832 | 2,680 |
| ln(*p*/kPa) | 0,850 | 1,999 | 2,993 | 3,859 | 4,619 |

Garis lurus terbaik pada Gambar 10.5 mempunyai kemiringan −5155 K. Jadi

$$
\Delta_\text{vap}H = -R\times\text{kemiringan} = (8{,}314\ \text{J K}^{-1}\,\text{mol}^{-1})(5155\ \text{K}) = 42{,}9\ \text{kJ mol}^{-1} .
$$

**Memahami hasil.** Nilai rujukannya 44,0 kJ mol⁻¹ pada 25 °C dan 40,6 kJ mol⁻¹ pada 100 °C. Hasil kita terletak di antaranya karena garis lurus merata-ratakan seluruh rentang. Bila hanya dua titik pertama yang dipakai, hasilnya 43,9 kJ mol⁻¹, sedangkan dua titik terakhir memberi 41,6 kJ mol⁻¹. Jadi data itu sebenarnya sedikit melengkung. Garis terbaiknya menyimpang paling banyak 1,7 % dari data, terlalu kecil untuk terlihat pada gambar.
:::

### Bila entalpi penguapannya ikut berubah

Kelengkungan kecil pada Gambar 10.5 mempunyai sebab yang sudah kita kenal. Kapasitas kalor molar uap air lebih kecil daripada kapasitas kalor airnya, dengan selisih sekitar $-41{,}7$ J K⁻¹ mol⁻¹. Menurut hubungan Kirchhoff (subbab 6.7), entalpi penguapan turun sebesar itu untuk setiap kenaikan satu kelvin. Bila $\Delta_\text{vap}H = a + bT$ kita masukkan ke persamaan (10.4) sebelum mengintegralkan, muncul satu suku baru yang memuat ln *T*. Penurunannya menjadi latihan di akhir bab. Hasilnya untuk air, dengan titik didih normal sebagai acuan, dapat dibandingkan langsung.

| Suhu (°C) | Data (kPa) | ΔH tetap (kPa) | Galat | ΔH berubah (kPa) | Galat |
|---:|---:|---:|---:|---:|---:|
| 20 | 2,339 | 2,837 | 21 % | 2,421 | 3,5 % |
| 40 | 7,385 | 8,233 | 11 % | 7,586 | 2,7 % |
| 60 | 19,95 | 21,02 | 5,4 % | 20,33 | 1,9 % |
| 80 | 47,41 | 48,28 | 1,8 % | 47,91 | 1,0 % |

Galat pendekatan pertama tumbuh ketika kita menjauhi suhu acuan, karena entalpi yang dipakai makin tidak sesuai. Koreksi kapasitas kalor menghapus sebagian besar galat itu. Sebagian sisanya berasal dari uap yang tidak sepenuhnya ideal di dekat 100 °C, tempat kita menetapkan acuannya.

Tabel ini juga memberi pedoman kerja. Untuk selang beberapa derajat, bentuk (10.5) sudah memadai. Untuk selang puluhan derajat, pilih $\Delta_\text{vap}H$ pada suhu di tengah selang, atau gunakan dua data tekanan uap yang mengapit suhu yang dicari. Untuk hitungan teknik, orang biasanya memakai persamaan empiris seperti persamaan Antoine, $\log_{10} p = A - B/(T + C)$. Tetapan *A*, *B*, dan *C* diperoleh dengan mencocokkan data, sehingga persamaan itu hanya boleh dipakai pada rentang suhu dan satuan yang tertulis bersama tetapannya.

### Bagaimana tekanan uap diukur?

Angka-angka dalam tabel tadi berasal dari percobaan, dan caranya bergantung pada besar tekanannya. Untuk cairan yang mudah menguap, sampel ditaruh dalam ruang tertutup yang suhunya dijaga. Udara di dalam ruang dan udara yang terlarut dalam cairan harus dibuang dahulu. Bila masih tersisa, manometer membaca jumlah tekanan uap dan tekanan udara, dan entalpi yang kita hitung dari kemiringannya akan terlalu kecil. Kecurigaan itu dapat diuji dengan mengubah volume ruang uap. Selama cairan masih ada, tekanan uap murni tidak berubah, sedangkan sumbangan udara akan turun ketika ruangnya diperbesar.

Cara kedua menetapkan tekanannya, lalu mengukur suhu ketika cairan mendidih tenang di bawah tekanan itu. Untuk padatan yang tekanan uapnya sangat kecil, kedua cara tersebut tidak lagi peka. Uapnya dibiarkan keluar melalui lubang sangat kecil ke ruang hampa, dan massa yang hilang setiap detik diukur. Teori efusi dari subbab 3.8 mengubah laju kehilangan massa itu menjadi tekanan.

### Kelembapan udara dan titik embun

Pada pagi hari, permukaan daun dan kaca mobil sering basah walaupun tidak ada hujan. Air itu berasal dari uap yang sudah ada di udara. Selama tekanan parsial uap air lebih rendah daripada tekanan uap jenuh pada suhu setempat, udara dapat menampungnya. Ketika udara mendingin, tekanan parsial uapnya hampir tidak berubah, tetapi tekanan uap jenuhnya turun. Suhu saat keduanya menjadi sama disebut **titik embun**. Perbandingan antara tekanan parsial uap dan tekanan uap jenuh pada suhu itu disebut **kelembapan relatif**.

::: {.contoh}
**Contoh 10.13 · Ruang berpendingin udara**

Udara luar bersuhu 30 °C dengan kelembapan relatif 75 %. Tekanan uap jenuh air pada 30 °C adalah 4,247 kPa dan pada 24 °C adalah 2,986 kPa. Pakai $\Delta_\text{vap}H = 43{,}8$ kJ mol⁻¹. (a) Berapa titik embunnya? (b) Mengapa air menetes dari alat pendingin ketika udara itu didinginkan sampai 24 °C?

**Perkiraan.** Tekanan parsial uapnya tiga perempat dari 4,247 kPa, sekitar 3,2 kPa. Tekanan uap jenuh pada 25 °C 3,17 kPa, jadi titik embunnya semestinya dekat 25 °C.

**Penyelesaian.** (a) Tekanan parsial uap air (0,75)(4,247 kPa) = 3,185 kPa. Cari suhu yang tekanan uap jenuhnya sebesar itu, dengan 30 °C sebagai acuan,

$$
\frac{1}{T} = \frac{1}{303{,}15\ \text{K}} - \frac{8{,}314}{43\,800}\ln\frac{3{,}185}{4{,}247}\ \text{K}^{-1} ,
$$

yang memberi $T = 298{,}2$ K atau 25,1 °C.

(b) Pada 24 °C, tekanan uap jenuhnya 2,986 kPa, lebih rendah daripada 3,185 kPa. Bila seluruh uap tetap berada di udara, potensial kimianya lebih tinggi daripada air cair. Uap mengembun sampai tekanan parsialnya turun menjadi 2,986 kPa, yaitu sekitar 6 % dari uap semula.

**Memahami hasil.** Selisih 6 °C saja sudah melewati titik embun, sesuai dengan pengalaman di daerah tropis yang udaranya lembap. Permukaan logam di dalam alat pendingin jauh lebih dingin daripada 24 °C, sehingga air yang mengembun sebenarnya lebih banyak. Perhatikan pula bahwa udara ruangan yang keluar dari alat itu hampir jenuh. Bila udara tersebut kemudian menghangat tanpa tambahan uap, kelembapan relatifnya turun dan terasa lebih kering.
:::

### Bila yang tersedia hanya titik didih

Untuk banyak pelarut, buku data hanya mencantumkan titik didih normal, sedangkan kita ingin tahu seberapa mudah pelarut itu menguap di suhu kamar. Kita memerlukan perkiraan entalpi penguapannya. Untuk cairan yang molekulnya tidak berikatan kuat satu sama lain, aturan Trouton (subbab 8.5) memberi taksiran $\Delta_\text{vap}H \approx (85\ \text{J K}^{-1}\,\text{mol}^{-1})\,T_\text{b}$. Dengan aturan itu, satu data saja, yaitu titik didih, sudah cukup untuk menaksir tekanan uap.

::: {.contoh}
**Contoh 10.14 · Tekanan uap benzena dari titik didihnya**

Benzena mendidih normal pada 353,2 K. Taksir tekanan uapnya pada 25 °C.

**Perkiraan.** Suhu kamar 55 K di bawah titik didihnya, jadi tekanan uapnya jauh di bawah 1 bar. Benzena lebih mudah menguap daripada air, sehingga nilainya di atas 0,03 bar.

**Penyelesaian.** Aturan Trouton memberi $\Delta_\text{vap}H \approx (85)(353{,}2)$ J mol⁻¹ = 30,0 kJ mol⁻¹. Dari persamaan (10.5),

$$
\ln\frac{p}{1{,}013\ \text{bar}} = -\frac{30\,022\ \text{J mol}^{-1}}{8{,}314\ \text{J K}^{-1}\,\text{mol}^{-1}}\left(\frac{1}{298{,}15\ \text{K}} - \frac{1}{353{,}2\ \text{K}}\right) = -1{,}888 ,
$$

sehingga $p = (1{,}013\ \text{bar})(0{,}1514) = 0{,}153$ bar.

**Memahami hasil.** Hasil ini sesuai dengan rentang perkiraan. Untuk menilainya, pakai entalpi penguapan terukur. Nilainya 30,7 kJ mol⁻¹ pada titik didih, tetapi 33,9 kJ mol⁻¹ pada 25 °C. Bila 33,9 kJ mol⁻¹ yang dipakai untuk seluruh selang, hasilnya 0,120 bar. Nilai sebenarnya terletak di antara kedua hitungan itu, jadi taksiran Trouton terlalu tinggi, paling banyak sekitar 28 %. Ketelitian ini cukup untuk memutuskan apakah suatu pelarut akan mudah menguap di atas meja kerja.
:::

Gambar 10.6 memperlihatkan bentuk eksponensial persamaan Clausius–Clapeyron untuk empat cairan. Setiap kurva makin curam ketika suhu naik. Titik didih normal terletak di perpotongan kurva dengan garis 1 atm. Eter mempunyai tekanan uap paling tinggi pada setiap suhu yang ditampilkan dan titik didih paling rendah. Air, yang molekulnya saling berikatan hidrogen, berada paling kanan.

![Gambar 10.6 Tekanan uap empat cairan, dihitung dari titik didih normal dan entalpi penguapannya. Titik menandai titik didih normal.](fig/tekanan-uap.png){width=76%}

### Garis padat–gas

Es dan kapur barus dapat menguap tanpa meleleh lebih dahulu. Perubahan padat menjadi gas disebut **penyubliman**. Persamaan (10.4) berlaku juga di sini karena volume padatan sama-sama dapat diabaikan terhadap volume gas. Entalpi adalah fungsi keadaan, jadi penyubliman pada suatu suhu dan tekanan memerlukan entalpi yang sama dengan peleburan yang diikuti penguapan pada suhu dan tekanan itu,

$$
\Delta_\text{sub}H = \Delta_\text{fus}H + \Delta_\text{vap}H . \qquad \text{(10.7)}
$$

Karena $\Delta_\text{fus}H$ positif, $\Delta_\text{sub}H$ lebih besar daripada $\Delta_\text{vap}H$. Di titik pertemuan ketiga garis, garis padat–gas karena itu lebih curam daripada garis cair–gas. Bila suhu diturunkan dari titik itu, tekanan uap padatan turun lebih cepat daripada tekanan uap cairan dingin-lewatnya.

::: {.contoh}
**Contoh 10.15 · Es dan air dingin-lewat pada −20 °C**

Pada 273,16 K, es dan air cair mempunyai tekanan uap yang sama, yaitu 611,7 Pa. Dengan $\Delta_\text{vap}H = 45{,}05$ dan $\Delta_\text{fus}H = 6{,}01$ kJ mol⁻¹, hitung tekanan uap (a) es dan (b) air dingin-lewat pada −20 °C.

**Perkiraan.** Potensial kimia air dingin-lewat lebih tinggi daripada es. Tekanan uapnya juga harus lebih tinggi, tetapi selisihnya tidak besar karena $\Delta_\text{fus}H$ kecil dibandingkan dengan $\Delta_\text{vap}H$.

**Penyelesaian.** Entalpi penyubliman es 6,01 + 45,05 = 51,06 kJ mol⁻¹. Selisih kebalikan suhunya $1/253{,}15 - 1/273{,}16 = 2{,}894\times10^{-4}$ K⁻¹.

$$
\begin{aligned}
\text{(a)}\quad p(\text{es}) &= (611{,}7\ \text{Pa})\exp\left[-\frac{51\,060}{8{,}314}(2{,}894\times10^{-4})\right] = 103\ \text{Pa},\\
\text{(b)}\quad p(\text{air}) &= (611{,}7\ \text{Pa})\exp\left[-\frac{45\,050}{8{,}314}(2{,}894\times10^{-4})\right] = 128\ \text{Pa} .
\end{aligned}
$$

**Memahami hasil.** Persamaan rujukan IAPWS untuk es memberi 103 Pa juga, jadi pendekatan kita bekerja baik pada selang 20 K ini. Perbandingan kedua tekanan 1,23. Angka yang sama dapat diperoleh dari potensial kimianya. Selisih μ antara air dan es pada −20 °C sekitar 440 J mol⁻¹, dan $\exp(440/RT) = 1{,}23$. Dua jalan yang berbeda memberi hasil yang sama, karena keduanya menyatakan kesetimbangan yang sama.
:::

::: {.terapan}
**Awan yang berisi es dan air.** Di bagian atas awan, banyak tetes air tetap cair walaupun suhunya di bawah 0 °C. Bila beberapa kristal es terbentuk di antaranya, uap air di awan menghadapi dua permukaan yang berbeda. Udara yang jenuh terhadap tetes air sudah lewat jenuh terhadap es, pada −20 °C sekitar 23 %. Uap mengendap pada es, tekanan uap di sekitarnya turun, lalu tetes air menguap untuk menggantinya. Kristal es tumbuh dengan mengambil air dari tetes di sekelilingnya sampai cukup berat untuk jatuh, dan dapat mencair menjadi hujan sebelum sampai di tanah. Mekanisme ini disebut **proses Bergeron**. Awan yang seluruhnya lebih hangat daripada 0 °C menghasilkan hujan dengan cara lain, yaitu melalui tetes-tetes yang bertumbukan dan bergabung.
:::

::: {.contoh}
**Contoh 10.16 · Entalpi penyubliman es kering**

Tekanan uap CO₂ padat 1,013 bar pada 194,65 K dan 5,18 bar pada 216,59 K. Hitung $\Delta_\text{sub}H$ rata-ratanya di antara kedua suhu itu.

**Perkiraan.** Molekul CO₂ tidak mempunyai momen dipol dan tidak saling berikatan hidrogen, sehingga nilainya semestinya jauh di bawah 51 kJ mol⁻¹ untuk es.

**Penyelesaian.** Dari persamaan (10.5) dengan $\Delta_\text{sub}H$,

$$
\Delta_\text{sub}H = \frac{R\ln(p_2/p_1)}{1/T_1 - 1/T_2} = \frac{(8{,}314\ \text{J K}^{-1}\,\text{mol}^{-1})\ln(5{,}18/1{,}013)}{(1/194{,}65 - 1/216{,}59)\ \text{K}^{-1}} = 26{,}1\ \text{kJ mol}^{-1} .
$$

**Memahami hasil.** Tabel NIST memuat hasil beberapa penelitian antara 188 dan 207 K, dan nilainya berkisar dari 25,2 sampai 26,1 kJ mol⁻¹. Dua titik saja sudah memberi hasil dalam rentang itu. Nilainya sekitar setengah nilai es, sesuai dengan perkiraan kita tentang gaya antarmolekulnya.
:::

::: {.terapan}
**Pengeringan beku.** Kopi instan, vaksin, dan sampel biologis dapat dikeringkan dengan menyublimkan esnya. Bahan dibekukan dahulu, misalnya pada −40 °C, lalu ditempatkan dalam ruang bertekanan rendah. Tekanan parsial uap air di ruang itu harus dijaga di bawah tekanan uap es, yang pada −40 °C hanya sekitar 13 Pa. Es menyublim tanpa melewati fase cair, sehingga susunan bahan tidak runtuh dan zat yang peka terhadap panas lebih terjaga. Kalor penyubliman harus terus dipasok, tetapi tidak boleh berlebihan sampai esnya meleleh. Karena itulah prosesnya lambat.
:::

::: {.awas}
**Periksa kedua anggapannya.** Persamaan (10.4) memerlukan satu fase gas yang mendekati ideal dan fase lain yang volumenya dapat diabaikan. Pada garis padat–cair kedua syarat itu tidak terpenuhi, jadi pakailah persamaan Clapeyron (10.3). Di dekat titik kritis, volume cairan dan uap menjadi hampir sama, sehingga persamaan (10.4) juga gagal di sana.
:::

### Dua kemiringan dari kumpulan data yang sama

Di atas meja ada dua cetakan grafik tekanan uap suatu cairan. Titik-titiknya membentuk garis lurus yang sama rapi, tetapi kemiringan yang dicantumkan pada cetakan pertama −5,00 dan pada cetakan kedua −2,17. Sebelum mengambil rata-rata, perhatikan tulisan kecil di samping sumbu tegak. Grafik pertama memakai $\ln(p/\mathrm{kPa})$, sedangkan grafik kedua memakai $\log_{10}(p/\mathrm{kPa})$. Keduanya memakai $1000/T$ pada sumbu mendatar dengan suhu dalam kelvin.

Pilih dua tekanan yang perbandingannya tepat sepuluh. Pada grafik kedua, jarak tegak antara kedua titik adalah satu. Pada grafik pertama, jarak yang sama dalam satuan sumbunya adalah $\ln 10=2{,}303$. Karena jarak mendatar pada kedua cetakan sama, kemiringan grafik pertama juga 2,303 kali kemiringan grafik kedua. Angka $-2{,}17\times2{,}303$ memang mendekati −5,00.

Masih ada faktor seribu dari sumbu mendatar. Waktu kita mengalikan semua nilai $1/T$ dengan seribu, setiap jarak mendatar membesar seribu kali dan besar kemiringannya menyusut menjadi seperseribu. Jadi pada grafik dengan logaritma alami terhadap $1/T$, kemiringannya sekitar −5000 K. Jika entalpi penguapan praktis tetap dalam rentang itu, nilainya sekitar $(5000\ \mathrm K)R=41{,}6$ kJ per mol.

Lalu bagaimana bila tekanan dicatat dalam pascal? Semua angka tekanan menjadi seribu kali semula. Pada grafik logaritma alami, semua titik bergeser ke atas sejauh $\ln 1000$. Selisih ketinggian antartitik tetap, sehingga entalpi yang diperoleh pun tetap. Inilah cara sederhana memeriksa bagian mana dari pengolahan data yang dapat mengubah hasil pengukuran kemiringan.

::: {.kuis}
**Kuis cepat 10.4** Cairan A dan B mempunyai titik didih normal yang sama, tetapi $\Delta_\text{vap}H$ cairan A dua kali $\Delta_\text{vap}H$ cairan B. Pada suhu 30 °C di bawah titik didih itu, cairan mana yang tekanan uapnya lebih tinggi?
:::
