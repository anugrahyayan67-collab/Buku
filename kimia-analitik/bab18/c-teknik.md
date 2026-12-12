## 18.9 Perkenalan kromatografi gas

Pada **kromatografi gas** (KG), fase gerak adalah gas pembawa inert (helium, nitrogen, atau hidrogen), dan fase diam adalah cairan kental atau polimer yang dilapiskan pada dinding dalam kolom kapiler. A. T. James dan A. J. P. Martin memperkenalkannya pada tahun 1952, dan dalam satu dasawarsa KG menjadi teknik pemisahan yang paling banyak dipakai untuk zat atsiri.

Susunan dasar KG:

1. **Injektor** bersuhu tinggi (sekitar 250 °C) menguapkan 1 µL sampel cair dengan cepat. Pada mode *split*, hanya sebagian kecil uap (misalnya 1/50) masuk kolom agar kolom tidak kelebihan beban; pada mode *splitless*, hampir semuanya masuk, untuk analisis renik.
2. **Kolom kapiler** silika lebur, biasanya 15–60 m panjang dan diameter dalam 0,25–0,53 mm, dilapisi fase diam setebal 0,1–5 µm, misalnya polidimetilsiloksan (nonpolar) atau polietilena glikol (polar). Kolom ditempatkan dalam oven.
3. **Pemrograman suhu.** Karena tekanan uap naik tajam dengan suhu (subbab 15.1), *k* zat sangat bergantung pada suhu kolom. Oven dinaikkan suhunya selama analisis (misalnya 50 °C sampai 280 °C dengan kenaikan 10 °C/menit), sehingga zat yang sangat atsiri terpisah di awal, dan zat bertitik didih tinggi tetap keluar dalam waktu wajar dengan puncak yang tajam.
4. **Detektor.** Detektor ionisasi nyala (FID) membakar zat organik dalam nyala hidrogen dan mengukur ion yang terbentuk; peka (sekitar nanogram), linear dalam rentang sangat lebar, tetapi tidak melihat air, CO₂, atau gas tetap. Detektor konduktivitas termal (TCD) melihat semua zat, tetapi kurang peka. Detektor penangkap elektron (ECD) sangat peka terhadap zat berhalogen seperti pestisida organoklorin. Spektrometer massa (KG-SM) memberi spektrum setiap puncak, sehingga sekaligus mengidentifikasi.

Batas utama KG: zat harus dapat **menguap tanpa terurai** pada suhu kolom. Gula, asam amino, protein, garam, dan banyak obat tidak memenuhinya. Sebagian dapat diubah menjadi turunan yang atsiri (**derivatisasi**, misalnya gugus –OH diubah menjadi eter trimetilsilil), tetapi untuk zat seperti itu KCKT biasanya lebih tepat.

<!-- GAMBAR NANTI: skema KG: tabung gas, injektor split/splitless, kolom kapiler dalam oven, detektor FID, pencatat -->

Waktu retensi bergantung pada kolom, aliran, dan program suhu, sehingga sulit dibandingkan antarlaboratorium. Kovats mengusulkan **indeks retensi** yang membandingkan zat dengan deret alkana normal: alkana C*n* diberi indeks 100*n* (oktana 800, nonana 900), dan zat X yang keluar di antara alkana C*n* dan C*n*+1 pada pemisahan isotermal diberi indeks:

$$I = 100\left[n + \frac{\log t'_\text{R,X} - \log t'_{\text{R},n}}{\log t'_{\text{R},n+1} - \log t'_{\text{R},n}}\right] \qquad \text{(18.10)}$$

dengan *t*′R waktu retensi terkoreksi. Indeks ini jauh lebih tetap antarlaboratorium daripada waktu retensi, dan pustaka indeks retensi minyak atsiri, misalnya, dipakai bersama spektrum massa untuk mengidentifikasi komponen.

::: {.contoh}
**Contoh 18.9 · Indeks retensi sebuah komponen minyak atsiri**

