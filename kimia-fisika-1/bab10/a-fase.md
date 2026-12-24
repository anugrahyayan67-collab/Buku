# Bab 10 Fase zat murni

Dua silinder berpiston berisi es kering, yaitu karbon dioksida padat. Piston pertama menjaga tekanan 1 atm, piston kedua menjaga tekanan 10 bar. Keduanya mula-mula bersuhu −100 °C, lalu dipanaskan perlahan. Dalam silinder pertama, padatan menyusut dan silinder dipenuhi gas pada −78,5 °C. Tidak ada setetes pun cairan yang terlihat. Dalam silinder kedua, padatan yang sama meleleh pada sekitar −56,5 °C, menjadi cairan bening, dan baru mendidih pada −40 °C. Zatnya sama, pemanasannya sama, dan satu-satunya yang berbeda adalah tekanannya.

![Gambar 10.1 Karbon dioksida yang dipanaskan pada dua tekanan. Ikuti setiap baris dari kiri ke kanan dan perhatikan di mana warnanya berganti. Pada 10 bar ada dua pergantian, sedangkan pada 1 atm hanya satu.](fig/dua-tekanan.png){width=90%}

Air memperlihatkan gejala yang serupa di dapur. Di rumah yang terletak dekat permukaan laut, air mendidih pada sekitar 100 °C. Di puncak Semeru, air dalam panci yang sama sudah mendidih pada sekitar 88 °C, sehingga mi instan perlu waktu lebih lama untuk matang. Panci presto bekerja ke arah sebaliknya. Tekanan di dalamnya sekitar dua kali tekanan udara, dan air di sana tetap cair sampai sekitar 120 °C. Jadi titik didih baru mempunyai arti yang lengkap setelah kita menyebutkan tekanannya.

Bekal untuk memahami semua itu sudah kita miliki. Di Bab 9 kita melihat bahwa pada suhu dan tekanan tetap, proses spontan menurunkan energi Gibbs. Kita juga tahu bagaimana energi Gibbs molar berubah bila suhu atau tekanan digeser. Di bab ini kedua pengetahuan itu kita gabungkan. Mula-mula kita membandingkan energi Gibbs molar dua fase dan mencari titik potongnya. Kemudian kita mengikuti ke mana titik potong itu bergeser ketika tekanan berubah, dan kemiringan pergeserannya memberi kita persamaan Clapeyron. Dari situ kita dapat menggambar peta fase air dan karbon dioksida, lalu menjelaskan mengapa es kering tidak meleleh di atas meja.

::: {.kuis}
**Pertanyaan pembuka**

1. Mengapa karbon dioksida mempunyai fase cair pada 10 bar, tetapi tidak pada 1 atm?
2. Mengapa air mendidih pada suhu yang lebih rendah di puncak gunung, dan dapatkah suhunya dihitung?
3. Mengapa es mencair bila ditekan, sedangkan kebanyakan padatan justru makin sukar meleleh?
4. Bila dua fase setimbang, apa sebenarnya yang sama di antara keduanya?
5. Apakah setiap zat yang dipanaskan terus pada akhirnya mendidih?
6. Mengapa es, air, dan uap air murni hanya dapat setimbang bertiga pada satu suhu dan satu tekanan?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Mengenali banyaknya fase dalam suatu sistem dan membedakan fase stabil dari fase metastabil.
2. Memakai energi Gibbs molar untuk menentukan fase yang stabil pada suhu dan tekanan tertentu.
3. Menjelaskan arti potensial kimia zat murni dan menurunkan syarat dua fase setimbang.
4. Menurunkan persamaan Clapeyron dan memakainya untuk menghitung pergeseran titik leleh.
5. Memakai persamaan Clausius–Clapeyron untuk menghitung tekanan uap, titik didih, dan entalpi penguapan, beserta batas berlakunya.
6. Membaca diagram fase air dan karbon dioksida, lalu meramalkan apa yang terjadi sepanjang sebuah lintasan.
7. Menjelaskan arti titik tripel, titik kritis, dan fluida superkritis.
8. Memakai aturan fase untuk menghitung derajat kebebasan zat murni.
9. Membedakan transisi fase orde pertama dari transisi tanpa kalor laten.
:::

::: {.mat}
**Prasyarat**

Dari Bab 9 kita memerlukan dua kemiringan. Bila suhu naik pada tekanan tetap, energi Gibbs molar turun dengan kemiringan $(\partial G_\text{m}/\partial T)_p = -S_\text{m}$ (subbab 9.5). Bila tekanan naik pada suhu tetap, energi Gibbs molar naik dengan kemiringan $(\partial G_\text{m}/\partial p)_T = V_\text{m}$ (subbab 9.9). Dari Bab 8 kita memakai entropi perubahan fase, $\Delta_\text{trs}S = \Delta_\text{trs}H/T_\text{trs}$, serta aturan Trouton (subbab 8.5). 

