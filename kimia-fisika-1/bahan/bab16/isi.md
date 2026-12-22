<!-- PEMBUKA Bab 13 Edisi 1 -->
# Bab 13 Termodinamika Sel Elektrokimia

Sebatang seng dicelupkan ke dalam larutan tembaga sulfat. Dalam beberapa menit, seng tertutup lapisan tembaga merah, larutan biru memudar, dan gelas terasa sedikit hangat. Reaksinya, $\text{Zn} + \text{Cu}^{2+} \rightarrow \text{Zn}^{2+} + \text{Cu}$, melepaskan energi sebagai kalor, dan energi itu hilang ke lingkungan. Sekarang pisahkan kedua bagian reaksi itu: seng di satu gelas, tembaga di gelas lain, dihubungkan dengan kawat di luar dan jembatan garam di dalam. Reaksi yang sama berlangsung, tetapi elektron kini harus berjalan lewat kawat, dan sepanjang jalan mereka dapat menyalakan lampu. Inilah **sel elektrokimia**, penemuan yang sejak Volta pada 1800 telah mengubah energi Gibbs reaksi kimia menjadi listrik.

Bagi termodinamika, sel elektrokimia lebih dari sekadar sumber listrik. Ia adalah **alat ukur energi Gibbs yang paling teliti**. Di Bab 7 kita melihat bahwa kerja bukan-ekspansi maksimum yang dapat diperoleh dari suatu reaksi sama dengan $-\Delta_\text{r}G$. Dalam sel, kerja itu adalah kerja listrik, dan kerja listrik maksimum dapat diukur langsung dengan voltmeter: tegangan sel ketika hampir tidak ada arus mengalir. Voltmeter yang baik membaca sampai sepersejuta volt, setara dengan mengukur $\Delta_\text{r}G$ sampai sepersepuluh joule per mol, jauh lebih teliti daripada kalorimeter mana pun.

Bab ini menggabungkan seluruh alat yang telah kita bangun. Dari $\Delta_\text{r}G = -nFE$ dan $\Delta_\text{r}G = \Delta_\text{r}G^\circ + RT\ln Q$ (Bab 12) kita akan memperoleh **persamaan Nernst**. Dari $\Delta_\text{r}G^\circ = -RT\ln K$, hubungan antara potensial sel standar dan tetapan kesetimbangan. Dari $(\partial G/\partial T)_p = -S$ (Bab 7), cara mengukur entropi dan entalpi reaksi dari tegangan sel pada beberapa suhu. Dan dari semuanya, pemahaman tentang elektrode pH, potensial membran saraf, baterai, sel bahan bakar, dan korosi.

::: {.strategi}
**Pertanyaan pembuka**

1. Mengapa tegangan sel mengukur energi Gibbs reaksi?
2. Bagaimana potensial elektrode setengah sel ditetapkan, padahal hanya selisih potensial yang dapat diukur?
3. Mengapa tegangan baterai turun ketika hampir habis?
4. Bagaimana tegangan sel dapat memberi tetapan kesetimbangan, bahkan untuk reaksi pengendapan?
5. Bagaimana entropi reaksi dapat diukur dengan voltmeter dan termometer?
6. Bagaimana elektrode kaca mengukur pH, dan bagaimana sel saraf menjaga tegangan membrannya?
7. Mengapa baterai litium jauh lebih ringan daripada aki timbal untuk energi yang sama?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Menuliskan diagram sel, reaksi setengah sel, dan reaksi sel.
2. Menurunkan $\Delta_\text{r}G = -nFE$ dan memakainya dua arah.
3. Memakai tabel potensial elektrode standar dan menggabungkan potensial setengah sel dengan benar.
4. Menurunkan dan memakai persamaan Nernst, termasuk pengaruh pH.
5. Menghitung tetapan kesetimbangan dan hasil kali kelarutan dari potensial standar.
6. Menghitung $\Delta_\text{r}S$ dan $\Delta_\text{r}H$ dari ketergantungan tegangan sel pada suhu.
7. Menjelaskan sel konsentrasi, elektrode pH, dan potensial membran.
8. Menghitung energi spesifik teoretis baterai dan efisiensi sel bahan bakar.
:::

::: {.mat}
**Prasyarat**

Dari Bab 7: kerja bukan-ekspansi maksimum $-\Delta G$ dan $(\partial G/\partial T)_p = -S$. Dari Bab 10: aktivitas dan koefisien aktivitas ion (Debye–Hückel). Dari Bab 12: $\Delta_\text{r}G = \Delta_\text{r}G^\circ + RT\ln Q$ dan $\Delta_\text{r}G^\circ = -RT\ln K$. Dari Kimia Dasar: bilangan oksidasi, penyetaraan reaksi redoks, dan sel Volta. Dari Fisika Umum: potensial listrik dan kerja *qV*.
:::


## 13.1 Sel elektrokimia dan reaksi setengah sel

Setiap reaksi redoks dapat dipecah menjadi dua **reaksi setengah sel**: oksidasi, yang melepaskan elektron, dan reduksi, yang menerimanya. Dalam sel elektrokimia, keduanya berlangsung di tempat terpisah, pada dua **elektrode**. Elektrode tempat oksidasi terjadi disebut **anode**; tempat reduksi, **katode**. Elektron mengalir lewat kawat di luar dari anode ke katode, dan muatan di dalam larutan dibawa oleh ion lewat **jembatan garam** (biasanya gel berisi KCl atau KNO₃), yang menjaga kedua larutan tetap netral tanpa membiarkan keduanya bercampur.

![Gambar 13.1 Sel Daniell. Seng teroksidasi di anode (kiri) dan ion tembaga tereduksi di katode (kanan). Elektron mengalir lewat kawat luar; jembatan garam menutup rangkaian di dalam.](fig/b13-daniell.png){width=76%}

Sel ditulis dengan **diagram sel**, notasi singkat yang disepakati IUPAC. Anode ditulis di kiri, katode di kanan; garis tegak tunggal | menandai batas fasa, dan garis ganda ‖ menandai jembatan garam. Sel Daniell pada Gambar 13.1 ditulis

$$
\text{Zn}(s)\,|\,\text{ZnSO}_4(aq)\,\|\,\text{CuSO}_4(aq)\,|\,\text{Cu}(s) .
$$

**Reaksi sel** adalah reaksi yang terjadi bila elektron mengalir dari elektrode kiri ke elektrode kanan lewat kawat luar: oksidasi di kiri, reduksi di kanan. Untuk sel Daniell: $\text{Zn}(s) + \text{Cu}^{2+}(aq) \rightarrow \text{Zn}^{2+}(aq) + \text{Cu}(s)$. Konvensi ini berlaku apa pun yang sebenarnya terjadi: bila reaksi sel yang ditulis tidak spontan, tegangannya akan bernilai negatif, dan reaksi sebenarnya berjalan sebaliknya.

Elektrode tidak harus berupa logam yang ikut bereaksi. Ada beberapa jenis yang penting:

- **Logam–ion logam**, seperti Zn|Zn²⁺ dan Cu|Cu²⁺.
- **Gas**, seperti elektrode hidrogen Pt|H₂(g)|H⁺(aq), tempat gas bereaksi di permukaan platina yang hanya berperan sebagai penghantar dan katalis.
- **Logam–garam sukar larut**, seperti perak–perak klorida Ag|AgCl(s)|Cl⁻(aq), dengan reaksi $\text{AgCl}(s) + \text{e}^- \rightarrow \text{Ag}(s) + \text{Cl}^-(aq)$. Elektrode ini sangat stabil dan menjadi elektrode pembanding yang paling banyak dipakai.
- **Redoks**, seperti Pt|Fe³⁺, Fe²⁺, tempat kedua bentuk teroksidasi dan tereduksi berada dalam larutan.

::: {.contoh}
**Contoh 13.1 · Membaca diagram sel**

Untuk sel $\text{Pt}(s)\,|\,\text{H}_2(g)\,|\,\text{HCl}(aq)\,|\,\text{AgCl}(s)\,|\,\text{Ag}(s)$, tuliskan reaksi setengah sel di setiap elektrode dan reaksi sel.

**Penyelesaian.** Kiri (oksidasi): $\tfrac12\text{H}_2(g) \rightarrow \text{H}^+(aq) + \text{e}^-$. Kanan (reduksi): $\text{AgCl}(s) + \text{e}^- \rightarrow \text{Ag}(s) + \text{Cl}^-(aq)$. Reaksi sel, dengan elektron saling menghapus:
$$
\tfrac12\text{H}_2(g) + \text{AgCl}(s) \rightarrow \text{Ag}(s) + \text{H}^+(aq) + \text{Cl}^-(aq) , \qquad n = 1 .
$$

