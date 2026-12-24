## 6.13 Uji kualitatif modern: uji bintik, kertas uji, dan batas deteksi

Skema golongan berguna bila komposisi sampel sama sekali belum diketahui. Sering kali, sasaran sudah jelas sejak awal: arsen dalam air sumur, timbal dalam cat, atau kromat dalam limbah.

Dengan sasaran yang jelas, kita dapat langsung memilih uji yang mampu mengenali analit pada kadar yang diperlukan di tengah zat lain dalam sampel. Beberapa uji semacam ini hanya memerlukan beberapa tetes sampel dan dapat dikerjakan di lapangan.

### Uji bintik

**Uji bintik** (*spot test*) dikerjakan dengan satu tetes sampel dan satu tetes pereaksi di atas kertas saring, pelat porselen bercekung, atau kaca arloji, dan hasilnya dibaca sebagai noda berwarna. Kertas saring memberi keuntungan tak terduga: kapilaritasnya menyebarkan tetes dan sedikit memisahkan komponennya (semacam kromatografi kertas mini), sehingga warna sering muncul sebagai cincin tajam yang mudah dilihat, bahkan dari jumlah zat yang sangat kecil.

Kepekaan dan selektivitasnya terutama berasal dari **pereaksi organik**, yaitu molekul yang membentuk kompleks atau endapan berwarna sangat kuat dengan ion tertentu, seperti dimetilglioksim untuk nikel, aluminon untuk aluminium, atau difenilkarbazida untuk kromat. Selektivitasnya diperkuat dengan **penopeng** (*masking*): ion pengganggu diikat oleh ligan lain sehingga tidak dapat bereaksi, misalnya fluorida yang mengikat Fe³⁺ dalam uji kobalt (subbab 6.7), atau tartrat yang menahan Al³⁺ dan Fe³⁺ tetap larut dalam larutan basa.

::: {.ilmuwan}
**Jejak ilmuwan · Fritz Feigl dan seni setetes**

Fritz Feigl (1891–1971) belajar dan bekerja di Universitas Wina. Pada 1920-an dan 1930-an ia mengembangkan secara sistematis uji yang dapat dikerjakan dengan **satu tetes**: ia mempelajari ratusan pereaksi organik, menyelidiki mengapa sebuah reaksi selektif atau tidak, dan merumuskan cara menaikkan selektivitas dengan mengatur pH, menopengi pengganggu, dan memilih media reaksi. Bukunya tentang analisis tetes (*Tüpfelanalyse*) diterjemahkan ke banyak bahasa dan menjadi rujukan di laboratorium di seluruh dunia.

Setelah Austria dicaplok Jerman pada 1938, Feigl, yang berdarah Yahudi, kehilangan jabatannya dan harus meninggalkan Wina. Setelah masa sulit di beberapa negara Eropa, ia tiba di Brasil pada 1940 dan melanjutkan pekerjaannya di Rio de Janeiro sampai akhir hayatnya. Di sana ia membangun tradisi penelitian kimia analitik yang kuat; penghargaan kimia analitik di Brasil kini memakai namanya.

*Pelajaran untuk kita:* Feigl tidak puas dengan uji yang "biasanya berhasil". Ia bertanya *mengapa* sebuah pereaksi bereaksi dengan ion ini dan tidak dengan ion itu, dan menjadikan selektivitas sebagai sesuatu yang dapat **dirancang**, bukan sekadar ditemukan. Ilmunya juga menunjukkan bahwa sains dapat bertahan dan tumbuh di tempat baru ketika ilmuwannya terusir dari tempat lama.
:::

### Batas identifikasi, batas pengenceran, dan p*D*

Feigl juga membakukan cara melaporkan **kepekaan** uji. Dua besaran dipakai bersama:

- **Batas identifikasi** (*limit of identification*) adalah massa terkecil zat yang masih memberi hasil positif yang jelas, biasanya dalam mikrogram (µg).
- **Batas pengenceran** adalah pengenceran terbesar yang masih memberi respons pada volume uji tertentu. Batas ini ditulis 1 : *G*, yang berarti 1 g analit dalam *G* mL larutan. Angka yang besar itu diringkas sebagai p*D* = log *G*, dan karena konsentrasi batas dalam g/mL adalah 1/*G*,

$$\text{p}D = -\log c \qquad (c \text{ dalam g/mL}) \qquad \text{(6.5)}$$

Kedua besaran ini terhubung melalui volume tetes. Bila noda pertama tampak ketika 1 µg analit mencapai kertas, tetes 0,050 mL harus berkadar 1/0,050 = 20 µg/mL, sedangkan dengan tetes 0,100 mL kadar 10 µg/mL sudah memasok massa yang sama. Jadi untuk batas massa yang sama, volume yang lebih besar menurunkan kadar minimum, asalkan respons dan perolehan kembali tidak berubah. Pada kertas nyata, luas sebaran noda juga ikut berubah, sehingga massa, volume, dan kondisi pembacaan harus dilaporkan bersama-sama.

::: {.contoh}
**Contoh 6.13 · Menerjemahkan kepekaan uji bintik**

Sebuah uji bintik untuk nikel memberi hasil positif yang jelas untuk 0,16 µg Ni dalam setetes 0,050 mL. Nyatakan kepekaannya sebagai konsentrasi (µg/mL dan mol/L), batas pengenceran 1 : *G*, dan p*D*. Apakah uji ini cukup untuk menegaskan nikel dalam larutan Ni²⁺ 1,0 × 10⁻³ M?

**Perkiraan.** 0,16 µg dalam 0,05 mL sekitar 3 µg/mL, yaitu 3 × 10⁻⁶ g/mL, sehingga p*D* sekitar 5,5.

**Penyelesaian.** Konsentrasi tetes paling encer yang masih menunjukkan nikel adalah 0,16 µg/0,050 mL = 3,2 µg/mL.

Batas pengenceran menanyakan berapa mililiter larutan berkadar batas itu yang mengandung satu gram nikel. Karena 3,2 µg/mL = 3,2 × 10⁻⁶ g/mL, kebalikannya 312 500 mL per gram, sehingga batas pengencerannya 1 : 312 500 dan p*D* = log 312 500 = 5,49.

Untuk dibandingkan dengan sampel, ubah ke mol/L: 3,2 µg/mL = 3,2 × 10⁻³ g/L, dan dibagi massa molar nikel 58,69 g/mol menghasilkan 5,45 × 10⁻⁵ mol/L.

Sampel 1,0 × 10⁻³ M mengandung nikel sekitar 18 kali kadar batas, sehingga bila kondisi uji sama dan matriks tidak mengganggu, respons positifnya akan jelas.

**Memahami hasil.** Uji bintik yang baik bekerja pada kadar beberapa µg/mL (sekitar 10⁻⁵ sampai 10⁻⁴ M), cukup untuk sebagian besar keperluan analisis kualitatif dan uji kemurnian. Sebagai pembanding, spektrometri massa plasma (ICP-MS) dapat mengukur banyak unsur sekaligus di bawah 1 µg/L, ribuan kali lebih encer. Namun uji bintik dapat dikerjakan dalam satu menit, tanpa listrik, dengan biaya hampir nol. Pertanyaan yang tepat bukan "metode mana yang lebih peka?", melainkan "**berapa kepekaan yang diperlukan untuk keputusan ini?**"
:::

### Kertas uji dan uji lapangan

Gagasan uji bintik hidup terus dalam **kertas uji** dan **kit lapangan**, yaitu strip kertas atau plastik yang sudah diresapi pereaksi, dicelupkan ke sampel, lalu warnanya dibandingkan dengan bagan. Kertas pH adalah contoh yang paling akrab. Strip nitrit memakai reaksi Griess (nitrit membentuk garam diazonium dengan sulfanilamida, yang lalu bergabung dengan pereaksi kedua menjadi zat warna azo merah muda), dan strip lain mengukur kesadahan, besi, klorin bebas, atau nitrat. Hasilnya **semikuantitatif**: tidak sekadar "ada atau tidak", tetapi "sekitar 10, 25, atau 50 mg/L".

Ambil contoh penyaringan awal arsen dalam air tanah, yang nilai pedoman sementara WHO-nya 10 µg/L untuk air minum. Sebagian kit lapangan memakai prinsip Gutzeit, yaitu mengubah arsen menjadi arsina (gas yang sangat beracun) yang bereaksi pada kertas indikator. Contoh berikut hanya memakai data massa dan respons kit; pertanyaan analitiknya ialah apakah arsen pada kadar sasaran menghasilkan noda yang dapat dibedakan dari blangko.

::: {.contoh}
**Contoh 6.14 · Seberapa peka kit arsen harus dibuat?**

Kit lapangan memakai 50 mL sampel air. (a) Berapa mikrogram arsen yang terkandung bila kadar arsen tepat sama dengan pedoman WHO, 10 µg/L? (b) Jika noda pada kertas baru dapat dibedakan dari blangko untuk 0,5 µg arsen, dan hanya 80 % arsen dalam sampel berhasil diubah menjadi arsina dan sampai ke kertas, berapa kadar arsen terendah yang memberi hasil positif?

**Perkiraan.** Pada kadar 10 µg/L, sampel 50 mL mengandung 0,5 µg arsen, tepat cukup untuk noda terkecil yang masih terbaca bila seluruh arsen sampai ke kertas. Bila seperlimanya hilang, hanya 0,4 µg yang sampai, sehingga ambang deteksi kit akan lebih tinggi daripada 10 µg/L.

**Penyelesaian.** (a) Pada kadar pedoman, massa arsen dalam 0,050 L sampel ialah (10 µg/L)(0,050 L) = 0,50 µg. Karena hanya 80 % yang sampai ke kertas, massa yang membentuk noda hanya 0,80 × 0,50 = 0,40 µg, masih di bawah batas pembacaan 0,50 µg.

(b) Sekarang hitung dari arah sebaliknya. Agar kertas menerima 0,50 µg, sampel harus mengandung 0,50/0,80 = 0,625 µg, sehingga kadar yang diperlukan dalam 0,050 L ialah 0,625/0,050 = **12,5 µg/L**. Pemeriksaan: 12,5 µg/L × 0,050 L × 0,80 = 0,50 µg.

**Memahami hasil.** Bayangkan dua sumur dengan kadar 8 dan 12 µg/L. Menurut model ini, kertas menerima 0,32 dan 0,48 µg, sehingga keduanya tampak negatif, padahal sumur kedua sudah melampaui 10 µg/L. Jadi hasil negatif kit ini belum cukup untuk menyatakan kadar arsen di bawah pedoman. Untuk keputusan di dekat batas, diperlukan metode yang keandalannya sudah diuji pada kadar itu dan pada jenis air yang diperiksa.
:::

### Positif palsu, negatif palsu, dan penegasan

Setiap uji kualitatif dapat salah dengan dua cara:

- Hasil **positif palsu** muncul bila uji positif padahal ion yang dicari tidak ada pada kadar di atas batas. Penyebabnya antara lain pereaksi tercemar, ion lain yang bereaksi serupa, atau "positif" yang sebenarnya berasal dari blangko (natrium dalam uji nyala adalah contoh klasik).
- Hasil **negatif palsu** muncul bila uji negatif padahal ionnya ada. Penyebabnya antara lain kadar di bawah batas deteksi, kondisi yang salah (pH, suhu), ion lain yang menopengi, pereaksi rusak, atau ion yang "hilang" ke golongan lain (timbal di golongan I, magnesium di golongan IV).

Blangko menangkap positif palsu dari sinyal latar, dan kontrol positif menangkap negatif palsu karena uji yang tidak bekerja. Untuk memperkuat identifikasi, pilih pengukuran kedua yang gangguannya berbeda. Dugaan nikel dari endapan merah dengan dimetilglioksim, misalnya, dapat diperiksa dengan spektrometri serapan atom pada garis nikel, memakai blangko dan standar yang sesuai. Bila kedua hasil berbeda, telusuri dahulu apakah keduanya berasal dari bagian sampel yang sebanding.

### Tempat analisis kualitatif hari ini

Laboratorium analisis modern jarang menjalankan skema golongan lengkap. Untuk menentukan unsur apa yang ada, mereka memakai spektrometri emisi atau massa plasma (ICP-OES, ICP-MS), fluoresensi sinar-X (XRF, termasuk alat genggam untuk timbal dalam cat dan tanah), atau kromatografi ion untuk anion. Alat-alat itu cepat, peka, dan mengukur banyak unsur sekaligus.

Mengapa skema klasik tetap diajarkan? Ada tiga alasan kuat. Pertama, skema ini adalah **laboratorium kesetimbangan**: setiap langkahnya memaksa kita memakai *K*sp, pH, kompleks, dan redoks secara nyata, pada endapan yang dapat dilihat. Kedua, skema ini melatih **cara berpikir**: merancang urutan percobaan, menafsirkan hasil negatif dengan hati-hati, memeriksa kesesuaian, dan menulis kesimpulan yang tidak melampaui bukti. Ketiga, reaksi-reaksinya tetap dipakai dalam uji lapangan dan kit, dalam penyiapan sampel sebelum pengukuran instrumen (pengendapan, penopengan, pemisahan matriks), dan, seperti yang akan kita lihat di bab berikutnya, dalam analisis **kuantitatif** yang paling teliti.

::: {.kuis}
**Kuis cepat 6.13**

(a) Sebuah uji bintik mempunyai batas identifikasi 1 µg dengan tetes 0,05 mL. Hitung p*D*-nya. (b) Untuk menyaring sumur terhadap ambang 10 µg/L, mana yang lebih berbahaya: positif palsu atau negatif palsu? Mengapa?
:::

## Menuju bab berikutnya

Kembali ke tiga tabung di awal bab. Kontrol positif yang merah menunjukkan bahwa pereaksi bekerja terhadap Fe³⁺, tetapi warna air sumur tidak dapat dibedakan dari blangko. Laporan yang tepat untuk pengamatan itu ialah “respons sampel setara dengan blangko, sehingga keberadaan Fe³⁺ belum dapat dipastikan”. Setelah sumber warna latar ditelusuri, analis dapat mengulang pengukuran dan menguji perolehan kembali pada sampel.

Sekalipun identitas suatu ion sudah dipastikan, kadarnya belum diketahui. Di sinilah pengetahuan tentang pemisahan berguna lagi, kali ini untuk memakai massa padatan sebagai ukuran jumlah zat dalam sampel.

Bab 7 memperkenalkan **gravimetri**. Ambil BaSO₄ putih yang tadi dipakai untuk mengenali sulfat. Bila sedikit sulfat lolos ke filtrat, massa endapan yang ditimbang terlalu kecil; bila padatan masih membawa garam dari cairan yang tertahan, massanya terlalu besar. Kedua endapan dapat tampak sama putihnya, tetapi memberi hasil kadar yang berbeda.

Kita akan menelusuri bagaimana ukuran kristal, pencucian, dan pemanasan menentukan apakah padatan yang ditimbang mempunyai komposisi yang diketahui dan mewakili analit secara kuantitatif. Cara menghitung sisa pengotor pada Contoh 6.2 akan membantu menjelaskan mengapa satu bilasan tambahan kadang berguna dan kadang justru mengurangi hasil.
