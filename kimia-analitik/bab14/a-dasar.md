# Bab 14 Dasar-dasar Pemisahan

Pada akhir tahun 1898 Marie dan Pierre Curie mengumumkan bahwa bijih uranium *pitchblende* mengandung unsur baru yang jauh lebih radioaktif dari uranium. Mereka menamainya radium. Masalahnya, tidak seorang pun pernah melihat radium. Unsur itu hanya terdeteksi sebagai keaktifan, dan kadarnya dalam bijih begitu kecil sehingga para kimiawan pada masa itu wajar bertanya apakah ia benar-benar ada. Untuk meyakinkan dunia, radium harus dipisahkan cukup murni untuk ditimbang, dan massa atomnya harus diukur.

Kesulitannya bukan hanya jumlah yang kecil. Radium sangat mirip barium: keduanya logam alkali tanah, keduanya mengendap sebagai sulfat dan karbonat, dan klorida keduanya larut dalam air. Setiap pemisahan kimia yang memisahkan barium dari unsur lain juga membawa radium bersama barium. Selama hampir empat tahun, di sebuah gudang berangin di Paris, Marie Curie mengolah berton-ton sisa bijih, lalu memisahkan radium dari barium dengan **kristalisasi bertingkat**: radium klorida sedikit kurang larut dari barium klorida dalam asam klorida, sehingga kristal yang terbentuk sedikit lebih kaya radium dari larutannya. Sedikit saja. Ia mengulanginya ribuan kali. Pada tahun 1902 ia memperoleh sekitar sepersepuluh gram radium klorida murni dan mengukur massa atom radium: 225, dekat dengan nilai modern 226.

Mengapa satu kristalisasi tidak cukup? Berapa kali harus diulang, dan apa yang menentukan angka itu? Pertanyaan ini ternyata berlaku untuk setiap pemisahan, dari penyaringan endapan sampai kromatografi modern. Bab ini membangun bahasa umum untuk menjawabnya.

Kita mulai dengan alasan pemisahan diperlukan (subbab 14.1) dan dua ukuran keberhasilannya: faktor perolehan kembali dan faktor pemisahan (subbab 14.2). Kita menggolongkan pemisahan menurut sifat fisik dan kimia yang dimanfaatkannya (subbab 14.3), lalu membahas pemisahan mekanis (subbab 14.4), pemisahan dengan pengendapan (subbab 14.5 dan 14.6), dan pemisahan dengan penguapan (subbab 14.7). Pemisahan juga dipakai untuk memekatkan analit yang terlalu encer (subbab 14.8). Bab ditutup dengan satu gambaran yang menyatukan semuanya: kesetimbangan antara dua fase yang diulang berkali-kali (subbab 14.9), gagasan yang akan kita pakai di Bab 15–18.

Satu peringatan sejak awal. Setiap pemisahan adalah **kompromi** antara dua tujuan yang bertentangan: mengambil analit sebanyak-banyaknya, dan meninggalkan pengganggu sebanyak-banyaknya. Cara yang mengambil semua analit biasanya ikut mengambil lebih banyak pengganggu, dan cara yang sangat bersih biasanya kehilangan sebagian analit. Jangan menilai pemisahan dengan satu angka saja.

::: {.kuis}
**Pertanyaan pembuka**

1. Bila suatu metode dapat menentukan Ca²⁺ dengan teliti dalam air murni, mengapa hasilnya dapat salah dalam air laut?
2. Apa beda "pemisahan" dengan "penopengan" (Bab 11), dan kapan yang satu lebih baik dari yang lain?
3. Pemisahan yang memperoleh kembali 99 % analit terdengar baik. Kapan angka itu tetap tidak cukup?
4. Mengapa endapan yang sangat halus tidak dapat dipisahkan dengan cara didiamkan, tetapi dapat dengan sentrifus?
5. Bagaimana pH dapat dipakai untuk memisahkan Fe³⁺ dari Mg²⁺ dengan pengendapan hidroksida?
6. Mengapa mengulang ekstraksi atau kristalisasi berkali-kali memperbaiki perolehan kembali, tetapi belum tentu memperbaiki kemurnian?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. menjelaskan kapan dan mengapa pemisahan diperlukan sebelum pengukuran;
2. menghitung faktor perolehan kembali, faktor pemisahan, dan galat akibat pemisahan tidak sempurna;
3. menggolongkan metode pemisahan menurut sifat yang dimanfaatkan dan memilih metode untuk suatu masalah;
4. memilih cara penyaringan dan menghitung gaya sentrifugal relatif serta laju pengendapan Stokes;
5. menghitung rentang pH untuk memisahkan ion logam sebagai hidroksida dan sulfida;
6. menjelaskan pemisahan dengan penguapan, sublimasi, dan pengabuan;
7. menghitung faktor pemekatan dan batas deteksi metode setelah pemekatan;
8. memakai nisbah distribusi untuk menghitung hasil pemisahan satu tahap dan bertahap.
:::

