## 2.9 Efek Joule–Thomson dan pencairan gas

Teka-teki pembuka masih menyisakan satu pertanyaan: mengapa mulut tabung pemadam CO₂ diselimuti es ketika disemprotkan? Jawabannya terletak pada apa yang terjadi ketika gas nyata memuai.

Pada 1852, James Joule dan William Thomson (kelak Lord Kelvin) mengalirkan gas melalui sumbat berpori dari daerah bertekanan tinggi ke daerah bertekanan rendah, di dalam pipa yang terisolasi sehingga tidak ada kalor yang masuk atau keluar. Mereka menemukan bahwa kebanyakan gas **mendingin** setelah melewati sumbat itu. Perubahan suhu per satuan penurunan tekanan disebut **koefisien Joule–Thomson**:

$$
\mu_\text{JT} = \left(\frac{\partial T}{\partial p}\right)_H . \qquad \text{(2.13)}
$$

Indeks *H* berarti prosesnya terjadi pada entalpi tetap; arti entalpi akan kita bahas di Bab 4. Bila $\mu_\text{JT} > 0$, penurunan tekanan menurunkan suhu: gas mendingin.

Mengapa gas mendingin? Lihat kembali potensial Lennard-Jones. Pada tekanan tinggi, molekul-molekul rata-rata cukup dekat untuk berada di dalam sumur tarikan. Ketika gas memuai, jarak rata-rata antarmolekul bertambah, dan molekul harus "memanjat keluar" dari sumur itu. Energi untuk memanjat diambil dari energi kinetik molekul sendiri, karena tidak ada kalor yang masuk dari luar. Energi kinetik rata-rata yang berkurang berarti suhu yang turun. Untuk gas ideal, yang tidak mempunyai tarikan, $\mu_\text{JT} = 0$.

Tetapi tarikan bukan satu-satunya pengaruh. Pada suhu tinggi, molekul bergerak begitu cepat sehingga tumbukan keras (daerah tolakan) lebih berperan daripada tarikan, dan pemuaian justru melepaskan energi: gas **memanas**. Suhu tempat $\mu_\text{JT}$ berganti tanda disebut **suhu inversi**. Untuk kebanyakan gas, suhu inversinya jauh di atas suhu kamar, sehingga mereka mendingin bila memuai. Untuk helium (40 K) dan hidrogen (sekitar 200 K), suhu inversinya di bawah suhu kamar, sehingga keduanya **memanas** ketika memuai pada suhu kamar. Persamaan van der Waals memberi taksiran sederhana:

$$
\mu_\text{JT} \approx \frac{1}{C_{p,\text{m}}}\left(\frac{2a}{RT} - b\right) , \qquad T_\text{inv} \approx \frac{2a}{Rb} = 2T_\text{B} , \qquad \text{(2.14)}
$$

dengan $C_{p,\text{m}}$ kapasitas kalor molar pada tekanan tetap. Lagi-lagi tampak persaingan antara tarikan (*a*) dan ukuran (*b*).

| Gas | $\mu_\text{JT}$ pada 298 K (K atm⁻¹) | Suhu inversi atas (K) |
|---|---|---|
| He | −0,062 | 40 |
| N₂ | +0,27 | 621 |
| Ar | +0,42 | 723 |
| CO₂ | +1,11 | 1500 |

Tabel 2.4 Koefisien Joule–Thomson pada 1 atm dan suhu inversi.

Persamaan van der Waals juga meramalkan di mana μ$_\text{JT}$ berganti tanda. Kumpulan titik dengan μ$_\text{JT}$ = 0 membentuk **kurva inversi** (Gambar 2.6). Di dalam kurva, gas mendingin saat memuai melalui katup; di luarnya, gas memanas. Pada tekanan rendah, kurva memotong sumbu suhu di dua titik: suhu inversi atas $T_\text{inv} = 2a/Rb$ (yaitu dua kali suhu Boyle van der Waals) dan suhu inversi bawah yang jauh lebih rendah.

![Gambar 2.6 Kurva inversi Joule–Thomson menurut persamaan van der Waals dalam variabel tereduksi. Di daerah biru μ$_\text{JT}$ > 0, sehingga pemuaian melalui katup mendinginkan gas; inilah daerah kerja mesin pencair gas. Di luarnya gas memanas.](fig/b02-inversi.png){width=74%}

::: {.contoh}
**Contoh 2.13 · Suhu inversi nitrogen dan pendinginan sekali tahap**

(a) Hitung suhu inversi atas N₂ menurut van der Waals (*a* = 1,370 L² bar mol⁻², *b* = 0,0387 L mol⁻¹) dan bandingkan dengan nilai terukur di Tabel 2.4. (b) Nitrogen pada 25 °C dan 200 bar dilewatkan katup ke 1 atm. Perkirakan penurunan suhunya dengan μ$_\text{JT}$ = 0,27 K atm⁻¹ yang dianggap tetap.

**Penyelesaian.** (a) $T_\text{inv} = 2a/Rb = 2(1{,}370)/[(0{,}083\,14)(0{,}0387)] = 852$ K, jauh di atas nilai terukur 621 K. (b) $\Delta p = 1 - 197{,}4 = -196{,}4$ atm, sehingga $\Delta T \approx \mu_\text{JT}\Delta p = (0{,}27)(-196{,}4) = -53$ K.

**Memahami hasil.** Van der Waals meramalkan arah dengan benar tetapi angkanya kasar, sama seperti untuk titik kritis (subbab 2.5). Penurunan 53 K juga hanya perkiraan kasar: μ$_\text{JT}$ mengecil pada tekanan tinggi, sehingga penurunan nyatanya lebih kecil, sekitar 40 K. Satu tahap jelas tidak cukup untuk mencairkan nitrogen (77 K). Karena itulah mesin Linde memakai gas yang sudah didinginkan untuk mendinginkan gas yang datang berikutnya, sehingga suhu turun sedikit demi sedikit pada setiap putaran.
:::

::: {.contoh}
**Contoh 2.14 · Pendinginan nitrogen dan pemanasan helium**

(a) Taksir koefisien Joule–Thomson N₂ pada 298 K dari (2.14), dengan $C_{p,\text{m}} = 29{,}1$ J K⁻¹ mol⁻¹. (b) Gas N₂ dan He masing-masing dialirkan melalui katup dari 200 atm ke 1 atm pada suhu awal 298 K. Taksir perubahan suhunya dengan nilai $\mu_\text{JT}$ Tabel 2.4.

**Penyelesaian.** (a) Dalam satuan SI, $a = 0{,}1370$ Pa m⁶ mol⁻² dan $b = 3{,}87 \times 10^{-5}$ m³ mol⁻¹:
$$
\mu_\text{JT} \approx \frac{1}{29{,}1}\left(\frac{2(0{,}1370)}{(8{,}314)(298{,}15)} - 3{,}87 \times 10^{-5}\right) = 2{,}47 \times 10^{-6}\ \text{K Pa}^{-1} = 0{,}25\ \text{K atm}^{-1} ,
$$
dekat dengan nilai terukur 0,27 K atm⁻¹.

(b) N₂: $\Delta T \approx \mu_\text{JT}\Delta p = (0{,}27)(-199) \approx -54$ K. He: $\Delta T \approx (-0{,}062)(-199) \approx +12$ K.

**Memahami hasil.** Taksiran (b) kasar karena $\mu_\text{JT}$ berubah dengan tekanan dan suhu selama pemuaian, tetapi tandanya pasti benar: nitrogen mendingin puluhan derajat, helium memanas. Satu kali pemuaian belum cukup untuk mencairkan nitrogen (titik didihnya 77 K). Pada **proses Linde**, gas yang telah didinginkan oleh pemuaian dipakai untuk mendinginkan gas yang baru masuk sebelum memuai, sehingga suhunya turun makin rendah pada setiap putaran sampai akhirnya gas mencair. Helium harus didinginkan lebih dulu di bawah 40 K dengan cara lain sebelum proses ini dapat bekerja.
:::

**Kembali ke tabung pemadam.** Kini bunga es di mulut tabung CO₂ dapat dijelaskan. CO₂ cair menyembur keluar dan sebagian langsung menguap. Penguapan itu sendiri menyerap kalor dalam jumlah besar, dan gas yang memuai dari sekitar 64 bar ke 1 bar mendingin lebih jauh karena efek Joule–Thomson ($\mu_\text{JT}$ CO₂ termasuk yang terbesar). Suhunya turun sampai di bawah −78 °C, sehingga sebagian CO₂ membeku menjadi "salju" es kering, dan uap air dari udara membeku di mulut tabung.

::: {.kuis}
**Kuis cepat 2.9** Mengapa tabung hidrogen yang bocor dengan cepat pada suhu kamar dapat menimbulkan bahaya kebakaran tambahan karena efek Joule–Thomson?
:::


<!-- PEMBUKA Bab 4 Edisi 1 -->
# Bab 4 Entalpi dan Termokimia