**Memahami hasil.** Sel ini tidak memerlukan jembatan garam, karena kedua elektrode memakai larutan yang sama (HCl). Sel tanpa sambungan cairan seperti ini sangat dihargai dalam pengukuran teliti, karena tidak ada potensial tambahan di batas dua larutan. Sel inilah yang dipakai untuk menentukan banyak data termodinamika ion, termasuk data yang akan kita pakai di subbab 13.6.
:::

::: {.kuis}
**Kuis cepat 13.1** Pada sel Daniell yang sedang bekerja, ke arah mana ion SO₄²⁻ di dalam jembatan garam bergerak? Mengapa?
:::


## 13.2 Kerja listrik dan ΔG = −nFE

Bayangkan reaksi sel berlangsung sebanyak *dξ* mol. Bila setiap reaksi memindahkan *n* elektron, muatan yang mengalir lewat kawat luar adalah $-nF\,d\xi$, dengan **tetapan Faraday** $F = N_\text{A}e = 96\,485$ C mol⁻¹, muatan satu mol elektron. Bila beda potensial antara kedua elektrode adalah *E*, kerja listrik yang dilakukan pada sistem (muatan × beda potensial) adalah

$$
dw_\text{listrik} = -nFE\,d\xi .
$$

Tegangan *E* yang dimaksud harus diukur ketika sel bekerja secara **reversibel**, yaitu ketika arus yang mengalir sangat kecil, sehingga tidak ada energi yang hilang karena hambatan di dalam sel atau karena penghalang reaksi di permukaan elektrode. Tegangan dalam keadaan seperti itu disebut **potensial sel** atau gaya gerak listrik (ggl). Dalam praktik, ia diukur dengan voltmeter berimpedansi sangat tinggi, yang hampir tidak menarik arus.

Pada suhu dan tekanan tetap, kerja bukan-ekspansi maksimum sama dengan perubahan energi Gibbs (subbab 7.4): $dw_\text{maks} = dG = \Delta_\text{r}G\,d\xi$. Menyamakan keduanya:

::: {.inti}
$$
\Delta_\text{r}G = -nFE . \qquad \text{(13.1)}
$$
**Hubungan dasar elektrokimia.** Potensial sel positif berarti $\Delta_\text{r}G$ negatif: reaksi sel spontan. *E* adalah besaran intensif, tidak bergantung pada cara reaksi ditulis.
:::

Pernyataan terakhir perlu dipahami. Bila reaksi sel Daniell ditulis dua kali, $2\text{Zn} + 2\text{Cu}^{2+} \rightarrow \cdots$, maka $\Delta_\text{r}G$ dua kali lipat, tetapi *n* juga dua kali lipat, sehingga *E* tetap. Tegangan adalah energi **per muatan**, dan tidak peduli berapa banyak muatan yang dihitung.

::: {.contoh}
**Contoh 13.2 · Energi Gibbs dari voltmeter**

Potensial standar sel Daniell adalah 1,102 V. (a) Hitung $\Delta_\text{r}G^\circ$. (b) Bandingkan dengan nilai dari tabel: $\Delta_\text{f}G^\circ$ Zn²⁺(aq) = −147,06 kJ mol⁻¹ dan Cu²⁺(aq) = +65,49 kJ mol⁻¹.

**Penyelesaian.** (a) Dengan *n* = 2: $\Delta_\text{r}G^\circ = -(2)(96\,485)(1{,}102)$ J mol⁻¹ $= -212{,}7$ kJ mol⁻¹.

(b) $\Delta_\text{r}G^\circ = \Delta_\text{f}G^\circ(\text{Zn}^{2+}) - \Delta_\text{f}G^\circ(\text{Cu}^{2+}) = -147{,}06 - 65{,}49 = -212{,}55$ kJ mol⁻¹, yang memberi $E^\circ = 212\,550/(2 \times 96\,485) = 1{,}101$ V.

**Memahami hasil.** Kedua cara cocok sampai sepersepuluh persen. Sebenarnya, sebagian besar nilai $\Delta_\text{f}G^\circ$ ion dalam tabel **berasal** dari pengukuran sel seperti ini. Satu milivolt pada sel dengan *n* = 2 setara dengan 0,19 kJ mol⁻¹.
:::

::: {.kuis}
**Kuis cepat 13.2** Mengapa tegangan baterai yang diukur ketika ia sedang menyalakan lampu lebih kecil daripada potensial selnya?
:::


## 13.3 Potensial elektrode standar

Voltmeter hanya dapat mengukur **selisih** potensial antara dua elektrode; potensial satu elektrode sendirian tidak dapat diukur. Karena itu ditetapkan satu elektrode acuan yang potensialnya **didefinisikan** nol: **elektrode hidrogen standar** (SHE), Pt|H₂(g, 1 bar)|H⁺(aq, *a* = 1). Potensial elektrode lain adalah potensial sel yang terdiri atas SHE di kiri dan elektrode itu di kanan. Bila semua zat dalam keadaan standar, potensial ini disebut **potensial elektrode standar** E°, selalu ditulis sebagai potensial **reduksi**.

Dengan konvensi ini, potensial standar sel adalah

$$
E^\circ_\text{sel} = E^\circ_\text{kanan} - E^\circ_\text{kiri} . \qquad \text{(13.2)}
$$

Tabel 13.1 Potensial elektrode standar (reduksi) pada 25 °C.

| Reaksi setengah sel | *E*° (V) |
|---|---|
| $\text{Li}^+ + \text{e}^- \rightarrow \text{Li}$ | −3,040 |
| $\text{Na}^+ + \text{e}^- \rightarrow \text{Na}$ | −2,714 |
| $\text{Zn}^{2+} + 2\text{e}^- \rightarrow \text{Zn}$ | −0,762 |
| $\text{Fe}^{2+} + 2\text{e}^- \rightarrow \text{Fe}$ | −0,447 |
| $\text{PbSO}_4 + 2\text{e}^- \rightarrow \text{Pb} + \text{SO}_4^{2-}$ | −0,359 |
| $2\text{H}^+ + 2\text{e}^- \rightarrow \text{H}_2$ | 0 (definisi) |
| $\text{AgCl} + \text{e}^- \rightarrow \text{Ag} + \text{Cl}^-$ | +0,222 |
| $\text{Cu}^{2+} + 2\text{e}^- \rightarrow \text{Cu}$ | +0,340 |
| $\text{Fe}^{3+} + \text{e}^- \rightarrow \text{Fe}^{2+}$ | +0,771 |
| $\text{Ag}^+ + \text{e}^- \rightarrow \text{Ag}$ | +0,800 |
| $\text{O}_2 + 4\text{H}^+ + 4\text{e}^- \rightarrow 2\text{H}_2\text{O}$ | +1,229 |
| $\text{Cl}_2 + 2\text{e}^- \rightarrow 2\text{Cl}^-$ | +1,358 |
| $\text{MnO}_4^- + 8\text{H}^+ + 5\text{e}^- \rightarrow \text{Mn}^{2+} + 4\text{H}_2\text{O}$ | +1,507 |
| $\text{PbO}_2 + 4\text{H}^+ + \text{SO}_4^{2-} + 2\text{e}^- \rightarrow \text{PbSO}_4 + 2\text{H}_2\text{O}$ | +1,691 |

Tabel ini adalah deret volta Kimia Dasar yang diberi angka. Zat di bagian atas kiri (Li⁺, Na⁺) sangat sukar direduksi, sehingga bentuk tereduksinya (Li, Na) adalah **pereduksi** kuat. Zat di bagian bawah kiri (MnO₄⁻, PbO₂, Cl₂) mudah direduksi: **pengoksidasi** kuat. Bila dua setengah sel digabung, yang *E*°-nya lebih positif menjadi katode.

Gambar 13.2 menyusun tabel yang sama sebagai tangga. Potensial sel standar dari dua pasangan mana pun adalah jarak tegak di antara kedua anak tangga, dengan pasangan yang lebih tinggi sebagai katode. Tangga ini juga memperlihatkan betapa jauhnya litium dan natrium dari pasangan lain: lebih dari 2 V di bawah hidrogen, alasan logam-logam ini bereaksi hebat dengan air dan alasan litium dipilih untuk baterai bertegangan tinggi (subbab 13.8).

