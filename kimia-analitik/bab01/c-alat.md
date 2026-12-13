## 1.12 Alat dasar: neraca analitik dan koreksi daya apung

Dua besaran yang paling sering diukur dalam analisis klasik adalah massa dan volume. Semua ketelitian metode gravimetri dan titrimetri bermuara pada seberapa baik kedua besaran ini diukur. Kita mulai dari massa.

### Cara kerja neraca analitik

**Neraca analitik** adalah neraca dengan kapasitas sekitar 100–200 g dan resolusi 0,1 mg (10⁻⁴ g). Neraca **semimikro** beresolusi 0,01 mg, dan neraca **mikro** 1 µg. Neraca analitik modern bekerja dengan prinsip **pemulihan gaya elektromagnetik**: ketika benda diletakkan di piring, piring sedikit turun; sensor posisi mendeteksinya, dan sistem kendali mengalirkan arus ke kumparan di dalam medan magnet sampai gaya magnet mengangkat piring kembali ke posisi semula. Arus yang diperlukan sebanding dengan gaya berat benda, dan nilainya diubah menjadi angka massa di layar.

Perhatikan apa yang sebenarnya diukur: **gaya**, bukan massa. Neraca mengubah gaya menjadi massa memakai kalibrasi dengan anak timbangan (biasanya baja tahan karat) yang massanya diketahui. Dari sini lahir dua akibat. Pertama, neraca harus dikalibrasi di tempat ia dipakai, karena percepatan gravitasi sedikit berbeda dari satu tempat ke tempat lain; neraca modern melakukannya dengan anak timbangan di dalamnya. Kedua, apa pun yang mengubah gaya ke bawah tanpa mengubah massa akan dibaca sebagai perubahan massa. Inilah sumber galat penimbangan yang penting.

### Galat penimbangan dan cara menghindarinya

- **Benda hangat** tampak lebih ringan, karena udara di sekitarnya memanas dan naik, menimbulkan arus konveksi yang mengangkat piring. Cawan yang baru keluar dari tanur harus didinginkan dalam desikator sampai suhu ruang sebelum ditimbang.
- **Arus udara** dari pendingin ruangan atau napas membuat angka bergoyang. Pintu kaca neraca harus ditutup saat membaca.
- **Muatan listrik statis** pada wadah plastik atau kaca kering dapat menarik atau menolak bagian neraca. Gejalanya: angka terus bergeser ke satu arah.
- **Zat higroskopis** menyerap uap air selama penimbangan, sehingga massanya terus naik. Zat seperti ini ditimbang **dengan selisih**: botol timbang berisi zat ditimbang, sebagian zat dituang ke wadah lain, lalu botol ditimbang lagi. Massa zat = selisih kedua penimbangan, dan zat itu hanya terbuka ke udara sesaat. Misalnya botol berisi 18,4723 g menjadi 17,9619 g; zat yang diambil 0,5104 g.
- **Sidik jari** pada wadah menambah beberapa puluh mikrogram minyak dan air. Wadah yang akan dipijarkan dipegang dengan penjepit.

### Daya apung: mengapa udara "mengangkat" benda yang ditimbang

Ada satu galat yang tidak dapat dihindari dengan ketelitian kerja, karena datang dari hukum fisika: **daya apung udara**. Menurut hukum Archimedes, setiap benda di udara didorong ke atas oleh gaya yang sama dengan berat udara yang dipindahkannya (*Fisika Umum* Bab 6). Benda yang ditimbang dan anak timbangan yang dipakai untuk kalibrasi sama-sama didorong ke atas. Bila keduanya mempunyai kerapatan yang sama, dorongan itu saling meniadakan. Bila benda jauh lebih renggang daripada anak timbangan (misalnya air atau larutan), benda memindahkan lebih banyak udara, didorong lebih kuat, dan tampak lebih ringan daripada massa sebenarnya.

Mari kita turunkan koreksinya. Misalkan benda bermassa sebenarnya *m*, kerapatan *d*_b, ditimbang terhadap anak timbangan bermassa *m*ₐ (angka yang terbaca), kerapatan *d*ₐ. Kerapatan udara *d*_u. Keseimbangan gaya pada neraca berarti berat bersih (berat dikurangi daya apung) keduanya sama:

