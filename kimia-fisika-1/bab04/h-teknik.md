## 4.8 Persamaan keadaan untuk perhitungan teknik

Kembali ke bejana 0,500 L yang memuat satu mol CO₂ pada 300 K. Di awal bab kita memakai tekanan ilustratif 40,0 bar untuk melatih cara membaca $Z$. Di subbab 4.4 angka yang hampir sama muncul dari perhitungan van der Waals. Kini kita mempunyai pembanding yang lebih teliti. Persamaan acuan memberi 38,738 bar. Selisih sekitar 1,24 bar mungkin masih dapat diterima saat membuat sketsa, tetapi akan terlihat jelas pada alat yang mampu membedakan 0,1 bar.

Kita akan menilai tekanan pada volume dan suhu yang ditetapkan. Tetapkan batas galat relatif 1% sebelum memilih model. Untuk bejana tadi, satu persen hanya sekitar 0,39 bar. Jika kita hendak memperbaiki ramalan, salah satu hal yang bisa diubah adalah cara suhu memengaruhi koreksi tarikan. Dalam persamaan van der Waals pada volume tetap, koreksi $a/V_\mathrm m^2$ bernilai sama berapa pun suhunya.

**Persamaan Redlich–Kwong** mempertahankan koreksi ukuran, dan membuat pengurang tekanan mengecil saat suhu dinaikkan pada volume tetap. Bentuk berikut berlaku untuk zat murni. Gunakan suhu mutlak agar akar suhu dan rasio terhadap skala kritis mempunyai makna.

$$
p = \frac{RT}{V_\text{m} - b} - \frac{a}{\sqrt T\,V_\text{m}(V_\text{m} + b)} , \qquad a = 0{,}427\,48\frac{R^2T_\text{c}^{5/2}}{p_\text{c}} , \quad b = 0{,}086\,64\frac{RT_\text{c}}{p_\text{c}} . \qquad \text{(4.12)}
$$

Dalam persamaan ini, bahkan pada volume molar tetap, besar koreksi tarikan berkurang ketika suhu naik karena ada faktor $1/\sqrt T$. Nilai dan satuan *a* berubah. Kita perlu menghitung ulang kedua parameter sebelum menggunakan persamaan ini.

**Persamaan Peng–Robinson** memakai satu sifat tambahan, **faktor asentrik** ω. Nilainya ditentukan dari tekanan uap tereduksi pada suhu tereduksi 0,7. Dua zat yang mempunyai suhu dan tekanan kritis serupa bisa memiliki kurva tekanan uap berbeda. Faktor ini memberi informasi tentang perbedaan itu.

Untuk melihat apa yang diukur, sebut tekanan uap zat pada $T=0{,}7T_\mathrm{c}$ sebagai $p_\mathrm{sat}$. Faktor asentriknya didefinisikan sebagai

$$
\omega=-\log_{10}\!\left(\frac{p_\mathrm{sat}}{p_\mathrm{c}}\right)-1.
$$

Kedua tekanan harus memakai satuan yang sama. Misalnya, jika tekanan uap tepat sepersepuluh tekanan kritis, logaritma rasio itu bernilai −1 dan $\omega=0$. Jika tekanan uap lebih rendah lagi pada suhu tereduksi yang sama, nilai $\omega$ menjadi positif. Karena itu kita perlu data tekanan uap di luar titik kritis untuk membedakan zat-zat tersebut.

Ada satu pemeriksaan yang mudah terlewat pada CO₂. Tujuh persepuluh suhu kritisnya hanya sekitar $0{,}7(304{,}1)=212{,}9$ K. Suhu ini lebih rendah daripada suhu titik tripelnya, sekitar 216,6 K, tempat padatan, cairan dan uap dapat setimbang bersama. Pada 212,9 K tidak tersedia kesetimbangan cair–uap stabil untuk diukur langsung. Tekanan sublimasi padatan tidak dapat begitu saja menggantikan tekanan uap cairan dalam definisi tadi. Untuk CO₂ kita gunakan nilai faktor asentrik yang telah ditabulasikan bersama data zat.

Van der Waals, Redlich–Kwong, dan Peng–Robinson sama-sama menghasilkan persamaan pangkat tiga dalam volume molar. Karena itu cara mencari akar pada Contoh 4.12 dapat dipakai setelah koefisien persamaannya disesuaikan.

