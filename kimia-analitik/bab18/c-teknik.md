## 18.9 Perkenalan kromatografi gas

Pada **kromatografi gas** (KG), fase gerak adalah gas pembawa inert (helium, nitrogen, atau hidrogen), dan fase diam adalah cairan kental atau polimer yang dilapiskan pada dinding dalam kolom kapiler. A. T. James dan A. J. P. Martin memperkenalkannya pada tahun 1952, dan dalam satu dasawarsa KG menjadi teknik pemisahan yang paling banyak dipakai untuk zat atsiri.

Susunan dasar KG:

1. **Injektor** bersuhu tinggi (sekitar 250 °C) menguapkan 1 µL sampel cair dengan cepat. Pada mode *split*, hanya sebagian kecil uap (misalnya 1/50) masuk kolom agar kolom tidak kelebihan beban; pada mode *splitless*, hampir semuanya masuk, untuk analisis renik.
2. **Kolom kapiler** silika lebur, biasanya 15–60 m panjang dan diameter dalam 0,25–0,53 mm, dilapisi fase diam setebal 0,1–5 µm, misalnya polidimetilsiloksan (nonpolar) atau polietilena glikol (polar). Kolom ditempatkan dalam oven.
3. **Pemrograman suhu.** Karena tekanan uap naik tajam dengan suhu (subbab 15.1), *k* zat sangat bergantung pada suhu kolom. Oven dinaikkan suhunya selama analisis (misalnya 50 °C sampai 280 °C dengan kenaikan 10 °C/menit), sehingga zat yang sangat atsiri terpisah di awal, dan zat bertitik didih tinggi tetap keluar dalam waktu wajar dengan puncak yang tajam.
4. **Detektor.** Detektor ionisasi nyala (FID) membakar zat organik dalam nyala hidrogen dan mengukur ion yang terbentuk; peka (sekitar nanogram), linear dalam rentang sangat lebar, tetapi tidak melihat air, CO₂, atau gas tetap. Detektor konduktivitas termal (TCD) melihat semua zat, tetapi kurang peka. Detektor penangkap elektron (ECD) sangat peka terhadap zat berhalogen seperti pestisida organoklorin. Spektrometer massa (KG-SM) memberi spektrum setiap puncak, sehingga sekaligus mengidentifikasi.

Batas utama KG: zat harus dapat **menguap tanpa terurai** pada suhu kolom. Gula, asam amino, protein, garam, dan banyak obat tidak memenuhinya. Sebagian dapat diubah menjadi turunan yang atsiri (**derivatisasi**, misalnya gugus –OH diubah menjadi eter trimetilsilil), tetapi untuk zat seperti itu KCKT biasanya lebih tepat.

![Gambar 18.6 Aliran dalam kromatografi gas dengan detektor ionisasi nyala. Sampel masuk melalui injektor. Komponen dipisahkan di kolom dan menghasilkan sinyal saat keluar menuju detektor. Garis putus-putus membawa informasi.](fig/kg.png)

Waktu retensi bergantung pada kolom, aliran, dan program suhu, sehingga sulit dibandingkan antarlaboratorium. Kovats mengusulkan **indeks retensi** yang membandingkan zat dengan deret alkana normal: alkana C*n* diberi indeks 100*n* (oktana 800, nonana 900), dan zat X yang keluar di antara alkana C*n* dan C*n*+1 pada pemisahan isotermal diberi indeks:

$$I = 100\left[n + \frac{\log t'_\text{R,X} - \log t'_{\text{R},n}}{\log t'_{\text{R},n+1} - \log t'_{\text{R},n}}\right] \qquad \text{(18.14)}$$

dengan *t*′R waktu retensi terkoreksi. Indeks ini jauh lebih tetap antarlaboratorium daripada waktu retensi, dan pustaka indeks retensi minyak atsiri, misalnya, dipakai bersama spektrum massa untuk mengidentifikasi komponen.

::: {.contoh}
**Contoh 18.17 · Indeks retensi sebuah komponen minyak atsiri**

