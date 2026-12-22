## 18.5 Pelebaran pita: persamaan van Deemter

Kita sudah dapat mengukur seberapa lebar pita ketika keluar dari kolom. Untuk mempersempitnya, kita perlu tahu apa yang melebarkannya. Ikuti sekelompok molekul yang masuk bersama dalam satu lapisan tipis. Meskipun berangkat tepat bersamaan, molekul-molekul itu tidak tiba bersamaan. Perbedaan waktu kedatangannya dapat ditelusuri ke tiga proses berikut.

1. **Lintasan ganda (difusi eddy), suku *A*.** Di antara butiran, aliran bercabang lalu bertemu lagi. Sebagian molekul menempuh jalan yang hampir lurus, sebagian lain harus memutari beberapa butir. Dalam model sederhana, sumbangan perbedaan lintasan pada *H* dianggap tetap saat aliran diubah. Pengemasan yang seragam memperkecil perbedaan itu. Pada kapiler terbuka tidak ada butiran yang harus dikitari, sehingga suku ini hilang.
2. **Difusi longitudinal, suku *B*/*u*.** Bahkan dalam satu lintasan, molekul bergerak acak. Dari pusat pita yang pekat terjadi penyebaran bersih ke bagian depan maupun belakang yang lebih encer. Makin lambat aliran, makin lama waktu yang tersedia untuk menyebar sepanjang kolom. Itulah asal hubungan terbalik dengan *u*. Gejala ini sangat terasa dalam gas karena difusi molekul dalam gas jauh lebih cepat daripada dalam cairan.
3. **Keterbatasan perpindahan massa, suku *Cu*.** Untuk mencapai bagian dalam pori atau film fase diam, lalu kembali ke aliran, molekul memerlukan waktu. Selama selang itu, molekul lain yang masih bersama aliran sudah maju. Bila aliran dipercepat, jarak yang telanjur ditempuh makin jauh. Kita dapat memperpendek waktu pertukaran dengan memakai butiran kecil atau film yang lebih tipis.

Dua proses terakhir menuntut hal yang berlawanan. Difusi longitudinal menyuruh kita mempercepat aliran, sedangkan perpindahan massa menyuruh kita memperlambatnya. Untuk melihat pada kecepatan berapa keduanya berimbang, kita nyatakan ketiga sumbangan sebagai panjang per pelat dan menjumlahkannya. Bentuk sederhana ini dikenal sebagai **persamaan van Deemter**, dari penelitian J. J. van Deemter, F. J. Zuiderweg, dan A. Klinkenberg pada 1956.

$$H = A + \frac{B}{u} + C\,u \qquad \text{(18.8)}$$

Jika *H* dalam cm dan *u* dalam cm/s, satuan *A*, *B*, dan *C* berturut-turut cm, cm²/s, dan s. Pada Gambar 18.3, mulailah dari kiri. Mula-mula penurunan *B*/*u* lebih besar daripada kenaikan *Cu*, sehingga kurva total turun. Setelah melewati titik terendah, kenaikan *Cu* lebih besar dan kurva total berbalik naik.

