## 8.8 Lingkungan dan entropi total

Entropi sistem saja belum memberi arah. Sintesis amonia menurunkan entropi sistem 198 J K⁻¹ mol⁻¹, tetapi campuran nitrogen dan hidrogen pada 25 °C tetap cenderung menjadi amonia. Kita sudah melihat pola ini pada air yang membeku. Yang menentukan adalah jumlah entropi sistem dan lingkungannya.

Untuk reaksi yang berlangsung pada tekanan tetap, dengan suhu yang dijaga oleh lingkungan yang besar, kalor yang dilepaskan sistem sama dengan $-\Delta_\text{r}H$. Syaratnya, tidak ada kerja selain pemuaian. Lingkungan menerima kalor itu pada suhu *T*, sehingga

$$
\Delta S_\text{total} = \Delta_\text{r}S - \frac{\Delta_\text{r}H}{T} . \qquad \text{(8.13)}
$$

::: {.awas}
**Samakan satuannya dahulu.** Entalpi biasanya ditabelkan dalam kJ mol⁻¹ dan entropi dalam J K⁻¹ mol⁻¹. Bila −91,88 kJ dibagi 298 K tanpa diubah ke joule, suku lingkungan menjadi seribu kali terlalu kecil. Akibatnya semua reaksi tampak hanya ditentukan oleh entropi sistem.
:::

::: {.contoh}
**Contoh 8.54 · Amonia pada suhu kamar dan suhu pabrik**

Untuk $\text{N}_2 + 3\,\text{H}_2 \rightarrow 2\,\text{NH}_3$ dalam keadaan standar, $\Delta_\text{r}H^\circ = -91{,}88$ kJ mol⁻¹ dan $\Delta_\text{r}S^\circ = -198{,}1$ J K⁻¹ mol⁻¹ pada 298 K. (a) Hitung $\Delta S_\text{total}$ pada 298 K. (b) Di atas suhu berapa tandanya berbalik bila kedua besaran dianggap tetap?

**Perkiraan.** Kalor 92 kJ yang dilepaskan pada 298 K menaikkan entropi lingkungan sekitar 300 J K⁻¹, cukup untuk mengalahkan penurunan entropi sistem. Pada suhu yang lebih tinggi suku itu mengecil.

**Penyelesaian.** (a) $\Delta S_\text{lingk} = 91\,880/298{,}15 = +308{,}2$ J K⁻¹ mol⁻¹, sehingga $\Delta S_\text{total} = 308{,}2 - 198{,}1 = +110{,}1$ J K⁻¹ mol⁻¹.

(b) Totalnya nol ketika $T = \Delta_\text{r}H^\circ/\Delta_\text{r}S^\circ = 91\,880/198{,}1 = 464$ K.

**Memahami hasil.** Pada suhu kamar pembentukan amonia dari gas-gas bertekanan 1 bar menaikkan entropi total. Tanda positif ini hanya berbicara tentang arah. Tanpa katalis, campuran itu dapat disimpan sangat lama tanpa perubahan yang teramati. Di atas sekitar 464 K arahnya berbalik untuk tekanan 1 bar, dan inilah salah satu alasan pabrik memakai tekanan tinggi (15.8).
:::

Pabrik amonia tidak bekerja pada tekanan 1 bar. Kita sudah mempunyai alat untuk memindahkan entropi setiap gas ke tekanan lain, yaitu persamaan (8.4), jadi pengaruh tekanan dapat dihitung sekarang.

::: {.contoh}
**Contoh 8.55 · Mengapa pabrik amonia memakai tekanan tinggi**

Lanjutkan Contoh 8.54 dengan N₂, H₂, dan NH₃ masing-masing bertekanan *p*. (a) Tunjukkan bahwa entropi reaksinya menjadi $\Delta_\text{r}S = \Delta_\text{r}S^\circ + 2R\ln(p/p^\circ)$. (b) Hitung suhu peralihan pada *p* = 1, 10, dan 100 bar.

**Perkiraan.** Menaikkan tekanan menurunkan entropi semua gas. Pereaksi ada empat mol dan hasil hanya dua, sehingga pereaksi lebih dirugikan. Suhu peralihan harus naik.

**Penyelesaian.** (a) Entropi setiap mol gas berkurang $R\ln(p/p^\circ)$. Untuk hasil dikurangi pereaksi, perubahannya $-2R\ln(p/p^\circ) + 4R\ln(p/p^\circ) = +2R\ln(p/p^\circ)$.

