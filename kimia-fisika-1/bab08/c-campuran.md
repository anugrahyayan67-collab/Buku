## 8.3 Pencampuran dan gas identik

Kembalikan argon ke labu kiri. Kali ini labu kanan tidak dikosongkan, tetapi diisi satu mol helium pada suhu dan tekanan yang sama. Katup dibuka. Jarum manometer tidak bergerak dan termometer tetap menunjukkan 300 K. Dari luar, seolah-olah tidak terjadi apa-apa. Namun, bila kita mengambil cuplikan dari labu kanan beberapa jam kemudian, setengah atomnya sudah berupa argon.

Ikuti argon saja dan bayangkan helium tidak ada. Dalam gas ideal molekul tidak saling memengaruhi, jadi gambaran ini sah. Argon semula menempati satu labu dan sekarang menempati dua labu. Keadaan awal dan akhirnya sama persis dengan percobaan pemuaian ke ruang hampa, sehingga entropinya bertambah *R* ln 2. Dari sudut pandang helium, hal yang sama terjadi ke arah sebaliknya. Jumlahnya $2R\ln 2 = +11{,}5$ J K⁻¹.

Jadi "pencampuran" gas ideal sebenarnya adalah pemuaian beberapa gas yang terjadi bersamaan di ruang yang sama. Cara pandang ini lebih aman daripada rumus jadi, karena tetap berlaku ketika volume atau tekanan awal kedua gas berbeda.

::: {.contoh}
**Contoh 8.13 · Dua ruang yang tidak sama besar**

Satu mol helium menempati ruang *V* dan satu mol argon menempati ruang 3*V* pada suhu yang sama. Sekat di antaranya dibuka. Hitung perubahan entropi seluruhnya.

**Perkiraan.** Helium semula lebih terkurung. Ruangnya menjadi empat kali, sedangkan ruang argon hanya bertambah sepertiga. Sebagian besar kenaikan entropi mestinya berasal dari helium.

**Penyelesaian.** Kedua gas akhirnya mengisi 4*V*.

$$
\Delta S = R\ln\frac{4V}{V} + R\ln\frac{4V}{3V} = 11{,}53 + 2{,}39 = +13{,}9\ \text{J K}^{-1} .
$$

**Memahami hasil.** Sekitar 83% berasal dari helium. Tekanan awal helium di sini tiga kali tekanan argon, sehingga sebagian kenaikan entropi berasal dari penyamaan tekanan dan sebagian dari pencampuran. Dengan mengikuti setiap gas sampai ruang akhirnya, kedua pengaruh itu terhitung sekaligus.
:::

### Gas yang tekanan awalnya sama

Keadaan yang paling sering dibahas adalah gas-gas yang mula-mula bersuhu dan bertekanan sama. Sesudah bercampur, tekanan total tetap *p*, sedangkan setiap gas hanya menyumbang tekanan parsial $x_Jp$ (2.6). Menurut persamaan (8.4), gas *J* mengalami perubahan entropi $-n_JR\ln(x_Jp/p) = -n_JR\ln x_J$. Jumlahkan untuk semua gas dan tulis $n_J = x_Jn$.

::: {.inti}
$$
\Delta_\text{mix}S = -nR\sum_J x_J\ln x_J \qquad \text{(8.5)}
$$
**Entropi pencampuran gas ideal** yang mula-mula bersuhu dan bertekanan sama. Setiap fraksi mol kurang dari satu sehingga logaritmanya negatif dan hasilnya selalu positif.
:::

Untuk dua gas, nilai per mol campuran paling besar ketika jumlahnya sama, yaitu $R\ln 2 = 5{,}76$ J K⁻¹ mol⁻¹. Lihat juga kedua ujung kurva pada Gambar 8.6. Di sana kurvanya hampir tegak. Menambahkan 1% zat lain ke gas murni sudah menghasilkan 0,47 J K⁻¹ mol⁻¹, sekitar seperdua belas dari nilai puncaknya. Karena itulah menghilangkan pengotor yang tinggal sedikit terasa jauh lebih sulit daripada menghilangkan pengotor yang banyak.

![Gambar 8.6 Entropi pencampuran per mol campuran untuk dua gas ideal, dihitung dengan persamaan (8.5). Bandingkan tinggi kurva pada fraksi mol 0,01, 0,10, dan 0,50 yang ditandai.](fig/campur.png){width=70%}

::: {.contoh}
**Contoh 8.14 · Harga paling murah untuk memisahkan udara**

Udara kering mengandung N₂, O₂, dan Ar dengan fraksi mol 0,7808, 0,2095, dan 0,0093. (a) Hitung entropi pencampurannya per mol udara. (b) Berapa kerja paling sedikit untuk memisahkannya kembali pada 25 °C?

**Perkiraan.** Udara didominasi satu gas, sehingga entropinya di bawah *R* ln 2.

