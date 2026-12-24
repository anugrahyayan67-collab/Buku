## 5.3 Konvensi tanda untuk kalor dan kerja

Dua orang mengamati percobaan yang sama. Yang satu mengikuti anak timbangan dengan penggaris dan melaporkan bahwa beban memperoleh energi 40 J. Yang lain mengamati gas dan menulis angka −40 J di kolom kerja. Untuk mencocokkan kedua catatan itu, letakkan ujung pensil di permukaan piston, lalu tarik satu panah dari gas menuju beban. Di pangkal panah ada yang menyerahkan energi, di ujungnya ada yang menerima.

Kita pilih gas sebagai sistem. Dalam konvensi yang digunakan di buku ini, setiap perpindahan energi **masuk** ke sistem kita catat positif, dan setiap perpindahan **keluar** kita catat negatif. Huruf $w$ menyatakan kerja yang diterima sistem secara aljabar. Bila gas mengangkat beban, nilai $w$ untuk gas negatif.

Ada panah kedua yang perlu kita gambar. Selama pengangkatan, dinding yang bersentuhan dengan air hangat dapat menyalurkan energi ke gas. Perpindahan energi yang didorong oleh perbedaan suhu kita sebut **kalor** dan kita beri lambang $q$. Arah panah ini dapat berlawanan dengan panah kerja, bahkan ketika keduanya melintasi batas sistem pada saat yang sama.

![Gambar 5.4 Sketsa neraca gas. Ikuti arah kedua panah terhadap batas putus-putus. Panjang panah tidak menyatakan besarnya energi.](fig/tanda.png)

Dari sisi gas, mudah melihat mengapa kita harus memberi kedua panah tanda sendiri-sendiri. Tumbukan molekul gas dapat menggerakkan permukaan piston ke atas secara serempak. Pada saat yang sama, gerak termal atom-atom dinding yang lebih hangat dapat menambah energi molekul gas melalui tumbukan yang arahnya beragam. Sesudah molekul gas saling bertumbukan berkali-kali, kita tidak dapat menunjuk molekul tertentu dan mengatakan bahwa sebagian energinya masih berupa kalor. Untuk mengenali cara energi berpindah, kita perlu mengetahui apa yang berlangsung di batas.

::: {.inti}
**Tanda mengikuti sistem yang dipilih.** Dengan gas sebagai sistem, pemuaian melawan beban memberi $w<0$ dan pemampatan oleh beban memberi $w>0$. Kalor yang diterima gas memberi $q>0$, sedangkan kalor yang dilepas gas memberi $q<0$.
:::

Kita dapat memuat kedua arah gerak piston dalam satu persamaan. Pada pemuaian $\Delta V=V_2-V_1$ positif, sedangkan kerja yang diterima gas harus negatif. Pada pemampatan, volume berkurang dan gas menerima energi, sehingga kedua tanda berbalik. Karena itu, untuk tekanan luar tetap dan satu langkah lengkap seperti di 5.2, kita tulis

$$
w_\mathrm{volume}=-p_\mathrm{luar}(V_2-V_1). \qquad \text{(5.3)}
$$

Sering kali volume dibaca dalam liter dan tekanan dalam bar. Periksa konversinya sekali dengan satuan dasar agar kita dapat menggunakannya sepanjang bab.

$$
1\ \mathrm{L\,bar}=(10^{-3}\ \mathrm{m^3})(10^5\ \mathrm{N\,m^{-2}})=100\ \mathrm J.
$$

::: {.contoh}
**Contoh 5.5 · Membaca dua laporan tentang satu pengangkatan**

Gas menerima kalor 15 J dan melakukan kerja 40 J. Gas dalam keadaan diam di awal dan akhir, dengan perubahan ketinggian yang dapat diabaikan. Berapa perubahan energi dalam gas jika tidak ada perpindahan energi lain?

**Perkiraan.** Energi yang keluar lebih besar daripada yang masuk. Gas harus melepaskan sebagian energi yang semula ada di dalamnya.

**Penyelesaian.** Dari Gambar 5.4, panah masuk memberi $q=+15$ J, dan panah keluar memberi $w=-40$ J. Dari 40 J yang diterima beban, hanya 15 J yang diimbangi oleh kalor masuk. Selisihnya 25 J diambil dari energi dalam gas, sehingga $\Delta U=-25$ J.

Rekan yang melaporkan kerja **oleh** gas sebagai $W$ positif akan menulis $W=+40$ J dan $Q=+15$ J. Dengan pilihan itu, ia harus mengurangkan kerja keluar dari kalor masuk.

$$
Q-W=15\ \mathrm J-40\ \mathrm J=-25\ \mathrm J=q+w.
$$

**Memahami hasil.** Kedua laporan meramalkan penurunan yang sama. Jika kita mengubah $W$ menjadi $w=-W$, kita juga perlu mengubah operasi pengurangannya. Memakai $Q-w$ dengan angka dari dua konvensi berbeda akan menghasilkan kenaikan 55 J yang tak dapat dijelaskan oleh kedua panah.
:::

### Menemukan batas bergerak di dalam reaksi kimia

Sebuah reaksi dapat menggerakkan piston walaupun sejak awal kita tidak memasukkan gas ke dalam silinder. Ikuti saja semua atom yang semula menjadi bagian dari pereaksi. Jika sebagian atom itu membentuk gas, ruang yang harus kita sediakan bagi produk bisa jauh lebih besar daripada ruang semula.