$$m g - \frac{m}{d_\text{b}} d_\text{u} g = m_\text{a} g - \frac{m_\text{a}}{d_\text{a}} d_\text{u} g$$

Bagi kedua ruas dengan *g*, lalu selesaikan untuk *m*. Karena *d*_u sangat kecil (sekitar 0,0012 g/mL), suku-suku yang mengandung *d*_u kuadrat dapat diabaikan, dan hasilnya

$$m = m_\text{a}\left[1 + d_\text{u}\left(\frac{1}{d_\text{b}} - \frac{1}{d_\text{a}}\right)\right] \qquad \text{(1.10)}$$

Untuk anak timbangan baja tahan karat, *d*ₐ = 8,0 g/mL. Kerapatan udara 0,0012 g/mL adalah nilai untuk udara kering sekitar 25 °C dan 1 atm (dari *pM* = *dRT* dengan *M* udara 28,96 g mol⁻¹), dan cukup baik untuk sebagian besar laboratorium.

![Gambar 1.5 Koreksi daya apung (dalam persen massa terbaca) sebagai fungsi kerapatan benda, untuk anak timbangan 8,0 g/mL dan udara 0,0012 g/mL. Koreksi positif berarti massa sebenarnya lebih besar daripada yang terbaca. Garis putus-putus 0,01 % menandai kira-kira batas di mana koreksi mulai berarti untuk analisis teliti.](fig/apung.png){width=78%}

Gambar 1.5 memperlihatkan besar koreksi itu. Untuk air dan larutan encer (*d* ≈ 1,0 g/mL) koreksinya +0,105 %, untuk etanol +0,137 %, untuk NaCl (2,16 g/mL) +0,041 %, untuk KHP (1,64 g/mL) +0,058 %, untuk BaSO₄ (4,50 g/mL) +0,012 %, dan untuk benda yang kerapatannya sama dengan anak timbangan, nol. Untuk benda yang lebih rapat daripada baja (raksa, emas), koreksinya sedikit negatif.

::: {.contoh}
**Contoh 1.20 · Berapa massa air yang sebenarnya?**

Air dalam botol timbang terbaca 9,9814 g pada neraca yang dikalibrasi dengan anak timbangan baja tahan karat. Kerapatan air pada 25 °C 0,997 05 g/mL. Hitung massa sebenarnya.

**Perkiraan.** Untuk massa sama, air menempati volume lebih besar daripada baja. Gaya apung udara pada air lebih besar, sehingga massa yang dikoreksi perlu sedikit dinaikkan.

**Penyelesaian.** Dengan persamaan (1.10):
$$m = 9{,}9814\left[1 + 0{,}0012\left(\frac{1}{0{,}997\,05} - \frac{1}{8{,}0}\right)\right] = 9{,}9814 \times 1{,}001\,054 = 9{,}9919\ \text{g}$$

**Memahami hasil.** Selisihnya 10,5 mg, *seratus kali* lebih besar daripada resolusi neraca. Untuk penimbangan padatan rapat dalam gravimetri, koreksinya kecil dan sama untuk sampel dan endapan, sehingga sering diabaikan. Tetapi untuk menimbang air dalam kalibrasi alat gelas (subbab 1.13), koreksi ini wajib.
:::

::: {.otak}
**Otak-atik**

*Bagaimana jika* KHP 0,5105 g pada Contoh 1.15 dikoreksi daya apungnya? Massa sebenarnya $0{,}5105 \times [1 + 0{,}0012(1/1{,}64 - 1/8{,}0)] = 0{,}5108$ g, selisih 0,3 mg atau 0,06 %. Konsentrasi NaOH berubah dari 0,100 59 menjadi 0,100 65 M. Untuk kebanyakan pekerjaan ini masih dalam batas galat lain, tetapi untuk pembakuan yang sangat teliti (misalnya pembuatan bahan acuan) koreksi ini tidak boleh dilupakan. *Bagaimana jika* laboratorium berada di dataran tinggi dengan tekanan 0,80 atm? Kerapatan udara turun 20 %, dan koreksi untuk air turun dari 0,105 % menjadi sekitar 0,084 %.
:::

