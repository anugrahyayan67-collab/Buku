<!-- PEMBUKA Bab 2 Edisi 1 -->
# Bab 2 Gas Nyata

Di dinding laboratorium biasanya tergantung dua jenis tabung bertekanan: tabung pemadam api berisi karbon dioksida dan tabung oksigen. Keduanya terbuat dari baja tebal dan keduanya disimpan pada suhu ruang yang sama. Bila diguncang, tabung CO₂ berbunyi kecipak: di dalamnya ada **cairan**, dan tekanannya sekitar 64 bar. Tabung oksigen tidak berbunyi apa-apa, padahal tekanannya jauh lebih tinggi, sampai 150 bar atau lebih: isinya tetap **gas**. Mengapa CO₂ mencair pada 64 bar, sedangkan oksigen tetap gas walaupun ditekan dua kali lebih kuat? Dan mengapa mulut tabung pemadam CO₂ diselimuti bunga es setiap kali disemprotkan?

Persamaan gas ideal dari Bab 1 tidak dapat menjawab pertanyaan-pertanyaan ini. Menurut persamaan itu, gas dapat ditekan sekuat apa pun tanpa pernah mencair, dan gas yang memuai tanpa melakukan kerja tidak berubah suhunya. Kedua ramalan itu salah untuk gas nyata. Penyebabnya adalah dua hal yang sengaja diabaikan oleh model gas ideal: molekul mempunyai **ukuran**, dan molekul saling **menarik**.

Bab ini memasukkan kedua efek itu satu per satu. Kita mulai dengan mengukur seberapa jauh gas nyata menyimpang dari gas ideal, lalu mencari asal penyimpangan itu pada gaya antarmolekul. Dari sana kita membangun persamaan van der Waals, persamaan sederhana yang secara mengejutkan mampu menjelaskan pencairan gas, titik kritis, dan bahkan hubungan antara sifat gas-gas yang berbeda. Bab ditutup dengan dua penerapan penting: pendinginan gas karena pemuaian, yang dipakai untuk mencairkan udara, dan fluida superkritis, pelarut "hijau" yang dipakai untuk menghilangkan kafein dari kopi.

::: {.strategi}
**Pertanyaan pembuka**

1. Bagaimana kita mengukur seberapa "tidak ideal" suatu gas?
2. Mengapa pada tekanan sedang gas nyata lebih mudah dimampatkan daripada gas ideal, tetapi pada tekanan sangat tinggi justru lebih sukar?
3. Apa arti fisis kedua tetapan *a* dan *b* dalam persamaan van der Waals?
4. Mengapa ada suhu yang di atasnya suatu gas tidak dapat dicairkan, setinggi apa pun tekanannya?
5. Mengapa gas yang berbeda-beda ternyata berperilaku sama bila suhu dan tekanannya dinyatakan sebagai pecahan dari nilai kritisnya?
6. Mengapa kebanyakan gas mendingin ketika memuai melalui katup, tetapi helium dan hidrogen pada suhu kamar justru memanas?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Menghitung dan menafsirkan faktor kompresi *Z*.
2. Menjelaskan bentuk potensial Lennard-Jones dan menghubungkannya dengan penyimpangan gas dari perilaku ideal.
3. Memakai persamaan van der Waals untuk menghitung tekanan, volume molar, dan jumlah zat gas nyata.
4. Menafsirkan isoterm gas nyata, daerah dua fasa, dan titik kritis.
5. Menurunkan tetapan kritis dari tetapan van der Waals dan sebaliknya.
6. Memakai variabel tereduksi dan hukum keadaan sehubungan.
7. Menghitung faktor kompresi dari koefisien virial kedua dan menentukan suhu Boyle.
8. Menjelaskan efek Joule–Thomson dan suhu inversi, serta sifat dan pemakaian fluida superkritis.
:::

::: {.mat}
**Prasyarat**

Dari Bab 1: persamaan gas ideal (subbab 1.5), teori kinetik (subbab 1.7), dan penampang lintang tumbukan (subbab 1.10). Dari matematika: turunan pertama dan kedua, serta akar persamaan pangkat tiga (diselesaikan dengan Python).
:::


## 2.1 Penyimpangan dari gas ideal: faktor kompresi

Sebelum menjelaskan penyimpangan, kita perlu cara untuk mengukurnya. Cara yang paling langsung adalah membandingkan volume molar gas nyata dengan volume molar yang diramalkan persamaan gas ideal pada suhu dan tekanan yang sama. Perbandingan itu disebut **faktor kompresi**:

$$
Z = \frac{V_\text{m}}{V_\text{m}^\circ} = \frac{pV_\text{m}}{RT} , \qquad \text{(2.1)}
$$

dengan $V_\text{m}^\circ = RT/p$ volume molar gas ideal. Untuk gas ideal, $Z = 1$ pada semua kondisi. Untuk gas nyata, *Z* memberi tahu kita ke arah mana gas itu menyimpang:

* $Z < 1$: gas menempati volume **lebih kecil** daripada gas ideal. Ia lebih mudah dimampatkan, seolah-olah molekul-molekulnya saling menarik dan membantu mendekatkan diri.
* $Z > 1$: gas menempati volume **lebih besar**. Ia lebih sukar dimampatkan, seolah-olah molekul-molekulnya saling mendorong menjauh.

Gambar 2.1 menunjukkan bagaimana *Z* berubah dengan tekanan untuk beberapa gas. Pada tekanan mendekati nol, semua kurva berawal di $Z = 1$: molekul-molekul sangat berjauhan sehingga tidak saling memengaruhi, dan semua gas berperilaku ideal. Dengan bertambahnya tekanan, gas-gas mulai berbeda. Helium dan hidrogen langsung naik di atas 1. Nitrogen turun sedikit, lalu naik. Metana dan terutama CO₂ turun jauh di bawah 1 sebelum akhirnya naik juga. Pada tekanan yang sangat tinggi, **semua** gas berakhir dengan $Z > 1$.

![Gambar 2.1 Faktor kompresi beberapa gas sebagai fungsi tekanan pada 350 K, dihitung dengan persamaan van der Waals (subbab 2.3). Semua gas berperilaku ideal pada tekanan rendah. Gas yang molekulnya saling menarik kuat (CO₂, CH₄) mula-mula lebih mudah dimampatkan; pada tekanan tinggi semua gas lebih sukar dimampatkan daripada gas ideal.](fig/b02-kompresi.png){width=76%}

Pola ini menunjukkan bahwa ada **dua** pengaruh yang bekerja berlawanan. Pengaruh pertama menurunkan *Z* dan paling terasa pada tekanan sedang. Pengaruh kedua menaikkan *Z* dan selalu menang pada tekanan tinggi. Mencari tahu kedua pengaruh itu adalah pokok subbab berikutnya.

::: {.contoh}
**Contoh 2.1 · Menghitung faktor kompresi dari data**

Pada 300 K, satu mol CO₂ yang dikurung dalam wadah 0,500 L terukur bertekanan 40,0 bar. (a) Hitung *Z*. (b) Berapa tekanan yang diramalkan persamaan gas ideal, dan berapa persen kesalahannya?

