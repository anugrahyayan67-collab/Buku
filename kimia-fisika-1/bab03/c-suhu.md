## 3.3 Suhu dan energi kinetik translasi

Ambil dua silinder yang kita tinggalkan di akhir Bab 2. Luas piston, volume, suhu dan jumlah mol dibuat sama. Pada silinder pertama terdapat helium, pada silinder kedua nitrogen. Kita dapat memeriksa kesamaan tekanan dengan menaruh beban yang sama di atas kedua piston dan mengamati kedudukan setimbangnya. Untuk gas yang cukup renggang, kedudukan kedua piston hampir sama.

Sekarang bayangkan sejenak bahwa atom helium dan molekul nitrogen bergerak dengan pola kelajuan yang persis sama. Banyaknya partikel dalam setiap liter pun sama. Jika demikian, frekuensi tumbukannya pada luas dinding tertentu akan sama, tetapi setiap atom helium akan memberi impuls yang lebih kecil karena massanya hanya sekitar sepertujuh massa satu molekul nitrogen. Piston di atas helium semestinya turun. Dugaan tentang kesamaan kelajuan ternyata tidak cocok dengan kedudukan piston.

Kita bisa membalik cara berpikir ini. Karena tekanan dan jumlah partikel per volume sama, menurut (3.5) yang harus cocok pada kedua gas adalah hasil kali $m\langle v^2\rangle$. Nilai itu mengingatkan kita pada energi gerak sebuah benda bermassa $m$ yang melaju dengan kelajuan $v$, yaitu $\tfrac12mv^2$. Untuk molekul, kita ikuti gerak pusat massanya melewati ruang. Gerak berpindah tempat ini disebut **translasi**. Molekul nitrogen juga dapat berputar dan jarak kedua atomnya dapat bergetar tanpa memindahkan pusat massa dengan cara yang sama.

### Bagaimana kelvin masuk ke persamaan gerak

Sampai sejauh ini kita hanya menghitung tumbukan. Untuk menghubungkan gerak dengan termometer, gunakan dua cara mengukur gas yang sama. Cara pertama memakai tekanan yang diperoleh dari gerak molekul. Cara kedua memakai persamaan keadaan dari Bab 2. Karena keduanya memberi nilai $pV$ yang sama untuk gas ideal, kita dapat menulis

$$
\tfrac13 Nm\langle v^2\rangle=nRT.
$$

Huruf $N$ di kiri menghitung partikel, sedangkan $n$ di kanan menghitung mol. Jika ada dua mol, ada dua kali bilangan Avogadro partikel. Secara umum $N=nN_\mathrm A$. Sesudah memasukkan hubungan ini dan membagi kedua ruas dengan $N$, faktor di depan suhu menjadi $R/N_\mathrm A$. Kita menyebutnya **tetapan Boltzmann**, $k_\mathrm B$. Nilai tepatnya dalam SI adalah $1{,}380\,649\times10^{-23}$ J K⁻¹. Ia menghubungkan skala energi per partikel dengan suhu.

Sekarang ruas kiri memuat sepertiga hasil kali massa dan rata-rata kuadrat kelajuan. Untuk mendapatkan energi gerak rata-rata yang dicari, kita perlu mengubah sepertiga menjadi setengah. Kalikan kedua ruas dengan $3/2$.

::: {.inti}
**Energi translasi pada tiga skala**

Untuk gas ideal klasik tiga dimensi dalam kesetimbangan, dengan gerak aliran bersama sudah dikeluarkan dari hitungan,

$$
\langle \varepsilon_\mathrm{tr}\rangle
=\tfrac12 m\langle v^2\rangle
=\tfrac32 k_\mathrm B T. \qquad \text{(3.6)}
$$

Mengalikan energi rata-rata satu partikel dengan $N_\mathrm A$ menghasilkan energi translasi per mol, $\tfrac32RT$. Mengalikannya dengan jumlah partikel dalam sampel memberi energi translasi seluruh sampel.

