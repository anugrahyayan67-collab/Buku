## 3.10 Ciri kinerja metode: kepekaan, batas deteksi, batas kuantitasi, rentang linear, selektivitas

Di laboratorium, dua metode memberi garis kalibrasi yang sama-sama lurus. Pada metode pertama, sedikit tambahan besi menghasilkan perubahan absorbansi yang besar. Namun, setiap kali blangko diukur, angkanya juga berubah cukup banyak. Untuk memilih metode yang dapat mengenali kadar besi yang rendah, kita perlu membandingkan perubahan sinyal akibat besi dengan variasi yang muncul bahkan saat besi tidak ditambahkan.

### Kepekaan

Pada Contoh 3.8, kenaikan kadar Fe sebesar 1 mg/L meningkatkan absorbansi rata-rata sekitar 0,1985. Kemiringan ini disebut **kepekaan kalibrasi**. Jika kita ingin menilai besarnya perubahan itu dibandingkan dengan derau pengukuran, kita bagi kemiringan *m* dengan simpangan baku sinyal *s* pada kadar yang sedang ditinjau. Hasilnya disebut **kepekaan analitik**, $\gamma=m/s$, dengan satuan L/mg untuk contoh besi.

Bayangkan penguatan elektronik membuat seluruh sinyal dan fluktuasinya menjadi dua kali semula. Garis kalibrasi kini dua kali lebih curam, tetapi nilai γ tetap. Kemampuan membedakan dua kadar yang berdekatan pun tidak membaik hanya karena skala tampilan berubah.

### Batas deteksi

Konsentrasi berapa yang masih dapat dikatakan "ada"? Pertanyaan ini adalah pertanyaan statistik. Blangko pun memberi sinyal yang berfluktuasi di sekitar reratanya $\bar{y}_\text{bl}$ dengan simpangan baku $s_\text{bl}$. Sinyal sampel yang sangat encer tumpang tindih dengan sebaran blangko. Kita harus memutuskan seberapa besar sinyal harus melampaui blangko sebelum kita berani menyatakan analit terdeteksi, dan keputusan itu dapat salah dengan dua cara (Gambar 3.8):

- **Positif palsu** (galat jenis I): blangko murni kebetulan memberi sinyal tinggi, dan kita menyatakan analit ada.
- **Negatif palsu** (galat jenis II): sampel benar-benar mengandung analit, tetapi sinyalnya kebetulan rendah, dan kita menyatakan tidak terdeteksi.

Bayangkan 100 pengukuran blangko. Kita bersedia menghadapi sekitar lima sinyal tinggi yang keliru dianggap sebagai deteksi. Dengan model normal dan simpangan baku σ yang diketahui, **ambang keputusan** satu sisi berada 1,645σ di atas rerata blangko. Yang dibandingkan dengan ambang ini adalah satu sinyal hasil pengamatan.

Sekarang bayangkan 100 pengukuran sampel encer yang sama. Jika rerata sinyalnya tepat di ambang tadi, kira-kira 50 hasil berada di bawah ambang. Agar hanya sekitar lima hasil yang luput, pusat sebaran sampel harus berada 1,645σ lebih tinggi lagi bila simpangan bakunya sama. Jarak kedua pusat menjadi **3,29σ**. Inilah model pada Gambar 3.8.

Dalam latihan, kita juga memakai taksiran praktis **3*s*** dengan *s* dari pengulangan blangko. Pada model ideal tadi, jarak 3σ memberi peluang negatif palsu sekitar 8,8 % karena luas di kiri ambang adalah $\Phi(1{,}645-3)$. Huruf Φ menyatakan luas kumulatif di bawah kurva normal baku. Untuk jumlah blangko terbatas, rerata dan simpangan baku pun ditaksir, sehingga angka risiko ideal ini tidak berlaku persis. Dengan respons naik dan kemiringan positif, taksiran praktisnya adalah

$$y_\text{BD} = \bar{y}_\text{bl} + 3s_\text{bl} \qquad c_\text{BD} = \frac{3s_\text{bl}}{m} \qquad \text{(3.15)}$$

Dalam persamaan (3.15), $y_\mathrm{BD}$ adalah taksiran **rerata sinyal** pada batas deteksi praktis. Untuk mendapatkan konsentrasi, kita mengurangi latar blangko lalu membagi selisih sinyal dengan kemiringan. Hubungan ini mengandaikan respons linear di dekat blangko dan intersep yang sesuai dengan rerata blangko.

