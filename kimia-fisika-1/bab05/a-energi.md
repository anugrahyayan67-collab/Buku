# Bab 5 Energi, kalor, dan kerja

Di foto pertama, tepi bawah piston tepat di garis 10 L. Di foto kedua, piston sudah naik sampai ke garis 20 L. Di samping silinder tampak termometer yang sama, dan kalau kita perbesar kedua foto itu, kita bisa membaca angka 300 K pada keduanya.

Ada bagian yang sengaja terpotong dari foto. Tepat di atas piston ada sebuah baki tempat kita menaruh anak timbangan. Untuk mengangkat baki itu, gas harus mendorong piston ke atas. Seandainya kita tahu berapa berat yang terangkat dan seberapa jauh baki berpindah, kita bisa menghitung berapa joule energi yang diterima beban.

Sekarang mari kita lihat foto yang utuh. Ternyata pada akhir percobaan hanya tersisa separuh beban semula. Kita bahkan punya foto percobaan kedua, dan keempat foto itu bisa dipasangkan begitu persis sehingga sukar membedakan mana milik percobaan pertama dan mana milik percobaan kedua.

Ada satu cara sederhana untuk membedakannya. Putar rekaman kedua percobaan dan hentikan saat piston melewati tanda 12 L. Di percobaan pertama separuh beban sudah tergeletak di meja sejak sebelum piston mulai bergerak. Di percobaan kedua, beban yang ikut terangkat masih lebih berat. Kita baru memindahkan anak timbangan berikutnya ke meja saat piston mencapai tanda 15 L.

![Gambar 5.1 Sketsa dua rekaman. Tinggi kolom gas sebanding dengan volumenya. Keenam balok awal mewakili enam bagian sama besar dari tekanan lawan total, termasuk sumbangan tetap dari atmosfer dan piston. Bandingkan kolom tengah.](fig/foto.png)

Perhatikan satu anak timbangan yang baru dipindahkan saat volume mencapai 15 L. Di percobaan pertama benda itu sudah ada di meja sepanjang waktu. Di percobaan kedua gas sempat mengangkatnya sejauh setengah perjalanan. Setelah benda itu diangkat dari baki, foto akhir tak lagi memperlihatkan pekerjaan yang sudah dilakukan gas terhadapnya.

Kita akan mengikuti satu mol gas ideal yang sama dalam kedua percobaan. Silinder dapat bertukar energi dengan bak air yang suhunya dijaga pada 300 K. Setiap kali mengubah beban, kita menunggu sampai piston berhenti dan suhu gas kembali sama dengan suhu bak sebelum mencatat keadaan yang baru. Semua angka pada percobaan ini kita tentukan untuk menguji gagasan, sehingga kita bebas mengubah satu syarat dan mengulang perhitungannya.

Ada dua catatan yang perlu kita buat. Catatan pertama memuat keadaan gas setiap kali kita selesai menunggu. Catatan kedua mengikuti apa yang melintasi batas gas selama kita menunggu. Menjelang akhir bab kita akan bisa menghitung selisih energi yang harus disediakan bak air, bahkan seandainya termometer gas sama sekali tidak memperlihatkan selisih suhu antara kedua foto.

::: {.kuis}
**Pertanyaan pembuka**

Simpan pertanyaan ini untuk dibaca kembali sesudah mengikuti percobaan.

1. Apa yang dapat kita simpulkan tentang energi gas dari dua pembacaan suhu yang sama?
2. Tekanan mana yang menentukan besarnya kerja yang dilakukan gas saat mengangkat beban?
3. Bagaimana catatan volume dan beban dapat kita ubah menjadi besaran dalam joule?
4. Mengapa pengaduk dan dinding hangat dapat menghasilkan kenaikan suhu air yang sama?
5. Apa yang terjadi pada suhu bila gas mengembang di dalam bejana berpenyekat panas?
6. Bagaimana pengukuran suhu dapat mengungkap cara molekul menyimpan energi?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Menentukan bagian energi yang termasuk energi dalam suatu sistem.
2. Menurunkan kerja pemuaian dari gaya dan perpindahan batas.
3. Menerjemahkan tanda kerja di antara dua konvensi dengan menjaga arah perpindahan energi.
4. Menghitung kerja dari rekaman beban bertahap dan dari kurva tekanan luar.
5. Memilih kapasitas kalor sesuai dengan kondisi percobaan dan menilai pengaruh wadah.
6. Menyusun neraca energi sistem tertutup serta mengujinya dengan mengganti batas sistem.
7. Membedakan perubahan fungsi keadaan dari besaran yang bergantung pada lintasan.
8. Memilih hubungan yang sesuai untuk proses isotermal, adiabatik, atau ekspansi bebas.
9. Menguji ramalan kapasitas kalor berdasarkan gerak molekul dengan data pembanding.
:::