Pada KG isotermal dengan kolom polidimetilsiloksan, *t*M = 0,80 menit. Oktana keluar pada 5,00 menit, nonana pada 8,60 menit, dan komponen X pada 6,40 menit. Hitung indeks retensi X.

**Perkiraan.** X keluar di antara oktana dan nonana, agak lebih dekat ke oktana dalam skala logaritma: sekitar 840–850.

**Penyelesaian.** *t*′R: oktana 4,20; X 5,60; nonana 7,80 menit. Dengan persamaan (18.14): *I* = 100 × [8 + (log 5,60 − log 4,20)/(log 7,80 − log 4,20)] = 100 × [8 + 0,1249/0,2688] = **846**.

**Memahami hasil.** Skala logaritma dipakai karena pada KG isotermal log *t*′R alkana naik hampir linear dengan jumlah atom karbon: setiap gugus CH₂ tambahan mengalikan *t*′R dengan faktor yang hampir tetap (di sini 7,80/4,20 = 1,86). Bila pustaka menyebut suatu zat memiliki *I* ≈ 846 pada fase diam yang sama, X adalah kandidat kuat, tetapi tetap perlu dikonfirmasi dengan spektrum massa: banyak zat memiliki indeks yang hampir sama.
:::

Dua angka menjelaskan mengapa KG sangat peka dan sekaligus mudah kelebihan beban. Kolom kapiler 0,25 mm dengan lapisan fase diam 0,25 µm hanya memuat beberapa miligram fase diam, sehingga kapasitas sampelnya puluhan nanogram per komponen; lebih dari itu, isoterm menjadi taklinear dan puncak berbentuk segitiga (subbab 18.8). Di sisi lain, FID dapat melihat sekitar satu nanogram karbon atau kurang. Mode *split* dan *splitless* adalah cara menempatkan jumlah zat di antara kedua batas itu.

::: {.contoh}
**Contoh 18.18 · Berapa yang sebenarnya masuk kolom?**

Sebanyak 1,0 µL larutan minyak atsiri yang mengandung komponen utama 1000 µg/mL disuntikkan dengan perbandingan *split* 50 : 1 (50 bagian dibuang, 1 bagian masuk kolom). (a) Berapa nanogram komponen itu masuk kolom? (b) Bila analisis yang sama dipakai untuk pestisida 0,05 µg/mL, berapa yang masuk kolom, dan apa yang sebaiknya diubah?

**Perkiraan.** 1 µL × 1000 µg/mL = 1 µg = 1000 ng; dibagi sekitar 50: sekitar 20 ng.

**Penyelesaian.** (a) Zat yang disuntikkan = 1,0 × 10⁻³ mL × 1000 µg/mL = 1,0 µg. Bagian yang masuk = 1/(50 + 1), sehingga **20 ng** masuk kolom. (b) Dengan cara yang sama: 1,0 × 10⁻³ × 0,05/51 µg = 1,0 × 10⁻⁶ µg = **0,001 ng** (1 pg), di bawah batas deteksi FID. Gunakan mode *splitless* (hampir semuanya masuk, sekitar 50 pg), pekatkan ekstrak lebih dulu (Bab 16), dan pakai detektor yang selektif dan peka untuk pestisida, misalnya ECD atau SM.

**Memahami hasil.** Perbandingan *split* bukan sekadar pengaturan alat, melainkan faktor pengenceran yang harus masuk ke perhitungan batas deteksi. Mode *split* melindungi kolom dari sampel pekat dan memberi puncak yang sangat tajam karena uap masuk kolom dalam waktu singkat; mode *splitless* memasukkan hampir semuanya, tetapi uap masuk pelan-pelan selama puluhan detik, sehingga zat harus "dikumpulkan" lagi di ujung kolom yang dingin sebelum pemrograman suhu dimulai.
:::

