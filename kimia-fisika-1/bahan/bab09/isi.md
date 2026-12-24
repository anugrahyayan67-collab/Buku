<!-- PEMBUKA Bab 7 Edisi 1 -->
# Bab 7 Energi Bebas dan Hubungan Maxwell

Bakarlah satu mol hidrogen dengan oksigen, dan kamu memperoleh 286 kJ kalor. Masukkan hidrogen yang sama ke dalam sel bahan bakar, dan kamu memperoleh listrik. Berapa banyak? Pengukuran yang teliti memberi jawaban yang mengecewakan: sel bahan bakar yang sempurna pun paling banyak hanya menghasilkan 237 kJ kerja listrik. Ke mana perginya 49 kJ sisanya, dan mengapa tidak ada sel bahan bakar yang dapat menangkapnya?

Teka-teki kedua bahkan lebih aneh. Tubuh kita membakar glukosa dengan oksigen, dan dari bom kalorimeter kita tahu bahwa reaksi itu melepaskan kalor 2803 kJ per mol (Bab 4). Tetapi kerja maksimum yang dapat diperoleh dari reaksi yang sama, misalnya untuk menggerakkan otot atau membangun protein, ternyata **2880 kJ**, lebih besar daripada kalor yang dilepaskannya. Bagaimana suatu reaksi dapat memberikan kerja lebih banyak daripada energi yang dilepaskannya sebagai kalor?

Kedua teka-teki itu dijawab oleh besaran yang akan menjadi alat utama kimiawan di sisa buku ini: **energi bebas**. Di Bab 6 kita belajar meramalkan arah reaksi dengan menghitung entropi sistem dan entropi lingkungan. Bab ini menggabungkan keduanya menjadi satu fungsi keadaan yang hanya bergantung pada sistem. Ada dua versinya: energi bebas Helmholtz untuk proses pada volume tetap dan energi bebas Gibbs untuk proses pada tekanan tetap. Keduanya ternyata juga mengukur kerja maksimum yang dapat diambil dari suatu proses.

Bagian kedua bab ini mengumpulkan seluruh termodinamika yang telah kita bangun ke dalam empat persamaan fundamental, dan dari keempatnya menurunkan jaringan hubungan matematika yang disebut hubungan Maxwell. Hubungan-hubungan ini terdengar abstrak, tetapi kegunaannya sangat praktis: dengan mereka, besaran yang sukar diukur, seperti perubahan entropi terhadap tekanan, dapat dihitung dari besaran yang mudah diukur, seperti pemuaian termal. Bab ditutup dengan cara energi Gibbs berubah terhadap suhu dan tekanan, dan dengan tabel energi Gibbs pembentukan standar yang memungkinkan kita menghitung ΔG reaksi apa pun.

::: {.strategi}
**Pertanyaan pembuka**

1. Bagaimana satu besaran yang hanya bergantung pada sistem dapat menggantikan perhitungan entropi sistem dan lingkungan?
2. Mengapa energi bebas disebut "bebas"?
3. Mengapa sel bahan bakar hidrogen tidak dapat mengubah seluruh entalpi pembakaran menjadi listrik?
4. Bagaimana pembakaran glukosa dapat memberikan kerja lebih besar daripada kalor yang dilepaskannya?
5. Apa gunanya hubungan Maxwell?
6. Berapa tekanan yang diperlukan untuk mengubah grafit menjadi intan?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Menurunkan kriteria spontanitas $dA \le 0$ dan $dG \le 0$ dari ketaksamaan Clausius.
2. Menghitung ΔA dan ΔG untuk proses fisika dan reaksi kimia.
3. Menafsirkan ΔA sebagai kerja maksimum dan ΔG sebagai kerja bukan-ekspansi maksimum.
4. Menuliskan keempat persamaan fundamental dan variabel alaminya.
5. Menurunkan hubungan Maxwell dan memakainya untuk menghitung besaran yang sukar diukur.
6. Memakai persamaan Gibbs–Helmholtz untuk menghitung ΔG pada suhu lain.
7. Menghitung perubahan G terhadap tekanan untuk cairan, padatan, dan gas ideal.
8. Menghitung ΔG reaksi standar dari energi Gibbs pembentukan standar.
:::

::: {.mat}
**Prasyarat**

Dari Bab 5–6: entropi, ketaksamaan Clausius, dan $\Delta S_\text{total} = \Delta S - \Delta H/T$ (subbab 5.7, 6.8). Dari Bab 3: diferensial eksak dan uji Euler (subbab 3.6). Dari matematika: turunan parsial dan diferensial total.
:::


## 7.1 Mengapa perlu energi bebas

Di Bab 6 kita meramalkan arah reaksi dengan persamaan (6.10): $\Delta S_\text{total} = \Delta S - \Delta H/T > 0$. Cara ini benar, tetapi kurang praktis. Ia memaksa kita memikirkan dua sistem, reaksi dan lingkungannya, padahal yang menarik bagi kimiawan hanyalah reaksinya. Dapatkah kriteria itu diubah sehingga hanya memuat besaran sistem?

Bisa, asalkan kita membatasi diri pada kondisi yang paling umum di laboratorium: suhu dan tekanan tetap. Pada kondisi itu, kalikan (6.10) dengan −*T*:

$$
-T\Delta S_\text{total} = \Delta H - T\Delta S .
$$

Semua besaran di ruas kanan adalah besaran sistem. Karena *T* positif, syarat $\Delta S_\text{total} > 0$ sama dengan syarat ruas kanan negatif. Kombinasi $H - TS$ adalah fungsi keadaan, karena *H*, *T*, dan *S* semuanya fungsi keadaan. Josiah Willard Gibbs, ilmuwan Amerika yang menyusun dasar-dasar termodinamika kimia pada 1870-an, memperkenalkannya, dan kini ia menyandang namanya:

$$
G = H - TS . \qquad \text{(7.1)}
$$

Pada suhu dan tekanan tetap, $\Delta G = -T\Delta S_\text{total}$: penurunan energi Gibbs sistem adalah ukuran kenaikan entropi semesta, dikalikan suhu. Inilah keuntungan besarnya: kita tidak perlu lagi menghitung lingkungan; lingkungan sudah "tersimpan" di dalam suku Δ*H*.

Untuk proses pada volume tetap, penalaran yang sama memakai Δ*U* sebagai ganti Δ*H* (karena pada volume tetap, kalor yang dipertukarkan adalah Δ*U*), dan menghasilkan fungsi keadaan saudaranya, **energi bebas Helmholtz** $A = U - TS$. Kedua subbab berikutnya membahas masing-masing.

::: {.contoh}
**Contoh 7.1 · Dua jalan menuju jawaban yang sama**

Untuk $\text{N}_2(g) + 3\text{H}_2(g) \rightarrow 2\text{NH}_3(g)$ pada 298,15 K dan 1 bar, $\Delta_\text{r}H^\circ = -92{,}22$ kJ mol⁻¹ dan $\Delta_\text{r}S^\circ = -198{,}76$ J K⁻¹ mol⁻¹. (a) Tentukan arah reaksi dengan cara Bab 6: hitung entropi lingkungan dan entropi total. (b) Tentukan dengan energi Gibbs. Bandingkan.

**Penyelesaian.** (a) Lingkungan menerima kalor 92,22 kJ: $\Delta S_\text{lingk} = 92\,220/298{,}15 = +309{,}3$ J K⁻¹ mol⁻¹. Entropi total: $-198{,}76 + 309{,}3 = +110{,}5$ J K⁻¹ mol⁻¹. Positif: reaksi spontan.

(b) $\Delta_\text{r}G^\circ = \Delta_\text{r}H^\circ - T\Delta_\text{r}S^\circ = -92{,}22 - (298{,}15)(-0{,}198\,76) = -32{,}96$ kJ mol⁻¹. Negatif: reaksi spontan.

**Memahami hasil.** Kedua cara sepakat, dan angkanya terhubung tepat: $-T\Delta S_\text{total} = -(298{,}15)(0{,}1105) = -32{,}96$ kJ mol⁻¹ $= \Delta_\text{r}G^\circ$. Entropi sistem turun (empat molekul gas menjadi dua), tetapi kalor yang dilepaskan menaikkan entropi lingkungan lebih banyak lagi. Energi Gibbs melakukan pembukuan itu secara otomatis: cukup data sistem, tanpa menghitung lingkungan secara terpisah.
:::

::: {.kuis}
**Kuis cepat 7.1** Mengapa energi Gibbs hanya memberi kriteria spontanitas untuk proses pada suhu **dan** tekanan tetap?
:::