Di apotek dijual dua jenis kantong kompres yang tampak serupa. Kantong penghangat tangan berisi serbuk besi, garam, dan sedikit air; begitu dibuka dan diremas, besi bereaksi dengan oksigen udara dan kantong menjadi hangat selama berjam-jam. Kompres dingin instan berisi amonium nitrat dan sekantong air; begitu sekat di dalamnya dipecah, garam itu larut dan kantong menjadi sedingin es dalam beberapa detik. Keduanya terjadi dengan sendirinya. Yang satu melepaskan kalor, yang lain menyerap kalor. Berapa banyak kalor yang dipertukarkan masing-masing, dan bagaimana kita dapat menghitungnya tanpa membuat kantongnya lebih dulu?

Pertanyaan yang sama muncul dalam skala yang jauh lebih besar. Mengapa satu gram hidrogen yang terbakar menghasilkan energi tiga kali lebih banyak daripada satu gram bensin, dan sembilan kali lebih banyak daripada satu gram gula? Insinyur yang merancang roket, ahli gizi yang menghitung kalori makanan, dan kimiawan yang merancang reaktor industri semuanya memerlukan jawaban yang sama: berapa kalor yang dilepaskan atau diserap suatu reaksi?

Cabang termodinamika yang menjawab pertanyaan itu disebut **termokimia**. Alat utamanya adalah fungsi keadaan baru, **entalpi**, yang dirancang khusus untuk reaksi yang berlangsung pada tekanan tetap, seperti hampir semua reaksi di laboratorium dan di dalam tubuh kita. Karena entalpi adalah fungsi keadaan, kalor reaksi dapat dihitung dengan menjumlahkan kalor reaksi-reaksi lain, seperti potongan teka-teki. Dengan beberapa ratus angka dalam tabel, kita dapat menghitung kalor puluhan ribu reaksi tanpa pernah melakukannya.

::: {.strategi}
**Pertanyaan pembuka**

1. Mengapa kimiawan memerlukan entalpi, padahal energi dalam sudah ada?
2. Mengapa kalor yang diukur dalam bom kalorimeter berbeda dari kalor reaksi yang sama di dalam gelas kimia terbuka?
3. Bagaimana kalor suatu reaksi dapat dihitung tanpa pernah melakukan reaksi itu?
4. Mengapa entalpi pembentukan unsur dalam bentuk paling stabilnya ditetapkan nol?
5. Seberapa teliti energi ikatan rata-rata untuk meramalkan kalor reaksi?
6. Mengapa hidrogen adalah bahan bakar terbaik per gram, tetapi bukan per liter?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Mendefinisikan entalpi dan menjelaskan mengapa $\Delta H = q_p$.
2. Menghitung selisih Δ*H* dan Δ*U* untuk reaksi yang melibatkan gas, dan membuktikan $C_p - C_V = nR$ untuk gas ideal.
3. Menentukan kalor reaksi dari data bom kalorimeter dan kalorimeter tekanan tetap.
4. Memakai entalpi perubahan fisika (penguapan, peleburan, sublimasi).
5. Menuliskan persamaan termokimia dengan keadaan standar yang benar.
6. Memakai hukum Hess dan entalpi pembentukan standar untuk menghitung entalpi reaksi.
7. Menaksir entalpi reaksi dari entalpi ikatan rata-rata dan menilai ketelitiannya.
8. Menghitung entalpi reaksi pada suhu lain dengan hukum Kirchhoff.
9. Membandingkan bahan bakar berdasarkan entalpi pembakaran per gram dan per liter.
:::

::: {.mat}
**Prasyarat**

Dari Bab 3: hukum pertama, kerja ekspansi, kapasitas kalor, dan fungsi keadaan (subbab 3.1–3.5). Dari Kimia Dasar: stoikiometri reaksi dan konsep mol.
:::


## 4.1 Entalpi

Bayangkan sebuah reaksi berlangsung di dalam gelas kimia yang terbuka ke udara. Tekanannya tetap, yaitu tekanan atmosfer. Bila reaksi itu menghasilkan gas, sistem memuai dan melakukan kerja terhadap atmosfer, seperti hidrogen pada Contoh 3.2. Akibatnya, kalor yang kita ukur bukan perubahan energi dalam: sebagian energi telah "bocor" sebagai kerja ekspansi.

Kita dapat melihatnya dari hukum pertama. Bila satu-satunya kerja adalah kerja ekspansi terhadap tekanan tetap *p*, maka $w = -p\,\Delta V$, dan

$$
\Delta U = q_p - p\,\Delta V \qquad \Rightarrow \qquad q_p = \Delta U + p\,\Delta V .
$$

Indeks *p* menandai kalor yang dipertukarkan pada tekanan tetap. Ruas kanan adalah perubahan dari besaran $U + pV$, karena *p* tetap. Besaran inilah yang diberi nama **entalpi**:

::: {.inti}
$$
H = U + pV \qquad \text{(4.1)}
$$
$$
\Delta H = q_p \qquad \text{(tekanan tetap, hanya kerja ekspansi)} \qquad \text{(4.2)}
$$
**Perubahan entalpi sama dengan kalor yang dipertukarkan pada tekanan tetap.** Karena *U*, *p*, dan *V* fungsi keadaan, *H* juga fungsi keadaan.
:::

Inilah alasan entalpi diciptakan. Ia adalah energi dalam yang sudah "dikoreksi" untuk kerja ekspansi terhadap atmosfer, sehingga kalor yang diukur di gelas kimia terbuka langsung memberi Δ*H*. Bila Δ*H* negatif, reaksi melepaskan kalor dan disebut **eksoterm**; bila positif, reaksi menyerap kalor dan disebut **endoterm**. Kantong penghangat tangan menjalankan reaksi eksoterm; kompres dingin menjalankan proses endoterm.

Seberapa besar perbedaan Δ*H* dan Δ*U*? Untuk reaksi yang hanya melibatkan padatan dan cairan, perubahan volumenya sangat kecil, sehingga $\Delta H \approx \Delta U$. Untuk reaksi yang melibatkan gas, perubahan volume ditentukan oleh perubahan jumlah mol gas, $p\,\Delta V = \Delta n_\text{gas}RT$, sehingga

$$
\Delta H = \Delta U + \Delta n_\text{gas}RT . \qquad \text{(4.3)}
$$

::: {.contoh}
**Contoh 4.1 · Δ*H* dan Δ*U* pembakaran metana**

Untuk $\text{CH}_4(g) + 2\text{O}_2(g) \to \text{CO}_2(g) + 2\text{H}_2\text{O}(l)$ pada 298 K, $\Delta H = -890{,}3$ kJ mol⁻¹. Berapa Δ*U*?

**Penyelesaian.** Gas di ruas kiri 3 mol, di ruas kanan 1 mol (air berupa cairan), jadi $\Delta n_\text{gas} = -2$. Dari (4.3):
$$
\Delta U = \Delta H - \Delta n_\text{gas}RT = -890{,}3 - (-2)(8{,}314 \times 10^{-3})(298{,}15)\ \text{kJ mol}^{-1} = -885{,}3\ \text{kJ mol}^{-1} .
$$

**Memahami hasil.** Reaksi pada tekanan tetap melepaskan 5 kJ lebih banyak kalor daripada reaksi yang sama dalam wadah tertutup. Asal selisih itu: volume gas berkurang, sehingga atmosfer **mendorong masuk** dan melakukan kerja 5 kJ pada sistem, dan energi ini ikut keluar sebagai kalor. Selisih 0,6% kecil, tetapi tidak dapat diabaikan dalam kalorimetri yang teliti.
:::

::: {.contoh}
**Contoh 4.2 · Menguapkan air**

Entalpi penguapan air pada 100 °C dan 1 atm adalah 40,66 kJ mol⁻¹. Berapa perubahan energi dalamnya? Abaikan volume cairan.

**Penyelesaian.** Satu mol cairan menjadi satu mol gas, $\Delta n_\text{gas} = +1$:
$$
\Delta U = 40{,}66 - (8{,}314 \times 10^{-3})(373{,}15)\ \text{kJ mol}^{-1} = 37{,}56\ \text{kJ mol}^{-1} .
$$

**Memahami hasil.** Dari 40,66 kJ kalor yang diberikan, 37,56 kJ dipakai untuk memisahkan molekul-molekul air dari tarikan ikatan hidrogennya (kenaikan energi dalam), dan 3,10 kJ dipakai uap yang terbentuk untuk mendorong atmosfer menjauh. Sekitar 8% kalor penguapan adalah kerja ekspansi.
:::

::: {.awas}
**Memakai $\Delta H = \Delta U + \Delta n_\text{gas}RT$ dengan benar.** Tiga kesalahan sering muncul. Pertama, $\Delta n_\text{gas}$ hanya menghitung zat **gas**. Air cair dan padatan tidak ikut, sehingga untuk pembakaran metana $\Delta n_\text{gas} = -2$, bukan 0. Kedua, bila Δ*H* dalam kJ, *R* harus ditulis $8{,}314 \times 10^{-3}$ kJ K⁻¹ mol⁻¹; lupa membagi seribu membuat koreksinya seribu kali terlalu besar. Ketiga, besarnya koreksi perlu dinilai dengan benar. Setiap mol gas menyumbang sekitar 2,5 kJ mol⁻¹ pada 298 K. Angka ini kecil dibanding entalpi pembakaran (Contoh 4.1, 0,6%), tetapi tidak kecil dibanding entalpi perubahan fisika (Contoh 4.2, 8%). Bila $\Delta n_\text{gas} = 0$, Δ*H* = Δ*U* walaupun ada gas yang ikut bereaksi.
:::