::: {.ilmuwan}
**Jejak ilmuwan · Theodore W. Richards dan galat yang tersembunyi**

Pada awal abad ke-20, massa atom relatif unsur ditentukan dengan analisis gravimetri yang sangat teliti, misalnya mengukur berapa gram perak klorida yang terbentuk dari sejumlah perak. Theodore W. Richards dari Universitas Harvard mengulang pengukuran-pengukuran itu dan mendapati bahwa nilai yang diterima luas, termasuk nilai perak, natrium, dan klor dari ahli kimia Belgia Jean Servais Stas, sedikit menyimpang. Panitia Nobel mencatat salah satu kesimpulan penting Richards: dalam penentuan massa atom, langkah-langkah *kimia* (pengendapan, pencucian, pengeringan) cenderung memasukkan galat yang lebih besar dan lebih sulit dikendalikan daripada langkah *mekanis* (penimbangan). Ia menunjukkan antara lain bahwa hampir semua zat yang dipakai mengandung sedikit air yang tidak mudah dihilangkan, dan bahwa endapan yang dianggap "tak larut" ternyata sedikit larut. Untuk itu ia merancang cara mengeringkan, menyimpan, dan menimbang zat tanpa pernah terkena udara lembap. Richards menerima Hadiah Nobel Kimia untuk tahun 1914 "atas penentuan massa atom sejumlah besar unsur kimia secara teliti".

*Pelajaran untuk kita:* neraca yang teliti hanya memindahkan masalah ke tempat lain. Galat terbesar biasanya ada pada zat yang ditimbang: apakah benar kering, benar murni, dan benar berbentuk seperti yang dianggap.
:::

::: {.kuis}
**Kuis cepat 1.12**

Mengapa cawan porselen yang masih hangat tampak lebih ringan daripada setelah dingin? Apakah ini galat sistematik atau acak, dan ke arah mana pengaruhnya pada kadar analit yang dihitung dari massa endapan di dalam cawan?
:::

## 1.13 Alat ukur volume: labu takar, pipet, buret, dan kalibrasinya

Sekarang besaran kedua: volume. Tiga alat gelas volumetrik dipakai untuk pekerjaan teliti, masing-masing dengan tugas yang berbeda.

![Gambar 1.6 Tiga alat gelas volumetrik. Labu takar dikalibrasi untuk *menampung* (TC) volume tertentu sampai tanda batas; pipet volumetrik dikalibrasi untuk *mengeluarkan* (TD) satu volume tertentu; buret mengeluarkan volume yang dapat dibaca di mana pun di antara skalanya.](fig/gelas.png){width=88%}

**Labu takar** (labu ukur) dikalibrasi untuk **menampung** (*to contain*, ditandai TC atau "In") volume tertentu tepat sampai tanda batas pada leher yang sempit. Leher sempit membuat kesalahan kecil dalam tinggi cairan hanya berarti kesalahan volume yang sangat kecil. Labu takar dipakai untuk membuat larutan dengan volume tepat, bukan untuk memindahkan larutan.

**Pipet volumetrik** (pipet gondok) dikalibrasi untuk **mengeluarkan** (*to deliver*, TD atau "Ex") satu volume tertentu. Setelah cairan dibiarkan mengalir keluar, sedikit cairan selalu tertinggal di ujung pipet, dan volume pada pipet sudah memperhitungkan sisa itu. Karena itu pipet biasa **tidak boleh ditiup**. Ujungnya cukup disentuhkan ke dinding wadah. Hanya pipet yang ditandai untuk ditiup (biasanya dengan satu atau dua cincin buram di dekat mulut) yang sisa cairannya harus dikeluarkan. **Pipet ukur** (pipet Mohr) berskala dan lebih serbaguna, tetapi kurang teliti.

**Buret** adalah tabung berskala dengan keran di bawah, dipakai untuk mengeluarkan volume yang berubah-ubah dalam titrasi. Volume yang dikeluarkan adalah selisih pembacaan akhir dan awal.

### Toleransi