**Penyelesaian.** (a)

$$
\Delta_\text{mix}S_\text{m} = -R\,[\,0{,}7808\ln 0{,}7808 + 0{,}2095\ln 0{,}2095 + 0{,}0093\ln 0{,}0093\,] = 4{,}69\ \text{J K}^{-1}\,\text{mol}^{-1} .
$$

(b) Pemisahan menurunkan entropi gas sebesar 4,69 J K⁻¹ mol⁻¹. Supaya entropi total tidak turun, lingkungan pada 298 K harus menerima kalor sedikitnya $(298{,}15)(4{,}69) = 1{,}40$ kJ. Energi dalam gas ideal tetap, jadi kalor itu harus dipasok sebagai kerja.

**Memahami hasil.** Angka 1,40 kJ per mol adalah batas bawah yang tidak dapat ditawar oleh rancangan alat mana pun. Pabrik pemisahan udara memerlukan jauh lebih banyak karena kompresor, penukar kalor, dan kolomnya bekerja secara tak reversibel.
:::

::: {.contoh}
**Contoh 8.15 · Bagian per seratus, per sepuluh ribu, per sejuta**

Suatu gas mengandung pengotor dengan fraksi mol *x*. Hitung kerja paling sedikit untuk memurnikannya pada 25 °C bila *x* = 10⁻², 10⁻⁴, dan 10⁻⁶. Nyatakan per mol campuran dan per mol pengotor yang dikeluarkan.

**Perkiraan.** Makin sedikit pengotornya, makin kecil entropi pencampuran per mol campuran. Namun setiap molekul pengotor juga makin tersebar, sehingga mengumpulkannya makin mahal.

**Penyelesaian.** Kerja terkecilnya $T\Delta_\text{mix}S$ dengan persamaan (8.5). Untuk nilai per mol pengotor, bagi dengan *x*.

| *x* | per mol campuran | per mol pengotor (kJ) |
|---|---:|---:|
| 10⁻² | 139 J | 13,9 |
| 10⁻⁴ | 2,5 J | 25,3 |
| 10⁻⁶ | 0,037 J | 36,7 |

**Memahami hasil.** Setiap kali kadar pengotor diturunkan seratus kali, ongkos per mol pengotor bertambah $RT\ln 100 = 11{,}4$ kJ. Penyebabnya adalah ruang. Molekul pengotor yang seratus kali lebih renggang harus dimampatkan seratus kali lebih jauh untuk dikumpulkan. Per mol campuran, kerja terkecilnya memang nyaris nol, tetapi alat harus mengolah seluruh campuran untuk menangkap beberapa molekul saja, dan di situlah biaya yang sebenarnya muncul.
:::

### Bila kedua labu berisi argon

Sekarang ulangi percobaan dengan argon di kedua labu. Suhunya sama, tekanannya sama, lalu katup dibuka. Atom dari kiri tetap berpindah ke kanan dan sebaliknya. Apakah entropinya juga naik 11,5 J K⁻¹?

Gunakan uji yang sudah kita miliki, yaitu bandingkan keadaan awal dan keadaan akhir. Sebelum katup dibuka ada satu mol argon di setiap labu pada 300 K dan 2,00 bar. Sesudahnya tetap ada satu mol argon di setiap labu pada 300 K dan 2,00 bar. Bila katup ditutup kembali, tidak ada pengukuran yang dapat menunjukkan bahwa ia pernah dibuka. Dua keadaan yang sama mempunyai entropi yang sama, jadi $\Delta S = 0$.

Untuk helium dan argon, menutup katup tidak mengembalikan keadaan semula, karena setiap labu kini berisi campuran. Di situlah letak perbedaannya. Yang menaikkan entropi adalah perubahan keadaan yang dapat dikenali, sedangkan gerak atom yang melintas ke sana kemari terjadi pada kedua percobaan.

![Gambar 8.7 Dua percobaan sebelum dan sesudah katup dibuka. Pada baris atas, isi setiap labu berubah. Pada baris bawah, isi setiap labu tidak dapat dibedakan dari semula, walaupun atom-atomnya telah berpindah. Sketsa, dengan jumlah atom yang diperkecil.](fig/identik.png){width=92%}

Di mana letak salahnya bila orang tetap memakai $2R\ln 2$? Rumus itu mengikuti "argon kiri" dan "argon kanan" seolah-olah keduanya dua zat yang berlainan dan masing-masing memuai. Padahal keadaan akhir hanya mencatat dua mol argon di dalam dua labu. Susunan yang diperoleh dengan menukar dua atom argon adalah susunan yang sama, jadi tidak boleh dihitung sebagai keadaan baru.

::: {.contoh}
**Contoh 8.16 · Gas sejenis dengan tekanan berbeda**

