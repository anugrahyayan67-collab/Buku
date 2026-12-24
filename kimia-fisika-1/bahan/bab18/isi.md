<!-- PEMBUKA Bab 15 Edisi 1 -->
# Bab 15 Termodinamika Permukaan

Seekor serangga anggang-anggang berdiri di atas permukaan kolam tanpa tenggelam, padahal tubuhnya lebih rapat daripada air. Setetes air di atas daun talas membulat seperti mutiara, sedangkan di atas kaca yang bersih ia melebar menjadi lapisan tipis. Air naik sendiri di dalam pipa kaca sempit, melawan gravitasi. Awan tidak terbentuk di udara yang sangat bersih walaupun uap airnya sudah jenuh, tetapi langsung terbentuk begitu ada debu. Dan sedikit sabun membuat air dapat membasahi kain berminyak yang tadinya menolaknya.

Semua gejala ini mempunyai satu sebab: molekul di **permukaan** suatu fase berbeda dari molekul di dalamnya. Di dalam cairan, setiap molekul ditarik oleh tetangga ke segala arah sama kuat. Di permukaan, tetangga di satu sisi hilang, sehingga molekul permukaan mempunyai energi lebih tinggi. Membuat permukaan baru berarti membayar energi itu, dan karena itu setiap sistem cenderung memperkecil luas permukaannya. Selama ini kita mengabaikan sumbangan permukaan, dan untuk satu liter air di dalam gelas, pengabaian itu memang sah: dari sekitar $3 \times 10^{25}$ molekul, hanya sekitar $10^{19}$ yang berada di permukaan. Tetapi bila zat dipecah menjadi tetes, butir, atau pori berukuran nanometer, fraksi molekul permukaan menjadi besar, dan termodinamika permukaan menentukan segalanya.

Bab terakhir ini membawa alat yang sudah kita bangun, energi Gibbs, potensial kimia, dan kesetimbangan fase, ke sistem yang permukaannya penting. Subbab 15.1 mendefinisikan **tegangan permukaan** sebagai energi Gibbs per satuan luas. Subbab 15.2 dan 15.3 menunjukkan bahwa permukaan melengkung menimbulkan beda tekanan (persamaan Young–Laplace), yang menjelaskan kapilaritas dan sudut kontak. Subbab 15.4 dan 15.5 menunjukkan bahwa tekanan tambahan itu mengubah potensial kimia, sehingga tetes kecil lebih mudah menguap (persamaan Kelvin), dan bahwa fase baru sulit lahir (nukleasi). Subbab 15.6 dan 15.7 membahas zat yang berkumpul di permukaan larutan: persamaan adsorpsi Gibbs, surfaktan, dan misel. Subbab 15.8 dan 15.9 membahas gas yang menempel pada permukaan padatan: isoterm Langmuir dan BET, dasar katalisis heterogen dan pengukuran luas permukaan.

::: {.strategi}
**Pertanyaan pembuka**

1. Mengapa tetes air berbentuk bola?
2. Mengapa tekanan di dalam gelembung kecil lebih besar daripada di dalam gelembung besar?
3. Mengapa air naik di pipa kapiler kaca, sedangkan raksa turun?
4. Mengapa tetes kecil menguap lebih cepat daripada tetes besar, dan mengapa awan memerlukan debu?
5. Bagaimana sabun bekerja, dan mengapa ada konsentrasi tertentu ketika tiba-tiba terbentuk misel?
6. Bagaimana luas permukaan satu gram arang aktif dapat diukur dengan gas nitrogen?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Menafsirkan tegangan permukaan sebagai energi Gibbs permukaan dan menghitung entropi serta entalpi permukaan dari ketergantungannya pada suhu.
2. Menurunkan dan memakai persamaan Young–Laplace untuk tetes, gelembung, dan alveolus.
3. Memakai persamaan Young untuk sudut kontak dan menghitung kenaikan kapiler.
4. Menurunkan dan memakai persamaan Kelvin untuk tetes, pori, dan kristal kecil.
5. Menghitung jari-jari kritis dan penghalang energi nukleasi homogen.
6. Memakai persamaan adsorpsi Gibbs untuk menghitung kelebihan permukaan dan luas per molekul.
7. Menjelaskan pembentukan misel dan menghitung energi Gibbs misellisasi dari CMC.
8. Memakai isoterm Langmuir dan BET untuk menganalisis data adsorpsi dan menghitung luas permukaan.
:::

::: {.mat}
**Prasyarat**

Dari Bab 7: energi Gibbs, kerja bukan-ekspansi, dan $(\partial G/\partial p)_T = V$. Dari Bab 8: kesetimbangan fase, persamaan Clapeyron dan Clausius–Clapeyron, keadaan lewat jenuh dan lewat dingin. Dari Bab 9: potensial kimia dan persamaan Gibbs–Duhem. Dari Bab 10: aktivitas larutan encer. Dari Bab 12: tetapan kesetimbangan dan van 't Hoff. Dari Bab 14: sebaran Boltzmann (untuk memahami laju nukleasi). Dari matematika: luas dan volume bola, turunan.
:::


## 15.1 Tegangan permukaan dan energi permukaan

Gambar 15.1 memperlihatkan sumber semua gejala permukaan. Molekul di dalam cairan dikelilingi tetangga di segala arah, sehingga tarikan dari semua arah saling meniadakan. Molekul di permukaan kehilangan tetangga di sisi atas; tarikan bersihnya mengarah ke dalam, dan energinya lebih tinggi daripada molekul di dalam karena sebagian ikatannya hilang. Untuk memindahkan molekul dari dalam ke permukaan, yaitu untuk memperluas permukaan, kita harus melakukan kerja.

![Gambar 15.1 Molekul di dalam cairan ditarik sama kuat ke segala arah; molekul di permukaan kehilangan tetangga di sisi atas, sehingga tarikan bersihnya mengarah ke dalam dan energinya lebih tinggi.](fig/b15-molekul.png){width=70%}

### Definisi termodinamika

Kerja yang diperlukan untuk memperluas permukaan sebesar *dA* sebanding dengan *dA*. Tetapan perbandingannya adalah **tegangan permukaan** γ: $dw = \gamma\,dA$. Ini adalah kerja bukan-ekspansi, dan menurut subbab 7.4, kerja bukan-ekspansi reversibel pada suhu dan tekanan tetap sama dengan perubahan energi Gibbs. Persamaan fundamental untuk sistem yang luas permukaannya dapat berubah menjadi $dG = -S\,dT + V\,dp + \gamma\,dA$, sehingga

::: {.inti}
$$
\gamma = \left(\frac{\partial G}{\partial A}\right)_{T,p,n} . \qquad \text{(15.1)}
$$

Tegangan permukaan adalah energi Gibbs per satuan luas permukaan, dengan satuan J m⁻² = N m⁻¹ (biasanya dinyatakan dalam mN m⁻¹ atau mJ m⁻²).
:::

Karena γ positif, energi Gibbs turun bila luas permukaan berkurang, dan setiap cairan yang bebas akan mengambil bentuk dengan luas permukaan terkecil untuk volumenya: bola. Inilah sebabnya tetes air, gelembung sabun, dan tetes hujan kecil berbentuk bola; gravitasi hanya memipihkan tetes yang besar.

Satuan N m⁻¹ memberi tafsiran kedua: γ adalah **gaya per satuan panjang** yang bekerja sepanjang tepi permukaan, seolah-olah permukaan adalah selaput tegang. Kedua tafsiran setara, karena menarik tepi sepanjang *l* sejauh *dx* memperluas permukaan sebesar *l dx* dan memerlukan kerja *γl dx*.

![Gambar 15.2 Kiri: tegangan permukaan air terhadap suhu; γ turun hampir lurus, dengan kemiringan sekitar −0,17 mN m⁻¹ K⁻¹. Kanan: tegangan permukaan beberapa cairan. Air dan gliserol, dengan ikatan hidrogen yang kuat, mempunyai γ besar; hidrokarbon kecil; raksa, dengan ikatan logam, jauh lebih besar lagi.](fig/b15-gamma.png){width=94%}

Gambar 15.2 memperlihatkan bahwa γ mencerminkan kekuatan gaya antarmolekul. Heksana, yang molekulnya hanya terikat oleh gaya London, mempunyai γ = 17,9 mN m⁻¹; air, dengan jaringan ikatan hidrogen, 72,0 mN m⁻¹; raksa, dengan ikatan logam, 485 mN m⁻¹. Tegangan permukaan selalu turun bila suhu naik, dan menjadi nol di titik kritis, tempat cairan dan uap tidak dapat dibedakan lagi (subbab 8.7).

