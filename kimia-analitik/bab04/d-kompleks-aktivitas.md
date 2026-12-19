## 4.10 Kesetimbangan kompleks: tetapan bertahap dan keseluruhan

Ketika ion Cu²⁺ dalam air berikatan dengan amonia, warna larutan dapat berubah menjadi biru tua. Jumlah tembaga tidak bertambah. Yang berubah ialah lingkungan di sekitar ion tembaga. Sebagian molekul air yang semula terikat pada logam digantikan oleh NH₃ melalui pasangan elektron bebas pada nitrogen.

Molekul atau ion yang menyumbangkan pasangan elektron untuk membentuk ikatan dengan logam disebut **ligan**. Logam bersama ligan yang terikat padanya membentuk **kompleks**. Selain NH₃, kita akan menjumpai ligan seperti Cl⁻, OH⁻, CN⁻ dan EDTA. Pembentukan kompleks dapat dimanfaatkan untuk melarutkan endapan, mengurangi gangguan ion lain melalui penopengan, menghasilkan warna yang dapat diukur, atau menentukan kadar logam lewat titrasi (Bab 11).

### Tetapan bertahap dan tetapan keseluruhan

Dalam model berikut kita memperhitungkan hingga empat molekul amonia yang terikat pada satu ion Cu²⁺. Molekul air yang masih terikat tidak ditulis. Setiap baris menunjukkan penambahan satu NH₃ pada bentuk sebelumnya. Tetapan untuk langkah ke-*n* disebut **tetapan pembentukan bertahap** $K_n$.

$$\begin{aligned}
\text{Cu}^{2+} + \text{NH}_3 &\rightleftharpoons \text{Cu(NH}_3)^{2+} & K_1 &= 10^{4{,}04}\\
\text{Cu(NH}_3)^{2+} + \text{NH}_3 &\rightleftharpoons \text{Cu(NH}_3)_2^{2+} & K_2 &= 10^{3{,}43}\\
\text{Cu(NH}_3)_2^{2+} + \text{NH}_3 &\rightleftharpoons \text{Cu(NH}_3)_3^{2+} & K_3 &= 10^{2{,}80}\\
\text{Cu(NH}_3)_3^{2+} + \text{NH}_3 &\rightleftharpoons \text{Cu(NH}_3)_4^{2+} & K_4 &= 10^{1{,}48}
\end{aligned}$$

Untuk menghitung, sering lebih mudah memakai **tetapan pembentukan keseluruhan** βₙ untuk reaksi langsung dari ion logam bebas:

$$\text{M} + n\text{L} \rightleftharpoons \text{ML}_n \qquad \beta_n = \frac{[\text{ML}_n]}{[\text{M}][\text{L}]^n} = K_1K_2\cdots K_n \qquad \text{(4.15)}$$

Persamaan (4.15) adalah aturan penjumlahan reaksi lagi (subbab 4.3). Untuk Cu–NH₃: log β₁ = 4,04; log β₂ = 7,47; log β₃ = 10,27; log β₄ = 11,75.

Pada deret tembaga–amonia ini, nilai $K_n$ menurun. Ketika lebih banyak tempat sudah ditempati, pilihan tempat untuk ligan berikutnya berkurang, sedangkan jumlah ligan yang dapat lepas bertambah. Hambatan ruang juga dapat berperan. Untuk ligan anionik, perubahan muatan kompleks dapat memengaruhi tarikan elektrostatik. NH₃ sendiri netral, sehingga semua kompleks pada deret ini tetap bermuatan 2+. Urutan tetapan dapat berbeda pada logam lain, seperti yang akan kita lihat pada Kuis cepat 4.10.

### Fraksi spesies

Untuk mengetahui berapa bagian logam yang mengikat tepat dua ligan, kita perlu membandingkan konsentrasi ML₂ dengan konsentrasi **seluruh logam terlarut**. Dalam model ini setiap spesies mengandung satu atom logam. Jadi kita dapat menjumlahkan konsentrasi semua bentuknya.

$$c_\mathrm{M}=[\mathrm{M}]+[\mathrm{ML}]+[\mathrm{ML_2}]+\cdots$$

Gunakan persamaan (4.15) untuk mengganti setiap $[\mathrm{ML}_i]$ dengan $\beta_i[\mathrm{M}][\mathrm{L}]^i$. Faktor [M] muncul di setiap suku dan dapat dicoret saat kita membagi satu konsentrasi spesies dengan totalnya. Hasil bagi ini disebut **fraksi spesies**.

$$\alpha_n = \frac{[\text{ML}_n]}{c_\text{M}} = \frac{\beta_n[\text{L}]^n}{1 + \beta_1[\text{L}] + \beta_2[\text{L}]^2 + \cdots + \beta_N[\text{L}]^N} \qquad \text{(4.16)}$$

dengan $\beta_0 = 1$ untuk ion logam bebas. Hal yang penting: semua fraksi hanya bergantung pada konsentrasi ligan **bebas** [L], bukan pada konsentrasi logam.

::: {.contoh}
**Contoh 4.17 · Tembaga dalam amonia**

Konsentrasi total tembaga(II) terlarut 1,0 × 10⁻³ M. Konsentrasi NH₃ bebas dipertahankan 0,10 M. (a) Gunakan model yang hanya mencakup Cu²⁺ dan keempat kompleks amonia untuk menghitung fraksi setiap bentuk serta konsentrasi Cu²⁺ bebas. (b) Dengan $K_\mathrm{sp}$ Cu(OH)₂ = 4,8 × 10⁻²⁰, periksa pada pH berapa larutan mulai jenuh terhadap hidroksida itu. Gunakan pendekatan ideal pada 25 °C.

