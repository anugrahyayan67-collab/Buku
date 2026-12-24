<!-- PEMBUKA Bab 8 Edisi 1 -->
# Bab 8 Kesetimbangan Fasa Zat Murni

Di dapur rumah di kaki gunung, air mendidih pada 100 °C. Bawa panci yang sama ke puncak Semeru, dan air mendidih pada sekitar 88 °C. Mi instan butuh lebih lama untuk matang, karena air yang "mendidih" itu tidak sepanas di bawah. Sebaliknya, panci presto yang ditutup rapat menaikkan tekanan sampai dua kali tekanan udara dan menahan air tetap cair sampai sekitar 120 °C, sehingga daging keras melunak dalam setengah jam. Titik didih ternyata bukan sifat tetap air. Ia bergantung pada tekanan. Seberapa kuat, dan dapatkah dihitung?

Teka-teki kedua datang dari es kering. Sepotong CO₂ padat yang dibiarkan di meja tidak pernah meleleh. Ia langsung menguap, dan mengepulkan kabut putih. Mengapa CO₂ tidak mempunyai fasa cair pada tekanan udara biasa, padahal CO₂ cair ada di dalam tabung pemadam api? Dan mengapa es, berbeda dari hampir semua padatan lain, mengapung di atas cairannya sendiri, serta mencair bila ditekan?

Semua pertanyaan ini dijawab oleh satu gagasan dari Bab 7: pada suhu dan tekanan tertentu, zat memilih fasa yang energi Gibbs molarnya paling rendah. Gambar 7.1 sudah menunjukkan gagasan itu untuk tekanan tetap. Bab ini menambahkan tekanan sebagai variabel kedua. Hasilnya adalah persamaan Clapeyron, yang memberi kemiringan setiap garis batas fasa dari entalpi dan volume perubahan fasa, dan bentuk sederhananya untuk penguapan, persamaan Clausius–Clapeyron. Dari keduanya kita akan membaca **diagram fasa**, peta yang menunjukkan fasa mana yang stabil pada setiap suhu dan tekanan, untuk air dan CO₂. Bab ditutup dengan aturan fasa Gibbs, yang menjelaskan mengapa tiga fasa hanya dapat hidup berdampingan di satu titik.

::: {.strategi}
**Pertanyaan pembuka**

1. Mengapa air mendidih pada suhu lebih rendah di puncak gunung?
2. Bagaimana tekanan uap suatu cairan bergantung pada suhu?
3. Mengapa es mencair bila ditekan, sedangkan kebanyakan padatan justru makin sukar meleleh?
4. Mengapa es kering menyublim dan tidak meleleh pada tekanan udara biasa?
5. Apa yang terjadi pada perbedaan antara cairan dan gas di atas titik kritis?
6. Mengapa air, es, dan uap hanya dapat berada dalam kesetimbangan pada satu suhu dan satu tekanan?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Menjelaskan fasa, transisi fasa, dan kestabilan fasa dengan energi Gibbs molar.
2. Menurunkan syarat kesetimbangan fasa dan menafsirkan keadaan metastabil.
3. Menurunkan persamaan Clapeyron dan memakainya untuk garis batas padat–cair.
4. Memakai persamaan Clausius–Clapeyron untuk menghitung tekanan uap, titik didih, dan entalpi penguapan.
5. Membaca diagram fasa air dan CO₂ serta menjelaskan bentuk khas masing-masing.
6. Menjelaskan titik tripel, titik kritis, dan fluida superkritis.
7. Memakai aturan fasa Gibbs untuk menghitung derajat kebebasan sistem satu komponen.
:::

::: {.mat}
**Prasyarat**

Dari Bab 7: $(\partial G_\text{m}/\partial T)_p = -S_\text{m}$, $(\partial G_\text{m}/\partial p)_T = V_\text{m}$, dan Gambar 7.1 (subbab 7.5, 7.8). Dari Bab 6: entropi perubahan fasa $\Delta_\text{trs}S = \Delta_\text{trs}H/T_\text{trs}$ dan aturan Trouton (subbab 6.4). Dari matematika: integral $\int dx/x = \ln x$.
:::


## 8.1 Fasa, transisi fasa, dan kestabilan

Kata "fasa" sudah sering kita pakai, tetapi termodinamika memerlukan arti yang tepat. **Fasa** adalah bagian sistem yang seragam, baik susunan kimianya maupun keadaan fisisnya, dan dipisahkan dari bagian lain oleh batas yang jelas. Air cair adalah satu fasa. Air dengan bongkahan es di dalamnya adalah dua fasa, berapa pun banyaknya bongkahan itu, karena semua bongkahan es sama sifatnya. Udara adalah satu fasa walaupun berisi banyak zat, karena gas-gas bercampur sempurna. Minyak dan air yang terpisah adalah dua fasa cair.

Satu zat murni dapat mempunyai lebih dari tiga fasa. Selain gas dan cair, banyak padatan mempunyai beberapa bentuk kristal yang berbeda, disebut **polimorf** (atau alotrop untuk unsur). Karbon mempunyai grafit dan intan, belerang mempunyai bentuk rombik dan monoklin, timah mempunyai timah putih dan timah abu-abu, dan es sendiri mempunyai lebih dari belasan bentuk kristal pada tekanan tinggi. Setiap bentuk adalah fasa tersendiri.

**Transisi fasa** adalah perubahan spontan dari satu fasa ke fasa lain pada suhu dan tekanan tertentu: peleburan, penguapan, penyubliman, dan perubahan polimorf. Suhu tempat dua fasa berada dalam kesetimbangan pada tekanan tertentu disebut **suhu transisi**, $T_\text{trs}$. Pada tekanan 1 atm, suhu transisi cair–gas disebut titik didih normal dan suhu transisi padat–cair titik leleh normal. (Bila tekanannya 1 bar, kata yang dipakai adalah titik didih **standar**; untuk air 99,6 °C, sedikit di bawah titik didih normal 100,0 °C.)

Fasa mana yang dipilih zat? Jawabannya sudah kita temui di subbab 7.3: pada suhu dan tekanan tetap, proses spontan menurunkan *G*. Untuk zat murni, *G* sebanding dengan banyaknya zat, $G = nG_\text{m}$, sehingga zat akan berpindah ke fasa dengan **energi Gibbs molar terendah**. Fasa itu disebut fasa **stabil** pada suhu dan tekanan tersebut.

Gambar 7.1 memperlihatkan bagaimana pilihan itu berubah bersama suhu. Garis $G_\text{m}$ setiap fasa menurun dengan kemiringan $-S_\text{m}$. Padatan, yang entropinya paling kecil, turun paling landai; gas, yang entropinya paling besar, turun paling curam. Akibatnya urutan selalu sama: padat stabil pada suhu rendah, cair di tengah, gas pada suhu tinggi. Titik leleh dan titik didih adalah titik potong garis-garis itu.

::: {.contoh}
**Contoh 8.1 · Menghitung fasa**

Berapa banyak fasa dalam setiap sistem berikut? (a) Segelas es teh dengan tiga bongkah es, tanpa memperhitungkan udara. (b) Campuran serbuk besi dan serbuk belerang. (c) Paduan kuningan (tembaga dan seng yang larut sempurna satu sama lain dalam keadaan padat). (d) Air dan minyak goreng yang dikocok kuat sehingga tampak keruh.

**Penyelesaian.** (a) Dua: larutan teh (cair) dan es (padat). Banyaknya bongkah tidak berpengaruh. (b) Dua: setiap jenis serbuk adalah fasa padat tersendiri, walaupun butirannya bercampur. (c) Satu: larutan padat yang seragam sampai skala atom. (d) Dua: kocokan hanya memecah minyak menjadi tetes-tetes kecil, tetapi setiap tetes tetap minyak.

**Memahami hasil.** Ukuran yang menentukan adalah keseragaman pada skala molekul, bukan apa yang tampak oleh mata. Campuran yang tampak seragam bisa dua fasa (emulsi), dan sebaliknya, padatan yang berisi dua logam bisa satu fasa.
:::

Apakah zat selalu langsung berpindah ke fasa yang stabil? Tidak selalu. Air yang sangat murni di dalam wadah yang licin dapat didinginkan sampai −20 °C, bahkan lebih rendah, dan tetap cair. Air seperti itu disebut **dingin-lewat** (*supercooled*). Ia berada dalam keadaan **metastabil**: energi Gibbs molarnya lebih tinggi daripada es pada suhu yang sama, tetapi perubahan menjadi es memerlukan pembentukan inti kristal kecil yang mula-mula tidak menguntungkan, karena molekul-molekul di permukaan inti kecil itu "kehilangan" sebagian ikatannya. Begitu ada debu, goresan, atau kristal es kecil, inti terbentuk dan seluruh cairan membeku dengan cepat.

::: {.contoh}
**Contoh 8.2 · Air dingin-lewat**

Hitung energi Gibbs pembekuan air dingin-lewat pada −10 °C. Pakai $\Delta_\text{fus}H = 6{,}01$ kJ mol⁻¹ dan $\Delta_\text{fus}S = \Delta_\text{fus}H/T_\text{f}$ dengan $T_\text{f} = 273{,}15$ K, keduanya dianggap tidak bergantung pada suhu.

**Penyelesaian.** Untuk peleburan pada suhu *T*:
$$
\Delta_\text{fus}G = \Delta_\text{fus}H - T\frac{\Delta_\text{fus}H}{T_\text{f}} = \Delta_\text{fus}H\left(1 - \frac{T}{T_\text{f}}\right) = (6010)\left(1 - \frac{263{,}15}{273{,}15}\right) = +220\ \text{J mol}^{-1} .
$$
Pembekuan adalah kebalikannya: $\Delta G = -220$ J mol⁻¹.

**Memahami hasil.** Pembekuan air pada −10 °C spontan, tetapi "dorongannya" kecil, hanya 220 J mol⁻¹, kira-kira sepersepuluh energi termal *RT* (2,19 kJ mol⁻¹ pada suhu itu). Dorongan sekecil itu tidak cukup untuk membayar biaya membentuk permukaan inti es, sehingga cairan dapat bertahan lama tanpa membeku. Di awan, tetes-tetes air dingin-lewat semacam ini sangat umum; peran mereka dalam pembentukan hujan dibahas di subbab 8.4.
:::