::: {.mat}
**Prasyarat**

Di subbab 1.1 kita memilih apa saja yang masuk ke dalam sistem. Di 1.5 kita memisahkan tekanan absolut dari pembacaan relatif terhadap atmosfer. Kita akan membutuhkan keduanya ketika menghitung gaya pada piston. Subbab 2.4 memberi kita hubungan $pV=nRT$, sedangkan 3.3 dan 4.2 membantu memisahkan energi gerak molekul dari energi interaksinya. Kita akan membangun arti integral dari penjumlahan luas beberapa persegi panjang.
:::

::: {.strategi}
**Jalur baca**

Pada pembacaan pertama, ikuti baki di 5.1–5.4, kemudian ikuti air di 5.5–5.6. Bacalah percobaan dua lintasan di awal 5.7, lalu langsung ke perbandingan tiga ekspansi di 5.8. Tabel di 5.9 memperlihatkan apa yang masih perlu dijelaskan pada tingkat molekul.

Untuk pendalaman, kembali ke uji turunan silang di 5.7, penurunan persamaan adiabat di 5.8 dan perhitungan getaran di 5.9. Ketiga bagian itu dapat dibaca terpisah.

Saat mencari kembali suatu rumus, periksa arah panah di 5.3 dan syarat pada tabel di 5.8 sebelum memilih persamaan.

**Cek setelah contoh.** Tutup kolom kerja pada tabel percobaan, lalu tentukan beban mana yang benar-benar ikut naik. Sesudah menghitung kerjanya, coba putuskan apa lagi yang perlu diukur untuk menentukan kalor.
:::

## 5.1 Energi dalam dan keadaan gas

Bayangkan kita memindahkan seluruh silinder dari meja ke rak yang lebih tinggi. Piston dikunci dan kita mengangkat silinder perlahan, tanpa menggoyangnya. Setelah diletakkan di rak, gas menempati volume yang sama dan termometer tetap menunjukkan 300 K. Meskipun demikian, bila rak diturunkan dengan sebuah katrol, berat silinder beserta isinya dapat membantu mengangkat benda lain.

Ada tambahan energi yang bisa kita manfaatkan, dan kita tahu dari mana asalnya. Seluruh isi silinder kini berada lebih tinggi dalam medan gravitasi bumi. Bahkan seandainya isinya kita ganti dengan sebongkah logam bermassa sama, tambahan energi akibat kenaikan itu akan sama besarnya. Jadi, untuk menghitung tambahan tadi kita tidak perlu mengetahui apa pun tentang gerak molekul gas.

Sekarang kembalikan silinder ke meja, biarkan piston terkunci, lalu hangatkan gas melalui dindingnya. Kali ini pusat massa gas hampir tidak berpindah, tetapi tekanan yang terbaca setelah gas mencapai kesetimbangan meningkat. Pada volume yang sama, molekul yang bergerak lebih cepat memindahkan lebih banyak momentum ke dinding per satuan waktu. Perubahan kedua ini baru dapat kita pahami setelah melihat apa yang terjadi **di dalam** gas.

![Gambar 5.2 Sketsa dua perubahan. Ikuti titik pusat massa pada pasangan kiri dan panjang panah kecepatan relatif pada pasangan kanan. Panah hanya melukiskan beberapa molekul.](fig/gerak.png)