### Entropi dan entalpi permukaan

Karena γ adalah energi Gibbs per luas, turunannya terhadap suhu adalah entropi per luas, persis seperti $(\partial G/\partial T)_p = -S$ (subbab 7.7):

$$
s^\sigma = -\left(\frac{\partial\gamma}{\partial T}\right)_p , \qquad h^\sigma = \gamma + Ts^\sigma = \gamma - T\left(\frac{\partial\gamma}{\partial T}\right)_p . \qquad \text{(15.2)}
$$

Lambang σ menandai besaran per satuan luas permukaan. Karena γ turun dengan suhu, entropi permukaan positif: molekul di permukaan lebih bebas bergerak daripada di dalam.

::: {.contoh}
**Contoh 15.1 · Energi untuk memecah air menjadi kabut**

(a) Hitung kerja minimum untuk memecah 1,00 mL air menjadi tetes berdiameter 1,0 µm pada 25 °C (γ = 72,0 mN m⁻¹). Bandingkan dengan kalor untuk memanaskan air itu 0,1 K. (b) Dari data Gambar 15.2 (γ = 72,75 mN m⁻¹ pada 20 °C dan 67,94 mN m⁻¹ pada 50 °C), hitung entropi dan entalpi permukaan air pada 25 °C.

**Penyelesaian.** (a) Untuk *N* tetes berjari-jari *r*, volume total $V = N\cdot\tfrac43\pi r^3$ dan luas total $A = N\cdot4\pi r^2 = 3V/r$. Dengan $V = 1{,}00 \times 10^{-6}$ m³ dan $r = 0{,}50 \times 10^{-6}$ m, $A = 6{,}0$ m². Luas permukaan awal (beberapa cm²) dapat diabaikan, sehingga $w = \gamma A = (0{,}0720)(6{,}0) = 0{,}43$ J. Memanaskan 1,00 g air 0,1 K memerlukan $(4{,}18)(0{,}1) = 0{,}42$ J.

(b) $(\partial\gamma/\partial T) \approx (67{,}94 - 72{,}75)/30 = -0{,}160$ mN m⁻¹ K⁻¹, sehingga $s^\sigma = 0{,}160$ mJ m⁻² K⁻¹ dan $h^\sigma = 72{,}0 + (298{,}15)(0{,}160) = 119{,}8$ mJ m⁻².

**Memahami hasil.** Satu mililiter air yang dipecah menjadi kabut mempunyai luas permukaan enam meter persegi, sebesar meja makan, tetapi energinya hanya setara pemanasan sepersepuluh derajat: energi permukaan baru berarti untuk partikel yang sangat kecil. Entalpi permukaan dapat ditafsirkan per molekul. Satu molekul air di permukaan menempati sekitar $(V_\text{m}/N_\text{A})^{2/3} = 0{,}097$ nm², sehingga $h^\sigma$ setara dengan 7,0 kJ per mol molekul permukaan, sekitar 16 persen entalpi penguapan (44,0 kJ mol⁻¹). Molekul di permukaan kira-kira kehilangan seperenam ikatannya, cocok dengan gambaran Gambar 15.1.
:::

::: {.contoh}
**Contoh 15.2 · Berapa banyak atom di permukaan nanopartikel?**

Nanopartikel emas berbentuk bola dengan diameter atom sekitar 0,288 nm. Taksir fraksi atom yang berada di lapisan terluar untuk partikel berjari-jari 1, 2, dan 5 nm.

**Penyelesaian.** Atom di lapisan terluar menempati kulit setebal satu diameter atom, *d*. Fraksinya adalah selisih volume bola berjari-jari *r* dan *r* − *d*, dibagi volume bola: $1 - [(r - d)/r]^3$. Untuk *r* = 1 nm: $1 - (0{,}712)^3 = 0{,}64$; *r* = 2 nm: 0,37; *r* = 5 nm: 0,16.

**Memahami hasil.** Pada partikel berjari-jari 1 nm, hampir dua pertiga atom adalah atom permukaan, sehingga sifat partikel itu ditentukan oleh permukaannya: titik leleh emas nano turun ratusan derajat, dan emas yang di keadaan pejal sangat lembam menjadi katalis aktif. Inilah alasan katalis industri dibuat sebagai partikel logam berukuran nanometer di atas penyangga berpori: hampir setiap atom logam yang mahal dapat bekerja.
:::

::: {.kuis}
**Kuis cepat 15.1** Mengapa tetes air yang sangat besar di atas permukaan datar tidak berbentuk bola, sedangkan tetes yang sangat kecil hampir sempurna bulat? Besaran mana yang bersaing?
:::


## 15.2 Persamaan Young–Laplace

Gelembung sabun yang ditiup di ujung pipa akan mengempis sendiri bila ujung pipa dibuka: udara di dalamnya bertekanan lebih tinggi daripada udara luar. Setiap permukaan melengkung menimbulkan beda tekanan antara sisi cekung dan sisi cembungnya, dan beda tekanan itu dapat dihitung dari tegangan permukaan.

### Penurunan untuk bola

Pandang tetes cairan berjari-jari *r* yang setimbang dengan lingkungannya, dengan tekanan di dalam $p_\text{dalam}$ dan di luar $p_\text{luar}$. Bila jari-jarinya diperbesar sedikit sebesar *dr*, volume bertambah $dV = 4\pi r^2\,dr$ dan luas bertambah $dA = 8\pi r\,dr$. Kerja yang dilakukan oleh beda tekanan untuk mendorong permukaan keluar adalah $(p_\text{dalam} - p_\text{luar})\,dV$, dan kerja yang diperlukan untuk memperluas permukaan adalah $\gamma\,dA$. Pada kesetimbangan keduanya sama:

$$
(p_\text{dalam} - p_\text{luar})\,4\pi r^2\,dr = \gamma\,8\pi r\,dr .
$$

::: {.inti}
$$
\Delta p = p_\text{dalam} - p_\text{luar} = \frac{2\gamma}{r} . \qquad \text{(15.3)}
$$

**Persamaan Young–Laplace** untuk permukaan bola. Tekanan di sisi cekung selalu lebih tinggi. Untuk permukaan sembarang dengan dua jari-jari kelengkungan utama $r_1$ dan $r_2$, $\Delta p = \gamma(1/r_1 + 1/r_2)$; untuk bola $r_1 = r_2 = r$.
:::

Gelembung sabun mempunyai **dua** permukaan, sisi dalam dan sisi luar selaput, sehingga beda tekanannya $4\gamma/r$. Gelembung udara di dalam air hanya mempunyai satu permukaan, sehingga beda tekanannya $2\gamma/r$, sama seperti tetes.

Persamaan (15.3) memuat akibat yang mengejutkan: **makin kecil gelembung, makin besar tekanan di dalamnya**. Bila dua gelembung sabun berbeda ukuran dihubungkan dengan pipa, udara mengalir dari gelembung kecil ke gelembung besar, dan yang kecil mengempis. Gambar 15.3 menunjukkan seberapa cepat Δ*p* naik ketika jari-jari mengecil.

![Gambar 15.3 Beda tekanan di dalam tetes air dan gelembung sabun terhadap jari-jarinya (skala logaritmik ganda). Tetes berjari-jari 1 µm mempunyai tekanan dalam 1,44 bar di atas tekanan luar; pada 10 nm, lebih dari 140 bar.](fig/b15-laplace.png){width=80%}

::: {.contoh}
**Contoh 15.3 · Tetes kabut, gelembung sabun, dan paru-paru**

(a) Hitung beda tekanan di dalam tetes air berjari-jari 1,0 µm (γ = 72,0 mN m⁻¹) dan di dalam gelembung sabun berjari-jari 1,0 cm (γ = 25 mN m⁻¹). (b) Alveolus paru-paru dapat didekati sebagai gelembung berjari-jari 0,10 mm yang dilapisi cairan. Hitung beda tekanan yang diperlukan untuk menjaganya tetap terbuka bila γ cairan itu 70 mN m⁻¹, dan bila surfaktan paru-paru menurunkannya menjadi 25 mN m⁻¹.

**Penyelesaian.** (a) Tetes: $\Delta p = 2(0{,}0720)/(1{,}0 \times 10^{-6}) = 1{,}44 \times 10^5$ Pa = 1,44 bar. Gelembung sabun: $\Delta p = 4(0{,}025)/(0{,}010) = 10$ Pa.

(b) Lapisan cairan alveolus adalah satu permukaan: $\Delta p = 2(0{,}070)/(1{,}0 \times 10^{-4}) = 1400$ Pa tanpa surfaktan, dan $2(0{,}025)/(1{,}0 \times 10^{-4}) = 500$ Pa dengan surfaktan.