Tepat di minimum, kemiringan kurva total −*B*/*u*² + *C* sama dengan nol. Jadi *B*/*u* = *Cu* dan **kecepatan optimum** *u*opt = √(*B*/*C*). Kedua suku masing-masing bernilai √(*BC*), sehingga *H*min = *A* + 2√(*BC*). Suku *A* hanya mengangkat seluruh kurva. Letak minimumnya tidak bergeser ke kanan atau ke kiri, jadi *A* tidak ikut menentukan kecepatan terbaik.

![Gambar 18.3 Kurva total adalah jumlah ketiga suku pada Contoh 18.9. Di titik minimum, B/u sama dengan Cu. Kontribusi A tetap sepanjang kurva.](fig/van-deemter.png)

::: {.dalam}
**Lebih dalam: mengapa varians dijumlahkan?**

Ambil dua cara mengamati pita yang sama. Detektor yang diam mencatat sebaran waktu lewat dengan simpangan baku σ. Seandainya kita dapat memotret isi kolom sesaat sebelum pita keluar, kita akan melihat sebaran posisi dengan simpangan baku $\sigma_L$. Selama kecepatan pusat pita hampir tetap, selang waktu σ setara dengan jarak (*L*/*t*R)σ. Jadi $\sigma_L$/*L* = σ/*t*R = 1/√*N*.

$$H=\frac{L}{N}=\frac{\sigma_L^2}{L},\qquad \sigma_L^2=HL$$

Kuadrat simpangan baku posisi merupakan varians dengan satuan panjang kuadrat. Jika penyimpangan posisi akibat beberapa proses saling bebas, variansnya dapat dijumlahkan seperti pada pembahasan perambatan galat di Bab 2. Membagi setiap varians itu dengan panjang kolom memberi sumbangan masing-masing proses terhadap *H*. Di kolom nyata proses tersebut dapat saling memengaruhi, sehingga tiga suku ini merupakan model pendekatan.

Bila *H* tetap dan panjang kolom menjadi empat kali, varians posisi juga menjadi empat kali, tetapi simpangan bakunya hanya dua kali. Sementara itu, jarak antarpusat pita tumbuh empat kali. Jarak bertambah lebih cepat daripada lebar, dan inilah keuntungan memperpanjang kolom. Sebaliknya, jika kita hendak mengoreksi pelebaran oleh injektor, pipa dan detektor, ubah dahulu semua sumbangan ke varians dalam satuan yang sama, misalnya s². Untuk sumbangan yang saling bebas, kurangkan varians luar kolom dari varians terukur sebelum mengambil akar.
:::

::: {.contoh}
**Contoh 18.9 · Laju alir terbaik untuk kolom KCKT**

Untuk suatu kolom KCKT, *A* = 5 µm, *B* = 4 µm mm s⁻¹, dan *C* = 3 µm s mm⁻¹ (dengan *u* dalam mm/s). Hitung laju optimum dan *H*min, serta *H* pada 0,3; 2 dan 4 mm/s.

**Rencana.** Cari *u* saat dua suku yang berubah dengan kecepatan sama besar. Sesudah itu, hitung ketiga suku pada setiap kecepatan yang diminta. Satuan campuran dalam soal dipilih agar masing-masing suku langsung memberi µm.

**Perkiraan.** Pada laju optimum, kedua suku yang bergantung pada laju alir menyumbang sama besar terhadap tinggi pelat. Dari koefisien yang diberikan, laju itu sekitar √(4/3) atau 1,2 mm/s. Kedua suku bersama-sama menyumbang sekitar 2√12 atau 7 µm, sehingga setelah suku tetap ditambahkan kita memperkirakan tinggi pelat minimum sekitar 12 µm.

**Penyelesaian.** *u*opt = √(4/3) = **1,15 mm/s**; *H*min = 5 + 2√(4 × 3) = 5 + 6,93 = **11,9 µm**. Dengan persamaan (18.8): pada 0,3 mm/s, *H* = 5 + 13,3 + 0,9 = **19,2 µm**; pada 2 mm/s, *H* = 5 + 2 + 6 = **13,0 µm**; pada 4 mm/s, *H* = 5 + 1 + 12 = **18,0 µm**.

**Memahami hasil.** Pada kecepatan 1,15 mm/s, tinggi pelat mencapai minimum sehingga setiap sentimeter kolom memberi pelat terbanyak. Namun, kecepatan terbaik untuk efisiensi belum tentu terbaik untuk waktu. Mari kita lihat berapa efisiensi yang dikorbankan bila aliran dipercepat. Pada 2 mm/s, *H* hanya naik sekitar 9 %, sementara waktu lintas menjadi 1,15/2 ≈ 58 % dari semula. Penghematan waktu sekitar 42 % itu menarik jika tekanan masih diizinkan dan puncak yang paling berdekatan tetap terpisah.
:::

::: {.otak}
**Otak-atik · Mengalir lebih pelan, pemisahan lebih buruk?**

Naluri berkata bahwa memberi zat lebih banyak waktu di kolom akan memperbaiki kesetimbangan, sehingga aliran yang lebih lambat seharusnya selalu lebih baik. Contoh 18.9 menunjukkan sebaliknya: pada 0,3 mm/s, *H* sekitar 1,6 kali *H*min. Di mana salahnya naluri itu? Pikirkan sebelum membaca.

Naluri itu benar untuk perpindahan massa, tetapi melupakan difusi longitudinal. Memperlambat aliran menjadi separuh memang memangkas sumbangan *Cu* menjadi separuh. Akan tetapi, waktu untuk berdifusi juga menjadi dua kali sehingga varians akibat difusi longitudinal menjadi dua kali. Simpangan baku dari difusi saja bertambah dengan faktor √2. Di sebelah kiri titik minimum, kenaikan sumbangan difusi melampaui keuntungan dari perpindahan massa yang lebih baik.

Dalam gas, difusi yang cepat bekerja ke dua arah. Sepanjang kolom ia memperlebar pita, sedangkan melintasi penampang kapiler ia membantu molekul berpindah antara aliran dan film. Karena itu pilihan gas pembawa memengaruhi *B* maupun *C*. Dua kolom dengan kurva berbeda dapat memerlukan kecepatan kerja berbeda meskipun panjangnya sama.
:::

Kita juga perlu menyesuaikan kecepatan ketika mengganti ukuran butiran. Misalkan diameter butir *d*p dan koefisien difusi analit di fase gerak *D*m. Agar kolom dengan butiran berbeda dapat dibandingkan, nyatakan tinggi pelat dalam satuan diameter butir, *h* = *H*/*d*p. Bandingkan pula waktu difusi melintasi satu butir, yang besarnya seorde *d*p²/*D*m, dengan waktu yang diperlukan aliran untuk maju sejauh satu butir, *d*p/*u*. Hasil baginya adalah **kecepatan tereduksi** ν = *u* × *d*p/*D*m. Kedua besaran tereduksi ini tidak bersatuan.

Pada ν yang sama, butiran yang lebih kecil memungkinkan aliran lebih cepat. Namun celah yang harus dilalui cairan juga lebih sempit. Menurut pendekatan Darcy untuk kemasan serupa, pada porositas dan viskositas tetap penurunan tekanan Δ*P* sebanding dengan *L* × *u*/*d*p². Sebelum memilih kolom, kita perlu membandingkan keuntungan waktu dengan kenaikan tekanan ini.

::: {.contoh}
**Contoh 18.10 · Butiran 5 µm atau 1,7 µm?**

Bandingkan dua kolom yang sama-sama dikemas dengan baik (*h* = 2 pada ν = 3; *D*m = 1,0 × 10⁻⁵ cm²/s): kolom A 150 mm berisi butiran 5 µm, dan kolom B 50 mm berisi butiran 1,7 µm. Hitung *H*, *N*, *u*opt, dan *t*M masing-masing pada *u*opt, serta perbandingan tekanan yang diperlukan.

