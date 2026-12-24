## 3.10 Ciri kinerja metode: kepekaan, batas deteksi, batas kuantitasi, rentang linear, selektivitas

Di laboratorium, dua metode memberi garis kalibrasi yang sama-sama lurus. Pada metode pertama, sedikit tambahan besi menghasilkan perubahan absorbansi yang besar. Namun, setiap kali blangko diukur, angkanya juga berubah cukup banyak. Untuk memilih metode yang dapat mengenali kadar besi yang rendah, kita perlu membandingkan perubahan sinyal akibat besi dengan variasi yang muncul bahkan saat besi tidak ditambahkan.

### Kepekaan

Pada Contoh 3.8, kenaikan kadar Fe sebesar 1 mg/L meningkatkan absorbansi rata-rata sekitar 0,1985. Kemiringan ini disebut **kepekaan kalibrasi**. Jika kita ingin menilai besarnya perubahan itu dibandingkan dengan derau pengukuran, kita bagi kemiringan *m* dengan simpangan baku sinyal *s* pada kadar yang sedang ditinjau. Hasilnya disebut **kepekaan analitik**, $\gamma=m/s$, dengan satuan L/mg untuk contoh besi.

Bayangkan penguatan elektronik membuat seluruh sinyal dan fluktuasinya menjadi dua kali semula. Garis kalibrasi kini dua kali lebih curam, tetapi nilai γ tetap. Kemampuan membedakan dua kadar yang berdekatan pun tidak membaik hanya karena skala tampilan berubah.

### Batas deteksi

Bayangkan kita menerima satu tabung berisi blangko dan satu lagi berisi larutan besi yang sangat encer. Jika blangko kita ukur berulang kali, sinyalnya berfluktuasi di sekitar rerata $\bar{y}_\text{bl}$ dengan simpangan baku $s_\text{bl}$. Beberapa bacaan dari larutan besi mungkin masih berada di antara bacaan blangko. Seberapa tinggi sinyal harus naik sebelum kita menyatakan bahwa besi terdeteksi? Pada Gambar 3.8, perhatikan dua daerah berwarna yang menunjukkan dua kemungkinan kekeliruan dalam mengambil keputusan ini.

- **Positif palsu** (galat jenis I) terjadi bila blangko murni kebetulan memberi sinyal tinggi, lalu kita menyatakan bahwa analit ada.
- **Negatif palsu** (galat jenis II) terjadi bila sampel benar-benar mengandung analit, tetapi sinyalnya kebetulan rendah, lalu kita menyatakan analit tidak terdeteksi.

Bayangkan 100 pengukuran blangko. Kita bersedia menghadapi sekitar lima sinyal tinggi yang keliru dianggap sebagai deteksi. Dengan model normal dan simpangan baku σ yang diketahui, **ambang keputusan** satu sisi berada 1,645σ di atas rerata blangko. Yang dibandingkan dengan ambang ini adalah satu sinyal hasil pengamatan.

Sekarang bayangkan 100 pengukuran sampel encer yang sama. Jika rerata sinyalnya tepat di ambang tadi, kira-kira 50 hasil berada di bawah ambang. Agar hanya sekitar lima hasil yang luput, pusat sebaran sampel harus berada 1,645σ lebih tinggi lagi bila simpangan bakunya sama. Jarak kedua pusat menjadi **3,29σ**. Inilah model pada Gambar 3.8.

Dalam latihan, kita juga memakai taksiran praktis **3*s*** dengan *s* dari pengulangan blangko. Pada model ideal tadi, jarak 3σ memberi peluang negatif palsu sekitar 8,8 % karena luas di kiri ambang adalah $\Phi(1{,}645-3)$. Huruf Φ menyatakan luas kumulatif di bawah kurva normal baku. Untuk jumlah blangko terbatas, rerata dan simpangan baku pun ditaksir, sehingga angka risiko ideal ini tidak berlaku persis. Dengan respons naik dan kemiringan positif, taksiran praktisnya adalah

$$y_\text{BD} = \bar{y}_\text{bl} + 3s_\text{bl} \qquad c_\text{BD} = \frac{3s_\text{bl}}{m} \qquad \text{(3.15)}$$

