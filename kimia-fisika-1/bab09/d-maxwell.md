## 9.6 Hubungan Maxwell

Tidak ada alat yang dapat dicelupkan ke dalam air untuk membaca entropinya. Tekanan, volume, dan suhu dapat diukur dengan mudah. Subbab ini menunjukkan bahwa perubahan entropi terhadap tekanan sudah tersembunyi di dalam data pemuaian, dan kita hanya perlu tahu di mana mencarinya.

Kembali ke Contoh 9.20. Tekanan 100 bar menurunkan entropi air pada 25 °C dari 69,95 menjadi 69,90 J K⁻¹ mol⁻¹, atau 0,047 J K⁻¹ mol⁻¹ lebih kecil. Kenaikan 10 K membesarkan volume airnya 0,055 cm³ mol⁻¹. Kedua perubahan silang ini berasal dari permukaan $G_\text{m}(T, p)$ yang sama. Bila permukaannya mulus, urutan pengambilan kemiringan tidak berpengaruh.

$$
\frac{\partial}{\partial p}\left(\frac{\partial G}{\partial T}\right)_p = \frac{\partial}{\partial T}\left(\frac{\partial G}{\partial p}\right)_T
$$

Ruas kiri adalah perubahan $-S$ terhadap tekanan, dan ruas kanan perubahan *V* terhadap suhu.

::: {.inti}
$$
\left(\frac{\partial S}{\partial p}\right)_T = -\left(\frac{\partial V}{\partial T}\right)_p \qquad \text{(9.10)}
$$

Zat yang memuai ketika dipanaskan akan berkurang entropinya ketika ditekan pada suhu tetap.
:::

::: {.contoh}
**Contoh 9.28 · Menguji dengan tabel uap**

Tabel uap air memberi data berikut di sekitar 300 °C dan 10 bar. Periksa persamaan (9.10).

| Pada 300 °C | 9 bar | 11 bar |
|---|---:|---:|
| $S_\text{m}$ (J K⁻¹ mol⁻¹) | 129,290 | 127,497 |

| Pada 10 bar | 295 °C | 305 °C |
|---|---:|---:|
| $V_\text{m}$ (cm³ mol⁻¹) | 4 602,97 | 4 692,35 |

**Perkiraan.** Entropi turun hampir 2 J K⁻¹ mol⁻¹ untuk 2 bar. Volume naik sekitar 90 cm³ mol⁻¹ untuk 10 K. Setelah satuannya disamakan, keduanya harus sebanding.

**Penyelesaian.** Dari tabel pertama,

$$
\left(\frac{\partial S_\text{m}}{\partial p}\right)_T \approx \frac{127{,}497 - 129{,}290}{2 \times 10^5} = -8{,}97 \times 10^{-6}\ \text{J K}^{-1}\ \text{mol}^{-1}\ \text{Pa}^{-1}.
$$

Dari tabel kedua, $-(89{,}38 \times 10^{-6})/10 = -8{,}94 \times 10^{-6}$ m³ K⁻¹ mol⁻¹. Satu J Pa⁻¹ sama dengan 1 m³, sehingga satuannya cocok.

**Memahami hasil.** Selisihnya 0,3%, dan itu berasal dari lebar langkah yang kita ambil. Dua tabel yang tampaknya tidak berkaitan ternyata memuat keterangan yang sama. Orang yang menyusun tabel uap memakai hubungan ini untuk memeriksa apakah datanya konsisten.
:::

### Tiga saudara lainnya

Setiap baris Tabel 9.1 menghasilkan satu hubungan dengan cara yang sama. Ambil kemiringan kedua secara silang, lalu samakan.