Labu kiri berisi 2,00 mol dan labu kanan yang sama besar berisi 1,00 mol gas ideal pada suhu yang sama. Katup dibuka. Hitung Δ*S* bila (a) kedua labu berisi gas sejenis, (b) kedua labu berisi gas berlainan.

**Perkiraan.** Pada (a) tekanan kedua labu tidak sama, sehingga masih ada aliran dari kiri ke kanan dan entropinya naik. Kenaikannya seharusnya jauh lebih kecil daripada pada (b).

**Rencana.** Untuk gas sejenis, jangan ikuti asal molekulnya. Ikuti volume molarnya. Semula gas di kiri mempunyai $V/2$ per mol dan gas di kanan mempunyai $V$ per mol. Akhirnya semua gas mempunyai $2V/3$ per mol.

**Penyelesaian.** (a)

$$
\Delta S = 2R\ln\frac{2V/3}{V/2} + R\ln\frac{2V/3}{V} = 2R\ln\tfrac43 + R\ln\tfrac23 = 4{,}78 - 3{,}37 = +1{,}41\ \text{J K}^{-1} .
$$

(b) Setiap gas memuai dari *V* ke 2*V*, sehingga $\Delta S = 3R\ln 2 = +17{,}3$ J K⁻¹.

**Memahami hasil.** Selisih kedua jawaban 15,9 J K⁻¹. Angka itu sama dengan persamaan (8.5) untuk 3,00 mol campuran berfraksi mol 2/3 dan 1/3. Jadi pada (b) entropi naik karena dua sebab, yaitu tekanan yang menjadi sama dan gas yang bercampur. Pada (a) hanya sebab pertama yang ada.
:::

::: {.ilmuwan}
**Jejak ilmuwan · Josiah Willard Gibbs, 1876**

Setelah menurunkan kenaikan entropi untuk dua gas yang berdifusi, Gibbs memperhatikan sesuatu yang aneh pada rumusnya sendiri. Nilainya tidak bergantung pada jenis gas, asalkan kedua gas itu berlainan. Dua gas yang sangat mirip memberi kenaikan yang sama besar dengan dua gas yang sangat berbeda. Namun, begitu keduanya benar-benar sejenis, kenaikannya nol.

Ia menjawabnya dengan memeriksa apa yang dimaksud orang ketika mengatakan suatu sistem kembali ke keadaan semula. Yang dituntut, tulisnya, hanyalah keadaan yang tidak dapat dibedakan dari keadaan sebelumnya menurut sifat-sifat yang teramati. Letak setiap partikel tidak perlu kembali. Di bagian yang sama ia sampai pada pernyataan yang jauh mendahului zamannya, bahwa ketidakmungkinan entropi turun tanpa imbangan tampaknya hanyalah soal kecilnya peluang.

*Pelajaran untuk kita.* Sebelum menghitung perubahan, putuskan dahulu apa yang membuat dua keadaan dianggap berbeda. Bila tidak ada pengukuran yang dapat membedakannya, tidak ada perubahan entropi yang perlu dicari.
:::

Perbedaan sekecil apa pun yang dapat dipakai untuk memisahkan kedua gas sudah cukup. Neon yang terdiri atas isotop ²⁰Ne dan ²²Ne mempunyai entropi pencampuran penuh menurut (8.5), walaupun sifat kimia kedua isotop itu hampir sama. Entropi itulah yang harus dilawan dengan kerja ketika isotop dipisahkan.

::: {.contoh}
**Contoh 8.17 · Neon dari udara**

Neon alami terdiri atas ²⁰Ne 90,48%, ²¹Ne 0,27%, dan ²²Ne 9,25%. Hitung entropi pencampuran isotopnya per mol neon dan kerja terkecil untuk memisahkan ketiganya pada 25 °C.

**Perkiraan.** Satu isotop sangat dominan, sehingga nilainya jauh di bawah *R* ln 2.

**Penyelesaian.**

$$
\Delta_\text{mix}S_\text{m} = -R\,[\,0{,}9048\ln 0{,}9048 + 0{,}0027\ln 0{,}0027 + 0{,}0925\ln 0{,}0925\,] = 2{,}72\ \text{J K}^{-1}\,\text{mol}^{-1} .
$$

Kerja terkecilnya $(298{,}15)(2{,}716) = 0{,}81$ kJ mol⁻¹.

**Memahami hasil.** Kerja itu kurang dari seperempat energi gerak atomnya, $\tfrac32RT = 3{,}7$ kJ mol⁻¹. Walaupun begitu, pemisahan isotop terkenal sulit. Termodinamika menetapkan ongkos terkecil, sedangkan kesulitannya terletak pada mencari alat yang dapat mengenali kedua isotop. Neon di dalam lampu dan neon di dalam tabel sama-sama campuran isotop, dan selama kita memakai neon alami di kedua ujung proses, entropi 2,72 J K⁻¹ mol⁻¹ itu tidak pernah muncul dalam hitungan.
:::

