<!-- PEMBUKA Bab 14 Edisi 1 -->
# Bab 14 Termodinamika Statistik

Buka Tabel 6.1 dan lihat entropi molar standar argon: 154,84 J K⁻¹ mol⁻¹. Angka itu diperoleh dengan kerja yang melelahkan: argon didinginkan sampai mendekati nol mutlak, kapasitas kalornya diukur titik demi titik sambil dipanaskan kembali, entalpi peleburan dan penguapannya diukur, lalu semua dijumlahkan sebagai $\int C_p\,dT/T$ ditambah entropi perubahan fasa. Sekarang ambil kertas dan tuliskan hanya tiga angka: massa satu atom argon, suhu 298,15 K, dan tekanan 1 bar. Dengan tetapan Planck dan tetapan Boltzmann, satu rumus yang akan kita turunkan di bab ini memberi 154,85 J K⁻¹ mol⁻¹. Tanpa kalorimeter, tanpa pendinginan, tanpa pengukuran kalor sama sekali.

Bagaimana mungkin? Karena entropi, energi dalam, kapasitas kalor, dan energi Gibbs bukanlah sifat yang turun dari langit. Semuanya adalah **rata-rata** atas perilaku molekul yang jumlahnya sangat banyak, dan bila kita tahu tingkat-tingkat energi yang boleh ditempati satu molekul, kita dapat menghitung rata-rata itu. Cabang ilmu yang menghubungkan tingkat energi molekul dengan besaran termodinamika disebut **termodinamika statistik** (atau mekanika statistik). Ia adalah jembatan antara dua buku: *Kimia Kuantum* memberi tingkat energi, buku ini memberi fungsi keadaan, dan termodinamika statistik menyambung keduanya.

Kita sudah dua kali menyentuh jembatan ini. Di subbab 3.9, ekuipartisi energi menjelaskan mengapa $C_{V,\text{m}}$ gas monoatomik $\tfrac32 R$, tetapi tidak dapat menjelaskan mengapa getaran molekul "tidur" pada suhu kamar (Gambar 3.7). Di subbab 5.8, rumus Boltzmann $S = k\ln W$ menafsirkan entropi sebagai banyaknya cara, tetapi kita belum pernah menghitung *W* untuk zat yang sebenarnya. Bab ini menyelesaikan keduanya. Gagasan pokoknya hanya satu: pada kesetimbangan termal, peluang molekul menempati keadaan berenergi ε sebanding dengan $e^{-\varepsilon/kT}$. Seluruh isi bab adalah akibat dari kalimat itu.

Peta jalannya begini. Subbab 14.1 menghitung keadaan mikro dan menunjukkan mengapa satu susunan mendominasi. Subbab 14.2 menurunkan sebaran Boltzmann dari susunan dominan itu. Subbab 14.3 memperkenalkan **fungsi partisi**, besaran tunggal yang menyimpan semua informasi termodinamika. Subbab 14.4 dan 14.5 menghitung fungsi partisi translasi, rotasi, dan getaran. Subbab 14.6 sampai 14.8 menurunkan energi dalam, kapasitas kalor, entropi, energi Gibbs, dan tetapan kesetimbangan dari fungsi partisi, dan membandingkan hasilnya dengan tabel termodinamika. Subbab 14.9 menutup dengan sebaran Boltzmann dalam kehidupan sehari-hari kimiawan: atmosfer, spektroskopi, dan laju reaksi.

::: {.strategi}
**Pertanyaan pembuka**

1. Mengapa dari sekian banyak cara membagi energi, satu sebaran saja yang teramati?
2. Apa arti suhu bagi satu molekul?
3. Apa yang "dihitung" oleh fungsi partisi?
4. Mengapa getaran N₂ tidak menyumbang kapasitas kalor pada suhu kamar, padahal getaran I₂ menyumbang hampir penuh?
5. Bagaimana entropi gas dapat dihitung dari massa molekul saja?
6. Mengapa entropi CO dari kalorimetri lebih kecil daripada dari spektroskopi?
7. Bagaimana tetapan kesetimbangan dapat dihitung dari spektrum molekul?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Menghitung bobot konfigurasi *W* dan menjelaskan mengapa konfigurasi dominan menentukan sifat sistem besar.
2. Menurunkan dan memakai sebaran Boltzmann untuk menghitung populasi tingkat energi.
3. Menghitung fungsi partisi molekul dan menafsirkannya sebagai banyaknya keadaan yang terjangkau.
4. Menghitung fungsi partisi translasi, rotasi, getaran, dan elektronik dari data spektroskopi.
5. Menurunkan energi dalam dan kapasitas kalor dari fungsi partisi, termasuk fungsi Einstein.
6. Menghitung entropi molar standar gas dengan rumus Sackur–Tetrode dan sumbangan rotasi, lalu menjelaskan entropi residu.
7. Menghitung energi Gibbs dan tetapan kesetimbangan dari fungsi partisi.
8. Memakai faktor Boltzmann untuk atmosfer, intensitas spektrum, dan laju reaksi.
:::

::: {.mat}
**Prasyarat**

Dari Bab 3: ekuipartisi energi (subbab 3.9). Dari Bab 5: rumus Boltzmann $S = k\ln W$ (subbab 5.8). Dari Bab 6: hukum ketiga dan entropi mutlak (subbab 6.6). Dari Bab 7: $A = U - TS$ dan $G = A + pV$. Dari Bab 12: $\Delta_\text{r}G^\circ = -RT\ln K$. Dari *Kimia Kuantum*: tingkat energi partikel dalam kotak, rotor tegar, dan osilator harmonik. Dari matematika: deret geometri $\sum_{n=0}^\infty x^n = 1/(1-x)$ untuk $|x| < 1$, dan pendekatan Stirling.
:::


## 14.1 Keadaan mikro dan konfigurasi dominan

Bayangkan sistem yang terdiri atas *N* molekul identik yang tidak saling berinteraksi, misalnya gas ideal. Setiap molekul boleh menempati tingkat-tingkat energi $\varepsilon_0, \varepsilon_1, \varepsilon_2, \ldots$, yang dihitung dari mekanika kuantum. Energi total sistem adalah *E*, tetap, karena sistem terisolasi. Molekul terus bertumbukan dan bertukar energi, sehingga dari waktu ke waktu energi berpindah dari satu molekul ke molekul lain, tetapi jumlahnya tetap *E*.

Ada dua cara memerikan keadaan sistem ini. **Keadaan mikro** menyebut tingkat yang ditempati **setiap** molekul: molekul pertama di $\varepsilon_3$, molekul kedua di $\varepsilon_0$, dan seterusnya. **Konfigurasi** hanya menyebut **berapa banyak** molekul di setiap tingkat: $n_0$ molekul di $\varepsilon_0$, $n_1$ di $\varepsilon_1$, dan seterusnya, tanpa peduli molekul mana. Satu konfigurasi biasanya dapat diwujudkan oleh banyak keadaan mikro, karena molekul-molekul di tingkat berbeda dapat saling bertukar tempat. Banyaknya keadaan mikro untuk satu konfigurasi disebut **bobot** konfigurasi itu:

$$
W = \frac{N!}{n_0!\,n_1!\,n_2!\cdots} . \qquad \text{(14.1)}
$$

Rumus ini sama dengan banyaknya cara membagi *N* benda berbeda ke dalam kotak-kotak berisi $n_0, n_1, \ldots$ benda. Pembilang *N*! menghitung semua urutan; penyebut membuang urutan di dalam setiap kotak, yang tidak menghasilkan keadaan mikro baru.

Asumsi dasar termodinamika statistik adalah **asas peluang a priori sama**: untuk sistem terisolasi pada kesetimbangan, setiap keadaan mikro dengan energi *E* sama mungkinnya. Kita tidak mempunyai alasan untuk menyukai satu keadaan mikro di atas yang lain, dan ternyata asumsi ini memberi ramalan yang cocok dengan semua percobaan. Akibatnya, peluang suatu konfigurasi sebanding dengan bobotnya *W*.

::: {.contoh}
**Contoh 14.1 · Membagi empat kuantum di antara empat molekul**

Empat molekul (A, B, C, D) masing-masing mempunyai tingkat energi $0, \varepsilon, 2\varepsilon, 3\varepsilon, \ldots$, dan energi totalnya $4\varepsilon$. Daftarkan semua konfigurasi dan bobotnya. Berapa rata-rata banyaknya molekul di setiap tingkat?

**Rencana.** Konfigurasi adalah cara menulis 4 sebagai jumlah empat bilangan bulat tak negatif, tanpa peduli urutan. Bobotnya dari persamaan (14.1).

**Penyelesaian.** Ada lima konfigurasi. Ditulis sebagai kuantum yang dipegang keempat molekul:

| Konfigurasi | $n_0, n_1, n_2, n_3, n_4$ | *W* |
|---|---|---|
| (4, 0, 0, 0) | 3, 0, 0, 0, 1 | 4!/(3! 1!) = 4 |
| (3, 1, 0, 0) | 2, 1, 0, 1, 0 | 4!/(2! 1! 1!) = 12 |
| (2, 2, 0, 0) | 2, 0, 2, 0, 0 | 4!/(2! 2!) = 6 |
| (2, 1, 1, 0) | 1, 2, 1, 0, 0 | 4!/(1! 2! 1!) = 12 |
| (1, 1, 1, 1) | 0, 4, 0, 0, 0 | 4!/4! = 1 |

Totalnya 35 keadaan mikro. Rata-rata banyaknya molekul di tingkat 0 adalah $(3 \cdot 4 + 2 \cdot 12 + 2 \cdot 6 + 1 \cdot 12 + 0)/35 = 60/35$, sehingga fraksinya $60/140 = 0{,}429$. Dengan cara yang sama untuk tingkat lain, fraksi molekul di tingkat 0, 1, 2, 3, 4 adalah

$$
0{,}429 ,\quad 0{,}286 ,\quad 0{,}171 ,\quad 0{,}086 ,\quad 0{,}029 .
$$

**Memahami hasil.** Konfigurasi yang "adil", (1, 1, 1, 1), justru paling jarang: hanya satu keadaan mikro. Rata-rata populasi turun dengan teratur ketika energi naik; perbandingan dua tingkat berurutan kira-kira tetap (0,67; 0,60; 0,50), ciri khas penurunan eksponensial. Dengan empat molekul polanya masih kasar. Gambar 14.1 (kanan) menunjukkan hasil hitungan yang sama untuk 20 molekul yang berbagi 20 kuantum: batang-batangnya sudah hampir tepat mengikuti kurva eksponensial.
:::

![Gambar 14.1 Kiri: tiga kuantum energi dibagi di antara tiga molekul. Konfigurasi (2, 1, 0) dapat diwujudkan dengan enam cara, (3, 0, 0) dengan tiga cara, dan (1, 1, 1) hanya satu cara. Kanan: peluang satu molekul memegang sejumlah kuantum, bila 20 molekul berbagi 20 kuantum, dihitung langsung dari bobot konfigurasi. Hasilnya sudah sangat dekat dengan kurva eksponensial.](fig/b14-mikro.png){width=96%}

### Mengapa satu konfigurasi mendominasi

