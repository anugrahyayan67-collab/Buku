<!-- PEMBUKA Bab 6 Edisi 1 -->
# Bab 6 Menghitung Perubahan Entropi dan Hukum Ketiga

Berapa energi dalam segelas air? Di Bab 3 kita melihat bahwa pertanyaan itu tidak dapat dijawab: hanya perubahan energi dalam yang bermakna. Sekarang ajukan pertanyaan yang serupa untuk entropi: berapa entropi segelas air? Anehnya, untuk entropi pertanyaan ini **mempunyai** jawaban. Tabel data termodinamika mencantumkan entropi molar standar air cair, 69,9 J K⁻¹ mol⁻¹, sebagai angka mutlak, bukan selisih terhadap suatu acuan sembarang. Tabel yang sama mencantumkan intan 2,4, besi 27,3, uap air 188,8, dan helium 126,2 J K⁻¹ mol⁻¹.

Dari mana angka-angka mutlak itu? Dan mengapa urutannya seperti itu: intan, yang paling keras dan teratur, paling kecil; uap air jauh lebih besar daripada air cair; dan helium, gas paling sederhana, ternyata lebih kecil daripada uap air?

Bab ini menjawab kedua pertanyaan itu sambil membangun alat lengkap untuk menghitung entropi. Kita mulai dengan perubahan entropi gas ideal ketika suhu, volume, dan tekanannya berubah, termasuk ketika gas-gas bercampur. Lalu kita menghitung entropi perubahan fasa, juga pada suhu yang bukan suhu transisi normalnya, dan entropi pemanasan zat yang kapasitas kalornya berubah dengan suhu. Hukum ketiga termodinamika kemudian memberi titik nol alami bagi entropi, sehingga kita dapat menghitung entropi mutlak dari pengukuran kalor. Dengan entropi mutlak, entropi reaksi kimia dapat dihitung dari tabel, persis seperti entalpi reaksi di Bab 4. Bab ditutup dengan memakai kedua tabel bersama-sama untuk meramalkan arah reaksi.

::: {.strategi}
**Pertanyaan pembuka**

1. Bagaimana entropi gas berubah bila suhunya dinaikkan pada volume tetap, dibandingkan pada tekanan tetap?
2. Mengapa pencampuran dua gas yang berbeda menaikkan entropi, tetapi "pencampuran" dua bagian gas yang sama tidak?
3. Bagaimana menghitung entropi pembekuan air yang terjadi pada −10 °C, padahal titik bekunya 0 °C?
4. Mengapa entropi dapat mempunyai nilai mutlak, sedangkan energi dalam dan entalpi tidak?
5. Mengapa entropi molar gas jauh lebih besar daripada entropi cairan dan padatan?
6. Bagaimana tabel entropi dan entalpi bersama-sama meramalkan suhu mulai terurainya batu kapur?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Menghitung Δ*S* gas ideal sebagai fungsi suhu dan volume, serta sebagai fungsi suhu dan tekanan.
2. Menghitung entropi pencampuran gas ideal.
3. Menghitung entropi perubahan fasa pada suhu transisi normal dan pada suhu lain dengan siklus termodinamika.
4. Menghitung entropi pemanasan dengan kapasitas kalor yang bergantung pada suhu.
5. Menyatakan hukum ketiga dan memakai hukum *T*³ Debye untuk suhu sangat rendah.
6. Menghitung entropi mutlak dari data kalorimetri.
7. Menghitung entropi reaksi standar dari entropi molar standar.
8. Memakai $\Delta S_\text{total}$ untuk meramalkan arah reaksi dan suhu peralihannya.
:::

::: {.mat}
**Prasyarat**

Dari Bab 5: definisi entropi, $dS = dq_\text{rev}/T$, ketaksamaan Clausius, dan rumus Boltzmann (subbab 5.6–5.8). Dari Bab 3–4: kapasitas kalor $C_V$ dan $C_p$ (subbab 3.9, 4.2). Dari matematika: $\int dx/x = \ln x$ dan sifat logaritma.
:::


## 6.1 Entropi sebagai fungsi T dan V

Entropi adalah fungsi keadaan, sehingga perubahannya hanya bergantung pada keadaan awal dan akhir. Untuk gas, keadaan ditentukan oleh dua variabel, misalnya suhu dan volume. Bagaimana menghitung Δ*S* bila keduanya berubah sekaligus?

Kuncinya adalah memilih jalan reversibel yang paling mudah dihitung. Karena hasilnya tidak bergantung pada jalan, kita boleh memecah perubahan menjadi dua langkah sederhana: ubah volume pada suhu tetap, lalu ubah suhu pada volume tetap.

Untuk gas ideal, kita dapat melakukan ini dengan hukum pertama secara langsung. Pada proses reversibel, $dq_\text{rev} = dU - dw$. Untuk gas ideal $dU = nC_{V,\text{m}}\,dT$ (subbab 3.8), dan kerja reversibelnya $dw = -p\,dV$, sehingga $dq_\text{rev} = nC_{V,\text{m}}\,dT + p\,dV$. Membagi dengan *T* dan memakai $p/T = nR/V$:

$$
dS = \frac{dq_\text{rev}}{T} = nC_{V,\text{m}}\frac{dT}{T} + nR\frac{dV}{V} .
$$

Kedua suku ini masing-masing hanya bergantung pada satu variabel, sehingga dapat diintegralkan terpisah. Bila $C_{V,\text{m}}$ tetap:

::: {.inti}
$$
\Delta S = nC_{V,\text{m}}\ln\frac{T_2}{T_1} + nR\ln\frac{V_2}{V_1} \qquad \text{(6.1)}
$$
**Entropi gas ideal sebagai fungsi suhu dan volume.** Entropi bertambah bila suhu naik (molekul mempunyai lebih banyak cara membagi energi) dan bila volume bertambah (molekul mempunyai lebih banyak tempat).
:::

Kedua suku mempunyai gambaran molekul yang jelas. Suku pertama: suhu yang lebih tinggi berarti energi yang lebih besar, yang dapat dibagi di antara molekul-molekul dengan lebih banyak cara. Suku kedua: volume yang lebih besar berarti lebih banyak posisi yang dapat ditempati, persis seperti hitungan Boltzmann di subbab 5.8.

Persamaan (6.1) juga memeriksa dirinya sendiri. Untuk proses adiabatik reversibel, Δ*S* harus nol karena $q_\text{rev} = 0$. Dengan $R/C_{V,\text{m}} = \gamma - 1$, syarat $\Delta S = 0$ menjadi $\ln(T_2/T_1) = -(\gamma - 1)\ln(V_2/V_1)$, atau $TV^{\gamma - 1} = \text{tetap}$, tepat persamaan adiabat dari Bab 3. Pada ekspansi adiabatik, kenaikan entropi karena volume yang bertambah tepat diimbangi penurunan entropi karena suhu yang turun.

::: {.contoh}
**Contoh 6.1 · Memanaskan helium dalam wadah tertutup**

Satu mol helium dipanaskan dari 300 K ke 600 K dalam wadah kaku. Hitung Δ*S*.

**Penyelesaian.** Volume tetap, sehingga hanya suku pertama (6.1) yang bekerja: $\Delta S = \tfrac32R\ln2 = (1{,}5)(8{,}314)(0{,}693) = +8{,}64$ J K⁻¹.