**Batas deteksi** (BD, *limit of detection*, LOD) menggambarkan kemampuan metode mengenali analit pada kadar rendah dengan risiko kesalahan tertentu. Keputusan untuk satu pembacaan memakai ambang keputusan. Pada pendekatan 3*s*, bila simpangan baku sinyal tetap sebesar simpangan baku blangko, variasi relatif terhadap sinyal bersih masih sekitar 1/3 atau 33 %.

![Gambar 3.8 Ambang keputusan tetap di 1,645σ di atas rerata blangko. Luas jingga adalah peluang positif palsu. Luas biru adalah peluang negatif palsu. Ketika rerata sinyal sampel bergeser dari 3,29σ ke 3σ, luas biru bertambah meskipun ambang tetap.](fig/batas-deteksi.png)

### Batas kuantitasi

Untuk **mengukur** konsentrasi dengan ketelitian yang memadai, sinyal harus jauh di atas blangko. **Batas kuantitasi** (BK, *limit of quantitation*, LOQ) didefinisikan sebagai

$$c_\text{BK} = \frac{10\,s_\text{bl}}{m} \qquad \text{(3.16)}$$

Pada kadar ini, satu simpangan baku setara dengan sekitar sepersepuluh sinyal bersih jika derau tetap. Jadi, simpangan baku relatif yang diharapkan sekitar 10 %. Rumus ini memberi taksiran awal. Kita masih perlu memeriksa presisi dan bias menggunakan sampel berkadar rendah.

Saat membaca hasil, putuskan lebih dahulu apakah sinyal melampaui ambang keputusan. Jika belum, laporkan “tidak terdeteksi” beserta BD metode. Jika sudah, periksa apakah taksiran kadarnya mencapai BK. Dalam latihan ini, hasil positif di bawah BK dilaporkan sebagai “terdeteksi di bawah batas kuantitasi”. Untuk pekerjaan laboratorium, ikuti ketentuan pelaporan metode yang digunakan.

::: {.contoh}
**Contoh 3.12 · Batas deteksi dan batas kuantitasi metode fenantrolin**

Sepuluh pengukuran blangko metode fenantrolin (Contoh 3.8) memberi simpangan baku 0,0012 satuan absorbansi. Kemiringan kurva kalibrasi 0,1985 L/mg. Hitung BD dan BK. Apakah BK cukup rendah untuk menilai kadar di sekitar sasaran latihan 0,3 mg/L Fe?

**Perkiraan.** Satu simpangan baku blangko setara dengan sekitar 0,006 mg/L. Batas deteksi harus beberapa kali nilai itu dan batas kuantitasi lebih tinggi lagi.

**Penyelesaian.** Mula-mula ubah satu simpangan baku absorbansi menjadi konsentrasi. Pembagian 0,0012 dengan 0,1985 L/mg menghasilkan 0,00605 mg/L. Tiga kali nilai ini memberi taksiran BD, sedangkan sepuluh kalinya memberi taksiran BK.
$$c_\text{BD} = \frac{3 \times 0{,}0012}{0{,}1985} = 0{,}018\ \text{mg/L} \qquad c_\text{BK} = \frac{10 \times 0{,}0012}{0{,}1985} = 0{,}060\ \text{mg/L}$$

**Memahami hasil.** Sasaran 0,3 mg/L sekitar lima kali BK. Jika derau tetap, kontribusinya terhadap simpangan baku relatif pada kadar itu diperkirakan 0,00605/0,3 × 100 % ≈ 2 %. Namun, standar pertama yang mengandung besi pada Contoh 3.8 berkadar 1,00 mg/L. Sebelum memakai metode untuk mengambil keputusan di sekitar 0,3 mg/L, sertakan standar dan sampel kontrol di sekitar sasaran. Dengan demikian kita dapat memeriksa respons, bias, dan presisi di daerah yang paling penting bagi keputusan itu.
:::

::: {.otak}
**Otak-atik: blangko yang "sempurna"**

Sebuah spektrofotometer menampilkan absorbansi tiga angka di belakang koma, dan sepuluh pengukuran blangko semuanya terbaca 0,000. Simpangan bakunya nol. Apakah batas deteksinya nol?

Tentu tidak. Simpangan baku nol berarti fluktuasi blangko lebih kecil daripada resolusi tampilan, bukan berarti tidak ada fluktuasi. Batas deteksi yang dihitung dari blangko seperti itu tidak bermakna. Jalan keluarnya: ukur berulang kali sampel yang konsentrasinya rendah tetapi memberi sinyal yang jelas, misalnya 3–5 kali perkiraan batas deteksi, dan pakai simpangan bakunya sebagai pengganti $s_\text{bl}$. Cara ini juga lebih jujur, karena ia memasukkan galat penyiapan sampel yang tidak dialami blangko kalibrasi. Inilah cara yang dianjurkan banyak lembaga pengatur untuk menentukan batas deteksi metode.
:::