Untuk empat molekul, beberapa konfigurasi bersaing. Untuk sistem makroskopik dengan $10^{23}$ molekul, persaingan itu lenyap: satu konfigurasi, dan konfigurasi-konfigurasi yang sangat mirip dengannya, mempunyai bobot yang jauh melampaui semua yang lain. Contoh paling sederhana adalah melempar koin. Untuk *N* koin, banyaknya cara memperoleh *n* kepala adalah $W = N!/[n!(N-n)!]$, dan Gambar 14.2 menunjukkan *W* sebagai fungsi fraksi kepala. Ketika *N* membesar, puncaknya makin runcing. Lebar relatif puncak sebanding dengan $1/\sqrt N$, sehingga untuk $N = 10^{24}$ lebarnya sekitar $10^{-12}$: fraksi kepala praktis selalu tepat 0,5.

![Gambar 14.2 Bobot konfigurasi untuk *N* lemparan koin, dinormalkan terhadap puncaknya. Ketika *N* membesar, puncak makin runcing dengan lebar relatif sebanding dengan $1/\sqrt N$. Untuk sistem makroskopik, hanya konfigurasi di sekitar puncak yang pernah teramati.](fig/b14-tajam.png){width=80%}

::: {.contoh}
**Contoh 14.2 · Seberapa tajam puncaknya?**

(a) Untuk 100 koin, hitung bobot konfigurasi 50 kepala dan perbandingannya terhadap konfigurasi 60 kepala. (b) Berapa peluang memperoleh antara 45 dan 55 kepala? (c) Ulangi (b) untuk 1000 koin dengan 450 sampai 550 kepala.

**Penyelesaian.** (a) $W(50) = 100!/(50!\,50!) = 1{,}01 \times 10^{29}$ dan $W(50)/W(60) = 7{,}34$. Banyaknya seluruh keadaan mikro adalah $2^{100} = 1{,}27 \times 10^{30}$, sehingga konfigurasi 50 kepala tepat hanya mempunyai peluang 0,080.

(b) Menjumlahkan $W(n)$ dari *n* = 45 sampai 55 dan membaginya dengan $2^{100}$ memberi 0,729.

(c) Untuk 1000 koin, rentang 450–550 (fraksi yang sama, 0,45–0,55) mencakup 0,9986 dari semua keadaan mikro.

**Memahami hasil.** Konfigurasi puncak sendirian tidak pernah menang mutlak; yang mendominasi adalah **sekelompok** konfigurasi di sekitarnya, yang semuanya mempunyai sifat makroskopik hampir sama. Dengan 1000 koin, penyimpangan 5 persen saja sudah hampir mustahil. Dengan $10^{23}$ molekul, penyimpangan sepersejuta persen pun tidak akan teramati seumur alam semesta. Inilah alasan statistik di balik hukum kedua: sistem bergerak ke konfigurasi dominan bukan karena dipaksa, tetapi karena hampir semua keadaan mikro termasuk di sana.
:::

### Pendekatan Stirling

Untuk *N* besar, faktorial terlalu besar untuk dihitung langsung, dan yang kita perlukan adalah logaritmanya. **Pendekatan Stirling**

$$
\ln N! \approx N\ln N - N \qquad \text{(14.2)}
$$

makin teliti ketika *N* membesar. Untuk *N* = 100, ruas kiri 363,7 dan ruas kanan 360,5, selisih hanya 0,9 persen; untuk $N = 10^{23}$ selisihnya tidak berarti. Dengan pendekatan ini, logaritma persamaan (14.1) menjadi

$$
\ln W = N\ln N - \sum_i n_i\ln n_i = -N\sum_i p_i\ln p_i , \qquad p_i = \frac{n_i}{N} , \qquad \text{(14.3)}
$$

dengan $p_i$ fraksi molekul di tingkat *i* (suku $-N$ dan $+\sum n_i$ saling menghapus karena $\sum n_i = N$). Bentuk $-\sum p_i\ln p_i$ akan muncul lagi di subbab 14.7 sebagai rumus entropi yang paling umum.

::: {.contoh}
**Contoh 14.3 · Entropi pencampuran dari menghitung cara**

Sebuah kisi berisi $2N_\text{A}$ tempat. Satu mol atom A dan satu mol atom B, yang ukurannya sama dan tidak saling menyukai atau membenci, disusun di atas kisi itu. Hitung entropi pencampuran dengan $S = k\ln W$, dan bandingkan dengan rumus $\Delta S_\text{campur} = -nR\sum x_J\ln x_J$ dari subbab 6.3.

**Penyelesaian.** Sebelum dicampur, A dan B terpisah: hanya ada satu cara (atom sejenis tidak dapat dibedakan), sehingga $W = 1$ dan $S = 0$. Setelah dicampur, banyaknya cara memilih $N_\text{A}$ tempat untuk atom A dari $2N_\text{A}$ tempat adalah $W = (2N_\text{A})!/(N_\text{A}!\,N_\text{A}!)$. Dengan persamaan (14.3) dan $p_\text{A} = p_\text{B} = \tfrac12$:

$$
\Delta S = k\ln W = -k(2N_\text{A})\left(\tfrac12\ln\tfrac12 + \tfrac12\ln\tfrac12\right) = 2R\ln2 = 11{,}53\ \text{J K}^{-1} .
$$

Rumus subbab 6.3 dengan *n* = 2 mol dan $x_\text{A} = x_\text{B} = \tfrac12$ memberi $-2R(\tfrac12\ln\tfrac12 + \tfrac12\ln\tfrac12) = 2R\ln2$, hasil yang sama.

**Memahami hasil.** Di Bab 6 rumus ini diperoleh dari ekspansi isotermal gas; di sini dari menghitung susunan, dan hasilnya identik. Persamaan (14.3) bahkan menunjukkan mengapa bentuk $x\ln x$ muncul dalam termodinamika larutan (Bab 10): ia adalah logaritma faktorial yang disederhanakan dengan Stirling.
:::

::: {.kuis}
**Kuis cepat 14.1** Dalam Contoh 14.1, konfigurasi mana yang paling mungkin? Mengapa konfigurasi (1, 1, 1, 1), yang paling "rata", justru paling jarang?
:::


## 14.2 Sebaran Boltzmann

Kita ingin mencari konfigurasi dengan *W* terbesar, dengan dua syarat: banyaknya molekul tetap, $\sum n_i = N$, dan energi total tetap, $\sum n_i\varepsilon_i = E$. Karena logaritma naik bersama bilangannya, memaksimumkan *W* sama dengan memaksimumkan ln *W*, yang lebih mudah ditangani.

### Penurunan dengan pengali Lagrange

Bila populasi diubah sedikit sebesar $dn_i$, perubahan ln *W* dari persamaan (14.3) adalah $d\ln W = -\sum_i \ln(n_i/N)\,dn_i$. Di puncak, $d\ln W = 0$, tetapi $dn_i$ tidak bebas: kedua syarat menuntut $\sum dn_i = 0$ dan $\sum \varepsilon_i\,dn_i = 0$. Cara baku menangani syarat seperti ini adalah **pengali Lagrange**: tambahkan kedua syarat, masing-masing dikalikan tetapan yang belum diketahui, α dan −β,

$$
\sum_i \left[-\ln\frac{n_i}{N} + \alpha - \beta\varepsilon_i\right] dn_i = 0 .
$$

Sekarang setiap $dn_i$ boleh dianggap bebas, karena α dan β dapat dipilih sehingga kedua syarat terpenuhi. Agar jumlah ini nol untuk sembarang $dn_i$, setiap kurung harus nol: $\ln(n_i/N) = \alpha - \beta\varepsilon_i$, atau $n_i/N = e^{\alpha}e^{-\beta\varepsilon_i}$. Syarat $\sum n_i = N$ menentukan $e^{\alpha}$: $e^{-\alpha} = \sum_i e^{-\beta\varepsilon_i}$. Hasilnya adalah **sebaran Boltzmann**:

::: {.inti}
$$
p_i = \frac{n_i}{N} = \frac{e^{-\beta\varepsilon_i}}{q} , \qquad q = \sum_i e^{-\beta\varepsilon_i} , \qquad \beta = \frac{1}{kT} . \qquad \text{(14.4)}
$$

Pada kesetimbangan termal, fraksi molekul di keadaan berenergi $\varepsilon_i$ sebanding dengan **faktor Boltzmann** $e^{-\varepsilon_i/kT}$. Penyebut *q* disebut **fungsi partisi molekul**.
:::

Tetapan β ternyata adalah $1/kT$, dengan $k = 1{,}380\,649 \times 10^{-23}$ J K⁻¹ tetapan Boltzmann. Identifikasi ini dapat dibuktikan dengan beberapa cara; yang paling langsung adalah menghitung energi rata-rata gas monoatomik dengan sebaran ini dan mencocokkannya dengan $\tfrac32 kT$ dari teori kinetik (kita akan melakukannya di subbab 14.6). Cara lain, lewat $S = k\ln W$ dan $dS = dq_\text{rev}/T$, diberikan di subbab 14.7. Jadi suhu mendapat arti baru: **suhu adalah parameter yang menentukan bagaimana molekul tersebar di antara tingkat-tingkat energi**. Molekul tunggal tidak mempunyai suhu; suhu adalah sifat sebaran.

Bila beberapa keadaan mempunyai energi sama (tingkat **terdegenerasi**), keadaan-keadaan itu masing-masing mendapat faktor Boltzmann yang sama. Untuk tingkat dengan degenerasi $g_j$,

