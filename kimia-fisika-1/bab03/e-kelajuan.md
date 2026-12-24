## 3.5 Tiga ukuran kelajuan untuk tiga keperluan

Seorang mahasiswa menerima empat hasil pengamatan kelajuan dalam m s⁻¹, yaitu 100, 200, 200 dan 500. Ia hendak memilih satu angka untuk mewakili keempat partikel itu. Kalau tujuannya menebak angka yang paling sering muncul dalam catatan, ia tentu memilih 200. Namun, jika angka itu dipakai untuk memperkirakan jumlah jarak yang ditempuh keempat partikel selama satu detik dengan kelajuan tetap, ia hanya memperoleh 800 m. Menjumlahkan jarak sebenarnya memberi 1 000 m. Kita baru saja kehilangan 200 m hanya karena memilih satu cara meringkas data.

Kini anggap keempat partikel memiliki massa sama dan kita ingin mempertahankan energi translasi total. Partikel terakhir yang melaju 500 m s⁻¹ menyumbang lima kali jarak partikel pertama selama selang yang sama. Sumbangan energinya jauh lebih besar lagi, yaitu 25 kali energi partikel pertama. Kita perlu memberi bobot yang sesuai dengan besaran yang ingin dipertahankan.

::: {.contoh}
**Contoh 3.13 · Satu catatan, tiga angka yang sah**

Tentukan modus, rata-rata aritmetika dan akar rata-rata kuadrat keempat kelajuan tadi. Seberapa besar kesalahan taksiran energi jika semua partikel dianggap melaju dengan kelajuan rata-rata aritmetika?

**Perkiraan.** Modusnya 200 m s⁻¹. Nilai 500 m s⁻¹ akan menarik rata-rata ke atas. Ketika semua angka dikuadratkan, pengaruh nilai 500 menjadi lebih terasa.

**Penyelesaian.** Jumlah kelajuan dibagi empat memberi $\bar v=250$ m s⁻¹. Untuk energi kita hitung kuadratnya lebih dahulu.

| Kelajuan (m s⁻¹) | Banyak partikel | Sumbangan ke jumlah kuadrat (m² s⁻²) |
|---:|---:|---:|
| 100 | 1 | 10 000 |
| 200 | 2 | 80 000 |
| 500 | 1 | 250 000 |
| Seluruhnya | 4 | 340 000 |

Rata-rata kuadratnya 85 000 m² s⁻², sehingga $v_\mathrm{rms}=\sqrt{85\,000}$ m s⁻¹ atau sekitar 292 m s⁻¹. Mengganti semua kelajuan dengan 250 m s⁻¹ hanya memberi kuadrat 62 500 m² s⁻². Karena faktor setengah massa sama untuk semua partikel, kita dapat membandingkan energi melalui kedua kuadrat tadi. Taksiran energinya terlalu rendah sebesar $(85\,000-62\,500)/85\,000$, yaitu sekitar 26,5%.

**Memahami hasil.** Penggantian tadi mempertahankan jumlah jarak yang ditempuh, tetapi menghilangkan variasi kelajuan. Pada tekanan gas, kesalahan semacam ini tetap terbawa jika kita memakai kuadrat rata-rata di dalam (3.5).
:::

Selisih 22 500 m² s⁻² tadi memiliki makna yang dapat kita lihat langsung. Kurangi setiap kelajuan dengan 250 m s⁻¹, kuadratkan selisihnya, lalu ambil rata-ratanya. Kita memperoleh angka yang sama. Besaran ini disebut **varians** kelajuan. Dengan mengembangkan kuadrat dan memakai $\langle v\rangle=\bar v$, kita memperoleh

$$
\langle(v-\bar v)^2\rangle=\langle v^2\rangle-\bar v^{\,2}.
$$

Di kiri, setiap kuadrat bernilai nol atau positif. Jadi $v_\mathrm{rms}$ tidak mungkin lebih kecil daripada $\bar v$. Keduanya sama tepat ketika semua kelajuan sama. Letak modus terhadap kedua nilai itu bergantung pada bentuk sebaran. Pada data 100, 500, 500 m s⁻¹ misalnya, modus terletak di atas rata-rata. Kita perlu mengetahui bentuk kurva gas sebelum mengurutkan ketiganya.

### Mencari ketiga angka pada kurva gas

Pada kurva kontinu, **kelajuan paling mungkin** $v_\mathrm{mp}$ terletak pada puncak kerapatan. Jika kita menggeser jendela sangat sempit dengan lebar tetap di sepanjang sumbu kelajuan, luas yang tertangkap paling besar di sekitar puncak. Untuk kelajuan rata-rata $\bar v$, setiap daerah sempit menyumbang kelajuan di sana dikalikan fraksi yang diwakilinya. Untuk $v_\mathrm{rms}$, kita mengalikan fraksi itu dengan kuadrat kelajuan, menjumlahkannya, lalu mengambil akar.