**Penyelesaian.** (a) Dengan $R = 0{,}083\,14$ L bar K⁻¹ mol⁻¹:
$$
Z = \frac{(40{,}0\ \text{bar})(0{,}500\ \text{L mol}^{-1})}{(0{,}083\,14\ \text{L bar K}^{-1}\text{mol}^{-1})(300\ \text{K})} = 0{,}802 .
$$
(b) Gas ideal: $p = RT/V_\text{m} = 49{,}9$ bar, 25% terlalu tinggi.

**Memahami hasil.** Nilai $Z = 0{,}80$ berarti CO₂ dalam keadaan ini menempati volume 20% lebih kecil daripada gas ideal pada tekanan yang sama, atau, setara dengan itu, memberikan tekanan 20% lebih kecil pada volume yang sama. Kesalahan 25% jelas terlalu besar untuk perhitungan teknik, misalnya merancang tabung atau pipa gas.
:::

::: {.kuis}
**Kuis cepat 2.1** Untuk suatu gas, $Z = 1{,}10$ pada kondisi tertentu. Apakah volume molarnya lebih besar atau lebih kecil daripada gas ideal pada suhu dan tekanan yang sama? Berapa persen?
:::


## 2.2 Gaya antarmolekul dan potensial Lennard-Jones

Mengapa molekul saling menarik? Molekul netral pun mempunyai awan elektron yang selalu bergoyang. Pada suatu saat, awan itu sedikit lebih banyak di satu sisi daripada sisi lain, sehingga molekul menjadi dipol sesaat. Dipol sesaat ini menginduksi dipol pada molekul tetangganya, dan keduanya saling menarik. Tarikan ini, yang disebut **gaya dispersi London**, ada di antara semua molekul, bahkan antara atom gas mulia. Pada molekul yang polar, misalnya NH₃ dan H₂O, tarikan antardipol permanen dan ikatan hidrogen menambah kekuatannya.

Mengapa molekul juga saling menolak? Bila dua molekul didekatkan terlalu rapat, awan elektron mereka mulai bertumpang tindih. Asas larangan Pauli melarang elektron-elektron itu menempati ruang yang sama, sehingga energi naik dengan tajam. Akibatnya, molekul berperilaku seperti bola keras yang tidak dapat ditembus: inilah asal **ukuran** molekul.

Kedua pengaruh itu digabungkan dalam satu kurva energi potensial sebagai fungsi jarak antarmolekul *r*. Bentuk yang paling sering dipakai adalah **potensial Lennard-Jones**:

$$
V(r) = 4\varepsilon\left[\left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^6\right] . \qquad \text{(2.2)}
$$

Suku $r^{-6}$ bertanda negatif adalah tarikan dispersi, yang melemah perlahan dengan jarak. Suku $r^{-12}$ adalah tolakan, yang lemah pada jarak jauh tetapi naik sangat curam pada jarak dekat. Dua parameter menentukan seluruh kurva: σ adalah jarak tempat energi potensial nol, kira-kira diameter molekul, dan ε adalah kedalaman sumur, ukuran kekuatan tarikan (Gambar 2.2).

![Gambar 2.2 Potensial Lennard-Jones untuk sepasang atom argon (σ = 0,3405 nm, ε = 1,00 kJ mol⁻¹). Pada jarak jauh atom-atom saling menarik; pada jarak lebih kecil dari σ mereka saling menolak dengan kuat. Energi terendah tercapai pada $r = 2^{1/6}\sigma$.](fig/b02-lj.png){width=68%}

Sekarang pola Gambar 2.1 dapat dipahami. Pada tekanan sedang, molekul-molekul rata-rata berada di daerah tarikan, cukup dekat untuk saling merasakan, tetapi jarang sampai bertabrakan keras. Tarikan membuat gas lebih mudah dimampatkan, dan $Z < 1$. Pada tekanan tinggi, molekul-molekul terdesak sampai ke daerah tolakan, sehingga ukuran molekul yang terbatas menjadi penentu, dan $Z > 1$. Gas yang tarikannya kuat (ε besar), seperti CO₂, menunjukkan cekungan yang dalam. Gas yang tarikannya sangat lemah, seperti helium, praktis hanya merasakan tolakan, sehingga *Z* langsung naik.

::: {.awas}
***Z* < 1 tidak berarti molekulnya mengecil.** Ukuran molekul CO₂ pada 40 bar sama dengan ukurannya pada 1 bar. Yang berubah adalah peran tarikan. Molekul yang sedang menuju dinding ditarik ke belakang oleh tetangganya, sehingga tumbukannya lebih lemah, dan pada volume yang sama tekanannya lebih kecil. Sebaliknya, *Z* > 1 tidak berarti molekul saling mendorong dari jauh. Artinya, sebagian ruang di dalam wadah sudah ditempati molekul itu sendiri, sehingga ruang geraknya lebih sempit daripada *V*. Kedua gagasan ini akan menjadi tetapan *a* dan *b* di subbab 2.3.
:::

::: {.contoh}
**Contoh 2.2 · Seberapa kuat tarikan antaratom argon?**

Untuk argon, $\sigma = 0{,}3405$ nm dan $\varepsilon/k = 119{,}8$ K. (a) Pada jarak berapa energi potensialnya minimum? (b) Nyatakan ε dalam kJ mol⁻¹ dan bandingkan dengan *RT* pada 298 K dan pada titik didih argon, 87,3 K.

**Penyelesaian.** (a) Turunan (2.2) terhadap *r* sama dengan nol bila $(\sigma/r)^6 = \tfrac12$, yaitu $r_\text{min} = 2^{1/6}\sigma = 1{,}122 \times 0{,}3405$ nm $= 0{,}382$ nm.

(b) $\varepsilon = (119{,}8\ \text{K})R = (119{,}8)(8{,}314)$ J mol⁻¹ $= 1{,}00$ kJ mol⁻¹. Pada 298 K, $RT = 2{,}48$ kJ mol⁻¹; pada 87,3 K, $RT = 0{,}73$ kJ mol⁻¹.

**Memahami hasil.** Pada suhu kamar, energi gerak molekul (sebanding dengan *RT*) dua setengah kali kedalaman sumur, sehingga tarikan tidak mampu menahan atom-atom bersama: argon adalah gas. Ketika suhu turun sampai *RT* lebih kecil daripada ε, tarikan mulai menang dan argon mencair. Perbandingan ε dengan *RT* adalah ukuran kasar yang sangat berguna untuk menebak apakah suatu zat berupa gas atau cairan.
:::

::: {.kuis}
**Kuis cepat 2.2** Urutkan menurut kedalaman cekungan *Z* yang diharapkan: He, N₂, CO₂. Jelaskan dengan gaya antarmolekul.
:::


## 2.3 Persamaan van der Waals

Kita sudah tahu apa yang perlu diperbaiki dari persamaan gas ideal: molekul mempunyai ukuran, dan molekul saling menarik. Pada 1873, Johannes Diderik van der Waals memasukkan kedua efek itu ke dalam persamaan gas ideal dengan dua koreksi yang sangat sederhana. Mari kita bangun keduanya satu per satu.

**Koreksi ukuran.** Karena molekul tidak dapat saling menembus, setiap molekul tidak bebas bergerak di seluruh volume wadah *V*. Sebagian volume itu "dipesan" oleh molekul-molekul lain. Bila setiap mol molekul memesan volume *b*, maka ruang yang benar-benar tersedia untuk gerak adalah $V - nb$, dan persamaan gas ideal menjadi

