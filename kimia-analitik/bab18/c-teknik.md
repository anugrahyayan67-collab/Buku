## 18.9 Perkenalan kromatografi gas

Saat kita membuka botol minyak atsiri, sebagian komponennya sudah berpindah ke udara di atas cairan. Kemampuan memasuki fase gas itu dapat kita manfaatkan untuk memisahkan komponen minyak. Pada **kromatografi gas** (KG), aliran gas membawa uap sampel sepanjang kolom. Tiap komponen dapat meninggalkan aliran untuk sementara dan larut dalam film yang melapisi dinding kolom. Makin besar bagian waktu yang dihabiskannya dalam film, makin lambat ia mencapai detektor.

Pada 1952, A. T. James dan A. J. P. Martin melaporkan pemisahan asam lemak atsiri dengan kromatografi gas–cair. Prinsip distribusi yang sama masih bekerja pada kolom kapiler modern. Gas pembawa dapat berupa helium, nitrogen atau hidrogen, sesuai dengan sifat analit, detektor dan rancangan alat.

Ikuti aliran dari kiri ke kanan pada Gambar 18.6. Sepanjang jalur ini, kita perlu mengendalikan berapa banyak sampel yang masuk, berapa lama zat tertahan, dan bagaimana kehadirannya dicatat.

1. **Injektor.** Pada penyuntikan cairan dengan penguapan, sedikit larutan, misalnya 1 µL, masuk ke ruang yang dipanaskan. Suhunya dipilih agar komponen sasaran menguap dengan cepat dan tetap utuh. Untuk sampel pekat, aliran uap dibagi sehingga hanya sebagian kecil mencapai kolom (*split*). Untuk kadar renik, saluran pembuangan itu dapat ditutup dahulu selama pemindahan sampel (*splitless*).
2. **Kolom kapiler** silika lebur, biasanya 15–60 m panjang dan diameter dalam 0,25–0,53 mm, dilapisi fase diam setebal 0,1–5 µm, misalnya polidimetilsiloksan (nonpolar) atau polietilena glikol (polar). Kolom ditempatkan dalam oven.
3. **Oven.** Pada suhu tetap atau kondisi isotermal, zat yang sangat mudah menguap mungkin sudah keluar berdekatan sementara yang lain masih lama tertahan. Dalam **pemrograman suhu**, suhu awal dipilih cukup rendah untuk memisahkan kelompok pertama. Suhu lalu dinaikkan bertahap, misalnya dari 50 ke 280 °C dengan laju 10 °C/menit bila kolom dan analit mengizinkan. Komponen yang semula tertahan kuat pun lebih banyak berada dalam gas dan lebih cepat mencapai detektor.
4. **Detektor.** Detektor ionisasi nyala (FID) mengukur arus ion yang timbul ketika banyak senyawa organik masuk ke nyala hidrogen–udara. Responsnya mencakup rentang massa yang lebar, tetapi sangat kecil untuk air dan CO₂. Detektor konduktivitas termal (TCD) memanfaatkan perbedaan daya hantar panas antara aliran yang mengandung analit dan gas pembawa murni. Cakupannya luas selama perbedaan itu terukur. Detektor tangkap elektron (ECD) sangat peka terhadap sejumlah senyawa berhalogen. Bila diperlukan petunjuk struktur, spektrometer massa pada KG-SM merekam ion menurut perbandingan massa terhadap muatan. Pola ion dapat dibandingkan dengan baku dan pustaka spektrum.

Apa pun pilihan injektor, kolom, dan detektornya, satu syarat tetap berlaku. Analit harus dapat **menguap dan melewati kolom tanpa terurai**. Banyak gula, asam amino, protein dan garam sulit dianalisis langsung dengan KG. Untuk beberapa molekul kecil kita dapat membuat turunan yang lebih atsiri, proses yang disebut **derivatisasi**. Sebagai contoh, pereaksi silil seperti BSTFA dapat mengganti hidrogen aktif pada gugus –OH dengan gugus trimetilsilil. Berkurangnya kemampuan membentuk ikatan hidrogen sering memudahkan penguapan. Sebelum menentukan kadar, kita perlu memastikan reaksi berlangsung cukup lengkap dan turunannya stabil.

![Gambar 18.6 Aliran dalam kromatografi gas dengan detektor ionisasi nyala. Sampel masuk melalui injektor. Komponen dipisahkan di kolom dan menghasilkan sinyal saat keluar menuju detektor. Garis putus-putus membawa informasi.](fig/kg.png)

Misalkan sebuah komponen minyak atsiri keluar pada 6,40 menit. Laboratorium lain mungkin memperoleh waktu berbeda hanya karena laju alirnya sedikit berbeda, sehingga angka 6,40 menit sukar dibandingkan. Karena itu, kita mengikutkan sederet alkana rantai lurus sebagai penanda jarak. Pada skala **indeks retensi Kováts**, alkana dengan *n* atom karbon diberi indeks 100*n*. Jadi oktana dan nonana menandai 800 dan 900.

Pada suhu tetap, logaritma waktu retensi terkoreksi alkana yang berurutan sering hampir linear terhadap jumlah atom karbon. Untuk menempatkan X di antara dua alkana yang mengapitnya, ukur berapa bagian selang logaritmik yang telah ditempuh X dari alkana pertama. Gunakan *t*′R = *t*R − *t*M dalam satuan yang sama untuk ketiganya.

$$I = 100\left[n + \frac{\log t'_\text{R,X} - \log t'_{\text{R},n}}{\log t'_{\text{R},n+1} - \log t'_{\text{R},n}}\right] \qquad \text{(18.14)}$$

Bila semua waktu terkoreksi dikalikan faktor yang sama, penambahan logaritma faktor itu saling menghapus dalam setiap selisih. Jadi, indeks tetap sama meskipun semua waktu memanjang atau memendek bersama-sama, dan itulah keuntungannya dibandingkan dengan waktu retensi. Untuk KG dengan program suhu, lazim dipakai **indeks retensi linear** van den Dool–Kratz. Dalam bentuknya yang umum, gunakan selisih waktu retensi langsung tanpa logaritma. Pengurangan *t*M yang sama akan saling menghapus dalam selisih ini. Saat membandingkan dengan pustaka, cocokkan jenis indeks, fase diam dan kondisi suhu.

::: {.contoh}
**Contoh 18.17 · Indeks retensi sebuah komponen minyak atsiri**

Pada KG isotermal dengan kolom polidimetilsiloksan, *t*M = 0,80 menit. Oktana keluar pada 5,00 menit, nonana pada 8,60 menit, dan komponen X pada 6,40 menit. Hitung indeks retensi X.