Ketika kita membahas gerak molekul, kerangka acuannya penting. Selama silinder diangkat, semua molekul memperoleh komponen kecepatan ke atas bersama wadah. Seorang pengamat yang ikut bergerak dengan wadah tetap melihat molekul bergerak ke segala arah. Gerak yang tersisa bagi pengamat itulah yang kita perhitungkan sebagai gerak termal. Kalau kecepatan bersama seluruh silinder ikut kita hitung di sini, mengangkut tabung gas dengan kereta yang melaju kencang akan membuat suhu yang kita ramalkan ikut naik.

**Energi dalam**, $U$, mencakup energi gerak mikroskopis dan energi interaksi bagian-bagian penyusun sistem. Pada molekul nitrogen, misalnya, pusat massa molekul dapat berpindah, kedua atom dapat berputar mengitari pusat massa, dan jarak kedua inti dapat bergetar. Dalam zat rapat kita juga perlu memperhitungkan perubahan energi ketika jarak antarmolekul berubah. Jika terjadi reaksi, susunan elektron dan inti ikut berubah. Semua sumbangan itu masuk dalam besaran yang sama.

Untuk sistem tertutup yang bergerak sebagai satu kesatuan dalam medan gravitasi seragam, kita dapat menguraikan energi total menjadi tiga sumbangan. Dalam keadaan tanpa gerak besar lain seperti pusaran yang bertahan, pembukuan energinya berbentuk

$$
E=U+\tfrac12 m v_\mathrm{cm}^2+mgz_\mathrm{cm}.
$$

Di sini $m$ adalah massa seluruh sistem, $v_\mathrm{cm}$ kelajuan pusat massanya, dan $z_\mathrm{cm}$ ketinggiannya diukur dari bidang acuan yang kita pilih. Setiap suku bersatuan joule. Pada sebagian besar percobaan di meja, kita membandingkan dua keadaan diam dengan perubahan ketinggian yang dapat diabaikan. Itulah sebabnya nanti kita dapat memusatkan perhatian pada $U$.

### Apa yang dapat diketahui dari dua foto

Di Bab 3 kita memperoleh hasil yang cukup khusus. Untuk gas ideal, energi kinetik translasi rata-rata per molekul ditentukan oleh suhu. Melipatduakan volume pada suhu yang sama membuat molekul lebih jarang menumbuk satu bagian dinding, tetapi setiap molekul tetap mempunyai energi translasi rata-rata yang sama. Berkurangnya tekanan dalam hal ini bisa kita jelaskan tanpa mengurangi energi gerak rata-ratanya.

Bagaimana dengan molekul yang dapat berputar dan bergetar? Dalam gas ideal yang sudah setimbang, pembagian molekul di antara tingkat energi internalnya juga ditentukan oleh suhu. Pada model ini kita mengabaikan sumbangan interaksi antarmolekul terhadap energi. Akibatnya, untuk jumlah dan komposisi gas ideal yang tetap, $U$ hanya bergantung pada $T$. Kita memerlukan semua keterangan itu agar dua angka 300 K di foto cukup untuk menyimpulkan bahwa energi dalam akhirnya sama dengan semula.

Untuk gas nyata, ingat kembali dua molekul yang saling menarik di 4.2. Memisahkan keduanya memerlukan energi. Jika jarak rata-rata antarmolekul bertambah saat gas mengembang, bagian energi yang berkaitan dengan interaksi dapat berubah walaupun energi gerak rata-ratanya tetap. Pengamatan suhu yang sama kini belum cukup. Kita perlu informasi tentang perubahan volume dan sifat zat di daerah itu.

::: {.contoh}
**Contoh 5.1 · Dua sampel pada suhu yang sama**

Satu tabung berisi satu mol argon dan tabung lain berisi dua mol argon. Keduanya kita anggap ideal dan setimbang pada 300 K. Bandingkan energi translasi rata-rata per atom dan energi translasi seluruh isi tiap tabung.

**Perkiraan.** Suhu yang sama memberi setiap atom rata-rata energi translasi yang sama. Tabung kedua berisi dua kali lebih banyak atom sehingga jumlah energinya semestinya dua kali lebih besar.