**Membaca kemiringan.** Tanda kurung dengan huruf kecil di bawahnya, seperti $(\partial G_\text{m}/\partial T)_p$, menyatakan kemiringan yang diukur sambil menjaga besaran di luar kurung tetap. Misalkan entropi molar suatu zat 40 J K⁻¹ mol⁻¹. Bila suhunya dinaikkan 1 K pada tekanan tetap, energi Gibbs molarnya turun sekitar 40 J mol⁻¹. Bila volume molarnya 20 cm³ mol⁻¹, yaitu $2{,}0\times10^{-5}$ m³ mol⁻¹, setiap tambahan 1 bar atau $10^5$ Pa menaikkan energi Gibbs molarnya 2,0 J mol⁻¹. Kedua hitungan kecil ini akan kita pakai berulang kali.

**Logaritma dan pangkatnya.** Bila $\ln x = y$, maka $x = e^y$. Logaritma selalu diambil dari bilangan tanpa satuan, misalnya perbandingan dua tekanan. Nilainya positif bila perbandingan itu lebih besar dari satu dan negatif bila lebih kecil dari satu.
:::

::: {.strategi}
**Jalur baca**

**Pembacaan pertama.** Ikuti subbab 10.1 sampai 10.5 berurutan, karena setiap subbab memakai hasil sebelumnya. Kita membandingkan dua fase, mencari syarat keduanya setimbang, mengikuti kesetimbangan itu ketika tekanan berubah, lalu mengumpulkan semuanya dalam satu peta. Teruskan ke bagian awal 10.6 dan ke 10.7. Kotak *Lebih dalam*, pengukuran tekanan uap di 10.4, dan perbandingan antarzat di akhir 10.5 aman dilewati dahulu.

**Pendalaman.** Subbab 10.8 menggolongkan transisi yang tidak mempunyai kalor laten. Bab 11 dan 12 tidak memerlukannya. Kembalilah ke sana sesudah kamu dapat menjelaskan mengapa kurva $G_\text{m}$ patah di titik leleh.

**Pencarian kembali.** Bila kelak kamu memerlukan titik didih pada tekanan lain, lihat Contoh 10.11. Untuk kemiringan garis batas, lihat Contoh 10.6. Untuk memeriksa apakah cairan masih ada di dalam wadah tertutup, lihat Contoh 10.5.

**Cek setelah contoh.** Setiap kali memperoleh titik didih atau titik leleh pada tekanan baru, periksa arahnya. Tekanan yang lebih tinggi harus menggeser kesetimbangan ke fase yang volume molarnya lebih kecil. Bila hasilmu berlawanan, periksa tanda logaritma atau tanda perubahan volumenya.
:::

## 10.1 Fase dan metastabilitas

Masukkan tiga bongkah es ke dalam segelas air. Ada tiga bongkah yang terpisah, tetapi semuanya mempunyai massa jenis, susunan kristal, dan entropi molar yang sama. Bila kita ingin mengetahui apakah es akan mencair, kita cukup membandingkan sifat es dengan sifat air. Banyaknya bongkah tidak masuk ke dalam perbandingan itu.

Bagian sistem yang susunan kimia dan keadaan fisisnya seragam, serta terpisah dari bagian lain oleh batas yang jelas, disebut **fase**. Es di dalam gelas tadi merupakan satu fase, berapa pun banyaknya bongkah, dan air di sekelilingnya merupakan fase kedua. Udara adalah satu fase walaupun berisi banyak zat, karena gas-gas di dalamnya bercampur sampai skala molekul. Air dan minyak yang terpisah merupakan dua fase cair.

Satu zat murni dapat mempunyai lebih dari satu fase padat. Bentuk kristal yang berbeda dari zat yang sama disebut **polimorf**, atau alotrop bila zatnya berupa unsur. Karbon mempunyai grafit dan intan. Belerang mempunyai bentuk rombik dan monoklin. Pada tekanan tinggi, molekul air pun dapat tersusun menjadi beberapa bentuk es yang berbeda. Setiap bentuk mempunyai sifatnya sendiri, sehingga kita menghitungnya sebagai fase tersendiri.

::: {.contoh}
**Contoh 10.1 · Menghitung fase**

Berapa banyak fase dalam setiap sistem berikut? (a) Segelas es teh dengan tiga bongkah es, tanpa memperhitungkan udara. (b) Campuran serbuk besi dan serbuk belerang. (c) Kuningan yang tembaga dan sengnya larut sempurna satu sama lain dalam keadaan padat. (d) Air dan minyak goreng yang dikocok kuat sehingga tampak keruh.

**Penyelesaian.** (a) Dua, yaitu larutan teh dan es. Banyaknya bongkah tidak berpengaruh.

(b) Dua. Setiap butir tetap berupa besi atau belerang, walaupun kedua serbuk itu tampak tercampur.

(c) Satu. Atom tembaga dan seng bercampur di dalam kristal yang sama, sehingga susunannya seragam sampai skala atom.

(d) Dua. Kocokan hanya memecah minyak menjadi tetes-tetes kecil, dan bagian dalam setiap tetes tetap berupa minyak.

**Memahami hasil.** Mata kita mudah tertipu. Emulsi pada (d) tampak seragam padahal terdiri atas dua fase, sedangkan kuningan berisi dua logam tetapi hanya satu fase. Yang menentukan adalah keseragaman pada skala molekul.
:::

### Fase mana yang stabil?

