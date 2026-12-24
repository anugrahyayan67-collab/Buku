## 2.4 Penyatuan hukum gas dan nilai tetapan gas

Pada lembar praktikum berikutnya hanya volume awal yang tercatat. Di sampingnya ada tiga keterangan. Tekanan akhir dua kali lebih besar, suhu mutlak naik 50% dan seperlima jumlah gas awal telah keluar. Dua perubahan cenderung memperkecil ruang yang ditempati gas, sedangkan pemanasan cenderung memperbesarnya. Pengaruh satu perubahan saja bisa lebih besar daripada gabungan dua perubahan lainnya. Kita perlu mengetahui berapa kali masing-masing perubahan memperbesar atau memperkecil volume yang ditinggalkan oleh langkah sebelumnya.

Bayangkan kita memindahkan piston dari keadaan 1 ke keadaan 2 melalui tiga tahap khayal. Pertama kita ubah tekanan sambil menjaga suhu dan jumlah zat. Volume semula dikalikan $p_1/p_2$. Berikutnya kita ubah suhu pada tekanan baru, sehingga volume itu dikalikan $T_2/T_1$. Terakhir kita sesuaikan jumlah gas pada tekanan dan suhu akhir. Faktor pengalinya $n_2/n_1$. Ketiga faktor tidak bersatuan, sehingga

$$
V_2=V_1\frac{p_1}{p_2}\frac{T_2}{T_1}\frac{n_2}{n_1}.
$$

Kita dapat memeriksa letak setiap faktor dengan mengubah satu besaran saja. Bila hanya tekanan yang naik, volume harus turun. Bila hanya jumlah gas yang naik, volume harus bertambah. Urutan percobaan sebenarnya tidak perlu mengikuti tiga tahap khayal itu karena volume adalah variabel keadaan.

Untuk lembar praktikum tadi, ambil volume awal 10,0 L. Pada suhu dan jumlah zat semula, pelipatan tekanan menyisakan 5,00 L. Pada tekanan baru, kenaikan suhu mutlak sebesar 50% memperbesarnya menjadi 7,50 L. Ketika yang tinggal hanya empat perlima jumlah gas semula pada suhu dan tekanan akhir, volumenya pun menjadi empat perlima dari 7,50 L, yaitu 6,00 L. Ketiga perubahan ini bekerja atas **volume yang berbeda**. Itulah sebabnya kita mengalikan faktor-faktor perubahan dan tidak langsung menjumlahkan ketiga persentasenya.

Ada cara mengambil satu besaran yang tetap dari seluruh perubahan itu. Kalikan kedua ruas dengan $p_2$ untuk menghilangkan tekanan akhir di penyebut kanan. Setelah itu bagi kedua ruas dengan $n_2T_2$. Di ruas kanan tersisa semua besaran awal. Di ruas kiri kita mendapat susunan yang persis sama untuk keadaan akhir.

Jika semua besaran berindeks sama dikumpulkan pada sisi yang sama, diperoleh $p_1V_1/(n_1T_1)=p_2V_2/(n_2T_2)$. Asas Avogadro memungkinkan kita menggunakan nilai yang sama untuk berbagai jenis gas ideal. Kita menyebut nilai bersama itu **tetapan gas**, $R$.

::: {.inti}
**Persamaan gas ideal**

$$
pV=nRT. \qquad \text{(2.4)}
$$

Gas yang memenuhi hubungan ini secara tepat pada setiap keadaan dalam model disebut gas ideal. Gunakan tekanan absolut $p$, volume $V$, jumlah zat $n$ dalam mol, dan suhu mutlak $T$ dalam kelvin.
:::

Kita dapat membaca persamaan ini dari sisi alat ukur. Membagi kedua ruas dengan $V$ memberi $p=(n/V)RT$. Alat tekanan tidak bisa membedakan gas yang lebih panas dari gas yang jumlah mol per liternya lebih besar jika keduanya menghasilkan nilai $(n/V)T$ yang sama. Dengan mengukur suhu secara terpisah, kita dapat memperoleh $n/V$. Untuk mengetahui berapa mol yang tersimpan, barulah kita memerlukan ukuran ruangnya.

