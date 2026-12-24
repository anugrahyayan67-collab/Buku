## 7.4 Empat langkah Carnot

Bayangkan kamu diberi reservoir 500 K, reservoir 300 K, dan silinder berisi gas. Tugasmu merancang siklus yang menghasilkan kerja sebanyak mungkin. Apa yang harus dihindari?

Jawabannya sudah tampak pada kedua balok. Ketika kalor mengalir langsung dari benda panas ke benda dingin, tidak ada kerja yang diperoleh dan kesempatan itu hilang untuk selamanya. Jadi gas tidak boleh menerima kalor ketika suhunya jauh di bawah reservoir panas, dan tidak boleh membuang kalor ketika suhunya jauh di atas reservoir dingin. Piston juga tidak boleh dilepas mendadak, karena pemuaian yang lambat dan seimbang memberi kerja terbesar (5.2). Singkatnya, setiap langkah harus reversibel.

### Jejak yang tertinggal di luar

Kata "reversibel" lebih berat daripada "dapat dikembalikan". Hampir semua gas yang memuai dapat dimampatkan lagi ke volume semula. Yang menentukan adalah apakah dunia di luar gas juga kembali seperti semula.

::: {.contoh}
**Contoh 7.12 · Pergi dan pulang dengan dua cara**

Satu mol gas ideal pada 300 K, mula-mula 12,5 L, dibawa ke 25,0 L lalu dikembalikan ke 12,5 L di dalam bak air 300 K. Cara pertama memakai perubahan beban yang sangat kecil dan lambat. Cara kedua memakai dua hentakan. Beban diturunkan mendadak sampai tekanan luar sama dengan tekanan gas pada 25,0 L, lalu dinaikkan mendadak sampai sama dengan tekanan gas pada 12,5 L. Apa yang tertinggal di luar gas?

**Perkiraan.** Pada kedua cara gas kembali ke keadaan awal. Cara mendadak menghasilkan kerja lebih sedikit ketika pergi dan memerlukan kerja lebih banyak ketika pulang.

**Penyelesaian.** Pada cara lambat gas melakukan kerja $RT\ln 2 = 1\,729$ J ketika pergi dan menerima 1 729 J ketika pulang. Bak air memberi lalu menerima kembali kalor yang sama. Tidak ada yang tertinggal.

Pada cara mendadak, tekanan luar ketika pergi $p = RT/(25{,}0\ \text{L})$, sehingga kerja yang diperoleh $p\,\Delta V = \tfrac12RT = 1\,247$ J. Ketika pulang tekanan luarnya dua kali lebih besar dan kerja yang diperlukan $RT = 2\,494$ J. Kita rugi 1 247 J kerja, dan bak air menerima 1 247 J kalor lebih banyak daripada yang diberikannya.

**Memahami hasil.** Bila hanya melihat gas, kedua cara tidak dapat dibedakan. Jejaknya ada di luar, berupa kerja yang telah berubah menjadi kalor. Untuk menghapus jejak itu, kita harus mengubah kalor dari satu reservoir seluruhnya menjadi kerja, dan Kelvin melarangnya. Proses reversibel adalah proses yang dapat dibalik tanpa meninggalkan jejak seperti ini.
:::

Bagaimana bila kita mengabaikan syarat itu dan memilih siklus yang paling mudah digambar? Hasilnya memberi alasan yang baik untuk bersusah payah dengan rancangan Carnot.

::: {.contoh}
**Contoh 7.13 · Siklus yang berbentuk persegi**

Gas ideal monoatomik mula-mula bertekanan 1,00 bar dan bervolume 10,0 L pada 300 K. Gas dipanaskan pada volume tetap sampai 2,00 bar, memuai pada tekanan tetap sampai 20,0 L, didinginkan pada volume tetap sampai 1,00 bar, lalu dimampatkan pada tekanan tetap ke keadaan awal. Hitung kerja, kalor masuk, efisiensi, serta suhu tertinggi dan terendahnya.

**Perkiraan.** Kerja bersihnya luas persegi, yaitu 1,00 bar × 10,0 L. Kalor yang masuk harus jauh lebih besar karena gas dipanaskan sampai beberapa kali suhu awalnya.

**Rencana.** Untuk gas monoatomik $\Delta U = \tfrac32\Delta(pV)$ dan $\Delta H = \tfrac52\Delta(pV)$. Kalor pada volume tetap sama dengan Δ*U* dan pada tekanan tetap sama dengan Δ*H*. Satuan 1 bar L sama dengan 100 J.

**Penyelesaian.** Kerja bersih $1{,}00 \times 10{,}0$ bar L $= 1{,}00$ kJ. Pada pemanasan bervolume tetap *pV* naik 10,0 bar L, sehingga $q = 1{,}50$ kJ. Pada pemuaian bertekanan tetap *pV* naik 20,0 bar L, sehingga $q = 5{,}00$ kJ. Kalor masuk seluruhnya 6,50 kJ dan $\eta = 1{,}00/6{,}50 = 0{,}154$.

Suhu sebanding dengan *pV*. Keempat sudutnya bersuhu 300, 600, 1 200, dan 600 K.

