<!-- PEMBUKA Bab 5 Edisi 1 -->
# Bab 5 Arah Proses, Siklus Carnot, dan Entropi

Letakkan sebutir es batu di atas meja pada siang hari. Dalam beberapa menit ia mencair menjadi genangan air. Tunggulah sehari penuh: genangan itu tidak akan pernah membeku kembali dengan sendirinya, walaupun hukum pertama sama sekali tidak melarangnya. Energi yang diperlukan untuk membekukannya ada di dalam air itu sendiri; cukup bila air itu memberikan sebagian kalornya kepada udara di sekitarnya. Tetapi hal itu tidak pernah terjadi. Kalor mengalir dari udara hangat ke es, tidak pernah sebaliknya.

Di akhir Bab 4 kita menemui teka-teki serupa. Kompres dingin instan bekerja dengan menyerap kalor; kantong penghangat bekerja dengan melepaskan kalor. Keduanya terjadi dengan sendirinya. Jadi kalor yang dilepaskan atau diserap, yaitu tanda Δ*H*, bukanlah penentu arah suatu proses. Lalu apa?

Pertanyaan yang sama dihadapi para insinyur abad ke-19 dalam bentuk yang lebih praktis. Mesin uap mengubah kalor dari pembakaran batu bara menjadi kerja, tetapi selalu membuang sebagian besar kalornya ke sungai atau udara. Bahkan pembangkit listrik tercanggih saat ini hanya mengubah sekitar 40% kalor bahan bakarnya menjadi listrik. Apakah sisa 60% itu terbuang karena mesinnya kurang baik, atau karena alam memang melarang efisiensi yang lebih tinggi?

Ketiga pertanyaan ini dijawab oleh satu hukum, hukum kedua termodinamika, dan satu besaran, **entropi**. Bab ini membangun keduanya selangkah demi selangkah. Kita mulai dari pengamatan sederhana tentang proses spontan dan mesin kalor, menganalisis mesin ideal yang dirancang Sadi Carnot, dan dari analisis itu menemukan entropi sebagai fungsi keadaan baru. Kita akan melihat bahwa entropi semesta selalu bertambah dalam setiap proses spontan, dan akhirnya, mengikuti Ludwig Boltzmann, kita akan menemukan arti entropi di tingkat molekul: entropi adalah ukuran banyaknya cara molekul dapat menyusun dirinya.

::: {.strategi}
**Pertanyaan pembuka**

1. Mengapa kalor selalu mengalir dari benda panas ke benda dingin, tidak pernah sebaliknya?
2. Mengapa tidak ada mesin yang dapat mengubah semua kalor menjadi kerja?
3. Berapa efisiensi tertinggi yang mungkin bagi sebuah mesin kalor, dan apa yang menentukannya?
4. Mengapa kulkas memerlukan listrik untuk memindahkan kalor dari dalam ke luar?
5. Apa yang sebenarnya diukur oleh entropi?
6. Bagaimana suatu proses yang menyerap kalor dapat berlangsung dengan sendirinya?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Mengenali proses spontan dan menjelaskan mengapa hukum pertama tidak dapat menentukan arah proses.
2. Menyatakan hukum kedua menurut Kelvin dan Clausius serta menjelaskan kesetaraan keduanya.
3. Menghitung *q*, *w*, Δ*U*, Δ*H*, dan Δ*S* pada setiap tahap siklus Carnot gas ideal.
4. Menurunkan dan memakai efisiensi Carnot, $\eta = 1 - T_\text{c}/T_\text{h}$.
5. Menghitung koefisien kinerja mesin pendingin dan pompa kalor.
6. Menunjukkan dari siklus Carnot bahwa entropi adalah fungsi keadaan, dan menghitung Δ*S* untuk proses reversibel sederhana.
7. Memakai ketaksamaan Clausius untuk menentukan apakah suatu proses spontan, dengan menghitung perubahan entropi sistem dan lingkungan.
8. Menafsirkan entropi dengan rumus Boltzmann, $S = k\ln W$.
:::

::: {.mat}
**Prasyarat**

Dari Bab 3: kerja dan kalor pada proses isotermal dan adiabatik gas ideal (subbab 3.7–3.8). Dari Bab 4: entalpi dan kalor perubahan fisika (subbab 4.1, 4.4). Dari matematika: logaritma natural dan integral $\int dx/x$.
:::


## 5.1 Proses spontan dan arah perubahan

Di sekitar kita, banyak hal terjadi dengan sendirinya. Gas memenuhi ruang yang tersedia. Teh panas mendingin sampai suhu ruangan. Gula larut dalam kopi. Besi berkarat. Kayu terbakar bila dinyalakan. Proses-proses seperti ini disebut **proses spontan**: proses yang dapat berlangsung tanpa terus-menerus didorong dari luar.

Kata "spontan" dalam termodinamika tidak berarti "cepat". Berkaratnya besi spontan, tetapi berlangsung bertahun-tahun. Intan pada suhu kamar secara spontan cenderung berubah menjadi grafit, tetapi lajunya begitu lambat sehingga intan bertahan miliaran tahun. Termodinamika hanya mengatakan **apakah** suatu proses dapat terjadi dengan sendirinya; **seberapa cepat** ia terjadi adalah urusan kinetika (*Kimia Fisika 2*).

Setiap proses spontan mempunyai kebalikan yang **tidak** spontan. Gas tidak berkumpul sendiri di satu sudut wadah. Teh dingin tidak memanas sendiri dengan menyerap kalor dari udara yang lebih dingin. Gula tidak keluar sendiri dari larutan menjadi kristal di dasar cangkir. Kebalikan-kebalikan ini tidak melanggar hukum pertama: energi tetap kekal dalam semuanya. Hukum pertama mengizinkan kedua arah, tetapi alam hanya memilih satu.

Apa yang membedakan arah yang dipilih alam? Perhatikan pola yang sama di semua contoh itu. Pada gas yang memuai, molekul-molekul menyebar ke ruang yang lebih luas. Pada teh yang mendingin, energi termal teh menyebar ke udara di sekitarnya. Pada gula yang larut, molekul gula menyebar ke seluruh cairan. Proses spontan tampaknya selalu berupa **penyebaran**: materi dan energi menyebar dari keadaan yang terkumpul ke keadaan yang lebih tersebar. Besaran yang akan kita bangun di bab ini, entropi, adalah ukuran kuantitatif dari penyebaran itu.

::: {.contoh}
**Contoh 5.1 · Spontan atau tidak?**

Tentukan arah spontan proses berikut, lalu jelaskan dari sudut penyebaran: (a) campuran gas H₂ dan N₂ di dalam satu labu; (b) sepotong logam panas yang dicelupkan ke dalam air dingin; (c) tetesan tinta di dalam segelas air; (d) air pada −10 °C dan 1 atm.

**Penyelesaian.** (a) Kedua gas bercampur merata; mereka tidak memisah dengan sendirinya. Molekul masing-masing gas menyebar ke seluruh volume labu. (b) Kalor mengalir dari logam ke air sampai suhunya sama; energi termal menyebar dari benda kecil yang panas ke air yang lebih banyak. (c) Tinta menyebar ke seluruh air. (d) Air membeku menjadi es. Kasus ini tampak berlawanan dengan "penyebaran", karena molekul air justru menjadi lebih teratur. Kuncinya: pembekuan melepaskan kalor ke lingkungan, dan kalor itu menyebar di lingkungan.

**Memahami hasil.** Contoh (d) menunjukkan bahwa kita harus selalu memperhitungkan **lingkungan** juga, bukan hanya sistem. Sistem dapat menjadi lebih teratur asalkan lingkungannya menjadi cukup lebih "tersebar". Neraca keduanya akan kita hitung dengan teliti di subbab 5.7.
:::

::: {.terapan}
**Makhluk hidup dan hukum kedua.** Sel hidup membangun protein dan DNA yang sangat teratur dari molekul-molekul kecil yang tersebar. Apakah kehidupan melanggar hukum kedua? Tidak. Organisme adalah sistem terbuka. Ia mengambil makanan (atau cahaya matahari bagi tumbuhan), yang menyimpan energi dalam bentuk yang terkumpul, lalu mengeluarkan kalor, CO₂, dan air, yang jauh lebih tersebar. Kenaikan entropi lingkungan karena kalor dan zat buangan itu selalu lebih besar daripada penurunan entropi di dalam sel. Kita hidup dengan terus-menerus "mengekspor" entropi; berhenti makan berarti berhenti mampu melakukannya.
:::