**Perkiraan.** Pada [NH₃] = 0,10 M, perbandingan konsentrasi kompleks keempat terhadap kompleks ketiga adalah $K_4[\mathrm{NH_3}]=10^{1{,}48}\times0{,}10\approx3$. Kita mengharapkan kompleks keempat sekitar tiga kali lebih banyak daripada kompleks ketiga. Untuk menilai kemungkinan pengendapan, kita masih perlu memperhitungkan kadar OH⁻.

**Penyelesaian.** (a) Gunakan Cu²⁺ bebas sebagai pembanding. Untuk setiap bentuk, hitung berapa kali konsentrasinya dibandingkan konsentrasi Cu²⁺ bebas. Sebagai contoh, bentuk dengan dua NH₃ memiliki log β₂ = 4,04 + 3,43 = 7,47. Karena diperlukan dua molekul ligan, bobot relatifnya $10^{7{,}47}(0{,}10)^2$. Lakukan hal yang sama untuk semua bentuk. Jumlah bobot ini menjadi penyebut persamaan (4.16).

| Bentuk terlarut | Bobot relatif | Fraksi tembaga |
|---|---:|---:|
| Cu²⁺ | 1 | 1,33 × 10⁻⁸ |
| Cu(NH₃)²⁺ | 1,10 × 10³ | 1,46 × 10⁻⁵ |
| Cu(NH₃)₂²⁺ | 2,95 × 10⁵ | 0,00393 |
| Cu(NH₃)₃²⁺ | 1,86 × 10⁷ | 0,2478 |
| Cu(NH₃)₄²⁺ | 5,62 × 10⁷ | 0,7483 |
| Jumlah (dibulatkan) | 7,515 × 10⁷ | 1 |

Kolom terakhir diperoleh dengan membagi setiap bobot dengan jumlah semua bobot. Fraksi Cu²⁺ bebas adalah $1/(7{,}515\times10^7)=1{,}33\times10^{-8}$. Untuk memperoleh konsentrasinya, kalikan fraksi dengan kadar total tembaga terlarut.

$$[\mathrm{Cu^{2+}}]=(1{,}33\times10^{-8})(1{,}0\times10^{-3}\ \mathrm M)=1{,}33\times10^{-11}\ \mathrm M$$

(b) Pada saat larutan tepat jenuh, $[\mathrm{Cu^{2+}}][\mathrm{OH^-}]^2=K_\mathrm{sp}$. Masukkan konsentrasi Cu²⁺ bebas dari bagian (a).

$$[\mathrm{OH^-}]_\mathrm{jenuh}=\sqrt{\frac{4{,}8\times10^{-20}}{1{,}33\times10^{-11}}}\approx6{,}0\times10^{-5}\ \mathrm{M}$$

Pada 25 °C, pOH ≈ 4,22 sehingga pH ambang sekitar **9,78**.

**Memahami hasil.** Rasio 0,7483/0,2478 ≈ 3,02 sesuai dengan perkiraan kita. Sekitar tiga perempat tembaga terlarut mengikat empat NH₃. Ada dua pertanyaan berbeda di sini. Fraksi tadi memberi tahu kita bagaimana tembaga terlarut terbagi di antara berbagai bentuknya. Untuk menilai apakah endapan dapat terbentuk, kita perlu mengetahui berapa banyak Cu²⁺ bebas yang masih ada dalam setiap liter dan membandingkan hasil kali ion dengan *K*sp.

Sebagai pemeriksaan, pertahankan [NH₃] bebas pada 0,10 M. Pada pH 9,00, [OH⁻] = 10⁻⁵ M dan *Q*sp ≈ 1,33 × 10⁻²¹, masih di bawah *K*sp. Pada pH 10,00, [OH⁻] naik sepuluh kali dan hasil kali ion awal naik seratus kali menjadi 1,33 × 10⁻¹⁹. Larutan kini lewat jenuh. Jika endapan terbentuk, kita perlu menghitung kembali jumlah tembaga yang masih terlarut.

Batas pH tadi berlaku untuk model yang ditetapkan di soal. Dalam larutan nyata, pH juga memengaruhi perbandingan NH₃ dan NH₄⁺. Bila yang diketahui hanya jumlah amonia yang ditambahkan, kita harus menghitung NH₃ bebas bersama kesetimbangan lainnya.
:::

![Gambar 4.7 Fraksi tembaga terlarut dalam model Cu(II)–amonia. Pada p[NH₃] = 1, garis putus-putus melalui dua titik yang ditandai. Kompleks dengan empat ligan mencakup 74,8 % dan kompleks dengan tiga ligan 24,8 %. Sisanya tersebar di antara tiga bentuk lain.](fig/kompleks-cu.png)

::: {.contoh}
**Contoh 4.18 · AgCl, AgBr, dan AgI dalam amonia 1,0 M**

Dengan *K* = *K*sp β₂ dari Contoh 4.3, hitung kelarutan AgCl, AgBr, dan AgI dalam larutan amonia 1,0 M. *K*sp: AgCl $1{,}8 \times 10^{-10}$, AgBr $5{,}0 \times 10^{-13}$, AgI $8{,}3 \times 10^{-17}$; log β₂ = 7,22.

**Perkiraan.** Kompleks perak yang sama terbentuk pada ketiga garam. Perbedaan hasil kali kelarutan membuat AgCl paling mudah dilarutkan dan AgI paling sukar.

**Penyelesaian.** AgCl melepaskan satu Ag⁺ dan satu Cl⁻ per satuan rumus. Anggap hampir seluruh perak terlarut berada sebagai Ag(NH₃)₂⁺. Setiap mol perak dalam bentuk itu memakai dua mol NH₃. Bila kelarutannya *s* mol/L, konsentrasi kompleks dan Cl⁻ masing-masing *s*, sedangkan NH₃ bebas tersisa 1,0 − 2*s* mol/L. Kita abaikan protonasi amonia dan kompleks minor dalam taksiran ini.