**Memahami hasil.** Gas ini mencapai 1 200 K dan kembali ke 300 K, tetapi hanya 15% kalornya menjadi kerja. Sebentar lagi kita akan menemukan bahwa mesin terbaik di antara 1 200 K dan 300 K mencapai 75%. Kerugiannya datang dari cara kalor masuk. Bila sumbernya satu reservoir 1 200 K, gas 300 K menyentuh benda yang 900 K lebih panas. Bentuk siklus harus dipilih dengan memikirkan suhu gas setiap kali kalor berpindah.
:::

### Bentuk siklusnya

Syarat bahwa setiap langkah harus reversibel hampir sepenuhnya menentukan bentuk siklusnya. Selama gas bertukar kalor dengan reservoir, suhunya harus sama dengan reservoir, sehingga langkahnya isotermal. Selama gas berpindah dari satu suhu ke suhu lain, ia tidak boleh bertukar kalor dengan reservoir mana pun, sehingga langkahnya adiabatik. Hasilnya adalah **siklus Carnot**.

1. **Pemuaian isotermal pada $T_\text{h}$**, dari A ke B. Gas menyerap kalor $q_\text{h}$ dari reservoir panas.
2. **Pemuaian adiabatik**, dari B ke C. Gas terus mendorong piston tanpa menerima kalor, sehingga suhunya turun ke $T_\text{c}$.
3. **Pemampatan isotermal pada $T_\text{c}$**, dari C ke D. Gas melepaskan kalor ke reservoir dingin.
4. **Pemampatan adiabatik**, dari D ke A. Suhu gas naik kembali ke $T_\text{h}$.

![Gambar 7.6 Siklus Carnot untuk satu mol gas ideal monoatomik antara 500 K dan 300 K, digambar dengan data Contoh 7.14. Luas yang dikurung sama dengan kerja bersih per siklus.](fig/carnot.png){width=74%}

::: {.contoh}
**Contoh 7.14 · Siklus Carnot dalam angka**

Satu mol gas ideal monoatomik ($C_{V,\text{m}} = \tfrac32R$) menjalani siklus Carnot antara 500 K dan 300 K. Volumenya 10,0 L di A dan 20,0 L di B. Hitung volume di C dan D, lalu *q*, *w*, Δ*U*, dan Δ*H* pada setiap langkah. Berapa efisiensinya?

**Perkiraan.** Pada kedua langkah isotermal perbandingan volumenya sama, sehingga kalornya sebanding dengan suhu. Kalor yang dibuang kira-kira tiga perlima dari kalor yang diterima.

**Rencana.** Pada langkah isotermal $\Delta U = \Delta H = 0$ dan $q = -w = RT\ln(V_\text{akhir}/V_\text{awal})$. Pada langkah adiabatik $q = 0$, $w = \Delta U = \tfrac32R\Delta T$, dan $\Delta H = \tfrac52R\Delta T$. Volume ujungnya diperoleh dari $TV^{2/3}$ yang tetap.

**Penyelesaian.** Pada adiabat, volume bertambah dengan faktor $(500/300)^{3/2} = 2{,}15$. Jadi $V_\text{C} = 20{,}0 \times 2{,}15 = 43{,}0$ L dan $V_\text{D} = 10{,}0 \times 2{,}15 = 21{,}5$ L.

| Langkah | *q* (J) | *w* (J) | Δ*U* (J) | Δ*H* (J) |
|---|---:|---:|---:|---:|
| A → B, isotermal 500 K | +2 881 | −2 881 | 0 | 0 |
| B → C, adiabatik | 0 | −2 494 | −2 494 | −4 157 |
| C → D, isotermal 300 K | −1 729 | +1 729 | 0 | 0 |
| D → A, adiabatik | 0 | +2 494 | +2 494 | +4 157 |
| **Satu siklus** | **+1 153** | **−1 153** | **0** | **0** |

Efisiensinya $1\,153/2\,881 = 0{,}400$.

**Memahami hasil.** Baris terakhir memeriksa pekerjaan kita. Energi dalam dan entalpi kembali ke nilai semula karena keduanya fungsi keadaan. Kalor dan kerja tidak kembali ke nol, dan selisihnya adalah alasan mesin ini berguna. Kerja pada kedua langkah adiabatik saling menghapus, sehingga keuntungan mesin seluruhnya berasal dari perbedaan kedua langkah isotermal. Gas memuai ketika panas dan dimampatkan ketika dingin.
:::

Simpan tabel itu, karena kita akan kembali kepadanya di 7.6 dan menemukan sesuatu yang belum terlihat sekarang.

::: {.contoh}
**Contoh 7.15 · Mengganti gas di dalam silinder**

Gas monoatomik diganti dengan gas diatomik ($C_{V,\text{m}} = \tfrac52R$). Suhu kedua reservoir, $V_\text{A}$, dan $V_\text{B}$ tetap. Besaran mana yang berubah?

**Perkiraan.** Gas diatomik menyimpan lebih banyak energi untuk setiap kelvin. Ia harus memuai lebih jauh sebelum mendingin ke 300 K.

