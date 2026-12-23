## 9.3 Kerja maksimum

Pada Contoh 9.2 kita menemukan bahwa listrik terbesar dari satu mol seng adalah 320,48 kJ. Hitung sekarang $\Delta H - T\Delta S$ untuk reaksi yang sama. Hasilnya $-350{,}46 - 298{,}15(-0{,}10056) = -320{,}48$ kJ. Kedua angka itu sama karena keduanya berasal dari ketaksamaan yang sama, dan kali ini kita ikutkan kerjanya sejak awal.

Hukum pertama memberi $dq = dU - dw$. Masukkan ke $dq - T\,dS \le 0$, dan pada suhu tetap kita peroleh $dU - T\,dS \le dw$, yaitu

$$
\Delta A \le w \qquad (T\ \text{tetap}).
$$

Kerja *w* di sini mencakup semua jenis kerja. Pada tekanan tetap, sebagian kerja itu adalah kerja mendorong udara, $-p\Delta V$. Bagian ini terjadi begitu saja ketika volume berubah dan biasanya tidak dapat kita manfaatkan. Pisahkan dari kerja lainnya, $w = -p\Delta V + w_\text{lain}$. Karena $\Delta G = \Delta A + p\Delta V$ pada tekanan tetap, sisanya memberi

$$
\Delta G \le w_\text{lain} \qquad (T, p\ \text{tetap}).
$$

::: {.inti}
Untuk proses yang menghasilkan kerja, *w* negatif, sehingga batasnya paling mudah dibaca dari besarnya.

$$
|w|_\text{maks} = -\Delta A \ \ (T\ \text{tetap}), \qquad |w_\text{lain}|_\text{maks} = -\Delta G \ \ (T, p\ \text{tetap}). \qquad \text{(9.4)}
$$

Batas itu dicapai hanya bila prosesnya reversibel. Untuk proses yang harus dipaksa, Δ*G* positif dan menyatakan kerja paling sedikit yang harus dibayar.
:::

Kata "bebas" pada **energi bebas** berasal dari sini. Dari seluruh Δ*H*, bagian sebesar Δ*G* boleh diubah menjadi kerja apa pun, sedangkan sisanya, $T\Delta S$, terikat pada kalor.

::: {.contoh}
**Contoh 9.12 · Berapa kerja di dalam tabung udara bertekanan?**

Tabung 1,00 L berisi udara 10,0 bar pada 298 K. Udara itu dimuaikan sampai 1,00 bar pada suhu tetap. Berapa kerja terbesar yang dilakukan udara? Berapa yang dapat dipakai untuk mengangkat beban bila di luar ada atmosfer 1,00 bar?

**Perkiraan.** Hasil kali *pV* besarnya 1,0 kJ. Kerja isotermalnya beberapa kali angka itu, dan sebagian dipakai untuk menyingkirkan udara luar.

**Penyelesaian.** Untuk gas ideal pada suhu tetap $\Delta U = 0$ dan

$$
\Delta A = -nRT\ln\frac{V_2}{V_1} = -p_1V_1\ln 10 = -(10{,}0 \times 10^5)(1{,}00 \times 10^{-3})(2{,}303) = -2\,303\ \text{J}.
$$

Volumenya menjadi 10,0 L, sehingga atmosfer terdorong 9,00 L dan menerima $(1{,}00 \times 10^5)(9{,}00 \times 10^{-3}) = 900$ J. Sisanya 1 403 J.

**Memahami hasil.** Udara melakukan 2 303 J, tetapi pemilik tabung hanya memperoleh 1 403 J. Energi dalam udara tidak berkurang sama sekali. Seluruh kerja itu berasal dari kalor lingkungan, dan yang habis adalah kemampuan udara untuk memuai. Itulah yang diukur oleh Δ*A*.
:::

### Dari energi Gibbs ke tegangan