![Gambar 13.2 Tangga potensial elektrode standar dari Tabel 13.1. Makin tinggi letak pasangan, makin kuat bentuk teroksidasinya sebagai pengoksidasi; makin rendah, makin kuat bentuk tereduksinya sebagai pereduksi. Potensial sel adalah jarak antara dua anak tangga, misalnya 1,102 V untuk sel Daniell.](fig/b13-tangga.png){width=86%}

::: {.contoh}
**Contoh 13.3 · Logam mana yang larut dalam asam?**

Pakai Tabel 13.1 untuk menentukan apakah (a) besi dan (b) tembaga larut dalam asam klorida 1 mol L⁻¹ dengan melepaskan hidrogen.

**Penyelesaian.** Reaksinya adalah oksidasi logam oleh H⁺. Untuk besi: $\text{Fe} + 2\text{H}^+ \rightarrow \text{Fe}^{2+} + \text{H}_2$, dengan H⁺ sebagai katode: $E^\circ = 0 - (-0{,}447) = +0{,}447$ V. Positif: besi larut. Untuk tembaga: $E^\circ = 0 - 0{,}340 = -0{,}340$ V. Negatif: tembaga tidak larut.

**Memahami hasil.** Logam di atas hidrogen dalam deret (potensial negatif) larut dalam asam bukan pengoksidasi; logam di bawahnya tidak. Tembaga tetap dapat dilarutkan oleh asam nitrat, karena di sana yang mengoksidasi adalah ion nitrat ($E^\circ(\text{NO}_3^-/\text{NO}) = +0{,}96$ V), bukan H⁺.
:::

::: {.awas}
**Potensial setengah sel tidak dijumlahkan.** Kesalahan yang sangat umum adalah menjumlahkan potensial dua setengah reaksi untuk memperoleh potensial setengah reaksi ketiga. Ini **tidak** boleh, karena *E* intensif. Yang boleh dijumlahkan adalah energi Gibbs, $\Delta G^\circ = -nFE^\circ$, seperti pada contoh berikut.
:::

::: {.contoh}
**Contoh 13.4 · Menggabungkan setengah sel dengan benar**

Dari $E^\circ(\text{Fe}^{3+}/\text{Fe}^{2+}) = +0{,}771$ V dan $E^\circ(\text{Fe}^{2+}/\text{Fe}) = -0{,}447$ V, hitung $E^\circ(\text{Fe}^{3+}/\text{Fe})$.

**Penyelesaian.** Jumlahkan energi Gibbs kedua setengah reaksi:
$$
\begin{aligned}
\text{Fe}^{3+} + \text{e}^- \rightarrow \text{Fe}^{2+} :&\quad \Delta G_1^\circ = -(1)F(0{,}771)\\
\text{Fe}^{2+} + 2\text{e}^- \rightarrow \text{Fe} :&\quad \Delta G_2^\circ = -(2)F(-0{,}447)\\
\text{Fe}^{3+} + 3\text{e}^- \rightarrow \text{Fe} :&\quad \Delta G_3^\circ = -F(0{,}771 - 0{,}894) = +0{,}123F
\end{aligned}
$$
Maka $E^\circ = -\Delta G_3^\circ/3F = -0{,}041$ V.

**Memahami hasil.** Menjumlahkan potensial secara langsung akan memberi 0,771 − 0,447 = 0,324 V, salah tanda dan besarnya. Aturannya: menggabungkan dua setengah sel menjadi **sel lengkap** boleh dengan selisih *E*° (elektronnya saling menghapus), tetapi menggabungkan dua setengah reaksi menjadi **setengah reaksi baru** harus lewat Δ*G*°, dengan bobot banyaknya elektron.
:::

::: {.kuis}
**Kuis cepat 13.3** Dapatkah ion Fe³⁺ mengoksidasi logam tembaga? Pakai Tabel 13.1.
:::


## 13.4 Persamaan Nernst

Potensial standar berlaku bila semua zat dalam keadaan standar. Sel nyata hampir tidak pernah begitu: konsentrasi berubah ketika sel bekerja, dan tegangannya ikut berubah. Bagaimana?

Jawabannya sudah tersedia. Dari Bab 12, $\Delta_\text{r}G = \Delta_\text{r}G^\circ + RT\ln Q$. Bagi kedua ruas dengan −*nF* dan pakai (13.1):

::: {.inti}
$$
E = E^\circ - \frac{RT}{nF}\ln Q . \qquad \text{(13.3)}
$$
**Persamaan Nernst.** Pada 25 °C, $RT/F = 25{,}69$ mV, dan dalam logaritma basis sepuluh: $E = E^\circ - (0{,}059\,16\ \text{V}/n)\log Q$.
:::

Setiap kenaikan *Q* sepuluh kali menurunkan tegangan sel sebesar 59,16 mV dibagi *n*. Ketergantungan logaritmik ini membuat tegangan sel cukup stabil: konsentrasi harus berubah seratus kali agar tegangan sel dengan *n* = 2 berubah 59 mV. Itulah sebabnya baterai memberikan tegangan yang hampir tetap sepanjang sebagian besar umurnya, lalu jatuh tajam ketika pereaksinya hampir habis (*Q* menuju tak hingga).

::: {.contoh}
**Contoh 13.5 · Sel Daniell yang sudah dipakai**

Sel Daniell bekerja sampai [Zn²⁺] = 1,0 mol L⁻¹ dan [Cu²⁺] = 0,010 mol L⁻¹. Anggap aktivitas sama dengan konsentrasi. Hitung potensial selnya pada 25 °C.

**Penyelesaian.** $Q = [\text{Zn}^{2+}]/[\text{Cu}^{2+}] = 100$ (logam padat beraktivitas 1). Dari (13.3):
$$
E = 1{,}102 - \frac{0{,}059\,16}{2}\log100 = 1{,}102 - 0{,}059 = 1{,}043\ \text{V} .
$$

**Memahami hasil.** Setelah 99% ion tembaga habis, tegangan hanya turun 5%. Tegangan baru jatuh berarti ketika [Cu²⁺] mencapai sekitar 10⁻¹⁰ mol L⁻¹ atau kurang; tetapi pada saat itu sel praktis sudah kosong. Tegangan yang hampir tetap ini adalah ciri khas semua sel elektrokimia, dan alasan mengapa indikator baterai yang hanya membaca tegangan tidak dapat menaksir sisa isi dengan teliti.
:::

Gambar 13.3 memperlihatkan seluruh riwayat pengosongan sel Daniell yang dimulai dari [Zn²⁺] = [Cu²⁺] = 1 mol L⁻¹. Karena *E* bergantung pada **logaritma** *Q*, tegangan hampir datar selama sebagian besar umur sel: setelah separuh Cu²⁺ bereaksi tegangan baru turun 14 mV, setelah 99 persen turun 68 mV. Penurunan tajam hanya terjadi pada persen-persen terakhir, ketika [Cu²⁺] mendekati nol dan logaritmanya menuju minus tak hingga.

![Gambar 13.3 Potensial sel Daniell selama pengosongan, dihitung dengan persamaan Nernst. Tegangan hampir tetap sampai pereaksi hampir habis, lalu jatuh tajam.](fig/b13-pengosongan.png){width=80%}

Persamaan Nernst juga berlaku untuk setiap setengah sel terhadap SHE. Untuk setengah reaksi $\text{Ox} + n\text{e}^- \rightarrow \text{Red}$:

$$
E = E^\circ - \frac{RT}{nF}\ln\frac{a_\text{Red}}{a_\text{Ox}} . \qquad \text{(13.4)}
$$

Bentuk ini paling berguna untuk setengah reaksi yang melibatkan H⁺, karena potensialnya bergantung pada pH. Untuk elektrode hidrogen pada tekanan H₂ 1 bar, $E = -(RT/F)\ln(1/a_{\text{H}^+}) = -0{,}059\,16\ \text{pH}$. Untuk elektrode oksigen, $E = 1{,}229 - 0{,}059\,16\ \text{pH}$. Kedua garis sejajar dan berjarak 1,229 V pada setiap pH. Gambar 13.4 memperlihatkan maknanya.

![Gambar 13.4 Jendela kestabilan air pada 25 °C dan tekanan gas 1 bar. Di atas garis atas, air dioksidasi menjadi O₂; di bawah garis bawah, air direduksi menjadi H₂. Pengoksidasi yang potensialnya di atas jendela atau pereduksi yang potensialnya di bawahnya secara termodinamika tidak stabil dalam air.](fig/b13-airstabil.png){width=72%}

::: {.contoh}
**Contoh 13.6 · Permanganat pada pH berbeda**