**Penyelesaian.** Dari subbab 3.3, rata-rata per atom adalah $\tfrac32 k_\mathrm{B}T$. Mengalikannya dengan banyak atom dalam satu mol mengganti $k_\mathrm{B}$ dengan $R$. Karena $R$ dalam J mol⁻¹ K⁻¹ harus dikalikan dengan mol dan kelvin untuk memperoleh joule, kita gunakan $\tfrac32 nRT$ untuk seluruh sampel.

$$
E_{\mathrm{trans},1}=\tfrac32(1\ \mathrm{mol})(8{,}314\ \mathrm{J\,mol^{-1}K^{-1}})(300\ \mathrm K)=3{,}74\ \mathrm{kJ}.
$$

Dengan jumlah atom dua kali lipat, energi translasi di tabung kedua menjadi 7,48 kJ.

**Memahami hasil.** Termometer memberi informasi tentang rata-rata. Untuk membandingkan jumlah energi, kita masih harus menghitung berapa banyak partikel yang ikut menyumbang. Itulah alasan kita memastikan jumlah mol gas di kedua foto tetap.
:::

### Menetapkan titik nol yang berguna

Kita dapat menyatakan tinggi rak dari lantai atau dari permukaan meja. Kedua angka berbeda, tetapi selisih tinggi antara meja dan rak sama dalam kedua cara itu. Kita juga dapat memilih satu keadaan gas sebagai acuan energi dalam, lalu menyatakan energi setiap keadaan lain relatif terhadap acuan tersebut.

Yang kita perlukan dalam percobaan adalah selisih antara dua nilai yang memakai acuan sama. Jika keadaan awal kita sebut 1 dan keadaan akhir 2, selisih itu kita tulis

$$
\Delta U=U_2-U_1. \qquad \text{(5.1)}
$$

Andaikan sebuah tabel memberikan $U_1=420$ J dan $U_2=470$ J. Tabel lain mengurangi setiap nilai dengan 500 J, sehingga kita membaca −80 J dan −30 J. Keduanya memberikan kenaikan 50 J. Untuk reaksi kimia kita harus berhati-hati menjaga keterkaitan acuan semua pereaksi dan produk. Menggeser angka hanya untuk salah satu produk tentu mengubah hasil pengurangan.

Besaran yang nilainya telah ditentukan setelah keadaan sistem ditentukan lengkap disebut **fungsi keadaan**. Untuk $U$ kita dapat mengambil dua nilai seperti pada Persamaan (5.1), bahkan bila catatan di antara kedua keadaan hilang. Keterangan tentang energi yang melintasi batas gas perlu kita peroleh dengan cara lain.

::: {.contoh}
**Contoh 5.2 · Memilah isi buku catatan**

Dari sebuah percobaan tersisa data suhu, tekanan, volume, dan massa gas saat setimbang. Apakah kita dapat menyusun kembali massa jenis, perubahan energi dalam, dan banyaknya energi yang pernah disalurkan lewat dinding?

**Penyelesaian.** Untuk keadaan yang tercatat, massa jenis langsung diperoleh dengan membagi massa dengan volume. Untuk menentukan perubahan energi dalam, kita membutuhkan keadaan awal sebagai pembanding dan hubungan yang mengaitkan energi dengan keadaan zat. Sekarang bayangkan sebelum foto diambil gas sempat dihangatkan, lalu didinginkan kembali pada volume tetap. Kita bisa mengulangi pasangan langkah itu berulang kali tanpa mengubah satu angka pun pada foto.

**Memahami hasil.** Banyaknya energi yang pernah masuk selama pemanasan bisa bertambah pada setiap pengulangan. Catatan terakhir tidak menyimpan informasi itu. Untuk membedakan pula *perpindahan bersih* pada dua lintasan kita akan membiarkan piston bergerak, seperti pada percobaan pembuka.
:::

::: {.kuis}
**Kuis cepat 5.1** Sebuah silinder tertutup bergerak mendatar bersama kereta dengan kelajuan tetap. Kereta kemudian berhenti. Suhu awal dan akhir gas ideal di dalamnya sama dan komposisinya tetap. Bagian energi mana yang pasti berkurang menurut pengamat di stasiun, dan apa yang dapat ia simpulkan tentang $\Delta U$?
:::