Contoh lain menunjukkan bahwa transisi antarpolimorf pun mengikuti aturan yang sama. Timah putih, bentuk logam yang dipakai untuk solder dan kaleng, stabil di atas 13,2 °C. Di bawah suhu itu, timah abu-abu yang rapuh dan berbentuk serbuk menjadi stabil. Perubahannya sangat lambat, tetapi pada musim dingin yang panjang, benda timah dapat "berpenyakit": bercak abu-abu muncul dan menyebar sampai benda itu hancur. Gejala ini disebut **wabah timah**.

::: {.contoh}
**Contoh 8.3 · Wabah timah**

Untuk timah putih → timah abu-abu, $\Delta_\text{trs}H = -2{,}09$ kJ mol⁻¹ dan suhu transisinya 13,2 °C (286,35 K). (a) Hitung $\Delta_\text{trs}S$. (b) Hitung $\Delta_\text{trs}G$ pada −30 °C. (c) Mana yang stabil pada suhu kamar 25 °C?

**Penyelesaian.** (a) Pada suhu transisi, $\Delta G = 0$, sehingga $\Delta_\text{trs}S = \Delta_\text{trs}H/T_\text{trs} = -2090/286{,}35 = -7{,}30$ J K⁻¹ mol⁻¹.

(b) $\Delta_\text{trs}G = -2090 - (243{,}15)(-7{,}30) = -315$ J mol⁻¹.

(c) Pada 298,15 K, $\Delta_\text{trs}G = -2090 + (298{,}15)(7{,}30) = +86$ J mol⁻¹, positif, sehingga timah putih yang stabil.

**Memahami hasil.** Timah abu-abu mempunyai entalpi lebih rendah (ikatannya lebih kuat, mirip intan) tetapi entropi juga lebih rendah. Ini persaingan yang sama seperti antara es dan air: pada suhu rendah entalpi menang, pada suhu tinggi entropi menang. Bedanya, di sini kedua fasa padat dan selisih energinya sangat kecil, sehingga perubahannya berjalan sangat lambat.
:::

Gambar 8.1 meringkas gagasan ini untuk satu zat. Potensial kimia setiap fasa turun ketika suhu naik, dengan kemiringan −$S_\text{m}$, sehingga garis gas paling curam, lalu cair, lalu padat. Pada setiap suhu, fasa yang stabil adalah fasa dengan garis **paling bawah**. Titik potong garis padat dan cair adalah titik leleh; titik potong garis cair dan gas adalah titik didih. Bila tekanan dinaikkan, garis gas naik paling banyak (subbab 7.8), sehingga titik potongnya dengan garis cair bergeser ke kanan: titik didih naik bersama tekanan.