Untuk AgCl, $K=K_\mathrm{sp}\beta_2\approx3{,}0\times10^{-3}$. Masukkan konsentrasi tersebut dan ambil akar positif karena kadar ligan bebas dan garam terlarut keduanya positif.

$$\frac{s^2}{(1{,}0 - 2s)^2} = K \quad\Rightarrow\quad \frac{s}{1{,}0 - 2s} = \sqrt{K} = 0{,}0547 \quad\Rightarrow\quad s = \frac{0{,}0547}{1 + 2(0{,}0547)} = 0{,}049\ \text{M}$$

Untuk menggunakan cara yang sama pada dua garam lain, tulis $u=\sqrt{K_\mathrm{sp}\beta_2}$. Dari $s=u(1{,}0-2s)$ diperoleh $s(1+2u)=1{,}0u$. Jadi untuk konsentrasi awal amonia 1,0 M, nilai numerik *s* dalam mol/L ialah $u/(1+2u)$.

Untuk AgBr, *u* ≈ 2,88 × 10⁻³ dan *s* ≈ 2,9 × 10⁻³ M. Untuk AgI, *u* ≈ 3,71 × 10⁻⁵ dan *s* ≈ 3,7 × 10⁻⁵ M. Dengan massa molar AgI sekitar 234,77 g/mol, kelarutan terakhir ini setara dengan 8,7 mg/L.

**Memahami hasil.** Kelarutan AgCl meningkat dari sekitar 1,34 × 10⁻⁵ M dalam air menjadi 0,049 M dalam amonia 1,0 M, atau sekitar 3.700 kali. Untuk memahami apa yang akan terlihat di tabung, bayangkan kita memakai 10 mL larutan amonia. Volume ini dapat melarutkan sekitar 0,049 × 0,010 × 143,32 g ≈ 70 mg AgCl, tetapi hanya sekitar 0,087 mg AgI.

Dengan 10 mg masing-masing endapan di tabung terpisah, AgCl dapat larut seluruhnya dan hampir semua AgI tetap tampak. Jadi jumlah padatan awal serta volume larutan ikut menentukan apakah endapan akhirnya habis.
:::

::: {.kuis}
**Kuis cepat 4.10**

Untuk Ag⁺–NH₃: log *K*₁ = 3,31, log *K*₂ = 3,91. (a) Hitung log β₂. (b) Pada [NH₃] bebas berapa [Ag(NH₃)₂⁺] = [Ag⁺]? (c) Mengapa *K*₂ di sini lebih besar daripada *K*₁, tidak seperti tembaga?
:::

## 4.11 Diagram tangga: membaca spesies dominan sekilas

Saat memilih pH untuk suatu analisis, sering kali kita perlu memperkirakan bentuk utama suatu zat sebelum menghitung kadarnya secara rinci. **Diagram tangga** menandai batas saat dua bentuk yang bersebelahan mempunyai konsentrasi sama. Coba ikuti satu pasangan asam dan basa konjugatnya terlebih dahulu.

### Tangga asam–basa

Dari persamaan (4.11), $\dfrac{[\text{A}^-]}{[\text{HA}]} = \dfrac{K_\text{a}}{[\text{H}^+]}$, atau dalam logaritma

$$\text{pH} = \text{p}K_\text{a} + \log\frac{[\text{A}^-]}{[\text{HA}]} \qquad \text{(4.17)}$$

Bila pH = p*K*a, [A⁻] = [HA]. Bila pH di bawah p*K*a, HA dominan; di atasnya, A⁻ dominan. Setiap satuan pH menjauh dari p*K*a, perbandingan berubah sepuluh kali. Diagram tangga menggambarkan sumbu pH tegak dengan garis anak tangga di setiap p*K*a; di atas garis tertulis basa, di bawahnya asam.

Untuk asam fosfat dengan p*K*a 2,15; 7,20; 12,35, tangga mempunyai tiga anak tangga dan empat daerah: H₃PO₄ di bawah pH 2,15; H₂PO₄⁻ antara 2,15 dan 7,20; HPO₄²⁻ antara 7,20 dan 12,35; PO₄³⁻ di atas 12,35. Sekilas kita tahu bahwa pada pH 5 (urine yang agak asam) fosfat terutama berupa H₂PO₄⁻, dan pada pH darah 7,4 campuran HPO₄²⁻ dan H₂PO₄⁻ dengan HPO₄²⁻ sedikit lebih banyak.

### Meramalkan reaksi dengan tangga

Tempatkan dua pasangan asam–basa pada sumbu pH yang sama. Jika daerah dominan asam pemberi proton berada di bawah daerah dominan basa penerima proton tanpa tumpang tindih, perpindahan proton ke basa itu diunggulkan. Seberapa jauh reaksi berlangsung bergantung pada jarak antarbatas dan jumlah awal pereaksi. Kedua pereaksi masih dapat tersisa bersama pada kesetimbangan.

::: {.contoh}
**Contoh 4.19 · Asam asetat dan hidrogen fosfat**

Apakah asam asetat bereaksi dengan Na₂HPO₄ bila keduanya dicampur dalam jumlah mol sama? Berapa *K*-nya?

**Perkiraan.** Asam asetat (p*K*a 4,76) jauh lebih kuat daripada H₂PO₄⁻ (p*K*a 7,20) yang terbentuk bila HPO₄²⁻ menerima proton. Proton berpindah ke arah asam yang lebih lemah, jadi reaksi berjalan ke kanan, dan *K*-nya kira-kira 10 pangkat selisih p*K*a, sekitar 10²·⁴ atau beberapa ratus.