**Rencana.** Anggap ν = 3 merupakan titik optimum kedua kemasan. Gunakan *H* = *h* × *d*p dan *u*opt = ν*D*m/*d*p. Agar satuannya langsung cocok, ubah 1,0 × 10⁻⁵ cm²/s menjadi 1000 µm²/s, sebab 1 cm² = 10⁸ µm².

**Perkiraan.** Diameter butir B sekitar sepertiga diameter butir A. Bila tinggi pelat juga tinggal sepertiga, kolom yang panjangnya sepertiga tetap memberi hampir sebanyak pelat semula. Karena alirannya hampir tiga kali lebih cepat, kita mengharapkan waktu lintas sekitar sepersembilan semula.

**Penyelesaian.** Pada kolom A, *H* = 2 × 5 = **10 µm** sehingga *N* = 150 000/10 = **15 000**. Kecepatan optimumnya 3 × 1000/5 = 600 µm/s = **0,60 mm/s**. Dengan demikian *t*M = 150/0,60 = **250 s**.

Pada kolom B, *H* = 2 × 1,7 = **3,4 µm** sehingga *N* = 50 000/3,4 ≈ **14 700**. Kecepatannya 3 × 1000/1,7 ≈ 1765 µm/s = **1,76 mm/s**, dan *t*M ≈ **28,3 s**.

Untuk menghitung tekanan, kalikan nisbah panjang, nisbah kecepatan dan kuadrat nisbah terbalik diameter. Kita memperoleh Δ*P*B/Δ*P*A = (50/150) × (5/1,7) × (5/1,7)² ≈ **8,5**.

**Memahami hasil.** Jumlah pelat kedua kolom hampir sama, tetapi pada retensi yang sama analit di kolom A memerlukan waktu sekitar 250/28,3 = 8,8 kali waktu di kolom B. Harga yang dibayar adalah tekanan. Jika kolom A memerlukan 100 bar, kolom B memerlukan sekitar 850 bar. Karena itu, periksa kemampuan pompa dan batas kolom, lalu perhatikan pula pipa penghubung. Sebaran waktu tambahan beberapa detik yang kurang terasa pada kolom A dapat menyamarkan keuntungan kolom B.
:::

::: {.kuis}
**Kuis cepat 18.5**

(a) Untuk kolom KG terkemas dengan *A* = 0,10 cm, *B* = 0,25 cm²/s dan *C* = 0,010 s, hitung *u*opt dan *H*min. (b) Mengapa memperkecil diameter butir KCKT dari 5 menjadi 2 µm dapat mengurangi pelebaran akibat lintasan ganda dan perpindahan massa, tetapi menaikkan tekanan?
:::

## 18.6 Resolusi dan cara memperbaikinya

Kembali ke dua puncak yang berjarak 0,60 menit. Jika lebar alas keduanya sekitar 0,20 menit, ada cukup ruang di antara keduanya. Jika masing-masing selebar satu menit, puncak kedua sudah mulai naik selagi puncak pertama masih tinggi. Jadi, yang menentukan adalah jarak kedua pusat dibandingkan dengan lebar rata-rata puncaknya. Perbandingan tak berdimensi ini dinamakan **resolusi** *R*s. Untuk puncak 2 yang keluar kemudian, pembaginya adalah (*W*₁ + *W*₂)/2.

$$R_\text{s} = \frac{2\,(t_\text{R2} - t_\text{R1})}{W_1 + W_2} \qquad \text{(18.9)}$$

Pada Gambar 18.4 setiap puncak memiliki *W* = 4σ. Untuk *R*s = 1,0 kedua pusat berjarak 4σ, sehingga titik tengahnya berjarak 2σ dari masing-masing pusat. Dari sebaran normal, sekitar 2,28 % luas setiap puncak melewati titik tengah ke sisi tetangganya. Untuk *R*s = 1,5, jarak ke titik tengah menjadi 3σ dan bagian itu tinggal 0,135 % per puncak. Bila yang dihitung adalah luas bersama di bawah kurva yang lebih rendah di setiap posisi, kedua ekor harus dijumlahkan, masing-masing kasus memberi sekitar 4,55 % dan 0,27 % dari luas satu puncak.

Itulah dasar kebiasaan menyebut *R*s sekitar 1,5 sebagai pemisahan sampai garis dasar. Namun, patokan 1,5 itu berlaku untuk dua puncak yang sebanding. Bayangkan ekor 0,135 % dari puncak yang luasnya seribu kali luas pengotor. Luas ekor itu saja sudah 1,35 kali seluruh luas pengotor. Untuk mengukur pengotor di samping komponen utama yang sangat besar, resolusi yang diperlukan karenanya lebih tinggi.

![Gambar 18.4 Dua puncak Gauss dengan lebar dan tinggi yang sama. Garis utuh menunjukkan respons gabungan. Jarak pusat meningkat dari dua sampai enam simpangan baku. Skala kedua sumbu tetap agar kamu dapat membandingkan kedalaman lembah.](fig/resolusi.png)

Jika kedua lebar sudah diketahui, gunakan langsung persamaan (18.9). Saat merancang percobaan, kita sering baru memiliki taksiran *N*, α dan *k*. Untuk menghubungkannya dengan resolusi, tulis selisih waktu sebagai *t*M(*k*₂ − *k*₁) = *t*M × *k*₂(α − 1)/α. Pada dua puncak Gauss yang berdekatan dengan efisiensi serupa, kita dekati lebar rata-ratanya dengan lebar puncak kedua, 4*t*M(1 + *k*₂)/√*N*. Setelah *t*M dicoret, diperoleh pendekatan yang sering disebut persamaan Purnell. Persamaan ini memecah resolusi menjadi tiga faktor yang dapat diatur dengan cara berbeda.

$$R_\text{s} \simeq \frac{\sqrt{N}}{4}\cdot\frac{\alpha - 1}{\alpha}\cdot\frac{k_2}{1+k_2}\qquad \text{(18.10)}$$

Ketiga faktor di ruas kanan membantu kita memilih percobaan berikutnya. Untuk memahami pengaruh satu faktor, mula-mula kita anggap dua faktor lain tetap.

1. **Efisiensi.** Jika panjang kolom digandakan pada *H* dan *u* tetap, *N* menjadi dua kali. Resolusi hanya naik √2 kali, sedangkan waktu tunggu menjadi dua kali. Jadi, efisiensi adalah jalan yang pasti tetapi mahal.
2. **Selektivitas.** Bila α dekat satu, perubahan kecil pada α dapat mengubah pembilang α − 1 secara berarti. Inilah alasan kita mencoba jenis pelarut atau fase diam lain bila dua puncak sangat berdekatan.
3. **Retensi.** Jika *k*₂ naik dari 0,5 ke 2, faktor terakhir meningkat dari 0,333 ke 0,667. Kenaikan dari 10 ke 20 hanya mengubahnya dari 0,909 ke 0,952, sementara waktu retensi berubah dari 11 menjadi 21 kali waktu mati.

Bila kita menetapkan resolusi sasaran, kita dapat menghitung kebutuhan pelat dengan mengisolasi √*N* lalu menguadratkan kedua ruas. Untuk *k* = *k*₂, hasilnya *N* ≈ 16*R*s²[α/(α − 1)]²[(1 + *k*)/*k*]².

::: {.contoh}
**Contoh 18.11 · Resolusi dua zat dari Contoh 18.5**

Gunakan data Contoh 18.5 dan 18.7 (*t*R 5,40 dan 6,00 menit, *N* = 13 850, *k*₂ = 4,00, α = 1,143). (a) Hitung *R*s dari lebar puncak dan dari persamaan (18.10). (b) Berapa pelat yang cukup untuk *R*s = 1,5?

**Rencana.** Pakai α = 4/3,5 tanpa pembulatan. Anggap kedua puncak memiliki *N* yang sama. Bandingkan hasil bila kita memakai kedua lebar dengan hasil bila hanya lebar kedua yang dipakai.

**Perkiraan.** Selisih kedua waktu retensi 0,60 menit. Kita sudah memperoleh lebar sekitar 0,20 menit pada Contoh 18.7, sehingga resolusinya seharusnya mendekati tiga.

**Penyelesaian.** (a) Dari *W* = 4*t*R/√*N*, kita peroleh *W*₁ = 0,1835 menit dan *W*₂ = 0,2039 menit. Dengan angka sebelum pembulatan, persamaan (18.9) memberi 2 × 0,60/(0,1835 + 0,2039) ≈ **3,10**. Dalam persamaan (18.10), faktor selektivitas 1/8 dan faktor retensi 4/5. Jadi *R*s ≈ (√13 850/4) × (1/8) × (4/5) = **2,94**.

(b) Menurut pendekatan kedua, √*N* = 4 × 1,5 × 8 × 5/4 = 60 sehingga diperlukan **3600 pelat**. Jika kedua lebar tetap kita bedakan, substitusi langsung ke (18.9) memberi √*N* = 2 × 1,5 × (5,40 + 6,00)/0,60 = 57, atau **3249 pelat**.

**Memahami hasil.** Mengapa kedua cara memberi hasil berbeda? Puncak kedua sedikit lebih lebar daripada rata-rata keduanya. Menggunakannya sebagai pembagi memberi resolusi sedikit lebih rendah dan kebutuhan pelat sedikit lebih tinggi. Kesimpulan utamanya sama: resolusi sekitar 3 berlebih, sehingga kolom yang jauh lebih pendek sudah memadai. Seperempat kolom asal menyediakan sekitar 3463 pelat, di antara kedua taksiran. Pada *H* tetap, taksiran 3600 pelat setara dengan 15 × 3600/13 850 = 3,90 cm. Setelah memilih panjang yang tersedia, periksa kembali resolusi dari lebar yang benar-benar terukur.
:::

::: {.otak}
**Otak-atik · Kolom dua kali lebih panjang, atau pelarut lain?**

Dua zat keluar dengan α = 1,05 dan *R*s = 0,8. Kamu punya dua pilihan: menyambung dua kolom yang sama (*N* dua kali), atau mencoba pelarut organik lain yang mungkin menaikkan α menjadi 1,10. Mana yang lebih menjanjikan? Hitung sebelum membaca.

Dengan dua kolom yang sama pada kecepatan semula, kita memperoleh 0,8√2 = 1,13. Sebaliknya, jika *N* dan *k*₂ dapat dipertahankan saat mengganti pelarut, faktor selektivitas naik dari 0,05/1,05 ke 0,10/1,10. Kenaikan sebesar 1,91 kali ini memberi *R*s ≈ **1,53**. Untuk memperoleh kenaikan serupa hanya lewat panjang kolom, kita memerlukan sekitar 1,91² = 3,6 kali panjang awal.

Pelarut kedua layak dicoba lebih dahulu. Namun, saat membaca hasilnya, ukur kembali *k* kedua zat. Jika keduanya justru keluar bersama penanda, sebagian keuntungan dari kenaikan α dapat hilang. Perubahan viskositas juga dapat mengubah tekanan kerja dan efisiensi.
:::

Ada pertimbangan waktu yang menarik ketika kita bebas memilih panjang kolom. Untuk mencapai resolusi tertentu pada α, *H*, dan *u* tetap, jumlah pelat yang diperlukan berbanding lurus dengan [(1 + *k*)/*k*]². Karena *L* = *NH*, waktu keluar puncak kedua, (*L*/*u*)(1 + *k*), sebanding dengan (1 + *k*)³/*k*². Saat *k* sangat kecil, kita memerlukan kolom panjang. Saat *k* sangat besar, analit menghabiskan terlalu banyak waktu di fase diam.

Di antara kedua keadaan itu terdapat waktu terpendek. Turunan logaritma alami faktor waktu terhadap *k* adalah 3/(1 + *k*) − 2/*k*. Nilainya nol pada **k = 2**, negatif sebelumnya dan positif sesudahnya. Hasil ini berlaku bila panjang kolom boleh kita ubah untuk menjaga resolusi. Pada satu kolom tetap, memperkecil *k* memang mempercepat elusi, tetapi resolusinya ikut berubah.

::: {.contoh}
**Contoh 18.12 · Harga sebuah pasangan yang sulit**

Dua isomer memiliki α = 1,05. Dengan *k*₂ = 3, berapa pelat diperlukan untuk *R*s = 1,5? Berapa panjang kolom dengan *H* = 10 µm, dan berapa waktu retensinya bila *u* = 1,5 mm/s? Bagaimana jumlah pelat dan waktu bila *k*₂ = 1 atau 10?

**Rencana.** Agar ketiga pilihan dapat dibandingkan, kita pertahankan resolusi yang ingin dicapai. Untuk setiap faktor retensi, kita hitung dahulu jumlah pelat yang diperlukan dengan persamaan *N* = 16*R*s²[α/(α − 1)]²[(1 + *k*)/*k*]². Karena tinggi pelat diketahui, panjang kolomnya adalah *L* = *NH*. Dengan membagi panjang itu dengan kecepatan fase gerak, kita memperoleh waktu lintas penanda. Zat kedua tertahan lebih lama, sehingga waktu retensinya menjadi *t*R = (*L*/*u*)(1 + *k*).

