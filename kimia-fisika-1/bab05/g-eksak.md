## 5.7 Dua lintasan dan diferensial eksak

Dari 5.4 kita sudah tahu bahwa kerja berubah ketika urutan beban diubah. Namun semua perbandingan utama kita sejauh ini berawal dan berakhir pada suhu 300 K. Bisa saja timbul dugaan bahwa jumlah $q+w$ selalu sama hanya karena kedua suhu itu kebetulan sama. Mari kita ubah suhu akhirnya dan buat dua lintasan yang bisa kita jalani kembali dalam arah sebaliknya.

Kali ini kita naikkan tekanan dan volume satu mol gas ideal monoatomik. Dari keadaan 1 dengan tekanan 1,00 bar dan volume 10,0 L, kita hendak mencapai keadaan 2 dengan tekanan 2,00 bar dan volume 20,0 L. Kedua besaran bertambah dua kali lipat. Karena $T=pV/(nR)$, suhu akhir menjadi empat kali suhu awal. Kita anggap gas tetap berada dalam satu fase dan model ideal berlaku di seluruh lintasan.

Mulailah dari titik 1 di Gambar 5.11. Jika kita kunci piston lalu memanaskan gas, titik bergerak ke atas pada volume tetap. Setelah tekanan mencapai 2,00 bar, kita atur beban agar seimbang, kemudian biarkan piston naik perlahan sambil terus memberikan kalor. Itulah lintasan A. Pada lintasan B kita membalik urutan kedua tindakan tadi. Kita bahkan dapat mengubah beban sedikit demi sedikit sambil memanaskan gas sehingga tekanan bertambah lurus terhadap volume, mengikuti C.

![Gambar 5.11 Tiga lintasan kuasistatik tanpa gesekan. Pada A pemuaian terjadi di 2 bar, pada B di 1 bar, dan pada C tekanan naik berangsur. Arsiran menunjukkan selisih luas A dan B.](fig/jalur.png)

Ketiga lintasan dapat kita bayangkan dilalui reversibel dengan memakai deretan sumber kalor yang suhunya menyesuaikan suhu gas melalui selisih yang sangat kecil. Di sinilah letak perbedaan penting dengan percobaan satu bak di 5.4. Kita sekarang bebas memilih suhu di tengah perjalanan. Pengetahuan bahwa suatu lintasan reversibel saja belum menentukan kerja yang dilakukannya.

::: {.contoh}
**Contoh 5.17 · Satu perubahan energi dalam, tiga nilai kalor**

Tentukan $\Delta U$, $w$, dan $q$ untuk ketiga lintasan. Gunakan $C_{V,\mathrm m}=\tfrac32 R$ untuk gas ideal monoatomik. Dasar molekulnya akan kita lihat di 5.9.

**Perkiraan.** Energi dalam meningkat karena suhu naik. Gas juga melakukan kerja pada ketiga lintasan. Lintasan A mengangkat beban terberat, sehingga membutuhkan masukan kalor terbesar.

**Rencana.** Kita gunakan dua titik ujung untuk menghitung perubahan energi dalam satu kali saja. Setelah itu kita baca tiga luas dari grafik, lalu tentukan masing-masing kalor dari neracanya.

**Penyelesaian.** Persamaan (5.11) memberi $\Delta U=\tfrac32nR(T_2-T_1)$. Perkalian $nRT$ di setiap ujung dapat langsung diganti dengan $pV$. Dengan 100 J untuk setiap liter bar, kita peroleh

$$
\Delta U=\tfrac32(2{,}00\times20{,}0-1{,}00\times10{,}0)\ \mathrm{L\,bar}
=4\,500\ \mathrm J.
$$

Bagian vertikal di A dan B tidak menyumbang kerja. Selama pemuaian 10 L, tekanan rata-rata terhadap volume berturut-turut 2,00 bar di A, 1,00 bar di B, dan 1,50 bar di C. Kita kalikan dengan perubahan volume, beri tanda kerja, lalu hitung $q=\Delta U-w$.

| Lintasan | $w$ | $q$ | $q+w$ |
|---|---:|---:|---:|
| A | −2 000 J | +6 500 J | +4 500 J |
| B | −1 000 J | +5 500 J | +4 500 J |
| C | −1 500 J | +6 000 J | +4 500 J |

**Memahami hasil.** Arsiran di antara A dan B luasnya 1 bar kali 10 L, setara dengan 1 000 J. Selisih ini muncul dua kali di tabel, sekali dengan tanda negatif pada kerja dan sekali dengan tanda positif pada kalor. Itulah sebabnya selisih itu lenyap saat kedua kolom dijumlahkan.
:::

### Kembali ke tempat semula

Ikuti A dari 1 ke 2, lalu kembali melalui B dalam arah terbalik. Pada jalan pulang, pemampatan terjadi di tekanan rendah sehingga kerja masuk hanya 1 000 J. Untuk memulihkan keadaan awal, gas juga menyerahkan kalor 5 500 J. Selama satu putaran, gas menerima kalor bersih 1 000 J dan memberikan kerja bersih 1 000 J. Kini kita memiliki satu contoh nyata dalam hitungan bahwa kembali ke keadaan awal dapat disertai perpindahan energi bersih melalui masing-masing cara.

Cara menghilangkan jejak perjalanan ini sangat sederhana untuk fungsi keadaan. Misalkan kita menyisipkan satu keadaan antara dengan energi $U_a$. Bila kita menjumlahkan dua perubahan kecil atau besar, nilai di tengah muncul dengan dua tanda yang berlawanan.

$$
(U_a-U_1)+(U_2-U_a)=U_2-U_1.
$$

