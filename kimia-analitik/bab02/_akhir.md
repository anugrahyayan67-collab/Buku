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

%%SOAL%%

# Jawaban

%%JAWABAN%%

# Pembahasan soal terpilih

**Soal {{tetap}}.** Kadar dari setiap porsi: $17{,}58/100{,}0 = 17{,}58\,\%$; $45{,}12/250{,}0 = 18{,}05\,\%$; $91{,}13/500{,}0 = 18{,}23\,\%$; $183{,}50/1000{,}0 = 18{,}35\,\%$. Kadar *naik* secara teratur ketika sampel membesar. Garis lurus terbaik melalui massa Cl terhadap massa sampel adalah

$$m_\text{Cl} = 184{,}4\ \text{mg g}^{-1} \times m_\text{sampel} - 0{,}95\ \text{mg}$$

dengan simpangan baku titik potong sekitar 0,10 mg. Titik potongnya negatif dan jelas bukan nol: ada **galat tetap negatif** sekitar 0,95 mg, misalnya AgCl yang larut dalam air pencuci. Kemiringan memberi kadar yang bebas galat tetap: 184,4 mg per g, yaitu **18,44 %**.

*Cara berpikir:* kadar yang berubah *teratur* dengan ukuran sampel adalah sidik jari galat tetap; kadar yang berfluktuasi tanpa pola adalah galat acak. Arah perubahan memberi tanda galatnya: bila kadar naik dengan ukuran sampel, galat tetapnya negatif (sesuatu hilang), dan sebaliknya. Kehilangan 0,95 mg berarti galat −5,4 % pada sampel 0,1 g tetapi hanya −0,5 % pada sampel 1 g. Perbaikannya: pakai sampel besar, cuci dengan larutan elektrolit encer yang mengandung ion senama (Bab 7), atau koreksi dengan titik potong.

**Soal {{anggaran}}.**

$$\%\text{Fe} = \frac{5 \times 0{,}020\,00 \times 28{,}40 \times 55{,}845}{450{,}0} \times 100 = 35{,}24\,\%$$

Ketidakpastian relatif: *c*: $0{,}000\,04/0{,}020\,00 = 0{,}200\,\%$; *V*: $0{,}035/28{,}40 = 0{,}123\,\%$; *m*: $0{,}000\,14/0{,}4500 = 0{,}031\,\%$. Totalnya

$$\sqrt{0{,}200^2 + 0{,}123^2 + 0{,}031^2} = 0{,}237\,\% \quad\Rightarrow\quad u = 0{,}00237 \times 35{,}24 = 0{,}08\,\%\,\text{Fe}$$

Sumbangan pada variansi: konsentrasi permanganat 71 %, volume 27 %, massa 2 %. Hasil: Fe = 35,24 ± 0,08 %.

*Cara berpikir:* yang paling mahal diperbaiki belum tentu yang paling bermanfaat. Di sini konsentrasi titran mendominasi. Membakukan permanganat dengan lebih teliti (lebih banyak ulangan pembakuan, baku primer natrium oksalat yang ditimbang lebih banyak) dapat menurunkan ketidakpastiannya, misalnya menjadi 0,08 %, sehingga total turun menjadi sekitar 0,15 %. Sebaliknya, neraca yang sepuluh kali lebih baik hampir tidak mengubah apa pun, karena sumbangan massa hanya 2 %. Perhatikan juga bahwa ketidakpastian pembakuan masuk ke *setiap* analisis yang memakai titran itu, sehingga untuk analisis tersebut ia bertindak sebagai galat sistematik: mengulang titrasi sampel tidak menguranginya.

**Soal {{log}}.** (a) $[\text{H}^+] = 10^{-7{,}40} = 3{,}98 \times 10^{-8}$ M. Dengan persamaan (2.7): $u/[\text{H}^+] = 2{,}303 \times 0{,}02 = 0{,}046$ (4,6 %), sehingga $u = 0{,}18 \times 10^{-8}$ M. Jadi $[\text{H}^+] = (4{,}0 \pm 0{,}2) \times 10^{-8}$ M.

(b) $\text{pH} = -\log(4{,}0 \times 10^{-8}) = 7{,}398$. Dengan persamaan (2.6): $u_\text{pH} = 0{,}434 \times 0{,}2/4{,}0 = 0{,}022$. Jadi pH = 7,40 ± 0,02.

*Cara berpikir:* kedua bagian adalah satu hubungan yang sama dilihat dari dua arah. Ketidakpastian **absolut** pH sesuai dengan ketidakpastian **relatif** [H⁺], dengan faktor ln 10 = 2,303. Ini bukan kebetulan aljabar: skala logaritma mengubah perkalian menjadi penjumlahan, sehingga persen pada konsentrasi menjadi selisih tetap pada pH. Karena itu pula pH darah dijaga dalam selang yang tampak sempit (7,35–7,45): selisih 0,10 satuan pH berarti [H⁺] berubah sekitar 26 %.

**Soal {{ci}}.** (a) Karena σ diketahui dari data jangka panjang, dipakai *z*: $12{,}64 \pm 1{,}96 \times 0{,}05/\sqrt{4} = 12{,}64 \pm 0{,}05\,\%$.

(b) $N = (1{,}96 \times 0{,}05/0{,}03)^2 = 10{,}7$, dibulatkan ke atas menjadi **11** ulangan.