Pada KG isotermal dengan kolom polidimetilsiloksan, *t*M = 0,80 menit. Oktana keluar pada 5,00 menit, nonana pada 8,60 menit, dan komponen X pada 6,40 menit. Hitung indeks retensi X.

**Perkiraan.** X keluar di antara oktana dan nonana, agak lebih dekat ke oktana dalam skala logaritma: sekitar 840–850.

**Penyelesaian.** *t*′R: oktana 4,20; X 5,60; nonana 7,80 menit. Dengan persamaan (18.10): *I* = 100 × [8 + (log 5,60 − log 4,20)/(log 7,80 − log 4,20)] = 100 × [8 + 0,1249/0,2688] = **846**.

**Memahami hasil.** Skala logaritma dipakai karena pada KG isotermal log *t*′R alkana naik hampir linear dengan jumlah atom karbon: setiap gugus CH₂ tambahan mengalikan *t*′R dengan faktor yang hampir tetap (di sini 7,80/4,20 = 1,86). Bila pustaka menyebut suatu zat memiliki *I* ≈ 846 pada fase diam yang sama, X adalah kandidat kuat, tetapi tetap perlu dikonfirmasi dengan spektrum massa: banyak zat memiliki indeks yang hampir sama.
:::

::: {.kuis}
**Kuis cepat 18.9**

(a) Mengapa pemrograman suhu mempertajam puncak zat yang keluar belakangan? (b) Mengapa FID tidak dapat dipakai untuk menentukan air dalam etanol, dan detektor apa yang dapat?
:::

## 18.10 Perkenalan kromatografi cair kinerja tinggi

**Kromatografi cair kinerja tinggi** (KCKT, *high-performance liquid chromatography*, HPLC) memakai butiran fase diam yang sangat kecil (1,7–5 µm). Butiran kecil memperkecil suku *A* dan *C* dalam persamaan van Deemter, tetapi menuntut tekanan tinggi untuk mendorong fase gerak: 100–400 bar untuk butiran 3–5 µm, dan lebih dari 1000 bar untuk butiran di bawah 2 µm (sering disebut UHPLC).

<!-- GAMBAR NANTI: skema KCKT: botol pelarut, pompa, injektor lingkar, kolom C18, detektor UV, limbah -->

Susunan dasar KCKT: **pompa** yang memberi aliran tetap (biasanya 0,2–2 mL/menit), **injektor** dengan lingkar sampel (5–20 µL), **kolom** baja tahan karat (misalnya 150 mm × 4,6 mm berisi C18 5 µm), dan **detektor**: UV–tampak (paling umum, untuk zat yang menyerap cahaya), fluoresensi (sangat peka dan selektif), indeks bias (untuk gula, tidak peka), atau spektrometer massa.

Sebagian besar pemisahan memakai **fase terbalik**: fase diam C18 atau C8, fase gerak air dicampur metanol atau asetonitril. Air adalah pelarut "lemah" (zat organik ingin keluar darinya dan menempel pada C18), dan pelarut organik adalah pelarut "kuat". Untuk banyak molekul kecil, log *k* turun hampir linear dengan fraksi volume pelarut organik φ:

log *k* ≈ log *k*w − *S*φ,

dengan *S* sekitar 3–5. Aturan praktis yang dihasilkannya: **menaikkan pelarut organik 10 % menurunkan *k* sekitar 2–3 kali**. Pada elusi **isokratik**, komposisi fase gerak tetap; pada elusi **bergradien**, persen pelarut organik dinaikkan selama analisis, sehingga campuran dengan rentang polaritas lebar dapat dipisahkan dalam satu kali suntik, seperti pemrograman suhu pada KG.

::: {.contoh}
**Contoh 18.10 · Mengatur kekuatan fase gerak**

Suatu obat memiliki *k* = 12 dengan asetonitril–air 40 : 60. Analis menginginkan *k* sekitar 3 agar analisis lebih cepat. Dengan *S* = 4, berapa persen asetonitril yang diperlukan? Berapa *k* pada 50 % asetonitril?