::: {.kuis}
**Kuis cepat 4.1** Untuk reaksi $\text{N}_2(g) + 3\text{H}_2(g) \to 2\text{NH}_3(g)$, mana yang lebih negatif, Δ*H* atau Δ*U*? Untuk $\text{H}_2(g) + \text{Cl}_2(g) \to 2\text{HCl}(g)$?
:::


## 4.2 Cp, Cv, dan hubungan keduanya

Di Bab 3 kita membedakan dua kapasitas kalor: $C_V$ pada volume tetap dan $C_p$ pada tekanan tetap. Sekarang keduanya dapat didefinisikan dengan tepat. Pada volume tetap tidak ada kerja ekspansi, sehingga semua kalor menaikkan energi dalam; pada tekanan tetap, kalor sama dengan perubahan entalpi:

$$
C_V = \left(\frac{\partial U}{\partial T}\right)_V , \qquad C_p = \left(\frac{\partial H}{\partial T}\right)_p . \qquad \text{(4.4)}
$$

Mengapa $C_p$ lebih besar? Ketika sistem dipanaskan pada tekanan tetap, ia memuai dan melakukan kerja terhadap lingkungannya. Kalor yang diberikan harus membayar dua hal sekaligus: kenaikan energi dalam dan kerja ekspansi. Untuk menaikkan suhu sebesar yang sama, diperlukan lebih banyak kalor.

Untuk gas ideal, selisihnya dapat dihitung dengan tepat. Dari $H = U + pV = U + nRT$, perubahan kecilnya $dH = dU + nR\,dT$. Membagi dengan *dT* dan mengingat bahwa *U* dan *H* gas ideal hanya bergantung pada *T*:

$$
C_p - C_V = nR \qquad \text{atau} \qquad C_{p,\text{m}} - C_{V,\text{m}} = R . \qquad \text{(4.5)}
$$

Inilah hubungan yang kita pakai di subbab 3.8 untuk menurunkan γ. Untuk cairan dan padatan, yang hampir tidak memuai, $C_p$ dan $C_V$ hampir sama. Dalam tabel data, yang biasanya dicantumkan adalah $C_{p,\text{m}}$, karena pengukuran pada tekanan tetap jauh lebih mudah. Untuk rentang suhu yang lebar, kapasitas kalor berubah dengan suhu, dan sering dinyatakan dengan rumus empiris $C_{p,\text{m}} = a + bT + c/T^2$, dengan tetapan *a*, *b*, dan *c* dari tabel.

::: {.contoh}
**Contoh 4.3 · Memanaskan nitrogen dengan dua cara**

Hitung kalor yang diperlukan untuk memanaskan 1,00 mol N₂ dari 25 °C ke 100 °C (a) pada tekanan tetap, (b) pada volume tetap. Pakai $C_{p,\text{m}} = 29{,}12$ J K⁻¹ mol⁻¹.

**Penyelesaian.** (a) $q_p = nC_{p,\text{m}}\Delta T = (1{,}00)(29{,}12)(75)$ J $= 2184$ J.

(b) $C_{V,\text{m}} = 29{,}12 - 8{,}31 = 20{,}81$ J K⁻¹ mol⁻¹, sehingga $q_V = (1{,}00)(20{,}81)(75)$ J $= 1561$ J.

**Memahami hasil.** Selisihnya, 624 J, tepat sama dengan $nR\,\Delta T$, yaitu kerja yang dilakukan gas ketika memuai pada tekanan tetap. Pada (a), kalor itu sama dengan Δ*H*; pada (b), sama dengan Δ*U*.
:::

::: {.kuis}
**Kuis cepat 4.2** Mengapa $C_p$ dan $C_V$ air cair hampir sama, padahal untuk uap air keduanya berbeda *R*?
:::


## 4.3 Kalorimetri: bom dan tekanan tetap

Bagaimana kalor reaksi diukur? Ada dua jenis kalorimeter utama, dan perbedaannya tepat sejajar dengan perbedaan Δ*U* dan Δ*H*.

**Bom kalorimeter** adalah wadah baja tebal bervolume tetap, diisi zat yang akan dibakar dan oksigen bertekanan tinggi, lalu direndam dalam air di dalam bejana terisolasi (Gambar 4.1). Zat dinyalakan dengan kawat listrik, dan kenaikan suhu air diukur. Karena volume tetap, tidak ada kerja ekspansi, dan kalor yang diukur sama dengan **Δ*U***. Bom kalorimeter dipakai untuk reaksi pembakaran, termasuk untuk mengukur kandungan energi makanan dan bahan bakar. Δ*H* kemudian dihitung dengan (4.3).

![Gambar 4.1 Skema bom kalorimeter. Sampel dibakar dalam oksigen di dalam bom baja bervolume tetap; kalor yang dilepaskan diserap air dan bom, dan kenaikan suhunya diukur dengan termometer. Karena volume tetap, kalor yang terukur sama dengan Δ*U*.](fig/b04-bom.png){width=60%}

**Kalorimeter tekanan tetap**, dalam bentuk paling sederhana berupa dua gelas plastik busa bertumpuk dengan tutup dan termometer, dipakai untuk reaksi dalam larutan: penetralan, pelarutan, pengendapan. Karena terbuka ke atmosfer, kalor yang diukur sama dengan **Δ*H***.

Kedua kalorimeter dikalibrasi lebih dulu, dengan pemanas listrik (Contoh 3.4) atau dengan pembakaran zat baku yang kalornya diketahui sangat teliti. Zat baku internasional untuk bom kalorimeter adalah asam benzoat, dengan $\Delta_\text{c}U = -26{,}43$ kJ g⁻¹.

::: {.contoh}
**Contoh 4.4 · Kalori sesendok gula**

Pembakaran 0,825 g asam benzoat dalam bom kalorimeter menaikkan suhu 2,18 K. Pembakaran 1,000 g glukosa dalam kalorimeter yang sama menaikkan suhu 1,56 K. Hitung entalpi pembakaran molar glukosa.

**Penyelesaian.** Kapasitas kalor kalorimeter:
$$
C = \frac{(0{,}825\ \text{g})(26{,}43\ \text{kJ g}^{-1})}{2{,}18\ \text{K}} = 10{,}00\ \text{kJ K}^{-1} .
$$
Kalor dari 1,000 g glukosa: $(10{,}00)(1{,}56) = 15{,}6$ kJ, sehingga $\Delta_\text{c}U = -15{,}6$ kJ g⁻¹ $= -15{,}6 \times 180{,}16 = -2811$ kJ mol⁻¹. Untuk $\text{C}_6\text{H}_{12}\text{O}_6(s) + 6\text{O}_2(g) \to 6\text{CO}_2(g) + 6\text{H}_2\text{O}(l)$, $\Delta n_\text{gas} = 0$, sehingga $\Delta_\text{c}H = \Delta_\text{c}U = -2811$ kJ mol⁻¹.

**Memahami hasil.** Nilai literatur sekitar −2808 kJ mol⁻¹. Dalam satuan gizi, 15,6 kJ g⁻¹ setara dengan 3,7 kkal g⁻¹; label makanan memakai angka bulat 4 kkal per gram karbohidrat. Tubuh kita membakar glukosa dengan oksigen yang sama, menghasilkan energi yang sama, hanya jauh lebih perlahan dan bertahap.
:::

::: {.contoh}
**Contoh 4.5 · Kalor penetralan**

Sebanyak 50,0 mL HCl 1,00 M dicampur dengan 50,0 mL NaOH 1,00 M dalam kalorimeter gelas busa. Suhu naik 6,82 K. Anggap larutan bermassa 100 g dengan kapasitas kalor spesifik air, dan abaikan kalor yang diserap gelas. Hitung entalpi penetralan per mol air yang terbentuk.

**Penyelesaian.** Kalor yang diserap larutan: $q = (100\ \text{g})(4{,}184\ \text{J K}^{-1}\text{g}^{-1})(6{,}82\ \text{K}) = 2853$ J. Mol air yang terbentuk sama dengan mol HCl, 0,0500 mol. Kalor itu dilepaskan reaksi, jadi
$$
\Delta H = -\frac{2853\ \text{J}}{0{,}0500\ \text{mol}} = -57{,}1\ \text{kJ mol}^{-1} .
$$

**Memahami hasil.** Hasil ini hampir sama untuk semua pasangan asam kuat dan basa kuat, karena reaksi yang sebenarnya selalu sama: $\text{H}^+(aq) + \text{OH}^-(aq) \to \text{H}_2\text{O}(l)$. Ion Na⁺ dan Cl⁻ hanya penonton. Untuk asam lemah, nilainya sedikit berbeda karena sebagian kalor terpakai untuk mengionkan asam itu.
:::