### Rentang linear dan rentang dinamis

Ketika detektor mendekati kejenuhan, tambahan analit yang sama menghasilkan kenaikan sinyal yang makin kecil. Garis lurus yang cocok pada konsentrasi rendah akhirnya memprediksi sinyal terlalu tinggi. Pada Gambar 3.9, **batas linearitas** (BL) ditetapkan saat penyimpangan relatif terhadap garis mencapai sekitar 5 %. Nilai 5 % di sini merupakan pilihan untuk ilustrasi.

Dalam gambar ini, **rentang kerja linear** untuk penetapan kadar membentang dari BK sampai BL. **Rentang dinamis** mencakup pula daerah melengkung selama perubahan kadar masih menghasilkan perubahan respons yang dapat dimanfaatkan. Di daerah itu kita memerlukan model kalibrasi yang sesuai dan sudah diuji. Pilihan lain ialah mengencerkan sampel, mengukur kembali di daerah linear, lalu mengembalikan hasil ke kadar asal memakai faktor pengenceran.

![Gambar 3.9 Garis putus-putus memperlihatkan respons yang diharapkan bila kemiringan tetap. Sesudah BL, kurva biru makin jauh di bawah garis tersebut. Di bawah BD, peluang analit luput dari deteksi meningkat. BK menandai awal rentang kuantitatif dalam ilustrasi ini.](fig/rentang.png)

### Selektivitas

**Selektivitas** adalah kemampuan metode mengukur analit tanpa terganggu oleh komponen lain. Di subbab 1.6 kita menyatakannya dengan koefisien selektivitas. Dalam praktik, selektivitas diperiksa dengan mengukur sinyal dari larutan yang mengandung pengganggu yang mungkin ada, dengan dan tanpa analit. Pengganggu yang memberi sinyal sendiri menimbulkan galat yang tidak dapat diperbaiki oleh adisi standar (Kuis cepat 3.8); yang dapat menolong adalah pemisahan (Bab 14–18), pereaksi penopeng (Bab 11), atau pengukuran pada kondisi yang lebih selektif.

::: {.kuis}
**Kuis cepat 3.10**

Metode A mempunyai kemiringan 0,50 dan $s_\text{bl}$ = 0,010; metode B kemiringan 0,10 dan $s_\text{bl}$ = 0,001 (satuan yang sama). Metode mana yang batas deteksinya lebih rendah?
:::

## 3.11 Validasi metode dan uji perolehan kembali

Metode yang cocok untuk menentukan besi dalam air sumur belum tentu memberikan hasil yang sama baiknya untuk besi dalam minuman berwarna. Warna bahan lain dapat menyumbang absorbansi pada panjang gelombang yang digunakan. Konsentrasi besi yang perlu diukur pun mungkin berbeda.

Laboratorium menetapkan lebih dahulu jenis sampel, rentang kadar, dan ketelitian yang diperlukan untuk keputusan yang akan diambil. Kegiatan mengumpulkan bukti bahwa metode memenuhi kebutuhan tersebut disebut **validasi metode**. Jika metode baku sudah divalidasi dan digunakan sesuai lingkupnya, laboratorium perlu memeriksa bahwa kinerja yang disyaratkan dapat dicapai dalam kondisi setempat. Pemeriksaan ini disebut **verifikasi**. Ciri yang diperiksa disesuaikan dengan tujuan pengukuran.

1. **Selektivitas/spesifisitas**: apakah pengganggu yang mungkin ada mempengaruhi hasil (subbab 3.10).
2. **Linearitas dan rentang kerja**: kurva kalibrasi dan residunya pada rentang yang akan dipakai (subbab 3.6).
3. **Akurasi (ketepatan)**: diperiksa dengan bahan acuan bersertifikat, dengan perbandingan terhadap metode yang sudah diakui (uji *t* berpasangan, subbab 2.10), atau dengan uji perolehan kembali.
4. **Presisi** pada tiga tingkat: **keterulangan** (analis, alat, dan hari yang sama), **presisi antara** (hari, analis, atau alat berbeda di laboratorium yang sama), dan **ketertiruan** (laboratorium berbeda) (subbab 2.3).
5. **Batas deteksi dan batas kuantitasi** (subbab 3.10).
6. **Ketahanan** (*robustness*): seberapa peka hasil terhadap perubahan kecil kondisi yang mungkin terjadi dalam praktik, misalnya pH ±0,2, suhu ±5 °C, waktu reaksi ±10 %, pemasok pereaksi yang berbeda. Metode yang hanya bekerja bila semua kondisi tepat sempurna akan gagal di tangan analis lain.

