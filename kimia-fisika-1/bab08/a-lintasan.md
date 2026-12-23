# Bab 8 Menghitung entropi dan membaca data

Dua labu kaca yang sama besar dihubungkan oleh sebuah katup. Labu kiri berisi satu mol argon, labu kanan sudah dikosongkan. Seorang mahasiswa membungkus seluruh alat dengan isolasi tebal, lalu membuka katup. Terdengar desis sebentar, kemudian sunyi. Termometer di kedua labu akhirnya menunjukkan 300 K, sama seperti sebelum katup dibuka. Di buku catatannya ia menulis, "Tidak ada kalor yang masuk. Entropi berubah sebesar kalor dibagi suhu, jadi entropi argon tidak berubah."

Temannya mengerjakan hal lain di meja sebelah. Ia mengurung satu mol argon di bawah piston, mencelupkan silindernya ke dalam bak air 300 K, dan mengurangi beban sedikit demi sedikit sampai volumenya menjadi dua kali semula. Bak itu memberi 1,73 kJ kalor. Ia membaginya dengan 300 K dan menulis, "Entropi argon bertambah 5,76 J K⁻¹."

Sekarang tutup bagian tengah kedua catatan dengan telapak tangan. Baris pertama keduanya sama, yaitu satu mol argon pada 300 K dalam 12,5 L. Baris terakhirnya juga sama, yaitu satu mol argon pada 300 K dalam 25,0 L. Seandainya kedua sampel akhir diserahkan kepada orang yang tidak melihat percobaannya, ia tidak akan menemukan perbedaan apa pun di antara keduanya. Padahal menurut kedua buku catatan, argon yang satu memperoleh entropi dan yang lain tidak.

Di Bab 7 kita menerima entropi sebagai fungsi keadaan. Artinya, paling sedikit satu dari kedua catatan itu harus diperbaiki. Memperbaikinya hanya perlu satu gagasan, dan gagasan itu akan kita pakai di seluruh bab ini. Kita boleh menghitung perubahan entropi lewat lintasan yang tidak pernah terjadi, asalkan lintasan itu menghubungkan dua keadaan yang sama dan setiap langkahnya reversibel.

Argon dalam labu tadi akan menemani kita cukup lama. Kita akan memanaskan dan memampatkannya (8.2), mencampurnya dengan helium (8.3), dan belajar menghitung entropi ketika kapasitas kalor tidak tetap atau ketika zat berganti fase (8.4–8.5). Setelah itu kita menelusuri asal sebuah angka yang mungkin pernah kamu lihat di tabel, yaitu 154,8 J K⁻¹ mol⁻¹ untuk argon pada 25 °C (8.6). Dengan tabel semacam itu, entropi reaksi kimia dapat dihitung (8.7) dan arah reaksi dapat diramalkan (8.8).

::: {.kuis}
**Pertanyaan pembuka**

1. Mengapa kalor yang benar-benar masuk tidak selalu dapat dipakai untuk menghitung perubahan entropi?
2. Bila gas dipanaskan sambil ditekan, apa yang menentukan apakah entropinya naik atau turun?
3. Mengapa mencampur argon dengan helium menaikkan entropi, sedangkan mencampur argon dengan argon tidak?
4. Air pada −10 °C membeku dengan sendirinya. Bagaimana menghitung perubahan entropinya, padahal air dan es pada suhu itu tidak setimbang?
5. Mengapa tabel dapat mencantumkan entropi suatu zat sebagai angka mutlak, sedangkan entalpinya selalu berupa selisih?
6. Apa saja yang perlu diketahui tentang lingkungan sebelum kita dapat meramalkan arah suatu reaksi?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Memilih lintasan reversibel yang menghubungkan dua keadaan dan membedakannya dari lintasan yang benar-benar terjadi.
2. Menghitung perubahan entropi gas ideal dari perubahan suhu dan volume atau suhu dan tekanan.
3. Menghitung entropi pencampuran dan menjelaskan mengapa gas yang identik diperlakukan berbeda.
4. Membaca perubahan entropi sebagai luas di bawah grafik kapasitas kalor dibagi suhu, termasuk satuannya.
5. Menghitung entropi transisi fase pada suhu transisi dan pada suhu lain.
6. Menjelaskan hukum ketiga dan menyusun entropi molar dari data kalorimetri.
7. Menafsirkan selisih antara entropi kalorimetri dan entropi yang dihitung dari tingkat energi.
8. Menghitung entropi reaksi pada 298 K dan pada suhu lain.
9. Menggabungkan entropi sistem dan lingkungan untuk meramalkan arah proses, beserta batas berlakunya.
10. Memilah entropi sebuah zat menjadi sumbangan massa, bentuk molekul, kekakuan kristal, dan susunan yang tertinggal.
:::