Perubahan dari satu fase ke fase lain disebut **transisi fase**. Peleburan, penguapan, penyubliman, dan perubahan bentuk kristal termasuk di dalamnya. Pada tekanan tertentu, dua fase dapat setimbang pada satu suhu yang disebut **suhu transisi**, $T_\text{trs}$. Untuk tekanan 1 atm, suhu transisi cair–gas disebut titik didih normal dan suhu transisi padat–cair disebut titik leleh normal. Bila tekanannya 1 bar, kita menyebutnya titik didih standar. Untuk air, titik didih standarnya 99,6 °C, sedikit di bawah titik didih normalnya.

Mengapa es stabil pada −10 °C dan air cair stabil pada +10 °C? Pada suhu dan tekanan tetap, perubahan spontan menurunkan energi Gibbs. Untuk zat murni dalam satu fase, energi Gibbs sebanding dengan jumlah zatnya, $G = nG_\text{m}$. Sekarang bandingkan dua keadaan untuk satu mol H₂O pada suhu dan tekanan yang sama, yaitu semuanya es atau semuanya air. Bila $G_\text{m}$ es lebih rendah, setiap mol yang berpindah dari air ke es menurunkan energi Gibbs sistem. Penurunan itu baru berhenti ketika semua zat berada dalam fase yang $G_\text{m}$-nya paling rendah. Fase itu disebut fase **stabil** pada suhu dan tekanan tersebut.

Gambar 10.2 memperlihatkan perbandingan itu untuk es dan air pada 1 atm. Kedua garis turun ketika suhu naik karena kemiringannya $-S_\text{m}$ dan entropi molar selalu positif. Entropi molar air cair lebih besar daripada entropi molar es, selisihnya 22 J K⁻¹ mol⁻¹. Artinya, untuk setiap kenaikan 1 K, garis air turun 22 J mol⁻¹ lebih banyak daripada garis es. Di sebelah kiri titik potong garis es berada di bawah, dan di sebelah kanannya garis air yang berada di bawah. Titik potongnya jatuh pada 0 °C.

![Gambar 10.2 Energi Gibbs molar es dan air cair di sekitar 0 °C pada 1 atm, dihitung dengan entropi molar yang dianggap tetap. Nilai pada 0 °C dijadikan nol supaya selisihnya mudah dibaca. Garis yang lebih rendah menunjukkan fase yang stabil.](fig/gibbs-es-air.png){width=78%}

Pada −10 °C, garis air berada 220 J mol⁻¹ di atas garis es. Apakah itu berarti air pada −10 °C pasti membeku saat itu juga? Pengalaman menunjukkan bahwa tidak selalu begitu. Air yang bersih dalam wadah yang licin dapat didinginkan jauh di bawah 0 °C dan tetap cair. Air seperti ini disebut **dingin-lewat**.

Keadaan air tersebut dinamakan **metastabil**. Energi Gibbs molarnya lebih tinggi daripada fase lain yang tersedia, tetapi ada penghalang yang menahan perubahannya. Untuk membeku, sejumlah molekul mula-mula harus membentuk butir kristal yang sangat kecil. Hampir semua molekul pada butir sekecil itu berada di permukaan dan berikatan dengan lebih sedikit tetangga daripada molekul di bagian dalam. Pembentukan permukaan ini memerlukan energi Gibbs, dan biayanya lebih besar daripada keuntungan yang diperoleh dari sedikit molekul di bagian dalam. Debu, goresan pada wadah, atau sebutir es yang ditambahkan menyediakan tempat awal, sehingga penghalang itu dapat dilewati. Subbab 18.5 akan menghitung ukuran inti yang diperlukan.

::: {.contoh}
**Contoh 10.2 · Air dingin-lewat**

Hitung perubahan energi Gibbs molar saat air dingin-lewat membeku pada −10 °C dan 1 atm. Pakai $\Delta_\text{fus}H = 6{,}01$ kJ mol⁻¹ dan titik leleh 273,15 K. Anggap entalpi dan entropi peleburan tidak berubah terhadap suhu.

**Perkiraan.** Pada 0 °C nilainya nol. Pada −10 °C es sudah stabil, sehingga pembekuan harus mempunyai ΔG negatif. Selisih entropi 22 J K⁻¹ mol⁻¹ dikalikan 10 K memberi sekitar 220 J mol⁻¹.

**Penyelesaian.** Hitung dahulu peleburannya. Pada titik leleh ΔG nol, sehingga $\Delta_\text{fus}S = \Delta_\text{fus}H/T_\text{f}$. Pada suhu lain,

$$
\Delta_\text{fus}G = \Delta_\text{fus}H - T\frac{\Delta_\text{fus}H}{T_\text{f}} = \Delta_\text{fus}H\left(1 - \frac{T}{T_\text{f}}\right) .
$$

Untuk $T = 263{,}15$ K,

$$
\Delta_\text{fus}G = (6010\ \text{J mol}^{-1})\left(1 - \frac{263{,}15}{273{,}15}\right) = +220\ \text{J mol}^{-1} .
$$

Pembekuan adalah proses kebalikannya, sehingga perubahan energi Gibbs molarnya −220 J mol⁻¹.

