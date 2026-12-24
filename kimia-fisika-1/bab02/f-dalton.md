## 2.6 Campuran gas, fraksi mol, dan hukum Dalton

Sekarang kita isi labu itu dengan udara kering. Di dalamnya ada nitrogen, oksigen, argon, dan sejumlah kecil gas lain. Alat pengukur tekanan hanya memberi satu angka untuk seluruh campuran. Untuk mengetahui berapa bagian tekanan yang berasal dari oksigen, bayangkan kita dapat mengeluarkan gas lain tanpa mengubah suhu, volume, ataupun jumlah oksigen.

Oksigen yang tertinggal tetap menempati seluruh labu. Jika jumlahnya $n_{\mathrm{O_2}}$ mol, tekanannya dalam model ideal adalah $n_{\mathrm{O_2}}RT/V$. Kita dapat melakukan percobaan pikiran yang sama untuk setiap komponen. Tekanan yang akan diberikan komponen $J$ jika menempati sendiri seluruh volume campuran pada suhu yang sama disebut **tekanan parsial** dalam model gas ideal,

$$
p_J=\frac{n_JRT}{V}. \qquad \text{(2.7)}
$$

Ketika semua gas berada bersama, molekul setiap komponen menumbuk dinding. Dalam model ideal, pada suhu dan volume tetap sumbangan satu komponen tidak berubah karena kehadiran komponen lain selama jumlah molekul komponen itu tetap. Karena gaya yang diberikan pada bidang yang sama dapat dijumlahkan, kita peroleh **hukum Dalton**,

$$
p=p_A+p_B+\cdots=(n_A+n_B+\cdots)\frac{RT}{V}. \qquad \text{(2.8)}
$$

Perhatikan bahwa penyebut setiap suku adalah volume seluruh wadah. Menyediakan sebagian volume tersendiri untuk tiap gas akan menggambarkan keadaan lain, misalnya dua gas yang masih dipisahkan sekat.

Di subbab 1.2 kita membandingkan jumlah mol satu komponen dengan jumlah mol seluruh campuran. Perbandingan ini disebut **fraksi mol**. Jika jumlah zat total $n=n_A+n_B+\cdots$, pembagian persamaan (2.7) dengan (2.8) menghapus faktor $RT/V$ yang sama pada pembilang dan penyebut.

::: {.inti}
**Dari komposisi ke tekanan parsial**

$$
x_J=\frac{n_J}{n},\qquad \frac{p_J}{p}=x_J,\qquad p_J=x_Jp. \qquad \text{(2.9)}
$$

Fraksi mol $x_J$ tidak bersatuan. Jumlah semua fraksi mol sama dengan satu karena setiap mol dihitung tepat sekali. Dalam campuran ideal, penjumlahan semua tekanan parsial mengembalikan tekanan total.
:::

Jika hanya ada satu jenis gas, fraksi molnya satu dan tekanannya sama dengan tekanan total. Jika suatu komponen tidak ada, tekanan parsialnya nol. Untuk campuran nyata, interaksi antarjenis molekul dapat membuat tekanan yang diperoleh dengan mengisolasi komponen berbeda dari nilai $x_Jp$.

::: {.contoh}
**Contoh 2.14 · Tekanan parsial udara kering**

Gunakan komposisi udara kering ilustratif dengan fraksi mol N₂ sebesar 0,7808, O₂ sebesar 0,2095, dan Ar sebesar 0,0093. Sisanya adalah gas lain. Hitung tekanan parsial setiap bagian pada tekanan total 1,00 atm.

**Perkiraan.** Hampir empat perlima tekanan berasal dari nitrogen dan sekitar seperlima dari oksigen. Argon menyumbang kurang dari seperseratus atmosfer.

**Penyelesaian.** Jumlah ketiga fraksi mol adalah 0,9996. Sisanya $1-0{,}9996=0{,}0004$. Untuk oksigen, $p_{\mathrm{O_2}}=0{,}2095(1{,}00\ \mathrm{atm})$. Dalam kilopascal kita peroleh

$$
p_{\mathrm{O_2}}=(0{,}2095)(1{,}00\ \mathrm{atm})
\frac{101{,}325\ \mathrm{kPa}}{1\ \mathrm{atm}}\approx21{,}2\ \mathrm{kPa}.
$$