Ketergantungan retensi pada suhu di KG mengikuti persamaan (18.4) dari subbab 18.3, dengan Δ*H*° yang besar. Karena itu, dalam pemisahan isotermal, zat yang titik didihnya berbeda 50 °C dapat memiliki *k* yang berbeda puluhan kali: yang satu keluar terlalu cepat tanpa terpisah, yang lain keluar terlalu lambat sebagai puncak lebar dan rendah. Pemrograman suhu memecahkan masalah ini dengan "melepas" setiap zat ketika suhunya cukup tinggi. Pada saat dilepas, setiap zat bergerak dengan *k* yang efektif hampir sama, sehingga lebar puncaknya pun hampir sama di sepanjang kromatogram. Untuk derivatisasi, pereaksi silil seperti BSTFA mengganti H aktif pada –OH, –COOH, dan –NH dengan gugus trimetilsilil; ikatan hidrogen hilang, titik didih efektif turun, dan zat yang tadinya terurai di injektor menjadi atsiri dan stabil.

::: {.kuis}
**Kuis cepat 18.9**

(a) Mengapa pemrograman suhu mempertajam puncak zat yang keluar belakangan? (b) Mengapa FID tidak dapat dipakai untuk menentukan air dalam etanol, dan detektor apa yang dapat?
:::

## 18.10 Perkenalan kromatografi cair kinerja tinggi

**Kromatografi cair kinerja tinggi** (KCKT, *high-performance liquid chromatography*, HPLC) memakai butiran fase diam yang sangat kecil (1,7–5 µm). Butiran kecil memperkecil suku *A* dan *C* dalam persamaan van Deemter, tetapi menuntut tekanan tinggi untuk mendorong fase gerak: 100–400 bar untuk butiran 3–5 µm, dan lebih dari 1000 bar untuk butiran di bawah 2 µm (sering disebut UHPLC).

![Gambar 18.7 Kromatografi cair dengan detektor ultraviolet. Pompa menggerakkan pelarut. Sampel masuk sesudah pompa. Eluat melewati sel detektor dan menuju limbah. Pencatat menerima sinyal listrik.](fig/kckt.png)

Susunan dasar KCKT: **pompa** yang memberi aliran tetap (biasanya 0,2–2 mL/menit), **injektor** dengan lingkar sampel (5–20 µL), **kolom** baja tahan karat (misalnya 150 mm × 4,6 mm berisi C18 5 µm), dan **detektor**: UV–tampak (paling umum, untuk zat yang menyerap cahaya), fluoresensi (sangat peka dan selektif), indeks bias (untuk gula, tidak peka), atau spektrometer massa.

Sebagian besar pemisahan memakai **fase terbalik**: fase diam C18 atau C8, fase gerak air dicampur metanol atau asetonitril. Air adalah pelarut "lemah" (zat organik ingin keluar darinya dan menempel pada C18), dan pelarut organik adalah pelarut "kuat". Untuk banyak molekul kecil, log *k* turun hampir linear dengan fraksi volume pelarut organik φ:

log *k* ≈ log *k*w − *S*φ,

dengan *S* sekitar 3–5. Aturan praktis yang dihasilkannya: **menaikkan pelarut organik 10 % menurunkan *k* sekitar 2–3 kali**. Pada elusi **isokratik**, komposisi fase gerak tetap; pada elusi **bergradien**, persen pelarut organik dinaikkan selama analisis, sehingga campuran dengan rentang polaritas lebar dapat dipisahkan dalam satu kali suntik, seperti pemrograman suhu pada KG.

::: {.contoh}
**Contoh 18.19 · Mengatur kekuatan fase gerak**

Suatu obat memiliki *k* = 12 dengan asetonitril–air 40 : 60. Analis menginginkan *k* sekitar 3 agar analisis lebih cepat. Dengan *S* = 4, berapa persen asetonitril yang diperlukan? Berapa *k* pada 50 % asetonitril?

**Perkiraan.** *k* harus turun 4 kali, sedangkan setiap 10 % menurunkan *k* sekitar 2,5 kali: diperlukan sekitar 15 % tambahan.

