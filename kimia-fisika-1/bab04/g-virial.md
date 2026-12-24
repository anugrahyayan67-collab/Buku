## 4.7 Persamaan virial dan suhu Boyle

Di subbab 4.1 kita menguji satu titik di tengah grafik. Sekarang mulailah dari ujung kiri, ketika tekanan mendekati nol. Semua kurva menuju satu, tetapi sebagian menanjak dan sebagian menurun. Untuk mengukur perbedaan itu, kita uraikan *Z* dalam pangkat konsentrasi molar.

Bayangkan dua deret data pada suhu yang sama. Tuliskan $c=n/V$ untuk konsentrasi molar gas. Pada $c$ sebesar 0,10 dan 0,20 mol L⁻¹, gas pertama memberi $Z=0{,}990$ dan 0,980. Untuk gas kedua kita membaca 1,002 dan 1,004. Saat konsentrasi digandakan, selisih terhadap satu ikut berlipat dua dengan arah yang berbeda pada masing-masing gas. Jika pola ini bertahan saat kita mengencerkan gas, cukup satu bilangan untuk merangkum kecenderungan awal setiap deret.

Untuk gas pertama hasil bagi $(Z-1)/c$ sama dengan −0,100 L mol⁻¹ pada kedua titik. Untuk gas kedua nilainya +0,020 L mol⁻¹. Angka pertama menyatakan penurunan, sedangkan angka kedua menyatakan kenaikan. Mengapa kita menduga ada keteraturan semacam ini ketika gas sangat renggang?

Di dalam gas yang sangat renggang, satu molekul jarang berada cukup dekat dengan molekul lain untuk berinteraksi kuat. Jika kita menggandakan jumlah molekul dalam volume yang sama, peluang menemukan satu tetangga di sekitar molekul yang kita ikuti kira-kira menjadi dua kali lipat. Peluang menemukan dua tetangga sekaligus meningkat lebih cepat. Karena $c=n/V=1/V_\mathrm{m}$, kita susun koreksi terhadap satu dalam pangkat $1/V_\mathrm{m}$. Hasilnya disebut **persamaan virial**.

$$
Z = \frac{pV_\text{m}}{RT} = 1 + \frac{B}{V_\text{m}} + \frac{C}{V_\text{m}^2} + \cdots \qquad \text{(4.9)}
$$

Koefisien *B* disebut **koefisien virial kedua** dan *C* koefisien virial ketiga. Untuk satu gas murni keduanya bergantung pada suhu. Karena tiap suku tidak bersatuan, *B* mempunyai satuan volume molar dan *C* mempunyai satuan kuadrat volume molar.

Pada tekanan rendah, kita bisa menaksir konsentrasi yang muncul dalam koreksi pertama dengan nilai idealnya. Tepatnya, $1/V_\mathrm{m}=p/(ZRT)$. Karena *Z* sudah dekat dengan satu dan koreksinya sendiri kecil, mengganti *Z* pada penyebut dengan satu baru memengaruhi suku orde kedua dalam tekanan. Kita peroleh

$$
Z \approx 1 + \frac{Bp}{RT} . \qquad \text{(4.10)}
$$

::: {.dalam}
**Lebih dalam · Mengganti sumbu mendatar mengubah koefisien**

Kadang tabel menuliskan $Z=1+B_p p+C_p p^2+\cdots$. Huruf *p* kecil pada kedua koefisien mengingatkan bahwa deretnya ditulis dalam tekanan. Karena tekanan dikalikan dengan $B_p$, satuan koefisien itu harus berupa kebalikan tekanan. Jika $B$ dinyatakan dalam L mol⁻¹, membaginya dengan $RT$ dalam L bar mol⁻¹ memberi bar⁻¹. Itulah koefisien $B_p=B/(RT)$ yang kita baca pada (4.10).

Pada orde berikutnya, sekadar membagi $C$ dengan kuadrat $RT$ akan melewatkan satu sumbangan. Untuk melihat asalnya, tulis $y=p/(RT)$. Karena $y=cZ$, persamaan (4.9) memberi $y=c+Bc^2+\cdots$. Pada orde pertama $c$ hampir sama dengan $y$. Maka untuk menghitung $c$ sampai orde kedua, pindahkan suku kuadrat ke kiri dan pakai $c^2\approx y^2$ di suku kecil itu saja. Hasilnya $c\approx y-By^2$.

Masukkan kembali ke $Z=1+Bc+Cc^2+\cdots$. Suku $Bc$ menyumbang $By-B^2y^2$, sementara $Cc^2$ menyumbang $Cy^2$ pada orde yang dipertahankan. Kita memperoleh