## 7.2 Energi bebas Helmholtz

Mari kita turunkan kriteria spontanitas dengan lebih teliti, langsung dari ketaksamaan Clausius, $dS \ge dq/T$. Untuk sistem yang hanya dapat melakukan kerja ekspansi, pada volume tetap tidak ada kerja sama sekali, sehingga $dq = dU$. Ketaksamaan Clausius menjadi $T\,dS \ge dU$, atau

$$
dU - T\,dS \le 0 \qquad (T, V\ \text{tetap}) .
$$

Pada suhu tetap, ruas kiri adalah perubahan dari $U - TS$:

::: {.inti}
$$
A = U - TS , \qquad dA_{T,V} \le 0 \qquad \text{(7.2)}
$$
**Energi bebas Helmholtz.** Pada suhu dan volume tetap, proses spontan menurunkan *A*; dalam kesetimbangan, *A* minimum.
:::

Gambaran persaingannya jelas: sistem cenderung menurunkan energi dalamnya (suku *U*) dan menaikkan entropinya (suku −*TS*). Pada suhu rendah energi lebih menentukan; pada suhu tinggi entropi. Energi bebas Helmholtz menimbang keduanya dengan "kurs" *T*.

Mengapa disebut energi **bebas**? Karena ΔA mempunyai arti fisis yang sangat konkret. Untuk proses isotermal sembarang, hukum pertama dan ketaksamaan Clausius memberi $dw = dU - dq \ge dU - T\,dS = dA$. Dengan tanda IUPAC, kerja yang dilakukan sistem adalah $-dw$, sehingga

$$
|w|_\text{maks} = -\Delta A \qquad (T\ \text{tetap}) . \qquad \text{(7.3)}
$$

Penurunan energi Helmholtz adalah kerja **maksimum** yang dapat diperoleh dari suatu proses isotermal, dan batas itu dicapai bila prosesnya reversibel. Bagian energi dalam yang "bebas" diubah menjadi kerja adalah Δ*A*; sisanya, *T*Δ*S*, terikat sebagai kalor yang harus dipertukarkan dengan lingkungan agar entropi semesta tidak turun.

::: {.contoh}
**Contoh 7.2 · Kerja maksimum dari gas yang memuai**

Satu mol gas ideal memuai secara isotermal pada 298 K dari 10,0 L ke 20,0 L. Hitung Δ*U*, Δ*S*, dan Δ*A*, lalu bandingkan −Δ*A* dengan kerja ekspansi reversibel dari Bab 3.

**Penyelesaian.** Gas ideal pada suhu tetap: Δ*U* = 0. Dari (6.1): $\Delta S = R\ln2 = 5{,}76$ J K⁻¹. Maka $\Delta A = \Delta U - T\Delta S = 0 - (298{,}15)(5{,}76) = -1718$ J.

**Memahami hasil.** −Δ*A* = 1718 J, tepat sama dengan kerja ekspansi reversibel pada Contoh 3.3. Gas ideal tidak kehilangan energi dalam ketika memuai secara isotermal, tetapi tetap dapat melakukan kerja, sepenuhnya dibayar oleh kalor yang diserap dari lingkungan. Energi bebasnya turun karena entropinya naik.
:::

::: {.contoh}
**Contoh 7.3 · Kerja maksimum pembakaran metana dalam wadah tertutup**

Untuk pembakaran metana dengan air cair pada 298 K, $\Delta U = -885{,}3$ kJ mol⁻¹ (Contoh 4.1) dan $\Delta S^\circ = -243{,}0$ J K⁻¹ mol⁻¹. Hitung Δ*A* dan kerja maksimum pada volume tetap.

**Penyelesaian.** $\Delta A = -885{,}3 - (298{,}15)(-0{,}2430)$ kJ mol⁻¹ $= -885{,}3 + 72{,}4 = -812{,}9$ kJ mol⁻¹. Kerja maksimum 813 kJ per mol metana.

**Memahami hasil.** Dari 885 kJ penurunan energi dalam, hanya 813 kJ yang dapat diubah menjadi kerja. Sisanya, 72 kJ, harus keluar sebagai kalor, karena reaksi ini menurunkan entropi sistem (tiga mol gas menjadi satu), dan penurunan itu harus diimbangi dengan menaikkan entropi lingkungan. Sebanyak apa pun kepintaran insinyur, 72 kJ itu tidak dapat diubah menjadi kerja.
:::

::: {.kuis}
**Kuis cepat 7.2** Untuk proses dengan Δ*S* positif, apakah kerja maksimumnya lebih besar atau lebih kecil daripada −Δ*U*? Dari mana tambahannya?
:::


## 7.3 Energi bebas Gibbs

Kebanyakan reaksi kimia berlangsung pada tekanan tetap, bukan volume tetap. Pada tekanan tetap, dengan hanya kerja ekspansi, kalor yang dipertukarkan sama dengan *dH*. Mengulang penurunan subbab 7.2 dengan *dH* sebagai ganti *dU* menghasilkan

::: {.inti}
$$
G = H - TS , \qquad dG_{T,p} \le 0 \qquad \text{(7.4)}
$$
**Energi bebas Gibbs.** Pada suhu dan tekanan tetap, proses spontan menurunkan *G*; dalam kesetimbangan, *G* minimum.
:::

Untuk perubahan berhingga pada suhu tetap:

$$
\Delta G = \Delta H - T\Delta S . \qquad \text{(7.5)}
$$

Persamaan sederhana ini mungkin adalah persamaan terpenting dalam kimia fisika. Tanda Δ*G* langsung menjawab pertanyaan "apakah proses ini dapat terjadi dengan sendirinya?":

* $\Delta G < 0$: proses spontan.
* $\Delta G > 0$: proses tidak spontan; kebalikannya yang spontan.
* $\Delta G = 0$: sistem dalam kesetimbangan.

Keempat kombinasi tanda Δ*H* dan Δ*S* dari subbab 6.8 kini terbaca langsung dari (7.5). Bila keduanya bertanda sama, suhu menentukan pemenangnya, dan suhu peralihannya adalah $T = \Delta H/\Delta S$, ketika Δ*G* = 0.

Penting diingat bahwa Δ*G* < 0 hanya berarti proses **dapat** terjadi; termodinamika tidak berbicara tentang lajunya. Campuran H₂ dan O₂ pada suhu kamar mempunyai Δ*G* sangat negatif untuk membentuk air, tetapi dapat bertahan bertahun-tahun tanpa bereaksi sampai sebuah percikan memulainya.

![Gambar 7.1 Energi Gibbs molar es, air, dan uap air terhadap suhu pada tekanan tetap (skematis). Kemiringan setiap garis sama dengan −*S*; karena gas mempunyai entropi terbesar, garisnya paling curam. Pada setiap suhu, fasa yang stabil adalah fasa dengan *G* terendah (pita jingga); titik leleh dan titik didih adalah titik potong garis-garisnya.](fig/b07-gT.png){width=72%}

::: {.contoh}
**Contoh 7.4 · Es pada tiga suhu**

Dengan $\Delta_\text{fus}H = 6{,}01$ kJ mol⁻¹ dan $\Delta_\text{fus}S = 22{,}0$ J K⁻¹ mol⁻¹ (dianggap tetap), hitung Δ*G* untuk pencairan es pada −10 °C, 0 °C, dan +10 °C.

**Penyelesaian.** $\Delta G = 6010 - T(22{,}0)$ J mol⁻¹. Pada 263,15 K: +221 J mol⁻¹. Pada 273,15 K: 0. Pada 283,15 K: −219 J mol⁻¹.

**Memahami hasil.** Satu perhitungan memberi tiga jawaban yang sudah kita kenal: di bawah 0 °C es tidak mencair, pada 0 °C es dan air setimbang, di atas 0 °C es mencair. Bandingkan dengan Contoh 6.9 dan 6.19, yang memerlukan perhitungan entropi sistem dan lingkungan secara terpisah. Gambar 7.1 menunjukkan hal yang sama secara grafis: pada 273 K garis es dan air berpotongan.
:::

::: {.contoh}
**Contoh 7.5 · Batu kapur sekali lagi**

Untuk $\text{CaCO}_3(s) \to \text{CaO}(s) + \text{CO}_2(g)$, $\Delta_\text{r}H^\circ = +178{,}3$ kJ mol⁻¹ dan $\Delta_\text{r}S^\circ = +160{,}6$ J K⁻¹ mol⁻¹. Hitung $\Delta_\text{r}G^\circ$ pada 298 K dan 1200 K.

