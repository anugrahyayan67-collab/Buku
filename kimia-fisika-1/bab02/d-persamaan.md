## 2.4 Penyatuan hukum gas dan nilai tetapan gas

Ketiga hukum di atas berbicara tentang gas dari tiga arah. Boyle mengatakan bahwa volume berbanding terbalik dengan tekanan bila suhu dan jumlah zat tetap. Charles menunjukkan bagaimana volume berubah dengan suhu, sedangkan Avogadro menghubungkannya dengan jumlah zat. Kita sekarang ingin memperkirakan volume ketika lebih dari satu besaran berubah.

Bayangkan kita memindahkan piston dari keadaan 1 ke keadaan 2 melalui tiga tahap khayal. Pertama kita ubah tekanan sambil menjaga suhu dan jumlah zat. Volume semula dikalikan $p_1/p_2$. Berikutnya kita ubah suhu pada tekanan baru, sehingga volume itu dikalikan $T_2/T_1$. Terakhir kita sesuaikan jumlah gas pada tekanan dan suhu akhir. Faktor pengalinya $n_2/n_1$. Ketiga faktor tidak bersatuan, sehingga

$$
V_2=V_1\frac{p_1}{p_2}\frac{T_2}{T_1}\frac{n_2}{n_1}.
$$

Kita dapat memeriksa letak setiap faktor dengan mengubah satu besaran saja. Bila hanya tekanan yang naik, volume harus turun. Bila hanya jumlah gas yang naik, volume harus bertambah. Urutan percobaan sebenarnya tidak perlu mengikuti tiga tahap khayal itu karena volume adalah variabel keadaan.

Jika semua besaran berindeks sama dikumpulkan pada sisi yang sama, diperoleh $p_1V_1/(n_1T_1)=p_2V_2/(n_2T_2)$. Asas Avogadro memungkinkan kita menggunakan nilai yang sama untuk berbagai jenis gas ideal. Kita menyebut nilai bersama itu **tetapan gas**, $R$.

::: {.inti}
**Persamaan gas ideal**

$$
pV=nRT. \qquad \text{(2.4)}
$$

Gas yang memenuhi hubungan ini secara tepat pada setiap keadaan dalam model disebut gas ideal. Gunakan tekanan absolut $p$, volume $V$, jumlah zat $n$ dalam mol, dan suhu mutlak $T$ dalam kelvin.
:::

### Mengapa nilai angka R dapat berbeda?

Dalam satuan SI, tekanan dikalikan volume mempunyai satuan $\mathrm{Pa\,m^3}=\mathrm{N\,m}=\mathrm{J}$. Joule (J) adalah satuan energi. Karena $R=pV/(nT)$, satuan SI untuk $R$ adalah J K⁻¹ mol⁻¹. Kita juga dapat mempertahankan liter jika mengubah satuan tekanan yang menyertainya.

Satu liter sama dengan $10^{-3}\ \mathrm{m^3}$. Karena 1 bar sama dengan $10^5\ \mathrm{Pa}$, maka 1 L bar sama dengan 100 J. Demikian pula, 1 L atm sama dengan 101,325 J dan 1 L kPa sama dengan 1 J. Membagi nilai SI $8{,}314462618\ldots$ dengan faktor konversi yang sesuai memberi pilihan berikut setelah pembulatan.

| Tekanan dan volume | Nilai $R$ yang dipakai dalam hitungan biasa |
|---|---|
| Pa dan m³ | 8,314 J K⁻¹ mol⁻¹ |
| kPa dan L | 8,314 L kPa K⁻¹ mol⁻¹ |
| bar dan L | 0,08314 L bar K⁻¹ mol⁻¹ |
| atm dan L | 0,08206 L atm K⁻¹ mol⁻¹ |

Sekarang kita dapat menjelaskan mengapa kemiringan garis lurus pada Gambar 2.1 bergantung pada sampel dan suhunya. Dari $p=(nRT)(1/V)$ kita mengenali $C=nRT$. Pada Gambar 2.3, ikuti ketiga kurva pada volume yang sama. Gas yang lebih panas mempunyai tekanan lebih tinggi. Di panel kanan garis untuk suhu tertinggi juga paling curam.

![Gambar 2.3 Isoterm hitungan untuk 1 mol gas ideal pada 273, 373, dan 473 K. Setiap kurva kiri dan garis kanan dengan corak sama menyatakan suhu yang sama. Gradien di kanan adalah nRT.](fig/boyle.png){width=100%}