$$
\frac{N_j}{N} = \frac{g_j e^{-\varepsilon_j/kT}}{q} , \qquad q = \sum_{\text{tingkat } j} g_j e^{-\varepsilon_j/kT} , \qquad \frac{N_j}{N_{j'}} = \frac{g_j}{g_{j'}}\, e^{-(\varepsilon_j - \varepsilon_{j'})/kT} . \qquad \text{(14.5)}
$$

Perbandingan populasi dua tingkat hanya memerlukan selisih energinya, tanpa perlu menghitung *q*. Bila energi dinyatakan per mol, $kT$ diganti $RT$.

![Gambar 14.3 Sebaran Boltzmann pada tingkat-tingkat berjarak sama ε, pada tiga suhu. Pada suhu rendah hampir semua molekul di tingkat dasar; ketika suhu naik, populasi merambat ke tingkat yang lebih tinggi. Pada setiap suhu, tingkat yang lebih rendah selalu lebih padat.](fig/b14-boltzmann.png){width=94%}

Gambar 14.3 menunjukkan tiga ciri sebaran Boltzmann. Pertama, tingkat dasar selalu yang paling padat (untuk tingkat tanpa degenerasi), pada suhu berapa pun. Kedua, populasi turun eksponensial dengan energi, dan **skala** penurunannya adalah *kT*: tingkat yang berjarak jauh lebih kecil daripada *kT* hampir sama padatnya, sedangkan tingkat yang berjarak jauh lebih besar daripada *kT* hampir kosong. Ketiga, ketika $T \to \infty$, semua tingkat menjadi sama padat, tetapi tidak pernah terbalik; populasi terbalik (tingkat atas lebih padat) hanya dapat dibuat dengan cara bukan-termal, seperti dalam laser.

Karena itu, *kT* adalah tolok ukur energi yang paling penting dalam kimia. Pada 298,15 K,

$$
kT = 4{,}12 \times 10^{-21}\ \text{J} = 25{,}7\ \text{meV} , \qquad RT = 2{,}48\ \text{kJ mol}^{-1} , \qquad kT/hc = 207\ \text{cm}^{-1} .
$$

Tingkat rotasi molekul biasanya berjarak beberapa cm⁻¹ (jauh di bawah 207 cm⁻¹, banyak yang terisi), getaran 500–4000 cm⁻¹ (di atas, hampir semua di tingkat dasar), dan tingkat elektronik puluhan ribu cm⁻¹ (praktis kosong). Pengamatan sederhana ini sudah menjelaskan Gambar 3.7.

::: {.contoh}
**Contoh 14.4 · Tiga celah energi pada suhu kamar**

Hitung perbandingan populasi dua tingkat tanpa degenerasi pada 298,15 K bila selisih energinya (a) 1 kJ mol⁻¹, (b) 10 kJ mol⁻¹, (c) 50 kJ mol⁻¹.

**Penyelesaian.** Dengan $RT = 2{,}479$ kJ mol⁻¹: (a) $e^{-1/2{,}479} = 0{,}668$; (b) $e^{-10/2{,}479} = 0{,}0177$; (c) $e^{-50/2{,}479} = 1{,}74 \times 10^{-9}$.

**Memahami hasil.** Celah yang lebih kecil daripada *RT* hampir tidak membedakan populasi; celah beberapa kali *RT* sudah membuat tingkat atas jarang terisi; celah 20 kali *RT* membuatnya praktis kosong. Angka (c) adalah fraksi molekul yang mempunyai energi tambahan 50 kJ mol⁻¹, besarnya energi aktivasi reaksi kimia yang khas. Kita akan kembali ke angka ini di subbab 14.9 untuk menjelaskan mengapa laju reaksi sangat peka terhadap suhu.
:::

::: {.contoh}
**Contoh 14.5 · Atom natrium yang tereksitasi dalam nyala**

Dalam spektroskopi emisi nyala, cahaya kuning natrium (λ = 589 nm) dipancarkan oleh atom di keadaan 3p, yang mempunyai degenerasi 6, sedangkan keadaan dasar 3s mempunyai degenerasi 2. Hitung fraksi atom di keadaan 3p terhadap keadaan dasar pada 2000 K, 2500 K, dan 3000 K. Berapa persen perubahan intensitas emisi bila suhu nyala 2500 K naik 10 K?

**Gambaran fisis.** Intensitas emisi sebanding dengan banyaknya atom tereksitasi, yang ditentukan oleh faktor Boltzmann.

**Penyelesaian.** Energi foton $\varepsilon = hc/\lambda = (6{,}626 \times 10^{-34})(2{,}998 \times 10^8)/(589 \times 10^{-9}) = 3{,}37 \times 10^{-19}$ J. Dengan persamaan (14.5), $N_\text{3p}/N_\text{3s} = 3e^{-\varepsilon/kT}$:

| *T* (K) | 2000 | 2500 | 3000 |
|---|---|---|---|
| $N_\text{3p}/N_\text{3s}$ | $1{,}49 \times 10^{-5}$ | $1{,}71 \times 10^{-4}$ | $8{,}73 \times 10^{-4}$ |

Pada 2510 K perbandingannya 1,040 kali nilai pada 2500 K, jadi intensitas naik 4,0 persen.

**Memahami hasil.** Kurang dari satu atom per seribu yang tereksitasi, sehingga hampir semua atom tetap di keadaan dasar dan dapat **menyerap** cahaya 589 nm. Inilah alasan spektroskopi serapan atom (AAS) lebih peka dan lebih stabil daripada emisi nyala: serapan bergantung pada populasi keadaan dasar yang hampir tidak terpengaruh suhu, sedangkan emisi bergantung pada faktor Boltzmann yang berubah 4 persen untuk setiap 10 K.
:::

::: {.kuis}
**Kuis cepat 14.2** Pada suhu yang sangat tinggi, apakah populasi tingkat tereksitasi dapat melebihi populasi tingkat dasar (keduanya tanpa degenerasi)? Bagaimana jawabannya bila tingkat tereksitasi berdegenerasi 3?
:::


## 14.3 Fungsi partisi molekul

Penyebut sebaran Boltzmann,

$$
q = \sum_{\text{keadaan } i} e^{-\varepsilon_i/kT} = \sum_{\text{tingkat } j} g_j e^{-\varepsilon_j/kT} , \qquad \text{(14.6)}
$$

tampaknya hanya faktor normalisasi. Ternyata ia jauh lebih penting: setelah *q* diketahui sebagai fungsi suhu (dan volume), **semua** besaran termodinamika dapat dihitung darinya. Sebelum sampai ke sana, kita perlu memahami artinya.

### Arti fisis: banyaknya keadaan yang terjangkau

Ukur semua energi dari tingkat dasar, sehingga $\varepsilon_0 = 0$. Pada $T \to 0$, semua faktor Boltzmann kecuali milik keadaan dasar menuju nol, sehingga $q \to g_0$, degenerasi tingkat dasar (biasanya 1). Pada $T \to \infty$, semua faktor Boltzmann menuju 1, sehingga *q* menuju banyaknya seluruh keadaan, yang bisa tak berhingga. Di antara kedua batas itu, *q* kira-kira menghitung **banyaknya keadaan yang terjangkau secara termal**, yaitu yang energinya tidak jauh di atas *kT*. Bila *q* = 1, molekul praktis hanya mengenal keadaan dasar; bila *q* = $10^7$, ada sekitar sepuluh juta keadaan yang ikut terisi.

**Sistem dua tingkat.** Contoh paling sederhana adalah molekul dengan dua keadaan, berenergi 0 dan ε:

$$
q = 1 + e^{-\varepsilon/kT} . \qquad \text{(14.7)}
$$

Untuk $\varepsilon/kT$ = 10, 1, dan 0,1, nilai *q* adalah 1,000 05; 1,368; dan 1,905. Batas atasnya 2: dua keadaan, keduanya sama padat. **Osilator harmonik** dengan tingkat $0, \varepsilon, 2\varepsilon, \ldots$ memberi deret geometri

$$
q = 1 + e^{-\varepsilon/kT} + e^{-2\varepsilon/kT} + \cdots = \frac{1}{1 - e^{-\varepsilon/kT}} , \qquad \text{(14.8)}
$$

yang terus naik tanpa batas, dan untuk $kT \gg \varepsilon$ mendekati $kT/\varepsilon$: banyaknya anak tangga di bawah *kT*. Gambar 14.4 membandingkan keduanya.

![Gambar 14.4 Fungsi partisi sistem dua tingkat (energi 0 dan ε) dan osilator harmonik (0, ε, 2ε, …) terhadap $kT/\varepsilon$. Pada suhu rendah keduanya 1. Sistem dua tingkat jenuh di 2; osilator terus naik dan mendekati garis klasik $kT/\varepsilon$.](fig/b14-q.png){width=80%}

### Energi rata-rata dari *q*

Energi rata-rata satu molekul adalah $\langle\varepsilon\rangle = \sum_i \varepsilon_i p_i = (1/q)\sum_i \varepsilon_i e^{-\beta\varepsilon_i}$. Jumlah di pembilang adalah turunan *q* terhadap β dengan tanda minus, karena $d(e^{-\beta\varepsilon_i})/d\beta = -\varepsilon_i e^{-\beta\varepsilon_i}$. Jadi

::: {.inti}
$$
\langle\varepsilon\rangle = -\frac{1}{q}\frac{\partial q}{\partial\beta} = -\frac{\partial\ln q}{\partial\beta} = kT^2\frac{\partial\ln q}{\partial T} . \qquad \text{(14.9)}
$$
:::

Rumus ini adalah contoh pertama bagaimana *q* menyimpan informasi termodinamika: cukup turunkan logaritmanya. Untuk sistem dua tingkat, $\langle\varepsilon\rangle = \varepsilon e^{-\beta\varepsilon}/(1 + e^{-\beta\varepsilon}) = \varepsilon/(e^{\beta\varepsilon} + 1)$, yang naik dari 0 ke ε/2.

### Molekul yang energinya terpisah

Energi molekul dapat dipisahkan, dengan pendekatan yang baik, menjadi bagian-bagian yang bebas satu sama lain: $\varepsilon = \varepsilon^\text{T} + \varepsilon^\text{R} + \varepsilon^\text{V} + \varepsilon^\text{E}$ (translasi, rotasi, getaran, elektronik). Karena eksponen sebuah jumlah adalah hasil kali eksponen, dan setiap bagian dijumlah atas bilangan kuantumnya sendiri, fungsi partisinya menjadi **hasil kali**:

$$
q = q^\text{T}\,q^\text{R}\,q^\text{V}\,q^\text{E} , \qquad \ln q = \ln q^\text{T} + \ln q^\text{R} + \ln q^\text{V} + \ln q^\text{E} . \qquad \text{(14.10)}
$$

Karena besaran termodinamika bergantung pada ln *q*, setiap jenis gerak menyumbang **secara terpisah** pada *U*, *C*$_V$, dan *S*. Inilah alasan kita dapat membicarakan "sumbangan getaran pada kapasitas kalor" seolah-olah getaran adalah zat tersendiri.

Fungsi partisi **elektronik** biasanya paling sederhana. Tingkat elektronik tereksitasi umumnya berjarak puluhan ribu cm⁻¹, jauh di atas *kT*, sehingga $q^\text{E} = g_0$, degenerasi keadaan dasar: 1 untuk kebanyakan molekul, 3 untuk O₂ (keadaan triplet), 2 untuk atom halogen dengan subtingkat lain yang jauh. Beberapa molekul mempunyai tingkat tereksitasi yang dekat, dan untuk mereka $q^\text{E}$ bergantung pada suhu, seperti dalam contoh berikut.

::: {.contoh}
**Contoh 14.6 · Fungsi partisi elektronik NO**

Keadaan dasar elektronik nitrogen monoksida terbelah menjadi dua tingkat, masing-masing berdegenerasi 2, yang berjarak 121,1 cm⁻¹. Hitung $q^\text{E}$ dan fraksi molekul di tingkat atas pada 50 K, 298,15 K, dan 1000 K.

**Penyelesaian.** $q^\text{E} = 2 + 2e^{-\varepsilon/kT}$, dengan $\varepsilon/k = hc\tilde\nu/k = (1{,}4388\ \text{cm K})(121{,}1\ \text{cm}^{-1}) = 174{,}2$ K. Fraksi di tingkat atas $= 2e^{-\varepsilon/kT}/q^\text{E}$:

| *T* (K) | 50 | 298,15 | 1000 |
|---|---|---|---|
| $q^\text{E}$ | 2,061 | 3,115 | 3,680 |
| fraksi tingkat atas | 0,030 | 0,358 | 0,457 |

**Memahami hasil.** Pada 50 K hampir semua molekul di tingkat bawah; pada suhu kamar lebih dari sepertiga di tingkat atas; pada suhu tinggi fraksinya mendekati 1/2 tetapi tidak pernah melewatinya. Perubahan populasi ini menyerap energi, sehingga NO mempunyai kapasitas kalor tambahan yang memuncak di sekitar 73 K (puncak Schottky, Soal 21). Sumbangan elektronik ini juga harus diperhitungkan bila entropi NO dihitung dari spektroskopi.
:::

### Dari satu molekul ke seluruh sistem

Fungsi partisi molekul *q* menyangkut satu molekul. Untuk *N* molekul yang tidak berinteraksi, energi sistem adalah jumlah energi molekul, sehingga dengan alasan yang sama seperti persamaan (14.10), fungsi partisi sistem (disebut **fungsi partisi kanonik** *Q*) adalah hasil kali *N* buah *q*, dengan satu koreksi penting:

$$
Q = q^N \quad (\text{molekul terbedakan}) , \qquad Q = \frac{q^N}{N!} \quad (\text{molekul tak terbedakan}) . \qquad \text{(14.11)}
$$

Molekul di dalam kristal **terbedakan** oleh tempatnya di kisi: menukar energi atom di pojok kiri dan pojok kanan menghasilkan keadaan mikro baru. Molekul gas **tak terbedakan**: menukar dua molekul identik yang bebas bergerak tidak menghasilkan keadaan baru, sehingga hitungan $q^N$ terlalu besar sebanyak *N*! kali. Faktor *N*! ini, yang tampak seperti detail, ternyata menentukan apakah entropi gas bersifat ekstensif, dan tanpanya kita akan memperoleh paradoks Gibbs (Soal 24).

Energi dalam sistem *N* molekul adalah *N* kali energi rata-rata, dan dari persamaan (14.9) dan (14.11), keduanya dapat ditulis dengan *Q*: $U - U(0) = -(\partial\ln Q/\partial\beta)_V$. Di sini *U*(0) adalah energi dalam pada *T* = 0, ketika semua molekul di keadaan dasar. Faktor *N*! tidak bergantung pada β, sehingga tidak mempengaruhi energi; ia hanya mempengaruhi entropi dan energi bebas.

::: {.kuis}
**Kuis cepat 14.3** Fungsi partisi suatu molekul pada 300 K adalah 1,0001. Apa artinya secara fisis? Kira-kira berapa besar sumbangan molekul itu pada kapasitas kalor?
:::


## 14.4 Fungsi partisi translasi

Gerak translasi adalah gerak seluruh molekul di dalam wadah. Dari *Kimia Kuantum*, partikel bermassa *m* di dalam kotak satu dimensi sepanjang *L* mempunyai tingkat energi $\varepsilon_n = n^2h^2/(8mL^2)$, dengan *n* = 1, 2, 3, …. Untuk molekul di wadah ukuran laboratorium, jarak antartingkat ini luar biasa kecil: untuk H₂ dalam kotak 1 cm, tingkat terendah setara dengan $4 \times 10^{-14}$ K. Karena itu, pada suhu berapa pun yang dapat dicapai di laboratorium, sangat banyak tingkat yang terisi, dan jumlah atas *n* dapat diganti integral:

$$
q_x = \sum_{n=1}^\infty e^{-n^2h^2/8mL^2kT} \approx \int_0^\infty e^{-n^2h^2/8mL^2kT}\,dn = \left(\frac{2\pi mkT}{h^2}\right)^{1/2}L .
$$

(Integralnya adalah integral Gauss, $\int_0^\infty e^{-an^2}dn = \tfrac12\sqrt{\pi/a}$.) Gerak dalam tiga arah bebas satu sama lain, sehingga $q^\text{T} = q_xq_yq_z$, dan $L_xL_yL_z = V$:

::: {.inti}
$$
q^\text{T} = \frac{V}{\Lambda^3} , \qquad \Lambda = \frac{h}{(2\pi mkT)^{1/2}} . \qquad \text{(14.12)}
$$

Panjang Λ disebut **panjang gelombang termal**. Fungsi partisi translasi adalah banyaknya kubus bersisi Λ yang muat di dalam wadah.
:::

Panjang gelombang termal kira-kira sama dengan panjang gelombang de Broglie molekul yang bergerak dengan kecepatan termal khas. Ia mengecil bila molekul makin berat atau suhu makin tinggi. Rumus (14.12) mempunyai tafsiran yang indah: molekul dapat dibayangkan sebagai "gumpalan gelombang" berukuran Λ, dan banyaknya keadaan translasi yang terjangkau adalah banyaknya cara meletakkan gumpalan itu di dalam wadah.

::: {.contoh}
**Contoh 14.7 · Panjang gelombang termal dan fungsi partisi argon**

Hitung Λ dan $q^\text{T}$ untuk atom argon (*M* = 39,948 g mol⁻¹) pada 298,15 K (a) di dalam wadah 1 cm³, dan (b) per atom dalam gas bertekanan 1 bar.

**Penyelesaian.** Massa satu atom $m = (39{,}948)(1{,}6605 \times 10^{-27}\ \text{kg}) = 6{,}634 \times 10^{-26}$ kg. Maka $2\pi mkT = 1{,}716 \times 10^{-45}$ kg J dan

$$
\Lambda = \frac{6{,}626 \times 10^{-34}}{(1{,}716 \times 10^{-45})^{1/2}} = 1{,}600 \times 10^{-11}\ \text{m} = 16{,}0\ \text{pm} .
$$

(a) $q^\text{T} = (1{,}00 \times 10^{-6}\ \text{m}^3)/(1{,}600 \times 10^{-11}\ \text{m})^3 = 2{,}44 \times 10^{26}$.

(b) Pada 1 bar, volume rata-rata per atom adalah $V/N = kT/p = 4{,}12 \times 10^{-26}$ m³, sehingga $q^\text{T}/N = (4{,}12 \times 10^{-26})/(4{,}09 \times 10^{-33}) = 1{,}01 \times 10^7$.

**Memahami hasil.** Setiap atom argon mempunyai sekitar sepuluh juta keadaan translasi terjangkau "untuk dirinya sendiri". Peluang dua atom memperebutkan keadaan yang sama sangat kecil, dan inilah syarat agar pembagian dengan *N*! dalam persamaan (14.11) sah: kita dapat menghitung semua susunan lalu membagi dengan banyaknya cara menukar atom, tanpa khawatir ada dua atom di keadaan yang sama. Panjang gelombang termal 16 pm juga jauh lebih kecil daripada jarak rata-rata antaratom, $(kT/p)^{1/3} = 3{,}45$ nm, sehingga atom berperilaku seperti bola klasik.
:::

Syarat $q^\text{T}/N \gg 1$, atau $\Lambda \ll (V/N)^{1/3}$, adalah batas keberlakuan fisika klasik untuk gas. Ia gagal bila gas sangat dingin, sangat rapat, atau partikelnya sangat ringan. Helium cair pada 4,2 K mempunyai $\Lambda = 0{,}43$ nm, sedikit lebih besar daripada jarak antaratomnya (0,38 nm): gelombang atom-atomnya saling tumpang-tindih, dan helium di bawah 2,2 K memperlihatkan sifat kuantum yang aneh seperti superfluiditas. Elektron di dalam logam pada suhu kamar mempunyai $\Lambda = 4{,}3$ nm, sekitar dua puluh kali jarak antaratom tembaga, sehingga "gas elektron" di dalam logam sama sekali tidak klasik (Soal 31). Untuk semua gas molekul pada suhu dan tekanan biasa, syarat klasik terpenuhi dengan sangat baik.

::: {.kuis}
**Kuis cepat 14.4** Bagaimana $q^\text{T}$ berubah bila (a) volume dilipatduakan, (b) suhu dilipatduakan, (c) argon diganti helium pada suhu dan volume yang sama?
:::


## 14.5 Fungsi partisi rotasi, getaran, dan elektronik

### Rotasi

Molekul diatomik dapat dibayangkan sebagai **rotor tegar**. Dari *Kimia Kuantum*, tingkat energinya $\varepsilon_J = hcBJ(J+1)$, dengan *J* = 0, 1, 2, … dan degenerasi $2J + 1$; *B* adalah tetapan rotasi (dalam cm⁻¹) yang dibaca dari spektrum gelombang mikro atau inframerah. Fungsi partisinya

$$
q^\text{R} = \sum_{J=0}^\infty (2J+1)e^{-hcBJ(J+1)/kT} .
$$

Kita definisikan **suhu rotasi karakteristik** $\theta_\text{R} = hcB/k$. Untuk hampir semua molekul kecuali yang mengandung hidrogen, $\theta_\text{R}$ hanya beberapa kelvin atau kurang, sehingga pada suhu kamar banyak tingkat yang terisi dan jumlah dapat diganti integral. Dengan substitusi $x = J(J+1)$, $dx = (2J+1)\,dJ$, integralnya langsung:

::: {.inti}
$$
q^\text{R} = \frac{kT}{\sigma hcB} = \frac{T}{\sigma\theta_\text{R}} \qquad (T \gg \theta_\text{R}) . \qquad \text{(14.13)}
$$

**Bilangan simetri** σ adalah 1 untuk molekul diatomik heteronuklir (HCl, CO) dan 2 untuk homonuklir (N₂, O₂, Cl₂).
:::

Mengapa σ? Memutar molekul homonuklir 180° menghasilkan susunan yang tidak dapat dibedakan dari semula. Mekanika kuantum (lewat aturan simetri inti identik yang dibahas di *Kimia Kuantum*) menyatakan bahwa hanya separuh tingkat rotasi yang benar-benar ada untuk molekul seperti itu, sehingga jumlah atas semua *J* menghitung dua kali terlalu banyak. Untuk molekul non-linear berlaku rumus serupa dengan tiga tetapan rotasi *A*, *B*, *C*:

$$
q^\text{R} = \frac{\sqrt\pi}{\sigma}\left(\frac{kT}{hc}\right)^{3/2}\frac{1}{\sqrt{ABC}} , \qquad \text{(14.14)}
$$

dengan σ banyaknya rotasi yang menghasilkan susunan tak terbedakan: 2 untuk H₂O, 3 untuk NH₃, 12 untuk CH₄ dan benzena. Untuk H₂O pada 298 K ($A = 27{,}88$, $B = 14{,}51$, $C = 9{,}28$ cm⁻¹), $q^\text{R} = 43{,}1$.

![Gambar 14.5 Sebaran populasi tingkat rotasi HCl pada 298,15 K dan 1000 K. Faktor degenerasi $2J + 1$ naik dengan *J*, sedangkan faktor Boltzmann turun; hasil kalinya memuncak di *J* = 3 pada suhu kamar dan bergeser ke *J* yang lebih tinggi ketika suhu naik.](fig/b14-rotasi.png){width=82%}

::: {.contoh}
**Contoh 14.8 · Populasi rotasi HCl**

Untuk HCl, *B* = 10,59 cm⁻¹. Hitung $\theta_\text{R}$, $q^\text{R}$ pada 298,15 K, dan fraksi molekul di tingkat *J* = 0 sampai 5. Tingkat mana yang paling padat?

**Penyelesaian.** $\theta_\text{R} = (1{,}4388\ \text{cm K})(10{,}59\ \text{cm}^{-1}) = 15{,}24$ K, sehingga dengan σ = 1, $q^\text{R} = 298{,}15/15{,}24 = 19{,}6$. (Penjumlahan langsung memberi 19,9; selisihnya hilang bila ditambah koreksi kecil $+\tfrac13$, yang muncul dari perbedaan jumlah dan integral.) Fraksi di setiap tingkat adalah $(2J+1)e^{-J(J+1)\theta_\text{R}/T}/q^\text{R}$:

| *J* | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| fraksi | 0,050 | 0,136 | 0,185 | 0,190 | 0,163 | 0,119 |

Tingkat paling padat adalah *J* = 3. Secara umum, dengan menurunkan $(2J+1)e^{-J(J+1)\theta_\text{R}/T}$ terhadap *J* dan menyamakannya dengan nol, $J_\text{maks} = (T/2\theta_\text{R})^{1/2} - \tfrac12 = 2{,}6$.

**Memahami hasil.** Tingkat dasar *J* = 0 justru hanya berisi 5 persen molekul, karena degenerasinya hanya 1, sedangkan *J* = 3 mempunyai tujuh keadaan. Sebaran ini terlihat langsung dalam spektrum inframerah HCl: garis-garis cabang P dan R paling kuat di sekitar *J* = 3, dan melemah ke kedua arah (Gambar 14.5). Dari letak garis terkuat, suhu gas dapat ditaksir, cara yang dipakai untuk mengukur suhu nyala dan atmosfer planet.
:::

### Getaran

Getaran molekul diatomik didekati dengan **osilator harmonik** berbilangan gelombang $\tilde\nu$. Tingkat energinya $(v + \tfrac12)hc\tilde\nu$; bila energi diukur dari tingkat dasar (energi titik nol $\tfrac12 hc\tilde\nu$ dimasukkan ke *U*(0)), tingkatnya $0, hc\tilde\nu, 2hc\tilde\nu, \ldots$, dan fungsi partisinya adalah deret geometri (14.8):

::: {.inti}
$$
q^\text{V} = \frac{1}{1 - e^{-\theta_\text{V}/T}} , \qquad \theta_\text{V} = \frac{hc\tilde\nu}{k} . \qquad \text{(14.15)}
$$
:::

Suhu getaran karakteristik $\theta_\text{V}$ biasanya ribuan kelvin: 6332 K untuk H₂, 4303 K untuk HCl, 3393 K untuk N₂, 2273 K untuk O₂. Untuk molekul-molekul ini $q^\text{V}$ pada suhu kamar hampir tepat 1: getaran "membeku" di tingkat dasar. Hanya molekul dengan atom berat dan ikatan lemah, seperti Cl₂ (805 K), Br₂ (468 K), dan I₂ (309 K), yang getarannya cukup terisi pada suhu kamar. Molekul poliatomik mempunyai beberapa mode getaran (3*N* − 5 untuk molekul linear, 3*N* − 6 untuk non-linear), dan $q^\text{V}$ adalah hasil kali fungsi partisi semua mode.

::: {.contoh}
**Contoh 14.9 · Getaran I₂ dan N₂ pada suhu kamar**

Hitung $q^\text{V}$ dan fraksi molekul di tingkat getaran *v* = 0, 1, 2 untuk I₂ ($\tilde\nu$ = 214,5 cm⁻¹) dan N₂ ($\tilde\nu$ = 2358,6 cm⁻¹) pada 298,15 K.

**Penyelesaian.** Untuk I₂, $\theta_\text{V} = (1{,}4388)(214{,}5) = 308{,}6$ K, $e^{-\theta_\text{V}/T} = 0{,}355$, dan $q^\text{V} = 1/(1 - 0{,}355) = 1{,}551$. Fraksi di tingkat *v* adalah $(1 - e^{-\theta_\text{V}/T})e^{-v\theta_\text{V}/T}$: 0,645; 0,229; 0,081.

Untuk N₂, $\theta_\text{V} = 3393$ K, $e^{-\theta_\text{V}/T} = 1{,}14 \times 10^{-5}$, dan $q^\text{V} = 1{,}000\,011$. Fraksi di *v* = 1 hanya $1{,}1 \times 10^{-5}$, satu dari hampir sembilan puluh ribu molekul.

**Memahami hasil.** Sepertiga molekul iodin bergetar di tingkat tereksitasi pada suhu kamar, sedangkan nitrogen praktis tidak. Perbedaan ini terlihat dalam spektrum serapan I₂ yang dipanaskan: muncul "pita panas" dari molekul yang berangkat dari *v* = 1. Ia juga akan menentukan kapasitas kalor kedua gas di subbab 14.6.
:::

### Elektronik dan rangkuman

Seperti dibahas di subbab 14.3, $q^\text{E}$ biasanya sama dengan degenerasi keadaan dasar. Dengan semua bagian ini, fungsi partisi molekul diatomik pada suhu biasa adalah

$$
q = \frac{V}{\Lambda^3}\cdot\frac{T}{\sigma\theta_\text{R}}\cdot\frac{1}{1 - e^{-\theta_\text{V}/T}}\cdot g_0 . \qquad \text{(14.16)}
$$

Semua parameternya, massa, *B*, $\tilde\nu$, dan $g_0$, diperoleh dari spektroskopi. Inilah arti pernyataan bahwa termodinamika statistik menghitung sifat termodinamika **dari spektrum**.

Tabel 14.1 merangkum besaran-besaran untuk beberapa molekul. Perhatikan urutan besarnya: *q*$^\text{T}$/*N* jutaan, *q*$^\text{R}$ puluhan sampai ribuan, *q*$^\text{V}$ hampir 1 kecuali untuk molekul berat.

Tabel 14.1 Suhu karakteristik dan fungsi partisi pada 298,15 K dan 1 bar.

| Molekul | $\theta_\text{R}$ (K) | $\theta_\text{V}$ (K) | $q^\text{T}/N$ | $q^\text{R}$ | $q^\text{V}$ |
|---|---|---|---|---|---|
| H₂ | 87,6 | 6332 | $1{,}14 \times 10^5$ | 1,7* | 1,000 |
| HCl | 15,24 | 4303 | $8{,}77 \times 10^6$ | 19,6 | 1,000 |
| N₂ | 2,875 | 3393 | $5{,}91 \times 10^6$ | 51,9 | 1,000 |
| CO | 2,778 | 3122 | $5{,}90 \times 10^6$ | 107,3 | 1,000 |
| O₂ | 2,080 | 2273 | $7{,}21 \times 10^6$ | 71,7 | 1,000 |
| Cl₂ | 0,351 | 805 | $2{,}38 \times 10^7$ | 425 | 1,072 |
| I₂ | 0,054 | 309 | $1{,}61 \times 10^8$ | 2773 | 1,551 |

*Untuk H₂, $T/\theta_\text{R}$ hanya 3,4, sehingga rumus suhu tinggi (14.13) kurang teliti; penjumlahan langsung memberi 1,88.

::: {.kuis}
**Kuis cepat 14.5** Mengapa $q^\text{R}$ CO (107) kira-kira dua kali $q^\text{R}$ N₂ (52), padahal kedua molekul mempunyai massa dan panjang ikatan yang hampir sama?
:::


## 14.6 Energi dalam dan kapasitas kalor

Dengan fungsi partisi di tangan, kita dapat menghitung besaran termodinamika pertama. Untuk satu mol molekul ($N = N_\text{A}$), dari persamaan (14.9),

::: {.inti}
$$
U_\text{m} - U_\text{m}(0) = N_\text{A}\langle\varepsilon\rangle = -N_\text{A}\left(\frac{\partial\ln q}{\partial\beta}\right)_V , \qquad C_{V,\text{m}} = \left(\frac{\partial U_\text{m}}{\partial T}\right)_V . \qquad \text{(14.17)}
$$
:::

Karena ln *q* adalah jumlah sumbangan translasi, rotasi, getaran, dan elektronik, energi dalam dan kapasitas kalor juga.

**Translasi.** Dari (14.12), $q^\text{T} = V(2\pi m/h^2\beta)^{3/2}$, sehingga $\ln q^\text{T} = -\tfrac32\ln\beta + (\text{suku tanpa }\beta)$ dan

$$
\langle\varepsilon^\text{T}\rangle = \frac{3}{2\beta} , \qquad U^\text{T}_\text{m} = \tfrac32 RT , \qquad C^\text{T}_{V,\text{m}} = \tfrac32 R .
$$

Teori kinetik gas (Bab 1 dan subbab 3.9) memberi $\langle\varepsilon^\text{T}\rangle = \tfrac32 kT$. Kedua hasil hanya cocok bila $\beta = 1/kT$: inilah bukti identifikasi β yang dijanjikan di subbab 14.2.

**Rotasi.** Dari (14.13), $q^\text{R} \propto 1/\beta$ untuk molekul linear, sehingga $\langle\varepsilon^\text{R}\rangle = kT$ dan $C^\text{R}_{V,\text{m}} = R$. Untuk molekul non-linear, $q^\text{R} \propto \beta^{-3/2}$, sehingga $C^\text{R}_{V,\text{m}} = \tfrac32 R$. Keduanya adalah nilai ekuipartisi: $\tfrac12 R$ untuk setiap sumbu putar.

**Getaran.** Dari (14.15), $\ln q^\text{V} = -\ln(1 - e^{-\beta hc\tilde\nu})$, sehingga

$$
U^\text{V}_\text{m} = \frac{R\theta_\text{V}}{e^{\theta_\text{V}/T} - 1} , \qquad C^\text{V}_{V,\text{m}} = R\left(\frac{\theta_\text{V}}{T}\right)^2\frac{e^{\theta_\text{V}/T}}{(e^{\theta_\text{V}/T} - 1)^2} . \qquad \text{(14.18)}
$$

Bentuk terakhir disebut **fungsi Einstein**. Pada suhu tinggi ($T \gg \theta_\text{V}$) ia mendekati *R*, nilai ekuipartisi untuk satu mode getaran (energi kinetik ditambah energi potensial). Pada suhu rendah ia turun ke nol secara eksponensial. Gambar 14.6 menempatkan beberapa molekul pada kurva ini.

![Gambar 14.6 Kapasitas kalor getaran (fungsi Einstein) terhadap $T/\theta_\text{V}$. Titik-titik menunjukkan letak beberapa molekul diatomik pada 298 K. Getaran H₂, N₂, dan O₂ masih "membeku"; getaran I₂ sudah hampir menyumbang penuh.](fig/b14-einstein.png){width=82%}

Kini Gambar 3.7 terjelaskan sepenuhnya. Ekuipartisi menganggap setiap derajat kebebasan menyumbang tanpa syarat, karena ia adalah batas klasik ketika jarak antartingkat jauh lebih kecil daripada *kT*. Mekanika kuantum menambahkan syaratnya: suatu gerak hanya menyumbang bila tingkat-tingkat energinya terjangkau. Rotasi H₂ "bangun" di sekitar $\theta_\text{R} = 88$ K, getaran di sekitar beberapa ribu kelvin. Kegagalan ekuipartisi untuk kapasitas kalor gas, yang membingungkan fisikawan akhir abad ke-19, adalah salah satu petunjuk pertama bahwa energi terkuantisasi.

::: {.contoh}
**Contoh 14.10 · Kapasitas kalor gas klorin**

Hitung $C_{V,\text{m}}$ dan $C_{p,\text{m}}$ Cl₂ ($\tilde\nu$ = 559,7 cm⁻¹) pada 298,15 K, dan bandingkan dengan nilai terukur $C_{p,\text{m}} = 33{,}91$ J K⁻¹ mol⁻¹.

**Penyelesaian.** $\theta_\text{V} = (1{,}4388)(559{,}7) = 805{,}3$ K, sehingga $\theta_\text{V}/T = 2{,}701$. Fungsi Einstein: $(2{,}701)^2 e^{2{,}701}/(e^{2{,}701} - 1)^2 = 0{,}563$. Jadi

$$
C_{V,\text{m}} = \tfrac32 R + R + 0{,}563R = (12{,}47 + 8{,}31 + 4{,}68)\ \text{J K}^{-1}\,\text{mol}^{-1} = 25{,}47\ \text{J K}^{-1}\,\text{mol}^{-1} ,
$$

dan $C_{p,\text{m}} = C_{V,\text{m}} + R = 33{,}78$ J K⁻¹ mol⁻¹, berbeda 0,4 persen dari nilai terukur.

**Memahami hasil.** Getaran Cl₂ menyumbang lebih dari separuh nilai klasiknya, sehingga $C_{V,\text{m}}$ jatuh di antara $\tfrac52 R = 20{,}8$ (tanpa getaran) dan $\tfrac72 R = 29{,}1$ (getaran penuh). Sisa selisih kecil berasal dari anharmonisitas getaran. Cara yang sama untuk H₂O (tiga mode: 3657, 1595, 3756 cm⁻¹) memberi $C_{p,\text{m}} = 33{,}48$ J K⁻¹ mol⁻¹ (terukur 33,58), dan untuk CO₂ (empat mode: 1333, 667 dua kali, 2349 cm⁻¹) memberi 37,15 (terukur 37,11).
:::

### Padatan Einstein

Pada 1907, Einstein memakai gagasan yang sama untuk padatan. Ia membayangkan setiap atom dalam kristal sebagai osilator yang bergetar di sekitar tempatnya, dalam tiga arah, dengan satu frekuensi yang sama. Satu mol atom berarti $3N_\text{A}$ osilator, sehingga

$$
C_{V,\text{m}} = 3R\left(\frac{\theta_\text{E}}{T}\right)^2\frac{e^{\theta_\text{E}/T}}{(e^{\theta_\text{E}/T} - 1)^2} , \qquad \text{(14.19)}
$$

dengan $\theta_\text{E}$ suhu Einstein padatan itu. Pada suhu tinggi, $C_{V,\text{m}} \to 3R = 24{,}9$ J K⁻¹ mol⁻¹, **hukum Dulong–Petit** yang sudah dikenal sejak 1819. Pada suhu rendah, kapasitas kalor turun ke nol, sesuai pengamatan dan sesuai hukum ketiga (subbab 6.6).

::: {.contoh}
**Contoh 14.11 · Tembaga dan intan**

Tembaga dapat didekati dengan $\theta_\text{E} = 240$ K, intan dengan $\theta_\text{E} = 1320$ K. Hitung $C_{V,\text{m}}$ tembaga pada 298 K, 100 K, 50 K, dan 20 K, serta intan pada 298 K.

**Penyelesaian.** Dengan persamaan (14.19):

| Zat, *T* | Cu, 298 K | Cu, 100 K | Cu, 50 K | Cu, 20 K | intan, 298 K |
|---|---|---|---|---|---|
| $C_{V,\text{m}}$ (J K⁻¹ mol⁻¹) | 23,6 | 15,8 | 4,81 | 0,022 | 5,98 |

**Memahami hasil.** Tembaga pada suhu kamar hampir mencapai Dulong–Petit (terukur $C_{p,\text{m}} = 24{,}4$). Intan, dengan atom ringan dan ikatan sangat kaku, mempunyai $\theta_\text{E}$ jauh di atas suhu kamar, sehingga kapasitas kalornya hanya seperempat nilai klasik (terukur 6,1). Inilah anomali yang dijelaskan Einstein. Pada suhu sangat rendah, model Einstein meramalkan penurunan yang terlalu cepat (0,022 pada 20 K, padahal terukur sekitar 0,46), karena kristal sebenarnya mempunyai getaran berfrekuensi rendah yang tetap terisi. Model Debye (1912), yang memakai sebaran frekuensi, memperbaikinya dan memberi hukum $C_V \propto T^3$ yang dipakai untuk ekstrapolasi entropi ke 0 K di subbab 6.6.
:::

::: {.kuis}
**Kuis cepat 14.6** Gas mana yang $C_{V,\text{m}}$-nya pada suhu kamar paling dekat dengan $\tfrac52 R$: H₂, Cl₂, atau I₂? Mana yang paling jauh? Jelaskan dengan Gambar 14.6.
:::


## 14.7 Entropi statistik

Rumus Boltzmann $S = k\ln W$ menghubungkan entropi dengan bobot konfigurasi dominan. Dengan persamaan (14.3) dan sebaran Boltzmann, kita dapat menuliskannya dengan fungsi partisi. Untuk molekul terbedakan, $S = k\ln W = -Nk\sum_i p_i\ln p_i$. Dari (14.4), $-\ln p_i = \beta\varepsilon_i + \ln q$, sehingga $-\sum p_i\ln p_i = \beta\langle\varepsilon\rangle + \ln q$ dan

$$
S = \frac{U - U(0)}{T} + Nk\ln q \qquad (\text{terbedakan}) .
$$

Untuk molekul tak terbedakan, ln *q*$^N$ diganti ln($q^N/N!$), dan dengan Stirling $\ln N! = N\ln N - N$:

::: {.inti}
$$
S = \frac{U - U(0)}{T} + k\ln Q = \frac{U - U(0)}{T} + Nk\ln\frac{q}{N} + Nk \qquad (\text{gas}) . \qquad \text{(14.20)}
$$

Entropi terdiri atas dua bagian: energi termal dibagi suhu, dan logaritma banyaknya keadaan terjangkau per molekul.
:::

Rumus ini sekaligus membuktikan hukum ketiga dari sisi molekul. Pada $T \to 0$, semua molekul di keadaan dasar: $U = U(0)$ dan $q = g_0$. Bila keadaan dasar tidak terdegenerasi, $g_0 = 1$ dan $S = 0$ (untuk kristal, dengan rumus terbedakan). Bila keadaan dasar terdegenerasi, atau bila molekul membeku dalam susunan acak, entropi tidak nol pada 0 K, dan kita akan bertemu kasus ini sebentar lagi.

Rumus (14.20) juga memberi bukti kedua bahwa $\beta = 1/kT$. Bila sistem menyerap kalor reversibel $dq_\text{rev}$ pada volume tetap, populasi bergeser dan dari rumus ini $dS = k\beta\,dU = k\beta\,dq_\text{rev}$. Termodinamika klasik menuntut $dS = dq_\text{rev}/T$; keduanya cocok hanya bila $k\beta = 1/T$.

### Rumus Sackur–Tetrode

Untuk gas monoatomik, hanya translasi yang berperan. Dengan $U - U(0) = \tfrac32 NkT$ dan $q = V/\Lambda^3$, persamaan (14.20) untuk satu mol menjadi

::: {.inti}
$$
S_\text{m} = R\ln\left(\frac{e^{5/2}\,V_\text{m}}{N_\text{A}\Lambda^3}\right) = R\left[\ln\frac{kT}{p\Lambda^3} + \frac52\right] . \qquad \text{(14.21)}
$$

Inilah **rumus Sackur–Tetrode** (1912), yang memberi entropi mutlak gas monoatomik ideal dari massa atom, suhu, dan tekanan saja.
:::

Rumus ini memuat semua yang sudah kita ketahui tentang entropi gas ideal dari Bab 6. Karena $\Lambda^3 \propto T^{-3/2}$, entropi naik sebesar $\tfrac52 R\ln(T_2/T_1) = C_{p,\text{m}}\ln(T_2/T_1)$ bila gas dipanaskan pada tekanan tetap, dan naik sebesar $R\ln(p_1/p_2)$ bila tekanannya diturunkan, persis seperti subbab 6.2. Yang baru adalah **tetapan** di dalamnya, yang memuat tetapan Planck: entropi mutlak tidak dapat dihitung dengan fisika klasik.

::: {.contoh}
**Contoh 14.12 · Entropi mutlak argon dan helium**

Hitung entropi molar standar argon dan helium pada 298,15 K dan 1 bar, dan bandingkan dengan nilai kalorimetri 154,84 dan 126,15 J K⁻¹ mol⁻¹.

**Penyelesaian.** Untuk argon, dari Contoh 14.7, $kT/p\Lambda^3 = q^\text{T}/N = 1{,}006 \times 10^7$. Maka

$$
S^\circ_\text{m} = (8{,}3145)[\ln(1{,}006 \times 10^7) + 2{,}5] = (8{,}3145)(16{,}124 + 2{,}5) = 154{,}85\ \text{J K}^{-1}\,\text{mol}^{-1} .
$$

Untuk helium, $\Lambda = 50{,}5$ pm, $q^\text{T}/N = 3{,}19 \times 10^5$, dan $S^\circ_\text{m} = 126{,}15$ J K⁻¹ mol⁻¹.

**Memahami hasil.** Kecocokannya sampai seperseratus satuan, dan itu bukan kebetulan: kedua cara mengukur besaran yang sama. Nilai kalorimetri memerlukan pengukuran kapasitas kalor dari dekat 0 K, entalpi peleburan, dan entalpi penguapan (subbab 6.6); nilai statistik hanya memerlukan massa atom. Kecocokan ini adalah salah satu bukti terkuat bahwa hukum ketiga benar dan bahwa tetapan dalam rumus entropi memang ditentukan oleh tetapan Planck. Argon lebih berat, sehingga Λ-nya lebih kecil, lebih banyak keadaan translasi muat di dalam volume yang sama, dan entropinya lebih besar.
:::

### Entropi rotasi, getaran, dan elektronik

Untuk molekul, setiap jenis gerak menambah sumbangannya sendiri. Dari (14.20) dengan *U* dan *q* masing-masing (tanpa suku *Nk*, yang sudah masuk ke bagian translasi):

$$
S^\text{R}_\text{m} = R\left(\ln\frac{T}{\sigma\theta_\text{R}} + 1\right) , \qquad S^\text{V}_\text{m} = R\left[\frac{\theta_\text{V}/T}{e^{\theta_\text{V}/T} - 1} - \ln\left(1 - e^{-\theta_\text{V}/T}\right)\right] , \qquad S^\text{E}_\text{m} = R\ln g_0 . \qquad \text{(14.22)}
$$

![Gambar 14.7 Entropi molar standar He, Ar, dan N₂ pada 298,15 K yang dihitung dari fungsi partisi (batang), dibandingkan dengan nilai kalorimetri dari Tabel 6.1 (belah ketupat). Untuk N₂, sumbangan rotasi menambah 41 J K⁻¹ mol⁻¹; getaran praktis tidak menyumbang.](fig/b14-entropi.png){width=78%}

::: {.contoh}
**Contoh 14.13 · Entropi nitrogen dan oksigen dari spektroskopi**

Hitung $S^\circ_\text{m}$ N₂ dan O₂ pada 298,15 K dari data Tabel 14.1. Keadaan dasar elektronik O₂ adalah triplet ($g_0 = 3$). Nilai tabel: 191,61 dan 205,15 J K⁻¹ mol⁻¹.

**Penyelesaian.** Untuk N₂ (*M* = 28,014 g mol⁻¹), Sackur–Tetrode memberi $S^\text{T}_\text{m} = 150{,}42$. Rotasi: $q^\text{R} = 51{,}86$, sehingga $S^\text{R}_\text{m} = R(\ln 51{,}86 + 1) = 41{,}14$. Getaran: $\theta_\text{V}/T = 11{,}38$, sehingga $S^\text{V}_\text{m} = 0{,}001$. Jumlahnya 191,57 J K⁻¹ mol⁻¹.

Untuk O₂ (*M* = 31,998): $S^\text{T}_\text{m} = 152{,}08$, $S^\text{R}_\text{m} = R(\ln 71{,}67 + 1) = 43{,}83$, $S^\text{V}_\text{m} = 0{,}04$, dan $S^\text{E}_\text{m} = R\ln3 = 9{,}13$. Jumlahnya 205,08 J K⁻¹ mol⁻¹.

**Memahami hasil.** Selisih dengan tabel hanya 0,04 dan 0,07 J K⁻¹ mol⁻¹, sebagian besar karena anharmonisitas dan interaksi rotasi–getaran yang kita abaikan. Tanpa suku $R\ln3$, entropi O₂ akan meleset 9 J K⁻¹ mol⁻¹: elektron tak berpasangan O₂, yang membuatnya bersifat paramagnetik, juga tercatat dalam entropinya. Sebagian besar nilai $S^\circ$ gas dalam tabel termodinamika modern sebenarnya dihitung dengan cara ini, bukan dari kalorimetri, karena lebih teliti.
:::

### Entropi residu

Untuk beberapa zat, kedua cara tidak cocok, dan selisihnya justru mengajarkan sesuatu. Karbon monoksida adalah contoh terkenal: Tabel 6.1 (nilai spektroskopi) memberi 197,67 J K⁻¹ mol⁻¹, dan perhitungan kita dengan Tabel 14.1 memberi 197,61, tetapi pengukuran kalorimetri dari dekat 0 K hanya memberi sekitar 193,3. Kalorimetri kehilangan sekitar 4,3 J K⁻¹ mol⁻¹.

Penjelasannya diberikan di subbab 5.8: molekul CO hampir simetris (dipolnya sangat kecil), sehingga dalam kristal ia dapat menghadap ke dua arah, CO atau OC, dengan energi yang hampir sama. Ketika kristal didinginkan, molekul-molekul membeku dalam arah acak sebelum sempat tersusun rapi, sehingga pada 0 K masih ada $W = 2^{N_\text{A}}$ susunan dan **entropi residu** $R\ln2 = 5{,}76$ J K⁻¹ mol⁻¹. Kalorimetri, yang mulai dari "nol" pada 0 K, tidak pernah melihat entropi ini. Nilai terukur 4,3 sedikit lebih kecil daripada 5,76, tanda bahwa sebagian molekul sempat tersusun sebelum membeku. Es mempunyai entropi residu yang serupa, sekitar 3,4 J K⁻¹ mol⁻¹, yang dijelaskan Pauling sebagai $R\ln\tfrac32 = 3{,}37$ dari banyaknya cara menempatkan atom hidrogen di antara atom oksigen (Soal 61).

::: {.strategi}
**Strategi: menghitung entropi gas dari spektroskopi**

1. Translasi: hitung Λ dari massa molekul, lalu Sackur–Tetrode (14.21) pada suhu dan tekanan yang diminta.
2. Rotasi: $\theta_\text{R} = hcB/k$; tentukan σ; pakai (14.22). Untuk molekul non-linear pakai $S^\text{R}_\text{m} = R(\ln q^\text{R} + \tfrac32)$ dengan $q^\text{R}$ dari (14.14).
3. Getaran: untuk setiap mode, hitung $\theta_\text{V}/T$; bila lebih dari sekitar 10, sumbangannya dapat diabaikan.
4. Elektronik: $R\ln g_0$ (3 untuk O₂, 2 untuk NO pada suhu tinggi, 4 untuk atom halogen).
5. Jumlahkan, dan periksa urutan besarnya: translasi 110–170, rotasi 10–80, getaran 0–20 J K⁻¹ mol⁻¹.
:::

::: {.kuis}
**Kuis cepat 14.7** Entropi molar standar HCl hasil hitungan adalah 186,75 J K⁻¹ mol⁻¹ dan nilai tabelnya 186,91. Apakah HCl padat diharapkan mempunyai entropi residu yang berarti? Bandingkan dengan CO.
:::


## 14.8 Energi Gibbs dan tetapan kesetimbangan

Dengan *U* dan *S* di tangan, fungsi-fungsi lain menyusul. Energi Helmholtz $A = U - TS$, dan dari (14.20), $A - A(0) = -kT\ln Q$. Rumus sangat ringkas ini sering dianggap sebagai jembatan utama termodinamika statistik: fungsi partisi sistem langsung memberi energi bebas. Untuk gas ideal, $G = A + pV = A + NkT$, sehingga dengan $Q = q^N/N!$:

::: {.inti}
$$
G - G(0) = -NkT\ln\frac{q}{N} , \qquad G^\circ_\text{m} - G_\text{m}(0) = -RT\ln\frac{q^\circ_\text{m}}{N_\text{A}} . \qquad \text{(14.23)}
$$

$q^\circ_\text{m}$ adalah fungsi partisi molekul dengan volume molar standar $V^\circ_\text{m} = RT/p^\circ$ (hanya bagian translasi yang bergantung pada volume). $G_\text{m}(0) = U_\text{m}(0)$ adalah energi molar pada 0 K.
:::

Untuk argon pada 298,15 K, $q^\circ_\text{m}/N_\text{A} = 1{,}006 \times 10^7$ dan $G^\circ_\text{m} - G_\text{m}(0) = -40{,}0$ kJ mol⁻¹. Energi Gibbs turun jauh di bawah energi pada 0 K karena banyaknya keadaan yang tersedia, sumbangan entropi yang sangat besar.

### Tetapan kesetimbangan dari fungsi partisi

Untuk reaksi gas $\sum_J \nu_J J = 0$, $\Delta_\text{r}G^\circ = \sum_J \nu_J G^\circ_\text{m}(J)$. Dengan (14.23), suku-suku $G_\text{m}(0)$ dari semua zat bergabung menjadi $\Delta_\text{r}E_0 = \sum_J \nu_J U_\text{m}(0, J)$, selisih energi keadaan dasar produk dan pereaksi (termasuk energi titik nol). Dengan $\Delta_\text{r}G^\circ = -RT\ln K$ (Bab 12):

::: {.inti}
$$
K = \prod_J\left(\frac{q^\circ_{\text{m},J}}{N_\text{A}}\right)^{\nu_J} e^{-\Delta_\text{r}E_0/RT} . \qquad \text{(14.24)}
$$
:::

Rumus ini memperlihatkan dengan sangat jelas dua kekuatan yang bersaing dalam setiap kesetimbangan. Faktor eksponensial menyukai zat dengan energi keadaan dasar lebih rendah: inilah sisi **energi** (entalpi). Perbandingan fungsi partisi menyukai zat yang mempunyai lebih banyak keadaan terjangkau: inilah sisi **entropi**. Gambar 14.8 memperagakannya dengan dua zat khayal. Zat A mempunyai tingkat dasar lebih rendah tetapi tingkat-tingkatnya renggang; zat B lebih tinggi tetapi tingkatnya rapat. Pada suhu rendah, hanya tingkat dasar yang penting, dan A menang. Pada suhu tinggi, molekul tersebar ke semua tingkat yang terjangkau, dan B, dengan tingkat jauh lebih banyak dalam rentang energi yang sama, menang. Kesetimbangan kimia tidak lain adalah sebaran Boltzmann atas **seluruh** tingkat energi pereaksi dan produk sekaligus.

![Gambar 14.8 Kesetimbangan A ⇌ B dari sudut tingkat energi. Kiri: B mempunyai tingkat dasar lebih tinggi sebesar $\Delta E_0$, tetapi tingkat-tingkatnya jauh lebih rapat. Kanan: fraksi kesetimbangan terhadap suhu. Pada suhu rendah energi menentukan (A menang); pada suhu tinggi banyaknya keadaan menentukan (B menang).](fig/b14-setimbang.png){width=94%}

::: {.contoh}
**Contoh 14.14 · Reaksi pertukaran isotop H₂ + D₂ ⇌ 2HD**

Hitung *K* pada 298,15 K. Data: bilangan gelombang getaran H₂, D₂, HD = 4401, 3115, 3813 cm⁻¹; tetapan rotasi 60,85; 30,44; 45,66 cm⁻¹; massa molekul 2,016; 4,028; 3,022 g mol⁻¹. Nilai terukur sekitar 3,3.

**Gambaran fisis.** Ketiga molekul mempunyai kurva energi potensial yang sama (isotop tidak mengubah ikatan kimia), sehingga $\Delta_\text{r}E_0$ hanya berasal dari perbedaan energi titik nol. Bila semua faktor kuantum diabaikan, *K* hanya ditentukan oleh simetri: HD tidak simetris, sehingga dalam campuran acak H dan D, peluang membentuk HD dua kali lebih besar daripada H₂ atau D₂, dan $K = 4$.

**Rencana.** Pecah *K* menjadi faktor translasi, rotasi, dan energi titik nol. Getaran tereksitasi dapat diabaikan ($q^\text{V} = 1$).

**Penyelesaian.** Karena $\Delta\nu = 0$, volume standar saling menghapus.

*Translasi:* $q^\text{T} \propto m^{3/2}$, sehingga faktornya $[m_\text{HD}^2/(m_{\text{H}_2}m_{\text{D}_2})]^{3/2} = [(3{,}022)^2/(2{,}016 \times 4{,}028)]^{3/2} = 1{,}193$.

*Rotasi:* $q^\text{R} = kT/\sigma hcB$, dengan σ = 2, 2, 1. Faktornya $[\sigma_{\text{H}_2}\sigma_{\text{D}_2}/\sigma_\text{HD}^2][B_{\text{H}_2}B_{\text{D}_2}/B_\text{HD}^2] = 4 \times (60{,}85 \times 30{,}44)/(45{,}66)^2 = 4 \times 0{,}888 = 3{,}554$.

*Energi titik nol:* $\Delta_\text{r}E_0/hc = \tfrac12[2(3813) - 4401 - 3115] = +55$ cm⁻¹, sehingga faktornya $e^{-(1{,}4388)(55)/298{,}15} = 0{,}767$.

Jadi $K = 1{,}193 \times 3{,}554 \times 0{,}767 = 3{,}25$.

**Memahami hasil.** Faktor terbesar, 4, berasal dari simetri, sebuah efek entropi murni: ada dua cara menyusun HD (H–D dan D–H) tetapi hanya satu cara untuk H₂. Efek kuantum menurunkannya ke 3,25, cocok dengan pengukuran. Ketika suhu naik, faktor energi titik nol mendekati 1, sehingga *K* naik ke 3,92 pada 1000 K dan mendekati batas klasik. Perbedaan energi titik nol inilah dasar **efek isotop** dalam kimia: ikatan dengan isotop yang lebih berat mempunyai energi titik nol lebih rendah, sehingga isotop berat cenderung terkumpul di tempat yang ikatannya paling kuat.
:::

::: {.contoh}
**Contoh 14.15 · Disosiasi iodin pada 1000 K**

Hitung *K* untuk $\text{I}_2(g) \rightleftharpoons 2\text{I}(g)$ pada 1000 K. Data: energi disosiasi I₂ dari tingkat dasarnya $D_0 = 148{,}8$ kJ mol⁻¹; *B* = 0,037 37 cm⁻¹; $\tilde\nu$ = 214,5 cm⁻¹; atom I mempunyai keadaan dasar berdegenerasi 4. Bandingkan dengan nilai dari data termokimia.

**Penyelesaian.** Pada 1000 K dan 1 bar:

- Atom I: $q^\text{T}/N = 1{,}173 \times 10^9$; dikalikan $g_0 = 4$: $q^\circ_\text{m}/N_\text{A} = 4{,}69 \times 10^9$.
- Molekul I₂: $q^\text{T}/N = 3{,}318 \times 10^9$, $q^\text{R} = 1000/(2 \times 0{,}0538) = 9299$, $q^\text{V} = 3{,}766$; hasil kalinya $q^\circ_\text{m}/N_\text{A} = 1{,}162 \times 10^{14}$.
- Faktor energi: $e^{-D_0/RT} = e^{-17{,}89} = 1{,}70 \times 10^{-8}$.

Maka

$$
K = \frac{(4{,}69 \times 10^9)^2}{1{,}162 \times 10^{14}} \times 1{,}70 \times 10^{-8} = (1{,}89 \times 10^5)(1{,}70 \times 10^{-8}) = 3{,}22 \times 10^{-3} .
$$

Sebagai pembanding, dari data termokimia 298 K ($\Delta_\text{r}H^\circ = 151{,}1$ kJ mol⁻¹, $\Delta_\text{r}S^\circ = 100{,}9$ J K⁻¹ mol⁻¹) yang dikoreksi ke 1000 K dengan $\Delta_\text{r}C_p^\circ = 4{,}7$ J K⁻¹ mol⁻¹ (subbab 12.6), diperoleh $\Delta_\text{r}G^\circ = 47{,}8$ kJ mol⁻¹ dan $K = 3{,}17 \times 10^{-3}$.

**Memahami hasil.** Kedua cara cocok dalam 2 persen. Faktor energi sangat kecil ($10^{-8}$) karena memutus ikatan memerlukan energi besar; faktor fungsi partisi sangat besar ($10^5$) karena dua atom bebas mempunyai jauh lebih banyak keadaan translasi daripada satu molekul. Pada 1000 K kedua faktor hampir seimbang, dan sekitar 3 persen I₂ terdisosiasi bila tekanan awalnya 1 bar. Ketika suhu naik, faktor energi tumbuh sangat cepat, dan pada suhu nyala hampir semua molekul diatomik terurai menjadi atom.
:::

::: {.kuis}
**Kuis cepat 14.8** Dalam persamaan (14.24), faktor mana yang menjelaskan mengapa disosiasi I₂ makin besar ketika tekanan diturunkan? (Petunjuk: bagian mana dari *q* yang bergantung pada volume?)
:::


## 14.9 Faktor Boltzmann dalam kimia

Faktor Boltzmann muncul jauh di luar perhitungan fungsi partisi. Kita tutup bab ini dengan tiga penerapan yang sering dijumpai kimiawan.

### Atmosfer: rumus barometrik

Molekul gas di atmosfer mempunyai energi potensial *mgh* pada ketinggian *h*. Pada suhu seragam, sebaran Boltzmann memberi kerapatan, dan karena itu tekanan, yang turun eksponensial dengan ketinggian:

$$
p(h) = p(0)\,e^{-mgh/kT} = p(0)\,e^{-h/H} , \qquad H = \frac{RT}{Mg} . \qquad \text{(14.25)}
$$

Tinggi skala *H* adalah ketinggian tempat tekanan turun menjadi 1/*e* kali. Untuk udara (*M* = 28,96 g mol⁻¹) pada 288 K, $H = 8{,}43$ km. Rumus yang sama dapat diturunkan dari keseimbangan gaya pada lapisan udara (Soal 74), tetapi sudut pandang Boltzmann menunjukkan bahwa ia hanyalah persaingan antara energi potensial dan energi termal.

::: {.contoh}
**Contoh 14.16 · Tekanan di puncak Everest**

Taksir tekanan udara di puncak Everest (8849 m) bila atmosfer dianggap isotermal pada 288 K dan tekanan di permukaan laut 101,3 kPa. Tekanan terukur sekitar 34 kPa. Pada ketinggian berapa tekanan tinggal separuh?

**Penyelesaian.** $p = (101{,}3)e^{-8849/8429} = (101{,}3)(0{,}350) = 35{,}5$ kPa. Tekanan separuh dicapai pada $h = H\ln2 = 5{,}84$ km.

**Memahami hasil.** Taksiran isotermal sedikit terlalu tinggi karena udara sebenarnya makin dingin ke atas (sekitar −40 °C di ketinggian Everest), sehingga tinggi skalanya mengecil. Pada tekanan sepertiga atmosfer, tekanan parsial oksigen hanya sekitar 7 kPa, itulah sebabnya pendaki memerlukan tabung oksigen dan air mendidih pada sekitar 71 °C (subbab 8.4). Molekul yang lebih ringan mempunyai *H* lebih besar: untuk helium pada 250 K, *H* sekitar 53 km, sehingga di lapisan atmosfer atas, tempat pengadukan berhenti, gas ringan menjadi makin dominan.
:::

### Spektroskopi: mengapa NMR kurang peka

Intensitas garis spektrum serapan sebanding dengan **selisih** populasi tingkat bawah dan tingkat atas, karena tingkat atas memancarkan kembali (emisi terangsang) dengan peluang yang sama dengan penyerapan oleh tingkat bawah. Untuk dua tingkat berjarak $\Delta\varepsilon \ll kT$, selisih populasi relatifnya kira-kira $\Delta\varepsilon/2kT$.

::: {.contoh}
**Contoh 14.17 · Selisih populasi dalam NMR**

Pada spektrometer NMR 400 MHz, inti ¹H di dalam medan magnet mempunyai dua tingkat yang berjarak $h\nu$ dengan ν = 400 MHz. Hitung selisih populasi relatif pada 298 K. Ulangi untuk spektrometer 900 MHz.

**Penyelesaian.** $h\nu/kT = (6{,}626 \times 10^{-34})(4{,}00 \times 10^8)/[(1{,}381 \times 10^{-23})(298{,}15)] = 6{,}44 \times 10^{-5}$. Selisih relatif $(N_\text{bawah} - N_\text{atas})/N = \tanh(h\nu/2kT) \approx h\nu/2kT = 3{,}2 \times 10^{-5}$. Untuk 900 MHz, $7{,}2 \times 10^{-5}$.

**Memahami hasil.** Dari setiap seratus ribu proton, hanya sekitar tiga yang "berlebih" di tingkat bawah dan benar-benar menghasilkan sinyal. Bandingkan dengan spektroskopi inframerah atau UV–tampak, yang celah energinya jauh di atas *kT* sehingga hampir semua molekul di tingkat bawah. Inilah alasan NMR memerlukan sampel miligram sedangkan UV–tampak cukup mikrogram, dan alasan magnet NMR terus dibuat lebih kuat: selisih populasi, dan karena itu sinyal, sebanding dengan kuat medan.
:::

### Laju reaksi: berapa banyak molekul yang cukup bertenaga

Reaksi kimia hanya terjadi bila molekul yang bertumbukan membawa energi paling sedikit sebesar energi aktivasi $E_\text{a}$. Sebaran Boltzmann memberi fraksi tumbukan semacam itu, yang untuk tumbukan dua molekul dalam gas sebanding dengan $e^{-E_\text{a}/RT}$. Faktor ini adalah inti persamaan Arrhenius, $k = Ae^{-E_\text{a}/RT}$, yang akan dibahas tuntas di *Kimia Fisika 2*.

![Gambar 14.9 Fraksi molekul dengan energi melebihi $E_\text{a}$, $e^{-E_\text{a}/RT}$, terhadap suhu untuk tiga energi aktivasi (skala logaritmik). Fraksinya sangat kecil, tetapi naik tajam dengan suhu, dan makin tajam untuk $E_\text{a}$ yang lebih besar.](fig/b14-arrhenius.png){width=80%}

::: {.contoh}
**Contoh 14.18 · Aturan "naik 10 derajat, laju berlipat dua"**

Hitung fraksi $e^{-E_\text{a}/RT}$ pada 25 °C dan 35 °C untuk $E_\text{a}$ = 50, 75, dan 100 kJ mol⁻¹, dan perbandingan keduanya. Berapa $E_\text{a}$ yang membuat laju tepat berlipat dua?

**Penyelesaian.**

| $E_\text{a}$ (kJ mol⁻¹) | 50 | 75 | 100 |
|---|---|---|---|
| fraksi pada 298,15 K | $1{,}74 \times 10^{-9}$ | $7{,}25 \times 10^{-14}$ | $3{,}03 \times 10^{-18}$ |
| fraksi pada 308,15 K | $3{,}35 \times 10^{-9}$ | $1{,}94 \times 10^{-13}$ | $1{,}12 \times 10^{-17}$ |
| perbandingan | 1,92 | 2,67 | 3,70 |

Perbandingan tepat 2 bila $E_\text{a} = R\ln2/(1/298{,}15 - 1/308{,}15) = 52{,}9$ kJ mol⁻¹.

**Memahami hasil.** Kenaikan suhu 3 persen (dari 298 ke 308 K) hampir melipatduakan banyaknya molekul yang cukup bertenaga, karena kita berada jauh di ekor sebaran Boltzmann, tempat perubahan kecil pada *kT* berdampak besar. Aturan praktis "naik 10 °C, laju berlipat dua" berlaku untuk reaksi dengan energi aktivasi sekitar 50 kJ mol⁻¹, yang memang khas banyak reaksi dalam larutan dan reaksi biokimia. Inilah alasan makanan disimpan di lemari es, dan alasan demam beberapa derajat sudah mengubah laju metabolisme secara berarti.
:::

::: {.kuis}
**Kuis cepat 14.9** Spektrometer NMR didinginkan tidak hanya magnetnya tetapi kadang-kadang juga kumparan penerimanya. Bila sampel itu sendiri yang didinginkan dari 298 K ke 77 K, berapa kali selisih populasi naik?
:::

### Menuju bab berikutnya

Teka-teki pembuka bab ini terjawab: entropi argon dapat dihitung dari massa atomnya saja, karena entropi adalah logaritma banyaknya keadaan terjangkau, dan banyaknya keadaan translasi ditentukan oleh panjang gelombang termal. Dengan fungsi partisi, setiap besaran dalam tabel termodinamika, *U*, *C*$_V$, *S*, *G*, dan *K*, kini mempunyai asal-usul molekul.

Selama empat belas bab kita memperlakukan setiap fase sebagai benda yang seragam sampai ke tepinya, dan mengabaikan molekul-molekul di batas antara dua fase. Untuk segelas air, pengabaian itu sah. Tetapi tetes kabut, gelembung, pori silika gel, misel sabun, dan permukaan katalis adalah sistem yang sebagian besar molekulnya berada di dekat permukaan. Bab terakhir menambahkan satu suku ke persamaan fundamental, $\gamma\,dA$, dan dengan suku itu menjelaskan mengapa tetes membulat, air naik di pipa kapiler, awan memerlukan debu, sabun membersihkan, dan luas permukaan satu gram arang dapat diukur dengan nitrogen.