Bila kerja lainnya berupa listrik, satu mol reaksi yang mengalirkan *z* mol elektron pada tegangan *E* melakukan kerja $zFE$. Pada keadaan reversibel,

$$
\Delta_\text{r}G = -zFE . \qquad \text{(9.5)}
$$

Tegangan *E* di sini adalah tegangan ketika arusnya mendekati nol. Begitu arus mengalir, tegangan yang terukur lebih rendah dan selisihnya menjadi kalor.

::: {.contoh}
**Contoh 9.13 · Sel bahan bakar hidrogen**

Untuk $\text{H}_2\text{(g)} + \tfrac12\text{O}_2\text{(g)} \rightarrow \text{H}_2\text{O(l)}$ pada 298 K, $\Delta_\text{r}H^\circ = -285{,}8$ kJ mol⁻¹ dan $\Delta_\text{r}S^\circ = -163{,}3$ J K⁻¹ mol⁻¹. Hitung kerja listrik terbesar, tegangannya, dan bagian Δ*H* yang dapat menjadi listrik. Bandingkan dengan sel yang bekerja pada 0,70 V.

**Perkiraan.** Suku $T\Delta S$ sekitar 49 kJ, sehingga listrik terbesarnya sekitar 237 kJ. Seperti seng, setiap mol hidrogen memberi dua mol elektron.

**Penyelesaian.** $\Delta_\text{r}G^\circ = -285{,}83 + 298{,}15(0{,}16331) = -237{,}1$ kJ mol⁻¹. Tegangannya $237\,140/(2 \times 96\,485) = 1{,}229$ V. Bagian yang dapat menjadi listrik $237{,}1/285{,}8 = 83\%$.

Pada 0,70 V listriknya $2(96\,485)(0{,}70) = 135{,}1$ kJ. Kalor yang dibuang $285{,}8 - 135{,}1 = 150{,}8$ kJ, dan efisiensinya terhadap Δ*H* 47%.

**Memahami hasil.** Dari 150,8 kJ kalor itu, 48,7 kJ tidak dapat dihindari. Sisanya, 102,1 kJ, adalah $T$ dikali entropi yang dihasilkan, yaitu kerja yang hilang menurut 7.8. Insinyur hanya dapat memperebutkan bagian kedua.
:::

![Gambar 9.6 Pembagian Δ*H* pada tiga sel. Bagian listrik dan kalor wajib ditentukan oleh termodinamika. Bagian kerja yang hilang ditentukan oleh perancangnya. Glukosa berbeda karena entropinya naik, sehingga listrik terbesarnya melebihi Δ*H*.](fig/neraca.png){width=94%}

::: {.contoh}
**Contoh 9.14 · Membayar kembali**

Reaksi pada Contoh 9.13 dibalik untuk membuat hidrogen dari air. Berapa listrik paling sedikit per mol H₂? Apa yang terjadi pada kalornya bila elektroliser bekerja pada 1,35 V dan pada 1,80 V?

**Perkiraan.** Listrik terkecilnya 237 kJ, padahal energi yang tersimpan 286 kJ. Kekurangannya harus datang sebagai kalor.

**Penyelesaian.** Pada 1,35 V listriknya $2(96\,485)(1{,}35) = 260{,}5$ kJ. Masih kurang 25,3 kJ dari 285,8 kJ, sehingga sel mengambil kalor dari lingkungan dan cenderung mendingin. Pada 1,80 V listriknya 347,3 kJ, dan 61,5 kJ berlebih terbuang sebagai kalor. Batas di antara keduanya $285\,830/(2 \times 96\,485) = 1{,}481$ V.

**Memahami hasil.** Elektroliser mempunyai dua angka penting. Di bawah 1,229 V reaksi tidak berjalan. Di antara 1,229 V dan 1,481 V reaksi berjalan sambil menyerap kalor. Di atas 1,481 V sel harus didinginkan. Elektroliser yang menghasilkan hidrogen dengan cepat hampir selalu berada di daerah ketiga.
:::

