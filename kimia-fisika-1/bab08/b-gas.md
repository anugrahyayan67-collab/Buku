## 8.2 Gas ideal dalam dua pilihan variabel

Pada pemuaian tadi suhu akhirnya kebetulan sama dengan suhu awal. Dalam banyak percobaan, suhu dan volume berubah bersama. Gas dalam silinder mesin dimampatkan sambil memanas, dan gas dari tabung memuai sambil mendingin. Kita memerlukan rumus yang menampung kedua perubahan itu sekaligus.

Lintasan reversibel memberi jalannya. Pada langkah kecil yang reversibel, hukum pertama menyatakan $dq_\text{rev} = dU + p\,dV$, karena gas mengeluarkan energi sebesar $p\,dV$ ketika mendorong piston. Energi dalam gas ideal berubah sebesar $nC_{V,\text{m}}\,dT$. Sekarang bagi semuanya dengan suhu dan ganti $p/T$ dengan $nR/V$.

$$
dS = nC_{V,\text{m}}\frac{dT}{T} + nR\frac{dV}{V} .
$$

Perhatikan apa yang terjadi berkat pembagian dengan suhu itu. Sebelum dibagi, suku $p\,dV$ masih memuat suhu dan volume sekaligus, sehingga nilainya bergantung pada urutan perubahan. Sesudah dibagi, setiap suku hanya memuat satu variabel. Masing-masing dapat dijumlahkan sendiri dari awal sampai akhir, dan urutannya tidak lagi berpengaruh. Bila $C_{V,\text{m}}$ dianggap tetap, kita memperoleh

::: {.inti}
$$
\Delta S = nC_{V,\text{m}}\ln\frac{T_2}{T_1} + nR\ln\frac{V_2}{V_1} \qquad \text{(8.2)}
$$
**Entropi gas ideal menurut suhu dan volume.** Suku pertama berasal dari energi yang terbagi di antara molekul dengan lebih banyak cara. Suku kedua berasal dari ruang yang lebih luas.
:::

Kedua keadaan yang dibandingkan harus setimbang, tetapi proses di antaranya boleh apa saja. Untuk argon dalam labu, $T_2 = T_1$ sehingga suku pertama hilang dan persamaan (8.2) kembali ke hasil Contoh 8.1. Untuk proses adiabatik reversibel, entropi harus tetap. Syarat itu menghasilkan $\ln(T_2/T_1) = -(R/C_{V,\text{m}})\ln(V_2/V_1)$. Karena $R/C_{V,\text{m}} = \gamma - 1$, kita menemukan kembali $TV^{\gamma-1}$ yang tetap. Pada pemuaian adiabatik, entropi yang diperoleh karena ruang bertambah tepat sebesar entropi yang hilang karena suhu turun.

::: {.contoh}
**Contoh 8.4 · Kalornya berbeda, entropinya sama**

Satu mol nitrogen dibawa dari 300 K dan 10,0 L ke 600 K dan 30,0 L. Kelompok pertama memanaskan gas dahulu pada volume tetap, lalu memuaikannya pada 600 K. Kelompok kedua memuaikan gas dahulu pada 300 K, lalu memanaskannya. Semua langkah reversibel dan $C_{V,\text{m}} = \tfrac52R$. Bandingkan kalor total dan perubahan entropi kedua kelompok.

**Perkiraan.** Kelompok pertama memuaikan gas ketika sudah panas. Tekanannya lebih tinggi, kerjanya lebih besar, dan kalor yang diperlukan juga lebih banyak. Entropinya harus sama karena kedua ujungnya sama.

**Penyelesaian.** Pemanasan pada volume tetap memerlukan $\tfrac52R(300\ \text{K}) = 6\,236$ J, berapa pun volumenya. Pemuaian isotermal tiga kali lipat memerlukan $RT\ln 3$.

| Langkah | Kelompok 1 | *q* (J) | Δ*S* (J K⁻¹) | Kelompok 2 | *q* (J) | Δ*S* (J K⁻¹) |
|---|---|---:|---:|---|---:|---:|
| 1 | panaskan, 10 L | 6 236 | 14,41 | muaikan, 300 K | 2 740 | 9,13 |
| 2 | muaikan, 600 K | 5 480 | 9,13 | panaskan, 30 L | 6 236 | 14,41 |
| Jumlah | | **11 716** | **23,54** | | **8 976** | **23,54** |

