## 9.8 Gibbs–Helmholtz

Pabrik amonia tidak bekerja pada 25 °C. Pada suhu kamar $\Delta_\text{r}G^\circ = -32{,}8$ kJ mol⁻¹, dan reaksinya sangat lambat. Pada 500 K katalis mulai bekerja dengan baik. Berapa dorongan yang masih tersisa di sana?

Cara pertama sudah kita kenal. Bila $\Delta_\text{r}H^\circ$ dan $\Delta_\text{r}S^\circ$ dianggap tetap, $\Delta_\text{r}G^\circ(500\ \text{K}) = -91{,}88 + 500(0{,}1981) = +7{,}2$ kJ mol⁻¹. Dorongannya sudah berbalik arah. Cara ini memerlukan entropi. Sering kali yang kita miliki hanya $\Delta G$ pada satu suhu dan kalor reaksinya, dan untuk keadaan itu ada jalan yang lebih langsung.

Dari $G = H - TS$ dan $S = -(\partial G/\partial T)_p$, kita peroleh $H = G - T(\partial G/\partial T)_p$. Ruas kanannya mengingatkan pada turunan hasil bagi. Hitung kemiringan $G/T$,

$$
\left(\frac{\partial (G/T)}{\partial T}\right)_p = \frac1T\left(\frac{\partial G}{\partial T}\right)_p - \frac{G}{T^2} = -\frac{TS + G}{T^2} = -\frac{H}{T^2} .
$$

Entropi lenyap dan yang tersisa hanya entalpi. Hubungan yang sama berlaku untuk selisih antara hasil dan pereaksi. Karena $d(1/T) = -dT/T^2$, bentuknya menjadi sangat rapi bila $1/T$ dipakai sebagai sumbu.

::: {.inti}
$$
\left(\frac{\partial (\Delta G/T)}{\partial T}\right)_p = -\frac{\Delta H}{T^2} , \qquad \left(\frac{\partial (\Delta G/T)}{\partial (1/T)}\right)_p = \Delta H \qquad \text{(9.16)}
$$

Bila Δ*H* dianggap tetap antara $T_1$ dan $T_2$,

$$
\frac{\Delta G(T_2)}{T_2} = \frac{\Delta G(T_1)}{T_1} + \Delta H\left(\frac1{T_2} - \frac1{T_1}\right) . \qquad \text{(9.17)}
$$
:::

Mengapa dibagi dengan *T*? Ingat bahwa $-\Delta G/T$ adalah perubahan entropi total. Bagian yang berasal dari sistem, Δ*S*, hampir tidak berubah dengan suhu. Bagian yang berasal dari lingkungan, $-\Delta H/T$, berubah karena pembaginya berubah. Persamaan (9.16) hanya mencatat bagian kedua itu.

::: {.contoh}
**Contoh 9.40 · Amonia pada 500 K**

Hitung $\Delta_\text{r}G^\circ$ untuk $\text{N}_2 + 3\text{H}_2 \rightarrow 2\text{NH}_3$ pada 400, 500, dan 700 K dari $\Delta_\text{r}G^\circ(298) = -32{,}81$ dan $\Delta_\text{r}H^\circ = -91{,}88$ kJ mol⁻¹. Bandingkan dengan tabel JANAF, yaitu −11,9, +9,6, dan +54,4 kJ mol⁻¹.

**Perkiraan.** Reaksinya eksoterm, sehingga $\Delta G/T$ naik bersama suhu. Di sekitar 460 K tandanya berganti.

**Penyelesaian.** Untuk 500 K,

$$
\frac{\Delta_\text{r}G^\circ}{500} = \frac{-32{,}81}{298{,}15} - 91{,}88\left(\frac1{500} - \frac1{298{,}15}\right) = -0{,}11006 + 0{,}12441 = +0{,}01435\ \text{kJ K}^{-1}\ \text{mol}^{-1},
$$

sehingga $\Delta_\text{r}G^\circ = +7{,}2$ kJ mol⁻¹. Dengan cara yang sama diperoleh −12,6 pada 400 K dan +46,8 pada 700 K.

**Memahami hasil.** Pada 400 K taksiran meleset kurang dari 1 kJ, pada 500 K 2,4 kJ, dan pada 700 K hampir 8 kJ. Kesalahannya selalu ke arah yang sama, jadi ada sesuatu yang sistematis. Anggapan yang perlu dicurigai adalah Δ*H* yang tetap.
:::

![Gambar 9.17 Energi Gibbs reaksi standar sintesis amonia. Garis lurus memakai Δ*H* dan Δ*S* pada 298 K. Lingkaran adalah data JANAF. Kurva putus-putus memakai Δ*C*~p~ yang tetap.](fig/amonia.png){width=80%}

### Bila entalpinya ikut berubah

Kapasitas kalor hasil dan pereaksi amonia berbeda jauh, $\Delta_\text{r}C_p = 2(35{,}65) - 29{,}12 - 3(28{,}84) = -44{,}3$ J K⁻¹ mol⁻¹. Menurut 6.7 dan 8.7, $\Delta_\text{r}H^\circ$ bertambah $\Delta C_p(T - T_1)$ dan $\Delta_\text{r}S^\circ$ bertambah $\Delta C_p\ln(T/T_1)$. Gabungannya