**Penyelesaian.** Δφ = log (12/3)/*S* = 0,602/4 = 0,15, sehingga asetonitril **55 %**. Pada 50 %: *k* = 12 × 10⁻⁴ˣ⁰·¹⁰ = **4,8**.

**Memahami hasil.** Mengubah persen pelarut organik adalah cara cepat mengatur *k* ke daerah 2–10. Tetapi perhatikan: obat dan pengotornya biasanya memiliki *S* yang sedikit berbeda, sehingga mengubah φ juga mengubah α, kadang memperbaiki dan kadang merusak pemisahan. Setelah *k* diatur, resolusi selalu harus diperiksa lagi.
:::

Pengatur kedua yang hampir sekuat komposisi pelarut adalah **pH**, untuk analit yang dapat terion. Bentuk netral HA tertahan C18 jauh lebih kuat daripada A⁻, dan kedua bentuk saling bertukar sangat cepat dibandingkan waktu kromatografi, sehingga zat keluar sebagai satu puncak dengan faktor retensi rata-rata berbobot:

$$k = k_\text{HA}\,\alpha_\text{HA} + k_\text{A}\,(1 - \alpha_\text{HA}) \qquad \text{(18.15)}$$

dengan α_HA fraksi bentuk asam (subbab 5.6), ungkapan yang sama dengan perbandingan distribusi ekstraksi asam lemah di subbab 16.4.

::: {.contoh}
**Contoh 18.20 · Asam benzoat dan pH fase gerak**

Pada kolom C18 dengan metanol–air tertentu, asam benzoat (p*K*a 4,20) memiliki *k*HA = 8,0 dan *k*A = 0,30. Hitung *k* pada pH 2,5; 3,2; 4,2; 5,2; dan 6,5. Pada pH berapa metode paling tahan (robust) terhadap kesalahan kecil pembuatan penyangga?

**Perkiraan.** Dua satuan pH di bawah p*K*a, hampir semua HA: *k* ≈ 8. Pada p*K*a, rata-rata: sekitar 4. Dua satuan di atas, hampir semua A⁻: *k* ≈ 0,3.

**Penyelesaian.** Dengan persamaan (18.15):

| pH | 2,5 | 3,2 | 4,2 | 5,2 | 6,5 |
|---|---|---|---|---|---|
| α_HA | 0,980 | 0,909 | 0,500 | 0,091 | 0,005 |
| *k* | 7,85 | 7,30 | 4,15 | 1,00 | 0,34 |

**Memahami hasil.** Retensi berubah dua puluh kali lipat dalam empat satuan pH. Di sekitar p*K*a, pergeseran pH 0,1 saja (kesalahan biasa saat membuat penyangga atau karena suhu) mengubah *k* sekitar 10 %, cukup untuk membuat puncak bergeser dan bertumpuk dengan tetangganya. Metode yang tahan bekerja sekurang-kurangnya 1,5–2 satuan pH dari p*K*a semua analit, misalnya pH 2,5 untuk asam karboksilat. Sebaliknya, ketika dua asam dengan p*K*a berbeda sulit dipisahkan, pH di antara kedua p*K*a dapat dipakai secara sengaja untuk mengubah α, dengan penyangga yang kapasitasnya cukup. Perhatikan juga batas kolom: silika biasa larut di atas pH sekitar 8, dan fase terikatnya terhidrolisis di bawah pH sekitar 2.
:::

Pada elusi bergradien, satu hal praktis sering terlupa: campuran pelarut dibuat di pencampur pompa, lalu harus menempuh pipa sampai ke kolom. Volume ini, **volume tunda** (*dwell volume*), berbeda antaralat, sehingga metode bergradien yang dipindahkan ke alat lain dapat memberi waktu retensi dan bahkan urutan yang berbeda. Metode yang baik menyebut volume tunda alat asalnya.

::: {.kuis}
**Kuis cepat 18.10**

(a) Mengapa air disebut pelarut lemah pada fase terbalik tetapi pelarut kuat pada fase normal dengan silika? (b) Mengapa detektor UV tidak cocok untuk menentukan glukosa dalam minuman?
:::

## 18.11 Elektroforesis

**Elektroforesis** memisahkan ion menurut kecepatan geraknya dalam medan listrik. Ion dengan muatan *q* dalam medan *E* mencapai kecepatan tetap ketika gaya listrik diimbangi gaya gesek fluida: *v* = μ*E*, dengan **mobilitas elektroforetik** μ yang kira-kira sebanding dengan *q*/*r* (muatan dibagi jari-jari terhidrasi). Elektroforesis bukan kromatografi dalam arti ketat (tidak ada fase diam yang menahan), tetapi bahasa dan alat ukurnya sama: waktu migrasi, lebar puncak, jumlah pelat, dan resolusi.

