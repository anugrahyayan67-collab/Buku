## 4.8 Persamaan keadaan untuk perhitungan teknik

Kembali ke bejana 0,500 L yang memuat satu mol CO₂ pada 300 K. Di awal bab kita memakai tekanan ilustratif 40,0 bar untuk melatih cara membaca $Z$. Di subbab 4.4 angka yang hampir sama muncul dari perhitungan van der Waals. Kini kita mempunyai pembanding yang lebih teliti. Persamaan acuan memberi 38,738 bar. Selisih sekitar 1,24 bar mungkin masih dapat diterima saat membuat sketsa, tetapi akan terlihat jelas pada alat yang mampu membedakan 0,1 bar.

Kita akan menilai tekanan pada volume dan suhu yang ditetapkan. Tetapkan batas galat relatif 1% sebelum memilih model. Untuk bejana tadi, satu persen hanya sekitar 0,39 bar. Jika kita hendak memperbaiki ramalan, salah satu hal yang bisa diubah adalah cara suhu memengaruhi koreksi tarikan. Dalam persamaan van der Waals pada volume tetap, koreksi $a/V_\mathrm m^2$ bernilai sama berapa pun suhunya.

### Membiarkan suhu ikut menentukan tarikan

Pada suhu yang lebih tinggi, molekul melaju lebih cepat ketika berpapasan. Tarikan yang sama mempunyai pengaruh lebih kecil terhadap gerak secepat itu. Kita ingin persamaan yang mengurangi koreksi tarikan ketika gas dipanaskan, walaupun volumenya dikunci.

**Persamaan Redlich–Kwong** melakukannya dengan membagi suku tarikan dengan akar suhu mutlak. Koreksi ukurannya masih berbentuk sama seperti pada van der Waals.

$$
p = \frac{RT}{V_\text{m} - b} - \frac{a}{\sqrt T\,V_\text{m}(V_\text{m} + b)} .
$$

Bacalah suku kedua dengan volume yang tidak berubah. Bila bejana dipanaskan dari 300 ke 400 K, pembagi $\sqrt T$ membesar dan pengurangan tekanan tinggal $\sqrt{300/400}\approx0{,}87$ kali semula. Pada van der Waals pengurangan itu tidak berubah sama sekali.

Tetapan *a* dan *b* dihitung dari suhu dan tekanan kritis zatnya. Dua bilangan di depannya berasal dari syarat titik kritis yang sama seperti di subbab 4.6, kali ini diterapkan pada bentuk persamaan yang baru.

$$
a = 0{,}427\,48\,\frac{R^2T_\text{c}^{5/2}}{p_\text{c}} , \qquad b = 0{,}086\,64\,\frac{RT_\text{c}}{p_\text{c}} . \qquad \text{(4.12)}
$$

Karena suku tarikannya sudah dibagi $\sqrt T$, *a* di sini mempunyai satuan yang berbeda dari *a* van der Waals. Angka pada Tabel 4.1 tidak boleh dipindahkan begitu saja ke persamaan ini. Hitunglah dahulu pasangan parameter yang sesuai.

::: {.contoh}
**Contoh 4.22 · Membandingkan tiga persamaan**

Hitung tekanan satu mol CO₂ dalam 0,500 L pada 300 K menurut persamaan gas ideal, van der Waals, dan Redlich–Kwong ($T_\text{c} = 304{,}1$ K, $p_\text{c} = 73{,}8$ bar).

**Perkiraan.** Pada volume ini tarikan cukup besar untuk menurunkan tekanan van der Waals hampir 10 bar dari tekanan ideal. Kita perkirakan suku tarikan Redlich–Kwong juga akan menurunkan tekanan hingga di bawah 49,9 bar. Untuk menentukan model mana yang lebih dekat dengan acuan, kita perlu menghitung kedua koreksi.

**Penyelesaian.** Dari Contoh 4.10 kita sudah memperoleh 49,9 bar untuk gas ideal dan 40,0 bar untuk model van der Waals. Untuk Redlich–Kwong, pakai $RT_\mathrm{c}=(0{,}08314\ \mathrm{L\,bar\,K^{-1}\,mol^{-1}})(304{,}1\ \mathrm K)=25{,}283$ L bar mol⁻¹. Persamaan (4.12) memberi kedua tetapannya.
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

### Dua skala kritis belum menceritakan semuanya

