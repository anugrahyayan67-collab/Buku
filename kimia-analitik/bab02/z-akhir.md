# Ringkasan Bab 2

| Gagasan | Isi pokok | Subbab |
|---|---|---|
| Ketidakpastian | setiap hasil = nilai terbaik ± ketidakpastian (dengan tingkat kepercayaan); galat dicari, ketidakpastian dilaporkan | 2.1 |
| Jenis galat | kasar (sesekali, besar), sistematik (searah, menimbulkan bias), acak (tersebar, berkurang dengan merata-ratakan) | 2.2 |
| Tetap lawan sebanding | galat tetap: galat relatif mengecil bila sampel besar; galat sebanding: galat relatif sama untuk semua ukuran | 2.2 |
| Akurasi | $E = \bar{x} - \mu$; $E_\text{r} = E/\mu \times 100\,\%$ (atau ppt) | 2.3 |
| Presisi | *s*, *s*², RSD; keterulangan < presisi antara < ketertiruan | 2.3 |
| Mendeteksi galat sistematik | bahan acuan baku, metode bebas, blangko, variasi ukuran sampel (titik potong ≠ 0 berarti galat tetap) | 2.4 |
| Angka penting | penjumlahan: letak desimal; perkalian: banyaknya angka penting; logaritma: angka di belakang koma = angka penting bilangan asal; bulatkan sekali di akhir | 2.5 |
| Rambatan galat | penjumlahan: $u_y^2 = \sum u_i^2$; perkalian: $(u_y/y)^2 = \sum (u_i/x_i)^2$; pangkat: $u_y/y = \lvert a\rvert\,u_x/x$; $\log$: $u_y = 0{,}434\,u_x/x$; $10^x$: $u_y/y = 2{,}303\,u_x$; umum: $u_y^2 = \sum (\partial y/\partial x_i)^2u_i^2$ | 2.6 |
| Anggaran ketidakpastian | sumbangan setiap sumber pada variansi; perbaiki yang terbesar | 2.6 |
| Sebaran normal | ±1σ: 68,3 %; ±2σ: 95,4 %; ±3σ: 99,7 %; $z = (x - \mu)/\sigma$ | 2.7 |
| Statistik sampel | $\bar{x} = \sum x_i/N$; $s = \sqrt{\sum (x_i - \bar{x})^2/(N-1)}$; ν = *N* − 1; $s_{\bar{x}} = s/\sqrt{N}$; *s*_gab dari beberapa set | 2.7 |
| Selang kepercayaan | $\mu = \bar{x} \pm z\sigma/\sqrt{N}$ (σ diketahui) atau $\bar{x} \pm ts/\sqrt{N}$; jumlah ulangan $N = (z\sigma/E)^2$ | 2.8 |
| Uji hipotesis | H₀ (tidak ada perbedaan), α, statistik uji lawan nilai kritis; satu atau dua sisi ditetapkan sebelum melihat data; galat jenis I (α) dan II (β) | 2.9 |
| Uji *t* | terhadap nilai acuan $t = \lvert\bar{x} - \mu\rvert\sqrt{N}/s$; dua rerata dengan *s*_gab (atau Welch); berpasangan $t = \lvert\bar{d}\rvert\sqrt{N}/s_d$ | 2.9–2.10 |
| Uji *F* | $F = s_1^2/s_2^2$ untuk membandingkan presisi. Pada uji satu sisi urutan ditentukan oleh H₁. Pada uji dua sisi dengan Tabel F.3, variansi lebih besar di atas | 2.11 |
| Pencilan | catatan laboratorium dulu; $Q = \text{celah}/\text{rentang}$; $G = \lvert x - \bar{x}\rvert/s$; jangan diulang; median sebagai alternatif | 2.12 |
| Laporan | nilai terbaik, ketidakpastian (1–2 angka penting) dan tingkat kepercayaan, *N*, satuan dan basis, metode, data yang dibuang; laporkan tidak terdeteksi beserta BD bila sinyal tidak melewati ambang keputusan; ketidakpastian yang diperluas *U* = *k* × *u*_c | 2.13 |

**Jawaban kuis cepat.** **2.1** Hasil B dapat dibandingkan dengan batas atau dengan hasil laboratorium lain (apakah selangnya memuat nilai itu), dan dapat dipakai untuk menilai apakah perbedaan dua hasil nyata. Juga diketahui banyaknya ulangan, sehingga keandalan *s* dapat dinilai. **2.2** (a) Sistematik tetap: setiap volume 0,05 mL terlalu besar, berapa pun volumenya. (b) Sistematik sebanding: konsentrasi basa efektif berubah, sehingga semua hasil bergeser dengan faktor yang sama. (c) Acak. (d) Kasar. **2.3** Ani: rerata 20,005 %, rentang 0,15: akurat tetapi kurang presisi. Budi: rerata 20,315 %, rentang 0,03: presisi tetapi bias +0,32. Budi lebih mudah diperbaiki bila penyebab biasnya ditemukan (misalnya larutan baku yang salah atau titik akhir yang terlambat); setelah dikoreksi, hasilnya akan akurat sekaligus presisi. Presisi Ani hanya dapat diperbaiki dengan teknik yang lebih cermat atau ulangan yang jauh lebih banyak. **2.4** Belum. Bahan acuan hanya membuktikan metode benar untuk matriks bahan acuan itu. Sampel pupuk dari pabrik mungkin mengandung pengganggu atau bentuk analit yang berbeda. Perlu dicek dengan bahan acuan yang matriksnya mirip, metode bebas, atau uji perolehan kembali pada sampel pabrik. **2.5** (a) 4; (b) 4; (c) 2; (d) eksak (tak terhingga). $25{,}00 \times 0{,}1052/1{,}2 = 2{,}19…$, ditulis 2,2. **2.6** $\sqrt{0{,}15^2 + 0{,}12^2 + 0{,}02^2} = 0{,}19\,\%$. Faktor 5 adalah bilangan eksak dari stoikiometri dan tidak menambah ketidakpastian. **2.7** $\bar{x}$ = 20,185 %; *s* = 0,029 %; RSD = 0,14 %; $s_{\bar{x}}$ = 0,014 %. Untuk separuhnya diperlukan empat kali lebih banyak ulangan, yaitu 16. **2.8** $20{,}185 \pm 3{,}182 \times 0{,}029/\sqrt{4} = 20{,}19 \pm 0{,}05\,\%$. Selangnya lebih lebar karena untuk ν = 3, *t* = 3,18, jauh lebih besar daripada 2 (atau 1,96): *s* dari empat data sendiri tidak pasti. **2.9** $t = 0{,}08/(0{,}05/\sqrt{3}) = 2{,}77 < 4{,}303$: tidak nyata. Dengan enam ulangan, $t = 3{,}92 > 2{,}571$: nyata. Data yang sama menjadi bukti bias bila jumlahnya cukup. **2.10** Setiap sampel tepung mempunyai kadar abu sendiri; selisih antaranalis per sampel menghilangkan variasi antarsampel. Uji dua rerata tepat bila kedua analis menganalisis sampel homogen yang sama berulang-ulang. **2.11** $F = 0{,}12^2/0{,}08^2 = 2{,}25 < 4{,}03$: presisinya tidak berbeda nyata. **2.12** $Q = (43{,}6 - 42{,}5)/(43{,}6 - 41{,}9) = 0{,}65 < 0{,}710$; dengan semua data $\bar{x}$ = 42,48, *s* = 0,66, $G = 1{,}68 < 1{,}715$. Data 43,6 tidak ditolak oleh keduanya. **2.13** (a) Fe = 35,09 ± 0,06 %. (b) Pb < 0,005 mg/L. (c) Kadar air = 12,3 ± 1,0 % (95 %, *N* = 3), karena $4{,}303 \times 0{,}4/\sqrt{3} = 1{,}0$.