Dalam persamaan (3.15), $y_\mathrm{BD}$ adalah taksiran **rerata sinyal** pada batas deteksi praktis. Untuk mendapatkan konsentrasi, kita mengurangi latar blangko lalu membagi selisih sinyal dengan kemiringan. Hubungan ini mengandaikan respons linear di dekat blangko dan intersep yang sesuai dengan rerata blangko.

**Batas deteksi** (BD, *limit of detection*, LOD) menggambarkan kemampuan metode mengenali analit pada kadar rendah dengan risiko kesalahan tertentu. Keputusan untuk satu pembacaan memakai ambang keputusan. Pada pendekatan 3*s*, bila simpangan baku sinyal tetap sebesar simpangan baku blangko, variasi relatif terhadap sinyal bersih masih sekitar 1/3 atau 33 %.

![Gambar 3.8 Ambang keputusan tetap di 1,645σ di atas rerata blangko. Luas jingga adalah peluang positif palsu. Luas biru adalah peluang negatif palsu. Ketika rerata sinyal sampel bergeser dari 3,29σ ke 3σ, luas biru bertambah meskipun ambang tetap.](fig/batas-deteksi.png)

### Batas kuantitasi

Jika simpangan baku relatif sebesar itu terlalu besar untuk tujuan analisis kita, seberapa jauh sinyal perlu naik agar kadar dapat diukur dengan lebih teliti? Dalam latihan ini kita menaksir **batas kuantitasi** (BK, *limit of quantitation*, LOQ) dengan memilih sinyal bersih sebesar sepuluh kali simpangan baku blangko. Untuk mengubahnya menjadi konsentrasi, kita bagi dengan kemiringan garis kalibrasi.

$$c_\text{BK} = \frac{10\,s_\text{bl}}{m} \qquad \text{(3.16)}$$

Pada kadar ini, satu simpangan baku setara dengan sekitar sepersepuluh sinyal bersih jika derau tetap. Jadi, simpangan baku relatif yang diharapkan sekitar 10 %. Rumus ini memberi taksiran awal. Kita masih perlu memeriksa presisi dan bias menggunakan sampel berkadar rendah.

Saat membaca hasil, putuskan lebih dahulu apakah sinyal melampaui ambang keputusan. Jika belum, laporkan “tidak terdeteksi” beserta BD metode. Jika sudah, periksa apakah taksiran kadarnya mencapai BK. Dalam latihan ini, hasil positif di bawah BK dilaporkan sebagai “terdeteksi di bawah batas kuantitasi”. Untuk pekerjaan laboratorium, ikuti ketentuan pelaporan metode yang digunakan.

::: {.contoh}
**Contoh 3.12 · Batas deteksi dan batas kuantitasi metode fenantrolin**

Sepuluh pengukuran blangko metode fenantrolin (Contoh 3.8) memberi simpangan baku 0,0012 satuan absorbansi. Kemiringan kurva kalibrasi 0,1985 L/mg. Hitung BD dan BK. Apakah BK cukup rendah untuk menilai kadar di sekitar sasaran latihan 0,3 mg/L Fe?

**Perkiraan.** Satu simpangan baku blangko setara dengan sekitar 0,006 mg/L. Batas deteksi harus beberapa kali nilai itu dan batas kuantitasi lebih tinggi lagi.

**Penyelesaian.** Simpangan baku blangko menggambarkan sebaran absorbansi yang kita peroleh meskipun tidak ada besi yang sengaja ditambahkan. Berapa kenaikan kadar besi yang akan menaikkan absorbansi sebesar satu simpangan baku itu? Karena kemiringan kurva menyatakan kenaikan absorbansi per satuan kadar, kita bagi 0,0012 dengan 0,1985 L/mg dan memperoleh 0,00605 mg/L. Tiga kali nilai ini memberi taksiran BD, sedangkan sepuluh kalinya memberi taksiran BK.
$$c_\text{BD} = \frac{3 \times 0{,}0012}{0{,}1985} = 0{,}018\ \text{mg/L} \qquad c_\text{BK} = \frac{10 \times 0{,}0012}{0{,}1985} = 0{,}060\ \text{mg/L}$$