Redlich–Kwong hanya mengenal suatu zat melalui $T_\mathrm{c}$ dan $p_\mathrm{c}$. Cukupkah itu? Kita dapat mengujinya dengan membawa beberapa zat ke keadaan yang sama menurut skala masing-masing. Pilih suhu $0{,}7T_\mathrm{c}$, lalu bandingkan tekanan uapnya dengan tekanan kritisnya sendiri. Angka berikut dihitung dengan persamaan acuan melalui CoolProp.

| Zat | $0{,}7T_\mathrm{c}$ (K) | Tekanan uap (bar) | $p_\mathrm{c}$ (bar) | Tekanan uap dibagi $p_\mathrm{c}$ |
|---|---:|---:|---:|---:|
| Ar | 105,5 | 4,89 | 48,6 | 0,101 |
| CH₄ | 133,4 | 4,48 | 46,0 | 0,097 |
| N₂ | 88,3 | 3,12 | 34,0 | 0,092 |
| H₂O | 453,0 | 9,99 | 220,6 | 0,045 |

Bila dua skala kritis sudah cukup, semua angka di kolom terakhir akan sama. Tiga zat pertama memang hampir sepakat di sekitar sepersepuluh. Air hanya mencapai kurang dari separuhnya. Molekul air lebih sukar meninggalkan cairannya daripada yang kita duga dari suhu dan tekanan kritisnya saja.

Selisih itu dapat diringkas menjadi satu bilangan. Ambil sepersepuluh sebagai patokan, lalu nyatakan seberapa jauh suatu zat berada di bawahnya. Bilangan ini disebut **faktor asentrik**, ω. Dengan $p_\mathrm{sat}$ sebagai tekanan uap pada $0{,}7T_\mathrm{c}$,

$$
\omega=-\log_{10}\!\left(\frac{p_\mathrm{sat}}{p_\mathrm{c}}\right)-1.
$$

Angka satu di ujung kanan membuat ω bernilai nol tepat ketika perbandingannya sepersepuluh. Untuk argon hasilnya hampir nol. Untuk air, $-\log_{10}(0{,}0453)-1\approx0{,}344$. Makin rendah tekanan uap tereduksinya, makin besar ω.

::: {.dalam}
**Lebih dalam · Mengapa ω untuk CO₂ tidak dapat diukur langsung?**

Tujuh persepuluh suhu kritis CO₂ hanya sekitar $0{,}7(304{,}1)=212{,}9$ K. Suhu ini lebih rendah daripada suhu titik tripelnya, sekitar 216,6 K, tempat padatan, cairan dan uap dapat setimbang bersama. Pada 212,9 K tidak ada kesetimbangan cair–uap stabil yang dapat diukur. Tekanan sublimasi padatannya pun tidak dapat menggantikan tekanan uap cairan dalam definisi tadi. Untuk CO₂ kita memakai nilai yang sudah ditabulasikan bersama data zat.
:::

### Memasukkan ω ke dalam persamaan

**Persamaan Peng–Robinson** memakai informasi tambahan itu untuk mengatur kekuatan tarikan.

$$
p=\frac{RT}{V_\mathrm{m}-b}
-\frac{a_\mathrm{c}\alpha}{V_\mathrm{m}(V_\mathrm{m}+b)+b(V_\mathrm{m}-b)} .
$$

Suku pertama sudah kita kenal. Pada suku kedua, tarikan ditulis sebagai hasil kali dua bagian. Parameter $a_\mathrm{c}$ menyatakan kekuatannya di suhu kritis. Faktor $\alpha$ tidak bersatuan dan memperbesar atau memperkecil tarikan ketika suhu bergeser dari sana. Penyebutnya tampak panjang, tetapi untuk gas renggang, ketika $V_\mathrm{m}$ jauh lebih besar daripada *b*, nilainya mendekati $V_\mathrm{m}^2$ seperti pada van der Waals.

Seperti sebelumnya, dua parameter dihitung dari sifat kritis. Bilangan di depannya khusus untuk persamaan ini.

$$
b=0{,}07780\,\frac{RT_\mathrm{c}}{p_\mathrm{c}},\qquad
a_\mathrm{c}=0{,}45724\,\frac{(RT_\mathrm{c})^2}{p_\mathrm{c}}.
$$

Faktor asentrik masuk melalui $\alpha$. Mula-mula ω diubah menjadi bilangan $\kappa$, yang menentukan seberapa peka tarikan terhadap suhu. Ketiga koefisiennya diperoleh dari pencocokan dengan data tekanan uap, sehingga kita tidak perlu mencari arti fisik untuk masing-masing.

$$
\kappa=0{,}37464+1{,}54226\omega-0{,}26992\omega^2,\qquad
\alpha=\left[1+\kappa\left(1-\sqrt{T/T_\mathrm{c}}\right)\right]^2 .
$$