![Gambar 8.1 Potensial kimia padat, cair, dan gas terhadap suhu pada tekanan tetap (skematis). Fasa yang stabil adalah yang potensial kimianya paling rendah. Garis putus-putus: potensial kimia gas pada tekanan lebih tinggi, yang memotong garis cair pada suhu lebih tinggi, $T_\text{b}'$.](fig/b08-muT.png){width=78%}

::: {.kuis}
**Kuis cepat 8.1** Bila air dingin-lewat pada −10 °C tiba-tiba membeku di dalam wadah yang terisolasi, apakah suhunya tetap −10 °C? Ke mana kalor peleburan yang dilepaskan?
:::


## 8.2 Syarat kesetimbangan fasa

Dua fasa dapat hidup berdampingan, seperti es dan air di dalam gelas pada 0 °C, atau air dan uapnya di dalam botol tertutup. Apa syaratnya?

Bayangkan sistem tertutup berisi fasa α dan β dari satu zat murni pada suhu dan tekanan tetap. Misalkan sejumlah kecil $dn$ mol berpindah dari α ke β. Energi Gibbs fasa α turun sebesar $G_\text{m}(\alpha)\,dn$, dan energi Gibbs fasa β naik sebesar $G_\text{m}(\beta)\,dn$. Perubahan total:

$$
dG = \left[G_\text{m}(\beta) - G_\text{m}(\alpha)\right]dn . \qquad \text{(8.1)}
$$

Bila $G_\text{m}(\beta) < G_\text{m}(\alpha)$, *dG* negatif dan perpindahan itu spontan: zat terus berpindah ke β sampai fasa α habis. Bila $G_\text{m}(\beta) > G_\text{m}(\alpha)$, yang terjadi sebaliknya. Kedua fasa dapat tinggal bersama dalam jumlah berapa pun hanya bila tidak ada arah yang menguntungkan, yaitu

::: {.inti}
$$
G_\text{m}(\alpha; T, p) = G_\text{m}(\beta; T, p) . \qquad \text{(8.2)}
$$
**Syarat kesetimbangan fasa zat murni.** Dua fasa berada dalam kesetimbangan bila energi Gibbs molarnya sama. Selain itu suhu dan tekanan keduanya harus sama (kesetimbangan termal dan mekanis).
:::

Untuk zat murni, energi Gibbs molar adalah **potensial kimia** zat itu, diberi lambang μ. Nama ini menangkap peran fisisnya: seperti air yang mengalir dari tempat tinggi ke tempat rendah, zat "mengalir" dari fasa dengan μ tinggi ke fasa dengan μ rendah, dan berhenti ketika μ di kedua fasa sama. Di Bab 9, potensial kimia akan diperluas ke campuran, tempat ia menjadi lebih penting lagi. Untuk bab ini cukup kita ingat bahwa $\mu = G_\text{m}$.

Persamaan (8.2) adalah satu persamaan dengan dua variabel, *T* dan *p*. Persamaan seperti itu biasanya mempunyai penyelesaian berupa **garis** pada bidang *p*–*T*: untuk setiap tekanan ada satu suhu tempat kedua fasa setimbang. Inilah alasan titik didih bergantung pada tekanan. Garis-garis itu disebut **garis batas fasa**, dan gambar yang memuat semuanya disebut **diagram fasa**. Pada setiap titik di luar garis, hanya satu fasa yang stabil; pada setiap titik di atas garis, dua fasa setimbang.

Karena energi Gibbs molar setiap fasa bergantung pada tekanan dengan kemiringan $V_\text{m}$ (subbab 7.8), tekanan dapat membalik urutan kestabilan dua fasa. Gambar 8.2 memperlihatkan es dan air pada −1 °C. Pada 1 bar, potensial kimia air 22 J mol⁻¹ lebih tinggi daripada es, sehingga es yang stabil. Tetapi es mempunyai volume molar lebih besar, sehingga potensial kimianya naik lebih cepat ketika ditekan, dan di atas sekitar 136 bar air menjadi fasa yang stabil: es mencair karena ditekan. Angka ini sesuai dengan kemiringan garis padat–cair air, sekitar −135 bar per kelvin, yang akan kita hitung dengan persamaan Clapeyron di subbab 8.3.

![Gambar 8.2 Selisih potensial kimia air dan es pada −1 °C terhadap tekanan. Kemiringannya adalah selisih volume molar, −1,63 cm³ mol⁻¹. Di bawah 136 bar es stabil; di atasnya air stabil.](fig/b08-mup.png){width=80%}

::: {.contoh}
**Contoh 8.4 · Air atau uap pada 25 °C**

Pada 25 °C, $\Delta_\text{vap}G^\circ = +8{,}55$ kJ mol⁻¹ (subbab 7.8). (a) Pada tekanan uap 1 bar, fasa mana yang stabil? (b) Hitung selisih $\mu(g) - \mu(l)$ bila tekanan uapnya 0,0100 bar. (c) Pada tekanan berapa kedua fasa setimbang?

**Penyelesaian.** (a) $\mu(g) - \mu(l) = \Delta_\text{vap}G^\circ > 0$: cairan yang stabil.

(b) Potensial kimia cairan hampir tidak bergantung pada tekanan, sedangkan gas mengikuti $\mu = \mu^\circ + RT\ln(p/p^\circ)$:
$$
\mu(g) - \mu(l) = 8550 + (8{,}314)(298{,}15)\ln0{,}0100 = 8550 - 11\,416 = -2{,}87\ \text{kJ mol}^{-1} .
$$
Kini gas yang stabil: air menguap.

(c) Kesetimbangan bila selisih itu nol: $p = \exp(-8550/RT) = 0{,}0317$ bar, sesuai Contoh 7.17.

**Memahami hasil.** Kata "fasa stabil" selalu menyertakan suhu **dan** tekanan. Pada 25 °C, air cair stabil di bawah tekanan uap 1 bar tetapi tidak stabil terhadap uap bertekanan rendah. Itulah sebabnya cucian kering di udara, dan itulah sebabnya pula air di dalam botol tertutup berhenti menguap ketika tekanan uapnya mencapai 3,17 kPa.
:::

Bagaimana dengan keadaan metastabil? Air dingin-lewat pada −10 °C mempunyai μ lebih tinggi daripada es. Ia tidak dalam kesetimbangan dengan es, tetapi ia dapat berada dalam kesetimbangan dengan uapnya sendiri. Akibatnya, air dingin-lewat mempunyai tekanan uap sendiri, dan tekanan uap itu **lebih tinggi** daripada tekanan uap es pada suhu yang sama. Kita akan menghitung selisihnya di subbab 8.4 dan melihat bahwa selisih inilah yang membuat hujan turun.

::: {.awas}
**Kesetimbangan bukan berarti diam.** Pada kesetimbangan cair–uap, molekul terus-menerus menguap dari permukaan cairan dan mengembun kembali. Yang setimbang adalah **lajunya**: banyaknya molekul yang menguap per detik sama dengan yang mengembun. Termodinamika tidak melihat lalu lintas itu; ia hanya mengatakan bahwa μ kedua fasa sama sehingga tidak ada perpindahan **bersih**.
:::

::: {.kuis}
**Kuis cepat 8.2** Sebotol air tertutup pada 25 °C, dengan ruang di atasnya berisi udara 1 bar dan uap air 3,17 kPa. Apakah air di botol masih menguap? Apakah jumlah air cair berubah?
:::


## 8.3 Persamaan Clapeyron

Garis batas fasa adalah tempat $\mu(\alpha) = \mu(\beta)$. Kita ingin mengetahui kemiringannya, *dp*/*dT*: bila suhu dinaikkan sedikit, berapa tekanan harus berubah supaya kedua fasa tetap setimbang?

Mulailah dari satu titik pada garis, tempat $\mu(\alpha) = \mu(\beta)$. Geser suhu sebesar *dT* dan tekanan sebesar *dp*, sepanjang garis. Supaya kesetimbangan tetap terjaga, perubahan potensial kimia kedua fasa harus sama: $d\mu(\alpha) = d\mu(\beta)$. Untuk zat murni, persamaan fundamental $dG = -S\,dT + V\,dp$ per mol memberi $d\mu = -S_\text{m}\,dT + V_\text{m}\,dp$, sehingga

$$
-S_\text{m}(\alpha)\,dT + V_\text{m}(\alpha)\,dp = -S_\text{m}(\beta)\,dT + V_\text{m}(\beta)\,dp .
$$

Kumpulkan suku *dp* di kiri dan *dT* di kanan:
$$
\left[V_\text{m}(\beta) - V_\text{m}(\alpha)\right]dp = \left[S_\text{m}(\beta) - S_\text{m}(\alpha)\right]dT ,
$$
atau, dengan $\Delta_\text{trs}V$ dan $\Delta_\text{trs}S$ sebagai perubahan volume dan entropi molar transisi α → β,

::: {.inti}
$$
\frac{dp}{dT} = \frac{\Delta_\text{trs}S}{\Delta_\text{trs}V} = \frac{\Delta_\text{trs}H}{T\,\Delta_\text{trs}V} . \qquad \text{(8.3)}
$$
**Persamaan Clapeyron.** Kemiringan setiap garis batas fasa. Bentuk kedua memakai $\Delta_\text{trs}S = \Delta_\text{trs}H/T$, yang berlaku karena setiap titik garis adalah titik kesetimbangan.
:::

Persamaan (8.3) eksak: tidak ada pendekatan dalam penurunannya. Ia juga sangat mudah dibaca. Entropi naik pada peleburan dan penguapan, sehingga tanda kemiringan ditentukan oleh tanda $\Delta_\text{trs}V$. Bila fasa yang lebih kacau juga lebih renggang, seperti hampir semua cairan dibandingkan padatannya, garisnya miring ke kanan: tekanan yang lebih tinggi memerlukan suhu lebih tinggi untuk meleleh. Bila fasa yang lebih kacau justru lebih rapat, garisnya miring ke kiri. Air adalah contoh terkenal yang kedua.

Besarnya kemiringan juga dapat diramalkan. Untuk peleburan, $\Delta_\text{fus}V$ sangat kecil, hanya beberapa persen volume molar, sehingga *dp*/*dT* sangat besar: garis padat–cair hampir tegak. Diperlukan ratusan bar untuk menggeser titik leleh satu derajat. Untuk penguapan, $\Delta_\text{vap}V$ sangat besar, karena gas menempati volume ribuan kali cairannya, sehingga garis cair–gas jauh lebih landai.

::: {.contoh}
**Contoh 8.5 · Es yang ditekan**

Pada 0 °C, rapatan air cair 0,99984 g cm⁻³ dan rapatan es 0,9167 g cm⁻³; $\Delta_\text{fus}H = 6{,}01$ kJ mol⁻¹. (a) Hitung kemiringan garis padat–cair air. (b) Berapa titik leleh es pada 100 bar?

**Penyelesaian.** (a) Volume molar: cair $18{,}015/0{,}999\,84 = 18{,}018$ cm³ mol⁻¹, es $18{,}015/0{,}9167 = 19{,}652$ cm³ mol⁻¹. Maka $\Delta_\text{fus}V = -1{,}634$ cm³ mol⁻¹, dan
$$
\frac{dp}{dT} = \frac{6010\ \text{J mol}^{-1}}{(273{,}15\ \text{K})(-1{,}634 \times 10^{-6}\ \text{m}^3\ \text{mol}^{-1})} = -1{,}35 \times 10^7\ \text{Pa K}^{-1} = -135\ \text{bar K}^{-1} .
$$
(b) Kenaikan tekanan 99 bar menurunkan titik leleh sebesar $99/135 = 0{,}74$ K. Titik lelehnya sekitar −0,7 °C.

**Memahami hasil.** Es mencair bila ditekan, karena air cair lebih rapat daripada es: tekanan "menyukai" fasa yang volumenya lebih kecil. Tetapi pengaruhnya kecil. Bahkan di dasar palung laut terdalam, sekitar 1100 bar, titik leleh air hanya turun sekitar 8 °C.
:::

Mengapa es kurang rapat daripada air? Dalam es, setiap molekul H₂O membentuk empat ikatan hidrogen yang tersusun tetrahedral, dan susunan itu memaksa kisi kristal yang sangat terbuka, penuh rongga heksagonal. Ketika es meleleh, sebagian jaringan itu runtuh dan molekul-molekul dapat masuk ke rongga, sehingga volume berkurang. Kebanyakan zat tidak mempunyai jaringan terbuka seperti itu, sehingga padatannya lebih rapat dan garis lelehnya miring ke kanan. Selain air, hanya beberapa zat yang berperilaku seperti es, di antaranya silikon, galium, dan bismut.

::: {.contoh}
**Contoh 8.6 · Benarkah sepatu luncur melelehkan es?**

Penjelasan yang sering dijumpai: peluncur es meluncur di atas lapisan air tipis yang terbentuk karena tekanan bilah sepatu melelehkan es. Seorang peluncur bermassa 70 kg berdiri di atas satu bilah yang luas sentuhnya 2,0 cm². Berapa tekanan bilah itu, dan seberapa banyak titik leleh es turun?

**Penyelesaian.** Tekanan: $p = mg/A = (70)(9{,}81)/(2{,}0 \times 10^{-4})$ Pa $= 3{,}4 \times 10^6$ Pa $= 34$ bar. Dari Contoh 8.5, $\Delta T = 34/135 = 0{,}25$ K.

**Memahami hasil.** Titik leleh hanya turun seperempat derajat. Gelanggang es biasanya dijaga pada −5 °C atau lebih dingin, dan orang tetap dapat meluncur pada −20 °C. Jadi tekanan **bukan** penjelasannya. Penjelasan yang diterima sekarang menggabungkan dua hal: permukaan es mempunyai lapisan molekul yang tidak tersusun rapi, mirip cairan, bahkan jauh di bawah 0 °C, dan gesekan bilah menghasilkan kalor yang melelehkan sedikit es. Persamaan Clapeyron di sini berguna justru untuk **menolak** penjelasan yang keliru.
:::

Untuk kebanyakan zat, garis lelehnya miring ke kanan, dan persamaan yang sama memberi besarnya.

::: {.contoh}
**Contoh 8.7 · Benzena yang ditekan**

Benzena meleleh pada 278,7 K dengan $\Delta_\text{fus}H = 9{,}87$ kJ mol⁻¹ dan $\Delta_\text{fus}V = +10{,}3$ cm³ mol⁻¹. Berapa kenaikan titik leleh per bar?

**Penyelesaian.** Balikkan (8.3):
$$
\frac{dT}{dp} = \frac{T\,\Delta_\text{fus}V}{\Delta_\text{fus}H} = \frac{(278{,}7)(10{,}3 \times 10^{-6})}{9870}\ \text{K Pa}^{-1} = 2{,}91 \times 10^{-7}\ \text{K Pa}^{-1} = 0{,}029\ \text{K bar}^{-1} .
$$

**Memahami hasil.** Pada 1000 bar, titik leleh benzena naik sekitar 29 K. Hasil terukur cocok sampai beberapa ratus bar; pada tekanan lebih tinggi garisnya melengkung, karena $\Delta_\text{fus}V$ mengecil ketika cairan makin termampatkan. Persamaan Clapeyron tetap eksak; yang berubah adalah nilai $\Delta_\text{fus}V$ dan $\Delta_\text{fus}H$ yang dimasukkan ke dalamnya.
:::

::: {.contoh}
**Contoh 8.8 · Kemiringan garis didih air**

Pada 100 °C dan 1 atm, $\Delta_\text{vap}H = 40{,}66$ kJ mol⁻¹, volume molar air cair 18,8 cm³ mol⁻¹, dan uap air dapat dianggap gas ideal. Hitung *dp*/*dT* garis cair–gas.

**Penyelesaian.** Volume molar uap: $V_\text{m} = RT/p = (8{,}314)(373{,}15)/101\,325 = 0{,}030\,62$ m³ mol⁻¹ = 30,6 L mol⁻¹. Maka $\Delta_\text{vap}V = 0{,}030\,62 - 0{,}000\,019 = 0{,}030\,60$ m³ mol⁻¹, dan
$$
\frac{dp}{dT} = \frac{40\,660}{(373{,}15)(0{,}030\,60)} = 3{,}56 \times 10^3\ \text{Pa K}^{-1} = 3{,}56\ \text{kPa K}^{-1} .
$$

**Memahami hasil.** Nilai terukur 3,62 kPa K⁻¹; selisih kecil itu datang dari perilaku tak ideal uap air pada 1 atm. Bandingkan dengan Contoh 8.5: untuk menggeser titik didih satu derajat cukup sekitar 3,6 kPa, empat ribu kali lebih kecil daripada untuk menggeser titik leleh. Itulah sebabnya titik didih begitu peka terhadap cuaca dan ketinggian, sedangkan titik leleh praktis tetap. Perhatikan juga bahwa volume cairan hanya 0,06% dari volume uap, sehingga dapat diabaikan. Pengamatan ini menjadi kunci subbab berikutnya.
:::

::: {.kuis}
**Kuis cepat 8.3** Garis padat–cair suatu zat miring ke kanan. Fasa mana yang lebih rapat, padat atau cair? Bila zat cair itu ditekan pada suhu tetap tepat di atas titik lelehnya, apa yang terjadi?
:::


## 8.4 Persamaan Clausius–Clapeyron

Persamaan Clapeyron untuk penguapan dapat disederhanakan menjadi bentuk yang dapat diintegralkan dengan mudah. Contoh 8.8 menunjukkan bahwa volume cairan dapat diabaikan, sehingga $\Delta_\text{vap}V \approx V_\text{m}(g)$. Bila uap dianggap gas ideal, $V_\text{m}(g) = RT/p$. Masukkan ke (8.3):

$$
\frac{dp}{dT} = \frac{\Delta_\text{vap}H}{T(RT/p)} = \frac{p\,\Delta_\text{vap}H}{RT^2} .
$$

Bagi kedua ruas dengan *p*, dan ingat bahwa $dp/p = d\ln p$:

::: {.inti}
$$
\frac{d\ln p}{dT} = \frac{\Delta_\text{vap}H}{RT^2} . \qquad \text{(8.4)}
$$
**Persamaan Clausius–Clapeyron.** Berlaku untuk kesetimbangan cair–gas dan padat–gas (dengan $\Delta_\text{sub}H$), dengan anggapan volume fasa terkondensasi diabaikan dan uap berperilaku ideal.
:::

Persamaan (8.4) mengatakan sesuatu yang sederhana: tekanan uap naik secara **eksponensial** dengan suhu, dan laju kenaikannya sebanding dengan entalpi penguapan. Cairan yang molekul-molekulnya terikat kuat (Δ*H* besar) mempunyai tekanan uap yang sangat peka terhadap suhu.

::: {.mat}
**Matematika: mengintegralkan Clausius–Clapeyron.** Pisahkan variabel: $d\ln p = (\Delta_\text{vap}H/R)\,T^{-2}\,dT$. Bila $\Delta_\text{vap}H$ dianggap tetap, integral $\int T^{-2}dT = -1/T$, sehingga dari $(T_1, p_1)$ ke $(T_2, p_2)$:
$$
\ln p_2 - \ln p_1 = \frac{\Delta_\text{vap}H}{R}\left(-\frac{1}{T_2} + \frac{1}{T_1}\right) .
$$
Integral tak tentunya memberi $\ln p = -\Delta_\text{vap}H/RT + C$, dengan *C* tetapan integrasi.
:::

Hasilnya dua bentuk yang sering dipakai:

$$
\ln\frac{p_2}{p_1} = -\frac{\Delta_\text{vap}H}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right) , \qquad \text{(8.5)}
$$

$$
\ln p = -\frac{\Delta_\text{vap}H}{R}\cdot\frac{1}{T} + C . \qquad \text{(8.6)}
$$

Bentuk (8.6) memberi cara mengukur entalpi penguapan tanpa kalorimeter: ukur tekanan uap pada beberapa suhu, gambarkan ln *p* terhadap 1/*T*, dan hasilnya garis lurus dengan kemiringan $-\Delta_\text{vap}H/R$.

![Gambar 8.3 Plot Clausius–Clapeyron untuk air, dari tekanan uap terukur pada 20, 40, 60, 80, dan 100 °C. Titik-titik jatuh hampir tepat pada satu garis lurus. Kemiringannya, −5155 K, sama dengan $-\Delta_\text{vap}H/R$.](fig/b08-cc.png){width=68%}

::: {.contoh}
**Contoh 8.9 · Entalpi penguapan air dari tekanan uapnya**

Tekanan uap air pada 20, 40, 60, 80, dan 100 °C berturut-turut 2,339; 7,384; 19,95; 47,41; dan 101,3 kPa. Tentukan $\Delta_\text{vap}H$.

**Penyelesaian.** Hitung 1000/*T* dan ln(*p*/kPa):