$$
\Delta G(T) = \Delta H(T_1) - T\Delta S(T_1) + \Delta C_p\left[(T - T_1) - T\ln\frac{T}{T_1}\right] . \qquad \text{(9.18)}
$$

::: {.contoh}
**Contoh 9.41 · Koreksi kapasitas kalor**

Pakai persamaan (9.18) untuk amonia pada 500 K dan 700 K.

**Perkiraan.** Tanda kurung siku selalu negatif. Karena $\Delta C_p$ juga negatif, koreksinya positif, sesuai arah yang diperlukan.

**Penyelesaian.** Pada 500 K, tanda kurungnya $201{,}85 - 500\ln(500/298{,}15) = -56{,}6$ K, sehingga koreksinya $(-44{,}3)(-56{,}6) = +2{,}5$ kJ dan $\Delta_\text{r}G^\circ = +9{,}7$ kJ mol⁻¹. Pada 700 K koreksinya +8,7 kJ dan hasilnya +55,5 kJ mol⁻¹.

**Memahami hasil.** Nilai JANAF 9,6 dan 54,4. Satu angka $\Delta C_p$ menghapus hampir seluruh kesalahan. Sebagian besar perubahan Δ*H* dan $T\Delta S$ saling menghapus di dalam kurung siku, dan karena itu garis lurus sederhana masih cukup baik untuk selang seratus kelvin.
:::

::: {.contoh}
**Contoh 9.42 · Mengukur kalor tanpa kalorimeter**

Tabel JANAF memberi $\Delta_\text{r}G^\circ$ sintesis amonia +9,60 kJ mol⁻¹ pada 500 K dan +54,38 kJ mol⁻¹ pada 700 K. Hitung $\Delta_\text{r}H^\circ$ rata-ratanya di selang itu.

**Perkiraan.** Pada 298 K nilainya −91,9. Karena $\Delta C_p$ negatif, pada 600 K kalornya lebih besar, sekitar −103 kJ mol⁻¹.

**Penyelesaian.**

$$
\Delta_\text{r}H^\circ = \frac{54{,}38/700 - 9{,}60/500}{1/700 - 1/500} = \frac{0{,}058486}{-5{,}7143 \times 10^{-4}} = -102{,}4\ \text{kJ mol}^{-1}.
$$

**Memahami hasil.** Nilai tabel pada 600 K −102,7 kJ mol⁻¹. Dua pengukuran energi Gibbs pada dua suhu dapat menggantikan satu percobaan kalorimetri. Di Bab 15 kita akan melakukan hal yang sama dengan tetapan kesetimbangan.
:::

![Gambar 9.18 Data yang sama digambar sebagai $\Delta_\text{r}G^\circ/T$ terhadap $1/T$. Kemiringan garis di setiap titik adalah $\Delta_\text{r}H^\circ$. Garisnya hampir lurus walaupun Δ*H* berubah hampir 15% di sepanjang gambar.](fig/gh.png){width=76%}

::: {.contoh}
**Contoh 9.43 · Kapan metana lebih suka terurai**

Untuk $\text{C(grafit)} + 2\text{H}_2\text{(g)} \rightarrow \text{CH}_4\text{(g)}$, $\Delta_\text{f}G^\circ = -50{,}8$ dan $\Delta_\text{f}H^\circ = -74{,}9$ kJ mol⁻¹ pada 298 K. Taksir suhu ketika $\Delta_\text{f}G^\circ$ menjadi nol. Tabel JANAF memberi −2,1 kJ mol⁻¹ pada 800 K dan +8,6 kJ mol⁻¹ pada 900 K.

**Perkiraan.** Entropinya sekitar −81 J K⁻¹ mol⁻¹, sehingga suhu baliknya di atas 900 K menurut taksiran sederhana.

**Penyelesaian.** Dengan $\Delta G/T = 0$ pada persamaan (9.17),

$$
\frac1{T} = \frac1{298{,}15} - \frac{-50{,}8/298{,}15}{-74{,}9} = 3{,}354 \times 10^{-3} - 2{,}275 \times 10^{-3}, \qquad T \approx 927\ \text{K}.
$$

Dari data JANAF, tandanya berganti di sekitar 820 K.

**Memahami hasil.** Taksiran sederhana meleset 100 K setelah melintasi selang 600 K. Cara ini baik untuk menjawab "ratusan atau ribuan kelvin?", tetapi tidak untuk menetapkan suhu kerja sebuah reaktor. Pada suhu kamar metana memang lebih stabil daripada grafit dan hidrogen, jadi kestabilannya di sana tidak bergantung pada lambatnya reaksi.
:::

::: {.contoh}
**Contoh 9.44 · Alat bantu dengar di tempat dingin**

Hitung tegangan reversibel sel seng–oksigen pada −10 °C dari $\Delta_\text{r}G^\circ(298) = -320{,}48$ dan $\Delta_\text{r}H^\circ = -350{,}46$ kJ mol⁻¹. Apakah penurunan suhu menjelaskan mengapa baterai terasa lemah di udara dingin?

**Perkiraan.** $\Delta S$ negatif, sehingga pada suhu rendah $\Delta G$ makin negatif dan tegangannya justru naik.

**Penyelesaian.**