(b) Entalpi gas ideal tidak bergantung pada tekanan, jadi suhu peralihannya $91\,880/|\Delta_\text{r}S|$.

| *p* (bar) | $\Delta_\text{r}S$ (J K⁻¹ mol⁻¹) | Suhu peralihan (K) |
|---:|---:|---:|
| 1 | −198,1 | 464 |
| 10 | −159,8 | 575 |
| 100 | −121,5 | 756 |

**Memahami hasil.** Setiap kenaikan tekanan sepuluh kali memberi ruang lebih dari seratus kelvin. Hal ini penting karena katalis amonia baru bekerja cukup cepat di atas kira-kira 650 K. Pada 1 bar, suhu yang diminta katalis sudah melewati batas arah reaksi. Tekanan tinggi mempertemukan keduanya. Angka di tabel tetap taksiran, sebab entalpi dan entropinya diambil dari 298 K dan gas pada 100 bar tidak lagi ideal.
:::

![Gambar 8.22 Entropi total sintesis amonia terhadap suhu untuk tiga tekanan, dengan data Contoh 8.55. Titik potong dengan garis nol adalah suhu peralihannya. Daerah abu-abu menandai suhu yang diperlukan katalis.](fig/tekan.png){width=80%}

### Empat kemungkinan

Karena suhu hanya membagi suku entalpi, ia bertindak sebagai pengatur seberapa berat suara lingkungan. Pada suhu rendah suku $\Delta_\text{r}H/T$ besar dan lingkungan lebih menentukan. Pada suhu tinggi suku itu mengecil dan entropi sistem yang menentukan.

| Δ*H* | Δ*S* sistem | Δ*S* total positif bila | Contoh |
|---|---|---|---|
| negatif | positif | pada semua suhu | penguraian H₂O₂ |
| negatif | negatif | suhunya cukup rendah | air membeku |
| positif | positif | suhunya cukup tinggi | batu kapur terurai |
| positif | negatif | tidak pernah | O₂ menjadi ozon |

Tabel itu mengandaikan Δ*H* dan Δ*S* hampir tidak berubah terhadap suhu, serta zat-zatnya tetap dalam keadaan standar. Gambar 8.23 memperlihatkan baris kedua untuk air. Entropi air yang membeku turun sekitar 22 J K⁻¹ mol⁻¹ pada semua suhu di dekat 0 °C. Entropi lingkungan naik sebesar $\Delta_\text{fus}H/T$, dan makin dingin lingkungannya, makin besar kenaikannya. Kedua garis berpotongan di 273 K.

![Gambar 8.23 Pembekuan satu mol air pada 1 atm. Di kiri, kenaikan entropi lingkungan dibandingkan dengan besarnya penurunan entropi air. Di kanan, selisih keduanya, yaitu entropi total. Entalpi dan entropi peleburan dianggap tetap.](fig/beku-total.png){width=98%}

::: {.otak}
**Otak-atik · Baris yang tidak pernah positif**

Baris terakhir tabel menyebut perubahan oksigen menjadi ozon, $\tfrac32\,\text{O}_2(g) \rightarrow \text{O}_3(g)$. Entalpi reaksinya +142,7 kJ mol⁻¹ dan entropi molar ozon 238,9 J K⁻¹ mol⁻¹. Hitung entropi totalnya pada 298 K. Lalu jawab pertanyaan yang lebih menarik. Kalau totalnya negatif pada semua suhu, mengapa ada lapisan ozon di atmosfer?

Entropi sistemnya $238{,}9 - 307{,}7 = -68{,}8$ J K⁻¹ mol⁻¹ dan entropi lingkungannya $-142\,700/298{,}15 = -478{,}6$ J K⁻¹ mol⁻¹, sehingga totalnya −547 J K⁻¹ mol⁻¹. Memanaskan campuran memperkecil suku kedua, tetapi suku pertama tetap negatif.

Ozon di stratosfer dibuat oleh cahaya ultraviolet yang memecah molekul O₂. Energi itu tidak diambil dari udara yang bersuhu 220 K, dan karena itu suku $-\Delta_\text{r}H/T$ tidak menggambarkannya. Cahaya itu datang dari Matahari, yang permukaannya hampir 6 000 K. Persamaan (8.13) mengandaikan energi hanya bertukar sebagai kalor dengan lingkungan bersuhu *T*. Bila ada sumber energi lain, hitungannya harus memasukkan sumber itu. Tabel empat baris tadi menjawab apa yang terjadi bila sistem dibiarkan, dan ozon yang dibiarkan memang berubah kembali menjadi oksigen.
:::