$$
p = \frac{nRT}{V - nb} .
$$

Koreksi ini menaikkan tekanan: ruang gerak yang lebih sempit membuat molekul menumbuk dinding lebih sering. Inilah pengaruh yang membuat $Z > 1$ pada tekanan tinggi.

**Koreksi tarikan.** Molekul yang hendak menumbuk dinding ditarik ke belakang oleh tetangga-tetangganya di dalam gas, sehingga ia menumbuk dengan kurang keras. Akibatnya tekanan **berkurang**. Seberapa banyak? Pengurangan itu sebanding dengan dua hal: banyaknya molekul yang menumbuk dinding, yang sebanding dengan konsentrasi *n*/*V*, dan kuatnya tarikan pada setiap molekul itu, yang juga sebanding dengan banyaknya tetangga yang menarik, *n*/*V*. Hasil kali keduanya sebanding dengan $(n/V)^2$. Menyebut tetapan kesebandingannya *a*, kita memperoleh

::: {.inti}
$$
p = \frac{nRT}{V - nb} - a\frac{n^2}{V^2} \qquad \text{atau} \qquad \left(p + \frac{a}{V_\text{m}^2}\right)(V_\text{m} - b) = RT \qquad \text{(2.3)}
$$
**Persamaan van der Waals.** Tetapan *a* mengukur kekuatan tarikan antarmolekul; tetapan *b* mengukur volume molekul itu sendiri.
:::

Tetapan *a* dan *b* adalah sifat masing-masing gas dan ditentukan dari percobaan (Tabel 2.1). Pola nilainya sesuai dengan dugaan dari gaya antarmolekul: *a* kecil untuk helium dan hidrogen yang tarikannya lemah, dan besar untuk molekul polar seperti NH₃ dan H₂O; *b* naik dengan ukuran molekul.

| Gas | *a* (L² bar mol⁻²) | *b* (L mol⁻¹) |
|---|---|---|
| He | 0,0346 | 0,0238 |
| H₂ | 0,2476 | 0,0266 |
| N₂ | 1,370 | 0,0387 |
| O₂ | 1,382 | 0,0319 |
| Ar | 1,355 | 0,0320 |
| CH₄ | 2,283 | 0,0428 |
| CO₂ | 3,640 | 0,0427 |
| NH₃ | 4,225 | 0,0371 |
| H₂O | 5,536 | 0,0305 |

Tabel 2.1 Tetapan van der Waals beberapa gas.

::: {.contoh}
**Contoh 2.3 · Empat gas dalam wadah yang sama**

Satu mol gas dikurung dalam wadah 0,500 L pada 300 K. Hitung tekanannya menurut persamaan gas ideal dan menurut persamaan van der Waals untuk He, N₂, CH₄, dan CO₂.

**Penyelesaian.** Gas ideal: $p = RT/V_\text{m} = (0{,}083\,14)(300)/0{,}500 = 49{,}9$ bar untuk semua gas. Untuk CO₂, dengan (2.3):
$$
p = \frac{(0{,}083\,14)(300)}{0{,}500 - 0{,}0427} - \frac{3{,}640}{(0{,}500)^2} = 54{,}5 - 14{,}6 = 40{,}0\ \text{bar} .
$$
Dengan cara yang sama: He 52,2 bar; N₂ 48,6 bar; CH₄ 45,4 bar.

**Memahami hasil.** Suku pertama (koreksi ukuran) selalu menaikkan tekanan sedikit di atas 49,9 bar. Suku kedua (tarikan) menurunkannya. Untuk helium, tarikannya begitu lemah sehingga koreksi ukuran menang dan $p$ lebih besar daripada gas ideal. Untuk CO₂, tarikan menang telak dan tekanannya 20% lebih rendah, cocok dengan Contoh 2.1. Urutan He > N₂ > CH₄ > CO₂ adalah urutan kekuatan tarikan antarmolekul.
:::

::: {.contoh}
**Contoh 2.4 · Berapa banyak metana dalam tabung CNG?**

Tabung gas alam terkompresi (CNG) bervolume 50,0 L diisi metana sampai 200 bar pada 25 °C. Berapa kilogram metana di dalamnya menurut (a) persamaan gas ideal, (b) persamaan van der Waals?

**Rencana.** Persamaan van der Waals tidak dapat diselesaikan langsung untuk $V_\text{m}$ karena berbentuk pangkat tiga. Kita mencari akarnya secara numerik, lalu $n = V/V_\text{m}$.

**Penyelesaian.** (a) $n = pV/RT = (200)(50{,}0)/[(0{,}083\,14)(298{,}15)] = 403$ mol, yaitu $403 \times 16{,}04$ g $= 6{,}47$ kg.

(b) Mengalikan (2.3) dengan $V_\text{m}^2$ menghasilkan persamaan pangkat tiga
$$
pV_\text{m}^3 - (pb + RT)V_\text{m}^2 + aV_\text{m} - ab = 0 .
$$
Akarnya dihitung dengan Python:
```python
import numpy as np
R, T, p = 0.08314, 298.15, 200.0
a, b = 2.283, 0.04278                  # CH4
print(np.roots([p, -(p*b + R*T), a, -a*b]))   # V_m = 0.1017 L/mol
```
Dengan $V_\text{m} = 0{,}1017$ L mol⁻¹, $n = 50{,}0/0{,}1017 = 492$ mol, atau 7,89 kg.

**Memahami hasil.** Tabung itu memuat 22% lebih banyak metana daripada ramalan gas ideal, karena tarikan antarmolekul "membantu" memampatkan gas ($Z = 403/492 = 0{,}82$). Perancang tabung dan stasiun pengisian harus memperhitungkan efek ini; perhitungan gas ideal akan meremehkan isi tabung hampir satu setengah kilogram.
:::

::: {.kuis}
**Kuis cepat 2.3** Dalam persamaan van der Waals, apa yang terjadi bila $a = 0$ dan $b = 0$? Bila hanya $a = 0$, apakah *Z* lebih besar atau lebih kecil dari 1?
:::


## 2.4 Isoterm gas nyata dan pencairan gas

Pada 1869, Thomas Andrews mengukur dengan teliti bagaimana volume karbon dioksida berubah ketika ditekan pada berbagai suhu tetap. Hasilnya menjadi salah satu percobaan paling penting dalam sejarah kimia fisika, karena untuk pertama kalinya memperlihatkan dengan jelas hubungan antara gas dan cairan.

Pada suhu tinggi, misalnya 50 °C, isoterm CO₂ mirip hiperbola Boyle, hanya sedikit melengkung. Pada suhu rendah, misalnya 20 °C, sesuatu yang baru terjadi. Mula-mula, ketika gas ditekan, volumenya berkurang dan tekanannya naik seperti biasa. Lalu, pada tekanan tertentu, tetes cairan pertama muncul. Sejak saat itu, menekan piston lebih jauh tidak menaikkan tekanan sama sekali: volume terus berkurang, tetapi yang terjadi hanyalah makin banyak gas berubah menjadi cairan. Isotermnya menjadi **garis mendatar**. Tekanan di sepanjang garis itu adalah **tekanan uap** cairan pada suhu tersebut. Baru setelah semua gas mencair, tekanan naik lagi, dan kali ini dengan sangat curam, karena cairan hampir tidak dapat dimampatkan.