**Memahami hasil.** Sasaran 0,3 mg/L sekitar lima kali BK. Jika derau tetap, kontribusinya terhadap simpangan baku relatif pada kadar itu diperkirakan 0,00605/0,3 × 100 % ≈ 2 %. Namun, standar pertama yang mengandung besi pada Contoh 3.8 berkadar 1,00 mg/L. Sebelum memakai metode untuk mengambil keputusan di sekitar 0,3 mg/L, sertakan standar dan sampel kontrol di sekitar sasaran. Dengan demikian kita dapat memeriksa respons, bias, dan presisi di daerah yang paling penting bagi keputusan itu.
:::

::: {.otak}
**Otak-atik: blangko yang "sempurna"**

Sebuah spektrofotometer menampilkan absorbansi tiga angka di belakang koma, dan sepuluh pengukuran blangko semuanya terbaca 0,000. Simpangan bakunya nol. Apakah batas deteksinya nol?

Sepuluh angka yang ditampilkan memang sama, tetapi beberapa nilai absorbansi yang sedikit berbeda dapat dibulatkan menjadi 0,000. Dari tampilan itu kita belum tahu seberapa besar fluktuasi sebenarnya. Jika kita memasukkan nol ke persamaan (3.15), kita akan memperoleh kesan keliru bahwa alat dapat mendeteksi kadar sekecil apa pun.

Salah satu cara menaksir variasi di daerah kadar rendah adalah mengukur sampel yang masih memberi sinyal jelas, misalnya pada 3–5 kali perkiraan awal batas deteksi. Jika variasi sinyalnya sebanding dengan variasi di dekat blangko, simpangan bakunya dapat dipakai sebagai taksiran pengganti $s_\text{bl}$ sesuai metode yang digunakan. Untuk menyertakan variasi penyiapan sampel, siapkan setiap porsi secara independen sejak awal. Mengulang pembacaan satu larutan hanya mengukur variasi pada tahap pembacaan.
:::

### Rentang linear dan rentang dinamis

Ketika detektor mendekati kejenuhan, tambahan analit yang sama menghasilkan kenaikan sinyal yang makin kecil. Garis lurus yang cocok pada konsentrasi rendah akhirnya memprediksi sinyal terlalu tinggi. Pada Gambar 3.9, **batas linearitas** (BL) ditetapkan saat penyimpangan relatif terhadap garis mencapai sekitar 5 %. Nilai 5 % di sini merupakan pilihan untuk ilustrasi.

Dalam gambar ini, **rentang kerja linear** untuk penetapan kadar membentang dari BK sampai BL. **Rentang dinamis** mencakup pula daerah melengkung selama perubahan kadar masih menghasilkan perubahan respons yang dapat dimanfaatkan. Di daerah itu kita memerlukan model kalibrasi yang sesuai dan sudah diuji. Pilihan lain adalah mengencerkan sampel, mengukur kembali di daerah linear, lalu mengembalikan hasil ke kadar asal memakai faktor pengenceran.

![Gambar 3.9 Garis putus-putus memperlihatkan respons yang diharapkan bila kemiringan tetap. Sesudah BL, kurva biru makin jauh di bawah garis tersebut. Di bawah BD, peluang analit luput dari deteksi meningkat. BK menandai awal rentang kuantitatif dalam ilustrasi ini.](fig/rentang.png)

### Selektivitas

Kita dapat memeriksa **selektivitas** dengan menyiapkan larutan yang mengandung zat yang diduga mengganggu pengukuran. Ukur dahulu larutan itu tanpa analit, kemudian ukur lagi setelah menambahkan analit dalam jumlah yang diketahui. Bacaan pertama membantu kita mengenali sinyal dari pengganggu itu sendiri. Dengan membandingkan kenaikan sinyal terhadap kenaikan dalam larutan tanpa pengganggu, kita juga dapat melihat apakah respons terhadap analit berubah.

Makin kecil pengaruh komponen lain terhadap hasil pengukuran analit, makin selektif metode tersebut. Di subbab 1.6 kita menyatakan pengaruh ini dengan koefisien selektivitas. Jika pengganggu memberi sinyal sendiri, adisi standar saja tidak dapat memisahkan sinyal itu dari sinyal analit (Kuis cepat 3.8). Kita dapat mempertimbangkan pemisahan (Bab 14–18), penggunaan pereaksi penopeng (Bab 11), atau pemilihan kondisi pengukuran yang lebih selektif.

::: {.kuis}
**Kuis cepat 3.10**

