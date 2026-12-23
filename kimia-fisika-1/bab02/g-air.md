## 2.7 Gas yang dikumpulkan di atas air

Bayangkan sebuah gelas ukur yang mula-mula penuh air dibalik dengan mulutnya tetap terendam. Ketika gelembung oksigen masuk, permukaan air di dalam gelas turun. Kita dapat membaca volume ruang gas dari skala gelas. Ada dua hal yang belum kita ketahui dari volume itu. Berapa tekanan di dalam gelas, dan berapa bagiannya yang berasal dari oksigen?

Perhatikan dahulu permukaan air di dalam dan di luar gelas. Jika keduanya sama tinggi dan air diam, tekanan total gas di dalam sama dengan tekanan udara luar. Bila permukaan di dalam lebih tinggi, udara luar menahan kolom air tambahan. Seperti pada manometer, tekanan gas di dalam lebih rendah daripada tekanan udara luar. Jika permukaan di dalam lebih rendah, tanda koreksinya berbalik.

![Gambar 2.10 Tiga posisi air dalam gelas terbalik. Bandingkan tinggi permukaan di dalam dengan permukaan luar. Garis putus-putus memindahkan tinggi permukaan dalam ke sebelah kanan agar selisihnya terlihat. Sketsa untuk air diam dengan pengaruh kapiler diabaikan.](fig/gas-basah.png){width=100%}

Pada panel tengah, bayangkan bergerak dari permukaan dalam ke bawah sejauh $h$. Tekanan air bertambah sebesar $ρgh$. Sesampainya di ketinggian permukaan luar, tekanannya harus sama dengan tekanan udara karena air di kedua sisi terhubung dan diam. Jadi tekanan gas di bagian atas kolom tadi lebih kecil daripada tekanan udara. Pada panel kanan, kita justru turun dari permukaan luar untuk mencapai tinggi permukaan dalam. Itulah asal tanda tambah pada panel tersebut.

Satuan pada beda tinggi ini mudah mengecoh. Angka 100 mm pada penggaris di samping gelas menyatakan panjang kolom **air**. Angka 100 mmHg pada barometer menyatakan tekanan yang setara dengan kolom **raksa**. Karena massa jenisnya berbeda, kedua angka itu belum dapat digunakan dalam satu pengurangan. Kita dapat mengubah tinggi air dalam meter menjadi pascal melalui $\rho gh$, lalu menyamakan satuannya dengan tekanan barometer.

Setelah mengetahui tekanan total, kita masih perlu memperhatikan apa yang mengisi ruang di atas permukaan air. Sebagian molekul air meninggalkan cairan dan sebagian kembali. Jika masih ada air cair murni dan tercapai kesetimbangan pada suhu tetap, tekanan parsial uap air mencapai **tekanan uap jenuh** pada suhu itu. Kita gunakan lambang $p_\text{uap}$ untuk nilai tersebut.

Jika semula tidak ada udara yang terperangkap, ruang gas hanya berisi oksigen dan uap air. Dalam pendekatan campuran ideal, tekanan keduanya menjumlah menjadi tekanan total. Dengan menuliskan tekanan parsial gas yang ingin ditentukan sebagai $p_\text{kering}$, kita peroleh

$$
p_\text{kering}=p_\text{total}-p_\text{uap},\qquad
n_\text{gas}=\frac{p_\text{kering}V}{RT}. \qquad \text{(2.10)}
$$

Istilah “kering” di sini menunjuk bagian tekanan setelah kontribusi uap air dikeluarkan dari hitungan. Volume $V$ tetap seluruh ruang gas karena kedua jenis molekul menempati ruang yang sama.

::: {.contoh}
**Contoh 2.17 · Massa oksigen di dalam gelas ukur**

Oksigen hasil penguraian kalium klorat, KClO₃, ditampung di atas air pada 25 °C. Anggap ruang gas hanya mengandung oksigen dan uap air. Permukaan air di dalam dan di luar sama tinggi. Volume ruang gas 250 mL dan barometer menunjukkan 755 mmHg. Gas jenuh dengan uap air yang tekanan jenuhnya 23,76 mmHg pada suhu ini. Berapa massa oksigen di ruang gas? Gunakan massa molar O₂ sebesar 32,00 g mol⁻¹ dan baca volume sampai 1 mL.