::: {.kuis}
**Kuis cepat 5.1** Apakah reaksi spontan selalu berlangsung cepat? Berikan satu contoh reaksi spontan yang sangat lambat.
:::


## 5.2 Mesin kalor dan pernyataan hukum kedua

Hukum kedua termodinamika lahir bukan dari laboratorium kimia, melainkan dari ruang mesin. Pada awal abad ke-19, mesin uap telah mengubah dunia, tetapi tidak ada yang mengerti batas kemampuannya. Pertanyaan para insinyur sederhana: berapa banyak kerja yang dapat diperoleh dari sejumlah kalor?

Setiap **mesin kalor** bekerja dalam **siklus**: ia menerima kalor $q_\text{h}$ dari sumber panas bersuhu $T_\text{h}$ (misalnya ketel uap), melakukan kerja, membuang sebagian kalor $q_\text{c}$ ke penampung dingin bersuhu $T_\text{c}$ (misalnya sungai atau udara), lalu kembali ke keadaan awalnya untuk memulai siklus berikutnya. Karena keadaan awal dan akhir siklus sama, $\Delta U = 0$ untuk satu siklus penuh, dan hukum pertama memberi

![Gambar 5.1 Kiri: mesin kalor mengambil kalor dari reservoir panas, mengubah sebagian menjadi kerja, dan membuang sisanya ke reservoir dingin. Kanan: mesin pendingin atau pompa kalor menjalankan siklus terbalik; dengan kerja dari luar, kalor dipindahkan dari reservoir dingin ke reservoir panas (subbab 5.5).](fig/b05-mesin.png){width=86%}

$$
|w| = q_\text{h} - |q_\text{c}| .
$$

Ukuran keberhasilan mesin adalah **efisiensinya**, bagian kalor masuk yang diubah menjadi kerja:

$$
\eta = \frac{|w|}{q_\text{h}} = 1 - \frac{|q_\text{c}|}{q_\text{h}} . \qquad \text{(5.1)}
$$

Hukum pertama mengizinkan $\eta = 1$, yaitu mesin yang mengubah **semua** kalor menjadi kerja tanpa membuang apa pun. Mesin seperti ini akan sangat berharga: sebuah kapal dapat berlayar dengan mengambil kalor dari air laut dan mengubahnya seluruhnya menjadi kerja untuk memutar baling-baling. Tidak ada yang pernah berhasil membuatnya. Pengalaman ini dirumuskan menjadi hukum kedua oleh William Thomson (Lord Kelvin):

::: {.inti}
**Hukum kedua termodinamika (Kelvin).** Tidak ada proses siklus yang satu-satunya hasil adalah menyerap kalor dari satu sumber dan mengubahnya seluruhnya menjadi kerja.
:::

Setiap mesin kalor **harus** membuang sebagian kalor ke penampung yang lebih dingin. Rudolf Clausius merumuskan hukum yang sama dari sudut pandang lain:

::: {.inti}
**Hukum kedua termodinamika (Clausius).** Tidak ada proses yang satu-satunya hasil adalah memindahkan kalor dari benda yang lebih dingin ke benda yang lebih panas.
:::

Kedua pernyataan ini tampak berbeda, tetapi sebenarnya setara: bila salah satu dilanggar, yang lain juga pasti dilanggar. Misalkan ada mesin yang melanggar pernyataan Kelvin, mengubah kalor *q* seluruhnya menjadi kerja. Kerja itu dapat dipakai untuk menjalankan kulkas yang memindahkan kalor dari benda dingin ke benda panas. Gabungan keduanya akan memindahkan kalor dari dingin ke panas tanpa bantuan lain, melanggar pernyataan Clausius. Penalaran yang sama berlaku ke arah sebaliknya.

::: {.contoh}
**Contoh 5.2 · Ke mana perginya energi pembangkit listrik?**

Sebuah pembangkit listrik tenaga uap menghasilkan daya listrik 1000 MW dengan efisiensi 40%. (a) Berapa laju kalor yang diterima dari pembakaran batu bara? (b) Berapa laju kalor yang dibuang ke sungai? (c) Bila air sungai yang dipakai untuk pendinginan boleh naik suhunya paling banyak 10 K, berapa ton air per detik yang diperlukan?

**Penyelesaian.** (a) $q_\text{h} = |w|/\eta = 1000/0{,}40 = 2500$ MW.

(b) $|q_\text{c}| = q_\text{h} - |w| = 1500$ MW.

(c) $\dot m = |q_\text{c}|/(c_s\Delta T) = (1{,}5 \times 10^9\ \text{W})/[(4184\ \text{J kg}^{-1}\text{K}^{-1})(10\ \text{K})] = 3{,}6 \times 10^4$ kg s⁻¹, sekitar 36 ton air setiap detik.

**Memahami hasil.** Pembangkit itu membuang kalor ke sungai satu setengah kali lebih banyak daripada energi listrik yang dihasilkannya. Inilah sebabnya pembangkit besar selalu dibangun di tepi sungai, danau, atau laut, atau dilengkapi menara pendingin raksasa. Pertanyaannya: dapatkah insinyur yang lebih pandai menekan buangan itu sampai nol? Hukum kedua menjawab tidak. Seberapa kecil yang mungkin, akan kita hitung di subbab 5.4.
:::

::: {.contoh}
**Contoh 5.3 · Efisiensi mesin bensin ideal**

Mesin bensin dapat dimodelkan dengan **siklus Otto**: kompresi adiabatik, pembakaran cepat pada volume tetap, ekspansi adiabatik, dan pembuangan kalor pada volume tetap. Untuk siklus ini, efisiensinya hanya bergantung pada perbandingan kompresi $r = V_\text{maks}/V_\text{min}$:
$$
\eta_\text{Otto} = 1 - r^{1 - \gamma} .
$$
Hitung efisiensi ideal untuk $r = 8$ dan $r = 10$ dengan $\gamma = 1{,}40$, lalu bandingkan dengan efisiensi mesin mobil nyata, sekitar 25–30%.

**Penyelesaian.** $r = 8$: $\eta = 1 - 8^{-0{,}40} = 0{,}565$. $r = 10$: $\eta = 1 - 10^{-0{,}40} = 0{,}602$.

**Memahami hasil.** Mesin nyata hanya mencapai setengah efisiensi ideal ini, karena gesekan, kebocoran kalor melalui dinding silinder, pembakaran yang tidak seketika, dan gas buang yang masih panas. Rumus ini juga menjelaskan mengapa perbandingan kompresi yang lebih tinggi menaikkan efisiensi; batasnya adalah ketukan mesin (*knocking*), yaitu penyalaan dini campuran bensin dan udara yang terlalu panas karena dimampatkan (bandingkan Contoh 3.12). Bensin dengan angka oktan lebih tinggi tahan terhadap penyalaan dini, sehingga memungkinkan perbandingan kompresi lebih tinggi.
:::

::: {.kuis}
**Kuis cepat 5.2** Kapal yang mengambil kalor dari air laut dan mengubahnya seluruhnya menjadi kerja tidak melanggar hukum pertama. Hukum apa yang dilanggarnya, dan mengapa?
:::


## 5.3 Siklus Carnot tahap demi tahap

Pada 1824, insinyur muda Prancis Sadi Carnot mengajukan pertanyaan yang tepat: mesin kalor macam apa yang paling efisien? Jawabannya mengejutkan dalam kesederhanaannya. Mesin terbaik adalah mesin yang **seluruhnya reversibel**, karena di subbab 3.3 kita sudah melihat bahwa proses reversibel memberikan kerja terbesar. Carnot merancang siklus reversibel paling sederhana yang bekerja di antara dua suhu, dan siklus itu kini menyandang namanya.

Siklus Carnot terdiri atas empat tahap reversibel (Gambar 5.2):