# Pertanyaan

## Subbab 2.1: Hasil analisis selalu disertai ketidakpastian

1. Mengapa hasil analisis tanpa ketidakpastian tidak dapat dipakai untuk mengambil keputusan, sekalipun angkanya "tepat"?
2. Mengapa membandingkan hasil dengan sesuatu dari luar (bahan acuan, metode lain) memberi informasi yang tidak dapat diberikan oleh ulangan sebanyak apa pun?

## Subbab 2.2: Galat kasar, sistematik, dan acak

3. Mengapa galat acak menghasilkan sebaran berbentuk lonceng, bukan sebaran yang rata?
4. Sebutkan satu galat metode pada titrasi asam–basa dan satu pada gravimetri. Apakah keduanya tetap atau sebanding?
5. Bagaimana pembedaan galat tetap dan galat sebanding membantu memilih cara memperbaikinya?

## Subbab 2.3: Akurasi dan presisi; galat absolut dan relatif

6. Mengapa galat relatif lebih berguna daripada galat absolut ketika membandingkan dua metode?
7. Sebuah laboratorium melaporkan presisi metodenya dari tiga ulangan yang dikerjakan dalam satu jam. Mengapa angka itu mungkin terlalu optimistis untuk pelanggan?

## Subbab 2.4: Sumber galat sistematik dan cara mendeteksinya

8. Mengapa metode bebas harus berbeda prinsip kimianya, bukan sekadar berbeda alatnya?
9. Rancang percobaan untuk mengetahui apakah galat sebuah metode tetap, sebanding, atau keduanya.

## Subbab 2.5: Angka penting dan pembulatan

10. Mengapa pH 4,37 hanya mempunyai dua angka penting, padahal tampak ada tiga angka?
11. Mengapa membulatkan setiap hasil antara dapat membuat hasil akhir salah?

## Subbab 2.6: Rambatan galat

12. Mengapa ketidakpastian selisih dua besaran dapat jauh lebih besar secara relatif daripada ketidakpastian masing-masing besaran? Kapan ini menjadi masalah dalam analisis?
13. Mengapa memperbaiki sumber galat yang kecil hampir tidak mengubah ketidakpastian total? Hubungkan dengan penjumlahan kuadrat.
14. Mengapa rumus rambatan galat acak tidak boleh dipakai begitu saja untuk galat sistematik?

## Subbab 2.7: Sebaran normal: rerata, simpangan baku, derajat kebebasan

15. Apa beda σ dan *s*? Mengapa kita hampir tidak pernah mengetahui σ dengan pasti?
16. Mengapa manfaat mengulang pengukuran berkurang dengan cepat setelah beberapa ulangan?

## Subbab 2.8: Selang kepercayaan dan t Student

17. Mengapa selang kepercayaan dengan *t* lebih lebar daripada dengan *z*? Kapan keduanya hampir sama?
18. Apa yang sebenarnya dijamin oleh "tingkat kepercayaan 95 %"?

## Subbab 2.9: Uji hipotesis: membandingkan dengan nilai acuan (uji t)

19. Mengapa arah uji (satu atau dua sisi) harus ditetapkan sebelum melihat data?
20. Bagaimana memperkecil peluang galat jenis I dan jenis II sekaligus?

## Subbab 2.10: Membandingkan dua rerata dan data berpasangan

21. Dalam kisah Rayleigh, mengapa kesimpulan "kedua gas berbeda" masih belum menjawab gas mana yang mengandung zat asing? Bagaimana Rayleigh dan Ramsay menjawabnya?

## Subbab 2.11: Membandingkan presisi: uji F

22. Apa yang diuji oleh uji *F*, dan mengapa hasil yang tidak nyata belum cukup untuk memilih uji *t* gabungan?

## Subbab 2.12: Data pencilan: uji Q dan uji Grubbs

23. Mengapa membuang data tanpa aturan yang jelas dapat dianggap memalsukan hasil, walaupun tanpa niat?

## Subbab 2.13: Melaporkan hasil analisis

24. Mengapa ketidakpastian biasanya ditulis dengan satu atau dua angka penting saja?

# Soal

## Subbab 2.1: Hasil analisis selalu disertai ketidakpastian

Data: nilai kritis *t*, *F*, *Q*, dan Grubbs dari Tabel 2.1, Tabel 2.2, dan Lampiran F; massa atom dari Lampiran A. Untuk soal rambatan, gunakan ketidakpastian baku independen kecuali disebut lain. Untuk latihan pH, gunakan pendekatan larutan ideal. Pada uji terhadap acuan, abaikan ketidakpastian nilai acuan. Kecuali disebut lain, tingkat kepercayaan 95 % dan uji dua sisi. Soal bertanda **[P]** dibahas di akhir bab.

**1.** Misalkan batas timbal 10 µg/L dan hasil dinyatakan melebihi batas hanya jika seluruh selang berada di atasnya. Laboratorium melaporkan 11 µg/L. Apa yang dapat kamu simpulkan bila ketidakpastiannya (95 %) (a) ±0,5 µg/L; (b) ±3 µg/L?

**2.** Sebutkan tiga cara memperkirakan ketidakpastian hasil analisis dan satu kelemahan masing-masing.

**3.** Jelaskan beda "galat" dan "ketidakpastian". Bagaimana analis menanganinya?

**4.** Laboratorium A melaporkan 12,4 ± 0,2 % dan laboratorium B 12,9 ± 0,2 % untuk sampel yang sama (95 %). Dapatkah keduanya benar? Apa kemungkinan penjelasannya?

**5.** Mengapa hasil satu kali pengukuran, sebaik apa pun alatnya, tidak dapat dilaporkan dengan ketidakpastian yang dihitung dari data itu sendiri?

## Subbab 2.2: Galat kasar, sistematik, dan acak

**6.** Golongkan sebagai galat kasar, sistematik tetap, sistematik sebanding, atau acak: (a) termometer yang selalu membaca 0,5 °C terlalu tinggi; (b) fluktuasi angka terakhir pH meter; (c) memakai labu 100 mL padahal prosedur meminta 250 mL; (d) endapan yang sedikit larut dalam air pencuci; (e) larutan baku yang konsentrasinya salah dihitung; (f) cahaya ruangan yang berkedip mengganggu pembacaan warna.

**7.** Galat indikator suatu titrasi +0,04 mL (titran berlebih untuk mengubah warna). Hitung galat relatifnya bila volume titran 5,00; 20,00; dan 40,00 mL. Apa saranmu untuk merancang titrasi?

**8.** Pipet yang tertulis 25,00 mL ternyata mengeluarkan 24,96 mL. Pipet ini dipakai untuk mengambil alikuot sampel, dan hasil dihitung dengan 25,00 mL. Ke arah mana dan berapa persen hasil bergeser? Jenis galat apa?

**9.** Pencucian endapan AgCl selalu melarutkan sekitar 0,30 mg endapan. Berapa massa endapan minimum supaya galat relatifnya tidak lebih dari 0,1 %?

**10.** Sampel kapur mengandung magnesium dengan perbandingan Mg : Ca hampir tetap, dan magnesium ikut terhitung sebagai kalsium. Jenis galat apa? Mengapa memperbesar sampel tidak menolong?

**11.** Empat sumber galat acak independen masing-masing dapat menambah atau mengurangi hasil sebesar *U* dengan peluang sama. Hitung peluang galat total 0, ±2*U*, dan ±4*U*. Apa hubungannya dengan sebaran normal?