::: {.mat}
**Prasyarat**

Kesetimbangan kelarutan dan *K*sp (subbab 4.4–4.5); pengaruh pH pada kelarutan dan pemisahan sulfida (subbab 6.3); kopresipitasi dan kemurnian endapan (Bab 7); penopengan dan pengaturan pH pada titrasi (subbab 11.9); galat sistematis dan acak (Bab 2); batas deteksi (Bab 3). *K*sp dari Lampiran B, p*K*a dari Lampiran C.
:::

::: {.strategi}
**Jalur baca · 14.1, 14.2, 14.7**

Hampir tidak ada metode yang cukup selektif untuk mengukur analit di tengah semua pengganggunya, sehingga sering kali kita harus memisahkan dulu. Subbab 14.1 menjelaskan kapan pemisahan diperlukan, subbab 14.2 memberi dua ukuran mutunya, yaitu seberapa banyak analit yang pulih dan seberapa banyak pengganggu yang tersisih, dan subbab 14.7 membahas pemisahan lewat penguapan. Bayangkan pengganggu hilang hampir seluruhnya, tetapi sebagian analit ikut hilang, lalu catat keduanya secara terpisah.

**Cek setelah contoh.** Bandingkan fraksi analit yang pulih dengan fraksi pengganggu yang terbawa; perolehan kembali analit yang tinggi saja belum menjamin hasilnya bebas bias, karena pengganggu yang ikut terbawa tetap menambah sinyal.
:::

## 14.1 Mengapa analit harus dipisahkan

Hampir tidak ada metode pengukuran yang **spesifik**, yaitu hanya menanggapi analit dan tidak menanggapi zat lain sama sekali. Yang ada adalah metode yang **selektif**: menanggapi analit jauh lebih kuat dari zat lain. EDTA bereaksi dengan hampir semua logam (Bab 11); elektrode kalsium sedikit menanggapi magnesium (subbab 12.9); permanganat mengoksidasi apa pun yang cukup mudah dioksidasi (Bab 13). Semua zat dalam sampel selain analit disebut **matriks**, dan zat matriks yang ikut menanggapi metode disebut **pengganggu**.

Apakah pengganggu itu penting bergantung pada dua hal: seberapa kuat metode menanggapinya dibandingkan analit, dan berapa banyak pengganggu dibandingkan analit. Bila *k*I adalah tanggapan metode terhadap satu satuan pengganggu dibandingkan tanggapan terhadap satu satuan analit, galat relatif akibat pengganggu adalah

$$\text{galat relatif} \approx k_\text{I}\,\frac{C_\text{I}}{C_\text{A}}$$