| *t* (°C) | 20 | 40 | 60 | 80 | 100 |
|---|---|---|---|---|---|
| 1000/*T* (K⁻¹) | 3,411 | 3,193 | 3,002 | 2,832 | 2,680 |
| ln(*p*/kPa) | 0,850 | 1,999 | 2,993 | 3,859 | 4,618 |

Garis lurus terbaik melalui titik-titik ini (Gambar 8.3) mempunyai kemiringan −5155 K. Maka
$$
\Delta_\text{vap}H = -R \times \text{kemiringan} = (8{,}314)(5155)\ \text{J mol}^{-1} = 42{,}9\ \text{kJ mol}^{-1} .
$$

**Memahami hasil.** Nilai ini adalah entalpi penguapan rata-rata dalam rentang 20–100 °C. Nilai kalorimetrinya 44,0 kJ mol⁻¹ pada 25 °C dan 40,7 kJ mol⁻¹ pada 100 °C; nilai kita jatuh di antaranya, di sekitar nilai pada 60 °C. Δ*H* penguapan berkurang perlahan ketika suhu naik, karena molekul-molekul cairan makin renggang, dan pada titik kritis ia menjadi nol. Garis pada Gambar 8.3 sebenarnya sedikit melengkung, tetapi kelengkungan itu terlalu kecil untuk terlihat.
:::

Bentuk (8.5) menjawab pertanyaan pembuka bab ini tentang titik didih di gunung. Titik didih adalah suhu tempat tekanan uap cairan sama dengan tekanan di sekitarnya. Bila tekanan luar turun, tekanan uap yang diperlukan untuk mendidih juga turun, dan itu dicapai pada suhu yang lebih rendah.

::: {.contoh}
**Contoh 8.10 · Memasak di puncak Semeru dan di dalam panci presto**

Pakai $\Delta_\text{vap}H = 40{,}66$ kJ mol⁻¹ dan titik didih normal 373,15 K. Hitung titik didih air (a) di puncak Semeru, tempat tekanan udara sekitar 0,65 bar; (b) di dalam panci presto dengan tekanan mutlak 2,0 bar.

**Rencana.** Dalam (8.5), ambil $(T_1, p_1) = (373{,}15\ \text{K}, 1{,}013\ \text{bar})$ dan cari $T_2$:
$$
\frac{1}{T_2} = \frac{1}{T_1} - \frac{R}{\Delta_\text{vap}H}\ln\frac{p_2}{p_1} .
$$

**Penyelesaian.** (a) $\dfrac{1}{T_2} = \dfrac{1}{373{,}15} - \dfrac{8{,}314}{40\,660}\ln\dfrac{0{,}65}{1{,}013} = 2{,}6799 \times 10^{-3} + 9{,}08 \times 10^{-5} = 2{,}7707 \times 10^{-3}$ K⁻¹, sehingga $T_2 = 360{,}9$ K = 87,8 °C.

(b) $\dfrac{1}{T_2} = 2{,}6799 \times 10^{-3} - \dfrac{8{,}314}{40\,660}\ln\dfrac{2{,}0}{1{,}013} = 2{,}5408 \times 10^{-3}$ K⁻¹, sehingga $T_2 = 393{,}6$ K = 120,4 °C.

**Memahami hasil.** Selisih 32 °C antara puncak gunung dan panci presto sangat berarti bagi dapur. Laju reaksi kimia yang melunakkan daging dan mematangkan beras kira-kira berlipat dua setiap kenaikan 10 °C, sehingga panci presto memasak beberapa kali lebih cepat, sedangkan memasak di puncak gunung jauh lebih lambat. Di puncak Everest (sekitar 0,34 bar), air mendidih pada sekitar 71 °C, terlalu dingin untuk menyeduh teh dengan baik.
:::

Bila $\Delta_\text{vap}H$ tidak diketahui, aturan Trouton dari Bab 6 memberi taksiran yang cukup baik untuk cairan nonpolar: $\Delta_\text{vap}H \approx (85\ \text{J K}^{-1}\text{mol}^{-1})\,T_\text{b}$. Gabungan Trouton dan Clausius–Clapeyron memungkinkan kita menaksir tekanan uap suatu cairan hanya dari titik didihnya.

::: {.contoh}
**Contoh 8.11 · Tekanan uap benzena hanya dari titik didihnya**

Benzena mendidih pada 353,2 K. Taksir tekanan uapnya pada 25 °C.

**Penyelesaian.** Trouton: $\Delta_\text{vap}H \approx (85)(353{,}2) = 30{,}0$ kJ mol⁻¹. Dari (8.5):
$$
\ln\frac{p}{1{,}013\ \text{bar}} = -\frac{30\,020}{8{,}314}\left(\frac{1}{298{,}15} - \frac{1}{353{,}2}\right) = -1{,}888 ,
$$
sehingga $p = (1{,}013)(0{,}151) = 0{,}153$ bar.

**Memahami hasil.** Nilai terukurnya 0,127 bar. Taksiran 20% terlalu tinggi, dan sebabnya dapat dimengerti: entalpi penguapan benzena pada 25 °C adalah 33,8 kJ mol⁻¹, lebih besar daripada nilai pada titik didihnya. Dengan nilai itu, (8.5) memberi 0,121 bar. Untuk taksiran cepat, misalnya untuk menilai apakah suatu pelarut cukup mudah menguap untuk diuapkan di rotavapor, ketelitian seperti ini sudah memadai.
:::

### Penyubliman

Persamaan (8.4) berlaku juga untuk kesetimbangan padat–gas, dengan entalpi penyubliman $\Delta_\text{sub}H$ menggantikan $\Delta_\text{vap}H$. Karena entalpi adalah fungsi keadaan, penyubliman pada suatu suhu sama dengan peleburan diikuti penguapan pada suhu yang sama:

$$
\Delta_\text{sub}H = \Delta_\text{fus}H + \Delta_\text{vap}H . \qquad \text{(8.7)}
$$

Akibatnya, $\Delta_\text{sub}H$ selalu lebih besar daripada $\Delta_\text{vap}H$, sehingga garis padat–gas lebih curam daripada garis cair–gas di dekat titik tempat keduanya bertemu. Dengan kata lain, tekanan uap padatan turun lebih cepat daripada tekanan uap cairannya bila suhu diturunkan.

::: {.contoh}
**Contoh 8.12 · Es dan air dingin-lewat pada −20 °C**