::: {.contoh}
**Contoh 8.56 · Suhu untuk membakar batu kapur**

Untuk $\text{CaCO}_3(s) \rightarrow \text{CaO}(s) + \text{CO}_2(g)$, $\Delta_\text{r}H^\circ = +178{,}5$ kJ mol⁻¹ dan $\Delta_\text{r}S^\circ = +159{,}0$ J K⁻¹ mol⁻¹. (a) Hitung $\Delta S_\text{total}$ pada 298 K. (b) Taksir suhu terendah agar penguraian menghasilkan CO₂ bertekanan 1 bar.

**Perkiraan.** Reaksi ini menyerap banyak kalor dan menghasilkan gas. Pada suhu kamar batu kapur jelas tidak terurai, jadi totalnya harus negatif. Suhu yang diperlukan mestinya di atas 1 000 K.

**Penyelesaian.** (a) $\Delta S_\text{lingk} = -178\,500/298{,}15 = -598{,}7$ J K⁻¹ mol⁻¹ dan $\Delta S_\text{total} = 159{,}0 - 598{,}7 = -439{,}7$ J K⁻¹ mol⁻¹.

(b) $T = 178\,500/159{,}0 = 1\,123$ K, sekitar 850 °C.

**Memahami hasil.** Taksiran ini memakai data suhu kamar untuk reaksi pada 1 100 K, sehingga wajar bila meleset beberapa puluh kelvin. Persamaan (8.12) dan pasangannya untuk entalpi dapat memperbaikinya. Perhatikan pula kata "bertekanan 1 bar". Bila CO₂ terus dialirkan keluar tanur sehingga tekanannya rendah, penguraian sudah dapat berlangsung pada suhu yang lebih rendah.
:::

### Air yang menguap dari gelas

Kata "standar" kadang membuat hasil hitungan tampak bertentangan dengan pengalaman. Pada 25 °C, $\Delta_\text{vap}H^\circ = 44{,}0$ kJ mol⁻¹ dan $\Delta_\text{vap}S^\circ = 118{,}9$ J K⁻¹ mol⁻¹, sehingga $\Delta S_\text{total} = 118{,}9 - 147{,}6 = -28{,}7$ J K⁻¹ mol⁻¹. Menurut angka itu air tidak akan menguap. Padahal segelas air yang dibiarkan di meja lama-lama habis.

::: {.contoh}
**Contoh 8.57 · Tekanan yang mengubah jawabannya**

Hitung $\Delta S_\text{total}$ penguapan air pada 25 °C bila uapnya bertekanan (a) 0,0317 bar dan (b) 0,0158 bar. Anggap uap ideal dan lingkungannya bersuhu tetap.

**Perkiraan.** Uap yang lebih renggang mempunyai entropi lebih besar. Supaya totalnya tidak lagi negatif, entropi uap harus bertambah sedikitnya 28,7 J K⁻¹ mol⁻¹.

**Penyelesaian.** Mulai dari uap 1 bar, lalu turunkan tekanannya dengan persamaan (8.4). Entalpi uap ideal tidak berubah, jadi suku lingkungan tetap −147,6.

(a) $-R\ln 0{,}0317 = +28{,}7$, sehingga $\Delta S_\text{total} = -28{,}7 + 28{,}7 \approx 0$.

(b) $-R\ln 0{,}0158 = +34{,}5$, sehingga $\Delta S_\text{total} = +5{,}8$ J K⁻¹ mol⁻¹.

**Memahami hasil.** Pada 0,0317 bar air dan uapnya setimbang. Itulah tekanan uap jenuh air pada 25 °C yang kita pakai di 2.7. Udara dengan uap air setengahnya, yaitu berkelembapan 50%, membuat penguapan terus berjalan. Hasil standar tadi tidak salah. Ia menjawab pertanyaan lain, yaitu apakah air pada 25 °C dapat menghasilkan uap bertekanan 1 bar.
:::

### Bila lingkungannya hanya sebuah termos

Sejauh ini lingkungan selalu dianggap besar sehingga suhunya tetap. Anggapan itu gagal pada percobaan yang justru sering kita lakukan, yaitu reaksi di dalam termos. Kalornya tidak keluar ke mana-mana dan larutannya sendiri yang memanas.

::: {.contoh}
**Contoh 8.58 · Menetralkan asam di dalam termos**