Metode yang 500 kali lebih peka terhadap analit (*k*I = 0,002) terdengar sangat selektif, tetapi bila pengganggu 500 kali lebih banyak dari analit, galatnya 100 %. Inilah sebabnya analisis renik (kadar ppm atau lebih rendah) dalam matriks yang kompleks hampir selalu memerlukan pemisahan: perbandingan *C*I/*C*A dapat mencapai jutaan.

Ada tiga cara menghadapi pengganggu:

1. **Memilih metode yang lebih selektif**, bila ada.
2. **Menopeng**: mengubah pengganggu secara kimia di dalam larutan yang sama supaya tidak lagi menanggapi (sianida untuk Cu pada titrasi Ca, fluorida untuk Fe³⁺ pada iodometri). Murah dan cepat, tetapi hanya bekerja bila pengganggunya diketahui dan jumlahnya tidak terlalu besar.
3. **Memisahkan**: memindahkan analit dan pengganggu ke tempat yang berbeda (fase lain, wadah lain). Lebih lambat dan berisiko kehilangan analit, tetapi dapat mengatasi perbandingan *C*I/*C*A yang sangat besar.

Pemisahan juga diperlukan untuk dua alasan lain: **memekatkan** analit yang terlalu encer untuk diukur (subbab 14.8), dan **mengubah matriks** menjadi bentuk yang cocok untuk alat ukur (misalnya mengganti pelarut organik dengan air).

**Gangguan yang tidak berupa tanggapan.** Persamaan di atas menganggap pengganggu menambah sinyal. Banyak matriks merusak hasil dengan cara lain: ia **mengubah kepekaan** metode terhadap analit itu sendiri. Garam berkadar tinggi menekan ionisasi analit dalam nyala atau plasma, kekuatan ion yang besar mengubah koefisien keaktifan sehingga elektrode selektif ion membaca lain (subbab 12.9), dan zat organik dapat mengompleks analit sehingga sebagian tidak bereaksi dengan pereaksi. Gangguan seperti ini disebut **efek matriks**: ia mengalikan sinyal, tidak menambahkannya. Efek matriks tidak dapat dikoreksi dengan blanko. Ada tiga jalan keluar: kalibrasi dengan baku yang matriksnya disamakan (*matrix matching*), adisi standar (Bab 3 dan subbab 12.9), atau memisahkan analit dari matriksnya. Dua jalan pertama lebih murah, tetapi hanya bekerja bila efek matriksnya sama di semua sampel. Pemisahan adalah satu-satunya jalan bila matriksnya berubah-ubah dari sampel ke sampel.

**Kapan tidak perlu memisahkan?** Pemisahan selalu menambah waktu, biaya, dan risiko kehilangan analit atau kontaminasi. Ilmuwan analitik yang baik bertanya dulu: apakah gangguan itu benar-benar ada pada sampel saya, dan sebesar apa? Pertanyaan itu dijawab dengan data, bukan dugaan: bandingkan hasil kalibrasi biasa dengan adisi standar, ukur bahan acuan yang matriksnya mirip, atau ukur sampel setelah diencerkan beberapa kali. Bila pengenceran mengubah hasil yang sudah dikoreksi faktor pengenceran, ada efek matriks.

::: {.contoh}
**Contoh 14.1 · Seberapa banyak pengganggu yang harus dibuang?**

Suatu metode menanggapi pengganggu I dengan *k*I = 0,002. Dalam sampel, *C*I/*C*A = 500. (a) Berapa galat tanpa pemisahan? (b) Berapa bagian pengganggu yang boleh tersisa agar galat akibat pengganggu kurang dari 0,1 %?

**Perkiraan.** (a) 0,002 × 500 = 1, yaitu 100 %. (b) Galat harus turun seribu kali, jadi hanya sekitar satu per seribu pengganggu yang boleh tersisa.

**Penyelesaian.** (a) Galat = 0,002 × 500 = **100 %**: hasil analit dua kali nilai sebenarnya. (b) Bila fraksi pengganggu yang tersisa *R*I, galat = 0,002 × 500 × *R*I < 0,001, sehingga ***R*I < 1 × 10⁻³**: pemisahan harus membuang lebih dari 99,9 % pengganggu.

**Memahami hasil.** Pemisahan yang terdengar "hampir sempurna" (99 % pengganggu terbuang) masih menyisakan galat 1 %. Syarat pemisahan tidak ditentukan oleh pemisahan itu sendiri, tetapi oleh **metode pengukuran sesudahnya** dan oleh **sampel**: metode yang lebih selektif atau sampel dengan pengganggu lebih sedikit memerlukan pemisahan yang jauh lebih longgar.
:::

::: {.kuis}
**Kuis cepat 14.1**

(a) Bedakan metode spesifik dan selektif, dan berikan satu contoh metode yang mendekati spesifik. (b) Mengapa penopengan sering gagal bila pengganggu ada dalam jumlah sangat besar?
:::

## 14.2 Faktor perolehan kembali dan faktor pemisahan

Keberhasilan pemisahan diukur dengan dua bilangan. **Faktor perolehan kembali** (*recovery*) analit A adalah fraksi analit yang benar-benar terbawa ke bagian yang diukur:

$$R_\text{A} = \frac{Q_\text{A}}{Q_\text{A}^\circ} \qquad \text{(14.1)}$$

dengan *Q*A° jumlah analit semula dan *Q*A jumlah sesudah pemisahan. Faktor perolehan kembali pengganggu *R*I didefinisikan sama. **Faktor pemisahan** menyatakan berapa banyak pengganggu yang ikut terbawa dibandingkan analit:

$$S_\text{I,A} = \frac{R_\text{I}}{R_\text{A}} \qquad \text{(14.2)}$$

Pemisahan ideal mempunyai *R*A = 1 dan *S*I,A = 0. Dalam praktik, galat relatif total adalah jumlah dua suku, satu dari analit yang hilang dan satu dari pengganggu yang ikut:

$$E = (R_\text{A} - 1) + S_\text{I,A}\,k_\text{I}\,\frac{C_\text{I}^\circ}{C_\text{A}^\circ} \qquad \text{(14.3)}$$

Suku pertama selalu negatif (analit hilang), suku kedua selalu positif (pengganggu ikut). Kedua suku dapat saling meniadakan sebagian secara kebetulan, sehingga hasil yang "tepat" tidak membuktikan bahwa pemisahannya baik.

Persyaratan *R*A bergantung pada kadar analit. Untuk analit utama (di atas 1 %), biasanya diperlukan *R*A ≥ 0,999; untuk analit sekitar 0,01–1 %, *R*A ≥ 0,99; untuk analit renik, *R*A 0,90–0,95 sering diterima, karena galat pengukurannya sendiri sudah sebesar itu.

Rentang perolehan kembali yang diterima bergantung pada analit, matriks, kadar, dan tujuan pengukuran. Tetapkan kriteria sebelum membaca hasil dengan merujuk persyaratan metode yang sesuai. Pada kadar renik, rentang yang diizinkan sering lebih lebar. Makin sedikit analit, makin besar pengaruh setiap mikrogram yang hilang di dinding wadah, yang tertinggal di endapan, atau yang terbawa dari pereaksi.

**Pemisahan bertahap.** Banyak prosedur menggabungkan beberapa pemisahan berurutan, misalnya pengendapan, lalu ekstraksi, lalu pertukaran ion. Faktor perolehan kembali dan faktor pemisahan setiap tahap **dikalikan**: *R*A,total = *R*A,1 × *R*A,2 × … dan *R*I,total = *R*I,1 × *R*I,2 × … Dua pemisahan sedang dapat menghasilkan pemisahan yang sangat bersih, tetapi dengan harga: analit hilang di setiap tahap. Dua tahap dengan *R*A 0,98 dan 0,97 serta *R*I 0,02 dan 0,05 memberi *R*A,total = 0,951 dan *R*I,total = 0,001, sehingga *S*I,A ≈ 1,05 × 10⁻³. Pengganggu turun seribu kali, tetapi hampir 5 % analit hilang. Itulah sebabnya prosedur analisis renik dirancang dengan tahap sesedikit mungkin, dan perolehan kembali diukur untuk **seluruh** prosedur, bukan per tahap.

**Mengukur perolehan kembali.** Karena *Q*A° tidak diketahui untuk sampel nyata, *R*A diperkirakan dengan **uji perolehan kembali** (*spike recovery*): sejumlah analit yang diketahui ditambahkan ke sampel, dan seluruh prosedur dikerjakan pada sampel asli dan sampel yang ditambah. Atau memakai **bahan acuan bersertifikat** dengan matriks yang mirip (Bab 3).

::: {.contoh}
**Contoh 14.2 · Menilai tiga pemisahan dan uji perolehan kembali**

(a) Untuk sampel dan metode Contoh 14.1, tiga pemisahan memberi (*R*A, *R*I) = (0,99; 1 × 10⁻³), (0,98; 1 × 10⁻⁴), dan (0,995; 0,05). Hitung *S*I,A dan galat total masing-masing. (b) Sampel tanah mengandung 2,35 mg Pb/kg. Setelah ditambah 5,00 mg Pb/kg dan dikerjakan ulang, hasilnya 7,12 mg/kg. Hitung perolehan kembali.

**Perkiraan.** (a) Pemisahan pertama: −1 % + 0,001 × 1 ≈ −1 % + 0,1 % ≈ −0,9 %. Kedua: −2 % + kecil ≈ −2 %. Ketiga: −0,5 % + 0,05 × 1 ≈ +4,5 %. (b) Yang kembali 4,77 dari 5,00, sekitar 95 %.

**Penyelesaian.** (a) Dengan *k*I*C*I/*C*A = 1:

| *R*A | *R*I | *S*I,A | *E* |
|---|---|---|---|
| 0,99 | 1 × 10⁻³ | 1,01 × 10⁻³ | **−0,90 %** |
| 0,98 | 1 × 10⁻⁴ | 1,02 × 10⁻⁴ | **−1,99 %** |
| 0,995 | 0,05 | 0,0503 | **+4,5 %** |

(b) *R* = (7,12 − 2,35)/5,00 = **95,4 %**.

**Memahami hasil.** Pemisahan kedua paling bersih, tetapi galatnya didominasi analit yang hilang; pemisahan ketiga hampir tidak kehilangan analit, tetapi membawa terlalu banyak pengganggu. Yang terbaik adalah yang pertama, yang seimbang. Uji perolehan kembali memberi perkiraan *R*A yang berguna, dengan satu catatan: analit yang **ditambahkan** sering lebih mudah diperoleh kembali dari analit yang sudah lama terikat di dalam matriks (misalnya Pb di dalam mineral tanah), sehingga 95,4 % adalah batas atas perolehan kembali yang sebenarnya.
:::

::: {.contoh}
**Contoh 14.3 · Mengoreksi hasil dengan perolehan kembali, atau tidak?**

Tanah pada Contoh 14.2 dianalisis rutin dengan prosedur yang perolehan kembalinya 95,4 %. Sampel baru memberi 3,80 mg Pb/kg. (a) Berapa hasilnya bila dikoreksi dengan perolehan kembali? (b) Kapan koreksi itu sebaiknya dikerjakan, dan kapan tidak?

**Perkiraan.** Membagi dengan 0,954 menaikkan hasil sekitar 5 %: dari 3,8 menjadi sekitar 4,0 mg/kg.

**Penyelesaian.** (a) Hasil terkoreksi = 3,80/0,954 = **3,98 mg/kg**. (b) Koreksi masuk akal bila perolehan kembali diukur dengan cara yang mewakili sampel (bahan acuan bermatriks sama, atau penambahan analit yang dibiarkan menyatu dengan matriks), bila perolehan kembalinya stabil dari hari ke hari, dan bila aturan yang dipakai memang meminta hasil terkoreksi. Koreksi tidak dikerjakan bila perolehan kembali hanya diukur sekali, bila nilainya berubah-ubah, atau bila hasil dibandingkan dengan batas peraturan yang ditetapkan untuk metode tanpa koreksi.

**Memahami hasil.** Koreksi perolehan kembali memindahkan sebagian galat sistematis, tetapi menambah ketidakpastian, karena *R*A sendiri mempunyai ketidakpastian. Yang paling penting adalah **kejujuran laporan**: tuliskan apakah hasil dikoreksi atau tidak, dan berapa *R*A yang dipakai. Hasil 3,80 dan 3,98 mg/kg sama-sama benar sebagai angka; yang salah adalah membandingkan keduanya tanpa tahu mana yang mana. Ingat juga catatan Contoh 14.2: analit yang ditambahkan sering lebih mudah diperoleh kembali dari analit asli, sehingga koreksi dengan 95,4 % bisa masih terlalu kecil.
:::

::: {.kuis}
**Kuis cepat 14.2**

(a) Mengapa galat total pemisahan dapat mendekati nol walaupun pemisahannya buruk? (b) Untuk analit utama, mengapa *R*A = 0,99 biasanya tidak dapat diterima?
:::

## 14.3 Menggolongkan pemisahan menurut sifat yang dimanfaatkan

Setiap pemisahan memanfaatkan **perbedaan sifat** antara analit dan pengganggu. Daftar pemisahan yang tampak panjang menjadi pendek bila disusun menurut sifat itu:

| Sifat yang berbeda | Contoh metode | Bab |
|---|---|---|
| Ukuran dan bentuk partikel atau molekul | penyaringan, ayakan, dialisis, ultrafiltrasi, kromatografi eksklusi ukuran | 14, 17, 18 |
| Massa atau kerapatan | sentrifugasi, pengendapan gravitasi | 14 |
| Kelarutan | pengendapan, kristalisasi, kopresipitasi | 7, 14 |
| Tekanan uap (keatsirian) | penguapan, distilasi, sublimasi, pengabuan | 14, 15 |
| Distribusi antara dua pelarut atau fase | ekstraksi cair–cair, ekstraksi fase padat, kromatografi | 16, 18 |
| Muatan listrik | pertukaran ion, elektroforesis, elektrodialisis | 17 |
| Sifat redoks | elektrodeposisi, reduktor Jones dan Walden | 12, 13 |
| Kereaktifan kimia khusus | pengendap organik, penopengan, derivatisasi | 7, 11 |

Penggolongan kedua yang berguna adalah menurut **cara kerjanya**:

- **Pemisahan kesetimbangan**: zat terbagi antara dua fase sampai setimbang, dan fase-fase itu lalu dipisahkan secara mekanis. Contoh: pengendapan (padat–cair), ekstraksi (cair–cair), distilasi (uap–cair). Hasilnya ditentukan oleh tetapan kesetimbangan (*K*sp, *K*D, tekanan uap).
- **Pemisahan laju**: zat bergerak dengan kecepatan berbeda di bawah suatu gaya atau aliran. Contoh: sentrifugasi, elektroforesis, dialisis. Hasilnya ditentukan oleh koefisien perpindahan (mobilitas, koefisien sedimentasi, difusivitas).

Kromatografi menggabungkan keduanya: distribusi kesetimbangan antara dua fase, dan aliran yang membawa satu fase melewati yang lain.

::: {.contoh}
**Contoh 14.4 · Memilih sifat yang dimanfaatkan**

Untuk setiap masalah berikut, sebutkan sifat yang berbeda antara analit dan pengganggu dan usulkan satu metode: (a) amonia dalam sampel pupuk yang mengandung urea dan fosfat; (b) protein dari garam-garam kecil dalam serum; (c) Fe³⁺ dari Ca²⁺ dan Mg²⁺ dalam batu kapur; (d) kafein dari teh; (e) Na⁺ dari K⁺ dalam jumlah renik.

**Perkiraan.** Cari sifat yang paling **berbeda**: bukan yang mudah diukur, tetapi yang perbedaannya paling besar.

**Penyelesaian.**

(a) Keatsirian: NH₃ dapat diusir sebagai gas dari larutan basa, sedangkan urea dan fosfat tidak; **distilasi** ke dalam asam (Kjeldahl, Bab 15). (b) Ukuran molekul: protein ribuan kali lebih besar dari ion garam; **dialisis** atau ultrafiltrasi. (c) Kelarutan hidroksida: Fe(OH)₃ mengendap tuntas di pH sekitar 3, Ca dan Mg tidak sampai pH di atas 9; **pengendapan dengan bufer amonia** (subbab 14.5). (d) Distribusi: kafein lebih suka pelarut organik seperti diklorometana dari air dalam suasana basa, sedangkan gula dan tanin tetap di air; **ekstraksi** (Bab 16). Kafein juga dapat **disublimasikan** setelah ekstraksi. (e) Na⁺ dan K⁺ mirip dalam hampir semua sifat kimia; yang paling berbeda adalah ukuran ion terhidrasi dan afinitas terhadap resin; **kromatografi pertukaran ion** (Bab 17).

**Memahami hasil.** Masalah (e) mengingatkan kita pada masalah Curie: bila analit dan pengganggu sangat mirip, satu tahap kesetimbangan tidak cukup, dan kita memerlukan pemisahan bertahap banyak seperti kromatografi. Semakin kecil perbedaan sifatnya, semakin banyak tahap yang diperlukan (subbab 14.9).
:::

**Memilih pemisahan seperti ilmuwan.** Tabel sifat di atas membantu, tetapi pilihan nyata juga ditentukan oleh beberapa pertanyaan praktis. **Berapa banyak sampelnya** (miligram atau kilogram)? **Berapa banyak komponen** yang harus dipisahkan: satu analit dari matriks, atau puluhan zat sekaligus? **Untuk apa hasilnya**: diukur saja (analitis), atau diambil sebagai zat murni (preparatif)? **Seberapa mirip** analit dan pengganggu? Bila perbedaan sifatnya besar, satu tahap kesetimbangan cukup, dan metode sederhana seperti pengendapan atau satu kali ekstraksi adalah pilihan terbaik. Bila perbedaannya kecil, diperlukan metode bertahap banyak, dan di sinilah kromatografi tidak tergantikan. Bila banyak komponen harus dipisahkan sekaligus, hanya kromatografi dan elektroforesis yang praktis. Aturan sederhana yang sering dipakai analis berpengalaman: pilih sifat dengan perbedaan terbesar, lalu pilih metode paling sederhana yang memanfaatkan sifat itu.

::: {.kuis}
**Kuis cepat 14.3**

(a) Golongkan sentrifugasi, ekstraksi, dan elektroforesis sebagai pemisahan kesetimbangan atau laju. (b) Sifat apa yang dimanfaatkan untuk memisahkan silikon dari batuan sebagai SiF₄?
:::