Metode A mempunyai kemiringan 0,50 dan $s_\text{bl}$ = 0,010; metode B kemiringan 0,10 dan $s_\text{bl}$ = 0,001 (satuan yang sama). Metode mana yang batas deteksinya lebih rendah?
:::

## 3.11 Validasi metode dan uji perolehan kembali

Metode yang cocok untuk menentukan besi dalam air sumur belum tentu memberikan hasil yang sama baiknya untuk besi dalam minuman berwarna. Warna bahan lain dapat menyumbang absorbansi pada panjang gelombang yang digunakan. Konsentrasi besi yang perlu diukur pun mungkin berbeda.

Laboratorium menetapkan lebih dahulu jenis sampel, rentang kadar, dan ketelitian yang diperlukan untuk keputusan yang akan diambil. Kegiatan mengumpulkan bukti bahwa metode memenuhi kebutuhan tersebut disebut **validasi metode**. Jika metode baku sudah divalidasi dan digunakan sesuai lingkupnya, laboratorium perlu memeriksa bahwa kinerja yang disyaratkan dapat dicapai dalam kondisi setempat. Pemeriksaan ini disebut **verifikasi**. Ciri yang diperiksa disesuaikan dengan tujuan pengukuran.

1. **Selektivitas/spesifisitas** diperiksa dengan menilai apakah zat pengganggu yang mungkin ada dalam sampel memengaruhi hasil (subbab 3.10).
2. **Linearitas dan rentang kerja** diperiksa melalui kurva kalibrasi dan residunya pada rentang yang akan dipakai (subbab 3.6).
3. **Akurasi (ketepatan)** diperiksa dengan bahan acuan bersertifikat, dengan perbandingan terhadap metode yang sudah diakui (uji *t* berpasangan, subbab 2.10), atau dengan uji perolehan kembali.
4. **Presisi** diperiksa pada tiga tingkat (subbab 2.3). **Keterulangan** dinilai dengan analis, alat, dan hari yang sama, **presisi antara** dengan hari, analis, atau alat berbeda di laboratorium yang sama, dan **ketertiruan** dengan laboratorium yang berbeda.
5. **Batas deteksi dan batas kuantitasi** ditaksir dari blangko dan sampel berkadar rendah (subbab 3.10).
6. **Ketangguhan** (*robustness*) diuji dengan sengaja mengubah sedikit kondisi yang mungkin berbeda dalam praktik, misalnya pH ±0,2, suhu ±5 °C atau waktu reaksi ±10 %. Kita juga dapat membandingkan pereaksi dari pemasok yang berbeda. Jika perubahan kecil sudah menggeser hasil secara berarti, kondisi tersebut perlu dikendalikan lebih ketat.

### Uji perolehan kembali

Ambil dua porsi yang setara dari sampel yang homogen. Biarkan porsi pertama seperti semula. Pada porsi kedua, tambahkan analit dalam jumlah yang diketahui sebelum tahap yang hendak diperiksa. Bila hasil porsi kedua lebih tinggi, sebagian dari hasil itu tetap berasal dari analit yang sudah ada dalam sampel. Karena itu, kita kurangi dahulu hasil porsi pertama.

Kenaikan yang terukur dibandingkan dengan kenaikan yang seharusnya kita peroleh. Perbandingan ini disebut **perolehan kembali** (*spike recovery*). Nyatakan ketiga kadar pada basis yang sama dan perhitungkan perubahan volume akibat penambahan standar. Dengan demikian, satuan pembilang dan penyebut saling menghapus.

$$\%\,\text{perolehan kembali} = \frac{c_\text{tambah+sampel} - c_\text{sampel}}{c_\text{ditambahkan}} \times 100 \qquad \text{(3.17)}$$

::: {.contoh}
**Contoh 3.13 · Perolehan kembali timbal dalam beras**

Beras dianalisis untuk timbal dengan destruksi gelombang mikro dan AAS tungku grafit. Sampel asli memberi 4,25 µg/kg (rerata ulangan). Porsi lain dari sampel yang sama ditambahi larutan standar sehingga kadarnya naik 5,00 µg/kg, lalu dianalisis dengan prosedur lengkap dan memberi 9,02 µg/kg. Hitung perolehan kembali.