**Perkiraan.** Faktor α/(α − 1) mencapai 21. Setelah dikuadratkan dan dikalikan 16 × 1,5², hasilnya sudah hampir 16 000. Untuk *k*₂ = 3 kita masih harus mengalikannya dengan (4/3)², sehingga perlu sekitar 28 000 pelat.

**Penyelesaian.** Untuk α = 1,05, faktor yang sama pada ketiga perhitungan adalah 16 × 1,5² × 21² = 15 876. Pada *k*₂ = 3 kita perlu 15 876 × (4/3)² = **28 224 pelat**. Dengan *H* = 0,010 mm, panjangnya 282,24 mm dan waktu lintas penanda 282,24/1,5 = 188,16 s. Puncak kedua keluar pada 4 × 188,16 = 752,64 s atau **12,54 menit**.

Untuk *k*₂ = 1, diperlukan 15 876 × 2² = **63 504 pelat** atau 635,04 mm. Waktu keluarnya 2 × 635,04/1,5 = 846,72 s = **14,11 menit**. Untuk *k*₂ = 10, cukup 15 876 × 1,1² ≈ **19 210 pelat** atau 192,10 mm, tetapi waktu keluarnya 11 × 192,10/1,5 ≈ 1409 s = **23,48 menit**.

**Memahami hasil.** Kolom terpendek justru membuat kita menunggu paling lama. Penanda memang cepat melintasi kolom yang pendek, tetapi zat kedua begitu lama tertahan di fase diam sehingga keuntungan itu hilang. Dari tiga pilihan tadi, *k*₂ = 3 paling dekat ke optimum dan memberi waktu tersingkat. Jika pelarut lain memberi α = 1,10 pada *k*₂ = 3, hitung lagi dengan mengganti 21 dengan 11. Kebutuhannya turun menjadi 36 × 11² × (4/3)² = 7744 pelat. Perubahan selektivitas sebesar itu jauh lebih berarti daripada menyetel retensi sedikit lebih dekat ke 2.
:::