Kita lakukan perkalian serupa untuk setiap komponen. Kolom atm memuat angka antara sebelum pembulatan. Untuk tabel ini gunakan 1 atm ≈ 760 mmHg.

| Komponen | $p_J$ (atm) | $p_J$ (mmHg) | $p_J$ (kPa) |
|---|---:|---:|---:|
| N₂ | 0,7808 | 593 | 79,1 |
| O₂ | 0,2095 | 159 | 21,2 |
| Ar | 0,0093 | 7,1 | 0,94 |
| Gas lain | 0,0004 | 0,3 | 0,04 |

**Memahami hasil.** Gunakan angka sebelum pembulatan untuk menjumlahkan kembali tekanan. Sekarang bayangkan kita membawa sampel udara dengan komposisi yang sama ke tempat tinggi dan membiarkannya mengembang hingga tekanan total 0,500 atm pada suhu tetap. Tekanan parsial oksigen menjadi $0{,}2095(0{,}500\ \mathrm{atm})\approx0{,}105\ \mathrm{atm}$, sekitar separuh nilai awal. Penurunan tekanan parsial oksigen di tempat tinggi dapat mengurangi ketersediaan oksigen untuk pernapasan meskipun persentase oksigennya hampir sama.
:::

::: {.contoh}
**Contoh 2.15 · Tekanan parsial oksigen di bawah air**

Dalam model hidrostatik, tekanan campuran gas yang dihirup penyelam sama dengan tekanan air di sekelilingnya. Gunakan $x_{\mathrm{O_2}}=0{,}2095$, tekanan permukaan 101 325 Pa, massa jenis air laut tetap 1 025 kg m⁻³ dan $g=9{,}807\ \mathrm{m\,s^{-2}}$. Berapa tekanan parsial oksigen pada kedalaman 30 m? Pada kedalaman berapa persamaan ini menghasilkan angka pembanding 1,4 atm untuk oksigen?

**Perkiraan.** Setiap 10 m air menambah sekitar satu atmosfer. Pada 30 m tekanan total sekitar empat atmosfer, sehingga tekanan parsial oksigen mendekati 0,8 atm. Untuk mencapai 1,4 atm diperlukan tekanan total lebih besar lagi.

**Rencana.** Pada bagian pertama, hitung tekanan absolut dari kedalaman lalu ambil bagian oksigen. Pada bagian kedua balik urutannya. Nilai pembanding dipakai untuk latihan aljabar dan tidak menetapkan kedalaman aman.

**Penyelesaian.** Seperti pada subbab 1.5, tekanan di permukaan ikut menekan kolom air. Pada kedalaman $h$ diperoleh

$$
\begin{aligned}
p&=p_\text{permukaan}+\rho gh\\
&=101\,325\ \mathrm{Pa}+(1\,025\ \mathrm{kg\,m^{-3}})(9{,}807\ \mathrm{m\,s^{-2}})(30\ \mathrm{m})\\
&\approx4{,}03\times10^5\ \mathrm{Pa}\approx3{,}98\ \mathrm{atm},\\
p_{\mathrm{O_2}}&\approx0{,}2095(3{,}9762\ \mathrm{atm})\approx0{,}83\ \mathrm{atm}.
\end{aligned}
$$

Untuk bagian kedua, tekanan total yang diperlukan dalam model adalah $1{,}4\ \mathrm{atm}/0{,}2095\approx6{,}68\ \mathrm{atm}$ atau sekitar $6{,}7711\times10^5\ \mathrm{Pa}$ sebelum pembulatan akhir. Kurangi tekanan di permukaan agar hanya tekanan akibat kolom air yang tersisa.

$$
h=\frac{p-p_\text{permukaan}}{\rho g}
\approx\frac{677\,112\ \mathrm{Pa}-101\,325\ \mathrm{Pa}}
{(1\,025\ \mathrm{kg\,m^{-3}})(9{,}807\ \mathrm{m\,s^{-2}})}
\approx57\ \mathrm{m}.
$$