**Elektroforesis gel** memakai lempeng gel poliakrilamida atau agarosa. Pada SDS-PAGE, protein dibungkus deterjen bermuatan negatif sehingga muatan per massanya hampir sama, dan gel menghambat molekul besar lebih kuat: protein terpisah menurut massa molar. DNA terpisah menurut panjangnya dengan cara yang sama.

**Elektroforesis kapiler** (EK) memakai kapiler silika lebur berdiameter 25–75 µm dan panjang 30–100 cm, diisi penyangga, dengan beda potensial 10–30 kV. Dinding silika bermuatan negatif menarik kation dari penyangga, dan lapisan kation ini terseret ke katode membawa seluruh cairan: **aliran elektroosmotik**. Aliran ini berbentuk sumbat datar, bukan parabola, sehingga hampir tidak melebarkan pita. Kation, zat netral, dan anion semuanya terbawa ke detektor di dekat katode, dengan kecepatan berbeda. Waktu migrasi ke detektor:

$$t = \frac{L_\text{d}\,L_\text{t}}{\mu_\text{app}\,V} \qquad \text{(18.16)}$$

dengan *L*d panjang sampai detektor, *L*t panjang total kapiler, *V* beda potensial, dan μapp mobilitas tampak (elektroforetik ditambah elektroosmotik). Karena tidak ada butiran (tanpa suku *A*) dan tidak ada fase diam (tanpa suku *C*), satu-satunya sumber pelebaran adalah difusi longitudinal, dan jumlah pelatnya *N* = μapp*V**L*d/(2*D**L*t) bisa mencapai ratusan ribu.

::: {.contoh}
**Contoh 18.21 · Waktu migrasi dan jumlah pelat pada elektroforesis kapiler**

Kapiler panjang total 60 cm, panjang ke detektor 50 cm, beda potensial 25 kV. Suatu ion kecil memiliki μapp = 4,0 × 10⁻⁴ cm² V⁻¹ s⁻¹ dan koefisien difusi 1,0 × 10⁻⁵ cm²/s. Hitung waktu migrasi dan jumlah pelat.

**Perkiraan.** Medan 25 000/60 ≈ 420 V/cm; kecepatan 4 × 10⁻⁴ × 420 ≈ 0,17 cm/s; 50 cm memerlukan sekitar 300 s.

**Penyelesaian.** Dengan persamaan (18.16): *t* = (50 × 60)/(4,0 × 10⁻⁴ × 25 000) = **300 s** (5,0 menit). *N* = (4,0 × 10⁻⁴ × 25 000 × 50)/(2 × 1,0 × 10⁻⁵ × 60) = **4,2 × 10⁵**.

**Memahami hasil.** Empat ratus ribu pelat dalam lima menit, sekitar tiga puluh kali kolom KCKT di Contoh 18.7. Rumus *N* menunjukkan resep yang mengejutkan: naikkan tegangan. Tegangan lebih tinggi mempersingkat waktu, sehingga difusi punya lebih sedikit waktu untuk menyebarkan pita. Batasnya adalah panas Joule dari arus listrik, yang menimbulkan gradien suhu di kapiler; itulah sebabnya kapiler dibuat sangat sempit.
:::

Pada elektroforesis kapiler, waktu migrasi yang terukur adalah gabungan dua gerak. Untuk memisahkan keduanya, ditambahkan **penanda netral** (misalnya metanol atau mesitil oksida): zat netral tidak bergerak secara elektroforetik, sehingga waktunya mengukur aliran elektroosmotik saja. Mobilitas elektroforetik setiap ion lalu diperoleh dengan mengurangkan mobilitas elektroosmotik dari mobilitas tampaknya.