::: {.contoh}
**Contoh 4.22 · Membandingkan tiga persamaan**

Hitung tekanan satu mol CO₂ dalam 0,500 L pada 300 K menurut persamaan gas ideal, van der Waals, dan Redlich–Kwong ($T_\text{c} = 304{,}1$ K, $p_\text{c} = 73{,}8$ bar).

**Perkiraan.** Pada volume ini tarikan cukup besar untuk menurunkan tekanan van der Waals hampir 10 bar dari tekanan ideal. Kita perkirakan suku tarikan Redlich–Kwong juga akan menurunkan tekanan hingga di bawah 49,9 bar. Untuk menentukan model mana yang lebih dekat dengan acuan, kita perlu menghitung kedua koreksi.

**Penyelesaian.** Dari Contoh 4.10 kita sudah memperoleh 49,9 bar untuk gas ideal dan 40,0 bar untuk model van der Waals. Untuk Redlich–Kwong, pakai $RT_\mathrm{c}=(0{,}08314\ \mathrm{L\,bar\,K^{-1}\,mol^{-1}})(304{,}1\ \mathrm K)=25{,}283$ L bar mol⁻¹. Tetapannya menjadi
$$
\begin{aligned}
a&=0{,}42748\frac{(25{,}283\ \mathrm{L\,bar\,mol^{-1}})^2\sqrt{304{,}1\ \mathrm K}}{73{,}8\ \mathrm{bar}}\approx64{,}6\ \mathrm{L^2\,bar\,K^{1/2}\,mol^{-2}},\\
b&=0{,}08664\frac{25{,}283\ \mathrm{L\,bar\,mol^{-1}}}{73{,}8\ \mathrm{bar}}\approx0{,}0297\ \mathrm{L\,mol^{-1}}.
\end{aligned}
$$
Dengan nilai sebelum pembulatan, suku tarikan $a/[\sqrt T\,V_\mathrm{m}(V_\mathrm{m}+b)]$ bernilai 14,076 bar. Maka
$$
p = \frac{24{,}942\ \mathrm{L\,bar\,mol^{-1}}}{0{,}47032\ \mathrm{L\,mol^{-1}}}-14{,}076\ \mathrm{bar}\approx 38{,}96\ \mathrm{bar}.
$$

**Memahami hasil.** Kedua persamaan gas nyata memberi tekanan di bawah 49,9 bar, sesuai perkiraan. Untuk CO₂ pada suhu dan volume molar yang sama, hitungan acuan memberi 38,738 bar. Terhadap angka ini, galat tekanan ideal +28,8%, van der Waals +3,20% dan Redlich–Kwong +0,56%. Pada titik ini hanya Redlich–Kwong memenuhi batas 1%. Kita perlu mengulang pengujian jika yang hendak kita ramalkan adalah tekanan uap atau massa jenis cairan.
:::

::: {.otak}
**Otak-atik · Bagaimana jika batas galat diubah?**

Biarkan suhu, volume molar, dan gasnya tetap. Sekarang misalkan perhitungan awal cukup teliti jika tekanannya meleset paling banyak 5%. Dapatkah kita memakai persamaan yang lebih sederhana?

Lima persen dari 38,738 bar sekitar 1,94 bar. Tekanan yang bisa diterima terletak antara 36,80 dan 40,68 bar. Hasil van der Waals sebesar 39,98 bar kini berada di dalam rentang tersebut. Nilai ideal tetap di luar rentang. Kebutuhan ketelitian menentukan apakah tambahan perhitungan itu berguna.
:::

### Apa yang berubah ketika informasi tekanan uap ikut digunakan?

Terapkan sekarang persamaan Peng–Robinson pada CO₂ dalam Contoh 4.22. Kita pertahankan suhu 300 K dan volume molar 0,500 L mol⁻¹. Dengan demikian, selisih prediksi akan berasal dari pergantian model. Kita sudah mempunyai nilai pembanding 38,738 bar. Sebelum memutuskan apakah data tambahan tentang zat ini bermanfaat, kita dapat menetapkan batas galat yang sama, misalnya 1%.

Bentuk berikut dipakai untuk zat murni dalam contoh ini. Seperti sebelumnya, $b$ mempunyai satuan volume molar. Kita tulis $a_\mathrm{c}$ untuk parameter tarikan pada suhu kritis. Perubahan pengaruh tarikan akibat suhu dimuat dalam faktor tak berdimensi $\alpha$. Dalam satuan L dan bar, $a_\mathrm{c}$ bersatuan L² bar mol⁻² sehingga kedua suku dalam persamaan tekanan menghasilkan bar.

