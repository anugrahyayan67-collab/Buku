# Bagian I — Satu Benda Bergetar

Pada Pembuka, titik P hanya naik-turun di tempat. Bagian ini mempelajari gerak semacam itu tanpa gelombang: satu benda yang bolak-balik di sekitar satu posisi. Bab 1 menetapkan bahasanya, yaitu kapan satu getaran selesai dan bagaimana menyatakannya dengan angka dan grafik. Bab 2 menjawab mengapa benda berbalik arah. Bab 3 menjawab mengapa ayunan bisa mengecil atau malah membesar.

# Bab 1 Kapan Satu Getaran Selesai?

![Gambar 1.1 (a) Bandul sederhana: beban kecil di ujung tali sepanjang L. Titik A dan B adalah dua titik terjauh, O adalah posisi setimbang, dan θ adalah sudut simpangan. (b) Balok pada pegas di atas lantai licin. Simpangan x diukur dari posisi setimbang O; −A dan +A adalah titik terjauh.](fig/1-1-bandul-pegas.png){width=92%}

**Bandul sudah bergerak dari kiri sampai kanan. Apakah itu satu getaran?**

Pada Gambar 1.1a, beban ditarik ke titik A di kiri lalu dilepaskan. Beban turun, melewati titik terendah O, naik di sisi kanan, dan berhenti sejenak di B. Dari ujung ke ujung, sebuah gerak sudah selesai. Rasanya wajar menyebutnya "satu ayunan".

Mari kita uji dugaan itu dengan satu pertanyaan sederhana: **setelah sampai di B, apakah bandul berada dalam keadaan yang sama seperti ketika dilepas di A?**

Tidak. Di A, beban berada di kiri dan siap bergerak ke kanan. Di B, beban berada di kanan dan siap bergerak ke kiri. Kedua keadaan itu mirip (sama-sama diam sesaat di ujung), tetapi letaknya berlawanan dan arah gerak berikutnya juga berlawanan. Gerak dari B tidak mengulang gerak dari A. Gerak itu adalah *bayangan cerminnya*.

Bandul baru mengulang dirinya ketika kembali ke A dan berhenti sejenak di sana, siap bergerak ke kanan lagi. Mulai saat itu, semua yang terjadi adalah salinan persis dari gerak sebelumnya. Jadi **A → B baru setengah getaran. Satu getaran penuh adalah A → B → A.**

Jawaban ini masih menyisakan pertanyaan yang lebih halus. Bandul melewati titik O *dua kali* dalam satu getaran penuh. Apakah dari O ke O juga satu getaran? Bab ini dibangun untuk menjawab pertanyaan itu dengan tegas. Jawaban singkatnya: **kembali ke posisi yang sama belum tentu kembali ke keadaan gerak yang sama.**

::: {.tujuan}
**Tujuan bab**

Setelah bab ini, kamu mampu:

1. Menentukan kapan satu getaran selesai dengan memeriksa posisi *dan* arah gerak.
2. Memakai istilah posisi setimbang, simpangan, amplitudo, periode, frekuensi, frekuensi sudut, dan fase dengan tepat, beserta satuannya.
3. Merancang pengukuran periode yang teliti dan menjelaskan mengapa rancangan itu lebih baik.
4. Memilih pengukuran yang dapat membedakan dua dugaan tentang periode bandul, dan menyebutkan apa yang diubah serta apa yang ditahan tetap.
5. Membaca grafik simpangan terhadap waktu: amplitudo, periode, dan arah gerak dari kemiringan.
6. Menuliskan $x(t) = A\cos(\omega t + \varphi)$ untuk suatu keadaan awal, dan menghitung beda fase dua benda yang bergetar.
:::

::: {.mat}
**Bekal yang dipakai**

Fungsi sinus dan kosinus, sudut dalam radian ($\pi$ rad = 180°), serta gagasan kemiringan grafik. Turunan muncul sekali di subbab 1.6 dan dijelaskan di tempat.
:::

## 1.1 Satu getaran: keadaan yang berulang

### Pengamatan dulu, istilah kemudian

Gantungkan beban kecil, misalnya mur baja, pada benang sepanjang sekitar satu meter. Tarik ke samping, lepaskan, lalu amati tanpa mengukur apa pun. Catat apa yang **terlihat**, bukan apa yang **diduga**:

- Beban bergerak paling cepat ketika melewati titik terendah.
- Beban berhenti sejenak di kedua ujung, lalu berbalik arah.
- Beban selalu berbalik di titik yang kira-kira sama jauhnya di kiri dan di kanan. Setelah banyak ayunan, titik balik itu perlahan mendekat ke tengah.
- Ayunan terasa "berirama": selang waktunya tampak sama dari satu ayunan ke ayunan berikutnya.

Pernyataan terakhir masih **dugaan** yang menyamar sebagai pengamatan. Mata kita buruk dalam membandingkan selang waktu. Benarkah selangnya sama, atau hanya mirip? Subbab 1.4 akan mengujinya.

### Film satu getaran

Gambar 1.2 memecah satu getaran menjadi sembilan potret yang diambil pada selang waktu sama. Panah merah menunjukkan arah dan laju gerak beban saat potret diambil. Potret tanpa panah berarti beban diam sesaat.

![Gambar 1.2 Satu getaran penuh bandul yang dilepas dari A (kiri). Panah menunjukkan arah dan besar kecepatan. Pada t = T/4 dan t = 3T/4, beban berada di posisi yang sama (O), tetapi bergerak berlawanan arah. Baru pada t = T keadaannya sama persis dengan t = 0.](fig/1-2-film-satu-getaran.png){width=100%}

Bandingkan potret-potret yang posisinya sama:

| Potret | Posisi | Arah gerak | Sama dengan t = 0? |
|---|---|---|---|
| t = 0 | A (kiri) | diam, akan ke kanan | (acuan) |
| t = T/4 | O | ke kanan, paling cepat | tidak: posisi beda |
| t = T/2 | B (kanan) | diam, akan ke kiri | tidak: posisi beda |
| t = 3T/4 | O | ke kiri, paling cepat | tidak: posisi beda, dan arahnya berlawanan dengan t = T/4 |
| t = T | A (kiri) | diam, akan ke kanan | **ya** |