**12.** Apa yang dimaksud prasangka angka? Berikan satu contoh di laboratorium dan cara mencegahnya.

**13.** Mengapa galat sistematik lebih berbahaya daripada galat acak, padahal galat acak sering tampak lebih "berantakan"?

## Subbab 2.3: Akurasi dan presisi; galat absolut dan relatif

**14.** Larutan yang konsentrasinya sebenarnya 0,1025 M dibakukan dan diperoleh 0,1032 M. Hitung galat absolut, galat relatif dalam persen, dan dalam ppt.

**15.** Bahan acuan bersertifikat 4,60 mg/L nitrat; laboratorium memperoleh 4,52 mg/L. Hitung galat absolut dan relatifnya.

**16.** Dua set data untuk sampel yang sebenarnya 10,00 %: A: 10,08; 10,11; 10,05; 10,09. B: 9,85; 10,32; 10,01; 9,70. Hitung rerata, rentang, dan galat rerata masing-masing. Mana yang lebih akurat dan mana yang lebih presisi?

**17.** Jelaskan beda keterulangan, presisi antara, dan ketertiruan. Mana yang biasanya paling kecil simpangan bakunya?

**18.** Dapatkah rerata sederet pengukuran dekat dengan acuan meski presisinya buruk? Bagaimana menilai keterandalan satu hasil?

**19.** Dua titrasi masing-masing bergalat −0,10 mL. Titrasi pertama memakai 10,00 mL titran, yang kedua 40,00 mL. Hitung galat relatif masing-masing.

## Subbab 2.4: Sumber galat sistematik dan cara mendeteksinya

**20.** [P] Klorida dalam suatu garam ditentukan secara gravimetri dengan empat massa sampel berbeda: 0,1000 g → 17,58 mg Cl; 0,2500 g → 45,12 mg; 0,5000 g → 91,13 mg; 1,0000 g → 183,50 mg. Hitung kadar dari setiap porsi, tentukan garis lurus terbaik, dan jelaskan jenis galatnya serta kadar yang benar.

**21.** Titrasi sampel memerlukan 23,45 mL NaOH 0,1000 M, sedangkan blangko memerlukan 0,15 mL. Hitung mmol analit (reaksi 1 : 1) dengan dan tanpa koreksi blangko. Berapa persen galat bila blangko diabaikan?

**22.** Untuk mendeteksi galat sistematik penentuan kalsium dalam susu bubuk, laboratorium memiliki bahan acuan batuan kapur bersertifikat. Apakah bahan itu cocok? Jelaskan.

**23.** Galat apa yang tidak dapat diungkap oleh blangko pereaksi? Sebutkan dua contoh dan cara lain untuk mengungkapnya.

**24.** Mengapa uji variasi ukuran sampel dapat mendeteksi galat tetap tetapi tidak galat sebanding?

**25.** Sebutkan satu pasangan metode independen untuk menentukan besi dalam bijih, dan jelaskan mengapa keduanya disebut bebas.

**26.** Blangko memberi 0,8 µg dan sampel 1,0 µg. Mengapa hasil bersih 0,2 µg bisa mempunyai ketidakpastian relatif besar? Apakah nilainya dapat ditentukan dari kedua angka ini saja?

## Subbab 2.5: Angka penting dan pembulatan

**27.** Berapa angka penting pada: (a) 0,003 040; (b) 1,200 × 10⁻³; (c) 6000 (tanpa keterangan); (d) pH 12,05; (e) 100,10?

**28.** Hitung dengan angka penting yang benar: (a) 4,184 × 23,7 / 1,0; (b) 106,1 − 0,85 + 2,371; (c) log(6,02 × 10⁻⁴); (d) 10⁻⁷·⁴⁰.

**29.** Larutan mempunyai pH 9,26. Hitung [H⁺] dan [OH⁻] (*K*_w = 1,00 × 10⁻¹⁴) dengan angka penting yang benar.

**30.** Bulatkan ke tiga angka penting dengan aturan pembulatan ke genap: 2,345; 2,355; 0,465 01; 18,25; 7,0451.

**31.** Hitung massa molar Na₂CO₃ dari *A*ᵣ Na 22,990; C 12,011; O 15,999. Berapa angka penting hasilnya?

**32.** Sebanyak 0,2000 g NaCl (*M* = 58,44 g mol⁻¹) dilarutkan dalam labu 100,0 mL. Hitung molaritasnya dengan angka penting yang benar.

**33.** Mengapa 9,8 × 1,05 lebih baik ditulis 10,3 daripada 10, padahal 9,8 hanya mempunyai dua angka penting?

**34.** Mengapa tulisan "500 mL" dalam prosedur ambigu? Tuliskan cara yang tidak ambigu untuk tiga angka penting.

## Subbab 2.6: Rambatan galat

**35.** Massa sampel diperoleh dari penimbangan selisih: botol + sampel 15,2346 g, botol setelah sampel dituang 14,7241 g, masing-masing ±0,0001 g. Hitung massa sampel dan ketidakpastiannya.

**36.** Konsentrasi larutan dihitung dari *c* = *m*/(*MV*) dengan ketidakpastian relatif *m* 0,03 %, *V* 0,08 % (labu takar), dan *M* dapat diabaikan. Berapa ketidakpastian relatif *c*?

**37.** [P] Besi dalam bijih dihitung dari $\%\text{Fe} = 5cVM_\text{Fe}/m \times 100$ dengan *c* = 0,020 00 ± 0,000 04 M (KMnO₄), *V* = 28,40 ± 0,035 mL, *m* = 0,4500 ± 0,000 14 g. Hitung %Fe dan ketidakpastiannya, susun anggaran ketidakpastian, dan sarankan perbaikan yang paling bermanfaat.

**38.** Volume bola dihitung dari diameternya, $V = \pi d^3/6$. Bila *d* = 2,00 ± 0,02 mm, berapa ketidakpastian relatif *V*?

**39.** [P] (a) Larutan model mempunyai pH 7,40 ± 0,02. Hitung [H⁺] dan ketidakpastiannya. (b) Sebaliknya, bila [H⁺] = (4,0 ± 0,2) × 10⁻⁸ M, berapa pH dan ketidakpastiannya?

**40.** Pada titrasi balik, 25,00 ± 0,03 mL HCl 0,1000 ± 0,0002 M ditambahkan, dan sisanya dititrasi dengan 5,20 ± 0,03 mL NaOH 0,1000 ± 0,0002 M. Hitung mmol HCl yang bereaksi dengan analit dan ketidakpastian relatifnya.

**41.** Larutan induk diencerkan tiga kali berturut-turut dengan pipet (ketidakpastian baku relatif 0,20 %) dan labu takar (0,05 %). Abaikan ketidakpastian larutan induk. Hitung ketidakpastian relatif akhir jika kontribusi tiap tahap independen. Bagaimana bila penyimpangan setiap alat berulang identik dan kedua alat saling independen?

**42.** Fraksi *x* = *A*/(*A* + *B*) dengan *A* = 10,0 ± 0,2 dan *B* = 5,0 ± 0,2 (bebas). Hitung *x* dan ketidakpastiannya dengan rumus umum (turunan parsial).

**43.** Seorang analis mengambil sepuluh alikuot dengan satu pipet 25 mL yang tidak dikalibrasi (toleransi ±0,03 mL) dan merata-ratakan hasilnya. Apakah toleransi pipet ikut berkurang dengan faktor √10? Jelaskan.

**44.** Asam klorida pekat mempunyai kerapatan 1,19 ± 0,01 g/mL dan kadar 37,0 ± 0,5 %. Hitung molaritas dan ketidakpastiannya (*M* = 36,46 g mol⁻¹).

