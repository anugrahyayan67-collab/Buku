## 3.2 Dari kunjungan berulang ke tekanan gas

Segera sesudah pantulan, molekul pada Gambar 3.1 sedang menjauhi dinding kanan. Agar bisa memberi dorongan berikutnya pada dinding itu, ia harus berbalik ke kanan lagi. Untuk sementara, biarkan ia sendirian dalam kotak. Dinding di seberang akan membalik komponen mendatarnya. Dinding atas dan bawah, kalau tersentuh, hanya membalik komponen vertikal. Dengan memisahkan gerak menurut arahnya, kita dapat menghitung waktu kembali tanpa perlu menebak berapa kali molekul menyentuh lantai atau langit-langit kotak.

Pada gambar berikut, tandai dua titik yang diberi huruf A dan C. Keduanya berada di dinding kanan. Dalam perjalanan dari A ke B, molekul menempuh jarak mendatar satu kali panjang kotak. Dari B ke C jarak mendatarnya satu kali panjang kotak lagi. Panjang lintasan miring bisa lebih besar, tetapi untuk menempuh jarak mendatar kita juga hanya memakai besar komponen kecepatan mendatar.

![Gambar 3.3 Dua kunjungan ke dinding kanan pada A dan C dipisahkan oleh satu pantulan di B. Grafik kecil memperlihatkan posisi mendatar selama perjalanan. Selang dari A ke B hanya setengah periode kunjungan.](fig/kembali.png){width=99%}

Jika jarak antardinding adalah $L$, total jarak sepanjang arah $x$ selama satu perjalanan pulang-pergi adalah $2L$. Dengan besar komponen kecepatan $|v_x|$ tetap, waktu yang diperlukan sama dengan jarak tadi dibagi komponen kelajuan tersebut. Membagi meter dengan meter per sekon memberi sekon. Kebalikan waktu ini memberi banyaknya kunjungan ke dinding kanan per sekon.

$$
\Delta t_\mathrm{kembali}=\frac{2L}{|v_x|},\qquad
\nu_\mathrm{kanan}=\frac{|v_x|}{2L}. \qquad \text{(3.2)}
$$

Kali ini $\Delta t_\mathrm{kembali}$ mencakup seluruh perjalanan antarkunjungan. Selang kontak dengan dinding hanyalah sebagian sangat kecil dari waktu itu. Jika $v_x=0$, molekul dalam model ini bergerak sejajar dinding dan tidak pernah sampai ke sana. Frekuensi kunjungannya nol.

::: {.contoh}
**Contoh 3.4 · Mengapa komponen kecepatan muncul dua kali**

Masukkan partikel Contoh 3.1 ke dalam kotak dengan jarak antardinding 0,150 m. Ambil $|v_x|=300$ m s⁻¹. Tentukan frekuensi kedatangan dan gaya rata-rata pada dinding kanan. Bandingkan dengan partikel yang komponen mendatarnya dua kali lebih besar.

**Perkiraan.** Dalam satu sekon partikel pertama menempuh 300 m sepanjang arah mendatar. Setiap perjalanan pulang-pergi hanya memerlukan 0,300 m. Berarti ada sekitar seribu perjalanan setiap kali menempuh 300 m.

**Penyelesaian.** Frekuensinya $300/(2\times0{,}150)=1{,}00\times10^3$ s⁻¹. Setiap kunjungan memberi dinding impuls $3{,}00\times10^{-23}$ N s. Hasil kali impuls per kunjungan dan banyaknya kunjungan per sekon memberi gaya rata-rata $3{,}00\times10^{-20}$ N.

Pada 600 m s⁻¹, setiap kunjungan memberi $6{,}00\times10^{-23}$ N s dan ada $2{,}00\times10^3$ kunjungan per sekon. Gaya rata-ratanya menjadi $1{,}20\times10^{-19}$ N.

**Memahami hasil.** Dinding menerima dua kali impuls setiap kali disentuh dan disentuh dua kali lebih sering. Dua pengaruh itu berpadu menjadi faktor empat. Jika kita menghitung hanya perubahan momentum per pantulan, kita akan kehilangan separuh penjelasan tentang asal kuadrat kecepatan.
:::

Sekarang kita dapat merangkum hitungan untuk satu partikel bermassa $m$. Dua faktor dua pada pembilang dan penyebut memiliki asal berlainan. Satu berasal dari pembalikan arah, satu lagi dari jarak pulang-pergi.

$$
\overline F_\mathrm{kanan}=(2m|v_x|)\frac{|v_x|}{2L}
=\frac{mv_x^2}{L}. \qquad \text{(3.3)}
$$

Pembilang memiliki satuan kg m² s⁻². Membaginya dengan panjang menghasilkan kg m s⁻², yaitu newton. Kita masih memerlukan luas untuk sampai ke satuan pascal.

### Mengubah panjang dan luas secara terpisah