| Dari | Hubungan Maxwell | Kegunaan yang paling sering |
|---|---|---|
| *dU* | $(\partial T/\partial V)_S = -(\partial p/\partial S)_V$ | perubahan suhu pada pemuaian adiabatik |
| *dH* | $(\partial T/\partial p)_S = (\partial V/\partial S)_p$ | perubahan suhu pada pemampatan adiabatik |
| *dA* | $(\partial S/\partial V)_T = (\partial p/\partial T)_V$ | entropi ketika volume berubah |
| *dG* | $(\partial S/\partial p)_T = -(\partial V/\partial T)_p$ | entropi ketika tekanan berubah |

*Tabel 9.2 Empat hubungan Maxwell untuk sistem tertutup berkomposisi tetap.*

Dua baris terakhir paling berguna karena ruas kanannya hanya berisi *p*, *V*, dan *T*. Keempatnya tidak perlu dihafal. Tulis diferensial yang kedua variabelnya kamu kunci, dan hubungan itu muncul dalam satu langkah. Pembaca yang lebih suka gambar dapat memakai kotak pada Gambar 9.12 untuk menuliskan diferensialnya lebih dahulu.

![Gambar 9.12 Kotak bantu. Setiap fungsi diapit oleh kedua variabel alaminya. Koefisien sebuah variabel ada di sudut seberangnya. Bila perjalanan dari variabel itu ke seberang searah panah, tandanya plus. Bila melawan panah, tandanya minus. Untuk *G* diperoleh $dG = -S\,dT + V\,dp$.](fig/kotak.png){width=58%}

::: {.ilmuwan}
**Jejak ilmuwan · Empat persegi panjang Maxwell**

Dalam *Theory of Heat* (1871) James Clerk Maxwell menurunkan keempat hubungan itu dengan geometri. Ia menggambar dua isoterm yang berdekatan dan dua adiabat yang berdekatan pada diagram *p* terhadap *V*. Keempat garis mengurung sebuah jajaran genjang kecil. Dari satu sudutnya ia menarik garis mendatar dan tegak, lalu menunjukkan bahwa empat persegi panjang yang berbeda mempunyai luas yang sama dengan jajaran genjang tadi.

Maxwell menjelaskan bagian mana yang datang dari geometri dan bagian mana yang datang dari alam. Kesamaan luas keempat persegi panjang adalah kebenaran geometri semata. Yang diajarkan oleh termodinamika, tulisnya, adalah bahwa luas itu selalu satu satuan, apa pun zatnya dan bagaimana pun keadaannya. Bentuk dengan turunan parsial yang kita pakai ia letakkan di catatan kaki.

*Pelajaran untuk kita.* Satu hubungan dapat mempunyai beberapa bukti. Kalkulus lebih cepat, sedangkan gambar memperlihatkan mengapa hubungan itu benar, yaitu karena kerja satu siklus kecil sama dengan luasnya pada diagram *p*–*V* dan juga pada diagram *T*–*S*.
:::

![Gambar 9.13 Siklus Carnot yang sangat kecil digambar dua kali. Kiri pada diagram *p*–*V*, kanan pada diagram *T*–*S*. Kedua luasnya sama dengan kerja siklus itu. Kesamaan luas inilah isi hubungan Maxwell.](fig/genjang.png){width=92%}

::: {.contoh}
**Contoh 9.29 · Entropi air di dasar laut**

Pada kedalaman sekitar satu kilometer tekanannya sekitar 100 bar. Hitung perubahan entropi molar air ketika ditekan dari 1 ke 101 bar pada 25 °C. Pada 1 bar, $(\partial V_\text{m}/\partial T)_p = 4{,}65 \times 10^{-9}$ m³ K⁻¹ mol⁻¹.

**Perkiraan.** Air memuai sedikit, sehingga entropinya turun sedikit, jauh di bawah 1 J K⁻¹ mol⁻¹.

**Penyelesaian.** $\Delta S_\text{m} \approx -(4{,}65 \times 10^{-9})(1{,}00 \times 10^7) = -0{,}046$ J K⁻¹ mol⁻¹.

**Memahami hasil.** Persamaan keadaan lengkap memberi −0,047. Kenaikan suhu 0,2 K saja sudah cukup untuk menggantinya. Untuk cairan dan padatan, pengaruh tekanan pada entropi hampir selalu boleh diabaikan sampai puluhan bar.
:::