$$
\Delta_\text{r}G^\circ(263{,}15) = 263{,}15\left[\frac{-320{,}48}{298{,}15} - 350{,}46\left(\frac1{263{,}15} - \frac1{298{,}15}\right)\right] = -324{,}0\ \text{kJ mol}^{-1},
$$

dan tegangannya 1,679 V, naik 18 mV.

**Memahami hasil.** Termodinamika menjanjikan baterai yang sedikit lebih kuat. Kelemahan yang kita rasakan berasal dari laju. Reaksi di elektrode dan gerak ion di dalam elektrolit melambat, sehingga tegangan turun begitu arus diambil. Dua pertanyaan, "berapa batasnya" dan "seberapa dekat kita ke sana", dapat dijawab berlawanan arah oleh suhu yang sama.
:::

::: {.awas}
**Titik balik dari $\Delta H/\Delta S$ adalah taksiran.** Hasilnya baik bila suhu yang dicari dekat dengan suhu datanya, bila tidak ada pereaksi yang melebur atau mendidih di antaranya, dan bila $\Delta C_p$ kecil. Laporkan dengan dua atau tiga angka penting saja dan sebutkan anggapannya.
:::

::: {.kuis}
**Kuis cepat 9.8** Suatu reaksi mempunyai $\Delta H = 0$ dan $\Delta G = -5{,}0$ kJ mol⁻¹ pada 300 K. Berapa Δ*G*-nya pada 600 K? Berikan contoh proses yang mendekati keadaan ini.
:::

## 9.9 Pengaruh tekanan dan Gibbs reaksi standar

Pada suhu tetap, $dG_\text{m} = V_\text{m}\,dp$. Untuk memperoleh perubahan yang besar, jumlahkan potongan-potongan kecilnya. Hasilnya bergantung pada bagaimana volume menanggapi tekanan.

Cairan dan padatan hampir tidak menyusut, sehingga $V_\text{m}$ dapat dikeluarkan dari integral. Gas menyusut, dan untuk gas ideal $V_\text{m} = RT/p$.

::: {.inti}
$$
G_\text{m}(p_2) - G_\text{m}(p_1) \approx V_\text{m}(p_2 - p_1) \qquad \text{(cair dan padat)} \qquad \text{(9.19)}
$$

$$
G_\text{m}(p_2) - G_\text{m}(p_1) = RT\ln\frac{p_2}{p_1} \qquad \text{(gas ideal)} \qquad \text{(9.20)}
$$

Keduanya untuk suhu tetap.
:::

::: {.contoh}
**Contoh 9.45 · Seribu bar untuk air dan untuk gas**

Hitung kenaikan $G_\text{m}$ pada 298 K ketika tekanan naik dari 1 ke 1 000 bar untuk air (18,07 cm³ mol⁻¹) dan untuk gas ideal. Bandingkan juga kenaikan dari 1 ke 10 bar.

**Perkiraan.** Gas mempunyai volume jauh lebih besar pada tekanan rendah, sehingga sebagian besar kenaikannya terjadi di awal.

**Penyelesaian.** Untuk 1 000 bar, air naik $(18{,}07 \times 10^{-6})(9{,}99 \times 10^7) = 1{,}81$ kJ mol⁻¹ dan gas naik $RT\ln 1\,000 = 17{,}1$ kJ mol⁻¹. Untuk 10 bar, air naik 0,016 kJ mol⁻¹ dan gas 5,71 kJ mol⁻¹.

**Memahami hasil.** Pada sepuluh bar pertama gas sudah naik sepertiga dari seluruh kenaikannya, 350 kali lebih banyak daripada air. Di atas ratusan bar gas nyata sudah serapat cairan, dan rumus gas ideal tidak lagi layak dipakai.
:::

![Gambar 9.19 Kenaikan energi Gibbs molar terhadap tekanan pada 298 K. Kemiringan setiap kurva adalah volume molar. Kurva gas ideal melandai karena volumenya mengecil, sedangkan garis air hampir lurus.](fig/tekanan.png){width=78%}

::: {.contoh}
**Contoh 9.46 · Membuat intan dengan tekanan**

Pada 298 K dan 1 bar, $G_\text{m}$ intan 2,90 kJ mol⁻¹ lebih tinggi daripada grafit. Massa jenis grafit 2,267 dan intan 3,513 g cm⁻³. Taksir tekanan ketika keduanya sama tinggi.

**Perkiraan.** Intan lebih rapat, sehingga garisnya lebih landai. Jarak 2,9 kJ harus dikejar oleh selisih volume sekitar 2 cm³, dan itu memerlukan tekanan di atas sepuluh ribu bar.

**Penyelesaian.** Volume molarnya $12{,}011/2{,}267 = 5{,}298$ dan $12{,}011/3{,}513 = 3{,}419$ cm³ mol⁻¹, jadi $\Delta V = -1{,}879$ cm³ mol⁻¹. Syaratnya $2\,897 + \Delta V\,\Delta p = 0$, sehingga

$$
\Delta p = \frac{2\,897}{1{,}879 \times 10^{-6}} = 1{,}54 \times 10^9\ \text{Pa} \approx 15\ \text{kbar}.
$$