Baterai yang mengambil kalor dari ruangan mungkin terdengar aneh. Pengamatan semacam itulah yang dahulu membuat para ilmuwan sadar bahwa kalor reaksi bukan ukuran kerja.

::: {.ilmuwan}
**Jejak ilmuwan · Gibbs dan sel yang mendingin**

Pada dasawarsa 1870-an banyak orang menganggap tegangan sel dapat dihitung langsung dari kalor reaksinya. Josiah Willard Gibbs memeriksa anggapan itu dengan data kalorimeter Pierre Antoine Favre. Untuk sel Daniell, kerja listriknya 24 327 kalori sedangkan energi sel berkurang 25 394 kalori. Selisihnya hanya 4%, sehingga anggapan lama tampak benar.

Gibbs lalu menunjukkan sel lain, dengan asam nitrat yang agak encer. Kerja listriknya 46 781 kalori, padahal energinya berkurang hanya 41 824 kalori. Sel itu memberi hampir seperdelapan lebih banyak daripada yang dapat dijelaskan oleh energinya, dan 4 957 kalori kekurangannya diserap sebagai kalor dari sekitarnya. Satu sel yang mendingin lebih banyak bercerita daripada kecocokan pada sel Daniell.

*Pelajaran untuk kita.* Gibbs tidak berhenti pada data yang mendukung. Ia mencari kasus yang akan menggugurkan anggapan itu bila anggapannya salah, dan menemukannya di dalam tabel yang sudah diterbitkan orang lain.
:::

::: {.contoh}
**Contoh 9.15 · Sarapan sebagai bahan bakar**

Oksidasi glukosa, $\text{C}_6\text{H}_{12}\text{O}_6\text{(s)} + 6\text{O}_2\text{(g)} \rightarrow 6\text{CO}_2\text{(g)} + 6\text{H}_2\text{O(l)}$, mempunyai $\Delta_\text{r}H^\circ = -2\,803$ kJ mol⁻¹ dan $\Delta_\text{r}S^\circ = +259$ J K⁻¹ mol⁻¹. Hitung kerja terbesar per mol pada 298 K. Dari mana kelebihannya atas Δ*H*?

**Perkiraan.** Entropi sistem naik, jadi $T\Delta S$ positif dan kerja terbesarnya melebihi 2 803 kJ.

**Penyelesaian.** $\Delta_\text{r}G^\circ = -2\,803 - 298{,}15(0{,}259) = -2\,880$ kJ mol⁻¹. Kelebihannya 77 kJ diambil sebagai kalor dari lingkungan.

**Memahami hasil.** Hukum kedua tidak dilanggar. Entropi lingkungan turun 259 J K⁻¹ ketika memberikan kalor itu, dan entropi sistem naik sebanyak yang sama. Tubuh kita tentu jauh dari reversibel. Sebagian besar dari 2 880 kJ akhirnya menjadi kalor, dan itulah sebabnya badan kita hangat.
:::

### Meminjam dorongan dari reaksi lain

Energi Gibbs adalah fungsi keadaan, sehingga nilainya dapat dijumlahkan seperti entalpi pada hukum Hess. Akibatnya reaksi yang tidak mungkin berjalan sendiri dapat dijalankan bila digabungkan dengan reaksi lain yang dorongannya lebih besar.

::: {.contoh}
**Contoh 9.16 · Langkah pertama di dalam sel**

Sel memulai pemecahan glukosa dengan menempelkan gugus fosfat. Pada keadaan standar biokimia (298 K, pH 7),

$$
\begin{aligned}
\text{glukosa} + \text{fosfat} &\rightarrow \text{glukosa-6-fosfat} + \text{H}_2\text{O} & \Delta G^{\circ\prime} &= +14{,}2\ \text{kJ mol}^{-1}\\
\text{ATP} + \text{H}_2\text{O} &\rightarrow \text{ADP} + \text{fosfat} & \Delta G^{\circ\prime} &= -30{,}5\ \text{kJ mol}^{-1}
\end{aligned}
$$