**Memahami hasil.** Bandingkan dengan melipatduakan **volume** helium pada suhu tetap: $R\ln2 = 5{,}76$ J K⁻¹. Melipatduakan suhu berpengaruh 1,5 kali lebih besar, karena $C_{V,\text{m}} = \tfrac32R$. Untuk molekul yang dapat berotasi dan bergetar, $C_{V,\text{m}}$ lebih besar, dan pengaruh suhu pada entropi makin dominan.
:::

::: {.contoh}
**Contoh 6.2 · Dua langkah, satu jawaban**

Satu mol nitrogen ($C_{V,\text{m}} = \tfrac52R$) dibawa dari 300 K dan 10,0 L ke 600 K dan 30,0 L. Hitung Δ*S* (a) dengan (6.1), (b) dengan jalan: pemanasan pada volume tetap sampai 600 K, lalu ekspansi isotermal sampai 30,0 L.

**Penyelesaian.** (a) $\Delta S = \tfrac52R\ln2 + R\ln3 = 14{,}41 + 9{,}13 = 23{,}5$ J K⁻¹.

(b) Langkah pertama: $\tfrac52R\ln(600/300) = 14{,}41$ J K⁻¹. Langkah kedua: $R\ln(30/10) = 9{,}13$ J K⁻¹. Jumlahnya 23,5 J K⁻¹.

**Memahami hasil.** Tentu saja kedua cara sama, karena (6.1) memang diturunkan dari jalan dua langkah seperti ini. Tetapi cara (b) mengajarkan strategi umum yang akan kita pakai berkali-kali: bila perubahan rumit, pecahlah menjadi langkah-langkah reversibel yang masing-masing hanya mengubah satu variabel.
:::

::: {.dalam}
**Lebih dalam: entropi gas nyata.** Penurunan (6.1) memakai $p/T = nR/V$, yang hanya berlaku untuk gas ideal. Untuk zat apa pun, subbab 7.6 akan menunjukkan (dengan hubungan Maxwell) bahwa
$$
dS = \frac{C_V}{T}dT + \left(\frac{\partial p}{\partial T}\right)_V dV .
$$
Untuk gas van der Waals, $p = nRT/(V - nb) - an^2/V^2$, sehingga $(\partial p/\partial T)_V = nR/(V - nb)$. Tetapan *a* tidak muncul sama sekali, dan perubahan entropi isotermalnya
$$
\Delta S = nR\ln\frac{V_2 - nb}{V_1 - nb} .
$$
Hasilnya sama dengan gas ideal, tetapi dengan volume "bebas" $V - nb$ sebagai ganti *V*. Masuk akal: entropi menghitung tempat yang tersedia bagi molekul, dan bagian volume yang ditempati molekul lain tidak tersedia.
:::

::: {.contoh}
**Contoh 6.3 · Entropi ekspansi CO₂ nyata**

Satu mol CO₂ ($b = 0{,}042\,67$ L mol⁻¹) memuai secara isotermal dari 0,500 L ke 1,000 L. Hitung Δ*S* menurut persamaan van der Waals dan bandingkan dengan gas ideal.

**Penyelesaian.** Van der Waals: $\Delta S = R\ln\frac{1{,}000 - 0{,}0427}{0{,}500 - 0{,}0427} = (8{,}314)\ln2{,}093 = 6{,}14$ J K⁻¹. Gas ideal: $R\ln2 = 5{,}76$ J K⁻¹.

**Memahami hasil.** Gas nyata memperoleh entropi 7% lebih banyak, karena pada volume kecil sebagian ruang sudah "dipesan" oleh molekul-molekul lain, sehingga pelipatduaan volume total lebih dari melipatduakan ruang yang benar-benar bebas. Pada volume besar, *b* tidak berarti lagi dan kedua hasil menyatu.
:::

::: {.kuis}
**Kuis cepat 6.1** Gas ideal memuai secara adiabatik ke ruang hampa sampai volumenya dua kali. Apakah Δ*S*-nya nol, seperti ekspansi adiabatik reversibel? Hitung Δ*S*-nya.
:::


## 6.2 Entropi sebagai fungsi T dan P

Di laboratorium, kita lebih sering mengendalikan tekanan daripada volume. Karena itu bentuk yang lebih praktis adalah entropi sebagai fungsi suhu dan tekanan. Kita dapat mengubah (6.1) dengan memakai $V_2/V_1 = (T_2/T_1)(p_1/p_2)$ dari persamaan gas ideal:

$$
\Delta S = nC_{V,\text{m}}\ln\frac{T_2}{T_1} + nR\ln\frac{T_2}{T_1} + nR\ln\frac{p_1}{p_2} .
$$

Dua suku pertama bergabung karena $C_{V,\text{m}} + R = C_{p,\text{m}}$:

::: {.inti}
$$
\Delta S = nC_{p,\text{m}}\ln\frac{T_2}{T_1} - nR\ln\frac{p_2}{p_1} \qquad \text{(6.2)}
$$
**Entropi gas ideal sebagai fungsi suhu dan tekanan.** Entropi bertambah bila suhu naik dan berkurang bila tekanan naik.
:::

Mengapa suku suhu sekarang memakai $C_p$, bukan $C_V$? Karena pemanasan pada tekanan tetap juga memuaikan gas. Kenaikan entropi pada tekanan tetap mencakup dua sumbangan: suhu yang naik dan volume yang bertambah karena pemuaian. Itulah sebabnya $C_p > C_V$ juga muncul di sini.

Suku tekanan mempunyai tanda negatif yang mudah dipahami: memampatkan gas berarti memperkecil volumenya, sehingga molekul mempunyai lebih sedikit tempat. Bentuk khusus yang sangat penting adalah perubahan tekanan pada suhu tetap:

$$
\Delta S = -nR\ln\frac{p_2}{p_1} \qquad (T\ \text{tetap}) . \qquad \text{(6.3)}
$$

Persamaan inilah yang nanti, di Bab 9 dan 12, membuat potensial kimia dan tetapan kesetimbangan bergantung pada tekanan parsial.

Gambar 6.1 membandingkan kedua cara mengubah entropi gas ideal. Pemanasan dari 298 K ke 1000 K menaikkan entropi gas monoatomik 15,1 J K⁻¹ mol⁻¹ pada volume tetap tetapi 25,2 J K⁻¹ mol⁻¹ pada tekanan tetap, karena pada tekanan tetap gas juga memuai. Kenaikan entropi karena pemuaian isotermal hanya bergantung pada perbandingan volume: setiap pelipatduaan menambah $R\ln2 = 5{,}76$ J K⁻¹ mol⁻¹, berapa pun volume awalnya.

![Gambar 6.1 Kiri: kenaikan entropi molar gas ideal yang dipanaskan dari 298 K, pada volume tetap dan pada tekanan tetap. Kanan: perubahan entropi molar pada perubahan volume isotermal (sumbu mendatar logaritmik); pemampatan memberi Δ*S* negatif.](fig/b06-STV.png){width=94%}

Untuk **cairan dan padatan**, volume hampir tidak berubah dengan tekanan maupun suhu, sehingga suku tekanan dapat diabaikan, dan $C_p \approx C_V$. Perubahan entropinya praktis hanya karena suhu: $\Delta S \approx C_p\ln(T_2/T_1)$.

::: {.contoh}
**Contoh 6.4 · Memanaskan dan memampatkan argon**

Satu mol argon dibawa dari 25 °C dan 1,00 bar ke 500 K dan 10,0 bar. Hitung Δ*S*.

**Penyelesaian.** Dari (6.2), dengan $C_{p,\text{m}} = \tfrac52R = 20{,}79$ J K⁻¹ mol⁻¹:
$$
\Delta S = (20{,}79)\ln\frac{500}{298{,}15} - (8{,}314)\ln10 = 10{,}75 - 19{,}14 = -8{,}39\ \text{J K}^{-1} .
$$

