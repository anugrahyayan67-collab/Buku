## 3.7 Difusi, aliran udara, dan waktu aroma tercium

Kita kembali ke ruang kuliah. Beri nama X pada satu jenis molekul yang ikut menguap dari botol. Sebagai ilustrasi, ambil massa molarnya 100 g mol⁻¹ dan suhu udara 300 K. Persamaan (3.12) memberi kelajuan rata-rata sekitar 252 m s⁻¹. Kalau sebuah partikel terus melaju lurus ke arah bangku dengan kelajuan itu, perjalanan lima meter hanya memerlukan sekitar 0,020 s. Kita sekarang tahu dua hal yang perlu diperiksa dalam bayangan ini. Seberapa jauh molekul dapat bergerak tanpa berganti arah, dan berapa banyak molekul yang harus hadir di dekat bangku sebelum seseorang mengenali aromanya?

Perhatikan terlebih dahulu perjalanan yang sangat pendek. Misalkan proyeksi empat langkah pada garis dari pintu ke bangku adalah $+2$, $-1$, $-2$ dan $+1$ dalam satuan panjang yang sama. Jika kita menghitung seluruh jarak sepanjang garis, kita memperoleh enam satuan. Ketika kita menanyakan posisi akhir, tanda arah perlu dikembalikan. Jumlahnya nol. Bila molekul juga bergerak ke samping dan ke atas, panjang lintasan yang sesungguhnya bahkan dapat melebihi enam satuan tadi.

![Gambar 3.11 Sketsa langkah acak dua dimensi. Titik awal dan akhir dihubungkan oleh satu panah lurus. Panel kanan menggunakan urutan langkah acak yang sama dengan pergeseran tetap ke kanan pada setiap langkah. Satuan panjang dalam sketsa dipilih untuk memperlihatkan pola.](fig/jejak.png){width=100%}

Pada panel kanan, bayangkan kita menaruh tanda kecil di atas selembar kertas yang digeser ke kanan sedikit demi sedikit. Relatif terhadap kertas, urutan gerak tanda tetap seperti di panel kiri. Relatif terhadap meja, posisi akhirnya lebih ke kanan. Kertas yang bergerak mewakili udara yang mengalir. Pada ilustrasi ini kita memisahkan pengaruh aliran seragam dari gerak acak. Di ruangan sebenarnya, kipas juga dapat mengubah arah aliran dari tempat ke tempat dan membentuk pusaran.

### Mengapa pusat kumpulan dapat tetap di tempat sementara kumpulannya melebar

Ikuti banyak partikel yang semuanya mulai di satu titik. Pada model satu dimensi yang paling sederhana, setiap selang waktu satu partikel melangkah sejauh $a$ ke kanan atau ke kiri dengan peluang sama. Anggap pilihan arah pada langkah berikutnya bebas dari langkah sebelumnya. Sesudah dua langkah ada empat urutan yang sama mungkin. Dua urutan berakhir di titik semula, satu berakhir di $+2a$ dan satu di $-2a$.

Rata-rata posisi akhir masih nol. Jika kita hanya memakai rata-rata itu, kita kehilangan jejak dua partikel yang sudah bergerak menjauh dari pusat. Untuk mengukur pelebaran, kuadratkan dahulu perpindahannya. Dua hasil nol dan dua hasil $4a^2$ memberi rata-rata $2a^2$. Sesudah satu langkah, rata-rata kuadratnya $a^2$. Jadi penambahan langkah kedua menambahkan satu $a^2$ lagi.

Kita dapat melihat mengapa penjumlahan ini berlanjut. Misalkan partikel sekarang berada di $x$. Sesaat kemudian ia sama mungkin berada di $x+a$ atau $x-a$. Rata-rata kedua kuadrat yang mungkin adalah

$$
\frac{(x+a)^2+(x-a)^2}{2}=x^2+a^2.
$$

Suku $+2xa$ dan $-2xa$ saling meniadakan. Maka, setelah $j$ langkah dari titik asal, rata-rata kuadrat perpindahan adalah $ja^2$. Akar rata-rata kuadrat perpindahan, yang kita pakai sebagai ukuran lebar, adalah $a\sqrt j$. Sementara itu panjang seluruh lintasan dalam model satu dimensi ini adalah $ja$. Perbedaan antara akar dan pangkat satu itulah yang membuat jarak tempuh dapat tumbuh jauh lebih cepat daripada pelebaran kumpulan.