### Uji perolehan kembali

Ambil dua porsi yang setara dari sampel yang homogen. Biarkan porsi pertama seperti semula. Pada porsi kedua, tambahkan analit dalam jumlah yang diketahui sebelum tahap yang hendak diperiksa. Bila hasil porsi kedua lebih tinggi, sebagian dari hasil itu tetap berasal dari analit yang sudah ada dalam sampel. Karena itu, kita kurangi dahulu hasil porsi pertama.

Kenaikan yang terukur dibandingkan dengan kenaikan yang seharusnya kita peroleh. Perbandingan ini disebut **perolehan kembali** (*spike recovery*). Nyatakan ketiga kadar pada basis yang sama dan perhitungkan perubahan volume akibat penambahan standar. Dengan demikian, satuan pembilang dan penyebut saling menghapus.

$$\%\,\text{perolehan kembali} = \frac{c_\text{tambah+sampel} - c_\text{sampel}}{c_\text{ditambahkan}} \times 100 \qquad \text{(3.17)}$$

::: {.contoh}
**Contoh 3.13 · Perolehan kembali timbal dalam beras**

Beras dianalisis untuk timbal dengan destruksi gelombang mikro dan AAS tungku grafit. Sampel asli memberi 4,25 µg/kg (rerata ulangan). Porsi lain dari sampel yang sama ditambahi larutan standar sehingga kadarnya naik 5,00 µg/kg, lalu dianalisis dengan prosedur lengkap dan memberi 9,02 µg/kg. Hitung perolehan kembali.

**Perkiraan.** Jika seluruh tambahan terukur, kadar porsi kedua seharusnya 4,25 + 5,00 = 9,25 µg/kg. Hasil 9,02 µg/kg hanya kurang 0,23 µg/kg. Karena 0,23 sekitar seperduapuluh dari 5,00, kita memperkirakan perolehan kembali mendekati 95 %.

**Penyelesaian.** Kenaikan yang terukur sebesar 9,02 − 4,25 = 4,77 µg/kg. Kita bandingkan kenaikan ini dengan 5,00 µg/kg yang sengaja ditambahkan.
$$\%\,\text{perolehan kembali} = \frac{9{,}02 - 4{,}25}{5{,}00} \times 100 = 95{,}4\,\%$$

**Memahami hasil.** Selisih dari 100 % sebesar 4,6 poin persentase. Kehilangan saat destruksi atau penekanan sinyal oleh matriks dapat menurunkan perolehan kembali. Namun, sebelum memilih salah satu penjelasan itu, periksa seberapa besar variasi pengukuran.

Misalkan kedua hasil independen dan masing-masing memiliki ketidakpastian baku 0,30 µg/kg. Ketidakpastian baku selisihnya menjadi $\sqrt{0{,}30^2+0{,}30^2}\approx0{,}42$ µg/kg. Jika ketidakpastian tambahan diabaikan, nilai ini setara dengan sekitar 8,5 poin persentase pada perolehan kembali. Kekurangan 0,23 µg/kg tadi bahkan lebih kecil daripada satu ketidakpastian baku selisih. Untuk memutuskan kelayakan metode, gunakan hasil ulangan dan kriteria penerimaan yang ditetapkan sebelumnya untuk kadar dan matriks tersebut.
:::

Uji perolehan kembali mempunyai kelemahan yang harus disadari. Analit yang ditambahkan sebagai larutan berada di permukaan partikel sampel dan dalam bentuk kimia yang mudah larut, sedangkan analit asli mungkin terkunci di dalam kisi mineral atau terikat kuat pada protein. Perolehan kembali 100 % dari tambahan tidak menjamin bahwa analit asli terekstraksi sempurna. Karena itu bahan acuan bersertifikat dengan matriks alami tetap merupakan bukti akurasi yang lebih kuat.

### Seberapa presisi yang wajar? Terompet Horwitz

Pada 1980-an, William Horwitz mengumpulkan hasil ribuan uji banding antarlaboratorium dan menemukan pola yang mengejutkan: simpangan baku relatif ketertiruan ($\text{RSD}_R$, dalam persen) bergantung terutama pada **kadar** analit, dan hampir tidak pada jenis analit, matriks, atau metode. Hubungan empirisnya

$$\text{RSD}_R \approx 2^{\,1 - 0{,}5\log C}$$