Hitung potensial setengah sel $\text{MnO}_4^- + 8\text{H}^+ + 5\text{e}^- \rightarrow \text{Mn}^{2+} + 4\text{H}_2\text{O}$ pada pH 0 dan pH 3, dengan $[\text{MnO}_4^-] = [\text{Mn}^{2+}]$. Apakah permanganat dapat mengoksidasi ion klorida pada kedua pH itu?

**Penyelesaian.** Dari (13.4), dengan $a_\text{Ox}$ memuat $a_{\text{H}^+}^8$:
$$
E = 1{,}507 - \frac{0{,}059\,16}{5}\log\frac{1}{(10^{-\text{pH}})^8} = 1{,}507 - \frac{8}{5}(0{,}059\,16)\,\text{pH} .
$$
Pada pH 0: 1,507 V. Pada pH 3: 1,507 − 0,284 = 1,223 V.

Klorida dioksidasi bila potensial pengoksidasi melebihi $E^\circ(\text{Cl}_2/\text{Cl}^-) = 1{,}358$ V. Pada pH 0 bisa (1,507 > 1,358); pada pH 3 tidak.

**Memahami hasil.** Daya oksidasi permanganat sangat bergantung pada keasaman, karena delapan ion H⁺ ikut dalam reaksinya. Inilah alasan titrasi permanganometri selalu dilakukan dalam asam sulfat, bukan asam klorida: dalam HCl pekat, permanganat ikut mengoksidasi klorida dan hasil titrasi menjadi terlalu tinggi.
:::

Selama ini kita menganggap aktivitas ion sama dengan konsentrasinya. Seberapa besar kesalahan anggapan itu? Bab 10 sudah memberi alatnya: koefisien aktivitas ion dari hukum Debye–Hückel.

::: {.contoh}
**Contoh 13.7 · Koreksi aktivitas pada persamaan Nernst**

Sel tanpa sambungan cairan dari Contoh 13.1, $\text{Pt}\,|\,\text{H}_2(g, 1\ \text{bar})\,|\,\text{HCl}(aq, 0{,}0100\ \text{mol kg}^{-1})\,|\,\text{AgCl}\,|\,\text{Ag}$, mempunyai *E*° = 0,2223 V. Hitung potensial selnya pada 25 °C (a) dengan menganggap aktivitas sama dengan molalitas; (b) dengan koefisien aktivitas dari hukum pembatas Debye–Hückel (10.17); (c) dengan koefisien aktivitas terukur, $\gamma_\pm = 0{,}904$.

**Rencana.** Untuk reaksi sel $\tfrac12\text{H}_2 + \text{AgCl} \rightarrow \text{Ag} + \text{H}^+ + \text{Cl}^-$, padatan beraktivitas 1 dan H₂ pada 1 bar juga beraktivitas 1, sehingga $Q = a_{\text{H}^+}a_{\text{Cl}^-} = (\gamma_\pm b/b^\circ)^2$. Persamaan Nernst dengan *n* = 1 menjadi $E = E^\circ - 2(0{,}059\,16\ \text{V})\log(\gamma_\pm b/b^\circ)$.

**Penyelesaian.** (a) Dengan $\gamma_\pm = 1$: $E = 0{,}2223 - (0{,}118\,32)\log0{,}0100 = 0{,}2223 + 0{,}2366 = 0{,}4589$ V.

(b) Kekuatan ion $I = \tfrac12[(1)^2(0{,}0100) + (1)^2(0{,}0100)] = 0{,}0100$. Dari (10.17), $\log\gamma_\pm = -(0{,}509)(1)\sqrt{0{,}0100} = -0{,}0509$, sehingga $\gamma_\pm = 0{,}889$ dan
$$
E = 0{,}2223 - (0{,}118\,32)\log(0{,}889 \times 0{,}0100) = 0{,}4650\ \text{V} .
$$
(c) Dengan $\gamma_\pm = 0{,}904$: $E = 0{,}4641$ V.

**Memahami hasil.** Mengabaikan aktivitas membuat tegangan meleset 5 mV. Angka itu tampak kecil, tetapi setara dengan kesalahan sekitar 11% pada aktivitas ion, padahal voltmeter laboratorium membaca sampai 0,1 mV. Hukum pembatas sudah menutup sebagian besar selisih itu; sisanya, 0,8 mV, berasal dari ukuran ion yang diabaikan hukum pembatas. Arah koreksinya masuk akal. Setiap ion terselubungi atmosfer ionik yang menstabilkannya, sehingga H⁺ dan Cl⁻ hasil reaksi sel "kurang aktif" daripada konsentrasinya. *Q* menjadi lebih kecil, dan sel mendorong reaksinya sedikit lebih kuat.

Hubungan ini juga dapat dibalik untuk **mengukur**. Menyusun ulang persamaan Nernst sel ini memberi $E + 2(0{,}059\,16\ \text{V})\log(b/b^\circ) = E^\circ - 2(0{,}059\,16\ \text{V})\log\gamma_\pm$. Dalam larutan encer, $\log\gamma_\pm$ sebanding dengan $\sqrt{b}$, sehingga ruas kiri yang digambarkan terhadap $\sqrt{b}$ memberi garis lurus yang memotong sumbu tegak di *E*°. Dengan cara inilah *E*° elektrode perak–perak klorida ditentukan, dan begitu *E*° diketahui, setiap pengukuran *E* memberi $\gamma_\pm$ pada molalitas itu.
:::

::: {.kuis}
**Kuis cepat 13.4** Logam natrium (*E*° = −2,714 V) bereaksi hebat dengan air. Pakai Gambar 13.4 untuk menjelaskan mengapa.
:::


## 13.5 Potensial standar dan tetapan kesetimbangan

Ketika sel bekerja sampai habis, reaksi sel mencapai kesetimbangan, dan tegangannya nol: tidak ada lagi dorongan untuk memindahkan elektron. Pada saat itu *Q* = *K*. Dari (13.3) dengan *E* = 0:

::: {.inti}
$$
\ln K = \frac{nFE^\circ}{RT} , \qquad \log K = \frac{nE^\circ}{0{,}059\,16\ \text{V}}\quad(25\ ^\circ\text{C}) . \qquad \text{(13.5)}
$$
**Potensial standar dan tetapan kesetimbangan.** Setiap 59 mV pada *E*° (dibagi *n*) berarti faktor sepuluh pada *K*.
:::

Persamaan ini adalah gabungan $\Delta_\text{r}G^\circ = -nFE^\circ$ dan $\Delta_\text{r}G^\circ = -RT\ln K$, dan ia memberi cara yang sangat kuat untuk mengukur tetapan kesetimbangan, termasuk yang terlalu besar atau terlalu kecil untuk diukur dengan analisis komposisi.

::: {.contoh}
**Contoh 13.8 · Tetapan kesetimbangan sel Daniell**

Hitung *K* untuk $\text{Zn} + \text{Cu}^{2+} \rightleftharpoons \text{Zn}^{2+} + \text{Cu}$ pada 25 °C.

**Penyelesaian.** $\log K = (2)(1{,}102)/0{,}059\,16 = 37{,}26$, sehingga $K = 1{,}8 \times 10^{37}$.

**Memahami hasil.** Pada kesetimbangan, $[\text{Cu}^{2+}]/[\text{Zn}^{2+}] = 5{,}5 \times 10^{-38}$. Bila [Zn²⁺] = 1 mol L⁻¹, sisa ion tembaga kira-kira satu ion dalam $3 \times 10^{13}$ liter, setara dengan satu ion dalam air sebuah danau besar. Konsentrasi sekecil itu tidak dapat diukur dengan cara apa pun, tetapi tegangan sel mengukurnya secara tidak langsung dengan mudah. Reaksi ini praktis berjalan tuntas, dan itulah sebabnya serbuk seng dipakai untuk mengendapkan tembaga dan logam mulia dari larutan.
:::

Cara yang sama memberi hasil kali kelarutan. Trik yang dipakai: susun dua setengah sel yang reaksi selnya adalah reaksi pelarutan, walaupun reaksi itu bukan redoks.

::: {.contoh}
**Contoh 13.9 · Kelarutan perak klorida dari voltmeter**

Gabungkan setengah reaksi $\text{AgCl} + \text{e}^- \rightarrow \text{Ag} + \text{Cl}^-$ ($E^\circ = 0{,}2223$ V) dan $\text{Ag}^+ + \text{e}^- \rightarrow \text{Ag}$ ($E^\circ = 0{,}7996$ V) untuk menghitung $K_\text{sp}$ AgCl pada 25 °C.