Apa yang diramalkan persamaan van der Waals untuk keadaan ini? Gambar 2.3 menunjukkan isoterm van der Waals pada beberapa suhu. Pada suhu tinggi, kurvanya mirip isoterm Andrews. Pada suhu rendah, kurvanya membentuk **lengkungan** naik-turun, sesuatu yang tidak pernah teramati pada gas yang setimbang: di bagian tengah lengkungan, tekanan naik bila volume diperbesar, dan zat yang seperti itu akan langsung runtuh.

![Gambar 2.3 Isoterm van der Waals dalam variabel tereduksi (subbab 2.6). Di atas suhu kritis isotermnya mirip isoterm gas ideal. Di bawahnya muncul lengkungan; pada zat nyata, lengkungan itu diganti oleh garis mendatar pada tekanan uap, tempat gas dan cairan hidup berdampingan. Pada isoterm 0,85, garis putus-putus adalah konstruksi Maxwell: kedua luas berarsir sama besar, dan kedua ujung garis memberi volume molar cairan dan gas.](fig/b02-isoterm.png){width=76%}

Lengkungan itu bukan kegagalan persamaan, melainkan petunjuk. Maxwell menunjukkan cara mengganti lengkungan dengan garis mendatar yang sebenarnya. Garis itu ditarik pada tekanan yang membuat luas yang terpotong di atas garis sama dengan luas di bawahnya (**konstruksi Maxwell**; lihat isoterm 0,85 pada Gambar 2.3). Ujung kiri garis itu adalah volume molar cairan, ujung kanannya volume molar gas, dan tingginya adalah tekanan uap yang diramalkan persamaan van der Waals. Pada $T_\text{r} = 0{,}85$, tekanan uap itu $0{,}50\,p_\text{c}$.

Mengapa luasnya harus sama? Alasan lengkapnya memerlukan energi Gibbs, yang baru kita kenal di Bab 7. Gas dan cairan hanya dapat setimbang bila energi Gibbs molarnya sama (subbab 8.2), dan untuk isoterm van der Waals syarat itu ternyata setara dengan dua luas yang sama. Untuk sekarang, cukup dipegang gambarannya: pada suhu tertentu, tinggi garis mendatar itu adalah satu-satunya tekanan tempat gas dan cairan dapat hidup berdampingan. Persamaan van der Waals, yang dibangun dari gagasan tentang gas, ternyata juga mengandung cairan.

::: {.contoh}
**Contoh 2.5 · Tiga akar persamaan van der Waals**

Untuk CO₂ pada 280 K dan 50 bar, persamaan van der Waals mempunyai tiga akar nyata. (a) Hitung ketiganya. (b) Apa arti masing-masing? (c) Hitung massa jenis yang bersesuaian dengan akar terkecil dan terbesar.

**Penyelesaian.** (a) Dengan kode Contoh 2.4 (diganti $a = 3{,}640$, $b = 0{,}042\,67$, $T = 280$, $p = 50$): $V_\text{m} = 0{,}0823$; 0,1257; 0,3003 L mol⁻¹.

(b) Akar terbesar adalah volume molar **gas**, akar terkecil volume molar **cairan**. Akar tengah terletak di bagian lengkungan tempat tekanan naik bila volume bertambah; keadaan itu tidak stabil dan tidak pernah teramati.

(c) Cairan: $44{,}01/0{,}0823 = 535$ g L⁻¹. Gas: $44{,}01/0{,}300 = 147$ g L⁻¹.

**Memahami hasil.** Pada 280 K, kedua fasa memang dapat ada. Mana yang benar-benar terbentuk pada 50 bar ditentukan oleh tekanan uap: bila 50 bar di atas tekanan uap (seperti di sini; tekanan uap CO₂ pada 280 K sekitar 42 bar), zat itu berupa cairan. Pemilihan akar yang tepat adalah pekerjaan rutin dalam perangkat lunak teknik kimia.
:::

::: {.kuis}
**Kuis cepat 2.4** Mengapa tekanan tidak naik ketika gas yang sedang mencair ditekan lebih lanjut pada suhu tetap?
:::


## 2.5 Titik kritis dan tetapan kritis

Kembali ke percobaan Andrews. Makin tinggi suhunya, makin pendek garis mendatar pada isoterm. Pada 31,0 °C, garis itu menyusut menjadi satu titik saja. Di atas suhu itu, garis mendatar lenyap: gas dapat ditekan sekuat apa pun dan tidak pernah muncul permukaan cairan yang terpisah. Suhu khusus ini disebut **suhu kritis** $T_\text{c}$, dan titik tempat garis mendatar lenyap disebut **titik kritis**, dengan tekanan kritis $p_\text{c}$ dan volume molar kritis $V_\text{c}$.

Inilah jawaban teka-teki pembuka. Suhu kritis CO₂ adalah 304,1 K (31,0 °C), sedikit di atas suhu kamar. Karena itu CO₂ pada suhu kamar dapat dicairkan, dan di dalam tabung pemadam ia berupa cairan yang setimbang dengan uapnya pada tekanan uap sekitar 64 bar. Suhu kritis oksigen adalah 154,6 K (−118,6 °C), jauh di bawah suhu kamar. Pada suhu kamar, oksigen **tidak mungkin** dicairkan, berapa pun tekanannya; untuk mencairkannya kita harus mendinginkannya lebih dulu di bawah suhu kritisnya.

Dapatkah persamaan van der Waals meramalkan titik kritis? Pada Gambar 2.3, isoterm kritis adalah isoterm tempat lengkungan baru saja mendatar menjadi satu titik belok yang landai. Di titik itu, kemiringan dan kelengkungan isoterm sama-sama nol:

$$
\left(\frac{\partial p}{\partial V_\text{m}}\right)_T = 0 , \qquad \left(\frac{\partial^2 p}{\partial V_\text{m}^2}\right)_T = 0 . \qquad \text{(2.4)}
$$

Menyelesaikan kedua syarat ini bersama persamaan (2.3) menghasilkan

::: {.inti}
$$
V_\text{c} = 3b , \qquad T_\text{c} = \frac{8a}{27Rb} , \qquad p_\text{c} = \frac{a}{27b^2} \qquad \text{(2.5)}
$$
:::

::: {.dalam}
**Lebih dalam: menurunkan tetapan kritis.** Dari (2.3), $p = RT/(V_\text{m} - b) - a/V_\text{m}^2$. Kedua turunannya:
$$
\frac{\partial p}{\partial V_\text{m}} = -\frac{RT}{(V_\text{m} - b)^2} + \frac{2a}{V_\text{m}^3} = 0 , \qquad \frac{\partial^2 p}{\partial V_\text{m}^2} = \frac{2RT}{(V_\text{m} - b)^3} - \frac{6a}{V_\text{m}^4} = 0 .
$$
Dari persamaan pertama, $RT = 2a(V_\text{m} - b)^2/V_\text{m}^3$. Memasukkannya ke persamaan kedua: $4a/[V_\text{m}^3(V_\text{m} - b)] = 6a/V_\text{m}^4$, sehingga $4V_\text{m} = 6(V_\text{m} - b)$, atau $V_\text{c} = 3b$. Lalu $RT_\text{c} = 2a(2b)^2/(3b)^3 = 8a/27b$. Akhirnya $p_\text{c} = RT_\text{c}/(2b) - a/(9b^2) = 4a/27b^2 - 3a/27b^2 = a/27b^2$.
:::