**Memahami hasil.** Kita menganggap kedua volume tetap sampai 15 kbar. Grafit sebenarnya lebih mudah ditekan daripada intan, sehingga angka teliti sedikit bergeser. Pabrik intan memakai tekanan beberapa kali lebih tinggi karena mereka juga memerlukan suhu di atas 1 500 K supaya atom karbon mau berpindah, dan pada suhu itu tekanan kesetimbangannya lebih besar.
:::

![Gambar 9.20 Energi Gibbs molar grafit dan intan pada 298 K. Keduanya menanjak dengan kemiringan *V*~m~ masing-masing. Grafit lebih rendah sampai sekitar 15 kbar, kemudian intan yang lebih rendah.](fig/intan.png){width=78%}

::: {.contoh}
**Contoh 9.47 · Tekanan uap dari dua angka tabel**

Pada 298 K, $\Delta_\text{f}G^\circ$ air cair −237,14 dan uap air −228,59 kJ mol⁻¹. Mengapa air di dalam gelas tertutup tetap menghasilkan uap, padahal $\Delta_\text{vap}G^\circ$ positif? Berapa tekanan uapnya?

**Perkiraan.** Nilai 8,55 kJ mol⁻¹ berlaku untuk uap bertekanan 1 bar. Bila tekanannya lebih rendah, *G* uap turun. Untuk menurunkannya 8,55 kJ diperlukan tekanan jauh di bawah 1 bar.

**Penyelesaian.** Uap menurunkan $G_\text{m}$-nya sebesar $RT\ln(p/p^\circ)$, sedangkan cairan hampir tidak terpengaruh. Kesetimbangan tercapai ketika

$$
8\,550 + RT\ln\frac{p}{p^\circ} = 0, \qquad p = e^{-8\,550/(8{,}314 \times 298{,}15)}\ \text{bar} = 0{,}0318\ \text{bar}.
$$

**Memahami hasil.** Tekanan uap air yang terukur pada 25 °C adalah 0,0317 bar. Tanda positif pada $\Delta_\text{vap}G^\circ$ hanya mengatakan bahwa uap 1 bar akan mengembun pada 25 °C. Ia tidak melarang penguapan ke udara yang uap airnya lebih encer daripada 0,0317 bar. Baju tetap kering di jemuran.
:::

::: {.contoh}
**Contoh 9.48 · Cairan yang ditekan lebih mudah menguap**

Air 25 °C ditekan oleh gas lembam sampai 100 bar. Berapa kenaikan tekanan uapnya?

**Perkiraan.** $G_\text{m}$ air naik sekitar 180 J mol⁻¹, kecil dibandingkan dengan $RT = 2\,479$ J mol⁻¹. Tekanan uap naik beberapa persen.

**Penyelesaian.** $G_\text{m}$ uap harus naik sebanyak cairannya, $RT\ln(p/p_0) = V_\text{m}\Delta p = 179$ J mol⁻¹. Maka $p/p_0 = e^{179/2\,479} = 1{,}075$.

**Memahami hasil.** Tekanan uap naik 7,5%. Untuk tekanan udara 1 bar pengaruhnya hanya 0,07%, sehingga boleh diabaikan dalam hampir semua percobaan. Gas lembam di sini dianggap tidak larut dan tidak berinteraksi dengan uap.
:::

::: {.contoh}
**Contoh 9.49 · Karbon dioksida tidak seideal itu**

Pada 0 °C, CO₂ mengikuti $V_\text{m} = RT/p + B$ dengan $B = -149{,}7$ cm³ mol⁻¹. Hitung $\Delta G_\text{m}$ dari 1 ke 10 bar dan bandingkan dengan gas ideal.

**Perkiraan.** *B* negatif berarti volumenya lebih kecil daripada gas ideal, sehingga kenaikan *G* juga lebih kecil.

**Penyelesaian.** Integralnya memberi $\Delta G_\text{m} = RT\ln 10 + B\,\Delta p$. Suku pertama 5 229 J mol⁻¹ dan suku kedua $(-149{,}7 \times 10^{-6})(9{,}0 \times 10^5) = -135$ J mol⁻¹. Jumlahnya 5 094 J mol⁻¹.

**Memahami hasil.** Koreksinya 2,6%. Gas ini berlaku seolah-olah tekanannya $10\,e^{-135/2\,271} = 9{,}4$ bar di dalam rumus gas ideal. "Tekanan seolah-olah" seperti itu disebut fugasitas dan akan dipakai di Bab 11.
:::

### Tabel energi Gibbs pembentukan

Seperti entalpi, energi Gibbs disimpan sebagai nilai **pembentukan standar** dari unsur-unsurnya dalam keadaan acuan. Untuk unsur dalam keadaan acuan nilainya nol.

| Zat | $\Delta_\text{f}G^\circ$ | Zat | $\Delta_\text{f}G^\circ$ |
|---|---:|---|---:|
| H₂O(l) | −237,1 | NO(g) | +86,6 |
| H₂O(g) | −228,6 | NO₂(g) | +51,3 |
| CO₂(g) | −394,4 | N₂O₄(g) | +97,8 |
| CO(g) | −137,2 | O₃(g) | +163,2 |
| CH₄(g) | −50,8 | ZnO(s) | −320,5 |
| NH₃(g) | −16,4 | C(intan) | +2,9 |

