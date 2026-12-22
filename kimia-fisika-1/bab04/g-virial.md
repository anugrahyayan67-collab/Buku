## 4.7 Persamaan virial dan suhu Boyle

Di subbab 4.1 kita menguji satu titik di tengah grafik. Sekarang mulailah dari ujung kiri, ketika tekanan mendekati nol. Semua kurva menuju satu, tetapi sebagian menanjak dan sebagian menurun. Untuk mengukur perbedaan itu, kita uraikan *Z* dalam pangkat konsentrasi molar.

Di dalam gas yang sangat renggang, satu molekul jarang berada cukup dekat dengan molekul lain untuk berinteraksi kuat. Jika kita menggandakan jumlah molekul dalam volume yang sama, peluang menemukan satu tetangga di sekitar molekul yang kita ikuti kira-kira menjadi dua kali lipat. Peluang menemukan dua tetangga sekaligus meningkat lebih cepat. Karena konsentrasi molar adalah $n/V=1/V_\mathrm{m}$, kita susun koreksi terhadap satu dalam pangkat $1/V_\mathrm{m}$. Hasilnya disebut **persamaan virial**.

$$
Z = \frac{pV_\text{m}}{RT} = 1 + \frac{B}{V_\text{m}} + \frac{C}{V_\text{m}^2} + \cdots \qquad \text{(4.9)}
$$

Koefisien *B* disebut **koefisien virial kedua** dan *C* koefisien virial ketiga. Untuk satu gas murni keduanya bergantung pada suhu. Karena tiap suku tidak bersatuan, *B* mempunyai satuan volume molar dan *C* mempunyai satuan kuadrat volume molar.

Pada tekanan rendah, kita bisa menaksir konsentrasi yang muncul dalam koreksi pertama dengan nilai idealnya. Tepatnya, $1/V_\mathrm{m}=p/(ZRT)$. Karena *Z* sudah dekat dengan satu dan koreksinya sendiri kecil, mengganti *Z* pada penyebut dengan satu baru memengaruhi suku orde kedua dalam tekanan. Kita peroleh

$$
Z \approx 1 + \frac{Bp}{RT} . \qquad \text{(4.10)}
$$

Pada tekanan yang cukup rendah, tanda *B* menentukan ke arah mana kurva meninggalkan garis satu. Untuk melihat asal tanda itu, kalikan persamaan van der Waals dengan $V_\mathrm{m}/(RT)$.

$$
Z=\frac{1}{1-b/V_\mathrm{m}}-\frac{a}{RTV_\mathrm{m}}.
$$

Bila $b/V_\mathrm{m}$ kecil, kita dapat memakai dua suku pertama deret geometri $1/(1-x)=1+x+x^2+\cdots$ dengan $x=b/V_\mathrm{m}$. Suku linear dari pecahan pertama menyumbang $b/V_\mathrm{m}$. Setelah koreksi tarikan dikurangkan, koefisien yang mengalikan $1/V_\mathrm{m}$ menjadi

$$
B = b - \frac{a}{RT} . \qquad \text{(4.11)}
$$

Pada suhu rendah, suku $a/(RT)$ besar sehingga *B* dapat bernilai negatif. Ketika suhu naik, sumbangan relatif tarikan mengecil. Suhu tempat $B=0$ disebut **suhu Boyle** $T_\text{B}$. Menurut van der Waals, $T_\text{B}=a/(Rb)$.

Bandingkan dengan CO₂ di sekitar 450 bar. Di sana kurva melintasi garis satu dengan kemiringan yang cukup besar. Pada suhu Boyle, justru kemiringan awal kurva $Z$ terhadap *p* yang nol. Suku berpangkat dua dan lebih tinggi masih dapat membelokkan kurva saat tekanan naik.

| Gas | *B* pada 273 K (cm³ mol⁻¹) | $T_\text{B}$ acuan (K) |
|---|---|---|
| He | +11,9 | 22,6 |
| N₂ | −10,5 | 327,2 |
| Ar | −21,7 | 411,5 |
| O₂ | −21,8 | 405,9 |
| CO₂ | −149,7 | 714,8 |