Untuk $\text{H}^+(aq) + \text{OH}^-(aq) \rightarrow \text{H}_2\text{O}(l)$, $\Delta_\text{r}H^\circ = -55{,}8$ kJ mol⁻¹ dan $\Delta_\text{r}S^\circ = +80{,}9$ J K⁻¹ mol⁻¹. Satu mol asam dan satu mol basa bereaksi pada 25,0 °C di dalam larutan yang mengandung 1,00 kg air. Hitung entropi total bila (a) larutan berada di bak besar 25,0 °C, (b) larutan berada di dalam termos. Anggap kapasitas kalor larutan 4 184 J K⁻¹ dan pakai data standar.

**Perkiraan.** Kalor yang dilepaskan sama. Pada (a) kalor itu diterima pada 298 K, pada (b) diterima oleh air yang suhunya merangkak naik. Totalnya mirip, dengan (b) sedikit lebih kecil.

**Penyelesaian.** (a) Bak menerima 55,8 kJ, sehingga entropinya naik $55\,815/298{,}15 = 187{,}2$ J K⁻¹. Totalnya $80{,}9 + 187{,}2 = +268{,}1$ J K⁻¹.

(b) Suhu larutan naik $55\,815/4\,184 = 13{,}3$ K. Pakai lintasan dua langkah, yaitu reaksi pada 298,15 K lalu pemanasan sampai 311,49 K.

$$
\Delta S = 80{,}9 + (4\,184)\ln\frac{311{,}49}{298{,}15} = 80{,}9 + 183{,}1 = +264{,}0\ \text{J K}^{-1} .
$$

**Memahami hasil.** Pada (b) seluruh entropi yang dihasilkan ada di dalam termos. Lingkungannya tidak tahu apa-apa. Selisih 4,1 J K⁻¹ antara kedua jawaban masih tersimpan sebagai kemungkinan. Bila termos dibuka dan larutan mendingin ke 25 °C, kamar menerima 187,2 dan larutan kehilangan 183,1 J K⁻¹. Jumlahnya +4,1 J K⁻¹, dan seluruh catatan menjadi sama dengan (a).
:::

### Reaksi yang sama dengan kalor yang berbeda

Persamaan (8.13) memakai $\Delta_\text{r}H$ sebagai kalor. Di balik kemudahan itu ada syarat yang mudah terlupa, yaitu tidak ada kerja selain pemuaian. Bakar hidrogen di udara, dan syarat itu terpenuhi. Reaksikan hidrogen dan oksigen di dalam sel bahan bakar, dan sebagian energinya keluar sebagai kerja listrik.

::: {.contoh}
**Contoh 8.59 · Hidrogen di pembakar dan di sel bahan bakar**

Untuk $\text{H}_2(g) + \tfrac12\,\text{O}_2(g) \rightarrow \text{H}_2\text{O}(l)$ pada 298 K, $\Delta_\text{r}H^\circ = -285{,}8$ kJ mol⁻¹ dan $\Delta_\text{r}S^\circ = -163{,}3$ J K⁻¹ mol⁻¹. Hitung $\Delta S_\text{total}$ bila (a) hidrogen dibakar, (b) sel bahan bakar menghasilkan 200 kJ kerja listrik per mol. (c) Berapa kerja listrik terbesar yang masih diizinkan?

**Perkiraan.** Entropi sistem sama pada ketiga keadaan karena zat awal dan akhirnya sama. Makin banyak kerja yang diambil, makin sedikit kalor untuk lingkungan, dan makin kecil entropi totalnya.

**Penyelesaian.** (a) Semua energi keluar sebagai kalor. $\Delta S_\text{lingk} = 285\,800/298{,}15 = +959$ dan $\Delta S_\text{total} = +795$ J K⁻¹ mol⁻¹.

(b) Kalor yang keluar tinggal $285{,}8 - 200 = 85{,}8$ kJ. $\Delta S_\text{lingk} = +288$ dan $\Delta S_\text{total} = +125$ J K⁻¹ mol⁻¹.

(c) Batasnya tercapai ketika totalnya nol. Lingkungan harus menerima sedikitnya $T|\Delta_\text{r}S^\circ| = (298{,}15)(163{,}3) = 48{,}7$ kJ. Kerja terbesarnya $285{,}8 - 48{,}7 = 237{,}1$ kJ mol⁻¹.