Nilai *C* adalah fraksi massa dengan satuan massa yang sama pada pembilang dan penyebut. Hasil persamaan dibaca dalam persen. Sebagai contoh, 1 mg/kg berarti 1 mg dalam 1.000.000 mg bahan. Jadi *C* = 10⁻⁶ dan logaritma basis sepuluhnya −6. Pangkat pada angka dua menjadi 1 − 0,5(−6) = 4. Perkiraan simpangan baku relatif antarlaboratorium ialah 2⁴ % = 16 %.

Pada kadar 1 %, persamaan yang sama memberi 4 %. Setiap penurunan kadar seratus kali menaikkan perkiraan simpangan baku relatif dua kali. Karena itulah kurvanya melebar seperti terompet ke arah kadar rendah. Pada 1 µg/kg, persamaan asli memberi sekitar 45 %. Angka terakhir ini merupakan ekstrapolasi model klasik. Khususnya pada kadar sangat rendah, gunakan data kinerja dan ketentuan yang sesuai dengan metode untuk menetapkan batas penerimaan.

::: {.kuis}
**Kuis cepat 3.11**

(a) Hasil sampel sebelum penambahan standar 12,4 mg/L. Setelah penambahan setara dengan 10,0 mg/L, hasilnya 21,1 mg/L. Semua kadar sudah disetarakan ke volume yang sama. Hitung perolehan kembali. (b) Sebagai latihan terpisah, gunakan persamaan Horwitz asli untuk menaksir simpangan baku relatif antarlaboratorium pada fraksi massa 12 mg/kg.
:::

## 3.12 Jaminan mutu: kartu kendali dan uji banding antarlaboratorium

Sebulan setelah validasi, laboratorium mulai memakai pereaksi dari lot baru. Kebetulan pada minggu yang sama, hasil beberapa sampel juga sedikit meningkat. Untuk menilai apakah perubahan itu berasal dari sampel atau dari proses analisis, kita memerlukan bahan yang kadarnya diharapkan tetap dari hari ke hari.

Mengukur bahan seperti ini secara rutin merupakan bagian dari **pengendalian mutu** (*quality control*, QC). **Jaminan mutu** (*quality assurance*, QA) mencakup pula pelatihan analis, prosedur tertulis, kalibrasi, catatan dan audit yang memungkinkan laboratorium menelusuri kembali bagaimana hasil diperoleh.

### Kartu kendali

Bahan yang homogen, stabil, dan sedapat mungkin menyerupai sampel rutin disebut **sampel kontrol** bila digunakan untuk memantau proses ini. Laboratorium menganalisisnya bersama setiap kelompok sampel, lalu memetakan hasil menurut waktu pada **kartu kendali** (*control chart*). Dalam contoh berikut, garis tengah μ dan simpangan baku σ ditetapkan dari data terdahulu ketika proses stabil. Kita memakai dua pasang batas.

- **Batas peringatan** pada μ ± 2σ. Bila metode terkendali, sekitar 1 dari 22 hasil (4,6 %) wajar berada di luar batas ini.
- **Batas tindakan** pada μ ± 3σ. Hanya sekitar 3 dari 1000 hasil (0,27 %) berada di luar batas ini bila metode terkendali. Hasil di luar batas tindakan berarti analisis kelompok itu dihentikan, penyebabnya dicari, dan sampel-sampelnya dianalisis ulang.

Kartu kendali juga membaca **pola**, bukan hanya titik tunggal. Aturan yang umum dipakai menyatakan metode **tidak terkendali** bila: satu titik di luar batas tindakan; dua dari tiga titik berturut-turut di luar batas peringatan yang sama; sembilan titik berturut-turut di satu sisi garis tengah; atau enam titik berturut-turut terus naik atau terus turun. Aturan pola menangkap galat sistematik yang tumbuh pelan-pelan (larutan baku yang menguap, lampu yang melemah, kolom yang menua) jauh sebelum galat itu cukup besar untuk melampaui batas tindakan. Ambil satu kelompok sembilan titik independen yang sudah ditetapkan. Jika setiap titik sama mungkin berada di atas atau di bawah garis tengah, peluang sembilan titik semuanya di atas ialah (½)⁹ = 1/512. Aturan kita juga berbunyi bila sembilan titik semuanya di bawah. Kedua kejadian itu saling lepas, sehingga peluangnya 2/512 = 1/256 atau sekitar 0,39 %. Memantau banyak kelompok yang saling tumpang tindih dan beberapa aturan sekaligus mengubah peluang alarm palsu secara keseluruhan.

::: {.contoh}
**Contoh 3.14 · Membaca kartu kendali**

Sampel kontrol dengan μ = 10,00 mg/L dan σ = 0,15 mg/L dianalisis setiap hari. Hasil 20 hari berturut-turut (mg/L):