1. **Ekspansi isotermal pada $T_\text{h}$** (A → B). Gas bersentuhan dengan sumber panas, memuai perlahan, dan menyerap kalor $q_\text{h}$.
2. **Ekspansi adiabatik** (B → C). Gas diisolasi dan terus memuai; karena tidak menerima kalor, suhunya turun dari $T_\text{h}$ ke $T_\text{c}$.
3. **Kompresi isotermal pada $T_\text{c}$** (C → D). Gas bersentuhan dengan penampung dingin, dimampatkan perlahan, dan melepaskan kalor $q_\text{c}$.
4. **Kompresi adiabatik** (D → A). Gas diisolasi lagi dan dimampatkan sampai suhunya naik kembali ke $T_\text{h}$.

![Gambar 5.2 Siklus Carnot untuk 1 mol gas ideal monoatomik antara 500 K dan 300 K. Luas daerah yang dikurung siklus sama dengan kerja bersih yang dilakukan gas dalam satu siklus.](fig/b05-carnot.png){width=74%}

Mengapa siklus ini harus terdiri atas dua isoterm dan dua adiabat? Karena hanya dua jenis proses itu yang reversibel ketika mesin bekerja di antara dua suhu saja. Pertukaran kalor hanya reversibel bila suhu gas sama dengan suhu sumber, jadi harus terjadi secara isotermal. Peralihan dari satu suhu ke suhu lain harus terjadi tanpa pertukaran kalor sama sekali, jadi harus adiabatik.

Untuk melihat siklus ini bekerja, mari kita hitung semua besaran energi pada setiap tahap dalam satu contoh lengkap.

::: {.contoh}
**Contoh 5.4 · Siklus Carnot dalam angka**

Satu mol gas ideal monoatomik ($C_{V,\text{m}} = \tfrac32R$, $C_{p,\text{m}} = \tfrac52R$) menjalani siklus Carnot antara $T_\text{h} = 500$ K dan $T_\text{c} = 300$ K. Volume di titik A adalah 10,0 L dan di titik B 20,0 L. (a) Hitung volume di titik C dan D. (b) Hitung *q*, *w*, Δ*U*, Δ*H*, dan $\Delta S = q_\text{rev}/T$ pada setiap tahap. (c) Hitung efisiensinya.

**Rencana.** Tahap isotermal: Δ*U* = Δ*H* = 0 dan $q = -w = nRT\ln(V_\text{akhir}/V_\text{awal})$. Tahap adiabatik: *q* = 0, $w = \Delta U = nC_{V,\text{m}}\Delta T$, $\Delta H = nC_{p,\text{m}}\Delta T$. Volume ujung adiabat diperoleh dari $TV^{\gamma - 1}$ tetap, dengan $\gamma - 1 = 2/3$. Kolom terakhir, $q_\text{rev}/T$, kita beri lambang Δ*S* sekarang saja; arti besaran ini baru dijelaskan di subbab 5.6.

**Penyelesaian.** (a) Dari B ke C: $V_\text{C} = V_\text{B}(T_\text{h}/T_\text{c})^{1/(\gamma - 1)} = 20{,}0 \times (5/3)^{3/2} = 43{,}0$ L. Dengan cara yang sama dari A ke D: $V_\text{D} = 10{,}0 \times (5/3)^{3/2} = 21{,}5$ L. Perhatikan bahwa $V_\text{C}/V_\text{D} = V_\text{B}/V_\text{A} = 2$.

(b) Dengan $R = 8{,}314$ J K⁻¹ mol⁻¹:

| Tahap | *q* (J) | *w* (J) | Δ*U* (J) | Δ*H* (J) | Δ*S* (J K⁻¹) |
|---|---|---|---|---|---|
| 1 isotermal 500 K, A → B | +2882 | −2882 | 0 | 0 | +5,76 |
| 2 adiabatik, B → C | 0 | −2494 | −2494 | −4157 | 0 |
| 3 isotermal 300 K, C → D | −1729 | +1729 | 0 | 0 | −5,76 |
| 4 adiabatik, D → A | 0 | +2494 | +2494 | +4157 | 0 |
| **Siklus** | **+1153** | **−1153** | **0** | **0** | **0** |

Rinciannya: $q_1 = RT_\text{h}\ln2 = (8{,}314)(500)(0{,}693) = 2882$ J. $q_3 = RT_\text{c}\ln(V_\text{D}/V_\text{C}) = -(8{,}314)(300)(0{,}693) = -1729$ J. $w_2 = \tfrac32R(300 - 500) = -2494$ J dan $\Delta H_2 = \tfrac52R(-200) = -4157$ J. Tahap 4 adalah kebalikan tahap 2.

(c) $\eta = |w|/q_\text{h} = 1153/2882 = 0{,}400$.

**Memahami hasil.** Tiga hal patut dicatat. Pertama, kerja kedua tahap adiabatik saling menghapus, sehingga kerja bersih hanya berasal dari selisih kalor kedua tahap isotermal. Kedua, Δ*U* dan Δ*H* untuk satu siklus penuh nol, sebagaimana seharusnya untuk fungsi keadaan. Ketiga, dan inilah yang terpenting: kolom $q/T$ juga berjumlah nol, walaupun *q* sendiri tidak. Besaran $q_\text{rev}/T$ berperilaku seperti fungsi keadaan. Kita akan kembali ke pengamatan ini di subbab 5.6.
:::

::: {.kuis}
**Kuis cepat 5.3** Pada tahap mana dalam siklus Carnot suhu gas berubah? Pada tahap mana gas menerima atau melepaskan kalor?
:::


## 5.4 Efisiensi mesin Carnot

Contoh 5.4 memberi efisiensi 0,400, dan perhatikan bahwa $1 - T_\text{c}/T_\text{h} = 1 - 300/500 = 0{,}400$ juga. Kebetulan? Mari kita buktikan bahwa hasil ini berlaku umum.

Untuk gas ideal, kalor pada kedua tahap isotermal adalah

$$
q_\text{h} = nRT_\text{h}\ln\frac{V_\text{B}}{V_\text{A}} , \qquad q_\text{c} = nRT_\text{c}\ln\frac{V_\text{D}}{V_\text{C}} = -nRT_\text{c}\ln\frac{V_\text{C}}{V_\text{D}} .
$$

Kedua tahap adiabatik menghubungkan volume-volume ini. Dari $TV^{\gamma - 1}$ tetap: $T_\text{h}V_\text{B}^{\gamma - 1} = T_\text{c}V_\text{C}^{\gamma - 1}$ dan $T_\text{h}V_\text{A}^{\gamma - 1} = T_\text{c}V_\text{D}^{\gamma - 1}$. Membagi persamaan pertama dengan yang kedua menghasilkan $(V_\text{B}/V_\text{A})^{\gamma - 1} = (V_\text{C}/V_\text{D})^{\gamma - 1}$, sehingga

$$
\frac{V_\text{B}}{V_\text{A}} = \frac{V_\text{C}}{V_\text{D}} .
$$

Kedua logaritma sama, dan perbandingan kalor tinggal perbandingan suhu:

$$
\frac{|q_\text{c}|}{q_\text{h}} = \frac{T_\text{c}}{T_\text{h}} . \qquad \text{(5.2)}
$$

Memasukkan hasil ini ke (5.1):

::: {.inti}
$$
\eta_\text{Carnot} = 1 - \frac{T_\text{c}}{T_\text{h}} \qquad \text{(5.3)}
$$
**Efisiensi mesin Carnot** hanya bergantung pada suhu kedua penampung, tidak pada zat kerja atau ukuran mesin. Tidak ada mesin kalor yang bekerja di antara dua suhu yang sama dapat lebih efisien.
:::

Penurunan di atas memakai gas ideal, tetapi kesimpulannya berlaku untuk **semua** mesin reversibel. Carnot membuktikannya dengan penalaran yang indah: misalkan ada mesin reversibel A yang lebih efisien daripada mesin reversibel B. Jalankan A sebagai mesin dan B secara terbalik sebagai kulkas, dengan kerja dari A menggerakkan B. Karena A lebih efisien, ia memerlukan kalor lebih sedikit dari sumber panas untuk menghasilkan kerja yang dibutuhkan B, sedangkan B mengembalikan lebih banyak kalor ke sumber panas. Hasil bersihnya: kalor berpindah dari penampung dingin ke penampung panas tanpa kerja dari luar. Itu melanggar pernyataan Clausius. Jadi semua mesin reversibel yang bekerja di antara dua suhu yang sama harus mempunyai efisiensi yang sama, dan mesin tak reversibel selalu kurang efisien.