::: {.contoh}
**Contoh 9.30 · Rumus lama dari jalan baru**

Pakai baris ketiga dan keempat Tabel 9.2 untuk gas ideal. Cocokkah hasilnya dengan rumus di 8.2?

**Penyelesaian.** Untuk gas ideal $(\partial p/\partial T)_V = nR/V$, sehingga $dS = nR\,dV/V$ dan $\Delta S = nR\ln(V_2/V_1)$. Dengan tekanan, $(\partial V/\partial T)_p = nR/p$, sehingga $\Delta S = -nR\ln(p_2/p_1)$.

**Memahami hasil.** Di Bab 8 kita harus membayangkan pemuaian reversibel dan menghitung kalornya. Sekarang persamaan keadaan saja sudah cukup. Ganti gas ideal dengan zat lain, dan cara ini tetap berjalan, sedangkan hitungan kalornya dapat menjadi rumit.
:::

### Tekanan di dalam gas

Pada percobaan Joule, gas memuai ke ruang hampa di dalam wadah terisolasi dan energinya tidak berubah. Untuk mengetahui apakah suhunya berubah, kita perlu tahu bagaimana *U* bergantung pada volume. Dari $dU = T\,dS - p\,dV$ pada suhu tetap,

$$
\pi_T = \left(\frac{\partial U}{\partial V}\right)_T = T\left(\frac{\partial S}{\partial V}\right)_T - p = T\left(\frac{\partial p}{\partial T}\right)_V - p . \qquad \text{(9.11)}
$$

Besaran $\pi_T$ disebut **tekanan dalam**. Ruas kanannya hanya memerlukan persamaan keadaan. Untuk gas ideal $T(nR/V) - p = 0$, sehingga *U* tidak bergantung pada volume. Pernyataan yang dahulu kita terima sebagai hasil percobaan kini menjadi akibat dari $pV = nRT$.

::: {.contoh}
**Contoh 9.31 · Nitrogen yang memuai tanpa kerja**

Gas van der Waals memenuhi $p = RT/(V_\text{m} - b) - a/V_\text{m}^2$. (a) Tentukan $\pi_T$. (b) Untuk N₂, $a = 1{,}370$ L² bar mol⁻². Hitung kenaikan $U_\text{m}$ ketika volumenya bertambah dari 1,00 ke 10,0 L mol⁻¹ pada 300 K. (c) Bila wadahnya terisolasi dan $C_{V,\text{m}} \approx 20{,}8$ J K⁻¹ mol⁻¹, berapa perubahan suhunya?

**Perkiraan.** Molekul saling menarik. Menjauhkannya memerlukan energi, jadi *U* naik pada suhu tetap. Bila tidak ada energi dari luar, gas mendingin.

**Penyelesaian.** (a) $T(\partial p/\partial T)_V = RT/(V_\text{m} - b)$, dan setelah dikurangi *p* tersisa $\pi_T = a/V_\text{m}^2$. (b)

$$
\Delta U_\text{m} = \int_{1}^{10}\frac{a}{V_\text{m}^2}\,dV_\text{m} = a\left(\frac{1}{1{,}00} - \frac{1}{10{,}0}\right) = 1{,}233\ \text{L bar mol}^{-1} = 123\ \text{J mol}^{-1}.
$$

(c) Energinya harus tetap, sehingga $\Delta T \approx -123/20{,}8 = -5{,}9$ K.

**Memahami hasil.** Persamaan keadaan nitrogen yang teliti memberi 128 J mol⁻¹, jadi model sederhana ini cukup baik. Hanya *a*, ukuran tarikan antarmolekul, yang muncul. Ukuran molekul *b* tidak berpengaruh, sebab bola keras yang tidak saling menarik tidak menyimpan energi potensial.
:::

### Bukan hanya untuk gas