**Penyelesaian.** Cari dahulu bentuk yang akan menerima proton. HPO₄²⁻ berubah menjadi H₂PO₄⁻. Karena itu batas yang kita pakai adalah p*K*a kedua asam fosfat, 7,20. Batas 12,35 berkaitan dengan pelepasan proton dari HPO₄²⁻ menjadi PO₄³⁻ dan tidak menggambarkan langkah yang sedang kita tinjau.

Asam asetat menyumbangkan proton. Seperti pada Contoh 4.4, kurangi p*K*a asam pemberi proton dari p*K*a asam yang terbentuk.

$$\text{CH}_3\text{COOH} + \text{HPO}_4^{2-} \rightleftharpoons \text{CH}_3\text{COO}^- + \text{H}_2\text{PO}_4^- \qquad K = 10^{7{,}20 - 4{,}76} = 10^{2{,}44} = 2{,}8 \times 10^{2}$$

Daerah dominan kedua produk bertumpang tindih antara pH 4,76 dan 7,20. Dalam model perpindahan satu proton, kedua pereaksi mula-mula sama banyak dan berkurang dalam jumlah yang sama. Kedua produk pun terbentuk sama banyak. Karena itu, *K* merupakan hasil kali dua perbandingan yang nilainya sama, masing-masing membandingkan konsentrasi satu produk dengan konsentrasi satu pereaksi yang tersisa. Tiap perbandingan bernilai √*K*.

Jika satu bagian pereaksi masih tersisa, berarti √*K* bagian telah bereaksi. Dengan membagi bagian yang bereaksi dengan jumlah keduanya, kita memperoleh fraksi yang bereaksi, yaitu $\sqrt{K}/(1+\sqrt{K})$. Di sini √*K* ≈ 16,6 sehingga fraksinya sekitar 0,943.

**Memahami hasil.** Sekitar 94 % masing-masing pereaksi berubah menjadi produk dan sekitar 6 % masih tersisa. Untuk memeriksa perkiraan ini, bandingkan konsentrasi produk dengan pereaksi yang tersisa. Rasionya mendekati 16,6 untuk kedua pasangan, sehingga hasil kali kedua rasio mendekati 276, sesuai dengan *K*. Diagram tangga membantu menentukan arah perpindahan proton. Besarnya fraksi yang berubah baru terlihat setelah kita memperhitungkan jumlah awal.
:::

### Tangga kompleks

Hal yang sama berlaku untuk kompleks, dengan sumbu p[L] = −log [L] menggantikan pH, dan log *K*ₙ menggantikan p*K*a. Dari $K_n = [\text{ML}_n]/([\text{ML}_{n-1}][\text{L}])$:

$$\text{p[L]} = \log K_n + \log\frac{[\text{ML}_{n-1}]}{[\text{ML}_n]} \qquad \text{(4.18)}$$

Bila p[L] lebih besar dari log *K*ₙ (ligan sedikit), ML$_{n-1}$ dominan; bila lebih kecil (ligan banyak), ML$_n$ dominan. Untuk Cu–NH₃ anak tangganya di p[NH₃] = 4,04; 3,43; 2,80; 1,48. Dengan amonia bebas 0,10 M (p[NH₃] = 1,0, di bawah 1,48), Cu(NH₃)₄²⁺ dominan, sesuai dengan Contoh 4.17.

![Gambar 4.8 Diagram tangga. (a) Asam asetat dan asam fosfat pada sumbu pH. Daerah CH₃COOH dan HPO₄²⁻ tidak bertumpang tindih, sehingga keduanya bereaksi. (b) Tembaga–amonia pada sumbu p[NH₃]: ligan makin banyak ke arah bawah.](fig/tangga.png)

::: {.kuis}
**Kuis cepat 4.11**

Dengan tangga pH, ramalkan apakah pasangan berikut bereaksi bila dicampur dalam jumlah mol sama, dan hitung log *K*: (a) NH₃ dan HF (p*K*a 9,24 dan 3,17); (b) CH₃COO⁻ dan NH₄⁺.
:::

## 4.12 Aktivitas dan kekuatan ion

Air murni dan larutan KNO₃ tidak menyumbangkan Ba²⁺ ataupun SO₄²⁻. Jika kita hanya melihat rumus $K_\mathrm{sp}=[\mathrm{Ba^{2+}}][\mathrm{SO_4^{2-}}]$, kita mungkin memperkirakan kelarutan BaSO₄ sama dalam kedua pelarut. Namun, ketika KNO₃ ditambahkan, lingkungan di sekitar setiap ion berubah. Untuk menjelaskan akibatnya, kita perlu membedakan konsentrasi dari aktivitas.

Bayangkan lingkungan di sekitar satu ion Ba²⁺. Karena muatan yang berlawanan saling menarik, secara rata-rata kita akan menemukan sedikit kelebihan muatan negatif di dekat ion itu. Di sekitar SO₄²⁻ berlaku keadaan sebaliknya. Ketika KNO₃ ditambahkan, ion K⁺ dan NO₃⁻ ikut membentuk lingkungan tersebut, meskipun keduanya tidak muncul dalam rumus BaSO₄.

Akibat interaksi ini, dua larutan dengan konsentrasi Ba²⁺ yang sama dapat memiliki aktivitas Ba²⁺ yang berbeda. Pada suhu tetap, yang harus memenuhi tetapan kelarutan BaSO₄ ialah hasil kali aktivitas kedua ionnya. Untuk memahami mengapa konsentrasi ion dalam larutan jenuh dapat berubah, kita perlu mengukur lebih dahulu seberapa besar sumbangan semua ion terhadap lingkungan listrik dalam larutan.

### Kekuatan ion