**Perkiraan.** Jika seluruh tambahan terukur, kadar porsi kedua seharusnya 4,25 + 5,00 = 9,25 µg/kg. Hasil 9,02 µg/kg hanya kurang 0,23 µg/kg. Selisih 0,23 µg/kg ini hanya sekitar seperdua puluh bagian dari tambahan 5,00 µg/kg. Jadi, kita memperkirakan perolehan kembali mendekati 95 %.

**Penyelesaian.** Sebelum kita menambahkan timbal, beras sudah mengandung timbal. Untuk mengetahui berapa banyak dari tambahan itu yang terukur, kita kurangkan kadar pada porsi tanpa tambahan dari kadar pada porsi yang diberi tambahan. Selisihnya sebesar 9,02 − 4,25 = 4,77 µg/kg. Kenaikan inilah yang kita bandingkan dengan 5,00 µg/kg yang sengaja ditambahkan.
$$\%\,\text{perolehan kembali} = \frac{9{,}02 - 4{,}25}{5{,}00} \times 100 = 95{,}4\,\%$$

**Memahami hasil.** Selisih dari 100 % sebesar 4,6 poin persentase. Kehilangan saat destruksi atau penekanan sinyal oleh matriks dapat menurunkan perolehan kembali. Namun, sebelum memilih salah satu penjelasan itu, periksa seberapa besar variasi pengukuran.

Misalkan kedua hasil independen dan masing-masing memiliki ketidakpastian baku 0,30 µg/kg. Ketidakpastian baku selisihnya menjadi $\sqrt{0{,}30^2+0{,}30^2}\approx0{,}42$ µg/kg. Jika ketidakpastian kadar timbal yang ditambahkan dapat diabaikan, kita cukup membagi ketidakpastian selisih tadi dengan kenaikan yang diharapkan, 5,00 µg/kg, lalu mengalikannya dengan 100. Dengan angka sebelum pembulatan, ketidakpastian baku perolehan kembali menjadi sekitar 8,5 poin persentase. Kekurangan 0,23 µg/kg tadi bahkan lebih kecil daripada satu ketidakpastian baku selisih. Untuk memutuskan kelayakan metode, gunakan hasil ulangan dan kriteria penerimaan yang ditetapkan sebelumnya untuk kadar dan matriks tersebut.
:::

Andaikan kita memperoleh kembali 100 % timbal yang ditambahkan pada beras. Apakah seluruh timbal yang sudah ada dalam beras juga terukur? Timbal yang kita tambahkan sebagai larutan mungkin mudah dilepaskan dari permukaan partikel. Sebaliknya, analit yang sejak awal berada di dalam bahan dapat terikat kuat pada protein atau, dalam sampel mineral, terperangkap dalam kisi kristal. Untuk menilai seberapa lengkap prosedur kita melepaskan analit asli, kita dapat menguji bahan acuan bersertifikat dengan matriks alami yang serupa.

### Seberapa presisi yang wajar? Terompet Horwitz

Ketika membandingkan hasil penetapan timbal pada kadar renik dengan hasil penetapan komponen utama, apakah kita patut mengharapkan presisi relatif yang sama? Pada 1980-an, William Horwitz mengumpulkan hasil ribuan uji banding antarlaboratorium. Di antara beragam analit, matriks, dan metode itu tampak pola umum. Makin rendah **kadar** analit, makin besar simpangan baku relatif ketertiruan ($\text{RSD}_R$, dalam persen). Hubungan empiris berikut memberi taksiran besarnya.

$$\text{RSD}_R \approx 2^{\,1 - 0{,}5\log C}$$

Nilai *C* adalah fraksi massa dengan satuan massa yang sama pada pembilang dan penyebut. Hasil persamaan dibaca dalam persen. Sebagai contoh, 1 mg/kg berarti 1 mg dalam 1.000.000 mg bahan. Jadi *C* = 10⁻⁶ dan logaritma basis sepuluhnya −6. Pangkat pada angka dua menjadi 1 − 0,5(−6) = 4. Perkiraan simpangan baku relatif antarlaboratorium adalah 2⁴ % = 16 %.

Pada kadar 1 %, persamaan yang sama memberi 4 %. Setiap penurunan kadar seratus kali menaikkan perkiraan simpangan baku relatif dua kali. Karena itulah kurvanya melebar seperti terompet ke arah kadar rendah. Pada 1 µg/kg, persamaan asli memberi sekitar 45 %. Angka terakhir ini merupakan ekstrapolasi model klasik. Khususnya pada kadar sangat rendah, gunakan data kinerja dan ketentuan yang sesuai dengan metode untuk menetapkan batas penerimaan.