Persamaan (5.3) mempunyai dua akibat praktis. Pertama, efisiensi hanya dapat mendekati 1 bila $T_\text{c}$ jauh lebih kecil daripada $T_\text{h}$; karena itu pembangkit listrik berusaha memakai uap sepanas mungkin. Kedua, karena penampung dingin praktis selalu lingkungan pada sekitar 300 K, tidak ada mesin kalor yang dapat membuang nol kalor; efisiensi 100% hanya mungkin bila $T_\text{c} = 0$ K, yang tidak dapat dicapai.

::: {.contoh}
**Contoh 5.5 · Batas efisiensi pembangkit listrik**

Pembangkit listrik tenaga uap modern memakai uap bersuhu 565 °C dan membuang kalor pada 27 °C. (a) Berapa efisiensi Carnotnya? (b) Efisiensi sebenarnya sekitar 40%. Mengapa lebih rendah? (c) Berapa efisiensi Carnot bila suhu uap dapat dinaikkan menjadi 700 °C?

**Penyelesaian.** (a) $T_\text{h} = 838$ K, $T_\text{c} = 300$ K, $\eta = 1 - 300/838 = 0{,}642$, atau 64%.

(b) Mesin nyata tidak reversibel: kalor mengalir melalui perbedaan suhu yang terbatas, ada gesekan, kebocoran, dan uap tidak memuai secara ideal. Setiap ketakreversibelan menurunkan efisiensi di bawah batas Carnot.

(c) $T_\text{h} = 973$ K: $\eta = 1 - 300/973 = 0{,}692$, atau 69%.

**Memahami hasil.** Kenaikan suhu uap 135 K hanya menaikkan batas efisiensi 5 poin persen, tetapi bagi pembangkit 1000 MW itu berarti puluhan megawatt tambahan dari bahan bakar yang sama. Itulah sebabnya ilmuwan material terus mencari baja yang tahan pada suhu dan tekanan makin tinggi.
:::

::: {.contoh}
**Contoh 5.6 · Kerja dari panas bumi dan laut**

(a) Pembangkit panas bumi memakai uap alam bersuhu sekitar 180 °C dan membuang kalor ke udara 30 °C. (b) Pembangkit "energi panas laut" memakai air permukaan laut tropis 28 °C dan air laut dalam 5 °C. Hitung efisiensi Carnot keduanya.

**Penyelesaian.** (a) $\eta = 1 - 303{,}15/453{,}15 = 0{,}331$. (b) $\eta = 1 - 278{,}15/301{,}15 = 0{,}0764$.

**Memahami hasil.** Pembangkit energi panas laut paling banyak hanya mengubah 7,6% kalornya menjadi kerja, dan dalam praktik sekitar 3%. Perbedaan suhu yang kecil berarti sumber kalor yang sangat besar harus dialirkan untuk menghasilkan sedikit listrik. Sumber panasnya gratis dan tak habis, tetapi hukum kedua membuat pemanfaatannya mahal.
:::

::: {.contoh}
**Contoh 5.7 · Berapa kerja yang tersimpan dalam air panas?**

Satu kilogram air pada 90 °C didinginkan sampai suhu lingkungan, 20 °C. (a) Berapa kalor yang dilepaskan? (b) Berapa kerja maksimum yang dapat diperoleh bila kalor itu dimasukkan ke serangkaian mesin Carnot yang membuang kalor ke lingkungan 20 °C?

**Rencana.** Suhu air turun selama proses, sehingga efisiensi Carnot berubah terus. Untuk setiap kalor kecil $dq = -C\,dT$ yang dilepaskan air pada suhu *T*, mesin Carnot memberi kerja $dw = (1 - T_0/T)\,dq$ dengan $T_0 = 293{,}15$ K.

**Penyelesaian.** (a) $q = C\Delta T = (4184\ \text{J K}^{-1})(70\ \text{K}) = 293$ kJ.

(b) Mengintegralkan dari $T_1 = 363{,}15$ K ke $T_0$:
$$
|w|_\text{maks} = \int_{T_0}^{T_1}C\left(1 - \frac{T_0}{T}\right)dT = C\left[(T_1 - T_0) - T_0\ln\frac{T_1}{T_0}\right] = 4184\left[70 - 293{,}15\ln\frac{363{,}15}{293{,}15}\right]\ \text{J} = 30{,}2\ \text{kJ} .
$$

**Memahami hasil.** Hanya sekitar 10% kalor air panas yang dapat diubah menjadi kerja; sisanya pasti terbuang ke lingkungan. Kerja maksimum ini disebut **eksergi**. Air panas suam-suam kuku banyak mengandung energi, tetapi sedikit eksergi. Itulah sebabnya "limbah panas" dari pabrik, walaupun jumlah energinya besar, sukar dimanfaatkan untuk menghasilkan listrik, dan lebih sering dipakai langsung untuk pemanasan.
:::

::: {.dalam}
**Lebih dalam: skala suhu termodinamika.** Persamaan (5.2) memberi cara mendefinisikan suhu yang sama sekali tidak bergantung pada zat termometrik. Jalankan mesin Carnot antara benda yang suhunya hendak diukur dan sel titik tripel air; perbandingan kalor yang dipertukarkan sama dengan perbandingan suhunya: $T = 273{,}16\ \text{K} \times |q|/|q_3|$. Karena efisiensi Carnot berlaku untuk semua zat kerja, skala ini universal. Bila zat kerjanya gas ideal, perhitungan subbab 5.4 menunjukkan bahwa skala ini identik dengan skala termometer gas ideal (persamaan 1.1). Inilah alasan kelvin disebut satuan suhu **termodinamika**, dan alasan nol mutlak tidak dapat dicapai: mesin Carnot yang membuang kalor ke 0 K akan berefisiensi 100%, melanggar pernyataan Kelvin.
:::

Gambar 5.3 memperlihatkan apa arti (5.4) dalam praktik. Efisiensi Carnot naik cepat ketika suhu sumber panas naik dari suhu kamar, lalu mendatar. Mesin uap yang bekerja dengan air mendidih pada 100 °C paling banter mengubah seperlima kalornya menjadi kerja. Turbin uap modern (sekitar 550 °C) dan turbin gas (di atas 1100 °C) jauh lebih baik, dan itulah sebabnya pembangkit listrik terus berusaha menaikkan suhu kerjanya. Batasnya adalah bahan: baja dan sudu turbin harus tahan suhu itu. Menurunkan $T_\text{c}$ juga menolong, tetapi kita tidak dapat memilih suhu lingkungan.

![Gambar 5.3 Efisiensi Carnot $1 - T_\text{c}/T_\text{h}$ terhadap suhu reservoir panas untuk tiga suhu reservoir dingin. Titik hijau menandai batas teoretis tiga jenis mesin dengan $T_\text{c}$ = 300 K; mesin nyata mencapai sekitar 60–70% dari batas ini.](fig/b05-efisiensi.png){width=78%}

::: {.kuis}
**Kuis cepat 5.4** Mana yang lebih efektif menaikkan efisiensi Carnot: menaikkan $T_\text{h}$ sebesar 10 K atau menurunkan $T_\text{c}$ sebesar 10 K? (Petunjuk: bandingkan untuk $T_\text{h} = 600$ K dan $T_\text{c} = 300$ K.)
:::


## 5.5 Mesin pendingin dan pompa kalor

Hukum kedua tidak melarang kalor berpindah dari benda dingin ke benda panas; ia hanya melarang hal itu terjadi **dengan sendirinya**. Dengan memberikan kerja dari luar, kita dapat menjalankan mesin Carnot secara terbalik: menyerap kalor $q_\text{c}$ dari penampung dingin dan membuang kalor $|q_\text{h}| = q_\text{c} + w$ ke penampung panas. Inilah prinsip kulkas, pendingin ruangan, dan pompa kalor.