Bayangkan kita menghitung jumlah muatan positif dan negatif dalam larutan NaCl. Jika keduanya dijumlahkan dengan tandanya, hasilnya selalu nol pada larutan yang netral secara listrik. Padahal larutan NaCl 0,10 M mengandung lebih banyak ion per liter daripada larutan 0,001 M. Untuk menggambarkan pengaruh lingkungan ionik, kita gunakan **kekuatan ion** μ, yang juga sering ditulis *I*. Pada skala molar, besaran ini dinyatakan dalam mol/L.

$$\mu = \tfrac{1}{2}\sum_i c_i z_i^2 \qquad \text{(4.19)}$$

dengan $c_i$ konsentrasi molar ion *i* dan $z_i$ muatannya. Muatan dikuadratkan: ion bermuatan dua menyumbang empat kali, bermuatan tiga sembilan kali.

::: {.contoh}
**Contoh 4.20 · Menghitung kekuatan ion**

Hitung μ untuk (a) NaCl 0,10 M, (b) Na₂SO₄ 0,010 M, (c) MgCl₂ 0,10 M dan (d) larutan yang mengandung KNO₃ 0,010 M bersama Na₂SO₄ 0,020 M. Semua angka menyatakan kadar dalam larutan akhir. Abaikan pasangan ion dan hidrolisis.

**Perkiraan.** Pada konsentrasi ion yang sama, satu ion bermuatan dua menyumbang empat kali pengaruh ion bermuatan satu karena muatannya dikuadratkan.

**Penyelesaian.** (a) Setiap mol NaCl menghasilkan satu mol Na⁺ dan satu mol Cl⁻. Kedua muatan memberikan kuadrat yang sama, yaitu satu. Jadi $\mu=\tfrac12(0{,}10+0{,}10)=0{,}10$ M.

(b) Pada Na₂SO₄ ada dua Na⁺ per satu SO₄²⁻. Konsentrasinya 0,020 M dan 0,010 M. Angka dua pada jumlah Na⁺ sudah diperhitungkan ketika menentukan konsentrasi. Yang dikuadratkan berikutnya adalah muatan tiap ion.

$$\mu=\tfrac12[0{,}020(1)^2+0{,}010(-2)^2]=0{,}030\ \mathrm{M}$$

(c) Untuk MgCl₂ ada 0,10 M Mg²⁺ dan 0,20 M Cl⁻. Perhitungannya memberi $\mu=\tfrac12[0{,}10(2)^2+0{,}20(-1)^2]=0{,}30$ M. Nilai ini sepuluh kali hasil bagian (b), sesuai dengan perbandingan kadar kedua garam yang sama-sama menghasilkan satu ion bermuatan ganda dan dua ion bermuatan tunggal.

(d) KNO₃ menyumbang 0,010 M K⁺ dan 0,010 M NO₃⁻. Na₂SO₄ menyumbang 0,040 M Na⁺ dan 0,020 M SO₄²⁻. Jumlahkan kontribusi keempat ion.

$$\mu=\tfrac12(0{,}010+0{,}010+0{,}040+4\times0{,}020)=0{,}070\ \mathrm{M}$$

Sebagai pemeriksaan, garam pertama menyumbang 0,010 M dan garam kedua menyumbang 3 × 0,020 M = 0,060 M.

**Memahami hasil.** Untuk elektrolit 1:1 seperti NaCl, μ sama dengan konsentrasi garam. Pada elektrolit 2:1 atau 1:2 seperti kedua garam pada bagian (b) dan (c), satu ion bermuatan ganda memberi bobot empat dan dua ion bermuatan tunggal masing-masing memberi bobot satu. Setelah jumlah bobot itu dibagi dua, kita memperoleh μ sebesar tiga kali konsentrasi garam. Untuk elektrolit 2:2 seperti MgSO₄, kedua ion bermuatan ganda sehingga faktornya menjadi empat.

Dalam campuran, kita jumlahkan sumbangan semua ion. Besar kecilnya sumbangan suatu garam perlu dinilai dengan melihat garam lain yang ada. Misalnya, sumbangan BaSO₄ 10⁻⁵ M akan sangat kecil dibandingkan dengan sumbangan garam pada bagian (d), tetapi tetap perlu diperhitungkan bila BaSO₄ merupakan satu-satunya garam dalam air.
:::

### Aktivitas dan koefisien aktivitas

Kekuatan ion menggambarkan larutan secara keseluruhan. Untuk menuliskan kesetimbangan BaSO₄, kita masih perlu mengetahui bagaimana lingkungan itu memengaruhi masing-masing ion yang terlibat. Pengaruhnya kita nyatakan melalui **koefisien aktivitas**, γᵢ.

Misalkan konsentrasi suatu ion bebas 0,050 mol/L. Kita membandingkannya dengan konsentrasi standar 1 mol/L agar diperoleh rasio tanpa satuan, yaitu 0,050. Jika koefisien aktivitas ion tersebut 0,85, nilai yang masuk ke dalam persamaan kesetimbangan ialah 0,85 × 0,050 = 0,0425. Angka 0,0425 itu menyatakan aktivitas ion. Konsentrasi ion bebasnya tetap 0,050 mol/L.

Pada skala konsentrasi, **aktivitas** ditulis

$$a_i = \gamma_i\frac{c_i}{c^\circ} \qquad \text{(4.20)}$$

Di sini *c*ᵢ merupakan konsentrasi spesies bebas, $c^\circ$ konsentrasi standar dan γᵢ koefisien aktivitas. Dalam persamaan berikut, tanda kurung siku pada ungkapan aktivitas menyatakan nilai numerik konsentrasi dalam mol/L dibagi nilai standar itu. Dalam batas pengenceran tak terhingga, γᵢ mendekati satu. Model larutan encer sering memberi γᵢ di bawah satu untuk ion. Pada medium lain nilainya dapat melampaui satu. Koefisien aktivitas ion tunggal bergantung pada konvensi. Dalam praktik, pH ditentukan melalui kalibrasi terhadap larutan penyangga acuan.