::: {.kuis}
**Kuis cepat 3.11**

(a) Hasil sampel sebelum penambahan standar 12,4 mg/L. Setelah penambahan setara dengan 10,0 mg/L, hasilnya 21,1 mg/L. Semua kadar sudah disetarakan ke volume yang sama. Hitung perolehan kembali. (b) Sebagai latihan terpisah, gunakan persamaan Horwitz asli untuk menaksir simpangan baku relatif antarlaboratorium pada fraksi massa 12 mg/kg.
:::

## 3.12 Jaminan mutu: kartu kendali dan uji banding antarlaboratorium

Sebulan setelah validasi, laboratorium mulai memakai pereaksi dari lot baru. Kebetulan pada minggu yang sama, hasil beberapa sampel juga sedikit meningkat. Untuk menilai apakah perubahan itu berasal dari sampel atau dari proses analisis, kita memerlukan bahan yang kadarnya diharapkan tetap dari hari ke hari.

Mengukur bahan seperti ini secara rutin merupakan bagian dari **pengendalian mutu** (*quality control*, QC). **Jaminan mutu** (*quality assurance*, QA) mencakup pula pelatihan analis, prosedur tertulis, kalibrasi, catatan dan audit yang memungkinkan laboratorium menelusuri kembali bagaimana hasil diperoleh.

### Kartu kendali

Bahan yang homogen, stabil, dan sedapat mungkin menyerupai sampel rutin disebut **sampel kontrol** bila digunakan untuk memantau proses ini. Laboratorium menganalisisnya bersama setiap kelompok sampel, lalu memetakan hasil menurut waktu pada **kartu kendali** (*control chart*). Dalam contoh berikut, garis tengah μ dan simpangan baku σ ditetapkan dari data terdahulu ketika proses stabil. Untuk memperkirakan seberapa sering hasil melampaui batas berikut, kita menganggap hasil kontrol selama proses stabil mengikuti sebaran normal.

- **Batas peringatan** berada pada μ ± 2σ. Bila metode terkendali, sekitar 1 dari 22 hasil (4,6 %) wajar berada di luar batas ini.
- **Batas tindakan** berada pada μ ± 3σ. Bila metode terkendali, hanya sekitar 3 dari 1000 hasil (0,27 %) yang berada di luarnya. Jika ada hasil yang melampaui batas ini, analisis kelompok itu dihentikan, penyebabnya dicari, dan sampel-sampelnya dianalisis ulang.

Sekarang bayangkan setiap hasil masih berada di dalam batas peringatan, tetapi dari hari ke hari hasilnya terus naik. Perubahan bertahap seperti ini dapat muncul ketika pelarut dalam larutan baku menguap, lampu melemah, atau kolom menua. Karena itu, kita juga memeriksa **pola** hasil yang berurutan. Dalam latihan ini kita menyatakan proses **tidak terkendali** jika salah satu keadaan berikut terjadi.

- Satu titik melampaui batas tindakan.
- Dua dari tiga titik berturut-turut melampaui batas peringatan pada sisi yang sama.
- Sembilan titik berturut-turut berada di satu sisi garis tengah.
- Enam titik berturut-turut terus naik atau terus turun.

Mengapa sembilan titik di satu sisi saja sudah perlu kita selidiki? Ambil satu kelompok sembilan titik independen yang sudah ditetapkan. Jika setiap titik sama mungkin berada di atas atau di bawah garis tengah, peluang kesembilan titik berada di atas adalah (½)⁹ = 1/512. Peluang semuanya berada di bawah juga sebesar itu. Karena kedua kejadian ini saling lepas, peluang memperoleh salah satunya adalah 2/512 = 1/256 atau sekitar 0,39 %. Peluang peringatan palsu secara keseluruhan berubah jika kita memantau banyak kelompok yang saling tumpang tindih atau menerapkan beberapa aturan sekaligus.

::: {.contoh}
**Contoh 3.14 · Membaca kartu kendali**

Sampel kontrol dengan μ = 10,00 mg/L dan σ = 0,15 mg/L dianalisis setiap hari. Hasil 20 hari berturut-turut (mg/L):