**Penyelesaian.** Sekarang $TV^{2/5}$ yang tetap, sehingga volume pada adiabat bertambah dengan faktor $(5/3)^{5/2} = 3{,}59$. Hasilnya $V_\text{C} = 71{,}7$ L dan $V_\text{D} = 35{,}9$ L. Kerja pada setiap langkah adiabatik menjadi 4 157 J. Perbandingan $V_\text{C}/V_\text{D}$ tetap 2, sehingga kalor pada langkah isotermal tetap +2 881 dan −1 729 J. Efisiensinya tetap 0,400.

**Memahami hasil.** Silindernya harus lebih panjang dan gas mendorong lebih kuat pada langkah adiabatik, tetapi semua itu dikembalikan pada langkah keempat. Kerja bersih dan efisiensinya tidak berubah sedikit pun. Mungkin ini petunjuk bahwa jenis zat di dalam mesin memang tidak penting.
:::

Karena setiap langkahnya reversibel, siklus Carnot dapat dijalankan ke arah sebaliknya. Tabel pada Contoh 7.14 tidak perlu dihitung lagi.

::: {.contoh}
**Contoh 7.16 · Tabel yang dibaca dari bawah**

Siklus pada Contoh 7.14 dijalankan mundur, A → D → C → B → A. Tentukan kalor dan kerjanya. Apa kegunaan mesin ini?

**Penyelesaian.** Setiap langkah dilalui dalam arah berlawanan, sehingga semua tanda di tabel berbalik. Gas memuai pada 300 K dari D ke C dan menyerap 1 729 J dari reservoir dingin. Gas dimampatkan pada 500 K dari B ke A dan melepaskan 2 881 J ke reservoir panas. Kerja bersih yang harus diberikan 1 153 J.

**Memahami hasil.** Mesin ini memindahkan kalor dari 300 K ke 500 K, dan 1 153 J kerja adalah ongkosnya. Untuk setiap joule kerja, 1,5 J kalor diangkat dari tempat dingin. Pemeriksaan energinya $1\,729 + 1\,153 = 2\,882$ J, cocok kecuali pembulatan. Mesin nyata tidak dapat diperlakukan begini. Gasnya menerima kalor karena sedikit lebih dingin daripada reservoir panas. Bila dijalankan mundur, gas harus lebih panas daripada reservoir itu supaya dapat melepaskan kalor, sehingga suhunya harus diubah dan angka di tabel ikut berubah.
:::

### Reversibel tanpa adiabat

Kedua adiabat diperlukan karena gas tidak boleh menyentuh reservoir ketika suhunya berubah. Robert Stirling menemukan jalan lain. Gas boleh bertukar kalor ketika suhunya berubah, asalkan pertukarannya dengan benda yang selalu bersuhu sama dengan gas itu.

::: {.contoh}
**Contoh 7.17 · Meminjam kalor dari diri sendiri**

Satu mol gas monoatomik memuai pada 500 K dari 10,0 ke 20,0 L, didinginkan pada 20,0 L ke 300 K, dimampatkan pada 300 K ke 10,0 L, lalu dipanaskan pada 10,0 L ke 500 K. Hitung efisiensinya (a) bila semua kalor pemanasan diambil dari reservoir panas, dan (b) bila kalor yang dilepaskan ketika gas mendingin disimpan di dalam tumpukan kawat halus dan dipakai lagi ketika gas dipanaskan.

**Perkiraan.** Kerjanya sama pada kedua kasus. Pada (b) kalor yang harus dibeli lebih sedikit, sehingga efisiensinya lebih tinggi.

**Penyelesaian.** Kerja hanya terjadi pada kedua isoterm, sama seperti pada Contoh 7.14, yaitu $2\,881 - 1\,729 = 1\,153$ J. Pendinginan dan pemanasan pada volume tetap masing-masing melibatkan $\tfrac32R(200) = 2\,494$ J.

(a) Kalor dari reservoir panas $2\,881 + 2\,494 = 5\,376$ J, sehingga $\eta = 0{,}214$.

(b) Kalor 2 494 J berputar di dalam mesin. Yang diambil dari reservoir panas hanya 2 881 J, sehingga $\eta = 0{,}400$.

**Memahami hasil.** Dengan penyimpan kalor yang sempurna, efisiensinya kembali tepat ke nilai Carnot. Penyimpan ini disebut **regenerator**. Ujungnya yang satu bersuhu 500 K dan ujung lainnya 300 K. Gas panas yang melewatinya bertemu kawat yang makin dingin, dan di setiap titik suhu gas hampir sama dengan suhu kawat. Tanpa regenerator, gas 300 K langsung menyentuh reservoir 500 K. Jadi siklus Carnot bukan satu-satunya siklus reversibel di antara dua reservoir. Yang wajib hanyalah kalor tidak pernah turun melewati beda suhu.
:::

![Gambar 7.7 Dua siklus selain Carnot. Kiri, siklus persegi pada Contoh 7.13 dengan suhu di setiap sudut. Kanan, siklus Stirling pada Contoh 7.17. Garis ungu menunjukkan 2 494 J yang disimpan regenerator pada pendinginan dan dikembalikan pada pemanasan.](fig/bentuk.png){width=94%}

### Celah yang tidak dapat dihindari

Dalam mesin sungguhan, kalor tidak akan mengalir bila gas dan reservoir bersuhu tepat sama. Harus ada beda suhu, dan beda suhu itu ada harganya.