10,05; 9,92; 10,11; 9,98; 10,20; 9,87; 10,03; 9,95; 10,14; 10,06; 10,09; 10,12; 10,08; 10,17; 10,10; 10,21; 10,13; 10,33; 10,15; 10,48.

Tentukan batas-batasnya, dan kapan metode dinyatakan tidak terkendali.

**Perkiraan.** Batas peringatan dan batas tindakan terletak dua dan tiga simpangan baku dari 10,00, yaitu ±0,30 dan ±0,45 mg/L. Sekilas, hanya dua hasil terakhir (10,33 dan 10,48) yang mendekati batas itu. Namun dua belas hasil terakhir semuanya di atas 10,00, dan deretan panjang di satu sisi garis tengah biasanya sudah menandakan masalah sebelum satu titik pun melewati batas tindakan.

**Penyelesaian.** Dua simpangan baku setara dengan 2 × 0,15 = 0,30 mg/L. Batas peringatan terletak di 10,00 − 0,30 = 9,70 mg/L dan 10,00 + 0,30 = 10,30 mg/L. Untuk batas tindakan, jaraknya 3 × 0,15 = 0,45 mg/L. Kita memperoleh 9,55 dan 10,45 mg/L.

Baca grafik dari kiri ke kanan seperti yang dilakukan analis ketika menerima satu hasil baru setiap hari.

- Sampai hari ke-8, hasil bergantian di atas dan di bawah 10,00 mg/L. Pada hari ke-9, hasil 10,14 mg/L memulai deret baru di atas garis tengah.
- Hari ke-17 memberi 10,13 mg/L. Nilai ini masih di dalam batas peringatan. Namun, hitung semua titik sejak hari ke-9, termasuk kedua hari ujungnya. Ada 17 − 9 + 1 = **sembilan hasil berturut-turut** di atas garis tengah.
- Pada hari ke-18, nilai 10,33 mg/L melampaui batas peringatan atas. Hari ke-19 kembali di bawah batas itu. Pada hari ke-20, hasil 10,48 mg/L melampaui batas tindakan atas.

Dengan aturan yang sudah dipilih, sinyal pertama untuk menyelidiki proses muncul pada **hari ke-17**. Data tiga hari berikutnya ditampilkan untuk memperlihatkan apa yang akan terlewat jika kita hanya memperhatikan batas tindakan (Gambar 3.10).

**Memahami hasil.** Rerata delapan hari pertama sekitar 10,01 mg/L dan rerata dua belas hari terakhir sekitar 10,17 mg/L. Selisih 0,16 mg/L hampir sama dengan satu simpangan baku kontrol. Pergeseran sekecil ini mudah terlewat jika setiap hasil dibaca sendiri.

Telusuri catatan sejak hari ke-9, termasuk waktu pembuatan larutan standar, pergantian lot pereaksi dan pemeriksaan alat. Periksa hasil sampel yang mungkin terdampak sesuai prosedur laboratorium. Kartu kendali memberi petunjuk kapan perubahan mulai tampak. Untuk mengetahui penyebab dan pengaruhnya terhadap sampel lain, kita masih memerlukan pemeriksaan lanjutan.
:::

![Gambar 3.10 Kartu kendali dari Contoh 3.14. Garis tengah μ, batas peringatan (±2σ), dan batas tindakan (±3σ). Mulai hari ke-9 semua titik berada di atas garis tengah; aturan sembilan titik berturut-turut terpenuhi pada hari ke-17 (lingkaran), sebelum titik hari ke-20 melampaui batas tindakan.](fig/kartu-kendali.png)

::: {.ilmuwan}
**Jejak ilmuwan · Walter Shewhart dan memo satu halaman, 1924**

Pada awal 1920-an, Western Electric memproduksi peralatan telepon untuk seluruh jaringan Bell di Amerika Serikat. Para insinyurnya bergulat dengan masalah yang kini dikenal setiap analis: produk yang dibuat dengan cara yang "sama" tidak pernah persis sama. Kebiasaan saat itu adalah menyetel ulang mesin setiap kali sebuah produk menyimpang. Walter A. Shewhart, seorang fisikawan muda di bagian inspeksi, menyadari bahwa kebiasaan itu sering memperburuk keadaan: menyetel mesin karena simpangan acak justru menambah keragaman.

