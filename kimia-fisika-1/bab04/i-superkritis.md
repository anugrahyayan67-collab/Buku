## 4.9 Fluida superkritis

Ikuti isoterm yang sedikit di atas suhu kritis dari volume besar ke volume kecil. Kita dapat menaikkan massa jenis tanpa pernah melihat tetes cairan pertama. Bila suhu dan tekanan sekaligus melampaui nilai kritisnya, $T>T_\mathrm{c}$ dan $p>p_\mathrm{c}$, zat berada dalam keadaan **fluida superkritis**.

Lihat kembali bagian isoterm yang hampir mendatar di dekat titik kritis pada Gambar 4.7. Gerakkan jarimu sedikit ke atas sejajar sumbu tekanan dan lihat seberapa jauh letak titik pada kurva bergeser ke kiri. Kenaikan kecil tekanan dapat mengurangi volume molar secara nyata. Karena massa molar *M* tetap, massa jenis $\rho=M/V_\mathrm{m}$ bertambah. Di daerah ini kita dapat mengubah kerapatan pelarut dengan mengatur tekanan sambil mempertahankan suhu.

CO₂ banyak dipakai karena daerah superkritisnya dapat dicapai sedikit di atas suhu kamar. Setelah ekstraksi, kita dapat menurunkan tekanan pada suhu tetap untuk mengurangi daya larutnya dan memisahkan zat yang diekstrak.

* **Dekafeinasi kopi.** CO₂ superkritis dapat mengekstrak kafein dari biji kopi. Kadar air biji dan kondisi ekstraksi ikut memengaruhi hasilnya.
* **Ekstraksi bahan alam.** Tekanan dapat diatur untuk membantu memisahkan komponen minyak atsiri atau ekstrak tumbuhan.
* **Kromatografi fluida superkritis.** Perubahan tekanan membantu mengatur laju pergerakan komponen campuran di dalam kolom.
* **Pencucian kering.** Pada peralatan khusus, CO₂ dapat dipakai untuk melarutkan kotoran. Periksa suhu dan tekanannya dahulu karena sebagian proses menggunakan CO₂ cair.

Dalam penilaian **kimia hijau**, penggunaan CO₂ dapat mengurangi kebutuhan akan pelarut organik. Untuk menilai manfaat lingkungannya kita juga perlu memperhitungkan energi pemampatan serta berapa banyak CO₂ yang dipakai kembali.

Pada Gambar 4.13, mulai dari suhu 313,15 K dan tekanan 60 bar. Ikuti garis tegak ke atas sampai 100 bar. Kita memasuki daerah berarsir tanpa memotong garis kesetimbangan cair–uap. Bandingkan dengan lintasan pada 280 K dari 30 menuju 50 bar. Lintasan kedua memotong garis kesetimbangan di dekat 42 bar. Hanya pada lintasan kedua kita dapat melihat permukaan pemisah cairan dan uap.

![Gambar 4.13 Sketsa diagram fase CO₂ dengan skala tekanan logaritmik. Garis kesetimbangan cair–uap berakhir di titik kritis. Daerah jingga menunjukkan keadaan superkritis. Pada 1 atm, pemanasan padatan membawa CO₂ langsung ke fase gas.](fig/co2.png)

::: {.contoh}
**Contoh 4.25 · Massa jenis CO₂ superkritis**

Pada 40 °C dan 100 bar, hitung massa jenis CO₂ menurut persamaan gas ideal dan persamaan van der Waals. Bandingkan keduanya dengan hasil perhitungan acuan CoolProp, 628,6 g L⁻¹.

**Perkiraan.** Suhu 313,15 K hanya sedikit di atas suhu kritis CO₂. Di dekat titik kritis, nilai *Z* jauh di bawah satu. Karena massa jenis berbanding terbalik dengan volume, kita menduga hitungan ideal terlalu rendah.

**Rencana.** Pada tekanan dan suhu yang diberikan, kita bisa mencari volume dahulu untuk kedua model. Untuk gas ideal kita dapat langsung memasukkan $V_\mathrm{m}=RT/p$ ke rumus massa jenis. Untuk van der Waals kita perlu mencari akar yang lebih besar daripada *b*.

**Penyelesaian.** Untuk gas ideal, $\rho=pM/(RT)=(100\ \mathrm{bar})(44{,}01\ \mathrm{g\,mol^{-1}})/(26{,}04\ \mathrm{L\,bar\,mol^{-1}})=169$ g L⁻¹. Dengan cara Contoh 4.12, persamaan van der Waals memberi satu akar nyata, $V_\mathrm{m}=0{,}09044$ L mol⁻¹. Maka $\rho=(44{,}01\ \mathrm{g\,mol^{-1}})/(0{,}09044\ \mathrm{L\,mol^{-1}})\approx487$ g L⁻¹.

**Memahami hasil.** Terhadap 628,6 g L⁻¹, hasil ideal terlalu rendah 73,1% dan hasil van der Waals terlalu rendah 22,6%. Kedua model memperkirakan massa CO₂ dalam satu liter terlalu kecil. Meski kita telah membetulkan arah ramalannya, selisih sekitar 142 g dalam setiap liter masih tersisa.
:::