Untuk mesin pendingin, yang penting adalah berapa banyak kalor yang dapat diambil dari ruang dingin untuk setiap joule kerja yang dibayar. Perbandingan ini disebut **koefisien kinerja** (COP). Untuk mesin pendingin reversibel, dengan (5.2):

$$
\text{COP}_\text{pendingin} = \frac{q_\text{c}}{w} = \frac{T_\text{c}}{T_\text{h} - T_\text{c}} . \qquad \text{(5.4)}
$$

Untuk **pompa kalor**, yang dipakai untuk memanaskan rumah dengan "memompa" kalor dari udara luar yang dingin, yang penting adalah kalor yang dikirim ke ruang panas:

$$
\text{COP}_\text{pompa kalor} = \frac{|q_\text{h}|}{w} = \frac{T_\text{h}}{T_\text{h} - T_\text{c}} . \qquad \text{(5.5)}
$$

Berbeda dari efisiensi, koefisien kinerja dapat jauh lebih besar dari 1. Pompa kalor tidak menciptakan energi; ia memindahkan kalor yang sudah ada di lingkungan, dan kerja hanya dipakai untuk "mengangkat" kalor itu ke suhu yang lebih tinggi. Makin kecil selisih suhu yang harus diatasi, makin murah pengangkatannya.

::: {.contoh}
**Contoh 5.8 · Kulkas dan AC**

Hitung COP maksimum untuk (a) kulkas yang menjaga bagian dalam pada −5 °C di dapur 25 °C; (b) AC yang menjaga ruangan pada 18 °C ketika suhu luar 35 °C. (c) Berapa kerja minimum untuk membekukan 1,00 kg air pada 0 °C di dalam pembeku bersuhu −10 °C di dapur 25 °C?

**Penyelesaian.** (a) $\text{COP} = 268{,}15/30 = 8{,}9$. (b) $\text{COP} = 291{,}15/17 = 17{,}1$.

(c) Kalor yang harus diambil: $q_\text{c} = (1000/18{,}02)(6{,}01\ \text{kJ}) = 334$ kJ. Dengan $T_\text{c} = 263$ K dan $T_\text{h} = 298$ K, $\text{COP} = 263/35 = 7{,}5$, sehingga $w = q_\text{c}/\text{COP} = 334/7{,}5 = 44$ kJ.

**Memahami hasil.** Kulkas ideal hanya memerlukan satu joule listrik untuk memindahkan sembilan joule kalor. Kulkas nyata mencapai sepertiga sampai setengah angka ini. Pada (c), membekukan sekilo air memerlukan kerja minimum 44 kJ, kira-kira energi sebuah lampu 10 W yang menyala satu seperempat jam. Perhatikan pula bahwa kulkas memanaskan dapur: kalor yang dibuang di belakangnya adalah kalor dari makanan **ditambah** kerja listriknya.
:::

::: {.contoh}
**Contoh 5.9 · Pompa kalor atau pemanas listrik?**

Sebuah ruangan memerlukan 10 kWh kalor per hari. Bandingkan listrik yang diperlukan oleh pemanas listrik biasa dan oleh pompa kalor nyata dengan COP 3,5.

**Penyelesaian.** Pemanas listrik mengubah listrik menjadi kalor satu banding satu: 10 kWh. Pompa kalor: $10/3{,}5 = 2{,}9$ kWh.

**Memahami hasil.** Pompa kalor menghemat hampir tiga perempat listrik, karena ia tidak **membuat** kalor dari listrik, melainkan **memindahkan** kalor yang sudah ada di udara luar. Pemanas listrik, sebaliknya, memakai energi berkualitas tinggi (listrik, yang dapat diubah seluruhnya menjadi kerja) untuk menghasilkan energi berkualitas rendah (kalor pada suhu kamar). Dari sudut hukum kedua, itu pemborosan: eksergi listrik dibuang begitu saja.
:::

Kedua koefisien kinerja membesar tanpa batas ketika beda suhu mengecil (Gambar 5.4). Inilah alasan praktis mengapa pompa kalor paling hemat di daerah beriklim sedang dan lemari es bekerja lebih ringan bila tidak diletakkan di dekat kompor: setiap kelvin beda suhu yang dihemat menurunkan kerja yang diperlukan.

![Gambar 5.4 Koefisien kinerja maksimum (Carnot) mesin pendingin dan pompa kalor terhadap beda suhu antara kedua reservoir. Makin kecil beda suhu, makin sedikit kerja yang diperlukan untuk memindahkan satu joule kalor.](fig/b05-cop.png){width=76%}

::: {.kuis}
**Kuis cepat 5.5** Dapatkah dapur didinginkan dengan membiarkan pintu kulkas terbuka? Jelaskan dengan hukum pertama.
:::


## 5.6 Entropi sebagai fungsi keadaan

Kembali ke pengamatan di akhir Contoh 5.4. Dalam siklus Carnot, kalor yang dipertukarkan tidak berjumlah nol (sebagian berubah menjadi kerja), tetapi jumlah $q/T$ pada kedua tahap isotermal tepat nol. (Kedua tahap adiabatik tidak ikut dijumlahkan karena pada tahap itu *q* = 0, sehingga sumbangannya nol.) Persamaan (5.2) memastikan hal ini berlaku untuk setiap siklus Carnot, karena $|q_\text{c}|/q_\text{h} = T_\text{c}/T_\text{h}$ dapat ditulis ulang, dengan tanda $q_\text{c}$ negatif, sebagai

$$
\frac{q_\text{h}}{T_\text{h}} + \frac{q_\text{c}}{T_\text{c}} = 0 . \qquad \text{(5.6)}
$$

Apa artinya? Besaran yang jumlahnya nol untuk setiap siklus adalah ciri khas fungsi keadaan. Ketinggian, misalnya: berjalan mengelilingi bukit dan kembali ke titik awal, jumlah semua naik-turun kita tepat nol. Kalor bukan fungsi keadaan, tetapi kalor reversibel dibagi suhu tampaknya ya.

Clausius menunjukkan bahwa hasil ini berlaku untuk **sembarang** siklus reversibel, bukan hanya siklus Carnot. Gagasannya: setiap siklus reversibel pada diagram *p*–*V* dapat didekati dengan banyak sekali siklus Carnot kecil yang berdampingan. Isoterm dan adiabat yang dipakai bersama oleh dua siklus kecil yang bertetangga dijalani dua kali dalam arah berlawanan, sehingga sumbangannya saling menghapus, dan yang tersisa hanyalah batas luar, yaitu siklus aslinya (Gambar 5.5). Karena setiap siklus kecil memenuhi (5.6), jumlah seluruhnya juga nol:

![Gambar 5.5 Siklus reversibel sembarang (kurva tebal) dipetak oleh isoterm (jingga) dan adiabat (biru). Setiap petak kecil adalah satu siklus Carnot; makin rapat petaknya, makin tepat gabungan petak-petak itu mengikuti siklus aslinya.](fig/b05-clausius.png){width=62%}

$$
\oint\frac{dq_\text{rev}}{T} = 0 .
$$

Lingkaran pada tanda integral berarti integral mengelilingi siklus tertutup. Karena integral ini nol untuk setiap siklus, $dq_\text{rev}/T$ adalah diferensial eksak dari suatu fungsi keadaan. Clausius menamai fungsi itu **entropi**:

::: {.inti}
$$
dS = \frac{dq_\text{rev}}{T} , \qquad \Delta S = \int_\text{awal}^\text{akhir}\frac{dq_\text{rev}}{T} \qquad \text{(5.7)}
$$
**Entropi** adalah fungsi keadaan. Perubahannya dihitung sepanjang jalan **reversibel** yang menghubungkan kedua keadaan, walaupun proses sebenarnya tidak reversibel. Satuannya J K⁻¹.
:::

Mengapa kalor dibagi suhu? Gambaran intuitifnya: sejumlah kalor yang diberikan pada benda dingin menimbulkan "kekacauan" relatif yang lebih besar daripada kalor yang sama pada benda panas. Bersin di perpustakaan yang sunyi jauh lebih mengganggu daripada bersin di pasar yang ramai. Benda dingin, yang molekulnya bergerak lambat, lebih "terganggu" oleh tambahan energi.