Hasil untuk sebaran Maxwell–Boltzmann tiga dimensi dapat ditulis sebagai tiga kelipatan satu skala kelajuan. Dengan $R$ dalam J mol⁻¹ K⁻¹, $T$ dalam K dan $M$ dalam kg mol⁻¹, skala $\sqrt{RT/M}$ sudah bersatuan m s⁻¹. Ketiga faktor di depannya tidak bersatuan.

$$
v_\mathrm{mp}=\sqrt{\frac{2RT}{M}},\qquad
\bar v=\sqrt{\frac{8RT}{\pi M}},\qquad
v_\mathrm{rms}=\sqrt{\frac{3RT}{M}}. \qquad \text{(3.12)}
$$

Bila kita membagi ketiganya dengan $v_\mathrm{mp}$, hasilnya berturut-turut $1$, $\sqrt{4/\pi}\approx1{,}128$ dan $\sqrt{3/2}\approx1{,}225$. Jadi kita dapat memeriksa urutan dan jarak relatif ketiga penanda pada Gambar 3.7 tanpa memasukkan data gas terlebih dahulu.

::: {.contoh}
**Contoh 3.14 · Tiga tanda untuk oksigen pada 300 K**

Pada kelajuan berapa kurva O₂ mencapai puncak, berapa jarak rata-rata yang ditempuh molekul per satuan waktu, dan kelajuan tunggal apa yang mempertahankan energi translasi? Gunakan $M=32{,}00$ g mol⁻¹.

**Perkiraan.** Pada suhu yang hampir sama, nitrogen memiliki kelajuan rms sekitar 515 m s⁻¹. Oksigen lebih berat sedikit, sehingga kita mengharapkan kelajuan rms sedikit di bawah 515 m s⁻¹. Puncaknya harus terletak lebih ke kiri lagi.

**Penyelesaian.** Hitung satu kali $RT/M=(8{,}314)(300)/0{,}03200=77\,943{,}75$ m² s⁻². Kalikan dengan 2, $8/\pi$ atau 3 sesuai sasaran sebelum mengambil akar.

| Apa yang ingin diketahui | Ukuran | Hasil (m s⁻¹) |
|---|---|---:|
| Letak puncak | $v_\mathrm{mp}$ | 395 |
| Rata-rata kelajuan | $\bar v$ | 446 |
| Kelajuan setara untuk energi | $v_\mathrm{rms}$ | 484 |

**Memahami hasil.** Jika kita mengikuti banyak molekul selama 1,00 ms dalam keadaan setimbang, panjang lintasan rata-rata sekitar 0,446 m. Setiap potongan lintasan tetap kita hitung meskipun arahnya berbalik. Kita belum tahu berapa jauh molekul-molekul itu berpindah dari titik berangkat.
:::

![Gambar 3.7 Kurva kelajuan O₂ pada 300 K. Ketiga garis tegak memakai hasil sebelum pembulatan pada Contoh 3.14. Hanya penanda paling kiri yang melalui puncak.](fig/tiga.png){width=96%}

::: {.dalam}
**Lebih dalam · Mengapa muncul angka dua, delapan per pi, dan tiga**

Pakai kembali $a=M/(2RT)$. Bentuk (3.11) menjadi $f(v)=Cv^2e^{-av^2}$ dengan $C=4a^{3/2}/\sqrt\pi$. Untuk menemukan puncak, kita mencari tempat kenaikan kurva berbalik menjadi penurunan. Turunannya adalah $2Cve^{-av^2}(1-av^2)$. Pada $v>0$, faktor di depan tanda kurung selalu positif. Tanda perubahan ditentukan oleh $1-av^2$. Puncak tercapai pada $v=1/\sqrt a$, yang memberi rumus pertama.

Untuk rata-rata, kita memerlukan $\int_0^\infty vf(v)\,dv$. Satu faktor $v$ tambahan mengubah pangkat dua menjadi tiga. Ambil $u=av^2$ sehingga $v\,dv=du/(2a)$ dan $v^2=u/a$.

$$
\bar v=C\int_0^\infty v^3e^{-av^2}dv
=\frac{C}{2a^2}\int_0^\infty u e^{-u}du
=\frac{2}{\sqrt{\pi a}}.
$$

Integral di tengah bernilai satu karena antiturunannya $-(u+1)e^{-u}$ bernilai nol di batas tak hingga dan $-1$ di nol. Memasukkan kembali $a$ menghasilkan rumus kedua.

Untuk kuadrat kelajuan, tuliskan $I_j=\int_0^\infty v^j e^{-av^2}dv$. Normalisasi kurva memberi $CI_2=1$. Dalam $I_4$, sisakan $v^3$ dan integralkan $v e^{-av^2}dv$ menjadi $-e^{-av^2}/(2a)$. Integrasi parsial memberi

$$
I_4=\left[-\frac{v^3e^{-av^2}}{2a}\right]_0^\infty+\frac{3}{2a}I_2.
$$

Batas pertama nol di kedua ujung. Akibatnya $\langle v^2\rangle=CI_4=3/(2a)=3RT/M$. Kita sampai pada kuadrat yang sama seperti ketika menurunkannya dari tekanan. Kesepakatan dua jalan ini adalah cara memeriksa bahwa sebaran kelajuan yang kita pakai konsisten dengan sifat gas yang terukur.
:::