$$
E_\mathrm{tr}=\tfrac32 nRT=\tfrac32pV. \qquad \text{(3.7)}
$$
:::

Di akhir 2.4 kita pernah menahan diri ketika hasil kali tekanan dan volume mempunyai satuan joule. Sekarang kita sudah memiliki alasan fisik untuk menghubungkan besaran itu dengan energi tertentu. Misalnya, jika $pV=600$ J, energi translasi total dalam model ini adalah 900 J. Untuk mengetahui seluruh energi dalam gas molekuler kita masih memerlukan keterangan tentang bentuk energi yang lain.

::: {.contoh}
**Contoh 3.7 · Dua sampel bersuhu sama, dua jumlah energi**

Pada 300 K, satu silinder berisi 0,500 mol He, sedangkan silinder lain berisi 1,50 mol N₂. Bandingkan energi translasi rata-rata tiap partikel dan energi translasi total. Apakah kita perlu mengetahui volume kedua silinder?

**Perkiraan.** Termometer menunjukkan suhu yang sama sehingga energi translasi rata-rata per partikel harus sama. Silinder nitrogen berisi tiga kali lebih banyak partikel. Jumlah energi translasi di dalamnya seharusnya tiga kali lebih besar.

**Penyelesaian.** Untuk satu partikel, gunakan $k_\mathrm B$ dalam J K⁻¹. Hasil rata-ratanya $\tfrac32(1{,}380649\times10^{-23})(300)=6{,}21\times10^{-21}$ J. Untuk sampel yang ukurannya diberikan dalam mol, gunakan $R=8{,}314$ J mol⁻¹ K⁻¹. Faktor mol dan kelvin akan habis ketika dikalikan dengan $n$ dan $T$.

$$
\begin{aligned}
E_\mathrm{tr}(\mathrm{He})&=\tfrac32(0{,}500)(8{,}314)(300)\ \mathrm J\approx1{,}87\ \mathrm{kJ},\\
E_\mathrm{tr}(\mathrm{N_2})&=\tfrac32(1{,}50)(8{,}314)(300)\ \mathrm J\approx5{,}61\ \mathrm{kJ}.
\end{aligned}
$$

**Memahami hasil.** Volume tidak diperlukan karena jumlah mol dan suhu sudah diketahui. Jika kedua silinder saling bersentuhan melalui dinding yang dapat menghantarkan kalor, perbedaan jumlah energi tadi tidak dengan sendirinya membuat kalor mengalir dari silinder nitrogen ke helium. Suhu keduanya sudah sama.
:::

### Mengambil akar setelah merata-ratakan

Untuk menyebut satu kelajuan yang sesuai dengan energi rata-rata, bayangkan seluruh partikel digantikan oleh partikel identik yang semuanya melaju dengan satu kelajuan pilihan. Kita ingin jumlah energi translasinya tetap sama. Karena energi bergantung pada kuadrat kelajuan, kuadrat kelajuan pilihan itu harus sama dengan rata-rata kuadrat kelajuan semula. Akar positifnya disebut **kelajuan akar rata-rata kuadrat**, disingkat $v_\mathrm{rms}$ dari *root mean square*.

Dari (3.6), kalikan kedua ruas dengan dua, lalu bagi dengan massa satu partikel. Untuk memakai massa molar yang biasa tercantum pada tabel kimia, kalikan pembilang dan penyebut di dalam akar dengan $N_\mathrm A$. Hubungan $N_\mathrm A k_\mathrm B=R$ dan $N_\mathrm A m=M$ menghasilkan

$$
v_\mathrm{rms}=\sqrt{\langle v^2\rangle}
=\sqrt{\frac{3k_\mathrm BT}{m}}
=\sqrt{\frac{3RT}{M}}. \qquad \text{(3.8)}
$$