Uji dahulu di tiga daerah suhu. Tepat pada suhu kritis akarnya satu, sehingga $\alpha=1$ berapa pun nilai $\kappa$. Di bawah suhu kritis akarnya kurang dari satu, sehingga untuk $\kappa$ positif $\alpha$ melebihi satu dan tarikan menguat. Di atas suhu kritis keadaannya berbalik. Arah ini sesuai dengan alasan yang kita pakai di awal subbab.

Van der Waals, Redlich–Kwong, dan Peng–Robinson sama-sama menjadi persamaan pangkat tiga dalam volume molar. Karena itu cara mencari akar pada Contoh 4.12 dapat dipakai untuk ketiganya, dengan koefisien masing-masing.

::: {.contoh}
**Contoh 4.23 · Mengikuti perubahan kecil sampai ke tekanan**

Tentukan apakah tekanan dari persamaan Peng–Robinson memenuhi toleransi 1% pada 300 K dan 0,500 L mol⁻¹ untuk CO₂. Gunakan faktor asentrik 0,22394.

**Perkiraan.** Suhu dekat dengan suhu kritis sehingga pengali tarikan dekat dengan satu. Karena kita akan mengambil selisih dua suku yang cukup besar, kita simpan beberapa angka tambahan sampai langkah terakhir.

**Penyelesaian.** Kita kerjakan dari sifat zat menuju tekanan, satu bilangan pada setiap baris. Gunakan $T_\mathrm{c}=304{,}1$ K, $p_\mathrm{c}=73{,}8$ bar dan $R=0{,}08314$ L bar K⁻¹ mol⁻¹, sehingga $RT_\mathrm{c}=25{,}283$ L bar mol⁻¹.

| Langkah | Hitungan | Hasil |
|---|---|---:|
| Ukuran | $b=0{,}07780(25{,}283)/73{,}8$ | 0,02665 L mol⁻¹ |
| Tarikan di $T_\mathrm{c}$ | $a_\mathrm{c}=0{,}45724(25{,}283)^2/73{,}8$ | 3,9604 L² bar mol⁻² |
| Kepekaan terhadap suhu | κ dari ω = 0,22394 | 0,7065 |
| Jarak dari suhu kritis | $1-\sqrt{300/304{,}1}$ | 0,00676 |
| Pengali tarikan | $\alpha=[1+0{,}7065(0{,}00676)]^2$ | 1,00958 |

Suku pertama memakai $V_\mathrm{m}-b=0{,}47335$ L mol⁻¹ dan memberi $24{,}942/0{,}47335=52{,}693$ bar. Penyebut suku kedua adalah $0{,}500(0{,}52665)+0{,}02665(0{,}47335)=0{,}27594$ L² mol⁻², sehingga pengurangannya $3{,}9604(1{,}00958)/0{,}27594=14{,}490$ bar. Tekanannya

$$
p=52{,}693\ \mathrm{bar}-14{,}490\ \mathrm{bar}=\mathbf{38{,}203\ bar}.
$$

**Memahami hasil.** Selisihnya terhadap nilai pembanding adalah −0,535 bar. Membagi dengan 38,738 bar memberi galat relatif sekitar −1,38%. Pada keadaan ini Redlich–Kwong justru lebih dekat dengan nilai pembanding. Data zat yang lebih banyak ternyata tidak menjamin hasil yang lebih teliti di setiap keadaan. Peng–Robinson disusun agar tekanan uap teramalkan dengan baik. Kalau itu yang hendak kita hitung, kedua model harus diuji lagi terhadap data tekanan uap. Satu titik ini belum cukup untuk memilih salah satunya.
:::

### Menguji pilihan model pada suhu lain

Apakah Redlich–Kwong tetap lebih dekat bila bejana kaku yang sama dipanaskan sampai 400 K? Gas dan volumenya tidak berubah. Namun, kedua persamaan melemahkan tarikan dengan cara yang berbeda ketika suhu naik, sehingga urutannya bisa saja berbalik.

Pertahankan semua parameter zat yang dipakai pada 300 K. Pada persamaan Redlich–Kwong, besarnya suku tarikan kini tinggal $\sqrt{300/400}$ kali semula karena volume molar tetap. Pada persamaan Peng–Robinson, suhu sudah melampaui suhu kritis. Nilai $\sqrt{T/T_\mathrm{c}}$ kini lebih besar daripada satu, sehingga faktor $\alpha$ turun ke bawah satu. Tabel berikut memperlihatkan hasil kedua hitungan. Kolom acuan dihitung dengan persamaan keadaan acuan CO₂ melalui CoolProp. Digit tambahan dipertahankan untuk membandingkan model.