## Subbab 2.7: Sebaran normal: rerata, simpangan baku, derajat kebebasan

**45.** Lima pembakuan memberi 0,4312; 0,4298; 0,4325; 0,4307; 0,4319 M. Hitung rerata, *s*, RSD (dalam % dan ppt), dan simpangan baku rerata.

**46.** Kadar protein tiga sampel ditentukan dengan metode yang sama: sampel A: 12,1; 12,4; 12,0. Sampel B: 8,6; 8,3; 8,5; 8,8. Sampel C: 15,2; 15,6. Hitung simpangan baku gabungan dan derajat kebebasannya.

**47.** Suatu metode mempunyai σ = 0,30 mg/L. Berapa persen hasil yang diharapkan berada dalam ±0,50 mg/L dari μ? Berapa persen yang menyimpang lebih dari 0,75 mg/L ke atas?

**48.** Berapa persen hasil berada di antara μ − σ dan μ + 2σ?

**49.** Simpangan baku satu hasil 0,40. Berapa simpangan baku rerata dari 4, 9, dan 25 hasil? Berapa ulangan diperlukan supaya simpangan baku rerata menjadi seperlima simpangan baku satu hasil?

**50.** Delapan penentuan memberi 6,42; 6,38; 6,51; 6,45; 6,40; 6,47; 6,36; 6,44. Perkirakan *s* dengan cepat dari rentang (untuk 8 data, *s* ≈ rentang/2,85), lalu bandingkan dengan *s* yang dihitung.

**51.** Galat sampling sebuah tanah mempunyai σ = 0,8 % dan galat analisisnya σ = 0,3 %. Berapa simpangan baku total? Bila metode analisis diganti dengan yang σ-nya 0,1 %, berapa simpangan baku totalnya? Apa pelajarannya?

**52.** Mengapa jumlah kuadrat simpangan dibagi *N* − 1 untuk menaksir variansi populasi? Mengapa satu data tidak cukup?

## Subbab 2.8: Selang kepercayaan dan t Student

**53.** Empat penentuan nitrogen memberi 12,62; 12,71; 12,58; 12,66 %. Hitung selang kepercayaan 90 %, 95 %, dan 99 %.

**54.** Bila hanya dua data pertama soal sebelumnya (12,62 dan 12,71) yang tersedia, berapa selang kepercayaan 95 %-nya? Mengapa jauh lebih lebar?

**55.** [P] Metode penentuan kadar air mempunyai σ = 0,05 % dari data kendali mutu jangka panjang. (a) Empat ulangan memberi rerata 12,64 %. Hitung selang kepercayaan 95 %. (b) Berapa ulangan diperlukan untuk selang ±0,03 %? (c) Bandingkan dengan (a) bila σ tidak diketahui dan *s* = 0,05 % dari empat data itu sendiri.

**56.** Metode dengan σ = 0,8 mg/kg. Berapa ulangan diperlukan supaya selang kepercayaan rerata ±0,5 mg/kg pada 95 %? Pada 99 %?

**57.** Seorang mahasiswa menulis: "Ada peluang 95 % bahwa kadar sebenarnya berada di antara 12,55 dan 12,73 %." Apa yang kurang tepat dari pernyataan ini, dan bagaimana menyatakannya dengan benar?

**58.** Cari *t* untuk selang kepercayaan 95 % bila *N* = 3, 6, 11, dan 21. Apa yang terjadi bila *N* sangat besar?

**59.** Selang kepercayaan 95 % dari dua laboratorium adalah 5,21 ± 0,08 dan 5,34 ± 0,06. Apakah perbedaannya mungkin nyata? Uji apa yang seharusnya dipakai?

**60.** Mengapa analis yang memiliki data presisi jangka panjang (σ) dapat memberi selang kepercayaan yang lebih sempit dari tiga ulangan daripada analis yang hanya punya tiga ulangan?

## Subbab 2.9: Uji hipotesis: membandingkan dengan nilai acuan (uji t)

**61.** [P] Bahan acuan bersertifikat 2,50 % Cu. Empat ulangan memberi 2,47; 2,53; 2,49; 2,55 %. Apakah metode bias pada 95 %? Apa arti kesimpulanmu?

**62.** Dalam latihan ini batas timbal dalam air 10 µg/L. Lima ulangan sampel memberi 10,6; 11,2; 10,9; 10,4; 11,0 µg/L. Apakah kadar timbal *melebihi* batas pada 95 %? Uji satu sisi atau dua sisi?

**63.** Tablet bertuliskan 500 mg parasetamol. Enam tablet memberi 496; 489; 502; 493; 491; 498 mg. Apakah kandungannya berbeda nyata dari label?

**64.** Bahan acuan bersertifikat 2,50 mg/kg Cd. Tiga ulangan memberi $\bar{x}$ = 2,58 dan *s* = 0,05. Apakah ada bias? Bagaimana bila hasil yang sama diperoleh dari enam ulangan?

**65.** Jelaskan galat jenis I dan jenis II dengan contoh uji timbal dalam air minum. Mana yang lebih merugikan bagi konsumen?

**66.** Dalam latihan pengujian bukti, analis menurunkan α dari 0,05 menjadi 0,01. Apa manfaat dan akibatnya terhadap kemampuan mendeteksi perbedaan?

**67.** "Uji *t* tidak menolak H₀, jadi metode kami terbukti bebas bias." Apa yang salah dari kalimat ini?

## Subbab 2.10: Membandingkan dua rerata dan data berpasangan

**68.** Dua larutan NaOH dibakukan: larutan A: 0,1012; 0,1007; 0,1015; 0,1010 M. Larutan B: 0,1021; 0,1018; 0,1024; 0,1016; 0,1019 M. Periksa dulu dengan uji *F*, lalu tentukan apakah konsentrasinya berbeda nyata.

**69.** [P] Kadar lemak tujuh sampel susu (%) ditentukan dengan metode Gerber dan metode ekstraksi Soxhlet: Gerber 2,15; 3,42; 1,87; 4,06; 2,93; 3,58; 2,41. Soxhlet 2,08; 3,30; 1,85; 3,95; 2,80; 3,52; 2,29. Apakah kedua metode berbeda nyata? Apa yang terjadi bila data diperlakukan sebagai dua kelompok bebas?

**70.** Metode A: $\bar{x}$ = 24,31; *s* = 0,04; *N* = 5. Metode B: $\bar{x}$ = 24,48; *s* = 0,18; *N* = 5. Bolehkah simpangan baku digabung? Uji apa yang dipakai, dan apa kesimpulannya?

**71.** Dua laboratorium menganalisis sampel yang sama: lab 1: $\bar{x}$ = 15,42; *s* = 0,11; *N* = 6. Lab 2: $\bar{x}$ = 15,61; *s* = 0,09; *N* = 6. Apakah hasilnya berbeda nyata?

**72.** Mengapa perbandingan dua metode pada sepuluh sampel yang kadarnya sangat berbeda harus memakai uji *t* berpasangan?

**73.** Dari mana faktor $\sqrt{N_1N_2/(N_1 + N_2)}$ dalam persamaan *t* dua rerata? Turunkan dengan rambatan galat.

**74.** Rayleigh juga dapat membandingkan nitrogen udaranya dengan *satu* nilai nitrogen kimia, misalnya 2,2990 g. Uji apa yang dipakai, dan mengapa uji dua rerata pada Contoh 2.18 lebih tepat?

## Subbab 2.11: Membandingkan presisi: uji F

**75.** Metode A: *s* = 0,0021 (*N* = 7); metode B: *s* = 0,0012 (*N* = 8). Apakah presisinya berbeda nyata (dua sisi, 95 %)? Pakai *F*_kritis(6, 7) = 5,12.