**Memahami hasil.** Gelembung sabun hanya bertekanan sepersepuluh ribu atmosfer lebih tinggi daripada udara luar, cukup untuk dikempiskan dengan meniup pelan. Tetes kabut kecil, sebaliknya, ditekan oleh permukaannya sendiri dengan tekanan satu atmosfer tambahan; akibat tekanan ini pada tekanan uap dibahas di subbab 15.4. Untuk paru-paru, 1400 Pa setara dengan kolom air 14 cm, tekanan yang terlalu besar untuk otot pernapasan bila harus dilawan pada setiap tarikan napas. Bayi yang lahir terlalu dini belum menghasilkan cukup surfaktan paru-paru (campuran fosfolipid dan protein), sehingga alveolusnya cenderung mengempis; pengobatan dengan surfaktan buatan adalah terapan langsung persamaan Young–Laplace.
:::

::: {.contoh}
**Contoh 15.4 · Gelembung kecil mengempis ke gelembung besar**

Dua gelembung sabun (γ = 25 mN m⁻¹) berjari-jari 1,0 cm dan 3,0 cm dihubungkan dengan pipa. Hitung beda tekanan di dalam masing-masing, dan jelaskan arah aliran udara.

**Penyelesaian.** Gelembung 1,0 cm: $\Delta p = 4(0{,}025)/(0{,}010) = 10$ Pa. Gelembung 3,0 cm: $4(0{,}025)/(0{,}030) = 3{,}3$ Pa. Udara mengalir dari tekanan tinggi ke rendah, yaitu dari gelembung kecil ke gelembung besar.

**Memahami hasil.** Ketika gelembung kecil mengecil, tekanannya naik lagi, sehingga prosesnya mempercepat diri sampai gelembung kecil tinggal tudung di ujung pipa. Ketidakstabilan yang sama terjadi pada busa: gelembung kecil menyusut dan gelembung besar tumbuh karena gas berdifusi melewati selaput, sehingga busa bir dan busa sabun lambat laun menjadi kasar. Surfaktan dan protein yang membuat selaput lebih kaku memperlambat proses ini.
:::

::: {.kuis}
**Kuis cepat 15.2** Dua gelembung sabun berjari-jari 1 cm dan 3 cm dihubungkan dengan pipa. Ke mana udara mengalir, dan kapan aliran berhenti?
:::


## 15.3 Kapilaritas dan sudut kontak

Ketika cairan menyentuh padatan, ada tiga antarmuka yang bertemu: padat–uap, padat–cair, dan cair–uap, masing-masing dengan tegangan antarmukanya sendiri. Keseimbangan ketiganya menentukan apakah cairan **membasahi** padatan (melebar) atau **tidak membasahi** (membentuk butir).

### Persamaan Young

Di garis tempat ketiga fase bertemu, tegangan antarmuka bekerja sebagai gaya per satuan panjang yang menarik garis itu ke tiga arah. Komponen sejajar permukaan padatan harus seimbang. Bila θ adalah **sudut kontak**, yaitu sudut antara permukaan padatan dan permukaan cairan, diukur menembus cairan,

::: {.inti}
$$
\gamma_\text{sv} = \gamma_\text{sl} + \gamma_\text{lv}\cos\theta . \qquad \text{(15.4)}
$$

**Persamaan Young.** θ < 90°: cairan membasahi padatan; θ > 90°: tidak membasahi; θ = 0: membasahi sempurna, cairan melebar menjadi lapisan.
:::

![Gambar 15.4 Tetes di atas padatan dengan tiga sudut kontak. Sudut diukur di garis kontak, menembus cairan, antara permukaan padatan dan garis singgung permukaan cairan.](fig/b15-kontak.png){width=92%}

Persamaan Young memuat dua tegangan antarmuka padatan yang sukar diukur, tetapi selisihnya dapat diukur lewat θ. Besaran yang berguna adalah **kerja adhesi**, kerja untuk memisahkan satu satuan luas antarmuka padat–cair menjadi permukaan padat dan permukaan cair: $W_\text{adh} = \gamma_\text{sv} + \gamma_\text{lv} - \gamma_\text{sl} = \gamma_\text{lv}(1 + \cos\theta)$. Bandingkan dengan **kerja kohesi** cairan, $W_\text{koh} = 2\gamma_\text{lv}$: cairan membasahi sempurna bila adhesinya ke padatan sekuat atau lebih kuat daripada kohesinya sendiri.

Gambar 15.4 (kanan) menjelaskan daun talas. Permukaannya berlilin dan kasar pada skala mikrometer, sehingga sudut kontak air sangat besar, mendekati 160°; tetes air menggelinding dan membawa debu. Kaca yang bersih, dengan gugus Si–OH yang membentuk ikatan hidrogen dengan air, memberi θ hampir nol.

### Kenaikan kapiler

Di dalam pipa sempit berjari-jari *r*, permukaan cairan yang membasahi melengkung cekung ke atas (meniskus), dengan jari-jari kelengkungan $r/\cos\theta$. Menurut Young–Laplace, tekanan di bawah meniskus lebih rendah daripada tekanan udara sebesar $2\gamma\cos\theta/r$. Cairan terdorong naik sampai berat kolomnya mengimbangi selisih tekanan itu: $\rho gh = 2\gamma\cos\theta/r$.

::: {.inti}
$$
h = \frac{2\gamma\cos\theta}{\rho gr} . \qquad \text{(15.5)}
$$

Kenaikan kapiler berbanding terbalik dengan jari-jari pipa. Bila θ > 90°, cos θ negatif dan cairan turun di dalam pipa.
:::

![Gambar 15.5 Kenaikan kapiler air di dalam pipa kaca (kiri) dan penurunan raksa (kanan). Air membasahi kaca dan membentuk meniskus cekung; raksa tidak membasahi kaca dan membentuk meniskus cembung. Pada pipa yang lebih sempit, efeknya lebih besar.](fig/b15-kapiler.png){width=86%}

::: {.contoh}
**Contoh 15.5 · Air di pipa kapiler dan di batang pohon**

(a) Hitung kenaikan air (γ = 72,0 mN m⁻¹, ρ = 997 kg m⁻³, θ = 0) di dalam pipa kaca berjari-jari 0,10 mm. (b) Pembuluh xilem tumbuhan berjari-jari sekitar 20 µm. Seberapa tinggi air dapat naik di dalamnya hanya karena kapilaritas? (c) Hitung penurunan raksa (γ = 485 mN m⁻¹, ρ = 13 534 kg m⁻³, θ = 140°) di dalam pipa berjari-jari 0,50 mm.

**Penyelesaian.** (a) $h = 2(0{,}0720)/[(997)(9{,}81)(1{,}0 \times 10^{-4})] = 0{,}147$ m = 14,7 cm.

(b) Dengan *r* = 20 µm: *h* = 0,74 m.

(c) $h = 2(0{,}485)\cos140°/[(13\,534)(9{,}81)(5{,}0 \times 10^{-4})] = -0{,}0112$ m: raksa turun 11 mm.

**Memahami hasil.** Kapilaritas menjelaskan mengapa kertas tisu, kain, dan tanah menyerap air, tetapi tidak cukup untuk mengangkat air ke puncak pohon setinggi 50 m. Tumbuhan memakai mekanisme lain: penguapan dari daun menarik kolom air yang tidak putus di dalam xilem, sehingga air di dalam pembuluh berada di bawah tekanan negatif (tegangan), dan kohesi air yang besar, cerminan γ yang besar, mencegah kolomnya putus. Penurunan raksa adalah alasan pembacaan barometer raksa harus dikoreksi untuk pipa yang sempit, dan alasan pipa barometer dibuat cukup lebar.
:::

::: {.contoh}
**Contoh 15.6 · Sudut kontak dari kenaikan kapiler**

Air naik 1,5 cm di dalam pipa plastik berjari-jari 0,40 mm pada 25 °C. Hitung sudut kontak air pada plastik itu dan kerja adhesinya.

**Penyelesaian.** Dari (15.5): $\cos\theta = \rho ghr/2\gamma = (997)(9{,}81)(0{,}015)(4{,}0 \times 10^{-4})/[2(0{,}0720)] = 0{,}41$, sehingga θ = 66°. Kerja adhesi $W_\text{adh} = \gamma(1 + \cos\theta) = (0{,}0720)(1{,}41) = 0{,}101$ J m⁻² = 101 mJ m⁻².

**Memahami hasil.** Kerja adhesi 101 mJ m⁻² lebih kecil daripada kerja kohesi air, 144 mJ m⁻², sehingga air membasahi plastik ini hanya sebagian. Pengukuran kenaikan kapiler adalah salah satu cara paling sederhana untuk mengukur sudut kontak di dalam pipa, tempat tetes tidak dapat dilihat dari samping.
:::