Setiap alat gelas kelas A mempunyai toleransi, yaitu batas penyimpangan volume sebenarnya dari volume nominal yang dijamin pembuatnya. Nilai yang lazim (standar ASTM untuk kelas A) dicantumkan di Tabel 1.1. Alat kelas B mempunyai toleransi sekitar dua kali lebih besar.

Tabel 1.1 Toleransi alat gelas volumetrik kelas A.

| Alat | Volume (mL) | Toleransi kelas A (± mL) | Toleransi relatif (%) |
|---|---|---|---|
| Pipet volumetrik | 1 | 0,006 | 0,6 |
| | 5 | 0,01 | 0,2 |
| | 10 | 0,02 | 0,2 |
| | 25 | 0,03 | 0,12 |
| | 50 | 0,05 | 0,10 |
| Labu takar | 50 | 0,05 | 0,10 |
| | 100 | 0,08 | 0,08 |
| | 250 | 0,12 | 0,05 |
| | 1000 | 0,30 | 0,03 |
| Buret | 25 | 0,03 | — |
| | 50 | 0,05 | — |

Pola tabel ini penting: **alat yang lebih besar mempunyai galat relatif yang lebih kecil.** Inilah alasan kuantitatif di balik pengenceran berseri pada subbab 1.9, dan alasan titrasi dirancang supaya volume titran sekitar 20–40 mL pada buret 50 mL, bukan 5 mL.

### Membaca skala: meniskus dan paralaks

Permukaan air di dalam tabung kaca melengkung ke bawah membentuk **meniskus**, karena air membasahi kaca. Untuk larutan jernih, yang dibaca adalah **dasar meniskus**. Mata harus sejajar dengan dasar meniskus; bila mata terlalu tinggi, angka yang terbaca terlalu kecil, dan bila terlalu rendah, terlalu besar. Galat karena posisi mata ini disebut **paralaks**. Buret 50 mL berskala 0,1 mL dibaca dengan **menaksir** satu angka lagi, sampai 0,01 mL. Ketidakpastian setiap pembacaan sekitar ±0,02 mL, dan karena volume titran adalah selisih dua pembacaan, ketidakpastiannya sekitar $\sqrt{2} \times 0{,}02 = 0{,}03$ mL (Bab 2). Pada volume titran 25 mL ini setara 0,11 %, sedangkan pada 10 mL setara 0,28 %.

![Gambar 1.7 Membaca meniskus. Mata sejajar dengan dasar meniskus memberi pembacaan yang benar; mata terlalu tinggi atau terlalu rendah menimbulkan galat paralaks. Kartu baca berwarna gelap di belakang buret membuat dasar meniskus tampak tegas.](fig/meniskus.png){width=72%}

### Kebersihan dan cara pakai

Alat gelas volumetrik harus bersih sampai air membasahinya sebagai lapisan rata. Bila air membentuk tetes-tetes yang menempel di dinding, ada lapisan lemak, dan volume yang keluar akan kurang karena sebagian cairan tertinggal sebagai tetes. Pipet dan buret dibilas dua atau tiga kali dengan sedikit larutan yang akan diisikan, supaya sisa air bilasan tidak mengencerkan larutan itu. Gelembung udara di ujung buret harus dikeluarkan sebelum pembacaan awal, karena gelembung yang lepas selama titrasi akan dihitung sebagai volume titran.

### Kalibrasi dengan air

Toleransi kelas A sudah cukup untuk sebagian besar pekerjaan. Untuk pekerjaan yang lebih teliti, atau untuk memeriksa alat yang dicurigai, alat dikalibrasi: air yang dikeluarkan (atau ditampung) **ditimbang**, lalu massanya diubah menjadi volume dengan kerapatan air pada suhu itu. Dua koreksi harus diterapkan: koreksi daya apung pada penimbangan air (persamaan 1.10) dan kerapatan air yang bergantung pada suhu (0,998 20 g/mL pada 20 °C; 0,997 05 g/mL pada 25 °C). Dengan mengabaikan pemuaian kaca dalam latihan ini, setiap gram air yang terbaca pada neraca berarti sekitar 1,00286 mL pada 20 °C dan 1,00402 mL pada 25 °C. Simpan angka penjaga sampai akhir. Pada kalibrasi formal, perhitungkan suhu acuan alat serta ketidakpastian sesuai prosedur.