Potret t = T/8 dan t = 7T/8 juga menarik. Pada kedua potret, beban berada di sisi kiri pada jarak yang sama dari O, tetapi pada t = T/8 beban bergerak ke kanan, sedangkan pada t = 7T/8 beban bergerak ke kiri. Posisinya sama, keadaannya berbeda.

Jadi untuk memutuskan apakah gerak sudah berulang, kita perlu memeriksa **dua hal**:

1. **posisi** benda, dan
2. **kecepatan** benda, yaitu arah *dan* besar lajunya.

Pasangan (posisi, kecepatan) kita sebut **keadaan gerak**. Mengapa dua hal ini cukup? Dari posisi dan kecepatan saat ini, gerak berikutnya sudah tertentu, karena gaya pada bandul hanya bergantung pada posisinya (Bab 2 akan memperlihatkannya). Jika posisi dan kecepatan sama, masa depan benda juga sama.

::: {.modern}
**Penjelasan modern: definisi**

**Satu getaran** (satu **siklus**) adalah gerak dari suatu keadaan sampai keadaan yang sama, yaitu posisi yang sama *dan* kecepatan yang sama, terulang untuk pertama kalinya.

Titik awalnya boleh dipilih di mana saja. Dari O-ke-kanan sampai O-ke-kanan berikutnya juga satu getaran penuh. Dari O ke O begitu saja (tanpa memperhatikan arah) hanya setengah getaran.
:::

::: {.ketukar}
**Sering ketukar**

**"Kembali ke posisi yang sama" ≠ "kembali ke keadaan gerak yang sama".** Dalam satu getaran, setiap posisi di antara kedua ujung dilewati dua kali: sekali ke kanan dan sekali ke kiri. Hanya kedua titik ujung yang dilewati sekali, karena di sana benda diam sesaat. Karena itu, menghitung "berapa kali beban lewat di depan mataku" menghasilkan **dua kali** jumlah getaran.
:::

### Bagaimana Huygens menghitung ayunan

Ketidakjelasan tentang "satu ayunan" bukan hanya soal mahasiswa. Dalam buku jam bandulnya, Christiaan Huygens memakai satuan hitung yang berbeda dari yang kita sepakati sekarang.

::: {.naskah}
**Naskah**

Christiaan Huygens, *Horologium oscillatorium sive de motu pendulorum ad horologia aptato demonstrationes geometricae* (Paris: F. Muguet, 1673), Bagian I (*Pars prima*), hlm. 10. Dibaca dari pindaian cetakan 1673 di Internet Archive (salinan Biblioteca Nazionale Centrale di Firenze). Teks Latin dicocokkan dengan gambar halamannya, dengan ejaan ſ panjang ditulis s. Terjemahan Indonesia dibuat untuk buku ini dari teks Latin.

> *Penduli nempe tripedalis scimus 3600 recursus in horas singulas numerari.*

"Sebab kita tahu bahwa bandul tiga kaki menghitung 3600 *recursus* setiap jam."
:::

::: {.modern}
**Penjelasan modern: apa itu *recursus*?**

*Recursus* berarti "lari balik", yaitu satu kali lintasan dari satu ujung ke ujung lainnya. Bandul yang panjangnya tiga kaki (satuan masa itu, kira-kira 0,9–1 m, bergantung pada kota) memerlukan waktu sekitar 2 s untuk gerak bolak-balik penuh, A → B → A. Angka 3600 per jam berarti satu *recursus* setiap sekon, jadi yang dihitung Huygens adalah **setengah getaran** menurut definisi kita, yaitu A → B saja.

Jam bandul memang bekerja dengan cara itu: roda gigi maju satu langkah setiap kali bandul lewat, ke kiri maupun ke kanan. Karena itu, bandul yang "berdetak sekali tiap sekon" (sering disebut **bandul detik**) mempunyai periode 2 s. Dengan g = 9,81 m/s² dan rumus yang akan diturunkan di Bab 2, panjangnya 0,994 m.

Kedua cara menghitung sah-sah saja asalkan disebutkan dengan jelas. Dalam buku ini, **periode selalu berarti waktu untuk satu getaran penuh**.
:::

## 1.2 Posisi setimbang, simpangan, dan amplitudo

Untuk menyatakan gerak dengan angka, kita perlu titik acuan.

**Posisi setimbang** adalah posisi tempat benda bisa diam selamanya jika diletakkan di sana tanpa kecepatan. Untuk bandul, posisi setimbang adalah titik O tepat di bawah titik gantung. Untuk balok pada pegas (Gambar 1.1b), posisi setimbang adalah posisi ketika pegas tidak teregang dan tidak tertekan. Benda yang bergetar selalu berayun *melewati* posisi setimbangnya, tidak berhenti di sana.

**Simpangan** adalah letak benda diukur *dari posisi setimbang*, lengkap dengan tandanya.

- Untuk balok pada pegas: simpangan $x$ dalam meter. Ke kanan positif, ke kiri negatif.
- Untuk bandul ada dua pilihan. Sudut $\theta$ antara tali dan garis tegak, dalam radian (ke kanan positif). Atau panjang busur $s$ yang ditempuh beban dari O di sepanjang lintasannya. Keduanya berhubungan lewat definisi radian:

$$s = L\,\theta \qquad (\theta \text{ dalam radian}).$$

Hubungan ini hanya berlaku jika $\theta$ dinyatakan dalam radian, karena radian *didefinisikan* sebagai panjang busur dibagi jari-jari.

**Amplitudo** $A$ adalah **besar simpangan terjauh**. Amplitudo selalu positif dan diukur dari posisi setimbang, bukan dari ujung ke ujung. Untuk bandul, amplitudo dapat dinyatakan sebagai sudut $\theta_0$ atau sebagai busur $s_0 = L\theta_0$.

::: {.ketukar}
**Sering ketukar**

**Amplitudo ≠ jarak ujung ke ujung.** Jika beban berayun dari 8 cm di kiri sampai 8 cm di kanan, amplitudonya 8 cm, bukan 16 cm. Jarak 16 cm itu adalah *dua kali* amplitudo, kadang disebut simpangan puncak-ke-puncak. Dalam satu getaran penuh, benda menempuh jarak **empat kali** amplitudo: dari ujung ke tengah, tengah ke ujung lain, lalu kembali.
:::