**Memahami hasil.** Kalor kedua kelompok berselisih 2 740 J, sedangkan entropinya persis sama. Kalor pemuaian pada 600 K dua kali kalor pemuaian pada 300 K, tetapi pembaginya juga dua kali lebih besar. Pada Gambar 8.2, luas di bawah setiap lintasan adalah kalornya. Kedua lintasan berangkat dari titik yang sama dan tiba di titik yang sama walaupun luas di bawahnya berbeda.
:::

![Gambar 8.2 Kedua urutan pada Contoh 8.4, digambar dengan suhu terhadap entropi. Garis mendatar adalah pemuaian isotermal, kurva naik adalah pemanasan pada volume tetap. Luas di bawah lintasan menyatakan kalor reversibel dalam joule.](fig/dua-urutan.png){width=98%}

### Ketika yang diatur adalah tekanan

Di meja laboratorium kita lebih sering membaca manometer daripada volume. Persamaan gas ideal memberi $V_2/V_1 = (T_2/T_1)(p_1/p_2)$. Masukkan ke (8.2), lalu gabungkan kedua suku yang memuat suhu. Karena $C_{V,\text{m}} + R = C_{p,\text{m}}$,

::: {.inti}
$$
\Delta S = nC_{p,\text{m}}\ln\frac{T_2}{T_1} - nR\ln\frac{p_2}{p_1} \qquad \text{(8.3)}
$$
**Entropi gas ideal menurut suhu dan tekanan.** Tanda minus menyatakan bahwa gas yang lebih termampatkan mempunyai entropi lebih kecil pada suhu yang sama.
:::

Mengapa suku suhunya sekarang memakai $C_p$? Bayangkan gas dipanaskan di bawah piston berbeban tetap. Suhunya naik dan volumenya ikut bertambah. Dalam persamaan (8.2) kedua akibat itu ditulis terpisah. Dalam persamaan (8.3) keduanya sudah menyatu di dalam $C_p$, karena yang ditulis di suku kedua hanya perubahan tekanan. Pemanasan gas monoatomik dari 298 ke 1 000 K menaikkan entropi 15,1 J K⁻¹ mol⁻¹ bila volumenya dikunci dan 25,2 J K⁻¹ mol⁻¹ bila tekanannya dijaga (Gambar 8.3). Selisihnya, 10,1 J K⁻¹ mol⁻¹, berasal dari pemuaian yang menyertai pemanasan pada tekanan tetap.

![Gambar 8.3 Hitungan untuk satu mol gas ideal. Di kiri, gas monoatomik dipanaskan mulai 298 K. Jarak tegak antara kedua kurva adalah sumbangan pemuaian. Di kanan, volume diubah pada suhu tetap dan sumbu mendatarnya logaritmik. Setiap pelipatduaan volume menambah 5,76 J K⁻¹ mol⁻¹, dari mana pun kita mulai.](fig/gas-tv.png){width=98%}

Bila hanya tekanan yang berubah, persamaan (8.3) menyusut menjadi

$$
\Delta S = -nR\ln\frac{p_2}{p_1} \qquad (T\ \text{tetap}) . \qquad \text{(8.4)}
$$

Hubungan sederhana ini akan muncul kembali ketika kita membahas energi Gibbs gas di 9.9, dan dari sana sampai ke tetapan kesetimbangan di Bab 15.

::: {.contoh}
**Contoh 8.5 · Argon yang lebih panas dengan entropi lebih kecil**

Satu mol argon dibawa dari 25 °C dan 1,00 bar ke 500 K dan 10,0 bar. Hitung perubahan entropinya.

**Perkiraan.** Pemanasan menaikkan entropi, pemampatan menurunkannya. Suhu mutlak naik kurang dari dua kali, sedangkan tekanan naik sepuluh kali. Kita menduga pemampatan yang lebih menentukan.

**Penyelesaian.** Dengan $C_{p,\text{m}} = \tfrac52R = 20{,}79$ J K⁻¹ mol⁻¹,