::: {.kuis}
**Kuis cepat 15.3** Etanol (γ = 22,0 mN m⁻¹, ρ = 789 kg m⁻³) membasahi kaca sempurna. Apakah ia naik lebih tinggi atau lebih rendah daripada air di pipa yang sama? Hitung perbandingannya.
:::


## 15.4 Persamaan Kelvin

Tekanan tambahan di dalam tetes kecil tidak hanya mendorong permukaannya; ia juga menaikkan potensial kimia cairan di dalamnya. Dari subbab 7.8, menaikkan tekanan sebesar Δ*p* pada cairan yang hampir tak termampatkan menaikkan potensial kimianya sebesar $V_\text{m}\Delta p$. Untuk tetes berjari-jari *r*, $\Delta p = 2\gamma/r$, sehingga

$$
\mu(\text{tetes}) = \mu(\text{datar}) + \frac{2\gamma V_\text{m}}{r} .
$$

Cairan dengan potensial kimia lebih tinggi lebih "ingin melarikan diri", dan pada kesetimbangan, uap di atasnya harus mempunyai potensial kimia yang sama. Untuk uap ideal, $\mu(g) = \mu^\circ + RT\ln(p/p^\circ)$, sehingga selisih potensial kimia $2\gamma V_\text{m}/r$ harus sama dengan $RT\ln(p/p^*)$, dengan $p^*$ tekanan uap di atas permukaan datar:

::: {.inti}
$$
\ln\frac{p}{p^*} = \frac{2\gamma V_\text{m}}{rRT} . \qquad \text{(15.6)}
$$

**Persamaan Kelvin.** Tekanan uap di atas permukaan cembung (tetes) lebih tinggi daripada di atas permukaan datar; di atas permukaan cekung (meniskus di dalam pori), *r* diberi tanda negatif dan tekanan uapnya lebih rendah.
:::

Gambar 15.6 memperlihatkan bahwa efek ini baru berarti untuk jari-jari di bawah sekitar 100 nm. Untuk tetes air berjari-jari 1 µm, tekanan uapnya hanya 0,1 persen di atas nilai normal; untuk 10 nm, 11 persen; untuk 1 nm (sekitar 140 molekul), hampir tiga kali lipat.

![Gambar 15.6 Perbandingan tekanan uap air pada 25 °C di atas permukaan melengkung terhadap permukaan datar, menurut persamaan Kelvin. Di atas tetes (cembung) tekanan uap naik; di dalam pori (cekung) tekanan uap turun, sehingga uap mengembun di pori sebelum udara jenuh.](fig/b15-kelvin.png){width=80%}

::: {.contoh}
**Contoh 15.7 · Tetes kabut dan pori silika gel**

(a) Hitung $p/p^*$ di atas tetes air berjari-jari 10 nm dan 1,0 nm pada 25 °C (γ = 72,0 mN m⁻¹, $V_\text{m}$ = 18,07 cm³ mol⁻¹). (b) Silika gel mengandung pori berjari-jari sekitar 2 nm. Pada kelembapan relatif berapa air mulai mengembun di dalam pori itu (meniskus cekung berjari-jari 2 nm)? Ulangi untuk pori 5 nm.

**Penyelesaian.** Gugus $2\gamma V_\text{m}/RT = 2(0{,}0720)(18{,}07 \times 10^{-6})/[(8{,}314)(298{,}15)] = 1{,}050 \times 10^{-9}$ m.

(a) *r* = 10 nm: $\ln(p/p^*) = 0{,}105$, $p/p^* = 1{,}11$. *r* = 1,0 nm: $\ln(p/p^*) = 1{,}050$, $p/p^* = 2{,}86$.

(b) Pori 2 nm: $\ln(p/p^*) = -0{,}525$, $p/p^* = 0{,}59$: air mengembun di pori pada kelembapan relatif 59 persen. Pori 5 nm: $p/p^* = 0{,}81$.

**Memahami hasil.** Gejala (b) disebut **kondensasi kapiler**, dan inilah cara silika gel di dalam kemasan menyerap uap air dari udara yang belum jenuh. Gejala yang sama membuat tepung dan gula menggumpal di udara lembap, dan menjadi dasar penentuan sebaran ukuran pori bahan berpori dari isoterm adsorpsi (subbab 15.9). Gejala (a) mempunyai akibat sebaliknya: tetes kecil menguap ke udara yang sudah jenuh bagi tetes besar. Di dalam awan yang berisi tetes beraneka ukuran, tetes besar tumbuh dengan memakan tetes kecil.
:::

Persamaan Kelvin berlaku juga untuk padatan. Kristal kecil mempunyai potensial kimia lebih tinggi daripada kristal besar, sehingga lebih mudah larut: $\ln(s/s_\infty) = 2\gamma_\text{sl}V_\text{m}/(rRT)$ (persamaan Ostwald–Freundlich). Di dalam endapan yang dibiarkan bersama larutannya, kristal kecil perlahan larut dan kristal besar tumbuh. Proses ini, **pematangan Ostwald**, dimanfaatkan dalam analisis gravimetri: endapan "dimatangkan" dengan dipanaskan dalam larutan induknya supaya butirnya membesar dan mudah disaring.

::: {.contoh}
**Contoh 15.8 · Kelarutan kristal kecil**

Endapan suatu garam mempunyai tegangan antarmuka padat–cair 0,12 J m⁻² dan volume molar 52 cm³ mol⁻¹. Hitung perbandingan kelarutan kristal berjari-jari 5 nm dan 50 nm terhadap kristal besar pada 25 °C.

**Penyelesaian.** Dari persamaan Ostwald–Freundlich, $\ln(s/s_\infty) = 2\gamma_\text{sl}V_\text{m}/(rRT)$. Gugus $2\gamma_\text{sl}V_\text{m}/RT = 2(0{,}12)(52 \times 10^{-6})/[(8{,}314)(298{,}15)] = 5{,}03 \times 10^{-9}$ m. Untuk *r* = 5 nm: $s/s_\infty = e^{1{,}007} = 2{,}7$; untuk *r* = 50 nm: $e^{0{,}101} = 1{,}11$.

**Memahami hasil.** Kristal berukuran 5 nm hampir tiga kali lebih larut daripada kristal besar. Larutan yang jenuh terhadap kristal kecil sudah lewat jenuh terhadap kristal besar, sehingga zat berpindah dari yang kecil ke yang besar. Itulah pematangan Ostwald, dan juga alasan zat obat yang sukar larut kadang dibuat sebagai partikel nano: kelarutan dan laju pelarutannya naik.
:::

::: {.kuis}
**Kuis cepat 15.4** Mengapa es krim yang disimpan lama di lemari pembeku menjadi kasar berbutir, walaupun suhunya selalu di bawah titik beku?
:::


## 15.5 Nukleasi

Di Bab 8 kita melihat bahwa air dapat didinginkan sampai jauh di bawah 0 °C tanpa membeku, dan uap dapat dibuat lewat jenuh tanpa mengembun. Persamaan Kelvin menjelaskan mengapa. Fase baru harus lahir sebagai gugus yang sangat kecil, dan gugus kecil mempunyai potensial kimia tinggi karena permukaannya. Pada awalnya, fase baru justru tidak stabil.

### Penghalang energi

Pandang pembentukan tetes cair berjari-jari *r* dari uap lewat jenuh dengan perbandingan lewat jenuh $S = p/p^* > 1$. Energi Gibbs berubah karena dua sebab. Pertama, setiap mol yang berpindah dari uap ke cairan menurunkan energi Gibbs sebesar $RT\ln S$; per satuan volume cairan, ini $\Delta g_V = (RT/V_\text{m})\ln S$. Kedua, permukaan tetes harus dibuat, dengan biaya γ per luas. Jadi

$$
\Delta G(r) = -\tfrac43\pi r^3\,\Delta g_V + 4\pi r^2\gamma . \qquad \text{(15.7)}
$$

Suku permukaan sebanding dengan $r^2$ dan menang untuk *r* kecil; suku volume sebanding dengan $r^3$ dan menang untuk *r* besar. Akibatnya Δ*G*(*r*) mula-mula naik, mencapai puncak, lalu turun (Gambar 15.7). Puncaknya diperoleh dari $d\Delta G/dr = 0$:

::: {.inti}
$$
r^* = \frac{2\gamma}{\Delta g_V} , \qquad \Delta G^* = \frac{16\pi\gamma^3}{3\,\Delta g_V^2} . \qquad \text{(15.8)}
$$