**Rencana.** Tempatkan X pada selang 800–900. Kurangi dahulu ketiga waktu dengan 0,80 menit, baru ambil logaritma.

**Perkiraan.** X keluar di antara oktana dan nonana, agak lebih dekat ke oktana dalam skala logaritma: sekitar 840–850.

**Penyelesaian.** Waktu terkoreksi oktana, X dan nonana berturut-turut 4,20, 5,60 dan 7,80 menit. Dengan menulis selisih logaritma sebagai logaritma hasil bagi, bagian selang yang ditempuh X adalah log(5,60/4,20)/log(7,80/4,20) = 0,46472. Maka *I* = 800 + 100 × 0,46472 ≈ **846** jika dibulatkan dari nilai sebelum pembulatan.

**Memahami hasil.** Pada skala ini X sedikit lebih dekat ke oktana. Nilai 846 berarti X keluar seolah-olah ia alkana dengan 8,46 atom karbon. Angka itu menyatakan letak, bukan susunan. Senyawa dengan struktur yang berbeda dapat memiliki retensi serupa, sehingga dari indeks saja kita belum dapat menentukan jumlah atom karbon dalam X. Jika dua calon senyawa dalam pustaka memiliki indeks yang berdekatan, spektrum massa atau kolom dengan selektivitas lain dapat membantu membedakannya.
:::

Posisi puncak baru berguna bila puncaknya cukup jelas untuk diukur. Pada minyak atsiri, puncak komponen utama dapat terlalu besar sementara komponen renik hampir tak terlihat. Keduanya dapat terjadi dalam satu suntikan. Untuk memahami apa yang dapat diatur, ikuti neraca massa di injektor. Jika perbandingan aliran ke pembuangan terhadap aliran ke kolom adalah *r* : 1 dan uap terbagi merata tanpa kehilangan lain, fraksi yang masuk kolom adalah 1/(*r* + 1).

::: {.contoh}
**Contoh 18.18 · Berapa yang sebenarnya masuk kolom?**

Sebanyak 1,0 µL larutan minyak atsiri yang mengandung komponen utama 1000 µg/mL disuntikkan dengan perbandingan *split* 50 : 1 (50 bagian dibuang, 1 bagian masuk kolom). (a) Berapa nanogram komponen itu masuk kolom? (b) Bila analisis yang sama dipakai untuk pestisida 0,05 µg/mL, berapa yang masuk kolom, dan apa yang sebaiknya diubah?

**Rencana.** Kalikan konsentrasi dengan volume yang disuntikkan dalam mL. Baru sesudah mendapatkan massa total, bagi dengan jumlah bagian aliran.

**Perkiraan.** Satu mikroliter larutan mengandung 1 µg komponen utama, setara dengan 1000 ng. Pada perbandingan *split* 50 banding 1, hanya satu dari 51 bagian yang masuk ke kolom. Jadi, massa yang benar-benar mencapai kolom sekitar 20 ng.

**Penyelesaian.** (a) Volume 1,0 µL setara dengan 0,0010 mL. Massa yang masuk ke injektor 1000 × 0,0010 = 1,0 µg = 1000 ng. Bagian kolom menerima 1000/51 = **19,6 ng**.

(b) Pada kadar 0,05 µg/mL, seluruh suntikan mengandung 0,05 × 0,0010 = 0,000050 µg = 50 pg. Yang masuk kolom hanya 50/51 ≈ **0,98 pg**.

**Memahami hasil.** Pembagian yang melindungi kolom dari komponen utama ternyata membuang 98 % pestisida yang justru ingin kita ukur. Untuk memutuskan apakah 0,98 pg cukup, bandingkan sinyal baku pada massa itu dengan derau dan gangguan matriks. Bila sinyal terlalu kecil, coba perbandingan *split* lebih rendah atau injeksi *splitless*, lalu periksa perolehan kembali. Uap yang sukar berpindah, adsorpsi dan perbedaan volatilitas dapat membuat bagian yang mencapai kolom berbeda dari hitungan ideal.
:::

Selain menambah massa yang masuk, kita dapat meninggikan puncak dengan mempersempit pitanya. Di sinilah pemrograman suhu membantu. Pada suhu rendah, komponen yang sangat tertahan hanya maju sedikit dari awal kolom. Sewaktu oven makin panas, *k* biasanya turun tajam seperti yang dapat kita perkirakan dari hubungan van ’t Hoff. Bagian belakang pita yang melintasi suatu tempat sedikit lebih lambat kini menjumpai suhu yang lebih tinggi. Selisih waktu lewat dapat mengecil sehingga puncak akhir lebih sempit daripada pada suhu rendah yang dipertahankan terus. Besarnya efek itu berbeda antarzat.

::: {.kuis}
**Kuis cepat 18.9**

(a) Mengapa pemrograman suhu mempertajam puncak zat yang keluar belakangan? (b) Mengapa FID tidak dapat dipakai untuk menentukan air dalam etanol, dan detektor apa yang dapat?
:::

## 18.10 Perkenalan kromatografi cair kinerja tinggi

Banyak zat, seperti gula, protein, dan sebagian besar obat, sukar diuapkan tanpa rusak. Untuk zat semacam itu, kita mempertahankan sampel dalam larutan selama pemisahan. Pada **kromatografi cair kinerja tinggi** (KCKT, HPLC), cairan mengalir melalui kolom berisi butiran halus. Dari Contoh 18.10 kita tahu manfaat butiran kecil bagi efisiensi dan akibatnya bagi tekanan. Kolom berbutir 3–5 µm dapat memerlukan tekanan ratusan bar. Pada sistem berkinerja ultratinggi (UHPLC) dengan butiran di bawah 2 µm, tekanan dapat mencapai lebih dari 1000 bar, bergantung pada panjang kolom, aliran, viskositas dan kemasan.

![Gambar 18.7 Kromatografi cair dengan detektor ultraviolet. Pompa menggerakkan pelarut. Sampel masuk sesudah pompa. Eluat melewati sel detektor dan menuju limbah. Pencatat menerima sinyal listrik.](fig/kckt.png)

Ikuti pelarut dari reservoir pada Gambar 18.7. Pompa mempertahankan aliran, misalnya 1,0 mL/menit. Ketika katup injektor diputar, aliran menyapu isi lingkar sampel (*loop*), misalnya 10 µL, ke kolom. Di dalam kolom C18 sepanjang 150 mm, komponen sampel mulai saling mendahului. Sesampainya di sel detektor UV, zat yang menyerap pada panjang gelombang yang dipilih memberi puncak serapan.