::: {.kuis}
**Kuis cepat 4.3** Mengapa bom kalorimeter mengukur Δ*U*, bukan Δ*H*? Dalam keadaan apa keduanya sama untuk reaksi pembakaran?
:::


## 4.4 Entalpi perubahan fisika

Reaksi kimia bukan satu-satunya proses yang melibatkan kalor. Es yang mencair menyerap kalor tanpa suhunya naik; air yang menguap dari kulit membawa kalor pergi dan membuat kita sejuk. Kalor yang menyertai perubahan wujud pada tekanan tetap juga merupakan perubahan entalpi, dan diberi nama sesuai prosesnya:

* **Entalpi peleburan** $\Delta_\text{fus}H$: padat → cair.
* **Entalpi penguapan** $\Delta_\text{vap}H$: cair → gas.
* **Entalpi sublimasi** $\Delta_\text{sub}H$: padat → gas.

Semuanya positif, karena untuk memisahkan molekul dari tarikan tetangganya diperlukan energi. Entalpi penguapan selalu jauh lebih besar daripada entalpi peleburan: pada peleburan, molekul hanya dilonggarkan dari susunan teraturnya dan masih bersentuhan; pada penguapan, molekul dipisahkan sepenuhnya. Untuk air, $\Delta_\text{fus}H = 6{,}01$ kJ mol⁻¹ pada 0 °C dan $\Delta_\text{vap}H = 40{,}66$ kJ mol⁻¹ pada 100 °C.

Karena entalpi adalah fungsi keadaan, dua aturan sederhana berlaku untuk semua perubahan, fisika maupun kimia. Pertama, membalik arah proses membalik tanda Δ*H*: pengembunan melepaskan kalor sebanyak yang diserap penguapan. Kedua, perubahan yang dapat ditempuh lewat beberapa langkah mempunyai Δ*H* sama dengan jumlah langkah-langkahnya. Sublimasi, misalnya, dapat dibayangkan sebagai peleburan diikuti penguapan pada suhu yang sama:

$$
\Delta_\text{sub}H = \Delta_\text{fus}H + \Delta_\text{vap}H . \qquad \text{(4.6)}
$$

::: {.contoh}
**Contoh 4.6 · Keringat sebagai pendingin**

Entalpi penguapan air pada suhu tubuh (37 °C) adalah 43,4 kJ mol⁻¹. Seorang atlet kehilangan 1,00 L keringat dalam satu jam latihan, dan semuanya menguap. Berapa kalor yang dibawa pergi?

**Penyelesaian.** 1,00 L air = 1000 g = 1000/18,02 = 55,5 mol. Kalor yang diserap penguapan: $(55{,}5)(43{,}4)$ kJ $= 2{,}41 \times 10^3$ kJ $= 2{,}41$ MJ.

**Memahami hasil.** Daya pendinginannya $2{,}41 \times 10^6\ \text{J}/3600\ \text{s} \approx 670$ W, kira-kira sebesar daya sebuah setrika listrik. Tanpa penguapan keringat, kalor sebesar itu akan menaikkan suhu tubuh 70 kg beberapa derajat setiap jam. Entalpi penguapan air yang luar biasa besar, akibat ikatan hidrogennya, adalah salah satu alasan kehidupan dapat bertahan di cuaca panas.
:::

::: {.contoh}
**Contoh 4.7 · Entalpi sublimasi es**

Pada 0 °C, $\Delta_\text{fus}H$ air 6,01 kJ mol⁻¹ dan $\Delta_\text{vap}H$ 45,05 kJ mol⁻¹. Hitung entalpi sublimasi es pada 0 °C.

**Penyelesaian.** Dari (4.6): $\Delta_\text{sub}H = 6{,}01 + 45{,}05 = 51{,}06$ kJ mol⁻¹.

**Memahami hasil.** Perhatikan bahwa entalpi penguapan dipakai pada 0 °C (45,05), bukan pada 100 °C (40,66). Persamaan (4.6) hanya berlaku bila ketiga entalpi diukur pada suhu yang sama. Mengapa entalpi penguapan lebih besar pada suhu rendah akan dijelaskan oleh hukum Kirchhoff di subbab 4.9.
:::

::: {.kuis}
**Kuis cepat 4.4** Mengapa luka bakar karena uap air 100 °C jauh lebih parah daripada karena air mendidih 100 °C dengan massa yang sama?
:::


## 4.5 Persamaan termokimia dan keadaan standar

Agar kalor reaksi dapat dicatat dalam tabel dan dipakai siapa saja, kita perlu bahasa yang tepat. Kalor reaksi bergantung pada banyak hal: berapa banyak zat yang bereaksi, wujud pereaksi dan hasilnya, suhu, dan tekanan. Semua itu harus disebutkan.

Bahasa itu adalah **persamaan termokimia**: persamaan reaksi yang disetarakan, dengan wujud setiap zat, diikuti nilai Δ*H*. Contohnya

$$
\text{CH}_4(g) + 2\text{O}_2(g) \to \text{CO}_2(g) + 2\text{H}_2\text{O}(l) \qquad \Delta_\text{r}H^\circ = -890{,}3\ \text{kJ mol}^{-1} .
$$

Satuan "per mol" di sini berarti **per mol reaksi sebagaimana tertulis**: satu mol CH₄ bereaksi dengan dua mol O₂. Bila persamaannya dikalikan dua, Δ*H*-nya juga dikalikan dua. Bila dibalik, tandanya dibalik. Wujud zat harus disebut karena berpengaruh: bila air yang terbentuk berupa uap, Δ*H*-nya hanya −802,3 kJ mol⁻¹, karena 2 × 44,0 kJ tidak dilepaskan sebagai kalor pengembunan.

Lambang ° menandai **keadaan standar**: setiap zat murni pada tekanan 1 bar (untuk zat terlarut, konsentrasi 1 mol kg⁻¹). Keadaan standar **tidak** menyebut suhu; suhu harus dinyatakan terpisah, dan tabel biasanya memberi data pada 298,15 K. Kesepakatan ini memungkinkan data dari laboratorium mana pun digabungkan dalam satu tabel.

::: {.contoh}
**Contoh 4.8 · Kalor dari tabung gas propana**

Untuk $\text{C}_3\text{H}_8(g) + 5\text{O}_2(g) \to 3\text{CO}_2(g) + 4\text{H}_2\text{O}(l)$, $\Delta_\text{r}H^\circ = -2220$ kJ mol⁻¹. (a) Berapa kalor yang dilepaskan pembakaran 10,0 g propana? (b) Berapa Δ*H* untuk persamaan $2\text{C}_3\text{H}_8 + 10\text{O}_2 \to 6\text{CO}_2 + 8\text{H}_2\text{O}$?

**Penyelesaian.** (a) $n = 10{,}0/44{,}10 = 0{,}227$ mol, sehingga kalor yang dilepaskan $0{,}227 \times 2220 = 503$ kJ. (b) Persamaan dikalikan dua: $\Delta_\text{r}H^\circ = -4440$ kJ mol⁻¹.

**Memahami hasil.** Sepuluh gram propana, kira-kira isi kecil sebuah korek api gas, melepaskan kalor yang cukup untuk mendidihkan lebih dari satu setengah liter air dari 25 °C. Pada (b), kalor yang dilepaskan **per gram** propana tidak berubah; hanya cara menuliskan persamaannya yang berubah.
:::

::: {.kuis}
**Kuis cepat 4.5** Untuk $\text{H}_2(g) + \tfrac12\text{O}_2(g) \to \text{H}_2\text{O}(l)$, $\Delta_\text{r}H^\circ = -285{,}8$ kJ mol⁻¹. Berapa $\Delta_\text{r}H^\circ$ untuk $2\text{H}_2\text{O}(l) \to 2\text{H}_2(g) + \text{O}_2(g)$?
:::


## 4.6 Hukum Hess

Sekarang kita sampai pada alat termokimia yang paling kuat. Tidak semua reaksi dapat diukur kalornya secara langsung. Sebagian berlangsung terlalu lambat, sebagian menghasilkan campuran hasil, sebagian berbahaya. Pembakaran grafit menjadi karbon monoksida, misalnya, tidak dapat dilakukan bersih: sebagian karbon selalu terbakar sampai CO₂. Bagaimana kita mengetahui Δ*H*-nya?

Jawabannya datang dari sifat fungsi keadaan. Karena Δ*H* hanya bergantung pada keadaan awal dan akhir, kita dapat memilih **jalan mana pun** yang menghubungkan keduanya, termasuk jalan berupa reaksi-reaksi lain yang kalornya sudah diketahui. Germain Hess menemukan aturan ini dari percobaan pada 1840, sebelum hukum pertama dirumuskan:

::: {.inti}
**Hukum Hess.** Entalpi reaksi keseluruhan sama dengan jumlah entalpi reaksi-reaksi yang dapat dijumlahkan menjadi reaksi itu.
:::

Cara memakainya: susun reaksi-reaksi yang diketahui, balik atau kalikan bila perlu, sampai jumlahnya sama dengan reaksi yang dicari, lalu jumlahkan Δ*H*-nya dengan perlakuan yang sama.