Persamaan (2.5) bekerja ke dua arah. Dari *a* dan *b* kita dapat meramalkan titik kritis; sebaliknya, dari $T_\text{c}$ dan $p_\text{c}$ yang terukur kita dapat menghitung *a* dan *b*. Cara kedua inilah yang biasanya dipakai untuk menyusun tabel tetapan van der Waals:

$$
a = \frac{27R^2T_\text{c}^2}{64p_\text{c}} , \qquad b = \frac{RT_\text{c}}{8p_\text{c}} . \qquad \text{(2.6)}
$$

| Gas | $T_\text{c}$ (K) | $p_\text{c}$ (bar) | $V_\text{c}$ (cm³ mol⁻¹) |
|---|---|---|---|
| He | 5,2 | 2,3 | 58 |
| N₂ | 126,2 | 34,0 | 90 |
| O₂ | 154,6 | 50,4 | 73 |
| Ar | 150,7 | 48,6 | 75 |
| CO₂ | 304,1 | 73,8 | 94 |
| H₂O | 647,1 | 220,6 | 56 |

Tabel 2.2 Tetapan kritis beberapa zat.

::: {.contoh}
**Contoh 2.6 · Meramalkan titik kritis CO₂**

Dari tetapan van der Waals CO₂ ($a = 3{,}640$ L² bar mol⁻², $b = 0{,}042\,67$ L mol⁻¹), hitung $T_\text{c}$, $p_\text{c}$, dan $V_\text{c}$, lalu bandingkan dengan Tabel 2.2.

**Penyelesaian.**
$$
T_\text{c} = \frac{8(3{,}640)}{27(0{,}083\,14)(0{,}042\,67)} = 304\ \text{K} , \qquad p_\text{c} = \frac{3{,}640}{27(0{,}042\,67)^2} = 74{,}0\ \text{bar} ,
$$
dan $V_\text{c} = 3b = 0{,}128$ L mol⁻¹ $= 128$ cm³ mol⁻¹.

**Memahami hasil.** Suhu dan tekanan kritis cocok sempurna, tetapi itu tidak mengherankan: *a* dan *b* dalam Tabel 2.1 memang dihitung dari $T_\text{c}$ dan $p_\text{c}$ dengan (2.6). Ujian yang jujur adalah volume kritis, yang tidak dipakai dalam perhitungan itu. Di sini persamaan van der Waals meleset 36% (128 dibanding 94 cm³ mol⁻¹). Persamaan van der Waals menangkap gambaran kualitatif dengan sangat baik, tetapi angkanya di sekitar titik kritis hanya kasar.
:::

::: {.terapan}
**Tabung elpiji: gas yang dijual dalam bentuk cair.** Elpiji (LPG) adalah campuran propana dan butana. Suhu kritis keduanya jauh di atas suhu kamar (propana 369,8 K, butana 425,1 K), sehingga keduanya dapat dicairkan hanya dengan menekannya, seperti CO₂ di tabung pemadam. Pada 30 °C, tekanan uap propana murni sekitar 10,8 bar dan butana murni sekitar 2,8 bar. Tekanan di dalam tabung elpiji terletak di antara keduanya, bergantung pada komposisinya (subbab 10.2 menghitungnya dengan hukum Raoult). Dalam bentuk cair, isi tabung 3 kg cukup kecil untuk dijinjing; sebagai gas pada 1 bar dan 25 °C, isi yang sama menempati sekitar 1,5 m³.

Isoterm Andrews (subbab 2.4) menjelaskan dua hal yang dikenal setiap orang yang memasak. Pertama, selama masih ada cairan di dalam tabung, tekanannya hampir tidak berubah sampai isinya nyaris habis, karena keadaan di dalam tabung berada di garis mendatar isoterm. Karena itu pengukur tekanan tidak dapat memberi tahu sisa isi tabung; cara yang benar adalah menimbangnya. Kedua, bila kompor menyala besar terus-menerus, dinding tabung terasa dingin dan kadang berembun, karena cairan yang menguap menyerap kalor (subbab 4.4). Tabung juga tidak pernah diisi penuh dengan cairan. Cairan memuai bila dipanaskan, dan tanpa ruang uap tekanan di dalam tabung tertutup akan naik sangat tajam.
:::

::: {.kuis}
**Kuis cepat 2.5** Suhu kritis NH₃ adalah 405,5 K. Dapatkah amonia dicairkan pada suhu kamar hanya dengan menekannya? Bagaimana dengan metana ($T_\text{c} = 190{,}6$ K)?
:::


## 2.6 Hukum keadaan sehubungan

Tetapan kritis memberi setiap gas "skala" alaminya sendiri. Nitrogen pada 300 K jauh di atas suhu kritisnya (2,4 kali), sedangkan CO₂ pada 300 K hampir tepat di suhu kritisnya. Tidak heran keduanya berperilaku sangat berbeda pada suhu yang sama. Bagaimana jika kita membandingkan gas-gas itu bukan pada suhu dan tekanan yang sama, tetapi pada **pecahan** yang sama dari nilai kritisnya masing-masing?

Gagasan itu dirumuskan dengan **variabel tereduksi**:

$$
T_\text{r} = \frac{T}{T_\text{c}} , \qquad p_\text{r} = \frac{p}{p_\text{c}} , \qquad V_\text{r} = \frac{V_\text{m}}{V_\text{c}} . \qquad \text{(2.7)}
$$

Van der Waals sendiri menemukan bahwa bila (2.5) dimasukkan ke persamaannya, semua tetapan khas gas lenyap, dan yang tersisa adalah persamaan yang sama untuk semua gas:

$$
\left(p_\text{r} + \frac{3}{V_\text{r}^2}\right)(3V_\text{r} - 1) = 8T_\text{r} . \qquad \text{(2.8)}
$$

Persamaan (2.8) menyatakan **hukum keadaan sehubungan**: gas-gas yang berada pada suhu tereduksi dan tekanan tereduksi yang sama mempunyai volume tereduksi yang sama, dan karena itu faktor kompresi yang sama. Hukum ini ternyata berlaku jauh lebih baik daripada persamaan van der Waals itu sendiri, terutama untuk molekul yang kira-kira bulat dan nonpolar. Insinyur kimia memanfaatkannya dengan grafik *Z* umum terhadap $p_\text{r}$ untuk berbagai $T_\text{r}$, yang dapat dipakai untuk gas apa pun yang tetapan kritisnya diketahui.

Ada satu ujian sederhana. Pada titik kritis, faktor kompresi $Z_\text{c} = p_\text{c}V_\text{c}/RT_\text{c}$. Persamaan van der Waals meramalkan $Z_\text{c} = 3/8 = 0{,}375$ untuk semua gas. Nilai terukur kebanyakan gas memang hampir sama satu sama lain, sekitar 0,27–0,29, yang mendukung hukum keadaan sehubungan, tetapi lebih kecil daripada ramalan van der Waals.