Sejauh ini kita membahas sepasang puncak. Untuk ekstrak jamu, kita bahkan belum tahu berapa komponen yang akan keluar. Kita dapat mulai dengan memperkirakan **kapasitas puncak** *n*c, yaitu banyaknya pusat puncak yang secara ideal dapat ditempatkan dalam satu rentang waktu pada resolusi yang ditentukan.

Ambil *R*s = 1 dan anggap *N* tetap selama elusi isokratik. Di sekitar waktu *t*, lebar alas kira-kira 4*t*/√*N*. Dalam selang kecil d*t*, banyaknya jarak antarpusat yang tersedia kira-kira d*t* dibagi lebar itu. Menjumlahkan semua selang dari *t*M sampai waktu terakhir *t*maks berarti mengintegralkan (√*N*/4) d*t*/*t*. Kita tambahkan satu untuk pusat pertama di awal rentang.

$$n_\text{c} \approx 1 + \frac{\sqrt{N}}{4}\ln\frac{t_\text{maks}}{t_\text{M}} \qquad \text{(18.11)}$$

Kapasitas ini adalah batas ideal, seolah-olah semua puncak berjajar rapi. Kenyataannya puncak muncul di tempat yang tidak kita atur. Bayangkan pusat dari *m* komponen tersebar acak dan merata pada skala ln *t*, skala yang membuat lebar relatif kira-kira tetap. Dalam pendekatan Poisson dengan pengaruh tepi diabaikan, jumlah rata-rata tetangga dalam satu lebar di satu sisi sekitar *m*/*n*c. Peluang tidak ada tetangga di sisi itu sekitar exp(−*m*/*n*c).

Untuk menjadi puncak tunggal yang terpisah, sebuah pusat memerlukan ruang kosong di kedua sisi. Taksiran banyaknya puncak tunggal karenanya *m* exp(−2*m*/*n*c). Untuk menghitung kelompok, tandai saja komponen pertama tiap kelompok, yakni yang memiliki ruang kosong di kiri. Hasilnya sekitar *m* exp(−*m*/*n*c) kelompok, termasuk kelompok yang hanya berisi satu komponen.

::: {.contoh}
**Contoh 18.13 · Dua puluh komponen, berapa yang benar-benar terpisah?**

Kolom dengan *N* = 10 000 dipakai untuk ekstrak berisi 20 komponen yang tersebar acak pada skala ln *t* antara *t*M dan 10*t*M. Perkirakan kapasitas puncak, banyaknya puncak tunggal dan banyaknya puncak yang tampak bila setiap kelompok terlihat sebagai satu puncak.

**Rencana.** Hitung dulu kapasitas untuk rentang waktu yang tersedia. Sesudah itu gunakan peluang ruang kosong di dua sisi untuk puncak tunggal dan di satu sisi untuk awal kelompok.

**Perkiraan.** Dengan √*N*/4 = 25 dan ln 10 sekitar 2,3, kita memperoleh kapasitas sekitar 59 puncak. Angka ini jauh melebihi 20 komponen yang hendak dipisahkan. Namun, jika beberapa komponen keluar hampir bersamaan, sebagian puncak tetap dapat bertumpang tindih meskipun bagian lain kromatogram masih kosong.

**Penyelesaian.** Dari (18.11), *n*c ≈ 1 + 25 ln 10 = **58,56**. Jadi *m*/*n*c ≈ 0,342. Banyaknya puncak tunggal sekitar 20 exp(−0,684) ≈ **10**, sedangkan banyaknya puncak yang tampak sekitar 20 exp(−0,342) ≈ **14**.

**Memahami hasil.** Dari kira-kira 14 puncak yang terlihat, sekitar 10 mewakili satu komponen. Sepuluh komponen yang tersisa berbagi sekitar empat puncak, padahal kapasitas kolom hampir tiga kali jumlah komponennya. Angka ini merupakan rata-rata model. Perbedaan kadar, derau dan pola retensi yang berkelompok menurut keluarga kimia dapat mengubah hasil pada satu ekstrak. Karena itu, banyaknya puncak sebaiknya dibaca sebagai batas bawah banyaknya senyawa.
:::

::: {.kuis}
**Kuis cepat 18.6**

(a) Bila *R*s = 1,0 dengan kolom 10 cm, berapa panjang kolom untuk *R*s = 1,5 (dengan *H* sama)? (b) Zat 1 dan 2 memiliki *k* 0,40 dan 0,48 (α = 1,2). Faktor mana dalam persamaan (18.10) yang paling perlu diperbaiki?
:::

## 18.7 Kromatografi kertas dan lapis tipis; nilai Rf

Sekarang kembalilah ke pelat jamu. Pada kolom, kita menunggu semua zat mencapai detektor. Pada pelat, kita menghentikan aliran sebelum pelarut mencapai ujung, lalu melihat letak semua bercak sekaligus. Cara yang serupa dapat dijalankan pada kertas. Dalam **kromatografi kertas**, air yang tertahan oleh serat selulosa dapat menjadi tempat zat berpartisi dari pelarut yang merambat. Interaksi dengan selulosa sendiri juga dapat memengaruhi posisi bercak.

Pada **kromatografi lapis tipis**, pelat kaca, aluminium atau plastik menyangga lapisan tipis bahan seperti silika gel atau alumina. Celah antarbutir menarik pelarut naik secara kapiler. Agar dua jalur dapat dibandingkan, kita usahakan keduanya memulai perjalanan dari tempat yang setara.

Buat garis pensil tipis sekitar 1–1,5 cm dari tepi bawah dan totolkan larutan dalam bercak kecil. Bila perlu menambah sampel, keringkan dahulu totolan sebelumnya agar daerah awal tetap sempit. Pada Gambar 18.5 jalur ketiga berisi campuran sampel dan baku. Dengan menempatkan keduanya pada satu titik, kita lebih mudah melihat apakah bercak yang semula tampak sejajar sebenarnya sedikit terpisah.

Masukkan pelat ke bejana yang telah diseimbangkan dengan uap eluen. Jaga agar permukaan cairan berada di bawah garis awal. Begitu pelat diangkat, tandai **garis depan pelarut** sebelum cairannya menguap. Setelah pelat kering, amati warna atau gunakan cara penampakan yang sesuai. Pada pelat berindikator fluoresensi, zat yang menyerap sinar UV pada panjang gelombang penyinaran dapat tampak gelap di atas latar yang berpendar. Zat lain mungkin baru terlihat setelah diberi pereaksi penampak. Senyawa yang berfluoresensi sendiri dapat pula terlihat sebagai bercak terang di atas latar gelap.

![Gambar 18.5 Ukur dari garis awal ke pusat bercak. Bercak pada 1,6 cm dan 3,2 cm menempuh 20 % dan 40 % dari jarak yang ditempuh pelarut. Warna membedakan posisi pada skema. Posisi yang sama pada jalur baku dan sampel mendukung dugaan identitas, tetapi dua senyawa berbeda dapat bergerak bersama.](fig/klt.png)

Jarak bercak saja belum bermakna, sebab bila pelarut dibiarkan naik lebih jauh, bercak pun ikut naik. Agar hasil dari jarak pengembangan yang berbeda dapat dibandingkan, bagi jarak pusat bercak dengan jarak depan pelarut pada jalur yang sama. Keduanya diukur dari garis awal. Hasilnya disebut **faktor retardasi** *R*f.

$$R_\text{f} = \frac{\text{jarak tempuh zat dari garis awal}}{\text{jarak tempuh pelarut dari garis awal}} \qquad \text{(18.12)}$$

Bercak yang tetap di garis awal memiliki *R*f = 0, sedangkan bercak yang mengikuti depan pelarut memiliki *R*f mendekati 1. Supaya hubungan dengan kolom lebih jelas, bayangkan selama pengembangan perbandingan kecepatan zat terhadap pelarut tetap. Dalam waktu yang sama, perbandingan jarak sama dengan perbandingan kecepatan. Dari (18.1) kita pun memperoleh *R*f ≈ 1/(1 + *k*), sehingga *k* ≈ (1 − *R*f)/*R*f untuk *R*f > 0.

Di pelat nyata, laju perambatan, komposisi eluen dan kadar air lapisan dapat berubah sepanjang lintasan. Karena itu, hubungan tersebut hanya perkiraan. Agar hasil dapat diulang, catat jenis pelat, komposisi pelarut, kejenuhan bejana dan suhu. Baku pada pelat yang sama mengalami riwayat pengembangan yang lebih serupa daripada baku yang hanya kita kenal dari tabel.

::: {.contoh}
**Contoh 18.14 · Membaca pelat KLT**

Pada pelat KLT silika dengan fase gerak heksana–etil asetat, garis depan pelarut berada 8,0 cm di atas garis awal. Suatu bercak berada 3,2 cm dari garis awal. Hitung *R*f dan *k*. Bila zat lain pada pelat yang sama memiliki *R*f 0,20, hitung α kedua zat.

**Rencana.** Gunakan kedua jarak pada Gambar 18.5. Setelah mengubah *R*f menjadi taksiran *k*, tempatkan zat yang lebih tertahan di pembilang α.

**Perkiraan.** Bercak menempuh 3,2 cm ketika pelarut bergerak sejauh 8,0 cm, sehingga *R*f sekitar 0,4. Nilai ini masih di bawah setengah, jadi kita mengharapkan faktor retensi lebih besar daripada satu, sekitar 0,6/0,4 atau 1,5.

**Penyelesaian.** Dengan persamaan (18.12): *R*f = 3,2/8,0 = **0,40**; *k* = (1 − 0,40)/0,40 = **1,50**. Untuk *R*f 0,20: *k* = 0,80/0,20 = 4,00; α = 4,00/1,50 = **2,67**.

**Memahami hasil.** Bercak kedua hanya menempuh 0,20 × 8,0 = 1,6 cm. Jadi kedua pusat terpisah 1,6 cm, meskipun jarak tempuhnya berbeda dua kali dan taksiran retensinya berbeda 2,67 kali. Cukup tidaknya sela 1,6 cm itu bergantung pada lebar bercak. Perhatikan pula jalur campuran. Bercak yang tetap tunggal pada 3,2 cm masih dapat memuat dua senyawa dengan *R*f sama.
:::

Misalkan sekarang bercak yang kita inginkan terlalu dekat dengan garis awal. Pada silika, penambahan pelarut yang lebih kuat seperti etil asetat ke dalam heksana dapat membantu. Molekul etil asetat bersaing dengan analit untuk berinteraksi dengan permukaan. Akibatnya, analit lebih sering terbawa aliran dan *R*f naik.

Untuk memperkirakan berapa banyak etil asetat yang perlu ditambahkan, nyatakan retensi sebagai *R*M = log[(1 − *R*f)/*R*f] untuk 0 < *R*f < 1. Pada rentang komposisi terbatas, model Snyder–Soczewiński menghubungkan besaran ini dengan **fraksi mol** *X* pelarut yang lebih kuat. Di sini log berbasis sepuluh dan *a* merupakan intersep.

$$R_\text{M} = a - n\,\log X \qquad \text{(18.13)}$$

Kemiringan grafik *R*M terhadap log *X* adalah −*n*. Dalam model persaingan sederhana, *n* berkaitan dengan banyaknya molekul pelarut yang tergeser saat analit terjerap. Kita akan memperlakukannya sebagai parameter empiris yang dapat berupa pecahan. Nilainya perlu dicari untuk analit, pelat dan pasangan pelarut yang digunakan.

::: {.contoh}
**Contoh 18.15 · Dua pelat percobaan untuk memilih fase gerak**

Pada silika, produk sintesis memiliki *R*f 0,15 dengan etil asetat 10 % (fraksi mol, dalam heksana) dan *R*f 0,35 dengan etil asetat 20 %. Untuk kolom kilat diinginkan *R*f 0,30. Berapa fraksi etil asetat yang diperlukan?

**Rencana.** Hitung *R*M kedua pelat, tentukan *n* dan *a* persamaan (18.13), lalu selesaikan untuk *X* pada *R*M sasaran.

**Perkiraan.** *R*f 0,30 sedikit di bawah 0,35; komposisinya sedikit di bawah 20 %, mungkin 17–18 %.

**Penyelesaian.** Pelat pertama memberi *R*M = log(0,85/0,15) = 0,7533 dan pelat kedua memberi log(0,65/0,35) = 0,2688. Selisih kedua nilai log *X* adalah log(0,20/0,10) = 0,3010. Maka *n* = (0,7533 − 0,2688)/0,3010 ≈ **1,61**. Karena log 0,10 = −1, intersepnya *a* ≈ 0,7533 − 1,609 ≈ −0,856.

Sasaran *R*f = 0,30 setara dengan *R*M = log(0,70/0,30) = 0,3680. Dari log *X* = (*a* − *R*M)/*n* diperoleh log *X* ≈ −0,761 sehingga *X* ≈ **0,174**.

**Memahami hasil.** Untuk setiap satu mol campuran, taksiran kita memerlukan 0,174 mol etil asetat dan 0,826 mol heksana. Satu mol etil asetat dan satu mol heksana menempati volume yang berbeda. Jika kita hendak menakar kedua cairan berdasarkan volume, kalikan jumlah mol masing-masing dengan massa molarnya untuk memperoleh massa, lalu bagi massa itu dengan massa jenis cairan yang bersangkutan untuk memperoleh volume dalam mL. Mencampur 17,4 mL dengan 82,6 mL begitu saja akan memberi komposisi lain.

Dua titik percobaan selalu dapat dihubungkan dengan garis lurus, jadi hitungan ini belum teruji. Pelat ketiga pada komposisi yang kita hitung menguji garis itu sekaligus memperlihatkan apakah bercak pengotor ikut mendekati produk.
:::

Bila kedua bercak masih berimpit, kita dapat memakai **KLT dua dimensi**. Totolkan sampel dekat salah satu sudut, kembangkan, keringkan, lalu putar pelat 90° dan kembangkan dengan pelarut yang selektivitasnya berbeda. Dua zat yang sama jauh bergerak pada arah pertama kini dapat bergerak berbeda jauh pada arah kedua.

Untuk menentukan kadar, **KLT kinerja tinggi** (KLTKT atau HPTLC) menggunakan lapisan berbutir halus dan seragam. Alat penotol dapat membentuk pita awal yang sempit. Densitometer kemudian memindai pelat dengan cahaya tampak atau UV. Seperti pada kalibrasi di Bab 3, bandingkan respons terintegrasi sampel dengan respons serangkaian baku yang massanya per pita diketahui. Kalibrasi ini diperlukan karena bercak yang tampak dua kali lebih gelap belum tentu mengandung zat dua kali lebih banyak.

::: {.kuis}
**Kuis cepat 18.7**

(a) Mengapa garis awal harus berada di atas permukaan pelarut di dasar bejana? (b) Bila *R*f suatu zat 0,05, bagaimana kamu mengubah fase gerak pada KLT silika?
:::

## 18.8 Kromatografi kolom dan kilat

Misalkan pada pelat ketiga tadi produk dan pengotor sudah terpisah cukup jauh. Pelat hanya menampung sedikit zat. Jika kita memerlukan ratusan miligram produk untuk percobaan berikutnya, lebih mudah menjalankan pemisahan yang sama di dalam kolom, lalu menampung cairan yang keluar sedikit demi sedikit. Inilah tujuan **kromatografi kolom preparatif**.

Dalam kolom gravitasi, pelarut mengalir melalui lapisan silika karena perbedaan tinggi cairan. Dengan butiran yang lebih halus, aliran itu dapat menjadi sangat lambat. Pada 1978, W. C. Still dan rekan-rekannya memperkenalkan **kromatografi kilat** (*flash*) dengan bantuan tekanan untuk mengalirkan eluen melewati silika halus, misalnya 40–63 µm. Cairan yang keluar ditampung berurutan dalam sejumlah wadah. Isi setiap wadah disebut fraksi.

Untuk merencanakan penampungan, gunakan silika dan eluen yang serupa dengan yang dipakai pada KLT. Jika satu volume kolom (CV) kita ambil sebagai volume fase gerak yang dapat diakses, jumlah CV hingga pusat pita keluar adalah *Ft*R/*V*M = *t*R/*t*M = 1 + *k*. Karena 1 + *k* ≈ 1/*R*f, dari pelat kita memperoleh

$$\text{jumlah CV hingga pusat pita keluar}\approx 1/R_\text{f}.$$

Periksa definisi CV pada kartrid yang digunakan karena ada pula yang menyatakan volume geometris kemasan. Jika konvensinya sesuai, selisih sekitar satu CV atau lebih sering dipakai sebagai petunjuk awal. Untuk memutuskan fraksi mana yang dapat digabung, kita masih perlu memeriksa isinya. Sebagai titik awal, kita dapat mencoba eluen yang memberi *R*f produk sekitar 0,25–0,35. Dengan eluen itu pusat pita diperkirakan keluar setelah sekitar tiga hingga empat CV. Jika sebagian bercak sudah mendekati depan pelarut sementara yang lain hampir tidak beranjak, mulailah dengan eluen lemah untuk memisahkan kelompok pertama, lalu tingkatkan kekuatannya secara bertahap agar kelompok terakhir ikut keluar.

::: {.contoh}
**Contoh 18.16 · Dari KLT ke kolom kilat**

Pada KLT, produk sintesis memiliki *R*f 0,35 dan pengotornya *R*f 0,20 dengan heksana–etil asetat 3 : 1. Perkirakan volume kolom tempat masing-masing keluar, dan nilai apakah pemisahan di kolom kilat akan mudah.

**Rencana.** Hitung kebalikan kedua nilai *R*f sebelum mencari selisihnya. Agar bisa merencanakan penampungan, ambil contoh kartrid berisi 40 g silika dengan 1 CV = 60 mL dan setiap fraksi 20 mL.

**Perkiraan.** Bercak produk bergerak lebih jauh pada pelat daripada bercak pengotor, sehingga produk diperkirakan keluar lebih dulu dari kolom. Dengan memakai kebalikan *R*f, kita memperoleh sekitar tiga volume kolom untuk produk dan lima untuk pengotor. Jarak di antara keduanya sekitar dua volume kolom.

**Penyelesaian.** Pusat pita produk diperkirakan keluar pada 1/0,35 = **2,86 CV** atau sekitar 171 mL. Pusat pita pengotor menyusul pada 1/0,20 = **5,00 CV** atau 300 mL. Selisihnya 2,14 CV, setara dengan sekitar 129 mL atau 6,4 kali volume satu fraksi.

**Memahami hasil.** Jika penampungan dimulai saat elusi dimulai, pusat pita produk diperkirakan berada di fraksi ke-9 dan pusat pengotor dekat batas fraksi ke-15 dan ke-16. Jarak enam fraksi lebih ini menjanjikan. Namun, perkiraan tadi hanya menunjukkan letak pusat kedua pita. Lebarnya belum kita ketahui, sehingga kita belum dapat menentukan fraksi mana yang aman untuk digabung. Ekor pita produk dan bagian depan pita pengotor dapat masuk ke wadah yang sama di antara kedua pusat itu. Mulailah menampung sebelum pusat produk diperkirakan tiba. Uji fraksi berurutan dengan KLT dan pisahkan dahulu fraksi campuran dari fraksi yang hanya menunjukkan produk.
:::

Ketika jumlah sampel dinaikkan, kita sering melihat produk mulai keluar lebih awal dan menyebar ke lebih banyak wadah. Pada kadar rendah, jumlah yang terjerap *q* per satuan massa silika hampir sebanding dengan konsentrasi *C* dalam cairan. Begitu banyak tempat penjerapan terisi, tambahan konsentrasi yang sama hanya menghasilkan sedikit tambahan zat terjerap.

Kita pernah menjumpai perilaku semacam ini pada pertukaran ion di Bab 17. Untuk isoterm Langmuir *q* = *aC*/(1 + *bC*) dengan *a* dan *b* positif, kemiringannya d*q*/d*C* = *a*/(1 + *bC*)². Kemiringan ini menyatakan seberapa banyak tambahan zat yang harus tertahan ketika konsentrasi cairan naik sedikit. Makin kecil kemiringannya, makin cepat perubahan konsentrasi merambat sepanjang kolom.

Akibatnya, bagian pekat mengejar bagian encer di depannya, sedangkan bagian encer di belakang makin tertinggal. Pita pun memiliki muka yang curam dan ekor yang landai, persis seperti yang terlihat ketika kolom diberi terlalu banyak sampel. Bila kemiringan isoterm justru meningkat dengan konsentrasi, sisi depan dapat melebar dan sisi belakang menajam. Bentuk ini disebut **pengedepanan** (*fronting*). Dalam pekerjaan preparatif, kita dapat menguji beberapa beban dan menimbang produk murni yang terkumpul per jam. Pemuatan lebih besar hanya menguntungkan jika tambahan produk sepadan dengan banyaknya fraksi campuran yang harus diolah ulang.

::: {.kuis}
**Kuis cepat 18.8**

(a) Dua zat memiliki *R*f 0,50 dan 0,40. Hitung selisih CV-nya. Apakah sebaiknya fase gerak dibuat lebih lemah? (b) Mengapa sampel sering dimuat ke kolom dalam bentuk terserap pada sedikit silika kering, bukan sebagai larutan dalam pelarut kuat?
:::