![Gambar 4.2 Diagram entalpi untuk pembakaran karbon. Pembakaran grafit langsung menjadi CO₂ dan pembakaran dua langkah melalui CO harus menghasilkan perubahan entalpi total yang sama, sehingga Δ*H* langkah pertama dapat dihitung.](fig/b04-hess.png){width=70%}

::: {.contoh}
**Contoh 4.9 · Entalpi pembentukan CO yang tidak dapat diukur langsung**

Diketahui (pada 298 K):
(1) $\text{C}(s, \text{grafit}) + \text{O}_2(g) \to \text{CO}_2(g)$, $\Delta H_1 = -393{,}51$ kJ mol⁻¹;
(2) $\text{CO}(g) + \tfrac12\text{O}_2(g) \to \text{CO}_2(g)$, $\Delta H_2 = -282{,}98$ kJ mol⁻¹.
Hitung Δ*H* untuk $\text{C}(s) + \tfrac12\text{O}_2(g) \to \text{CO}(g)$.

**Penyelesaian.** Reaksi yang dicari = (1) dikurangi (2), yaitu (1) ditambah kebalikan (2):
$$
\text{C} + \text{O}_2 \to \text{CO}_2 \quad\text{dan}\quad \text{CO}_2 \to \text{CO} + \tfrac12\text{O}_2 \quad\Rightarrow\quad \text{C} + \tfrac12\text{O}_2 \to \text{CO} .
$$
Maka $\Delta H = \Delta H_1 - \Delta H_2 = -393{,}51 + 282{,}98 = -110{,}53$ kJ mol⁻¹.

**Memahami hasil.** Gambar 4.2 memperlihatkan perhitungan ini sebagai tangga energi: dari C ke CO₂ dapat ditempuh sekaligus atau dua langkah, dan kedua jalan harus turun sejauh yang sama. Dari kedua pembakaran yang mudah diukur, kita memperoleh kalor reaksi yang tidak mungkin diukur bersih.
:::

::: {.contoh}
**Contoh 4.10 · Hidrogenasi etena dari kalor pembakaran**

Entalpi pembakaran standar pada 298 K: C₂H₄(g) −1411,0; H₂(g) −285,83; C₂H₆(g) −1559,8 kJ mol⁻¹ (semua menghasilkan H₂O cair). Hitung $\Delta_\text{r}H^\circ$ untuk $\text{C}_2\text{H}_4(g) + \text{H}_2(g) \to \text{C}_2\text{H}_6(g)$.

**Penyelesaian.** Bakar pereaksi, lalu "bakar balik" hasil reaksinya. Oksigen, CO₂, dan air saling menghapus:
$$
\Delta_\text{r}H^\circ = \Delta_\text{c}H^\circ(\text{C}_2\text{H}_4) + \Delta_\text{c}H^\circ(\text{H}_2) - \Delta_\text{c}H^\circ(\text{C}_2\text{H}_6) = -1411{,}0 - 285{,}83 + 1559{,}8 = -137{,}0\ \text{kJ mol}^{-1} .
$$

**Memahami hasil.** Aturan umumnya: $\Delta_\text{r}H^\circ = \sum\Delta_\text{c}H^\circ(\text{pereaksi}) - \sum\Delta_\text{c}H^\circ(\text{hasil})$. Urutannya terbalik dibanding rumus dengan entalpi pembentukan di subbab berikutnya, karena pembakaran "menghancurkan" zat sedangkan pembentukan "membangun"-nya. Entalpi hidrogenasi seperti ini dipakai di Kimia Organik untuk mengukur kestabilan ikatan rangkap, termasuk kestabilan istimewa benzena.
:::

::: {.kuis}
**Kuis cepat 4.6** Mengapa hukum Hess akan gagal bila entalpi bukan fungsi keadaan?
:::


## 4.7 Entalpi pembentukan standar

Hukum Hess dapat dipakai dengan cara yang lebih sistematis. Daripada mencari kombinasi reaksi untuk setiap soal, bayangkan setiap reaksi berlangsung melalui dua langkah khayal: pereaksi diurai dulu menjadi unsur-unsurnya, lalu unsur-unsur itu disusun kembali menjadi hasil reaksi. Kalor kedua langkah itu cukup diketahui untuk setiap **zat**, bukan untuk setiap reaksi.

Kalor langkah "penyusunan" itu disebut **entalpi pembentukan standar** $\Delta_\text{f}H^\circ$: perubahan entalpi standar ketika satu mol zat dibentuk dari unsur-unsurnya dalam **keadaan acuan**, yaitu bentuk paling stabil unsur itu pada 1 bar dan suhu yang ditentukan. Keadaan acuan karbon adalah grafit, bukan intan; oksigen adalah O₂(g); bromin adalah Br₂(l). Konsekuensinya, entalpi pembentukan unsur dalam keadaan acuannya **nol menurut definisi**: membentuk grafit dari grafit tidak memerlukan apa pun.

Dengan definisi ini, entalpi reaksi apa pun diperoleh dari tabel:

::: {.inti}
$$
\Delta_\text{r}H^\circ = \sum_\text{hasil}\nu\,\Delta_\text{f}H^\circ - \sum_\text{pereaksi}\nu\,\Delta_\text{f}H^\circ \qquad \text{(4.7)}
$$
dengan ν koefisien stoikiometri.
:::

| Zat | $\Delta_\text{f}H^\circ$ (kJ mol⁻¹) | Zat | $\Delta_\text{f}H^\circ$ (kJ mol⁻¹) |
|---|---|---|---|
| H₂O(l) | −285,83 | CH₄(g) | −74,81 |
| H₂O(g) | −241,83 | C₂H₅OH(l) | −277,69 |
| CO₂(g) | −393,51 | C₆H₁₂O₆(s) | −1273,3 |
| CO(g) | −110,53 | NH₃(g) | −46,11 |
| Fe₂O₃(s) | −824,2 | NO(g) | +90,25 |
| Al₂O₃(s) | −1675,7 | C₂H₂(g) | +226,73 |
| CaCO₃(s) | −1206,9 | NH₄NO₃(s) | −365,56 |

Tabel 4.1 Entalpi pembentukan standar pada 298,15 K.

Tanda $\Delta_\text{f}H^\circ$ memberi informasi kimia yang berharga. Zat dengan $\Delta_\text{f}H^\circ$ sangat negatif, seperti Al₂O₃ dan CO₂, berada jauh "di bawah" unsur-unsurnya dalam tangga entalpi; membentuknya melepaskan banyak kalor. Zat dengan $\Delta_\text{f}H^\circ$ positif, seperti asetilena dan NO, berada "di atas" unsur-unsurnya; zat semacam ini menyimpan energi dan cenderung melepaskannya, kadang dengan ledakan.

Gambar 4.3 memperlihatkan arti (4.7) sebagai tangga entalpi. Unsur dalam keadaan acuan menjadi "permukaan laut" yang tingginya nol. Pereaksi dan hasil masing-masing berada pada ketinggian yang sama dengan jumlah entalpi pembentukannya. Entalpi reaksi hanyalah beda tinggi antara kedua tingkat itu: kita seolah-olah menguraikan pereaksi menjadi unsur, lalu menyusun hasil dari unsur yang sama.

![Gambar 4.3 Entalpi reaksi dari entalpi pembentukan, dengan pembakaran etanol sebagai contoh. Semua tingkat diukur dari unsur dalam keadaan acuan; Δ$_\text{r}$H° adalah beda tinggi antara tingkat hasil dan tingkat pereaksi (Contoh 4.11).](fig/b04-formasi.png){width=82%}

::: {.contoh}
**Contoh 4.11 · Pembakaran etanol**

Hitung entalpi pembakaran standar etanol cair dari Tabel 4.1.

**Penyelesaian.** $\text{C}_2\text{H}_5\text{OH}(l) + 3\text{O}_2(g) \to 2\text{CO}_2(g) + 3\text{H}_2\text{O}(l)$. Dari (4.7), dengan $\Delta_\text{f}H^\circ(\text{O}_2) = 0$:
$$
\Delta_\text{c}H^\circ = 2(-393{,}51) + 3(-285{,}83) - (-277{,}69) = -1366{,}8\ \text{kJ mol}^{-1} .
$$

**Memahami hasil.** Nilai terukur dalam bom kalorimeter adalah −1366,8 kJ mol⁻¹, sama persis. Tabel entalpi pembentukan sebenarnya disusun dari pengukuran pembakaran seperti ini, sehingga keduanya konsisten.
:::

::: {.contoh}
**Contoh 4.12 · Reaksi termit**

Campuran serbuk aluminium dan karat besi, bila dinyalakan, menghasilkan besi cair yang dipakai untuk mengelas rel kereta api: $\text{Fe}_2\text{O}_3(s) + 2\text{Al}(s) \to \text{Al}_2\text{O}_3(s) + 2\text{Fe}(s)$. Hitung $\Delta_\text{r}H^\circ$.

**Penyelesaian.** $\Delta_\text{r}H^\circ = -1675{,}7 - (-824{,}2) = -851{,}5$ kJ mol⁻¹. (Al dan Fe unsur, entalpi pembentukannya nol.)