::: {.otak}
**Otak-atik · Menurunkan tekanan ekstraktor**

Suhu tetap 40 °C. Jika tekanan turun dari 100 ke 90 bar, apakah massa jenis berkurang tepat 10% seperti prediksi gas ideal?

Perhitungan acuan memberi 485,5 g L⁻¹ pada 90 bar. Penurunan relatifnya adalah

$$
\frac{(628{,}6-485{,}5)\ \mathrm{g\,L^{-1}}}{628{,}6\ \mathrm{g\,L^{-1}}}\times100\%\approx22{,}8\%.
$$

Dengan demikian, pada suhu ini penurunan tekanan 10% mengubah massa jenis lebih dari dua kali persentase itu. Untuk mengetahui berapa banyak kafein yang keluar dari larutan kita masih memerlukan data kelarutannya.
:::

### Memilih selang tekanan yang informatif

Satu penurunan sebesar 10 bar sudah memberi selisih massa jenis yang besar. Sebelum memperkirakan pengaruh penurunan 10 bar berikutnya, perhatikan bentuk kurva ketika tekanan dinaikkan dari 80 sampai 120 bar.

![Gambar 4.14 Massa jenis CO₂ pada 313,15 K dari persamaan acuan. Dua selang yang sama lebar pada sumbu tekanan dapat memberi kenaikan massa jenis yang sangat berbeda. Garis putus-putus menunjukkan ramalan ideal.](fig/rapat.png)

::: {.contoh}
**Contoh 4.26 · Memilih jarak antarbacaan**

Misalkan pencatat menyimpan satu angka tiap kenaikan 10 bar. Bandingkan perubahan massa jenis rata-rata per bar pada rentang 80–90 bar dan 110–120 bar. Untuk memetakan perubahan dengan lebih rinci, di mana sebaiknya ditambahkan titik pertama?

**Perkiraan.** Bagian kurva yang lebih curam di kiri memberi perubahan lebih besar untuk selisih tekanan yang sama.

**Penyelesaian.** Untuk rentang berhingga kita bagi selisih dua massa jenis dengan selisih tekanan. Hasilnya menyatakan berapa gram per liter perubahan massa jenis rata-rata untuk tiap bar. Pada rentang pertama kita peroleh $(485{,}5-277{,}9)/10=20{,}76$ g L⁻¹ bar⁻¹. Pada rentang kedua nilainya $(717{,}8-683{,}5)/10=3{,}43$ g L⁻¹ bar⁻¹.

**Memahami hasil.** Jika tujuan kita membatasi besarnya perubahan di antara dua catatan, sisipkan dahulu satu titik di sekitar 85 bar. Kemiringan rata-rata di sana sekitar enam kali nilai di rentang kedua. Kita masih perlu mengukur titik tambahan untuk mengetahui bentuk perubahan di dalam setiap selang.
:::

Massa jenis yang dapat diatur juga mengubah sifat pelarut lain. Air memberi contoh yang mencolok, karena di sana yang ikut berubah adalah susunan ikatan hidrogennya. Dalam air cair pada suhu kamar, banyak molekul air terhubung oleh ikatan hidrogen. Dalam air superkritis dengan kerapatan cukup rendah, jarak antarmolekul lebih besar dan jaringan ikatan hidrogen jauh berkurang. Dalam keadaan ini air kurang efektif menstabilkan muatan yang terpisah, sedangkan beberapa senyawa organik nonpolar menjadi lebih mudah larut. Pengaruhnya bergantung pada kerapatan serta jenis zat terlarut.

Kita belum boleh menyimpulkan bahwa seluruh minyak akan larut. Minyak berisi banyak komponen, dan air yang terlalu renggang juga kehilangan daya tariknya terhadap zat terlarut. Untuk memutuskan, kita memerlukan data kelarutan setiap komponen pada suhu dan massa jenis air yang dipakai.

### Dua cara melewati tekanan kritis

Pada diagram fase, tutuplah dahulu angka tekanan dan ikuti dua garis suhu tetap. Pilih satu suhu di bawah suhu kritis tetapi di atas suhu titik tripel. Mulailah di daerah uap dan naikkan tekanan. Begitu lintasan memotong garis kesetimbangan cair–uap, cairan dapat muncul. Selama masih ada kedua fase pada suhu itu, pemampatan berikutnya terutama mengubah proporsi keduanya. Tekanan ketika tetes pertama muncul di sini lebih rendah daripada tekanan kritis.

Sekarang ambil suhu di atas suhu kritis. Ketika tekanan kita naikkan melewati nilai kritis, lintasan tidak memotong perpanjangan garis cair–uap karena garis itu sudah berakhir. Kita dapat menandai tempat $p=p_\mathrm{c}$ sebagai batas penamaan daerah pada peta. Pengamat yang mengikuti perubahan massa jenis sepanjang lintasan akan melihat perubahan yang kontinu, walaupun pada selang tertentu perubahan itu dapat sangat cepat.