**Penyelesaian.** Kurangkan setengah reaksi kedua dari yang pertama: $\text{AgCl}(s) \rightarrow \text{Ag}^+(aq) + \text{Cl}^-(aq)$, dengan *n* = 1 dan $E^\circ = 0{,}2223 - 0{,}7996 = -0{,}5773$ V. Dari (13.5):
$$
\ln K_\text{sp} = \frac{(96\,485)(-0{,}5773)}{(8{,}314)(298{,}15)} = -22{,}47 , \qquad K_\text{sp} = 1{,}7 \times 10^{-10} .
$$

**Memahami hasil.** Nilai ini sama dengan hasil pengukuran kelarutan langsung, $1{,}8 \times 10^{-10}$. Untuk garam yang jauh lebih sukar larut, seperti AgI ($K_\text{sp} \approx 10^{-16}$) atau HgS ($10^{-52}$), cara elektrokimia adalah satu-satunya yang praktis. Perhatikan bahwa reaksi sel yang dihitung tidak pernah benar-benar dijalankan dalam satu sel; kita cukup menggabungkan dua potensial dari tabel, karena keduanya diukur terhadap acuan yang sama.
:::

::: {.contoh}
**Contoh 13.10 · Mengapa titrasi redoks tajam**

Dalam titrasi Fe²⁺ dengan Ce⁴⁺ dalam asam sulfat, $E^\circ(\text{Ce}^{4+}/\text{Ce}^{3+}) = 1{,}61$ V dan $E^\circ(\text{Fe}^{3+}/\text{Fe}^{2+}) = 0{,}771$ V. Hitung *K* reaksi titrasi $\text{Ce}^{4+} + \text{Fe}^{2+} \rightleftharpoons \text{Ce}^{3+} + \text{Fe}^{3+}$.

**Penyelesaian.** $E^\circ = 1{,}61 - 0{,}771 = 0{,}839$ V, *n* = 1. $\log K = 0{,}839/0{,}059\,16 = 14{,}2$, sehingga $K = 1{,}5 \times 10^{14}$.

**Memahami hasil.** Pada titik ekivalen, perbandingan [Fe²⁺]/[Fe³⁺] sekitar $1/\sqrt{K} \approx 10^{-7}$: reaksi tuntas sampai sepersepuluh juta. Potensial larutan melompat hampir 0,8 V di sekitar titik ekivalen (Gambar 13.5), karena yang menentukan potensial berpindah dari pasangan besi ke pasangan cerium. Lompatan inilah yang dideteksi oleh indikator redoks atau elektrode platina. Reaksi titrasi yang baik memerlukan selisih *E*° paling sedikit sekitar 0,3–0,4 V.
:::

![Gambar 13.5 Kurva titrasi Fe²⁺ dengan Ce⁴⁺, dihitung dengan persamaan Nernst. Sebelum titik ekivalen, potensial ditentukan oleh pasangan Fe³⁺/Fe²⁺; sesudahnya oleh Ce⁴⁺/Ce³⁺. Di titik ekivalen, potensial adalah rata-rata kedua *E*°, 1,19 V, dan antara 99,9 dan 100,1 persen potensial melompat dari 0,95 V ke 1,43 V.](fig/b13-titrasi.png){width=80%}

::: {.kuis}
**Kuis cepat 13.5** Suatu reaksi sel mempunyai *E*° = 0 V. Berapa tetapan kesetimbangannya? Apakah sel ini dapat menghasilkan listrik?
:::


## 13.6 Ketergantungan *E* pada suhu: ΔS dan ΔH dari pengukuran sel

Karena $\Delta_\text{r}G = -nFE$, semua sifat energi Gibbs dapat diterjemahkan menjadi sifat tegangan sel. Yang paling berguna adalah turunan terhadap suhu. Dari (7.9), $(\partial\Delta_\text{r}G/\partial T)_p = -\Delta_\text{r}S$. Dengan $\Delta_\text{r}G = -nFE$:

::: {.inti}
$$
\Delta_\text{r}S = nF\left(\frac{\partial E}{\partial T}\right)_p , \qquad \Delta_\text{r}H = \Delta_\text{r}G + T\Delta_\text{r}S = -nF\left[E - T\left(\frac{\partial E}{\partial T}\right)_p\right] . \qquad \text{(13.6)}
$$
**Entropi dan entalpi reaksi dari tegangan sel.** Cukup mengukur *E* pada beberapa suhu: kemiringannya memberi Δ*S*, dan bersama *E* sendiri memberi Δ*H*.
:::

Ini cara yang sangat elegan: tiga besaran termodinamika utama sebuah reaksi, $\Delta_\text{r}G$, $\Delta_\text{r}S$, dan $\Delta_\text{r}H$, diperoleh dari voltmeter dan termometer saja, tanpa kalorimeter. Dan karena tegangan dapat diukur sangat teliti, hasilnya sering lebih baik daripada pengukuran kalorimetri langsung.

![Gambar 13.6 Potensial standar sel Pt|H₂|HCl|AgCl|Ag terhadap suhu (titik: pengukuran klasik Bates dan Bower; kurva: polinom kuadrat). Garis putus-putus adalah garis singgung di 25 °C, yang kemiringannya memberi $\Delta_\text{r}S^\circ$.](fig/b13-ET.png){width=70%}

::: {.contoh}
**Contoh 13.11 · Termodinamika lengkap dari satu sel**

Untuk sel Pt|H₂|HCl|AgCl|Ag (reaksi $\tfrac12\text{H}_2 + \text{AgCl} \rightarrow \text{Ag} + \text{H}^+ + \text{Cl}^-$, *n* = 1), $E^\circ = 0{,}2224$ V dan $dE^\circ/dT = -0{,}637$ mV K⁻¹ pada 25 °C (Gambar 13.6). Hitung $\Delta_\text{r}G^\circ$, $\Delta_\text{r}S^\circ$, dan $\Delta_\text{r}H^\circ$, lalu bandingkan dengan tabel: $\Delta_\text{f}H^\circ$ AgCl(s) = −127,07 dan HCl(aq) = −167,16 kJ mol⁻¹.

**Penyelesaian.**
$$
\Delta_\text{r}G^\circ = -(96\,485)(0{,}2224) = -21{,}46\ \text{kJ mol}^{-1} ,
$$
$$
\Delta_\text{r}S^\circ = (96\,485)(-6{,}37 \times 10^{-4}) = -61{,}5\ \text{J K}^{-1}\text{mol}^{-1} ,
$$
$$
\Delta_\text{r}H^\circ = -21{,}46 + (298{,}15)(-0{,}0615) = -39{,}8\ \text{kJ mol}^{-1} .
$$
Dari tabel: $\Delta_\text{r}H^\circ = -167{,}16 - (-127{,}07) = -40{,}1$ kJ mol⁻¹.

**Memahami hasil.** Selisihnya hanya 0,3 kJ mol⁻¹, kurang dari 1%. Entropi reaksi negatif: setengah mol gas H₂ hilang dan ion-ion yang terbentuk menata molekul air di sekitarnya. Karena tegangan turun ketika suhu naik, sel ini memberi kerja listrik sedikit lebih kecil pada hari panas.
:::

Ada akibat menarik dari (13.6). Bila sel bekerja secara reversibel, kerja listrik yang diberikannya adalah $-\Delta_\text{r}G$, dan kalor yang dipertukarkannya dengan lingkungan adalah $q_\text{rev} = T\Delta_\text{r}S$. Untuk sel dengan $dE/dT$ negatif, seperti di atas, sel melepaskan kalor walaupun bekerja sempurna. Untuk sel dengan $dE/dT$ positif, sel menyerap kalor dari lingkungan dan mengubahnya menjadi listrik, sehingga kerja listriknya **melebihi** $-\Delta_\text{r}H$, seperti pembakaran glukosa di Bab 7.

::: {.contoh}
**Contoh 13.12 · Kalor dari sel yang bekerja sempurna dan yang dihubung pendek**

Untuk sel pada Contoh 13.11, hitung kalor yang dilepaskan per mol reaksi bila sel (a) bekerja secara reversibel, (b) dihubung pendek sehingga tidak ada kerja listrik yang dilakukan.

**Penyelesaian.** (a) $q_\text{rev} = T\Delta_\text{r}S^\circ = (298{,}15)(-61{,}5) = -18{,}3$ kJ mol⁻¹: sel melepaskan 18,3 kJ kalor sambil memberikan 21,5 kJ kerja listrik.

(b) Tanpa kerja listrik, seluruh perubahan entalpi keluar sebagai kalor: $q = \Delta_\text{r}H^\circ = -39{,}8$ kJ mol⁻¹.