**Memahami hasil.** Aluminium "merebut" oksigen dari besi karena Al₂O₃ jauh lebih rendah dalam tangga entalpi daripada Fe₂O₃. Kalor 851,5 kJ dilepaskan oleh hanya 214 g campuran, cukup untuk memanaskan hasilnya di atas 2500 °C, jauh melewati titik leleh besi.
:::

::: {.contoh}
**Contoh 4.13 · Kompres dingin instan**

Entalpi pelarutan NH₄NO₃ dalam air adalah +25,7 kJ mol⁻¹. Sebuah kompres dingin berisi 30,0 g NH₄NO₃ dan 100 g air pada 25 °C. Taksir suhu terendah yang dicapai, dengan menganggap kapasitas kalor larutan 4,18 J K⁻¹ g⁻¹ dan tidak ada kalor yang masuk dari luar.

**Penyelesaian.** $n = 30{,}0/80{,}04 = 0{,}375$ mol. Kalor yang diserap pelarutan: $(0{,}375)(25{,}7)$ kJ $= 9{,}63$ kJ. Kalor ini diambil dari larutan seberat 130 g:
$$
\Delta T = -\frac{9630\ \text{J}}{(130\ \text{g})(4{,}18\ \text{J K}^{-1}\text{g}^{-1})} = -17{,}7\ \text{K} ,
$$
sehingga suhunya turun ke sekitar 7 °C.

**Memahami hasil.** Proses ini endoterm, tetapi tetap berlangsung dengan sendirinya. Jadi kalor saja tidak menentukan apakah suatu proses terjadi spontan. Kantong penghangat (eksoterm) dan kompres dingin (endoterm) sama-sama spontan. Penentu arah proses yang sebenarnya adalah **entropi**, pokok bahasan Bab 5.
:::

::: {.kuis}
**Kuis cepat 4.7** Mengapa $\Delta_\text{f}H^\circ$ intan tidak nol (nilainya +1,9 kJ mol⁻¹), padahal intan adalah karbon murni?
:::


## 4.8 Entalpi ikatan

Entalpi pembentukan memberi kalor reaksi dengan teliti, asalkan semua zatnya tercantum dalam tabel. Bagaimana bila kita merancang molekul baru yang belum pernah dibuat? Kimiawan memerlukan cara menaksir kalor reaksi dari struktur molekulnya saja. Cara itu berangkat dari gambaran yang sangat kimiawi: reaksi adalah pemutusan ikatan lama dan pembentukan ikatan baru.

Untuk memutus ikatan diperlukan energi; ketika ikatan terbentuk, energi dilepaskan. **Entalpi ikatan** adalah perubahan entalpi untuk memutus satu mol ikatan tertentu dalam fase gas, misalnya $\text{H–H}(g) \to 2\text{H}(g)$, Δ*H* = +436 kJ mol⁻¹. Untuk molekul diatomik, nilai ini tepat. Untuk ikatan dalam molekul poliatom, misalnya C–H, nilainya sedikit berbeda dari satu molekul ke molekul lain, karena lingkungan ikatan memengaruhi kekuatannya. Tabel karena itu memberi **entalpi ikatan rata-rata** dari banyak molekul.

| Ikatan | kJ mol⁻¹ | Ikatan | kJ mol⁻¹ | Ikatan | kJ mol⁻¹ |
|---|---|---|---|---|---|
| H–H | 436 | C–C | 348 | O–H | 463 |
| C–H | 412 | C=C | 612 | O=O | 498 |
| N–H | 388 | C≡C | 837 | C=O (dalam CO₂) | 799 |
| C–Cl | 338 | N≡N | 945 | H–Cl | 431 |
| Cl–Cl | 242 | C–O | 360 | | |

Tabel 4.2 Entalpi ikatan rata-rata.

Dengan tabel ini, entalpi reaksi fase gas ditaksir sebagai energi yang diperlukan untuk memutus semua ikatan pereaksi dikurangi energi yang dilepaskan ketika semua ikatan hasil terbentuk:

$$
\Delta_\text{r}H \approx \sum D(\text{ikatan diputus}) - \sum D(\text{ikatan dibentuk}) . \qquad \text{(4.8)}
$$

Reaksi eksoterm bila ikatan yang terbentuk lebih kuat daripada yang diputus. Itulah inti pembakaran: ikatan C=O dalam CO₂ dan O–H dalam air termasuk ikatan terkuat yang dapat dibentuk karbon, hidrogen, dan oksigen.

![Gambar 4.4 Taksiran entalpi pembakaran metana dari entalpi ikatan. Semua ikatan pereaksi diputus (naik), lalu semua ikatan hasil dibentuk (turun). Beda kedua langkah memberi Δ$_\text{r}$H; karena dipakai entalpi ikatan rata-rata, hasilnya hanya taksiran (Contoh 4.14).](fig/b04-ikatan.png){width=80%}

::: {.contoh}
**Contoh 4.14 · Menaksir pembakaran metana**

Taksir $\Delta_\text{r}H$ untuk $\text{CH}_4(g) + 2\text{O}_2(g) \to \text{CO}_2(g) + 2\text{H}_2\text{O}(g)$ dari Tabel 4.2, lalu bandingkan dengan nilai dari entalpi pembentukan.

**Penyelesaian.** Diputus: 4 C–H dan 2 O=O, $4(412) + 2(498) = 2644$ kJ. Dibentuk: 2 C=O dan 4 O–H, $2(799) + 4(463) = 3450$ kJ. Maka $\Delta_\text{r}H \approx 2644 - 3450 = -806$ kJ mol⁻¹.

Dari Tabel 4.1, dengan air berupa gas: $-393{,}51 + 2(-241{,}83) - (-74{,}81) = -802{,}4$ kJ mol⁻¹.

**Memahami hasil.** Taksiran meleset hanya 0,5%, sangat baik untuk cara yang tidak memerlukan data apa pun selain struktur molekul. Perhatikan bahwa air harus dianggap **gas**; entalpi ikatan hanya berlaku untuk fase gas, dan bila air cair yang terbentuk, kalor pengembunan harus ditambahkan terpisah.
:::

::: {.contoh}
**Contoh 4.15 · Batas ketelitian entalpi ikatan rata-rata**

Taksir $\Delta_\text{r}H$ untuk klorinasi metana, $\text{CH}_4(g) + \text{Cl}_2(g) \to \text{CH}_3\text{Cl}(g) + \text{HCl}(g)$, lalu bandingkan dengan nilai dari entalpi pembentukan ($\Delta_\text{f}H^\circ$ CH₃Cl = −81,9; HCl = −92,31 kJ mol⁻¹).

**Penyelesaian.** Hanya ikatan yang berubah yang perlu dihitung. Diputus: C–H dan Cl–Cl, $412 + 242 = 654$ kJ. Dibentuk: C–Cl dan H–Cl, $338 + 431 = 769$ kJ. Taksiran: $654 - 769 = -115$ kJ mol⁻¹. Dari entalpi pembentukan: $-81{,}9 - 92{,}31 - (-74{,}81) = -99{,}4$ kJ mol⁻¹.

**Memahami hasil.** Kali ini taksirannya meleset 16 kJ, sekitar 16%. Kesalahan terbesar berasal dari entalpi ikatan C–Cl dan C–H yang dipakai, yang merupakan rata-rata dari banyak molekul lain dan tidak persis berlaku dalam CH₃Cl. Entalpi ikatan rata-rata baik untuk taksiran cepat dan untuk memahami **mengapa** suatu reaksi eksoterm, tetapi untuk angka yang teliti selalu pakai entalpi pembentukan.
:::

::: {.dalam}
**Lebih dalam: siklus Born–Haber dan entalpi kisi.** Entalpi ikatan menggambarkan molekul kovalen. Untuk padatan ionik seperti NaCl, besaran yang setara adalah **entalpi kisi** $\Delta_\text{L}H$: perubahan entalpi untuk memecah satu mol padatan menjadi ion-ionnya dalam fase gas, $\text{NaCl}(s) \to \text{Na}^+(g) + \text{Cl}^-(g)$. Besaran ini tidak dapat diukur langsung, karena tidak ada cara memanaskan garam sampai terurai bersih menjadi ion gas. Hukum Hess memberi jalan memutar. Kita bentuk ion-ion gas dari unsur-unsurnya melalui empat langkah yang masing-masing dapat diukur, lalu bandingkan dengan jalan lain yang melewati NaCl padat:

| Langkah | Δ*H* (kJ mol⁻¹) |
|---|---|
| Sublimasi: Na(s) → Na(g) | +107,3 |
| Ionisasi: Na(g) → Na⁺(g) + e⁻ | +495,8 |
| Atomisasi: ½Cl₂(g) → Cl(g) | +121,7 |
| Penangkapan elektron: Cl(g) + e⁻ → Cl⁻(g) | −348,6 |
| Pembentukan: Na(s) + ½Cl₂(g) → NaCl(s) | −411,2 |

