## 6.13 Uji kualitatif modern: uji bintik, kertas uji, dan batas deteksi

Skema golongan menjawab pertanyaan "ion apa saja yang ada dalam sampel ini?" untuk sampel yang benar-benar tidak dikenal. Dalam praktik sehari-hari pertanyaannya sering lebih sempit: *apakah air ini mengandung arsen? apakah cat ini mengandung timbal? apakah limbah ini masih mengandung kromat?* Untuk pertanyaan semacam itu, menjalankan seluruh skema adalah pemborosan. Yang diperlukan adalah satu uji yang cepat, cukup selektif, dan cukup peka, yang dapat dikerjakan dengan beberapa tetes sampel, kadang di lapangan.

### Uji bintik

**Uji bintik** (*spot test*) dikerjakan dengan satu tetes sampel dan satu tetes pereaksi di atas kertas saring, pelat porselen bercekung, atau kaca arloji. Hasilnya dibaca sebagai noda berwarna. Kertas saring memberi keuntungan yang tidak terduga: kapilaritasnya menyebarkan tetes dan memisahkan komponen sedikit (semacam kromatografi kertas mini), sehingga warna sering muncul sebagai cincin yang tajam dan mudah dilihat bahkan dari jumlah zat yang sangat kecil.

Kepekaan dan selektivitasnya terutama berasal dari **pereaksi organik**: molekul yang membentuk kompleks atau endapan berwarna sangat kuat dengan ion tertentu, seperti dimetilglioksim untuk nikel, aluminon untuk aluminium, atau difenilkarbazida untuk kromat. Selektivitasnya diperkuat dengan **penopeng** (*masking*): ion pengganggu diikat oleh ligan lain sehingga tidak dapat bereaksi, misalnya fluorida yang mengikat Fe³⁺ dalam uji kobalt (subbab 6.7), atau tartrat yang menahan Al³⁺ dan Fe³⁺ tetap larut dalam larutan basa.

::: {.ilmuwan}
**Jejak ilmuwan · Fritz Feigl dan seni setetes**

Fritz Feigl (1891–1971) belajar dan bekerja di Universitas Wina. Pada 1920-an dan 1930-an ia mengembangkan secara sistematis uji yang dapat dikerjakan dengan **satu tetes**: ia mempelajari ratusan pereaksi organik, menyelidiki mengapa sebuah reaksi selektif atau tidak, dan merumuskan cara menaikkan selektivitas dengan mengatur pH, menopengi pengganggu, dan memilih media reaksi. Bukunya tentang analisis tetes (*Tüpfelanalyse*) diterjemahkan ke banyak bahasa dan menjadi rujukan di laboratorium di seluruh dunia.

Setelah Austria dicaplok Jerman pada 1938, Feigl, yang berdarah Yahudi, kehilangan jabatannya dan harus meninggalkan Wina. Setelah masa sulit di beberapa negara Eropa, ia tiba di Brasil pada 1940 dan melanjutkan pekerjaannya di Rio de Janeiro sampai akhir hayatnya. Di sana ia membangun tradisi penelitian kimia analitik yang kuat; penghargaan kimia analitik di Brasil kini memakai namanya.

*Pelajaran untuk kita:* Feigl tidak puas dengan uji yang "biasanya berhasil". Ia bertanya *mengapa* sebuah pereaksi bereaksi dengan ion ini dan tidak dengan ion itu, dan menjadikan selektivitas sebagai sesuatu yang dapat **dirancang**, bukan sekadar ditemukan. Ilmunya juga menunjukkan bahwa sains dapat bertahan dan tumbuh di tempat baru ketika ilmuwannya terusir dari tempat lama.
:::

### Batas identifikasi, batas pengenceran, dan p*D*

Feigl juga membakukan cara melaporkan **kepekaan** uji. Dua besaran dipakai bersama:

- **Batas identifikasi** (*limit of identification*): massa terkecil zat yang masih memberi hasil positif yang jelas, biasanya dalam mikrogram (µg).
- **Batas pengenceran**: konsentrasi terkecil yang masih memberi hasil positif dengan volume tetes tertentu, dinyatakan sebagai perbandingan 1 : *G* (1 g zat dalam *G* g, atau mL, larutan), atau sebagai

$$\text{p}D = -\log c \qquad (c \text{ dalam g/mL}) \qquad \text{(6.5)}$$

Keduanya dihubungkan oleh volume tetes: konsentrasi batas = batas identifikasi/volume tetes. Kedua besaran perlu disebut bersama, karena uji dengan batas identifikasi sangat kecil tetapi memerlukan tetes yang besar belum tentu peka secara konsentrasi.

::: {.contoh}
**Contoh 6.13 · Menerjemahkan kepekaan uji bintik**

Sebuah uji bintik untuk nikel memberi hasil positif yang jelas untuk 0,16 µg Ni dalam setetes 0,050 mL. Nyatakan kepekaannya sebagai konsentrasi (µg/mL dan mol/L), batas pengenceran 1 : *G*, dan p*D*. Apakah uji ini cukup untuk menegaskan nikel dalam larutan Ni²⁺ 1,0 × 10⁻³ M?

**Perkiraan.** 0,16 µg dalam 0,05 mL sekitar 3 µg/mL, yaitu 3 × 10⁻⁶ g/mL, sehingga p*D* sekitar 5,5.

**Penyelesaian.** Konsentrasi batas = 0,16 µg/0,050 mL = 3,2 µg/mL = 3,2 × 10⁻⁶ g/mL. Batas pengenceran: *G* = 1/(3,2 × 10⁻⁶) = 312 500, jadi 1 : 312 500. p*D* = −log(3,2 × 10⁻⁶) = 5,49. Dalam mol/L: 3,2 × 10⁻³ g/L ÷ 58,69 g/mol = 5,5 × 10⁻⁵ M.

Larutan Ni²⁺ 1,0 × 10⁻³ M (59 µg/mL) mengandung sekitar 18 kali konsentrasi batas: uji akan positif dengan jelas.

**Memahami hasil.** Uji bintik yang baik bekerja pada kadar beberapa µg/mL (sekitar 10⁻⁵ sampai 10⁻⁴ M), cukup untuk sebagian besar keperluan analisis kualitatif dan uji kemurnian. Sebagai pembanding, spektrometri massa plasma (ICP-MS) dapat mengukur banyak unsur di bawah 1 µg/L, seribu kali lebih encer lagi, sekaligus untuk puluhan unsur. Tetapi uji bintik dapat dikerjakan dalam satu menit, tanpa listrik, dengan biaya hampir nol. Pertanyaan yang tepat bukan "metode mana yang lebih peka?", tetapi "**berapa kepekaan yang diperlukan untuk keputusan ini?**"
:::

### Kertas uji dan uji lapangan

Gagasan uji bintik hidup terus dalam **kertas uji** dan **kit lapangan**: strip kertas atau plastik yang sudah diresapi pereaksi, dicelupkan ke sampel, dan warnanya dibandingkan dengan bagan. Kertas pH adalah contoh yang paling akrab. Strip nitrit memakai reaksi Griess (nitrit membentuk garam diazonium dengan sulfanilamida, yang lalu bergabung dengan pereaksi kedua menjadi zat warna azo merah muda); strip lain mengukur kesadahan, besi, klorin bebas, atau nitrat. Hasilnya **semikuantitatif**: tidak sekadar "ada atau tidak", tetapi "sekitar 10, 25, atau 50 mg/L".