**Penyelesaian.** Pada 298 K: $178{,}3 - (298{,}15)(0{,}1606) = +130{,}4$ kJ mol⁻¹. Pada 1200 K: $178{,}3 - (1200)(0{,}1606) = -14{,}4$ kJ mol⁻¹.

**Memahami hasil.** Tanda Δ*G* berbalik antara kedua suhu, sesuai suhu peralihan 1110 K dari Contoh 6.18. Besarnya Δ*G* juga bermakna: di Bab 12 kita akan melihat bahwa Δ*G*° menentukan tetapan kesetimbangan, sehingga +130 kJ mol⁻¹ berarti tekanan CO₂ di atas batu kapur pada suhu kamar praktis nol.
:::

::: {.contoh}
**Contoh 7.6 · Kantong dingin instan**

Kantong dingin untuk cedera olahraga berisi amonium nitrat padat dan sekantong air. Ketika kantong ditekan, garam itu larut dan kantong menjadi dingin. Untuk pelarutan NH₄NO₃, $\Delta H = +25{,}7$ kJ mol⁻¹ dan $\Delta S = +108{,}7$ J K⁻¹ mol⁻¹. Tunjukkan bahwa pelarutan ini spontan pada 25 °C, dan tentukan suhu di bawah mana ia tidak lagi spontan.

**Penyelesaian.** Pada 298,15 K:
$$
\Delta G = 25{,}7 - (298{,}15)(0{,}1087) = 25{,}7 - 32{,}4 = -6{,}7\ \text{kJ mol}^{-1} .
$$
Batasnya adalah suhu tempat Δ*G* = 0: $T = \Delta H/\Delta S = 25{,}7/0{,}1087 = 236$ K, atau sekitar −37 °C.

**Memahami hasil.** Pelarutan ini **menyerap** kalor dan tetap berlangsung sendiri, karena ion-ion yang tersebar di dalam air mempunyai entropi jauh lebih besar daripada kisi kristal yang teratur. Energi untuk mendinginkan kantong "dibayar" oleh entropi. Contoh ini menghapus anggapan lama bahwa proses spontan harus melepaskan kalor; yang menentukan adalah tanda Δ*G*, bukan tanda Δ*H*.
:::

Karena Δ*G* = Δ*H* − *T*Δ*S*, tanda Δ*H* dan Δ*S* saja sudah memberi tahu kita banyak hal tentang suatu proses (Gambar 7.2). Bila kedua tanda "bekerja sama" (Δ*H* < 0 dan Δ*S* > 0), proses spontan pada suhu berapa pun; bila keduanya melawan, proses tidak pernah spontan. Dua kemungkinan sisanya adalah yang paling menarik secara kimia: di sana suhu menentukan pemenang, dan ada suhu peralihan $T = \Delta H/\Delta S$ tempat Δ*G* berganti tanda.

![Gambar 7.2 Empat kemungkinan tanda Δ*H* dan Δ*S*. Pada kuadran kanan bawah proses selalu spontan, pada kuadran kiri atas tidak pernah; pada dua kuadran lainnya suhu menentukan arah, dengan suhu peralihan Δ*H*/Δ*S*.](fig/b07-kuadran.png){width=74%}

::: {.kuis}
**Kuis cepat 7.3** Pada titik didih normal air, berapa Δ*G* penguapan? Mengapa?
:::


## 7.4 Kerja maksimum dan kerja bukan-ekspansi

Energi Gibbs juga mempunyai arti sebagai kerja, dan arti inilah yang menjawab teka-teki sel bahan bakar. Pada tekanan tetap, sebagian kerja yang dilakukan sistem selalu berupa kerja ekspansi terhadap atmosfer, $p\,\Delta V$, yang tidak dapat kita manfaatkan. Kerja **lain**, yang dapat dimanfaatkan, disebut **kerja bukan-ekspansi** atau kerja tambahan: kerja listrik dalam sel elektrokimia, kerja mekanis otot, kerja kimia untuk membangun molekul besar dalam sel. Penurunannya serupa dengan subbab 7.2, hanya kerja kita pisahkan menjadi dua: $dw = -p\,dV + dw_\text{tambahan}$. Pada *T* dan *p* tetap, $dG = dH - T\,dS = dU + p\,dV - T\,dS$. Mengganti $dU = dq - p\,dV + dw_\text{tambahan}$ menghilangkan suku $p\,dV$, sehingga $dG = dq - T\,dS + dw_\text{tambahan}$. Ketaksamaan Clausius, $dq \le T\,dS$, lalu memberi $dw_\text{tambahan} \ge dG$. Kerja tambahan yang dilakukan **oleh** sistem adalah $-dw_\text{tambahan}$, sehingga

::: {.inti}
$$
|w_\text{tambahan}|_\text{maks} = -\Delta G \qquad (T, p\ \text{tetap}) \qquad \text{(7.6)}
$$
Penurunan energi Gibbs adalah kerja bukan-ekspansi maksimum yang dapat diperoleh dari proses pada suhu dan tekanan tetap.
:::

Inilah arti fisis Δ*G* yang paling penting bagi elektrokimia (Bab 13) dan biokimia. Dalam sel elektrokimia, kerja tambahan adalah kerja listrik, dan Δ*G* langsung menentukan tegangan sel: $\Delta G = -nFE$, dengan *n* banyaknya mol elektron yang berpindah dan *F* tetapan Faraday.

::: {.contoh}
**Contoh 7.7 · Batas sel bahan bakar hidrogen**

Untuk $\text{H}_2(g) + \tfrac12\text{O}_2(g) \to \text{H}_2\text{O}(l)$ pada 298 K, $\Delta_\text{r}H^\circ = -285{,}83$ kJ mol⁻¹ dan $\Delta_\text{r}G^\circ = -237{,}13$ kJ mol⁻¹. (a) Berapa kerja listrik maksimum per mol H₂? (b) Berapa efisiensi maksimum sel bahan bakar bila dibandingkan dengan entalpi pembakaran? (c) Berapa tegangan sel maksimumnya? (Dua elektron berpindah per molekul H₂; $F = 96\,485$ C mol⁻¹.)

**Penyelesaian.** (a) 237,13 kJ.

(b) $237{,}13/285{,}83 = 0{,}830$, atau 83%.

(c) $E = -\Delta G/nF = 237\,130/(2 \times 96\,485) = 1{,}229$ V.

**Memahami hasil.** Teka-teki pembuka terjawab. Sisa 48,7 kJ adalah $-T\Delta S = -(298)(-0{,}163)$ kJ: reaksi ini mengubah satu setengah mol gas menjadi cairan, menurunkan entropi sistem, dan penurunan itu **harus** diimbangi dengan membuang kalor ke lingkungan. Tidak ada sel bahan bakar yang dapat menghindarinya. Meski demikian, batas 83% jauh di atas efisiensi Carnot mesin kalor yang membakar hidrogen yang sama (sekitar 40–60%), karena sel bahan bakar tidak melewati tahap "kalor": ia mengubah energi kimia langsung menjadi kerja. Tegangan 1,23 V adalah tegangan teoretis setiap sel bahan bakar hidrogen–oksigen; sel nyata menghasilkan 0,6–0,8 V karena ketakreversibelan.
:::

![Gambar 7.3 Neraca energi pembentukan satu mol air cair dari hidrogen dan oksigen pada 298 K. Dari 285,83 kJ entalpi yang dilepaskan, paling banyak 237,13 kJ dapat menjadi kerja listrik; sisanya, $-T\Delta_\text{r}S^\circ$ = 48,7 kJ, harus keluar sebagai kalor karena entropi sistem berkurang.](fig/b07-neraca.png){width=78%}

::: {.contoh}
**Contoh 7.8 · Kerja dari glukosa**

Untuk pembakaran glukosa, $\text{C}_6\text{H}_{12}\text{O}_6(s) + 6\text{O}_2(g) \to 6\text{CO}_2(g) + 6\text{H}_2\text{O}(l)$, $\Delta_\text{r}H^\circ = -2803$ kJ mol⁻¹ dan $\Delta_\text{r}S^\circ = +259$ J K⁻¹ mol⁻¹ pada 298 K. Hitung $\Delta_\text{r}G^\circ$ dan jelaskan teka-teki pembuka yang kedua.

**Penyelesaian.** $\Delta_\text{r}G^\circ = -2803 - (298{,}15)(0{,}259) = -2803 - 77 = -2880$ kJ mol⁻¹.