**Memahami hasil.** Tanda negatif sesuai dengan perkiraan. Kita perlu menguji anggapan bahwa ΔH dan ΔS tetap. Kapasitas kalor molar air sekitar 37 J K⁻¹ mol⁻¹ lebih besar daripada es, dan bila selisih itu diperhitungkan dengan cara subbab 8.4, hasilnya menjadi −213 J mol⁻¹. Galat akibat anggapan tadi sekitar 3 %. Nilai ini memberi tahu kita arah perubahannya. Kapan pembekuan dimulai bergantung pada terbentuknya inti kristal, dan hal itu tidak dapat dibaca dari ΔG.
:::

Perubahan antara dua fase padat mengikuti aturan yang sama. Timah putih, bentuk logam yang dipakai pada solder, stabil di atas 13,2 °C. Di bawah suhu itu, timah abu-abu yang rapuh menjadi fase stabil. Perubahannya berlangsung lambat. Pada timah yang cukup murni dan disimpan lama dalam cuaca dingin, bercak abu-abu dapat muncul lalu menyebar sampai benda itu hancur menjadi serbuk. Gejala ini dikenal sebagai **wabah timah**.

::: {.contoh}
**Contoh 10.3 · Wabah timah**

Untuk timah putih → timah abu-abu, $\Delta_\text{trs}H = -2{,}09$ kJ mol⁻¹ dan suhu transisinya 13,2 °C (286,35 K). (a) Hitung $\Delta_\text{trs}S$. (b) Hitung $\Delta_\text{trs}G$ pada −30 °C. (c) Fase mana yang stabil pada 25 °C?

**Perkiraan.** Perubahan ini melepaskan kalor dan terjadi ketika suhu turun, sehingga entropinya harus berkurang. Pada −30 °C kita berada di bawah suhu transisi, jadi ΔG semestinya negatif. Pada 25 °C tandanya harus berbalik.

**Penyelesaian.** (a) Pada suhu transisi ΔG = 0, sehingga

$$
\Delta_\text{trs}S = \frac{\Delta_\text{trs}H}{T_\text{trs}} = \frac{-2090\ \text{J mol}^{-1}}{286{,}35\ \text{K}} = -7{,}30\ \text{J K}^{-1}\,\text{mol}^{-1} .
$$

(b) Dengan ΔH dan ΔS yang dianggap tetap,

$$
\Delta_\text{trs}G = -2090\ \text{J mol}^{-1} - (243{,}15\ \text{K})(-7{,}30\ \text{J K}^{-1}\,\text{mol}^{-1}) = -315\ \text{J mol}^{-1} .
$$

(c) Pada 298,15 K, perhitungan yang sama memberi $\Delta_\text{trs}G = +86$ J mol⁻¹. Perubahan ke timah abu-abu tidak spontan, sehingga timah putih yang stabil.

**Memahami hasil.** Timah abu-abu mempunyai entalpi yang lebih rendah sekaligus entropi yang lebih rendah. Pada suhu rendah selisih entalpi lebih menentukan, sedangkan pada suhu tinggi suku $T\Delta S$ menjadi lebih besar. Persaingan yang sama terjadi antara es dan air. Selisih energi Gibbs di sini hanya beberapa ratus joule per mol dan atom harus berpindah di dalam padatan, jadi tidak mengherankan bila perubahannya lambat.
:::

### Fase metastabil di sekitar kita

Cairan juga dapat bertahan di atas titik didihnya. Air yang dipanaskan perlahan dalam gelas yang sangat licin dapat melewati 100 °C tanpa satu gelembung pun. Kesulitannya mirip dengan pembekuan. Gelembung yang baru lahir sangat kecil, dan permukaan cairan di sekelilingnya menekan ke dalam seperti selaput balon. Untuk gelembung berjari-jari seperseribu milimeter, tekanan tambahan itu sekitar 1,2 bar (subbab 18.2). Uap di dalamnya harus melawan tekanan udara sekaligus tekanan tambahan tersebut, sehingga pada 100 °C gelembung sekecil itu langsung terhimpit.

Cairan seperti ini disebut **lewat panas**. Ketika akhirnya ada tempat untuk memulai gelembung, energi yang telah tersimpan dipakai untuk menguapkan banyak cairan sekaligus. Di laboratorium, isi labu dapat menyembur. Batu didih mencegahnya dengan menyediakan tempat awal. Pori-porinya menyimpan sedikit udara, dan gelembung uap dapat tumbuh dari sana tanpa harus melewati ukuran yang sangat kecil. Penalaran yang sama menjelaskan mengapa batu didih dimasukkan sebelum pemanasan. Pada cairan yang sudah lewat panas, tempat awal itu justru memicu penguapan serentak. Uraian ini menerangkan sebabnya. Untuk bekerja di laboratorium, ikuti prosedur keselamatan yang berlaku di sana.

Fase padat yang metastabil dapat bertahan jauh lebih lama, karena atom atau molekulnya sukar berpindah. Intan pada tekanan udara mempunyai energi Gibbs molar 2,9 kJ mol⁻¹ lebih tinggi daripada grafit. Perubahannya spontan menurut termodinamika, tetapi pada suhu kamar tidak dapat kita amati. Dalam industri obat, polimorf yang metastabil kadang dipilih karena lebih cepat larut. Pembuatnya harus memastikan bahwa bentuk itu tidak berubah selama disimpan. Jadi ada dua pertanyaan yang harus dijawab dengan data yang berbeda. Ke mana zat cenderung berubah kita baca dari $G_\text{m}$, sedangkan berapa lama perubahan itu berlangsung harus dipelajari melalui lajunya.

