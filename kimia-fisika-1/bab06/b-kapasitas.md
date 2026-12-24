## 6.2 Kapasitas kalor

Bak kedua di pembuka menunjukkan entalpi reaksi pada 298 K. Kalau percobaan diulang pada 350 K, angkanya sedikit berbeda, karena seng, asam, dan hidrogen yang lebih hangat menyimpan entalpi yang lebih besar. Sebelum dapat membicarakan reaksi pada berbagai suhu, kita perlu tahu seberapa cepat entalpi satu zat bertambah ketika zat itu dipanaskan.

Di 5.5 kapasitas kalor adalah perbandingan antara kalor yang masuk dan kenaikan suhu, dan nilainya bergantung pada cara memanaskan. Sekarang ketergantungan itu dapat dirapikan. Pada volume tetap semua kalor menjadi Δ*U*, dan pada tekanan tetap semua kalor menjadi Δ*H*. Kapasitas kalor karena itu adalah kemiringan grafik *U* atau *H* terhadap suhu.

$$
C_V = \left(\frac{\partial U}{\partial T}\right)_V , \qquad C_p = \left(\frac{\partial H}{\partial T}\right)_p . \qquad \text{(6.6)}
$$

Huruf kecil di kanan bawah kurung menyatakan apa yang dijaga tetap ketika kemiringan itu diukur. Kedua rumus ini mengubah kapasitas kalor dari catatan tentang proses menjadi sifat zat. Kalor bergantung pada jalan, tetapi *U* dan *H* tidak, dan kemiringannya pun tidak.

Selisih keduanya untuk gas ideal sudah kita peroleh di 5.6 dengan mengikuti piston. Dengan entalpi, jalannya hanya satu baris. Karena $H = U + nRT$, kenaikan satu kelvin menaikkan *H* sebesar kenaikan *U* ditambah *nR*.

$$
C_p - C_V = nR \qquad \text{(gas ideal).} \qquad \text{(6.7)}
$$

::: {.contoh}
**Contoh 6.8 · Memanaskan nitrogen dengan dua cara**

Hitung kalor untuk memanaskan 1,00 mol N₂ dari 25 °C ke 100 °C (a) pada tekanan tetap dan (b) pada volume tetap. Pakai $C_{p,\text{m}} = 29{,}12$ J K⁻¹ mol⁻¹.

**Perkiraan.** Kapasitas kalornya hampir 30 dan kenaikannya 75 K, jadi sekitar 2,2 kJ pada tekanan tetap. Pada volume tetap berkurang $8{,}3 \times 75 \approx 0{,}6$ kJ.

**Penyelesaian.** (a) $q_p = \Delta H = (1{,}00)(29{,}12)(75) = 2\,184$ J. (b) $C_{V,\text{m}} = 29{,}12 - 8{,}31 = 20{,}81$ J K⁻¹ mol⁻¹, sehingga $q_V = \Delta U = 1\,560$ J.

**Memahami hasil.** Selisih 624 J sama dengan $R\Delta T$, yaitu kerja mendorong udara. Sekarang hitung Δ*H* untuk proses (b). Jawabannya tetap 2 184 J, karena suhu awal dan akhirnya sama. Hanya saja, pada volume tetap angka itu tidak lagi muncul sebagai kalor.
:::

Cairan dan padatan hampir tidak memuai, sehingga kerja mendorong udaranya dapat diabaikan. Namun, $C_p$ dan $C_V$-nya tetap tidak persis sama. Untuk air pada 25 °C nilainya 75,33 dan 74,54 J K⁻¹ mol⁻¹. Selisih 1% itu berasal dari energi untuk merenggangkan molekul yang saling menarik, dan perhitungannya menunggu alat dari Bab 9. Untuk sementara, pakailah $C_p \approx C_V$ bagi zat padat dan cair.

::: {.contoh}
**Contoh 6.9 · Kapasitas kalor sebagai timbangan atom**

Pada 1819 Dulong dan Petit memperhatikan bahwa kapasitas kalor molar banyak logam mendekati 25 J K⁻¹ mol⁻¹. Kalor jenis sebuah logam diukur 0,128 J g⁻¹ K⁻¹. Taksir massa molarnya. Logam itu membentuk klorida yang mengandung 25,5% klorin menurut massa. Tentukan massa molar yang lebih teliti.

**Perkiraan.** Kalor jenis yang kecil berarti setiap gram berisi sedikit atom, jadi atomnya berat. $25/0{,}128$ sekitar 200.