![Gambar 4.5 Siklus Born–Haber untuk NaCl. Jalan bertangga (biru dan hijau) dan jalan langsung (pembentukan lalu memecah kisi) menghubungkan keadaan awal dan akhir yang sama, sehingga entalpi kisi dapat dihitung dari besaran yang terukur.](fig/b04-bornhaber.png){width=90%}

Jalan "unsur → ion gas" melalui empat langkah pertama dan jalan "unsur → NaCl(s) → ion gas" harus memberi Δ*H* total yang sama. Karena itu
$$
\Delta_\text{L}H = 107{,}3 + 495{,}8 + 121{,}7 - 348{,}6 - (-411{,}2) = +787{,}4\ \text{kJ mol}^{-1} .
$$
Angka sebesar ini menjelaskan mengapa garam dapur baru meleleh pada 801 °C. Ia juga menjelaskan mengapa NaCl larut dalam air, tetapi tidak dalam heksana: air menebus energi kisi itu dengan kalor hidrasi ion yang hampir sama besarnya. Ada satu penyederhanaan kecil. Energi ionisasi dan afinitas elektron sebenarnya diukur sebagai energi pada 0 K. Koreksinya ke entalpi pada 298 K hanya beberapa kJ mol⁻¹, dan koreksi kedua langkah itu saling menghapus.
:::

::: {.kuis}
**Kuis cepat 4.8** Mengapa entalpi ikatan C=C (612 kJ mol⁻¹) kurang dari dua kali entalpi ikatan C–C (348 kJ mol⁻¹)? Petunjuk: ingat ikatan σ dan π.
:::


## 4.9 Ketergantungan entalpi reaksi pada suhu: hukum Kirchhoff

Tabel memberi entalpi reaksi pada 298 K, tetapi banyak reaksi industri berlangsung pada suhu yang jauh lebih tinggi. Sintesis amonia, misalnya, dilakukan sekitar 450 °C. Apakah entalpi reaksinya sama dengan pada suhu kamar?

Bayangkan dua jalan dari pereaksi pada 298 K ke hasil pada suhu *T*. Jalan pertama: reaksikan pada 298 K, lalu panaskan hasilnya sampai *T*. Jalan kedua: panaskan pereaksi sampai *T*, lalu reaksikan pada *T*. Karena entalpi fungsi keadaan, kedua jalan harus memberi perubahan total yang sama. Pemanasan hasil dan pemanasan pereaksi memerlukan kalor yang berbeda bila kapasitas kalornya berbeda, dan selisih itu harus muncul sebagai perbedaan entalpi reaksi pada kedua suhu:

::: {.inti}
$$
\Delta_\text{r}H^\circ(T_2) = \Delta_\text{r}H^\circ(T_1) + \Delta_\text{r}C_p^\circ\,(T_2 - T_1) , \qquad \Delta_\text{r}C_p^\circ = \sum_\text{hasil}\nu C_{p,\text{m}}^\circ - \sum_\text{pereaksi}\nu C_{p,\text{m}}^\circ \qquad \text{(4.9)}
$$
**Hukum Kirchhoff**, bila $\Delta_\text{r}C_p^\circ$ dianggap tidak bergantung pada suhu.
:::

Biasanya $\Delta_\text{r}C_p^\circ$ hanya beberapa puluh J K⁻¹ mol⁻¹, sehingga perubahan Δ*H* untuk selisih suhu ratusan kelvin hanya beberapa kilojoule. Untuk perhitungan kasar, entalpi reaksi sering dianggap tetap; untuk perancangan reaktor, koreksi Kirchhoff diperlukan.

::: {.contoh}
**Contoh 4.16 · Sintesis amonia pada suhu reaktor**

Untuk $\text{N}_2(g) + 3\text{H}_2(g) \to 2\text{NH}_3(g)$, $\Delta_\text{r}H^\circ(298\ \text{K}) = -92{,}22$ kJ mol⁻¹. Kapasitas kalor molar (J K⁻¹ mol⁻¹): N₂ 29,12; H₂ 28,82; NH₃ 35,06. Taksir $\Delta_\text{r}H^\circ$ pada 723 K.

**Penyelesaian.** $\Delta_\text{r}C_p^\circ = 2(35{,}06) - 29{,}12 - 3(28{,}82) = -45{,}46$ J K⁻¹ mol⁻¹. Dari (4.9):
$$
\Delta_\text{r}H^\circ(723\ \text{K}) = -92{,}22 + (-45{,}46 \times 10^{-3})(723 - 298)\ \text{kJ mol}^{-1} = -111{,}5\ \text{kJ mol}^{-1} .
$$

**Memahami hasil.** Pada suhu reaktor, reaksi melepaskan sekitar 20% lebih banyak kalor. Taksiran ini kasar karena kapasitas kalor sebenarnya naik dengan suhu, tetapi arahnya benar. Kalor reaksi yang besar ini harus terus diambil dari reaktor agar suhunya tidak naik, karena seperti akan kita lihat di Bab 12, suhu yang terlalu tinggi mengurangi hasil amonia.
:::

![Gambar 4.6 Entalpi penguapan air dari 0 °C sampai 100 °C. Garis lurus adalah hukum Kirchhoff dengan Δ$C_p$ tetap, dihitung dari nilai di 100 °C; titik adalah data terukur. Pendekatan Δ$C_p$ tetap sudah sangat baik dalam rentang 100 K ini.](fig/b04-kirchhoff.png){width=74%}

::: {.contoh}
**Contoh 4.17 · Mengapa air lebih sukar menguap pada suhu rendah**

$\Delta_\text{vap}H^\circ$ air pada 25 °C adalah 44,01 kJ mol⁻¹. Dengan $C_{p,\text{m}}$ air cair 75,29 dan uap air 33,58 J K⁻¹ mol⁻¹, taksir $\Delta_\text{vap}H$ pada 100 °C.

**Penyelesaian.** $\Delta C_p = 33{,}58 - 75{,}29 = -41{,}71$ J K⁻¹ mol⁻¹. Maka $\Delta_\text{vap}H(373\ \text{K}) = 44{,}01 + (-41{,}71 \times 10^{-3})(75) = 40{,}88$ kJ mol⁻¹.

**Memahami hasil.** Nilai terukurnya 40,66 kJ mol⁻¹, selisih hanya 0,5%. Penjelasan molekulnya: air cair menyimpan banyak energi dalam ikatan hidrogennya yang meregang dan putus ketika dipanaskan (kapasitas kalornya besar), sedangkan uap tidak. Makin panas air cair, makin banyak ikatan hidrogennya yang sudah putus, sehingga makin sedikit energi yang diperlukan untuk menguapkannya. Inilah jawaban pertanyaan yang tertunda di Contoh 4.7.
:::

::: {.kuis}
**Kuis cepat 4.9** Bila $\Delta_\text{r}C_p^\circ = 0$, bagaimana entalpi reaksi berubah dengan suhu?
:::


## 4.10 Termokimia pembakaran dan bahan bakar

Sekarang kita dapat menjawab pertanyaan pembuka tentang bahan bakar. Untuk membandingkan bahan bakar, yang penting bukan entalpi pembakaran per mol, melainkan **per gram** (untuk kendaraan yang harus mengangkat bahan bakarnya) atau **per liter** (untuk tangki yang ruangnya terbatas). Gambar 4.7 membandingkan beberapa bahan bakar per gram.

![Gambar 4.7 Entalpi pembakaran spesifik beberapa bahan bakar (air sebagai cairan). Hidrogen paling unggul per gram; senyawa yang sudah mengandung oksigen, seperti etanol dan glukosa, melepaskan energi jauh lebih sedikit.](fig/b04-bahanbakar.png){width=70%}

Dua pola terlihat jelas, dan keduanya dapat dipahami dari entalpi ikatan.

Pertama, **hidrogen unggul per gram** karena atomnya sangat ringan dan ikatan O–H yang terbentuk sangat kuat. Per massa, tidak ada bahan bakar kimia biasa yang menandinginya. Itulah sebabnya hidrogen cair dipakai sebagai bahan bakar tahap atas roket.

Kedua, **senyawa yang sudah mengandung oksigen melepaskan energi lebih sedikit**. Etanol dan glukosa dapat dipandang sebagai hidrokarbon yang sebagian sudah "terbakar": sebagian atom karbon dan hidrogennya sudah terikat pada oksigen. Makin banyak oksigen dalam molekul bahan bakar, makin sedikit energi yang tersisa untuk dilepaskan. Tubuh kita menyimpan energi jangka panjang dalam lemak, yang hampir tidak mengandung oksigen (sekitar 9 kkal g⁻¹), bukan dalam karbohidrat (sekitar 4 kkal g⁻¹), karena alasan yang sama.

Tetapi per liter, keadaannya berbalik. Hidrogen adalah gas yang sangat ringan; satu liter hidrogen pada 1 bar dan 25 °C hanya mengandung sekitar 11,5 kJ energi pembakaran, sedangkan satu liter bensin mengandung sekitar 34 000 kJ. Bahkan bila hidrogen dimampatkan sampai 700 bar, seperti pada tangki mobil hidrogen, satu liternya hanya membawa sekitar 6 MJ, seperenam bensin. Inilah tantangan teknis terbesar kendaraan hidrogen.