**Perkiraan.** Pada suhu kamar dan tekanan hampir satu atmosfer, 250 mL adalah sekitar seperseratus volume satu mol. Massanya seharusnya dekat dengan 0,32 g. Karena sebagian tekanan berasal dari uap air, hasilnya akan sedikit lebih kecil.

**Rencana.** Gunakan kesamaan tinggi permukaan untuk menentukan tekanan total. Kurangi tekanan uap sebelum mengubah mmHg ke pascal. Gunakan volume dalam meter kubik agar $pV$ bersatuan joule.

**Penyelesaian.** Dengan angka tambahan untuk langkah berikutnya,

$$
\begin{aligned}
p_{\mathrm{O_2}}&=755\ \mathrm{mmHg}-23{,}76\ \mathrm{mmHg}=731{,}24\ \mathrm{mmHg},\\
p_{\mathrm{O_2}}&\approx731{,}24\ \mathrm{mmHg}\times\frac{133{,}3224\ \mathrm{Pa}}{1\ \mathrm{mmHg}}
\approx97\,491\ \mathrm{Pa}.
\end{aligned}
$$

Volume 250 mL sama dengan $2{,}50\times10^{-4}\ \mathrm{m^3}$. Dengan suhu 298,15 K, kita peroleh

$$
\begin{aligned}
n_{\mathrm{O_2}}&\approx
\frac{(97\,491\ \mathrm{Pa})(2{,}50\times10^{-4}\ \mathrm{m^3})}
{(8{,}314\ \mathrm{J\,K^{-1}\,mol^{-1}})(298{,}15\ \mathrm{K})}
\approx9{,}83\times10^{-3}\ \mathrm{mol},\\
m_{\mathrm{O_2}}&\approx(9{,}8324\times10^{-3}\ \mathrm{mol})(32{,}00\ \mathrm{g\,mol^{-1}})
\approx0{,}315\ \mathrm{g}.
\end{aligned}
$$

**Memahami hasil.** Jika seluruh tekanan kita anggap berasal dari oksigen, massa hitungan menjadi sekitar 0,325 g. Pada volume dan suhu tetap, massa gas tertentu sebanding dengan tekanannya. Jadi kita dapat menghitung besar galat tanpa mengulangi seluruh penyelesaian. Kita bandingkan kelebihan tekanan dengan tekanan oksigen yang benar dalam model,

$$
\frac{p_\text{total}-p_{\mathrm{O_2}}}{p_{\mathrm{O_2}}}\times100\%
=\frac{23{,}76\ \mathrm{mmHg}}{731{,}24\ \mathrm{mmHg}}\times100\%
\approx3{,}25\%.
$$

Membagi dengan tekanan total akan memberi persentase tekanan yang disumbangkan uap air, yang menjawab pertanyaan berbeda.
:::

::: {.contoh}
**Contoh 2.18 · Dua koreksi yang hampir saling meniadakan**

Sebuah tabung terbalik berisi gas X dan uap air jenuh pada 25 °C. Permukaan air di dalamnya 0,300 m lebih rendah daripada di luar. Barometer menunjukkan 100,00 kPa. Gunakan massa jenis air 997 kg m⁻³, $g=9{,}81$ m s⁻² dan tekanan uap air 3,17 kPa. Berapa tekanan parsial X?

**Perkiraan.** Kolom air setinggi tiga persepuluh meter memberi sekitar $1\,000\times10\times0{,}3=3\,000$ Pa. Gas di dalam tabung mampu menekan air ke bawah sehingga tekanan totalnya sekitar 3 kPa di atas tekanan udara. Uap air menyumbang sedikit lebih dari 3 kPa. Tekanan X semestinya dekat dengan bacaan barometer.

**Penyelesaian.** Kita turun dari permukaan luar sampai sejajar dengan permukaan dalam. Tekanan bertambah sebesar $\rho gh$. Hasil perkalian kg m⁻³, m s⁻² dan m adalah kg m⁻¹ s⁻² atau pascal. Bagi dengan seribu untuk menyatakannya dalam kPa.