Contoh yang paling penting secara sosial adalah uji arsen dalam air tanah. Di sejumlah wilayah dunia, jutaan sumur dangkal mengandung arsen alami di atas pedoman WHO, 10 µg/L. Kit lapangan untuk menyaring sumur-sumur itu sebagian besar didasarkan pada **reaksi Gutzeit**, uji arsen dari abad ke-19: arsen dalam sampel direduksi oleh seng dalam asam menjadi gas arsina (AsH₃), yang dialirkan ke kertas berisi raksa(II) bromida dan meninggalkan noda kuning sampai coklat. H₂S yang juga dapat terbentuk ditangkap lebih dulu oleh kapas timbal asetat agar tidak memberi noda palsu.

::: {.contoh}
**Contoh 6.14 · Seberapa peka kit arsen harus dibuat?**

Kit lapangan memakai 50 mL sampel air. (a) Berapa mikrogram arsen yang terkandung bila kadar arsen tepat sama dengan pedoman WHO, 10 µg/L? (b) Jika noda pada kertas baru dapat dibedakan dari blanko untuk 0,5 µg arsen, dan hanya 80 % arsen dalam sampel berhasil diubah menjadi arsina dan sampai ke kertas, berapa kadar arsen terendah yang memberi hasil positif?

**Perkiraan.** Sampel 50 mL adalah seperdua puluh liter, jadi pada kadar 10 µg/L isinya kira-kira 10/20 = 0,5 µg arsen, tepat sebesar noda terkecil yang masih terbaca. Karena seperlima arsen hilang sebelum sampai ke kertas, kit ini baru memberi hasil positif sedikit di atas batas WHO, bukan tepat di 10 µg/L.

**Penyelesaian.** (a) 10 µg/L × 0,050 L = 0,50 µg. (b) Arsen yang diperlukan dalam sampel = 0,5 µg/0,80 = 0,63 µg, sehingga kadar terendah = 0,625 µg/0,050 L = 12,5 µg/L.

**Memahami hasil.** Dengan anggapan ini, kit tepat berada di batas kemampuannya pada kadar pedoman: sumur dengan 10 µg/L arsen dapat dinyatakan "negatif" dan sumur dengan 15 µg/L mungkin hanya memberi noda samar. Untuk keputusan "aman atau tidak", hasil **negatif palsu** jauh lebih berbahaya daripada positif palsu: keluarga terus meminum air beracun dengan rasa aman. Karena itu kit yang baik dirancang dengan batas deteksi jelas di bawah ambang keputusan (lebih banyak sampel, reaksi lebih lengkap, kertas lebih peka), dan hasil di dekat ambang selalu dikonfirmasi dengan metode laboratorium. Kajian lapangan terhadap kit-kit arsen memang menemukan bahwa sebagian kit sering memberi negatif palsu pada kadar dekat ambang. Batas deteksi bukan angka teknis yang netral; ia menentukan siapa yang terlindungi.
:::

### Positif palsu, negatif palsu, dan penegasan

Setiap uji kualitatif dapat salah dengan dua cara:

- **Positif palsu**: uji positif padahal ion yang dicari tidak ada (di atas batas). Penyebabnya: pereaksi tercemar, ion lain yang bereaksi serupa, atau "positif" yang muncul dari blanko (natrium dalam uji nyala adalah contoh klasik).
- **Negatif palsu**: uji negatif padahal ionnya ada. Penyebabnya: kadar di bawah batas deteksi, kondisi salah (pH, suhu), ion lain yang menopengi, pereaksi rusak, atau ion yang "hilang" ke golongan lain (timbal di golongan I, magnesium di golongan IV).

Pertahanan terhadap keduanya sudah kita kenal: blanko, kontrol positif, dan **penegasan dengan uji kedua yang memakai prinsip berbeda**. Endapan kuning PbCrO₄ dan nyala tanpa warna khas, atau endapan merah Ni(DMG)₂ dan warna hijau larutan semula, saling menguatkan karena keduanya tidak mungkin salah dengan cara yang sama. Prinsip ini, satu temuan didukung oleh dua bukti yang mandiri, adalah prinsip umum dalam sains, dari analisis kimia sampai uji klinis.

