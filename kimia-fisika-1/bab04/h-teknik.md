## 4.8 Persamaan keadaan untuk perhitungan teknik

Taksiran suhu Boyle dan volume kritis menunjukkan batas ketelitian persamaan van der Waals. Kita dapat mengubah cara model memperhitungkan tarikan dan memeriksa akibatnya untuk keadaan yang sama.

**Persamaan Redlich–Kwong** mempertahankan koreksi ukuran, tetapi membuat suku tarikan melemah dengan suhu:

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

Van der Waals, Redlich–Kwong, dan Peng–Robinson sama-sama menghasilkan persamaan pangkat tiga dalam volume molar. Karena itu cara mencari akar pada Contoh 4.5 dapat dipakai setelah koefisien persamaannya disesuaikan.

::: {.contoh}
**Contoh 4.13 · Membandingkan tiga persamaan**

Hitung tekanan satu mol CO₂ dalam 0,500 L pada 300 K menurut persamaan gas ideal, van der Waals, dan Redlich–Kwong ($T_\text{c} = 304{,}1$ K, $p_\text{c} = 73{,}8$ bar).

**Perkiraan.** Pada volume ini tarikan cukup besar untuk menurunkan tekanan van der Waals hampir 10 bar dari tekanan ideal. Kita perkirakan suku tarikan Redlich–Kwong juga akan menurunkan tekanan hingga di bawah 49,9 bar. Untuk menentukan model mana yang lebih dekat dengan acuan, kita perlu menghitung kedua koreksi.

**Penyelesaian.** Gas ideal: 49,9 bar. Van der Waals: 40,0 bar (Contoh 4.4). Untuk Redlich–Kwong, pakai $RT_\mathrm{c}=(0{,}08314\ \mathrm{L\,bar\,K^{-1}\,mol^{-1}})(304{,}1\ \mathrm K)=25{,}283$ L bar mol⁻¹. Tetapannya menjadi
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

::: {.kuis}
**Kuis cepat 4.8** Mengapa persamaan keadaan teknik seperti Peng–Robinson memerlukan lebih banyak data zat (misalnya faktor asentrik) daripada persamaan van der Waals?
:::