**Memahami hasil.** Pemanasan menaikkan entropi, tetapi pemampatan sepuluh kali menurunkannya lebih banyak lagi, sehingga hasil bersihnya negatif. Gas yang lebih panas tetapi jauh lebih rapat ternyata lebih "teratur" daripada gas semula.
:::

::: {.contoh}
**Contoh 6.5 · Mendinginkan sekilo air**

Satu kilogram air didinginkan dari 25 °C ke 0 °C pada tekanan tetap, tanpa membeku. Hitung Δ*S* air.

**Penyelesaian.** Untuk cairan, $\Delta S = C_p\ln(T_2/T_1) = (4184\ \text{J K}^{-1})\ln(273{,}15/298{,}15) = -366$ J K⁻¹.

**Memahami hasil.** Entropi air turun karena kalor dikeluarkan darinya. Ini tidak melanggar hukum kedua: kalor yang dikeluarkan masuk ke lingkungan yang lebih dingin, misalnya kulkas, dan menaikkan entropi lingkungan itu sekurang-kurangnya sebanyak 366 J K⁻¹. Pada kulkas nyata, kerja listriknya juga berakhir sebagai kalor di dapur, menambah entropi lebih banyak lagi.
:::

::: {.contoh}
**Contoh 6.6 · Mengisi tabung selam**

Udara diisikan ke tabung selam sampai 200 bar. Bila pemampatan dari 1 bar dilakukan pada suhu tetap 25 °C, hitung perubahan entropi per mol udara dan kalor minimum yang harus dibuang ke lingkungan.

**Penyelesaian.** Dari (6.3): $\Delta S = -R\ln200 = -44{,}1$ J K⁻¹ mol⁻¹. Pada proses isotermal reversibel, kalor yang dibuang $|q| = T|\Delta S| = (298{,}15)(44{,}1)$ J $= 13{,}1$ kJ per mol.

**Memahami hasil.** Penurunan entropi udara harus diimbangi kenaikan entropi lingkungan, dan itu terjadi lewat kalor yang dibuang. Inilah sebabnya kompresor tabung selam dilengkapi pendingin dan tabung yang baru diisi terasa hangat: bila kalor itu tidak dibuang, suhu udara di dalam tabung naik jauh dan tekanannya turun ketika tabung kemudian mendingin.
:::

::: {.kuis}
**Kuis cepat 6.2** Tekanan satu mol gas ideal diturunkan dari 1 bar ke 0,1 bar pada suhu tetap. Berapa perubahan entropinya, dan mengapa tandanya positif?
:::


## 6.3 Entropi pemuaian dan pencampuran gas ideal

Pada Contoh 5.15 kita melihat bahwa pencampuran dua gas berbeda menaikkan entropi tanpa pertukaran kalor sama sekali. Dengan persamaan (6.3) kita dapat menurunkan rumus umumnya dengan sangat ringkas.

Bayangkan $n_A$ mol gas A dan $n_B$ mol gas B, masing-masing pada tekanan *p* dan suhu *T* yang sama, dipisahkan oleh sekat. Ketika sekat dibuka, kedua gas bercampur. Setelah bercampur, tekanan total tetap *p*, tetapi setiap gas kini hanya mempunyai tekanan parsial $p_J = x_Jp$. Dari sudut pandang setiap gas, pencampuran adalah penurunan tekanan dari *p* ke $x_Jp$ pada suhu tetap. Menurut (6.3):

$$
\Delta S_J = -n_JR\ln\frac{x_Jp}{p} = -n_JR\ln x_J .
$$

Menjumlahkan semua gas dan memakai $n_J = x_Jn$:

::: {.inti}
$$
\Delta_\text{mix}S = -nR\sum_J x_J\ln x_J \qquad \text{(6.4)}
$$
**Entropi pencampuran gas ideal.** Karena $0 < x_J < 1$, setiap $\ln x_J$ negatif, sehingga $\Delta_\text{mix}S$ selalu positif.
:::

Untuk campuran dua komponen, entropi pencampuran per mol campuran paling besar pada $x_A = x_B = \tfrac12$, yaitu $R\ln2 = 5{,}76$ J K⁻¹ mol⁻¹ (Gambar 6.2). Rumus ini sama dengan yang kita peroleh dari hitungan susunan molekul di subbab 5.8.

![Gambar 6.2 Entropi pencampuran gas ideal per mol campuran untuk dua komponen. Kurvanya simetris, paling tinggi di tengah, dan sangat curam di kedua ujung: menambahkan sedikit zat lain ke zat murni selalu menaikkan entropi dengan tajam.](fig/b06-campurS.png){width=62%}

Ada satu kehalusan yang terkenal dengan nama **paradoks Gibbs**. Bila kedua bagian berisi gas yang **sama**, misalnya nitrogen di kedua sisi sekat, membuka sekat tidak mengubah apa pun yang dapat diukur, sehingga Δ*S* harus nol. Tetapi rumus (6.4) seolah-olah memberi nilai positif. Penyelesaiannya: molekul-molekul yang identik tidak dapat dibedakan, sehingga menukar posisi dua molekul nitrogen tidak menghasilkan susunan baru. Rumus (6.4) hanya berlaku untuk gas yang benar-benar berbeda. Perbedaan sekecil apa pun, misalnya ¹⁴N₂ dan ¹⁵N₂, sudah cukup untuk membuat pencampurannya menaikkan entropi sebesar penuh.

::: {.contoh}
**Contoh 6.7 · Entropi pencampuran udara**

Hitung entropi pencampuran per mol udara dari nitrogen, oksigen, dan argon murni ($x$ = 0,7808; 0,2095; 0,0093) pada suhu dan tekanan yang sama.

**Penyelesaian.** Dari (6.4) dengan *n* = 1 mol:
$$
\Delta_\text{mix}S = -R[0{,}7808\ln0{,}7808 + 0{,}2095\ln0{,}2095 + 0{,}0093\ln0{,}0093] = 4{,}69\ \text{J K}^{-1}\text{mol}^{-1} .
$$

**Memahami hasil.** Nilai ini lebih kecil daripada maksimum dua komponen ($R\ln2 = 5{,}76$), karena udara didominasi nitrogen. Sebaliknya, untuk **memisahkan** udara menjadi komponen-komponennya, entropi ini harus "dibayar" dengan kerja paling sedikit $T\Delta_\text{mix}S = (298)(4{,}69) = 1{,}4$ kJ per mol udara. Pabrik pemisahan udara yang memproduksi oksigen untuk rumah sakit dan industri memerlukan kerja jauh di atas batas ini.
:::

::: {.contoh}
**Contoh 6.8 · Pencampuran gas yang volumenya berbeda**

Satu mol He dalam wadah bervolume *V* dan satu mol Ar dalam wadah bervolume 3*V*, keduanya pada suhu yang sama, dihubungkan sehingga bercampur. Hitung Δ*S*.

**Penyelesaian.** Rumus (6.4) tidak dapat dipakai langsung karena tekanan awal kedua gas berbeda. Kembali ke prinsip: setiap gas memuai secara isotermal ke volume total 4*V*, tanpa memengaruhi gas lain. He: $R\ln(4V/V) = 11{,}53$ J K⁻¹. Ar: $R\ln(4V/3V) = 2{,}39$ J K⁻¹. Totalnya 13,92 J K⁻¹.