### Dua waktu yang berbeda dalam percobaan yang sama

Dalam suatu rekaman video, dua tetes air yang tampak serupa didinginkan berdampingan sampai −5 °C. Suhu landasan kemudian dijaga tetap. Pada detik ke-18 tetes kiri mulai keruh dan dalam sekejap tampak kristal di seluruh tetes. Tetes kanan tetap bening sampai detik ke-76. Angka waktu ini kita pilih untuk membedakan dua hal yang dapat diukur dari rekaman.

Putar kembali video tetes kiri dengan gerak lambat. Sebagian besar dari 18 detik pertama kita habiskan untuk menunggu munculnya kristal yang dapat terus tumbuh. Sesudah itu, kita bisa mengikuti gerak batas kristal melintasi tetes. Waktu menunggu dan waktu pertumbuhan mengandung informasi yang berlainan. Sebuah kristal dapat tumbuh cepat sesudah masa tunggu yang panjang.

Mengapa awalnya begitu sulit? Pada gugus es yang baru terbentuk, molekul di bagian dalam memperoleh keuntungan energi Gibbs karena pada suhu ini es lebih stabil. Namun ada biaya untuk membentuk permukaan yang memisahkan es dari air. Bayangkan jari-jari gugus yang hampir bulat bertambah dua kali. Luas permukaannya bertambah empat kali, sedangkan volumenya bertambah delapan kali. Makin besar gugus itu, makin berarti keuntungan dari bagian dalam dibandingkan dengan biaya permukaannya. Gugus yang terlalu kecil justru lebih mudah menghilang kembali.

Perbedaan waktu pada dua tetes tadi belum memberi dua titik leleh yang berbeda. Untuk menyelidiki peran tempat kristal mulai tumbuh, kita dapat membandingkan banyak tetes pada suhu yang sama, dengan dan tanpa permukaan asing tertentu. Yang kita catat adalah bagian tetes yang masih cair dari waktu ke waktu. Dengan begitu satu tetes yang kebetulan membeku paling awal tidak menentukan kesimpulan seluruh percobaan.

::: {.kuis}
**Kuis cepat 10.1** Air dingin-lewat pada −10 °C berada dalam wadah yang terisolasi dan tiba-tiba mulai membeku. Apakah suhunya tetap −10 °C? Ke mana perginya kalor yang dilepaskan? Kapasitas kalor molar air 75,3 J K⁻¹ mol⁻¹. Taksir berapa bagian air yang membeku.
:::

## 10.2 Syarat koeksistensi

Di titik potong pada Gambar 10.2, es dan air mempunyai energi Gibbs molar yang sama. Apa yang istimewa dari keadaan itu? Untuk menjawabnya, bayangkan es dan air berada bersama dalam silinder yang suhu dan tekanannya dijaga tetap. Kita lalu memindahkan sedikit zat dari es ke air dan memeriksa apa yang terjadi pada energi Gibbs seluruh sistem.

Sebut kedua fase itu α dan β. Suhu dan tekanannya tidak berubah, jadi $G_\text{m}$ setiap fase juga tidak berubah. Yang berubah hanya jumlah zatnya. Ketika $dn$ mol berpindah dari α ke β, energi Gibbs fase α berkurang sebesar $G_\text{m}(\alpha)\,dn$, sedangkan energi Gibbs fase β bertambah sebesar $G_\text{m}(\beta)\,dn$. Perubahan totalnya adalah

$$
dG = \left[G_\text{m}(\beta) - G_\text{m}(\alpha)\right]dn . \qquad \text{(10.1)}
$$

Bila $G_\text{m}(\beta)$ lebih rendah, perpindahan dari α ke β menurunkan energi Gibbs. Selama suhu dan tekanan tetap serta hanya kedua fase ini yang bersaing, nilai terendah dicapai ketika seluruh zat sudah menjadi β. Seberapa cepat keadaan itu tercapai bergantung antara lain pada kemudahan terbentuknya inti fase baru. Itulah sebabnya air dingin-lewat tadi masih dapat bertahan. Bila $G_\text{m}(\beta)$ lebih tinggi, perpindahan berlangsung ke arah sebaliknya. Di titik potong, selisih dalam kurung sama dengan nol. Memindahkan sedikit zat ke arah mana pun tidak mengubah energi Gibbs total, sehingga kedua fase dapat setimbang bila tidak ada fase lain yang lebih stabil. Suhu dan tekanan saja belum menentukan berapa bagian yang berupa es. Jika volume total dan jumlah zat juga diketahui, kita mendapat syarat tambahan untuk menentukan pembagiannya.

::: {.inti}
**Syarat kesetimbangan dua fase zat murni.** Pada suhu dan tekanan yang sama,

$$
G_\text{m}(\alpha;\, T, p) = G_\text{m}(\beta;\, T, p) . \qquad \text{(10.2)}
$$
:::