**76.** Alat baru diklaim lebih presisi. Sepuluh ulangan dengan alat lama memberi *s* = 0,85; dengan alat baru *s* = 0,42. Apakah klaim itu didukung data? Pakai *F*_kritis satu sisi (9, 9) = 3,18.

**77.** Set data A (*N* = 5) mempunyai *s* = 0,31 dan set B (*N* = 10) mempunyai *s* = 0,19. Bolehkah keduanya digabung untuk *s*_gab? Pakai *F*_kritis dua sisi (4, 9) = 4,72.

**78.** Dua neraca diuji: A *s* = 0,12 mg, B *s* = 0,08 mg, masing-masing sepuluh kali. Apakah presisinya berbeda nyata (dua sisi)? Pakai *F*_kritis(9, 9) = 4,03.

**79.** Dalam uji *F* dua sisi dengan Tabel F.3, mengapa variansi yang lebih besar boleh ditempatkan di pembilang? Apa yang berubah pada uji satu sisi? Mengapa simpangan baku dua kali lipat belum tentu berbeda nyata?

## Subbab 2.12: Data pencilan: uji Q dan uji Grubbs

**80.** Lima penentuan nitrat dalam air sumur memberi 7,24; 7,31; 7,29; 7,68; 7,27 mg/L. Uji 7,68 dengan uji *Q* dan uji Grubbs.

**81.** [P] Sepuluh penentuan klorida (mg/L): 54,2; 54,6; 54,4; 53,1; 54,8; 54,3; 54,5; 54,7; 54,1; 54,4. Uji data 53,1 dengan uji *Q* dan uji Grubbs, lalu laporkan hasil dengan selang kepercayaan 95 %.

**82.** Empat hasil: 0,512; 0,518; 0,515; 0,535. Bolehkah 0,535 dibuang menurut uji *Q*? Apa yang sebaiknya dilakukan?

**83.** Lima hasil penentuan kalsium (mg/L): 42,1; 42,5; 41,9; 42,3; 43,6. Uji data 43,6 dengan uji *Q* dan uji Grubbs.

**84.** Seorang analis membuang satu pencilan, lalu menguji lagi data yang tersisa dan membuang satu data lagi, dan seterusnya. Apa yang salah?

**85.** Apa yang harus dilakukan pertama kali sebelum menerapkan uji statistik pada data yang tampak menyimpang? Mengapa?

## Subbab 2.13: Melaporkan hasil analisis

**86.** Tulis ulang dengan jumlah angka yang benar: (a) 0,256 438 ± 0,001 82 M; (b) 1534,7 ± 26,3 mg/kg; (c) 7,4196 ± 0,0123; (d) 98,153 ± 0,6 %.

**87.** [P] Enam penentuan kadar asam asetat dalam cuka dengan titrasi NaOH baku dan indikator fenolftalein (% b/v): 18,42; 18,37; 18,45; 18,39; 17,96; 18,44. Catatan laboratorium tidak menyebut masalah apa pun. Susun laporan lengkap dengan memeriksa pencilan lebih dulu.

**88.** Sinyal sampel tidak berbeda dari blangko; batas deteksi metode 0,005 mg/L. Bagaimana melaporkannya? Mengapa "0,000 mg/L" menyesatkan?

**89.** Anggaran ketidakpastian suatu analisis memberi ketidakpastian baku gabungan 0,031 %. Tulis ketidakpastian yang diperluas dengan *k* = 2 untuk hasil 35,24 %.

**90.** Anggaran ketidakpastian meramalkan RSD 0,15 %, tetapi ulangan nyata memberi RSD 0,40 %. Apa artinya, dan apa yang perlu dilakukan?

**91.** Sebutkan lima hal yang harus ada dalam laporan hasil analisis.


# Jawaban