::: {.contoh}
**Contoh 1.21 · Mengkalibrasi pipet 10 mL**

Air yang dikeluarkan pipet volumetrik 10 mL pada 25 °C ditimbang dan terbaca 9,9772 g. Berapa volume yang dikeluarkan pipet? Apakah pipet memenuhi toleransi kelas A?

**Perkiraan.** Kira-kira 10 g × 1,004 mL/g ≈ 10,02 mL.

**Penyelesaian.** Massa sebenarnya $9{,}9772 \times 1{,}001\,054 = 9{,}9877$ g. Volume pada 25 °C $= 9{,}9877 / 0{,}997\,05 = 10{,}017$ mL. Selisih dari nominal +0,017 mL, masih di dalam toleransi ±0,02 mL.

**Memahami hasil.** Bila koreksi daya apung dilupakan, volumenya $9{,}9772/0{,}997\,05 = 10{,}007$ mL; selisih 0,010 mL itu separuh dari toleransi pipet. Bila kerapatan air dianggap 1,000 g/mL dan daya apung juga diabaikan, volumenya 9,977 mL, dan kita akan keliru menyimpulkan pipet ini mengeluarkan terlalu sedikit. Dua koreksi yang tampak kecil ternyata menentukan kesimpulan.
:::

::: {.contoh}
**Contoh 1.22 · Tabel koreksi buret**

Sebuah buret 50 mL dikalibrasi pada 25 °C dengan mengeluarkan air dari 0,00 mL ke beberapa pembacaan dan menimbangnya. Hasilnya: sampai 10,00 mL terbaca 9,9600 g; 20,00 mL, 19,9290 g; 30,00 mL, 29,8680 g; 40,00 mL, 39,8110 g; 50,00 mL, 49,7820 g. Buatlah tabel koreksi, lalu koreksi volume titran bila pembacaan awal 0,00 mL dan akhir 35,00 mL.

**Perkiraan.** Sepuluh mililiter air pada suhu ruang bermassa sedikit di bawah 10 g, karena rapatan air pada 25 °C kurang dari 1 g/mL. Jadi volume sebenarnya sedikit lebih besar daripada angka massanya: 9,9600 g kira-kira sama dengan 10,00 mL. Koreksi buret yang baik mestinya hanya beberapa perseratus mililiter.

**Penyelesaian.** Untuk memperoleh mL dari gram pada 25 °C, gunakan faktor $[1+0{,}0012(1/0{,}99705-1/8)]/0{,}99705$ atau sekitar 1,0040154 mL/g. Simpan faktor lengkap saat mengalikan. Misalnya, 29,8680 g memberi 29,98793 mL. Selisihnya terhadap 30,00 mL adalah −0,01207 mL, dibulatkan menjadi −0,012 mL.

| Pembacaan (mL) | Volume sebenarnya (mL) | Koreksi (mL) |
|---|---|---|
| 10,00 | 10,000 | 0,000 |
| 20,00 | 20,009 | +0,009 |
| 30,00 | 29,988 | −0,012 |
| 40,00 | 39,971 | −0,029 |
| 50,00 | 49,982 | −0,018 |

Untuk pembacaan 35,00 mL, koreksi diinterpolasi linear di antara −0,012 dan −0,029 sehingga diperoleh −0,0205 mL. Volume sebenarnya 34,98 mL.

**Memahami hasil.** Koreksinya berubah tanda di sepanjang buret, karena diameter tabung tidak benar-benar seragam. Semua koreksi masih di dalam toleransi ±0,05 mL, tetapi untuk pembakuan teliti koreksi 0,02 mL pada 35 mL (0,06 %) tetap layak dipakai.
:::

### Pengaruh suhu