::: {.contoh}
**Contoh 7.18 · Harga sebuah beda suhu**

Supaya kalor mengalir cukup cepat, gas dalam mesin bekerja pada 480 K ketika menyentuh reservoir 500 K, dan pada 320 K ketika menyentuh reservoir 300 K. Di dalam gas semuanya tetap reversibel. Dari 2 881 J kalor yang masuk, berapa kerja yang dihasilkan sekarang?

**Perkiraan.** Gas merasakan rentang suhu yang lebih sempit, sehingga kerjanya kurang dari 1 153 J.

**Penyelesaian.** Bagi gas, siklusnya adalah siklus Carnot antara 480 K dan 320 K. Kalor yang dibuang $2\,881 \times 320/480 = 1\,921$ J, sehingga kerjanya 960 J dan efisiensinya 0,333.

**Memahami hasil.** Dua celah yang masing-masing hanya 20 K memotong kerja sebesar 192 J atau 17%. Mesin yang bekerja cepat harus menerima celah yang lebar, sedangkan mesin yang sangat efisien harus bekerja sangat lambat. Pada 7.8 kita akan menemukan angka 192 J ini lagi dengan cara yang sama sekali berbeda.
:::

::: {.kuis}
**Kuis cepat 7.4** Seseorang menghapus kedua langkah adiabatik dan memindahkan silinder langsung dari reservoir 500 K ke reservoir 300 K. Pada bagian mana siklusnya berhenti reversibel?
:::

## 7.5 Efisiensi, pendingin dan pompa kalor

Efisiensi pada Contoh 7.14 tepat 0,400, dan $1 - 300/500$ juga 0,400. Kita dapat memperlihatkan bahwa ini berlaku untuk suhu mana pun. Untuk gas ideal,

$$
q_\text{h} = nRT_\text{h}\ln\frac{V_\text{B}}{V_\text{A}} , \qquad |q_\text{c}| = nRT_\text{c}\ln\frac{V_\text{C}}{V_\text{D}} .
$$

Kedua adiabat menghubungkan pasangan suhu yang sama. Dari $T_\text{h}V_\text{B}^{\gamma-1} = T_\text{c}V_\text{C}^{\gamma-1}$ dan $T_\text{h}V_\text{A}^{\gamma-1} = T_\text{c}V_\text{D}^{\gamma-1}$, pembagian menghasilkan $V_\text{B}/V_\text{A} = V_\text{C}/V_\text{D}$. Kedua logaritma sama besar, sehingga

$$
\frac{|q_\text{c}|}{q_\text{h}} = \frac{T_\text{c}}{T_\text{h}} . \qquad \text{(7.3)}
$$

::: {.inti}
$$
\eta_\text{Carnot} = 1 - \frac{T_\text{c}}{T_\text{h}} \qquad \text{(7.4)}
$$
**Batas efisiensi.** Tidak ada mesin yang bekerja di antara dua reservoir dapat melampaui nilai ini. Suhu harus dalam kelvin.
:::

### Mengapa tidak ada yang lebih baik

Penurunan tadi memakai gas ideal. Dari mana kita tahu bahwa mesin dengan zat lain, atau rancangan yang belum ditemukan siapa pun, tidak dapat melampauinya? Cara menjawabnya mirip dengan Contoh 7.11. Kita pasangkan mesin yang mengaku lebih hebat dengan mesin Carnot yang dijalankan terbalik.

::: {.contoh}
**Contoh 7.19 · Menguji pengakuan 50%**

Seorang penemu mengaku mesinnya mempunyai efisiensi 50% di antara 500 K dan 300 K. Pakai mesin itu untuk menggerakkan mesin Carnot (efisiensi 40%) secara terbalik. Setiap siklus memindahkan 1 000 J kerja di antara keduanya. Apa hasil bersihnya?

**Rencana.** Mesin Carnot reversibel, jadi semua panahnya boleh dibalik tanpa mengubah besarnya. Hitung kalor pada kedua reservoir untuk setiap mesin.

**Penyelesaian.** Mesin penemu memerlukan $1\,000/0{,}50 = 2\,000$ J dari reservoir panas dan membuang 1 000 J ke reservoir dingin. Mesin Carnot terbalik menerima 1 000 J kerja, mengembalikan $1\,000/0{,}40 = 2\,500$ J ke reservoir panas, dan untuk itu mengambil 1 500 J dari reservoir dingin.

Reservoir panas menerima bersih 500 J dan reservoir dingin kehilangan 500 J. Kerjanya saling menghapus.

**Memahami hasil.** Gabungan itu memindahkan kalor dari dingin ke panas tanpa hasil lain, sehingga melanggar Clausius. Pengakuan sang penemu harus ditolak tanpa perlu melihat isi mesinnya. Mesin R pada Contoh 7.9, dengan efisiensi 45%, gugur oleh alasan yang sama.
:::

Penalaran ini tidak memakai sifat gas apa pun. Sekarang andaikan mesin yang diuji juga reversibel tetapi efisiensinya kurang dari Carnot. Kita tinggal menukar perannya, menjalankan mesin Carnot maju dan mesin yang diuji mundur, dan pelanggaran yang sama muncul. Kesimpulannya, semua mesin reversibel di antara dua suhu yang sama mempunyai efisiensi yang sama, apa pun zat kerjanya. Itulah alasan sebenarnya di balik Contoh 7.15.