Jika analit berfluoresensi, detektor fluoresensi dapat membantu membedakannya dari banyak pengganggu. Untuk gula yang sukar diamati dengan UV, perubahan indeks bias dapat diukur asalkan komposisi pelarut dan suhu dijaga tetap. Bila komposisi pelarut berubah selama analisis, perubahan indeks bias pelarut sendiri dapat jauh melampaui sinyal gula. Untuk memperoleh informasi tentang ion analit, KCKT juga dapat dihubungkan dengan spektrometer massa menggunakan fase gerak yang sesuai.

Pada kolom C18 dengan fase gerak air–asetonitril, penambahan asetonitril umumnya membuat zat organik netral lebih mudah terbawa fase gerak. Untuk merencanakan perubahannya, nyatakan komposisi sebagai **fraksi volume** pelarut organik φ. Campuran yang dibuat dari 40 bagian volume asetonitril dan 60 bagian air memiliki φ nominal 0,40. Dalam rentang terbatas, grafik log *k* terhadap φ sering mendekati garis lurus dengan kemiringan −*S*.

$$\log k \approx \log k_\mathrm{w}-S\varphi$$

Intersep log *k*w adalah nilai model pada φ = 0. Nilai itu sering berasal dari ekstrapolasi. Jika *S* = 4, perubahan dari 40 % ke 50 % berarti tambahan **10 poin persentase**, atau Δφ = 0,10. Akibatnya, log *k* turun 0,40 dan *k* mengecil 2,51 kali, yaitu $10^{0{,}4}$. Untuk *S* antara 3 dan 5, faktornya sekitar 2 sampai 3,2. Jadi, sebagai pegangan kasar, tambahan 10 poin pelarut organik memangkas *k* menjadi sepertiga sampai separuhnya. Berbeda dari model KLT pada (18.13), di sini kita memakai fraksi volume secara langsung.

::: {.contoh}
**Contoh 18.19 · Mengatur kekuatan fase gerak**

Suatu obat memiliki *k* = 12 dengan asetonitril–air 40 : 60. Analis menginginkan *k* sekitar 3 agar analisis lebih cepat. Dengan *S* = 4, berapa persen asetonitril yang diperlukan? Berapa *k* pada 50 % asetonitril?