Bayangkan sebuah bejana tertutup dengan piston yang bebas bergerak menahan tekanan luar tetap. Bila keadaan sebelum dan sesudah reaksi sama suhunya, gas bersifat ideal, dan tekanan gas di kedua ujung sama dengan tekanan luar, kita dapat mengurangkan dua volume gas dari persamaan keadaan. Untuk perubahan jumlah gas $\Delta n_\mathrm{gas}$, hasilnya $p_\mathrm{luar}\Delta V_\mathrm{gas}=\Delta n_\mathrm{gas}RT$. Jika perubahan volume padatan dan cairan kecil dibanding perubahan volume gas, Persamaan (5.3) menjadi

$$
w_\mathrm{volume}\simeq-\Delta n_\mathrm{gas}RT. \qquad \text{(5.4)}
$$

Hasil ini berguna karena persamaan reaksi memberi kita perubahan jumlah mol gas secara langsung. Koefisien setiap zat harus dibaca bersama keterangan fasenya. Sebagai contoh, satu mol air cair yang dihasilkan reaksi tidak menambah satu mol gas di atas cairan.

::: {.contoh}
**Contoh 5.6 · Seng dan asam dalam silinder berpiston**

Dalam model percobaan, 5,00 g seng bereaksi habis dengan asam klorida berlebih. Piston menahan tekanan 1,00 bar dan suhu awal serta akhir 298,15 K. Anggap seluruh hidrogen masuk ke ruang gas. Abaikan perubahan jumlah uap air dan perubahan volume larutan serta padatan. Tentukan kerja volume sistem yang mencakup semua pereaksi dan produk.

**Perkiraan.** Pada suhu ini satu mol gas ideal memerlukan sekitar 25 L pada 1 bar. Dengan massa molar seng 65,38 g mol⁻¹, kita memakai kurang dari sepersepuluh mol seng. Jika setiap mol seng menghasilkan satu mol gas, kerja keluar seharusnya kurang dari 250 J.

**Penyelesaian.** Kita baca perbandingan mol dari reaksi

$$
\mathrm{Zn(s)+2HCl(aq)\longrightarrow ZnCl_2(aq)+H_2(g)}.
$$

Hanya hidrogen yang menambah jumlah mol gas. Kenaikannya adalah $5{,}00\ \mathrm g/(65{,}38\ \mathrm{g\,mol^{-1}})=0{,}07648$ mol. Karena $R$ dalam joule per mol per kelvin, perkalian berikut sudah menghasilkan joule.

$$
w_\mathrm{volume}\simeq-(0{,}07648\ \mathrm{mol})(8{,}314\ \mathrm{J\,mol^{-1}K^{-1}})(298{,}15\ \mathrm K)=-190\ \mathrm J.
$$

**Memahami hasil.** Kita dapat memeriksa besarnya dari ruang tambahan sekitar 1,90 L. Pada tekanan dua kali lebih tinggi, tambahan volume ideal tinggal separuh, sehingga hasil kali tekanan dengan tambahan volume tetap sama. Kesimpulan ini memerlukan jumlah hidrogen di fase gas tetap sama. Bila makin banyak hidrogen larut, kita harus mengukur kembali jumlah gasnya.
:::

::: {.awas}
**Bejana tertutup masih dapat berubah volume.** Pada Contoh 5.6 tidak ada atom yang keluar, namun piston bergerak. Kalau piston dikunci, hidrogen tetap dapat terbentuk dan tekanan dapat naik. Karena batas luar sistem kini diam, kerja volumenya nol. Gunakan perubahan volume batas yang benar-benar bergerak sebelum mencoba menghitung kerja dari koefisien reaksi.
:::

::: {.contoh}
**Contoh 5.7 · Tanda pada dua bagian alat listrik**

Sebuah baterai di luar bejana memasok energi 60 J ke hambatan listrik yang tercelup di air. Pada akhir pengamatan hambatan sudah kembali ke suhu semula dan semua energi yang diterimanya telah sampai ke air. Bejana kaku dan terisolasi dari udara. Bagaimana kita mencatat perpindahan itu jika sistemnya air saja, lalu jika sistemnya air bersama hambatan?

**Penyelesaian.** Di batas air, kita menjumpai permukaan hambatan yang lebih panas daripada air di sekitarnya. Air menerima $q=+60$ J. Sekarang geser batas sampai hambatan masuk ke dalam sistem. Batas baru memotong kedua kawat. Muatan bergerak melewati beda potensial sehingga energi masuk sebagai kerja listrik $w_\mathrm{listrik}=+60$ J. Perpindahan dari hambatan ke air terjadi sepenuhnya di dalam batas baru.

**Memahami hasil.** Sepasang angka 60 J ini menggambarkan perjalanan energi yang sama pada dua tempat berbeda. Jika kita menjumlahkannya untuk sistem gabungan, kita akan menghitung energi baterai dua kali. Cara ini akan berguna saat kita mengalibrasi alat di 5.5.
:::

::: {.kuis}
**Kuis cepat 5.3** Selama pendinginan, lingkungan memampatkan gas dengan melakukan kerja 35 J. Gas menyerahkan 50 J kepada air pendingin. Tentukan $q$, $w$, dan $W$ untuk gas. Bagaimana tanda kalor jika sistem yang diamati hanya air pendingin?
:::