Hubungan Maxwell lahir dari $dU$, dan $dU$ dapat ditulis untuk sistem yang kerjanya bukan $-p\,dV$. Pita karet yang ditarik dengan gaya *f* sejauh $dL$ menerima kerja $f\,dL$. Energi Helmholtznya berubah menurut $dA = -S\,dT + f\,dL$, dan kemiringan silangnya memberi $(\partial S/\partial L)_T = -(\partial f/\partial T)_L$.

::: {.contoh}
**Contoh 9.32 · Karet yang hangat di bibir**

Sebuah pita karet menahan gaya 2,0 N pada panjang tertentu dan 300 K. Pada panjang tetap, gayanya kira-kira sebanding dengan suhu. (a) Hitung $(\partial S/\partial L)_T$. (b) Pita ditarik 10 cm lagi pada suhu tetap. Berapa kalor yang dilepaskannya bila gayanya dianggap 2,0 N?

**Perkiraan.** Kerja tariknya $2{,}0 \times 0{,}10 = 0{,}20$ J. Bila karet hanya menyimpan "entropi", seluruh kerja itu keluar lagi sebagai kalor.

**Penyelesaian.** (a) Karena $f \propto T$, $(\partial f/\partial T)_L = f/T = 6{,}7 \times 10^{-3}$ N K⁻¹, sehingga entropinya berubah $-6{,}7 \times 10^{-3}$ J K⁻¹ untuk setiap meter. (b) $\Delta S = -6{,}7 \times 10^{-4}$ J K⁻¹ dan $q = T\Delta S = -0{,}20$ J.

**Memahami hasil.** Rantai polimer yang kusut menjadi lebih lurus ketika ditarik, dan rantai lurus mempunyai lebih sedikit susunan. Tempelkan karet gelang lebar pada bibir, tarik dengan cepat, dan kamu akan merasakan hangatnya. Bila tarikannya dilepas, karet terasa dingin. Pegas baja berlaku lain karena energinya tersimpan di dalam ikatan.
:::

![Gambar 9.14 Rantai polimer sebelum dan sesudah ditarik. Susunan yang mungkin berkurang ketika rantai diluruskan, sehingga entropi turun dan kalor dilepaskan.](fig/karet.png){width=82%}

::: {.contoh}
**Contoh 9.33 · Mengintip garis didih**

Pada 100 °C air dan uapnya setimbang. Penguapan satu mol menyerap 40,65 kJ dan volumenya bertambah 0,03010 m³. Pakai $(\partial S/\partial V)_T = (\partial p/\partial T)_V$ untuk menaksir kenaikan tekanan uap setiap kelvin.

**Perkiraan.** Entropi penguapannya sekitar 109 J K⁻¹ mol⁻¹. Dibagi 0,03 m³ hasilnya beberapa kilopascal per kelvin.

**Penyelesaian.** Selama kedua fase hadir, tekanan hanya bergantung pada suhu. Turunan entropi terhadap volume menjadi perbandingan perubahan entropi dan volume selama penguapan,

$$
\frac{dp}{dT} = \frac{\Delta_\text{vap}S}{\Delta_\text{vap}V} = \frac{40\,650/373{,}15}{0{,}03010} = 3{,}62 \times 10^3\ \text{Pa K}^{-1}.
$$

**Memahami hasil.** Tabel uap memberi 3,62 kPa K⁻¹. Panci tekan yang menaikkan tekanan 1 bar menaikkan titik didih sekitar 20 K. Taksiran garis lurus memberi 28 K, terlalu besar karena garis didih makin curam pada suhu yang lebih tinggi. Persamaan ini mempunyai nama sendiri, dan Bab 10 akan membangunnya dari potensial kimia.
:::

::: {.kuis}
**Kuis cepat 9.6** Air pada 2 °C menyusut ketika dipanaskan. Apakah entropinya naik atau turun bila ditekan pada suhu tetap? Apakah air itu melepaskan atau menyerap kalor?
:::