Energi Gibbs per mol yang berpindah ini akan sangat sering kita pakai, sehingga diberi nama dan lambang sendiri. Untuk zat murni, energi Gibbs molar disebut juga **potensial kimia**, μ. Kata potensial mengingatkan kita pada ketinggian. Air mengalir dari tempat tinggi ke tempat rendah dan berhenti ketika permukaannya sama tinggi. Zat berpindah dari fase dengan μ tinggi ke fase dengan μ rendah, dan perpindahan bersihnya berhenti ketika μ kedua fase sama. Di Bab 11 kita akan memperluas pengertian ini ke campuran. Untuk seluruh bab ini, μ dan $G_\text{m}$ menyatakan hal yang sama.

### Dari titik potong ke garis pada peta

Sekarang kita dapat kembali ke dua silinder es kering. Gambar 10.3 menempatkan grafik potensial kimia karbon dioksida pada dua tekanan di atas peta suhu dan tekanannya, dengan sumbu suhu yang sama. Pada kedua grafik atas, potensial kimia setiap fase digambar terhadap potensial kimia cairannya, sehingga garis cairan mendatar di nol. Pita kuning mengikuti fase dengan μ terendah.

![Gambar 10.3 Potensial kimia karbon dioksida padat, cair, dan gas pada 10 bar (atas) dan 1 atm (tengah), beserta diagram tekanan–suhunya (bawah). Ikuti garis titik-titik dari setiap titik potong ke bawah. Titik potong itu jatuh tepat pada garis batas di peta. Grafik dihitung dengan entalpi transisi tetap dan gas ideal.](fig/pasangan.png){width=82%}

Mulailah dari grafik 10 bar. Pada suhu rendah, garis padat berada paling bawah. Di sekitar 217 K garis itu memotong garis cair, dan sesudahnya cairan yang paling rendah. Di sekitar 233 K garis gas turun sampai memotong garis cair. Dua titik potong inilah yang kita amati sebagai peleburan dan pendidihan dalam silinder kedua.

Sekarang tetaplah pada satu suhu, 217 K, dan turunkan tekanannya dari 10 bar menjadi 1 atm. Apa yang terjadi pada ketiga potensial kimia? Untuk padatan dan cairan, perubahannya $V_\text{m}\,\Delta p$. Volume molarnya hanya beberapa puluh sentimeter kubik, sehingga penurunan sekitar 9 bar mengubah keduanya beberapa puluh joule per mol, dan selisih di antara keduanya bergeser kurang dari 10 J mol⁻¹. Pada skala grafik, garis padat terhadap garis cair tampak tetap.

Gas berbeda karena volumenya ikut membesar ketika tekanan turun, jadi $V_\text{m}$ tidak dapat dianggap tetap. Dengan $V_\text{m} = RT/p$, perubahan potensial kimianya $RT\ln(p_2/p_1)$ (subbab 9.9). Pada 217 K nilainya

$$
(8{,}314\ \text{J K}^{-1}\,\text{mol}^{-1})(217\ \text{K})\ln\frac{1{,}013}{10} = -4{,}1\ \text{kJ mol}^{-1} .
$$

Pada 10 bar, gas berada sekitar 1,2 kJ mol⁻¹ di atas cairan. Sesudah tekanan diturunkan, gas berada sekitar 2,9 kJ mol⁻¹ di bawahnya. Pada suhu ketika padatan dan cairan setimbang satu sama lain, gas kini lebih stabil daripada keduanya. Titik potong gas dengan padatan sudah terjadi pada suhu yang lebih rendah, di 195 K. Sebelum suhu mencapai titik leleh, padatan sudah tidak lagi stabil.

Kesimpulan ini berlaku untuk semua suhu pada grafik tengah. Tidak ada satu bagian pun tempat garis cairan menjadi yang terendah. Itulah sebabnya cairan tidak muncul dalam silinder pertama, meskipun CO₂ cair dapat dibuat pada tekanan lain.

Persamaan (10.2) adalah satu persamaan dengan dua variabel, *T* dan *p*. Untuk setiap tekanan yang kita pilih, persamaan itu menentukan satu suhu. Kumpulan semua pasangan suhu dan tekanan tersebut membentuk **garis batas fase**, dan peta yang memuat semua garis itu disebut **diagram fase**. Di dalam daerah di antara garis-garis hanya satu fase yang stabil. Tepat pada garis, dua fase setimbang.

Tekanan juga dapat membalik kestabilan dua fase terkondensasi, meskipun pengaruhnya jauh lebih kecil. Gambar 10.4 memperlihatkan es dan air pada −1 °C. Pada 1 bar, potensial kimia air 22 J mol⁻¹ lebih tinggi daripada es, jadi es yang stabil. Volume molar es lebih besar daripada volume molar air, sehingga potensial kimia es naik lebih cepat ketika ditekan. Selisih 22 J mol⁻¹ tadi karena itu makin kecil. Di sekitar 136 bar keduanya sama, dan di atas tekanan itu air menjadi fase stabil. Jadi tekanan yang tinggi mendukung fase yang volume molarnya lebih kecil.

![Gambar 10.4 Selisih potensial kimia air dan es pada −1 °C terhadap tekanan, dihitung dengan volume molar yang dianggap tetap. Garisnya memotong nol ketika kedua fase setimbang.](fig/es-air-tekanan.png){width=78%}