**Memahami hasil.** Helium, yang mula-mula paling terkurung, memperoleh kenaikan entropi terbesar. Rumus (6.4) hanyalah kasus khusus prinsip ini untuk gas-gas yang mula-mula bertekanan sama. Bila ragu, selalu kembali ke gambaran setiap gas memuai sendiri-sendiri.
:::

::: {.kuis}
**Kuis cepat 6.3** Untuk campuran biner, pada fraksi mol berapa entropi pencampuran per mol paling besar? Berapa nilainya bila $x_A = 0{,}1$?
:::


## 6.4 Entropi perubahan fasa dan aturan Trouton

Di Bab 5 kita menghitung entropi perubahan fasa pada suhu transisi normalnya dengan $\Delta_\text{trs}S = \Delta_\text{trs}H/T_\text{trs}$, dan melihat bahwa entropi penguapan cairan nonpolar hampir selalu sekitar 85 J K⁻¹ mol⁻¹ (aturan Trouton). Rumus itu hanya sah karena pada suhu transisi, kedua fasa setimbang dan perubahan fasa berlangsung reversibel.

Bagaimana dengan perubahan fasa yang terjadi pada suhu lain? Air murni yang sangat bersih dapat didinginkan sampai −10 °C tanpa membeku (air **lewat dingin**), lalu membeku tiba-tiba bila diganggu. Pembekuan itu tidak reversibel: air pada −10 °C dan es pada −10 °C tidak setimbang. Rumus $\Delta H/T$ tidak dapat dipakai langsung, karena kalor yang dilepaskan pembekuan tak reversibel bukan $q_\text{rev}$.

Penyelesaiannya memakai sifat entropi sebagai fungsi keadaan. Kita membangun jalan reversibel khayal yang menghubungkan keadaan awal dan akhir yang sama, melalui suhu transisi normal:

1. Panaskan air lewat dingin secara reversibel dari −10 °C ke 0 °C.
2. Bekukan air secara reversibel pada 0 °C.
3. Dinginkan es secara reversibel dari 0 °C ke −10 °C.

Setiap langkah reversibel dan mudah dihitung, dan jumlahnya adalah Δ*S* proses tak reversibel yang sebenarnya.

::: {.contoh}
**Contoh 6.9 · Pembekuan air lewat dingin**

Satu mol air lewat dingin membeku pada −10 °C dan 1 atm. Hitung $\Delta S_\text{sistem}$, $\Delta S_\text{lingk}$, dan $\Delta S_\text{total}$. Pakai $C_{p,\text{m}}$(cair) = 75,3 J K⁻¹ mol⁻¹, $C_{p,\text{m}}$(es) = 37,7 J K⁻¹ mol⁻¹, dan $\Delta_\text{fus}H = 6{,}01$ kJ mol⁻¹ pada 0 °C.

**Penyelesaian.** Langkah 1: $75{,}3\ln(273{,}15/263{,}15) = +2{,}81$ J K⁻¹. Langkah 2: $-6010/273{,}15 = -22{,}00$ J K⁻¹. Langkah 3: $37{,}7\ln(263{,}15/273{,}15) = -1{,}41$ J K⁻¹. Jumlahnya $\Delta S_\text{sistem} = -20{,}60$ J K⁻¹.

Untuk lingkungan, kita perlu kalor **sebenarnya** yang dilepaskan pada −10 °C. Dengan jalan yang sama untuk entalpi (hukum Kirchhoff): $\Delta H = (75{,}3)(10) - 6010 + (37{,}7)(-10) = -5634$ J. Lingkungan pada 263,15 K menerima 5634 J: $\Delta S_\text{lingk} = +5634/263{,}15 = +21{,}41$ J K⁻¹.

$\Delta S_\text{total} = -20{,}60 + 21{,}41 = +0{,}81$ J K⁻¹ > 0: pembekuan spontan.

**Memahami hasil.** Pada 0 °C, kedua suku tepat sama besar dan berlawanan tanda: itulah syarat kesetimbangan. Di bawah 0 °C, kalor pembekuan diberikan kepada lingkungan yang lebih dingin, sehingga menaikkan entropinya lebih banyak; pembekuan menjadi spontan. Di atas 0 °C, hal sebaliknya terjadi dan es mencair. Titik leleh adalah suhu ketika kedua kecenderungan seimbang.
:::

::: {.contoh}
**Contoh 6.10 · Entropi penguapan air pada 25 °C**

Hitung entropi penguapan air pada 25 °C dengan jalan melalui titik didih normal, memakai $\Delta_\text{vap}H = 40{,}66$ kJ mol⁻¹ pada 100 °C, $C_{p,\text{m}}$(cair) = 75,29 dan $C_{p,\text{m}}$(gas) = 33,58 J K⁻¹ mol⁻¹. Bandingkan dengan selisih entropi molar standar uap air (188,83) dan air cair (69,91 J K⁻¹ mol⁻¹).

**Penyelesaian.** Panaskan cairan 298 → 373 K: $+16{,}89$ J K⁻¹. Uapkan pada 373 K: $+108{,}96$ J K⁻¹. Dinginkan uap 373 → 298 K: $33{,}58\ln(298{,}15/373{,}15) = -7{,}53$ J K⁻¹. Jumlahnya $+118{,}3$ J K⁻¹. Selisih nilai tabel: $188{,}83 - 69{,}91 = 118{,}9$ J K⁻¹.

**Memahami hasil.** Selisih 0,5% berasal dari anggapan kapasitas kalor tetap dan dari perbedaan kecil antara tekanan 1 atm dan 1 bar. Entropi penguapan pada 25 °C lebih besar daripada pada 100 °C, karena air cair yang lebih dingin lebih teratur oleh ikatan hidrogennya, sehingga penguapannya membebaskan lebih banyak keteraturan.
:::

Gambar 6.3 memperlihatkan seberapa baik aturan Trouton bekerja. Untuk cairan yang molekulnya tidak saling terikat secara khusus (CCl₄, benzena, sikloheksana, H₂S), entropi penguapan berkumpul di sekitar 85 J K⁻¹ mol⁻¹. Cairan berikatan hidrogen (NH₃, etanol, air) menyimpang ke atas: molekulnya tersusun lebih teratur di dalam cairan, sehingga keteraturan yang "hilang" saat menguap lebih besar. Metana menyimpang ke bawah karena titik didihnya sangat rendah, sehingga gas yang terbentuk masih relatif rapat dan entropi gasnya lebih kecil.

![Gambar 6.3 Entropi penguapan pada titik didih normal, $\Delta_\text{vap}H/T_\text{b}$, untuk delapan cairan. Cairan tanpa ikatan hidrogen mengikuti aturan Trouton; cairan berikatan hidrogen (jingga) lebih besar.](fig/b06-trouton.png){width=80%}

::: {.kuis}
**Kuis cepat 6.4** Pada 0 °C, mengapa $\Delta S_\text{total}$ untuk pembekuan air sama dengan nol? Apa artinya bagi es dan air pada suhu itu?
:::


## 6.5 Entropi pemanasan

Untuk rentang suhu yang sempit, kita sudah memakai $\Delta S = C_p\ln(T_2/T_1)$ dengan $C_p$ tetap. Tetapi kapasitas kalor berubah dengan suhu, kadang cukup banyak, dan untuk rentang yang lebar perubahan itu harus diperhitungkan. Bentuk umumnya adalah integral

$$
\Delta S = \int_{T_1}^{T_2}\frac{C_p(T)}{T}\,dT . \qquad \text{(6.5)}
$$

Bila $C_{p,\text{m}} = a + bT + c/T^2$, seperti dalam tabel data, integralnya dapat dihitung suku demi suku:

$$
\Delta S_\text{m} = a\ln\frac{T_2}{T_1} + b(T_2 - T_1) - \frac c2\left(\frac{1}{T_2^2} - \frac{1}{T_1^2}\right) . \qquad \text{(6.6)}
$$

Persamaan (6.5) juga mempunyai tafsiran grafis yang sangat berguna: Δ*S* sama dengan **luas di bawah kurva $C_p/T$ terhadap *T***. Bila kapasitas kalor hanya diketahui sebagai data terukur pada sejumlah suhu, luas itu dapat dihitung secara numerik. Cara inilah yang dipakai untuk menentukan entropi mutlak di subbab berikutnya.

::: {.contoh}
**Contoh 6.11 · Memanaskan CO₂ sampai suhu tungku**

Untuk CO₂(g), $C_{p,\text{m}} = 44{,}22 + 8{,}79 \times 10^{-3}T - 8{,}62 \times 10^5/T^2$ J K⁻¹ mol⁻¹. Hitung Δ*S* untuk pemanasan 1 mol CO₂ dari 298 K ke 1000 K pada tekanan tetap, dan bandingkan dengan hasil yang memakai $C_{p,\text{m}}$ tetap 37,11 J K⁻¹ mol⁻¹.

**Penyelesaian.** Dari (6.6):
$$
\Delta S_\text{m} = 44{,}22\ln\frac{1000}{298{,}15} + (8{,}79 \times 10^{-3})(701{,}85) + \frac{8{,}62 \times 10^5}{2}\left(\frac{1}{1000^2} - \frac{1}{298{,}15^2}\right) = 53{,}53 + 6{,}17 - 4{,}42 = 55{,}3\ \text{J K}^{-1} .
$$
Dengan $C_p$ tetap: $37{,}11\ln(1000/298{,}15) = 44{,}9$ J K⁻¹.

**Memahami hasil.** Anggapan kapasitas kalor tetap meremehkan Δ*S* sekitar 19%. Pada suhu tinggi, mode-mode getaran CO₂ yang "tidur" pada suhu kamar (subbab 3.9) mulai "bangun", menaikkan kapasitas kalornya dari 37 ke sekitar 52 J K⁻¹ mol⁻¹ pada 1000 K. Untuk perhitungan tungku dan mesin, ketergantungan ini tidak boleh diabaikan.
:::

::: {.contoh}
**Contoh 6.12 · Dari es ke uap**

Hitung perubahan entropi satu mol H₂O dari es pada −20 °C sampai uap pada 120 °C, pada tekanan 1 atm. Pakai $C_{p,\text{m}}$ es 37,7, air 75,3, uap 33,6 J K⁻¹ mol⁻¹; $\Delta_\text{fus}H = 6{,}01$ kJ mol⁻¹ (0 °C); $\Delta_\text{vap}H = 40{,}66$ kJ mol⁻¹ (100 °C).

**Penyelesaian.**

| Langkah | J K⁻¹ |
|---|---|
| Es 253 → 273 K: $37{,}7\ln(273{,}15/253{,}15)$ | 2,87 |
| Peleburan: 6010/273,15 | 22,00 |
| Air 273 → 373 K: $75{,}3\ln(373{,}15/273{,}15)$ | 23,49 |
| Penguapan: 40 660/373,15 | 108,96 |
| Uap 373 → 393 K: $33{,}6\ln(393{,}15/373{,}15)$ | 1,75 |
| **Jumlah** | **159,1** |

**Memahami hasil.** Dua pertiga kenaikan entropi berasal dari penguapan saja. Pemanasan air cair sejauh 100 K menyumbang sama besar dengan peleburan, karena kapasitas kalor air cair yang besar. Pola yang sama akan kita lihat lagi pada argon di subbab 6.6 (Contoh 6.13): perubahan fasa, terutama penguapan, mendominasi entropi.
:::

Menggabungkan pemanasan dan perubahan fasa memberi kurva entropi zat terhadap suhu (Gambar 6.4). Dalam setiap fasa, entropi naik perlahan, sebanding dengan $C_p\ln T$; pada setiap perubahan fasa ia melompat sebesar $\Delta_\text{trs}H/T_\text{trs}$. Lompatan penguapan air lima kali lebih besar daripada lompatan pelelehannya, karena perbedaan keteraturan antara cair dan gas jauh lebih besar daripada antara padat dan cair.

![Gambar 6.4 Entropi molar air dari es pada 230 K sampai uap pada 420 K, pada 1 bar, dihitung dari $S_\text{m}^\circ$(l, 298 K) = 69,91 J K⁻¹ mol⁻¹, kapasitas kalor setiap fasa, dan entalpi perubahan fasa. Lompatan pada titik leleh dan titik didih adalah $\Delta_\text{trs}H/T_\text{trs}$.](fig/b06-pemanasan.png){width=78%}

::: {.kuis}
**Kuis cepat 6.5** Mengapa Δ*S* pemanasan dari 10 K ke 20 K dapat sebanding dengan Δ*S* pemanasan dari 100 K ke 200 K, walaupun selisih suhunya jauh lebih kecil?
:::


## 6.6 Hukum ketiga dan entropi mutlak

Kini kita siap menjawab pertanyaan pembuka: mengapa entropi mempunyai nilai mutlak? Persamaan (6.5) memberi perubahan entropi dari suhu $T_1$ ke $T_2$. Bila kita tahu entropi pada suatu suhu acuan, kita dapat menghitung entropi pada suhu mana pun. Suhu acuan yang alami adalah nol mutlak.

Rumus Boltzmann memberi petunjuk tentang entropi pada nol mutlak. Pada 0 K, setiap sistem berada dalam keadaan energi terendahnya. Bila zat itu kristal sempurna, setiap atom berada di tempatnya yang pasti, hanya ada satu cara menyusunnya, $W = 1$, dan $S = k\ln1 = 0$. Pengamatan ini, yang mula-mula diajukan Walther Nernst dari percobaan dan dirumuskan Max Planck dalam bentuk ini, disebut hukum ketiga:

::: {.inti}
**Hukum ketiga termodinamika.** Entropi kristal sempurna setiap unsur dan senyawa adalah nol pada nol mutlak.
:::

Dengan titik nol ini, entropi mutlak zat pada suhu *T* dihitung dengan menjumlahkan semua sumbangan dari 0 K sampai *T*: pemanasan padatan, peleburan, pemanasan cairan, penguapan, dan pemanasan gas:

$$
S_\text{m}(T) = \int_0^{T_\text{f}}\frac{C_p(\text{s})}{T}dT + \frac{\Delta_\text{fus}H}{T_\text{f}} + \int_{T_\text{f}}^{T_\text{b}}\frac{C_p(\text{l})}{T}dT + \frac{\Delta_\text{vap}H}{T_\text{b}} + \int_{T_\text{b}}^{T}\frac{C_p(\text{g})}{T}dT . \qquad \text{(6.7)}
$$

Entropi yang dihitung dengan cara ini disebut **entropi ketiga hukum** atau entropi kalorimetri. Gambar 6.5 memperlihatkan bentuknya untuk argon: naik perlahan selama pemanasan, dan melompat pada setiap perubahan fasa, terutama pada penguapan.

Ada satu kesulitan praktis: kapasitas kalor tidak dapat diukur sampai tepat 0 K. Untungnya, pada suhu sangat rendah, kapasitas kalor padatan nonlogam mengikuti **hukum *T*³ Debye**:

$$
C_p \approx aT^3 \qquad (T\ \text{sangat rendah}) . \qquad \text{(6.8)}
$$

Memasukkannya ke (6.5) dengan batas bawah 0 memberi hasil yang sangat praktis: $S(T) = \int_0^T aT^2\,dT = aT^3/3 = C_p(T)/3$. Jadi entropi pada suhu terendah yang diukur cukup ditaksir sebagai sepertiga kapasitas kalor pada suhu itu.

![Gambar 6.5 Entropi molar argon dari 0 K sampai 300 K, dihitung dari model Debye untuk padatan dan data peleburan, cairan, penguapan, serta gas. Lompatan terbesar terjadi pada penguapan (87,3 K).](fig/b06-entropiT.png){width=72%}

::: {.contoh}
**Contoh 6.13 · Entropi mutlak argon dari kalorimetri**

Hitung entropi molar argon gas pada 298 K dari data berikut: sumbangan padatan dari 0 K sampai titik leleh (83,8 K) menurut model Debye 31,7 J K⁻¹ mol⁻¹; $\Delta_\text{fus}H = 1188$ J mol⁻¹; $C_{p,\text{m}}$(cair) ≈ 42 J K⁻¹ mol⁻¹; titik didih 87,3 K; $\Delta_\text{vap}H = 6430$ J mol⁻¹; $C_{p,\text{m}}$(gas) = 20,79 J K⁻¹ mol⁻¹. Bandingkan dengan nilai tabel, 154,8 J K⁻¹ mol⁻¹.

**Penyelesaian.**

| Sumbangan | Perhitungan | J K⁻¹ mol⁻¹ |
|---|---|---|
| Padatan 0 → 83,8 K | model Debye | 31,7 |
| Peleburan | 1188/83,8 | 14,2 |
| Cairan 83,8 → 87,3 K | 42 ln(87,3/83,8) | 1,7 |
| Penguapan | 6430/87,3 | 73,7 |
| Gas 87,3 → 298 K | 20,79 ln(298,15/87,3) | 25,5 |
| **Jumlah** | | **146,7** |

**Memahami hasil.** Hasilnya 5% di bawah nilai tabel. Hampir seluruh selisih berasal dari padatan: model Debye mengandaikan getaran kisi yang harmonis sempurna, padahal argon padat dekat titik lelehnya bergetar sangat tidak harmonis, sehingga kapasitas kalor terukurnya lebih besar daripada ramalan model. Data kapasitas kalor terukur memberi sumbangan padatan sekitar 40 J K⁻¹ mol⁻¹ dan total 154,8. Perhatikan pula bahwa hampir separuh entropi argon pada suhu kamar berasal dari satu langkah: penguapan.
:::

::: {.contoh}
**Contoh 6.14 · Hukum T³ Debye**

Kapasitas kalor suatu padatan pada 10 K terukur 0,43 J K⁻¹ mol⁻¹. Taksir entropi molarnya pada 10 K.

**Penyelesaian.** Dengan hukum *T*³: $S(10\ \text{K}) = C_p(10\ \text{K})/3 = 0{,}14$ J K⁻¹ mol⁻¹.

**Memahami hasil.** Sumbangan di bawah 10 K biasanya sangat kecil dibanding total entropi pada suhu kamar, sehingga kesalahan kecil dalam taksiran ini hampir tidak berpengaruh. Hukum *T*³ juga menunjukkan bahwa kapasitas kalor menuju nol pada 0 K. Ini memang harus terjadi agar entropi mutlak bermakna. Bila $C_p$ tetap bernilai berhingga sampai 0 K, integral $\int C_p\,dT/T$ akan menjadi tak hingga di batas bawah, dan entropi pada suhu kamar tidak akan mempunyai nilai tertentu.
:::

::: {.dalam}
**Lebih dalam: nol mutlak tidak dapat dicapai.** Hukum ketiga mempunyai pernyataan lain yang setara: tidak ada proses dengan jumlah langkah terhingga yang dapat mendinginkan sistem sampai 0 K. Gagasannya: setiap metode pendinginan memanfaatkan perbedaan entropi antara dua keadaan sistem (misalnya gas yang dimampatkan dan yang memuai, atau zat paramagnetik di dalam dan di luar medan magnet). Karena semua kurva entropi menyatu di *S* = 0 pada 0 K, perbedaan itu makin kecil ketika suhu makin rendah, dan setiap langkah pendinginan memperoleh penurunan suhu yang makin kecil pula. Fisikawan telah mencapai suhu di bawah satu nanokelvin, tetapi tidak pernah tepat nol.
:::

Ada pengecualian penting yang sudah kita temui di subbab 5.8: zat yang ketidakteraturannya "membeku" ketika didinginkan, seperti CO dan es, tidak mencapai kristal sempurna, sehingga entropinya pada 0 K tidak nol. Entropi kalorimetri zat-zat seperti ini lebih kecil daripada entropi sebenarnya, dan selisihnya adalah entropi residu.

::: {.terapan}
**Kaca dan entropi yang membeku.** Kaca jendela, plastik, dan permen keras adalah padatan **amorf**: molekul-molekulnya tersusun acak seperti cairan, tetapi tidak dapat bergerak. Ketika cairan pembentuk kaca didinginkan cukup cepat, molekul-molekulnya kehilangan kemampuan menata diri sebelum sempat membentuk kristal, dan ketidakteraturan cairan "membeku" di tempat. Akibatnya kaca mempunyai entropi residu pada 0 K, seperti CO dan es, tetapi jauh lebih besar. Kaca tidak berada dalam kesetimbangan: secara termodinamika ia "ingin" mengkristal, tetapi lajunya pada suhu kamar dapat lebih lambat daripada umur semesta. Hukum ketiga hanya berlaku untuk kristal **sempurna** dalam kesetimbangan.
:::

::: {.kuis}
**Kuis cepat 6.6** Mengapa entropi molar standar intan (2,4 J K⁻¹ mol⁻¹) jauh lebih kecil daripada grafit (5,7 J K⁻¹ mol⁻¹)?
:::


## 6.7 Entropi reaksi standar

Hukum ketiga memberi kita **entropi molar standar** $S_\text{m}^\circ$ setiap zat: entropi mutlak satu mol zat dalam keadaan standarnya (1 bar), biasanya pada 298,15 K. Berbeda dari entalpi pembentukan, entropi standar unsur **tidak** nol: grafit, oksigen, dan hidrogen semuanya mempunyai entropi positif pada suhu kamar, karena atom-atomnya bergetar, berotasi, atau bergerak bebas.

| Zat | $S_\text{m}^\circ$ (J K⁻¹ mol⁻¹) | Zat | $S_\text{m}^\circ$ (J K⁻¹ mol⁻¹) |
|---|---|---|---|
| C(intan) | 2,38 | H₂(g) | 130,68 |
| C(grafit) | 5,74 | He(g) | 126,15 |
| Fe(s) | 27,28 | Ar(g) | 154,84 |
| CaO(s) | 39,75 | N₂(g) | 191,61 |
| NaCl(s) | 72,13 | NH₃(g) | 192,45 |
| H₂O(l) | 69,91 | O₂(g) | 205,14 |
| Hg(l) | 76,02 | H₂O(g) | 188,83 |
| CaCO₃(s) | 92,9 | CO₂(g) | 213,74 |
| I₂(s) | 116,14 | I₂(g) | 260,69 |

Tabel 6.1 Entropi molar standar pada 298,15 K.