Untuk Gambar 2.2, susun persamaan menjadi $V=(nR/p)T$. Pada tekanan tetap, makin besar jumlah zat, makin besar gradien grafik volume terhadap suhu. Ini menjelaskan mengapa tiga garis itu dapat mempunyai kemiringan berbeda walaupun titik potongnya sama.

### Berapa liter untuk satu mol?

Membagi kedua ruas persamaan (2.4) dengan $np$ memberi volume molar $V_\mathrm{m}=V/n=RT/p$. Untuk membandingkan dua tabel, periksa suhu dan tekanan yang tertulis di atasnya. Tabel berikut dihitung dengan nilai $R$ sebelum pembulatan agar perbedaan kecil pada angka terakhir dapat ditelusuri.

| Kondisi pembanding | $T$ (K) | $p$ | $V_\mathrm{m}$ (L mol⁻¹) |
|---|---:|---:|---:|
| STP dengan konvensi lama | 273,15 | 1 atm | 22,414 |
| Suhu yang sama pada tekanan standar buku ini | 273,15 | 1 bar | 22,711 |
| Suhu dan tekanan ambien standar (SATP) | 298,15 | 1 bar | 24,790 |

Baris kedua memberi volume lebih besar daripada baris pertama karena tekanannya lebih rendah. Di antara baris kedua dan ketiga, tekanan sama. Kenaikan volume di sini berasal dari kenaikan suhu. Itulah sebabnya memilih angka 22,414 L mol⁻¹ untuk semua soal satu mol gas akan menimbulkan kekeliruan.

::: {.contoh}
**Contoh 2.4 · Berapa mol gas di dalam tabung?**

Sebuah tabung 10,0 L berisi oksigen pada tekanan absolut 2,00 atm dan suhu 25 °C. Berapa mol dan berapa gram oksigen di dalamnya? Gunakan model ideal dan massa molar oksigen 32,00 g mol⁻¹.

**Perkiraan.** Pada suhu kamar dan sekitar satu atmosfer, satu mol menempati sekitar 25 L. Pada dua atmosfer, satu mol hanya memerlukan sekitar separuh ruang itu. Jadi 10 L seharusnya berisi sedikit kurang dari satu mol.

**Rencana.** Pilih $R$ dalam L atm K⁻¹ mol⁻¹ agar liter dan atmosfer langsung saling menghapus. Setelah jumlah mol diketahui, kalikan dengan massa per mol.

**Penyelesaian.** Suhu gas adalah 298,15 K sebelum pembulatan. Dengan membagi persamaan (2.4) oleh $RT$ kita memperoleh

$$
\begin{aligned}
n&=\frac{(2{,}00\ \mathrm{atm})(10{,}0\ \mathrm{L})}
{(0{,}08206\ \mathrm{L\,atm\,K^{-1}\,mol^{-1}})(298{,}15\ \mathrm{K})}\\
&\approx0{,}817\ \mathrm{mol},\\
m&\approx(0{,}817455\ \mathrm{mol})(32{,}00\ \mathrm{g\,mol^{-1}})
\approx26{,}2\ \mathrm{g}.
\end{aligned}
$$

**Memahami hasil.** Hasilnya sedikit di bawah satu mol, sesuai dengan perkiraan. Sebagai pemeriksaan dengan satuan lain, gunakan $202\,650\ \mathrm{Pa}$ dan $0{,}0100\ \mathrm{m^3}$ dengan $R=8{,}314\ \mathrm{J\,K^{-1}\,mol^{-1}}$. Hasilnya 0,8175 mol. Kedua jalan berbeda kurang dari 0,01% karena kedua nilai $R$ dibulatkan secara terpisah.

Seandainya angka 25 langsung dimasukkan sebagai suhu, kita memperoleh 9,75 mol, hampir dua belas kali hasil yang benar. Satuan pada kertas tampak tetap rapi, sehingga kekeliruan itu mudah lolos. Perkiraan ruang per mol yang kita buat di awal segera memperlihatkannya, sebab sepuluh mol pada keadaan ini memerlukan lebih dari 120 L.
:::

::: {.terapan}
**Terapan · Dari massa padatan ke volume gas**