::: {.contoh}
**Contoh 10.4 · Air atau uap pada 25 °C**

Pada 25 °C, $\Delta_\text{vap}G^\circ = +8{,}55$ kJ mol⁻¹ (subbab 9.9). (a) Fase mana yang stabil bila uapnya bertekanan 1 bar? (b) Hitung μ(g) − μ(l) bila tekanan uapnya 0,0100 bar. (c) Pada tekanan uap berapa kedua fase setimbang?

**Perkiraan.** Nilai positif pada 1 bar berarti gas berada di atas cairan. Menurunkan tekanan uap menurunkan μ gas, sehingga pada suatu tekanan di bawah 1 bar kedudukannya akan berbalik.

**Penyelesaian.** (a) Selisih μ(g) − μ(l) sama dengan $\Delta_\text{vap}G^\circ$, yaitu positif. Cairan yang stabil.

(b) Potensial kimia cairan hanya berubah sekitar 2 J mol⁻¹ per bar, sehingga di sini kita anggap tetap. Untuk uap ideal, $\mu(\text{g}) = \mu^\circ(\text{g}) + RT\ln(p/p^\circ)$. Jadi

$$
\begin{aligned}
\mu(\text{g}) - \mu(\text{l}) &= 8550\ \text{J mol}^{-1} + (8{,}314\ \text{J K}^{-1}\,\text{mol}^{-1})(298{,}15\ \text{K})\ln 0{,}0100\\
&= 8550\ \text{J mol}^{-1} - 11\,415\ \text{J mol}^{-1} = -2{,}87\ \text{kJ mol}^{-1} .
\end{aligned}
$$

Sekarang gas yang mempunyai potensial kimia lebih rendah, sehingga air menguap.

(c) Kesetimbangan tercapai bila selisihnya nol,

$$
p = p^\circ\exp\left(-\frac{8550}{(8{,}314)(298{,}15)}\right) = 0{,}0318\ \text{bar} .
$$

**Memahami hasil.** Nilai (c) adalah tekanan uap air pada 25 °C, dan nilai dari data uap jenuh adalah 0,0317 bar. Di atas tekanan itu uap mengembun, dan di bawahnya air menguap. Cucian menjadi kering karena tekanan parsial uap air di udara biasanya lebih rendah daripada 0,032 bar. Air dalam botol tertutup berhenti berkurang ketika tekanan uap di atasnya mencapai nilai itu.
:::

### Berapa banyak zat dalam setiap fase?

Kesamaan potensial kimia memberi tahu kita kapan cairan dan uap dapat ada bersama. Syarat itu tidak menyebut jumlah masing-masing, karena $G_\text{m}$ dihitung untuk setiap mol. Sebutir embun dan satu danau memiliki potensial kimia yang sama pada suhu dan tekanan yang sama. Untuk mengetahui jumlahnya kita memerlukan keterangan lain, yaitu jumlah zat seluruhnya dan volume wadahnya.

::: {.contoh}
**Contoh 10.5 · Sepuluh gram air dalam botol satu liter**

Botol kaku 1,000 L yang telah dikosongkan diisi 10,0 g air, lalu ditutup dan dijaga pada 25 °C. Massa jenis air jenuh 997,0 kg m⁻³ dan uap jenuhnya 0,02307 kg m⁻³. (a) Berapa massa uap di dalam botol? (b) Apa yang terjadi bila yang dimasukkan hanya 0,0150 g air?

**Perkiraan.** Seandainya seluruh botol berisi uap jenuh, massanya hanya 0,02307 g, karena 1 kg m⁻³ sama dengan 1 g L⁻¹. Jadi hampir seluruh 10 g air harus tetap cair. Untuk (b), massa yang tersedia lebih kecil daripada itu.

**Penyelesaian.** (a) Sebut massa uapnya $m_\text{g}$. Volume cairan dan volume uap harus berjumlah 1,000 L,

$$
\frac{10{,}0\ \text{g} - m_\text{g}}{997{,}0\ \text{g L}^{-1}} + \frac{m_\text{g}}{0{,}02307\ \text{g L}^{-1}} = 1{,}000\ \text{L} .
$$

Suku pertama praktis 0,010 L. Sisanya, 0,990 L, ditempati uap, sehingga $m_\text{g} = (0{,}990\ \text{L})(0{,}02307\ \text{g L}^{-1}) = 0{,}0228$ g.

(b) Uap sebanyak 0,0150 g belum cukup untuk menjenuhkan botol. Semua air menguap, dan tekanannya

$$
p = \frac{nRT}{V} = \frac{(0{,}0150/18{,}015)(8{,}314)(298{,}15)}{1{,}000\times10^{-3}}\ \text{Pa} = 2{,}06\ \text{kPa} ,
$$

lebih rendah daripada tekanan uap jenuh 3,17 kPa.

**Memahami hasil.** Pada (a), hanya 0,2 % air berupa uap, tetapi uap itu menempati 99 % volume botol. Menambahkan 10 g air lagi hampir tidak mengubah tekanannya. Pada (b) tidak ada cairan, sehingga tekanan mengikuti jumlah zat. Untuk soal seperti ini, tanyakan dahulu apakah cairannya memang ada. Hitung uap jenuh terbanyak yang dapat ditampung wadah, lalu bandingkan dengan massa yang tersedia.
:::