Perhatikan pula batas penalaran kita. Tiga perbandingan tadi memberi bentuk persamaan dan alasan mengapa satu tetapan cukup untuk semua gas ideal. Nilai angka tetapan itu tidak muncul dari perbandingan. Kita memerlukan skala yang menghubungkan mol dan kelvin dengan satuan tekanan serta volume yang kita gunakan.

### Mengapa nilai angka R dapat berbeda?

Dalam satuan SI, tekanan dikalikan volume mempunyai satuan $\mathrm{Pa\,m^3}=\mathrm{N\,m}=\mathrm{J}$. Joule (J) adalah satuan energi. Karena $R=pV/(nT)$, satuan SI untuk $R$ adalah J K⁻¹ mol⁻¹. Kita juga dapat mempertahankan liter jika mengubah satuan tekanan yang menyertainya.

Satu liter sama dengan $10^{-3}\ \mathrm{m^3}$. Karena 1 bar sama dengan $10^5\ \mathrm{Pa}$, maka 1 L bar sama dengan 100 J. Demikian pula, 1 L atm sama dengan 101,325 J dan 1 L kPa sama dengan 1 J. Membagi nilai SI $8{,}314462618\ldots$ dengan faktor konversi yang sesuai memberi pilihan berikut setelah pembulatan.

| Tekanan dan volume | Nilai $R$ yang dipakai dalam hitungan biasa |
|---|---|
| Pa dan m³ | 8,314 J K⁻¹ mol⁻¹ |
| kPa dan L | 8,314 L kPa K⁻¹ mol⁻¹ |
| bar dan L | 0,08314 L bar K⁻¹ mol⁻¹ |
| atm dan L | 0,08206 L atm K⁻¹ mol⁻¹ |

Coba baca kembali angka 6,00 L bar dari silinder pertama. Hasil kali itu setara dengan 600 J. Apakah ini berarti gas menyimpan energi 600 J? Satuan hanya memberi tahu kita bahwa hasil kali tekanan dan volume mempunyai dimensi energi. Untuk mengetahui energi dalam gas kita masih perlu memahami bagaimana molekul menyimpan energi. Bahkan untuk menghitung kerja selama piston bergerak, kita perlu mengetahui tekanan luar sepanjang perpindahannya. Satu angka $pV$ pada satu kedudukan piston belum memuat informasi tersebut.

Sekarang kita dapat menjelaskan mengapa kemiringan garis lurus pada Gambar 2.1 bergantung pada sampel dan suhunya. Dari $p=(nRT)(1/V)$ kita mengenali $C=nRT$. Pada Gambar 2.6, ikuti ketiga kurva pada volume yang sama. Gas yang lebih panas mempunyai tekanan lebih tinggi. Di panel kanan garis untuk suhu tertinggi juga paling curam.

![Gambar 2.6 Isoterm hitungan untuk 1 mol gas ideal pada 273, 373, dan 473 K. Setiap kurva kiri dan garis kanan dengan corak sama menyatakan suhu yang sama. Gradien di kanan adalah nRT.](fig/boyle.png){width=100%}

Untuk Gambar 2.3, susun persamaan menjadi $V=(nR/p)T$. Pada tekanan tetap, makin besar jumlah zat, makin besar gradien grafik volume terhadap suhu. Ini menjelaskan mengapa tiga garis itu dapat mempunyai kemiringan berbeda walaupun titik potongnya sama.

### Berapa liter untuk satu mol?