### Tempat analisis kualitatif hari ini

Laboratorium analisis modern jarang menjalankan skema golongan lengkap. Untuk menentukan unsur apa yang ada, mereka memakai spektrometri emisi atau massa plasma (ICP-OES, ICP-MS), fluoresensi sinar-X (XRF, termasuk alat genggam untuk timbal dalam cat dan tanah), atau kromatografi ion untuk anion. Alat-alat itu cepat, peka, dan mengukur banyak unsur sekaligus.

Mengapa skema klasik tetap diajarkan? Ada tiga alasan yang kuat. Pertama, ia adalah **laboratorium kesetimbangan**: setiap langkahnya memaksa kita memakai *K*sp, pH, kompleks, dan redoks secara nyata, pada endapan yang dapat dilihat. Kedua, ia melatih **cara berpikir**: merancang urutan percobaan, menafsirkan hasil negatif dengan hati-hati, memeriksa kesesuaian, dan menulis kesimpulan yang tidak melampaui bukti. Ketiga, reaksi-reaksinya tetap dipakai: dalam uji lapangan dan kit, dalam penyiapan sampel sebelum pengukuran instrumen (pengendapan, penopengan, pemisahan matriks), dan, seperti yang akan kita lihat di bab berikutnya, dalam analisis **kuantitatif** yang paling teliti.

::: {.kuis}
**Kuis cepat 6.13**

(a) Sebuah uji bintik mempunyai batas identifikasi 1 µg dengan tetes 0,05 mL. Hitung p*D*-nya. (b) Untuk menyaring sumur terhadap ambang 10 µg/L, mana yang lebih berbahaya: positif palsu atau negatif palsu? Mengapa?
:::

## Menuju bab berikutnya

Kita kembali ke botol cairan jernih dari sumur di awal bab. Dengan skema golongan, uji anion, dan uji lapangan, kita sekarang dapat menjawab pertanyaan "apa isinya?": misalnya, air itu ternyata mengandung arsen, sedikit timbal, kalsium dan magnesium dalam jumlah biasa, serta sulfat dan nitrat. Tetapi jawaban itu belum cukup untuk memutuskan apa pun. Petugas kesehatan akan segera bertanya: **berapa banyak?** Arsen 5 µg/L dan 500 µg/L sama-sama "terdeteksi", tetapi yang pertama di bawah pedoman WHO dan yang kedua berbahaya.

Bab berikutnya memulai analisis **kuantitatif** dengan cara yang paling langsung: menimbang. Banyak reaksi yang baru saja kita pakai untuk mengenali ion juga dapat dipakai untuk mengukurnya. AgCl yang menegaskan perak dapat ditimbang untuk menentukan klorida; BaSO₄ yang tidak larut dalam HCl dapat ditimbang untuk menentukan sulfat; Ni(DMG)₂ yang merah stroberi dapat ditimbang untuk menentukan nikel; MgNH₄PO₄ dan CaC₂O₄ dapat dipijarkan lalu ditimbang. Tetapi tuntutannya jauh lebih berat. Dalam analisis kualitatif, endapan cukup "kelihatan"; dalam **gravimetri**, endapan harus mengandung **semua** analit, **hanya** analit, dalam bentuk yang komposisinya pasti dan dapat disaring.

Pertanyaan-pertanyaan yang kita sentuh sekilas di bab ini menjadi pusat perhatian: mengapa endapan yang dibentuk panas dan perlahan lebih kasar (pengendapan homogen dengan tioasetamida memberi petunjuk), mengapa endapan membawa pengotor dari larutan (kopresipitasi), bagaimana mencuci endapan tanpa melarutkannya (Contoh 6.2 dan ion senama), dan bagaimana memanaskan endapan sampai komposisinya tetap. Semuanya kembali ke kesetimbangan dan laju yang sudah kita kenal, kini dengan satu tuntutan tambahan: **ketelitian sampai beberapa bagian per seribu**.