$$
\Delta S = (20{,}79)\ln\frac{500}{298{,}15} - (8{,}314)\ln 10 = 10{,}75 - 19{,}14 = -8{,}40\ \text{J K}^{-1} .
$$

**Memahami hasil.** Argon akhir lebih panas, tetapi entropinya lebih kecil. Jadi suhu saja tidak cukup untuk membandingkan entropi dua sampel gas. Persamaan acuan argon melalui CoolProp memberi −8,44 J K⁻¹. Pada tekanan ini anggapan gas ideal hanya meleset sekitar 0,5%.
:::

::: {.contoh}
**Contoh 8.6 · Mengisi tabung selam**

Udara dimampatkan pada suhu tetap 25 °C dari 1 bar sampai 200 bar. Hitung perubahan entropi per mol dan kalor paling sedikit yang harus dibuang. Seberapa jauh hasil gas ideal dari nilai acuan, −47,3 J K⁻¹ mol⁻¹?

**Perkiraan.** Tekanan naik 200 kali. Karena $\ln 200$ sedikit di atas 5, penurunan entropinya sekitar lima kali *R*, yaitu lebih dari 40 J K⁻¹ mol⁻¹.

**Penyelesaian.** Persamaan (8.4) memberi $\Delta S_\text{m} = -(8{,}314)\ln 200 = -44{,}1$ J K⁻¹ mol⁻¹. Pada pemampatan isotermal reversibel, kalor yang keluar sebesar $T|\Delta S_\text{m}| = (298{,}15)(44{,}05) = 13{,}1$ kJ mol⁻¹. Terhadap nilai acuan, penurunan entropi gas ideal terlalu kecil sekitar 7%.

**Memahami hasil.** Pada 200 bar jarak antarmolekul sudah pendek dan tarikan antarmolekul ikut membatasi susunannya, sehingga entropi udara nyata lebih rendah daripada ramalan ideal. Angka 13,1 kJ adalah batas bawah untuk gas ideal. Kompresor sungguhan membuang lebih banyak kalor, karena itu ia dilengkapi pendingin.
:::

::: {.otak}
**Otak-atik · Bila pemampatannya mendadak**

Satu mol nitrogen pada 300 K dan 1,00 bar berada di dalam silinder yang terisolasi. Tekanan luar tiba-tiba dinaikkan menjadi 5,00 bar dan piston turun sampai berhenti. Tidak ada kalor yang keluar. Dugalah dahulu apakah entropi gas turun karena volumenya mengecil, tetap karena $q = 0$, atau naik.

Suhu akhirnya dicari dari hukum pertama. Gas menerima kerja sebesar $p_\text{luar}(V_1 - V_2)$ dan semuanya menjadi energi dalam. Dengan $pV = nRT$ di kedua keadaan,

$$
\tfrac52R(T_2 - 300\ \text{K}) = 5R(300\ \text{K}) - RT_2 , \qquad T_2 = 643\ \text{K} .
$$

Sekarang persamaan (8.3) dapat dipakai. Suku suhu memberi $\tfrac72R\ln(643/300) = +22{,}18$ J K⁻¹ dan suku tekanan memberi $-R\ln 5 = -13{,}38$ J K⁻¹. Jumlahnya **+8,80 J K⁻¹**. Pemampatan reversibel yang juga adiabatik hanya akan memanaskan gas sampai 475 K dan membiarkan entropinya tetap. Kelebihan suhu 168 K itulah jejak dari dorongan yang mendadak.
:::

### Cairan dan padatan

Volume cairan dan padatan hampir tidak berubah ketika suhu atau tekanannya berubah sedang-sedang saja. Suku ruang pada entropinya karena itu kecil, dan $C_p$ hampir sama dengan $C_V$. Untuk perubahan suhu yang tidak terlalu lebar, cukup dipakai

$$
\Delta S \approx C_p\ln\frac{T_2}{T_1} .
$$

::: {.contoh}
**Contoh 8.7 · Sekilo air di dalam lemari es**

Satu kilogram air 25,0 °C dimasukkan ke ruang pendingin yang udaranya dijaga 0,0 °C sampai suhunya sama. Air tidak membeku. Hitung perubahan entropi air dan udara dingin, lalu jumlahkan.