10,05; 9,92; 10,11; 9,98; 10,20; 9,87; 10,03; 9,95; 10,14; 10,06; 10,09; 10,12; 10,08; 10,17; 10,10; 10,21; 10,13; 10,33; 10,15; 10,48.

Tentukan batas-batasnya, dan kapan metode dinyatakan tidak terkendali.

**Perkiraan.** Batas peringatan dan batas tindakan berada dua dan tiga simpangan baku dari garis tengah 10,00 mg/L, yakni pada jarak ±0,30 dan ±0,45 mg/L. Dua hasil yang segera menarik perhatian adalah 10,33 dan 10,48 mg/L. Sekarang perhatikan urutan hasilnya. Dua belas hasil terakhir semuanya berada di atas 10,00 mg/L. Deretan sepanjang ini membuat kita menduga bahwa pengukuran sudah mulai bergeser sebelum ada satu titik pun yang melampaui batas tindakan.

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

Pada awal 1920-an, Western Electric memproduksi peralatan telepon untuk seluruh jaringan Bell di Amerika Serikat. Para insinyurnya menghadapi masalah yang kini dikenal setiap analis. Produk yang dibuat dengan cara yang "sama" tidak pernah persis sama. Kebiasaan saat itu adalah menyetel ulang mesin setiap kali ada produk yang menyimpang. Walter A. Shewhart, seorang fisikawan muda di bagian inspeksi, menyadari bahwa kebiasaan itu sering memperburuk keadaan. Bila mesin disetel ulang karena simpangan acak, keragaman hasilnya justru bertambah.

Pada 16 Mei 1924, Shewhart menulis memo sepanjang kira-kira satu halaman kepada atasannya. Sekitar sepertiga halaman itu berisi diagram sederhana yang memetakan hasil pengukuran terhadap waktu, di antara dua batas. Dengan diagram itu ia membedakan dua jenis keragaman. Keragaman karena **sebab kebetulan** (*chance causes*) melekat pada proses dan sebaiknya dibiarkan. Keragaman karena **sebab yang dapat ditelusuri** (*assignable causes*) menandakan ada yang berubah dan perlu dicari penyebabnya. Batas pada diagram, yang ia tetapkan pada ±3σ dengan pertimbangan ekonomis, membantu memisahkan keduanya. Shewhart kemudian bekerja di Bell Telephone Laboratories dan menuliskan teorinya secara lengkap dalam buku *Economic Control of Quality of Manufactured Product* (1931).

*Pelajaran untuk kita.* Jika hari ini hasil kontrol sedikit lebih tinggi daripada kemarin, lihat pula riwayat pengukuran sebelumnya. Selisih kecil itu mungkin masih wajar untuk proses yang stabil. Namun, jika hasil terus bergeser ke arah yang sama, riwayat itulah yang memberi kita alasan untuk menyelidiki perubahan pada proses.
:::

### Uji banding antarlaboratorium dan skor *z*

Sebuah laboratorium mungkin memperoleh hasil yang stabil selama berbulan-bulan walaupun semua hasilnya terlalu tinggi. Hal ini bisa terjadi jika garis tengah kartu kendali ditetapkan dari hasil laboratorium sendiri yang sudah mengandung bias. Dalam **uji profisiensi**, penyelenggara membagikan bahan yang sebanding kepada para peserta dan menetapkan nilai pembanding.

Untuk menilai besar penyimpangan, kurangi hasil laboratorium dengan nilai yang ditetapkan. Kemudian bagi selisih itu dengan simpangan baku yang dipilih penyelenggara untuk penilaian. Keduanya mempunyai satuan yang sama, sehingga **skor *z*** yang diperoleh tak berdimensi.

$$z = \frac{x - X}{\sigma_\text{p}} \qquad \text{(3.18)}$$

Di sini *x* adalah hasil laboratorium dan *X* nilai yang ditetapkan penyelenggara, misalnya nilai acuan atau rerata yang dihitung dengan metode statistik yang membatasi pengaruh nilai ekstrem. Penyelenggara memilih simpangan baku penilaian $\sigma_\text{p}$ sesuai tujuan penggunaan hasil atau berdasarkan acuan seperti persamaan Horwitz.