::: {.contoh}
**Contoh 3.19 · Seratus langkah lalu empat ratus langkah**

Dalam simulasi satu dimensi, setiap langkah panjangnya 2,00 µm dan memerlukan 1,00 ms. Bandingkan panjang lintasan dan lebar rms setelah 100 dan 400 langkah.

**Perkiraan.** Empat kali jumlah langkah memberi empat kali panjang lintasan. Karena arah dipilih secara acak, lebar kumpulan hanya akan meningkat dengan akar dari empat.

**Penyelesaian.** Sesudah 100 langkah, lintasan sepanjang $100(2{,}00)=200$ µm diselesaikan dalam 0,100 s. Lebar rms adalah $2{,}00\sqrt{100}=20{,}0$ µm. Sesudah 400 langkah, lintasan 800 µm diselesaikan dalam 0,400 s, sedangkan lebar rms baru mencapai $2{,}00\sqrt{400}=40{,}0$ µm.

**Memahami hasil.** Lebar 40,0 µm tidak berarti semua partikel berkumpul di dua titik berjarak 40,0 µm dari asal. Ada yang kembali ke dekat titik awal, ada pula yang berada jauh di luar jarak itu. Panjang langkah dan waktunya dipilih untuk simulasi. Keduanya tidak kita ambil dari data nitrogen.
:::

### Menetapkan skala waktu difusi

Jika satu langkah memerlukan waktu $\delta t$, dalam waktu $t$ ada $j=t/\delta t$ langkah. Maka $\langle(\Delta x)^2\rangle=(a^2/\delta t)t$. Dalam model langkah sederhana ini kita menamai $a^2/(2\delta t)$ sebagai koefisien difusi $D$. Untuk gerak acak sesungguhnya, panjang langkah bervariasi dan arah berturut-turut bisa saling berkaitan. Namun, sesudah cukup banyak tumbukan, arah gerak partikel tidak lagi berkaitan dengan arah awalnya. Sejak saat itu banyak sistem menunjukkan hubungan linear antara rata-rata kuadrat perpindahan dan waktu. Kemiringan yang terukur pada satu sumbu memberi $2D$.

::: {.inti}
**Pelebaran dari sumber sempit dalam medium seragam**

Dalam difusi biasa dengan $D$ tetap, tanpa aliran, jauh dari batas yang memengaruhi penyebaran, untuk satu arah berlaku

$$
\langle(\Delta x)^2\rangle=2Dt,\qquad
x_\mathrm{rms}=\sqrt{2Dt}. \qquad \text{(3.15)}
$$

Satuan $D$ adalah m² s⁻¹. Jika kita menghitung jarak lurus tiga dimensi dari titik asal, ketiga sumbu yang setara memberi $\langle|\Delta\mathbf r|^2\rangle=6Dt$. Pilihan faktor dua atau enam bergantung pada apa yang diukur. Untuk penyebaran sepanjang arah dari pintu menuju bangku, kita akan mengikuti satu koordinat.
:::

![Gambar 3.12 Sebaran posisi di sepanjang satu garis pada waktu t dan 4t dalam model difusi bebas. Tanpa aliran, pusat kedua kurva sama. Dengan aliran seragam, pusat bergeser seperti yang ditunjukkan garis putus-putus. Setiap kurva memiliki luas satu.](fig/sebar.png){width=100%}

Pada panel kanan, pusat bergerak dengan kecepatan aliran $u$. Dalam waktu $t$, pusat berpindah sejauh $ut$, sedangkan lebar rms **terhadap pusat yang bergerak** tetap $\sqrt{2Dt}$. Mengukur kuadrat jarak dari titik asal akan memasukkan kedua pengaruh itu. Untuk sumber awal di nol, hasilnya $(ut)^2+2Dt$. Jadi mengukur pelebaran dari titik yang keliru dapat membuat aliran tampak seperti difusi yang sangat cepat.

::: {.contoh}
**Contoh 3.20 · Menyeberangi satu sentimeter dan lima meter**