Pada label tabung gas tertulis volume yang akan diperoleh bila isinya dibawa ke keadaan standar. Di laboratorium lain, satu mol gas yang sama dilaporkan menempati ruang sedikit lebih besar. Sebelum memeriksa alat, lihat dahulu bagaimana kedua tempat itu menetapkan keadaan pembanding. Singkatan STP merujuk pada suhu dan tekanan standar. Sebagian tabel lama memakai satu atmosfer pada 0 °C, sedangkan konvensi dengan tekanan standar 1 bar memberi hasil lain pada suhu yang sama. Singkatan SATP menggunakan suhu lingkungan acuan 25 °C dan tekanan 1 bar.

Membagi kedua ruas persamaan (2.4) dengan $np$ memberi volume molar $V_\mathrm{m}=V/n=RT/p$. Untuk membandingkan dua tabel, periksa suhu dan tekanan yang tertulis di atasnya. Tabel berikut dihitung dengan nilai $R$ sebelum pembulatan agar perbedaan kecil pada angka terakhir dapat ditelusuri.

| Kondisi pembanding | $T$ (K) | $p$ | $V_\mathrm{m}$ (L mol⁻¹) |
|---|---:|---:|---:|
| STP dengan konvensi lama | 273,15 | 1 atm | 22,414 |
| Suhu yang sama pada tekanan standar buku ini | 273,15 | 1 bar | 22,711 |
| Suhu dan tekanan ambien standar (SATP) | 298,15 | 1 bar | 24,790 |

Baris kedua memberi volume lebih besar daripada baris pertama karena tekanannya lebih rendah. Di antara baris kedua dan ketiga, tekanan sama. Kenaikan volume di sini berasal dari kenaikan suhu. Itulah sebabnya memilih angka 22,414 L mol⁻¹ untuk semua soal satu mol gas akan menimbulkan kekeliruan.

::: {.contoh}
**Contoh 2.7 · Berapa mol gas di dalam tabung?**

Sebuah tabung 10,0 L berisi oksigen pada tekanan absolut 2,00 atm dan suhu 25 °C. Berapa mol dan berapa gram oksigen di dalamnya? Gunakan model ideal dan massa molar oksigen 32,00 g mol⁻¹.

**Perkiraan.** Pada suhu kamar dan sekitar satu atmosfer, satu mol menempati sekitar 25 L. Pada dua atmosfer, satu mol hanya memerlukan sekitar separuh ruang itu. Jadi 10 L seharusnya berisi sedikit kurang dari satu mol.

**Rencana.** Pilih $R$ dalam L atm K⁻¹ mol⁻¹ agar liter dan atmosfer langsung saling menghapus. Setelah jumlah mol diketahui, kalikan dengan massa per mol.

**Penyelesaian.** Suhu gas adalah 298,15 K sebelum pembulatan. Dengan membagi persamaan (2.4) oleh $RT$ kita memperoleh

$$
\begin{aligned}
n&=\frac{(2{,}00\ \mathrm{atm})(10{,}0\ \mathrm{L})}
{(0{,}08206\ \mathrm{L\,atm\,K^{-1}\,mol^{-1}})(298{,}15\ \mathrm{K})}\\
&\approx0{,}817\ \mathrm{mol},\\
m&\approx(0{,}817455\ \mathrm{mol})(32{,}00\ \mathrm{g\,mol^{-1}})
\approx26{,}2\ \mathrm{g}.
\end{aligned}
$$

**Memahami hasil.** Hasilnya sedikit di bawah satu mol, sesuai dengan perkiraan. Sebagai pemeriksaan dengan satuan lain, gunakan $202\,650\ \mathrm{Pa}$ dan $0{,}0100\ \mathrm{m^3}$ dengan $R=8{,}314\ \mathrm{J\,K^{-1}\,mol^{-1}}$. Hasilnya 0,8175 mol. Kedua jalan berbeda kurang dari 0,01% karena kedua nilai $R$ dibulatkan secara terpisah.

Seandainya angka 25 langsung dimasukkan sebagai suhu, kita memperoleh 9,75 mol, hampir dua belas kali hasil yang benar. Satuan pada kertas tampak tetap rapi, sehingga kekeliruan itu mudah lolos. Perkiraan ruang per mol yang kita buat di awal segera memperlihatkannya, sebab sepuluh mol pada keadaan ini memerlukan lebih dari 120 L.
:::