Pada 16 Mei 1924, Shewhart menulis memo sepanjang kira-kira satu halaman kepada atasannya. Sekitar sepertiga halaman itu berisi diagram sederhana: hasil pengukuran yang dialurkan terhadap waktu, di antara dua batas. Gagasannya adalah membedakan dua jenis keragaman. Keragaman karena **sebab kebetulan** (*chance causes*) melekat pada proses dan harus dibiarkan; keragaman karena **sebab yang dapat ditelusuri** (*assignable causes*) menandakan ada yang berubah dan harus dicari. Batas-batas pada diagram itu, yang ia tetapkan pada ±3σ dengan pertimbangan ekonomis, memisahkan keduanya. Shewhart kemudian bekerja di Bell Telephone Laboratories, dan menuliskan teorinya secara lengkap dalam buku *Economic Control of Quality of Manufactured Product* (1931).

*Pelajaran untuk kita:* kartu kendali adalah uji hipotesis yang dijalankan terus-menerus, sehari sekali, tanpa rumus yang rumit. Kekuatan gagasan Shewhart terletak pada pertanyaan yang ia ajukan: bukan "apakah hasil ini sempurna?", melainkan "apakah keragaman ini wajar untuk proses ini?". Analis yang bereaksi terhadap setiap simpangan kecil sama kelirunya dengan analis yang mengabaikan pola yang jelas.
:::

### Uji banding antarlaboratorium dan skor *z*

Sebuah laboratorium mungkin memperoleh hasil yang stabil selama berbulan-bulan walaupun semua hasilnya terlalu tinggi. Hal ini bisa terjadi jika garis tengah kartu kendali ditetapkan dari hasil laboratorium sendiri yang sudah mengandung bias. Dalam **uji profisiensi**, penyelenggara membagikan bahan yang sebanding kepada para peserta dan menetapkan nilai pembanding.

Untuk menilai besar penyimpangan, kurangi hasil laboratorium dengan nilai yang ditetapkan. Kemudian bagi selisih itu dengan simpangan baku yang dipilih penyelenggara untuk penilaian. Keduanya mempunyai satuan yang sama, sehingga **skor *z*** yang diperoleh tak berdimensi.

$$z = \frac{x - X}{\sigma_\text{p}} \qquad \text{(3.18)}$$

dengan *x* hasil laboratorium, *X* nilai yang ditetapkan penyelenggara (misalnya nilai acuan atau rerata kuat semua peserta), dan $\sigma_\text{p}$ simpangan baku untuk penilaian profisiensi (sering ditetapkan dari tujuan penggunaan atau dari persamaan Horwitz). Penilaian yang umum: |*z*| ≤ 2 memuaskan; 2 < |*z*| < 3 meragukan (tanda peringatan); |*z*| ≥ 3 tidak memuaskan (tanda tindakan). Batas ini sejajar dengan batas peringatan dan batas tindakan kartu kendali.

::: {.contoh}
**Contoh 3.15 · Menilai hasil uji profisiensi**

Dalam uji profisiensi seng dalam pakan ternak, nilai yang ditetapkan *X* = 52,3 mg/kg dan $\sigma_\text{p}$ = 2,1 mg/kg. Tiga laboratorium melaporkan 57,8; 49,6; dan 44,1 mg/kg. Nilailah kinerjanya.

**Perkiraan.** Setiap selisih sekitar 2,1 mg/kg menyumbang satu satuan skor. Hasil di atas nilai acuan harus memberi skor positif, hasil di bawahnya negatif.

**Penyelesaian.** Laboratorium pertama melaporkan kadar 57,8 − 52,3 = 5,5 mg/kg di atas nilai yang ditetapkan. Setiap 2,1 mg/kg setara dengan satu satuan skor. Gunakan pembagi yang sama untuk semua peserta dan pertahankan tanda selisih.
$$z_1 = \frac{57{,}8 - 52{,}3}{2{,}1} = 2{,}62 \qquad z_2 = \frac{49{,}6 - 52{,}3}{2{,}1} = -1{,}29 \qquad z_3 = \frac{44{,}1 - 52{,}3}{2{,}1} = -3{,}90$$

Hasil laboratorium 1 masuk kategori meragukan, laboratorium 2 memuaskan, dan laboratorium 3 tidak memuaskan. Pada Gambar 3.11, posisi terhadap garis nol menunjukkan arah penyimpangan dan warna batang menunjukkan kategorinya.

**Memahami hasil.** Laboratorium 3 memperoleh hasil 8,2 mg/kg di bawah nilai yang ditetapkan, atau sekitar 16 % terlalu rendah. Mulailah dengan memeriksa identitas sampel, satuan dan faktor pengenceran. Selanjutnya, periksa apakah destruksi sudah lengkap atau ada seng yang hilang selama pemindahan. Dokumentasikan temuan dan tindakan perbaikannya.