### Mengubah suhu atau mengganti gas

Gunakan Gambar 3.8 untuk membedakan dua percobaan. Di kiri, molekul tetap sama tetapi suhunya berubah. Di kanan, termometer tetap menunjukkan suhu yang sama dan jenis gas diganti. Kedua percobaan dapat memperlebar kurva. Karena luasnya harus tetap satu, kurva yang melebar juga menjadi lebih rendah di puncaknya.

![Gambar 3.8 Sebaran hitungan dengan sumbu kelajuan yang sama. Panel kiri memakai N₂ pada tiga suhu. Panel kanan membandingkan CO₂, N₂, Ne dan He pada 298 K. Kurva berlanjut melampaui batas gambar.](fig/pergeseran.png){width=100%}

::: {.contoh}
**Contoh 3.15 · Dua kurva bertumpuk meskipun termometernya berbeda**

Pada suhu berapa sebaran kelajuan N₂ dengan $M=28{,}0$ g mol⁻¹ sama dengan sebaran He dengan $M=4{,}00$ g mol⁻¹ pada 300 K? Gunakan gas ideal klasik dengan identitas partikel tetap.

**Perkiraan.** Nitrogen tujuh kali lebih berat per mol. Agar kelajuan khasnya sama, ia harus menerima energi translasi rata-rata tujuh kali lebih besar.

**Penyelesaian.** Di (3.11) seluruh ketergantungan pada $T$ dan $M$ muncul melalui rasio $M/T$. Menyamakan rasio ini membuat seluruh kurva berimpit. Kita boleh memakai gram per mol pada kedua massa karena hanya rasionya yang tersisa. Diperoleh $T_{\mathrm{N_2}}=(28{,}0/4{,}00)(300\ \mathrm K)=2\,100$ K.

**Memahami hasil.** Jika dua sampel ini memiliki rapat jumlah sama, nitrogen justru memberi tekanan tujuh kali lebih besar. Kelajuan yang sama dengan massa lebih besar menghasilkan momentum lebih besar. Kita perlu mengetahui identitas gas sebelum membaca suhu dari sebaran kelajuan.
:::

### Memeriksa bagian kurva yang jarang terlihat

Pada Gambar 3.8 kedua kurva nitrogen pada 300 dan 1 000 K mendekati sumbu mendatar di sebelah kanan. Jika suatu alat hanya mencatat molekul dengan kelajuan di atas 1 000 m s⁻¹, bagian yang perlu diperhatikan adalah seluruh daerah di kanan batas itu. Peluangnya dapat dihitung sebagai satu dikurangi luas dari nol sampai batas. Cara ini memudahkan kita ketika layar hanya menampilkan sebagian ekor.

Untuk N₂ dengan massa molar latihan 28,0 g mol⁻¹, penjumlahan luas memberi sekitar 1,06% pada 300 K dan 33,8% pada 1 000 K. Dengan memilih secara acak 1 000 molekul yang sedang berada dalam bejana, kita mengharapkan sekitar 11 dan 338 di atas batas. Kelajuan khasnya sendiri hanya meningkat dengan faktor $\sqrt{1\,000/300}\approx1{,}83$. Kelajuan khas tidak sampai dua kali lipat, sedangkan banyaknya molekul di atas batas menjadi sekitar tiga puluh kali lipat. Bagian ekor jauh lebih peka terhadap suhu daripada puncaknya.

Ada alasan untuk menyebut cara pemilihan sampel tadi. Memilih molekul dari sebuah potret ruang gas memberi peluang sama kepada semua molekul yang ada. Menempatkan sebuah pencacah di dinding berarti memberi lebih banyak kesempatan kepada molekul yang cepat mencapai dinding. Kelak, perbedaan cara memilih inilah yang menentukan kelajuan mana yang kita gunakan untuk menghitung efusi.

::: {.terapan}
**Terapan · Molekul di ekor sebaran**

Agar dapat meninggalkan sebuah planet tanpa dorongan tambahan, partikel di lapisan atmosfer yang cukup renggang harus memiliki energi yang memadai dan bergerak ke arah yang memungkinkan pelepasan. Membandingkan kelajuan lepas dengan puncak kurva saja akan mengabaikan partikel di ekor kelajuan tinggi. Pada suhu sama, partikel ringan lebih banyak menempati bagian ekor di atas batas kelajuan tinggi tertentu. Untuk menghitung laju kehilangan atmosfer kita juga memerlukan ketinggian, komposisi, pasokan partikel ke lapisan atas dan peluang tumbukan berikutnya. Ada pula mekanisme pelepasan selain gerak termal.
:::

::: {.kuis}
**Kuis cepat 3.5** Dua gas ideal memiliki $v_\mathrm{rms}$ yang sama. Massa satu partikel gas B empat kali massa satu partikel gas A. Bandingkan suhu keduanya dan letak puncak kurva kelajuan mereka.
:::