*Tabel 9.3 Energi Gibbs pembentukan standar pada 298,15 K dalam kJ mol⁻¹, tekanan standar 1 bar. Dihitung dari data CODATA atau diambil dari tabel JANAF.*

$$
\Delta_\text{r}G^\circ = \sum\nu\,\Delta_\text{f}G^\circ(\text{hasil}) - \sum\nu\,\Delta_\text{f}G^\circ(\text{pereaksi}) \qquad \text{(9.21)}
$$

::: {.contoh}
**Contoh 9.50 · Ke mana amonia terbakar**

Amonia dapat dioksidasi menjadi NO atau menjadi N₂. Hitung $\Delta_\text{r}G^\circ$ untuk

(a) $4\text{NH}_3 + 5\text{O}_2 \rightarrow 4\text{NO} + 6\text{H}_2\text{O(g)}$

(b) $4\text{NH}_3 + 3\text{O}_2 \rightarrow 2\text{N}_2 + 6\text{H}_2\text{O(g)}$

Manakah yang diinginkan pabrik asam nitrat, dan bagaimana mereka memperolehnya?

**Perkiraan.** NO mempunyai energi pembentukan positif dan N₂ nol, sehingga reaksi (b) lebih negatif.

**Penyelesaian.** (a) $4(86{,}6) + 6(-228{,}6) - 4(-16{,}4) = -959{,}6$ kJ. (b) $6(-228{,}6) - 4(-16{,}4) = -1\,306{,}0$ kJ.

**Memahami hasil.** Termodinamika lebih menyukai N₂, padahal pabrik memerlukan NO. Mereka melewatkan campuran dengan sangat cepat melalui kasa platina panas. Pada katalis itu reaksi (a) jauh lebih cepat daripada (b), dan gasnya sudah pergi sebelum sempat berubah menjadi N₂. $\Delta_\text{r}G^\circ$ menentukan apa yang mungkin, sedangkan katalis memilih di antara yang mungkin.
:::

::: {.contoh}
**Contoh 9.51 · Memeriksa tabel dengan dirinya sendiri**

Hitung $\Delta_\text{f}G^\circ$ NH₃ dari $\Delta_\text{f}H^\circ = -45{,}94$ kJ mol⁻¹ dan entropi standar N₂ 191,61, H₂ 130,68, dan NH₃ 192,77 J K⁻¹ mol⁻¹. Cocokkah dengan Tabel 9.3?

**Perkiraan.** Dua mol gas menjadi satu untuk setiap mol amonia, jadi entropinya turun sekitar 100 J K⁻¹.

**Penyelesaian.** $\Delta_\text{f}S^\circ = 192{,}77 - \tfrac12(191{,}61) - \tfrac32(130{,}68) = -99{,}06$ J K⁻¹ mol⁻¹. Maka $\Delta_\text{f}G^\circ = -45{,}94 + 298{,}15(0{,}09906) = -16{,}4$ kJ mol⁻¹.

**Memahami hasil.** Nilainya cocok. Kesalahan yang lazim adalah memakai entropi mutlak 192,77 sebagai $\Delta_\text{f}S^\circ$. Entropi unsur tidak nol pada 298 K, sehingga harus dikurangkan.
:::

### Mungkin, tetapi belum tentu berjalan

Zat dengan $\Delta_\text{f}G^\circ$ negatif **stabil secara termodinamika** terhadap unsur-unsurnya. Kata "terhadap" penting di sini. Suatu zat dapat stabil terhadap unsurnya, tetapi tidak stabil terhadap pasangan zat lain yang letaknya lebih rendah. Bila penurunannya tersedia tetapi reaksinya sangat lambat, zat itu disebut **stabil secara kinetik**. Botolnya dapat disimpan di rak karena jalannya terhalang. Letaknya sendiri belum di dasar.

::: {.contoh}
**Contoh 9.52 · Empat zat di rak laboratorium**

Di rak ada benzena ($\Delta_\text{f}G^\circ = +124{,}3$ kJ mol⁻¹), hidrogen peroksida cair (−120,4), sebutir intan (+2,9), dan air (−237,1). Zat mana yang masih dapat menurunkan energi Gibbsnya tanpa bereaksi dengan zat lain?

**Perkiraan.** Nilai positif pada benzena dan intan sudah memberi tanda. Hidrogen peroksida tampak aman karena nilainya negatif, tetapi kita perlu mencari hasil lain selain unsur.

**Penyelesaian.** Benzena menjadi grafit dan hidrogen menurunkan *G* sebesar 124,3 kJ mol⁻¹. Intan menjadi grafit menurunkannya 2,9 kJ mol⁻¹. Untuk hidrogen peroksida, penguraian menjadi unsur memerlukan +120,4 kJ mol⁻¹, sedangkan

$$
\text{H}_2\text{O}_2\text{(l)} \rightarrow \text{H}_2\text{O(l)} + \tfrac12\text{O}_2\text{(g)}, \qquad \Delta_\text{r}G^\circ = -237{,}1 - (-120{,}4) = -116{,}7\ \text{kJ mol}^{-1}.
$$

Air tidak mempunyai jalan turun yang serupa.