Tabel 4.3 Koefisien virial kedua pada 273 K dan suhu Boyle. Kolom kedua menggunakan nilai tabulasi pustaka untuk Ar, N₂ dan CO₂ serta hitungan acuan untuk He dan O₂. Suhu Boyle merupakan nilai pembanding dari tabel pustaka.

Gambar 4.5 menghubungkan dua informasi untuk setiap gas, yaitu *B* pada 273 K dan suhu ketika *B* nol. Garis tersebut adalah hasil pencocokan sederhana. Perhatikan bahwa *B* helium sudah positif pada 273 K, sementara *B* CO₂ masih negatif hingga di atas 700 K.

![Gambar 4.5 Koefisien virial kedua terhadap suhu, dari rumus $B = b' - a'/T$ yang dicocokkan pada nilai *B* di 273 K dan suhu Boyle pada tabel (Tabel 4.3). Penanda menunjukkan suhu Boyle dalam rentang gambar. Suhu Boyle He berada di kiri rentang ini. Garis Ar dan O₂ hampir berimpit.](fig/virialB.png){width=80%}

Untuk menelusuri satu garis, ambil nitrogen. Pada suhu Boyle, $B=0$ sehingga $a'=b'T_\mathrm B$. Masukkan hubungan ini ke bentuk kurva pada keterangan gambar. Dengan membagi nilainya pada dua suhu, kita dapat menghilangkan $b'$.

$$
B(T)=B(273\ \mathrm K)\frac{1-T_\mathrm B/T}{1-T_\mathrm B/(273\ \mathrm K)}.
$$

Pada 298,15 K kita memperoleh $(-10{,}5\ \mathrm{cm^3\,mol^{-1}})(1-327{,}2/298{,}15)/(1-327{,}2/273)=-5{,}15$ cm³ mol⁻¹. Nilai acuan CoolProp sekitar −4,91 cm³ mol⁻¹. Besar hasil interpolasi sekitar 4,9% lebih tinggi. Kita akan melihat pengaruhnya terhadap *Z*.

::: {.contoh}
**Contoh 4.10 · Seberapa salah gas ideal untuk nitrogen di laboratorium?**

Dari Gambar 4.5, *B* nitrogen pada 25 °C sekitar −5,2 cm³ mol⁻¹. Berapa faktor kompresi N₂ pada 25 °C dan 20,0 bar menurut persamaan virial yang dipotong setelah suku kedua? Berapa persen kesalahan bila jumlah gas dihitung dengan *pV* = *nRT*?

**Perkiraan.** Karena *B* negatif, *Z* akan sedikit di bawah satu. Ubah 5 cm³ mol⁻¹ menjadi 0,005 L mol⁻¹. Hasil kalinya dengan 20 bar hanya sekitar 0,1 L bar mol⁻¹ dibandingkan dengan *RT* yang mendekati 25 L bar mol⁻¹. Penyimpangannya sekitar empat per seribu.

**Penyelesaian.** Bentuk tekanan persamaan virial, $Z = 1 + Bp/RT$, memberi
$$
Z = 1 + \frac{(-5{,}2 \times 10^{-6}\ \text{m}^3\,\text{mol}^{-1})(20{,}0 \times 10^5\ \text{Pa})}{(8{,}314\ \text{J K}^{-1}\,\text{mol}^{-1})(298{,}15\ \text{K})} = 0{,}9958 .
$$
Untuk volume tabung tetap, jumlah mol ideal dibagi jumlah mol dari pendekatan virial sama dengan $Z$, karena $[pV/(RT)]/[pV/(ZRT)]=Z$. Jadi taksiran ideal lebih rendah 0,42% daripada taksiran virial.