Karena joule sama dengan kg m² s⁻², membagi joule per mol dengan kilogram per mol menghasilkan m² s⁻². Barulah setelah diambil akar kita memperoleh meter per sekon. Memasukkan angka massa molar dalam gram per mol bersama $R$ dalam joule akan membuat angka di bawah akar seribu kali terlalu kecil dan kelajuannya sekitar 31,6 kali terlalu kecil.

::: {.contoh}
**Contoh 3.8 · Mengapa helium dapat menyangga beban yang sama**

Kembali ke dua silinder dengan jumlah mol dan volume yang sama. Pada 25 °C, tentukan $v_\mathrm{rms}$ untuk He dan N₂ menggunakan 4,003 dan 28,02 g mol⁻¹. Gunakan hasilnya untuk menjelaskan tekanan pada kedua piston.

**Perkiraan.** Massa molar nitrogen sekitar tujuh kali massa molar helium. Agar hasil kali massa dan kuadrat kelajuan tetap, helium perlu memiliki kelajuan khas sekitar $\sqrt7$ atau 2,65 kali kelajuan nitrogen.

**Penyelesaian.** Suhunya 298,15 K. Kita memakai $R=8{,}314$ J mol⁻¹ K⁻¹ sehingga massa molar dibagi seribu.

$$
\begin{aligned}
v_\mathrm{rms}(\mathrm{He})&=\sqrt{\frac{3(8{,}314)(298{,}15)}{0{,}004003}}\ \mathrm{m\,s^{-1}}
\approx1\,363\ \mathrm{m\,s^{-1}},\\
v_\mathrm{rms}(\mathrm{N_2})&=\sqrt{\frac{3(8{,}314)(298{,}15)}{0{,}02802}}\ \mathrm{m\,s^{-1}}
\approx515\ \mathrm{m\,s^{-1}}.
\end{aligned}
$$

**Memahami hasil.** Rasio kelajuan sekitar 2,65. Kuadratnya mengimbangi rasio massa. Pada suhu ini keduanya membawa energi translasi sekitar 3,72 kJ per mol, sehingga energi translasi per volume juga sama untuk kedua silinder. Persamaan (3.7) lalu memberi tekanan yang sama.
:::

Pada Gambar 3.4, ambil nitrogen sebagai patokan. Untuk gerak dengan arah dan kelajuan relatif terhadap skala masing-masing yang sebanding, atom helium memberi impuls lebih kecil dalam setiap tumbukan, tetapi kembali lebih sering. Di 3.5 kita akan melihat mengapa seluruh sebaran kelajuan ikut bergeser dengan faktor yang sama. Itulah yang membuat argumen ini tetap berlaku ketika tidak semua partikel melaju dengan kelajuan khasnya.

![Gambar 3.4 Perbandingan skala gerak pada suhu dan rapat jumlah sama. Nilai nitrogen dijadikan satu. Impuls khas sebanding dengan akar massa, frekuensi khas berbanding terbalik dengan akar massa. Hasil kalinya sama.](fig/imbang.png){width=96%}

::: {.contoh}
**Contoh 3.9 · Termometer dari dua angka mekanis**

Sebuah simulasi berisi $2{,}00\times10^{22}$ partikel gas ideal dalam 1,00 L. Tekanan setimbangnya 82,8 kPa. Gunakan energi translasi untuk menaksir suhunya.

**Perkiraan.** Satu L kPa sama dengan satu joule. Energi translasi totalnya sekitar satu setengah kali 83 J. Jika dibagi dengan jumlah partikel, kita akan memperoleh sekitar $6\times10^{-21}$ J per partikel, dekat dengan hasil pada 300 K di Contoh 3.7.

**Penyelesaian.** Energi translasi total adalah $1{,}5\times82{,}8=124{,}2$ J sebelum pembulatan. Setiap partikel rata-rata membawa $124{,}2/(2{,}00\times10^{22})=6{,}21\times10^{-21}$ J. Menurut (3.6), untuk beralih dari energi rata-rata ke suhu kita membagi dengan $\tfrac32 k_\mathrm B$ dalam joule per kelvin. Hasilnya sekitar 300 K.