**Memahami hasil.** Tiga dari empat zat itu sebenarnya berada di lereng. Benzena dapat disimpan bertahun-tahun dan intan bertahan jauh lebih lama daripada pemiliknya. Hidrogen peroksida terurai perlahan, sehingga botolnya diberi tutup berventilasi dan disimpan jauh dari logam yang dapat mempercepat penguraiannya. Besarnya Δ*G* tidak memberi tahu lajunya. Intan dengan penurunan 2,9 kJ dan benzena dengan 124,3 kJ sama-sama tidak berubah di depan mata kita.
:::

Hal yang sama menjelaskan asap kendaraan. NO dapat terurai menjadi N₂ dan O₂ dengan penurunan 86,6 kJ untuk setiap molnya, tetapi pada suhu gas buang ia nyaris tidak bergerak. Katalis di knalpot tidak mengubah Δ*G* sama sekali. Ia membuka jalan yang lebih mudah menuju tempat yang sejak awal lebih rendah.

### Udara tidak bertekanan standar

$\Delta_\text{r}G^\circ$ berlaku bila setiap gas bertekanan 1 bar. Kapur di tungku, seng di baterai, dan reaksi di atmosfer menghadapi gas yang lebih encer. Koreksinya sudah kita miliki, yaitu $RT\ln(p/p^\circ)$ untuk setiap mol gas.

::: {.contoh}
**Contoh 9.53 · Kapur di udara terbuka**

Udara mengandung CO₂ sekitar 420 ppm, sehingga tekanan parsialnya $4{,}2 \times 10^{-4}$ bar. Pada suhu berapa batu kapur mulai terurai bila CO₂ di sekitarnya tetap seencer itu? Pakai $\Delta_\text{r}H^\circ = 178{,}5$ kJ mol⁻¹ dan $\Delta_\text{r}S^\circ = 159{,}0$ J K⁻¹ mol⁻¹.

**Perkiraan.** CO₂ yang encer mempunyai *G* lebih rendah, sehingga hasil reaksi lebih disukai dan suhunya turun di bawah 1 123 K.

**Penyelesaian.** Syaratnya $\Delta_\text{r}H^\circ - T\Delta_\text{r}S^\circ + RT\ln(p/p^\circ) = 0$. Dengan $\ln(4{,}2 \times 10^{-4}) = -7{,}775$,

$$
T = \frac{178\,500}{159{,}0 + 8{,}314(7{,}775)} = 798\ \text{K}.
$$

**Memahami hasil.** Suhunya turun lebih dari 300 K. Suku $R\ln(p/p^\circ)$ bekerja sebagai tambahan entropi 64,6 J K⁻¹ mol⁻¹. Tungku kapur karena itu selalu dialiri gas supaya CO₂ yang terbentuk segera terbawa pergi.
:::

::: {.contoh}
**Contoh 9.54 · Baterai yang menghirup udara**

Sel seng–oksigen pada 298 K memberi 1,661 V bila O₂ bertekanan 1 bar. Hitung tegangannya di udara permukaan laut (tekanan parsial O₂ 0,212 bar) dan di kota pada ketinggian 2 000 m (0,166 bar).

**Perkiraan.** Oksigen yang encer mempunyai *G* lebih rendah sehingga dorongannya berkurang. Hanya setengah mol O₂ yang dipakai untuk dua mol elektron, jadi pengaruhnya kecil.

**Penyelesaian.** $\Delta_\text{r}G$ bertambah $-\tfrac12RT\ln p_{\text{O}_2}$. Dalam tegangan,

$$
E = 1{,}661 + \frac{RT}{4F}\ln p_{\text{O}_2} = 1{,}661 + (6{,}42 \times 10^{-3})\ln 0{,}212 = 1{,}651\ \text{V}.
$$

Pada 0,166 bar hasilnya 1,649 V.

**Memahami hasil.** Mengencerkan oksigen lima kali hanya menurunkan batasnya 10 mV, dan naik gunung 2 000 m menurunkannya 2 mV lagi. Batas kerjanya sekarang $318{,}6$ kJ per mol seng. Seandainya baterai melemah di gunung, sebabnya harus dicari pada kecepatan oksigen masuk melalui lubang kecil itu. Persamaan seperti ini akan kita temui lagi sebagai persamaan Nernst.
:::

### Dua grafik yang sama-sama memakai huruf *G*

Sejauh ini *G* digambar terhadap suhu atau tekanan. Untuk reaksi ada grafik lain yang tidak kalah penting, yaitu *G* seluruh campuran terhadap **tingkat reaksi** ξ pada suhu dan tekanan tetap. Tingkat reaksi menyatakan berapa mol reaksi sudah berlangsung.

Ambil $\text{N}_2\text{O}_4\text{(g)} \rightleftharpoons 2\text{NO}_2\text{(g)}$ pada 298 K dan tekanan total 1 bar. Dari Tabel 9.3, $\Delta_\text{r}G^\circ = +4{,}73$ kJ mol⁻¹ (memakai satu angka lebih banyak). Bila grafiknya garis lurus dari N₂O₄ murni ke NO₂ murni, *G* akan naik terus dan reaksi tidak akan berjalan sama sekali. Kenyataannya N₂O₄ yang tidak berwarna segera menjadi kecokelatan. Yang terlupakan oleh garis lurus itu adalah pencampuran. Begitu sedikit NO₂ terbentuk, kedua gas bercampur, tekanan parsial masing-masing turun, dan *G* ikut turun.