Hukum keadaan sehubungan paling berguna dalam bentuk grafik. Bila *Z* digambar terhadap $p_r$ untuk beberapa nilai $T_r$, kita memperoleh **diagram faktor kompresi umum** (Gambar 2.4): satu lembar grafik yang berlaku, secara pendekatan, untuk semua gas. Gambar ini dihitung dari persamaan van der Waals tereduksi; diagram yang dipakai di industri dibuat dari data terukur banyak gas, tetapi bentuknya sama. Tiga hal tampak sekaligus. Dekat suhu kritis ($T_r \approx 1$), *Z* turun tajam karena tarikan mendominasi. Pada $T_r$ yang tinggi, kurvanya hampir datar di sekitar 1. Pada tekanan sangat tinggi semua kurva naik di atas 1, karena volume molekul sendiri mulai menentukan.

![Gambar 2.4 Diagram faktor kompresi umum menurut persamaan van der Waals tereduksi. Setiap kurva berlaku untuk semua gas pada suhu tereduksi yang sama. Di dekat titik kritis ($T_r$ = 1) penyimpangan paling besar; makin tinggi $T_r$, makin dekat gas ke perilaku ideal.](fig/b02-zumum.png){width=80%}

::: {.contoh}
**Contoh 2.7 · Metana di tabung bertekanan, dibaca dari diagram umum**

Tabung 50,0 L berisi metana ($T_\text{c}$ = 190,6 K, $p_\text{c}$ = 46,0 bar) pada 92,0 bar dan 250 K. Berapa kilogram metana di dalamnya menurut persamaan gas ideal dan menurut diagram faktor kompresi umum?

**Rencana.** Hitung variabel tereduksi, baca *Z*, lalu pakai $n = pV/ZRT$.

**Penyelesaian.** $T_r = 250/190{,}6 = 1{,}31$ dan $p_r = 92{,}0/46{,}0 = 2{,}00$. Kurva van der Waals pada keadaan itu memberi $Z = 0{,}66$. Menurut gas ideal,
$$
n_\text{ideal} = \frac{pV}{RT} = \frac{(92{,}0\ \text{bar})(50{,}0\ \text{L})}{(0{,}083\,14\ \text{L bar K}^{-1}\,\text{mol}^{-1})(250\ \text{K})} = 221\ \text{mol} \quad (3{,}55\ \text{kg}),
$$
sedangkan gas nyata memuat $n = n_\text{ideal}/Z = 333$ mol, yaitu 5,35 kg.

**Memahami hasil.** Pada keadaan ini tarikan antarmolekul begitu penting sehingga tabung memuat setengah lagi lebih banyak gas daripada ramalan gas ideal. Perusahaan gas yang menghitung isi tabung dengan *pV* = *nRT* akan salah besar. Nilai *Z* dari van der Waals hanya pendekatan; untuk pekerjaan teknik, *Z* dibaca dari diagram berdasarkan data terukur atau dihitung dengan persamaan Peng–Robinson (subbab 2.8). Pendekatannya tetap sama: dua angka tereduksi sudah cukup.
:::

::: {.contoh}
**Contoh 2.8 · Dua gas dalam keadaan yang "sama"**

(a) Pada suhu dan tekanan berapa N₂ dan CO₂ masing-masing berada pada $T_\text{r} = 2{,}0$ dan $p_\text{r} = 2{,}0$? (b) Hitung *Z* keduanya dari persamaan (2.8).

**Penyelesaian.** (a) N₂: $T = 2{,}0 \times 126{,}2 = 252$ K, $p = 2{,}0 \times 34{,}0 = 68$ bar. CO₂: $T = 608$ K, $p = 148$ bar.

(b) Persamaan (2.8) dengan $T_\text{r} = p_\text{r} = 2{,}0$ diselesaikan untuk $V_\text{r}$, memberi $V_\text{r} = 2{,}48$. Faktor kompresinya diperoleh dengan mengganti setiap variabel dengan variabel tereduksinya: $Z = pV_\text{m}/RT = (p_\text{r}p_\text{c})(V_\text{r}V_\text{c})/(RT_\text{r}T_\text{c}) = Z_\text{c}\,p_\text{r}V_\text{r}/T_\text{r}$. Dengan $Z_\text{c} = 3/8$ menurut van der Waals, $Z = (2{,}0)(2{,}48)(0{,}375)/2{,}0 = 0{,}93$, sama untuk kedua gas.

**Memahami hasil.** Nitrogen pada 252 K dan 68 bar dan CO₂ pada 608 K dan 148 bar tampak sebagai keadaan yang sama sekali berbeda, tetapi keduanya menyimpang dari perilaku ideal dengan cara yang sama. Itulah kekuatan hukum keadaan sehubungan: data satu gas dapat dipakai untuk meramalkan perilaku gas lain.
:::

::: {.kuis}
**Kuis cepat 2.6** Gas A mempunyai $T_\text{c} = 150$ K dan gas B $T_\text{c} = 300$ K. Pada 300 K dan tekanan tereduksi yang sama, gas mana yang lebih mendekati perilaku ideal?
:::


## 2.7 Persamaan virial dan suhu Boyle

Persamaan van der Waals lahir dari gambaran molekul, tetapi angkanya hanya kasar. Bila kita memerlukan ketelitian tinggi untuk gas pada tekanan rendah sampai sedang, ada cara lain yang lebih jujur: alih-alih menebak bentuk persamaan, kita mengembangkan *Z* sebagai deret pangkat dari konsentrasi, lalu menentukan koefisiennya dari percobaan.

Gagasannya sederhana. Pada konsentrasi nol, gas ideal dan $Z = 1$. Bila konsentrasi bertambah sedikit, penyimpangan pertama yang muncul berasal dari pasangan molekul yang saling berinteraksi; peluang dua molekul bertemu sebanding dengan konsentrasi $1/V_\text{m}$. Penyimpangan berikutnya berasal dari tiga molekul yang bertemu bersamaan, sebanding dengan $1/V_\text{m}^2$, dan seterusnya. Hasilnya adalah **persamaan virial**:

$$
Z = \frac{pV_\text{m}}{RT} = 1 + \frac{B}{V_\text{m}} + \frac{C}{V_\text{m}^2} + \cdots \qquad \text{(2.9)}
$$

*B* disebut **koefisien virial kedua**, *C* koefisien virial ketiga. Keduanya bergantung pada suhu, tetapi tidak pada tekanan. Untuk tekanan yang tidak terlalu tinggi, cukup suku pertama, dan karena $1/V_\text{m} \approx p/RT$, bentuk yang paling praktis adalah

$$
Z \approx 1 + \frac{Bp}{RT} . \qquad \text{(2.10)}
$$

Tanda *B* langsung memberi tahu pengaruh mana yang menang. Bila *B* negatif, tarikan menang dan $Z < 1$; bila positif, tolakan menang. Persamaan van der Waals, bila dikembangkan untuk konsentrasi kecil, memberi gambaran yang jelas tentang tanda itu:

$$
B = b - \frac{a}{RT} . \qquad \text{(2.11)}
$$