Untuk suatu pelacak model dalam udara, gunakan $D=1{,}06\times10^{-5}$ m² s⁻¹. Tentukan waktu agar lebar rms sepanjang satu sumbu mencapai 1,0 cm dan 5,0 m. Bandingkan dengan waktu yang diperlukan pusat kumpulan untuk berpindah 5,0 m dalam aliran seragam 0,10 m s⁻¹.

**Perkiraan.** Jarak kedua 500 kali jarak pertama. Jika pelebaran tumbuh seperti akar waktu, waktu difusi yang dibutuhkan berbanding $500^2$, atau 250 000 kali. Aliran yang menggeser udara sepuluh sentimeter per sekon membutuhkan puluhan sekon untuk lima meter.

**Penyelesaian.** Kuadratkan kedua ruas $L=\sqrt{2Dt}$ lalu bagi dengan $2D$. Hasil $L^2/(2D)$ bersatuan sekon karena satuan panjang kuadrat saling menghapus. Ubah 1,0 cm menjadi 0,010 m.

$$
\begin{aligned}
t_{1\,\mathrm{cm}}&=\frac{(0{,}010)^2}{2(1{,}06\times10^{-5})}\ \mathrm s\approx4{,}7\ \mathrm s,\\
t_{5\,\mathrm m}&=\frac{(5{,}0)^2}{2(1{,}06\times10^{-5})}\ \mathrm s
\approx1{,}18\times10^6\ \mathrm s.
\end{aligned}
$$

Nilai kedua kira-kira 14 hari. Untuk perpindahan pusat akibat aliran, cukup bagi panjang dengan kecepatan. Hasilnya $5{,}0/0{,}10=50$ s. Dalam 50 s itu, difusi molekuler sendiri memberi lebar rms sekitar $\sqrt{2(1{,}06\times10^{-5})(50)}=0{,}0326$ m atau 3,3 cm.

**Memahami hasil.** Empat belas hari adalah skala waktu untuk mencapai lebar tertentu jika medium dianggap tak berbatas dan tenang. Lima puluh sekon adalah waktu perjalanan pusat kumpulan dalam aliran seragam. Keduanya menjawab pertanyaan yang berbeda dari waktu pertama seseorang mencium parfum. Di ruangan nyata, dinding, arus konveksi, pusaran dan penguapan yang terus berlangsung dapat mengubah pola sejak awal.
:::

### Dari jejak individu ke perpindahan zat

Bayangkan sebuah bidang khayal yang memotong ruangan. Di sebelah kiri terdapat lebih banyak molekul X per liter daripada di sebelah kanan. Masing-masing molekul tetap bergerak acak. Jika peluang menyeberang sama untuk dua molekul yang berada pada jarak sama di kedua sisi, lebih banyak molekul akan menyeberang dari kiri karena tersedia lebih banyak calon penyeberang. Arus bersih ke kanan dapat timbul tanpa setiap molekul mengetahui letak daerah yang lebih encer.

Banyaknya zat yang melintasi satu satuan luas per satuan waktu disebut **fluks**. Untuk konsentrasi molar $c$ yang berubah perlahan sepanjang $x$, dalam medium diam, model difusi sederhana memberi hukum pertama Fick.

$$
J_x=-D\frac{dc}{dx}. \qquad \text{(3.16)}
$$

Turunan $dc/dx$ menyatakan kemiringan grafik konsentrasi terhadap posisi. Jika grafik lurus di antara dua titik, kita boleh memakai selisih konsentrasi dibagi jaraknya. Tanda minus menyatakan bahwa fluks difusi mengarah ke sisi berkonsentrasi lebih rendah. Dengan $c$ dalam mol m⁻³, gradiennya mempunyai satuan mol m⁻⁴. Setelah dikalikan dengan $D$, kita memperoleh mol m⁻² s⁻¹.

::: {.contoh}
**Contoh 3.21 · Berapa mol menyeberangi bidang**

Di dalam saluran diam, konsentrasi X turun linear dari 0,030 menjadi 0,010 mol m⁻³ sepanjang 0,050 m ke kanan. Jika $D=1{,}00\times10^{-5}$ m² s⁻¹, berapa mol bersih yang menyeberangi penampang 0,020 m² dalam 100 s? Anggap profil konsentrasinya dipertahankan.