![Gambar 6.6 Entropi molar standar zat dalam Tabel 6.1, dikelompokkan menurut wujud. Gas jauh di atas cairan dan padatan; di dalam setiap kelompok, atom yang lebih berat dan molekul yang lebih rumit mempunyai entropi lebih besar.](fig/b06-Spola.png){width=86%}

Tabel ini menyimpan banyak kimia, dan polanya dapat dipahami dari gambaran "banyaknya cara" Boltzmann:

* **Gas jauh lebih besar daripada cairan, cairan lebih besar daripada padatan.** Bandingkan H₂O cair dan gas, atau I₂ padat dan gas. Molekul gas mempunyai ruang ribuan kali lebih luas.
* **Padatan keras dan ringan kecil.** Intan, dengan ikatan kovalen yang sangat kaku, hampir tidak bergetar pada suhu kamar. Grafit lebih besar karena lapisan-lapisannya dapat bergeser dan bergetar lebih bebas.
* **Atom lebih berat, entropi lebih besar.** Ar lebih besar daripada He, walaupun keduanya gas monoatomik. Partikel yang lebih berat mempunyai tingkat energi translasi yang lebih rapat (mekanika kuantum partikel dalam kotak, *Kimia Kuantum* Bab 3), sehingga lebih banyak tingkat yang dapat ditempati.
* **Molekul lebih kompleks, entropi lebih besar.** N₂ dan O₂ lebih besar daripada He dan Ar karena dapat berotasi; CO₂ lebih besar lagi karena juga mempunyai getaran berfrekuensi rendah.

Dengan tabel ini, entropi reaksi dihitung persis seperti entalpi reaksi:

::: {.inti}
$$
\Delta_\text{r}S^\circ = \sum_\text{hasil}\nu\,S_\text{m}^\circ - \sum_\text{pereaksi}\nu\,S_\text{m}^\circ \qquad \text{(6.9)}
$$
:::

Aturan praktis untuk menebak tandanya: bila reaksi menghasilkan lebih banyak mol gas daripada yang dikonsumsinya, $\Delta_\text{r}S^\circ$ hampir pasti positif; bila mengonsumsi gas, negatif. Perubahan jumlah gas biasanya jauh lebih menentukan daripada apa pun yang lain.

::: {.contoh}
**Contoh 6.15 · Tiga entropi reaksi**

Hitung $\Delta_\text{r}S^\circ$ pada 298 K untuk (a) $\text{N}_2(g) + 3\text{H}_2(g) \to 2\text{NH}_3(g)$; (b) $\text{CaCO}_3(s) \to \text{CaO}(s) + \text{CO}_2(g)$; (c) $\text{H}_2(g) + \tfrac12\text{O}_2(g) \to \text{H}_2\text{O}(l)$.

**Penyelesaian.** (a) $2(192{,}45) - 191{,}61 - 3(130{,}68) = -198{,}8$ J K⁻¹ mol⁻¹.

(b) $39{,}75 + 213{,}74 - 92{,}9 = +160{,}6$ J K⁻¹ mol⁻¹.

(c) $69{,}91 - 130{,}68 - \tfrac12(205{,}14) = -163{,}3$ J K⁻¹ mol⁻¹.

**Memahami hasil.** Tanda ketiganya sesuai dengan aturan praktis: (a) empat mol gas menjadi dua, (b) padatan menghasilkan gas, (c) satu setengah mol gas menjadi cairan. Besarnya juga dapat ditaksir kasar: setiap mol gas yang hilang atau muncul membawa sekitar 100–200 J K⁻¹ mol⁻¹.
:::

::: {.contoh}
**Contoh 6.16 · Ion yang menata air**

Entropi molar standar ion dalam larutan (J K⁻¹ mol⁻¹): Na⁺(aq) 59,0; Mg²⁺(aq) −138,1; Cl⁻(aq) 56,5. Entropi padatan: NaCl 72,13; MgCl₂ 89,62. Hitung entropi pelarutan standar NaCl dan MgCl₂.

**Penyelesaian.** NaCl: $59{,}0 + 56{,}5 - 72{,}13 = +43{,}4$ J K⁻¹ mol⁻¹. MgCl₂: $-138{,}1 + 2(56{,}5) - 89{,}62 = -114{,}7$ J K⁻¹ mol⁻¹.

**Memahami hasil.** Mengejutkan: pelarutan MgCl₂ **menurunkan** entropi, padahal ion-ion yang semula terkunci dalam kristal menjadi bebas bergerak. Penyebabnya adalah air. Ion Mg²⁺ kecil dan bermuatan dua, sehingga medan listriknya sangat kuat dan menata molekul-molekul air di sekitarnya menjadi selubung hidrasi yang sangat teratur. Keteraturan air itu lebih besar daripada kebebasan yang diperoleh ion. Entropi ion dalam larutan diukur relatif terhadap H⁺(aq), yang ditetapkan nol; karena itu nilai negatif seperti Mg²⁺ dimungkinkan.
:::

::: {.kuis}
**Kuis cepat 6.7** Tanpa menghitung, tebak tanda $\Delta_\text{r}S^\circ$ untuk (a) $2\text{H}_2\text{O}_2(l) \to 2\text{H}_2\text{O}(l) + \text{O}_2(g)$; (b) $\text{H}_2(g) + \text{Cl}_2(g) \to 2\text{HCl}(g)$.
:::


## 6.8 Entropi lingkungan dan entropi total

Kini kita mempunyai semua bahan untuk meramalkan arah reaksi kimia dari tabel. Kriteria hukum kedua adalah $\Delta S_\text{total} > 0$. Entropi sistem diperoleh dari (6.9). Entropi lingkungan, untuk reaksi pada tekanan tetap dan suhu *T*, diperoleh dari kalor yang dilepaskan reaksi ke lingkungan, yaitu $-\Delta_\text{r}H$ (subbab 5.7):

$$
\Delta S_\text{total} = \Delta_\text{r}S - \frac{\Delta_\text{r}H}{T} . \qquad \text{(6.10)}
$$

Persamaan ini menunjukkan persaingan antara dua kecenderungan. Reaksi eksoterm ($\Delta_\text{r}H < 0$) menaikkan entropi lingkungan; reaksi yang menghasilkan gas ($\Delta_\text{r}S > 0$) menaikkan entropi sistem. Suhu menentukan mana yang lebih berpengaruh: pada suhu rendah, suku $\Delta_\text{r}H/T$ besar, sehingga entalpi menang; pada suhu tinggi, suku itu mengecil, dan entropi sistem menang.

Ada empat kemungkinan:

| $\Delta_\text{r}H$ | $\Delta_\text{r}S$ | Spontan? |
|---|---|---|
| − | + | spontan pada semua suhu |
| + | − | tidak spontan pada suhu mana pun |
| − | − | spontan pada suhu rendah |
| + | + | spontan pada suhu tinggi |

::: {.contoh}
**Contoh 6.17 · Sintesis amonia pada suhu kamar**

Dengan $\Delta_\text{r}H^\circ = -92{,}22$ kJ mol⁻¹ (Bab 4) dan $\Delta_\text{r}S^\circ = -198{,}8$ J K⁻¹ mol⁻¹ (Contoh 6.15), apakah sintesis amonia dalam keadaan standar spontan pada 298 K?

**Penyelesaian.** $\Delta S_\text{lingk} = +92\,220/298{,}15 = +309{,}3$ J K⁻¹ mol⁻¹. $\Delta S_\text{total} = -198{,}8 + 309{,}3 = +110{,}6$ J K⁻¹ mol⁻¹ > 0: spontan.