**Perkiraan.** *k* harus turun 4 kali, sedangkan setiap 10 % menurunkan *k* sekitar 2,5 kali: diperlukan sekitar 15 % tambahan.

**Penyelesaian.** Δφ = log (12/3)/*S* = 0,602/4 = 0,15, sehingga asetonitril **55 %**. Pada 50 %: *k* = 12 × 10⁻⁴ˣ⁰·¹⁰ = **4,8**.

**Memahami hasil.** Mengubah persen pelarut organik adalah cara cepat mengatur *k* ke daerah 2–10. Tetapi perhatikan: obat dan pengotornya biasanya memiliki *S* yang sedikit berbeda, sehingga mengubah φ juga mengubah α, kadang memperbaiki dan kadang merusak pemisahan. Setelah *k* diatur, resolusi selalu harus diperiksa lagi.
:::

::: {.kuis}
**Kuis cepat 18.10**

(a) Mengapa air disebut pelarut lemah pada fase terbalik tetapi pelarut kuat pada fase normal dengan silika? (b) Mengapa detektor UV tidak cocok untuk menentukan glukosa dalam minuman?
:::

## 18.11 Elektroforesis

**Elektroforesis** memisahkan ion menurut kecepatan geraknya dalam medan listrik. Ion dengan muatan *q* dalam medan *E* mencapai kecepatan tetap ketika gaya listrik diimbangi gaya gesek fluida: *v* = μ*E*, dengan **mobilitas elektroforetik** μ yang kira-kira sebanding dengan *q*/*r* (muatan dibagi jari-jari terhidrasi). Elektroforesis bukan kromatografi dalam arti ketat (tidak ada fase diam yang menahan), tetapi bahasa dan alat ukurnya sama: waktu migrasi, lebar puncak, jumlah pelat, dan resolusi.

**Elektroforesis gel** memakai lempeng gel poliakrilamida atau agarosa. Pada SDS-PAGE, protein dibungkus deterjen bermuatan negatif sehingga muatan per massanya hampir sama, dan gel menghambat molekul besar lebih kuat: protein terpisah menurut massa molar. DNA terpisah menurut panjangnya dengan cara yang sama.

**Elektroforesis kapiler** (EK) memakai kapiler silika lebur berdiameter 25–75 µm dan panjang 30–100 cm, diisi penyangga, dengan beda potensial 10–30 kV. Dinding silika bermuatan negatif menarik kation dari penyangga, dan lapisan kation ini terseret ke katode membawa seluruh cairan: **aliran elektroosmotik**. Aliran ini berbentuk sumbat datar, bukan parabola, sehingga hampir tidak melebarkan pita. Kation, zat netral, dan anion semuanya terbawa ke detektor di dekat katode, dengan kecepatan berbeda. Waktu migrasi ke detektor:

$$t = \frac{L_\text{d}\,L_\text{t}}{\mu_\text{app}\,V} \qquad \text{(18.11)}$$

dengan *L*d panjang sampai detektor, *L*t panjang total kapiler, *V* beda potensial, dan μapp mobilitas tampak (elektroforetik ditambah elektroosmotik). Karena tidak ada butiran (tanpa suku *A*) dan tidak ada fase diam (tanpa suku *C*), satu-satunya sumber pelebaran adalah difusi longitudinal, dan jumlah pelatnya *N* = μapp*V**L*d/(2*D**L*t) bisa mencapai ratusan ribu.

::: {.contoh}
**Contoh 18.11 · Waktu migrasi dan jumlah pelat pada elektroforesis kapiler**

Kapiler panjang total 60 cm, panjang ke detektor 50 cm, beda potensial 25 kV. Suatu ion kecil memiliki μapp = 4,0 × 10⁻⁴ cm² V⁻¹ s⁻¹ dan koefisien difusi 1,0 × 10⁻⁵ cm²/s. Hitung waktu migrasi dan jumlah pelat.

**Perkiraan.** Medan 25 000/60 ≈ 420 V/cm; kecepatan 4 × 10⁻⁴ × 420 ≈ 0,17 cm/s; 50 cm memerlukan sekitar 300 s.