::: {.mat}
**Prasyarat**

Dari Bab 7 kita membawa definisi entropi melalui kalor reversibel (7.6), ketaksamaan Clausius (7.7), dan hubungan entropi dengan banyaknya keadaan mikro (7.9). Dari Bab 5 dan 6 kita memerlukan hukum pertama, $\Delta U = q + w$, kapasitas kalor $C_V$ dan $C_p$, serta cara mengoreksi entalpi terhadap suhu (6.7).

**Logaritma sebagai jumlah perubahan kecil.** Bila suhu naik dari 300 ke 303 K, kenaikan relatifnya $3/300 = 0{,}010$. Bila kenaikan relatif seperti ini dijumlahkan sedikit demi sedikit dari $T_1$ sampai $T_2$, hasilnya $\ln(T_2/T_1)$. Dalam lambang integral, $\int_{T_1}^{T_2}dT/T = \ln(T_2/T_1)$. Yang masuk ke dalam logaritma selalu perbandingan dua besaran sejenis, sehingga satuannya hilang. Untuk pelipatduaan, $\ln 2 = 0{,}693$.
:::

::: {.strategi}
**Jalur baca**

**Pembacaan pertama.** Baca 8.1 dengan saksama karena semua subbab lain berdiri di atasnya. Teruskan ke 8.2, 8.4, dan 8.5, lalu bagian awal 8.6 sampai hukum *T*³. Sesudah itu 8.7 dan 8.8 dapat diikuti. Kotak *Lebih dalam* boleh dilewati.

**Pendalaman.** Subbab 8.3 menjelaskan mengapa pencampuran gas yang sama tidak mengubah entropi. Bagian akhir 8.6 tentang entropi residu memperlihatkan bagaimana sebuah selisih kecil pada data dapat mengungkap susunan molekul di dalam kristal.

**Pencarian kembali.** Untuk gas ideal, lihat persamaan (8.2) dan (8.3). Untuk proses yang terjadi jauh dari suhu transisinya, lihat Contoh 8.27. Untuk memindahkan entropi reaksi ke suhu lain, lihat Contoh 8.52.

**Cek setelah contoh.** Sesudah menghitung, tanyakan dua hal. Apakah lintasan hitungmu berangkat dan berakhir di keadaan yang sama dengan proses sebenarnya? Apakah kalor untuk lingkungan diambil dari proses yang benar-benar terjadi? Kedua pertanyaan itu memerlukan jawaban yang berbeda, dan sebagian besar kekeliruan di bab ini berasal dari menukarnya.
:::

## 8.1 Keadaan ujung dan lintasan reversibel

Mari kita periksa catatan pertama. Isolasi membuat $q = 0$. Labu kaku tidak bergeser dan ruang di sebelah kanan hampa, sehingga gas tidak mendorong apa pun dan $w = 0$. Energi dalam argon karena itu tetap. Untuk gas ideal, energi dalam hanya bergantung pada suhu (5.8), jadi suhunya kembali ke 300 K. Sampai di sini semua yang ditulis mahasiswa itu benar.

Kekeliruannya muncul ketika ia membagi nol dengan 300 K. Definisi entropi dari Bab 7 meminta kalor dari proses yang reversibel,

$$
\Delta S = \int_\text{awal}^\text{akhir}\frac{dq_\text{rev}}{T} . \qquad \text{(8.1)}
$$