Pada titik tripel air (273,16 K), es dan air cair mempunyai tekanan uap yang sama, 611,7 Pa. Pakai $\Delta_\text{vap}H = 45{,}05$ dan $\Delta_\text{fus}H = 6{,}01$ kJ mol⁻¹ (nilai pada 0 °C). Hitung tekanan uap (a) es dan (b) air dingin-lewat pada −20 °C.

**Penyelesaian.** $\Delta_\text{sub}H = 6{,}01 + 45{,}05 = 51{,}06$ kJ mol⁻¹. Dengan $1/253{,}15 - 1/273{,}16 = 2{,}894 \times 10^{-4}$ K⁻¹:

(a) Es: $p = 611{,}7\exp\left[-(51\,060/8{,}314)(2{,}894 \times 10^{-4})\right] = 611{,}7 \times 0{,}169 = 103$ Pa.

(b) Air dingin-lewat: $p = 611{,}7\exp\left[-(45\,050/8{,}314)(2{,}894 \times 10^{-4})\right] = 611{,}7 \times 0{,}208 = 127$ Pa.

**Memahami hasil.** Nilai terukurnya 103 dan 126 Pa. Tekanan uap air dingin-lewat **lebih tinggi** daripada es, sesuai dengan μ-nya yang lebih tinggi (subbab 8.2). Udara yang jenuh terhadap tetes air dingin-lewat mempunyai uap 23% lebih banyak daripada yang dapat ditahan es. Akibatnya dibahas di kotak berikut.
:::

::: {.terapan}
**Mengapa hujan turun.** Di bagian atas awan, suhu sering di bawah −10 °C, tetapi kebanyakan tetes air tetap cair karena dingin-lewat. Tetes-tetes itu terlalu kecil untuk jatuh. Ketika beberapa kristal es terbentuk, misalnya pada butir debu, keadaannya menjadi tidak seimbang: udara yang jenuh terhadap tetes air **lewat jenuh** terhadap es, sehingga uap air terus mengendap pada kristal es, sementara tetes-tetes air menguap untuk mengisi kembali uap itu. Kristal es tumbuh dengan cepat dengan "memakan" tetes air di sekitarnya, menjadi cukup berat untuk jatuh, dan mencair menjadi hujan dalam perjalanan ke bawah. Mekanisme ini, yang disebut **proses Bergeron**, menghasilkan sebagian besar hujan di daerah lintang tinggi dan sebagian hujan lebat di daerah tropis. Penyemaian awan dengan perak iodida, yang kisinya mirip es, bekerja dengan menyediakan inti kristal itu.
:::

::: {.contoh}
**Contoh 8.13 · Entalpi penyubliman es kering**

CO₂ padat menyublim pada 194,65 K di bawah tekanan 1 atm, dan titik tripelnya terletak pada 216,55 K dan 5,18 bar. Hitung $\Delta_\text{sub}H$.

**Penyelesaian.** Kedua titik terletak pada garis padat–gas. Dari (8.5), dengan $\Delta_\text{sub}H$:
$$
\Delta_\text{sub}H = \frac{R\ln(p_2/p_1)}{1/T_1 - 1/T_2} = \frac{(8{,}314)\ln(5{,}18/1{,}013)}{1/194{,}65 - 1/216{,}55} = \frac{13{,}56}{5{,}196 \times 10^{-4}}\ \text{J mol}^{-1} = 26{,}1\ \text{kJ mol}^{-1} .
$$

**Memahami hasil.** Nilai kalorimetrinya 25,2 kJ mol⁻¹. Dua titik pada diagram fasa cukup untuk memperoleh entalpi transisi dengan ketelitian beberapa persen. Bandingkan dengan air ($\Delta_\text{sub}H = 51$ kJ mol⁻¹): molekul CO₂ yang nonpolar hanya diikat gaya dispersi, setengah dari kekuatan ikatan hidrogen dalam es.
:::

::: {.terapan}
**Pengeringan beku.** Kopi instan bermutu tinggi, vaksin, dan sampel biologis dikeringkan dengan cara yang memanfaatkan penyubliman. Bahan dibekukan dahulu, misalnya pada −40 °C, lalu ditaruh dalam ruang hampa yang tekanannya dijaga di bawah tekanan uap es pada suhu itu, sekitar 13 Pa (hitunglah dengan cara Contoh 8.12). Es menyublim langsung menjadi uap tanpa pernah melewati fasa cair, sehingga struktur bahan tidak runtuh dan senyawa aroma yang peka panas tidak rusak. Prosesnya lambat, karena kalor penyubliman harus terus dipasok tanpa mencairkan es; di laboratorium, alat yang melakukannya disebut *freeze dryer* atau liofilisator.
:::

::: {.awas}
**Kapan Clausius–Clapeyron tidak boleh dipakai.** Persamaan (8.4) memakai dua anggapan yang hanya berlaku bila salah satu fasa adalah gas: volume fasa terkondensasi diabaikan dan uap dianggap ideal. Untuk garis padat–cair, kedua anggapan itu salah total, dan yang harus dipakai adalah persamaan Clapeyron (8.3). Di dekat titik kritis, uap tidak lagi ideal dan volume cairan tidak lagi kecil, sehingga Clausius–Clapeyron pun gagal di sana.
:::

Bentuk eksponensial persamaan Clausius–Clapeyron terlihat jelas bila tekanan uap beberapa cairan digambar terhadap suhu (Gambar 8.4). Setiap kurva naik makin curam, dan titik didih normal adalah suhu tempat kurva memotong 1 atm. Cairan yang gaya antarmolekulnya lemah (eter) mempunyai tekanan uap tinggi dan titik didih rendah; air, dengan ikatan hidrogen yang kuat, berada paling kanan.

![Gambar 8.4 Tekanan uap empat cairan terhadap suhu, dihitung dengan persamaan Clausius–Clapeyron dari titik didih normal dan entalpi penguapannya. Titik menandai titik didih normal.](fig/b08-uap.png){width=76%}

::: {.kuis}
**Kuis cepat 8.4** Dua cairan mempunyai titik didih normal yang sama, tetapi Δ*H* penguapan cairan A dua kali cairan B. Pada suhu 30 °C di bawah titik didihnya, cairan mana yang tekanan uapnya lebih tinggi?
:::


## 8.5 Diagram fasa air

Kini kita dapat menggambar peta lengkapnya. Setiap garis batas fasa berawal atau berakhir di titik istimewa, dan kemiringannya diberikan oleh persamaan Clapeyron. Gambar 8.5 memperlihatkan hasilnya untuk air. Sumbu tekanan dibuat logaritmik supaya rentang dari seperseratus ribu bar sampai ribuan bar dapat terlihat dalam satu gambar.

![Gambar 8.5 Diagram fasa air (sumbu tekanan logaritmik). Ketiga garis bertemu di titik tripel; garis cair–gas berakhir di titik kritis. Garis padat–cair miring sedikit ke kiri karena es kurang rapat daripada air cair; pada skala logaritmik ia tampak hampir tegak sampai ratusan bar. Garis titik-titik menandai 1 atm.](fig/b08-air.png){width=80%}

Cara membaca diagram ini sederhana. Setiap titik (*T*, *p*) menyatakan satu keadaan. Bila titik itu jatuh di dalam salah satu daerah, fasa yang tertulis di sana adalah satu-satunya fasa stabil. Bila jatuh tepat pada garis, dua fasa setimbang. Perjalanan sepanjang garis mendatar adalah pemanasan atau pendinginan pada tekanan tetap; perjalanan sepanjang garis tegak adalah pemampatan atau pengembangan pada suhu tetap. Setiap kali perjalanan memotong garis, terjadi transisi fasa.

Tiga garis membentuk diagram itu:

- **Garis cair–gas** adalah kurva tekanan uap air. Ia naik dari titik tripel (0,01 °C; 611,657 Pa) menurut Clausius–Clapeyron, melewati 1 atm pada 100 °C, dan berakhir di **titik kritis** (373,95 °C; 220,64 bar). Di atas titik itu tidak ada lagi garis.
- **Garis padat–gas** adalah kurva tekanan uap es. Ia lebih curam daripada garis cair–gas di titik tripel, karena $\Delta_\text{sub}H > \Delta_\text{vap}H$.
- **Garis padat–cair** hampir tegak dan miring ke kiri, dengan kemiringan −135 bar K⁻¹ (Contoh 8.5).

Lereng ke kiri itu membuat air berbeda dari hampir semua zat lain. Bagi kehidupan, akibatnya besar: karena es kurang rapat daripada air, es mengapung. Danau dan laut membeku dari permukaan ke bawah, dan lapisan es di atasnya menyekat air di bawahnya dari udara dingin, sehingga ikan dapat hidup sepanjang musim dingin. Seandainya es tenggelam, danau akan membeku dari dasar sampai penuh.

::: {.contoh}
**Contoh 8.14 · Tiga perjalanan di diagram fasa air**

Gambarkan apa yang terjadi pada sampel air dalam setiap perjalanan berikut. (a) Es pada −20 °C dipanaskan sampai 150 °C pada tekanan tetap 1 atm. (b) Es pada −20 °C dipanaskan sampai 50 °C pada tekanan tetap 300 Pa. (c) Uap air pada −5 °C dimampatkan dari 100 Pa sampai 1000 bar pada suhu tetap.

**Penyelesaian.** (a) Garis 1 atm memotong garis padat–cair pada 0 °C (es meleleh) lalu garis cair–gas pada 100 °C (air mendidih). Di atasnya uap air.

(b) Tekanan 300 Pa lebih rendah daripada tekanan titik tripel (611,657 Pa), sehingga garis mendatar itu tidak pernah melewati daerah cair. Ia memotong garis padat–gas pada suhu tempat tekanan uap es sama dengan 300 Pa, sekitar −8 °C: es **menyublim** langsung menjadi uap.