::: {.panjang}
| No. | Jawaban | No. | Jawaban |
|---|---|---|---|
| 1 | (a) melanggar batas (selang 10,5–11,5 di atas 10); (b) belum dapat disimpulkan (selang 8–14 memuat 10) | 47 | 90 %; 0,6 % |
| 2 | ulangan (tidak melihat galat sistematik); rambatan dari setiap langkah (bisa melewatkan sumber yang tak terduga); pembanding luar seperti bahan acuan (mahal, matriks belum tentu sama) | 48 | 81,9 % |
| 3 | galat = hasil − nilai sebenarnya (biasanya tak diketahui); ketidakpastian mencirikan sebaran nilai yang dapat diberikan kepada besaran ukur. Laporkan bersama hasil. Koreksi bias yang diketahui dan perhitungkan ketidakpastian koreksinya | 49 | 0,20; 0,13; 0,080; 25 ulangan |
| 4 | selang tidak bertumpang tindih; keduanya tidak dapat sekaligus mencakup nilai acuan yang sama. Periksa bias, ketidakpastian dan kesetaraan sampel. Fluktuasi acak pun bisa menghasilkan selang yang meleset | 50 | rentang 0,15; *s* ≈ 0,053; *s* hitung 0,049 |
| 5 | satu data tidak memberi informasi sebaran (ν = 0); ketidakpastian harus diambil dari pengalaman metode atau dari anggaran ketidakpastian | 51 | 0,85 %; 0,81 %; perbaikan analisis hampir tidak berarti bila sampling mendominasi |
| 6 | (a) bias tetap (b) acak (c) kasar (d) tetap jika kondisi pencucian dan massa yang larut sama (e) bias sebanding pada hasil berikutnya (f) acak bila waktu pembacaan bebas dari fase kedipan | 52 | simpangan dihitung dari $\bar{x}$ yang dihitung dari data yang sama sehingga cenderung terlalu kecil; hanya *N* − 1 simpangan yang bebas; dengan *N* = 1, ν = 0 |
| 7 | +0,80 %; +0,20 %; +0,10 %; rancang volume titran besar (30–45 mL) atau lakukan koreksi blangko indikator | 53 | 12,64 ± 0,07; ± 0,09; ± 0,16 % |
| 8 | −0,16 %; sistematik sebanding (alat) | 54 | 12,66 ± 0,57 % dengan pembulatan ke genap dari 12,665. Hanya satu derajat bebas sehingga *t* kritis mencapai 12,706 |
| 9 | 300 mg | 55 | (a) 12,64 ± 0,05 %; (b) 11 ulangan; (c) 12,64 ± 0,08 % |
| 10 | sistematik sebanding (metode); galat relatifnya sama berapa pun ukuran sampel | 56 | 10; 17 |
| 11 | 6/16 = 37,5 %; 8/16 = 50 %; 2/16 = 12,5 %; galat kecil paling sering; dengan banyak sumber sebarannya mendekati normal | 57 | kadar sebenarnya tetap, bukan acak; yang benar: 95 % selang yang dibuat dengan prosedur ini memuat nilai sebenarnya |
| 12 | kecenderungan membaca skala ke arah nilai yang diharapkan atau angka bulat; misalnya membaca buret 25,00 padahal 24,98; catat pembacaan sebelum menghitung, minta orang lain membaca | 58 | 4,303; 2,571; 2,228; 2,086; mendekati *z* = 1,96 |
| 13 | galat sistematik tidak berkurang dengan mengulang dan tidak tampak dari sebaran; hasil yang konsisten memberi rasa yakin palsu | 59 | selang 5,13–5,29 dan 5,28–5,40 beririsan pada 5,28–5,29. Perbedaan masih mungkin nyata. Untuk data independen, gunakan uji *t* Welch dengan ukuran sampel dan simpangan baku tiap kelompok. Untuk pasangan, uji selisih tiap pasangan |
| 14 | +0,0007 M; +0,68 %; +6,8 ppt | 60 | dengan σ diketahui dipakai *z* = 1,96 alih-alih *t* = 4,30; ketidakpastian *s* tidak perlu ditebus |
| 15 | −0,08 mg/L; −1,7 % | 61 | $\bar{x}$ = 2,51; *s* = 0,037; *t* = 0,55 < 3,182; tidak ada bias yang terdeteksi (bukan terbukti tidak bias) |
| 16 | A: 10,08; rentang 0,06; galat +0,08; B: 9,97; rentang 0,62; galat −0,03; B lebih akurat (reratanya), A jauh lebih presisi | 62 | satu sisi; $\bar{x}$ = 10,82; *s* = 0,32; *t* = 5,7 > 2,132; melebihi batas |
| 17 | analis/alat/waktu sama; laboratorium sama tetapi hari/analis berbeda; laboratorium berbeda; keterulangan paling kecil | 63 | $\bar{x}$ = 494,8; *s* = 4,8; *t* = 2,64 > 2,571; berbeda nyata (lebih rendah), walaupun hanya 1 % |
| 18 | rerata dapat dekat dengan acuan meski satu hasil sangat tersebar. Nilai kegunaan satu hasil dari ketidakpastiannya dibandingkan dengan tujuan pengukuran | 64 | *t* = 2,77 < 4,303: tidak nyata; dengan *N* = 6, *t* = 3,92 > 2,571: nyata |
| 19 | −1,0 %; −0,25 % | 65 | bila H₀ menyatakan kadar tidak melebihi batas, galat jenis I berarti menyatakan terjadi pelampauan padahal tidak. Galat jenis II berarti gagal mendeteksi pelampauan. Yang kedua lebih merugikan konsumen dalam skenario ini. Gagal menolak H₀ belum membuktikan air aman |
| 20 | 17,58; 18,05; 18,23; 18,35 %; garis 184,4 m − 0,95 mg; galat tetap −0,95 mg (kehilangan); kadar 18,44 % | 66 | pada ukuran sampel dan efek tetap, α lebih kecil mengurangi peluang galat jenis I dan dapat menurunkan daya uji. Tambah data atau perbaiki presisi |
| 21 | 2,330 mmol; tanpa koreksi 2,345 mmol; +0,64 % | 67 | tidak menolak H₀ bukan bukti H₀ benar; mungkin datanya terlalu sedikit atau terlalu tersebar untuk mendeteksi bias |
| 22 | kurang cocok; matriks berbeda (protein, lemak, laktosa lawan mineral), sehingga gangguan dan pelarutannya berbeda; perlu bahan acuan susu atau metode independen | 68 | *F* = 1,22 (tidak nyata); *s*_gab = 0,000 32; *t* = 4,0 > 2,365; berbeda nyata |
| 23 | galat yang hanya muncul bila ada analit atau matriks, misalnya analit yang menguap atau pengganggu dari matriks; blangko matriks, bahan acuan, uji perolehan kembali | 69 | $\bar{d}$ = 0,090; *s*_d = 0,041; *t* = 5,8 > 2,447; berbeda nyata (Gerber lebih tinggi); sebagai dua kelompok *t* = 0,21, tidak terdeteksi |
| 24 | galat tetap menggeser titik potong dari nol; galat sebanding hanya mengubah kemiringan, sehingga garis tetap melalui nol | 70 | *F* = 20,25 > 9,60. Gunakan Welch, *t* = 2,06 dan ν ≈ 4,39. Dengan tabel konservatif ν = 4, nilai kritis 2,776. Perbedaan belum nyata |
| 25 | misalnya titrasi permanganat dan spektrofotometri fenantrolin (atau AAS); prinsip kimia dan sumber galat sistematiknya berbeda | 71 | *F* = 1,49. Dengan asumsi variansi sama, *s* gabungan 0,1005 dan *t* = 3,27 > 2,228. Welch juga memberi perbedaan nyata |
| 26 | variansi selisih dua hasil independen adalah jumlah variansinya. Selisih 0,2 µg membuat ketidakpastian relatif dapat besar. Nilai pastinya memerlukan ketidakpastian kedua pembacaan | 72 | sebaran antarsampel sangat besar dan akan menutupi perbedaan antarmetode; uji berpasangan menghilangkannya dengan memakai selisih per sampel |
| 27 | (a) 4; (b) 4; (c) ambigu, 1 sampai 4; (d) 2; (e) 5 | 73 | ketidakpastian selisih dua rerata $\sqrt{s^2/N_1 + s^2/N_2} = s\sqrt{(N_1 + N_2)/(N_1N_2)}$; *t* = selisih dibagi ketidakpastian itu |
| 28 | (a) 99 (dua angka penting); (b) 107,6; (c) −3,220; (d) 4,0 × 10⁻⁸ | 74 | uji *t* satu rerata; tetapi 2,2990 sendiri adalah rerata dengan ketidakpastian, bukan nilai acuan pasti, sehingga ketidakpastian kedua kelompok harus diperhitungkan |
| 29 | [H⁺] = 5,5 × 10⁻¹⁰ M; [OH⁻] = 1,8 × 10⁻⁵ M | 75 | *F* = 3,06 < 5,12; tidak berbeda nyata |
| 30 | 2,34; 2,36; 0,465; 18,2; 7,05 | 76 | *F* = 4,10 > 3,18; ya, alat baru nyata lebih presisi |
| 31 | 105,988 g mol⁻¹; enam angka penting (tiga desimal) | 77 | *F* = 2,66 < 4,72. Perbedaan belum terdeteksi. Gabungkan hanya jika kondisi pengukuran juga mendukung asumsi variansi sama |
| 32 | 0,034 22 M (empat angka penting) | 78 | *F* = 2,25 < 4,03; tidak berbeda nyata |
| 33 | hasil mentah 10,29. Nilai 10,3 mempertahankan resolusi relatif sekitar 1 % jika satu unit digit terakhir dipakai sebagai patokan. Aturan dua angka penting secara kaku memberi 1,0 × 10¹. Jika ketidakpastian diketahui, gunakan nilainya untuk menentukan pembulatan | 79 | untuk dua sisi dengan Tabel F.3, posisi itu memungkinkan kita memakai batas atas 97,5 % dengan urutan derajat bebas yang sesuai. Pada satu sisi arah H₁ menentukan pembilang. Variansi sampel kecil sangat berfluktuasi |
| 34 | nol di belakang tanpa koma tidak jelas penting atau tidak; tulis 5,00 × 10² mL | 80 | *Q* = 0,84 > 0,710; *G* = 1,77 > 1,715; ditolak oleh keduanya |
| 35 | 0,51050 ± 0,00014 g | 81 | *Q* = 0,59 > 0,466; *G* = 2,54 > 2,290; ditolak; 54,44 ± 0,18 mg/L (*N* = 9) |
| 36 | 0,085 % | 82 | *Q* = 0,74 < 0,829; tidak boleh; tambah ulangan atau laporkan median (0,5165) |
| 37 | 35,24 ± 0,08 %; *c* 71 %, *V* 27 %, *m* 2 % dari variansi; bakukan permanganat lebih teliti | 83 | *Q* = 0,65 < 0,710; *G* = 1,68 < 1,715; tidak ditolak |
| 38 | 3,0 % | 84 | pemilihan dan pengujian berulang dapat menaikkan risiko membuang data yang sah. Tentukan dulu aturan dan metode yang sesuai untuk jumlah pencilan yang dicurigai |
| 39 | (a) (4,0 ± 0,2) × 10⁻⁸ M (4,6 %); (b) 7,40 ± 0,02 | 85 | periksa catatan laboratorium; bila ada sebab teknis, data dibuang karena sebab itu; uji statistik hanya bila tidak ada sebab yang diketahui |
| 40 | 1,9800 ± 0,0066 mmol (0,34 %) | 86 | (a) 0,2564 ± 0,0018 M; (b) 1535 ± 26 mg/kg; (c) 7,420 ± 0,012; (d) 98,2 ± 0,6 % |
| 41 | 0,36 % bila semua kontribusi independen. Jika setiap alat membawa komponen yang sama persis pada ketiga tahap, dan kedua alat saling independen, hasilnya 0,62 % | 87 | 17,96 ditolak (*Q* = 0,84, *G* = 2,01); 18,41 ± 0,04 % b/v (95 %, *N* = 5), RSD 0,18 % |
| 42 | 0,667 ± 0,010 (1,5 %) | 88 | "< 0,005 mg/L"; "0" menyiratkan tidak ada sama sekali, padahal metode tidak dapat melihat di bawah 0,005 mg/L |
| 43 | komponen kalibrasi yang sama pada seluruh alikuot tidak berkurang. Komponen acak independen dapat berkurang. Kalibrasi pipet dan perhitungkan ketidakpastian koreksinya | 89 | 35,24 ± 0,06 % (*k* = 2) |
| 44 | 12,1 ± 0,2 M (1,6 %) | 90 | periksa apakah kondisi dan sumber variasi sebanding, banyaknya ulangan, serta kemungkinan komponen yang terlewat seperti titik akhir atau suhu. RSD sampel juga berfluktuasi |
| 45 | 0,4312 M; 0,0010 M; 0,24 % = 2,4 ppt; 0,000 47 M | 91 | (1) besaran, satuan dan basis (2) nilai terbaik (3) ketidakpastian beserta jenis dan cakupannya (4) jumlah ulangan dan data yang dikeluarkan beserta alasannya (5) metode |
| 46 | 0,22 %; ν = 6 |  |  |
:::