| Suhu (K) | Acuan (bar) | Redlich–Kwong (bar) | Peng–Robinson (bar) |
|---:|---:|---:|---:|
| 300 | 38,738 | 38,956 | 38,203 |
| 350 | 49,254 | 48,839 | 48,561 |
| 400 | 59,318 | 58,520 | 58,729 |

Jika kita menggambar tekanan ketiganya terhadap suhu, semua garis tampak menanjak dan nyaris bertumpuk. Perbedaannya baru terlihat bila setiap ramalan kita kurangi dengan nilai acuan pada suhu yang sama. Selisih bertanda ini disebut **residu**. Residu itu kita nyatakan sebagai persentase terhadap tekanan acuan, supaya ketiga suhu dapat diperiksa dengan batas yang sama.

![Gambar 4.12 Galat relatif tekanan pada volume molar 0,500 L mol⁻¹. Daerah berwarna menyatakan rentang yang dapat diterima jika batasnya ±1%. Setiap tanda mewakili satu suhu yang benar-benar dihitung.](fig/residu.png)

::: {.contoh}
**Contoh 4.24 · Keputusan yang berubah di dekat batas toleransi**

Pilih model untuk 400 K, lalu tentukan apakah model yang sama dapat diterima sekaligus pada 300, 350 dan 400 K. Pertahankan batas 1%.

**Perkiraan.** Pada 400 K kedua ramalan terlalu rendah. Selisih Peng–Robinson sekitar 0,59 bar, sangat dekat dengan satu persen dari 59,318 bar.

**Penyelesaian.** Satu persen dari 59,318 bar adalah 0,59318 bar. Untuk Peng–Robinson, besar selisihnya $59{,}318-58{,}729=0{,}589$ bar. Jadi galat bertandanya sekitar −0,993%. Redlich–Kwong menghasilkan $58{,}520-59{,}318=-0{,}798$ bar atau sekitar −1,35%. Pada 400 K hanya Peng–Robinson memenuhi syarat. Namun, pada 300 dan 350 K besar galatnya masing-masing sekitar 1,38% dan 1,41%. Redlich–Kwong justru memenuhi syarat pada kedua suhu yang lebih rendah itu.

**Memahami hasil.** Kita tidak dapat memilih satu dari kedua model untuk ketiga suhu dengan toleransi ini. Membulatkan semua tekanan menjadi satu angka di belakang koma sebelum memutuskan akan mengaburkan hasil pada 400 K. Untuk keputusan yang hanya terpaut beberapa milibar dari batas, ketidakpastian acuan dan masukan pun perlu dinilai.
:::

Satu titik yang gagal sudah cukup untuk menggugurkan tuntutan bahwa semua titik harus lolos. Sebaliknya, kecocokan di tiga titik masih menyisakan suhu di antaranya yang belum diuji. Sebentar lagi kita akan melihat contoh ketika perubahan sifat fluida justru sangat cepat di dalam rentang tekanan yang sempit.

Sekarang kita dapat menempatkan semua persamaan bab ini menurut pertanyaan yang hendak dijawab.

| Yang hendak dihitung | Titik awal yang masuk akal | Data yang diperlukan | Yang perlu diuji |
|---|---|---|---|
| Volume gas pada tekanan rendah | gas ideal | $T$ dan $p$ | apakah $\lvert Z-1\rvert$ di bawah toleransi |
| Koreksi kecil pada gas renggang | virial sampai suku *B* | *B* pada suhu itu | besar suku berikutnya |
| Penjelasan atau perkiraan kasar | van der Waals | *a* dan *b* | arah dan besar galat |
| Tekanan atau volume gas rapat | Redlich–Kwong atau Peng–Robinson | $T_\mathrm{c}$, $p_\mathrm{c}$, dan ω untuk Peng–Robinson | galat pada seluruh rentang yang dipakai |
| Nilai pembanding yang teliti | persamaan acuan zat itu | perangkat lunak atau tabel | ketidakpastian dan rentang berlakunya |

Tabel ini hanya memberi tempat untuk memulai. Contoh 4.24 mengingatkan bahwa keputusan akhirnya datang dari pengujian pada zat dan rentang yang bersangkutan.

::: {.kuis}
**Kuis cepat 4.8** Mengapa persamaan keadaan teknik seperti Peng–Robinson memerlukan lebih banyak data zat (misalnya faktor asentrik) daripada persamaan van der Waals?
:::