**Memahami hasil.** Reaksi ini mengurangi jumlah molekul gas, sehingga entropi sistem turun banyak. Tetapi kalor yang dilepaskannya menaikkan entropi lingkungan lebih banyak lagi. Mengapa pabrik amonia tetap memerlukan suhu tinggi dan katalis, padahal reaksinya spontan pada suhu kamar? Karena "spontan" bukan berarti "cepat": tanpa katalis, nitrogen dan hidrogen dapat bercampur bertahun-tahun tanpa bereaksi. Kenaikan suhu dipakai untuk mempercepat reaksi, walaupun, seperti akan kita lihat di Bab 12, suhu tinggi justru mengurangi hasil kesetimbangannya.
:::

::: {.contoh}
**Contoh 6.18 · Pada suhu berapa batu kapur terurai?**

Untuk $\text{CaCO}_3(s) \to \text{CaO}(s) + \text{CO}_2(g)$, $\Delta_\text{r}H^\circ = +178{,}3$ kJ mol⁻¹ dan $\Delta_\text{r}S^\circ = +160{,}6$ J K⁻¹ mol⁻¹. (a) Apakah reaksi ini spontan pada 298 K? (b) Di atas suhu berapa reaksi ini menjadi spontan dalam keadaan standar, bila Δ*H* dan Δ*S* dianggap tidak bergantung pada suhu?

**Penyelesaian.** (a) $\Delta S_\text{total} = 160{,}6 - 178\,300/298{,}15 = 160{,}6 - 598{,}0 = -437{,}4$ J K⁻¹ mol⁻¹: tidak spontan.

(b) Peralihan terjadi ketika $\Delta S_\text{total} = 0$, yaitu $T = \Delta_\text{r}H^\circ/\Delta_\text{r}S^\circ = 178\,300/160{,}6 = 1110$ K, sekitar 840 °C.

**Memahami hasil.** Di atas sekitar 840 °C, kenaikan entropi karena terbentuknya gas CO₂ mengalahkan penurunan entropi lingkungan yang memberikan kalor. Tanur kapur industri memang dioperasikan sekitar 900 °C. Selisih kecil dengan taksiran kita berasal dari anggapan bahwa Δ*H* dan Δ*S* tetap; dengan koreksi Kirchhoff (subbab 4.9 dan 6.5), suhu peralihan pada tekanan CO₂ 1 bar sekitar 900 °C.
:::

::: {.contoh}
**Contoh 6.19 · Es di hari yang hangat**

Hitung $\Delta S_\text{total}$ untuk pencairan 1 mol es pada 10 °C, dengan menganggap $\Delta_\text{fus}H = 6{,}01$ kJ mol⁻¹ dan $\Delta_\text{fus}S = 22{,}0$ J K⁻¹ mol⁻¹ tidak berubah antara 0 °C dan 10 °C.

**Penyelesaian.** $\Delta S_\text{lingk} = -6010/283{,}15 = -21{,}2$ J K⁻¹ mol⁻¹. $\Delta S_\text{total} = 22{,}0 - 21{,}2 = +0{,}8$ J K⁻¹ mol⁻¹: es mencair.

**Memahami hasil.** Bandingkan dengan Contoh 6.9: pembekuan pada −10 °C dan pencairan pada +10 °C sama-sama menghasilkan $\Delta S_\text{total}$ sekitar +0,8 J K⁻¹ mol⁻¹. Kedua proses adalah bayangan cermin satu sama lain terhadap titik leleh. Inilah jawaban lengkap teka-teki es batu di Bab 5: di atas 0 °C, hanya pencairan yang menaikkan entropi semesta.
:::

::: {.awas}
**Jangan lupa satuan.** Δ*H* biasanya ditabelkan dalam kJ mol⁻¹, sedangkan Δ*S* dalam J K⁻¹ mol⁻¹. Kesalahan paling sering dalam memakai (6.10) adalah lupa mengalikan Δ*H* dengan 1000, sehingga suku entalpi menjadi seribu kali terlalu kecil dan semua reaksi tampak "dikendalikan entropi".
:::

::: {.contoh}
**Contoh 6.20 · Mengapa air tidak mendidih pada 25 °C**

Untuk $\text{H}_2\text{O}(l) \to \text{H}_2\text{O}(g)$ pada 298 K, $\Delta_\text{vap}H^\circ = 44{,}01$ kJ mol⁻¹ dan $\Delta_\text{vap}S^\circ = 118{,}9$ J K⁻¹ mol⁻¹. (a) Hitung $\Delta S_\text{total}$ untuk penguapan menjadi uap bertekanan 1 bar. (b) Taksir titik didih normal air.

**Penyelesaian.** (a) $\Delta S_\text{total} = 118{,}9 - 44\,010/298{,}15 = -28{,}7$ J K⁻¹ mol⁻¹ < 0: tidak spontan. (b) $T = 44\,010/118{,}9 = 370$ K, sekitar 97 °C.

**Memahami hasil.** Pada 25 °C, air tidak dapat menguap menjadi uap **bertekanan 1 bar**. Tetapi air tetap menguap dari gelas yang terbuka, karena uap di udara bertekanan parsial jauh lebih kecil daripada 1 bar, dan entropi uap bertambah ketika tekanannya lebih rendah (persamaan 6.3). Penguapan berhenti ketika tekanan uap air di atas cairan mencapai tekanan uap jenuhnya, sekitar 0,032 bar pada 25 °C. Hubungan antara tekanan uap dan suhu akan kita turunkan di Bab 8. Taksiran titik didih meleset 3 K karena Δ*H* dan Δ*S* dianggap tetap dari 25 °C sampai 100 °C.
:::

Gambar 6.7 memperlihatkan perhitungan ini untuk pembekuan air pada berbagai suhu, dengan anggapan Δ$_\text{fus}$*H* dan Δ$_\text{fus}$*S* tidak berubah. Entropi sistem selalu turun sekitar 22 J K⁻¹ mol⁻¹ saat air membeku. Entropi lingkungan naik sebesar $\Delta_\text{fus}H/T$, lebih banyak bila lingkungan dingin. Kedua garis berpotongan tepat di 273 K. Di bawahnya, kenaikan entropi lingkungan menang dan air membeku spontan; di atasnya, es mencair. Titik leleh adalah suhu tempat kedua sumbangan seimbang, suatu gagasan yang di Bab 7 akan diringkas menjadi Δ*G* = 0.

![Gambar 6.7 Pembekuan air pada 1 bar. Kiri: perubahan entropi sistem dan lingkungan. Kanan: jumlahnya, yaitu entropi total, positif di bawah 273 K (pembekuan spontan) dan negatif di atasnya.](fig/b06-beku.png){width=86%}

::: {.kuis}
**Kuis cepat 6.8** Suatu reaksi eksoterm mengurangi jumlah mol gas. Apakah ia lebih mungkin spontan pada suhu rendah atau tinggi?
:::

### Menuju bab berikutnya

Persamaan (6.10) adalah resep lengkap untuk meramalkan arah reaksi, tetapi ia memaksa kita selalu menghitung dua hal, sistem dan lingkungan. Kimiawan ingin satu besaran yang **hanya** bergantung pada sistem, namun tetap memberi tahu arah proses. Mengalikan (6.10) dengan −*T* menghasilkan $\Delta_\text{r}H - T\Delta_\text{r}S$, kombinasi yang akan menjadi tokoh utama sisa buku ini: **energi bebas Gibbs**. Bab 7 memperkenalkannya bersama saudaranya, energi bebas Helmholtz, dan jaringan hubungan matematika di antara semua fungsi keadaan.