**Perkiraan.** Konsentrasi di kanan lebih rendah. Kita mengharapkan hasil positif untuk arah ke kanan. Perubahan 0,020 dalam 0,050 m memberi gradien yang besarnya sedikit kurang dari setengah mol per meter pangkat empat.

**Penyelesaian.** Gradiennya $(0{,}010-0{,}030)/0{,}050=-0{,}40$ mol m⁻⁴. Persamaan (3.16) memberi $J_x=+4{,}0\times10^{-6}$ mol m⁻² s⁻¹. Mengalikan dengan luas dan waktu menghasilkan $8{,}0\times10^{-6}$ mol atau 8,0 µmol ke kanan.

**Memahami hasil.** Jumlah ini adalah selisih antara zat yang melintasi bidang ke kanan dan ke kiri. Ketika konsentrasi akhirnya seragam, fluks difusi bersih nol, tetapi pertukaran molekul ke kedua arah masih berlangsung. Jika medium mengalir, fluks akibat aliran sebesar $uc$ pada posisi tersebut juga perlu diperhitungkan.
:::

### Mengukur D dari awan yang sejak awal sudah lebar

Sumber pelacak sungguhan biasanya tidak setipis sebuah titik. Untuk melihat akibatnya, bayangkan lebar rms awal terhadap pusat sebesar 2,0 cm. Lima sekon kemudian lebarnya 3,0 cm. Jika kita menganggap semua partikel mulai tepat pada pusat, seluruh lebar 3,0 cm akan kita anggap hasil difusi selama lima sekon. Padahal sebagian lebar itu sudah ada ketika pencatat waktu mulai bekerja.

Kita dapat memakai alasan yang sama seperti saat menambahkan satu langkah acak. Jika posisi awal dan perpindahan acak berikutnya tidak saling memengaruhi, dengan perpindahan acak rata-rata nol, suku silang dalam kuadrat kembali hilang ketika dirata-ratakan. Maka kuadrat lebar akhir sama dengan kuadrat lebar awal ditambah $2D\Delta t$. Dalam ilustrasi ini pertambahannya $3{,}0^2-2{,}0^2=5{,}0$ cm². Membagi dengan dua kali lima sekon memberi $D=0{,}50$ cm² s⁻¹, setara dengan $5{,}0\times10^{-5}$ m² s⁻¹.

Memakai kuadrat selisih lebar akan memberi $(3{,}0-2{,}0)^2=1{,}0$ cm² dan menurunkan taksiran sebesar 80%. Jika tersedia beberapa potret, plot kuadrat lebar terhadap waktu. Kemiringan garis memeriksa nilai $2D$, sedangkan titik potong memberi petunjuk tentang lebar awal. Cara ini berlaku untuk satu kumpulan yang dilepaskan sekali. Botol parfum yang dibiarkan terbuka terus memasok molekul baru sehingga memerlukan model sumber yang berbeda.

::: {.otak}
**Otak-atik · Dua sensor yang tidak sepakat**

Dua sensor identik ditempatkan berdampingan. Pada satu percobaan ilustratif, konsentrasi yang dibaca keduanya pada detik ke-10, 20, 30 dan 40 berturut-turut adalah 0,2, 0,6, 1,4 dan 2,2 µmol m⁻³. Sensor pertama diprogram memberi tanda pada 0,5 µmol m⁻³, sensor kedua pada 2,0 µmol m⁻³. Bayangkan keduanya hanya memeriksa ambang setiap sepuluh sekon.

Tanda pertama muncul pada detik ke-20 dan tanda kedua pada detik ke-40. Kedua alat berada dalam udara yang sama. Jika kita membagi jarak yang sama dengan dua waktu itu, kita memperoleh dua kelajuan semu dengan rasio dua banding satu. Perbedaan ini seluruhnya berasal dari pilihan ambang. Hidung manusia pun memerlukan rangsangan yang cukup untuk mengenali suatu aroma. Waktu orang menoleh juga dapat menyertakan waktu yang diperlukan untuk menyadari dan menanggapi rangsangan itu.
:::

::: {.kuis}
**Kuis cepat 3.7** Jika jarak yang dipilih menjadi tiga kali semula, bagaimana skala waktu mencapai lebar rms itu berubah pada difusi bebas? Bagaimana waktu perjalanan pusat kumpulan berubah pada kecepatan aliran tetap?
:::