**Penyelesaian.** Taksiran pertama $25/0{,}128 = 195$ g mol⁻¹. Dari kloridanya, setiap 35,45 g klorin terikat dengan $35{,}45 \times 74{,}5/25{,}5 = 103{,}6$ g logam. Massa molar logam haruslah kelipatannya, yaitu 103,6, 207,1, atau 310,7. Yang terdekat dengan 195 adalah 207,1.

**Memahami hasil.** Logam itu timbal dan kloridanya PbCl₂. Kapasitas kalor hanya memberi taksiran kasar, sedangkan analisis kimia memberi angka teliti yang masih menyimpan pilihan kelipatan. Gabungan keduanya memberi jawaban tunggal. Cara ini benar-benar dipakai untuk memperbaiki tabel massa atom pada abad kesembilan belas.
:::

### Kapasitas kalor yang ikut berubah

Untuk selang suhu yang sempit, $C_p$ boleh dianggap tetap dan

$$
\Delta H = C_p\,\Delta T = nC_{p,\text{m}}\,\Delta T . \qquad \text{(6.8)}
$$

Pada selang yang lebar anggapan itu mulai goyah. Gambar 6.3 menunjukkan sebabnya. Helium hanya dapat menyimpan energi dalam gerak berpindahnya, sehingga garisnya datar. Nitrogen mulai menanjak di atas 400 K. Karbon dioksida dan uap air menanjak lebih cepat karena getaran molekulnya mulai ikut menyimpan energi, seperti yang kita hitung di 5.9.

![Gambar 6.3 Kapasitas kalor molar empat gas pada tekanan rendah. Bandingkan nilai CO₂ di kedua ujung sumbu dengan nilai helium. Dihitung dari persamaan keadaan acuan (CoolProp).](fig/cp.png){width=76%}

Entalpi yang bertambah tetap merupakan luas di bawah kurva $C_p$ terhadap *T*, seperti kerja yang merupakan luas di bawah kurva tekanan.

$$
\Delta H = n\int_{T_1}^{T_2}C_{p,\text{m}}(T)\,dT . \qquad \text{(6.9)}
$$

Tabel data sering meringkas kurvanya dengan tiga tetapan,

$$
C_{p,\text{m}} = a + bT + \frac{c}{T^2} . \qquad \text{(6.10)}
$$

Suku pertama menggambarkan nilai dasarnya, suku kedua kenaikan yang hampir lurus, dan suku ketiga membetulkan bagian bersuhu rendah. Integralnya dapat dikerjakan suku demi suku.

$$
\Delta H_\text{m} = a(T_2 - T_1) + \frac b2\left(T_2^2 - T_1^2\right) - c\left(\frac1{T_2} - \frac1{T_1}\right) . \qquad \text{(6.11)}
$$

::: {.contoh}
**Contoh 6.10 · Memanaskan CO₂ sampai seribu kelvin**

Untuk CO₂, $C_{p,\text{m}} = 44{,}22 + 8{,}79 \times 10^{-3}\,T - 8{,}62 \times 10^5/T^2$ dalam J K⁻¹ mol⁻¹. Hitung $\Delta H_\text{m}$ dari 298,15 ke 1 000 K. Bandingkan dengan hasil bila $C_{p,\text{m}}$ dianggap tetap 37,11 J K⁻¹ mol⁻¹ dan dengan tabel acuan, 33,40 kJ mol⁻¹.

**Perkiraan.** Dengan nilai suhu kamar hasilnya sekitar $37 \times 700 = 26$ kJ. Kurvanya menanjak, jadi jawaban yang benar harus lebih besar.

**Penyelesaian.** Dari (6.11),

$$
\begin{aligned}
\Delta H_\text{m} &= 44{,}22(701{,}85) + \tfrac12(8{,}79 \times 10^{-3})(1000^2 - 298{,}15^2) + 8{,}62 \times 10^5\left(\tfrac{1}{1000} - \tfrac{1}{298{,}15}\right) \\
&= 31\,036 + 4\,004 - 2\,029 = 33\,011\ \text{J mol}^{-1} .
\end{aligned}
$$

Dengan kapasitas kalor tetap hasilnya 26,0 kJ mol⁻¹.

**Memahami hasil.** Rumus tiga suku meleset 1,2% dari acuan. Kapasitas kalor suhu kamar meleset 22%. Kekurangan 7 kJ itu adalah energi yang masuk ke getaran molekul, dan pada gas buang tungku jumlahnya sangat terasa.
:::