$$
p=\frac{RT}{V_\mathrm{m}-b}
-\frac{a_\mathrm{c}\alpha}{V_\mathrm{m}(V_\mathrm{m}+b)+b(V_\mathrm{m}-b)} .
$$

Untuk memahami penyebut yang lebih panjang itu, buka dahulu tanda kurung. Kita memperoleh $V_\mathrm{m}^2+2bV_\mathrm{m}-b^2$. Setiap suku mempunyai satuan yang sama. Ketika $V_\mathrm{m}$ jauh lebih besar daripada $b$, suku kuadrat volume mendominasi. Pada gas rapat, dua suku lainnya ikut menentukan seberapa besar tekanan yang harus dikurangkan.

Kita hitung parameter ukuran dan tarikan dari dua sifat kritis. Koefisien numerik berikut khusus bagi model Peng–Robinson.

$$
b=0{,}07780\,\frac{RT_\mathrm{c}}{p_\mathrm{c}},\qquad
a_\mathrm{c}=0{,}45724\,\frac{(RT_\mathrm{c})^2}{p_\mathrm{c}}.
$$

Keterkaitan dengan faktor asentrik masuk melalui dua langkah. Untuk CO₂ kita gunakan bentuk

$$
\kappa=0{,}37464+1{,}54226\omega-0{,}26992\omega^2,\qquad
\alpha=\left[1+\kappa\left(1-\sqrt{T/T_\mathrm{c}}\right)\right]^2 .
$$

Periksalah dahulu suhu kritis. Di sana akar bernilai satu sehingga $\alpha=1$ berapa pun nilai $\kappa$. Pada 300 K, yang sedikit di bawah suhu kritis CO₂, kita memperkirakan faktor itu hanya sedikit lebih besar daripada satu untuk $\kappa$ positif.

::: {.contoh}
**Contoh 4.23 · Mengikuti perubahan kecil sampai ke tekanan**

Tentukan apakah tekanan dari persamaan Peng–Robinson memenuhi toleransi 1% pada 300 K dan 0,500 L mol⁻¹ untuk CO₂. Gunakan faktor asentrik 0,22394.

**Perkiraan.** Suhu dekat dengan suhu kritis sehingga pengali tarikan dekat dengan satu. Karena kita akan mengambil selisih dua suku yang cukup besar, kita simpan beberapa angka tambahan sampai langkah terakhir.

**Penyelesaian.** Mulailah dengan $T/T_\mathrm c=300/304{,}1$. Akarnya sekitar 0,99324. Selisihnya dari satu hanya sekitar 0,00676. Setelah dikalikan $\kappa$ dan ditambahkan ke satu, bilangan kecil inilah yang mengubah suku tarikan saat hasilnya dikuadratkan.

Dengan $T_\mathrm{c}=304{,}1$ K, $p_\mathrm{c}=73{,}8$ bar, $R=0{,}08314$ L bar K⁻¹ mol⁻¹ dan $\omega=0{,}22394$, hasil antara yang kita perlukan adalah $b=0{,}02665$ L mol⁻¹, $a_\mathrm{c}=3{,}9604$ L² bar mol⁻², $\kappa=0{,}7065$ dan $\alpha=1{,}00958$. Dengan menyimpan angka tambahan selama perhitungan, tekanan dari suku pertama menjadi 52,693 bar. Koreksi kedua menguranginya sebesar 14,490 bar, sehingga tersisa **38,203 bar**.

**Memahami hasil.** Selisihnya terhadap nilai pembanding adalah −0,535 bar. Membagi dengan 38,738 bar memberi galat relatif sekitar −1,38%. Pada keadaan ini Redlich–Kwong justru lebih dekat dengan nilai pembanding. Satu sifat zat tambahan telah mengubah ramalan dengan cara yang bisa kita ikuti, tetapi ketelitian yang kita minta belum tercapai. Jika tujuan kita memprediksi tekanan uap, ujilah kedua model kembali terhadap data tekanan uap pada rentang suhu yang dikehendaki. Keunggulan pada satu tekanan gas belum memilihkan model untuk seluruh proses.
:::

### Menguji pilihan model pada suhu lain