(c) Tekanan uap es pada −5 °C sekitar 402 Pa (hitung seperti Contoh 8.12). Ketika tekanan mencapai 402 Pa, uap mengendap menjadi es. Es itu terus dimampatkan, dan ketika tekanan mencapai sekitar $5 \times 135 = 670$ bar, garis padat–cair terpotong dan es **meleleh** menjadi air. Di atas tekanan itu, pada −5 °C, air cair adalah fasa stabil.

**Memahami hasil.** Perjalanan (c) memperlihatkan keanehan air: pemampatan yang biasanya mengubah cairan menjadi padatan di sini mengubah padatan menjadi cairan. Perjalanan (b) adalah dasar pengeringan beku, dan juga alasan mengapa salju dapat hilang pada hari yang cerah dan kering walaupun suhu tidak pernah naik di atas 0 °C.
:::

::: {.contoh}
**Contoh 8.15 · Air di Mars**

Tekanan udara rata-rata di permukaan Mars sekitar 600 Pa, dan di dasar cekungan Hellas, tempat terendah di planet itu, sekitar 1155 Pa. Dapatkah air cair murni berada dalam kesetimbangan di kedua tempat? Bila dapat, pada rentang suhu berapa? Pakai $\Delta_\text{vap}H = 45{,}05$ kJ mol⁻¹.

**Penyelesaian.** Air cair hanya stabil di atas tekanan titik tripel, 611,657 Pa. Tekanan rata-rata 600 Pa sedikit di bawahnya, sehingga di sebagian besar permukaan Mars es menyublim langsung, dan air cair tidak dapat stabil pada suhu berapa pun.

Di Hellas, air cair stabil antara titik leleh (praktis 0 °C) dan titik didih, yang diperoleh dari (8.5) dengan titik tripel sebagai titik acuan:
$$
\frac{1}{T_\text{b}} = \frac{1}{273{,}16} - \frac{8{,}314}{45\,050}\ln\frac{1155}{611{,}7} = 3{,}6609 \times 10^{-3} - 1{,}173 \times 10^{-4} = 3{,}5436 \times 10^{-3}\ \text{K}^{-1} ,
$$
sehingga $T_\text{b} = 282$ K, sekitar 9 °C.

**Memahami hasil.** Bahkan di tempat terbaik di Mars, air cair hanya stabil dalam rentang sembilan derajat. Siang hari di musim panas Mars dapat melewati rentang itu, tetapi air yang terbentuk akan cepat mendidih atau membeku lagi. Itulah sebabnya pencarian air cair di Mars berpusat pada air **asin** di bawah permukaan: garam terlarut menurunkan titik beku dan menaikkan titik didih, seperti yang akan kita hitung di Bab 10.
:::

Diagram pada Gambar 8.5 hanya menunjukkan es biasa, yang disebut es Ih. Di atas sekitar 2000 bar, garis padat–cair berbelok, dan muncul bentuk-bentuk es lain yang lebih rapat: es III, V, VI, VII, dan seterusnya. Es VII, yang stabil di atas sekitar 22 000 bar, lebih rapat daripada air cair dan meleleh pada suhu jauh di atas 100 °C. Es seperti ini diperkirakan ada di dalam bulan-bulan es Jupiter dan Saturnus. Setiap bentuk es mempunyai daerahnya sendiri di diagram fasa lengkap, dan setiap dua daerah yang berbatasan dipisahkan oleh garis yang kemiringannya diberikan oleh persamaan Clapeyron.

::: {.kuis}
**Kuis cepat 8.5** Mengapa air yang ditaruh dalam ruang hampa pada suhu kamar mendidih sambil membeku?
:::


## 8.6 Diagram fasa CO₂

Diagram fasa karbon dioksida (Gambar 8.6) tampak serupa dengan air, tetapi dua perbedaan kecil menimbulkan akibat besar.

![Gambar 8.6 Diagram fasa CO₂ (sumbu tekanan logaritmik). Titik tripelnya terletak di atas 1 atm, sehingga pada tekanan udara biasa CO₂ padat menyublim pada 194,7 K tanpa meleleh. Pada 25 °C, CO₂ cair dan gas setimbang pada 64 bar, tekanan di dalam tabung pemadam api. Garis padat–cair miring ke kanan karena CO₂ padat lebih rapat daripada cairannya.](fig/b08-co2.png){width=80%}

Perbedaan pertama: **titik tripel CO₂ terletak pada 5,18 bar**, jauh di atas tekanan udara. Garis 1 atm karenanya melewati diagram di bawah titik tripel, tidak pernah menyentuh daerah cair, dan hanya memotong garis padat–gas pada −78,5 °C (194,7 K). Inilah sebabnya es kering menyublim. CO₂ cair hanya ada di atas 5,18 bar.

Perbedaan kedua: **garis padat–cair miring ke kanan**, seperti kebanyakan zat. CO₂ padat lebih rapat daripada cairannya dan tenggelam di dalamnya. Tekanan menaikkan titik leleh CO₂.

Titik kritisnya, 31,0 °C dan 73,8 bar, sangat dekat dengan suhu kamar. Pada 25 °C, CO₂ di dalam tabung tertutup berupa cairan yang setimbang dengan uapnya pada tekanan 64 bar. Selama masih ada cairan di dalam tabung, tekanannya tetap 64 bar, berapa pun banyaknya cairan yang tersisa. Akibat praktisnya: manometer pada tabung CO₂ **tidak** menunjukkan isi tabung. Petugas pemadam api dan pengelola laboratorium menimbang tabung untuk mengetahui sisanya.

::: {.contoh}
**Contoh 8.16 · Membaca diagram fasa CO₂**

Dari titik-titik pada Gambar 8.6: titik tripel (216,55 K; 5,18 bar), titik kritis (304,13 K; 73,8 bar), dan titik sublimasi pada 1 atm (194,65 K), taksir (a) $\Delta_\text{vap}H$ CO₂ dari dua titik ujung garis cair–gas; (b) $\Delta_\text{fus}H$ di titik tripel, dengan $\Delta_\text{sub}H = 26{,}1$ kJ mol⁻¹ (Contoh 8.13).

**Penyelesaian.** (a) Dari (8.5):
$$
\Delta_\text{vap}H = \frac{R\ln(73{,}8/5{,}18)}{1/216{,}55 - 1/304{,}13} = \frac{(8{,}314)(2{,}657)}{1{,}330 \times 10^{-3}}\ \text{J mol}^{-1} = 16{,}6\ \text{kJ mol}^{-1} .
$$
(b) Dari (8.7): $\Delta_\text{fus}H = 26{,}1 - 16{,}6 = 9{,}5$ kJ mol⁻¹.

**Memahami hasil.** Nilai terukur $\Delta_\text{fus}H$ adalah 9,0 kJ mol⁻¹. Hasil (a) sebenarnya adalah rata-rata yang kurang tepat, karena entalpi penguapan menuju nol di titik kritis dan uap CO₂ pada puluhan bar jauh dari ideal. Tetapi gabungan tiga titik saja pada diagram fasa sudah memberi ketiga entalpi transisi dengan ketelitian sekitar 5%.
:::

Mengapa titik tripel CO₂ begitu tinggi, sedangkan titik tripel air sangat rendah? Molekul CO₂ hanya diikat oleh gaya dispersi yang lemah, sehingga ia mudah lepas dari padatan, dan tekanan uap padatnya sudah 1 atm pada −78 °C. Cairan CO₂ baru menjadi lebih stabil daripada padatan pada suhu yang lebih tinggi, ketika tekanan uapnya sudah 5 bar. Untuk air, ikatan hidrogen menahan molekul dengan kuat, sehingga tekanan uap es pada titik lelehnya hanya 0,6 kPa.

::: {.terapan}
**CO₂ superkritis sebagai pelarut hijau.** Titik kritis CO₂ yang rendah membuatnya mudah dibawa ke daerah superkritis (subbab 2.10). Di sana, kemampuannya melarutkan dapat diatur dengan tekanan: sedikit menaikkan tekanan menaikkan rapatannya dan melarutkan lebih banyak zat. Kafein diekstraksi dari biji kopi dengan CO₂ superkritis pada sekitar 300 bar; minyak atsiri dari rempah-rempah dan hop diekstraksi dengan cara yang sama. Setelah ekstraksi, tekanan diturunkan, CO₂ kembali menjadi gas dan pergi tanpa meninggalkan sisa pelarut. Bagi industri pangan dan farmasi, keunggulan ini sangat berarti: tidak ada pelarut organik beracun yang harus dihilangkan dari produk.
:::

::: {.kuis}
**Kuis cepat 8.6** Bila sepotong es kering dimasukkan ke dalam botol plastik kecil yang tertutup rapat, apa yang akan terjadi? Mengapa tindakan ini berbahaya?
:::


## 8.7 Titik tripel dan titik kritis

Dua titik pada setiap diagram fasa layak dibahas tersendiri.

**Titik tripel** adalah satu-satunya suhu dan tekanan tempat tiga fasa setimbang bersama. Karena syarat (8.2) kini harus dipenuhi oleh tiga pasang fasa sekaligus, $\mu(s) = \mu(l) = \mu(g)$, kita mempunyai dua persamaan dengan dua variabel, yang biasanya hanya mempunyai satu penyelesaian. Titik tripel adalah sifat zat, bukan hasil pilihan peneliti: ia tidak dapat digeser oleh apa pun. Karena itu titik tripel air menjadi patokan yang sangat teliti. Dari 1954 sampai 2019, kelvin **didefinisikan** dengan menetapkan suhu titik tripel air tepat 273,16 K. Sejak 2019, kelvin didefinisikan melalui tetapan Boltzmann, tetapi titik tripel air tetap dipakai untuk menera termometer di seluruh dunia, dengan sel kaca kecil berisi air murni.

Titik tripel juga mengikat ketiga garis secara termodinamika. Di titik itu ketiga fasa berada pada *T* dan *p* yang sama, sehingga hubungan (8.7) berlaku tepat, dan kemiringan ketiga garis tidak bebas satu sama lain.

::: {.contoh}
**Contoh 8.17 · Kemiringan garis di titik tripel air**