**Memahami hasil.** Jumlah kerja dan kalor pada (a), 21,5 + 18,3 = 39,8 kJ, sama dengan kalor pada (b): hukum pertama terpenuhi. Hubung pendek "membuang" 21,5 kJ yang seharusnya dapat menjadi kerja, dan mengubahnya menjadi kalor. Baterai yang dihubung pendek menjadi panas karena alasan ini, dan pada baterai litium yang besar, panas itu dapat memicu kebakaran.
:::

::: {.kuis}
**Kuis cepat 13.6** Bila potensial suatu sel tidak bergantung pada suhu, berapa $\Delta_\text{r}S$-nya? Apa hubungan $\Delta_\text{r}G$ dan $\Delta_\text{r}H$-nya?
:::


## 13.7 Sel konsentrasi dan pengukuran pH

Sel tidak harus memakai dua zat yang berbeda. Dua elektrode yang sama dalam larutan dengan konsentrasi berbeda juga menghasilkan tegangan, karena zat cenderung berpindah dari konsentrasi tinggi ke rendah. Sel seperti ini disebut **sel konsentrasi**. Untuk $\text{Ag}\,|\,\text{Ag}^+(a_1)\,\|\,\text{Ag}^+(a_2)\,|\,\text{Ag}$, reaksi selnya adalah $\text{Ag}^+(a_2) \rightarrow \text{Ag}^+(a_1)$, dengan *E*° = 0, sehingga

$$
E = -\frac{RT}{F}\ln\frac{a_1}{a_2} = \frac{RT}{F}\ln\frac{a_2}{a_1} . \qquad \text{(13.7)}
$$

Tegangan sel konsentrasi berasal sepenuhnya dari entropi pencampuran: dorongan untuk menyamakan konsentrasi diubah menjadi kerja listrik. Inilah jawaban Kuis 13.5: sel dengan *E*° = 0 tetap dapat menghasilkan listrik bila *Q* ≠ 1.

::: {.contoh}
**Contoh 13.13 · Sel konsentrasi perak**

Hitung potensial sel $\text{Ag}\,|\,\text{AgNO}_3(0{,}010\ \text{mol L}^{-1})\,\|\,\text{AgNO}_3(1{,}0\ \text{mol L}^{-1})\,|\,\text{Ag}$ pada 25 °C, dengan anggapan aktivitas sama dengan konsentrasi.

**Penyelesaian.** $E = (0{,}059\,16)\log(1{,}0/0{,}010) = 0{,}118$ V. Elektrode dalam larutan encer adalah anode: perak larut di sana dan mengendap di elektrode dalam larutan pekat.

**Memahami hasil.** Perbedaan konsentrasi seratus kali hanya memberi 0,12 V. Dalam pengukuran teliti, aktivitas harus dipakai: koefisien aktivitas AgNO₃ 1 mol L⁻¹ jauh di bawah satu, sehingga tegangan terukur lebih kecil (bandingkan Contoh 13.7). Sebaliknya, sel konsentrasi adalah cara klasik **mengukur** koefisien aktivitas ion, dengan membandingkan tegangan terukur dengan ramalan (13.7).
:::

Di dalam tubuh, sel konsentrasi bekerja di setiap sel saraf. Membran sel saraf lebih mudah dilewati ion K⁺ daripada ion lain, dan di dalam sel [K⁺] sekitar 140 mmol L⁻¹, sedangkan di luar sekitar 5 mmol L⁻¹. Ion K⁺ cenderung keluar menuruni gradien konsentrasinya, tetapi setiap ion yang keluar meninggalkan muatan negatif di dalam, sehingga terbentuk beda potensial yang menahan keluarnya K⁺ berikutnya. Kesetimbangan tercapai ketika beda potensial listrik tepat mengimbangi selisih potensial kimia: inilah **potensial Nernst**.

::: {.contoh}
**Contoh 13.14 · Tegangan sel saraf**

Hitung potensial Nernst untuk K⁺ di membran sel saraf pada 37 °C, dengan $[\text{K}^+]_\text{dalam} = 140$ dan $[\text{K}^+]_\text{luar} = 5{,}0$ mmol L⁻¹. Lakukan hal yang sama untuk Na⁺, dengan $[\text{Na}^+]_\text{dalam} = 12$ dan $[\text{Na}^+]_\text{luar} = 145$ mmol L⁻¹.

**Penyelesaian.** Potensial bagian dalam terhadap luar pada kesetimbangan untuk ion bermuatan +1: $E = (RT/F)\ln([\text{luar}]/[\text{dalam}])$, dengan $RT/F = 26{,}73$ mV pada 310 K.

K⁺: $E = (26{,}73)\ln(5{,}0/140) = -89$ mV. Na⁺: $E = (26{,}73)\ln(145/12) = +67$ mV.

**Memahami hasil.** Potensial istirahat sel saraf terukur sekitar −70 mV, dekat potensial Nernst K⁺, karena dalam keadaan istirahat membran terutama terbuka bagi K⁺. Ketika impuls saraf datang, saluran Na⁺ tiba-tiba terbuka, dan potensial membran melompat menuju +67 mV, potensial Nernst Na⁺. Lompatan itu, yang merambat sepanjang akson, adalah sinyal saraf. Pompa natrium–kalium, yang memakai ATP (Bab 12), terus mengembalikan perbedaan konsentrasi itu. Setiap pikiran kita adalah sel konsentrasi yang dinyalakan dan dimatikan.
:::

### Mengukur pH

Elektrode hidrogen memberi potensial yang bergantung langsung pada pH: $E = -0{,}059\,16\ \text{pH}$ pada 25 °C. Tetapi elektrode hidrogen merepotkan: memerlukan gas H₂ dan permukaan platina yang mudah teracuni. Dalam praktik dipakai **elektrode kaca**: membran kaca tipis khusus yang permukaannya menukar ion H⁺ dengan larutan. Beda aktivitas H⁺ di kedua sisi membran menghasilkan potensial seperti sel konsentrasi. Elektrode kaca dipasangkan dengan elektrode pembanding (biasanya Ag|AgCl), dan potensial selnya

$$
E = \text{tetapan} - 0{,}059\,16\ \text{V} \times \text{pH} \quad (25\ ^\circ\text{C}) . \qquad \text{(13.8)}
$$

Tetapan itu berbeda untuk setiap elektrode dan berubah perlahan, sehingga pH meter harus **dikalibrasi** dengan larutan penyangga yang pH-nya diketahui, biasanya dua penyangga (misalnya pH 4,01 dan 7,00) untuk menetapkan tetapan dan kemiringannya.

::: {.contoh}
**Contoh 13.15 · Membaca pH meter**

Pada 25 °C, sebuah pH meter menunjukkan 0,4120 V dalam penyangga pH 7,00. Dalam sampel, tegangannya 0,5890 V. Berapa pH sampel?

**Penyelesaian.** Dari (13.8), selisih tegangan $0{,}5890 - 0{,}4120 = 0{,}1770$ V. Karena *E* naik ketika pH turun: $\Delta\text{pH} = -0{,}1770/0{,}059\,16 = -2{,}99$. pH sampel = 7,00 − 2,99 = 4,01.

**Memahami hasil.** Satu satuan pH setara 59 mV. Untuk mengukur pH sampai 0,01, tegangan harus diukur sampai 0,6 mV, dan suhu harus diperhatikan, karena kemiringan $RT\ln10/F$ berubah 0,2 mV per derajat per satuan pH. pH meter yang baik menyertakan sensor suhu untuk mengoreksinya secara otomatis (Gambar 13.7).
:::

![Gambar 13.7 Garis kalibrasi pH meter: potensial sel elektrode kaca terhadap pH, dengan titik kalibrasi pH 7,00 pada 0,4120 V. Kemiringan $RT\ln10/F$ bergantung pada suhu, sehingga garis 25 °C dan 40 °C berpotongan di titik kalibrasi tetapi menyimpang makin jauh darinya.](fig/b13-phmeter.png){width=80%}

::: {.kuis}
**Kuis cepat 13.7** Mengapa pH meter yang dikalibrasi pada 25 °C memberi pembacaan yang salah bila sampelnya pada 40 °C, walaupun tetapannya tidak berubah?
:::


## 13.8 Baterai dan sel bahan bakar

Baterai adalah sel elektrokimia yang dikemas. Termodinamika menentukan dua angka terpentingnya: **tegangan** (dari *E*° dan Nernst) dan **energi spesifik** maksimum, yaitu $-\Delta_\text{r}G$ dibagi massa pereaksi. Kimia bahan, teknik, dan laju reaksi menentukan seberapa dekat baterai nyata mendekati batas itu.