**Memahami hasil.** Kerja maksimum, 2880 kJ, memang **lebih besar** daripada kalor pembakaran, 2803 kJ. Tidak ada yang dilanggar: reaksi ini menaikkan entropi sistem (molekul padat besar dipecah menjadi banyak molekul kecil), sehingga dalam proses reversibel ia dapat **menyerap** kalor 77 kJ dari lingkungan dan mengubahnya juga menjadi kerja, tanpa menurunkan entropi semesta. Sel hidup tentu tidak bekerja reversibel; sekitar 40% energi Gibbs glukosa tersimpan sebagai ATP, dan sisanya keluar sebagai kalor yang menjaga suhu tubuh.
:::

::: {.terapan}
**Reaksi berpasangan dalam sel.** Banyak reaksi yang diperlukan sel hidup mempunyai Δ*G* positif, misalnya pembentukan glutamin dari glutamat dan amonia ($\Delta G^{\circ\prime} = +14{,}2$ kJ mol⁻¹). Sel tidak dapat melanggar hukum kedua, tetapi dapat **memasangkan** reaksi yang tidak spontan dengan reaksi yang sangat spontan, yaitu hidrolisis ATP ($-30{,}5$ kJ mol⁻¹). Enzim glutamin sintetase melakukannya lewat zat antara bersama: glutamat lebih dulu bereaksi dengan ATP membentuk glutamil fosfat, yang kemudian bereaksi dengan amonia. Reaksi bersihnya
$$
\text{glutamat} + \text{NH}_3 + \text{ATP} \to \text{glutamin} + \text{ADP} + \text{P}_\text{i} , \qquad \Delta G^{\circ\prime} = 14{,}2 - 30{,}5 = -16{,}3\ \text{kJ mol}^{-1} .
$$
Karena *G* fungsi keadaan, Δ*G* reaksi bersih adalah jumlah Δ*G* kedua tahap. Pasangan ini bukan sekadar "menjumlahkan di atas kertas": tanpa zat antara bersama, energi ATP akan lepas sebagai kalor dan tidak dapat menggerakkan pembentukan glutamin. (Tanda aksen pada $\Delta G^{\circ\prime}$ menandai keadaan standar biokimia, pH 7, yang dibahas di Bab 12.)
:::

::: {.contoh}
**Contoh 7.9 · Berapa foton untuk satu glukosa?**

Fotosintesis membalik pembakaran glukosa: $6\text{CO}_2 + 6\text{H}_2\text{O} \to \text{C}_6\text{H}_{12}\text{O}_6 + 6\text{O}_2$, dengan $\Delta_\text{r}G^\circ = +2879$ kJ mol⁻¹. Energi didatangkan oleh cahaya merah 680 nm. (a) Hitung energi satu mol foton itu. (b) Berapa mol foton paling sedikit yang diperlukan per mol glukosa? (c) Tumbuhan sebenarnya memakai sekitar 48 foton per glukosa. Berapa efisiensinya?

**Penyelesaian.** (a) $E_\text{m} = N_\text{A}hc/\lambda = (6{,}022 \times 10^{23})(6{,}626 \times 10^{-34})(2{,}998 \times 10^8)/(680 \times 10^{-9})$ J mol⁻¹ $= 175{,}9$ kJ mol⁻¹.

(b) Kerja bukan-ekspansi yang diberikan cahaya harus paling sedikit $\Delta_\text{r}G^\circ$: $2879/175{,}9 = 16{,}4$, jadi paling sedikit 17 mol foton.

(c) $2879/(48 \times 175{,}9) = 0{,}34$, atau 34%.

**Memahami hasil.** Energi Gibbs memberi batas bawah yang tidak dapat ditawar: tidak ada mekanisme, sepandai apa pun, yang membuat glukosa dengan kurang dari 17 foton merah. Tumbuhan memakai hampir tiga kali lipat, karena setiap tahap pemindahan elektron harus cukup "menurun" (Δ*G* negatif) agar berlangsung cepat dan tidak balik. Kehilangan itu harga yang dibayar untuk laju, tema yang akan kita temui lagi pada sel elektrokimia.
:::

::: {.kuis}
**Kuis cepat 7.4** Sebuah reaksi mempunyai Δ*H* = −100 kJ mol⁻¹ dan Δ*G* = −120 kJ mol⁻¹ pada 298 K. Apakah Δ*S*-nya positif atau negatif? Berapa kerja tambahan maksimumnya?
:::


## 7.5 Persamaan fundamental

Kini kita mempunyai empat fungsi keadaan yang mengukur energi: *U*, *H*, *A*, dan *G*. Bagaimana hubungan di antara mereka? Mari kita mulai dari yang paling dasar, energi dalam, dan gabungkan hukum pertama dan kedua.

Untuk perubahan reversibel sistem tertutup yang hanya melakukan kerja ekspansi, $dw = -p\,dV$ dan $dq = T\,dS$. Hukum pertama $dU = dq + dw$ menjadi

$$
dU = T\,dS - p\,dV . \qquad \text{(7.7)}
$$

Persamaan ini disebut **persamaan fundamental** termodinamika. Walaupun diturunkan untuk proses reversibel, ia berlaku untuk **setiap** perubahan sistem tertutup, karena semua besaran di dalamnya adalah fungsi keadaan: perubahan *dU* di antara dua keadaan yang berdekatan tidak bergantung pada apakah perubahan itu reversibel. (Untuk proses tak reversibel, *T dS* tidak sama dengan kalor yang sebenarnya, dan −*p dV* tidak sama dengan kerja yang sebenarnya, tetapi jumlah keduanya tetap *dU*.)

Ketiga fungsi lain diperoleh dengan menambah atau mengurangi hasil kali *pV* dan *TS*. Untuk *H* = *U* + *pV*: $dH = dU + p\,dV + V\,dp = T\,dS + V\,dp$. Untuk *A* = *U* − *TS*: $dA = dU - T\,dS - S\,dT = -S\,dT - p\,dV$. Untuk *G* = *H* − *TS*: $dG = -S\,dT + V\,dp$. Keempatnya:

::: {.inti}
$$
\begin{aligned}
dU &= T\,dS - p\,dV & dH &= T\,dS + V\,dp\\
dA &= -S\,dT - p\,dV & dG &= -S\,dT + V\,dp
\end{aligned} \qquad \text{(7.8)}
$$
**Empat persamaan fundamental.** Variabel yang diferensialnya muncul di ruas kanan disebut **variabel alami** fungsi itu: *U*(*S*, *V*), *H*(*S*, *p*), *A*(*T*, *V*), *G*(*T*, *p*).
:::

Variabel alami *G* adalah suhu dan tekanan, tepat variabel yang paling mudah dikendalikan di laboratorium. Itulah alasan mendasar mengapa energi Gibbs menjadi fungsi termodinamika pilihan kimiawan.

Setiap persamaan fundamental langsung memberi turunan parsial fungsinya. Membandingkan $dG = -S\,dT + V\,dp$ dengan diferensial total $dG = (\partial G/\partial T)_p\,dT + (\partial G/\partial p)_T\,dp$:

$$
\left(\frac{\partial G}{\partial T}\right)_p = -S , \qquad \left(\frac{\partial G}{\partial p}\right)_T = V . \qquad \text{(7.9)}
$$

Kedua hasil ini mempunyai akibat yang dapat dilihat langsung pada Gambar 7.1. Karena entropi selalu positif, *G* setiap fasa **turun** bila suhu naik, dan karena gas mempunyai entropi terbesar, *G*-nya turun paling cepat. Itulah sebabnya pada suhu yang cukup tinggi setiap zat akhirnya menguap. Dan karena volume selalu positif, *G* naik bila tekanan naik, paling cepat untuk gas, yang volumenya paling besar.

::: {.contoh}
**Contoh 7.10 · Membaca persamaan fundamental**

Dari persamaan fundamental, tentukan: (a) $(\partial U/\partial S)_V$; (b) $(\partial H/\partial p)_S$; (c) $(\partial A/\partial V)_T$. Apa arti fisis masing-masing?

**Penyelesaian.** (a) Dari $dU = T\,dS - p\,dV$: $(\partial U/\partial S)_V = T$. (b) Dari $dH = T\,dS + V\,dp$: $(\partial H/\partial p)_S = V$. (c) Dari $dA = -S\,dT - p\,dV$: $(\partial A/\partial V)_T = -p$.

**Memahami hasil.** Hasil (a) memberi definisi suhu yang paling mendasar: suhu adalah laju kenaikan energi dalam terhadap entropi pada volume tetap. Sistem dengan suhu tinggi memerlukan banyak energi untuk sedikit tambahan entropi; sistem dingin memperoleh banyak entropi dari sedikit energi. Inilah alasan kalor mengalir dari panas ke dingin: pindahnya energi dari sistem yang "murah entropi" ke yang "mahal entropi" menaikkan entropi total.
:::