Tulisan kecil "rev" itulah yang terlewat. Desis di katup menandai proses yang jauh dari reversibel. Selama gas menyerbu ke labu kanan, tekanannya berbeda dari tempat ke tempat dan tidak ada satu nilai pun yang mewakili seluruh gas. Kita bahkan tidak dapat menggambar perjalanannya sebagai kurva pada diagram tekanan terhadap volume. Yang dapat kita gambar hanya dua titik, yaitu keadaan sebelum katup dibuka dan keadaan setelah semuanya tenang.

![Gambar 8.1 Argon yang sama, 300 K, dari 12,5 L ke 25,0 L. Di kiri, pemuaian ke ruang hampa hanya memberi dua titik karena keadaan di antaranya tidak setimbang. Di kanan, pemuaian lambat dalam bak air melewati deretan keadaan setimbang dan membentuk kurva. Titik awal dan titik akhirnya sama.](fig/dua-catatan.png){width=98%}

Di sinilah catatan kedua berguna. Pemuaian yang lambat di dalam bak air melewati keadaan setimbang satu demi satu, sehingga kalornya boleh dimasukkan ke persamaan (8.1). Ia juga berangkat dari titik yang sama dan tiba di titik yang sama. Karena entropi hanya bergantung pada keadaan, angka 5,76 J K⁻¹ yang diperoleh dari meja sebelah berlaku juga untuk argon di dalam labu.

::: {.contoh}
**Contoh 8.1 · Memperbaiki catatan pertama**

Satu mol argon pada 300 K memuai ke ruang hampa di dalam alat terisolasi sampai volumenya dua kali semula. Berapa perubahan entropinya? Anggap argon ideal.

**Perkiraan.** Setiap atom kini mempunyai ruang dua kali lebih luas, sedangkan energinya tidak berubah. Banyaknya susunan yang mungkin bertambah, sehingga entropinya harus naik.

**Rencana.** Kalor sebenarnya nol dan tidak dapat dipakai. Kita ganti dengan pemuaian isotermal reversibel di antara dua keadaan yang sama. Pada suhu tetap energi dalam gas ideal tetap, jadi kalor yang masuk sama dengan kerja yang dilakukan gas terhadap piston.

**Penyelesaian.** Pada setiap langkah kecil, kalor yang masuk $dq_\text{rev} = p\,dV$ dan tekanan gas $p = nRT/V$. Setelah dibagi suhu,

$$
\Delta S = \int_{V_1}^{V_2}\frac{nR}{V}\,dV = nR\ln\frac{V_2}{V_1} = (1{,}00\ \text{mol})(8{,}314\ \text{J K}^{-1}\,\text{mol}^{-1})\ln 2 = +5{,}76\ \text{J K}^{-1} .
$$

**Memahami hasil.** Tandanya sesuai dengan perkiraan. Suhu 300 K tidak muncul di hasil akhir, jadi pada suhu lain pun pelipatduaan volume memberi kenaikan yang sama. Alat itu terisolasi, sehingga lingkungan tidak menerima atau melepaskan apa pun. Seluruh 5,76 J K⁻¹ adalah entropi yang dihasilkan di dalam labu, seperti yang dibahas di 7.8.
:::

### Apa yang harus sama dan apa yang boleh berbeda

Letakkan kedua percobaan berdampingan, lalu tambahkan percobaan ketiga. Kali ini beban di atas piston langsung dikurangi sampai tekanan luarnya sama dengan tekanan akhir gas, 0,998 bar. Piston melesat naik dan berhenti pada 25,0 L, sementara bak air menjaga suhu. Kerja yang dilakukan gas pada tekanan luar tetap lebih kecil daripada pada pemuaian yang lambat, sehingga kalor yang diambilnya dari bak pun lebih sedikit.

| Besaran | Ke ruang hampa | Tekanan luar tetap | Reversibel |
|---|---:|---:|---:|
| Kalor yang masuk ke gas (J) | 0 | 1 247 | 1 729 |
| Δ*S* argon (J K⁻¹) | +5,76 | +5,76 | +5,76 |
| Δ*S* bak air (J K⁻¹) | 0 | −4,16 | −5,76 |
| Jumlah keduanya (J K⁻¹) | +5,76 | +1,61 | 0 |