Alat gelas dikalibrasi pada suhu acuan, biasanya 20 °C. Pada suhu lain, ada dua perubahan. Kaca memuai, tetapi kaca borosilikat memuai sangat sedikit (sekitar 0,001 % per derajat), sehingga volume alat praktis tetap. Yang lebih penting, **larutan** memuai: air memuai sekitar 0,02–0,03 % per derajat di sekitar suhu kamar. Satu liter larutan yang dibuat pada 20 °C akan bervolume 1002,6 mL bila dipakai pada 30 °C (dihitung dari perbandingan kerapatan air 0,998 20/0,995 65), sehingga konsentrasinya turun 0,26 %. Untuk laboratorium tropis yang suhunya dapat berbeda beberapa derajat antara pagi dan siang, larutan baku sebaiknya dibakukan dan dipakai pada suhu yang kira-kira sama.

::: {.awas}
**Awas: alat ukur kasar untuk pekerjaan teliti**

Gelas ukur, gelas kimia, dan erlenmeyer bertanda skala hanya untuk takaran kira-kira (galat beberapa persen). Volume yang masuk ke dalam perhitungan hasil harus diukur dengan pipet volumetrik, labu takar, atau buret. Sebaliknya, memakai pipet volumetrik untuk menambahkan pereaksi berlebih atau larutan penyangga hanya membuang waktu.
:::

::: {.kuis}
**Kuis cepat 1.13**

Sebuah labu takar 250 mL kelas A dan sebuah pipet 25 mL kelas A dipakai untuk mengencerkan sampel sepuluh kali. Berapa galat relatif paling besar dari masing-masing alat? Alat mana yang menyumbang lebih besar?
:::

## 1.14 Pengeringan, penimbangan, dan buku catatan laboratorium

### Bobot tetap dan pengeringan

Sebagian padatan menyerap air dari udara. Periksa dulu basis hasil yang diminta dan petunjuk untuk zat itu. Pemanasan dapat menghilangkan air kristal, menguapkan analit atau menguraikan bahan. Bila metode memang mensyaratkan pengeringan, gunakan suhu dan durasi yang ditetapkan, lalu dinginkan bahan dalam **desikator** (wadah tertutup berisi zat pengering seperti silika gel atau kalsium klorida anhidrat) sebelum ditimbang. Pengeringan, pendinginan, dan penimbangan diulang sampai **bobot tetap**, yaitu sampai dua penimbangan berturut-turut berselisih tidak lebih dari batas yang ditetapkan prosedur (sering 0,2–0,3 mg). Bobot tetap menunjukkan bahwa perubahan massa pada siklus itu sudah cukup kecil. Air yang terikat kuat masih mungkin ada.

Pengeringan tidak selalu sesederhana itu. Sebagian zat terurai sebelum airnya habis (misalnya garam hidrat dan banyak zat organik), sehingga perlu suhu yang lebih rendah atau pengeringan dengan vakum. Sebagian zat lain justru dipanaskan jauh lebih tinggi untuk mengubahnya menjadi bentuk yang tetap, seperti endapan gravimetri yang dipijarkan (Bab 7).

### Basis hasil: sebagaimana diterima atau kering

Karena kadar air dapat berubah selama penyimpanan, kadar analit dalam padatan sering dilaporkan pada **basis kering**. Bila sampel sebagaimana diterima mengandung air dengan fraksi massa *w*_air dan analit dengan kadar *P*_diterima, maka

$$P_\text{kering} = \frac{P_\text{diterima}}{1 - w_\text{air}} \qquad \text{(1.11)}$$

karena analit yang sama kini dibagi dengan massa yang lebih kecil (massa tanpa air).

::: {.contoh}
**Contoh 1.23 · Kadar air dan basis kering**

Sebanyak 1,5034 g tepung dikeringkan sampai bobot tetap; massanya menjadi 1,4672 g. Sampel lain dari tepung yang sama, tanpa dikeringkan, dianalisis dan memberi kadar protein 18,6 %. (a) Berapa kadar air? (b) Berapa kadar protein pada basis kering?

**Perkiraan.** Massa berkurang sekitar 0,04 g dari 1,5 g, hanya beberapa persen. Untuk analit yang tetap tertinggal, kadar berbasis kering mestinya sedikit lebih tinggi.

**Penyelesaian.** (a) Air yang hilang 1,5034 − 1,4672 = 0,0362 g; kadar air $0{,}0362 / 1{,}5034 \times 100 = 2{,}41\,\%$. (b) $P_\text{kering} = 18{,}6\,\% / (1 - 0{,}0241) = 19{,}1\,\%$.