$$
Z=1+B y+(C-B^2)y^2+\cdots,\qquad C_p=\frac{C-B^2}{(RT)^2}.
$$

Jika dua tabel tampak tidak sepakat, lihat dahulu apakah keduanya menguraikan besaran yang sama terhadap variabel yang sama. Mengubah satuan saja tidak dapat memperbaiki perbedaan bentuk deret.
:::

Sekarang kita bisa menguji model van der Waals dengan mengajukan pertanyaan lebih sempit. Seberapa baik model itu meramalkan suku pertama yang membuat gas berbeda dari gas ideal?

Pada tekanan yang cukup rendah, tanda *B* menentukan ke arah mana kurva meninggalkan garis $Z=1$. Untuk melihat asal tanda itu, kalikan persamaan van der Waals dengan $V_\mathrm{m}/(RT)$.

$$
Z=\frac{1}{1-b/V_\mathrm{m}}-\frac{a}{RTV_\mathrm{m}}.
$$

Bila $b/V_\mathrm{m}$ kecil, kita dapat memakai dua suku pertama deret geometri $1/(1-x)=1+x+x^2+\cdots$ dengan $x=b/V_\mathrm{m}$. Suku linear dari pecahan pertama menyumbang $b/V_\mathrm{m}$. Setelah koreksi tarikan dikurangkan, koefisien yang mengalikan $1/V_\mathrm{m}$ menjadi

$$
B = b - \frac{a}{RT} . \qquad \text{(4.11)}
$$

Pada suhu rendah, suku $a/(RT)$ besar sehingga *B* dapat bernilai negatif. Ketika suhu naik, sumbangan relatif tarikan mengecil. Suhu tempat $B=0$ disebut **suhu Boyle** $T_\text{B}$. Menurut van der Waals, $T_\text{B}=a/(Rb)$.

Bandingkan dengan CO₂ di sekitar 450 bar. Di sana kurva melintasi garis $Z=1$ dengan kemiringan yang cukup besar. Pada suhu Boyle, justru kemiringan awal kurva $Z$ terhadap *p* yang nol. Suku berpangkat dua dan lebih tinggi masih dapat membelokkan kurva saat tekanan naik.

| Gas | *B* pada 273 K (cm³ mol⁻¹) | $T_\text{B}$ acuan (K) |
|---|---|---|
| He | +11,95 | 22,6 |
| N₂ | −10,33 | 327,2 |
| Ar | −21,24 | 411,5 |
| O₂ | −21,78 | 405,9 |
| CO₂ | −150,49 | 714,8 |

Tabel 4.3 Koefisien virial kedua pada **273,00 K** dari persamaan acuan dalam CoolProp (HEOS), dibulatkan ke 0,01 cm³ mol⁻¹ untuk memudahkan hitung ulang. Suhu Boyle di kolom kanan diambil dari tabulasi pustaka. Dua kolom itu diperoleh dengan cara berbeda.

Kolom tengah memuat hasil perhitungan pada satu suhu. Untuk menggunakannya pada suhu lain, kita memerlukan informasi baru. Pilihan pertama adalah menghitung lagi dengan persamaan acuan. Pilihan kedua, yang akan kita uji di sini, adalah memperkirakan perubahan $B$ dengan bentuk fungsi sederhana. Hanya dua titik yang kita gunakan untuk menetapkan kurva. Karena itu hasil pada suhu ketiga dapat menjadi ujian yang berguna.

Gambar 4.11 menghubungkan dua informasi untuk setiap gas, yaitu *B* pada 273 K dan suhu ketika *B* nol. Garis tersebut adalah hasil pencocokan sederhana. Perhatikan bahwa *B* helium sudah positif pada 273 K, sementara *B* CO₂ masih negatif hingga di atas 700 K.

![Gambar 4.11 Koefisien virial kedua terhadap suhu, dari rumus $B = b' - a'/T$ yang dicocokkan pada nilai *B* di 273 K dan suhu Boyle pada tabel (Tabel 4.3). Penanda menunjukkan suhu Boyle dalam rentang gambar. Suhu Boyle He berada di kiri rentang ini. Garis Ar dan O₂ hampir berimpit.](fig/virialB.png){width=80%}

Untuk menelusuri satu garis, ambil nitrogen. Pada suhu Boyle, $B=0$ sehingga $a'=b'T_\mathrm B$. Masukkan hubungan ini ke bentuk kurva pada keterangan gambar. Dengan membagi nilainya pada dua suhu, kita dapat menghilangkan $b'$.