## 9.7 Pemuaian dan kompresibilitas

Isi penuh sebuah botol kaca dengan air 20 °C, tutup rapat tanpa menyisakan udara, lalu letakkan di bawah sinar Matahari. Air ingin memuai, kaca hampir tidak memberi ruang. Untuk mengetahui seberapa besar tekanannya, kita memerlukan dua sifat yang ada di tabel hampir semua zat.

::: {.inti}
$$
\alpha = \frac1V\left(\frac{\partial V}{\partial T}\right)_p , \qquad \kappa_T = -\frac1V\left(\frac{\partial V}{\partial p}\right)_T \qquad \text{(9.12)}
$$

**Koefisien pemuaian** α adalah bagian volume yang bertambah untuk setiap kelvin. **Kompresibilitas isotermal** $\kappa_T$ adalah bagian volume yang hilang untuk setiap satuan tekanan. Tanda minus membuat $\kappa_T$ selalu positif.
:::

Untuk gas ideal $\alpha = 1/T$ dan $\kappa_T = 1/p$. Pada 25 °C dan 1 bar nilai α gas $3{,}35 \times 10^{-3}$ K⁻¹, sedangkan air $2{,}57 \times 10^{-4}$ K⁻¹ dan tembaga $4{,}95 \times 10^{-5}$ K⁻¹. Kompresibilitasnya berbeda jauh lebih besar. Gas 1 bar⁻¹, air $4{,}52 \times 10^{-5}$ bar⁻¹, dan tembaga $7{,}3 \times 10^{-7}$ bar⁻¹.

Bila volume dijaga tetap, pemuaian karena suhu harus ditiadakan oleh pemampatan, $\alpha\,dT = \kappa_T\,dp$. Jadi

$$
\left(\frac{\partial p}{\partial T}\right)_V = \frac{\alpha}{\kappa_T} . \qquad \text{(9.13)}
$$

::: {.contoh}
**Contoh 9.34 · Botol yang terlalu penuh**

Botol tertutup terisi penuh air 20 °C pada 1 bar. Pada suhu itu $\alpha = 2{,}07 \times 10^{-4}$ K⁻¹ dan $\kappa_T = 4{,}59 \times 10^{-5}$ bar⁻¹. Berapa kenaikan tekanan bila airnya menghangat 10 K? Anggap botolnya tidak memuai.

**Perkiraan.** Pemuaian 0,2% harus dilawan oleh pemampatan 0,2%, dan air memerlukan sekitar 50 bar untuk itu.

**Penyelesaian.** $\alpha/\kappa_T = 4{,}51$ bar K⁻¹ pada 20 °C, sehingga taksirannya 45 bar. Pada 25 °C perbandingannya sudah 5,69 bar K⁻¹, dan memakai nilai di tengah selang memberi 57 bar.

**Memahami hasil.** Persamaan keadaan air memberi kenaikan 58 bar, jadi nilai tengah selang jauh lebih baik daripada nilai awal. Botol kaca biasa akan pecah. Kaca nyata memang ikut memuai dan meregang sedikit, sehingga tekanannya lebih kecil, tetapi pelajarannya tetap. Selalu sisakan ruang udara di dalam wadah cairan. Ruang sekecil 1% sudah cukup, sebab udara menyusut dengan mudah.
:::

::: {.contoh}
**Contoh 9.35 · Air pada 4 °C**

Pada 4 °C α air nol. Apa akibatnya bagi pengaruh tekanan pada entropi, dan bagi perubahan suhu ketika air dimampatkan secara adiabatik? Bandingkan dengan 25 °C untuk kenaikan 100 bar.

**Perkiraan.** Bila volume tidak berubah dengan suhu, entropi tidak berubah dengan tekanan. Pemampatan adiabatik tidak akan mengubah suhu.

**Penyelesaian.** Baris kedua Tabel 9.2 bersama $(\partial V/\partial S)_p = (\partial V/\partial T)_p\,(T/C_p)$ memberi