::: {.contoh}
**Contoh 1.1 — Amplitudo dalam tiga bahasa**

Sebuah bandul dengan panjang tali 1,20 m dilepas dari keadaan diam ketika bebannya berada 10,0 cm (diukur sepanjang busur) di kiri titik terendah. Nyatakan amplitudonya sebagai busur dan sebagai sudut. Berapa jarak yang ditempuh beban dalam satu getaran penuh?

**Ditanya.** $s_0$, $\theta_0$ (dalam rad dan derajat), dan jarak tempuh per getaran.

**Yang dibutuhkan.** Amplitudo adalah simpangan terjauh. Beban dilepas dari keadaan diam, jadi titik lepas adalah titik balik, sehingga $s_0$ = 10,0 cm. Hubungan busur–sudut $\theta = s/L$, dengan $s$ dan $L$ dalam satuan yang sama.

**Hitung.** $s_0 = 0{,}100$ m.
$$\theta_0 = \frac{s_0}{L} = \frac{0{,}100\ \text{m}}{1{,}20\ \text{m}} = 0{,}0833\ \text{rad} = 0{,}0833 \times \frac{180^\circ}{\pi} = 4{,}77^\circ .$$
Jarak tempuh per getaran $= 4 s_0 = 0{,}400$ m.

**Cek.** Satuan radian muncul dari pembagian meter dengan meter, jadi radian memang "tak berdimensi". Sudut sekitar 5° untuk tarikan 10 cm pada tali 1,2 m masuk akal: tarikan itu kecil dibanding panjang tali. Jika amplitudo bandul ini dinyatakan sebagai simpangan *mendatar*, hasilnya $L\sin\theta_0$ = 9,99 cm. Pada sudut kecil, selisihnya dengan panjang busur tidak berarti. Pada sudut besar, keduanya mulai berbeda.
:::

## 1.3 Periode dan frekuensi

**Periode** $T$ adalah waktu untuk satu getaran penuh, dalam sekon (s).

**Frekuensi** $f$ adalah banyaknya getaran penuh setiap sekon:

$$f = \frac{1}{T}.$$

Satuan frekuensi adalah **hertz** (Hz), yaitu 1 Hz = 1 getaran per sekon = 1 s⁻¹. Kata "getaran" tidak punya satuan. Ia hanya hasil membilang. Karena itu, dimensi frekuensi adalah 1/waktu.

Hubungan $f = 1/T$ bukan hukum alam. Ia hanyalah dua cara menyatakan hal yang sama. Jika satu getaran memakan 0,25 s, dalam satu sekon terjadi 4 getaran. Periode yang panjang berarti frekuensi yang kecil.

::: {.contoh}
**Contoh 1.2 — Dari stopwatch ke frekuensi**

Seorang mahasiswa mencatat bahwa bandulnya menyelesaikan 20 getaran penuh dalam 31,4 s. Tentukan periode dan frekuensinya.

**Ditanya.** $T$ dan $f$.

**Yang dibutuhkan.** Periode adalah waktu satu getaran. Jika $n$ getaran memakan waktu $t_n$, periodenya $T = t_n / n$.

**Hitung.**
$$T = \frac{31{,}4\ \text{s}}{20} = 1{,}57\ \text{s}, \qquad f = \frac{1}{1{,}57\ \text{s}} = 0{,}637\ \text{Hz}.$$

**Cek.** Periode 1,57 s berarti kurang dari satu getaran per sekon, sehingga $f < 1$ Hz cocok. Periode sekitar 1,5 s adalah periode bandul dengan tali sekitar setengah meter (rumusnya di Bab 2), ukuran yang wajar untuk percobaan di meja.
:::

### Merancang pengukuran periode

Bagaimana cara mengukur $T$ supaya hasilnya bisa dipercaya? Ada tiga keputusan, dan masing-masing punya alasan.

**Keputusan 1: ukur banyak getaran, lalu bagi.** Setiap kali menekan stopwatch, kita terlambat atau terlalu cepat sekitar sepersepuluh sampai dua persepuluh sekon. Kesalahan ini terjadi saat mulai dan saat berhenti, *tidak bergantung* pada berapa lama kita mengukur. Jika kita mengukur 20 getaran sekaligus, kesalahan itu dibagi 20. Kesalahan 0,2 s pada satu getaran menjadi 0,01 s per getaran.

**Keputusan 2: mulai dan berhenti saat beban lewat di titik terendah.** Di ujung ayunan, beban melambat, diam, lalu bergerak lagi. Sulit memastikan kapan tepatnya ia "di ujung". Di titik terendah, beban bergerak paling cepat dan hanya sesaat berada di depan penanda, sehingga momennya tajam. Taruh penanda (misalnya pensil tegak) tepat di bawah titik gantung, lalu tekan stopwatch saat beban melewatinya **ke arah yang sama**.

**Keputusan 3: hitung dari nol.** Saat menekan "mulai", ucapkan "nol", bukan "satu". Lalu hitung "satu" ketika beban lewat penanda berikutnya dengan arah yang sama.

::: {.ketukar}
**Sering ketukar**

**Kesalahan pagar** (*fencepost error*). Untuk memagari 20 meter dengan tiang setiap meter, kita membutuhkan 21 tiang, bukan 20. Begitu pula: jika kamu mengucapkan "satu" saat menekan stopwatch dan berhenti di hitungan "dua puluh", yang terukur hanyalah **19** getaran.
:::

::: {.contoh}
**Contoh 1.3 — Satu getaran yang hilang**

Seorang mahasiswa menekan stopwatch sambil berkata "satu" saat beban lewat titik terendah ke kanan, lalu berhenti tepat ketika berkata "dua puluh", setelah 29,8 s. Ia menulis $T$ = 29,8 s / 20 = 1,49 s. Perbaiki hasil itu dan hitung seberapa besar kesalahannya.

**Ditanya.** Periode yang benar dan selisih relatifnya.

**Yang dibutuhkan.** Banyaknya getaran *selesai* di antara dua kali tekan stopwatch. Ucapan "satu" diberikan pada saat mulai, ketika belum ada getaran yang selesai. Jadi getaran yang selesai = 20 − 1 = 19.