Perbedaan ini penting ketika menafsirkan hasil pemisahan. Bayangkan pada suhu tetap kita memperoleh larutan homogen suatu zat dalam CO₂ rapat. Ketika tekanan diturunkan, sebagian zat terlarut muncul sebagai padatan. Apakah kemunculan padatan itu membuktikan CO₂ sudah melintasi garis pengembunan? Padatan yang terlihat berasal dari komponen lain. Untuk menilai apakah komponen itu masih larut, kita perlu membandingkan banyaknya zat yang dibawa dengan kelarutannya pada keadaan baru.

Diagram untuk CO₂ murni membantu kita menelusuri perilaku pelarut murni. Begitu jumlah zat terlarut cukup besar untuk memengaruhi perilaku fase, kita juga memerlukan komposisi campuran. Pertanyaan tentang fase mana yang muncul lalu menjadi persoalan campuran yang akan kita temui dalam Bab 14.

::: {.contoh}
**Contoh 4.27 · Berapa banyak zat yang dapat keluar dari larutan?**

Sebagai ilustrasi, 2,00 kg CO₂ membawa 1,40 g zat X yang seluruhnya larut. Pada keadaan akhir, data kelarutan rekaan menunjukkan bahwa paling banyak 0,45 g X dapat tetap larut per kilogram CO₂. Massa CO₂ tetap dan tidak ada zat yang hilang. Berapa massa X yang terpisah setelah tercapai kesetimbangan?

**Perkiraan.** Semula ada 0,70 g X per kilogram pelarut. Karena nilai itu melampaui batas akhir, sebagian zat akan memisah.

**Penyelesaian.** Besaran yang diperlukan adalah kapasitas seluruh pelarut pada keadaan akhir. Kalikan kelarutan dalam gram per kilogram dengan massa pelarut dalam kilogram. Sebanyak $(0{,}45)(2{,}00)=0{,}90$ g dapat berada dalam larutan jenuh. Neraca zat memberi $1{,}40-0{,}90=0{,}50$ g di luar larutan.

**Memahami hasil.** Jika massa awal hanya 0,60 g, semua zat masih dapat larut. Selisih yang negatif dalam hitungan tadi akan berarti masih ada ruang untuk melarutkan zat tambahan. Kurva massa jenis saja tidak memberikan batas kelarutan ini.
:::

::: {.kuis}
**Kuis cepat 4.9** Pada 40 °C, tekanan CO₂ diubah dari 60 menjadi 100 bar. Kapan CO₂ memasuki daerah superkritis? Apakah akan terbentuk permukaan cairan selama pemampatan ini?
:::

## Menuju bab berikutnya

Kembali ke garis tipis pada kedua silinder. Sekarang kita dapat menguji tiga pernyataan yang sekilas terdengar serupa. Apakah urutan kedua piston sudah benar, apakah letaknya terhadap garis ideal sudah benar, dan apakah taksiran volumenya cukup teliti? Kita gunakan 350 K dan 100 bar seperti semula. Untuk satu mol gas, persamaan ideal memberi volume 291,0 mL.

| Zat | Acuan (mL) | Van der Waals (mL) | Galat volume model |
|---|---:|---:|---:|
| N₂ | 298,8 | 288,6 | −3,4% |
| CO₂ | 192,3 | 178,5 | −7,2% |

Model berhasil menempatkan piston nitrogen lebih tinggi daripada piston karbon dioksida. Namun, lihat letak nitrogen terhadap garis 291,0 mL. Model menaruh piston sedikit di bawah garis, sedangkan acuan menempatkannya di atas. Bahkan model yang lulus toleransi volume 5% untuk nitrogen ternyata gagal menjawab pertanyaan tentang arah penyimpangannya. Untuk CO₂ justru arah penyimpangannya benar meskipun galat volumenya melampaui toleransi. Pilihan yang masuk akal bergantung pada apa yang hendak kita ketahui dari percobaan.

Sepanjang bab ini kita menunggu piston berhenti sebelum membaca skala. Sekarang bayangkan kita mengurangi beban sehingga piston terangkat. Dua catatan posisi cukup untuk memberi tahu kita seberapa jauh piston bergerak. Untuk mengetahui berapa banyak energi yang diperlukan untuk mengangkat beban, kita juga harus mengetahui gaya yang dilawan sepanjang gerak itu. Di Bab 5 kita akan mengikuti apa yang terjadi **di antara** dua pembacaan skala.

Ada satu pengamatan lagi yang perlu kita simpan. Ketika nitrogen pada suhu kamar dialirkan melalui katup dari tekanan tinggi ke tekanan yang lebih rendah, termometer di sisi keluar dapat menunjukkan suhu yang lebih rendah. Misalnya, dalam simulasi aliran dari 10 bar ke 1 bar, suhu masuk 298,15 K dan suhu keluar sekitar 296,23 K. Kita akan kembali ke kedua termometer itu di subbab 6.9.