**Memahami hasil.** Dua laboratorium yang menganalisis tepung yang sama pada hari yang berbeda dapat memperoleh kadar protein "sebagaimana diterima" yang berbeda hanya karena tepung menyerap atau melepas air. Basis kering menghilangkan sumber perbedaan itu. Laporan hasil harus selalu menyebut basisnya.
:::

### Buku catatan laboratorium

Hasil analisis hanya dapat dipercaya bila dapat ditelusuri. **Buku catatan laboratorium** adalah catatan asli yang menjadi bukti semua yang dikerjakan. Kebiasaan yang dianut laboratorium analitik di mana pun:

1. Buku berjilid dengan halaman bernomor; tidak ada halaman yang disobek.
2. Data dicatat **langsung** saat diperoleh, dengan tinta, bukan disalin dari kertas lepas. Kertas lepas mudah hilang dan menyalin menimbulkan galat.
3. Setiap entri diberi tanggal, judul percobaan, dan uraian singkat tujuan serta prosedur (atau rujukan ke prosedur).
4. Kesalahan dicoret dengan **satu garis** sehingga tetap terbaca, diberi alasan singkat, tidak dihapus atau ditutup.
5. Setiap angka disertai satuan dan identitas alat (misalnya nomor neraca, buret, atau pipet yang sudah dikalibrasi).
6. Perhitungan ditulis cukup lengkap sehingga orang lain dapat mengulanginya, dan pengamatan yang "aneh" (warna tak terduga, endapan yang lambat terbentuk) ikut dicatat, karena sering menjadi kunci ketika hasil ternyata tidak masuk akal.

Laboratorium modern memakai buku catatan elektronik dan sistem informasi laboratorium, tetapi prinsipnya sama: catatan asli, langsung, lengkap, dan tidak dapat diubah tanpa jejak.

::: {.kuis}
**Kuis cepat 1.14**

Sebuah sampel pupuk mengandung 3,5 % air dan 45,2 % nitrogen pada basis sebagaimana diterima. Berapa kadar nitrogen pada basis kering? Apakah masuk akal bila nilainya melebihi 46,6 % (kadar nitrogen urea murni)?
:::

## Menuju bab berikutnya

Kita kembali ke Patterson. Spektrometer massanya tidak salah, dan perhitungannya tidak salah. Timbal tambahan itu masuk di tahap persiapan sampel, dari pereaksi, wadah, dan debu udara laboratorium, karena kadar timbal yang ia ukur begitu kecil sehingga sumbangan sekecil itu sudah berarti. Ia memecahkan teka-teki dengan memperlakukan analisis sebagai rantai tahap, mengukur blangko untuk melihat sumbangan prosedur sendiri, lalu menghilangkan sumber kontaminasi satu per satu. Hasilnya bukan hanya angka timbal yang benar, tetapi juga umur Bumi.

Bab ini memberi kita kosakata dan alat untuk berpikir seperti itu. Kita telah membedakan analit dari matriks dan metode dari prosedur, mengikuti sembilan tahap proses analisis, menggolongkan metode menurut besaran yang diukur, ukuran sampel, dan kadar analit, serta memilih metode dari ciri kinerjanya. Kita sudah dapat menyatakan konsentrasi dalam berbagai satuan, membuat larutan, menghitung hasil titrasi dan gravimetri dari stoikiometri, membaca normalitas, serta menimbang dan mengukur volume dengan koreksi yang diperlukan.

Satu hal masih kita tunda: setiap angka di bab ini, dari toleransi pipet sampai batas deteksi, adalah pernyataan tentang **ketidakpastian**. Seberapa yakin kita bahwa kadar besi 1,6 mg/L, bukan 1,4 atau 1,8? Apakah dua analis yang memperoleh 35,24 % dan 35,41 % besi bertentangan, atau keduanya wajar? Bagaimana ketidakpastian pipet, buret, dan neraca bergabung menjadi ketidakpastian hasil akhir? Bab 2 menjawab pertanyaan-pertanyaan itu dengan bahasa statistika, bahasa yang dipakai seorang analis untuk mengatakan seberapa jauh angkanya dapat dipercaya.