::: {.contoh}
**Contoh 13.16 · Aki timbal dan baterai litium**

(a) Aki kendaraan memakai reaksi $\text{Pb} + \text{PbO}_2 + 2\text{H}_2\text{SO}_4 \rightarrow 2\text{PbSO}_4 + 2\text{H}_2\text{O}$. Hitung *E*° dari Tabel 13.1 dan energi spesifik teoretisnya dalam Wh kg⁻¹, dihitung terhadap massa pereaksi. (b) Baterai litium-ion memakai reaksi $\text{LiC}_6 + \text{CoO}_2 \rightarrow \text{C}_6 + \text{LiCoO}_2$ dengan tegangan sekitar 3,7 V. Hitung energi spesifik teoretisnya dengan cara yang sama.

**Penyelesaian.** (a) $E^\circ = 1{,}691 - (-0{,}359) = 2{,}050$ V, *n* = 2. $-\Delta_\text{r}G^\circ = (2)(96\,485)(2{,}050) = 395{,}6$ kJ per mol reaksi. Massa pereaksi: $207{,}2 + 239{,}2 + 2(98{,}08) = 642{,}6$ g. Energi spesifik: $395{,}6/0{,}6426 = 615{,}6$ kJ kg⁻¹ $= 171$ Wh kg⁻¹ (1 Wh = 3,6 kJ).

(b) *n* = 1: $(96\,485)(3{,}7) = 357$ kJ per mol. Massa pereaksi: $72{,}06 + 6{,}94 + 90{,}93 = 169{,}9$ g. Energi spesifik: $357/0{,}1699 = 2101$ kJ kg⁻¹ $= 584$ Wh kg⁻¹.

**Memahami hasil.** Baterai litium unggul karena dua alasan sekaligus: litium adalah logam paling ringan dan paling elektropositif (*E*° paling negatif), sehingga tegangannya hampir dua kali aki timbal, sementara massa per elektron yang dipindahkan jauh lebih kecil. Aki timbal nyata hanya mencapai 30–40 Wh kg⁻¹ dan baterai litium-ion 150–270 Wh kg⁻¹, karena massa wadah, elektrolit, dan penghantar, serta karena tidak seluruh bahan aktif dapat dipakai tanpa merusak elektrode.
:::

**Sel bahan bakar** berbeda dari baterai karena pereaksinya dipasok terus dari luar. Sel bahan bakar hidrogen memakai reaksi $\text{H}_2 + \tfrac12\text{O}_2 \rightarrow \text{H}_2\text{O}(l)$ dengan *E*° = 1,229 V, yang di Bab 7 kita lihat terbatas pada 83% dari entalpi pembakaran. Di sini kita dapat melihat batas itu dari sisi tegangan. Entalpi pembakaran hidrogen, 285,83 kJ mol⁻¹, dinyatakan sebagai tegangan disebut **tegangan termonetral**: $\Delta_\text{r}H/nF = 285\,830/(2 \times 96\,485) = 1{,}481$ V. Efisiensi sel bahan bakar yang bekerja pada tegangan *V* terhadap entalpi bahan bakarnya adalah *V*/1,481.

::: {.contoh}
**Contoh 13.17 · Sel bahan bakar dan elektroliser**

(a) Sel bahan bakar hidrogen kendaraan bekerja pada sekitar 0,70 V per sel ketika menarik arus besar. Hitung efisiensinya terhadap entalpi pembakaran dan terhadap $\Delta_\text{r}G$. (b) Untuk membuat hidrogen dengan elektrolisis air, elektroliser industri bekerja pada sekitar 1,8 V. Hitung energi listrik per kilogram hidrogen, dan bandingkan dengan batas minimum termodinamika (1,229 V).

**Penyelesaian.** (a) Terhadap entalpi: 0,70/1,481 = 47%. Terhadap energi Gibbs: 0,70/1,229 = 57%.

(b) Per mol H₂ diperlukan muatan 2*F*. Pada 1,8 V: $(2)(96\,485)(1{,}8) = 347$ kJ per mol, atau per kilogram $347/0{,}002\,016 = 1{,}72 \times 10^5$ kJ = 47,9 kWh. Pada batas 1,229 V: 32,7 kWh kg⁻¹.

**Memahami hasil.** Sel bahan bakar kehilangan hampir separuh energinya sebagai kalor, karena reaksi di elektrode memerlukan "dorongan" tegangan tambahan supaya berjalan cukup cepat (disebut **overpotensial**), dan karena hambatan di dalam sel. Hal yang sama terjadi terbalik di elektroliser. Bila hidrogen dibuat dengan elektrolisis lalu dipakai di sel bahan bakar, hanya sekitar $0{,}70/1{,}8 = 39\%$ listrik awal yang kembali. Kehilangan ini, bukan batas termodinamika, adalah tantangan utama teknologi "hidrogen hijau". Termodinamika memberi batasnya; elektrokatalisis menentukan seberapa dekat kita mencapainya.
:::

::: {.terapan}
**Korosi dan perlindungan katodik.** Korosi besi adalah sel elektrokimia yang tidak kita inginkan. Di satu bagian permukaan, besi teroksidasi ($\text{Fe} \rightarrow \text{Fe}^{2+} + 2\text{e}^-$); di bagian lain, oksigen terlarut tereduksi ($\text{O}_2 + 2\text{H}_2\text{O} + 4\text{e}^- \rightarrow 4\text{OH}^-$). Pada pH 7, potensial setengah sel oksigen adalah 1,229 − 0,414 = 0,815 V, sehingga tegangan "sel korosi" sekitar 0,815 − (−0,447) = 1,26 V: sangat spontan. Air laut mempercepatnya karena ion-ionnya menghantarkan listrik dengan baik. Seng dapat melindungi besi karena *E*°-nya lebih negatif: bila keduanya bersentuhan, seng yang teroksidasi lebih dulu dan besi menjadi katode yang terlindung. Itulah prinsip besi galvanis (seng tetap melindungi walaupun lapisannya tergores) dan **anode korban**, blok seng atau magnesium yang dipasang di lambung kapal, tiang dermaga, dan pipa bawah tanah, lalu diganti ketika habis.
:::

::: {.kuis}
**Kuis cepat 13.8** Mengapa lapisan timah pada kaleng melindungi besi selama utuh, tetapi mempercepat karat bila tergores, sedangkan lapisan seng tidak?
:::


## 13.9 Diagram Pourbaix dan korosi

Jembatan besi, kerangka kapal, dan pipa air semuanya berkarat, tetapi tidak dengan laju yang sama. Besi di air laut berkarat jauh lebih cepat daripada di air sungai; besi di dalam beton yang basa hampir tidak berkarat; dan besi yang disambungkan ke sepotong seng bertahan bertahun-tahun di laut. Semua pengamatan itu dapat dibaca dari satu peta yang menggabungkan persamaan Nernst dengan kesetimbangan asam–basa dan kelarutan: **diagram Pourbaix**, atau diagram potensial–pH.

### Membangun peta

Gambar 13.4 sudah memperlihatkan contoh paling sederhana: jendela kestabilan air, dibatasi dua garis miring $E = 1{,}229 - 0{,}059\,16\,\text{pH}$ (O₂/H₂O) dan $E = -0{,}059\,16\,\text{pH}$ (H₂O/H₂). Untuk suatu logam, kita menambahkan garis untuk setiap kesetimbangan antara spesiesnya. Ada tiga jenis garis:

* **Garis mendatar**: reaksi redoks tanpa H⁺ atau OH⁻, misalnya $\text{Fe}^{2+} + 2e^- \rightleftharpoons \text{Fe}$. Potensialnya tidak bergantung pada pH.
* **Garis tegak**: reaksi asam–basa atau pengendapan tanpa elektron, misalnya $\text{Fe}^{3+} + 3\text{OH}^- \rightleftharpoons \text{Fe(OH)}_3$. Batasnya hanya bergantung pada pH.
* **Garis miring**: reaksi yang melibatkan elektron dan H⁺ sekaligus, misalnya $\text{Fe(OH)}_3 + 3\text{H}^+ + e^- \rightleftharpoons \text{Fe}^{2+} + 3\text{H}_2\text{O}$. Menurut persamaan Nernst, kemiringannya $-0{,}059\,16\,m/n$ V per satuan pH, dengan *m* jumlah H⁺ dan *n* jumlah elektron.