::: {.terapan}
**Terapan · Dari massa padatan ke volume gas**

Dalam perhitungan hasil reaksi, neraca memberi massa pereaksi dan wadah memberi volume gas. Kita memerlukan dua hubungan untuk berpindah dari satu alat ke alat lainnya. Persamaan reaksi menghubungkan jumlah mol pereaksi dengan jumlah mol gas. Persamaan keadaan menghubungkan jumlah mol gas itu dengan volume pada suhu dan tekanan saat volume dilaporkan.
:::

::: {.contoh}
**Contoh 2.8 · Volume nitrogen untuk kantong udara**

Sebagai model stoikiometri kantong udara, tinjau penguraian natrium azida padat menurut persamaan sederhana

$$
2\,\mathrm{NaN_3}(s)\longrightarrow2\,\mathrm{Na}(s)+3\,\mathrm{N_2}(g).
$$

Berapa volume nitrogen dari 65,0 g NaN₃ jika penguraian sempurna dan gas diukur pada 25 °C serta 1,00 atm? Gunakan $M(\mathrm{NaN_3})=65{,}01\ \mathrm{g\,mol^{-1}}$. Lambang $(s)$ menandai padatan.

**Perkiraan.** Massa awal hampir setara dengan satu mol padatan. Dua mol padatan menghasilkan tiga mol nitrogen, sehingga kita mengharapkan sekitar satu setengah mol gas, atau sedikit kurang dari 40 L pada kondisi tersebut.

**Rencana.** Hanya nitrogen dalam persamaan itu yang berupa gas. Kita perlu mengubah mol padatan menjadi mol nitrogen sebelum memakai persamaan gas ideal.

**Penyelesaian.** Dengan menyimpan angka tambahan,

$$
\begin{aligned}
n(\mathrm{NaN_3})&=\frac{65{,}0\ \mathrm{g}}{65{,}01\ \mathrm{g\,mol^{-1}}}
\approx0{,}999846\ \mathrm{mol},\\
n(\mathrm{N_2})&=\frac{3}{2}\,n(\mathrm{NaN_3})\approx1{,}49977\ \mathrm{mol},\\
V&\approx\frac{(1{,}49977\ \mathrm{mol})(0{,}08206\ \mathrm{L\,atm\,K^{-1}\,mol^{-1}})(298{,}15\ \mathrm{K})}{1{,}00\ \mathrm{atm}}\\
&\approx36{,}7\ \mathrm{L}.
\end{aligned}
$$

**Memahami hasil.** Hampir satu mol padatan memberikan hampir 37 L nitrogen pada kondisi pelaporan. Hasil ini menyatakan volume akhir gas yang sudah mencapai 25 °C. Persamaan reaksi saja tidak memberi tahu kita suhu sesaat, kecepatan pengembangan, atau tekanan di dalam kantong nyata.
:::

### Membandingkan dua keadaan dengan jumlah gas tetap

Jika jumlah mol gas tetap selama proses, $nR$ sama pada kedua keadaan. Karena itu kita dapat menulis

$$
\frac{p_1V_1}{T_1}=\frac{p_2V_2}{T_2}. \qquad \text{(2.5)}
$$

Bentuk ini praktis karena satuan tekanan dan volume dapat dipertahankan selama konsisten pada kedua ruas. Suhu tetap dinyatakan dalam kelvin. Jika volume juga tetap, kedua volume saling menghapus dan yang tersisa adalah hubungan termometer gas pada subbab 1.4.

::: {.contoh}
**Contoh 2.9 · Tekanan ban setelah perjalanan**

Pada 25 °C, pengukur ban menunjukkan 220 kPa. Tekanan udara luar tetap 101,3 kPa. Setelah perjalanan, suhu gas dalam ban mencapai 50 °C. Jika volume dan jumlah gas tetap, berapa bacaan pengukur menurut model ideal?