$$
\left(\frac{\partial T}{\partial p}\right)_S = \frac{TV_\text{m}\alpha}{C_{p,\text{m}}} .
$$

Pada 4 °C nilainya nol. Pada 25 °C, $(298{,}15)(18{,}07 \times 10^{-6})(2{,}57 \times 10^{-4})/75{,}3 = 1{,}84 \times 10^{-8}$ K Pa⁻¹, atau 0,18 K untuk 100 bar.

**Memahami hasil.** Air laut yang tenggelam ke kedalaman menghangat sedikit hanya karena tertekan. Ahli kelautan harus mengoreksi pengaruh ini sebelum membandingkan suhu air permukaan dan air dalam. Di bawah 4 °C air tawar justru mendingin ketika dimampatkan.
:::

![Gambar 9.15 Koefisien pemuaian air pada 1 bar. Di bawah 4 °C nilainya negatif, sehingga menurut persamaan (9.10) entropi air naik ketika ditekan.](fig/alfa.png){width=76%}

### Mengapa $C_p$ lebih besar daripada $C_V$

Untuk gas ideal selisihnya *R* per mol (6.2). Untuk zat lain selisih itu dapat dihitung dari α dan $\kappa_T$.

::: {.dalam}
**Lebih dalam · Selisih kapasitas kalor untuk zat apa pun**

Anggap *S* sebagai fungsi *T* dan *V*, lalu ubah suhunya pada tekanan tetap. Entropi berubah lewat dua jalan, langsung karena suhu dan tidak langsung karena volume ikut memuai,

$$
\left(\frac{\partial S}{\partial T}\right)_p = \left(\frac{\partial S}{\partial T}\right)_V + \left(\frac{\partial S}{\partial V}\right)_T\left(\frac{\partial V}{\partial T}\right)_p .
$$

Kalikan dengan *T*. Dua suku berbentuk $T(\partial S/\partial T)$ adalah $C_p$ dan $C_V$. Untuk faktor lainnya pakai Maxwell dan persamaan (9.13), $(\partial S/\partial V)_T = (\partial p/\partial T)_V = \alpha/\kappa_T$, serta $(\partial V/\partial T)_p = \alpha V$. Hasilnya

$$
C_p - C_V = \frac{TV\alpha^2}{\kappa_T} . \qquad \text{(9.14)}
$$

Karena α dikuadratkan dan $\kappa_T$ positif, $C_p$ tidak pernah lebih kecil daripada $C_V$. Keduanya sama hanya bila α nol, seperti air pada 4 °C, atau pada nol mutlak.
:::

::: {.contoh}
**Contoh 9.36 · Air, tembaga, dan gas**

Hitung $C_{p,\text{m}} - C_{V,\text{m}}$ pada 25 °C untuk (a) air, dengan $\alpha = 2{,}573 \times 10^{-4}$ K⁻¹, $\kappa_T = 4{,}525 \times 10^{-10}$ Pa⁻¹, dan $V_\text{m} = 18{,}07$ cm³ mol⁻¹, (b) tembaga, dengan $4{,}95 \times 10^{-5}$ K⁻¹, $7{,}3 \times 10^{-12}$ Pa⁻¹, dan 7,11 cm³ mol⁻¹, serta (c) gas ideal.

**Perkiraan.** Cairan dan padatan memuai sedikit, sehingga selisihnya jauh di bawah *R* = 8,3 J K⁻¹ mol⁻¹.

**Penyelesaian.** (a) $(298{,}15)(18{,}07 \times 10^{-6})(2{,}573 \times 10^{-4})^2/(4{,}525 \times 10^{-10}) = 0{,}79$ J K⁻¹ mol⁻¹. (b) Dengan cara yang sama 0,71 J K⁻¹ mol⁻¹. (c) $TV_\text{m}(1/T^2)/(1/p) = pV_\text{m}/T = R$.