**Penyelesaian.** Dengan persamaan (18.11): *t* = (50 × 60)/(4,0 × 10⁻⁴ × 25 000) = **300 s** (5,0 menit). *N* = (4,0 × 10⁻⁴ × 25 000 × 50)/(2 × 1,0 × 10⁻⁵ × 60) = **4,2 × 10⁵**.

**Memahami hasil.** Empat ratus ribu pelat dalam lima menit, sekitar tiga puluh kali kolom KCKT di Contoh 18.4. Rumus *N* menunjukkan resep yang mengejutkan: naikkan tegangan. Tegangan lebih tinggi mempersingkat waktu, sehingga difusi punya lebih sedikit waktu untuk menyebarkan pita. Batasnya adalah panas Joule dari arus listrik, yang menimbulkan gradien suhu di kapiler; itulah sebabnya kapiler dibuat sangat sempit.
:::

::: {.kuis}
**Kuis cepat 18.11**

(a) Pada SDS-PAGE, mengapa protein bergerak menurut massa, bukan menurut muatan aslinya? (b) Bila tegangan EK dinaikkan dari 25 kV menjadi 30 kV, bagaimana waktu migrasi dan *N* berubah?
:::

## 18.12 Analisis kualitatif dan kuantitatif dari kromatogram

**Identifikasi.** Bukti kromatografi untuk identitas suatu zat, dari yang paling lemah ke yang paling kuat:

1. waktu retensi (atau *R*f) sama dengan baku yang dijalankan pada kondisi yang sama;
2. sampel yang ditambah baku (*spiking*) memberi satu puncak yang membesar, bukan puncak ganda atau bahu;
3. waktu retensi sama pada **dua sistem yang mekanismenya berbeda** (misalnya fase terbalik dan fase normal, atau dua kolom KG yang polaritasnya berbeda);
4. detektor yang memberi informasi struktur: spektrum UV dari detektor larik dioda, dan terutama spektrum massa.

**Kuantisasi.** Luas puncak (atau tingginya, untuk puncak yang sempit dan simetris) sebanding dengan jumlah zat yang masuk detektor. Tiga cara memakainya:

- **Baku eksternal**: kurva kalibrasi luas terhadap konsentrasi dari larutan baku yang disuntikkan terpisah. Sederhana, tetapi peka terhadap ketidaktelitian volume suntikan dan kehilangan selama penyiapan sampel.
- **Baku internal** (Bab 4): sejumlah tertentu zat S yang mirip analit tetapi terpisah darinya ditambahkan ke setiap sampel dan baku. Yang dipakai adalah perbandingan luas *A*X/*A*S. Galat volume suntikan dan sebagian kehilangan penyiapan terbagi habis. Faktor respons relatif:

$$F = \frac{A_\text{X}/[\text{X}]}{A_\text{S}/[\text{S}]} \qquad \text{(18.12)}$$

  ditentukan dari campuran baku, lalu dipakai untuk sampel: [X] = (*A*X/*A*S)[S]/*F*.
- **Normalisasi luas**: persen setiap komponen = luasnya dibagi jumlah semua luas. Hanya sah bila semua komponen keluar dan terdeteksi dengan respons yang sama, sesuatu yang jarang benar kecuali untuk deret homolog pada FID.

::: {.contoh}
**Contoh 18.12 · Baku internal pada KG**

Campuran baku berisi analit X 10,0 µg/mL dan baku internal S 8,0 µg/mL memberi luas puncak 4520 dan 3810. Ke dalam ekstrak sampel ditambahkan S sampai 8,0 µg/mL; luas puncak X dan S adalah 2980 dan 3950. Hitung [X] dalam ekstrak.

**Perkiraan.** Dalam baku, perbandingan luas X/S ≈ 1,19 untuk perbandingan konsentrasi 1,25. Dalam sampel, perbandingan luas ≈ 0,75, jadi [X]/[S] ≈ 0,75 × 1,25/1,19 ≈ 0,79, [X] ≈ 6,3 µg/mL.

**Penyelesaian.** Dengan persamaan (18.12): *F* = (4520/10,0)/(3810/8,0) = 452,0/476,3 = **0,949**. [X] = (2980/3950) × 8,0/0,949 = **6,36 µg/mL**.

**Memahami hasil.** Luas S di sampel (3950) sedikit lebih besar daripada di baku (3810), mungkin karena volume suntikan sedikit berbeda. Baku internal menghapus galat itu: yang dipakai adalah perbandingan, bukan luas mutlak. Agar ini sah, S harus ditambahkan sedini mungkin dalam penyiapan sampel, harus terpisah sempurna dari X dan dari komponen matriks, dan respons detektornya harus sebanding dengan konsentrasi pada rentang yang sama.
:::

::: {.kuis}
**Kuis cepat 18.12**

(a) Mengapa normalisasi luas pada detektor UV dapat memberi kemurnian yang menyesatkan? (b) Puncak sampel tepat pada waktu retensi baku, tetapi spektrum UV di sisi depan dan belakang puncak berbeda. Apa kesimpulanmu?
:::

::: {.awas}
**Awas · Kesalahan yang sering terjadi pada kromatografi**

1. **Mengukur *R*f dari tepi pelat.** Jarak zat dan jarak pelarut keduanya diukur dari **garis awal**, bukan dari tepi bawah pelat. Mengukur dari tepi membuat semua *R*f terlalu besar.
2. **Kelebihan beban.** Sampel terlalu pekat membuat puncak berbentuk segitiga miring atau bercak berekor, waktu retensi bergeser, dan resolusi hilang. Bila bentuk puncak berubah dengan jumlah suntikan, encerkan sampel.
3. **Membaca *k* tanpa *t*M.** Faktor retensi memerlukan waktu mati yang benar. Pada KCKT, *t*M dapat ditaksir dari gangguan garis dasar pertama setelah suntikan atau dengan zat yang tidak tertahan (misalnya urasil pada C18); memakai nol sebagai *t*M membuat *k* terlalu besar.
4. **Menyimpulkan identitas dari satu waktu retensi.** Lihat subbab 18.12: satu sistem kromatografi tidak cukup untuk membuktikan identitas.
5. **Pelarut sampel lebih kuat dari fase gerak.** Menyuntikkan sampel dalam asetonitril murni ke KCKT fase terbalik dengan fase gerak 20 % asetonitril membuat puncak awal pecah atau melebar, karena zat bergerak cepat di "sumbat" pelarut kuat sebelum tertahan. Larutkan sampel dalam fase gerak bila memungkinkan.
:::

::: {.inti}
**Inti bab**

1. Kromatografi adalah distribusi berulang antara fase diam dan fase gerak; zat bergerak hanya ketika berada di fase gerak, sehingga zat yang lebih tertahan tertinggal.
2. Faktor retensi *k* = (*t*R − *t*M)/*t*M = *K**V*S/*V*M (18.1); selektivitas α = *k*₂/*k*₁ (18.2) ditentukan kimia sistem.
3. Jumlah pelat *N* = 16(*t*R/*W*)² = 5,54(*t*R/*W*½)² (18.3, 18.4); tinggi pelat *H* = *L*/*N* (18.5).
4. Pelebaran pita adalah penjumlahan varians dari lintasan ganda, difusi longitudinal, dan transfer massa: *H* = *A* + *B*/*u* + *Cu* (18.6); ada laju alir optimum.
5. Resolusi (18.7) bergantung pada √*N*, (α − 1)/α, dan *k*/(1 + *k*) (18.8); memperbaiki α paling efektif, memperpanjang kolom paling mahal.
6. KLT: *R*f (18.9) dan *k* = (1 − *R*f)/*R*f; identifikasi dengan baku di pelat yang sama; kolom kilat: CV ≈ 1/*R*f.
7. KG untuk zat atsiri dan tahan panas (indeks retensi Kovats, 18.10); KCKT fase terbalik untuk zat tidak atsiri, dengan kekuatan pelarut organik sebagai pengatur *k*; elektroforesis memisahkan menurut *q*/*r* dengan efisiensi sangat tinggi (18.11).
8. Identifikasi memerlukan bukti dari dua sistem atau detektor berinformasi struktur; kuantisasi dengan baku eksternal, baku internal (18.12), atau normalisasi dengan hati-hati.
:::