Hitung kemiringan garis cair–gas dan garis padat–gas di titik tripel air (273,16 K; 611,657 Pa), dengan $\Delta_\text{vap}H = 45{,}05$ dan $\Delta_\text{sub}H = 51{,}06$ kJ mol⁻¹. Bandingkan dengan garis padat–cair.

**Penyelesaian.** Dari Clausius–Clapeyron dalam bentuk $dp/dT = p\,\Delta H/RT^2$:
$$
\text{cair–gas: } \frac{(611{,}657)(45\,050)}{(8{,}314)(273{,}16)^2} = 44{,}4\ \text{Pa K}^{-1} , \qquad \text{padat–gas: } \frac{(611{,}657)(51\,060)}{(8{,}314)(273{,}16)^2} = 50{,}3\ \text{Pa K}^{-1} .
$$
Garis padat–cair: $-1{,}35 \times 10^7$ Pa K⁻¹ (Contoh 8.5).

**Memahami hasil.** Garis padat–gas 13% lebih curam daripada garis cair–gas, tepat perbandingan $\Delta_\text{sub}H/\Delta_\text{vap}H$. Selisihnya kecil, sehingga pada Gambar 8.5 kedua garis tampak hampir menyambung. Garis padat–cair, sebaliknya, sekitar tiga ratus ribu kali lebih curam: pada skala gambar ia tegak lurus.
:::

**Titik kritis** adalah ujung garis cair–gas. Kita sudah bertemu dengannya di Bab 2 dari sudut pandang persamaan keadaan: di sana titik kritis adalah titik belok isoterm van der Waals, dengan $T_\text{c} = 8a/27Rb$. Untuk CO₂, rumus itu memberi 304 K, sangat dekat dengan nilai terukur. Kini kita melihatnya dari sudut pandang kesetimbangan fasa.

Bayangkan memanaskan air di dalam tabung kaca tebal yang tertutup, sehingga cairan dan uapnya selalu setimbang. Ketika suhu naik, cairan memuai dan rapatannya turun; tekanan uap naik dan rapatan uap naik. Kedua rapatan bergerak saling mendekati (Gambar 8.7). Entalpi penguapan juga mengecil, karena makin sedikit perbedaan antara molekul di cairan dan di uap. Pada suhu kritis, kedua rapatan menjadi sama, $\Delta_\text{vap}H$ menjadi nol, dan **meniskus**, batas antara cairan dan uap, lenyap. Tepat sebelum itu, isi tabung tampak keruh berkilau seperti susu, gejala yang disebut **opalesensi kritis**: rapatan berfluktuasi pada skala yang sebanding dengan panjang gelombang cahaya, sehingga cahaya dihamburkan kuat.

Di atas titik kritis hanya ada satu fasa fluida. Karena garis cair–gas berakhir, kita dapat mengubah cairan menjadi gas **tanpa pernah mendidih**: panaskan cairan pada tekanan tinggi sampai di atas suhu kritis, turunkan tekanan, lalu dinginkan. Perjalanan memutari titik kritis ini tidak pernah memotong garis fasa, sehingga tidak ada saat ketika dua fasa terlihat bersama. Cairan dan gas, ternyata, bukan dua jenis keadaan yang secara mendasar berbeda; keduanya adalah dua ujung satu keadaan fluida yang sinambung.

![Gambar 8.7 Rapatan air cair dan uap air yang saling setimbang terhadap suhu (data IAPWS, dibulatkan; garis putus: perkiraan bentuk di dekat titik kritis). Kedua rapatan bertemu di titik kritis, 374 °C dan 322 kg m⁻³, tempat perbedaan cairan dan gas lenyap.](fig/b08-kritis.png){width=80%}

::: {.dalam}
**Lebih dalam: mengapa garis padat–cair tidak berakhir.** Garis cair–gas berakhir di titik kritis karena cairan dan gas berbeda hanya secara **kuantitatif**: keduanya tidak teratur, hanya rapatannya yang berbeda, dan perbedaan itu dapat dibuat menjadi nol secara bertahap. Padatan kristal dan cairan berbeda secara **kualitatif**: padatan mempunyai susunan berulang dengan simetri tertentu, sedangkan cairan tidak. Simetri tidak dapat berubah sedikit demi sedikit; ia ada atau tidak ada. Karena itu tidak ada jalan sinambung dari kristal ke cairan, dan garis padat–cair (sejauh yang diketahui) tidak mempunyai titik kritis. Argumen ini, yang dikemukakan Lev Landau, menghubungkan termodinamika dengan simetri dan menjadi dasar teori modern transisi fasa.
:::

::: {.kuis}
**Kuis cepat 8.7** Dapatkah gas CO₂ pada 40 °C dicairkan dengan menaikkan tekanannya saja? Bagaimana dengan gas CO₂ pada 20 °C?
:::


## 8.8 Aturan fasa Gibbs untuk satu komponen

Kita sudah melihat pola yang berulang. Di dalam daerah satu fasa, suhu dan tekanan dapat diubah dengan bebas tanpa munculnya fasa baru. Di garis dua fasa, hanya satu yang bebas: bila suhu dipilih, tekanan sudah ditentukan. Di titik tripel, tidak ada yang bebas. Banyaknya variabel intensif yang dapat diubah secara bebas tanpa mengubah banyaknya fasa disebut **derajat kebebasan**, *F*.

Josiah Willard Gibbs memberi rumus umumnya. Untuk satu komponen, penurunannya hanya memerlukan penghitungan. Keadaan sistem ditentukan oleh dua variabel intensif, *T* dan *p*. Setiap pasang fasa yang setimbang menambah satu persamaan pengikat (8.2). Bila ada *P* fasa, ada $P - 1$ persamaan semacam itu ($\mu_1 = \mu_2$, $\mu_2 = \mu_3$, dan seterusnya). Derajat kebebasan adalah banyaknya variabel dikurangi banyaknya pengikat:

$$
F = 2 - (P - 1) = 3 - P . \qquad \text{(8.8)}
$$

Bentuk umumnya, untuk *C* komponen, adalah

::: {.inti}
$$
F = C - P + 2 . \qquad \text{(8.9)}
$$
**Aturan fasa Gibbs.** *C* banyaknya komponen, *P* banyaknya fasa yang setimbang, *F* derajat kebebasan. Untuk zat murni, *C* = 1 dan *F* = 3 − *P*.
:::

Bentuk (8.9) akan kita turunkan dengan lengkap di Bab 11, ketika komposisi juga menjadi variabel. Untuk zat murni, ada tiga kemungkinan:

| Banyaknya fasa *P* | *F* = 3 − *P* | Pada diagram fasa | Contoh |
|---|---|---|---|
| 1 | 2 (*T* dan *p* bebas) | daerah | air cair pada 25 °C dan 1 atm |
| 2 | 1 (*T* atau *p*) | garis | air mendidih; tekanan menentukan suhu |
| 3 | 0 | titik | titik tripel |

Karena *F* tidak dapat negatif, **empat fasa satu zat murni tidak pernah dapat setimbang bersama**. Zat yang mempunyai banyak fasa, seperti air dengan berbagai bentuk es, mempunyai banyak titik tripel, tetapi tidak satu pun titik kuadrupel.

::: {.contoh}
**Contoh 8.18 · Derajat kebebasan**

Tentukan *F* untuk setiap sistem berikut, dan jelaskan arti fisisnya. (a) Uap air saja di dalam tabung. (b) Air mendidih di dalam panci presto. (c) Es, air, dan uap air dalam sel titik tripel. (d) Es Ih, es III, dan air cair yang setimbang.

**Penyelesaian.** (a) *P* = 1, *F* = 2. Suhu dan tekanan dapat diatur sendiri-sendiri (selama tetap di daerah gas).

(b) *P* = 2, *F* = 1. Begitu tekanan dalam panci ditetapkan oleh katupnya, suhu air sudah ditentukan, sekitar 120 °C untuk 2 bar. Kita tidak dapat menaikkan suhu air mendidih tanpa menaikkan tekanannya.

(c) *P* = 3, *F* = 0. Suhu dan tekanan sudah tertentu: 273,16 K dan 611,657 Pa.

(d) *P* = 3, *F* = 0. Kombinasi ini juga titik tripel, tetapi di tempat lain pada diagram fasa lengkap, pada sekitar 251 K dan 2100 bar.

**Memahami hasil.** Aturan fasa tidak memberi tahu **di mana** titik tripel berada; untuk itu diperlukan data μ setiap fasa. Ia hanya memberi tahu **berapa banyak** pilihan yang tersisa. Hasil (b) menjelaskan mengapa titik didih dapat dipakai sebagai termometer yang sangat stabil: selama tekanan dijaga, suhu air mendidih tidak dapat berubah.
:::

::: {.contoh}
**Contoh 8.19 · Diagram fasa belerang**

Belerang mempunyai empat fasa: padat rombik, padat monoklin, cair, dan gas. Rombik stabil pada suhu kamar dan berubah menjadi monoklin pada 95,5 °C pada 1 atm; monoklin meleleh pada 119 °C. (a) Berapa banyak fasa paling banyak yang dapat setimbang bersama? (b) Berapa banyak titik tripel yang mungkin? (c) Mengapa belerang rombik yang dipanaskan dengan cepat meleleh pada sekitar 113 °C?

**Penyelesaian.** (a) Tiga, karena *F* = 3 − *P* ≥ 0.

(b) Ada empat cara memilih tiga dari empat fasa, sehingga paling banyak empat titik tripel. Tiga di antaranya stabil (rombik–monoklin–gas, monoklin–cair–gas, dan rombik–monoklin–cair); yang keempat, rombik–cair–gas, bersifat metastabil, karena di dekatnya fasa monoklin selalu mempunyai μ lebih rendah.

(c) Perubahan rombik → monoklin di dalam padatan berlangsung lambat. Bila dipanaskan cepat, belerang rombik tetap rombik di atas 95,5 °C sebagai fasa metastabil, dan meleleh langsung ketika garis μ-nya memotong garis μ cairan, pada sekitar 113 °C.