Persamaan (5.7) langsung memberi Δ*S* untuk beberapa proses penting.

**Ekspansi isotermal gas ideal.** Dari (3.10), $q_\text{rev} = nRT\ln(V_2/V_1)$, dan *T* tetap, sehingga

$$
\Delta S = nR\ln\frac{V_2}{V_1} . \qquad \text{(5.8)}
$$

**Perubahan fasa pada suhu transisinya.** Pada titik leleh atau titik didih normal, perubahan fasa berlangsung reversibel pada suhu tetap, dan kalor yang diserap adalah entalpi transisinya:

$$
\Delta_\text{trs}S = \frac{\Delta_\text{trs}H}{T_\text{trs}} . \qquad \text{(5.9)}
$$

**Pemanasan pada tekanan tetap.** Untuk perubahan suhu kecil, $dq_\text{rev} = C_p\,dT$, sehingga

$$
\Delta S = \int_{T_1}^{T_2}\frac{C_p}{T}\,dT = C_p\ln\frac{T_2}{T_1} \qquad (C_p\ \text{tetap}) . \qquad \text{(5.10)}
$$

Bab 6 akan mengembangkan cara-cara ini menjadi alat lengkap untuk menghitung entropi.

::: {.contoh}
**Contoh 5.10 · Tiga perubahan entropi air**

Hitung perubahan entropi untuk (a) pencairan 1,00 mol es pada 0 °C ($\Delta_\text{fus}H = 6{,}01$ kJ mol⁻¹); (b) pemanasan 1,00 mol air cair dari 25 °C ke 100 °C ($C_{p,\text{m}} = 75{,}29$ J K⁻¹ mol⁻¹); (c) penguapan 1,00 mol air pada 100 °C ($\Delta_\text{vap}H = 40{,}66$ kJ mol⁻¹).

**Penyelesaian.** (a) $\Delta S = 6010/273{,}15 = +22{,}0$ J K⁻¹. (b) $\Delta S = 75{,}29\ln(373{,}15/298{,}15) = +16{,}9$ J K⁻¹. (c) $\Delta S = 40\,660/373{,}15 = +109$ J K⁻¹.

**Memahami hasil.** Ketiganya positif: pencairan, pemanasan, dan penguapan semuanya membuat molekul air lebih bebas bergerak dan tersebar. Penguapan mempunyai perubahan entropi lima kali pencairan, karena molekul yang menguap berpindah dari ruang yang sempit di dalam cairan ke ruang yang ribuan kali lebih luas di dalam gas. Ini sejalan dengan gambaran "penyebaran" dari subbab 5.1.
:::

::: {.contoh}
**Contoh 5.11 · Aturan Trouton**

Hitung entropi penguapan pada titik didih normal untuk benzena (30,8 kJ mol⁻¹, 353,2 K), karbon tetraklorida (30,0 kJ mol⁻¹, 349,9 K), sikloheksana (30,0 kJ mol⁻¹, 353,9 K), air (40,66 kJ mol⁻¹, 373,15 K), dan etanol (38,6 kJ mol⁻¹, 351,4 K). Apa polanya?

**Penyelesaian.** Dari (5.9): benzena 87,2; CCl₄ 85,7; sikloheksana 84,8; air 109,0; etanol 109,8 J K⁻¹ mol⁻¹.

**Memahami hasil.** Untuk cairan nonpolar, entropi penguapan hampir sama, sekitar 85 J K⁻¹ mol⁻¹. Pengamatan ini disebut **aturan Trouton**. Alasannya: penguapan membebaskan molekul dari ruang cairan ke ruang gas yang kira-kira sama besar untuk semua zat pada tekanan 1 atm, sehingga kenaikan "penyebarannya" pun kira-kira sama. Air dan etanol menyimpang jauh ke atas, karena molekul-molekulnya di dalam cairan sudah tertata oleh ikatan hidrogen; penguapan menghancurkan keteraturan tambahan itu. Aturan Trouton berguna untuk menaksir entalpi penguapan dari titik didih: $\Delta_\text{vap}H \approx (85\ \text{J K}^{-1}\text{mol}^{-1})T_\text{b}$.
:::

Dengan entropi sebagai sumbu, siklus Carnot berubah menjadi bentuk yang sangat sederhana. Pada diagram *T*–*S* (Gambar 5.6), kedua tahap isotermal adalah garis mendatar dan kedua tahap adiabatik reversibel adalah garis tegak, karena entropinya tidak berubah. Siklusnya menjadi persegi panjang. Karena $dq_\text{rev} = T\,dS$, luas di bawah setiap jalur sama dengan kalor yang dipertukarkan, dan luas di dalam persegi panjang sama dengan kerja bersih. Efisiensi Carnot terbaca langsung dari gambar: perbandingan luas hijau terhadap seluruh luas di bawah garis atas, yaitu $(T_\text{h} - T_\text{c})/T_\text{h}$.

![Gambar 5.6 Siklus Carnot pada diagram suhu–entropi. Tahap isotermal mendatar, tahap adiabatik tegak. Luas di bawah garis atas adalah kalor yang diserap, luas di bawah garis bawah adalah kalor yang dibuang, dan selisihnya (luas hijau) adalah kerja.](fig/b05-ts.png){width=72%}

::: {.kuis}
**Kuis cepat 5.6** Gas ideal memuai secara isotermal sampai volumenya tiga kali. Bila prosesnya dilakukan secara tak reversibel, apakah Δ*S* gas lebih besar, lebih kecil, atau sama dengan bila dilakukan secara reversibel?
:::


## 5.7 Ketaksamaan Clausius

Entropi didefinisikan dengan kalor reversibel. Apa yang terjadi bila prosesnya tak reversibel? Kita sudah tahu dari subbab 3.3 bahwa proses tak reversibel memberikan kerja lebih sedikit daripada proses reversibel di antara keadaan yang sama: $|w| \le |w_\text{rev}|$ untuk ekspansi, atau dengan tanda IUPAC, $w \ge w_\text{rev}$. Karena Δ*U* sama untuk kedua jalan, hukum pertama memberi $q \le q_\text{rev}$. Membagi dengan *T*:

::: {.inti}
$$
dS \ge \frac{dq}{T} \qquad \text{(5.11)}
$$
**Ketaksamaan Clausius.** Tanda sama berlaku untuk proses reversibel, tanda lebih besar untuk proses tak reversibel (spontan).
:::

Akibat terpenting ketaksamaan ini muncul untuk sistem terisolasi, yang tidak menerima kalor sama sekali ($dq = 0$):

::: {.inti}
$$
\Delta S_\text{terisolasi} \ge 0 \qquad \text{(5.12)}
$$
**Hukum kedua termodinamika (bentuk entropi).** Entropi sistem terisolasi tidak pernah berkurang. Dalam setiap proses spontan, entropi sistem terisolasi bertambah; dalam kesetimbangan, entropinya maksimum.
:::

Inilah pernyataan hukum kedua yang paling berguna bagi kimia. Untuk memakainya pada sistem yang **tidak** terisolasi, seperti gelas kimia di laboratorium, kita memandang sistem bersama lingkungannya sebagai satu sistem terisolasi besar, "semesta". Arah spontan suatu proses ditentukan oleh perubahan entropi total:

$$
\Delta S_\text{total} = \Delta S_\text{sistem} + \Delta S_\text{lingkungan} > 0 . \qquad \text{(5.13)}
$$

Bagaimana menghitung $\Delta S_\text{lingkungan}$? Lingkungan biasanya sangat besar (udara laboratorium, bak air), sehingga suhunya praktis tidak berubah ketika menerima atau melepaskan kalor. Untuk lingkungan seperti itu, setiap perpindahan kalor dapat dianggap reversibel dari sudut pandang lingkungan, dan

$$
\Delta S_\text{lingkungan} = \frac{q_\text{lingkungan}}{T} = -\frac{q_\text{sistem}}{T} . \qquad \text{(5.14)}
$$