**Memahami hasil.** Terhadap nilai acuan $Z=0{,}99702$, taksiran virial meleset sekitar 0,12%. Jadi galat beberapa persen pada *B* tidak otomatis menjadi galat beberapa persen pada *Z*. Hanya bagian kecil dari *Z* yang berasal dari suku koreksi. Pada 200 bar kita perlu memeriksa lagi suku yang diabaikan.
:::

::: {.contoh}
**Contoh 4.11 · Koreksi virial untuk CO₂**

Untuk CO₂ pada 273,15 K, gunakan pendekatan $B = -149{,}7$ cm³ mol⁻¹. Hitung *Z* pada 1,00 bar dan 10,0 bar, lalu persentase kesalahan bila volumenya dihitung dengan persamaan gas ideal.

**Perkiraan.** Pada suhu tetap, persamaan (4.10) membuat selisih dari satu sebanding dengan tekanan. Bila tekanannya naik sepuluh kali lipat, selisih itu seharusnya meningkat sepuluh kali lipat juga selama pendekatan masih berlaku.

**Penyelesaian.** Dengan $B = -0{,}1497$ L mol⁻¹ dan $RT = (0{,}083\,14)(273{,}15) = 22{,}71$ L bar mol⁻¹:
$$
Z(p)\approx1+\frac{(-0{,}1497\ \mathrm{L\,mol^{-1}})p}{22{,}71\ \mathrm{L\,bar\,mol^{-1}}}.
$$
Kita memperoleh $Z=0{,}9934$ pada 1,00 bar dan $Z=0{,}934$ pada 10,0 bar. Karena rasio volume ideal terhadap volume hitungan virial adalah $1/Z$, persamaan gas ideal memberi volume 0,7% terlalu besar pada 1 bar dan 7% terlalu besar pada 10 bar.

**Memahami hasil.** Pada 1 bar, nilai acuan 0,99341 dan hitungan virial berbeda kurang dari 0,001%. Pada 10 bar, nilai acuan 0,93005 dan hitungan virial berbeda sekitar 0,43%. Semua persentase ini memakai nilai acuan sebagai pembagi. Galat volume ideal terhadap acuan pada 10 bar sudah mencapai 7,52%. Jika batas galatnya 1%, rumus virial masih berguna di kedua titik yang diuji, sedangkan persamaan ideal hanya memenuhi batas di titik pertama.
:::

::: {.contoh}
**Contoh 4.12 · Suhu Boyle menurut van der Waals**

Hitung suhu Boyle N₂ dan He dari tetapan van der Waals, lalu bandingkan dengan Tabel 4.3.

**Perkiraan.** Dalam persamaan van der Waals, suhu Boyle sebanding dengan rasio *a* terhadap *b*. Nilai *a* nitrogen puluhan kali nilai helium, sedangkan kedua nilai *b* berbeda kurang dari dua kali lipat. Kita mengharapkan suhu Boyle nitrogen jauh lebih tinggi.

**Penyelesaian.** Untuk nitrogen, kita peroleh

$$
T_\mathrm{B}=\frac{1{,}370\ \mathrm{L^2\,bar\,mol^{-2}}}{(0{,}08314\ \mathrm{L\,bar\,K^{-1}\,mol^{-1}})(0{,}0387\ \mathrm{L\,mol^{-1}})}\approx426\ \mathrm K.
$$

Untuk helium, pembilangnya menjadi 0,0346 L² bar mol⁻² dan volume yang dikecualikan menjadi 0,0238 L mol⁻¹. Hasilnya 17,5 K.

**Memahami hasil.** Dibandingkan dengan Tabel 4.3, taksiran untuk nitrogen terlalu tinggi sekitar 30% dan untuk helium terlalu rendah sekitar 23%. Urutannya tetap benar. Pada suhu kamar dan tekanan rendah, *Z* nitrogen mula-mula turun dan *Z* helium naik ketika tekanannya dinaikkan.
:::

::: {.kuis}
**Kuis cepat 4.7** Pada 600 K, koefisien virial kedua CO₂ menjadi jauh lebih kecil nilai mutlaknya daripada pada 273 K. Mengapa?
:::