::: {.kuis}
**Kuis cepat 7.5** Dari (7.9), mengapa garis *G* gas pada Gambar 7.1 lebih curam daripada garis cairan?
:::


## 7.6 Hubungan Maxwell

Persamaan fundamental menyimpan informasi lebih banyak daripada yang tampak. Ingat uji eksak dari subbab 3.6: bila $df = M\,dx + N\,dy$ adalah diferensial eksak, maka $(\partial M/\partial y)_x = (\partial N/\partial x)_y$, karena keduanya sama dengan turunan kedua campuran $\partial^2 f/\partial x\,\partial y$, dan urutan penurunan tidak berpengaruh.

Keempat persamaan fundamental adalah diferensial eksak, karena *U*, *H*, *A*, dan *G* fungsi keadaan. Menerapkan uji eksak pada masing-masing menghasilkan empat hubungan yang disebut **hubungan Maxwell**:

::: {.inti}
$$
\begin{aligned}
\text{dari } dU&: & \left(\frac{\partial T}{\partial V}\right)_S &= -\left(\frac{\partial p}{\partial S}\right)_V\\
\text{dari } dH&: & \left(\frac{\partial T}{\partial p}\right)_S &= \left(\frac{\partial V}{\partial S}\right)_p\\
\text{dari } dA&: & \left(\frac{\partial S}{\partial V}\right)_T &= \left(\frac{\partial p}{\partial T}\right)_V\\
\text{dari } dG&: & \left(\frac{\partial S}{\partial p}\right)_T &= -\left(\frac{\partial V}{\partial T}\right)_p
\end{aligned} \qquad \text{(7.10)}
$$
:::

Dua yang terakhir paling berguna, karena ruas kanannya dapat diukur dengan mudah dan ruas kirinya tidak. Entropi tidak dapat diukur dengan alat apa pun secara langsung; tetapi bagaimana volume berubah dengan suhu, atau tekanan dengan suhu, dapat diukur dengan pipa kapiler dan manometer. Hubungan Maxwell mengubah pertanyaan yang sukar menjadi pertanyaan yang mudah.

Keempat hubungan itu, beserta keempat persamaan fundamental, tidak perlu dihafal satu per satu. Gambar 7.4 memberi alat ingat yang disebut **kotak termodinamika**. Setiap fungsi energi (*U*, *H*, *A*, *G*) terletak di sisi kotak, diapit kedua variabel alaminya di sudut. Untuk menulis diferensialnya, ambil kedua variabel alami itu; koefisien setiap diferensial adalah variabel di ujung lain panah diagonal, bertanda plus bila panah menunjuk **dari** variabel alami ke koefisiennya, dan minus bila sebaliknya. Contohnya *U*, yang diapit *S* dan *V*: panah dari *S* ke *T* memberi $+T\,dS$, dan panah dari *p* ke *V* (menuju variabel alami) memberi $-p\,dV$, sehingga $dU = T\,dS - p\,dV$. Coba periksa sendiri bahwa cara yang sama memberi *dH*, *dA*, dan *dG* pada (7.8).

![Gambar 7.4 Kotak termodinamika. Fungsi energi di sisi, variabel alaminya di kedua sudut yang mengapitnya. Koefisien diferensial dibaca di ujung lain panah diagonal: tanda plus bila panah menjauhi variabel alami, minus bila menuju ke sana.](fig/b07-kotak.png){width=42%}

Untuk cairan dan padatan, ruas kanan hubungan terakhir dinyatakan dengan **koefisien muai volume** $\alpha = (1/V)(\partial V/\partial T)_p$, besaran yang ditabelkan untuk banyak zat. Maka $(\partial S/\partial p)_T = -\alpha V$.

Pemakaian penting lainnya adalah menghitung bagaimana energi dalam bergantung pada volume. Dari $dU = T\,dS - p\,dV$, membagi dengan *dV* pada suhu tetap dan memakai hubungan Maxwell ketiga:

$$
\left(\frac{\partial U}{\partial V}\right)_T = T\left(\frac{\partial p}{\partial T}\right)_V - p . \qquad \text{(7.11)}
$$

Besaran ini disebut **tekanan dalam** $\pi_T$. Ia mengukur seberapa besar energi dalam berubah ketika molekul-molekul dijauhkan pada suhu tetap, yaitu mengukur gaya antarmolekul. Persamaan (7.11) disebut **persamaan keadaan termodinamika**, karena menghubungkan energi dengan persamaan keadaan *p*(*T*, *V*).

Hubungan Maxwell ketiga juga melengkapi rumus entropi yang dijanjikan di subbab 6.1. Pandang entropi sebagai fungsi *T* dan *V*: $dS = (\partial S/\partial T)_V\,dT + (\partial S/\partial V)_T\,dV$. Koefisien pertama adalah $C_V/T$, karena pada volume tetap $dq_\text{rev} = C_V\,dT$; koefisien kedua diganti dengan hubungan Maxwell. Dengan cara yang sama untuk *T* dan *p*, memakai hubungan Maxwell keempat dan $dq_\text{rev} = C_p\,dT$ pada tekanan tetap:
$$
dS = \frac{C_V}{T}\,dT + \left(\frac{\partial p}{\partial T}\right)_V dV , \qquad dS = \frac{C_p}{T}\,dT - \alpha V\,dp .
$$
Kedua rumus ini berlaku untuk zat apa pun: gas nyata, cairan, atau padatan. Untuk gas ideal, $(\partial p/\partial T)_V = nR/V$ dan $\alpha V = nR/p$, sehingga keduanya kembali menjadi (6.1) dan (6.2).

::: {.contoh}
**Contoh 7.11 · Tekanan dalam gas ideal dan gas van der Waals**

Hitung $\pi_T$ untuk (a) gas ideal, (b) gas van der Waals. (c) Berapa nilainya untuk N₂ pada volume molar 1,00 L mol⁻¹?

**Penyelesaian.** (a) $p = nRT/V$, sehingga $(\partial p/\partial T)_V = nR/V$ dan $\pi_T = T(nR/V) - p = p - p = 0$.

(b) $p = nRT/(V - nb) - an^2/V^2$, sehingga $(\partial p/\partial T)_V = nR/(V - nb)$ dan
$$
\pi_T = \frac{nRT}{V - nb} - p = \frac{an^2}{V^2} .
$$
(c) Untuk satu mol: $\pi_T = a/V_\text{m}^2 = 1{,}370/1{,}00^2 = 1{,}37$ bar.

**Memahami hasil.** Hasil (a) **membuktikan** apa yang di Bab 3 hanya kita anggap dari gambaran molekul: energi dalam gas ideal tidak bergantung pada volume. Hasil (b) menunjukkan bahwa untuk gas nyata, energi dalam naik ketika volume bertambah, karena molekul harus "memanjat" keluar dari sumur tarikan; tetapan *a* van der Waals ternyata mengukur tekanan dalam itu secara langsung.
:::

::: {.contoh}
**Contoh 7.12 · Entropi air yang ditekan**

Untuk air cair pada 25 °C, $\alpha = 2{,}07 \times 10^{-4}$ K⁻¹ dan $V_\text{m} = 18{,}07$ cm³ mol⁻¹. Hitung perubahan entropi satu mol air bila tekanannya dinaikkan 100 bar pada suhu tetap. Bandingkan dengan gas ideal yang tekanannya dinaikkan dari 1 bar ke 101 bar.

**Penyelesaian.** Dari hubungan Maxwell keempat, $(\partial S/\partial p)_T = -\alpha V_\text{m}$, yang hampir tetap untuk cairan:
$$
\Delta S = -\alpha V_\text{m}\Delta p = -(2{,}07 \times 10^{-4})(18{,}07 \times 10^{-6})(1{,}00 \times 10^7)\ \text{J K}^{-1} = -0{,}037\ \text{J K}^{-1} .
$$
Gas ideal: $\Delta S = -R\ln101 = -38{,}4$ J K⁻¹.

**Memahami hasil.** Entropi air hampir tidak berubah walaupun ditekan seratus kali tekanan atmosfer, seribu kali lebih kecil daripada gas. Inilah dasar anggapan yang kita pakai sejak Bab 6: entropi cairan dan padatan praktis hanya bergantung pada suhu.
:::