# Pembahasan soal terpilih

**Soal 20.** Kadar dari setiap porsi: $17{,}58/100{,}0 = 17{,}58\,\%$; $45{,}12/250{,}0 = 18{,}05\,\%$; $91{,}13/500{,}0 = 18{,}23\,\%$; $183{,}50/1000{,}0 = 18{,}35\,\%$. Kadar *naik* secara teratur ketika sampel membesar. Garis lurus terbaik melalui massa Cl terhadap massa sampel adalah

$$m_\text{Cl} = 184{,}4\ \text{mg g}^{-1} \times m_\text{sampel} - 0{,}95\ \text{mg}$$

dengan simpangan baku titik potong sekitar 0,10 mg. Titik potongnya negatif dan jelas bukan nol: ada **galat tetap negatif** sekitar 0,95 mg, misalnya AgCl yang larut dalam air pencuci. Kemiringan memberi kadar yang bebas galat tetap: 184,4 mg per g, yaitu **18,44 %**.

*Cara berpikir:* kadar yang berubah *teratur* dengan ukuran sampel adalah sidik jari galat tetap; kadar yang berfluktuasi tanpa pola adalah galat acak. Arah perubahan memberi tanda galatnya: bila kadar naik dengan ukuran sampel, galat tetapnya negatif (sesuatu hilang), dan sebaliknya. Kehilangan 0,95 mg berarti galat −5,4 % pada sampel 0,1 g tetapi hanya −0,5 % pada sampel 1 g. Perbaikannya: pakai sampel besar, cuci dengan larutan elektrolit encer yang mengandung ion senama (Bab 7), atau koreksi dengan titik potong.

**Soal 37.**

$$\%\text{Fe} = \frac{5 \times 0{,}020\,00 \times 28{,}40 \times 55{,}845}{450{,}0} \times 100 = 35{,}24\,\%$$

Ketidakpastian relatif: *c*: $0{,}000\,04/0{,}020\,00 = 0{,}200\,\%$; *V*: $0{,}035/28{,}40 = 0{,}123\,\%$; *m*: $0{,}000\,14/0{,}4500 = 0{,}031\,\%$. Totalnya

$$\sqrt{0{,}200^2 + 0{,}123^2 + 0{,}031^2} = 0{,}237\,\% \quad\Rightarrow\quad u = 0{,}00237 \times 35{,}24 = 0{,}08\,\%\,\text{Fe}$$

Sumbangan pada variansi: konsentrasi permanganat 71 %, volume 27 %, massa 2 %. Hasil: Fe = 35,24 ± 0,08 %.

*Cara berpikir:* yang paling mahal diperbaiki belum tentu yang paling bermanfaat. Di sini konsentrasi titran mendominasi. Membakukan permanganat dengan lebih teliti (lebih banyak ulangan pembakuan, baku primer natrium oksalat yang ditimbang lebih banyak) dapat menurunkan ketidakpastiannya, misalnya menjadi 0,08 %, sehingga total turun menjadi sekitar 0,15 %. Sebaliknya, neraca yang sepuluh kali lebih baik hampir tidak mengubah apa pun, karena sumbangan massa hanya 2 %. Perhatikan juga bahwa ketidakpastian pembakuan masuk ke *setiap* analisis yang memakai titran itu, sehingga untuk analisis tersebut ia bertindak sebagai galat sistematik: mengulang titrasi sampel tidak menguranginya.

**Soal 39.** (a) $[\text{H}^+] = 10^{-7{,}40} = 3{,}98 \times 10^{-8}$ M. Dengan persamaan (2.7): $u/[\text{H}^+] = 2{,}303 \times 0{,}02 = 0{,}046$ (4,6 %), sehingga $u = 0{,}18 \times 10^{-8}$ M. Jadi $[\text{H}^+] = (4{,}0 \pm 0{,}2) \times 10^{-8}$ M.

(b) $\text{pH} = -\log(4{,}0 \times 10^{-8}) = 7{,}398$. Dengan persamaan (2.6): $u_\text{pH} = 0{,}434 \times 0{,}2/4{,}0 = 0{,}022$. Jadi pH = 7,40 ± 0,02.

*Cara berpikir:* kedua bagian adalah satu hubungan yang sama dilihat dari dua arah. Ketidakpastian **absolut** pH sesuai dengan ketidakpastian **relatif** [H⁺], dengan faktor ln 10 = 2,303. Ini bukan kebetulan aljabar: skala logaritma mengubah perkalian menjadi penjumlahan, sehingga persen pada konsentrasi menjadi selisih tetap pada pH. Karena itu pula pH darah dijaga dalam selang yang tampak sempit (7,35–7,45): selisih 0,10 satuan pH berarti [H⁺] berubah sekitar 26 %.

**Soal 55.** (a) Karena σ diketahui dari data jangka panjang, dipakai *z*: $12{,}64 \pm 1{,}96 \times 0{,}05/\sqrt{4} = 12{,}64 \pm 0{,}05\,\%$.

(b) $N = (1{,}96 \times 0{,}05/0{,}03)^2 = 10{,}7$, dibulatkan ke atas menjadi **11** ulangan.

(c) Bila hanya *s* dari empat data itu yang ada: $t = 3{,}182$ (ν = 3), sehingga selangnya $12{,}64 \pm 3{,}182 \times 0{,}05/2 = 12{,}64 \pm 0{,}08\,\%$, sekitar 60 % lebih lebar.

*Cara berpikir:* data yang sama memberi selang yang berbeda bergantung pada apa yang kita ketahui *sebelumnya* tentang metode. Pengetahuan σ dari kartu kendali (subbab 3.12) dibayar dengan kerja rutin bertahun-tahun, tetapi menghemat ulangan pada setiap sampel. Ini juga alasan laboratorium layanan memelihara data kendali mutu: bukan sekadar syarat akreditasi, melainkan sumber informasi untuk setiap hasil yang dilaporkan.