Gugus yang lebih kecil dari **jari-jari kritis** $r^*$ cenderung menguap kembali; gugus yang lebih besar cenderung tumbuh. $\Delta G^*$ adalah **penghalang nukleasi**. Jari-jari kritis tidak lain adalah jari-jari tetes yang setimbang dengan uap ber-*S* itu menurut persamaan Kelvin.
:::

![Gambar 15.7 Energi Gibbs pembentukan tetes air dari uap lewat jenuh pada 20 °C, dalam satuan *kT*, untuk tiga perbandingan lewat jenuh *S*. Titik menandai inti kritis. Makin besar *S*, makin kecil inti kritis dan makin rendah penghalangnya.](fig/b15-nukleasi.png){width=80%}

Gugus-gugus kecil terus terbentuk dan pecah karena fluktuasi termal. Menurut sebaran Boltzmann (subbab 14.9), fraksi gugus yang berhasil mencapai puncak sebanding dengan $e^{-\Delta G^*/kT}$, sehingga laju nukleasi $J = J_0\,e^{-\Delta G^*/kT}$, dengan $J_0$ dalam orde $10^{30}$–$10^{35}$ inti per m³ per detik. Nukleasi menjadi teramati ketika $\Delta G^*$ turun ke sekitar 50–75 *kT*. Karena $\Delta G^* \propto 1/(\ln S)^2$, laju nukleasi berubah sangat tajam dengan *S*: di bawah suatu batas praktis tidak ada nukleasi, di atasnya nukleasi terjadi hampir seketika.

::: {.contoh}
**Contoh 15.9 · Awan tanpa debu dan air yang membeku sendiri**

(a) Untuk uap air pada 20 °C (γ = 72,8 mN m⁻¹, $V_\text{m}$ = 18,07 cm³ mol⁻¹), hitung $r^*$, $\Delta G^*/kT$, dan banyaknya molekul dalam inti kritis bila *S* = 4. (b) Untuk pembekuan air lewat dingin, $\Delta g_V = \Delta_\text{fus}H\,\Delta T/(T_\text{m}V_\text{m})$ dengan $\Delta_\text{fus}H$ = 6,01 kJ mol⁻¹, $V_\text{m}$(es) = 19,65 cm³ mol⁻¹, dan tegangan antarmuka es–air 29 mJ m⁻². Hitung $r^*$ dan $\Delta G^*/kT$ untuk ΔT = 10 K dan 38 K.

**Penyelesaian.** (a) $\Delta g_V = (8{,}314)(293{,}15)\ln4/(18{,}07 \times 10^{-6}) = 1{,}87 \times 10^8$ J m⁻³. Maka $r^* = 2(0{,}0728)/(1{,}87 \times 10^8) = 0{,}78$ nm dan
$$
\Delta G^* = \frac{16\pi(0{,}0728)^3}{3(1{,}87 \times 10^8)^2} = 1{,}85 \times 10^{-19}\ \text{J} = 46\,kT .
$$
Inti kritis bervolume $\tfrac43\pi r^{*3}$ berisi $\tfrac43\pi r^{*3}N_\text{A}/V_\text{m} \approx 66$ molekul.

(b) ΔT = 10 K: $\Delta g_V = (6010)(10)/[(273{,}15)(19{,}65 \times 10^{-6})] = 1{,}12 \times 10^7$ J m⁻³, $r^* = 5{,}2$ nm, $\Delta G^* = 897\,kT$. ΔT = 38 K: $\Delta g_V = 4{,}25 \times 10^7$ J m⁻³, $r^* = 1{,}36$ nm, $\Delta G^* = 70\,kT$.

**Memahami hasil.** Pada *S* = 4, penghalangnya 46 *kT*, sehingga udara yang benar-benar bersih harus lewat jenuh sekitar empat kali sebelum tetes terbentuk sendiri; di atmosfer nyata, awan terbentuk pada lewat jenuh kurang dari satu persen karena uap mengembun pada partikel garam, debu, dan jelaga yang sudah ada. Air murni yang didinginkan sepuluh derajat menghadapi penghalang hampir 900 *kT*, dan $e^{-900}$ berarti tidak akan pernah membeku sendiri. Penghalang turun ke sekitar 70 *kT* baru pada −38 °C, dan memang di sekitar suhu itulah tetes air murni di awan tinggi membeku spontan.
:::

### Nukleasi heterogen

Pada kenyataannya, fase baru hampir selalu lahir di atas permukaan yang sudah ada: dinding wadah, debu, atau goresan. Bila cairan yang terbentuk membasahi permukaan itu dengan sudut kontak θ, gugus kritis berbentuk tudung bola yang volumenya lebih kecil, dan penghalangnya berkurang menjadi $\Delta G^*_\text{het} = f(\theta)\,\Delta G^*$, dengan $f(\theta) = (2 + \cos\theta)(1 - \cos\theta)^2/4$. Untuk θ = 60°, *f* = 0,16; untuk θ = 30°, *f* = 0,013. Inilah prinsip penyemaian awan dengan perak iodida, yang kisi kristalnya mirip es sehingga "dibasahi" dengan baik oleh es, dan prinsip batu didih yang mencegah cairan mendidih secara meletup di laboratorium.

::: {.contoh}
**Contoh 15.10 · Penyemaian awan**

Penghalang nukleasi homogen es pada air yang didinginkan 10 K adalah 897 *kT* (Contoh 15.9). Hitung penghalang nukleasi heterogen di atas permukaan dengan sudut kontak 30°, dan bandingkan.

**Penyelesaian.** $f(30°) = (2 + \cos30°)(1 - \cos30°)^2/4 = (2{,}866)(0{,}134)^2/4 = 0{,}0129$. Maka $\Delta G^*_\text{het} = (0{,}0129)(897\,kT) = 11{,}5\,kT$.

**Memahami hasil.** Penghalang turun hampir delapan puluh kali, dari mustahil menjadi mudah dilewati. Kristal perak iodida mempunyai kisi heksagonal dengan jarak antaratom hanya sekitar satu persen berbeda dari es, sehingga es "membasahi" permukaannya dengan sangat baik. Partikel AgI yang ditaburkan ke awan berisi tetes lewat dingin membuat tetes membeku pada −5 sampai −10 °C, bukan −38 °C, dan kristal es yang terbentuk tumbuh menjadi butir hujan atau salju.
:::

::: {.kuis}
**Kuis cepat 15.5** Mengapa gelembung di dalam gelas minuman bersoda selalu muncul dari titik-titik tertentu di dinding gelas, bukan di tengah cairan?
:::


## 15.6 Persamaan adsorpsi Gibbs

Setetes sabun atau alkohol menurunkan tegangan permukaan air dengan tajam, sedangkan garam dapur justru sedikit menaikkannya. Perbedaan ini mencerminkan ke mana zat terlarut pergi: zat yang menurunkan γ berkumpul di permukaan, zat yang menaikkan γ menjauhi permukaan. Gibbs menurunkan hubungan kuantitatif di antara keduanya pada 1878, dan hubungan itu memungkinkan kita "menimbang" lapisan setebal satu molekul hanya dengan mengukur tegangan permukaan.

### Kelebihan permukaan

Di dekat permukaan larutan, konsentrasi zat terlarut berubah dalam lapisan setebal beberapa molekul. Gibbs menghindari pertanyaan "di mana tepatnya permukaan itu" dengan membayangkan **bidang pembagi** khayal, lalu menghitung berapa banyak zat terlarut yang **berlebih** dibandingkan bila kedua fase homogen sampai tepat di bidang itu. **Kelebihan permukaan** $\Gamma_\text{B} = n_\text{B}^\sigma/A$ adalah banyaknya mol berlebih per satuan luas. Bidang pembagi dipilih sehingga kelebihan pelarut nol; dengan pilihan itu, $\Gamma_\text{B}$ positif bila B berkumpul di permukaan dan negatif bila B menjauhinya.

### Penurunan

Untuk permukaan, analog persamaan Gibbs–Duhem (subbab 9.4) pada suhu tetap adalah $A\,d\gamma + \sum_\text{J} n_\text{J}^\sigma\,d\mu_\text{J} = 0$, atau $d\gamma = -\sum\Gamma_\text{J}\,d\mu_\text{J}$. Dengan kelebihan pelarut nol, hanya zat terlarut yang tersisa: $d\gamma = -\Gamma_\text{B}\,d\mu_\text{B}$. Untuk larutan encer ideal, $d\mu_\text{B} = RT\,d\ln c_\text{B}$, sehingga