Pada suhu rendah, suku tarikan $a/RT$ besar dan *B* negatif. Pada suhu tinggi, molekul bergerak begitu cepat sehingga tarikan tidak sempat berpengaruh, suku itu mengecil, dan *B* menjadi positif. Di antara keduanya ada suhu tempat $B = 0$, yang disebut **suhu Boyle** $T_\text{B}$. Pada suhu itu, kedua pengaruh saling menghapus dan gas nyata berperilaku hampir ideal dalam rentang tekanan yang lebar. Menurut van der Waals, $T_\text{B} = a/Rb$.

| Gas | *B* pada 273 K (cm³ mol⁻¹) | $T_\text{B}$ terukur (K) |
|---|---|---|
| He | +11,9 | 22,6 |
| N₂ | −10,5 | 327,2 |
| Ar | −21,7 | 411,5 |
| O₂ | −22,0 | 405,9 |
| CO₂ | −149,7 | 714,8 |

Tabel 2.3 Koefisien virial kedua dan suhu Boyle.

Gambar 2.5 memperlihatkan bentuk khas *B*(*T*) yang dicocokkan pada data Tabel 2.3. Semua gas mengikuti pola yang sama: sangat negatif pada suhu rendah, naik melewati nol di suhu Boyle, lalu mendatar pada nilai positif kecil yang mencerminkan volume molekul. Yang membedakan gas hanyalah **letak** kurvanya. CO₂, yang tarikannya kuat, baru mencapai *B* = 0 di atas 700 K; helium, yang hampir tanpa tarikan, sudah positif bahkan di 273 K.

![Gambar 2.5 Koefisien virial kedua terhadap suhu, dari rumus $B = b' - a'/T$ yang dicocokkan pada nilai *B* di 273 K dan suhu Boyle terukur (Tabel 2.3). Titik menandai suhu Boyle.](fig/b02-virialB.png){width=80%}

::: {.contoh}
**Contoh 2.9 · Seberapa salah gas ideal untuk nitrogen di laboratorium?**

Dari Gambar 2.5, *B* nitrogen pada 25 °C sekitar −5,2 cm³ mol⁻¹. Berapa faktor kompresi N₂ pada 25 °C dan 20,0 bar menurut persamaan virial yang dipotong setelah suku kedua? Berapa persen kesalahan bila jumlah gas dihitung dengan *pV* = *nRT*?

**Penyelesaian.** Bentuk tekanan persamaan virial, $Z = 1 + Bp/RT$, memberi
$$
Z = 1 + \frac{(-5{,}2 \times 10^{-6}\ \text{m}^3\,\text{mol}^{-1})(20{,}0 \times 10^5\ \text{Pa})}{(8{,}314\ \text{J K}^{-1}\,\text{mol}^{-1})(298{,}15\ \text{K})} = 0{,}9958 .
$$
Jumlah gas sebenarnya $n = pV/ZRT$, jadi gas ideal meremehkannya sekitar 0,42%.

**Memahami hasil.** Untuk tabung nitrogen di laboratorium (sampai puluhan bar), gas ideal sudah sangat baik, karena 25 °C dekat dengan suhu Boyle N₂ (327 K). Tetapi jangan memakai suku kedua saja pada tekanan tabung penuh, sekitar 200 bar: di sana suku ketiga dan seterusnya tidak lagi kecil, dan *Z* nitrogen sebenarnya justru sedikit **di atas** 1, karena tolakan sudah lebih penting daripada tarikan. Persamaan virial yang dipotong hanya andal selama $|Bp/RT|$ kecil.
:::

::: {.contoh}
**Contoh 2.10 · Koreksi virial untuk CO₂**

Untuk CO₂ pada 273 K, $B = -149{,}7$ cm³ mol⁻¹. Hitung *Z* pada 1,00 bar dan 10,0 bar, lalu persentase kesalahan bila volumenya dihitung dengan persamaan gas ideal.

**Penyelesaian.** Dengan $B = -0{,}1497$ L mol⁻¹ dan $RT = (0{,}083\,14)(273{,}15) = 22{,}71$ L bar mol⁻¹:
$$
Z(1\ \text{bar}) = 1 + \frac{(-0{,}1497)(1{,}00)}{22{,}71} = 0{,}9934 , \qquad Z(10\ \text{bar}) = 1 - \frac{(0{,}1497)(10{,}0)}{22{,}71} = 0{,}934 .
$$
Persamaan gas ideal memberi volume 0,7% terlalu besar pada 1 bar dan 7% terlalu besar pada 10 bar.

**Memahami hasil.** Bahkan pada tekanan atmosfer, CO₂ menyimpang hampir satu persen dari gas ideal, cukup besar untuk mengganggu penentuan massa molar yang teliti (Contoh 1.6). Untuk N₂ ($B = -10{,}5$ cm³ mol⁻¹), penyimpangan yang sama hanya 0,05%. Perbedaan ini mencerminkan kekuatan tarikan: *a* CO₂ hampir tiga kali *a* N₂.
:::

::: {.contoh}
**Contoh 2.11 · Suhu Boyle menurut van der Waals**

Hitung suhu Boyle N₂ dan He dari tetapan van der Waals, lalu bandingkan dengan Tabel 2.3.

**Penyelesaian.** N₂: $T_\text{B} = a/Rb = 1{,}370/[(0{,}083\,14)(0{,}0387)] = 426$ K. He: $0{,}0346/[(0{,}083\,14)(0{,}0238)] = 17{,}5$ K.

**Memahami hasil.** Untuk kedua gas, van der Waals meramalkan orde besaran yang benar, tetapi meleset sekitar 25–30% (327 K dan 22,6 K terukur). Kesimpulan kualitatifnya tetap benar: nitrogen pada suhu kamar berada sedikit di bawah suhu Boylenya, sehingga *Z*-nya sangat dekat dengan 1; helium pada suhu kamar jauh di atas suhu Boylenya, sehingga *Z*-nya selalu sedikit di atas 1.
:::

::: {.kuis}
**Kuis cepat 2.7** Pada 600 K, koefisien virial kedua CO₂ menjadi jauh lebih kecil nilai mutlaknya daripada pada 273 K. Mengapa?
:::


## 2.8 Persamaan keadaan lain

Persamaan van der Waals mudah dipahami, tetapi kita sudah melihat kelemahannya: volume kritisnya meleset jauh, dan massa jenis cairannya kurang tepat. Sejak 1873, ratusan persamaan keadaan lain telah diusulkan. Dua di antaranya dipakai sangat luas dalam teknik kimia, dan keduanya dapat dipandang sebagai van der Waals yang "disetel ulang".

**Persamaan Redlich–Kwong (1949)** mempertahankan koreksi ukuran, tetapi membuat suku tarikan melemah dengan suhu:

$$
p = \frac{RT}{V_\text{m} - b} - \frac{a}{\sqrt T\,V_\text{m}(V_\text{m} + b)} , \qquad a = 0{,}427\,48\frac{R^2T_\text{c}^{5/2}}{p_\text{c}} , \quad b = 0{,}086\,64\frac{RT_\text{c}}{p_\text{c}} . \qquad \text{(2.12)}
$$

Faktor $1/\sqrt T$ mencerminkan kenyataan bahwa pada suhu tinggi molekul-molekul bertemu terlalu singkat untuk merasakan tarikan penuh.