Tetapan kesetimbangan yang sejati, yang dihitung dari ΔG°, ditulis dengan aktivitas. Untuk BaSO₄:

$$K_\mathrm{sp}=a_{\mathrm{Ba^{2+}}}a_{\mathrm{SO_4^{2-}}}=\gamma_{\mathrm{Ba^{2+}}}\gamma_{\mathrm{SO_4^{2-}}}\frac{[\mathrm{Ba^{2+}}][\mathrm{SO_4^{2-}}]}{(c^\circ)^2}\qquad\text{(4.21)}$$

*K*sp tetap; bila γ mengecil, hasil kali **konsentrasi** harus membesar agar persamaan tetap berlaku. Itulah efek garam: garam lembam menaikkan kelarutan endapan dan menaikkan derajat penguraian asam lemah. Semua tetapan di Lampiran B–D adalah tetapan termodinamika (kekuatan ion nol), kecuali disebut lain.

::: {.kuis}
**Kuis cepat 4.12**

Hitung kekuatan ion (a) K₃PO₄ 0,010 M (anggap terurai sempurna menjadi K⁺ dan PO₄³⁻); (b) larutan dengan kadar akhir HCl 0,050 M dan CaCl₂ 0,010 M.
:::

## 4.13 Persamaan Debye–Hückel dan efek garam pada kesetimbangan

::: {.ilmuwan}
**Jejak ilmuwan · Debye dan Hückel: awan ion**

Sejak Arrhenius mengusulkan pada 1880-an bahwa garam terurai menjadi ion dalam air (gagasan yang memberinya Hadiah Nobel Kimia 1903), para kimiawan menghadapi teka-teki: larutan elektrolit kuat tidak berperilaku seperti larutan ion yang benar-benar bebas. Daya hantar, titik beku, dan kelarutannya menyimpang dari ramalan, bahkan pada konsentrasi kecil.

Pada 1923 Peter Debye, profesor fisika di ETH Zürich, dan asistennya Erich Hückel menerbitkan "Zur Theorie der Elektrolyte" dalam *Physikalische Zeitschrift*. Mereka menggabungkan dua hukum yang sudah dikenal: hukum Coulomb untuk gaya antarion dan sebaran Boltzmann untuk cara ion menyebar karena gerak panas. Hasilnya gambaran setiap ion yang dikelilingi "atmosfer ion" bermuatan berlawanan, dan rumus sederhana: log γ sebanding dengan $-z^2\sqrt{\mu}$. Rumus itu cocok dengan data larutan encer tanpa satu pun parameter yang dicocokkan.

Debye kemudian menerima Hadiah Nobel Kimia 1936 untuk penelitiannya tentang momen dipol dan difraksi. Hückel beralih ke kimia kuantum dan beberapa tahun kemudian merumuskan teori orbital molekul untuk senyawa aromatik yang kini dikenal dengan namanya.

*Pelajaran untuk kita:* teori yang baik sering lahir dari menggabungkan dua hukum lama secara cermat, bukan dari menemukan hukum baru. Debye dan Hückel juga tahu batas teorinya: ia hanya berlaku untuk larutan encer. Rumus yang dipakai analis untuk larutan yang lebih pekat adalah perluasan yang sebagian bersifat empiris.
:::

### Tiga bentuk persamaan

Untuk larutan berair pada 25 °C, **hukum pembatas Debye–Hückel** adalah

$$\log\gamma = -0{,}51\,z^2\sqrt{\mu} \qquad \text{(4.22)}$$

Hukum pembatas menggambarkan perilaku ketika μ mendekati nol. Sekitar 0,001 M sering dipakai sebagai pedoman awal untuk larutan sangat encer. Ketelitian yang diperlukan dan muatan ion ikut menentukan apakah pendekatan itu cukup. Pada konsentrasi yang lebih besar, kita dapat memasukkan ukuran efektif ion melalui **persamaan Debye–Hückel yang diperluas**.

$$\log\gamma = \frac{-0{,}51\,z^2\sqrt{\mu}}{1 + \alpha\sqrt{\mu}/305} \qquad \text{(4.23)}$$

Masukkan μ sebagai angka dalam mol/L dan ukuran efektif ion terhidrasi α dalam pikometer (Tabel 4.1). Konstanta 305 disesuaikan dengan pilihan satuan itu. Dalam buku ini kita menggunakan model diperluas terutama hingga sekitar 0,1 M. Jika ukuran efektif tidak tersedia, **persamaan Davies** memberikan taksiran tanpa parameter ukuran. Batas sekitar 0,5 M yang sering dipakai untuk Davies merupakan pedoman kasar. Ketelitian kedua model bergantung pada ion dan medium.

$$\log\gamma = -0{,}51\,z^2\left(\frac{\sqrt{\mu}}{1 + \sqrt{\mu}} - 0{,}3\mu\right) \qquad \text{(4.24)}$$

Tabel 4.1 Ukuran ion terhidrasi efektif α (pm) untuk persamaan (4.23), menurut Kielland (1937).

| α (pm) | Ion bermuatan 1 | Ion bermuatan 2 dan 3 |
|---|---|---|
| 900 | H⁺ | Al³⁺, Fe³⁺, Cr³⁺ |
| 800 | | Mg²⁺, Be²⁺ |
| 600 | Li⁺ | Ca²⁺, Cu²⁺, Zn²⁺, Fe²⁺, Ni²⁺, Mn²⁺ |
| 500 | | Ba²⁺, Sr²⁺, Cd²⁺, Hg²⁺, S²⁻ |
| 450 | Na⁺, CH₃COO⁻, HCO₃⁻, H₂PO₄⁻ | Pb²⁺, CO₃²⁻, C₂O₄²⁻ |
| 400 | | SO₄²⁻, CrO₄²⁻, HPO₄²⁻, PO₄³⁻ |
| 350 | OH⁻, F⁻, SCN⁻, ClO₄⁻ | |
| 300 | K⁺, Cl⁻, Br⁻, I⁻, NO₃⁻, CN⁻ | |
| 250 | NH₄⁺, Ag⁺, Rb⁺, Cs⁺, Tl⁺ | |