**Memahami hasil.** Diagram fasa menunjukkan fasa yang **paling stabil**; kenyataan di laboratorium juga ditentukan oleh laju. Kombinasi aturan fasa dan pemahaman tentang keadaan metastabil inilah yang dipakai ahli metalurgi dan ahli farmasi ketika memilih bentuk kristal suatu logam atau obat: bentuk yang paling stabil belum tentu yang paling mudah dibuat atau yang paling cepat larut di dalam tubuh.
:::

::: {.kuis}
**Kuis cepat 8.8** Mengapa tidak mungkin ada suatu suhu dan tekanan tempat es, air cair, uap air, dan es III berada bersama dalam kesetimbangan?
:::


## 8.9 Klasifikasi transisi fasa

Semua perubahan fasa yang kita bahas sejauh ini mempunyai kalor laten: es menyerap 6,01 kJ mol⁻¹ saat mencair, air menyerap 40,7 kJ mol⁻¹ saat mendidih. Tetapi ada perubahan fasa yang terjadi **tanpa kalor laten sama sekali**. Besi kehilangan sifat magnetnya pada 1043 K (titik Curie) tanpa menyerap kalor pada satu suhu tertentu. Helium cair berubah menjadi superfluida pada 2,17 K, juga tanpa kalor laten, tetapi kapasitas kalornya melonjak tajam di sekitar suhu itu. Apakah keduanya termasuk "perubahan fasa" dalam arti yang sama dengan pendidihan? Pertanyaan itu dijawab dengan melihat **turunan** energi Gibbs.

### Klasifikasi Ehrenfest

Pada setiap transisi fasa, energi Gibbs molar kedua fasa sama di suhu transisi (subbab 8.2). Yang membedakan jenis transisi adalah perilaku turunannya. Dari subbab 7.5 kita tahu
$$
\left(\frac{\partial G_\text{m}}{\partial T}\right)_p = -S_\text{m}, \qquad \left(\frac{\partial G_\text{m}}{\partial p}\right)_T = V_\text{m} .
$$
Paul Ehrenfest (1933) menggolongkan transisi menurut turunan **pertama** yang melompat:

* Pada **transisi orde pertama**, turunan pertama *G* tidak kontinu: entropi dan volume melompat di suhu transisi. Lompatan entropi berarti ada kalor laten, $\Delta_\text{trs}H = T_\text{trs}\Delta_\text{trs}S$. Pelelehan, pendidihan, penyubliman, dan sebagian besar perubahan bentuk kristal termasuk di sini.
* Pada **transisi orde kedua**, turunan pertama kontinu, sehingga tidak ada kalor laten dan tidak ada lompatan volume, tetapi turunan **kedua** melompat. Turunan kedua *G* terhadap suhu adalah $-(\partial S/\partial T)_p = -C_p/T$, jadi yang melompat adalah kapasitas kalor (juga koefisien muai dan kompresibilitas).

Gambar 8.8 memperlihatkan perbedaan itu. Pada transisi orde pertama, kurva *G* patah: kemiringannya berubah mendadak. Akibatnya *S* melompat, dan kapasitas kalor pada suhu transisi tak hingga, karena kalor dapat masuk tanpa menaikkan suhu sampai seluruh zat berubah fasa. Pada transisi orde kedua, kurva *G* tetap mulus dan hanya kelengkungannya yang berubah; *S* hanya menekuk, dan *C*$_p$ yang melompat.

![Gambar 8.8 Klasifikasi Ehrenfest (skematis). Atas: transisi orde pertama; *G* patah, *S* melompat (kalor laten), *C*$_p$ tak hingga di suhu transisi. Bawah: transisi orde kedua; *G* dan *S* kontinu, *C*$_p$ melompat.](fig/b08-orde.png){width=86%}

Mengapa persamaan Clapeyron tidak berlaku untuk transisi orde kedua? Persamaan (8.4) adalah $dp/dT = \Delta_\text{trs}S/\Delta_\text{trs}V$. Pada transisi orde kedua, pembilang dan penyebutnya sama-sama nol, sehingga persamaan itu tidak memberi informasi. Ehrenfest menurunkan pengganti yang memakai lompatan turunan kedua, $dp/dT = \Delta C_p/(TV\Delta\alpha)$, tetapi bentuk ini jarang dipakai, karena transisi orde kedua yang "bersih" hampir tidak ada di alam.

### Transisi λ

Kebanyakan transisi tanpa kalor laten di alam tidak berupa lompatan *C*$_p$ yang rapi seperti Gambar 8.8, melainkan **puncak** *C*$_p$ yang naik tajam menuju tak hingga dari kedua sisi. Bentuk kurvanya mirip huruf Yunani λ, sehingga disebut **transisi λ**. Contohnya:

* helium-4 cair menjadi superfluida pada 2,17 K;
* besi kehilangan feromagnetisme pada titik Curie, 1043 K;
* kuningan β (CuZn) berubah dari kristal teratur (Cu dan Zn bergantian di kisi) menjadi tak teratur di sekitar 740 K.

Semua transisi λ mempunyai ciri yang sama: suatu **keteraturan** (penjajaran spin magnet, susunan atom yang bergantian) tidak hilang sekaligus pada satu suhu, tetapi berkurang sedikit demi sedikit ketika suhu naik, lalu lenyap tepat di suhu transisi. Karena keteraturan itu hilang secara bertahap, tidak ada kalor laten; tetapi tepat sebelum suhu transisi, sedikit kenaikan suhu menghancurkan banyak keteraturan, sehingga zat menyerap banyak kalor per kelvin, dan *C*$_p$ memuncak.

::: {.contoh}
**Contoh 8.20 · Menggolongkan transisi dari data**

Golongkan transisi berikut menurut Ehrenfest: (a) es → air pada 0 °C, Δ*H* = 6,01 kJ mol⁻¹; (b) belerang rombik → monoklin pada 95,5 °C, Δ*H* = 0,40 kJ mol⁻¹; (c) besi feromagnetik → paramagnetik pada 1043 K, tanpa kalor laten dan volume tidak melompat, tetapi *C*$_p$ memuncak; (d) helium I → helium II pada 2,17 K, tanpa kalor laten.

**Penyelesaian.** (a) dan (b) mempunyai kalor laten, jadi entropi melompat: transisi orde pertama. Kalor laten belerang kecil karena kedua bentuk padat itu hampir sama teraturnya, tetapi besarnya tidak penting; yang penting ia tidak nol. (c) dan (d) tidak mempunyai kalor laten maupun lompatan volume, tetapi *C*$_p$ memuncak: transisi λ, yang dalam klasifikasi Ehrenfest paling dekat dengan orde kedua.

**Memahami hasil.** Ukuran kalor laten tidak menentukan golongan transisi. Ujiannya hanya satu: apakah ada lompatan entropi atau volume. Dalam praktik, kalorimeter pemindaian (DSC) membedakan keduanya dengan mudah. Transisi orde pertama muncul sebagai puncak yang luasnya sama dengan kalor laten, sedangkan transisi λ muncul sebagai lonjakan garis dasar *C*$_p$ tanpa luas tambahan yang jelas.
:::

::: {.contoh}
**Contoh 8.21 · Lompatan turunan pertama pada pelelehan es**

Pada 0 °C dan 1 atm, rapatan es 0,9167 g cm⁻³ dan rapatan air 0,9998 g cm⁻³. Hitung lompatan volume molar dan entropi molar saat es mencair, lalu pakai keduanya untuk menghitung kemiringan garis padat–cair air.

**Penyelesaian.** $V_\text{m}(\text{es}) = 18{,}015/0{,}9167 = 19{,}65$ cm³ mol⁻¹ dan $V_\text{m}(\text{air}) = 18{,}015/0{,}9998 = 18{,}02$ cm³ mol⁻¹, sehingga $\Delta_\text{fus}V = -1{,}63$ cm³ mol⁻¹. Lompatan entropinya $\Delta_\text{fus}S = 6010/273{,}15 = 22{,}0$ J K⁻¹ mol⁻¹. Dari persamaan Clapeyron,
$$
\frac{dp}{dT} = \frac{\Delta_\text{fus}S}{\Delta_\text{fus}V} = \frac{22{,}0\ \text{J K}^{-1}\,\text{mol}^{-1}}{-1{,}63 \times 10^{-6}\ \text{m}^3\,\text{mol}^{-1}} = -1{,}35 \times 10^{7}\ \text{Pa K}^{-1} = -135\ \text{bar K}^{-1} .
$$

**Memahami hasil.** Kedua lompatan itu adalah lompatan turunan pertama *G*, tanda transisi orde pertama. Perbandingannya memberi kemiringan garis fasa, dan tanda negatifnya menjelaskan mengapa garis padat–cair air condong ke kiri (Gambar 8.5). Hitungan ini sama dengan Contoh 8.5, tetapi kini terlihat sebagai akibat klasifikasi Ehrenfest: persamaan Clapeyron hanya bermakna karena kedua lompatan itu tidak nol.
:::

::: {.kuis}
**Kuis cepat 8.9** Pada titik kritis air, entalpi penguapan menjadi nol. Apakah itu berarti titik kritis adalah transisi orde kedua? Jelaskan dengan perilaku *S* dan *V* di sekitar titik kritis.
:::

### Menuju bab berikutnya

Seluruh bab ini dibangun dari satu syarat sederhana: dua fasa setimbang bila potensial kimianya sama. Dari syarat itu kita memperoleh persamaan Clapeyron, Clausius–Clapeyron, bentuk diagram fasa air dan CO₂, dan aturan fasa. Tetapi kita hanya membahas zat murni, tempat potensial kimia sama dengan energi Gibbs molar.

Di dunia nyata, kimiawan hampir selalu bekerja dengan campuran: larutan garam, campuran pelarut, udara. Bagaimana potensial kimia satu zat berubah bila zat lain dicampurkan ke dalamnya? Bab 9 menjawab pertanyaan itu dengan memperkenalkan besaran molar parsial dan potensial kimia dalam campuran. Dengan alat itu, Bab 10 akan menjelaskan mengapa air laut membeku di bawah 0 °C, mengapa garam di jalan bersalju mencairkan es, dan mengapa sel darah merah pecah di dalam air murni.