**Memahami hasil.** Untuk air selisih itu hanya 1% dari 75,3 J K⁻¹ mol⁻¹, dan untuk tembaga 3% dari 24,4. Mengukur $C_V$ padatan secara langsung hampir mustahil karena diperlukan wadah yang menahan ratusan bar untuk beberapa kelvin pemanasan. Maka $C_p$ yang diukur, lalu $C_V$ dihitung dengan (9.14) untuk dibandingkan dengan teori.
:::

::: {.terapan}
**Bunyi sebagai pengukur kompresibilitas.** Gelombang bunyi memampatkan zat terlalu cepat bagi kalor untuk berpindah, sehingga yang bekerja adalah kompresibilitas adiabatik $\kappa_S = \kappa_TC_V/C_p$. Cepat rambatnya $1/\sqrt{\rho\kappa_S}$. Untuk udara pada 25 °C, memakai $\kappa_T$ memberi 293 m s⁻¹ dan memakai $\kappa_S$ memberi 346 m s⁻¹. Hanya angka kedua yang sesuai dengan pengukuran. Newton memakai cara pertama dan hasilnya memang terlalu rendah. Untuk air kedua angka hampir sama, 1 489 dan 1 497 m s⁻¹, karena $C_p$ dan $C_V$-nya hampir sama. Pengukuran cepat bunyi yang sangat teliti kini menjadi salah satu sumber utama data termodinamika cairan dan gas.
:::

### Koefisien Joule–Thomson dilihat lagi

Di 6.9 kita melihat gas yang melewati sumbat berpori pada entalpi tetap dapat mendingin atau menghangat. Yang diukur di sana adalah $\mu_\text{JT} = (\partial T/\partial p)_H$. Sekarang kita dapat menghitungnya dari sifat yang lain.

Mulai dari $dH = T\,dS + V\,dp$. Dengan *S* sebagai fungsi *T* dan *p*, $T\,dS = C_p\,dT - TV\alpha\,dp$. Maka $dH = C_p\,dT + V(1 - \alpha T)\,dp$. Untuk $dH = 0$,

$$
\mu_\text{JT} = \left(\frac{\partial T}{\partial p}\right)_H = \frac{V(\alpha T - 1)}{C_p} . \qquad \text{(9.15)}
$$

Tandanya ditentukan oleh perbandingan α dengan $1/T$, yaitu pemuaian zat itu dibandingkan dengan pemuaian gas ideal. Gas ideal tepat $\alpha T = 1$, sehingga suhunya tidak berubah.

::: {.contoh}
**Contoh 9.37 · Empat gas di depan katup**

Pada 25 °C dan 1 bar diketahui data berikut. Hitung $\mu_\text{JT}$ dan tentukan gas yang menghangat ketika melewati katup.

| Gas | $\alpha T - 1$ | $V_\text{m}$ (L mol⁻¹) | $C_{p,\text{m}}$ (J K⁻¹ mol⁻¹) |
|---|---:|---:|---:|
| N₂ | +0,002529 | 24,785 | 29,17 |
| CO₂ | +0,016595 | 24,666 | 37,44 |
| H₂ | −0,000348 | 24,804 | 28,84 |
| He | −0,000527 | 24,801 | 20,79 |

**Perkiraan.** Tarikan antarmolekul pada CO₂ paling kuat, jadi pendinginannya paling besar. H₂ dan He bertanda negatif.

**Penyelesaian.** Untuk N₂, $(24{,}785 \times 10^{-3})(0{,}002529)/29{,}17 = 2{,}15 \times 10^{-6}$ K Pa⁻¹ atau +0,215 K bar⁻¹. Dengan cara yang sama CO₂ +1,09, H₂ −0,030, dan He −0,063 K bar⁻¹.

**Memahami hasil.** Tekanan turun di katup, sehingga gas dengan $\mu_\text{JT}$ positif mendingin. CO₂ mendingin lebih dari 1 K untuk setiap bar. Hidrogen dan helium menghangat. Perbedaan sekecil 0,05% dari sifat gas ideal sudah menentukan arah perubahan suhunya.
:::