::: {.contoh}
**Contoh 18.22 · Memisahkan elektroforesis dari aliran elektroosmotik**

Dengan kapiler dan tegangan Contoh 18.21 (*L*t 60 cm, *L*d 50 cm, 25 kV), penanda netral keluar pada 4,0 menit, suatu kation pada 3,0 menit, dan suatu anion pada 6,0 menit. Hitung mobilitas elektroosmotik dan mobilitas elektroforetik kedua ion.

**Perkiraan.** Kation datang lebih dulu karena gerak elektroforetiknya searah aliran; anion bergerak melawan aliran, tetapi tetap terbawa karena aliran lebih kuat.

**Penyelesaian.** Dari persamaan (18.16), μ = *L*d*L*t/(*tV*). Penanda netral: μeo = (50 × 60)/(240 × 25 000) = **5,0 × 10⁻⁴ cm² V⁻¹ s⁻¹**. Kation: μapp = 3000/(180 × 25 000) = 6,67 × 10⁻⁴, sehingga μep = **+1,67 × 10⁻⁴**. Anion: μapp = 3000/(360 × 25 000) = 3,33 × 10⁻⁴, sehingga μep = **−1,67 × 10⁻⁴** cm² V⁻¹ s⁻¹.

**Memahami hasil.** Kedua ion memiliki mobilitas elektroforetik yang sama besar tetapi berlawanan tanda; keduanya terpisah dari penanda netral hanya karena tanda muatannya. Aliran elektroosmotik bergantung pada muatan dinding, sehingga sangat peka terhadap pH (silanol makin terion pada pH tinggi), kekuatan ion, dan sejarah kapiler; penanda netral di setiap suntikan memungkinkan koreksi. Zat netral satu sama lain tidak terpisah sama sekali dengan cara ini. Untuk itu ditambahkan surfaktan di atas konsentrasi misel kritisnya: zat netral berpartisi ke dalam misel bermuatan yang bergerak dengan kecepatan sendiri, sehingga muncul kembali fase "diam" semu. Teknik ini, **kromatografi elektrokinetik misel** (MEKC), menggabungkan partisi kromatografi dengan efisiensi elektroforesis.
:::

::: {.otak}
**Otak-atik · Mengapa sumbat datar tidak melebarkan pita?**

Pada KCKT, fase gerak di dalam pipa mengalir dengan profil parabola: di tengah paling cepat, di dinding diam. Bila pita zat dialirkan melalui pipa kosong, bagian tengahnya maju lebih jauh daripada tepinya, dan pita melebar. Pada elektroforesis kapiler, aliran elektroosmotik hampir rata dari dinding ke dinding. Mengapa berbeda? Pikirkan di mana gaya pendorongnya bekerja.

Pada aliran tekanan, gaya bekerja pada seluruh cairan, sedangkan dinding menahan cairan di dekatnya; gesekan antarlapisan menghasilkan parabola. Pada aliran elektroosmotik, gaya hanya bekerja pada lapisan tipis kation di dekat dinding (tebal lapisan ganda listrik hanya beberapa nanometer); lapisan itu menyeret cairan di sebelahnya, dan karena tidak ada gaya lain di tengah kapiler, seluruh cairan bergerak dengan kecepatan yang sama seperti sumbat. Pendorongnya berada di dinding, bukan di ujung pipa.

Inilah sebabnya suku *C* untuk transfer massa di fase gerak hampir hilang pada EK, dan efisiensinya hanya dibatasi difusi longitudinal. Pelajarannya lebih umum: cara mendorong fluida menentukan bentuk alirannya, dan bentuk aliran menentukan pelebaran pita. Gagasan yang sama dipakai dalam kromatografi elektrokapiler, yang mendorong fase gerak melewati kolom terkemas dengan aliran elektroosmotik, bukan pompa.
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