**Perkiraan.** Air kehilangan kalor sehingga entropinya turun. Udara menerima kalor yang sama pada suhu yang lebih rendah, jadi kenaikan entropinya harus lebih besar daripada penurunan entropi air.

**Penyelesaian.** Untuk air, lintasan hitungnya pendinginan perlahan.

$$
\Delta S_\text{air} = (4\,184\ \text{J K}^{-1})\ln\frac{273{,}15}{298{,}15} = -366\ \text{J K}^{-1} .
$$

Kalor yang benar-benar diterima udara $(4\,184)(25{,}0) = 1{,}046\times10^5$ J pada 273,15 K. Kenaikan entropinya $1{,}046\times10^5/273{,}15 = +383$ J K⁻¹. Jumlah keduanya sekitar +17 J K⁻¹.

**Memahami hasil.** Entropi air turun tanpa melanggar hukum kedua, karena entropi udara di sekitarnya naik lebih banyak. Kelebihan 17 J K⁻¹ timbul karena kalor menyeberangi beda suhu. Bila air didinginkan bertahap dengan udara yang suhunya selalu sedikit di bawah suhu air, kelebihan itu dapat dibuat makin kecil.
:::

::: {.dalam}
**Lebih dalam · Bila ukuran molekul ikut dihitung**

Penurunan (8.2) memakai $p/T = nR/V$, yang khusus untuk gas ideal. Untuk zat apa pun, subbab 9.6 akan menunjukkan bahwa suku volumenya menjadi $(\partial p/\partial T)_V\,dV$, yaitu seberapa cepat tekanan naik bila zat dipanaskan dalam ruang terkunci. Untuk gas van der Waals (4.4), $p = nRT/(V - nb) - an^2/V^2$. Hanya suku pertama yang memuat suhu, sehingga $(\partial p/\partial T)_V = nR/(V - nb)$ dan

$$
\Delta S = nR\ln\frac{V_2 - nb}{V_1 - nb} \qquad (T\ \text{tetap}) .
$$

Tetapan tarikan *a* tidak muncul. Yang tersisa adalah ruang yang masih tersedia setelah dikurangi volume yang dikecualikan.
:::

::: {.contoh}
**Contoh 8.8 · Pemuaian CO₂ menurut tiga hitungan**

Satu mol CO₂ memuai pada 350 K dari 0,500 L ke 1,000 L. Bandingkan perubahan entropinya menurut gas ideal, menurut van der Waals dengan $b = 0{,}04267$ L mol⁻¹, dan menurut persamaan acuan, +6,74 J K⁻¹.

**Perkiraan.** Pada volume kecil, sebagian ruang sudah tertutup bagi pusat molekul. Pelipatduaan volume wadah berarti lebih dari pelipatduaan ruang yang bebas, sehingga kenaikannya melebihi *R* ln 2.

**Penyelesaian.** Gas ideal memberi $R\ln 2 = 5{,}76$ J K⁻¹. Van der Waals memberi

$$
\Delta S = (8{,}314)\ln\frac{1{,}000 - 0{,}04267}{0{,}500 - 0{,}04267} = (8{,}314)\ln 2{,}093 = 6{,}14\ \text{J K}^{-1} .
$$

Terhadap acuan, gas ideal terlalu rendah 14,5% dan van der Waals terlalu rendah 8,8%.

**Memahami hasil.** Koreksi ukuran memperbaiki arahnya, tetapi baru menutup kurang dari separuh selisih. Dalam model ini tarikan sama sekali tidak memengaruhi entropi. Pada CO₂ nyata, tarikan membuat molekul lebih sering berkelompok ketika gas rapat, dan kelompok itu terurai ketika gas memuai. Penguraian itu menambah entropi yang tidak terhitung oleh persamaan van der Waals.
:::

::: {.kuis}
**Kuis cepat 8.2** Tekanan satu mol gas ideal diturunkan dari 1,00 bar ke 0,100 bar pada suhu tetap. Berapa perubahan entropinya? Apakah jawabanmu berubah bila penurunan tekanan itu terjadi dengan membiarkan gas memuai ke ruang hampa?
:::