::: {.dalam}
**Lebih dalam: $C_p - C_V$ untuk zat apa pun.** Untuk gas ideal, $C_p - C_V = nR$ (subbab 4.2). Dengan hubungan Maxwell, dapat diturunkan hubungan umum
$$
C_p - C_V = \frac{TV\alpha^2}{\kappa_T} ,
$$
dengan $\kappa_T = -(1/V)(\partial V/\partial p)_T$ **kompresibilitas isotermal**. Untuk gas ideal, $\alpha = 1/T$ dan $\kappa_T = 1/p$, sehingga ruas kanan menjadi $TV(1/T^2)p = pV/T = nR$, sesuai dengan yang sudah kita ketahui. Untuk air cair pada 25 °C ($\alpha = 2{,}07 \times 10^{-4}$ K⁻¹, $\kappa_T = 4{,}52 \times 10^{-10}$ Pa⁻¹), selisih molarnya hanya $0{,}51$ J K⁻¹ mol⁻¹, kurang dari 1% dari $C_{p,\text{m}} = 75{,}3$. Hasil umum ini juga membuktikan bahwa $C_p \ge C_V$ untuk setiap zat yang stabil, karena $\alpha^2 \ge 0$ dan $\kappa_T > 0$. Air pada 4 °C, tempat $\alpha = 0$, adalah contoh langka zat dengan $C_p = C_V$.
:::

::: {.contoh}
**Contoh 7.13 · Energi yang diperlukan untuk menjauhkan molekul**

Satu mol N₂ ($a = 1{,}370$ L² bar mol⁻²) memuai secara isotermal dari 1,00 L ke 10,0 L. Hitung Δ*U* menurut persamaan van der Waals.

**Rencana.** Tekanan dalam $\pi_T = (\partial U/\partial V)_T = an^2/V^2$ diintegralkan terhadap volume.

**Penyelesaian.**
$$
\Delta U = \int_{V_1}^{V_2}\frac{an^2}{V^2}dV = an^2\left(\frac{1}{V_1} - \frac{1}{V_2}\right) = (1{,}370)(1)\left(1 - 0{,}100\right)\ \text{L bar} = 1{,}233\ \text{L bar} = 123\ \text{J} .
$$

**Memahami hasil.** Untuk gas ideal, Δ*U* proses ini nol. Gas nyata memerlukan 123 J untuk menarik molekul-molekulnya saling menjauh. Bila ekspansi itu berlangsung ke dalam vakum tanpa kalor dari luar (ekspansi Joule), energi itu diambil dari gerak molekul sendiri, sehingga gas sedikit mendingin. Dengan $C_{V,\text{m}} = 20{,}8$ J K⁻¹ mol⁻¹, penurunan suhunya sekitar $123/20{,}8 \approx 6$ K: kecil, tetapi nyata dan terukur.
:::

::: {.kuis}
**Kuis cepat 7.6** Dari hubungan Maxwell keempat, apakah entropi karet yang ditekan bertambah atau berkurang, bila karet itu memuai ketika dipanaskan?
:::


## 7.7 Ketergantungan G pada suhu: persamaan Gibbs–Helmholtz

Dari (7.9) kita tahu bahwa $(\partial G/\partial T)_p = -S$. Rumus ini benar tetapi kurang praktis untuk reaksi kimia, karena kita lebih sering mengetahui entalpi reaksi daripada entropinya. Dapatkah ketergantungan *G* pada suhu dinyatakan dengan *H*?

Bisa, dengan memandang *G*/*T* sebagai ganti *G*. Turunan hasil bagi memberi

$$
\left(\frac{\partial (G/T)}{\partial T}\right)_p = \frac{1}{T}\left(\frac{\partial G}{\partial T}\right)_p - \frac{G}{T^2} = -\frac{S}{T} - \frac{G}{T^2} = -\frac{TS + G}{T^2} .
$$

Karena $G + TS = H$, pembilang ini tidak lain adalah *H*:

::: {.inti}
$$
\left(\frac{\partial (G/T)}{\partial T}\right)_p = -\frac{H}{T^2} \qquad \text{(7.12)}
$$
**Persamaan Gibbs–Helmholtz.** Untuk reaksi, berlaku hal yang sama dengan Δ*G* dan Δ*H*.
:::

Bila $\Delta H$ dianggap tidak bergantung pada suhu, persamaan ini dapat diintegralkan dari $T_1$ ke $T_2$:

$$
\frac{\Delta G(T_2)}{T_2} = \frac{\Delta G(T_1)}{T_1} + \Delta H\left(\frac{1}{T_2} - \frac{1}{T_1}\right) . \qquad \text{(7.13)}
$$

Mengapa bentuk ini lebih berguna daripada $\Delta G = \Delta H - T\Delta S$? Hasil keduanya sama bila Δ*H* dan Δ*S* dianggap tetap, tetapi (7.12) menunjukkan sesuatu yang lebih dalam: **perubahan Δ*G*/*T* terhadap suhu hanya ditentukan oleh entalpi reaksi**. Di Bab 12, karena $\Delta G^\circ/T = -R\ln K$, persamaan ini akan berubah menjadi persamaan van 't Hoff, yang menjelaskan mengapa tetapan kesetimbangan reaksi eksoterm turun bila suhu naik.

::: {.contoh}
**Contoh 7.14 · Sintesis amonia pada 500 K**

Untuk $\text{N}_2(g) + 3\text{H}_2(g) \to 2\text{NH}_3(g)$, $\Delta_\text{r}G^\circ(298\ \text{K}) = -32{,}90$ kJ mol⁻¹ dan $\Delta_\text{r}H^\circ = -92{,}22$ kJ mol⁻¹. Hitung $\Delta_\text{r}G^\circ$ pada 500 K dengan (7.13).

**Penyelesaian.**
$$
\frac{\Delta G(500)}{500} = \frac{-32{,}90}{298{,}15} + (-92{,}22)\left(\frac{1}{500} - \frac{1}{298{,}15}\right) = -0{,}1103 + 0{,}1249 = +0{,}0145\ \text{kJ K}^{-1}\text{mol}^{-1} ,
$$
sehingga $\Delta_\text{r}G^\circ(500\ \text{K}) = +7{,}3$ kJ mol⁻¹.

**Memahami hasil.** Pada suhu kamar sintesis amonia standar spontan, tetapi pada 500 K tidak lagi: Δ*G*° berganti tanda di sekitar 464 K (Bab 6, Soal 45). Hasil yang sama diperoleh dari $\Delta H - T\Delta S = -92{,}22 - (500)(-0{,}1988) = +7{,}2$ kJ mol⁻¹, dalam batas pembulatan. Reaksi eksoterm yang mengurangi jumlah gas selalu menjadi kurang menguntungkan pada suhu tinggi, dan Haber harus berkompromi antara laju (memerlukan suhu tinggi) dan hasil (memerlukan suhu rendah).
:::

Gambar 7.5 menampilkan hasil ini untuk seluruh rentang suhu. Karena $\Delta_\text{r}H^\circ$ dan $\Delta_\text{r}S^\circ$ hampir tetap, $\Delta_\text{r}G^\circ$ berubah hampir lurus dengan *T*, dengan kemiringan $-\Delta_\text{r}S^\circ$. Untuk reaksi yang mengurangi jumlah mol gas, $\Delta_\text{r}S^\circ < 0$, sehingga garisnya naik dan suatu saat melewati nol.

![Gambar 7.5 Energi Gibbs standar sintesis amonia terhadap suhu, dengan $\Delta_\text{r}H^\circ$ dan $\Delta_\text{r}S^\circ$ dianggap tetap. Garis memotong nol di 464 K; kemiringannya adalah $-\Delta_\text{r}S^\circ$ = +0,199 kJ K⁻¹ mol⁻¹. Kotak: nilai pada 298 K dan 500 K (Contoh 7.14).](fig/b07-GTamonia.png){width=80%}

