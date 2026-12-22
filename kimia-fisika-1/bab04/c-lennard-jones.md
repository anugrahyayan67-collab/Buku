## 4.3 Potensial Lennard–Jones

Untuk melihat bagaimana tarikan beralih menjadi tolakan, bayangkan kita mendekatkan dua atom argon yang mula-mula sangat berjauhan. Kita pilih energi potensial nol saat jarak keduanya tak terhingga. Tarikan menurunkan energi ketika atom mendekat. Setelah melewati jarak tertentu, mendekatkan keduanya justru memerlukan energi. Perubahan ini digambarkan oleh **potensial Lennard–Jones**, dengan *r* sebagai jarak antara pusat kedua atom.

$$
V(r) = 4\varepsilon\left[\left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^6\right] . \qquad \text{(4.2)}
$$

Di sini $V(r)$ menyatakan energi potensial satu pasangan dalam joule. Lambang *V* dengan argumen *r* membedakannya dari volume wadah. Suku $r^{-6}$ bertanda negatif adalah tarikan dispersi, yang melemah perlahan dengan jarak. Suku $r^{-12}$ adalah tolakan, yang lemah pada jarak jauh tetapi naik sangat curam pada jarak dekat. Pangkat 12 adalah pilihan model yang praktis karena merupakan dua kali pangkat 6. Dua parameter menentukan kurva ini. Besaran σ adalah jarak tempat energi potensial nol, kira-kira diameter molekul, dan ε adalah kedalaman sumur, ukuran kekuatan tarikan (Gambar 4.2).

![Gambar 4.2 Potensial Lennard–Jones untuk argon dengan $\sigma=0{,}3405$ nm. Sumbu tegak menyatakan energi per mol pasangan. Dasar cekungan berada di sebelah kanan titik yang berenergi nol.](fig/lj.png)

Untuk membaca arah gaya, perhatikan kemiringan kurva. Bila energi turun saat jarak diperbesar, kedua atom cenderung menjauh. Bila energi naik saat jarak diperbesar, keduanya cenderung mendekat. Tepat di dasar cekungan gaya total nol. Jadi, jarak saat gaya nol berbeda dari jarak $\sigma$ saat energi nol.

::: {.contoh}
**Contoh 4.3 · Seberapa kuat tarikan antaratom argon?**

Gunakan parameter model argon berikut, $\sigma = 0{,}3405$ nm dan $\varepsilon/k_\mathrm{B} = 119{,}8$ K. (a) Pada jarak berapa energi potensialnya minimum? (b) Nyatakan kedalaman sumur per mol pasangan dalam kJ mol⁻¹ dan bandingkan dengan *RT* pada 298 K dan pada 87,3 K.

**Perkiraan.** Dasar cekungan pada Gambar 4.2 sedikit di kanan 0,34 nm dan dekat −1 kJ mol⁻¹. Karena 298 K lebih tinggi daripada 119,8 K, kita menduga energi termal per mol lebih besar daripada kedalaman sumur pada suhu kamar.

**Penyelesaian.** (a) Kita dapat menemukan dasar sumur tanpa menurunkan fungsi berpangkat dua belas. Misalkan $x=(\sigma/r)^6$. Karena $(\sigma/r)^{12}=x^2$, kita bisa melengkapkan kuadrat.

$$
V(r)=4\varepsilon(x^2-x)=4\varepsilon\left(x-\tfrac12\right)^2-\varepsilon.
$$

Kuadrat terkecil bernilai nol, sehingga nilai minimum energi adalah $-\varepsilon$ saat $x=\tfrac12$. Jadi $(r/\sigma)^6=2$ dan $r_\mathrm{min}=2^{1/6}(0{,}3405\ \mathrm{nm})=0{,}382$ nm.

(b) Kalikan energi satu pasangan dengan tetapan Avogadro $N_\mathrm{A}$. Karena $N_\mathrm{A}k_\mathrm{B}=R$, kita memperoleh $N_\mathrm{A}\varepsilon=(119{,}8\ \mathrm{K})(8{,}314\ \mathrm{J\,K^{-1}\,mol^{-1}})=0{,}996$ kJ mol⁻¹. Pada 298 K, $RT=2{,}48$ kJ mol⁻¹. Pada 87,3 K, $RT=0{,}73$ kJ mol⁻¹.

**Memahami hasil.** Pada 298 K, $RT$ sekitar dua setengah kali kedalaman sumur per mol pasangan. Pada 87,3 K, $RT$ tinggal 0,73 kali kedalaman sumur. Tarikan yang sama jadi lebih penting ketika suhu turun. Untuk menentukan fase argon kita masih perlu mengetahui tekanannya dan memperhitungkan interaksi dengan banyak tetangga.
:::

::: {.kuis}
**Kuis cepat 4.3** Dua atom berada pada jarak $\sigma$. Apakah keduanya saling menarik, saling menolak, atau tidak mengalami gaya? Jelaskan dari kemiringan kurva.
:::