::: {.inti}
$$
\Gamma_\text{B} = -\frac{1}{RT}\left(\frac{\partial\gamma}{\partial\ln c_\text{B}}\right)_T = -\frac{c_\text{B}}{RT}\left(\frac{\partial\gamma}{\partial c_\text{B}}\right)_T . \qquad \text{(15.9)}
$$

**Persamaan adsorpsi Gibbs.** Zat yang menurunkan tegangan permukaan ($d\gamma/dc < 0$) berkumpul di permukaan; zat yang menaikkannya terusir dari permukaan. Untuk surfaktan ionik 1:1 tanpa garam tambahan, kation dan anion sama-sama menyumbang pada $d\mu$, sehingga faktor *RT* diganti 2*RT*.
:::

::: {.contoh}
**Contoh 15.11 · Luas yang ditempati satu molekul surfaktan**

(a) Untuk larutan surfaktan nonionik pada 25 °C, kemiringan γ terhadap ln *c* sedikit di bawah CMC adalah −6,0 mN m⁻¹. Hitung kelebihan permukaan dan luas yang ditempati satu molekul. (b) Ulangi untuk natrium dodesil sulfat (SDS), surfaktan ionik 1:1, dengan kemiringan −13,0 mN m⁻¹. (c) Tegangan permukaan larutan NaCl naik sekitar 1,6 mN m⁻¹ per mol L⁻¹. Hitung kelebihan permukaan NaCl pada 1,0 mol L⁻¹ dan tafsirkan.

**Penyelesaian.** (a) $\Gamma = (6{,}0 \times 10^{-3})/[(8{,}314)(298{,}15)] = 2{,}42 \times 10^{-6}$ mol m⁻². Luas per molekul $1/(\Gamma N_\text{A}) = 6{,}9 \times 10^{-19}$ m² = 0,69 nm².

(b) Dengan faktor 2*RT*: $\Gamma = (13{,}0 \times 10^{-3})/[2(8{,}314)(298{,}15)] = 2{,}62 \times 10^{-6}$ mol m⁻², luas per molekul 0,63 nm².

(c) Dengan faktor 2*RT* dan $c\,d\gamma/dc = (1{,}0)(1{,}6 \times 10^{-3})$ N m⁻¹: $\Gamma = -(1{,}6 \times 10^{-3})/[2(8{,}314)(298{,}15)] = -3{,}2 \times 10^{-7}$ mol m⁻². Dibagi konsentrasi 1000 mol m⁻³, ini setara dengan lapisan setebal 0,32 nm yang sama sekali tidak mengandung garam.

**Memahami hasil.** Luas sekitar 0,6–0,7 nm² per molekul adalah luas kepala hidrofilik surfaktan yang tersusun rapat; ekor hidrokarbonnya, yang penampangnya hanya sekitar 0,2 nm², berdiri ke arah udara. Hasil ini diperoleh hanya dari pengukuran tegangan permukaan, tanpa pernah melihat molekulnya, dan cocok dengan pengukuran langsung dengan pemantulan neutron. Untuk garam, ion-ion yang terhidrasi kuat menjauhi permukaan, tempat mereka akan kehilangan sebagian selubung airnya; lapisan teratas air garam setebal kira-kira satu molekul air hampir murni.
:::

::: {.contoh}
**Contoh 15.12 · Dari persamaan Szyszkowski ke lapisan penuh**

Tegangan permukaan larutan encer suatu surfaktan nonionik pada 25 °C mengikuti persamaan empiris Szyszkowski $\gamma = \gamma_0 - a\ln(1 + bc)$ dengan *a* = 10,0 mN m⁻¹ dan *b* = 200 L mol⁻¹. Hitung Γ sebagai fungsi *c*, kelebihan permukaan maksimum, luas per molekul pada lapisan penuh, dan fraksi penutupan pada *c* = 5,0 mmol L⁻¹.

**Penyelesaian.** $\partial\gamma/\partial\ln c = c\,\partial\gamma/\partial c = -abc/(1 + bc)$. Dengan (15.9): $\Gamma = (a/RT)\,bc/(1 + bc)$. Kelebihan maksimum (untuk $bc \gg 1$): $\Gamma_\text{maks} = a/RT = (0{,}0100)/[(8{,}314)(298{,}15)] = 4{,}03 \times 10^{-6}$ mol m⁻², atau 0,41 nm² per molekul. Pada *c* = 5,0 mmol L⁻¹, *bc* = 1,0, sehingga $\Gamma/\Gamma_\text{maks} = 0{,}50$.

**Memahami hasil.** Bentuk $bc/(1 + bc)$ adalah isoterm Langmuir (subbab 15.8) untuk molekul yang menempati tempat-tempat di permukaan larutan. Persamaan empiris Szyszkowski, yang ditemukan dari data pada 1908, ternyata adalah persamaan adsorpsi Gibbs yang digabung dengan isoterm Langmuir. Pada konsentrasi yang hanya beberapa milimolar, permukaan sudah separuh tertutup: surfaktan bekerja pada konsentrasi sangat kecil.
:::

::: {.kuis}
**Kuis cepat 15.6** Etanol menurunkan tegangan permukaan air. Apakah konsentrasi etanol di lapisan permukaan larutan etanol–air lebih tinggi atau lebih rendah daripada di dalam larutan?
:::


## 15.7 Surfaktan dan misel

**Surfaktan** (zat aktif permukaan) adalah molekul yang mempunyai dua bagian dengan sifat bertentangan: **kepala** hidrofilik yang larut dalam air (gugus sulfat, karboksilat, amonium, atau rantai polietilena glikol) dan **ekor** hidrofobik berupa rantai hidrokarbon panjang. Sabun (garam natrium asam lemak), deterjen (SDS), dan fosfolipid membran sel adalah surfaktan.

Ketika surfaktan dilarutkan, molekulnya mula-mula berkumpul di permukaan, dengan ekor menghadap udara, dan tegangan permukaan turun tajam (Gambar 15.8, kiri). Tetapi permukaan hanya dapat menampung satu lapisan. Di atas suatu konsentrasi tertentu, **konsentrasi misel kritis** (CMC), molekul surfaktan berkumpul di dalam larutan membentuk **misel**: gugus berisi 50–100 molekul, dengan ekor di dalam yang terlindung dari air dan kepala di luar yang menghadap air. Penambahan surfaktan lebih lanjut hanya menambah banyaknya misel, sehingga konsentrasi molekul bebas, dan karena itu tegangan permukaan, hampir tidak berubah lagi.

![Gambar 15.8 Kiri: tegangan permukaan larutan SDS terhadap logaritma konsentrasi (model yang disesuaikan dengan data). Di bawah CMC, permukaan makin terisi dan γ turun; di atas CMC, molekul tambahan membentuk misel dan γ hampir tetap. Kanan: misel bola skematis.](fig/b15-misel.png){width=94%}

### Termodinamika misellisasi

Misel dapat dipandang sebagai fase terpisah yang terbentuk ketika konsentrasi molekul bebas mencapai CMC, mirip dengan kelarutan. Potensial kimia surfaktan di dalam misel sama dengan potensial kimia molekul bebas pada CMC, sehingga energi Gibbs standar perpindahan satu mol surfaktan dari larutan ke misel adalah, untuk surfaktan nonionik,

$$
\Delta G^\circ_\text{mis} \approx RT\ln x_\text{CMC} , \qquad \text{(15.10)}
$$

dengan $x_\text{CMC}$ fraksi mol surfaktan pada CMC. Untuk surfaktan ionik, ion lawan yang terikat pada misel menambah suku koreksi, tetapi bentuk (15.10) tetap memberi gambaran yang baik tentang **perbedaan** antara anggota satu deret.

::: {.contoh}
**Contoh 15.13 · Setiap gugus CH₂ menambah dorongan**

CMC natrium alkil sulfat dalam air pada 25 °C: C₁₀ 33 mmol L⁻¹, C₁₂ (SDS) 8,2 mmol L⁻¹, C₁₄ 2,1 mmol L⁻¹. Hitung $RT\ln x_\text{CMC}$ untuk ketiganya, dan sumbangan setiap gugus CH₂.

**Penyelesaian.** Dengan $x_\text{CMC} \approx c_\text{CMC}/(55{,}5\ \text{mol L}^{-1})$ dan *RT* = 2,479 kJ mol⁻¹:

| Surfaktan | C₁₀ | C₁₂ | C₁₄ |
|---|---|---|---|
| $RT\ln x_\text{CMC}$ (kJ mol⁻¹) | −18,4 | −21,9 | −25,2 |

Setiap dua gugus CH₂ menurunkan CMC sekitar empat kali, sehingga setiap gugus CH₂ menyumbang $RT\ln(1/2) = -1{,}7$ kJ mol⁻¹.