::: {.terapan}
**Terapan · Kadar alkohol darah dengan kromatografi gas ruang uap**

Ketika pengemudi dicurigai mengemudi di bawah pengaruh alkohol, uji napas di tepi jalan hanya penyaringan. Bukti hukum biasanya berasal dari analisis darah dengan **KG ruang uap** (*headspace*). Sedikit darah dimasukkan ke vial tertutup bersama larutan baku internal, biasanya *n*-propanol atau *t*-butanol, lalu vial dipanaskan pada suhu tetap sampai etanol setimbang antara cairan dan ruang uap di atasnya. Sebagian uap disuntikkan ke KG dengan FID.

Hampir setiap bab bagian kedua buku ini hadir di sana. Kesetimbangan cair–uap (Bab 15) dan prinsip "ambil sebagian, asal terulang" yang sama dengan SPME (subbab 16.10) membuat matriks darah yang kotor tidak pernah masuk kolom. Baku internal (subbab 18.12) menghapus galat volume dan perbedaan matriks. Banyak laboratorium memakai **dua kolom dengan polaritas berbeda**, sesuai pelajaran subbab 18.12: etanol harus muncul pada waktu retensi yang benar di keduanya sebelum hasilnya dilaporkan, karena zat lain seperti aseton atau isopropanol dapat muncul di dekatnya. Hasil yang menentukan nasib seseorang di pengadilan bersandar pada konsep-konsep yang sama dengan yang kamu pelajari di bab ini.
:::

## Menuju buku berikutnya

Sekarang kita dapat menjawab teka-teki jamu. Satu lembar pelat KLT dapat memisahkan satu senyawa dari ratusan senyawa lain karena setiap milimeter lapisan silika menjadi tahap kesetimbangan baru: selisih kecil dalam kesukaan senyawa terhadap silika dan pelarut diulang ratusan kali selama pelarut naik. Corong pisah memberi satu tahap; pelat KLT memberi ratusan, dan kolom KCKT belasan ribu. Itulah seluruh perbedaan antara Bab 16 dan Bab 18.

Apakah bercak yang sejajar cukup sebagai bukti? Belum. Bercak sejajar hanya berarti bahwa senyawa dalam jamu dan obat baku tidak dapat dibedakan **oleh sistem ini**. Analis yang baik kemudian menotolkan campuran sampel dan baku di satu titik, mengulang dengan fase gerak lain, memeriksa warna bercak dengan pereaksi penyemprot, lalu mengirim ekstraknya ke KCKT dengan detektor larik dioda atau spektrometer massa untuk bukti yang tidak bergantung pada bukti pertama. Kebiasaan meminta bukti kedua yang bebas dari yang pertama adalah kebiasaan yang sama dengan yang kita bangun sejak Bab 1: memeriksa hasil dengan cara lain, memperkirakan sebelum menghitung, dan bertanya "bagaimana kalau aku salah?".

Buku ini berhenti di gerbang instrumen. Kita sudah memiliki dasarnya: kesetimbangan, stoikiometri, statistik, titrasi, gravimetri, elektrokimia sederhana, dan seluruh gagasan pemisahan. *Kimia Analitik 2* akan membuka gerbang itu: bagaimana cahaya diserap dan dipancarkan (spektrofotometri UV–tampak, inframerah, serapan dan emisi atom), dan bagaimana kromatografi gas dan cair dirancang, dioptimumkan, dan digabungkan dengan spektrometri massa. Di sana, setiap angka yang keluar dari layar instrumen tetap harus melewati pertanyaan yang sama dengan yang diajukan Tswett pada pita-pita pigmennya: benarkah ini satu zat, dan seberapa yakin aku tentang jumlahnya?