Untuk ion terlarut kita harus memilih satu aktivitas sebagai batas. Ahli korosi biasanya memakai 10⁻⁶: di bawah kadar itu, logam dianggap "tidak berkarat" untuk keperluan praktis.

::: {.contoh}
**Contoh 13.18 · Tiga garis batas untuk besi**

Pakai $E^\circ(\text{Fe}^{2+}/\text{Fe}) = -0{,}447$ V, $E^\circ(\text{Fe}^{3+}/\text{Fe}^{2+}) = +0{,}771$ V, $K_\text{sp}(\text{Fe(OH)}_3) = 2{,}79 \times 10^{-39}$, $K_\text{sp}(\text{Fe(OH)}_2) = 4{,}87 \times 10^{-17}$, dan aktivitas ion terlarut 10⁻⁶. Hitung (a) potensial batas Fe/Fe²⁺, (b) pH tempat Fe(OH)₃ mulai mengendap dari Fe³⁺, (c) pH tempat Fe(OH)₂ mulai mengendap dari Fe²⁺.

**Penyelesaian.** (a) Dari persamaan Nernst untuk $\text{Fe}^{2+} + 2e^- \to \text{Fe}$,
$$
E = -0{,}447 + \frac{0{,}059\,16}{2}\log(10^{-6}) = -0{,}624\ \text{V} .
$$
(b) Pengendapan dimulai bila $[\text{OH}^-]^3 = K_\text{sp}/[\text{Fe}^{3+}] = 2{,}79 \times 10^{-33}$, yaitu $[\text{OH}^-] = 1{,}41 \times 10^{-11}$, pOH = 10,85, **pH = 3,15**.

(c) $[\text{OH}^-]^2 = 4{,}87 \times 10^{-17}/10^{-6}$, sehingga $[\text{OH}^-] = 6{,}98 \times 10^{-6}$ dan **pH = 8,84**.

**Memahami hasil.** Fe(OH)₃ sudah mengendap pada larutan yang cukup asam (pH 3), karena *K*$_\text{sp}$-nya luar biasa kecil, sedangkan Fe(OH)₂ baru mengendap pada larutan basa. Garis miring Fe(OH)₃/Fe²⁺ menghubungkan kedua batas itu dengan kemiringan $-3(0{,}059\,16) = -0{,}177$ V per pH, karena reaksinya memakai tiga H⁺ untuk satu elektron.
:::

Bila semua garis digambar, peta besi terbagi menjadi tiga jenis daerah (Gambar 13.8):

* **kekebalan**: di bawah −0,62 V, besi logam adalah bentuk yang stabil, dan besi tidak dapat berkarat;
* **korosi**: daerah Fe²⁺ dan Fe³⁺ terlarut, tempat besi larut terus-menerus;
* **pasivasi**: daerah Fe(OH)₃ (yang mengering menjadi Fe₂O₃) dan Fe(OH)₂. Di sini besi tetap teroksidasi, tetapi hasilnya padatan yang dapat menutup permukaan.

![Gambar 13.8 Diagram Pourbaix besi yang disederhanakan pada 25 °C, dengan aktivitas ion terlarut 10⁻⁶ (hanya Fe, Fe²⁺, Fe³⁺, Fe(OH)₂, dan Fe(OH)₃). Garis putus-putus adalah batas kestabilan air (Gambar 13.4). Titik pada pH 7 menandai potensial O₂/H₂O di air netral yang jenuh udara.](fig/b13-pourbaix.png){width=82%}

### Membaca peta: mengapa besi berkarat, dan bagaimana mencegahnya

Di air netral yang jenuh udara, oksigen dapat menarik potensial permukaan logam sampai mendekati garis O₂/H₂O, sekitar +0,8 V pada pH 7 (titik pada Gambar 13.8). Seluruh rentang antara −0,62 V dan +0,8 V berada di atas daerah kekebalan, sehingga besi **pasti** teroksidasi; termodinamika tidak memberi jalan keluar. Yang menentukan nasibnya adalah hasil oksidasinya. Pada pH 7, garis Fe(OH)₃/Fe²⁺ melintas di sekitar +0,1 V, sehingga besi yang potensialnya di bawah nilai itu larut sebagai Fe²⁺ dan baru mengendap sebagai karat setelah teroksidasi lebih lanjut di larutan. Karat yang terbentuk jauh dari logam itu berpori dan tidak melindungi.

Diagram ini langsung memberi tiga strategi perlindungan:

1. **Menaikkan pH.** Beton mempunyai pH sekitar 12,5. Pada pH itu besi berada di daerah pasivasi pada hampir semua potensial yang mungkin, sehingga tulangan baja di dalam beton tetap utuh. Bila beton terkarbonasi oleh CO₂ udara dan pH-nya turun di bawah sekitar 9, tulangan mulai berkarat.
2. **Menurunkan potensial (proteksi katodik).** Bila besi disambungkan ke logam yang lebih aktif, misalnya seng ($E^\circ = -0{,}762$ V) atau magnesium, logam itu yang teroksidasi dan memasok elektron ke besi, sehingga potensial besi ditarik ke daerah kekebalan. Seng "dikorbankan" dan harus diganti berkala. Lambung kapal dan pipa bawah tanah dilindungi dengan cara ini, juga dengan arus listrik dari luar.
3. **Menaikkan potensial ke daerah pasif.** Pada baja tahan karat, kromium membentuk lapisan Cr₂O₃ yang sangat rapat dan pasif dalam rentang potensial dan pH yang jauh lebih lebar daripada besi.

::: {.contoh}
**Contoh 13.19 · Proteksi katodik dengan seng**

Lambung kapal besi di air laut (pH ≈ 8) disambungkan ke balok seng. (a) Dengan [Zn²⁺] = 10⁻⁶, berapa potensial Zn²⁺/Zn? (b) Apakah potensial itu cukup rendah untuk membawa besi ke daerah kekebalan? (c) Berapa massa seng yang habis per tahun bila arus perlindungan rata-rata 2,0 A?

**Penyelesaian.** (a) $E = -0{,}762 + (0{,}059\,16/2)\log(10^{-6}) = -0{,}939$ V.

(b) Batas kekebalan besi adalah −0,624 V (Contoh 13.18). Potensial seng 0,32 V lebih negatif, sehingga besi yang tersambung baik ke seng berada di daerah kekebalan.

(c) Muatan per tahun $Q = (2{,}0\ \text{A})(3{,}156 \times 10^7\ \text{s}) = 6{,}31 \times 10^7$ C. Seng melepas dua elektron per atom, sehingga $n = Q/2F = 327$ mol, dan massanya $(327)(65{,}38) = 21$ kg.

**Memahami hasil.** Termodinamika menjamin perlindungan selama seng masih ada dan tersambung baik; laju habisnya seng ditentukan oleh arus, yaitu oleh kinetika reaksi di permukaan dan luas lambung yang harus dilindungi. Pada potensial serendah −0,94 V, air pun dapat tereduksi menjadi H₂ (garis bawah Gambar 13.8 terletak di sekitar −0,47 V pada pH 8), sehingga sebagian arus terbuang untuk membentuk gas hidrogen. Perlindungan yang berlebihan juga merugikan, karena hidrogen dapat masuk ke baja dan membuatnya getas.
:::

::: {.kuis}
**Kuis cepat 13.9** Menurut Gambar 13.8, apakah besi lebih tahan karat di air pH 3 yang jenuh udara atau di air pH 11 yang jenuh udara? Jelaskan dengan daerah pada diagram.
:::

### Menuju bab berikutnya

Dengan bab ini, bangunan termodinamika klasik selesai. Hukum pertama dan kedua, energi Gibbs, dan potensial kimia telah membawa kita dari gas ideal sampai baterai dan korosi, dan semuanya dapat diukur: kalor dengan kalorimeter, tekanan dengan manometer, energi Gibbs dengan voltmeter. Tetapi ada satu pertanyaan yang tidak pernah dijawab oleh termodinamika klasik: **dari mana** angka-angka dalam tabel itu berasal? Mengapa entropi argon 154,84 J K⁻¹ mol⁻¹ dan bukan angka lain? Mengapa kapasitas kalor klorin lebih besar daripada nitrogen?

Bab berikutnya menjawabnya dengan turun ke tingkat molekul. **Termodinamika statistik** menghitung energi dalam, entropi, energi Gibbs, dan tetapan kesetimbangan dari tingkat-tingkat energi molekul yang dibaca dari spektrum. Alat utamanya hanya satu: sebaran Boltzmann, $e^{-\varepsilon/kT}$, dan fungsi partisi yang merangkumnya.