**Perkiraan.** Suhu naik 25 K dari sekitar 300 K, atau sekitar 8%. Tekanan absolut awal sekitar 320 kPa sehingga kenaikannya seharusnya sekitar 26 kPa.

**Rencana.** Alat membaca tekanan ukur. Kita tambahkan tekanan udara, gunakan perbandingan suhu mutlak, lalu kurangi lagi dengan tekanan udara untuk meramalkan bacaan alat.

**Penyelesaian.** Tekanan absolut mula-mula adalah $220\ \mathrm{kPa}+101{,}3\ \mathrm{kPa}=321{,}3\ \mathrm{kPa}$ sebelum pembulatan.

$$
\begin{aligned}
p_2&=(321{,}3\ \mathrm{kPa})\frac{323{,}15\ \mathrm{K}}{298{,}15\ \mathrm{K}}
\approx348{,}24\ \mathrm{kPa},\\
p_{\text{ukur},2}&\approx348{,}24\ \mathrm{kPa}-101{,}3\ \mathrm{kPa}
\approx247\ \mathrm{kPa}.
\end{aligned}
$$

**Memahami hasil.** Kenaikan sekitar 27 kPa sama untuk kedua acuan. Terhadap 220 kPa kenaikannya sekitar 12,2%, sedangkan terhadap 321,3 kPa kenaikannya sekitar 8,4%. Hanya persentase kedua yang sama dengan kenaikan relatif suhu mutlak. Karena pemanasan selama perjalanan mengubah bacaan, tekanan anjuran kendaraan untuk ban dingin perlu dibandingkan dengan bacaan saat ban dingin.
:::

::: {.otak}
**Otak-atik · Jika ban ikut mengembang**

Misalkan volume akhir 2,0% lebih besar, dengan suhu akhir dan jumlah gas seperti pada Contoh 2.9. Sebelum menghitung, putuskan apakah alat akan membaca lebih atau kurang dari 247 kPa.

Pada suhu akhir yang sama, ruang tambahan menurunkan tekanan. Dari persamaan (2.5), hasil tekanan absolut sebelumnya perlu dikalikan dengan $V_1/V_2=1/1{,}020$. Tekanan ukur menjadi

$$
p_{\text{ukur},2}\approx\frac{348{,}24\ \mathrm{kPa}}{1{,}020}-101{,}3\ \mathrm{kPa}
\approx240{,}1\ \mathrm{kPa}.
$$

Dengan hasil ini sebagai acuan ilustratif, anggapan volume tetap memberi bacaan sekitar 2,84% terlalu tinggi. Seperti pada awal contoh, kita baru beralih ke tekanan ukur setelah pengaruh volume diperhitungkan.
:::

Model ideal umumnya lebih baik untuk gas bertekanan rendah pada suhu yang cukup jauh dari pengembunan. Pada keadaan itu partikel rata-rata berjauhan sehingga ruang yang ditempatinya dan tarikan antarmolekul kurang berpengaruh. Pada tekanan tinggi atau dekat pengembunan, kita perlu menguji kembali pendekatan ini. Untuk menyatakan galat model pada gas tertentu, kita memerlukan data pembanding pada suhu dan tekanan yang sama.

::: {.dalam}
**Lebih dalam · Seberapa dekat volume molar gas nyata dengan hasil hitungan?**

Pada 0 °C dan 1 atm, Tabel 9.3 dalam bahan kuliah *Topic 3E* dari Texas A&M University mencantumkan volume molar helium 22,427 L mol⁻¹ dan argon 22,369 L mol⁻¹. Untuk keduanya, persamaan gas ideal memberi 22,414 L mol⁻¹. Berbeda dari data silinder yang kita buat untuk latihan, dua angka pembanding ini berasal dari tabel sifat gas nyata.

Untuk helium, prediksi sedikit terlalu rendah. Besar galat relatifnya adalah