$$
\begin{aligned}
\rho gh&=(997)(9{,}81)(0{,}300)\ \mathrm{Pa}\approx2{,}934\ \mathrm{kPa},\\
p_\mathrm{total}&\approx100{,}00+2{,}934=102{,}934\ \mathrm{kPa},\\
p_\mathrm{X}&\approx102{,}934-3{,}17=99{,}764\ \mathrm{kPa}.
\end{aligned}
$$

Dengan pembulatan akhir kita memperoleh 99,76 kPa. Pada Gambar 2.11, ikuti dahulu panah yang bergerak ke kanan dari pembacaan barometer. Hanya setelah mencapai tekanan total di dalam tabung kita dapat mengambil bagian yang disumbangkan oleh gas X.

![Gambar 2.11 Tekanan absolut dalam Contoh 2.18. Panah pertama menunjukkan koreksi beda tinggi. Panah kedua memisahkan sumbangan uap air. Sumbu diperbesar di sekitar 100 kPa agar selisih kecil terlihat.](fig/dua-koreksi.png){width=97%}

**Memahami hasil.** Langsung memakai 100,00 kPa membuat jumlah mol X sekitar 0,24% terlalu tinggi. Kedekatan itu kebetulan saja. Jika permukaan di dalam berada 0,300 m **lebih tinggi**, kedua koreksi sama-sama mengurangi angka barometer dan kita memperoleh $100{,}00-2{,}934-3{,}17\approx93{,}90$ kPa. Mengabaikan keduanya sekarang memberi hasil sekitar 6,5% terlalu tinggi.
:::

::: {.dalam}
**Lebih dalam · Apa yang sebenarnya diperoleh dari penampungan gas?**

Andaikan ada gelembung udara tertinggal di dalam gelas sebelum oksigen masuk. Sesudah koreksi uap air, kita memperoleh jumlah semua gas kering, termasuk udara awal. Jika ingin menentukan oksigen yang baru masuk, kita perlu mengurangi jumlah mol gas kering awal. Mengurangi dua volume secara langsung hanya sah bila keduanya dibandingkan pada suhu dan tekanan gas kering yang sama.

Sebaliknya, sebagian oksigen hasil reaksi mungkin larut dalam air. Massa di ruang gas kemudian lebih kecil daripada seluruh massa oksigen yang dihasilkan. Untuk mengetahui selisihnya kita memerlukan data tambahan tentang gas terlarut. Jika campuran belum jenuh dengan uap air, mengurangkan tekanan jenuh penuh juga membuat hasil terlalu rendah. Ketiga persoalan ini tidak dapat diselesaikan hanya dengan membaca skala volume lebih teliti.
:::

::: {.otak}
**Otak-atik · Lebih berat mana, udara kering atau udara lembap?**

Kita baru saja mengurangkan sumbangan uap air dari tekanan total. Sekarang gunakan pembagian tekanan yang sama untuk satu liter udara pada 25 °C dan 1,00 atm. Udara lembap berisi air, jadi mudah untuk menduga bahwa satu liternya lebih berat. Tentukan dugaanmu sebelum melanjutkan.

Pada suhu dan tekanan total yang sama, satu liter gas ideal berisi jumlah mol yang sama, apa pun campurannya. Uap air yang masuk karena itu menggantikan sebagian molekul udara. Massa molar air 18,02 g mol⁻¹, sedangkan rata-rata udara kering 28,97 g mol⁻¹. Bila udara jenuh dengan uap air bertekanan 3,17 kPa, fraksi mol airnya $3{,}17/101{,}325=0{,}0313$ dan massa molar rata-ratanya

$$
M=(0{,}9687)(28{,}97\ \mathrm{g\,mol^{-1}})+(0{,}0313)(18{,}02\ \mathrm{g\,mol^{-1}})\approx28{,}63\ \mathrm{g\,mol^{-1}}.
$$

Menurut persamaan (2.6), massa jenisnya sekitar 1,170 g L⁻¹, sedangkan udara kering 1,184 g L⁻¹. Udara lembap lebih ringan sekitar 1,2%.

Dugaan awal akan benar untuk keadaan lain. Bila uap yang sama dimasukkan ke dalam botol tertutup yang sudah berisi udara, tidak ada udara yang keluar. Massa isinya bertambah dan tekanan totalnya ikut naik. Sebelum menjawab, periksa dahulu apakah yang dijaga tetap adalah tekanan total atau jumlah udara di dalam ruang.
:::