Dalam perhitungan hasil reaksi, neraca memberi massa pereaksi dan wadah memberi volume gas. Kita memerlukan dua hubungan untuk berpindah dari satu alat ke alat lainnya. Persamaan reaksi menghubungkan jumlah mol pereaksi dengan jumlah mol gas. Persamaan keadaan menghubungkan jumlah mol gas itu dengan volume pada suhu dan tekanan saat volume dilaporkan.
:::

::: {.contoh}
**Contoh 2.5 · Volume nitrogen untuk kantong udara**

Sebagai model stoikiometri kantong udara, tinjau penguraian natrium azida padat menurut persamaan sederhana

$$
2\,\mathrm{NaN_3}(s)\longrightarrow2\,\mathrm{Na}(s)+3\,\mathrm{N_2}(g).
$$

Berapa volume nitrogen dari 65,0 g NaN₃ jika penguraian sempurna dan gas diukur pada 25 °C serta 1,00 atm? Gunakan $M(\mathrm{NaN_3})=65{,}01\ \mathrm{g\,mol^{-1}}$. Lambang $(s)$ menandai padatan.

**Perkiraan.** Massa awal hampir setara dengan satu mol padatan. Dua mol padatan menghasilkan tiga mol nitrogen, sehingga kita mengharapkan sekitar satu setengah mol gas, atau sedikit kurang dari 40 L pada kondisi tersebut.

**Rencana.** Hanya nitrogen dalam persamaan itu yang berupa gas. Kita perlu mengubah mol padatan menjadi mol nitrogen sebelum memakai persamaan gas ideal.

**Penyelesaian.** Dengan menyimpan angka tambahan,

$$
\begin{aligned}
n(\mathrm{NaN_3})&=\frac{65{,}0\ \mathrm{g}}{65{,}01\ \mathrm{g\,mol^{-1}}}
\approx0{,}999846\ \mathrm{mol},\\
n(\mathrm{N_2})&=\frac{3}{2}\,n(\mathrm{NaN_3})\approx1{,}49977\ \mathrm{mol},\\
V&\approx\frac{(1{,}49977\ \mathrm{mol})(0{,}08206\ \mathrm{L\,atm\,K^{-1}\,mol^{-1}})(298{,}15\ \mathrm{K})}{1{,}00\ \mathrm{atm}}\\
&\approx36{,}7\ \mathrm{L}.
\end{aligned}
$$

**Memahami hasil.** Hampir satu mol padatan memberikan hampir 37 L nitrogen pada kondisi pelaporan. Hasil ini menyatakan volume akhir gas yang sudah mencapai 25 °C. Persamaan reaksi saja tidak memberi tahu kita suhu sesaat, kecepatan pengembangan, atau tekanan di dalam kantong nyata.
:::

### Membandingkan dua keadaan dengan jumlah gas tetap

Jika jumlah mol gas tetap selama proses, $nR$ sama pada kedua keadaan. Karena itu kita dapat menulis

$$
\frac{p_1V_1}{T_1}=\frac{p_2V_2}{T_2}. \qquad \text{(2.5)}
$$

Bentuk ini praktis karena satuan tekanan dan volume dapat dipertahankan selama konsisten pada kedua ruas. Suhu tetap dinyatakan dalam kelvin. Jika volume juga tetap, kedua volume saling menghapus dan yang tersisa adalah hubungan termometer gas pada subbab 1.4.

::: {.contoh}
**Contoh 2.6 · Tekanan ban setelah perjalanan**

Pada 25 °C, pengukur ban menunjukkan 220 kPa. Tekanan udara luar tetap 101,3 kPa. Setelah perjalanan, suhu gas dalam ban mencapai 50 °C. Jika volume dan jumlah gas tetap, berapa bacaan pengukur menurut model ideal?

**Perkiraan.** Suhu naik 25 K dari sekitar 300 K, atau sekitar 8%. Tekanan absolut awal sekitar 320 kPa sehingga kenaikannya seharusnya sekitar 26 kPa.

**Rencana.** Alat membaca tekanan ukur. Kita tambahkan tekanan udara, gunakan perbandingan suhu mutlak, lalu kurangi lagi dengan tekanan udara untuk meramalkan bacaan alat.

**Penyelesaian.** Tekanan absolut mula-mula adalah $220\ \mathrm{kPa}+101{,}3\ \mathrm{kPa}=321{,}3\ \mathrm{kPa}$ sebelum pembulatan.