::: {.contoh}
**Contoh 6.11 · Entalpi dari enam titik pengukuran**

Kapasitas kalor molar uap air pada tekanan rendah diukur sebagai berikut. Taksir $\Delta H_\text{m}$ dari 400 K ke 900 K dengan aturan trapesium.

| *T* (K) | 400 | 500 | 600 | 700 | 800 | 900 |
|---|---:|---:|---:|---:|---:|---:|
| $C_{p,\text{m}}$ (J K⁻¹ mol⁻¹) | 34,26 | 35,22 | 36,32 | 37,50 | 38,74 | 40,00 |

**Perkiraan.** Nilai tengahnya sekitar 37 dan selangnya 500 K, jadi sekitar 18,5 kJ mol⁻¹.

**Penyelesaian.** Kedua nilai ujung dihitung separuh dan nilai di tengah dihitung penuh.

$$
\Delta H_\text{m} \approx 100\left[\tfrac12(34{,}26 + 40{,}00) + 35{,}22 + 36{,}32 + 37{,}50 + 38{,}74\right] = 18\,491\ \text{J mol}^{-1} .
$$

**Memahami hasil.** Integral rumus acuannya 18,49 kJ mol⁻¹, sama sampai empat angka. Kurvanya hampir lurus di setiap selang, sehingga trapesium bekerja sangat baik. Data kapasitas kalor tidak harus diubah menjadi rumus dahulu sebelum dapat dipakai.
:::

::: {.otak}
**Otak-atik · Kamar yang dipanaskan**

Sebuah kamar bervolume 30,0 m³ dipanaskan dari 17 °C ke 27 °C. Tekanannya tetap 1,00 bar karena udara dapat keluar lewat celah pintu. Berapa kenaikan energi dalam udara yang berada di dalam kamar?

Untuk udara, $U = \tfrac52nRT$ bila gerak berpindah dan berputar yang dihitung. Karena $nRT = pV$, energi udara kamar $\tfrac52pV = 7{,}5$ MJ sebelum pemanasan dan 7,5 MJ juga sesudahnya. Kenaikannya nol! Setiap molekul memang lebih berenergi, tetapi jumlah molekulnya berkurang dengan perbandingan yang tepat sama.

Pemanas tidak bekerja sia-sia. Energinya menghangatkan udara yang tinggal dan udara yang keluar, ditambah kerja mendorong udara luar. Udara dingin 290 K yang semula di kamar, sebanyak 1 244 mol, sebagian keluar dalam keadaan sudah hangat. Menghitung kalornya memerlukan $C_p$ dan jumlah mol yang berubah, $q = \int (pV/RT)\,C_{p,\text{m}}\,dT = \tfrac72pV\ln(300/290) = 356$ kJ. Yang membuat kita nyaman adalah suhu udara, dan suhu tidak sama dengan energi yang tersimpan di kamar.
:::

::: {.contoh}
**Contoh 6.12 · Udara lembap di pengering**

Udara pengering membawa 0,95 mol udara kering dan 0,05 mol uap air. Hitung kalor untuk memanaskan campuran ini dari 25 °C ke 85 °C pada tekanan tetap. $C_{p,\text{m}}$ udara 29,1 dan uap 33,6 J K⁻¹ mol⁻¹.

**Perkiraan.** Kapasitas kalor campuran sedikit di atas 29. Dikali 60 K hasilnya sekitar 1,76 kJ.

**Penyelesaian.** Pada gas ideal entalpi setiap gas tidak dipengaruhi gas lain, sehingga kapasitas kalornya dijumlahkan. $C_p = 0{,}95(29{,}1) + 0{,}05(33{,}6) = 29{,}3$ J K⁻¹, dan $\Delta H = 29{,}3 \times 60 = 1{,}76$ kJ.

**Memahami hasil.** Uap air sebanyak ini hampir tidak mengubah kebutuhan pemanasan. Yang mahal pada pengeringan adalah menguapkan airnya. Untuk 0,05 mol air diperlukan 2,2 kJ, lebih besar daripada seluruh pemanasan udaranya.
:::

::: {.kuis}
**Kuis cepat 6.2** Satu mol gas diatomik dan satu mol gas monoatomik, keduanya ideal, menerima kalor yang sama pada tekanan tetap. Gas mana yang melakukan kerja lebih besar terhadap udara, dan mengapa?
:::