$$
\frac{22{,}427\ \mathrm{L\,mol^{-1}}-22{,}414\ \mathrm{L\,mol^{-1}}}
{22{,}427\ \mathrm{L\,mol^{-1}}}\times100\%\approx0{,}058\%.
$$

Untuk argon, prediksi justru terlalu tinggi. Dengan volume molar argon sebagai penyebut, besar galatnya sekitar 0,20%. Jika kita hanya memerlukan galat di bawah 1%, model memenuhi kebutuhan untuk kedua gas pada keadaan ini. Jika batasnya 0,10%, hasil untuk argon sudah melampauinya. Kita perlu menyebutkan gas, keadaan, dan ketelitian yang dibutuhkan sebelum memutuskan apakah model memadai.
:::

### Memilih dua langkah ketika tiga besaran berubah

Sebuah sampel gas ideal menempati 2,00 L pada 300 K dan tekanan absolut 1,00 bar. Sesudah dipanaskan dan dimampatkan, suhunya menjadi 450 K dan tekanannya 2,00 bar. Kita ingin menaksir kedudukan akhir piston. Pemanasan cenderung memperbesar volume jika tekanan dipertahankan, sedangkan peningkatan tekanan cenderung memperkecilnya jika suhu dipertahankan. Supaya bisa membandingkan kedua pengaruh itu, kita bayangkan satu perubahan setiap kali.

Mula-mula biarkan piston bergerak pada tekanan 1,00 bar selama suhu naik dari 300 ke 450 K. Suhu mutlak naik dengan faktor 1,50 sehingga volume mencapai 3,00 L. Sekarang pertahankan suhu 450 K dan gandakan tekanan. Volume tinggal separuh dari 3,00 L, yaitu 1,50 L.

Kita dapat memeriksa hasil itu dengan membalik urutan kedua langkah. Jika tekanan digandakan dahulu pada 300 K, volume sementara tinggal 1,00 L. Pemanasan berikutnya pada 2,00 bar mengembangkannya dengan faktor 1,50. Kedua jalan mencapai volume akhir yang sama walaupun salah satunya sempat melewati 3,00 L dan yang lain melalui 1,00 L.

Pada perhitungan yang langsung memakai persamaan gas, kedua langkah tadi tersembunyi dalam satu hasil kali. Suhu akhir ditempatkan di atas agar pemanasan memberi faktor lebih dari satu, sedangkan tekanan akhir ditempatkan di bawah agar pemampatan memberi faktor kurang dari satu. Itulah cara kita bisa menyusun kembali perbandingan saat lupa urutan indeksnya. Kedua jalan memberi volume akhir yang sama karena volume adalah fungsi keadaan, seperti yang kita kenal di Bab 1. Kerja yang dilakukan piston tidak demikian. Untuk menghitungnya kita memerlukan riwayat tekanan dan perpindahan sepanjang masing-masing jalan.

### Membuka kembali catatan ketiga

Dalam catatan awal kita hanya punya satu angka yang menyimpang. Pada pengulangan berikut, pengamat merekam tekanan absolut dan suhu gas secara bersamaan sejak piston dikunci pada 1,50 L. Sensor suhu dalam ilustrasi ini dianggap merespons cukup cepat dan mewakili gas yang suhunya hampir seragam. Perhatikan bahwa kolom tekanan dan suhu berasal dari dua alat yang berbeda.

| Waktu setelah penguncian (s) | Suhu gas (K) | Tekanan absolut (bar) |
|---:|---:|---:|
| 0 | 315 | 4,20 |
| 15 | 309 | 4,13 |
| 30 | 305 | 4,06 |
| 60 | 301 | 4,02 |
| 120 | 300 | 4,00 |