::: {.contoh}
**Contoh 9.55 · Mencari dasar lembah**

Mulai dari 1 mol N₂O₄ pada 298 K dan 1 bar. Pada tingkat reaksi ξ terdapat $1 - \xi$ mol N₂O₄ dan $2\xi$ mol NO₂. Energi Gibbs campuran, diukur dari N₂O₄ murni, adalah

$$
G(\xi) = \xi\,\Delta_\text{r}G^\circ + RT\left[(1 - \xi)\ln x_{\text{N}_2\text{O}_4} + 2\xi\ln x_{\text{NO}_2}\right].
$$

Hitung *G* pada ξ = 0,10, 0,19, 0,50, dan 1,00. Di mana lembahnya?

**Perkiraan.** Pencampuran menurunkan *G* paling kuat di awal. Lembahnya berada lebih dekat ke N₂O₄ karena $\Delta_\text{r}G^\circ$ positif.

**Penyelesaian.** Untuk ξ = 0,10 jumlah seluruhnya 1,10 mol, dengan fraksi mol 0,818 dan 0,182. Suku pertama +473 J dan suku kedua −1 293 J, sehingga *G* = −820 J.

| ξ | 0 | 0,10 | 0,19 | 0,30 | 0,50 | 1,00 |
|---|---:|---:|---:|---:|---:|---:|
| *G* (J) | 0 | −820 | −949 | −805 | −2 | +4 730 |

**Memahami hasil.** Reaksi maju sampai ξ = 0,19 lalu berhenti, sebab melangkah ke kiri maupun ke kanan akan menaikkan *G*. $\Delta_\text{r}G^\circ$ yang positif tidak berarti "tidak bereaksi". Ia hanya memberitahukan bahwa dasar lembahnya lebih dekat ke pereaksi.
:::

![Gambar 9.21 Energi Gibbs campuran N₂O₄ dan NO₂ terhadap tingkat reaksi pada 298 K dan 1 bar. Garis putus-putus adalah campuran khayal yang tidak benar-benar bercampur. Kemiringan kurva adalah $\Delta_\text{r}G$ pada komposisi itu, dan di dasar lembah nilainya nol.](fig/lembah.png){width=80%}

Bandingkan kedua grafik itu dengan teliti, karena huruf di sumbu tegaknya sama.

| | $G_\text{m}$ terhadap *T* | *G* campuran terhadap ξ |
|---|---|---|
| Yang dijaga tetap | tekanan dan komposisi | suhu dan tekanan |
| Kemiringan | $-S_\text{m}$ | $\Delta_\text{r}G$ |
| Satuan kemiringan | J K⁻¹ mol⁻¹ | J mol⁻¹ |
| Kemiringan nol berarti | tidak terjadi, karena entropi positif | kesetimbangan |
| Kesetimbangan terletak di | perpotongan dua kurva | dasar lembah satu kurva |

::: {.contoh}
**Contoh 9.56 · Membaca lereng**

Untuk campuran pada Contoh 9.55, kemiringannya −3,2 kJ mol⁻¹ pada ξ = 0,10 dan +5,4 kJ mol⁻¹ pada ξ = 0,50. Ke mana reaksi berjalan dari masing-masing titik? Mengapa keduanya berbeda dari $\Delta_\text{r}G^\circ = +4{,}7$ kJ mol⁻¹?

**Penyelesaian.** Pada ξ = 0,10 kemiringan negatif, sehingga penambahan ξ menurunkan *G* dan reaksi maju membentuk NO₂. Pada ξ = 0,50 kemiringan positif, sehingga reaksi berbalik membentuk N₂O₄. Nilai $\Delta_\text{r}G^\circ$ adalah kemiringan pada keadaan ketika kedua gas masing-masing bertekanan 1 bar, dan campuran kita tidak berada di sana.

**Memahami hasil.** $\Delta_\text{r}G^\circ$ satu angka untuk satu suhu. $\Delta_\text{r}G$ berubah selama reaksi berjalan dan menjadi nol pada kesetimbangan. Lingkaran kecil di atas huruf *G* membedakan keduanya, dan melupakannya adalah kesalahan yang paling mahal di Bab 15.
:::

### Merebut oksigen dari seng

Baterai yang habis berisi seng oksida. Untuk memperoleh sengnya kembali, oksigen harus direbut oleh zat yang lebih kuat mengikatnya pada suhu tertentu. Pabrik seng memakai karbon.

::: {.contoh}
**Contoh 9.57 · Karbon mengalahkan seng**

Untuk setiap mol O₂ pada 298 K,

$$
\begin{aligned}
2\text{Zn} + \text{O}_2 &\rightarrow 2\text{ZnO} & \Delta H^\circ &= -700{,}9\ \text{kJ} & \Delta S^\circ &= -201{,}1\ \text{J K}^{-1}\\
2\text{C} + \text{O}_2 &\rightarrow 2\text{CO} & \Delta H^\circ &= -221{,}1\ \text{kJ} & \Delta S^\circ &= +178{,}7\ \text{J K}^{-1}
\end{aligned}
$$