Baca tabel itu baris demi baris. Kalornya berbeda-beda karena kalor bergantung pada cara prosesnya berlangsung. Baris kedua sama untuk ketiga percobaan karena menyangkut argon, yang keadaan awal dan akhirnya sama. Baris ketiga kembali berbeda. Bak air sangat besar dan suhunya praktis tetap, jadi perubahan entropinya dihitung dari kalor yang benar-benar ia berikan.

Dari sini kita memperoleh pembagian tugas yang akan terus dipakai. Untuk **sistem**, pilih lintasan reversibel yang paling mudah dan hitung kalor di sepanjang lintasan itu. Untuk **lingkungan** yang besar dan bersuhu tetap, pakai kalor yang sungguh-sungguh berpindah. Subbab 8.5 dan 8.8 akan berulang kali mengandalkan pembagian ini.

Di antara kolom pertama dan kolom ketiga tabel itu masih ada banyak cara lain. Beban dapat diangkat dalam dua, sepuluh, atau seratus kali pengurangan. Entropi argon tidak akan peduli, tetapi entropi bak akan mencatat setiap perbedaannya.

::: {.contoh}
**Contoh 8.2 · Memuai dalam beberapa langkah**

Argon tadi, satu mol pada 300 K, memuai sampai dua kali volumenya di dalam bak air dalam *n* langkah. Pada setiap langkah beban diturunkan sekaligus, lalu piston dibiarkan naik sampai berhenti. Perbandingan tekanan awal dan akhir dibuat sama untuk setiap langkah. Hitung kalor yang masuk dan entropi total untuk *n* = 1, 2, 4, dan 10.

**Perkiraan.** Makin banyak langkahnya, makin kecil beda tekanan ketika piston bergerak. Entropi total harus turun menuju nol, sedangkan entropi argon tetap 5,76 J K⁻¹.

**Rencana.** Pada satu langkah, gas memuai dari $V_\text{i}$ ke $V_\text{f}$ melawan tekanan luar yang sama dengan tekanan akhirnya, $RT/V_\text{f}$. Kerja yang dilakukan gas, dan karena itu juga kalor yang masuk, $RT(1 - V_\text{i}/V_\text{f})$. Dengan *n* langkah yang sebanding, $V_\text{f}/V_\text{i} = 2^{1/n}$.