::: {.contoh}
**Contoh 9.38 · Suhu balik**

Untuk gas van der Waals pada tekanan rendah, $\mu_\text{JT} \approx (2a/RT - b)/C_{p,\text{m}}$. Untuk N₂, $a = 0{,}1370$ Pa m⁶ mol⁻² dan $b = 3{,}87 \times 10^{-5}$ m³ mol⁻¹. (a) Hitung $\mu_\text{JT}$ pada 298 K. (b) Pada suhu berapa tandanya berganti? Bandingkan dengan nilai yang lebih teliti, 0,215 K bar⁻¹ dan 608 K.

**Perkiraan.** Suku tarikan mengecil bila suhu naik, sedangkan suku ukuran tetap. Pada suhu tinggi suku kedua menang.

**Penyelesaian.** (a) $2a/RT = 1{,}105 \times 10^{-4}$ m³ mol⁻¹, sehingga $\mu_\text{JT} = (1{,}105 - 0{,}387) \times 10^{-4}/29{,}17 = 2{,}46 \times 10^{-6}$ K Pa⁻¹ = 0,246 K bar⁻¹. (b) $T = 2a/Rb = 852$ K.

**Memahami hasil.** Model ini memberi tanda dan besarnya dengan wajar pada suhu kamar, tetapi suhu baliknya meleset 40%. Yang tetap berharga adalah penjelasannya. Pendinginan datang dari tarikan yang harus dilawan ketika molekul saling menjauh, dan pemanasan datang dari tolakan molekul yang terhimpit.
:::

![Gambar 9.16 Koefisien Joule–Thomson pada tekanan rendah terhadap suhu. Gas mendingin di katup hanya bila berada di bawah suhu baliknya. Hidrogen dan helium karena itu harus didinginkan lebih dahulu.](fig/jt.png){width=80%}

::: {.contoh}
**Contoh 9.39 · Air di mulut selang bertekanan tinggi**

Air 25 °C pada 101 bar keluar melalui katup sempit ke 1 bar tanpa bertukar kalor dan dengan kecepatan akhir yang kecil. Hitung perubahan suhunya.

**Perkiraan.** Untuk air $\alpha T = 0{,}077$, jauh di bawah 1. Tandanya negatif, sehingga air menghangat.

**Penyelesaian.** $\mu_\text{JT} = (18{,}07 \times 10^{-6})(0{,}0767 - 1)/75{,}3 = -2{,}21 \times 10^{-7}$ K Pa⁻¹. Untuk $\Delta p = -1{,}00 \times 10^7$ Pa, $\Delta T = +2{,}2$ K.

**Memahami hasil.** Kerja yang dipakai pompa untuk memasukkan air ke tekanan tinggi berubah menjadi energi termal karena gesekan di katup. Pada Contoh 9.22 kita menghitung 9,9 kJ kg⁻¹, dan bila dibagi kapasitas kalor air 4,18 kJ K⁻¹ kg⁻¹ hasilnya 2,4 K. Selisih 0,2 K adalah pemanasan yang sudah terjadi di dalam pompa ketika air dimampatkan (Contoh 9.35).
:::

::: {.awas}
**Joule dan Joule–Thomson adalah dua percobaan.** Pada pemuaian ke ruang hampa yang tetap adalah *U*, dan yang menentukan adalah $\pi_T$. Pada aliran melalui katup yang tetap adalah *H*, dan yang menentukan adalah $\alpha T - 1$. Gas van der Waals selalu mendingin pada percobaan pertama, tetapi dapat menghangat pada percobaan kedua.
:::

::: {.kuis}
**Kuis cepat 9.7** Suatu cairan mempunyai α yang bernilai tepat $1/T$ pada suhu tertentu. Apa yang terjadi pada suhunya ketika melewati katup? Apa yang terjadi pada $C_p - C_V$-nya?
:::