Dengan kedua nilai dianggap tetap, taksir suhu ketika $\Delta G^\circ$ kedua reaksi sama. Apa artinya?

**Perkiraan.** Garis seng menanjak dengan suhu dan garis karbon menurun. Jaraknya 480 kJ dan selisih kemiringannya 0,38 kJ K⁻¹, sehingga keduanya bertemu di atas 1 200 K.

**Penyelesaian.** Syaratnya $-700{,}9 + 0{,}2011T = -221{,}1 - 0{,}1787T$, sehingga $T = 479{,}8/0{,}3798 = 1\,263$ K.

**Memahami hasil.** Di atas suhu itu, reaksi $\text{ZnO} + \text{C} \rightarrow \text{Zn} + \text{CO}$ mempunyai $\Delta G^\circ$ negatif. Seng sudah mendidih pada 1 180 K, sehingga ia keluar sebagai uap. Pendidihan itu membuat garis seng lebih curam dan menurunkan titik temunya sedikit. Karbon istimewa karena oksidasinya menambah jumlah gas, sehingga garisnya menurun ketika hampir semua garis lain menanjak.
:::

![Gambar 9.22 Energi Gibbs pembentukan oksida per mol O₂ terhadap suhu, dengan Δ*H*° dan Δ*S*° tetap. Bagian titik-titik pada garis seng adalah perpanjangan khayal di atas titik didihnya. Zat dengan garis lebih rendah dapat merebut oksigen dari oksida yang garisnya lebih tinggi. Aluminium memerlukan suhu di atas 2 300 K dan karena itu dibuat dengan listrik.](fig/ellingham.png){width=82%}

::: {.terapan}
**Diagram Ellingham.** Kumpulan garis seperti Gambar 9.22 dipakai di metalurgi untuk memilih zat pereduksi dan suhu tungku. Cara membacanya mengikuti 9.5. Kemiringan garis adalah $-\Delta S^\circ$, dan patahan pada garis menandai logam yang melebur atau mendidih. Aluminium oksida terletak begitu rendah sehingga karbon baru dapat mengalahkannya pada suhu yang sulit dicapai. Pabrik aluminium memilih membayar $\Delta G$-nya dengan listrik.
:::

::: {.otak}
**Otak-atik · Merancang baterai logam–udara**

Pilih satu logam lain, misalnya aluminium dengan $\Delta_\text{f}G^\circ(\text{Al}_2\text{O}_3) = -1\,582$ kJ mol⁻¹. Hitung mol elektron per mol oksida, tegangan reversibelnya, dan energi listrik terbesar per gram logam. Bandingkan dengan seng, yang memberi 4,9 kJ per gram.

Kamu akan menemukan 2,73 V dan 29 kJ per gram. Sekarang pikirkan mengapa baterai aluminium–udara tidak menggantikan baterai seng di alat bantu dengar. Termodinamika tidak memberi jawabannya. Petunjuknya ada pada lapisan yang selalu menutupi permukaan aluminium.
:::

::: {.kuis}
**Kuis cepat 9.9** Sebuah buku menulis, "$\Delta_\text{r}G^\circ = +4{,}7$ kJ mol⁻¹, jadi N₂O₄ stabil dan tidak terurai." Tunjukkan kekeliruannya dalam dua kalimat.
:::

## Menuju bab berikutnya

Kembali ke insinyur dan bubuk sengnya. Pertanyaannya sekarang mempunyai jawaban yang lengkap.

| Untuk 1 mol Zn pada 298 K | Energi (kJ) | Dari mana |
|---|---:|---|
| Penurunan entalpi | 350,5 | neraca energi, 6.1 |
| Kalor yang wajib dilepaskan | 30,0 | $T\Delta S$ sistem, 9.1 |
| Listrik terbesar, O₂ 1 bar | 320,5 | $-\Delta_\text{r}G^\circ$, 9.3 |
| Listrik terbesar di udara | 318,6 | koreksi tekanan O₂, 9.9 |
| Listrik pada 1,30 V | 250,9 | pengukuran tegangan |
| Kerja yang hilang | 67,7 | selisih dua baris terakhir |

Mengganti katalis atau menghaluskan serbuk hanya dapat memperkecil baris terakhir. Baris kedua tidak dapat disentuh oleh siapa pun selama bahan bakunya seng dan oksigen. Untuk mengubahnya, insinyur itu harus memilih reaksi lain atau bekerja pada suhu lain, dan kemiringan pada 9.5 memberitahukan ke arah mana ia harus bergeser.

Di sepanjang bab ini *G* berubah peran. Ia mulai sebagai cara singkat menghitung entropi total, menjadi batas kerja, lalu menjadi sebuah permukaan yang kemiringannya menyimpan entropi dan volume. Peran terakhir itu akan kita pakai segera. Pada Gambar 9.9, kurva es dan kurva air berpotongan di 0 °C dan 1 bar. Sekarang bayangkan tekanannya dinaikkan sedikit. Kedua kurva terangkat, tetapi es terangkat lebih banyak karena volumenya lebih besar, sehingga titik potongnya bergeser. Bila pergeseran itu diikuti untuk semua tekanan, titik potongnya menggambar sebuah garis pada peta suhu dan tekanan. Bab 10 adalah cerita tentang peta itu.
