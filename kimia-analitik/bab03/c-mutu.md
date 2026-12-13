## 3.10 Ciri kinerja metode: kepekaan, batas deteksi, batas kuantitasi, rentang linear, selektivitas

Di subbab 1.6 kita mengenal ciri kinerja metode secara kualitatif. Dengan statistika Bab 2 dan kalibrasi subbab 3.6–3.7, ciri-ciri itu kini dapat dihitung.

### Kepekaan

**Kepekaan kalibrasi** adalah kemiringan kurva kalibrasi, *m*: seberapa besar sinyal berubah untuk perubahan konsentrasi satu satuan. Pada Contoh 3.8, kepekaannya 0,1985 satuan absorbansi per mg/L. Kepekaan saja belum cukup untuk membandingkan metode. Alat yang kemiringannya dua kali lebih besar tetapi sinyalnya juga dua kali lebih bergoyang tidak lebih baik dalam membedakan dua konsentrasi yang berdekatan. Karena itu didefinisikan pula **kepekaan analitik** γ = *m*/*s*, perbandingan kemiringan terhadap simpangan baku sinyal; besaran ini tidak bergantung pada penguatan elektronik alat.

### Batas deteksi

Konsentrasi berapa yang masih dapat dikatakan "ada"? Pertanyaan ini adalah pertanyaan statistik. Blangko pun memberi sinyal yang berfluktuasi di sekitar reratanya $\bar{y}_\text{bl}$ dengan simpangan baku $s_\text{bl}$. Sinyal sampel yang sangat encer tumpang tindih dengan sebaran blangko. Kita harus memutuskan seberapa besar sinyal harus melampaui blangko sebelum kita berani menyatakan analit terdeteksi, dan keputusan itu dapat salah dengan dua cara (Gambar 3.8):

- **Positif palsu** (galat jenis I): blangko murni kebetulan memberi sinyal tinggi, dan kita menyatakan analit ada.
- **Negatif palsu** (galat jenis II): sampel benar-benar mengandung analit, tetapi sinyalnya kebetulan rendah, dan kita menyatakan tidak terdeteksi.

Bayangkan 100 pengukuran blangko. Kita bersedia menghadapi sekitar lima sinyal tinggi yang keliru dianggap sebagai deteksi. Dengan model normal dan simpangan baku σ yang diketahui, **ambang keputusan** satu sisi berada 1,645σ di atas rerata blangko. Yang dibandingkan dengan ambang ini adalah satu sinyal hasil pengamatan.

Sekarang bayangkan 100 pengukuran sampel encer yang sama. Jika rerata sinyalnya tepat di ambang tadi, kira-kira 50 hasil berada di bawah ambang. Agar hanya sekitar lima hasil yang luput, pusat sebaran sampel harus berada 1,645σ lebih tinggi lagi bila simpangan bakunya sama. Jarak kedua pusat menjadi **3,29σ**. Inilah model pada Gambar 3.8.

Dalam latihan, kita juga memakai taksiran praktis **3*s*** dengan *s* dari pengulangan blangko. Pada model ideal tadi, jarak 3σ memberi peluang negatif palsu sekitar 8,8 % karena luas di kiri ambang adalah $\Phi(1{,}645-3)$. Huruf Φ menyatakan luas kumulatif di bawah kurva normal baku. Untuk jumlah blangko terbatas, rerata dan simpangan baku pun ditaksir, sehingga angka risiko ideal ini tidak berlaku persis. Dengan respons naik dan kemiringan positif, taksiran praktisnya adalah

$$y_\text{BD} = \bar{y}_\text{bl} + 3s_\text{bl} \qquad c_\text{BD} = \frac{3s_\text{bl}}{m} \qquad \text{(3.15)}$$

**Batas deteksi** (BD, *limit of detection*, LOD) adalah konsentrasi terendah yang dapat dibedakan dari blangko dengan keyakinan yang wajar. Ia **bukan** konsentrasi yang dapat diukur dengan teliti. Pada konsentrasi sebesar batas deteksi, simpangan baku relatif hasilnya sekitar 1/3, yaitu 33 %.

![Gambar 3.8 Ambang keputusan tetap di 1,645σ di atas rerata blangko. Luas jingga adalah peluang positif palsu. Luas biru adalah peluang negatif palsu. Ketika rerata sinyal sampel bergeser dari 3,29σ ke 3σ, luas biru bertambah meskipun ambang tetap.](fig/batas-deteksi.png)

### Batas kuantitasi

Untuk **mengukur** konsentrasi dengan ketelitian yang memadai, sinyal harus jauh di atas blangko. **Batas kuantitasi** (BK, *limit of quantitation*, LOQ) didefinisikan sebagai

$$c_\text{BK} = \frac{10\,s_\text{bl}}{m} \qquad \text{(3.16)}$$

yaitu konsentrasi yang memberi simpangan baku relatif sekitar 10 %. Pisahkan keputusan deteksi dan kuantitasi. Jika sinyal melewati ambang keputusan namun taksiran kadar di bawah BK, laporkan terdeteksi di bawah BK menurut aturan metode ini. Jika sinyal tidak melewati ambang, laporkan tidak terdeteksi disertai BD metode. Selalu ikuti aturan pelaporan metode tervalidasi.

::: {.contoh}
**Contoh 3.12 · Batas deteksi dan batas kuantitasi metode fenantrolin**

Sepuluh pengukuran blangko metode fenantrolin (Contoh 3.8) memberi simpangan baku 0,0012 satuan absorbansi. Kemiringan kurva kalibrasi 0,1985 L/mg. Hitung BD dan BK. Apakah BK cukup rendah untuk menilai kadar di sekitar sasaran latihan 0,3 mg/L Fe?

**Perkiraan.** Satu simpangan baku blangko setara dengan sekitar 0,006 mg/L. Batas deteksi harus beberapa kali nilai itu dan batas kuantitasi lebih tinggi lagi.

**Penyelesaian.**
$$c_\text{BD} = \frac{3 \times 0{,}0012}{0{,}1985} = 0{,}018\ \text{mg/L} \qquad c_\text{BK} = \frac{10 \times 0{,}0012}{0{,}1985} = 0{,}060\ \text{mg/L}$$

**Memahami hasil.** Sasaran latihan 0,3 mg/L berada lima kali di atas batas kuantitasi, sehingga hasil di sekitar batas itu dapat diukur dengan simpangan baku relatif sekitar 2 % (0,0012/(0,1985 × 0,3) ≈ 2 %). Dari segi BK, metode ini menjanjikan. Sebelum mengambil keputusan, periksa pula bias, gangguan matriks dan ketidakpastian di sekitar sasaran. Pedoman praktis: batas kuantitasi sebaiknya tidak lebih dari sepertiga atau seperlima nilai yang harus diputuskan. Perhatikan juga bahwa batas deteksi bergantung pada $s_\text{bl}$, bukan pada besar sinyal blangko; blangko 0,050 yang stabil lebih baik daripada blangko 0,005 yang bergoyang ±0,005.
:::

::: {.otak}
**Otak-atik: blangko yang "sempurna"**

Sebuah spektrofotometer menampilkan absorbansi tiga angka di belakang koma, dan sepuluh pengukuran blangko semuanya terbaca 0,000. Simpangan bakunya nol. Apakah batas deteksinya nol?

Tentu tidak. Simpangan baku nol berarti fluktuasi blangko lebih kecil daripada resolusi tampilan, bukan berarti tidak ada fluktuasi. Batas deteksi yang dihitung dari blangko seperti itu tidak bermakna. Jalan keluarnya: ukur berulang kali sampel yang konsentrasinya rendah tetapi memberi sinyal yang jelas, misalnya 3–5 kali perkiraan batas deteksi, dan pakai simpangan bakunya sebagai pengganti $s_\text{bl}$. Cara ini juga lebih jujur, karena ia memasukkan galat penyiapan sampel yang tidak dialami blangko kalibrasi. Inilah cara yang dianjurkan banyak lembaga pengatur untuk menentukan batas deteksi metode.
:::

### Rentang linear dan rentang dinamis

Pada konsentrasi tinggi, hampir semua metode menyimpang dari garis lurus: hukum Beer berlaku untuk larutan encer, detektor jenuh, elektrode berperilaku tidak ideal. **Rentang linear** membentang dari batas kuantitasi sampai **batas linearitas**, konsentrasi ketika respons menyimpang dari garis lurus lebih dari batas yang ditetapkan (misalnya 5 %). Di atas batas linearitas, respons masih dapat bertambah dengan konsentrasi; rentang tempat ada respons yang dapat dipakai disebut **rentang dinamis** (Gambar 3.9). Kalibrasi di luar rentang linear masih mungkin dengan kurva lengkung, tetapi memerlukan lebih banyak standar. Cara yang lebih sederhana adalah mengencerkan sampel sampai masuk rentang linear.

![Gambar 3.9 Rentang kerja suatu metode. Respons lurus dari batas kuantitasi (BK) sampai batas linearitas (BL), lalu melengkung menuju kejenuhan. Di bawah batas deteksi (BD), analit tidak dapat dibedakan dari blangko.](fig/rentang.png)

### Selektivitas

**Selektivitas** adalah kemampuan metode mengukur analit tanpa terganggu oleh komponen lain. Di subbab 1.6 kita menyatakannya dengan koefisien selektivitas. Dalam praktik, selektivitas diperiksa dengan mengukur sinyal dari larutan yang mengandung pengganggu yang mungkin ada, dengan dan tanpa analit. Pengganggu yang memberi sinyal sendiri menimbulkan galat yang tidak dapat diperbaiki oleh adisi standar (Kuis cepat 3.8); yang dapat menolong adalah pemisahan (Bab 14–18), pereaksi penopeng (Bab 11), atau pengukuran pada kondisi yang lebih selektif.

::: {.kuis}
**Kuis cepat 3.10**

Metode A mempunyai kemiringan 0,50 dan $s_\text{bl}$ = 0,010; metode B kemiringan 0,10 dan $s_\text{bl}$ = 0,001 (satuan yang sama). Metode mana yang batas deteksinya lebih rendah?
:::

## 3.11 Validasi metode dan uji perolehan kembali

Sebelum metode dipakai untuk sampel nyata, laboratorium harus membuktikan bahwa metode itu **layak untuk tujuannya**. Proses pembuktian itu disebut **validasi metode**. Validasi bukan formalitas: ia adalah percobaan yang dirancang untuk mencari kelemahan metode sebelum kelemahan itu menghasilkan laporan yang salah. Ciri yang diperiksa (menurut pedoman yang umum dipakai, misalnya EURACHEM dan ICH) adalah:

1. **Selektivitas/spesifisitas**: apakah pengganggu yang mungkin ada mempengaruhi hasil (subbab 3.10).
2. **Linearitas dan rentang kerja**: kurva kalibrasi dan residunya pada rentang yang akan dipakai (subbab 3.6).
3. **Akurasi (ketepatan)**: diperiksa dengan bahan acuan bersertifikat, dengan perbandingan terhadap metode yang sudah diakui (uji *t* berpasangan, subbab 2.10), atau dengan uji perolehan kembali.
4. **Presisi** pada tiga tingkat: **keterulangan** (analis, alat, dan hari yang sama), **presisi antara** (hari, analis, atau alat berbeda di laboratorium yang sama), dan **ketertiruan** (laboratorium berbeda) (subbab 2.3).
5. **Batas deteksi dan batas kuantitasi** (subbab 3.10).
6. **Ketahanan** (*robustness*): seberapa peka hasil terhadap perubahan kecil kondisi yang mungkin terjadi dalam praktik, misalnya pH ±0,2, suhu ±5 °C, waktu reaksi ±10 %, pemasok pereaksi yang berbeda. Metode yang hanya bekerja bila semua kondisi tepat sempurna akan gagal di tangan analis lain.

### Uji perolehan kembali

Bila bahan acuan dengan matriks yang sesuai tidak tersedia, akurasi sering diperiksa dengan **uji perolehan kembali** (*spike recovery*). Sejumlah analit yang diketahui ditambahkan ("di-*spike*") ke sampel, lalu sampel asli dan sampel yang sudah ditambah dianalisis. **Perolehan kembali** adalah bagian dari tambahan yang ditemukan kembali:

$$\%\,\text{perolehan kembali} = \frac{c_\text{tambah+sampel} - c_\text{sampel}}{c_\text{ditambahkan}} \times 100 \qquad \text{(3.17)}$$

::: {.contoh}
**Contoh 3.13 · Perolehan kembali timbal dalam beras**

Beras dianalisis untuk timbal dengan destruksi gelombang mikro dan AAS tungku grafit. Sampel asli memberi 4,25 µg/kg (rerata ulangan). Porsi lain dari sampel yang sama ditambahi larutan standar sehingga kadarnya naik 5,00 µg/kg, lalu dianalisis dengan prosedur lengkap dan memberi 9,02 µg/kg. Hitung perolehan kembali.

**Perkiraan.** Sampel asli sudah mengandung timbal. Jika seluruh tambahan tertangkap, kenaikan hasil terhadap sampel asli seharusnya sama dengan kadar tambahan setelah penyamaan basis.

**Penyelesaian.**
$$\%\,\text{perolehan kembali} = \frac{9{,}02 - 4{,}25}{5{,}00} \times 100 = 95{,}4\,\%$$

**Memahami hasil.** Sekitar 4,6 % timbal yang ditambahkan tidak ditemukan kembali: mungkin hilang selama destruksi, atau sinyalnya sedikit ditekan oleh matriks. Apakah 95 % dapat diterima bergantung pada kadar dan tujuan. Pedoman yang umum memberi rentang yang makin lebar untuk kadar yang makin rendah; pada tingkat µg/kg, perolehan kembali sekitar 80–110 % biasanya dianggap memadai. Simpulan statistiknya juga perlu dicek: bila ketidakpastian kedua pengukuran masing-masing ±0,3 µg/kg, ketidakpastian selisihnya sekitar ±0,4 µg/kg atau ±8 % dari tambahan, sehingga 95,4 % tidak berbeda nyata dari 100 %.
:::

Uji perolehan kembali mempunyai kelemahan yang harus disadari. Analit yang ditambahkan sebagai larutan berada di permukaan partikel sampel dan dalam bentuk kimia yang mudah larut, sedangkan analit asli mungkin terkunci di dalam kisi mineral atau terikat kuat pada protein. Perolehan kembali 100 % dari tambahan tidak menjamin bahwa analit asli terekstraksi sempurna. Karena itu bahan acuan bersertifikat dengan matriks alami tetap merupakan bukti akurasi yang lebih kuat.

### Seberapa presisi yang wajar? Terompet Horwitz

Pada 1980-an, William Horwitz mengumpulkan hasil ribuan uji banding antarlaboratorium dan menemukan pola yang mengejutkan: simpangan baku relatif ketertiruan ($\text{RSD}_R$, dalam persen) bergantung terutama pada **kadar** analit, dan hampir tidak pada jenis analit, matriks, atau metode. Hubungan empirisnya

$$\text{RSD}_R \approx 2^{\,1 - 0{,}5\log C}$$

dengan *C* kadar sebagai fraksi massa (1 % = 10⁻², 1 mg/kg = 10⁻⁶). Pada kadar 1 % (*C* = 10⁻²), $\text{RSD}_R$ ≈ 4 %; pada 1 mg/kg, sekitar 16 %; pada 1 µg/kg, sekitar 45 %. Setiap kali kadar turun seratus kali, ketertiruan memburuk dua kali. Bila digambar, kurvanya melebar seperti terompet ke arah kadar rendah. Persamaan Horwitz dipakai sebagai patokan: metode yang presisinya jauh lebih buruk daripada ramalan Horwitz perlu diperbaiki, dan klaim presisi yang jauh lebih baik perlu dicurigai.

::: {.kuis}
**Kuis cepat 3.11**

Sampel tanpa tambahan memberi 12,4 mg/L; setelah ditambah 10,0 mg/L, hasilnya 21,1 mg/L. Hitung perolehan kembali. Dengan persamaan Horwitz, berapa $\text{RSD}_R$ yang wajar untuk kadar 12 mg/kg?
:::

## 3.12 Jaminan mutu: kartu kendali dan uji banding antarlaboratorium

Validasi membuktikan metode bekerja pada waktu ia divalidasi. Namun alat menua, lampu melemah, pereaksi berganti lot, analis berganti. Laboratorium memerlukan cara untuk membuktikan bahwa metode **tetap** bekerja setiap hari. Inilah tugas **pengendalian mutu** (*quality control*, QC): kegiatan rutin untuk memantau kinerja. **Jaminan mutu** (*quality assurance*, QA) adalah sistem yang lebih luas: prosedur tertulis, pelatihan, kalibrasi alat, catatan, audit, dan semua hal yang membuat laboratorium dapat menunjukkan kepada orang lain bahwa hasilnya dapat dipercaya.

### Kartu kendali

Alat QC yang paling sederhana dan paling kuat adalah **kartu kendali** (*control chart*). Sebuah **sampel kontrol**, yaitu bahan yang stabil dan homogen dengan kadar yang mirip sampel rutin, dianalisis bersama setiap kelompok sampel. Hasilnya dialurkan terhadap waktu pada grafik yang memuat garis tengah (rerata jangka panjang μ, dari setidaknya sekitar 20 pengukuran ketika metode terkendali) dan dua pasang batas:

- **Batas peringatan** pada μ ± 2σ. Bila metode terkendali, sekitar 1 dari 22 hasil (4,6 %) wajar berada di luar batas ini.
- **Batas tindakan** pada μ ± 3σ. Hanya sekitar 3 dari 1000 hasil (0,27 %) berada di luar batas ini bila metode terkendali. Hasil di luar batas tindakan berarti analisis kelompok itu dihentikan, penyebabnya dicari, dan sampel-sampelnya dianalisis ulang.

Kartu kendali juga membaca **pola**, bukan hanya titik tunggal. Aturan yang umum dipakai menyatakan metode **tidak terkendali** bila: satu titik di luar batas tindakan; dua dari tiga titik berturut-turut di luar batas peringatan yang sama; sembilan titik berturut-turut di satu sisi garis tengah; atau enam titik berturut-turut terus naik atau terus turun. Aturan pola menangkap galat sistematik yang tumbuh pelan-pelan (larutan baku yang menguap, lampu yang melemah, kolom yang menua) jauh sebelum galat itu cukup besar untuk melampaui batas tindakan. Ambil satu kelompok sembilan titik independen yang sudah ditetapkan. Jika setiap titik sama mungkin berada di atas atau di bawah garis tengah, peluang sembilan titik semuanya di atas ialah (½)⁹ = 1/512. Aturan kita juga berbunyi bila sembilan titik semuanya di bawah. Kedua kejadian itu saling lepas, sehingga peluangnya 2/512 = 1/256 atau sekitar 0,39 %. Memantau banyak kelompok yang saling tumpang tindih dan beberapa aturan sekaligus mengubah peluang alarm palsu secara keseluruhan.

::: {.contoh}
**Contoh 3.14 · Membaca kartu kendali**

Sampel kontrol dengan μ = 10,00 mg/L dan σ = 0,15 mg/L dianalisis setiap hari. Hasil 20 hari berturut-turut (mg/L):

10,05; 9,92; 10,11; 9,98; 10,20; 9,87; 10,03; 9,95; 10,14; 10,06; 10,09; 10,12; 10,08; 10,17; 10,10; 10,21; 10,13; 10,33; 10,15; 10,48.

Tentukan batas-batasnya, dan kapan metode dinyatakan tidak terkendali.

**Perkiraan.** Batas peringatan dan batas tindakan terletak dua dan tiga simpangan baku dari 10,00, yaitu ±0,30 dan ±0,45 mg/L. Sekilas, hanya dua hasil terakhir (10,33 dan 10,48) yang mendekati batas itu. Namun dua belas hasil terakhir semuanya di atas 10,00, dan deretan panjang di satu sisi garis tengah biasanya sudah menandakan masalah sebelum satu titik pun melewati batas tindakan.

**Penyelesaian.** Batas peringatan: 10,00 ± 0,30 = 9,70 dan 10,30. Batas tindakan: 10,00 ± 0,45 = 9,55 dan 10,45.

- Hari ke-18 (10,33) di atas batas peringatan, tetapi hari ke-17 dan ke-19 tidak; satu titik di luar batas peringatan masih wajar.
- Hari ke-20 (10,48) di atas batas tindakan: metode jelas tidak terkendali.
- Namun aturan pola sudah berbunyi lebih awal. Mulai hari ke-9, semua hasil di atas 10,00. Hari ke-17 adalah titik kesembilan berturut-turut di atas garis tengah.

Metode seharusnya dinyatakan tidak terkendali pada **hari ke-17**, tiga hari sebelum batas tindakan terlampaui (Gambar 3.10).

**Memahami hasil.** Delapan hari pertama berpusat di 10,01; dua belas hari terakhir di 10,17. Ada pergeseran sistematik sekitar +0,16 mg/L, kira-kira satu σ, sejak hari ke-9. Pergeseran sebesar itu tidak membuat satu titik pun keluar batas tindakan untuk waktu yang lama, dan setara dengan 1,6 % dari nilai kontrol. Periksa sampel lain sebelum menganggap semuanya mengalami bias relatif yang sama. Penyebab yang patut diperiksa: larutan standar yang dibuat ulang pada hari ke-9, pelarut standar yang menguap sehingga standar makin pekat, atau perubahan lot pereaksi. Inilah jawaban pertanyaan pembuka keenam: sepuluh hari berturut-turut "sedikit di atas" memang patut dikhawatirkan.
:::

![Gambar 3.10 Kartu kendali dari Contoh 3.14. Garis tengah μ, batas peringatan (±2σ), dan batas tindakan (±3σ). Mulai hari ke-9 semua titik berada di atas garis tengah; aturan sembilan titik berturut-turut terpenuhi pada hari ke-17 (lingkaran), sebelum titik hari ke-20 melampaui batas tindakan.](fig/kartu-kendali.png)

::: {.ilmuwan}
**Jejak ilmuwan · Walter Shewhart dan memo satu halaman, 1924**

Pada awal 1920-an, Western Electric memproduksi peralatan telepon untuk seluruh jaringan Bell di Amerika Serikat. Para insinyurnya bergulat dengan masalah yang kini dikenal setiap analis: produk yang dibuat dengan cara yang "sama" tidak pernah persis sama. Kebiasaan saat itu adalah menyetel ulang mesin setiap kali sebuah produk menyimpang. Walter A. Shewhart, seorang fisikawan muda di bagian inspeksi, menyadari bahwa kebiasaan itu sering memperburuk keadaan: menyetel mesin karena simpangan acak justru menambah keragaman.

Pada 16 Mei 1924, Shewhart menulis memo sepanjang kira-kira satu halaman kepada atasannya. Sekitar sepertiga halaman itu berisi diagram sederhana: hasil pengukuran yang dialurkan terhadap waktu, di antara dua batas. Gagasannya adalah membedakan dua jenis keragaman. Keragaman karena **sebab kebetulan** (*chance causes*) melekat pada proses dan harus dibiarkan; keragaman karena **sebab yang dapat ditelusuri** (*assignable causes*) menandakan ada yang berubah dan harus dicari. Batas-batas pada diagram itu, yang ia tetapkan pada ±3σ dengan pertimbangan ekonomis, memisahkan keduanya. Shewhart kemudian bekerja di Bell Telephone Laboratories, dan menuliskan teorinya secara lengkap dalam buku *Economic Control of Quality of Manufactured Product* (1931).

*Pelajaran untuk kita:* kartu kendali adalah uji hipotesis yang dijalankan terus-menerus, sehari sekali, tanpa rumus yang rumit. Kekuatan gagasan Shewhart terletak pada pertanyaan yang ia ajukan: bukan "apakah hasil ini sempurna?", melainkan "apakah keragaman ini wajar untuk proses ini?". Analis yang bereaksi terhadap setiap simpangan kecil sama kelirunya dengan analis yang mengabaikan pola yang jelas.
:::

### Uji banding antarlaboratorium dan skor *z*

Kartu kendali menangkap perubahan di dalam laboratorium, tetapi tidak dapat menangkap galat sistematik yang sudah ada sejak awal: bila nilai μ sampel kontrol itu sendiri bias, kartu kendali akan dengan setia mengendalikan hasil yang bias. Pemeriksaan dari luar diperlukan. Dalam **uji profisiensi**, penyelenggara mengirim bahan yang sama ke banyak laboratorium. Setiap laboratorium menganalisis dan melaporkan hasilnya, lalu kinerjanya dinilai dengan **skor *z***:

$$z = \frac{x - X}{\sigma_\text{p}} \qquad \text{(3.18)}$$

dengan *x* hasil laboratorium, *X* nilai yang ditetapkan penyelenggara (misalnya nilai acuan atau rerata kuat semua peserta), dan $\sigma_\text{p}$ simpangan baku untuk penilaian profisiensi (sering ditetapkan dari tujuan penggunaan atau dari persamaan Horwitz). Penilaian yang umum: |*z*| ≤ 2 memuaskan; 2 < |*z*| < 3 meragukan (tanda peringatan); |*z*| ≥ 3 tidak memuaskan (tanda tindakan). Batas ini sejajar dengan batas peringatan dan batas tindakan kartu kendali.

::: {.contoh}
**Contoh 3.15 · Menilai hasil uji profisiensi**

Dalam uji profisiensi seng dalam pakan ternak, nilai yang ditetapkan *X* = 52,3 mg/kg dan $\sigma_\text{p}$ = 2,1 mg/kg. Tiga laboratorium melaporkan 57,8; 49,6; dan 44,1 mg/kg. Nilailah kinerjanya.

**Perkiraan.** Setiap selisih sekitar 2,1 mg/kg menyumbang satu satuan skor. Hasil di atas nilai acuan harus memberi skor positif, hasil di bawahnya negatif.

**Penyelesaian.**
$$z_1 = \frac{57{,}8 - 52{,}3}{2{,}1} = 2{,}62 \qquad z_2 = \frac{49{,}6 - 52{,}3}{2{,}1} = -1{,}29 \qquad z_3 = \frac{44{,}1 - 52{,}3}{2{,}1} = -3{,}90$$

Laboratorium 1: meragukan. Laboratorium 2: memuaskan. Laboratorium 3: tidak memuaskan.

**Memahami hasil.** Laboratorium 3 harus menyelidiki penyebabnya dan mendokumentasikan tindakan perbaikan; hasil −16 % ini mungkin karena destruksi yang tidak lengkap atau kehilangan selama pengabuan kering (subbab 3.4). Laboratorium 1 belum tentu bermasalah, karena 1 dari 22 laboratorium yang baik pun wajar mendapat |*z*| > 2. Namun bila skor *z* yang meragukan berulang di beberapa putaran dengan tanda yang sama, itu tanda galat sistematik. Yang dilihat, sekali lagi, adalah polanya.
:::

![Gambar 3.11 Skor *z* dua puluh laboratorium peserta uji profisiensi seng dalam pakan (Contoh 3.15). Pita hijau: memuaskan; pita kuning: meragukan; di luar: tidak memuaskan. Laboratorium 1, 2, dan 3 dari contoh ditandai.](fig/skor-z.png)

::: {.terapan}
**Akreditasi laboratorium di Indonesia**

Laboratorium penguji dan kalibrasi di Indonesia diakreditasi oleh Komite Akreditasi Nasional (KAN) menurut standar SNI ISO/IEC 17025. Standar ini tidak menetapkan metode tertentu. Yang dituntutnya adalah sistem: metode yang divalidasi atau diverifikasi, alat yang terkalibrasi dan tertelusur ke satuan SI, ketidakpastian pengukuran yang diperkirakan, kendali mutu rutin seperti kartu kendali, partisipasi dalam uji profisiensi, rekaman yang dapat ditelusuri, dan audit berkala. Periksa apakah pengujian yang dimaksud tercantum dalam ruang lingkup akreditasi serta memenuhi persyaratan pihak yang akan memakai hasilnya. Hampir semua yang dipelajari di Bab 2 dan Bab 3 buku ini adalah bahan sehari-hari laboratorium seperti itu.
:::

::: {.inti}
**Inti**

Kalibrasi menerjemahkan sinyal menjadi konsentrasi. Garis kuadrat terkecil melalui pusat data; ketidakpastian konsentrasi yang dibaca dari kurva paling kecil di pusat dan membesar ke ujung, dan residu (bukan *r*) adalah alat untuk menilai kurva. Adisi standar mengatasi efek matriks dengan mengkalibrasi di dalam sampel; standar internal mengatasi sinyal yang tidak stabil dengan memakai perbandingan. Gunakan ambang keputusan untuk menilai sinyal teramati. BD memperkirakan kemampuan deteksi metode, sedangkan BK berkaitan dengan ketelitian pengukuran kadar. Validasi membuktikan metode layak; kartu kendali membuktikannya setiap hari; uji profisiensi membuktikannya di hadapan laboratorium lain.
:::

::: {.kuis}
**Kuis cepat 3.12**

Sampel kontrol dengan μ = 25,0 dan σ = 0,4. Tiga hasil berturut-turut: 25,9; 24,8; 25,9. Apakah metode masih terkendali? Aturan mana yang kamu pakai?
:::

## Menuju bab berikutnya

Kita kembali ke tongkang berisi 5000 ton bijih tembaga. Angka kadar tembaga yang akhirnya disepakati penjual dan pembeli tidak lahir dari satu alat yang hebat, tetapi dari satu rantai: rencana sampling yang menentukan berapa banyak dan dari mana contoh diambil, pengecilan sampel yang tidak membuang bagian penting, pelarutan yang tidak menghilangkan analit, kalibrasi dengan standar yang dapat ditelusuri, blangko dan sampel kontrol yang membuktikan metode bekerja hari itu, dan uji banding yang membuktikan dua laboratorium sepakat. Setiap mata rantai mempunyai ketidakpastiannya sendiri, dan Bab 2 memberi kita cara menjumlahkannya.

Sampai di sini kita memperlakukan metode analisis hampir sebagai kotak hitam: sampel masuk, sinyal keluar, kalibrasi menerjemahkan. Padahal di dalam kotak itu bekerja kimia. Bijih dilarutkan dalam asam; tembaga diendapkan, dititrasi, atau dikomplekskan; pH diatur dengan penyangga; ion pengganggu ditopengi dengan ligan. Apakah endapan benar-benar lengkap? Apakah titik akhir titrasi tajam? Mengapa pengotor tertentu mengganggu dan yang lain tidak?

Pertanyaan-pertanyaan itu adalah pertanyaan **kesetimbangan kimia**, pokok Bab 4. Bab itu dimulai dengan teka-teki dari tubuh kita sendiri: urine yang menurut hitungan sederhana sudah ratusan kali lewat jenuh terhadap kalsium oksalat, tetapi pada kebanyakan orang tidak membentuk batu ginjal.