Untuk membaca skor, perhatikan dulu tandanya. Skor positif berarti hasil laboratorium lebih tinggi daripada nilai yang ditetapkan. Untuk menilai besar penyimpangan ke arah mana pun, kita gunakan nilai mutlaknya. Kinerja umumnya dinilai memuaskan bila |*z*| ≤ 2, meragukan bila 2 < |*z*| < 3, dan tidak memuaskan bila |*z*| ≥ 3. Dua kategori terakhir masing-masing memberi tanda peringatan dan tanda tindakan, seperti pada kartu kendali.

::: {.contoh}
**Contoh 3.15 · Menilai hasil uji profisiensi**

Dalam uji profisiensi seng dalam pakan ternak, nilai yang ditetapkan *X* = 52,3 mg/kg dan $\sigma_\text{p}$ = 2,1 mg/kg. Tiga laboratorium melaporkan 57,8; 49,6; dan 44,1 mg/kg. Nilailah kinerjanya.

**Perkiraan.** Setiap selisih 2,1 mg/kg dari nilai yang ditetapkan setara dengan satu satuan skor. Laboratorium pertama melaporkan kadar di atas nilai itu, sehingga skornya akan positif. Dua laboratorium lainnya akan mendapat skor negatif. Kita perkirakan skor laboratorium terakhir paling jauh dari nol karena hasilnya paling jauh dari nilai yang ditetapkan.

**Penyelesaian.** Laboratorium pertama melaporkan kadar 57,8 − 52,3 = 5,5 mg/kg di atas nilai yang ditetapkan. Setiap 2,1 mg/kg setara dengan satu satuan skor. Gunakan pembagi yang sama untuk semua peserta dan pertahankan tanda selisih.
$$z_1 = \frac{57{,}8 - 52{,}3}{2{,}1} = 2{,}62 \qquad z_2 = \frac{49{,}6 - 52{,}3}{2{,}1} = -1{,}29 \qquad z_3 = \frac{44{,}1 - 52{,}3}{2{,}1} = -3{,}90$$

Hasil laboratorium 1 masuk kategori meragukan, laboratorium 2 memuaskan, dan laboratorium 3 tidak memuaskan. Pada Gambar 3.11, posisi terhadap garis nol menunjukkan arah penyimpangan dan warna batang menunjukkan kategorinya.

**Memahami hasil.** Laboratorium 3 memperoleh hasil 8,2 mg/kg di bawah nilai yang ditetapkan, atau sekitar 16 % terlalu rendah. Mulailah dengan memeriksa identitas sampel, satuan dan faktor pengenceran. Selanjutnya, periksa apakah destruksi sudah lengkap atau ada seng yang hilang selama pemindahan. Dokumentasikan temuan dan tindakan perbaikannya.

Skor +2,62 dari laboratorium 1 juga perlu diperhatikan. Pada model normal baku, sekitar 4,6 % pengamatan berada di luar ±2. Satu peringatan dapat muncul karena variasi acak. Bila penyimpangan positif berulang pada beberapa putaran, periksa kemungkinan bias yang menetap.
:::

![Gambar 3.11 Skor *z* dua puluh laboratorium peserta uji profisiensi seng dalam pakan (Contoh 3.15). Pita hijau: memuaskan; pita kuning: meragukan; di luar: tidak memuaskan. Laboratorium 1, 2, dan 3 dari contoh ditandai.](fig/skor-z.png)

::: {.terapan}
**Akreditasi laboratorium di Indonesia**

Laboratorium penguji dan kalibrasi di Indonesia diakreditasi oleh Komite Akreditasi Nasional (KAN) menurut standar SNI ISO/IEC 17025. Standar ini tidak menetapkan metode tertentu. Yang dinilai adalah apakah laboratorium mempunyai sistem yang membuat hasilnya dapat dipercaya. Metodenya harus divalidasi atau diverifikasi, alatnya terkalibrasi dan tertelusur ke satuan SI, dan ketidakpastian pengukurannya diperkirakan. Laboratorium juga menjalankan kendali mutu rutin seperti kartu kendali, mengikuti uji profisiensi, menyimpan rekaman yang dapat ditelusuri, dan menjalani audit berkala. Hampir semuanya sudah kita pelajari di Bab 2 dan Bab 3.

Jika kamu akan memakai jasa laboratorium terakreditasi, periksa apakah pengujian yang kamu perlukan tercantum dalam ruang lingkup akreditasinya dan memenuhi persyaratan pihak yang akan memakai hasilnya.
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