::: {.ilmuwan}
**Jejak ilmuwan · Sadi Carnot, 1824**

Carnot menulis satu buku kecil tentang daya gerak api ketika mesin uap sudah dipakai di mana-mana, tetapi belum ada yang tahu batas kemampuannya. Ia mengajukan pertanyaan yang jarang ditanyakan pembuat mesin. Adakah batas yang tidak dapat dilampaui, dan apakah zat lain mungkin lebih baik daripada uap?

Ia membayangkan mesin yang dapat dijalankan maju dan mundur, lalu memasangkannya dengan mesin yang dianggap lebih baik. Kesimpulannya, daya gerak kalor tidak bergantung pada zat yang dipakai dan besarnya ditentukan hanya oleh suhu kedua benda. Ia juga menulis bahwa setiap pemerataan suhu yang berlangsung tanpa menghasilkan kerja adalah kerugian yang nyata.

Carnot masih menganggap kalor berpindah dari benda panas ke benda dingin tanpa berkurang, seperti air yang turun melewati kincir. Anggapan itu kemudian ditinggalkan. Argumennya tentang mesin yang dapat dibalik tetap bertahan setelah Kelvin dan Clausius mengganti dasar pembuktiannya. Ia sendiri meninggal karena kolera pada 1832.

*Pelajaran untuk kita.* Ketika sebuah teori lama dikoreksi, periksa bagian mana dari penalarannya yang benar-benar bergantung pada anggapan yang salah. Kadang-kadang bagian terbaiknya selamat.
:::

### Membaca batas itu pada mesin nyata

::: {.contoh}
**Contoh 7.20 · Tiga pembangkit**

Data berikut dikumpulkan Curzon dan Ahlborn pada 1975. Hitung batas Carnot masing-masing, lalu bandingkan dengan efisiensi yang teramati.

| Pembangkit | $T_\text{h}$ (°C) | $T_\text{c}$ (°C) | η teramati |
|---|---:|---:|---:|
| Uap batu bara, West Thurrock | 565 | 25 | 0,36 |
| Nuklir CANDU | 300 | 25 | 0,30 |
| Panas bumi Larderello | 250 | 80 | 0,16 |

**Perkiraan.** Pembangkit dengan uap terpanas mempunyai batas tertinggi. Semua angka teramati harus berada di bawah batasnya.

**Penyelesaian.** Setelah suhu diubah ke kelvin, batas Carnotnya $1 - 298/838 = 0{,}644$ untuk batu bara, $1 - 298/573 = 0{,}480$ untuk nuklir, dan $1 - 353/523 = 0{,}325$ untuk panas bumi. Ketiganya mencapai 56%, 63%, dan 49% dari batas masing-masing.

**Memahami hasil.** Efisiensi teramati pembangkit nuklir lebih rendah daripada pembangkit batu bara, tetapi ia lebih dekat ke batasnya sendiri. Jadi rendahnya efisiensi dapat berasal dari dua sebab yang berbeda, yaitu suhu yang tersedia dan mutu mesinnya. Sebagian besar jarak yang tersisa disebabkan oleh celah suhu seperti pada Contoh 7.18, gesekan, dan kebocoran kalor.
:::

![Gambar 7.8 Batas efisiensi Carnot terhadap suhu reservoir panas untuk $T_\text{c}$ = 25 °C dan 80 °C. Lingkaran menandai efisiensi teramati ketiga pembangkit pada Contoh 7.20. Garis tegak menunjukkan jarak ke batasnya.](fig/efisiensi.png){width=80%}

Jarak antara batas Carnot dan mesin nyata sebagian besar dapat dijelaskan tanpa menyalahkan siapa pun. Mesin yang mencapai batas itu harus bekerja dengan celah suhu nol dan dayanya nol, sedangkan pembangkit listrik dibangun untuk menghasilkan daya.

::: {.contoh}
**Contoh 7.21 · Mesin yang harus segera selesai**

Mesin di antara reservoir 500 K dan 300 K menerima dan membuang kalor lewat dinding yang masing-masing meneruskan 10 W untuk setiap kelvin beda suhu. Zat kerjanya bersuhu *x* ketika menerima kalor dan *y* ketika membuangnya. Bagian dalam mesin reversibel. Hitung laju kalor, daya, dan efisiensi untuk beberapa nilai *x*, lalu cari keadaan yang dayanya terbesar.

**Perkiraan.** Bila *x* mendekati 500 K, kalor hampir tidak masuk dan dayanya nol. Bila *x* terlalu rendah, *x* dan *y* bertemu dan efisiensinya nol. Daya terbesar terletak di antaranya.

**Rencana.** Laju kalor masuk $10(500 - x)$ dan laju kalor keluar $10(y - 300)$. Bagian dalam yang reversibel menuntut perbandingan keduanya sama dengan $x/y$ menurut persamaan (7.3). Dari syarat itu $y = 300x/(2x - 500)$.

**Penyelesaian.**