Sisipkan sebanyak apa pun titik baru dan semua nilai di tengah tetap akan saling menghapus. Jika jalan berakhir di titik awal, hasilnya nol. Itulah makna dari penulisan berikut, dengan lingkaran kecil pada integral menandai satu putaran lengkap.

$$
\int_1^2 dU=U_2-U_1,\qquad \oint dU=0. \qquad \text{(5.13)}
$$

Kita menyebut $dU$ **diferensial eksak**. Untuk kerja dan kalor pada satu langkah kecil kita gunakan tanda $\delta w$ dan $\delta q$ agar kita ingat bahwa kita sedang menjumlahkan perpindahan sepanjang perjalanan. Kita tidak mempunyai dua angka kerja milik keadaan 1 dan 2 yang bisa dikurangkan. Hukum pertama untuk satu langkah kecil berbunyi $dU=\delta q+\delta w$. Dua besaran yang masing-masing bergantung pada lintasan dapat memiliki jumlah yang eksak.

::: {.dalam}
**Lebih dalam · Mengapa dua turunan silang dapat menguji keeksakan**

Bayangkan kita mencatat perubahan suatu besaran dalam dua arah, ke kanan sepanjang $x$ dan ke atas sepanjang $y$. Untuk langkah kecil, catatan itu berbentuk $M(x,y)\,dx+N(x,y)\,dy$. Pada langkah mendatar $dy=0$, jadi hanya $M$ yang menentukan tambahan per satuan panjang. Pada langkah vertikal peran itu diambil oleh $N$.

Coba capai sudut seberang sebuah persegi panjang kecil lewat sisi bawah lalu sisi kanan. Bandingkan dengan lewat kiri lalu atas. Sisi kanan berada sedikit lebih jauh ke kanan dari sisi kiri, sehingga tambahan vertikal pada sisi kanan berbeda kira-kira sebesar $(\partial N/\partial x)\,dx\,dy$ dari sisi kiri. Dengan cara yang sama, tambahan mendatar di atas berbeda sebesar $(\partial M/\partial y)\,dy\,dx$ dari yang di bawah.

Jika kedua jalan selalu memberi jumlah sama, kedua tambahan itu harus seimbang. Untuk koefisien dengan turunan pertama kontinu di daerah terbuka yang dapat kita susutkan tanpa mengitari lubang, syarat berikut juga cukup untuk menjamin keeksakan.

$$
\left(\frac{\partial M}{\partial y}\right)_x
=\left(\frac{\partial N}{\partial x}\right)_y. \qquad \text{(5.14)}
$$

Tanda $\partial$ meminta kita mengubah satu peubah sementara yang lain ditahan tetap. Jika $M$ dan $N$ benar-benar berasal dari fungsi $F$, masing-masing adalah kemiringan $F$ dalam arah $x$ dan $y$. Menjumlahkan kedua kontribusi memberi diferensial total $dF$. Pada daerah berlubang, putaran yang mengelilingi lubang perlu diuji tersendiri.
:::

::: {.contoh}
**Contoh 5.18 · Merekonstruksi besaran yang diukur**

Dalam latihan matematika dengan $x$ dan $y$ tanpa satuan, sebuah alat memberikan tambahan $2xy\,dx+x^2\,dy$. Apakah kita dapat menggantikan seluruh catatan dengan selisih dua pembacaan sebuah fungsi?

**Perkiraan.** Faktor $2x$ pada suku pertama mengingatkan kita pada turunan $x^2$ yang muncul di suku kedua. Dugaan yang patut diuji adalah bahwa kedua bagian berasal dari satu hasil kali.

**Penyelesaian.** Koefisien langkah mendatar adalah $M=2xy$. Bila $y$ diubah dengan $x$ tetap, kemiringannya $2x$. Koefisien langkah vertikal $N=x^2$ juga berubah dengan kemiringan $2x$ terhadap $x$. Uji silang cocok di seluruh bidang.

Kita dapat menemukan fungsinya langsung. Saat $y$ tetap, turunan $x^2y$ terhadap $x$ menghasilkan $2xy$. Kita masih boleh menambahkan fungsi $g(y)$ karena bagian itu tidak berubah saat hanya $x$ yang bergerak. Turunan terhadap $y$ lalu menjadi $x^2+g'(y)$. Agar sesuai dengan catatan kedua, $g'(y)$ harus nol. Jadi $F=x^2y$ ditambah sembarang tetapan.

**Memahami hasil.** Dari $(1,1)$ ke $(2,3)$, perubahan $F$ adalah $12-1=11$. Berjalan mendatar dahulu menambah 3, lalu naik menambah 8. Berjalan naik dahulu menambah 2, lalu ke kanan menambah 9. Kedua penjumlahan memberi 11 meski tiap bagiannya berbeda.
:::

Sekarang lihat kerja reversibel gas ideal dalam peubah $T$ dan $V$. Koefisien $dT$ dalam $\delta w_\mathrm{rev}=-nRT\,dV/V$ adalah nol. Mengubah volume tidak akan mengubah koefisien nol itu. Sebaliknya, mengubah suhu mengubah koefisien $dV$ dengan laju $-nR/V$. Keduanya tidak sama. Hasil uji matematika ini sejalan dengan luas yang berbeda pada Gambar 5.11.

Ada alasan mengapa pada satu isoterm saja kerja reversibel tadi tampak ditentukan oleh dua volume. Dengan menentukan suhu sepanjang perjalanan, kita sudah memilih satu kurva dari sekian banyak kemungkinan. Kebebasan untuk mengambil jalan lain sudah kita hilangkan sejak awal.

::: {.kuis}
**Kuis cepat 5.7** Gas bergerak dari 1 ke 2 melalui C pada Gambar 5.11, lalu kembali melalui kebalikan A. Tentukan tanda dan besar kerja bersih pada gas, kalor bersih yang diterimanya, serta perubahan energi dalamnya.
:::