**Memahami hasil.** Dorongan pembentukan misel bertambah teratur dengan panjang ekor: setiap gugus CH₂ yang disembunyikan dari air menurunkan energi Gibbs. Pengukuran pada beberapa suhu menunjukkan bahwa dorongan ini terutama **entropi**, bukan entalpi: air di sekitar rantai hidrokarbon membentuk susunan ikatan hidrogen yang lebih teratur, dan ketika rantai bersembunyi di dalam misel, air itu dibebaskan. Inilah **efek hidrofobik**, yang juga melipat protein dan menyusun membran sel. Untuk surfaktan nonionik, yang tidak mempunyai ion lawan, sumbangan per CH₂ lebih besar, sekitar −3 kJ mol⁻¹.
:::

Cara sabun membersihkan kini jelas. Molekul sabun menurunkan tegangan antarmuka air–minyak, sehingga air dapat membasahi kain berminyak. Lemak dan kotoran kemudian terbungkus di dalam inti misel yang hidrofobik dan terbawa air. Karena misel baru terbentuk di atas CMC, deterjen harus dipakai di atas konsentrasi itu, dan menambah lebih banyak lagi hanya sedikit menambah daya bersih.

::: {.contoh}
**Contoh 15.14 · Berapa banyak surfaktan di dalam misel?**

Larutan SDS 0,020 mol L⁻¹ pada 25 °C (CMC 8,2 mmol L⁻¹) berisi misel dengan rata-rata 64 molekul. Hitung konsentrasi misel dan fraksi SDS yang berada di dalam misel.

**Penyelesaian.** Di atas CMC, konsentrasi molekul bebas hampir tetap sama dengan CMC. Sisanya, $0{,}020 - 0{,}0082 = 0{,}0118$ mol L⁻¹, berada di dalam misel. Konsentrasi misel $= 0{,}0118/64 = 1{,}8 \times 10^{-4}$ mol L⁻¹, dan fraksi SDS di dalam misel $0{,}0118/0{,}020 = 0{,}59$.

**Memahami hasil.** Walaupun lebih dari separuh surfaktan berada di dalam misel, banyaknya misel kecil karena setiap misel berisi puluhan molekul. Model "fase terpisah" yang kita pakai, molekul bebas tetap sama dengan CMC, adalah pendekatan; dalam kenyataan konsentrasi molekul bebas masih naik sedikit di atas CMC, sama seperti tegangan permukaan pada Gambar 15.8 yang hampir, tetapi tidak sepenuhnya, datar.
:::

::: {.kuis}
**Kuis cepat 15.7** Mengapa CMC surfaktan ionik turun bila ke dalam larutan ditambahkan NaCl?
:::


## 15.8 Adsorpsi gas pada padatan: isoterm Langmuir

Permukaan padatan juga dapat menarik molekul dari gas atau larutan di sekitarnya; peristiwa ini disebut **adsorpsi** (penempelan di permukaan, berbeda dengan absorpsi, penyerapan ke dalam). Arang aktif menghilangkan bau, silika gel menyerap air, dan hampir semua katalis industri bekerja dengan menjerap pereaksi di permukaan logam atau oksida. Ada dua jenis yang berbeda:

- **Fisisorpsi**: molekul terikat oleh gaya van der Waals; entalpi adsorpsi −5 sampai −40 kJ mol⁻¹, sebanding dengan entalpi pengembunan; dapat membentuk banyak lapisan; mudah dibalik.
- **Kemisorpsi**: molekul membentuk ikatan kimia dengan atom permukaan; entalpi adsorpsi −40 sampai −800 kJ mol⁻¹; hanya satu lapisan; molekul sering terurai (misalnya H₂ menjadi atom H pada platina).

Adsorpsi gas hampir selalu **eksoterm**. Alasannya termodinamika: molekul yang terjerap kehilangan sebagian besar kebebasan geraknya, sehingga $\Delta_\text{ads}S < 0$, dan agar $\Delta_\text{ads}G = \Delta_\text{ads}H - T\Delta_\text{ads}S$ negatif, $\Delta_\text{ads}H$ harus negatif.

### Penurunan isoterm Langmuir

Langmuir (1916) membayangkan permukaan sebagai kumpulan tempat yang setara, masing-masing dapat menampung satu molekul, tanpa interaksi antara molekul terjerap. Misalkan fraksi tempat yang terisi θ. Laju adsorpsi sebanding dengan tekanan gas dan dengan fraksi tempat kosong, $k_\text{a}p(1 - \theta)$; laju desorpsi sebanding dengan fraksi tempat terisi, $k_\text{d}\theta$. Pada kesetimbangan keduanya sama, dan dengan $K = k_\text{a}/k_\text{d}$:

::: {.inti}
$$
\theta = \frac{V}{V_\text{mono}} = \frac{Kp}{1 + Kp} , \qquad \frac{p}{V} = \frac{1}{KV_\text{mono}} + \frac{p}{V_\text{mono}} . \qquad \text{(15.11)}
$$

**Isoterm Langmuir.** θ naik lurus dengan *p* pada tekanan rendah dan mendekati 1 (satu lapisan penuh) pada tekanan tinggi. Bentuk kedua memberi garis lurus *p*/*V* terhadap *p* dengan kemiringan $1/V_\text{mono}$.
:::

*K* adalah tetapan kesetimbangan adsorpsi, dan seperti tetapan kesetimbangan lain ia mengikuti persamaan van 't Hoff (subbab 12.6): $d\ln K/d(1/T) = -\Delta_\text{ads}H/R$. Entalpi yang diperoleh dengan cara ini disebut **entalpi adsorpsi isosterik**.

![Gambar 15.9 Kiri: isoterm Langmuir untuk tiga nilai *K*; titik adalah data Contoh 15.15. Kanan: isoterm BET (*c* = 100), yang terus naik melewati satu lapisan karena molekul menumpuk; titik adalah data Contoh 15.17.](fig/b15-isoterm.png){width=94%}

::: {.contoh}
**Contoh 15.15 · Menganalisis data adsorpsi**

Volume gas (diubah ke STP) yang terjerap pada 1,00 g suatu padatan pada 273 K:

| *p* (kPa) | 1 | 2 | 5 | 10 | 20 | 40 |
|---|---|---|---|---|---|---|
| *V* (cm³) | 0,417 | 0,714 | 1,250 | 1,667 | 2,000 | 2,222 |

(a) Tentukan $V_\text{mono}$ dan *K*. (b) Pada 298 K, *K* = 0,080 kPa⁻¹. Hitung entalpi adsorpsi isosterik dan fraksi permukaan yang tertutup pada 10 kPa untuk kedua suhu.

**Penyelesaian.** (a) Hitung *p*/*V*: 2,40; 2,80; 4,00; 6,00; 10,0; 18,0 kPa cm⁻³. Regresi linear terhadap *p* memberi kemiringan 0,400 cm⁻³ dan titik potong 2,00 kPa cm⁻³. Maka $V_\text{mono} = 1/0{,}400 = 2{,}50$ cm³ dan $K = 0{,}400/2{,}00 = 0{,}200$ kPa⁻¹.

(b) $\Delta_\text{ads}H = R\ln(K_1/K_2)/(1/T_2 - 1/T_1) = (8{,}314)\ln(0{,}200/0{,}080)/(1/298{,}15 - 1/273{,}15) = -24{,}8$ kJ mol⁻¹. Pada 10 kPa: θ(273 K) = 2,00/3,00 = 0,67 dan θ(298 K) = 0,80/1,80 = 0,44.

**Memahami hasil.** Entalpi −25 kJ mol⁻¹ menandakan fisisorpsi. Kenaikan suhu 25 K menurunkan penutupan permukaan dari dua pertiga menjadi kurang dari separuh, sesuai asas Le Chatelier untuk proses eksoterm. Cara inilah yang dipakai dalam **adsorpsi ayunan suhu**: gas dijerap pada suhu rendah lalu dilepas dengan pemanasan, misalnya untuk menangkap CO₂ dari gas buang. Dalam katalisis, penutupan permukaan menentukan laju: bila *Kp* ≫ 1, permukaan jenuh dan laju tidak lagi bergantung pada tekanan, gejala yang akan dibahas di *Kimia Fisika 2*.
:::

::: {.contoh}
**Contoh 15.16 · Dua gas berebut permukaan katalis**

Pada katalis logam, CO terjerap kuat ($K_\text{CO}$ = 2,0 kPa⁻¹) dan H₂ lemah ($K_\text{H}$ = 0,10 kPa⁻¹, anggap tidak terurai). Untuk campuran dengan $p_\text{CO}$ = 1,0 kPa dan $p_{\text{H}_2}$ = 50 kPa, hitung fraksi permukaan yang ditempati masing-masing gas.