| *x* (K) | *y* (K) | Kalor masuk (W) | Daya (W) | Efisiensi |
|---:|---:|---:|---:|---:|
| 490 | 306 | 100 | 38 | 0,375 |
| 480 | 313 | 200 | 70 | 0,348 |
| 460 | 329 | 400 | 114 | 0,286 |
| 444 | 344 | 564 | 127 | 0,225 |
| 430 | 358 | 700 | 117 | 0,167 |
| 400 | 400 | 1 000 | 0 | 0 |

Daya terbesar 127 W diperoleh pada efisiensi 0,225, jauh di bawah batas Carnot 0,400.

**Memahami hasil.** Mengejar efisiensi 0,375 berarti menerima daya kurang dari sepertiga daya terbesarnya. Untuk model ini efisiensi pada daya terbesar adalah $1 - \sqrt{T_\text{c}/T_\text{h}}$. Dengan suhu pada Contoh 7.20, rumus itu memberi 0,40 untuk pembangkit batu bara, 0,28 untuk nuklir, dan 0,18 untuk panas bumi. Yang teramati 0,36, 0,30, dan 0,16. Kedekatannya mengesankan untuk model sesederhana ini, tetapi angka itu perkiraan dan boleh dilampaui, seperti yang terjadi pada pembangkit nuklir. Batas Carnot tidak boleh dilampaui oleh siapa pun.
:::

![Gambar 7.9 Daya mesin pada Contoh 7.21 terhadap efisiensinya. Kurva mulai dari nol, mencapai puncak pada efisiensi 0,225, dan kembali ke nol pada batas Carnot.](fig/daya.png){width=70%}

Kurva pada Gambar 7.8 naik cepat di dekat suhu kamar, lalu makin landai. Karena suhu buangan ditentukan oleh sungai atau udara, cara utama menaikkan batas itu adalah menaikkan suhu sumbernya. Untuk uap 700 °C batasnya menjadi 0,694. Penghalangnya adalah bahan, karena pipa dan sudu turbin harus tahan suhu dan tekanan setinggi itu selama bertahun-tahun.

::: {.contoh}
**Contoh 7.22 · Listrik dari laut yang hangat**

Air permukaan laut tropis bersuhu 28 °C, sedangkan air di kedalaman sekitar satu kilometer 5 °C. Berapa efisiensi terbesar mesin yang bekerja di antara keduanya? Untuk 1 MW listrik pada efisiensi nyata 3%, berapa kalor yang harus diambil dari air hangat?

**Perkiraan.** Beda suhunya hanya 23 K dari sekitar 300 K, sehingga batasnya di bawah 10%.

**Penyelesaian.** $\eta = 1 - 278{,}15/301{,}15 = 0{,}076$. Pada efisiensi 3%, kalor yang diperlukan $1/0{,}03 = 33$ MW.

**Memahami hasil.** Sumber kalornya gratis dan hampir tidak terbatas, tetapi setiap megawatt listrik memerlukan aliran air yang sangat besar, dan pompanya sendiri memakan sebagian hasilnya. Kapal pada awal 7.3 meminta lebih banyak lagi. Ia ingin mengambil kerja dari laut tanpa air dingin sama sekali. Untuk $T_\text{c} = T_\text{h}$, persamaan (7.4) memberi efisiensi nol.
:::

Sampai di sini suhu reservoir selalu tetap. Benda yang mendingin, seperti balok kita atau seember air panas, memberi kerja makin sedikit untuk setiap joule berikutnya.

::: {.contoh}
**Contoh 7.23 · Kerja yang tersimpan dalam air panas**

Satu kilogram air pada 90 °C mendingin sampai suhu lingkungan, 20 °C. Berapa kalor yang dilepaskannya dan berapa kerja terbesar yang dapat diperoleh dari kalor itu?

**Perkiraan.** Pada awalnya efisiensi terbaik $1 - 293/363 = 0{,}19$ dan pada akhirnya nol. Rata-ratanya kira-kira 10%.

**Rencana.** Bagi pendinginan menjadi langkah-langkah kecil. Pada suhu *T*, air melepaskan kalor $C\,dT$, dan mesin Carnot mengubah bagian $1 - T_0/T$ darinya menjadi kerja, dengan $T_0 = 293{,}15$ K.

**Penyelesaian.** Kalornya $(4\,184)(70) = 293$ kJ. Kerjanya

$$
|w|_\text{maks} = \int_{T_0}^{T_1}C\left(1 - \frac{T_0}{T}\right)dT = C\left[(T_1 - T_0) - T_0\ln\frac{T_1}{T_0}\right] = 4\,184\left[70 - 293{,}15\ln\frac{363{,}15}{293{,}15}\right]\text{J} = 30{,}2\ \text{kJ} .
$$

**Memahami hasil.** Perkiraan 10% ternyata tepat. Kerja terbesar yang dapat diperoleh dari suatu benda terhadap lingkungannya disebut **eksergi**. Air panas mengandung banyak energi tetapi sedikit eksergi, sehingga panas buangan pabrik lebih sering dipakai langsung untuk memanaskan sesuatu daripada untuk membuat listrik.
:::

Mesin bensin tidak bekerja di antara dua reservoir bersuhu tetap. Campuran bensin dan udara dimampatkan secara adiabatik, dibakar hampir seketika pada volume tetap, memuai secara adiabatik, lalu melepaskan kalor pada volume tetap. Model idealnya disebut **siklus Otto**.