(c) Bila hanya *s* dari empat data itu yang ada: $t = 3{,}182$ (ν = 3), sehingga selangnya $12{,}64 \pm 3{,}182 \times 0{,}05/2 = 12{,}64 \pm 0{,}08\,\%$, sekitar 60 % lebih lebar.

*Cara berpikir:* data yang sama memberi selang yang berbeda bergantung pada apa yang kita ketahui *sebelumnya* tentang metode. Pengetahuan σ dari kartu kendali (subbab 3.12) dibayar dengan kerja rutin bertahun-tahun, tetapi menghemat ulangan pada setiap sampel. Ini juga alasan laboratorium layanan memelihara data kendali mutu: bukan sekadar syarat akreditasi, melainkan sumber informasi untuk setiap hasil yang dilaporkan.

**Soal {{srm}}.** $\bar{x} = 2{,}510\,\%$, *s* = 0,037 %, *N* = 4.

$$t = \frac{\lvert 2{,}510 - 2{,}50\rvert}{0{,}037/\sqrt{4}} = 0{,}55 < 3{,}182$$

H₀ tidak ditolak: **tidak terdeteksi bias** pada 95 %.

*Cara berpikir:* kesimpulan yang benar bukan "metode bebas bias", melainkan "data ini tidak cukup untuk mendeteksi bias". Seberapa besar bias yang *dapat* dideteksi? Selang kepercayaan rerata adalah $\pm 3{,}182 \times 0{,}037/2 = \pm 0{,}06\,\%$ Cu, sehingga bias yang lebih kecil daripada sekitar 0,06 % Cu (2,4 % relatif) dapat lolos tanpa terdeteksi. Bila keperluan analisis menuntut galat di bawah 1 %, uji ini belum cukup; perlu lebih banyak ulangan atau metode yang lebih presisi.

**Soal {{berpasangan}}.** Selisih (Gerber − Soxhlet): 0,07; 0,12; 0,02; 0,11; 0,13; 0,06; 0,12. $\bar{d}$ = 0,090 %; $s_d$ = 0,041 %; *N* = 7.

$$t = \frac{0{,}090}{0{,}041/\sqrt{7}} = 5{,}8 > t_\text{kritis}(\nu = 6) = 2{,}447$$

Kedua metode **berbeda nyata**; Gerber memberi hasil rata-rata 0,09 satuan persen lebih tinggi. Bila data diperlakukan sebagai dua kelompok bebas, reratanya 2,917 dan 2,827 % dengan simpangan baku masing-masing sekitar 0,8 % (karena kadar lemak susu berbeda-beda), dan *t* hanya 0,21: perbedaan tidak terdeteksi sama sekali.

*Cara berpikir:* tanyakan selalu dari mana variasi datang. Di sini ada dua sumber: perbedaan antarsampel (besar, tidak menarik) dan perbedaan antarmetode (kecil, itulah yang ditanyakan). Rancangan berpasangan menghilangkan sumber pertama sebelum menguji yang kedua. Secara kimia, metode Gerber (pelarutan protein dengan asam sulfat dan pemisahan lemak dengan sentrifugasi) adalah metode cepat yang dikalibrasi secara empiris, sedangkan Soxhlet mengekstraksi lemak dengan pelarut; selisih yang sistematik antara keduanya bukan hal aneh, dan laboratorium perlu menentukan metode mana yang menjadi acuan.

**Soal {{pencilan}}.** Urutkan: 53,1; 54,1; 54,2; 54,3; 54,4; 54,4; 54,5; 54,6; 54,7; 54,8.

*Uji Q:* $Q = (54{,}1 - 53{,}1)/(54{,}8 - 53{,}1) = 1{,}0/1{,}7 = 0{,}59 > 0{,}466$ (*N* = 10). Ditolak.

*Uji Grubbs:* dengan semua data $\bar{x}$ = 54,31 dan *s* = 0,477; $G = (54{,}31 - 53{,}1)/0{,}477 = 2{,}54 > 2{,}290$. Ditolak.

Setelah 53,1 dibuang: $\bar{x}$ = 54,44 mg/L, *s* = 0,23 mg/L, *N* = 9, *t* = 2,306:

$$54{,}44 \pm \frac{2{,}306 \times 0{,}23}{\sqrt{9}} = 54{,}44 \pm 0{,}18\ \text{mg/L}$$

*Cara berpikir:* dengan sepuluh data, gambaran sebarannya cukup jelas, sehingga kedua uji tegas. Bandingkan dengan medianya, 54,4 mg/L: hampir sama dengan rerata setelah pencilan dibuang. Median adalah pemeriksaan yang berguna karena tidak peka terhadap besar penyimpangan satu nilai yang tetap berada di ujung data. Laporan harus menyebut bahwa satu hasil (53,1 mg/L) ditolak dengan uji Grubbs, supaya pembaca dapat menilai sendiri keputusan itu.

**Soal {{laporan}}.** *Pencilan:* urutan 17,96; 18,37; 18,39; 18,42; 18,44; 18,45. $Q = (18{,}37 - 17{,}96)/(18{,}45 - 17{,}96) = 0{,}84 > 0{,}625$. Dengan semua data $\bar{x}$ = 18,338, *s* = 0,188, $G = (18{,}338 - 17{,}96)/0{,}188 = 2{,}01 > 1{,}887$. Data 17,96 ditolak oleh kedua uji.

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