### Berapa banyak oksigen yang benar-benar terbentuk?

Dalam Contoh 2.17 kita menganggap bahwa mula-mula tidak ada udara yang terperangkap. Bayangkan percobaan yang sama diulang, tetapi sebelum pengumpulan dimulai sudah ada gelembung udara. Seseorang mencatat volumenya 12,0 mL. Sesudah pengumpulan, ruang gas kembali terbaca 250 mL. Kali ini ada dua hal yang hendak kita bedakan, yaitu jumlah seluruh gas kering di akhir percobaan dan jumlah gas kering yang ditambahkan oleh reaksi.

Anggap kedua volume dibaca pada 25 °C, permukaan air sudah disamakan pada kedua pembacaan, dan tekanan udara tetap 755 mmHg. Gas mula-mula maupun gas akhir sudah jenuh dengan uap air. Dengan demikian, tekanan bagian kering pada kedua keadaan sama, yaitu $755-23{,}76=731{,}24$ mmHg sebelum pembulatan. Jika gas awal tetap berada di dalam alat dan kita mengabaikan pelarutan serta kebocoran, jumlah mol awal boleh dikurangkan dari jumlah mol akhir.

Mengapa di sini cukup mengurangkan kedua volume? Dalam persamaan (2.10) faktor yang mengubah volume menjadi mol, $p_\text{kering}/(RT)$, bernilai sama pada kedua pembacaan. Kita bisa mengeluarkannya dari tanda kurung. Selisih volume yang mewakili oksigen tambahan adalah 238 mL. Maka massa oksigen yang berasal dari reaksi tinggal $238/250=0{,}952$ kali massa yang kita hitung jika semua gas kering dianggap hasil reaksi. Sekitar 4,8% dari jumlah mol gas kering akhir sudah berada di sana sejak awal.

Udara yang terperangkap sendiri mengandung oksigen. Saat mengurangkan seluruh udara awal, kita juga mengurangkan oksigen yang memang sudah ada sebelum reaksi. Itulah keputusan yang tepat jika kita hendak mengukur **oksigen yang dihasilkan**. Jika yang diperlukan adalah **seluruh oksigen yang berada di dalam alat pada akhir percobaan**, kita masih harus mengetahui kandungan oksigen dalam udara awal.

Jika suhu atau tinggi permukaan air berbeda antara pembacaan pertama dan terakhir, kita kembali ke langkah yang lebih umum. Tentukan tekanan bagian kering pada setiap keadaan, ubah masing-masing volume menjadi mol pada suhunya sendiri, baru kurangkan. Kedua volume boleh langsung dikurangkan hanya bila suhu dan tekanan gas keringnya sama pada kedua pembacaan.

::: {.contoh}
**Contoh 2.19 · Ketika dua volume dibaca pada suhu berbeda**

Kita mengikuti gas kering yang masuk ke sebuah tabung berisi sedikit udara lembap. Pada awal dan akhir percobaan kita menyamakan tinggi air, memastikan gas jenuh dengan uap air dan mencatat tekanan udara. Gas kering awal tetap berada di tabung. Hanya gas X yang ditambahkan, tanpa pelarutan atau reaksi. Berapa milimol X yang masuk?

| Keadaan | Volume (mL) | Suhu (°C) | Barometer (kPa) | Tekanan uap air (kPa) |
|---|---:|---:|---:|---:|
| Awal | 50,0 | 20,0 | 100,34 | 2,34 |
| Akhir | 250,0 | 25,0 | 100,17 | 3,17 |

**Perkiraan.** Pada suhu kamar dan tekanan sekitar 100 kPa, satu milimol gas menempati kira-kira 25 mL. Kenaikan volume 200 mL memberi perkiraan awal sekitar 8 mmol.

**Rencana.** Setiap liter pada pengukuran awal memuat lebih banyak partikel gas kering karena suhunya lebih rendah dan tekanan bagian keringnya lebih tinggi. Kita hitung dahulu jumlah gas kering pada masing-masing baris. Pengurangan itu baru kita lakukan ketika kedua hasil sudah menyatakan banyaknya partikel.