### Menghitung susunannya satu per satu

Persamaan (8.5) kita peroleh dari pemuaian. Rumus Boltzmann dari 7.9 menawarkan jalan lain, yaitu menghitung banyaknya susunan. Bila kedua jalan itu benar, hasilnya harus sama. Mari kita coba dengan atom yang cukup sedikit untuk dihitung.

::: {.contoh}
**Contoh 8.18 · Dari empat atom sampai satu mol**

Sebanyak *N* atom argon dan *N* atom helium menempati 2*N* tempat. Sebelum bercampur semua argon berada di separuh kiri, sesudahnya setiap tempat boleh diisi atom mana pun. (a) Berapa banyak susunannya untuk *N* = 2 dan *N* = 4? (b) Bandingkan ln *W* dengan $2N\ln 2$, yaitu nilai yang diramalkan (8.5), sampai *N* = 10 000.

**Perkiraan.** Untuk *N* = 2 kita memilih 2 tempat dari 4 bagi argon. Banyaknya susunan masih dapat ditulis satu per satu.

**Penyelesaian.** (a) Untuk *N* = 2 ada 6 susunan, yaitu AAHH, AHAH, AHHA, HAAH, HAHA, dan HHAA. Untuk *N* = 4 ada 70. Sebelum bercampur hanya ada satu susunan, jadi kenaikan entropinya $k_\text{B}\ln W$.

(b) Secara umum $W = (2N)!/(N!)^2$.

| *N* | ln *W* | 2*N* ln 2 | Perbandingan |
|---:|---:|---:|---:|
| 2 | 1,79 | 2,77 | 0,65 |
| 4 | 4,25 | 5,55 | 0,77 |
| 10 | 12,13 | 13,86 | 0,87 |
| 100 | 135,8 | 138,6 | 0,979 |
| 10 000 | 13 858 | 13 863 | 0,9996 |

**Memahami hasil.** Ketika atomnya banyak, kedua jalan bertemu. Untuk satu mol argon dan satu mol helium, $k_\text{B}(2N_\text{A}\ln 2) = 2R\ln 2 = 11{,}5$ J K⁻¹, sama dengan hasil dua pemuaian di awal subbab ini. Selisih pada *N* kecil juga punya arti. Rumus $2N\ln 2$ menghitung semua cara melempar 2*N* koin, termasuk yang jumlah kepalanya tidak tepat separuh. Pada jumlah besar, susunan yang jauh dari separuh nyaris tidak menyumbang.
:::

![Gambar 8.8 Perbandingan ln W dengan 2N ln 2 pada Contoh 8.18. Sumbu mendatarnya logaritmik. Dengan seratus atom setiap jenis, rumus untuk jumlah besar sudah tepat sampai sekitar 2%.](fig/susun.png){width=66%}

::: {.dalam}
**Lebih dalam · Mencampur secara reversibel**

Selama ini setiap gas kita muaikan sendiri-sendiri. Apakah kedua gas dapat dicampur secara reversibel dalam satu alat, sehingga lintasan hitungnya bukan sekadar khayalan? Bayangkan dua piston berpori khusus. Piston pertama hanya dapat dilewati argon, piston kedua hanya dapat dilewati helium.

Mula-mula kedua piston berimpit di tengah wadah, dengan argon di kiri dan helium di kanan. Piston yang meloloskan argon tidak dapat dilewati helium, jadi helium mendorongnya ke kiri. Piston yang meloloskan helium didorong argon ke kanan. Di ruang yang terbuka di antara keduanya, kedua gas bercampur. Bila setiap piston ditahan oleh beban yang hampir mengimbangi tekanan gas yang mendorongnya, prosesnya dapat dibuat reversibel.

Bila suhunya dijaga, setiap gas melakukan kerja $nRT\ln 2$ dan menyerap kalor sebesar itu pula. Kalor seluruhnya $2RT\ln 2$, sehingga $\Delta S = 2R\ln 2$ untuk satu mol setiap gas. Selaput yang memilih jenis gas memang ada, misalnya paladium panas yang meloloskan hidrogen. Bila kedua gas sejenis, tidak mungkin ada selaput yang meloloskan salah satunya saja, dan kerja itu tidak dapat diperoleh.
:::

::: {.kuis}
**Kuis cepat 8.3** Sebuah sekat memisahkan 1 mol O₂ dan 1 mol O₂ pada suhu dan volume yang sama. Di wadah lain, sekat memisahkan 1 mol ¹⁶O₂ dan 1 mol ¹⁸O₂ pada keadaan yang sama. Berapa Δ*S* di setiap wadah bila sekatnya dibuka? Apa yang dapat kamu ukur untuk membuktikan bahwa keadaan salah satu wadah berubah?
:::