**Memahami hasil.** Angka 57 m hanya menjawab kapan model menghasilkan tekanan parsial yang dipilih. Risiko toksisitas oksigen, termasuk kejang, dipengaruhi juga oleh lama paparan dan kondisi penyelaman. Tidak ada batas keselamatan tunggal yang dapat dihitung dari hukum Dalton. Pada tekanan total yang sama, campuran helium dan oksigen dengan fraksi mol oksigen lebih rendah akan memberikan tekanan parsial oksigen lebih rendah. Pemilihan campuran untuk penyelaman nyata memerlukan pertimbangan lain di luar model ini.
:::

### Ketika dua gas memperoleh ruang yang sama

Sebuah sekat membagi bejana menjadi dua ruang yang sama, masing-masing 1,00 L. Gas A di kiri bertekanan 2,00 bar dan gas B di kanan bertekanan 1,00 bar. Keduanya bersuhu sama. Sesudah sekat diangkat, kedua gas ideal bercampur tanpa bereaksi. Kita menunggu hingga suhunya kembali seperti semula. Apakah kita boleh langsung menjumlahkan 2,00 dan 1,00 bar?

Ambil dahulu sudut pandang gas A. Semua partikel A masih ada, tetapi kini mereka dapat mencapai kedua ujung bejana. Bayangkan sesaat kita bisa meniadakan gas B sambil mempertahankan suhu dan volume akhir. Gas A akan mengisi 2,00 L. Hukum Boyle memberi tekanan separuh dari semula. Kita tadi baru saja melakukan percobaan khayal yang mendefinisikan tekanan parsial. Ulangi langkah yang sama dengan membayangkan hanya gas B yang tertinggal.

| Komponen | Tekanan sebelum sekat diangkat (bar) | Volume awal (L) | Ruang yang kini dapat dicapai (L) | Tekanan parsial akhir (bar) |
|---|---:|---:|---:|---:|
| A | 2,00 | 1,00 | 2,00 | 1,00 |
| B | 1,00 | 1,00 | 2,00 | 0,50 |

Barulah kita dapat menjumlahkan dua tekanan pada kolom terakhir. Keduanya sudah mengacu pada keadaan akhir yang sama sehingga tekanan totalnya 1,50 bar. Perhatikan bahwa menjumlahkan angka pada kolom volume akhir akan memberi 4,00 L. Kita akan menghitung ruang yang sama dua kali. Setiap jenis gas dapat menjelajahi seluruh bejana.

Ada pemeriksaan lain yang tidak memerlukan perhitungan jumlah mol secara terpisah. Pada suhu dan volume awal yang sama, tekanan gas A dua kali tekanan B. Jadi ada dua partikel A untuk setiap satu partikel B dalam perbandingan jumlahnya. Dua pertiga dari tekanan campuran seharusnya berasal dari A. Hasil $1{,}00/1{,}50$ memang memberi dua pertiga.

Kebetulan tekanan akhir pada percobaan ini juga sama dengan rata-rata aritmetika kedua tekanan awal. Coba pindahkan sekat sehingga ruang A mula-mula 1,50 L dan ruang B 0,50 L, dengan tekanan awal masing-masing tetap seperti dalam tabel. Kini sumbangan A adalah $2{,}00(1{,}50/2{,}00)=1{,}50$ bar dan sumbangan B adalah $1{,}00(0{,}50/2{,}00)=0{,}25$ bar. Tekanan akhirnya 1,75 bar. Gas bertekanan lebih tinggi sejak awal menempati ruang lebih besar, sehingga lebih banyak partikel yang berasal dari ruang itu. Inilah alasan volume awal ikut memberi bobot pada hasil akhirnya.

### Menambahkan gas lain ke dalam wadah

Bayangkan sebuah alat yang hanya peka terhadap tekanan parsial oksigen. Di sebelahnya ada manometer absolut biasa. Kedua alat itu memungkinkan kita membedakan berkurangnya bagian oksigen dalam campuran dari berkurangnya jumlah oksigen per liter. Perbedaan ini penting ketika mengencerkan gas dengan menambahkan gas lain.

::: {.contoh}
**Contoh 2.16 · Fraksi mol berkurang separuh, bagaimana dengan tekanan parsial?**