**Hitung.**
$$T = \frac{29{,}8\ \text{s}}{19} = 1{,}57\ \text{s}, \qquad \frac{1{,}57 - 1{,}49}{1{,}57} \approx 5\ \%.$$

**Cek.** Kesalahan 5 % jauh lebih besar daripada kesalahan menekan stopwatch (0,2 s / 29,8 s ≈ 0,7 %). Jadi kesalahan menghitung bisa lebih merusak daripada kesalahan refleks. Hasil yang benar ternyata sama dengan Contoh 1.2. Bisa jadi mereka memakai bandul yang sama.
:::

## 1.4 Apakah periode bergantung pada simpangan awal?

Kembali ke dugaan di awal bab: "ayunan terasa berirama". Jika bandul ditarik lebih jauh, apa yang terjadi pada periodenya? Ada dua penjelasan yang sama-sama masuk akal.

- **Dugaan 1: periode tidak berubah.** Ditarik lebih jauh berarti jalannya lebih panjang, tetapi beban juga melaju lebih kencang di bawah. Kedua efek itu mungkin saling menutupi dengan tepat.
- **Dugaan 2: periode bertambah.** Kedua efek itu tidak harus saling menutupi dengan tepat. Mungkin tambahan jalan lebih menentukan.

Berpikir saja tidak bisa memutuskan, karena kedua argumen sama-sama terdengar baik. Yang kita butuhkan adalah **pengukuran yang hasilnya berbeda menurut kedua dugaan**.

::: {.rekaan}
**Adegan rekaan**

*Kamu*: Gampang. Aku ukur periode saat ditarik 10° dan saat ditarik 60°, lalu kubandingkan.

*Penyelidik*: Baik. Apa saja yang harus sama di kedua pengukuran?

*Kamu*: Panjang tali, jelas. Massa beban juga, biar aman. Cara menghitung juga, yaitu 20 getaran dan mulai di titik terendah.

*Penyelidik*: Jika periodenya berbeda 0,1 %, apakah stopwatchmu bisa melihatnya?

*Kamu*: Untuk periode sekitar 2 s, 0,1 % itu 0,002 s. Dengan 20 getaran, selisih totalnya 0,04 s, lebih kecil daripada kesalahan tanganku. Tidak akan kelihatan.

*Penyelidik*: Jadi kalau hasilnya "sama", itu belum membuktikan Dugaan 1. Bisa saja bedanya ada, tetapi terlalu kecil untuk alatmu. Ada cara yang lebih peka?

*Kamu*: …Bagaimana kalau dua bandul diayunkan bersama, lalu dilihat apakah salah satunya tertinggal?

*Penyelidik*: Itu pengukuran yang menumpuk selisih kecil dari setiap getaran sampai cukup besar untuk dilihat mata. Kebetulan, cara itu sudah ditulis tiga setengah abad yang lalu.
:::

::: {.naskah}
**Naskah**

Huygens, *Horologium oscillatorium* (1673), Bagian I, hlm. 9. Sumber dan cara membaca sama dengan naskah di subbab 1.1. Terjemahan Indonesia dibuat untuk buku ini dari teks Latin.

> *Penduli simplicis oscillationes (etsi nonnullis aliter visum est) non erunt aeque diuturnae, sed brevioris temporis eae quae per minores arcus incedent; idque primum experimento hujusmodi facile deprehenditur. Si enim fila accipiantur ejusdem longitudinis duo, paribusque in parte ima ponderibus religatis, utrumque seorsim suspendatur, tumque alterum eorum procul a linea perpendiculari, alterum parumper duntaxat extrahatur, simulque e manu dimittantur; non diu utrumque simul in partes easdem ferri videbitur, sed praevertet illud cujus exiliores erunt recursus.*

"Ayunan-ayunan bandul sederhana (meskipun sebagian orang berpendapat lain) tidak akan sama lamanya. Ayunan yang menempuh busur lebih kecil memerlukan waktu lebih singkat. Hal ini mudah diketahui, pertama-tama, lewat percobaan seperti berikut. Ambil dua utas benang yang sama panjang, ikatkan beban yang sama pada ujung bawahnya, dan gantungkan masing-masing secara terpisah. Lalu tarik yang satu jauh dari garis tegak, sedangkan yang lain hanya sedikit, dan lepaskan keduanya dari tangan bersamaan. Keduanya tidak akan lama terlihat bergerak bersama ke arah yang sama. Bandul yang ayunannya lebih sempit akan mendahului."

Beberapa baris kemudian di halaman yang sama:

> *…veluti quod tempus descensus per totum circuli quadrantem est ad tempus per arcum minimum fere ut 34 ad 29. Adeo ut nequaquam resistentiae aëris ea diversitas imputanda sit, ut quidam voluere, sed ex ipsa motus natura circulique proprietate nascatur.*

"…misalnya, waktu turun melalui seluruh seperempat lingkaran berbanding dengan waktu melalui busur yang sangat kecil kira-kira seperti 34 terhadap 29. Karena itu, perbedaan tersebut sama sekali tidak boleh disebabkan oleh hambatan udara, seperti dikehendaki sebagian orang, tetapi muncul dari sifat gerak itu sendiri dan dari sifat lingkaran."
:::

Perhatikan susunan percobaan dalam naskah itu. **Yang diubah**: seberapa jauh bandul ditarik. **Yang ditahan tetap**: panjang benang, besar beban, dan saat pelepasan (bersamaan). **Yang diamati**: apakah kedua bandul tetap bergerak seiring. Pengamatan ini tidak memerlukan stopwatch sama sekali. Selisih kecil per getaran menumpuk sampai mata bisa melihatnya. Huygens juga menolak penjelasan saingan (hambatan udara) dengan alasan yang ia nyatakan: perbedaan itu bisa dihitung dari geometri gerak pada lingkaran.

::: {.modern}
**Penjelasan modern: seberapa besar efeknya?**

Hari ini periode bandul sederhana dapat dihitung untuk amplitudo berapa pun (hasilnya memakai fungsi yang disebut *integral eliptik*; kita cukup memakai angkanya). Untuk tali 1,00 m dan g = 9,81 m/s²:

| Amplitudo θ₀ | 5° | 10° | 20° | 30° | 45° | 60° | 90° |
|---|---|---|---|---|---|---|---|
| Periode T (s) | 2,007 | 2,010 | 2,021 | 2,041 | 2,086 | 2,153 | 2,368 |

![Gambar 1.4 Periode bandul 1,00 m terhadap amplitudo sudut. Garis putus-putus adalah nilai untuk ayunan yang sangat kecil, 2,006 s. Di daerah biru (di bawah 15°), periode berbeda kurang dari 0,5 % dari nilai itu. Pada 90°, periodenya 1,18 kali lebih panjang.](fig/1-4-periode-amplitudo.png){width=88%}

Rasio periode pada 90° terhadap periode ayunan sangat kecil adalah 2,368 / 2,006 = 1,180, sedangkan rasio Huygens adalah 34/29 = 1,172. "Waktu turun melalui seperempat lingkaran" adalah seperempat periode untuk ayunan beramplitudo 90°, sehingga rasionya sama dengan rasio periode. Perhitungan Huygens cocok dengan hitungan modern dalam selisih kurang dari 1 %, dan ia sendiri menulis *fere* ("kira-kira").

Jadi **Dugaan 2 benar**: periode bandul sederhana bertambah dengan amplitudo. Namun untuk amplitudo kecil, pertambahan itu sangat kecil. Di bawah sekitar 15°, periodenya praktis tetap. Sifat "periode tidak bergantung pada amplitudo" disebut **isokron**. Bandul sederhana hanya *hampir* isokron, dan hanya untuk ayunan kecil.

Seberapa cepat efek ini terlihat dalam percobaan Huygens? Bandul 10° (T = 2,010 s) dan bandul 60° (T = 2,153 s) berselisih 0,143 s per getaran. Setelah sekitar 7,5 getaran bandul 10°, atau kira-kira 15 s, keduanya bergerak berlawanan arah. Selisih itu terlihat jelas dalam waktu kurang dari setengah menit, sesuai dengan *non diu* ("tidak lama").
:::

::: {.ketukar}
**Sering ketukar**

**Sikloid ≠ bandul sederhana.** Masalah yang ditemukan Huygens tidak ia selesaikan dengan membatasi sudut, tetapi dengan memasang dua keping melengkung di samping tali dekat titik gantung, sehingga beban menempuh lintasan berbentuk **sikloid**, bukan busur lingkaran. Pada lintasan sikloid, periodenya benar-benar tidak bergantung pada amplitudo. Itulah topik utama Bagian II bukunya. Dalam buku ini, "bandul" selalu berarti **bandul sederhana pada busur lingkaran**, yang hanya isokron secara pendekatan untuk sudut kecil. Keduanya jangan disamakan.
:::

::: {.lab}
**Lab: PhET *Pendulum Lab* (atau benang dan mur)**

Buka <https://phet.colorado.edu/in/simulations/pendulum-lab>, pilih layar *Lab*, aktifkan pengukur periode (*period timer*), dan matikan gesekan.

- **Diubah**: sudut awal 10°, 30°, lalu 60°.
- **Ditahan tetap**: panjang 1,00 m, massa 1,00 kg, gravitasi Bumi.
- **Diamati**: periode yang ditampilkan. Bandingkan dengan tabel di atas. Lalu ubah massa (dengan panjang dan sudut tetap) dan catat apakah periodenya berubah.

**Tanpa internet**: gantung dua mur identik pada dua benang 1,00 m dari batang yang sama, cukup berjauhan agar tidak bersenggolan. Tarik satu sekitar 10° dan satu lagi sekitar 60° (busur sekitar 17 cm dan 105 cm), lalu lepaskan bersamaan. Hitung berapa kali bandul 10° melewati titik terendah sebelum keduanya bergerak berlawanan arah. Prediksi dari Gambar 1.4: sekitar 15 kali lewat (7,5 getaran). Tanpa alat sama sekali, Gambar 1.4 dan tabelnya bisa dipakai sebagai "data" yang dianalisis.
:::

## 1.5 Grafik simpangan terhadap waktu

Film pada Gambar 1.2 memperlihatkan keadaan pada beberapa saat saja. Untuk melihat seluruh riwayat gerak sekaligus, gambarkan **simpangan sebagai fungsi waktu**: sumbu mendatar waktu $t$, sumbu tegak simpangan $x$. Grafik ini sama jenisnya dengan rekaman titik P pada Gambar P.2.

![Gambar 1.3 Grafik simpangan terhadap waktu sebuah balok pada pegas. Garis singgung di titik P (turun) dan Q (naik) menunjukkan arah kecepatan. P dan Q memiliki simpangan yang sama, +2,5 cm, tetapi keadaan geraknya berbeda.](fig/1-3-grafik-xt.png){width=92%}

Yang bisa dibaca dari grafik seperti ini:

- **Amplitudo** $A$: tinggi puncak diukur dari garis nol, bukan dari lembah. Pada Gambar 1.3, $A$ = 5 cm.
- **Periode** $T$: jarak mendatar antara dua puncak yang berurutan, atau antara dua titik mana pun yang *keadaannya* sama. Pada Gambar 1.3, $T$ = 2 s.
- **Arah gerak**: dari kemiringan grafik. Grafik yang naik (kemiringan positif) berarti simpangan bertambah, sehingga benda bergerak ke arah $+x$. Grafik yang turun berarti benda bergerak ke arah $-x$. Kemiringan yang curam berarti benda bergerak cepat. Di puncak dan lembah, kemiringannya nol: benda diam sesaat.

Kemiringan grafik $x$–$t$ tidak lain adalah **kecepatan**, $v = \Delta x / \Delta t$ untuk selang yang sangat pendek. Gambar 1.3 menunjukkan dengan jelas mengapa posisi saja tidak cukup. Titik P dan Q sama tingginya, tetapi garis singgung di P menurun, sedangkan di Q menaik. Jarak waktu dari P ke Q bukan satu periode. Jarak dari P ke titik "P berikutnya" (tinggi sama, kemiringan sama) barulah satu periode.

::: {.ketukar}
**Sering ketukar**