$$F = \frac{A_\text{X}/[\text{X}]}{A_\text{S}/[\text{S}]} \qquad \text{(18.17)}$$

  ditentukan dari campuran baku, lalu dipakai untuk sampel: [X] = (*A*X/*A*S)[S]/*F*.
- **Normalisasi luas**: persen setiap komponen = luasnya dibagi jumlah semua luas. Hanya sah bila semua komponen keluar dan terdeteksi dengan respons yang sama, sesuatu yang jarang benar kecuali untuk deret homolog pada FID.

::: {.contoh}
**Contoh 18.23 · Baku internal pada KG**

Campuran baku berisi analit X 10,0 µg/mL dan baku internal S 8,0 µg/mL memberi luas puncak 4520 dan 3810. Ke dalam ekstrak sampel ditambahkan S sampai 8,0 µg/mL; luas puncak X dan S adalah 2980 dan 3950. Hitung [X] dalam ekstrak.

**Perkiraan.** Dalam baku, perbandingan luas X/S ≈ 1,19 untuk perbandingan konsentrasi 1,25. Dalam sampel, perbandingan luas ≈ 0,75, jadi [X]/[S] ≈ 0,75 × 1,25/1,19 ≈ 0,79, [X] ≈ 6,3 µg/mL.

**Penyelesaian.** Dengan persamaan (18.17): *F* = (4520/10,0)/(3810/8,0) = 452,0/476,3 = **0,949**. [X] = (2980/3950) × 8,0/0,949 = **6,36 µg/mL**.

**Memahami hasil.** Luas S di sampel (3950) sedikit lebih besar daripada di baku (3810), mungkin karena volume suntikan sedikit berbeda. Baku internal menghapus galat itu: yang dipakai adalah perbandingan, bukan luas mutlak. Agar ini sah, S harus ditambahkan sedini mungkin dalam penyiapan sampel, harus terpisah sempurna dari X dan dari komponen matriks, dan respons detektornya harus sebanding dengan konsentrasi pada rentang yang sama.
:::

Normalisasi luas tampak paling sederhana dan paling sering disalahgunakan, karena setiap detektor menanggapi zat yang berbeda dengan kepekaan yang berbeda. Contoh berikut menunjukkan seberapa besar kesalahannya.

::: {.contoh}
**Contoh 18.24 · Kemurnian 90 % yang sebenarnya 78 %**

Kromatogram KCKT-UV sebuah bahan obat menunjukkan dua puncak dengan luas 90,0 % (obat) dan 10,0 % (pengotor). Dari larutan baku masing-masing diketahui bahwa, untuk massa yang sama, pengotor hanya memberi 0,40 kali luas obat pada panjang gelombang yang dipakai. Hitung persen massa sebenarnya.

**Perkiraan.** Pengotor "tersamar" 2,5 kali. Massa relatifnya kira-kira 90 : 25, jadi obat sekitar 78 %.

**Penyelesaian.** Massa relatif = luas/faktor respons: obat 90,0/1,00 = 90,0; pengotor 10,0/0,40 = 25,0. Persen obat = 90,0/115,0 = **78,3 %**; pengotor **21,7 %**.

**Memahami hasil.** Kesalahan dua belas poin persen muncul hanya karena pengotor menyerap UV lebih lemah daripada obatnya. Kebalikannya juga terjadi: pengotor yang tidak menyerap sama sekali pada panjang gelombang itu tidak terlihat, dan bahan tampak 100 % murni. Farmakope mengatasi masalah ini dengan **faktor respons relatif** yang ditetapkan untuk setiap pengotor yang dikenal, atau dengan detektor yang responsnya lebih seragam. Pada KG-FID, respons sebanding kasar dengan jumlah atom karbon yang dapat teroksidasi, sehingga normalisasi luas untuk deret senyawa yang mirip jauh lebih dapat dipercaya.
:::

Batas deteksi dalam kromatografi biasanya dinyatakan dengan **perbandingan sinyal terhadap derau** (S/N): tinggi puncak dibagi tinggi derau garis dasar di dekatnya. Konvensi yang lazim adalah batas deteksi pada S/N = 3 dan batas kuantisasi pada S/N = 10, gagasan yang sama dengan 3σ dan 10σ di Bab 3. Untuk puncak yang tumpang tindih, cara integrasi juga memengaruhi hasil: memotong tegak lurus di lembah antara dua puncak setinggi sama memberi luas yang hampir benar, tetapi untuk puncak kecil yang menempel pada ekor puncak besar, perangkat lunak biasanya "menyusur" ekor dengan garis singgung, dan kedua cara dapat memberi hasil yang berbeda beberapa persen. Analis harus memeriksa garis dasar yang ditarik perangkat lunak, bukan hanya membaca angkanya.

::: {.contoh}
**Contoh 18.25 · Batas deteksi dari derau garis dasar**

Larutan baku 0,50 µg/mL memberi puncak setinggi 6,0 mAU; derau garis dasar (puncak ke puncak) di sekitarnya 0,12 mAU. Hitung S/N, batas deteksi, dan batas kuantisasi, dengan anggapan tinggi puncak sebanding dengan konsentrasi.

**Perkiraan.** S/N = 6/0,12 = 50. Batas deteksi pada S/N 3 adalah 3/50 dari 0,5 µg/mL.

**Penyelesaian.** S/N = 6,0/0,12 = **50**. Batas deteksi = 0,50 × 3/50 = **0,030 µg/mL**; batas kuantisasi = 0,50 × 10/50 = **0,10 µg/mL**.

**Memahami hasil.** Perhitungan ini mengekstrapolasi dari konsentrasi yang jauh lebih tinggi, dengan anggapan derau dan bentuk puncak tidak berubah. Laporan validasi yang baik memeriksanya dengan menyuntikkan larutan pada konsentrasi batas kuantisasi itu sendiri, beberapa kali, dan menunjukkan presisinya memadai (misalnya simpangan baku relatif di bawah 10 %). Menurunkan derau (detektor yang stabil, pelarut bermutu, suhu tetap) sama berharganya dengan menaikkan sinyal.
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
2. Faktor retensi *k* = (*t*R − *t*M)/*t*M = *K**V*S/*V*M (18.2); selektivitas α = *k*₂/*k*₁ (18.3) ditentukan kimia sistem.
3. Jumlah pelat *N* = 16(*t*R/*W*)² = 5,54(*t*R/*W*½)² (18.5, 18.6); tinggi pelat *H* = *L*/*N* (18.7).
4. Pelebaran pita adalah penjumlahan varians dari lintasan ganda, difusi longitudinal, dan transfer massa: *H* = *A* + *B*/*u* + *Cu* (18.8); ada laju alir optimum.
5. Resolusi (18.9) bergantung pada √*N*, (α − 1)/α, dan *k*/(1 + *k*) (18.10); memperbaiki α paling efektif, memperpanjang kolom paling mahal.
6. KLT: *R*f (18.12) dan *k* = (1 − *R*f)/*R*f; identifikasi dengan baku di pelat yang sama; kolom kilat: CV ≈ 1/*R*f.
7. KG untuk zat atsiri dan tahan panas (indeks retensi Kovats, 18.14); KCKT fase terbalik untuk zat tidak atsiri, dengan kekuatan pelarut organik sebagai pengatur *k*; elektroforesis memisahkan menurut *q*/*r* dengan efisiensi sangat tinggi (18.16).
8. Identifikasi memerlukan bukti dari dua sistem atau detektor berinformasi struktur; kuantisasi dengan baku eksternal, baku internal (18.17), atau normalisasi dengan hati-hati.
9. Kecepatan pita *u*/(1 + *k*) (18.1); suhu mengatur *k* menurut van 't Hoff (18.4), sangat kuat pada KG; pH mengatur *k* analit terion (18.15); puncak berekor diukur dengan faktor asimetri dan diperiksa dalam uji kesesuaian sistem.
10. Butiran kecil memperpendek *H* dan mempercepat *u*opt tetapi menuntut tekanan sebanding 1/*d*p²; waktu analisis untuk resolusi tertentu minimum pada *k* ≈ 2; kapasitas puncak (18.11) dan tumpang tindih statistik menunjukkan mengapa satu kromatogram tidak membuktikan kemurnian.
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