$$
\begin{aligned}
p_2&=(321{,}3\ \mathrm{kPa})\frac{323{,}15\ \mathrm{K}}{298{,}15\ \mathrm{K}}
\approx348{,}24\ \mathrm{kPa},\\
p_{\text{ukur},2}&\approx348{,}24\ \mathrm{kPa}-101{,}3\ \mathrm{kPa}
\approx247\ \mathrm{kPa}.
\end{aligned}
$$

**Memahami hasil.** Kenaikan sekitar 27 kPa sama untuk kedua acuan. Terhadap 220 kPa kenaikannya sekitar 12,2%, sedangkan terhadap 321,3 kPa kenaikannya sekitar 8,4%. Hanya persentase kedua yang sama dengan kenaikan relatif suhu mutlak. Karena pemanasan selama perjalanan mengubah bacaan, tekanan anjuran kendaraan untuk ban dingin perlu dibandingkan dengan bacaan saat ban dingin.
:::

::: {.otak}
**Otak-atik · Jika ban ikut mengembang**

Misalkan volume akhir 2,0% lebih besar, dengan suhu akhir dan jumlah gas seperti pada Contoh 2.6. Sebelum menghitung, putuskan apakah alat akan membaca lebih atau kurang dari 247 kPa.

Pada suhu akhir yang sama, ruang tambahan menurunkan tekanan. Dari persamaan (2.5), hasil tekanan absolut sebelumnya perlu dikalikan dengan $V_1/V_2=1/1{,}020$. Tekanan ukur menjadi

$$
p_{\text{ukur},2}\approx\frac{348{,}24\ \mathrm{kPa}}{1{,}020}-101{,}3\ \mathrm{kPa}
\approx240{,}1\ \mathrm{kPa}.
$$

Dengan hasil ini sebagai acuan ilustratif, anggapan volume tetap memberi bacaan sekitar 2,84% terlalu tinggi. Seperti pada awal contoh, kita baru beralih ke tekanan ukur setelah pengaruh volume diperhitungkan.
:::

Model ideal umumnya lebih baik untuk gas bertekanan rendah pada suhu yang cukup jauh dari pengembunan. Pada keadaan itu partikel rata-rata berjauhan sehingga ruang yang ditempatinya dan tarikan antarmolekul kurang berpengaruh. Pada tekanan tinggi atau dekat pengembunan, kita perlu menguji kembali pendekatan ini. Untuk menyatakan galat model pada gas tertentu, kita memerlukan data pembanding pada suhu dan tekanan yang sama.

::: {.dalam}
**Lebih dalam · Seberapa dekat volume molar gas nyata dengan hasil hitungan?**

Pada 0 °C dan 1 atm, Tabel 9.3 dalam bahan kuliah *Topic 3E* dari Texas A&M University mencantumkan volume molar helium 22,427 L mol⁻¹ dan argon 22,369 L mol⁻¹. Untuk keduanya, persamaan gas ideal memberi 22,414 L mol⁻¹. Berbeda dari data silinder yang kita buat untuk latihan, dua angka pembanding ini berasal dari tabel sifat gas nyata.

Untuk helium, prediksi sedikit terlalu rendah. Besar galat relatifnya adalah

$$
\frac{22{,}427\ \mathrm{L\,mol^{-1}}-22{,}414\ \mathrm{L\,mol^{-1}}}
{22{,}427\ \mathrm{L\,mol^{-1}}}\times100\%\approx0{,}058\%.
$$

Untuk argon, prediksi justru terlalu tinggi. Dengan volume molar argon sebagai penyebut, besar galatnya sekitar 0,20%. Jika kita hanya memerlukan galat di bawah 1%, model memenuhi kebutuhan untuk kedua gas pada keadaan ini. Jika batasnya 0,10%, hasil untuk argon sudah melampauinya. Kita perlu menyebutkan gas, keadaan, dan ketelitian yang dibutuhkan sebelum memutuskan apakah model memadai.
:::

::: {.kuis}
**Kuis cepat 2.4** Dalam silinder tertutup, suhu mutlak gas ideal naik dua kali lipat dan volumenya juga naik dua kali lipat. Apa yang terjadi pada tekanan absolut jika jumlah zat tetap? Periksa hasilmu dengan persamaan (2.5).
:::