::: {.contoh}
**Contoh 7.24 · Batas mesin bensin**

Untuk siklus Otto dengan gas ideal, $\eta = 1 - r^{1-\gamma}$, dengan *r* perbandingan volume terbesar terhadap terkecil. Tunjukkan asal rumus itu, lalu hitung untuk $r = 8$ dan $r = 10$ dengan $\gamma = 1{,}40$.

**Perkiraan.** Makin kuat campuran dimampatkan, makin panas gas ketika menerima kalor. Efisiensi harus naik bersama *r*.

**Penyelesaian.** Kalor masuk dan keluar terjadi pada volume tetap, sehingga $q_\text{h} = C_V(T_3 - T_2)$ dan $|q_\text{c}| = C_V(T_4 - T_1)$. Titik 1 ke 2 dan titik 3 ke 4 dihubungkan oleh adiabat dengan perbandingan volume yang sama, jadi $T_2 = T_1r^{\gamma-1}$ dan $T_3 = T_4r^{\gamma-1}$. Karena itu $q_\text{h} = r^{\gamma-1}|q_\text{c}|$ dan $\eta = 1 - r^{1-\gamma}$.

Untuk $r = 8$ diperoleh 0,565 dan untuk $r = 10$ diperoleh 0,602.

**Memahami hasil.** Pemampatan yang lebih besar membuat gas lebih panas sebelum dibakar, dan kalor yang masuk pada suhu tinggi lebih berharga. Mesin mobil biasa jauh di bawah angka ini karena dinding silinder didinginkan, pembakaran memerlukan waktu, dan gas buangnya masih panas. Perbandingan kompresi juga tidak dapat dinaikkan sesuka hati, sebab campuran yang terlalu panas menyala sebelum waktunya.
:::

### Menjalankan mesin secara terbalik

Untuk mesin pendingin, yang diinginkan adalah kalor yang diambil dari tempat dingin dan yang dibayar adalah kerja. Perbandingan keduanya disebut **koefisien kinerja** atau COP. Untuk mesin reversibel, persamaan (7.3) memberi

$$
\text{COP}_\text{pendingin} = \frac{q_\text{c}}{w} = \frac{T_\text{c}}{T_\text{h} - T_\text{c}} . \qquad \text{(7.5)}
$$

**Pompa kalor** adalah mesin yang sama dengan tujuan berbeda. Yang diinginkan sekarang adalah kalor yang sampai ke tempat panas, sehingga

$$
\text{COP}_\text{pompa} = \frac{|q_\text{h}|}{w} = \frac{T_\text{h}}{T_\text{h} - T_\text{c}} . \qquad \text{(7.6)}
$$

Nilai COP boleh jauh di atas satu. Mesin ini tidak membuat energi. Ia memindahkan kalor yang sudah ada, dan kerja diperlukan hanya untuk mengangkatnya ke suhu yang lebih tinggi. Makin kecil kenaikan suhunya, makin murah ongkosnya (Gambar 7.10).

Kulkas rumah melakukan pengangkatan itu dengan cairan yang mudah menguap. Di pipa bagian dalam, cairan bertekanan rendah mendidih pada suhu di bawah suhu makanan, dan kalor penguapannya diambil dari sana. Kompresor lalu memampatkan uapnya. Kita sudah melihat bahwa gas memanas ketika dimampatkan dengan cepat, dan di sini pemanasan itu disengaja supaya uapnya lebih panas daripada udara dapur. Di pipa belakang, uap panas mengembun dan melepaskan kalornya. Cairan yang terbentuk melewati saluran sempit, tekanannya jatuh, sebagian langsung menguap, dan suhunya turun kembali ke suhu awal. Satu-satunya bagian yang memerlukan kerja adalah kompresor. Penurunan tekanan di saluran sempit itu tidak reversibel, sehingga kulkas seperti ini tidak dapat mencapai COP pada persamaan (7.5).

::: {.contoh}
**Contoh 7.25 · Mengapa pendingin ruangan tidak mencapai 30**

Sebuah AC mengambil 3,5 kW kalor dari ruangan 24 °C dan membuangnya ke udara luar 34 °C. (a) Berapa COP terbesar dan daya listrik terkecilnya? (b) Pipa di dalam ruangan ternyata bersuhu 10 °C dan pipa di luar 48 °C. Hitung ulang. (c) AC nyata mempunyai COP 3,2. Berapa daya listriknya?

**Perkiraan.** Setiap kali rentang suhunya melebar, COP turun dan daya listriknya naik.

**Penyelesaian.** (a) $\text{COP} = 297/10 = 29{,}7$ dan dayanya $3{,}5/29{,}7 = 0{,}12$ kW.

(b) Zat pendingin merasakan rentang 38 K, sehingga $\text{COP} = 283/38 = 7{,}5$ dan dayanya 0,47 kW.

(c) $3{,}5/3{,}2 = 1{,}1$ kW.