Dua silinder identik masing-masing berisi campuran ideal 0,200 mol O₂ dan 0,800 mol N₂ pada 1,00 bar. Tambahkan 1,00 mol N₂ ke setiap silinder. Piston A dikunci, sedangkan piston B bebas bergerak melawan tekanan tetap 1,00 bar. Setelah suhu keduanya kembali ke nilai semula, bandingkan bacaan alat oksigen.

**Perkiraan.** Jumlah O₂ tetap, sedangkan jumlah mol total menjadi dua kali semula. Fraksi mol O₂ harus turun dari 0,200 menjadi 0,100 pada kedua silinder. Namun, hanya piston B yang memberi oksigen ruang lebih luas.

**Rencana.** Baca tekanan oksigen dari dua arah. Pertama perhatikan ruang yang dapat ditempati oksigen. Selanjutnya gunakan fraksi mol dan tekanan total untuk memeriksa jawabannya.

**Penyelesaian.** Pada A, $n_{\mathrm{O_2}}$, $T$ dan $V$ sama seperti semula. Menurut persamaan (2.7), tekanan oksigen tetap 0,200 bar. Karena jumlah mol total berlipat dua dalam ruang yang sama, tekanan total menjadi 2,00 bar. Hasil perkalian $0{,}100\times2{,}00$ bar memang mengembalikan 0,200 bar.

Pada B, pelipatan jumlah mol pada suhu dan tekanan tetap melipatgandakan volume. Sekarang molekul oksigen menjelajahi ruang dua kali lebih besar. Tekanan oksigen turun menjadi 0,100 bar, sesuai dengan $0{,}100\times1{,}00$ bar.

![Gambar 2.9 Satu keadaan awal dan dua hasil penambahan nitrogen. Setiap tanda mewakili 0,100 mol molekul. Hitung tanda bulat lalu bandingkan panjang ruang yang tersedia bagi oksigen. Luas penampang silinder sama.](fig/pengenceran.png){width=98%}

**Memahami hasil.** Jika kita hanya mengirim dua angka komposisi 10% kepada seseorang, ia tidak dapat menentukan silinder mana yang memiliki lebih banyak oksigen per liter. Tambahkan bacaan tekanan total, dan ia bisa menghitung tekanan parsial. Tambahkan pula suhu, dan ia dapat menentukan jumlah mol oksigen per liter dari $n_{\mathrm{O_2}}/V=p_{\mathrm{O_2}}/(RT)$.
:::

Ada cara lain untuk membayangkan bagian yang disumbangkan satu komponen. Pertahankan tekanan **total** dan suhu campuran sebagai acuan. Jika kita memisahkan oksigen dan membiarkannya sendirian pada tekanan dan suhu acuan itu, volume yang diperlukan adalah $V_{\mathrm{O_2}}^*=n_{\mathrm{O_2}}RT/p$. Membaginya dengan volume campuran $nRT/p$ menghasilkan fraksi mol oksigen. Dalam model gas ideal, volume semua komponen yang dipisahkan dengan cara ini menjumlah menjadi volume campuran. Hubungan ini dikenal sebagai **hukum Amagat** untuk volume parsial.

Pada silinder B tadi, oksigen yang dipisahkan pada 1,00 bar akan menempati sepersepuluh volume akhir. Ketika bercampur, oksigen dapat mencapai seluruh ruang dan menyumbang sepersepuluh tekanan. Kita memperoleh pecahan yang sama dari dua percobaan bayangan yang berbeda. Satu menahan tekanan sambil membandingkan volume, sedangkan yang lain menahan volume sambil membandingkan tekanan.

Dalam pengumpulan gas di laboratorium, komponen kedua sering masuk tanpa ada yang membuka katup. Cairan yang dipakai untuk menampung gas pun dapat menyumbangkan molekul ke ruang di atasnya.

::: {.kuis}
**Kuis cepat 2.6** Wadah berisi 2,0 g H₂ dan 32 g O₂ yang dianggap tidak bereaksi. Tekanan totalnya 3,0 atm. Gunakan massa molar latihan 2,0 dan 32 g mol⁻¹. Berapa tekanan parsial masing-masing gas? Mengapa perbandingan massa dapat menyesatkan di sini?
:::