Hitung nilai untuk gabungannya. Apakah kedua reaksi cukup berlangsung di dalam sel yang sama supaya saling membantu?

**Perkiraan.** Reaksi kedua lebih kuat, jadi jumlahnya negatif sekitar 16 kJ.

**Penyelesaian.** $14{,}2 - 30{,}5 = -16{,}3$ kJ mol⁻¹ untuk glukosa + ATP → glukosa-6-fosfat + ADP.

**Memahami hasil.** Penjumlahan ini berlaku hanya bila kedua reaksi benar-benar terhubung. Bila ATP terurai sendiri di satu tempat dan glukosa berada di tempat lain, 30,5 kJ itu menjadi kalor dan glukosa tidak berubah. Enzim heksokinase memindahkan gugus fosfat langsung dari ATP ke glukosa, sehingga yang terjadi adalah satu reaksi tunggal.
:::

![Gambar 9.7 Reaksi berpasangan. Langkah pertama mendaki 14,2 kJ mol⁻¹ dan langkah kedua menurun 30,5 kJ mol⁻¹. Reaksi gabungannya turun 16,3 kJ mol⁻¹.](fig/atp.png){width=80%}

::: {.contoh}
**Contoh 9.17 · Ongkos cahaya**

Tumbuhan membuat glukosa dari CO₂ dan air, kebalikan Contoh 9.15. Klorofil menyerap cahaya merah 680 nm. (a) Hitung energi satu mol foton. (b) Paling sedikit berapa mol foton diperlukan? (c) Tumbuhan nyata memakai sekitar 48 mol foton per mol glukosa. Berapa bagian energinya yang tersimpan?

**Perkiraan.** Satu mol foton merah membawa hampir 200 kJ, sehingga diperlukan belasan mol untuk 2 880 kJ.

**Penyelesaian.** (a) $E = N_\text{A}hc/\lambda = 175{,}9$ kJ mol⁻¹. (b) $2\,880/175{,}9 = 16{,}4$, jadi sedikitnya 17 mol foton bila jumlahnya harus bulat untuk setiap molekul glukosa. (c) $2\,880/(48 \times 175{,}9) = 34\%$.

**Memahami hasil.** Tanda Δ*G* positif tidak berarti fotosintesis mustahil. Cahaya memasok kerjanya. Sebagai perkiraan pertama kita menganggap seluruh energi foton tersedia sebagai kerja. Angka 34% dihitung terhadap foton merah yang diserap. Terhadap seluruh cahaya Matahari yang jatuh ke daun, bagiannya jauh lebih kecil.
:::

::: {.otak}
**Otak-atik · Lampu dari baterai seng**

Baterai alat bantu dengar berukuran besar mempunyai kapasitas 620 mAh dan massa 1,8 g. Pada tegangan 1,3 V, hitung energi listriknya dan massa seng yang terpakai. Kemudian hitung energi listrik per gram baterai. Bandingkan massa sengnya dengan massa oksigen yang diambil dari udara. Mengapa baterai yang "menghirup" salah satu pereaksinya dapat dibuat begitu ringan?

Sebagai pegangan, kamu akan memperoleh 2,9 kJ, 0,76 g seng, 1,6 kJ g⁻¹, dan 0,19 g oksigen. Baterai lain harus membawa zat pengoksidasinya sendiri sejak dari pabrik.
:::

::: {.kuis}
**Kuis cepat 9.3** Sebuah sel mempunyai $\Delta_\text{r}H = -200$ kJ mol⁻¹ dan $\Delta_\text{r}S = +50$ J K⁻¹ mol⁻¹ pada 298 K. Apakah sel ini mendingin atau menghangat bila dipakai sangat perlahan? Apa yang terjadi bila kedua kutubnya dihubungsingkatkan?
:::