::: {.kuis}
**Kuis cepat 7.7** Untuk reaksi endoterm, apakah Δ*G*/*T* bertambah atau berkurang bila suhu dinaikkan?
:::


## 7.8 Ketergantungan G pada tekanan

Hasil kedua (7.9), $(\partial G/\partial p)_T = V$, mengatakan bahwa *G* selalu naik bila tekanan naik, sebanding dengan volume. Seberapa banyak? Jawabannya sangat berbeda untuk fasa terkondensasi dan untuk gas, dan perbedaan itulah yang mendasari banyak gejala kimia.

**Cairan dan padatan.** Volume hampir tidak berubah dengan tekanan, sehingga integralnya sederhana:

$$
\Delta G = V\Delta p . \qquad \text{(7.14)}
$$

Volume molar cairan dan padatan kecil (puluhan cm³ mol⁻¹), sehingga perubahan *G* terhadap tekanan sangat kecil kecuali pada tekanan yang sangat tinggi.

**Gas ideal.** Volume bergantung kuat pada tekanan, $V = nRT/p$, sehingga

$$
\Delta G = \int_{p_1}^{p_2}\frac{nRT}{p}\,dp = nRT\ln\frac{p_2}{p_1} . \qquad \text{(7.15)}
$$

Bila $p_1$ adalah tekanan standar $p^\circ = 1$ bar, energi Gibbs molar gas ideal pada tekanan sembarang *p* adalah

::: {.inti}
$$
G_\text{m}(p) = G_\text{m}^\circ + RT\ln\frac{p}{p^\circ} \qquad \text{(7.16)}
$$
Energi Gibbs molar gas ideal naik secara logaritmik terhadap tekanan.
:::

Persamaan (7.16) mungkin tampak sederhana, tetapi ia adalah salah satu yang terpenting di seluruh termodinamika kimia. Di Bab 9 ia akan menjadi rumus potensial kimia, dan di Bab 12 suku logaritmanya akan berubah menjadi tetapan kesetimbangan.

::: {.contoh}
**Contoh 7.15 · Air dan uap di bawah tekanan**

Hitung kenaikan energi Gibbs molar pada 25 °C bila tekanan dinaikkan dari 1 bar ke 1000 bar untuk (a) air cair ($V_\text{m} = 18{,}07$ cm³ mol⁻¹), (b) gas ideal.

**Penyelesaian.** (a) $\Delta G_\text{m} = (18{,}07 \times 10^{-6}\ \text{m}^3)(999 \times 10^5\ \text{Pa}) = 1{,}81$ kJ mol⁻¹. (b) $\Delta G_\text{m} = RT\ln1000 = (8{,}314)(298{,}15)(6{,}908)$ J mol⁻¹ $= 17{,}1$ kJ mol⁻¹.

**Memahami hasil.** Untuk tekanan yang sama, *G* gas naik hampir sepuluh kali lebih banyak daripada *G* cairan, dan untuk tekanan sedang perbedaannya jauh lebih besar lagi. Inilah sebabnya tekanan tinggi mendorong gas menjadi cairan: memampatkan gas menaikkan *G*-nya jauh lebih cepat, sampai pada suatu tekanan *G* cairan menjadi lebih rendah dan gas mengembun. Perhitungan kuantitatifnya adalah persamaan Clapeyron di Bab 8.
:::

::: {.contoh}
**Contoh 7.16 · Membuat intan dari grafit**

Pada 298 K, $\Delta_\text{r}G^\circ = +2{,}90$ kJ mol⁻¹ untuk C(grafit) → C(intan): pada 1 bar, intan tidak stabil. Massa jenis grafit 2,267 g cm⁻³ dan intan 3,513 g cm⁻³. Taksir tekanan yang diperlukan agar intan menjadi stabil pada 298 K.

**Rencana.** Intan lebih rapat, sehingga volume molarnya lebih kecil. Menaikkan tekanan menaikkan *G* grafit lebih banyak daripada *G* intan, sehingga Δ*G* reaksi turun. Cari tekanan ketika Δ*G* = 0.

**Penyelesaian.** $V_\text{m}$(grafit) $= 12{,}011/2{,}267 = 5{,}298$ cm³ mol⁻¹, $V_\text{m}$(intan) $= 3{,}419$ cm³ mol⁻¹, sehingga $\Delta V_\text{m} = -1{,}879$ cm³ mol⁻¹. Dari (7.14) untuk reaksi, $\Delta G(p) = \Delta G^\circ + \Delta V(p - p^\circ)$. Δ*G* = 0 bila
$$
p - p^\circ = \frac{-\Delta G^\circ}{\Delta V} = \frac{-2900\ \text{J mol}^{-1}}{-1{,}879 \times 10^{-6}\ \text{m}^3\text{mol}^{-1}} = 1{,}54 \times 10^9\ \text{Pa} \approx 15\ \text{kbar} .
$$

**Memahami hasil.** Sekitar lima belas ribu atmosfer. Intan sintetis industri dibuat pada tekanan sekitar 50–60 kbar dan suhu 1500–2000 °C, jauh di atas batas termodinamika ini, karena pada suhu kamar perubahan grafit menjadi intan sangat lambat; suhu tinggi diperlukan untuk lajunya, dan suhu tinggi menggeser tekanan kesetimbangan ke atas. Di dalam Bumi, intan alam terbentuk pada kedalaman lebih dari 150 km, tempat tekanan dan suhu seperti itu terjadi secara alami.
:::

![Gambar 7.6 Energi Gibbs molar grafit dan intan terhadap tekanan pada 298 K. Kemiringan setiap garis adalah volume molarnya. Garis intan mulai 2,90 kJ mol⁻¹ lebih tinggi tetapi naik lebih lambat, dan kedua garis berpotongan di sekitar 15 kbar (Contoh 7.16).](fig/b07-intan.png){width=80%}

::: {.contoh}
**Contoh 7.17 · Tekanan uap air dari tabel energi Gibbs**

Untuk $\text{H}_2\text{O}(l) \to \text{H}_2\text{O}(g)$ pada 298,15 K, $\Delta_\text{vap}G^\circ = +8{,}55$ kJ mol⁻¹. Pada tekanan uap berapa air cair dan uapnya berada dalam kesetimbangan?

**Penyelesaian.** *G* cairan hampir tidak bergantung pada tekanan, sedangkan $G_\text{m}$ uap mengikuti $G_\text{m}^\circ + RT\ln(p/p^\circ)$. Kesetimbangan berarti $\Delta G = 0$:
$$
0 = \Delta_\text{vap}G^\circ + RT\ln\frac{p}{p^\circ} \quad\Rightarrow\quad p = p^\circ\exp\left(-\frac{\Delta_\text{vap}G^\circ}{RT}\right) = (1\ \text{bar})\exp\left(-\frac{8550}{(8{,}314)(298{,}15)}\right) = 0{,}0317\ \text{bar} .
$$

**Memahami hasil.** Hasilnya 3,17 kPa, tepat tekanan uap air pada 25 °C yang tercantum di tabel. $\Delta_\text{vap}G^\circ$ positif **tidak** berarti air tidak menguap; artinya air tidak menguap menjadi uap **bertekanan 1 bar**. Selama tekanan parsial uap di udara di bawah 3,17 kPa, Δ*G* penguapan negatif dan air di gelas terbuka terus menguap. Bab 8 dan Bab 12 mengembangkan gagasan ini: kesetimbangan tercapai ketika suku $RT\ln p$ tepat menghapus $\Delta G^\circ$.
:::

Gambar 7.7 membandingkan kedua hasil ini. Untuk gas, energi Gibbs naik tajam ketika tekanan naik dari nilai kecil dan terus naik secara logaritmik; menurunkan tekanan gas sepuluh kali menurunkan $G_\text{m}$-nya sebesar *RT* ln 10 = 5,7 kJ mol⁻¹ pada 25 °C. Untuk cairan, garisnya hampir datar: menaikkan tekanan air dari 1 bar ke 10 bar hanya menaikkan $G_\text{m}$-nya sekitar 16 J mol⁻¹. Itulah sebabnya dalam perhitungan kesetimbangan, tekanan hampir selalu boleh diabaikan untuk zat padat dan cair, tetapi tidak pernah untuk gas.

![Gambar 7.7 Perubahan energi Gibbs molar terhadap tekanan pada 298 K, relatif terhadap nilainya pada 1 bar. Gas ideal mengikuti *RT* ln(*p*/*p*°); air cair mengikuti $V_\text{m}(p - p^\circ)$, yang pada skala ini hampir tidak terlihat berubah.](fig/b07-Gp.png){width=76%}

::: {.kuis}
**Kuis cepat 7.8** Es kurang rapat daripada air cair. Bila tekanan dinaikkan pada 0 °C, fasa mana yang *G*-nya naik lebih banyak? Apa akibatnya bagi titik leleh es?
:::


## 7.9 Energi bebas Gibbs reaksi standar

Seperti entalpi, energi Gibbs reaksi standar dapat dihitung dari tabel. **Energi Gibbs pembentukan standar** $\Delta_\text{f}G^\circ$ adalah energi Gibbs reaksi standar untuk membentuk satu mol zat dari unsur-unsurnya dalam keadaan acuan. Seperti entalpi pembentukan, ia bernilai nol untuk unsur dalam keadaan acuannya. Maka

