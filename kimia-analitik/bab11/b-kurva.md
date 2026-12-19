## 11.5 Kurva titrasi EDTA

Saat membaca buret, kita mengetahui volume EDTA yang sudah ditambahkan. Indikator merespons konsentrasi ion logam yang masih bebas. Kurva titrasi menghubungkan kedua pengamatan itu. Setiap kenaikan satu satuan pM berarti konsentrasi ion logam bebas turun sepuluh kali.

Kurva titrasi EDTA digambar sebagai **pM = −log [M]** terhadap volume EDTA, sejajar dengan pH pada titrasi asam–basa dan pAg pada titrasi pengendapan. Dengan *K*′f, reaksi titrasi dalam bufer cukup ditulis M + Y′ ⇌ MY, dan kurvanya mempunyai tiga daerah yang sudah kita kenal.

- **Sebelum titik ekuivalen.** Logam berlebih. [M] dihitung dari logam yang belum bereaksi, dibagi volume total. Disosiasi MY dapat diabaikan bila *K*′f besar dan jumlah logam yang tersisa jauh melebihi sumbangan disosiasi.
- **Di titik ekuivalen.** Jumlah EDTA dan logam yang telah dicampur sama. Dari kedua neraca massa, [M] = [Y′] = *x*, dan *x* = √(*C*MY/*K*′f) bila *x* ≪ *C*MY.
- **Sesudah titik ekuivalen.** EDTA berlebih. Cukup jauh dari titik ekuivalen, [Y′] dapat ditaksir dari kelebihan EDTA, [MY] dari jumlah logam, dan [M] = [MY]/(*K*′f[Y′]).

Kadang-kadang kita ingin membaca kurva dari arah sebaliknya. Jika indikator berubah warna pada pM tertentu, berapa mL titran yang sudah masuk? Misalkan volume awal larutan logam, termasuk bufer, *V*M mL dan konsentrasinya *C*M mol/L. Setelah penambahan *V* mL EDTA berkonsentrasi *C*E mol/L, volume total menjadi *V*M + *V*. Tuliskan *m* untuk konsentrasi logam bebas dalam mol/L. Selama pH tetap dan reaksi samping logam dapat diabaikan, neraca kedua pereaksi memberi

$$[\mathrm{MY}]=\frac{C_\mathrm{M}V_\mathrm{M}}{V_\mathrm{M}+V}-m,\qquad
\frac{C_\mathrm{E}V}{V_\mathrm{M}+V}=[\mathrm{MY}]+[\mathrm{Y}'].$$

Menurut persamaan (11.2), [Y′]/[MY] = 1/(*K*′f*m*). Jadi konsentrasi total EDTA sama dengan [MY] dikalikan faktor tanpa dimensi *g* = 1 + 1/(*K*′f*m*). Setelah kita kalikan kedua ruas neraca EDTA dengan volume total, kita peroleh *C*E*V* = *g*[*C*M*V*M − *m*(*V*M + *V*)]. Kumpulkan suku yang memuat *V* di satu ruas.

$$V = V_\text{M}\,\frac{g\,(C_\text{M} - m)}{C_\text{E} + g\,m}, \qquad g = 1 + \frac{1}{K'_\text{f}\,m} \qquad \text{(11.5)}$$

Untuk mencari volume, masukkan $m=10^{-\mathrm{pM}}$ dalam satuan M. Sebagai cek, saat *m* = *C*M, belum ada titran yang ditambahkan sehingga *V* = 0. Jika volume diketahui, kita dapat memakai kembali kedua neraca di atas. Sebut konsentrasi analitik logam dan EDTA setelah pencampuran *A* dan *B*, keduanya dalam M. Karena [MY] = *A* − *m*, kita memperoleh [Y′] = *B* − *A* + *m*. Substitusi ke (11.2) memberi

$$m^2+(B-A+1/K'_\mathrm{f})m-A/K'_\mathrm{f}=0.$$

Ambil akar positif. Hasilnya harus memenuhi 0 < *m* ≤ *A* dan [Y′] ≥ 0. Bentuk ini berguna di dekat titik ekuivalen, ketika selisih *B* − *A* begitu kecil sehingga disosiasi MY ikut menentukan hasil.

::: {.contoh}
**Contoh 11.10 · Kurva titrasi kalsium pada pH 10**

Sebanyak 50,00 mL Ca²⁺ 0,0100 M dalam bufer pH 10,00 dititrasi dengan EDTA 0,0200 M. Hitung pCa pada 0; 10,00; 24,90; 25,00; 25,10; dan 26,00 mL. Gunakan tetapan Contoh 11.8 dengan angka penjaga (log *K*′f ≈ 10,13).

**Perkiraan.** Titik ekuivalen di 25,00 mL. Sebelumnya pCa sekitar 2–4,6; di titik ekuivalen sekitar ½(log *K*′ + p*C*) ≈ ½(10,1 + 2,2) ≈ 6,2; sesudahnya pCa sekitar log *K*′ − log([MY]/[Y′]).

**Penyelesaian.** Sampel mengandung 50,00 × 0,0100 = 0,500 mmol Ca²⁺. Setiap mL EDTA membawa 0,0200 mmol, sehingga volume ekuivalen ialah 0,500/0,0200 = 25,00 mL. Sebelum volume ini tercapai, kita dapat menaksir jumlah kalsium bebas dari kelebihan kalsium terhadap EDTA. Sesudahnya, EDTA yang berlebih justru membantu kita menghitung berapa banyak Ca²⁺ yang masih bebas. Tepat pada 25,00 mL, kedua pereaksi habis menurut hitungan stoikiometri. Untuk mengetahui [Ca²⁺] di sana, kita perlu memperhitungkan penguraian sebagian kecil kompleks seperti pada Contoh 11.8. Kita akan memeriksa pendekatan ini dengan persamaan kuadrat.

- 0 mL: pCa = −log 0,0100 = **2,00**.
- 10,00 mL: Ca sisa = 0,5000 − 0,2000 = 0,3000 mmol dalam 60,00 mL, [Ca²⁺] = 5,00 × 10⁻³ M, pCa = **2,30**.
- 24,90 mL: Ca sisa = 0,5000 − 0,4980 = 0,0020 mmol dalam 74,90 mL, [Ca²⁺] = 2,67 × 10⁻⁵ M, pCa = **4,57**.
- 25,00 mL: *C*CaY = 0,5000/75,00 = 6,67 × 10⁻³ M; [Ca²⁺] = √[(6,67 × 10⁻³)/(1,34 × 10¹⁰)] = 7,1 × 10⁻⁷ M, pCa = **6,15**.
- 25,10 mL: Sebanyak 0,10 mL EDTA yang ditambahkan sesudah ekuivalen menyumbang 0,0020 mmol EDTA berlebih. Kita taksir [Y′] = 0,0020/75,10, [CaY] = 0,5000/75,10. Karena kedua konsentrasi dihitung untuk volume larutan yang sama, perbandingan konsentrasinya cukup kita hitung dari 0,5000/0,0020. Jadi [Ca²⁺] = [CaY]/(*K*′f[Y′]) = 250/(1,34 × 10¹⁰) = 1,87 × 10⁻⁸ M, pCa = **7,73**.
- 26,00 mL: [CaY]/[Y′] = 0,5000/0,0200 = 25; [Ca²⁺] = 25/(1,34 × 10¹⁰) = 1,87 × 10⁻⁹ M, pCa = **8,73**.

Pada 24,90 mL, neraca lengkap memberi [Ca²⁺] ≈ 2,672 × 10⁻⁵ M. Pendekatan dari sisa logam berbeda sekitar 0,07 %. Pada 25,10 mL, hasil kali [Ca²⁺] dan *K*′f sekitar 250, sesuai dengan perbandingan [CaY]/[Y′]. Nilai pCa di keenam titik sama sampai dua tempat desimal jika dihitung dengan neraca lengkap.

**Memahami hasil.** Lompatan pCa antara 24,90 dan 25,10 mL (±0,4 %) adalah 3,2 satuan, sehingga kita dapat memilih indikator yang rentang perubahannya berada di bagian curam itu. Perhatikan bahwa sesudah titik ekuivalen kurva hanya bergantung pada *K*′f dan perbandingan [MY]/[Y′]: pada 50,00 mL EDTA (dua kali volume ekuivalen) [MY] ≈ [Y′] dan pCa = log *K*′f = 10,13. Di bagian ini kurva EDTA mirip kurva bufer, dengan "p*K*a" diganti log *K*′f.
:::

Karena *K*′f bergantung pada pH, bagian kurva **sesudah** titik ekuivalen naik makin tinggi bila pH naik, sedangkan jauh sebelum titik ekuivalen, kurva hampir berimpit bila pengikatan cukup kuat. Dekat titik ekuivalen, pengaruh pH sudah terlihat di kedua sisi. Bandingkan pCa pada 24,90 mL di tabel berikut. Ini persis analog dengan pengaruh *K*sp pada titrasi pengendapan (subbab 10.3).

| pH | log *K*′f | pCa pada 24,90 mL | 25,00 mL | 25,10 mL | lompatan ±0,10 mL |
|---|---|---|---|---|---|
| 6 | 5,91 | 3,98 | 4,05 | 4,11 | 0,13 |
| 8 | 8,27 | 4,55 | 5,22 | 5,89 | 1,34 |
| 10 | 10,13 | 4,57 | 6,15 | 7,73 | 3,15 |
| 12 | 10,64 | 4,57 | 6,41 | 8,24 | 3,67 |

Kolom terakhir dihitung sebelum pCa dibulatkan. Misalnya, pada pH 10 selisihnya 7,72803 − 4,57315 = 3,15488.

Pada pH 6 lompatannya praktis lenyap; pada pH 8 lompatan 1,3 satuan sudah cukup untuk titik akhir instrumental tetapi sempit untuk indikator; pada pH 10–12 titrasi tajam. Dari pH 10 ke 12 keuntungannya kecil, karena αY⁴⁻ mendekati batas satu pada pH tinggi. Angka pada pH 12 menggambarkan model larutan yang tetap jernih.

![Gambar 11.3 Kurva model Contoh 11.10 pada empat pH. Perhatikan perbedaan ketajaman di sekitar 25,00 mL. Model ini mengabaikan pengendapan dan reaksi samping logam.](fig/ca-ph.png)

::: {.kuis}
**Kuis cepat 11.5**

(a) Dalam Contoh 11.10, hitung pCa pada 20,00 mL dan 30,00 mL. (b) Pada pH 10, mengapa kurva titrasi Mg²⁺ 0,0100 M dengan EDTA mempunyai lompatan yang lebih kecil dari kurva Ca²⁺?
:::

## 11.6 Pengaruh pH dan ligan bantu

Bayangkan larutan seng yang semula jernih menjadi keruh ketika kita menaikkan pH. Fraksi Y⁴⁻ memang meningkat, tetapi sebagian seng dapat keluar dari larutan sebagai Zn(OH)₂. Pada pH 10, [OH⁻] ≈ 10⁻⁴ M. Dengan *K*sp = 3,0 × 10⁻¹⁶ (Lampiran B), batas jenuh [Zn²⁺] hanya 3,0 × 10⁻⁸ M. Kita perlu menjaga konsentrasi ion bebas di bawah batas itu walaupun konsentrasi total seng jauh lebih besar. Jika seng sudah mengendap, reaksinya dengan EDTA berlangsung lambat sehingga warna indikator masih dapat berubah setelah penambahan titran dihentikan.

Kita dapat mempertahankan seng dalam larutan dengan menambahkan **ligan bantu**. Ketika sebagian besar seng terikat dalam kompleks yang larut, [Zn²⁺] dapat tetap rendah. Namun, kompleks ini juga harus cukup mudah melepaskan seng ketika EDTA ditambahkan agar kita tetap dapat menitrasi seluruh seng. Contoh klasiknya adalah amonia untuk Zn²⁺, Cu²⁺, Ni²⁺, Cd²⁺ dalam bufer NH₃/NH₄⁺ pH 10, dan tartrat atau sitrat untuk Pb²⁺.

Di subbab 11.4 kita memperhitungkan berbagai bentuk EDTA yang dapat mengikat proton. Sekarang kita perlu melakukan hal serupa untuk **logam**. Konsentrasi total logam yang belum terikat EDTA, [M′], mencakup logam bebas M dan semua kompleksnya dengan ligan bantu L.

$$[\text{M}'] = [\text{M}] + [\text{ML}] + [\text{ML}_2] + \cdots, \qquad \alpha_\text{M} = \frac{[\text{M}]}{[\text{M}']} = \frac{1}{1 + \beta_1[\text{L}] + \beta_2[\text{L}]^2 + \cdots}$$

Kelebihan L membantu membatasi perubahan akibat pengikatan. Pengenceran pun perlu diperhitungkan. Bila [L] bebas dijaga tetap, misalnya dengan menyamakan komposisi bufer sampel dan titran, αM juga tetap. Karena [M] = αM[M′] dan [Y⁴⁻] = αY⁴⁻[Y′], kita dapat memasukkan kedua fraksi sekaligus ke (11.1). Tetapan bersyaratnya menjadi

$$K''_\text{f} = \alpha_\text{M}\,\alpha_{\text{Y}^{4-}}\,K_\text{f} = \frac{[\text{MY}]}{[\text{M}'][\text{Y}']} \qquad \text{(11.6)}$$

Persamaan (11.5) tetap berlaku dengan *K*″f menggantikan *K*′f dan *m* = [M′]. Konsentrasi ion logam bebas yang sebenarnya diperoleh dari [M] = αM[M′].

::: {.contoh}
**Contoh 11.11 · Titrasi seng dalam bufer amonia**

Sebanyak 50,00 mL Zn²⁺ 1,00 × 10⁻³ M dalam bufer pH 10,00 dengan NH₃ bebas 0,100 M dititrasi dengan EDTA 1,00 × 10⁻³ M. Log β Zn(NH₃)ₙ²⁺ = 2,21; 4,50; 6,86; 8,89 (Lampiran D). Hitung αZn, log *K*″f, dan pZn′ serta pZn pada 49,90; 50,00; dan 50,10 mL. Ulangi untuk NH₃ bebas 1,00 M. Anggap pH dan konsentrasi NH₃ bebas tetap selama titrasi, dan abaikan kompleks hidroksi. Dalam perbandingan ini kita memakai data D.1 dan D.2 tanpa koreksi perbedaan kekuatan ion.

**Perkiraan.** Dengan [NH₃] = 0,1, suku terbesar adalah β₄[NH₃]⁴ = 10⁸·⁸⁹ × 10⁻⁴ = 10⁴·⁸⁹, jadi log αZn ≈ −4,9 dan log *K*″ ≈ 16,5 − 0,5 − 4,9 ≈ 11,1, masih cukup besar. Dengan [NH₃] = 1, log αZn ≈ −8,9 dan log *K*″ ≈ 7,1: terlalu kecil.

**Penyelesaian.** Kita perlu membedakan pZn′ = −log [Zn′] dari pZn = −log [Zn²⁺]. Dari [Zn²⁺] = αZn[Zn′], diperoleh pZn = pZn′ − log αZn. Mula-mula kita tentukan fraksi seng bebas di antara semua bentuk seng yang belum mengikat EDTA.

αZn = 1/(1 + 10²·²¹(0,1) + 10⁴·⁵⁰(0,1)² + 10⁶·⁸⁶(0,1)³ + 10⁸·⁸⁹(0,1)⁴) = 1,17 × 10⁻⁵ (log −4,93). log *K*″f = 16,5 − 0,52 − 4,93 = **11,05**.

- 49,90 mL: [Zn′] = (0,05000 − 0,04990)/99,90 mmol/mL = 1,00 × 10⁻⁶ M, pZn′ = **6,00**; pZn = 6,00 + 4,93 = 10,93.
- 50,00 mL: *C*ZnY = 5,00 × 10⁻⁴ M; [Zn′] = √[(5,00 × 10⁻⁴)/(1,11 × 10¹¹)] = 6,7 × 10⁻⁸ M, pZn′ = **7,17**; pZn = 12,10.
- 50,10 mL: [Zn′] = [ZnY]/(*K*″[Y′]) = 500/(1,11 × 10¹¹) = 4,5 × 10⁻⁹ M, pZn′ = **8,35**; pZn = 13,28.

Dengan NH₃ 1,00 M: log αZn = −8,89, log *K*″f = 7,08, dan pZn′ pada ketiga volume adalah 5,16; 5,19; 5,23. Di sini kita gunakan persamaan kuadrat karena disosiasi tidak lagi dapat diabaikan. Dengan menambahkan 8,894 pada pZn′ sebelum pembulatan, kita memperoleh pZn **14,05, 14,09 dan 14,12**. Lompatannya hanya 0,07 satuan.

**Memahami hasil.** Dengan NH₃ bebas 0,100 M, konsentrasi awal Zn²⁺ bebas hanya 1,17 × 10⁻⁵ × 0,00100 M = 1,17 × 10⁻⁸ M. Nilai ini di bawah batas jenuh 3,0 × 10⁻⁸ M. Lompatan pZn′ masih 2,35 satuan. Pada NH₃ 1,00 M, seng tetap larut tetapi jauh lebih sukar berpindah dari amonia ke EDTA. Akibatnya perubahan pZn di sekitar 50,00 mL terlalu kecil untuk diamati dengan mudah. Indikator yang mengikat Zn²⁺ merespons pZn. Selama αZn tetap, kurva pZn dan pZn′ mempunyai kemiringan yang sama dengan selisih tinggi −log αZn.
:::

::: {.otak}
**Otak-atik: proton di satu sisi, amonia di sisi lain**

Bayangkan menitrasi Zn²⁺ dalam bufer amonia–amonium dengan konsentrasi total tetap 0,20 M, sambil menggeser pH. Menaikkan pH memperbesar αY⁴⁻ (baik), tetapi juga menaikkan fraksi NH₃ bebas dari bufer (p*K*a NH₄⁺ 9,24), sehingga αZn mengecil (buruk). Sebelum melihat hasil, perkirakan apakah kenaikan αY⁴⁻ selalu mengimbangi penurunan αZn. Untuk perbandingan ini abaikan amonia yang terikat seng dan gunakan [NH₃] ≈ 0,20/(1 + 10^(9,24−pH)^) M.

| pH | 7,0 | 7,5 | 8,0 | 8,5 | 9,0 | 10,0 | 11,0 |
|---|---|---|---|---|---|---|---|
| [NH₃] bebas (M) | 0,0011 | 0,0036 | 0,011 | 0,031 | 0,073 | 0,170 | 0,197 |
| log *K*″f ZnY | 12,98 | 13,22 | 12,70 | 11,65 | 10,71 | 10,14 | 10,32 |

Di antara titik yang kita coba, *K*″f terbesar pada pH 7,5. Pada pH itu bufer amonia jauh dari p*K*a sehingga kapasitasnya kecil. Untuk seng total 0,001 M, model memberi [Zn²⁺] sekitar 4 × 10⁻⁴ M. Batas jenuh pada pH 7,5 ialah 3 × 10⁻³ M, jadi pengendapan belum diperkirakan pada kadar ini. Pada pH 10 kita memperoleh bufer yang lebih efektif dan *K*″f masih di atas 10¹⁰. Pemilihan pH juga harus mempertimbangkan indikator, konsentrasi sampel dan laju reaksi.
:::

::: {.kuis}
**Kuis cepat 11.6**

(a) Hitung αZn dan log *K*″f ZnY²⁻ pada pH 10 dengan NH₃ bebas 0,0100 M. (b) Mengapa pZn′ jauh sebelum titik ekuivalen hampir tidak berubah jika pengikatan oleh EDTA tetap kuantitatif?
:::

## 11.7 Indikator logam

Tetes terakhir EDTA tidak berwarna. Pada titrasi magnesium, larutan dalam erlenmeyer justru berubah dari merah anggur menjadi biru. Warna itu berasal dari **indikator logam**, zat warna yang dapat mengikat ion logam. Bentuk bebas dan bentuk terikat menyerap cahaya secara berbeda. Banyak indikator logam juga dapat mengikat proton, sehingga warna bentuk bebasnya bergantung pada pH.

1. Pada awal titrasi, ion logam tersedia jauh lebih banyak daripada indikator. Sebagian besar indikator dapat berada sebagai kompleks MIn walaupun hanya sedikit logam yang terikat olehnya.
2. Ketika EDTA ditambahkan, [M] turun. Kesetimbangan MIn dengan logam dan indikator bebas terus menyesuaikan diri.
3. Mendekati titik akhir, makin banyak indikator terbebas. Untuk EBT pada pH 10, warna biru akhirnya mendominasi.

Jika [In′] mencakup semua bentuk indikator yang tidak terikat logam, [MIn]/[In′] = *K*′MIn[M]. Di tengah transisi, nisbah itu satu, sehingga pM = log *K*′MIn. Satu satuan pM di bawah dan di atas pusatnya, nisbah itu masing-masing 10 : 1 dan 1 : 10. Rentang inilah yang ditunjukkan pita pada Gambar 11.4. Mata pengamat dapat memilih warna akhir yang berbeda dari warna di tengah transisi.

Dua syarat langsung mengikuti. Kompleks MIn harus **lebih lemah** dari MY, kalau tidak EDTA tidak dapat merebut logamnya; dan harus **cukup kuat** sehingga tidak terdisosiasi sebelum titik ekuivalen. Dalam bahasa tetapan bersyarat: log *K*′MIn harus jatuh di dalam lompatan pM kurva titrasi, karena perubahan warna terjadi di sekitar pM = log *K*′MIn (saat [MIn] = [In′]).

**Eriochrome Black T (EBT).** Zat warna azo ini, dengan lambang H₂In⁻ untuk bentuk asam yang biasa dalam larutan, mempunyai p*K*a₂ = 6,3 dan p*K*a₃ = 11,6. Diagram warna berikut menunjukkan bentuk yang dominan ketika pH meningkat. Pada setiap tahap ke kanan, satu H⁺ dilepaskan.

$$\underset{\text{merah}}{\text{H}_2\text{In}^-} \;\overset{6,3}{\rightleftharpoons}\; \underset{\text{biru}}{\text{HIn}^{2-}} \;\overset{11,6}{\rightleftharpoons}\; \underset{\text{jingga}}{\text{In}^{3-}}$$

Kompleks logamnya, MgIn⁻ dan CaIn⁻, berwarna **merah anggur**. Supaya perubahan merah anggur → biru terlihat, indikator bebas harus berada sebagai HIn²⁻ yang biru, yaitu pada pH antara sekitar 7 dan 11. Itulah salah satu alasan titrasi Ca–Mg dikerjakan pada pH 10.

::: {.contoh}
**Contoh 11.12 · Di pMg berapa EBT berubah warna?**

Log *K*f MgIn⁻ = 7,0 dan CaIn⁻ = 5,4 (terhadap In³⁻). Hitung pMg dan pCa saat perubahan warna EBT pada pH 10,00, lalu bandingkan dengan kurva titrasi 50,00 mL Mg²⁺ (atau Ca²⁺) 0,0100 M dengan EDTA 0,0200 M pada pH 10.

**Perkiraan.** Pada pH 10, In³⁻ hanya sekitar 10⁻¹·⁶ dari indikator bebas (p*K*a₃ = 11,6), jadi log *K*′MIn ≈ log *K*f − 1,6: Mg sekitar 5,4, Ca sekitar 3,8.

**Penyelesaian.** Kita jumlahkan tiga bentuk indikator bebas seperti pada Contoh 11.4. Dalam rentang pH ini, kontribusi bentuk yang lebih terprotonasi kita abaikan. Karena tetapan MgIn⁻ dan CaIn⁻ diberikan terhadap In³⁻, bagian inilah yang kita hitung.

αIn³⁻ = *K*₂*K*₃/([H⁺]² + [H⁺]*K*₂ + *K*₂*K*₃) = 2,45 × 10⁻² (log −1,61). Perubahan warna terjadi pada pM = log *K*′MIn:

- Mg: pMg = 7,0 − 1,61 = **5,39**. Kurva Mg pada pH 10 (log *K*′MgY = 8,27): pMg = 4,55 pada 24,90 mL; 5,22 pada 25,00 mL; 5,89 pada 25,10 mL. Titik tengah transisi berada sedikit sesudah titik ekuivalen.
- Ca: pCa = 5,4 − 1,61 = **3,79**. Kurva Ca: pCa = 3,57 pada 24,00 mL; 3,87 pada 24,50 mL; 4,57 pada 24,90 mL; 6,15 pada 25,00 mL. Titik tengah perubahan warna tercapai sekitar 0,6 mL sebelum titik ekuivalen. Warna mulai bergeser lebih awal lagi.

**Memahami hasil.** EBT adalah indikator yang baik untuk magnesium tetapi buruk untuk kalsium: kompleks CaIn⁻ terlalu lemah, sehingga warnanya pudar perlahan sebelum titik ekuivalen dan perubahan ke biru murni tidak tajam. Inilah yang dihadapi Schwarzenbach pada 1948.
:::

::: {.contoh}
**Contoh 11.13 · Berapa persen galat EBT untuk Mg dan untuk Ca?**

Pakai persamaan galat titrasi (11.3) dengan angka Contoh 11.12 (pH 10, *C*MY di titik ekuivalen = 0,5000/75,00 = 6,67 × 10⁻³ M) untuk menghitung galat bila titrasi dihentikan tepat pada pM perubahan warna EBT, untuk magnesium dan untuk kalsium.

**Perkiraan.** Selama titrasi, pM naik ketika EDTA mengikat logam. Untuk Mg, titik tengah perubahan warna tercapai sedikit sesudah ekuivalen karena Δ*p*M ≈ 5,39 − 5,22 ≈ +0,2. Dengan √(*K*′*C*) ≈ √(10⁸·³ × 0,007) ≈ 1100, kita perkirakan galatnya sekitar +0,07 %.

Untuk Ca, indikator sudah berubah warna jauh sebelum ekuivalen. Selisihnya Δ*p*M ≈ 3,8 − 6,2 ≈ −2,4. Karena 10²·⁴ ≈ 250 dan √(10¹⁰·¹ × 0,007) ≈ 9000, kita perkirakan galatnya sekitar −2,5 %.

**Penyelesaian.** Ambil titik tengah warna sebagai titik akhir model dan abaikan jumlah logam yang diikat indikator. Untuk masing-masing logam, kita kurangkan pM pada ekuivalen dari pM di titik tengah perubahan warna, lalu masukkan selisih itu ke dalam (11.3). Dalam hitungan akhir kita gunakan nilai pM sebelum pembulatan.

Mg: Δ*p*M = 5,39 − 5,22 = +0,17; *E*t = (10⁰·¹⁷ − 10⁻⁰·¹⁷)/√(10⁸·²⁷ × 6,67 × 10⁻³) = **+0,07 %**. Ca: Δ*p*M = 3,79 − 6,15 = −2,36; *E*t = (10⁻²·³⁶ − 10²·³⁶)/√(10¹⁰·¹³ × 6,67 × 10⁻³) = **−2,4 %**.

**Memahami hasil.** Untuk magnesium, galat model ini setara dengan sekitar 0,018 mL pada titrasi 25,00 mL. Bandingkan dengan ketidakpastian buret yang kamu gunakan. Untuk kalsium, titik akhir datang 2,4 % terlalu dini, persis seperti pengamatan Contoh 11.12 bahwa titik tengah perubahan warna tercapai sekitar 0,6 mL sebelum titik ekuivalen. Galat sebesar ini tidak dapat diperbaiki dengan "menitrasi lebih hati-hati", karena warnanya memang berubah di tempat yang salah. Ada dua jalan: memilih indikator lain yang log *K*′MIn-nya lebih dekat ke pCa titik ekuivalen, atau mengganti logam yang dilihat indikator. Schwarzenbach memilih jalan kedua.
:::

**Trik magnesium.** Jalan keluar Schwarzenbach adalah menambahkan sedikit kompleks MgY²⁻ ke dalam larutan EDTA (atau sedikit Mg²⁺ ke sampel lalu memperhitungkannya dengan blangko). Kalsium membentuk kompleks EDTA yang lebih kuat dari magnesium, sehingga Ca²⁺ dalam sampel menggeser Mg²⁺ dari MgY²⁻:

$$\text{Ca}^{2+} + \text{MgY}^{2-} \rightleftharpoons \text{CaY}^{2-} + \text{Mg}^{2+} \qquad K = 10^{10{,}65 - 8{,}79} = 72$$

Mg²⁺ yang terlepas mengikat EBT sebagai MgIn⁻ yang merah anggur. Kedua logam bersaing sepanjang titrasi. Ketika konsentrasi Mg²⁺ bebas turun cukup rendah, MgIn⁻ terurai dan warna biru EBT bebas tampak. Karena MgY²⁻ yang ditambahkan mengandung Mg dan Y dengan jumlah sama, tidak ada galat stoikiometri. Pada sampel air alami, magnesium biasanya sudah ada dengan sendirinya.

**Indikator lain dan masalahnya.**

- **Kalmagit** mirip EBT (merah anggur → biru pada pH 10), tetapi larutannya jauh lebih stabil; EBT dalam larutan air terurai dalam beberapa minggu.
- **Murexida** dan **kalkon** dipakai untuk kalsium pada pH 12–13. Pada pH itu Mg²⁺ mengendap sebagai Mg(OH)₂ dan tidak dititrasi, sehingga hasilnya kalsium saja (subbab 11.10).
- **Jingga xilenol** dan **jingga pirokatekol** bekerja dalam larutan asam (pH 1–6) untuk Bi³⁺, Th⁴⁺, Zn²⁺, Pb²⁺, Cd²⁺.
- **Penghalangan (*blocking*) indikator.** Cu²⁺, Ni²⁺, Co²⁺, Fe³⁺, dan Al³⁺ membentuk kompleks dengan EBT yang begitu kuat atau begitu lambat terurai sehingga EDTA tidak dapat merebut logamnya di titik ekuivalen. Indikator "terkunci" merah. Logam ini dititrasi dengan cara balik (subbab 11.8) atau ditopengi (subbab 11.9).

::: {.awas}
**Awas: indikator juga mengikat logam**

Pada larutan encer, jumlah logam yang terikat pada indikator dapat menjadi bagian yang berarti dari logam dalam sampel. Neraca logam sekarang memuat [MIn] di samping [M] dan [MY]. Karena itu, menambah indikator agar warna lebih pekat dapat menggeser volume akhir. Gunakan jumlah terkecil yang masih memberi warna jelas sesuai metode. Periksa blangko dan, bila perlu, bandingkan hasil untuk dua jumlah indikator.
:::

![Gambar 11.4 Dua titrasi terpisah pada pH 10. Garis tegak menunjukkan 25,00 mL. Garis mendatar menandai pusat transisi EBT dan pita membentang satu satuan pM di kedua sisinya. Untuk Ca, pusat pita berada sebelum titik ekuivalen. Untuk Mg, pusatnya hampir tepat pada bagian kurva yang curam.](fig/ebt.png)

::: {.kuis}
**Kuis cepat 11.7**

(a) Hitung pMg transisi EBT pada pH 9 dan pH 11. Apa akibatnya bila bufer kesadahan terlalu basa? (b) Mengapa titrasi Cu²⁺ langsung dengan EDTA memakai indikator EBT tidak berhasil?
:::
