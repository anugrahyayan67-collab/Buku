# Cara Memakai Buku Ini

Buku ini mengajak kamu belajar seperti orang yang bekerja di bengkel. Di bengkel, kita tidak mulai dengan menghafal nama alat. Kita mulai dengan benda yang perlu diperbaiki, lalu mengamatinya, menggambarnya, menebak penyebab masalahnya, dan memilih pengukuran yang bisa membuktikan tebakan itu salah. Rumus baru dipakai setelah kita tahu persis pertanyaan apa yang ingin dijawab.

Meski begitu, isi buku ini selengkap buku ajar fisika dasar untuk topik osilasi, gelombang, bunyi, dan optik gelombang. Setiap bab berisi definisi, grafik, rumus beserta asal-usulnya, satuan, asumsi, batas berlakunya model, contoh hitung, dan latihan. Bedanya ada pada urutan: masalah dulu, rumus kemudian.

Kamu akan bertemu tiga jenis teks. Ketiganya diberi label agar tidak tercampur.

::: {.naskah}
**Naskah**

Cuplikan pendek dari tulisan ilmuwan masa lalu yang benar-benar dibaca untuk buku ini. Setiap cuplikan dilengkapi judul karya, halaman atau bagian, sumber yang dibaca (cetakan asli, transkripsi, atau terjemahan), dan terjemahan bahasa Indonesia. Jika sebuah naskah tidak bisa dibuka, buku ini tidak mengutipnya.
:::

::: {.rekaan}
**Adegan rekaan**

Percakapan yang sengaja dikarang untuk membantumu ikut menyelidiki. Tokohnya bisa "kamu", seorang Penyelidik, atau teman semeja. Adegan rekaan **bukan** catatan sejarah. Isinya tidak boleh dibaca sebagai ucapan atau pikiran tokoh nyata.
:::

::: {.modern}
**Penjelasan modern**

Model, notasi, diagram, dan koreksi sebagaimana dipahami hari ini. Jika ilmuwan masa lalu memakai istilah lain atau keliru, koreksinya ada di sini, bukan dimasukkan ke mulut mereka.
:::

Selain tiga label itu, ada beberapa kotak lain:

- **Sering ketukar**: dua hal yang mirip dan sering tertukar, diletakkan dekat konsepnya.
- **Lebih dalam**: turunan atau pembuktian yang boleh dilewati pada bacaan pertama.
- **Lab**: percobaan sederhana atau simulasi PhET, selalu dengan satu hal yang diubah, satu hal yang ditahan tetap, dan satu hasil yang diamati. Setiap lab punya sketsa pengganti sehingga buku tetap bisa dipelajari tanpa internet.

Latihan di akhir bab disusun bertingkat: **contoh terbimbing** (langkahnya ditunjukkan), **variasi** (petunjuknya sedikit), dan **masalah baru** (tanpa petunjuk rumus; kamu sendiri yang memutuskan gambar, pengukuran, asumsi, dan rumus). Pembahasan diletakkan terpisah dari soal. Coba dulu sebelum membalik halaman.

Satuan yang dipakai adalah SI, dengan koma sebagai tanda desimal: 9,81 m/s², bukan 9.81. Tanda "≈" berarti "kira-kira sama dengan".

# Pembuka: Satu Tali, Dua Cara Melihat

Ikat salah satu ujung tali panjang ke tiang, pegang ujung lainnya, lalu gerakkan tanganmu naik-turun secara teratur. Sebuah pola bergelombang segera berlari menjauhi tanganmu.

Sekarang beri tanda pada tali, misalnya sepotong selotip merah, di titik yang kita sebut **P**. Lalu pilih satu **puncak**, yaitu bagian tali yang paling tinggi pada saat itu, dan ikuti puncak itu dengan matamu.

Ada dua hal yang bergerak, dan keduanya bergerak dengan cara yang sangat berbeda.

![Gambar P.1 Tiga potret tali yang sama, diambil berselang seperempat periode. Titik P (merah) hanya naik-turun di tempatnya, x = 0,20 m. Puncak yang diikuti (segitiga hijau) berpindah ke kanan sejauh 0,40 m dalam setengah periode.](fig/p1-tali.png){width=92%}

**Soal pembuka.** Pada Gambar P.1, tangan menggerakkan ujung tali dua kali naik-turun penuh setiap sekon. Jarak antara dua puncak yang berdekatan 0,80 m, dan puncak tertinggi berada 3,0 cm di atas garis lurus tali saat diam. Apa yang dilakukan titik P selama 0,25 s, dan apa yang dilakukan puncak dalam waktu yang sama?

Mari kita jawab langsung, hanya dengan membaca gambar.

**Titik P.** Pada t = 0, P berada tepat di puncak, 3,0 cm di atas garis setimbang. Seperempat periode kemudian (t = 0,125 s), P berada di garis setimbang. Setengah periode kemudian (t = 0,25 s), P berada di lembah, 3,0 cm di bawah. Selama itu, posisi P *sepanjang tali* tidak berubah: P selalu berada di x = 0,20 m. P hanya naik dan turun.