::: {.inti}
$$
\Delta_\text{r}G^\circ = \sum_\text{hasil}\nu\,\Delta_\text{f}G^\circ - \sum_\text{pereaksi}\nu\,\Delta_\text{f}G^\circ \qquad \text{(7.17)}
$$
:::

Cara kedua adalah menghitung $\Delta_\text{r}H^\circ$ dari Tabel 4.1 dan $\Delta_\text{r}S^\circ$ dari Tabel 6.1, lalu memakai (7.5). Kedua cara memberi hasil yang sama, karena tabel $\Delta_\text{f}G^\circ$ memang disusun dengan cara kedua.

| Zat | $\Delta_\text{f}G^\circ$ (kJ mol⁻¹) | Zat | $\Delta_\text{f}G^\circ$ (kJ mol⁻¹) |
|---|---|---|---|
| H₂O(l) | −237,13 | CH₄(g) | −50,72 |
| H₂O(g) | −228,57 | NH₃(g) | −16,45 |
| CO₂(g) | −394,36 | NO(g) | +86,55 |
| CO(g) | −137,17 | NO₂(g) | +51,31 |
| CaCO₃(s) | −1128,8 | O₃(g) | +163,2 |
| CaO(s) | −604,03 | C(intan) | +2,90 |
| C₂H₅OH(l) | −174,78 | C₆H₆(l) | +124,3 |

Tabel 7.1 Energi Gibbs pembentukan standar pada 298,15 K.

Tanda $\Delta_\text{f}G^\circ$ memberi informasi tentang **kestabilan termodinamika** senyawa terhadap unsur-unsurnya. Senyawa dengan $\Delta_\text{f}G^\circ$ negatif, seperti air dan CO₂, stabil: mereka tidak terurai dengan sendirinya menjadi unsur. Senyawa dengan $\Delta_\text{f}G^\circ$ positif, seperti NO, ozon, dan benzena, secara termodinamika cenderung terurai menjadi unsur-unsurnya. Bahwa benzena tetap bertahan di botol laboratorium menunjukkan sekali lagi bahwa termodinamika hanya berbicara tentang arah, bukan laju: senyawa-senyawa itu **stabil secara kinetik**, karena penguraiannya memerlukan pemutusan ikatan dengan penghalang energi yang tinggi.

::: {.contoh}
**Contoh 7.18 · Memeriksa konsistensi tabel**

Hitung $\Delta_\text{f}G^\circ$ H₂O(l) dari $\Delta_\text{f}H^\circ = -285{,}83$ kJ mol⁻¹ dan entropi molar standar (Tabel 6.1), lalu bandingkan dengan Tabel 7.1.

**Penyelesaian.** $\Delta_\text{f}S^\circ = 69{,}91 - 130{,}68 - \tfrac12(205{,}14) = -163{,}34$ J K⁻¹ mol⁻¹. Maka $\Delta_\text{f}G^\circ = -285{,}83 - (298{,}15)(-0{,}163\,34) = -237{,}13$ kJ mol⁻¹, sama persis dengan tabel.

**Memahami hasil.** Ketiga tabel, entalpi pembentukan, entropi mutlak, dan energi Gibbs pembentukan, saling terikat oleh $G = H - TS$. Bila dua di antaranya diketahui, yang ketiga dapat dihitung. Kecocokan sempurna ini juga menjadi cara memeriksa salah ketik dalam tabel.
:::

::: {.contoh}
**Contoh 7.19 · Pembuatan asam nitrat dan nasib ozon**

Hitung $\Delta_\text{r}G^\circ$ pada 298 K untuk (a) $4\text{NH}_3(g) + 5\text{O}_2(g) \to 4\text{NO}(g) + 6\text{H}_2\text{O}(g)$; (b) $2\text{O}_3(g) \to 3\text{O}_2(g)$.

**Penyelesaian.** (a) $4(86{,}55) + 6(-228{,}57) - 4(-16{,}45) = -959{,}4$ kJ mol⁻¹. (b) $0 - 2(163{,}2) = -326{,}4$ kJ mol⁻¹.

**Memahami hasil.** (a) Oksidasi amonia sangat menguntungkan, tetapi pada industri ia tetap memerlukan katalis platina dan suhu tinggi untuk berlangsung cepat, dan katalis itu dipilih supaya hasilnya NO, bukan N₂ yang secara termodinamika lebih disukai lagi. (b) Ozon secara termodinamika tidak stabil dan cenderung berubah menjadi oksigen biasa. Lapisan ozon di stratosfer bertahan karena terus-menerus dibentuk kembali oleh sinar ultraviolet matahari, yang memberikan energi Gibbs yang diperlukan. Proses yang tidak spontan dapat terjadi bila ada sumber kerja dari luar, dalam hal ini cahaya.
:::

::: {.contoh}
**Contoh 7.20 · Metana yang terurai pada suhu tinggi**

Untuk metana, $\Delta_\text{f}H^\circ = -74{,}81$ kJ mol⁻¹; entropi standar CH₄(g), C(grafit), dan H₂(g) berturut-turut 186,26; 5,74; dan 130,68 J K⁻¹ mol⁻¹. Anggap Δ*H* dan Δ*S* tidak bergantung pada suhu. (a) Hitung $\Delta_\text{f}G^\circ$ CH₄ pada 1000 K. (b) Di atas suhu berapa metana tidak stabil terhadap unsur-unsurnya?

**Penyelesaian.** $\Delta_\text{f}S^\circ = 186{,}26 - 5{,}74 - 2(130{,}68) = -80{,}84$ J K⁻¹ mol⁻¹.

(a) $\Delta_\text{f}G^\circ(1000\ \text{K}) = -74{,}81 - (1000)(-0{,}080\,84) = +6{,}0$ kJ mol⁻¹.

(b) $T = 74{,}81/0{,}080\,84 = 925$ K.

**Memahami hasil.** Pada suhu kamar metana stabil ($\Delta_\text{f}G^\circ = -50{,}7$ kJ mol⁻¹), tetapi di atas sekitar 650 °C ia cenderung terurai menjadi karbon dan hidrogen, karena tiga molekul gas lebih kacau daripada satu molekul gas dan padatan. Kecenderungan ini dimanfaatkan dalam **pirolisis metana**, cara membuat hidrogen tanpa melepaskan CO₂: karbonnya tertinggal sebagai padatan. Stabilitas termodinamika bukan sifat tetap suatu senyawa; ia selalu "pada suhu berapa".
:::

::: {.terapan}
**Diagram Ellingham: mengapa kokas dapat melebur bijih besi.** Dalam metalurgi, Δ*G*° pembentukan oksida digambar terhadap suhu untuk satu mol O₂ (Gambar 7.8). Karena $\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ$ dan keduanya hampir tidak bergantung suhu, setiap reaksi menjadi garis lurus dengan kemiringan −Δ*S*°. Oksida logam padat mempunyai Δ*S*° negatif (gas O₂ hilang), sehingga garisnya naik. Pembentukan CO justru menghasilkan gas (2 mol CO dari 1 mol O₂), sehingga garisnya **turun**. Di atas titik potong kedua garis, karbon mengikat oksigen lebih kuat daripada besi, dan reaksi $\text{FeO} + \text{C} \to \text{Fe} + \text{CO}$ menjadi spontan. Aluminium oksida berada jauh di bawah semua garis karbon dalam rentang suhu tanur, sehingga aluminium tidak dapat dibuat dengan kokas dan harus dielektrolisis (proses Hall–Héroult).

![Gambar 7.8 Diagram Ellingham sederhana, dihitung dari Δ*H*° dan *S*° pada 298 K yang dianggap tetap. Garis 2C + O₂ → 2CO turun karena reaksi menghasilkan gas; di atas sekitar 1000 K garis itu berada di bawah garis FeO, sehingga karbon dapat mereduksi bijih besi.](fig/b07-ellingham.png){width=82%}
:::

::: {.kuis}
**Kuis cepat 7.9** Mengapa $\Delta_\text{f}G^\circ$ C(intan) positif, padahal intan terbentuk secara alami?
:::

### Menuju bab berikutnya

Gambar 7.1 sudah memberi kita petunjuk tentang perubahan fasa: pada setiap suhu, zat memilih fasa dengan energi Gibbs terendah, dan titik leleh serta titik didih adalah tempat garis-garis *G* berpotongan. Contoh 7.15 dan 7.16 menunjukkan bahwa tekanan juga menggeser titik-titik potong itu. Bab 8 menjadikan gambaran ini kuantitatif: persamaan Clapeyron dan Clausius–Clapeyron menjelaskan bagaimana titik didih bergantung pada tekanan, dan diagram fasa air dan CO₂ merangkum di mana setiap fasa stabil.