::: {.contoh}
**Contoh 4.18 · Kalor dari kantong penghangat tangan**

Kantong penghangat tangan bekerja dengan mengoksidasi besi menjadi Fe₂O₃: $4\text{Fe}(s) + 3\text{O}_2(g) \to 2\text{Fe}_2\text{O}_3(s)$. (a) Hitung $\Delta_\text{r}H^\circ$ dari Tabel 4.1. (b) Berapa kalor yang dilepaskan per gram besi? (c) Sebuah kantong berisi 20 g serbuk besi. Bila kantong melepaskan kalornya merata selama 6 jam, berapa daya rata-ratanya?

**Penyelesaian.** (a) $\Delta_\text{r}H^\circ = 2(-824{,}2) = -1648{,}4$ kJ mol⁻¹.

(b) Per gram besi: $1648{,}4/(4 \times 55{,}85) = 7{,}38$ kJ g⁻¹.

(c) Kalor total $20 \times 7{,}38 = 148$ kJ; daya $1{,}48 \times 10^5\ \text{J}/(6 \times 3600\ \text{s}) = 6{,}8$ W.

**Memahami hasil.** Daya beberapa watt, kira-kira kalor yang dilepaskan sebuah lampu LED kecil, cukup untuk menghangatkan tangan. Reaksinya sama dengan perkaratan besi biasa; garam dan karbon aktif di dalam kantong hanya mempercepatnya dari bertahun-tahun menjadi beberapa jam. Teka-teki pembuka kini terjawab sebagian: kita dapat menghitung kalor kedua kantong dari tabel. Mengapa kompres dingin tetap bekerja walaupun menyerap kalor adalah pertanyaan untuk Bab 5.
:::

::: {.kuis}
**Kuis cepat 4.10** Metanol (CH₃OH) dan etana (C₂H₆) mempunyai massa molar yang hampir sama. Mana yang kamu duga melepaskan energi lebih banyak per gram ketika dibakar, dan mengapa?
:::


## 4.11 Entalpi pelarutan dan hidrasi ion

Contoh 4.13 memakai entalpi pelarutan NH₄NO₃ (+25,7 kJ mol⁻¹) sebagai data begitu saja. Mengapa sebagian garam mendinginkan air ketika larut (NH₄NO₃, KCl), sedangkan yang lain memanaskannya (NaOH, CaCl₂), dan NaCl hampir tidak mengubah suhu sama sekali? Jawabannya adalah persaingan dua besaran yang sangat besar, yang hampir saling menghapus.

### Siklus pelarutan

Melarutkan garam ionik dapat dibayangkan sebagai dua langkah (Gambar 4.8). Mula-mula kisi kristal dipecah menjadi ion-ion dalam fase gas; langkah ini menyerap **entalpi kisi** Δ$_\text{L}$*H* yang besar (subbab 4.8). Lalu setiap ion gas dimasukkan ke dalam air dan dikelilingi molekul air yang mengarahkan dipolnya ke ion; langkah ini melepas **entalpi hidrasi** Δ$_\text{hyd}$*H*. Menurut hukum Hess,
$$
\Delta_\text{sol}H = \Delta_\text{L}H + \Delta_\text{hyd}H . \qquad \text{(4.10)}
$$
Untuk NaCl, Δ$_\text{L}$*H* = +787,4 kJ mol⁻¹ dan entalpi pelarutannya terukur +3,9 kJ mol⁻¹, sehingga entalpi hidrasi kedua ion bersama-sama adalah −783,5 kJ mol⁻¹. Dua angka sebesar hampir 800 kJ mol⁻¹ saling menghapus sampai tinggal 4 kJ mol⁻¹. Karena itu tanda entalpi pelarutan sangat peka: perubahan kecil ukuran atau muatan ion dapat membalik tandanya.

![Gambar 4.8 Siklus pelarutan NaCl. Memecah kisi menyerap 787,4 kJ mol⁻¹; menghidrasi kedua ion melepas 783,5 kJ mol⁻¹. Selisih kecil keduanya adalah entalpi pelarutan.](fig/b04-pelarutan.png){width=76%}

Apa yang menentukan besarnya entalpi hidrasi? Ion kecil dan bermuatan besar menarik dipol air paling kuat, karena medan listrik di permukaannya paling besar. Entalpi hidrasi Li⁺ jauh lebih negatif daripada Cs⁺, dan Mg²⁺ jauh lebih negatif daripada Na⁺. Itulah sebabnya garam litium dan magnesium cenderung melarut secara eksoterm, dan mengapa ion-ion itu dalam larutan selalu membawa selubung air yang terikat erat.

### Entalpi pembentukan ion dalam larutan

Sama seperti energi Gibbs (subbab 12.9), entalpi pembentukan satu jenis ion tidak dapat diukur sendirian, karena larutan selalu netral. Konvensinya sama: Δ$_\text{f}$*H*°(H⁺, aq) = 0. Dengan acuan ini, ion lain mempunyai nilai tabel, dan entalpi pelarutan garam pada pengenceran tak hingga dihitung seperti entalpi reaksi biasa dengan (4.7).

| Spesies | Δ$_\text{f}$*H*° (kJ mol⁻¹) | Spesies | Δ$_\text{f}$*H*° (kJ mol⁻¹) |
|---|---|---|---|
| Na⁺(aq) | −240,12 | NaCl(s) | −411,15 |
| K⁺(aq) | −252,38 | KCl(s) | −436,75 |
| NH₄⁺(aq) | −132,51 | NH₄NO₃(s) | −365,56 |
| Cl⁻(aq) | −167,16 | NaOH(s) | −425,61 |
| OH⁻(aq) | −229,99 | NO₃⁻(aq) | −205,0 |

Tabel 4.3 Entalpi pembentukan standar beberapa ion dalam air (pengenceran tak hingga) dan garam padatnya, pada 25 °C.

::: {.contoh}
**Contoh 4.19 · Garam yang mendinginkan dan garam yang memanaskan**

Dari Tabel 4.3, hitung entalpi pelarutan pada pengenceran tak hingga untuk NaCl, KCl, NaOH, dan NH₄NO₃. Bandingkan nilai NH₄NO₃ dengan +25,7 kJ mol⁻¹ pada Contoh 4.13.

**Penyelesaian.** Untuk $\text{NaCl}(s) \to \text{Na}^+(aq) + \text{Cl}^-(aq)$:
$$
\Delta_\text{sol}H^\circ = (-240{,}12) + (-167{,}16) - (-411{,}15) = +3{,}87\ \text{kJ mol}^{-1} .
$$
Dengan cara yang sama: KCl +17,2 kJ mol⁻¹; NaOH −44,5 kJ mol⁻¹; NH₄NO₃ +28,1 kJ mol⁻¹.

**Memahami hasil.** KCl dan NH₄NO₃ menyerap kalor saat larut, sehingga larutannya mendingin; NaOH melepas banyak kalor, dan melarutkan butiran NaOH memang dapat membuat gelas panas. Nilai NH₄NO₃ dari tabel (+28,1) sedikit lebih besar daripada +25,7 kJ mol⁻¹ yang dipakai di Contoh 4.13. Keduanya benar: tabel memberi nilai pada pengenceran tak hingga, sedangkan kompres dingin membuat larutan pekat, dan entalpi pelarutan bergantung pada konsentrasi akhir. Selisihnya disebut **entalpi pengenceran**, yaitu kalor yang menyertai penambahan pelarut pada larutan yang sudah ada. Untuk garam yang sangat mudah larut seperti NH₄NO₃, besarnya beberapa kJ mol⁻¹.
:::

Mengapa KCl, yang entalpi pelarutannya +17 kJ mol⁻¹, tetap larut dengan mudah? Karena pelarutan menaikkan entropi: ion yang tadinya terkunci di kisi kristal menjadi bebas bergerak di larutan. Bab 6 dan 7 akan memperlihatkan bahwa yang menentukan apakah garam larut adalah Δ*G* = Δ*H* − *T*Δ*S*, bukan Δ*H* saja. Entalpi pelarutan hanya menentukan apakah larutan menjadi hangat atau dingin.

::: {.kuis}
**Kuis cepat 4.11** Entalpi kisi LiF (1037 kJ mol⁻¹) jauh lebih besar daripada CsF (744 kJ mol⁻¹), tetapi entalpi pelarutan keduanya kecil. Apa yang dapat kamu simpulkan tentang entalpi hidrasi Li⁺ dibanding Cs⁺?
:::

### Menuju bab berikutnya

Hukum pertama dan entalpi memungkinkan kita menghitung berapa energi yang dipertukarkan dalam setiap proses. Tetapi keduanya tidak dapat menjawab pertanyaan yang lebih mendasar: **ke arah mana** suatu proses berjalan dengan sendirinya? Kalor mengalir dari benda panas ke benda dingin, tidak pernah sebaliknya, walaupun hukum pertama mengizinkan keduanya. Kompres dingin menyerap kalor, tetapi tetap bekerja. Bab 5 memperkenalkan hukum kedua termodinamika dan besaran yang menentukan arah semua perubahan: **entropi**.