**Memahami hasil.** Dari 285,8 kJ, paling sedikit 48,7 kJ wajib menjadi kalor untuk mengimbangi entropi sistem yang turun. Sisanya boleh diambil sebagai kerja. Angka 237,1 kJ itu dapat dihitung sepenuhnya dari sifat hidrogen, oksigen, dan air, tanpa mengetahui apa pun tentang lingkungan selain suhunya.
:::

### Apakah makhluk hidup melawan hukum kedua?

Sebutir telur yang dierami berubah menjadi anak ayam. Protein, tulang, dan bulu tersusun jauh lebih teratur daripada bahan penyusunnya. Orang kadang mengajukan ini sebagai bukti bahwa kehidupan luput dari hukum kedua. Dengan pembagian sistem dan lingkungan, kita dapat memeriksa bagian mana yang terlewat.

Makhluk hidup terbuka terhadap lingkungannya. Ia mengambil makanan dan oksigen, lalu melepaskan karbon dioksida, air, dan kalor. Orang dewasa yang sedang beristirahat melepaskan energi kira-kira 100 J setiap sekon. Bila ruangannya 25 °C, entropi ruangan naik sekitar $100/298 = 0{,}34$ J K⁻¹ setiap sekon, atau 29 kJ K⁻¹ dalam sehari. Penyusunan molekul yang teratur di dalam sel menurunkan entropi setempat, tetapi reaksi yang membiayainya menaikkan entropi lingkungan jauh lebih banyak. Untuk menyatakan bahwa hukum kedua dilanggar, orang harus menunjukkan penurunan entropi pada **jumlah** seluruhnya, dan hal itu belum pernah teramati.

::: {.terapan}
**Kompres dingin instan.** Kantong kompres dingin berisi garam, misalnya amonium nitrat, dan kantong air di dalamnya. Ketika kantong air dipecahkan, garamnya larut sambil menyerap kalor, sehingga entropi lingkungan turun. Pelarutan tetap berlangsung sendiri karena entropi campuran garam dan air naik lebih banyak. Alat ini memanfaatkan proses endoterm yang didorong oleh entropi sistem.
:::

::: {.kuis}
**Kuis cepat 8.8** Suatu reaksi eksoterm mengurangi jumlah mol gas. Pada suhu mana ia lebih mungkin menaikkan entropi total, rendah atau tinggi? Sebutkan satu anggapan yang kamu pakai.
:::

## Menuju bab berikutnya

Kembalikan kedua buku catatan ke pemiliknya. Mahasiswa pertama sekarang dapat memperbaiki satu baris tanpa mengubah pengamatannya.

> Argon satu mol, 300 K, dari 12,5 L ke 25,0 L di dalam alat terisolasi. Kalor yang masuk 0 J. Perubahan entropi argon, dihitung lewat pemuaian isotermal reversibel di antara keadaan yang sama, +5,76 J K⁻¹. Perubahan entropi lingkungan 0. Entropi total naik 5,76 J K⁻¹.

Kita bahkan dapat menuliskan lebih dari sekadar perubahan. Pada 300 K dan 1 bar, entropi molar argon ideal 154,97 J K⁻¹ mol⁻¹. Tekanan di dalam labu mula-mula 2,00 bar, sehingga entropinya $154{,}97 - R\ln 2{,}00 = 149{,}2$ J K⁻¹. Sesudah katup dibuka, tekanannya 0,998 bar dan entropinya 155,0 J K⁻¹. Sebagian besar angka itu sudah dimiliki argon sebelum percobaan dimulai, yaitu ketika ia menghangat dari dekat nol mutlak, meleleh, mendidih, lalu mencapai suhu kamar.

Ada satu pekerjaan yang terus terulang di bab ini. Untuk setiap proses, kita selalu harus menyusun dua hitungan, satu untuk sistem dan satu untuk lingkungan. Contoh terakhir menunjukkan bahwa pada suhu dan tekanan tetap, hitungan kedua sebenarnya dapat dinyatakan dengan sifat sistem juga. Kalikan persamaan (8.13) dengan $-T$, dan di ruas kanan muncul $\Delta_\text{r}H - T\Delta_\text{r}S$. Pada 298 K, gabungan ini bernilai −237,1 kJ mol⁻¹ untuk pembentukan air. Besarnya sama dengan kerja listrik terbesar pada Contoh 8.59. Bab 9 akan memberi nama pada besaran itu, menjelaskan mengapa ia berkaitan dengan kerja, dan menunjukkan apa penggantinya bila yang dijaga tetap adalah volume.