Sekilas, turunnya tekanan dari 4,20 ke 4,00 bar mengingatkan kita pada dugaan kebocoran di Bab 1. Di sini kita perlu memisahkan dua pengaruh. Pendinginan mengurangi tekanan pada jumlah gas tetap. Gas yang keluar juga mengurangi tekanan pada suhu tetap. Karena keduanya menggeser jarum ke arah yang sama, arah gerak jarum saja tidak dapat membedakannya.

::: {.contoh}
**Contoh 2.10 · Membandingkan kelima bacaan pada satu suhu**

Jika pada setiap saat kita dapat mengembalikan gas yang masih ada ke 300 K sambil mempertahankan volumenya, berapa tekanan yang akan terbaca? Gunakan hasilnya untuk menilai apakah kita perlu mengandaikan kehilangan gas selama dua menit itu.

**Perkiraan.** Ketika suhu turun dari 315 ke 300 K, suhu mutlak berkurang sekitar 5% dari nilai pertamanya. Penurunan tekanan juga sekitar 5%. Jadi ada kemungkinan bahwa pendinginan saja sudah cukup untuk menjelaskan pola utama.

**Rencana.** Ambil satu baris dahulu. Kita membandingkan gas pada saat tersebut dengan gas yang sama dalam keadaan khayal pada 300 K. Jumlah zat pada **dua keadaan yang kita pasangkan** sama. Kita belum menganggap bahwa jumlah zat dari baris pertama sampai terakhir tetap. Justru itulah yang ingin kita periksa.

**Penyelesaian.** Untuk setiap baris, perbandingan suhu pada volume tetap memberi tekanan setara pada 300 K. Kita tulis $p_{300}=p(300\ \mathrm K/T)$. Pada detik ke-15 misalnya, gas perlu didinginkan sehingga faktor pengali lebih kecil daripada satu. Kedua satuan kelvin habis dibagi.

$$
p_{300}=(4{,}13\ \mathrm{bar})\frac{300\ \mathrm K}{309\ \mathrm K}
=4{,}0097\ldots\ \mathrm{bar}.
$$

Berturut-turut kita memperoleh 4,00, 4,01, 3,99, 4,01 dan 4,00 bar setelah pembulatan. Dalam Gambar 2.7, kedua deret memakai skala tekanan yang sama. Bandingkan jarak titik pertama dan terakhir pada setiap deret.

![Gambar 2.7 Rekaman ilustratif dan tekanan yang dihitung untuk 300 K. Kotak kosong menyatakan hasil perhitungan. Garis hanya menghubungkan waktu pencatatan. Pada 120 s kedua tanda berimpit.](fig/ulang.png){width=95%}

**Memahami hasil.** Dengan menganggap waktu, suhu dan volume diketahui tepat, batas simpangan tekanan ±0,03 bar ikut dikalikan dengan $300\ \mathrm K/T$. Besarnya masih sekitar 0,03 bar. Seluruh hasil setara cocok dengan 4,00 bar dalam batas ini. Kita dapat menjelaskan pengulangan tersebut dengan pendinginan tanpa harus mengandaikan kebocoran. Kebocoran kecil yang pengaruhnya masih tertutup simpangan alat tetap mungkin terjadi.
:::

Andaikan setelah suhu stabil pada 300 K tekanan justru terus turun hingga 3,80 bar. Pada suhu dan volume yang sama, tekanan sebanding dengan jumlah mol, sehingga $3{,}80/4{,}00=0{,}950$ akan menunjukkan jumlah gas sekitar 5% lebih kecil jika model dan alat tetap andal. Kita dapat menguji dugaan kehilangan gas dengan neraca, seperti di Bab 1. Untuk memilih neraca yang memadai, kita perlu tahu berapa gram yang diwakili oleh penurunan jumlah mol sebesar itu.

::: {.kuis}
**Kuis cepat 2.4** Dalam silinder tertutup, suhu mutlak gas ideal naik dua kali lipat dan volumenya juga naik dua kali lipat. Apa yang terjadi pada tekanan absolut jika jumlah zat tetap? Periksa hasilmu dengan persamaan (2.5).
:::