Untuk proses pada tekanan tetap, $q_\text{sistem} = \Delta H$, sehingga $\Delta S_\text{lingkungan} = -\Delta H/T$. Reaksi eksoterm memanaskan lingkungan dan menaikkan entropinya; reaksi endoterm mendinginkan lingkungan dan menurunkan entropinya.

::: {.contoh}
**Contoh 5.12 · Kalor mengalir dari panas ke dingin**

Sebanyak 1000 J kalor mengalir dari benda besar bersuhu 350 K ke benda besar bersuhu 300 K. Hitung perubahan entropi total. Bagaimana bila arahnya dibalik?

**Penyelesaian.** Benda panas kehilangan 1000 J: $\Delta S_\text{panas} = -1000/350 = -2{,}857$ J K⁻¹. Benda dingin menerima 1000 J: $\Delta S_\text{dingin} = +1000/300 = +3{,}333$ J K⁻¹. Totalnya $+0{,}476$ J K⁻¹. Bila arahnya dibalik, semua tanda berbalik dan totalnya −0,476 J K⁻¹.

**Memahami hasil.** Entropi yang hilang dari benda panas lebih kecil daripada yang diperoleh benda dingin, karena kalor yang sama dibagi suhu yang lebih besar. Jadi aliran dari panas ke dingin selalu menaikkan entropi total, dan aliran sebaliknya akan menurunkannya, sesuatu yang dilarang (5.12). Pernyataan Clausius tentang hukum kedua adalah akibat langsung dari bentuk entropinya.
:::

::: {.contoh}
**Contoh 5.13 · Ekspansi yang sama, entropi total yang berbeda**

Satu mol gas ideal memuai secara isotermal pada 298 K dari 10,0 L ke 20,0 L dengan tiga cara (Contoh 3.3): (a) reversibel; (b) melawan tekanan luar tetap 1,24 bar; (c) ke ruang hampa. Hitung $\Delta S_\text{sistem}$, $\Delta S_\text{lingkungan}$, dan $\Delta S_\text{total}$ untuk masing-masing.

**Penyelesaian.** Entropi fungsi keadaan, sehingga untuk ketiganya $\Delta S_\text{sistem} = R\ln2 = 5{,}76$ J K⁻¹.

Untuk lingkungan, kita perlu kalor yang **sebenarnya** dipertukarkan. Karena Δ*U* = 0, $q = -w$.
(a) $q = 1718$ J, $\Delta S_\text{lingk} = -1718/298{,}15 = -5{,}76$ J K⁻¹, total 0.
(b) $q = 1239$ J, $\Delta S_\text{lingk} = -4{,}16$ J K⁻¹, total $+1{,}61$ J K⁻¹.
(c) $q = 0$, $\Delta S_\text{lingk} = 0$, total $+5{,}76$ J K⁻¹.

**Memahami hasil.** Proses reversibel tidak menghasilkan entropi sama sekali; entropi hanya berpindah dari lingkungan ke sistem. Makin tak reversibel prosesnya, makin banyak entropi baru yang **tercipta**. Ekspansi ke ruang hampa adalah yang paling tak reversibel: kesempatan untuk mendapatkan kerja disia-siakan sepenuhnya, dan seluruh perubahan entropinya adalah entropi baru.
:::

::: {.contoh}
**Contoh 5.14 · Mengapa kompres dingin bekerja**

Pelarutan NH₄NO₃ dalam air pada 298 K mempunyai $\Delta H = +25{,}7$ kJ mol⁻¹ dan $\Delta S_\text{sistem} = +108{,}7$ J K⁻¹ mol⁻¹. Tunjukkan bahwa proses ini spontan walaupun endoterm.

**Penyelesaian.** Lingkungan memberikan kalor 25,7 kJ kepada sistem: $\Delta S_\text{lingk} = -25\,700/298{,}15 = -86{,}2$ J K⁻¹ mol⁻¹. Maka
$$
\Delta S_\text{total} = 108{,}7 - 86{,}2 = +22{,}5\ \text{J K}^{-1}\text{mol}^{-1} > 0 .
$$

**Memahami hasil.** Teka-teki dari Bab 4 terjawab. Pelarutan menurunkan entropi lingkungan karena mengambil kalornya, tetapi menaikkan entropi sistem lebih banyak lagi: ion-ion NH₄⁺ dan NO₃⁻ yang semula terkurung dalam kisi kristal kini bebas bergerak di seluruh larutan. Kalor saja tidak menentukan arah proses; yang menentukan adalah entropi total. Proses endoterm dapat spontan asalkan entropi sistemnya naik cukup besar.
:::

::: {.contoh}
**Contoh 5.15 · Entropi pencampuran dua gas**

Satu mol N₂ dan satu mol O₂, masing-masing pada 1 bar dan 25 °C, dipisahkan oleh sekat di dalam wadah. Sekat dibuka dan kedua gas bercampur pada suhu tetap. Hitung perubahan entropinya.

**Penyelesaian.** Setiap gas, yang bersifat ideal, memuai dari volumenya semula ke volume total, dua kali lebih besar, tanpa memengaruhi gas lain. Untuk masing-masing gas $\Delta S = R\ln2$, sehingga
$$
\Delta S_\text{campur} = 2R\ln2 = 11{,}5\ \text{J K}^{-1} .
$$
Tidak ada kalor yang dipertukarkan (gas ideal, suhu tetap), sehingga $\Delta S_\text{lingk} = 0$ dan $\Delta S_\text{total} = +11{,}5$ J K⁻¹.

**Memahami hasil.** Pencampuran gas spontan sepenuhnya karena entropi, tanpa sumbangan energi sama sekali. Rumus umumnya, $\Delta S_\text{campur} = -nR\sum x_J\ln x_J$, diturunkan dengan dua cara: dari rumus Boltzmann di akhir subbab 5.8 dan dari ekspansi gas di subbab 6.3. Rumus ini menjadi dasar termodinamika larutan di Bab 10.
:::

::: {.awas}
**Entropi sistem boleh turun.** Hukum kedua hanya melarang penurunan entropi **total** (sistem terisolasi atau semesta). Entropi sistem yang tidak terisolasi dapat turun, misalnya ketika air membeku atau gas dimampatkan, asalkan entropi lingkungannya naik sekurang-kurangnya sebanyak itu. Kesalahan yang sering terjadi adalah menyimpulkan bahwa suatu proses tidak mungkin hanya karena $\Delta S_\text{sistem} < 0$.
:::

::: {.kuis}
**Kuis cepat 5.7** Air pada −10 °C membeku dengan sendirinya walaupun entropi air turun ketika membeku. Dari mana datangnya kenaikan entropi total?
:::


## 5.8 Entropi dan peluang: rumus Boltzmann

Sejauh ini entropi kita definisikan dari kalor dan suhu, besaran makroskopik. Tetapi di subbab 5.1 kita menduga bahwa entropi mengukur sesuatu tentang molekul: seberapa "tersebar" mereka. Ludwig Boltzmann membuat dugaan itu tepat pada 1877, dengan rumus yang kini terukir di batu nisannya:

::: {.inti}
$$
S = k\ln W \qquad \text{(5.15)}
$$
*W* adalah banyaknya cara molekul-molekul sistem dapat disusun (disebut **keadaan mikro**) yang semuanya menghasilkan keadaan makroskopik yang sama. *k* adalah tetapan Boltzmann.
:::

Mari kita lihat artinya dengan contoh paling sederhana. Bayangkan empat molekul di dalam wadah yang dibagi dua oleh garis khayal, kiri dan kanan. Setiap molekul dapat berada di kiri atau kanan, sehingga ada $2^4 = 16$ susunan, semuanya sama mungkin. Tetapi bila kita hanya mencatat **berapa** molekul yang ada di kiri:

| Molekul di kiri | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Banyaknya susunan *W* | 1 | 4 | 6 | 4 | 1 |

Keadaan "dua di kiri, dua di kanan" dapat dicapai dengan enam cara, sedangkan "semua di kiri" hanya dengan satu cara. Keadaan dengan *W* terbesar adalah keadaan yang paling mungkin, dan menurut (5.15), juga keadaan dengan entropi terbesar.