**Memahami hasil.** Sebagian besar jarak dari 29,7 ke 3,2 muncul karena pipa harus jauh lebih dingin daripada ruangan dan jauh lebih panas daripada udara luar. Tanpa beda suhu itu kalor tidak akan mengalir cukup cepat. Filter yang kotor dan unit luar yang terjepit tembok memaksa beda suhunya melebar, dan tagihan listrik naik. Kisah pada Contoh 7.18 terulang dengan arah terbalik.
:::

::: {.contoh}
**Contoh 7.26 · Kerja untuk membuat es**

Berapa kerja paling sedikit untuk membekukan 1,00 kg air yang sudah bersuhu 0 °C? Dapur bersuhu 25 °C. Bandingkan pembeku ideal yang bekerja tepat pada 0 °C dengan pembeku yang bagian dalamnya −10 °C. Entalpi peleburan es 6,01 kJ mol⁻¹.

**Perkiraan.** Kalor pembekuannya sama pada kedua pembeku. Pembeku yang lebih dingin harus mengangkatnya lebih tinggi, jadi kerjanya lebih besar.

**Penyelesaian.** Kalor yang harus diambil $(1\,000/18{,}02)(6{,}01) = 334$ kJ. Pada 0 °C, COP terbesar $273/25 = 10{,}9$ dan kerjanya 30,5 kJ. Pada −10 °C, COP terbesar $263/35 = 7{,}52$ dan kerjanya 44,4 kJ.

**Memahami hasil.** Membuat pembeku 10 K lebih dingin menaikkan kerja minimum hampir setengahnya. Suhu yang lebih rendah membekukan air lebih cepat, dan kecepatan itu dibayar dengan kerja. Kalor yang dilepaskan ke dapur juga bertambah, dari 364 kJ menjadi 378 kJ.
:::

::: {.contoh}
**Contoh 7.27 · Memanaskan ruangan dengan dua cara**

Sebuah ruangan memerlukan 10 kWh kalor sehari. Bandingkan pemanas listrik biasa dengan pompa kalor yang COP nyatanya 3,5.

**Penyelesaian.** Pemanas listrik mengubah setiap joule kerja listrik menjadi satu joule kalor, jadi memerlukan 10 kWh. Pompa kalor memerlukan $10/3{,}5 = 2{,}9$ kWh dan mengambil 7,1 kWh sisanya dari udara luar.

**Memahami hasil.** Menurut hukum pertama, pemanas listrik adalah alat tanpa cela karena semua energinya sampai ke ruangan. Hukum kedua menilainya dengan ukuran lain. Listrik yang sama sebenarnya dapat memindahkan kalor beberapa kali lebih banyak, dan kemampuan itu terbuang.
:::

![Gambar 7.10 Koefisien kinerja terbesar untuk pendingin dengan $T_\text{c}$ = 273 K dan pompa kalor dengan $T_\text{h}$ = 313 K terhadap beda suhu yang harus diatasi. Kedua kurva naik tajam ketika beda suhunya mengecil.](fig/cop.png){width=76%}

::: {.otak}
**Otak-atik · Sepuluh kelvin yang mana?**

Sebuah mesin Carnot bekerja di antara 600 K dan 300 K. Kamu boleh menaikkan $T_\text{h}$ sebesar 10 K atau menurunkan $T_\text{c}$ sebesar 10 K. Tebak dahulu mana yang lebih menguntungkan, lalu hitung.

Menaikkan $T_\text{h}$ memberi $1 - 300/610 = 0{,}508$. Menurunkan $T_\text{c}$ memberi $1 - 290/600 = 0{,}517$. Penyebabnya terlihat bila batas itu dibaca sebagai perbandingan $T_\text{c}/T_\text{h}$. Perubahan 10 K adalah 3,3% dari 300 K, tetapi hanya 1,7% dari 600 K. Sayangnya, suhu sungai tidak dapat kita pilih. Pembangkit listrik yang sama biasanya sedikit lebih efisien ketika air pendinginnya lebih dingin.
:::

::: {.dalam}
**Lebih dalam · Suhu tanpa termometer**

Termometer raksa bergantung pada raksa dan termometer gas bergantung pada gas yang cukup renggang. Persamaan (7.3) menawarkan cara yang tidak bergantung pada zat apa pun. Jalankan mesin reversibel di antara benda yang hendak diukur dan sel titik tripel air, lalu ukur kedua kalornya. Perbandingan kalor itu sama dengan perbandingan suhunya, dan karena semua mesin reversibel sama baiknya, hasilnya tidak bergantung pada isi mesin.

Kelvin mengusulkan gagasan ini sebagai dasar skala suhu. Skala yang diperolehnya berimpit dengan skala gas ideal yang kita pakai sejak 1.4, karena mesin yang berisi gas ideal menghasilkan persamaan (7.3) dengan suhu gas ideal di dalamnya. Skala itu juga menjelaskan mengapa ada nol mutlak. Reservoir pada 0 K tidak akan menerima kalor buangan sama sekali, dan mesin yang memakainya akan mengubah semua kalor menjadi kerja.
:::

::: {.kuis}
**Kuis cepat 7.5** Pintu kulkas dibiarkan terbuka di dapur yang tertutup rapat dan terisolasi. Apakah dapur menjadi lebih dingin? Hitung perubahan energi dapur bila kulkas memakai 150 W selama satu jam.
:::