::: {.dalam}
**Lebih dalam: bila cairannya ikut ditekan.** Dalam seluruh hitungan di atas, tekanan pada cairan kita anggap tidak berpengaruh. Seberapa baik anggapan itu? Misalkan cairan ditekan oleh gas lembam yang tidak larut sehingga tekanannya naik sebesar Δ*p*. Potensial kimia cairan naik sebesar $V_\text{m}(\text{l})\,\Delta p$. Supaya tetap setimbang, potensial kimia uapnya harus naik sama besar, dan untuk uap ideal kenaikan itu $RT\ln(p'/p)$. Jadi

$$
p' = p\,\exp\left(\frac{V_\text{m}(\text{l})\,\Delta p}{RT}\right) .
$$

Untuk air pada 25 °C dengan Δ*p* = 1 bar, pangkatnya $(18{,}07\times10^{-6})(10^{5})/(2479) = 7{,}3\times10^{-4}$. Udara pada tekanan 1 bar hanya menaikkan tekanan uap air 0,07 %. Karena itu kita boleh memakai tabel tekanan uap murni untuk air yang berada di bawah udara. Pada ratusan bar pengaruhnya mulai terasa.
:::

Air dingin-lewat pada −10 °C tidak setimbang dengan es, tetapi dapat setimbang dengan uapnya sendiri. Karena μ air dingin-lewat lebih tinggi daripada μ es, uap yang setimbang dengannya juga harus mempunyai μ yang lebih tinggi. Uap mencapai μ yang lebih tinggi pada tekanan yang lebih besar. Jadi tekanan uap air dingin-lewat lebih tinggi daripada tekanan uap es pada suhu yang sama. Di subbab 10.4 kita akan menghitung selisihnya dan melihat perannya dalam pembentukan hujan.

::: {.awas}
**Setimbang tidak berarti molekulnya berhenti.** Pada kesetimbangan cair–uap, molekul terus menguap dari permukaan dan terus mengembun. Banyaknya yang berangkat dan yang kembali per detik sama besar, sehingga jumlah cairan tidak berubah. Kesamaan μ memberi tahu kita bahwa perpindahan **bersihnya** nol.
:::

### Tetes terakhir menentukan cara tekanan berubah

Dalam botol yang berisi 10 g air tadi, hanya sebagian kecil air perlu menguap untuk memenuhi ruang di atas cairan dengan uap jenuh. Sekarang bayangkan bejana berpiston yang mula-mula hampa. Kita masukkan hanya 0,0400 g air dan menjaga suhunya pada 25 °C. Piston dapat kita geser perlahan sambil menunggu kesetimbangan pada setiap langkah. Untuk volume berapa tetes terakhir tepat habis?

Mulailah dari kebutuhan uap per liter. Pada 25 °C, tekanan uap jenuh air 3,17 kPa. Pada tekanan serendah itu kita dapat memperlakukan uap sebagai gas ideal. Untuk memenuhi satu liter diperlukan

$$
n=\frac{(3{,}17\ \mathrm{kPa})(1{,}00\ \mathrm L)}
{(8{,}314\ \mathrm{kPa\,L\,mol^{-1}\,K^{-1}})(298{,}15\ \mathrm K)}
=1{,}28\times10^{-3}\ \mathrm{mol},
$$

atau sekitar 0,0230 g air. Karena volume tetes sangat kecil dibandingkan dengan satu liter, pada volume bejana 1,00 L masih tersisa kira-kira 0,017 g cairan. Ketika piston ditarik, tambahan ruang diisi oleh molekul yang menguap dari tetes itu. Tekanannya bertahan pada 3,17 kPa selama cairan masih ada.

Dengan kebutuhan uap yang sudah kita bulatkan, persediaan 0,0400 g cukup sampai volume sekitar $0{,}0400/0{,}0230=1{,}74$ L. Pada 2,00 L, seluruh air sudah menjadi uap. Massa yang diperlukan untuk mencapai kejenuhan sekarang 0,0460 g. Karena pada suhu dan volume tetap tekanan gas ideal sebanding dengan jumlah molekulnya, tekanannya hanya sekitar $3{,}17(0{,}0400/0{,}0460)\approx2{,}76$ kPa. Bila massa uap per liter disimpan tanpa pembulatan, hasilnya 2,75 kPa. Keduanya memberi kesimpulan yang sama tentang fase yang tersisa.

Pada kurva tekanan terhadap volume, kita dapat mengenali hilangnya tetes terakhir tanpa melihat ke dalam bejana. Bagian mendatar berakhir tepat ketika penambahan ruang mulai menurunkan tekanan.

::: {.kuis}
**Kuis cepat 10.2** Botol tertutup pada 25 °C berisi air, dan ruang di atasnya berisi udara 1 bar serta uap air 3,17 kPa. Apakah air di dalamnya masih menguap? Apakah jumlah air cair berubah? Apa yang terjadi bila tutupnya dibuka di ruangan yang udaranya kering?
:::