Bayangkan dua cara memperkecil volume kotak menjadi separuh. Dalam cara pertama, kita mendekatkan dinding kiri ke dinding kanan. Dalam cara kedua, kita menurunkan langit-langit sehingga luas dinding kanan berkurang. Keduanya memberi tekanan akhir yang sama untuk gas ideal dengan jumlah partikel dan suhu yang sama, padahal jalan menuju hasil itu berbeda.

::: {.contoh}
**Contoh 3.5 · Dinding yang lebih sering ditumbuk dan dinding yang lebih kecil**

Dinding kanan sebuah kotak menerima gaya rata-rata 12,0 N pada luas 0,0200 m². Bandingkan tekanan awal dengan dua keadaan akhir tadi pada keadaan setimbang. Gunakan model partikel bebas dengan sebaran kecepatan yang sama pada ketiga keadaan.

**Perkiraan.** Pada kotak yang lebih pendek, molekul lebih sering kembali. Pada kotak yang lebih rendah, gaya akan dibagi dengan luas yang lebih kecil. Kedua perubahan seharusnya menaikkan tekanan.

**Penyelesaian.** Tekanan awal adalah $12{,}0/0{,}0200=600$ N m⁻² atau 600 Pa. Jika $L$ tinggal separuh, menurut (3.3) gaya menjadi 24,0 N, sedangkan luasnya tetap. Jika hanya tinggi yang tinggal separuh, jarak pulang-pergi mendatar tetap sehingga gaya masih 12,0 N.

| Kotak | Gaya rata-rata (N) | Luas dinding (m²) | Tekanan (Pa) |
|---|---:|---:|---:|
| Mula-mula | 12,0 | 0,0200 | 600 |
| Lebih pendek | 24,0 | 0,0200 | 1 200 |
| Lebih rendah | 12,0 | 0,0100 | 1 200 |

**Memahami hasil.** Jika hanya diberi angka 1 200 Pa, kita tidak bisa menebak dinding mana yang dipindah. Jika pengukur gaya di belakang dinding kanan juga dibaca, kedua keadaan dapat dibedakan. Di sini kita membandingkan keadaan sesudah suhu pulih. Selama pemampatan berlangsung, piston yang bergerak dapat mengubah kelajuan molekul.
:::

### Dari satu partikel ke seluruh isi kotak

Kini masukkan $N$ partikel sejenis. Kita mengambil rata-rata atas seluruh partikel pada satu keadaan gas. Tanda kurung sudut pada $\langle v_x^2\rangle$ berarti setiap komponen mendatar dikuadratkan **sebelum** semua hasilnya dirata-ratakan. Jika dua partikel memiliki komponen $+300$ dan $-300$ m s⁻¹, rata-rata komponennya nol. Rata-rata kuadratnya justru 90 000 m² s⁻². Tidak ada aliran bersih dalam contoh dua partikel ini, namun kedua partikel masih dapat menumbuk dinding.

Menjumlahkan gaya pada (3.3) berarti menjumlahkan $N$ nilai kuadrat tersebut. Jumlahnya sama dengan banyaknya partikel dikalikan nilai rata-rata. Setelah dibagi luas dinding $A$, hasil kali $AL$ di penyebut adalah volume kotak.

$$
p_x=\frac{m}{AL}\sum_{i=1}^{N}v_{x,i}^{\,2}
=\frac NV m\langle v_x^2\rangle . \qquad \text{(3.4)}
$$

Indeks $x$ mengingatkan kita bahwa yang baru dihitung adalah tekanan normal pada dinding yang tegak lurus arah $x$. Di dalam gas setimbang yang diam secara keseluruhan dan tidak memiliki arah istimewa, memutar kotak tidak mengubah statistik geraknya. Sifat ini disebut **isotropi**. Rata-rata kuadrat komponen kecepatan pada ketiga sumbu pun sama besar.

Karena $v^2=v_x^2+v_y^2+v_z^2$, kita memperoleh tiga suku sama besar setelah mengambil rata-rata. Masing-masing menyumbang sepertiga dari $\langle v^2\rangle$. Sepertiga muncul dari tiga arah ruang yang setara secara statistik. Untuk satu partikel pada satu saat, penyumbang terbesar bisa saja satu komponen saja.

::: {.inti}
**Tekanan gas ideal dari gerak partikel**

Untuk gas ideal klasik sejenis dalam kesetimbangan, dengan kecepatan diukur relatif terhadap gerak rata-rata gas,

$$
pV=\tfrac13 Nm\langle v^2\rangle . \qquad \text{(3.5)}
$$

Hasil kali $Nm$ adalah massa seluruh gas. Jika dibagi volume, hasilnya massa jenis $\rho$. Bentuk $p=\rho\langle v^2\rangle/3$ memungkinkan kita menggunakan hasil penimbangan tanpa menghitung satu per satu molekul.
:::

::: {.contoh}
**Contoh 3.6 · Menguji apakah ketiga arah setara**