**Puncak.** Pada t = 0, puncak yang kita ikuti berada di x = 0,20 m (kebetulan bersamaan dengan P). Pada t = 0,125 s, puncak itu berada di x = 0,40 m. Pada t = 0,25 s, ia berada di x = 0,60 m. Puncak itu berpindah 0,40 m ke kanan dalam 0,25 s.

Jadi dalam 0,25 s yang sama:

- titik P menempuh perjalanan **naik-turun** dari +3,0 cm ke −3,0 cm, tanpa berpindah sepanjang tali;
- puncak menempuh perjalanan **ke kanan** sejauh 0,40 m, dengan laju 0,40 m / 0,25 s = 1,6 m/s.

Yang bergetar di tempat adalah **materi tali**. Yang berpindah adalah **pola**, yaitu bentuk tali. Puncak bukanlah benda. Puncak adalah "alamat" tempat tali kebetulan sedang paling tinggi, dan alamat itu bergeser dari satu potong tali ke potong berikutnya.

## Dua cara melihat, dua jenis grafik

Kedua gerak tadi bisa digambar, tetapi dengan dua cara yang berbeda.

**Cara pertama: potret.** Hentikan waktu dan foto seluruh tali. Hasilnya adalah grafik simpangan *terhadap posisi* (Gambar P.1). Satu potret menunjukkan bentuk tali pada satu saat. Jarak antarpuncak pada potret ini, 0,80 m, kelak kita sebut **panjang gelombang**.

**Cara kedua: rekaman satu titik.** Pandangi hanya titik P dan catat ketinggiannya dari waktu ke waktu. Hasilnya adalah grafik simpangan *terhadap waktu* (Gambar P.2). Grafik ini menceritakan riwayat satu titik. Waktu dari satu puncak ke puncak berikutnya pada grafik ini, 0,5 s, kelak kita sebut **periode**.

![Gambar P.2 Riwayat titik P: ketinggiannya terhadap waktu. Titik (a), (b), dan (c) sesuai dengan tiga potret pada Gambar P.1. Setelah 0,5 s, P kembali ke keadaan awalnya.](fig/p2-titikP.png){width=92%}

Kedua grafik berbentuk gelombang dan sekilas tampak sama. Namun sumbu mendatarnya berbeda (meter pada satu grafik, sekon pada grafik lainnya), sehingga keduanya menjawab pertanyaan yang berbeda. Banyak kesalahan dalam fisika gelombang berawal dari membaca grafik yang satu seolah-olah grafik yang lain.

::: {.ketukar}
**Sering ketukar**

*Gerak titik medium* dan *gerak pola*. Titik P bergerak naik-turun dengan laju yang terus berubah: nol di puncak dan paling cepat di garis setimbang. Pola bergerak ke kanan dengan laju tetap 1,6 m/s. Keduanya bukan besaran yang sama, dan nilainya pun berbeda.
:::

## Apa yang akan kita bangun

Seluruh buku ini adalah usaha menjawab dua pertanyaan dari Pembuka:

1. **Apa yang dilakukan satu titik yang bergetar?** Bagian I mempelajari satu benda yang bergetar, misalnya bandul atau balok pada pegas, tanpa gelombang sama sekali. Kita akan menetapkan kapan tepatnya satu getaran selesai, mengapa benda berbalik arah, dan mengapa ayunan bisa membesar atau mereda.
2. **Bagaimana getaran itu diteruskan sehingga menjadi pola yang merambat?** Bagian II menyambungkan banyak titik yang bergetar menjadi tali. Kita akan melihat bahwa laju pola 1,6 m/s pada soal pembuka sama dengan jarak antarpuncak dikali banyaknya getaran per sekon (0,80 m × 2 per sekon). Hubungan ini akan dibangun dari gambar, bukan dihafal. Bagian III membawa gagasan yang sama ke udara (bunyi) dan ke cahaya.

Kita mulai dari titik P saja, atau lebih tepatnya dari benda yang paling mudah diamati saat bergetar di tempat: bandul.

::: {.rekaan}
**Adegan rekaan**

*Kamu*: Kalau puncaknya berpindah ke ujung tali, berarti ada sesuatu yang sampai ke tiang, kan? Apa yang sampai ke sana?

*Penyelidik*: Coba ikat lonceng kecil di tiang. Lonceng itu berbunyi saat pola tiba, padahal tidak ada sepotong tali pun yang berpindah dari tanganmu ke tiang. Jadi yang sampai di sana bukan materi tali. Sebut saja dulu "gangguan". Nanti kita akan menghitung berapa energi yang dibawanya.

*Kamu*: Bagaimana aku tahu tali di dekat tanganku tidak ikut terseret ke tiang?

*Penyelidik*: Ukur saja. Tandai P, lalu lihat apakah tanda itu pernah bergeser sepanjang tali. Itulah gunanya selotip merah.
:::