**Penyelesaian.** Untuk seluruh perjalanan $q = nRT(1 - 2^{-1/n})$, dan entropi bak turun sebesar *q*/*T*.

| Banyaknya langkah | *q* (J) | Δ*S* bak (J K⁻¹) | Δ*S* total (J K⁻¹) |
|---|---:|---:|---:|
| 1 | 1 247 | −4,16 | +1,61 |
| 2 | 1 461 | −4,87 | +0,89 |
| 4 | 1 587 | −5,29 | +0,47 |
| 10 | 1 670 | −5,57 | +0,20 |

**Memahami hasil.** Setiap kali banyaknya langkah digandakan, entropi total kira-kira tinggal separuhnya. Dengan seratus langkah sisanya 0,02 J K⁻¹. Proses reversibel adalah ujung dari deretan ini, dan tidak ada langkah ke berapa pun yang tiba-tiba menjadikannya reversibel. Selama mengerjakan tabel ini kita juga tidak pernah perlu menghitung ulang entropi argon.
:::

![Gambar 8.2 Entropi total ketika satu mol gas ideal memuai isotermal menjadi dua kali volume dalam beberapa langkah. Kedua sumbu logaritmik. Titik-titiknya mendekati garis lurus menurun, yang berarti entropi total berbanding terbalik dengan banyaknya langkah.](fig/langkah.png){width=68%}

::: {.contoh}
**Contoh 8.3 · Air yang hangat tanpa pernah dipanaskan**

Sebuah pengaduk listrik memutar 1,00 kg air di dalam termos sampai suhunya naik dari 20,0 menjadi 22,0 °C. Dinding termos tidak meneruskan kalor. Berapa perubahan entropi air? Kapasitas kalor air 4 184 J K⁻¹ kg⁻¹.

**Perkiraan.** Kalor yang masuk nol, tetapi air pada 22 °C jelas berbeda keadaannya dari air pada 20 °C. Entropinya harus naik. Untuk membayangkan besarnya, 8 368 J pada sekitar 294 K setara dengan kira-kira 28 J K⁻¹.

**Rencana.** Cari cara reversibel untuk membawa air dari 20 ke 22 °C. Yang paling sederhana adalah memanaskannya perlahan dengan sumber yang suhunya hanya sedikit lebih tinggi daripada air. Pada lintasan itu $dq_\text{rev} = C\,dT$.

**Penyelesaian.**

$$
\Delta S = \int_{T_1}^{T_2}\frac{C}{T}\,dT = C\ln\frac{T_2}{T_1} = (4\,184\ \text{J K}^{-1})\ln\frac{295{,}15}{293{,}15} = +28{,}4\ \text{J K}^{-1} .
$$

**Memahami hasil.** Energi yang sebenarnya masuk berupa kerja pengaduk, sedangkan lintasan hitung memakai kalor. Keduanya sah karena keadaan akhirnya sama. Tidak ada percobaan pada air akhir yang dapat mengungkap apakah ia dihangatkan oleh pengaduk atau oleh api kecil.
:::

### Memilih lintasan yang benar-benar tiba

Lintasan pembanding boleh khayal, tetapi ujungnya tidak boleh digeser. Syarat ini mudah dilanggar tanpa terasa. Seorang mahasiswa mengusulkan cara yang tampaknya lebih setia pada percobaan labu. "Labunya terisolasi," katanya, "jadi pakai saja pemuaian adiabatik reversibel. Kalornya nol dan prosesnya reversibel. Entropi argon tetap."

Lintasan itu memang reversibel. Namun, argon yang memuai secara adiabatik sambil mendorong piston mengeluarkan energi sebagai kerja, sehingga suhunya turun. Ketika volumenya mencapai 25,0 L, argon itu jauh lebih dingin daripada argon di dalam labu.

::: {.contoh}
**Contoh 8.4 · Lintasan yang berhenti di tempat lain**

Satu mol argon pada 300 K dimuaikan secara adiabatik reversibel sampai volumenya dua kali. Berapa suhunya? Lengkapi lintasan itu supaya berakhir pada 300 K, lalu hitung perubahan entropi seluruhnya.

**Perkiraan.** Gas kehilangan energi karena melakukan kerja, jadi suhunya di bawah 300 K. Supaya tiba di keadaan akhir yang benar, gas harus dipanaskan kembali. Pemanasan itulah yang akan membawa entropi masuk.

**Penyelesaian.** Untuk gas monoatomik $C_{V,\text{m}} = \tfrac32R$, sehingga pada adiabat reversibel $TV^{2/3}$ tetap (5.8).

$$
T_2 = (300\ \text{K})\left(\tfrac12\right)^{2/3} = 189\ \text{K} .
$$

Pada tahap ini entropi tidak berubah. Berikutnya kunci piston dan panaskan gas perlahan dari 189 ke 300 K. Volume tetap, jadi $dq_\text{rev} = nC_{V,\text{m}}\,dT$ dan

$$
\Delta S = \tfrac32 nR\ln\frac{300\ \text{K}}{189\ \text{K}} = +5{,}76\ \text{J K}^{-1} .
$$

**Memahami hasil.** Setelah ujungnya diperbaiki, usulan mahasiswa itu memberi angka yang sama dengan Contoh 8.1. Selisih suhu 111 K adalah petunjuk yang tadi terlewat. Setiap kali memakai lintasan pembanding, tuliskan suhu, volume, dan jumlah zat di akhir lintasan, lalu cocokkan dengan keadaan akhir yang sebenarnya.
:::

::: {.awas}
**Kalor nol tidak selalu berarti entropi tetap.** Kesimpulan itu hanya benar bila prosesnya adiabatik **dan** reversibel. Pada proses adiabatik yang tak reversibel, seperti pemuaian ke ruang hampa atau pengadukan air tadi, entropi sistem naik walaupun tidak ada kalor yang masuk.
:::

::: {.kuis}
**Kuis cepat 8.1** Argon dalam labu tadi kini dibiarkan memuai ke labu hampa yang lebih besar, sehingga volume akhirnya lima kali volume awal. Alat tetap terisolasi. Berapa perubahan entropi argon, dan berapa perubahan entropi lingkungan?
:::