Sebuah simulasi gas bermassa jenis 1,20 kg m⁻³ memberikan rata-rata kuadrat komponen pada tiga sumbu sebesar 120 000, 75 000 dan 45 000 m² s⁻². Berapa tekanan normal pada tiap pasangan dinding? Anggap gas seragam, tanpa aliran rata-rata, dan model partikel bebas berlaku.

**Perkiraan.** Dinding tegak lurus $x$ akan menerima tekanan terbesar karena partikel memiliki rata-rata kuadrat komponen terbesar pada arah itu. Ketiga angka yang tidak sama membuat kita perlu mempertahankan arah dalam perhitungan.

**Penyelesaian.** Gunakan (3.4) dengan $Nm/V=\rho$. Perkalian kg m⁻³ dengan m² s⁻² menghasilkan pascal. Kita memperoleh $p_x=144$ kPa, $p_y=90$ kPa dan $p_z=54$ kPa. Jika ketiganya dirata-ratakan, hasilnya 96 kPa.

**Memahami hasil.** Memasukkan jumlah ketiga kuadrat ke bentuk sepertiga memberi angka 96 kPa yang sama. Angka tersebut tidak cocok dengan satu pun bacaan dinding saat ini. Jika tumbukan kemudian meratakan energi ke tiga arah tanpa mengubah energi translasi total atau volume, ketiganya akan mendekati 96 kPa. Pengamatan awal tadi menggambarkan keadaan yang belum isotropik.
:::

::: {.dalam}
**Lebih dalam · Ketika molekul berbelok sebelum kembali**

Di dalam gas biasa, sebuah molekul mungkin menumbuk banyak tetangga sebelum mencapai dinding seberang. Mengapa hasil yang kita peroleh dengan mengikuti perjalanan lurus masih dapat dipakai? Kali ini kita berdiri di dekat dinding dan menghitung siapa yang akan tiba dalam selang pendek $\delta t$.

Pilih sekelompok kecil partikel yang besar komponen mendatarnya hampir sama, sebut $u$. Jika rapat jumlah kelompok itu $C_u$ partikel per meter kubik dan arah kiri serta kanan sama mungkin, separuhnya bergerak ke kanan. Dalam selang yang begitu pendek sehingga peluang tumbukan tambahan dapat diabaikan, hanya partikel dalam lapisan setebal $u\,\delta t$ di depan dinding yang sempat tiba. Banyaknya yang tiba kira-kira $(C_u/2)Au\,\delta t$.

Setiap partikel memberi impuls $2mu$. Kalikan kedua besaran lalu bagi dengan $A\,\delta t$. Sumbangan tekanan kelompok ini adalah $C_u m u^2$. Menjumlahkan semua kelompok menghasilkan persamaan (3.4). Kita tidak perlu menuntut molekul tertentu kembali tepat waktu. Yang diperlukan adalah sebaran partikel dan kecepatan di dekat dinding. Pada gas rapat, interaksi dan ukuran molekul membuat hubungan dengan rapat jumlah di bagian dalam gas perlu diperiksa lagi.
:::

### Dua jenis molekul di depan satu dinding

Sekarang bayangkan sebagian partikel diberi tanda A dan sisanya B. Dinding yang sama menerima impuls dari keduanya. Jika massanya tidak sama, kita belum boleh mengeluarkan satu nilai $m$ dari seluruh penjumlahan. Lebih mudah menghitung kedua sumbangan secara terpisah. Untuk dua kelompok isotropik dalam volume yang sama, ungkapan tekanannya menjadi

$$
p=\frac{N_\mathrm A^{*}m_\mathrm A\langle v_\mathrm A^2\rangle}{3V}
+\frac{N_\mathrm B^{*}m_\mathrm B\langle v_\mathrm B^2\rangle}{3V}.
$$

Tanda bintang pada $N_\mathrm A^{*}$ dan $N_\mathrm B^{*}$ menandai jumlah partikel masing-masing kelompok agar tidak tertukar dengan tetapan Avogadro. Kita dapat membaca dua suku itu sebagai kontribusi tekanan dari dua jenis gas. Jika tidak ada interaksi yang berarti dan kedua kelompok bersuhu sama, masing-masing menyumbang tekanan seperti ketika sendirian dalam volume itu. Kita menemukan kembali hukum Dalton melalui cara dinding menerima momentum.

Perhatikan satu hal yang belum ditentukan oleh mekanika tadi. Jika massa A lebih kecil, kita masih belum tahu seberapa besar rata-rata kuadrat kelajuannya dibandingkan dengan B. Untuk menjawabnya kita memerlukan satu jembatan lagi antara keadaan kumpulan dan gerak anggotanya, yaitu suhu.

::: {.kuis}
**Kuis cepat 3.2** Dalam kotak satu partikel, jarak antardinding mendatar menjadi separuh dan besar komponen kecepatan mendatar juga menjadi separuh. Bagaimana perubahan impuls setiap kali mengenai dinding kanan, frekuensi kunjungan dan gaya rata-ratanya?
:::