Kita masih mempunyai satu cara untuk menguji kesimpulan tentang CO₂ tanpa mengganti zat atau volume molar. Bayangkan bejana kaku yang sama dipanaskan sampai 400 K. Kedua persamaan memakai suku tarikan yang bergantung pada suhu dengan cara berbeda. Jika kita memberi kedua model kesempatan meramalkan tekanan pada suhu baru, selisih yang semula kecil mungkin berubah arah.

Pertahankan semua parameter zat yang dipakai pada 300 K. Pada persamaan Redlich–Kwong, besarnya suku tarikan kini tinggal $\sqrt{300/400}$ kali semula karena volume molar tetap. Pada persamaan Peng–Robinson, suhu sudah melampaui suhu kritis. Nilai $\sqrt{T/T_\mathrm{c}}$ kini lebih besar daripada satu, sehingga faktor $\alpha$ turun ke bawah satu. Tabel berikut memperlihatkan hasil kedua hitungan. Kolom acuan dihitung dengan persamaan keadaan acuan CO₂ melalui CoolProp. Digit tambahan dipertahankan untuk membandingkan model.

| Suhu (K) | Acuan (bar) | Redlich–Kwong (bar) | Peng–Robinson (bar) |
|---:|---:|---:|---:|
| 300 | 38,738 | 38,956 | 38,203 |
| 350 | 49,254 | 48,839 | 48,561 |
| 400 | 59,318 | 58,520 | 58,729 |

Jika kita menggambar tekanan ketiganya terhadap suhu, semua garis tampak menanjak dan nyaris bertumpuk. Untuk memilih model ada baiknya lebih dahulu mengurangi setiap ramalan dengan nilai acuan pada suhu yang sama. Sisa bertanda ini disebut **residu** dengan konvensi ramalan dikurangi acuan. Kita bagi residu dengan tekanan acuan dan mengalikannya dengan 100 agar semua suhu dapat dibandingkan dengan satu batas persentase.

![Gambar 4.12 Galat relatif tekanan pada volume molar 0,500 L mol⁻¹. Daerah berwarna menyatakan rentang yang dapat diterima jika batasnya ±1%. Setiap tanda mewakili satu suhu yang benar-benar dihitung.](fig/residu.png)

::: {.contoh}
**Contoh 4.24 · Keputusan yang berubah di dekat batas toleransi**

Pilih model untuk 400 K, lalu tentukan apakah model yang sama dapat diterima sekaligus pada 300, 350 dan 400 K. Pertahankan batas 1%.

**Perkiraan.** Pada 400 K kedua ramalan terlalu rendah. Selisih Peng–Robinson sekitar 0,59 bar, sangat dekat dengan satu persen dari 59,318 bar.

**Penyelesaian.** Satu persen dari 59,318 bar adalah 0,59318 bar. Untuk Peng–Robinson, besar selisihnya $59{,}318-58{,}729=0{,}589$ bar. Jadi galat bertandanya sekitar −0,993%. Redlich–Kwong menghasilkan $58{,}520-59{,}318=-0{,}798$ bar atau sekitar −1,35%. Pada 400 K hanya Peng–Robinson memenuhi syarat. Namun, pada 300 dan 350 K besar galatnya masing-masing sekitar 1,38% dan 1,41%. Redlich–Kwong justru memenuhi syarat pada kedua suhu yang lebih rendah itu.

**Memahami hasil.** Kita tidak dapat memilih satu dari kedua model untuk ketiga suhu dengan toleransi ini. Membulatkan semua tekanan menjadi satu angka di belakang koma sebelum memutuskan akan mengaburkan hasil pada 400 K. Untuk keputusan yang hanya terpaut beberapa milibar dari batas, ketidakpastian acuan dan masukan pun perlu dinilai.
:::

Satu titik yang gagal sudah cukup untuk menggugurkan tuntutan bahwa semua titik harus lolos. Sebaliknya, kecocokan di tiga titik masih menyisakan suhu di antaranya yang belum diuji. Sebentar lagi kita akan melihat contoh ketika perubahan sifat fluida justru sangat cepat di dalam rentang tekanan yang sempit.

::: {.kuis}
**Kuis cepat 4.8** Mengapa persamaan keadaan teknik seperti Peng–Robinson memerlukan lebih banyak data zat (misalnya faktor asentrik) daripada persamaan van der Waals?
:::