$$
B(T)=B(273\ \mathrm K)\frac{1-T_\mathrm B/T}{1-T_\mathrm B/(273\ \mathrm K)}.
$$

Pada 298,15 K kita memperoleh $(-10{,}33\ \mathrm{cm^3\,mol^{-1}})(1-327{,}2/298{,}15)/(1-327{,}2/273)=-5{,}07$ cm³ mol⁻¹. Nilai acuan CoolProp sekitar −4,91 cm³ mol⁻¹. Besarnya meleset sekitar 3,25%. Contoh berikut memperlihatkan seberapa jauh kesalahan itu terbawa ke *Z*.

::: {.contoh}
**Contoh 4.19 · Seberapa salah gas ideal untuk nitrogen di laboratorium?**

Dari pencocokan dua titik pada Gambar 4.11, *B* nitrogen pada 25 °C sekitar −5,07 cm³ mol⁻¹. Berapa faktor kompresi N₂ pada 25 °C dan 20,0 bar menurut persamaan virial yang dipotong setelah suku kedua? Berapa persen kesalahan bila jumlah gas dihitung dengan *pV* = *nRT*?

**Perkiraan.** Karena *B* negatif, *Z* akan sedikit di bawah satu. Ubah 5 cm³ mol⁻¹ menjadi 0,005 L mol⁻¹. Hasil kalinya dengan 20 bar hanya sekitar 0,1 L bar mol⁻¹ dibandingkan dengan *RT* yang mendekati 25 L bar mol⁻¹. Penyimpangannya sekitar empat per seribu.

**Penyelesaian.** Bentuk tekanan persamaan virial, $Z \approx 1 + Bp/RT$, memberi
$$
Z = 1 + \frac{(-5{,}07 \times 10^{-6}\ \text{m}^3\,\text{mol}^{-1})(20{,}0 \times 10^5\ \text{Pa})}{(8{,}314\ \text{J K}^{-1}\,\text{mol}^{-1})(298{,}15\ \text{K})} = 0{,}9959 .
$$
Untuk volume tabung tetap, jumlah mol ideal dibagi jumlah mol dari pendekatan virial sama dengan $Z$, karena $[pV/(RT)]/[pV/(ZRT)]=Z$. Jadi taksiran ideal lebih rendah 0,41% daripada taksiran virial.

**Memahami hasil.** Terhadap nilai acuan $Z=0{,}99702$, taksiran virial meleset sekitar 0,11%. Jadi galat beberapa persen pada *B* tidak otomatis menjadi galat beberapa persen pada *Z*. Hanya bagian kecil dari *Z* yang berasal dari suku koreksi. Pada 200 bar kita perlu memeriksa lagi suku yang diabaikan.
:::

::: {.contoh}
**Contoh 4.20 · Koreksi virial untuk CO₂**

Untuk CO₂ pada 0 °C atau 273,15 K, persamaan acuan memberi $B = -150{,}30$ cm³ mol⁻¹. Nilai ini sedikit berbeda dari Tabel 4.3 karena suhu tabel tepat 273,00 K. Hitung *Z* pada 1,00 bar dan 10,0 bar, lalu persentase kesalahan bila volumenya dihitung dengan persamaan gas ideal.

**Perkiraan.** Pada suhu tetap, persamaan (4.10) membuat selisih dari satu sebanding dengan tekanan. Bila tekanannya naik sepuluh kali lipat, selisih itu seharusnya meningkat sepuluh kali lipat juga selama pendekatan masih berlaku.

**Penyelesaian.** Dengan $B = -0{,}15030$ L mol⁻¹ dan $RT = (0{,}083\,14)(273{,}15) = 22{,}71$ L bar mol⁻¹:
$$
Z(p)\approx1+\frac{(-0{,}15030\ \mathrm{L\,mol^{-1}})p}{22{,}71\ \mathrm{L\,bar\,mol^{-1}}}.
$$
Kita memperoleh $Z=0{,}9934$ pada 1,00 bar dan $Z=0{,}934$ pada 10,0 bar. Karena rasio volume ideal terhadap volume hitungan virial adalah $1/Z$, persamaan gas ideal memberi volume 0,7% terlalu besar pada 1 bar dan 7% terlalu besar pada 10 bar.

**Memahami hasil.** Pada 1 bar, nilai acuan 0,99341 dan hitungan virial berbeda sekitar 0,0027%. Pada 10 bar, nilai acuan 0,93005 dan hitungan virial berbeda sekitar 0,40%. Semua persentase ini memakai nilai acuan sebagai pembagi. Galat volume ideal terhadap acuan pada 10 bar sudah mencapai 7,52%. Jika batas galatnya 1%, rumus virial masih berguna di kedua titik yang diuji, sedangkan persamaan ideal hanya memenuhi batas di titik pertama.
:::