**Persamaan Peng–Robinson (1976)** menambahkan satu parameter lagi, **faktor asentrik** ω, yang mengukur seberapa jauh molekul menyimpang dari bentuk bulat. Persamaan ini memberi massa jenis cairan dan tekanan uap yang cukup teliti untuk kebanyakan hidrokarbon, dan menjadi persamaan bawaan dalam perangkat lunak simulasi pabrik kimia.

Ketiga persamaan ini berbentuk pangkat tiga dalam $V_\text{m}$, sehingga semuanya dapat diselesaikan dengan cara yang sama seperti Contoh 2.4. Yang membedakannya hanyalah ketelitian.

::: {.contoh}
**Contoh 2.12 · Membandingkan tiga persamaan**

Hitung tekanan satu mol CO₂ dalam 0,500 L pada 300 K menurut persamaan gas ideal, van der Waals, dan Redlich–Kwong ($T_\text{c} = 304{,}1$ K, $p_\text{c} = 73{,}8$ bar).

**Penyelesaian.** Gas ideal: 49,9 bar. Van der Waals: 40,0 bar (Contoh 2.3). Untuk Redlich–Kwong, tetapannya:
$$
a = 0{,}427\,48\frac{(0{,}083\,14)^2(304{,}1)^{2{,}5}}{73{,}8} = 64{,}6\ \text{L}^2\,\text{bar K}^{1/2}\,\text{mol}^{-2} , \qquad b = 0{,}086\,64\frac{(0{,}083\,14)(304{,}1)}{73{,}8} = 0{,}0297\ \text{L mol}^{-1} .
$$
Maka
$$
p = \frac{(0{,}083\,14)(300)}{0{,}500 - 0{,}0297} - \frac{64{,}6}{\sqrt{300}\,(0{,}500)(0{,}5297)} = 53{,}0 - 14{,}1 = 39{,}0\ \text{bar} .
$$

**Memahami hasil.** Kedua persamaan gas nyata sepakat dalam rentang 3%, sementara persamaan gas ideal meleset sekitar 25%. Pada kondisi yang jauh dari titik kritis dan dari daerah cairan, pilihan persamaan gas nyata tidak terlalu penting; yang penting adalah tidak memakai persamaan gas ideal.
:::

::: {.kuis}
**Kuis cepat 2.8** Mengapa persamaan keadaan teknik seperti Peng–Robinson memerlukan lebih banyak data zat (misalnya faktor asentrik) daripada persamaan van der Waals?
:::


## 2.10 Fluida superkritis

Apa yang terjadi bila suatu zat dipanaskan dan ditekan sekaligus sampai melewati suhu dan tekanan kritisnya? Ia tidak lagi dapat disebut gas, karena massa jenisnya dapat setinggi cairan, tetapi juga tidak dapat disebut cairan, karena ia mengisi seluruh wadah dan tidak mempunyai permukaan. Zat dalam keadaan ini disebut **fluida superkritis**.

Keistimewaan fluida superkritis datang dari dekat titik kritis, tempat isoterm hampir mendatar (Gambar 2.3). Di daerah itu, perubahan tekanan yang kecil mengubah volume molar, dan karena itu massa jenis, dengan sangat besar. Dengan memutar katup tekanan, kimiawan dapat "menyetel" massa jenis fluida dari mirip gas sampai mirip cairan. Kemampuan melarutkan zat bergantung pada massa jenis, sehingga daya pelarut fluida superkritis juga dapat disetel.

Fluida superkritis yang paling banyak dipakai adalah CO₂, karena titik kritisnya mudah dicapai (31 °C, 74 bar), murah, tidak beracun, dan tidak meninggalkan sisa: setelah tekanan diturunkan, CO₂ langsung menjadi gas dan pergi. Pemakaiannya antara lain:

* **Dekafeinasi kopi.** Biji kopi basah dilewati CO₂ superkritis, yang melarutkan kafein tetapi menyisakan sebagian besar senyawa aroma.
* **Ekstraksi bahan alam**: minyak atsiri, ekstrak hop untuk bir, dan senyawa obat dari tumbuhan, tanpa pelarut organik beracun.
* **Kromatografi fluida superkritis** dan **pencucian kering** tanpa pelarut terklorinasi.

Karena menggantikan pelarut organik yang mencemari, CO₂ superkritis menjadi salah satu contoh utama **kimia hijau**.

Gambar 2.7 memperlihatkan di mana daerah superkritis CO₂ berada pada diagram fasa. Garis uap–cair berhenti di titik kritis; di atas suhu dan tekanan kritis tidak ada lagi batas antara "cair" dan "gas". Sedikit di atas titik kritis, perubahan kecil tekanan atau suhu mengubah massa jenis fluida secara besar, dan itulah yang membuat daya larutnya dapat "disetel".

![Gambar 2.7 Diagram fasa CO₂ (skala tekanan logaritmik). Garis padat–gas dan cair–gas dihitung dari persamaan Clausius–Clapeyron (Bab 8) dengan titik tripel dan titik kritis terukur. Daerah jingga adalah fluida superkritis. Pada 1 atm, CO₂ padat langsung menyublim; cair hanya ada di atas 5,2 bar.](fig/b02-co2.png){width=76%}

::: {.contoh}
**Contoh 2.15 · Massa jenis CO₂ superkritis**

CO₂ superkritis untuk ekstraksi sering dipakai pada 40 °C dan 100 bar. Hitung massa jenisnya menurut persamaan gas ideal dan persamaan van der Waals, lalu bandingkan dengan nilai terukur, sekitar 630 g L⁻¹.

**Penyelesaian.** Gas ideal: $\rho = pM/RT = (100)(44{,}01)/[(0{,}083\,14)(313{,}15)] = 169$ g L⁻¹. Van der Waals: akar tunggal persamaan pangkat tiga (kode Contoh 2.4) adalah $V_\text{m} = 0{,}0905$ L mol⁻¹, sehingga $\rho = 44{,}01/0{,}0905 = 487$ g L⁻¹.

**Memahami hasil.** Persamaan gas ideal meleset hampir empat kali lipat; massa jenis sebenarnya sekitar dua pertiga massa jenis air, jauh lebih mirip cairan daripada gas. Persamaan van der Waals menangkap perubahan besar itu, tetapi masih meleset 23%, karena kondisi ini dekat dengan titik kritis, daerah tempat persamaan itu paling lemah. Untuk merancang proses ekstraksi, insinyur memakai persamaan Peng–Robinson atau tabel data terukur.
:::

::: {.kuis}
**Kuis cepat 2.10** Mengapa air superkritis (di atas 374 °C dan 221 bar) dapat melarutkan minyak, padahal air biasa tidak? Petunjuk: pikirkan apa yang terjadi pada ikatan hidrogen dan massa jenisnya.
:::

### Menuju bab berikutnya

Sampai di sini kita telah mempelajari **keadaan** gas: hubungan antara *p*, *V*, *T*, dan *n*, baik untuk gas ideal maupun gas nyata. Termodinamika yang sesungguhnya dimulai ketika keadaan itu **berubah**. Bila gas memuai mendorong piston, ia melakukan kerja; bila dipanaskan, ia menerima kalor. Di Bab 3 kita akan menghitung kerja dan kalor dengan teliti, dan menemukan hukum pertama termodinamika: energi tidak dapat diciptakan atau dimusnahkan, hanya berpindah dalam bentuk kerja atau kalor.