Ion kecil seperti H⁺ dan Al³⁺ mempunyai α besar karena mengikat banyak molekul air di sekelilingnya; ion besar seperti Cs⁺ dan NH₄⁺ hanya terhidrasi lemah, sehingga α-nya kecil.

![Gambar 4.9 Koefisien aktivitas terhadap $\sqrt{\mu}$ untuk ion bermuatan 1, 2, dan 3 menurut hukum pembatas (putus-putus), persamaan diperluas dengan α = 450, 600, dan 900 pm (garis tebal), dan persamaan Davies (titik-titik). Ion bermuatan tiga kehilangan lebih dari separuh "keefektifannya" pada μ = 0,02 M.](fig/aktivitas.png)

::: {.contoh}
**Contoh 4.21 · Kelarutan BaSO₄ dalam larutan KNO₃**

Hitung kelarutan BaSO₄ (*K*sp = $1{,}1 \times 10^{-10}$) dalam (a) air murni; (b) KNO₃ 0,050 M. Pakai persamaan (4.23) dengan α Ba²⁺ = 500 pm dan α SO₄²⁻ = 400 pm.

**Perkiraan.** Dalam larutan garam latar yang cukup encer, koefisien aktivitas ion bervalensi dua turun. Konsentrasi jenuh yang diperlukan untuk mencapai hasil kali aktivitas tetap pun meningkat.

**Penyelesaian.** (a) Dalam air murni, satu mol BaSO₄ yang larut menghasilkan satu mol masing-masing ion. Bila γ ≈ 1, kita dapat memakai $s^2=1{,}1\times10^{-10}$ dengan *s* dalam mol/L. Jadi $s\approx1{,}05\times10^{-5}$ M. Kekuatan ion yang disumbangkan kedua ion itu hanya $\tfrac12(4s+4s)=4s\approx4{,}2\times10^{-5}$ M. Nilai ini kecil sehingga hasil ideal dapat dipakai sebagai pembanding awal.

(b) KNO₃ 0,050 M sendiri menyumbang μ = 0,050 M. Kita menghadapi dua besaran yang saling bergantung. Untuk menghitung kelarutan BaSO₄, kita perlu mengetahui kekuatan ion larutan, sedangkan banyaknya BaSO₄ yang larut ikut menentukan kekuatan ion itu. Hasil bagian (a) memberi kita titik awal. Sumbangan BaSO₄ dalam air murni jauh lebih kecil daripada sumbangan KNO₃ di sini, sehingga kita gunakan dahulu μ dari KNO₃ saja. Setelah kelarutan diperoleh, kita dapat memeriksa kembali anggapan ini.

Untuk Ba²⁺, masukkan muatan +2 dan ukuran efektif 500 pm ke persamaan (4.23). Yang diperoleh mula-mula adalah log γ. Untuk kembali ke γ, pangkatkan sepuluh dengan hasil tersebut.

$$\log\gamma = \frac{-0{,}51 \times 4 \times \sqrt{0{,}050}}{1 + 500\sqrt{0{,}050}/305} = \frac{-0{,}456}{1{,}367} = -0{,}334 \quad\Rightarrow\quad \gamma_{\text{Ba}^{2+}} = 0{,}46$$

Untuk sulfat, kuadrat muatan tetap empat, tetapi ukuran efektifnya 400 pm. Penyebut menjadi 1 + 400√0,050/305 ≈ 1,293, sehingga log γ ≈ −0,353 dan γ ≈ 0,44. Kedua konsentrasi ion bebas sama dengan *s* dalam model ini. Dari persamaan (4.21), bagi *K*sp dengan hasil kali kedua koefisien aktivitas lalu ambil akar positif. Faktor $c^\circ=1$ mol/L mengembalikan satuan konsentrasi.

$$s=c^\circ\sqrt{\frac{K_\mathrm{sp}}{\gamma_{\mathrm{Ba^{2+}}}\gamma_{\mathrm{SO_4^{2-}}}}}\approx(1\ \mathrm{mol/L})\sqrt{\frac{1{,}1\times10^{-10}}{0{,}46\times0{,}44}}\approx2{,}3\times10^{-5}\ \mathrm{M}$$

**Memahami hasil.** Pada suhu yang sama, *K*sp tetap. Karena γ kedua ion kurang dari satu, diperlukan konsentrasi lebih besar untuk mencapai hasil kali aktivitas yang sama. Dalam model ini kelarutan naik sekitar 2,2 kali dibandingkan dengan taksiran ideal dalam air. Tambahan kekuatan ion dari BaSO₄ sekitar 4 × 2,3 × 10⁻⁵ = 9,2 × 10⁻⁵ M, kurang dari 0,2 % dari 0,050 M. Jadi pendekatan awal untuk μ memadai.

Untuk AgCl, pengaruhnya lebih kecil karena kedua ion hanya bermuatan satu. Ketika merancang pencucian endapan, periksa sekaligus pengaruh ion senama dan pengaruh garam latar. Kedua pengaruh itu dapat bekerja dalam arah berlawanan.
:::

![Gambar 4.10 Efek garam. Kelarutan BaSO₄ relatif terhadap kelarutan ideal dalam air, sebagai fungsi kekuatan ion dari garam lembam (persamaan Debye–Hückel diperluas). Untuk perbandingan: AgCl, yang ionnya bermuatan satu.](fig/efek-garam.png)