**Penyelesaian.** Untuk dua gas yang bersaing memperebutkan tempat yang sama, perluasan isoterm Langmuir memberi $\theta_\text{J} = K_\text{J}p_\text{J}/(1 + K_\text{CO}p_\text{CO} + K_\text{H}p_\text{H})$. Penyebutnya $1 + 2{,}0 + 5{,}0 = 8{,}0$, sehingga $\theta_\text{CO} = 2{,}0/8{,}0 = 0{,}25$, $\theta_\text{H} = 5{,}0/8{,}0 = 0{,}63$, dan tempat kosong 0,12.

**Memahami hasil.** Walaupun tekanan CO hanya 2 persen dari H₂, CO menempati seperempat permukaan karena terikat dua puluh kali lebih kuat. Inilah mekanisme **peracunan katalis**: sedikit CO di dalam hidrogen untuk sel bahan bakar (subbab 13.8) menutupi platina dan menurunkan kinerjanya, sehingga hidrogen untuk sel bahan bakar harus dimurnikan sampai CO di bawah beberapa ppm.
:::

::: {.kuis}
**Kuis cepat 15.8** Pada tekanan berapa separuh permukaan padatan dalam Contoh 15.15 tertutup pada 273 K?
:::


## 15.9 Adsorpsi banyak lapisan dan luas permukaan: isoterm BET

Isoterm Langmuir mengandaikan satu lapisan. Pada fisisorpsi di dekat titik embun gas, molekul terus menumpuk di atas lapisan pertama, karena lapisan kedua dan seterusnya terikat seperti cairan. Brunauer, Emmett, dan Teller (1938) memperluas model Langmuir untuk banyak lapisan, dengan anggapan bahwa lapisan pertama terikat dengan energi $E_1$ dan lapisan-lapisan berikutnya dengan entalpi pengembunan $E_\text{L}$:

::: {.inti}
$$
\frac{V}{V_\text{mono}} = \frac{cx}{(1 - x)(1 - x + cx)} , \qquad \frac{x}{V(1 - x)} = \frac{1}{cV_\text{mono}} + \frac{(c - 1)x}{cV_\text{mono}} , \qquad x = \frac{p}{p^*} . \qquad \text{(15.12)}
$$

**Isoterm BET.** $p^*$ adalah tekanan uap gas yang dijerap pada suhu percobaan, dan $c \approx e^{(E_1 - E_\text{L})/RT}$. Plot $x/[V(1 - x)]$ terhadap *x* lurus untuk *x* sekitar 0,05–0,30.
:::

Gunanya yang terpenting adalah mengukur **luas permukaan**. Dari $V_\text{mono}$, banyaknya molekul dalam satu lapisan diketahui; dikalikan luas penampang satu molekul, hasilnya luas permukaan padatan. Baku industri memakai N₂ pada 77 K (titik didihnya, sehingga $p^*$ = 1 atm) dengan luas penampang 0,162 nm² per molekul.

::: {.contoh}
**Contoh 15.17 · Luas permukaan arang aktif**

Adsorpsi N₂ pada 77 K oleh 1,00 g bahan berpori memberi (volume STP):

| $x = p/p^*$ | 0,05 | 0,10 | 0,15 | 0,20 | 0,25 | 0,30 |
|---|---|---|---|---|---|---|
| *V* (cm³ g⁻¹) | 35,4 | 40,8 | 44,5 | 48,1 | 51,8 | 55,8 |

Tentukan $V_\text{mono}$, *c*, dan luas permukaan spesifik.

**Penyelesaian.** Hitung $y = x/[V(1 - x)]$ untuk setiap titik, lalu regresi linear terhadap *x*. Hasilnya: kemiringan $(c-1)/(cV_\text{mono}) = 0{,}0248$ g cm⁻³ dan titik potong $1/(cV_\text{mono}) = 2{,}48 \times 10^{-4}$ g cm⁻³. Jumlah keduanya $1/V_\text{mono}$, sehingga $V_\text{mono} = 40{,}0$ cm³ g⁻¹ dan $c = 1 + 0{,}0248/2{,}48 \times 10^{-4} \approx 101$. Banyaknya molekul dalam satu lapisan $= (40{,}0/22\,414)(6{,}022 \times 10^{23}) = 1{,}075 \times 10^{21}$, dan luas permukaannya $(1{,}075 \times 10^{21})(0{,}162 \times 10^{-18}\ \text{m}^2) = 174$ m² g⁻¹.

**Memahami hasil.** Satu gram bahan ini mempunyai luas permukaan sekitar dua perlima lapangan basket (28 m × 15 m). Arang aktif yang baik mencapai 500–1500 m² g⁻¹, dan bahan berpori modern seperti kerangka logam–organik (MOF) lebih dari 5000 m² g⁻¹. Nilai *c* ≈ 100 berarti lapisan pertama terikat lebih kuat daripada pengembunan biasa sebesar $RT\ln c = (8{,}314)(77)\ln100 = 2{,}9$ kJ mol⁻¹. Pada *x* di atas sekitar 0,4, gas juga mengembun di dalam pori sempit menurut persamaan Kelvin (subbab 15.4), sehingga bagian isoterm itu memberi sebaran ukuran pori.
:::

::: {.contoh}
**Contoh 15.18 · Metode BET satu titik**

Bila *c* besar, persamaan BET mendekati $V_\text{mono} \approx V(1 - x)$. Pakai titik *x* = 0,20 dari Contoh 15.17 untuk menaksir luas permukaan, dan bandingkan dengan analisis lengkap (174 m² g⁻¹).

**Penyelesaian.** $V_\text{mono} \approx (48{,}1)(1 - 0{,}20) = 38{,}5$ cm³ g⁻¹, sehingga luas permukaan $= (38{,}5/22\,414)(6{,}022 \times 10^{23})(0{,}162 \times 10^{-18}) = 167$ m² g⁻¹.

**Memahami hasil.** Selisihnya hanya 4 persen. Metode satu titik banyak dipakai dalam pengendalian mutu industri karena cepat, tetapi hanya sah bila *c* besar (biasanya di atas 50), seperti pada kebanyakan bahan karbon dan oksida dengan nitrogen.
:::

::: {.kuis}
**Kuis cepat 15.9** Mengapa pengukuran luas permukaan dilakukan dengan N₂ pada 77 K, bukan pada suhu kamar?
:::


## Penutup: satu fungsi, banyak wajah

Kita memulai buku ini dengan molekul gas yang bergerak acak di dalam wadah, dan mengakhirinya dengan molekul di batas antara dua fase: di permukaan tetes, di dinding pori, dan di dalam misel. Di antara keduanya, hampir setiap gejala yang kita bahas dapat ditelusuri ke satu besaran: energi Gibbs, dan turunannya, potensial kimia.

Hukum pertama memberi kita neraca energi: kalor dan kerja tidak hilang. Hukum kedua memberi arah: entropi alam semesta tidak berkurang. Energi Gibbs menggabungkan keduanya menjadi satu kriteria yang hanya memerlukan sifat sistem, dan potensial kimia memecahnya menjadi sumbangan setiap zat. Dari sana muncul semuanya: titik didih yang turun di gunung, es yang mencair ketika ditekan, garam yang menurunkan titik beku, osmosis yang memecah sel darah, distilasi yang memisahkan minyak bumi, kesetimbangan yang memberi makan dunia, dan tegangan sel yang mengukur semuanya dengan sebuah voltmeter. Bab 14 menunjukkan bahwa energi Gibbs itu sendiri dapat dihitung dari tingkat energi molekul, dan bab ini menunjukkan bahwa satu suku tambahan, γ*dA*, cukup untuk menjelaskan tetes, gelembung, kapiler, awan, sabun, dan katalis.

Termodinamika mempunyai satu keterbatasan yang sudah kita temui berulang kali: ia mengatakan ke mana proses **dapat** berjalan, tetapi tidak seberapa cepat. Intan seharusnya berubah menjadi grafit, benzena seharusnya terurai, kayu di udara seharusnya terbakar, dan uap lewat jenuh seharusnya mengembun; semuanya tidak terjadi, atau terjadi lambat, karena **laju**. Subbab 14.9 dan 15.5 baru memberi isyarat: laju ditentukan oleh fraksi molekul yang dapat melewati penghalang energi, ekor sebaran Boltzmann. Pertanyaan tentang laju, tentang mengapa reaksi memerlukan energi aktivasi dan bagaimana katalis di permukaan padatan bekerja, adalah pokok buku berikutnya dalam seri ini: *Kimia Fisika 2: Kinetika Kimia*.