**Grafik $x$–$t$ bukan gambar lintasan.** Bentuk gelombang pada Gambar 1.3 tidak berarti balok bergerak naik-turun di udara. Balok bergerak lurus ke kanan dan ke kiri. Yang "naik-turun" hanyalah angka simpangannya seiring waktu. Begitu pula bandul: lintasannya busur, tetapi grafik $s$–$t$-nya berbentuk gelombang.
:::

::: {.contoh}
**Contoh 1.4 — Membaca satu grafik untuk enam jawaban**

Gunakan Gambar 1.3. (a) Berapa amplitudo, periode, dan frekuensinya? (b) Pada saat apa saja dalam selang 0–2 s balok berada di posisi setimbang? (c) Ke mana balok bergerak pada t = 0,5 s? (d) Kapan pertama kali balok kembali ke keadaan yang sama seperti di titik P?

**Ditanya.** $A$, $T$, $f$; saat-saat ketika $x$ = 0; arah gerak; saat keadaan P berulang.

**Yang dibutuhkan.** Tinggi puncak, jarak antarpuncak, perpotongan grafik dengan garis nol, dan kemiringan.

**Hitung.**
(a) Puncak pertama di $t$ = 0 dan puncak berikutnya di $t$ = 2 s, sehingga $T$ = 2,0 s dan $f$ = 1/(2,0 s) = 0,50 Hz. Tinggi puncak $A$ = 5,0 cm.
(b) Grafik memotong garis nol di $t$ = 0,5 s dan $t$ = 1,5 s, yaitu $T/4$ dan $3T/4$.
(c) Pada $t$ = 0,5 s, grafik menurun paling curam. Balok bergerak ke arah $-x$ dengan laju terbesarnya.
(d) P berada di $t \approx$ 0,33 s. Keadaan yang sama berulang satu periode kemudian, pada $t \approx$ 2,33 s, bukan di Q ($t \approx$ 1,67 s).

**Cek.** Selang dari P ke Q adalah 1,33 s, tidak sama dengan $T$. Ini sesuai dengan pembahasan sebelumnya: posisi berulang setelah 1,33 s, tetapi keadaan gerak baru berulang setelah 2 s. Kedua perpotongan nol berjarak $T/2$, karena setiap getaran melewati O dua kali.
:::

## 1.6 Fase: di mana dalam siklus

### Dari "seberapa jauh dalam siklus" ke sudut

Dua bandul bisa sama panjang, sama periode, dan sama amplitudo, tetapi tetap berbeda: yang satu di ujung kiri ketika yang lain di tengah. Untuk membedakannya, kita perlu menyatakan **di bagian mana dari siklusnya** suatu benda berada. Besaran ini disebut **fase**.

Cara paling alami adalah menyatakan fase sebagai bagian dari satu siklus: 0 di awal, ¼ setelah seperempat siklus, dan seterusnya. Karena gerak berulang setiap siklus, fase ¼ dan 1¼ menggambarkan keadaan yang sama. Itu mirip dengan sudut: 90° dan 450° menunjuk arah yang sama. Karena itu, fase dinyatakan sebagai **sudut**: satu siklus penuh = $2\pi$ rad.

Benda yang sudah bergetar selama waktu $t$ telah menempuh $t/T$ siklus, atau sudut fase $2\pi\, t/T$. Besaran $2\pi/T$ sering muncul sehingga diberi nama sendiri, **frekuensi sudut**:

$$\omega = \frac{2\pi}{T} = 2\pi f \qquad \text{(satuan: rad/s)}.$$

Frekuensi sudut adalah laju bertambahnya fase. $f$ menghitung siklus per sekon, sedangkan $\omega$ menghitung radian fase per sekon. Satu siklus sama dengan $2\pi$ rad, sehingga $\omega = 2\pi f$.

### Persamaan simpangan

Grafik pada Gambar 1.3 berbentuk persis seperti grafik kosinus. Puncaknya di $t$ = 0, nol di seperempat siklus, dan lembahnya di setengah siklus. Karena itu kita menuliskan

$$x(t) = A\cos(\omega t + \varphi).$$

Arti setiap simbol:

- $x(t)$: simpangan pada saat $t$ (m), atau sudut $\theta(t)$ untuk bandul (rad).
- $A$: amplitudo, satuan sama dengan $x$. Karena kosinus berkisar antara −1 dan +1, simpangan berkisar antara $-A$ dan $+A$.
- $\omega t + \varphi$: **fase** pada saat $t$ (rad). Argumen kosinus harus berupa sudut tanpa satuan, sehingga $\omega t$ harus dalam radian. Itulah sebabnya $\omega$ dalam rad/s, bukan Hz.
- $\varphi$: **konstanta fase** (rad), yaitu fase pada $t$ = 0. Konstanta ini menentukan di bagian mana dari siklus gerak berada saat jam dinyalakan.

Mengapa harus kosinus, dan bukan bentuk berulang lain seperti gigi gergaji? Untuk sekarang, alasannya adalah pengamatan: grafik pegas dan bandul berayun kecil memang berbentuk kosinus. Bab 2 akan menunjukkan bahwa bentuk ini mengikuti dari cara gaya pemulih bekerja, dan sekaligus menunjukkan kapan bentuk ini tidak berlaku lagi (misalnya bandul berayun besar, Gambar 1.4).

Kalau persamaan ini benar, gerak memang berulang setiap $T$. Jika $t$ ditambah $T$, fasenya bertambah $\omega T = 2\pi$, dan kosinus tidak berubah ketika sudutnya ditambah $2\pi$.

### Menentukan konstanta fase dari keadaan awal

Untuk menentukan $\varphi$ kita perlu keadaan awal, yaitu posisi **dan** arah gerak pada $t$ = 0. Di sinilah pelajaran subbab 1.1 muncul kembali dalam bentuk rumus.

Kecepatan adalah kemiringan grafik $x$–$t$, yaitu turunan $x$ terhadap $t$:

$$v(t) = \frac{dx}{dt} = -A\omega\sin(\omega t + \varphi).$$

(Bab 2 akan memakai persamaan ini secara mendalam. Di sini kita hanya memerlukan tandanya.) Pada $t$ = 0:

$$x(0) = A\cos\varphi, \qquad v(0) = -A\omega\sin\varphi.$$

Persamaan pertama menentukan $\cos\varphi$ dari posisi awal. Namun setiap nilai $\cos\varphi$ antara −1 dan 1 dipenuhi oleh **dua** sudut dalam satu putaran, $+\varphi$ dan $-\varphi$. Untuk memilih yang benar, kita memakai persamaan kedua: jika benda mula-mula bergerak ke $+x$ ($v > 0$), maka $\sin\varphi < 0$; jika ke $-x$, maka $\sin\varphi > 0$.

| Keadaan pada t = 0 | φ | Bentuk x(t) |
|---|---|---|
| di $+A$, diam | 0 | $A\cos\omega t$ |
| di $-A$, diam | $\pi$ | $-A\cos\omega t$ |
| di O, bergerak ke $+x$ | $-\pi/2$ | $A\sin\omega t$ |
| di O, bergerak ke $-x$ | $+\pi/2$ | $-A\sin\omega t$ |

::: {.ketukar}
**Sering ketukar**

**Kalkulatormu hanya memberi satu jawaban.** $\cos^{-1}(0{,}5)$ di kalkulator menghasilkan 1,047 rad (60°), padahal $-1{,}047$ rad juga memenuhi. Kalkulator tidak tahu ke mana bendamu bergerak. Kamulah yang harus memilih dengan melihat arah gerak.
:::

::: {.contoh}
**Contoh 1.5 — Meramal posisi**

Balok pada Gambar 1.3 ($A$ = 5,0 cm, $T$ = 2,0 s) dilepas dari $x = +A$ pada $t$ = 0. (a) Tuliskan $x(t)$. (b) Di mana balok pada $t$ = 0,25 s dan $t$ = 1,5 s? (c) Kapan pertama kali balok berada di $x$ = −2,5 cm?

**Ditanya.** Persamaan $x(t)$, dua nilai posisi, dan satu waktu.

**Yang dibutuhkan.** $\omega = 2\pi/T$. Keadaan awal "di $+A$, diam" memberi $\varphi$ = 0.

**Hitung.**
(a) $\omega = 2\pi / 2{,}0\ \text{s} = \pi$ rad/s ≈ 3,14 rad/s, sehingga $x(t) = (5{,}0\ \text{cm})\cos(\pi t)$ dengan $t$ dalam sekon.
(b) $x(0{,}25) = 5{,}0\cos(0{,}25\pi) = 5{,}0 \times 0{,}707 = 3{,}5$ cm. $x(1{,}5) = 5{,}0\cos(1{,}5\pi) = 0$.
(c) $\cos(\pi t) = -0{,}5$. Sudut pertama yang memenuhi adalah $\pi t = 2\pi/3$, sehingga $t = 2/3$ s ≈ 0,67 s.

**Cek.** Pada $t$ = 0,25 s, sudah lewat setengah dari waktu tempuh ke O ($T/4$ = 0,5 s), tetapi balok baru bergerak 1,5 cm dari 5,0 cm jarak ke O. Itu masuk akal: balok mulai dari keadaan diam dan bergerak lambat di dekat ujung, lalu makin cepat saat mendekati O. Titik $t$ = 1,5 s = $3T/4$ adalah perpotongan nol kedua, sesuai Contoh 1.4. Waktu 0,67 s berada di antara $T/4$ (0,5 s, di O) dan $T/2$ (1 s, di $-A$), sesuai karena −2,5 cm terletak di antara O dan $-A$.
:::

::: {.contoh}
**Contoh 1.6 — Posisi sama, keadaan berbeda, fase berbeda**

Balok yang sama ($A$ = 5,0 cm, $T$ = 2,0 s) diamati mulai saat berada di $x$ = +2,5 cm. (a) Tentukan $\varphi$ jika balok sedang bergerak *menuju* O. (b) Tentukan $\varphi$ jika balok sedang bergerak *menjauhi* O. (c) Dalam kasus (a), kapan balok pertama kali mencapai $-A$?

**Ditanya.** Dua konstanta fase dan satu waktu.

**Yang dibutuhkan.** $\cos\varphi = x(0)/A$, lalu tanda $\sin\varphi$ dari arah gerak.

**Hitung.** $\cos\varphi = 2{,}5/5{,}0 = 0{,}5$, sehingga $\varphi = \pm\pi/3$.
(a) Menuju O dari sisi positif berarti bergerak ke $-x$, $v(0) < 0$, sehingga $\sin\varphi > 0$: $\varphi = +\pi/3$. Ini adalah keadaan titik P pada Gambar 1.3.
(b) Menjauhi O berarti bergerak ke $+x$, sehingga $\sin\varphi < 0$: $\varphi = -\pi/3$. Ini adalah keadaan titik Q.
(c) Balok mencapai $-A$ ketika fasenya $\pi$: $\pi t + \pi/3 = \pi$, sehingga $t = 2/3$ s ≈ 0,67 s.

**Cek.** Pada Gambar 1.3, P berada di $t = T/6$ = 0,33 s. Jika jam dimulai dari P, $-A$ (di $t$ = 1,0 s pada gambar) dicapai 0,67 s kemudian. Hasilnya cocok. Kasus (a) dan (b) mempunyai posisi awal yang sama, tetapi konstanta fasenya berbeda $2\pi/3$, sepertiga siklus. Dalam bahasa fase, inilah perbedaan antara "posisi sama" dan "keadaan sama".
:::

### Beda fase dua benda yang bergetar

Jika dua benda bergetar dengan periode yang sama, selisih fasenya tetap sepanjang waktu:

$$\Delta\varphi = (\omega t + \varphi_2) - (\omega t + \varphi_1) = \varphi_2 - \varphi_1.$$

Beda fase sering diukur dari **selang waktu** $\Delta t$ antara dua kejadian yang sama, misalnya keduanya mencapai puncak. Karena satu periode setara dengan $2\pi$,

$$\Delta\varphi = 2\pi\,\frac{\Delta t}{T}.$$