Skor +2,62 dari laboratorium 1 juga perlu diperhatikan. Pada model normal baku, sekitar 4,6 % pengamatan berada di luar ±2. Satu peringatan dapat muncul karena variasi acak. Bila penyimpangan positif berulang pada beberapa putaran, periksa kemungkinan bias yang menetap.
:::

![Gambar 3.11 Skor *z* dua puluh laboratorium peserta uji profisiensi seng dalam pakan (Contoh 3.15). Pita hijau: memuaskan; pita kuning: meragukan; di luar: tidak memuaskan. Laboratorium 1, 2, dan 3 dari contoh ditandai.](fig/skor-z.png)

::: {.terapan}
**Akreditasi laboratorium di Indonesia**

Laboratorium penguji dan kalibrasi di Indonesia diakreditasi oleh Komite Akreditasi Nasional (KAN) menurut standar SNI ISO/IEC 17025. Standar ini tidak menetapkan metode tertentu. Yang dituntutnya adalah sistem: metode yang divalidasi atau diverifikasi, alat yang terkalibrasi dan tertelusur ke satuan SI, ketidakpastian pengukuran yang diperkirakan, kendali mutu rutin seperti kartu kendali, partisipasi dalam uji profisiensi, rekaman yang dapat ditelusuri, dan audit berkala. Periksa apakah pengujian yang dimaksud tercantum dalam ruang lingkup akreditasi serta memenuhi persyaratan pihak yang akan memakai hasilnya. Hampir semua yang dipelajari di Bab 2 dan Bab 3 buku ini adalah bahan sehari-hari laboratorium seperti itu.
:::

::: {.inti}
**Inti**

Saat membaca hasil analisis, telusuri dasar angkanya. Residu membantu kita menilai kecocokan garis kalibrasi. Adisi standar membantu mengukur respons di dalam matriks sampel, sedangkan standar internal mengurangi pengaruh perubahan yang mengenai kedua sinyal dengan faktor sama.

Gunakan ambang keputusan untuk satu sinyal teramati, BD untuk menggambarkan kemampuan deteksi metode, dan BK untuk menilai kelayakan pelaporan kadar. Validasi, kartu kendali dan uji profisiensi memberi bukti yang saling melengkapi tentang kesesuaian metode, kestabilan proses dan kinerja terhadap acuan luar.
:::

::: {.kuis}
**Kuis cepat 3.12**

Sampel kontrol dengan μ = 25,0 dan σ = 0,4. Tiga hasil berturut-turut: 25,9; 24,8; 25,9. Apakah metode masih terkendali? Aturan mana yang kamu pakai?
:::

## Menuju bab berikutnya

Kembali ke dua laboratorium yang berselisih 0,05 poin persentase pada kadar tembaga. Kita bisa mulai dengan membagi satu larutan yang homogen dan mengirimkannya ke kedua laboratorium. Jika hasilnya sesuai, ulangi perbandingan dengan membagikan bijih homogen yang perlu mereka larutkan sendiri. Bila perbedaan baru muncul pada tahap kedua, kita punya alasan untuk memeriksa penyiapan sampel. Bila kedua perbandingan memberi hasil yang sesuai, telusuri cara masing-masing petugas mengambil bijih dari tongkang.

Pada setiap perbandingan, nilai selisih bersama ketidakpastiannya. Cara bertahap ini membantu kita menentukan bagian mana dari prosedur yang perlu diperiksa lebih lanjut.

Kurva kalibrasi membantu kita mengubah sinyal alat menjadi kadar tembaga dalam larutan. Agar angka itu juga menggambarkan kadar tembaga dalam bijih, kita perlu mengetahui apa yang terjadi pada tembaga sejak bijih dilarutkan dalam asam. Sebagian tembaga mungkin masih tertinggal dalam padatan, atau ion lain ikut bereaksi dengan pereaksi yang kita tambahkan.

Di sinilah kesetimbangan kimia mulai menentukan mutu analisis. Dengan memahami pengaruh pH dan pembentukan kompleks, kita dapat menilai seberapa lengkap suatu pengendapan berlangsung, seberapa tajam titik akhir titrasi, dan zat mana yang mungkin mengganggu pengukuran.

Di Bab 4 kita akan memakai prinsip **kesetimbangan kimia** untuk memahami keadaan yang sekilas membingungkan. Urine dapat berada dalam keadaan lewat jenuh terhadap kalsium oksalat, tetapi kristal tidak selalu langsung terbentuk. Kita akan mulai dengan membedakan kecenderungan suatu zat untuk mengendap dari laju terbentuknya endapan.