**Rencana.** Kurangkan hubungan log *k* untuk komposisi awal dan akhir agar intersep yang belum diketahui hilang. Kita memperoleh log(*k*awal/*k*akhir) = *S*Δφ.

**Perkiraan.** Kita memerlukan penurunan empat kali. Tambahan 10 poin persentase hanya memberi penurunan 2,51 kali, sedangkan 20 poin memberi 6,31 kali. Sasaran kita berada di antara 50 % dan 60 % asetonitril.

**Penyelesaian.** Δφ = log(12/3)/4 = 0,1505. Maka φ akhir = 0,4000 + 0,1505 = 0,5505, atau sekitar **55 % asetonitril**. Pada 50 %, log *k* = log 12 − 4(0,50 − 0,40) = 0,6792 dan *k* ≈ **4,78**.

**Memahami hasil.** Bila *t*M = 1,0 menit, perubahan dari *k* = 12 ke 3 memajukan puncak dari menit ke-13 ke menit ke-4. Yang berkurang menjadi seperempat hanyalah waktu tambahan akibat retensi, dari 12 menjadi 3 menit. Satu menit untuk melintasi kolom bersama fase gerak tetap diperlukan, sehingga waktu totalnya tidak persis menjadi seperempat. Periksa juga puncak di depannya. Bila puncak itu ikut mendekati penanda, kita mungkin perlu mempertahankan pelarut awal yang lemah sampai puncak awal terpisah, lalu menaikkan kadar organik. Perubahan komposisi selama analisis ini disebut **elusi bergradien**.
:::

Perubahan komposisi pelarut menggeser semua puncak. Kadang yang hendak kita geser hanya satu puncak, misalnya puncak asam benzoat yang berdekatan dengan fenol. Dalam selang pH tempat fenol masih netral, asam benzoat dapat berubah dari HA menjadi A⁻. Pada C18 bentuk ion biasanya lebih mudah terbawa fase gerak. Jika pertukaran proton jauh lebih cepat daripada pemisahan, molekul berganti bentuk berkali-kali selama perjalanan. Kita melihat satu pita yang posisinya bergantung pada pH.

Misalkan dari seluruh analit di fase gerak, bagian yang berupa HA adalah $\alpha_{\mathrm{HA}}$ dan sisanya 1 − $\alpha_{\mathrm{HA}}$. Faktor retensi masing-masing bentuk, *k*HA dan *k*A, menyatakan jumlah di fase diam per satuan jumlah bentuk itu di fase gerak. Kalikan tiap faktor dengan bagiannya di fase gerak dan jumlahkan. Hasilnya adalah jumlah total di fase diam dibagi jumlah total di fase gerak.

$$k = k_\text{HA}\,\alpha_\text{HA} + k_\text{A}\,(1 - \alpha_\text{HA}) \qquad \text{(18.15)}$$

Dari kesetimbangan asam dalam fase gerak, $\alpha_{\mathrm{HA}}$ = [HA]/([HA] + [A⁻]) = 1/(1 + $10^{\mathrm{pH}-\mathrm{p}K_\mathrm{a}}$). Di sini pH dan p*K*a bersyarat harus merujuk pada campuran pelarut dan skala yang sama. Menambahkan metanol dapat mengubah keduanya. Dalam contoh berikut, komposisi pelarut, suhu dan kekuatan ion kita anggap tetap.

::: {.contoh}
**Contoh 18.20 · Asam benzoat dan pH fase gerak**

Pada suatu campuran metanol–air dan kolom C18, gunakan data ilustratif asam benzoat dengan p*K*a bersyarat 4,20, *k*HA = 8,0 dan *k*A = 0,30. Hitung *k* pada pH 2,5, 3,2, 4,2, 5,2 dan 6,5. Di titik mana perubahan kecil pH paling sedikit mengubah nilai *k* secara mutlak? Bagaimana jika yang dibandingkan adalah perubahan relatif dan kita masih memerlukan retensi yang cukup?

**Rencana.** Tulis (18.15) sebagai *k* = 0,30 + 7,70$\alpha_{\mathrm{HA}}$. Dengan begitu, satu perhitungan fraksi pada setiap pH langsung memberi nilai retensinya.

**Perkiraan.** Di bawah p*K*a, HA lebih banyak sehingga *k* mendekati 8 saat pH makin rendah. Pada pH yang sama dengan p*K*a, kedua bentuk memberi bobot sama. Jauh di atasnya, retensi mendekati 0,30.

**Penyelesaian.** Pada pH 3,2, nisbah [A⁻]/[HA] = $10^{3{,}2-4{,}2}$ = 0,10. Jadi $\alpha_{\mathrm{HA}}$ = 1/1,10 = 0,909 dan *k* = 0,30 + 7,70 × 0,909 ≈ 7,30. Dengan cara yang sama kita memperoleh hasil berikut.

| pH | 2,5 | 3,2 | 4,2 | 5,2 | 6,5 |
|---|---|---|---|---|---|
| $\alpha_{\mathrm{HA}}$ | 0,980 | 0,909 | 0,500 | 0,091 | 0,005 |
| *k* | 7,85 | 7,30 | 4,15 | 1,00 | 0,34 |

**Memahami hasil.** Pada pH 4,2 kedua bentuk sama banyak di fase gerak. Nilai *k* tepat di tengah, (8,0 + 0,30)/2 = 4,15. Di sekitar titik inilah perubahan pH paling mudah menggeser puncak, jadi pH di dekat p*K*a sebaiknya dihindari bila kita menginginkan waktu retensi yang stabil. Makin jauh kita bergerak ke salah satu ujung tabel, makin kecil pengaruhnya terhadap fraksi HA.

Untuk membandingkan kedua ujung secara adil, naikkan masing-masing pH sebesar 0,01 dalam rumus. Di dekat 2,5 nilai *k* turun sekitar 0,0034, sedangkan di dekat 6,5 penurunannya hanya sekitar 0,00087. Jadi **pH 6,5** memberi perubahan mutlak terkecil. Dibandingkan dengan nilai *k* semula, penurunan itu sekitar 0,044 % dan 0,26 %. Dengan ukuran relatif, **pH 2,5** lebih menguntungkan dan puncaknya masih cukup jauh dari penanda. Pilihan akhir tetap bergantung pada pemisahan dari tetangga, kemampuan penyangga dan batas pH kolom.
:::

Komposisi dan pH yang dipilih juga harus benar-benar sampai ke kolom pada waktu yang kita maksud. Pada elusi bergradien, cairan dari titik pencampuran masih harus melewati sejumlah ruang sebelum sampai ke kepala kolom. Volume ruang ini disebut **volume tunda** (*dwell volume*). Bila volumenya 0,80 mL pada aliran 0,40 mL/menit, perubahan komposisi baru mencapai kolom kira-kira 0,80/0,40 = 2,0 menit kemudian.

Pada alat kedua dengan volume tunda 0,20 mL, jedanya hanya 0,50 menit. Dengan program yang sama, sampel di alat kedua mengalami pelarut yang lebih kuat 1,50 menit lebih awal. Akibatnya, waktu retensi dan bahkan pemisahannya dapat berubah meskipun kolom dan programnya sama. Saat memindahkan metode, catat volume tunda dan waktu penyuntikan relatif terhadap awal gradien. Bedakan penundaan ini dari *t*M yang tadi kita ukur untuk perjalanan di dalam kolom.

::: {.kuis}
**Kuis cepat 18.10**

(a) Mengapa air disebut pelarut lemah pada fase terbalik tetapi pelarut kuat pada fase normal dengan silika? (b) Mengapa detektor UV tidak cocok untuk menentukan glukosa dalam minuman?
:::

## 18.11 Elektroforesis

Pada Contoh 18.20, muatan mengubah lama zat berada di fase diam. Ada cara lain untuk memanfaatkan muatan itu secara langsung. Letakkan dua elektrode di ujung larutan penyangga dan berikan beda potensial. Terhadap cairan di sekitarnya, kation bergerak ke katode dan anion ke anode. Pemisahan akibat perbedaan gerak dalam medan listrik ini disebut **elektroforesis**. Pada elektroforesis zona dalam larutan bebas, kita dapat memisahkan ion tanpa fase diam kromatografi.

Kecepatan ion relatif terhadap cairan adalah *v* = μep*E*. Di sini *E* adalah kuat medan dalam V/cm dan μep adalah mobilitas elektroforetik dalam cm² V⁻¹ s⁻¹. Muatan yang lebih besar memperbesar gaya listrik, sedangkan ukuran, bentuk, dan selubung pelarut memengaruhi hambatan geraknya. Karena itu, dua ion dengan muatan yang sama pun dapat memiliki mobilitas berbeda dan dapat dipisahkan.

Dalam **elektroforesis gel**, jaringan pori agarosa atau poliakrilamida menambah hambatan, terutama bagi molekul besar. Pada SDS-PAGE, detergen natrium dodesil sulfat membantu membuka lipatan protein dan memberi muatan negatif yang kira-kira sebanding dengan massa rantai. Karena nisbah muatan terhadap massa menjadi serupa, perbedaan kemampuan melewati pori gel lebih menonjol. Kita dapat menaksir massa molar dengan membandingkan letak pita dengan protein baku. Untuk fragmen DNA linear dengan bentuk serupa, gel agarosa dapat memisahkannya menurut panjang fragmen.

Dalam **elektroforesis kapiler** (EK), larutan penyangga mengisi kapiler silika lebur, misalnya berdiameter dalam 50 µm dan panjang 60 cm. Pada pH yang membuat gugus silanol di dinding banyak terdeprotonasi, permukaannya bermuatan negatif. Larutan di dekatnya mengandung kelebihan kation. Dalam medan listrik, kation yang dapat bergerak di lapisan ini menuju katode sambil menyeret pelarut. Gerak cairan ini disebut **aliran elektroosmotik**.

Ambil arah ke detektor dekat katode sebagai arah positif. Molekul netral yang tidak berinteraksi dengan dinding mengikuti aliran dengan mobilitas μeo. Kation bergerak lebih cepat karena μep positif. Untuk anion, μep negatif sehingga geraknya melawan aliran. Anion masih mencapai detektor bila μapp = μeo + μep positif. Bila kedua gerak tepat berimbang, pusat pita tetap di tempat.

Jika panjang total kapiler *L*t dan beda potensial *V*, medan seragamnya *E* = *V*/*L*t. Untuk mencapai detektor, pita hanya perlu menempuh jarak *L*d dari titik suntik. Membagi jarak ini dengan kecepatan μapp*E* memberi waktu migrasi dalam sekon bila panjang dalam cm dan tegangan dalam volt.

$$t = \frac{L_\text{d}\,L_\text{t}}{\mu_\text{app}\,V} \qquad \text{(18.16)}$$

Kedua panjang itu muncul karena *L*t menentukan kuat medan, sedangkan *L*d menentukan jarak tempuh. Untuk menaksir batas efisiensi, bayangkan pita mula-mula sangat tipis dan hanya melebar oleh difusi longitudinal dengan koefisien *D*. Selama waktu *t*, varians posisinya 2*Dt*. Dari hubungan antara varians posisi dan jumlah pelat di subbab 18.5, kita peroleh *N* = *L*d²/(2*Dt*). Mengganti *t* dengan (18.16) menghasilkan *N* = μapp × *V* × *L*d/(2*D* × *L*t). Dalam larutan bebas tidak ada butiran maupun fase diam, sehingga suku *A* dan *C* pada persamaan van Deemter tidak muncul.

::: {.contoh}
**Contoh 18.21 · Waktu migrasi dan jumlah pelat pada elektroforesis kapiler**

Kapiler panjang total 60 cm, panjang ke detektor 50 cm, beda potensial 25 kV. Suatu ion kecil memiliki μapp = 4,0 × 10⁻⁴ cm² V⁻¹ s⁻¹ dan koefisien difusi 1,0 × 10⁻⁵ cm²/s. Hitung waktu migrasi dan jumlah pelat.

**Rencana.** Ubah kilovolt ke volt. Hitung waktu tempuh memakai kedua panjang kapiler, lalu gunakan panjang sampai detektor untuk membandingkan jarak tempuh dengan sebaran posisi.

**Perkiraan.** Medan 25 000/60 ≈ 420 V/cm; kecepatan 4 × 10⁻⁴ × 420 ≈ 0,17 cm/s; 50 cm memerlukan sekitar 300 s.

**Penyelesaian.** Dengan (18.16), *t* = (50 × 60)/(4,0 × 10⁻⁴ × 25 000) = **300 s** atau **5,0 menit**. Varians posisi yang timbul selama itu adalah 2 × 1,0 × 10⁻⁵ × 300 = 0,0060 cm². Maka *N* = (50 cm)²/0,0060 cm² ≈ **4,2 × 10⁵**.

**Memahami hasil.** Simpangan baku pitanya √0,0060 = 0,077 cm, kurang dari satu milimeter setelah perjalanan setengah meter. Itulah asal jumlah pelat yang sangat besar, sekitar 30 kali jumlah pelat kolom KCKT pada Contoh 18.7. Sumbat sampel yang sejak awal panjang, pemanasan oleh arus, interaksi dengan dinding dan lebar jendela detektor dapat membuat nilai terukur jauh lebih rendah.
:::

Waktu lima menit tadi adalah hasil gabungan gerak ion dan gerak cairan. Dari waktu itu saja kita belum tahu seberapa cepat ion bergerak terhadap pelarut, bahkan belum dapat memastikan tanda muatannya. Untuk memisahkan kedua gerak, tambahkan penanda netral yang tidak terjerap. Waktunya memberi mobilitas cairan yang dapat kita kurangkan dari mobilitas tampak setiap ion.

::: {.contoh}
**Contoh 18.22 · Memisahkan elektroforesis dari aliran elektroosmotik**

Dengan kapiler dan tegangan Contoh 18.21 (*L*t 60 cm, *L*d 50 cm, 25 kV), penanda netral keluar pada 4,0 menit, suatu kation pada 3,0 menit, dan suatu anion pada 6,0 menit. Hitung mobilitas elektroosmotik dan mobilitas elektroforetik kedua ion.

**Rencana.** Hitung ketiga mobilitas tampak dengan membalik (18.16). Gunakan waktu dalam sekon dan pertahankan tanda ketika mengurangkan mobilitas penanda.

**Perkiraan.** Kation datang lebih dulu karena gerak elektroforetiknya searah aliran; anion bergerak melawan aliran, tetapi tetap terbawa karena aliran lebih kuat.

**Penyelesaian.** Dari persamaan (18.16), μ = *L*d*L*t/(*tV*). Penanda netral: μeo = (50 × 60)/(240 × 25 000) = **5,0 × 10⁻⁴ cm² V⁻¹ s⁻¹**. Kation: μapp = 3000/(180 × 25 000) = 6,67 × 10⁻⁴, sehingga μep = **+1,67 × 10⁻⁴**. Anion: μapp = 3000/(360 × 25 000) = 3,33 × 10⁻⁴, sehingga μep = **−1,67 × 10⁻⁴** cm² V⁻¹ s⁻¹.

**Memahami hasil.** Kation tiba satu menit sebelum penanda, sedangkan anion tertinggal dua menit. Meskipun selisih waktunya berbeda, besar mobilitas elektroforetik keduanya sama. Penyebabnya, mobilitas sebanding dengan kebalikan waktu, seperti terlihat pada (18.16), bukan dengan waktu itu sendiri. Jadi, yang dikurangkan harus mobilitas, bukan waktu migrasi. Ubah dahulu setiap waktu menjadi mobilitas, baru kurangkan mobilitas penanda dari mobilitas tampak ion.

Dua zat netral yang ikut aliran tanpa interaksi akan tiba bersama. Pada **kromatografi elektrokinetik misel** (MEKC), kita tambahkan surfaktan pada kadar yang cukup untuk membentuk misel. Misel bermuatan bergerak dengan kecepatan berbeda dari cairan dan berperan sebagai fase semu yang juga bergerak. Dua zat netral yang menghabiskan bagian waktu berbeda di dalam misel kini dapat dipisahkan.
:::

::: {.otak}
**Otak-atik · Mengapa aliran elektroosmotik hampir rata?**

Bayangkan dua kapiler kosong yang sama-sama berisi cairan. Pada kapiler pertama kita memberi beda tekanan, seperti pada pipa penghubung KCKT. Pada kapiler kedua kita menimbulkan aliran elektroosmotik. Jika mula-mula ada garis tipis zat warna netral melintang di setiap kapiler, garis manakah yang lebih dahulu melengkung?

Pada aliran laminar yang digerakkan oleh tekanan, cairan di dinding praktis diam sementara bagian tengah bergerak paling cepat. Profil kecepatannya menyerupai parabola sehingga bagian tengah garis warna mendahului tepinya. Pada aliran elektroosmotik, gaya listrik bersih pada cairan terutama bekerja di lapisan sangat tipis dekat dinding yang mengandung kelebihan muatan. Lapisan ini menyeret cairan di sebelahnya sehingga sebagian besar penampang bergerak dengan kecepatan hampir sama.

Karena itu garis kedua lebih lama tampak lurus. Pita tetap melebar akibat difusi. Bila kedua ujung cairan berbeda tinggi sehingga timbul aliran tekanan tambahan, atau bila suhu dan muatan dinding tidak seragam, keuntungan profil yang hampir datar itu juga dapat berkurang.
:::

::: {.kuis}
**Kuis cepat 18.11**

(a) Pada SDS-PAGE, mengapa protein bergerak menurut massa, bukan menurut muatan aslinya? (b) Bila tegangan EK dinaikkan dari 25 kV menjadi 30 kV, bagaimana waktu migrasi dan *N* berubah?
:::

## 18.12 Analisis kualitatif dan kuantitatif dari kromatogram

**Menilai identitas.** Pada pelat, dua zat netral dapat menempuh jarak yang sama. Di dalam kapiler, dua ion dapat tiba pada waktu yang sama. Di kedua percobaan itu kita hanya mengamati satu sifat pada satu kondisi. Kecocokan seperti ini belum membuktikan identitas, sedangkan ketidakcocokan yang jelas dapat menyingkirkan dugaan. Karena itu, pilih percobaan lanjutan yang memberi kesempatan bagi senyawa lain untuk memperlihatkan perbedaannya.

1. Jalankan **baku pembanding** pada kondisi yang sama. Gunakan pengulangan baku untuk mengetahui seberapa besar variasi posisi atau waktu yang lazim. Periksa blangko agar puncak dari pereaksi tidak disangka berasal dari sampel.
2. **Tambahkan baku** ke sebagian sampel. Bila muncul dua puncak yang jelas, dugaan bahwa puncak semula hanya berasal dari zat baku perlu ditinjau kembali. Jika yang tampak hanya satu puncak yang membesar, pengganggu yang keluar bersama analit masih mungkin ada.
3. Ubah **selektivitas**. Mengganti fase diam atau mengubah pH untuk membedakan asam dari senyawa netral lebih informatif daripada sekadar mengulang suntikan. Kecocokan yang bertahan pada dua sistem dengan dasar interaksi berbeda memberi dukungan lebih kuat.
4. Periksa sifat lain sepanjang puncak. Detektor larik dioda dapat merekam spektrum UV di sisi depan, puncak dan sisi belakang. Bandingkan bentuk spektrum sesudah koreksi latar dan normalisasi intensitas. Perbedaan yang melampaui derau dapat menandakan komponen lain. Spektrum yang serupa pun dapat dimiliki beberapa senyawa. Untuk pemeriksaan lebih lanjut, cocokkan pola ion dan waktu retensi dengan baku menggunakan spektrometri massa yang sesuai.

**Menentukan kadar.** Setelah yakin sinyal mana yang akan diukur, kita perlu menentukan berapa besar respons yang berasal dari analit. Tarik garis dasar yang mewakili sinyal latar selama puncak lewat, lalu jumlahkan respons di atasnya sepanjang waktu. Inilah **luas puncak**. Bila pita melebar tanpa kehilangan zat dan detektor bekerja linear pada aliran tetap, puncak dapat menjadi lebih rendah dengan luas yang hampir sama. Tinggi puncak juga dapat dipakai jika bentuk dan lebarnya cukup tetap.

Luas yang dilaporkan alat bergantung pada cara menarik garis dasar. Pada puncak kecil di sisi puncak besar, menggeser batas integrasi sedikit saja dapat mengubah luas pengotor cukup banyak. Karena itu, periksa garis dasar, blangko dan pemisahan sebelum memilih cara menghitung konsentrasi.

- **Baku eksternal.** Ukur sederet larutan baku dan cocokkan luas *A* terhadap konsentrasi *c*, misalnya *A* = *mc* + *b*. Jika *A* = 2020, intersep 20 dan kemiringan 500 satuan luas per µg/mL, larutan yang disuntikkan mengandung (2020 − 20)/500 = 4,00 µg/mL. Bila 2,00 mL ekstrak telah diencerkan sampai 10,00 mL, kadar ekstrak asal 4,00 × 10,00/2,00 = 20,0 µg/mL. Pastikan respons sampel diapit oleh respons baku.
- **Baku internal.** Tambahkan zat S dalam jumlah diketahui ke baku dan sampel (Bab 3). Pilih S yang tidak mengganggu analit X, mengalami perubahan serupa selama tahap yang ingin dikoreksi dan memberi puncak terpisah. Jika volume suntik sedikit lebih besar, kedua luas bertambah bersama sehingga nisbah luas lebih stabil. Untuk respons linear dengan intersep yang dapat diabaikan sesudah koreksi blangko, kita bandingkan luas per satuan konsentrasi X dengan luas per satuan konsentrasi S. Nisbahnya adalah faktor respons relatif *F*.

$$F = \frac{A_\text{X}/[\text{X}]}{A_\text{S}/[\text{S}]} \qquad \text{(18.17)}$$

Dengan definisi (18.17), *A*X/*A*S = *F* × [X]/[S]. Jadi untuk sampel, [X] = (*A*X/*A*S)[S]/*F*. Bila kalibrasi nisbah luas terhadap nisbah konsentrasi mempunyai intersep yang berarti, gunakan garis kalibrasi lengkap.
- **Normalisasi luas.** Bagilah luas setiap puncak dengan jumlah seluruh luas terintegrasi. Hasilnya menyatakan fraksi respons. Untuk mengubahnya menjadi fraksi massa, perhitungkan respons per satuan massa dan periksa apakah semua komponen yang hendak dihitung sudah terwakili.

::: {.contoh}
**Contoh 18.23 · Baku internal pada KG**

Campuran baku berisi analit X 10,0 µg/mL dan baku internal S 8,0 µg/mL memberi luas puncak 4520 dan 3810. Ke dalam ekstrak sampel ditambahkan S sampai 8,0 µg/mL. Luas puncak X dan S kini 2980 dan 3950. Hitung [X] dalam larutan akhir dengan menganggap nisbah luas sebanding dengan nisbah konsentrasi.

**Rencana.** Tentukan *F* dari campuran yang kedua konsentrasinya diketahui. Gunakan *F* yang sama untuk mengubah nisbah luas dalam sampel menjadi nisbah konsentrasi.

**Perkiraan.** Dalam baku, perbandingan luas X/S ≈ 1,19 untuk perbandingan konsentrasi 1,25. Dalam sampel, perbandingan luas ≈ 0,75, jadi [X]/[S] ≈ 0,75 × 1,25/1,19 ≈ 0,79, [X] ≈ 6,3 µg/mL.

**Penyelesaian.** Dengan persamaan (18.17): *F* = (4520/10,0)/(3810/8,0) = 452,0/476,3 = **0,949**. [X] = (2980/3950) × 8,0/0,949 = **6,36 µg/mL**.

**Memahami hasil.** Nilai *F* sedikit di bawah satu, artinya detektor merespons X sedikit lebih lemah daripada S. Jika respons keduanya dianggap setara, kita akan melaporkan 2980/3950 × 8,0 = 6,04 µg/mL, sekitar 5 % terlalu rendah. Hasil 6,36 µg/mL berlaku bagi larutan setelah penambahan S. Untuk kembali ke ekstrak semula kita perlu data pengenceran. S yang baru ditambahkan setelah ekstraksi juga tidak dapat mengoreksi X yang telah hilang selama ekstraksi.
:::

Dengan baku internal, perbedaan respons antara dua senyawa terukur dan ikut dikoreksi. Pada normalisasi luas, perbedaan yang sama mudah terlewat karena jumlah persen luas selalu tepat 100 %, seberapa pun lemahnya detektor merespons salah satu komponen.

::: {.contoh}
**Contoh 18.24 · Dari 90 % luas ke persentase massa**

Kromatogram KCKT-UV memperlihatkan 90,0 % luas untuk obat dan 10,0 % untuk pengotor. Untuk massa sama, pengotor hanya memberi 0,40 kali luas obat pada panjang gelombang itu. Anggap sampel hanya berisi kedua komponen, keduanya diperoleh kembali seluruhnya dan respons linear. Hitung persen massa masing-masing.

**Rencana.** Gunakan 100 satuan luas sebagai dasar. Bagi luas setiap zat dengan respons relatif per satuan massanya, kemudian jumlahkan massa relatif untuk memperoleh penyebut yang baru.

**Perkiraan.** Pengotor memerlukan 1/0,40 = 2,5 kali massa obat untuk menghasilkan luas yang sama. Karena itu, sumbangannya pada massa akan melebihi 10 % dan bagian obat akan kurang dari 90 %.

**Penyelesaian.** Dengan respons obat sebagai acuan satu, massa relatif obat adalah 90/1 = 90 dan massa relatif pengotor 10/0,40 = 25. Jumlahnya 115. Persen massa obat = 100 × 90/115 = **78,3 %**, sedangkan persen massa pengotor = 100 × 25/115 = **21,7 %**.

**Memahami hasil.** Sebagai cek, 25 bagian massa pengotor memang menghasilkan 25 × 0,40 = 10 satuan luas. Pengotor yang tampak 10 % ternyata lebih dari seperlima massa kedua komponen. Ada pula zat yang tidak terlihat sama sekali. Bayangkan sampel mengandung air, yang tidak menyerap cahaya pada panjang gelombang pengukuran. Persen luas kedua puncak tidak berubah, padahal fraksi massa obat dalam sampel berkurang. Jadi, bila sampel mengandung air yang tidak terukur, angka 78,3 % hanya berlaku di antara dua komponen yang terukur. Kita belum dapat menyebutnya kemurnian seluruh sampel.
:::

Pengotor yang memberi respons lemah akhirnya sulit dibedakan dari fluktuasi garis dasar. Untuk menaksir batas pengukuran, kita bandingkan tinggi sinyal dengan derau pada bagian kromatogram yang mewakili latar di sekitar waktu retensi analit, misalnya dari blangko matriks.

Dalam contoh ini kita definisikan **S/N** sebagai tinggi puncak di atas garis dasar dibagi rentang derau puncak ke puncak dalam jendela yang ditetapkan. Sebagian prosedur memakai dua kali tinggi dibagi rentang itu atau memakai ukuran derau lain. Kromatogram yang sama dapat memberi angka S/N yang berbeda, jadi selalu sebutkan definisinya. Untuk latihan ini kita pakai S/N sekitar 3 untuk menaksir batas deteksi dan 10 untuk menaksir batas kuantitasi.

::: {.contoh}
**Contoh 18.25 · Batas deteksi dari derau garis dasar**

Larutan baku 0,50 µg/mL memberi puncak setinggi 6,0 mAU; derau garis dasar (puncak ke puncak) di sekitarnya 0,12 mAU. Hitung S/N, batas deteksi, dan batas kuantitasi, dengan anggapan tinggi puncak sebanding dengan konsentrasi.

**Rencana.** Gunakan satuan mAU untuk kedua tinggi. Jika derau tetap dan tinggi puncak sebanding dengan kadar, penurunan S/N dengan suatu faktor memerlukan penurunan kadar dengan faktor yang sama.

**Perkiraan.** Tinggi puncak baku 6,0 mAU, sedangkan derau di sekitarnya 0,12 mAU. Sinyal baku berarti 50 kali derau. Jika tinggi puncak sebanding dengan konsentrasi dan derau tetap, untuk mencapai rasio 3 kita hanya memerlukan 3/50 dari 0,50 µg/mL, atau sekitar 0,03 µg/mL.

**Penyelesaian.** S/N = 6,0/0,12 = **50**. Batas deteksi = 0,50 × 3/50 = **0,030 µg/mL**; batas kuantitasi = 0,50 × 10/50 = **0,10 µg/mL**.

**Memahami hasil.** Pada 0,030 µg/mL, tinggi yang diharapkan hanya 0,36 mAU, tepat tiga kali derau menurut konvensi tadi. Ini masih ekstrapolasi dari satu larutan yang hampir 17 kali lebih pekat. Karena itu, uji blangko dan ulangi pengukuran pada kadar rendah dalam matriks yang sesuai. Khusus di sekitar batas kuantitasi, periksa apakah presisi dan ketepatan memenuhi tujuan analisis. Menemukan puncak kecil belum menjamin kita dapat melaporkan kadarnya dengan baik.
:::

::: {.kuis}
**Kuis cepat 18.12**

(a) Mengapa normalisasi luas pada detektor UV dapat memberi kemurnian yang menyesatkan? (b) Puncak sampel tepat pada waktu retensi baku, tetapi spektrum UV di sisi depan dan belakang puncak berbeda. Apa kesimpulanmu?
:::

::: {.awas}
**Awas · Kesalahan yang sering terjadi pada kromatografi**

1. **Mengukur *R*f dari tepi pelat.** Jarak zat dan jarak pelarut keduanya diukur dari **garis awal**, bukan dari tepi bawah pelat. Mengukur dari tepi membuat semua *R*f terlalu besar.
2. **Kelebihan beban.** Sampel terlalu pekat membuat puncak berbentuk segitiga miring atau bercak berekor, waktu retensi bergeser, dan resolusi hilang. Bila bentuk puncak berubah dengan jumlah suntikan, encerkan sampel.
3. **Mengabaikan waktu mati.** Jika *t*M belum diketahui, ukur dengan penanda yang sesuai. Memasukkan nol membuat pembagian pada (18.2) tidak terdefinisi. Membagi dua waktu retensi tanpa koreksi pun tidak menghasilkan α.
4. **Menyimpulkan identitas dari satu waktu retensi.** Lihat subbab 18.12: satu sistem kromatografi tidak cukup untuk membuktikan identitas.
5. **Pelarut sampel lebih kuat daripada fase gerak.** Menyuntikkan sampel dalam asetonitril murni ke KCKT fase terbalik dengan fase gerak 20 % asetonitril membuat puncak awal pecah atau melebar, karena zat bergerak cepat di "sumbat" pelarut kuat sebelum tertahan. Larutkan sampel dalam fase gerak bila memungkinkan.
:::

::: {.inti}
**Inti bab**

1. Selama analit ikut aliran, ia bergerak maju bersama pelarut. Pada kesetimbangan linear, pusat pita bergerak dengan kecepatan *u*/(1 + *k*).
2. Bandingkan waktu tambahan dengan waktu penanda untuk memperoleh *k*. Untuk dua zat yang tertahan, α = *k*₂/*k*₁ menyatakan perbedaan retensi relatif.
3. Lebar relatif puncak Gauss memberi *N*. Gunakan 16 untuk lebar alas dan 5,54 untuk lebar penuh pada setengah tinggi. Tinggi pelat *H* = *L*/*N* memungkinkan perbandingan antarpanjang kolom.
4. Dalam persamaan van Deemter, difusi memanjang lebih terasa pada aliran lambat dan keterbatasan perpindahan massa lebih terasa pada aliran cepat. Minimum *H* terjadi ketika kedua sumbangan itu sama.
5. Bandingkan jarak antarpusat dengan lebar rata-rata untuk menentukan resolusi. Jika α dekat satu, sedikit perubahan selektivitas dapat lebih berguna daripada memperpanjang kolom.
6. Pada KLT, ukur kedua jarak dari garis awal. Kebalikan *R*f membantu memperkirakan saat menampung fraksi pada kolom dengan kondisi serupa.
7. Pada KG, volatilitas dan interaksi dengan fase diam bersama-sama menentukan urutan elusi. Pada KCKT fase terbalik, kita dapat mengatur retensi dengan komposisi pelarut dan, untuk zat yang dapat terionisasi, pH.
8. Pada elektroforesis kapiler, bandingkan mobilitas tampak dengan mobilitas penanda netral untuk mengetahui arah gerak ion terhadap cairan.
9. Kecocokan waktu retensi mendukung dugaan identitas. Uji dugaan itu dengan mengubah selektivitas dan membandingkan sifat lain dengan baku.
10. Kadar bergantung pada hubungan respons dengan jumlah zat. Periksa kalibrasi, pengenceran, batas integrasi dan respons relatif sebelum menafsirkan persen luas sebagai persen massa.
:::

::: {.terapan}
**Terapan · Kadar alkohol darah dengan kromatografi gas ruang uap**

Bayangkan kita hendak mengukur etanol dalam darah. Jika cairan sampel langsung diuapkan di injektor, protein dan berbagai komponen yang sukar menguap akan tertinggal. Pada KG **ruang uap** (*headspace*), sampel ditempatkan dalam vial tertutup. Setelah suhu dan pembagian etanol antara cairan dan gas mencapai keadaan yang ditetapkan, sebagian gas di atas cairan diambil untuk dianalisis dengan KG-FID. Sebagian besar komponen tak atsiri tertinggal di vial.

Yang diukur detektor adalah etanol yang mencapai kolom dari fase gas. Untuk menghubungkannya dengan kadar dalam darah, laboratorium mengendalikan suhu, waktu kesetimbangan, volume cairan dan ruang uap, serta komposisi matriks. Baku internal yang sesuai, misalnya 1-propanol bila tidak ada dalam sampel dan terpisah dari komponen lain, membantu mengendalikan variasi pengambilan gas.

Di sinilah kesetimbangan uap–cair di Bab 15 bertemu dengan kalibrasi di Bab 3. Jika pembagian etanol antara gas dan cairan berbeda dalam baku dan sampel, volume suntik yang sangat teliti pun belum menjamin hasil yang tepat. Karena itu, periksa metode dengan bahan kontrol yang sesuai dengan matriks, blangko, pengulangan dan pemeriksaan terhadap senyawa atsiri lain. Dua kolom dengan selektivitas berbeda dapat membantu menguji apakah puncak yang diukur benar-benar berasal dari etanol.
:::

## Menuju buku berikutnya

Mari kita letakkan lagi pelat jamu di meja. Jarak 3,2 cm dari perjalanan pelarut sejauh 8,0 cm memberi *R*f = 0,40 untuk baku maupun salah satu bercak ekstrak. Kita kini tahu bagaimana satu lapisan silika dapat memisahkan beberapa komponen dari setetes ekstrak. Di sepanjang pelat, setiap zat berulang kali berpindah antara permukaan silika dan pelarut. Perbedaan kecil dalam setiap perpindahan itu akhirnya terlihat sebagai jarak antarbercak.

Untuk dua bercak yang sejajar itu, bayangkan kita mengulang percobaan dengan eluen yang selektivitasnya berbeda. Misalkan kali ini baku bergerak 4,8 cm dan bercak sampel 4,0 cm saat pelarut menempuh 8,0 cm. Pada jalur campuran tampak dua bercak terpisah. Nilai 0,60 dan 0,50 pada pelat kedua memperlihatkan perbedaan yang tersembunyi di balik angka 0,40 pada pelat pertama.

Kita kini punya alasan untuk menolak anggapan bahwa bercak sampel itu adalah obat pembanding. Namun, kita juga belum dapat menyatakan bahwa jamu bebas dari obat tersebut. Mungkin jumlahnya terlalu kecil untuk terlihat atau sebagian hilang selama ekstraksi. Untuk menilai kemungkinan itu, sertakan sampel yang diberi tambahan baku sebelum ekstraksi, periksa blangko dan gunakan metode konfirmasi yang cukup selektif dan peka. Bila kedua bercak tetap sejajar pada pelat kedua sekalipun, kita masih perlu membandingkan bukti lain, misalnya waktu retensi dan pola ion dengan baku melalui KCKT–SM.

Di awal buku, kita belajar menyatakan dengan cermat apa yang sebenarnya kita ukur. Di ujung buku ini, kebiasaan itu membantu kita memilih kalimat yang tepat untuk laporan. “Salah satu bercak ekstrak memiliki *R*f yang sama dengan baku pada pelat pertama” adalah pernyataan yang dapat kita tunjukkan langsung pada pelat. Untuk menuliskan nama senyawa dan kadarnya, kita perlu menempuh beberapa langkah lagi.

Dalam *Kimia Analitik 2*, kita akan mengikuti apa yang terjadi ketika cahaya diserap atau dipancarkan, bagaimana spektrum UV–tampak, inframerah dan spektrum atom diperoleh, serta bagaimana kromatografi dipadukan dengan spektrometri massa. Kelak ketika layar instrumen memperlihatkan sebuah puncak yang sangat rapi, ingatlah dua bercak di pelat jamu tadi. Dari sanalah kita belajar memilih percobaan yang dapat membedakan dua penjelasan yang semula sama-sama masuk akal.