### Aktivitas dan pH

Elektrode kaca merespons aktivitas H⁺, bukan konsentrasinya. Dalam HCl 0,10 M, μ = 0,10 dan $\gamma_{\text{H}^+}$ = 0,83 (α = 900 pm), sehingga

$$\text{pH} = -\log(0{,}83 \times 0{,}10) = 1{,}08$$

bukan 1,00. Dalam HCl 0,010 M, γ = 0,91 dan pH = 2,04. Selisih 0,04–0,08 satuan pH ini lebih besar daripada ketelitian pH meter yang baik (±0,02). Ketika hasil pengukuran pH dibandingkan dengan hitungan, aktivitas harus diperhitungkan.

Hal yang sama berlaku untuk tetapan asam. Dalam NaCl 0,10 M, tetapan "konsentrasi" asam asetat, $K_\text{c} = [\text{H}^+][\text{OAc}^-]/[\text{HOAc}] = K_\text{a}/(\gamma_{\text{H}^+}\gamma_{\text{OAc}^-})$, adalah $2{,}7 \times 10^{-5}$ (p*K*c = 4,56), bukan $1{,}75 \times 10^{-5}$ (4,76). Asam lemah tampak lebih kuat dalam larutan garam. Untuk pekerjaan yang teliti, misalnya larutan penyangga baku, perbedaan 0,2 satuan p*K* ini tidak dapat diabaikan.

::: {.awas}
**Awas: kapan aktivitas boleh diabaikan?**

Mulailah dengan ketelitian yang diperlukan. Untuk hitungan pendahuluan, model ideal sering cukup. Bila ion bermuatan ganda terlibat, hasil akan dibandingkan dengan pembacaan elektrode, atau sedikit kenaikan kelarutan dapat memengaruhi hasil gravimetri, hitung kembali dengan koefisien aktivitas. Bandingkan perubahan hasil dengan toleransi analisis.

Dalam pengukuran dengan elektrode selektif ion, sampel dan standar kadang diberi larutan pengatur kekuatan ion yang sama. Tujuannya menjaga koefisien aktivitas cukup serupa agar hubungan kalibrasi tetap berlaku. Pastikan bahan tambahan tidak mengikat analit atau membentuk endapan dalam kondisi pengukuran.
:::

::: {.inti}
**Inti bab**

Sebagai pemeriksaan terakhir, ambil satu spesies dalam persamaan kesetimbangan dan telusuri dari mana angkanya berasal. Pada AgCl, yang menentukan kejenuhan ialah aktivitas Ag⁺ bebas. Perak yang sudah terikat pada NH₃ tetap masuk dalam neraca massa, tetapi tidak ikut dihitung sebagai Ag⁺ bebas. Pada perhitungan pH, perubahan konsentrasi dan perubahan koefisien aktivitas juga perlu dibedakan.

Kelarutan, ionisasi asam dan pembentukan kompleks mengikuti kaidah penggabungan reaksi yang sama. Tuliskan reaksi, tetapkan spesies yang masuk dalam neraca, lalu periksa apakah hasil hitungan sesuai dengan asumsi awal.
:::

::: {.kuis}
**Kuis cepat 4.13**

Hitung koefisien aktivitas Ca²⁺ dalam larutan dengan μ = 0,010 M menggunakan (a) hukum pembatas; (b) persamaan diperluas (α = 600 pm); (c) persamaan Davies. Mana yang paling kamu percaya, dan mengapa?
:::

## Menuju bab berikutnya

Kembali ke angka 440 di awal bab. Misalkan $f_\mathrm{Ca}$ dan $f_\mathrm{Ox}$ menyatakan bagian kalsium dan oksalat total yang hadir sebagai Ca²⁺ dan C₂O₄²⁻ bebas. Kalikan setiap kadar total dengan fraksi bebasnya, lalu dengan koefisien aktivitasnya. Dengan keadaan standar 1 mol/L dan angka ilustrasi pada pembuka, kita memperoleh

$$\frac{Q_\mathrm{sp}}{K_\mathrm{sp}}\approx440\,f_\mathrm{Ca}f_\mathrm{Ox}\,\gamma_{\mathrm{Ca^{2+}}}\gamma_{\mathrm{C_2O_4^{2-}}}.$$

Sekarang kita dapat menunjukkan informasi yang masih kurang. Dari dua kadar total saja, kita belum mengetahui keempat faktor di sebelah kanan. Untuk memperoleh fraksi bebas kita memerlukan, antara lain, pH serta kadar ligan seperti sitrat. Untuk menaksir koefisien aktivitas diperlukan informasi tentang ion lain di dalam sampel. Jika hasil perbandingan akhirnya lebih besar dari satu, larutan lewat jenuh. Pembentukan dan pertumbuhan kristal tetap dipengaruhi oleh kinetika.

Bab ini membangun alat-alat yang diperlukan untuk penalaran semacam itu: tetapan kesetimbangan dan hubungannya dengan energi bebas, cara menggabungkan tetapan, kelarutan dan ion senama, asam–basa lemah dan kuat, kompleks dan tetapan pembentukan bertahap, diagram tangga, serta aktivitas dan koefisien aktivitas.

Di Bab 5 kita akan mempelajari cara menangani beberapa reaksi yang memakai spesies yang sama. Saat Ca²⁺ mengikat sitrat, kadar Ca²⁺ bebas berubah. Ketika pH berubah, bagian sitrat yang tersedia untuk mengikat kalsium pun ikut berubah. Kita perlu mencari satu komposisi yang sekaligus memenuhi semua tetapan, neraca massa, dan neraca muatan. Untuk itulah kita akan mulai dengan menyusun neraca tersebut secara sistematis.