**Soal 61.** $\bar{x} = 2{,}510\,\%$, *s* = 0,037 %, *N* = 4.

$$t = \frac{\lvert 2{,}510 - 2{,}50\rvert}{0{,}037/\sqrt{4}} = 0{,}55 < 3{,}182$$

H₀ tidak ditolak: **tidak terdeteksi bias** pada 95 %.

*Cara berpikir:* kesimpulan yang benar bukan "metode bebas bias", melainkan "data ini tidak cukup untuk mendeteksi bias". Seberapa besar bias yang *dapat* dideteksi? Selang kepercayaan rerata adalah $\pm 3{,}182 \times 0{,}037/2 = \pm 0{,}06\,\%$ Cu, sehingga bias yang lebih kecil daripada sekitar 0,06 % Cu (2,4 % relatif) dapat lolos tanpa terdeteksi. Bila keperluan analisis menuntut galat di bawah 1 %, uji ini belum cukup; perlu lebih banyak ulangan atau metode yang lebih presisi.

**Soal 69.** Selisih (Gerber − Soxhlet): 0,07; 0,12; 0,02; 0,11; 0,13; 0,06; 0,12. $\bar{d}$ = 0,090 %; $s_d$ = 0,041 %; *N* = 7.

$$t = \frac{0{,}090}{0{,}041/\sqrt{7}} = 5{,}8 > t_\text{kritis}(\nu = 6) = 2{,}447$$

Kedua metode **berbeda nyata**; Gerber memberi hasil rata-rata 0,09 satuan persen lebih tinggi. Bila data diperlakukan sebagai dua kelompok bebas, reratanya 2,917 dan 2,827 % dengan simpangan baku masing-masing sekitar 0,8 % (karena kadar lemak susu berbeda-beda), dan *t* hanya 0,21: perbedaan tidak terdeteksi sama sekali.

*Cara berpikir:* tanyakan selalu dari mana variasi datang. Di sini ada dua sumber: perbedaan antarsampel (besar, tidak menarik) dan perbedaan antarmetode (kecil, itulah yang ditanyakan). Rancangan berpasangan menghilangkan sumber pertama sebelum menguji yang kedua. Secara kimia, metode Gerber (pelarutan protein dengan asam sulfat dan pemisahan lemak dengan sentrifugasi) adalah metode cepat yang dikalibrasi secara empiris, sedangkan Soxhlet mengekstraksi lemak dengan pelarut; selisih yang sistematik antara keduanya bukan hal aneh, dan laboratorium perlu menentukan metode mana yang menjadi acuan.

**Soal 81.** Urutkan: 53,1; 54,1; 54,2; 54,3; 54,4; 54,4; 54,5; 54,6; 54,7; 54,8.

*Uji Q:* $Q = (54{,}1 - 53{,}1)/(54{,}8 - 53{,}1) = 1{,}0/1{,}7 = 0{,}59 > 0{,}466$ (*N* = 10). Ditolak.

*Uji Grubbs:* dengan semua data $\bar{x}$ = 54,31 dan *s* = 0,477; $G = (54{,}31 - 53{,}1)/0{,}477 = 2{,}54 > 2{,}290$. Ditolak.

Setelah 53,1 dibuang: $\bar{x}$ = 54,44 mg/L, *s* = 0,23 mg/L, *N* = 9, *t* = 2,306:

$$54{,}44 \pm \frac{2{,}306 \times 0{,}23}{\sqrt{9}} = 54{,}44 \pm 0{,}18\ \text{mg/L}$$

*Cara berpikir:* dengan sepuluh data, gambaran sebarannya cukup jelas, sehingga kedua uji tegas. Bandingkan dengan medianya, 54,4 mg/L: hampir sama dengan rerata setelah pencilan dibuang. Median adalah pemeriksaan yang berguna karena tidak peka terhadap besar penyimpangan satu nilai yang tetap berada di ujung data. Laporan harus menyebut bahwa satu hasil (53,1 mg/L) ditolak dengan uji Grubbs, supaya pembaca dapat menilai sendiri keputusan itu.

**Soal 87.** *Pencilan:* urutan 17,96; 18,37; 18,39; 18,42; 18,44; 18,45. $Q = (18{,}37 - 17{,}96)/(18{,}45 - 17{,}96) = 0{,}84 > 0{,}625$. Dengan semua data $\bar{x}$ = 18,338, *s* = 0,188, $G = (18{,}338 - 17{,}96)/0{,}188 = 2{,}01 > 1{,}887$. Data 17,96 ditolak oleh kedua uji.

*Statistik dari lima data:* $\bar{x}$ = 18,414 %; *s* = 0,034 %; RSD = 0,18 %. Selang 95 %: $2{,}776 \times 0{,}034/\sqrt{5} = 0{,}042$.

*Laporan:* **Asam asetat = 18,41 ± 0,04 % b/v** (rerata ± selang kepercayaan 95 %, *N* = 5; metode titrasi dengan NaOH baku dan indikator fenolftalein; satu hasil, 17,96 %, ditolak dengan uji *Q* dan Grubbs pada 95 %).

*Cara berpikir:* perhatikan betapa besar pengaruh satu pencilan: dengan 17,96, rerata 18,34 dan *s* 0,19; tanpa itu 18,41 dan 0,034. Karena keputusan itu sangat berpengaruh, ia harus diambil dengan aturan yang diumumkan dan dilaporkan terbuka. Langkah berikutnya yang dilakukan analis yang baik: mencari tahu mengapa satu titrasi menghasilkan nilai rendah. Kemungkinan alikuot cuka yang diambil kurang (gelembung di pipet) atau titik akhir dinilai terlalu cepat. Bila sebabnya ditemukan, ia dicatat untuk mencegahnya terulang. Kadar 18,4 % b/v juga perlu diperiksa masuk akal: cuka dapur biasa sekitar 4–25 % asam asetat, jadi ini cuka pekat; cuka makan biasa perlu diencerkan dulu sebelum dikonsumsi.

# Bacaan lanjut

- D. C. Harris dan C. A. Lucy, *Quantitative Chemical Analysis*, ed. 10 (Macmillan, 2020), Bab 3–4: galat eksperimen, rambatan, uji *t*, uji *F*, Grubbs.
- D. A. Skoog, D. M. West, F. J. Holler, dan S. R. Crouch, *Fundamentals of Analytical Chemistry*, ed. 10 (Cengage, 2022), Bab 5–7: galat, statistika, uji hipotesis.
- D. Harvey, *Analytical Chemistry 2.1* (LibreTexts, 2020), Bab 4: evaluasi data analitik; gratis di chem.libretexts.org.
- J. N. Miller dan J. C. Miller, *Statistics and Chemometrics for Analytical Chemistry*, ed. 7 (Pearson, 2018), Bab 1–3: rujukan utama statistika untuk analis.
- EURACHEM/CITAC, *Quantifying Uncertainty in Analytical Measurement*, ed. 3 (2012): pedoman anggaran ketidakpastian; gratis di eurachem.org.
- D. B. Rorabacher, *Analytical Chemistry* 63 (1991) 139–146: nilai kritis uji *Q* yang dipakai di buku ini.
- "Student" (W. S. Gosset), "The probable error of a mean", *Biometrika* 6 (1908) 1–25: makalah asli sebaran *t*.
- Lord Rayleigh, "Argon" (ceramah di Royal Institution, 1895): data nitrogen dan cara berpikirnya, transkripsi di situs *Elements and Atoms* (web.lemoyne.edu/giunta).