::: {.contoh}
**Contoh 4.21 · Suhu Boyle menurut van der Waals**

Hitung suhu Boyle N₂ dan He dari tetapan van der Waals, lalu bandingkan dengan Tabel 4.3.

**Perkiraan.** Dalam persamaan van der Waals, suhu Boyle sebanding dengan rasio *a* terhadap *b*. Nilai *a* nitrogen puluhan kali nilai helium, sedangkan kedua nilai *b* berbeda kurang dari dua kali lipat. Kita mengharapkan suhu Boyle nitrogen jauh lebih tinggi.

**Penyelesaian.** Untuk nitrogen, kita peroleh

$$
T_\mathrm{B}=\frac{1{,}370\ \mathrm{L^2\,bar\,mol^{-2}}}{(0{,}08314\ \mathrm{L\,bar\,K^{-1}\,mol^{-1}})(0{,}0387\ \mathrm{L\,mol^{-1}})}\approx426\ \mathrm K.
$$

Untuk helium, pembilangnya menjadi 0,0346 L² bar mol⁻² dan volume yang dikecualikan menjadi 0,0238 L mol⁻¹. Hasilnya 17,5 K.

**Memahami hasil.** Dibandingkan dengan Tabel 4.3, taksiran untuk nitrogen terlalu tinggi sekitar 30% dan untuk helium terlalu rendah sekitar 23%. Urutannya tetap benar. Pada suhu kamar dan tekanan rendah, *Z* nitrogen mula-mula turun dan *Z* helium naik ketika tekanannya dinaikkan.
:::

### Mengambil koefisien virial dari sederet pengukuran

Bayangkan kita memperoleh sejumlah volume molar pada suhu tetap. Jika $Z$ digambar langsung terhadap tekanan, semua titik pada tekanan rendah berkumpul begitu dekat ke satu sehingga perbedaan dua gas sulit terlihat. Dengan memilih sumbu yang lain, perbedaan kecil itu dapat dibuat jelas.

Pakai lagi $c=1/V_\mathrm{m}$. Dalam persamaan (4.9), pengaruh pertama di luar angka satu sebanding dengan $c$. Karena itu kurangi satu dari setiap nilai $Z$, lalu bagi hasilnya dengan $c$. Selama $c$ belum nol, kita mempunyai

$$
\frac{Z-1}{c}=B+Cc+\cdots .
$$

Jika $c$ dinyatakan dalam mol L⁻¹, sumbu tegak kini mempunyai satuan L mol⁻¹. Pada konsentrasi rendah, suku yang masih memuat $c$ makin kecil. Jadi yang harus kita baca untuk menaksir $B$ adalah **perpotongan garis dengan sumbu tegak**. Perhatikan data latihan berikut.

| $c$ (mol L⁻¹) | $Z$ | $(Z-1)/c$ (L mol⁻¹) |
|---:|---:|---:|
| 0,100 | 0,9902 | −0,098 |
| 0,200 | 0,9808 | −0,096 |
| 0,300 | 0,9718 | −0,094 |

Setiap langkah 0,100 mol L⁻¹ ke kanan menaikkan hasil bagi sebesar 0,002 L mol⁻¹. Mundur satu langkah dari baris pertama membawa kita ke −0,100 L mol⁻¹, taksiran $B$ dari pola ini. Kemiringannya sebesar $0{,}002/0{,}100=0{,}020$ L² mol⁻² memberi taksiran $C$ bila suku lebih tinggi dapat diabaikan.

Seperti dalam percobaan termometer gas, kita memakai kecenderungan beberapa pengukuran untuk menaksir suatu batas. Jika kita langsung memasukkan $c=0$, pembilang dan penyebut sama-sama nol. Bahkan sebelum mencapai nol, ketelitian alat sudah menjadi penting. Galat 0,0001 pada $Z$ akan menggeser hasil bagi sebesar 0,001 L mol⁻¹ pada baris pertama. Pada konsentrasi sepuluh kali lebih kecil, pengaruh galat yang sama menjadi sepuluh kali lebih besar. Kita memerlukan beberapa titik untuk menilai sekaligus kelengkungan kurva dan penyebaran hasil.

::: {.kuis}
**Kuis cepat 4.7** Pada 600 K, koefisien virial kedua CO₂ menjadi jauh lebih kecil nilai mutlaknya daripada pada 273 K. Mengapa?
:::