**Penyelesaian.** Setelah mengeluarkan kontribusi uap air dari tekanan, kita mendapat 98,00 dan 97,00 kPa. Dengan $R=8{,}314$ L kPa mol⁻¹ K⁻¹ kita gunakan volume dalam liter dan suhu dalam kelvin. Angka sementara dipertahankan agar pembulatan tidak mengubah selisih.

$$
\begin{aligned}
n_1&=\frac{98{,}00\times0{,}0500}{8{,}314\times293{,}15}\ \mathrm{mol}\approx2{,}0105\ \mathrm{mmol},\\
n_2&=\frac{97{,}00\times0{,}2500}{8{,}314\times298{,}15}\ \mathrm{mol}\approx9{,}7829\ \mathrm{mmol},\\
n_\mathrm{X}&=n_2-n_1\approx7{,}77\ \mathrm{mmol}.
\end{aligned}
$$

**Memahami hasil.** Seandainya kita mengurangkan kedua volume lebih dahulu lalu memakai keadaan akhir, hasilnya 7,83 mmol, kira-kira 0,69% terlalu tinggi sebelum pembulatan. Kita bisa melihat asal kelebihan itu tanpa menghitung mol lagi. Jika udara kering awal dibawa sendiri ke suhu dan tekanan kering akhir, volumenya berubah menjadi $50{,}0(98/97)(298{,}15/293{,}15)\approx51{,}4$ mL. Udara yang sejak awal sudah ada ikut menyumbang sekitar 1,4 mL pada pertambahan volume tersebut.
:::

::: {.kuis}
**Kuis cepat 2.7** Pada Contoh 2.17, misalkan permukaan air di dalam gelas lebih tinggi dan beda tinggi air itu setara dengan tekanan 20 mmHg. Barometer dan suhu tetap. Berapa tekanan total dan tekanan parsial oksigen sekarang? Jelaskan mengapa kedua pengurangan dalam hitunganmu mempunyai alasan yang berbeda.
:::

## Menuju bab berikutnya

Sekarang kita dapat mengembalikan buku catatan kepada dua mahasiswa di depan silinder. Pada 1,00 L, angka yang perlu mereka tulis adalah 5,00 bar terhadap udara dan 6,00 bar terhadap vakum. Pada 1,20 L, ramalannya 4,00 dan 5,00 bar. Pada 1,50 L, kedua dugaan awal kita memberi tekanan absolut 4,50 dan 4,00 bar. Pencatatan ulang memperlihatkan mengapa kita perlu menambahkan waktu dan suhu di samping angka tekanan.

> Pada pengulangan dengan volume terkunci 1,50 L, tekanan absolut turun dari 4,20 bar pada 315 K menjadi 4,00 bar pada 300 K. Setelah disetarakan ke 300 K, kelima bacaan sesuai dengan 4,00 bar dalam batas simpangan yang dipakai. Catatan awal tidak memuat suhu gas saat pembacaan ketiga, sehingga penyebab selisih pada percobaan pertama belum dapat dipastikan.

Ada kemajuan penting di sini. Kita sudah dapat menunjukkan bahwa pemanasan sesaat **cukup** untuk menghasilkan selisih yang diamati. Untuk menyatakan bahwa itulah yang **terjadi** pada saat pertama, kita masih memerlukan bukti yang waktu itu tidak dicatat. Persamaan yang sama juga memberi tahu kita pengukuran apa yang perlu disimpan sejak awal pada percobaan berikutnya.

Akhirnya, bayangkan kita mengisi dua silinder identik, satu dengan nitrogen dan satu lagi dengan helium, pada jumlah mol, suhu dan volume yang sama. Neraca segera mencatat perbedaan besar. Dalam pendekatan ideal, jarum tekanan tetap pada kedudukan yang sama. Bagaimana atom helium yang jauh lebih ringan dapat memberi dorongan rata-rata sebesar dorongan molekul nitrogen? Untuk menjawabnya kita perlu memperlambat gambaran gerak gas sampai terlihat apa yang terjadi selama satu tumbukan. Dari sanalah kita akan mulai memahami mengapa molekul pewangi yang bergerak cepat pun memerlukan waktu untuk mencapai seberang ruangan.