Dengan empat molekul, peluang menemukan semuanya di kiri masih 1/16, tidak terlalu kecil. Tetapi peluang itu turun sangat cepat dengan banyaknya molekul: untuk 100 molekul, $2^{-100} \approx 8 \times 10^{-31}$; untuk satu mol, $2^{-6 \times 10^{23}}$, angka yang begitu kecil sehingga tidak ada artinya. Gambar 5.7 memperlihatkan bagaimana sebaran peluang menyempit menjadi puncak tajam di tengah ketika banyaknya molekul bertambah.

![Gambar 5.7 Peluang relatif menemukan suatu fraksi molekul di separuh kiri wadah, untuk 10, 100, dan 1000 molekul. Makin banyak molekul, makin tajam puncaknya di 0,5. Untuk satu mol molekul, penyimpangan dari sebaran merata praktis tidak pernah teramati.](fig/b05-binomial.png){width=72%}

Inilah makna statistik hukum kedua. Gas tidak memuai karena ada gaya yang mendorongnya, melainkan karena keadaan "tersebar merata" dapat dicapai dengan jumlah cara yang luar biasa lebih banyak daripada keadaan "terkumpul". Molekul yang bergerak acak hampir pasti berakhir dalam keadaan yang paling banyak caranya. Proses kebalikannya tidak mustahil secara mutlak, tetapi peluangnya begitu kecil sehingga tidak akan pernah teramati selama umur semesta.

Rumus Boltzmann juga menghasilkan rumus termodinamika yang sudah kita kenal. Bila volume gas dilipatduakan, setiap molekul mempunyai dua kali lebih banyak tempat, sehingga *W* untuk *N* molekul naik dengan faktor $2^N$. Perubahan entropinya

$$
\Delta S = k\ln2^N = Nk\ln2 = nR\ln2 ,
$$

tepat sama dengan (5.8) untuk $V_2/V_1 = 2$. Dua definisi entropi yang sangat berbeda, satu dari kalor dan suhu, satu dari menghitung susunan molekul, memberi hasil yang sama.

::: {.contoh}
**Contoh 5.16 · Entropi sisa karbon monoksida**

Molekul CO hampir simetris: ujung C dan ujung O hampir sama besar dan dipolnya sangat kecil. Ketika CO dibekukan, setiap molekul dapat terkunci di kisi kristal dalam dua arah, CO atau OC, tanpa perbedaan energi yang berarti. (a) Hitung entropi yang tersisa pada 0 K karena ketidakteraturan ini. (b) Nilai terukurnya sekitar 4,6 J K⁻¹ mol⁻¹. Apa artinya?

**Penyelesaian.** (a) Untuk $N_\text{A}$ molekul, masing-masing dengan dua arah, $W = 2^{N_\text{A}}$, sehingga
$$
S = k\ln2^{N_\text{A}} = R\ln2 = 5{,}76\ \text{J K}^{-1}\text{mol}^{-1} .
$$
(b) Nilai terukur sedikit lebih kecil, yang berarti arah molekul tidak sepenuhnya acak: sebagian kecil molekul sempat tersusun teratur sebelum kristal terlalu dingin untuk menata ulang dirinya.

**Memahami hasil.** Entropi sisa seperti ini disebut **entropi residu**. Es juga mempunyai entropi residu, sekitar 3,4 J K⁻¹ mol⁻¹, karena atom-atom hidrogen dalam jaringan ikatan hidrogennya dapat disusun dengan banyak cara. Linus Pauling menghitungnya pada 1935 dengan menghitung susunan yang diizinkan, mendapat $R\ln(3/2) = 3{,}37$ J K⁻¹ mol⁻¹, dan hasilnya cocok dengan pengukuran kalorimetri. Ini adalah salah satu bukti paling indah bahwa rumus Boltzmann benar.
:::

::: {.contoh}
**Contoh 5.17 · Seberapa mustahil "mustahil"?**

Sebuah wadah berisi 100 molekul gas. Berapa peluang menemukan semuanya di separuh kiri pada suatu saat? Bila susunan molekul berubah sepenuhnya $10^{10}$ kali per detik, berapa lama rata-rata kita harus menunggu untuk melihatnya sekali?

**Penyelesaian.** Peluang $2^{-100} = 7{,}9 \times 10^{-31}$. Diperlukan rata-rata $1/(7{,}9 \times 10^{-31}) = 1{,}3 \times 10^{30}$ susunan, atau $1{,}3 \times 10^{20}$ s, sekitar $4 \times 10^{12}$ tahun.

**Memahami hasil.** Bahkan untuk hanya 100 molekul, waktu tunggunya tiga ratus kali umur semesta (sekitar $1{,}4 \times 10^{10}$ tahun). Untuk sampel nyata yang berisi $10^{23}$ molekul, "mustahil" dalam termodinamika berarti jauh lebih mustahil daripada apa pun yang dapat kita bayangkan. Hukum kedua adalah hukum statistik, tetapi untuk sistem makroskopik ia sama pastinya dengan hukum apa pun.
:::

::: {.contoh}
**Contoh 5.18 · Entropi setumpuk kartu yang dikocok**

Satu pak kartu remi berisi 52 kartu berbeda. (a) Berapa "entropi susunan" pak kartu yang dikocok sempurna menurut rumus Boltzmann? (b) Bandingkan dengan perubahan entropi termal ketika pak kartu itu (kapasitas kalor sekitar 100 J K⁻¹) dihangatkan dari 25 °C ke 26 °C.

**Penyelesaian.** (a) Ada $52!$ susunan, sehingga $S = k\ln52! = (1{,}381 \times 10^{-23})(156{,}4) = 2{,}2 \times 10^{-21}$ J K⁻¹.

(b) $\Delta S = C\ln(T_2/T_1) = 100\ln(299{,}15/298{,}15) = 0{,}34$ J K⁻¹.

**Memahami hasil.** Menghangatkan kartu satu derajat saja menaikkan entropinya $10^{20}$ kali lebih banyak daripada mengocoknya. Entropi termodinamika hampir seluruhnya berasal dari susunan **molekul** dan energinya, yang jumlahnya mencapai $10^{23}$, bukan dari susunan benda-benda makroskopik. "Kamar yang berantakan" adalah perumpamaan yang berguna untuk memahami entropi, tetapi entropi kamar itu sendiri hampir tidak berubah karena berantakan.
:::

::: {.dalam}
**Lebih dalam: rumus Stirling dan entropi pencampuran.** Untuk *N* yang besar, $\ln N! \approx N\ln N - N$ (rumus Stirling). Bila $N_A$ molekul A dan $N_B$ molekul B ditempatkan pada $N = N_A + N_B$ tempat, banyaknya susunan adalah $W = N!/(N_A!\,N_B!)$. Dengan rumus Stirling,
$$
\ln W \approx N\ln N - N_A\ln N_A - N_B\ln N_B = -N(x_A\ln x_A + x_B\ln x_B) ,
$$
dengan $x_A = N_A/N$. Mengalikan dengan *k* dan memakai $Nk = nR$:
$$
\Delta S_\text{campur} = -nR(x_A\ln x_A + x_B\ln x_B) .
$$
Untuk $x_A = x_B = \tfrac12$ dan $n = 2$ mol, hasilnya $2R\ln2$, sama dengan Contoh 5.15 yang dihitung dari ekspansi isotermal. Sekali lagi, menghitung susunan dan menghitung kalor reversibel memberi jawaban yang sama.
:::

::: {.kuis}
**Kuis cepat 5.8** Menurut rumus Boltzmann, berapa entropi kristal sempurna yang semua molekulnya tersusun dengan satu-satunya cara yang mungkin?
:::

### Menuju bab berikutnya

Kita kini mempunyai entropi dan tahu bahwa entropi total selalu bertambah dalam proses spontan. Untuk memakai pengetahuan ini dalam kimia, kita perlu menghitung entropi zat dan reaksi dengan teliti: bagaimana entropi berubah dengan suhu dan tekanan, berapa entropi mutlak suatu zat, dan berapa perubahan entropi suatu reaksi kimia. Bab 6 mengembangkan alat-alat itu, termasuk hukum ketiga termodinamika, yang memberi titik nol alami bagi entropi.