Tiga kasus mendapat nama khusus (Gambar 1.5): **sefase** ($\Delta\varphi$ = 0, $2\pi$, …): kedua benda selalu berada di sisi yang sama dan bergerak ke arah yang sama; **berlawanan fase** ($\Delta\varphi = \pi$): ketika satu di $+A$, yang lain di $-A$; dan **beda seperempat siklus** ($\Delta\varphi = \pi/2$): ketika satu diam di ujung, yang lain sedang melaju di tengah.

![Gambar 1.5 Dua bandul dengan periode sama (2 s) dan tiga beda fase. Pada panel tengah, bandul 2 mencapai puncaknya 0,5 s (seperempat periode) setelah bandul 1.](fig/1-5-beda-fase.png){width=100%}

::: {.contoh}
**Contoh 1.7 — Dari selang waktu ke beda fase**

Dua bandul identik berperiode 2,0 s. Bandul 2 mencapai ujung kanannya 0,50 s setelah bandul 1. (a) Berapa beda fasenya? (b) Di mana bandul 2 ketika bandul 1 berada di ujung kanan?

**Ditanya.** $\Delta\varphi$ dan posisi relatif.

**Yang dibutuhkan.** $\Delta\varphi = 2\pi\,\Delta t/T$.

**Hitung.** (a) $\Delta\varphi = 2\pi \times 0{,}50/2{,}0 = \pi/2$ rad (90°), dengan bandul 2 tertinggal.
(b) Bandul 2 tertinggal seperempat siklus dari keadaan "di ujung kanan". Seperempat siklus sebelum mencapai ujung kanan, sebuah bandul sedang melewati titik terendah ke kanan dengan laju terbesar. Jadi bandul 2 berada di O dan bergerak ke kanan.

**Cek.** Panel tengah Gambar 1.5: ketika kurva biru di puncak ($t$ = 0), kurva jingga berada di nol dan sedang naik. Cocok.
:::

## 1.7 Pegas: kosakata yang sama, benda yang lain

Semua istilah di bab ini juga berlaku untuk balok pada pegas (Gambar 1.1b). Posisi setimbang adalah posisi saat pegas tidak teregang, simpangan $x$ diukur dari sana, dan $A$, $T$, $f$, $\omega$, serta $\varphi$ berarti sama persis. Kosakata ini tidak bergantung pada benda yang bergetar. Itulah gunanya: begitu kamu fasih, kamu bisa memakainya untuk molekul yang bergetar, senar gitar, atau medan listrik dalam gelombang cahaya.

::: {.contoh}
**Contoh 1.8 — Membaca rekaman video**

Gerak balok pada pegas direkam dengan kamera. Pada rekaman, balok berada di ujung kanan, +4,0 cm, pada $t$ = 0,10 s; di ujung kiri, −4,0 cm, pada $t$ = 0,45 s; dan kembali di ujung kanan pada $t$ = 0,80 s. Tentukan $A$, $T$, $f$, dan $\omega$.

**Ditanya.** Empat besaran gerak.

**Yang dibutuhkan.** Amplitudo dari titik ujung. Periode dari dua keadaan yang sama berurutan: kedua kejadian "di ujung kanan, diam".

**Hitung.** $A$ = 4,0 cm. $T$ = 0,80 s − 0,10 s = 0,70 s. $f$ = 1/0,70 s = 1,43 Hz. $\omega = 2\pi/0{,}70\ \text{s}$ = 8,98 rad/s.

**Cek.** Dari kanan ke kiri memakan 0,35 s, tepat setengah periode, sesuai dengan film Gambar 1.2. Memakai selisih kanan–kiri (0,35 s) sebagai periode adalah kesalahan "A → B" dari awal bab.
:::

Ada satu perbedaan penting antara pegas dan bandul yang belum bisa kita jelaskan. Jika balok pada pegas ditarik 2 cm atau 6 cm (selama pegasnya tidak teregang berlebihan), periodenya **tetap sama**: pegas ideal benar-benar isokron, tidak hanya untuk simpangan kecil. Bandul hanya isokron secara pendekatan (Gambar 1.4). Mengapa dua benda yang sama-sama "berayun bolak-balik" berperilaku berbeda? Jawabannya terletak pada **gaya** yang menarik benda kembali ke posisi setimbang, dan itulah pertanyaan Bab 2: *kenapa benda berbalik?*

## Ringkasan Bab 1

- **Satu getaran** selesai ketika **keadaan gerak** (posisi *dan* kecepatan) terulang untuk pertama kali. Dari ujung ke ujung (A → B) baru setengah getaran. Setiap posisi di antara kedua ujung dilewati dua kali per getaran, dengan arah berlawanan.
- **Posisi setimbang**: tempat benda bisa diam. **Simpangan** ($x$, $\theta$, atau $s = L\theta$): letak bertanda dari posisi setimbang. **Amplitudo** $A$: besar simpangan terjauh, bukan jarak ujung ke ujung. Jarak tempuh per getaran sama dengan $4A$.
- **Periode** $T$ (s) dan **frekuensi** $f = 1/T$ (Hz). Ukur periode dari banyak getaran, mulai dan berhenti di titik setimbang dengan arah yang sama, dan hitung dari nol.
- Periode bandul sederhana **bergantung sedikit pada amplitudo** (Huygens, 1673; Gambar 1.4). Di bawah sekitar 15°, selisihnya kurang dari 0,5 %. Pegas ideal isokron sepenuhnya.
- Pada grafik $x$–$t$: tinggi puncak = $A$, jarak antarpuncak = $T$, kemiringan = kecepatan.
- $x(t) = A\cos(\omega t + \varphi)$, dengan $\omega = 2\pi/T = 2\pi f$ (rad/s). $\varphi$ ditentukan oleh posisi awal **dan** arah gerak awal. Beda fase: $\Delta\varphi = 2\pi\,\Delta t/T$.

::: {.ketukar}
**Daftar "sering ketukar" bab ini**

A → B vs A → B → A · posisi sama vs keadaan sama · amplitudo vs jarak ujung ke ujung · *recursus* (satu lintasan) vs periode · hitungan "satu" vs "nol" saat mulai · sikloid Huygens vs bandul sederhana · grafik $x$–$t$ vs lintasan · $f$ (Hz) vs $\omega$ (rad/s) · jawaban tunggal $\cos^{-1}$ vs dua kemungkinan fase.
:::