**Memahami hasil.** Menjumlahkan energi lebih dahulu kemudian membaginya dengan jumlah partikel memberi hasil yang sama dengan rumus ringkas $T=pV/(Nk_\mathrm B)$. Rute panjang tadi memperlihatkan mengapa satu partikel yang kebetulan sedang melaju cepat tidak cukup untuk menentukan suhu seluruh gas.
:::

### Ketika suhu sama tetapi molekul masih saling memberi energi

Bayangkan sebuah bejana dengan sekat yang dapat dibuka. Di satu sisi ada helium dan di sisi lain nitrogen, masing-masing pada 298,15 K. Sesaat setelah sekat diangkat, atom helium yang cepat dapat bertumbukan dengan molekul nitrogen yang lambat dan menyerahkan sebagian energinya. Kita mungkin menduga bahwa setelah cukup banyak peristiwa semacam ini, nitrogen menjadi lebih panas dan helium mendingin.

Dalam bayangan itu kita baru mengikuti satu jenis pertemuan. Di tempat lain ada molekul nitrogen yang kebetulan bergerak cepat dan atom helium yang lambat. Arah kedua kecepatan dan cara kedua partikel bersentuhan ikut menentukan besar serta arah energi yang berpindah. Pada kesetimbangan, jika kita mengamati sangat banyak pertemuan, perpindahan energi ke satu kelompok diimbangi oleh perpindahan ke arah sebaliknya. Tidak diperlukan kesamaan kelajuan antara dua partikel yang baru saja bertumbukan.

Cara menguji gagasan ini dalam simulasi adalah dengan membuat dua catatan. Pada catatan pertama, ikuti energi satu atom helium dari waktu ke waktu. Pada catatan kedua, setiap kali membuat pengamatan, rata-ratakan energi seluruh atom helium. Catatan pertama dapat berubah tajam, sedangkan catatan kedua berfluktuasi kecil di sekitar nilai yang hampir tetap bila jumlah atom cukup besar. Termometer yang sudah setimbang memberi informasi yang lebih dekat dengan catatan kedua. Untuk melihat apa saja yang tersembunyi dalam nilai rata-rata itu, kita perlu menyimpan kelajuan banyak partikel sekaligus.

::: {.awas}
**Suhu dan gerak bersama.** Bayangkan silinder tertutup di dalam kereta yang melaju lurus dengan kelajuan tetap. Pengamat di peron melihat semua molekul ikut maju bersama kereta. Termometer di dalam kereta tetap menunjukkan suhu semula karena gerak bersama itu tidak mengubah sebaran kecepatan molekul relatif terhadap pusat massa gas. Jika pengamat di peron ikut memasukkan energi gerak maju kereta ke (3.6), ia akan memperkirakan suhu terlalu tinggi. Itulah alasan kita selalu menetapkan acuan gerak gas.
:::

Kita juga perlu berhati-hati ketika menurunkan suhu mendekati nol mutlak. Rumus klasik tadi meramalkan bahwa energi translasi rata-rata menuju nol. Pada kondisi yang sangat dingin, gas dapat berubah fase atau menampilkan perilaku kuantum sebelum batas itu tercapai. Sebagai contoh, keadaan energi terendah partikel yang terkurung dalam kotak kuantum masih dapat memiliki energi gerak. Energi pada keadaan dasar seperti ini dikenal sebagai energi titik nol. Memperpanjang garis hitungan klasik sampai nol tidak cukup untuk menyimpulkan bahwa seluruh gerak mikroskopik berhenti.

::: {.kuis}
**Kuis cepat 3.3** Gas yang sama dipanaskan dari 300 K menjadi 1 200 K. Jumlah molekulnya tetap dan model klasik masih berlaku. Berapa kali energi translasi total dan $v_\mathrm{rms}$ menjadi lebih besar?
:::
