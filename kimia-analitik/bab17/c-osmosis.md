## 17.8 Osmosis balik

Pada akhir diafiltrasi tadi, air dan garam sama-sama melewati membran, sedangkan protein tinggal di dalam tabung. Sekarang kita ingin menampung air dengan kadar garam serendah mungkin. Andaikan kita sudah memiliki membran yang hanya dapat dilalui air. Jika satu sisinya kita isi dengan air murni dan sisi lainnya dengan larutan garam pada tekanan yang sama, volume larutan garam justru bertambah. Air bergerak dari sisi murni ke sisi asin, berlawanan dengan arah yang kita inginkan.

Aliran bersih air ini disebut **osmosis**. Pada suhu dan tekanan yang sama, potensial kimia air di dalam larutan garam lebih rendah daripada di dalam air murni, dan air cenderung berpindah ke tempat yang potensial kimianya lebih rendah. Dengan menaikkan tekanan di sisi larutan, kita menaikkan potensial kimia air di sisi itu. Tambahan tekanan yang tepat menghentikan aliran bersih disebut **tekanan osmotik**, π. Pada keadaan itu air masih melintasi membran ke dua arah, tetapi karena kedua lajunya sama, volume di kedua sisi tidak lagi berubah.

Untuk larutan encer, besarnya tekanan ini dapat ditaksir dari jumlah partikel terlarut. Jika konsentrasi zat adalah *c* mol/L dan setiap satuan rumus menghasilkan rata-rata *i* partikel dalam model ideal, konsentrasi partikelnya *ic*. Dengan suhu mutlak *T* dalam kelvin dan tetapan gas *R* = 0,08314 L bar mol⁻¹ K⁻¹, persamaan van ’t Hoff memberi π dalam bar. Bentuknya mirip persamaan gas ideal, dan yang dihitung adalah jumlah partikel, bukan jenisnya.

$$\pi = i\,c\,R\,T \qquad \text{(17.11)}$$

Glukosa yang tetap utuh mempunyai *i* = 1. Dalam model NaCl yang terdisosiasi sempurna, satu satuan rumus menghasilkan satu Na⁺ dan satu Cl⁻ sehingga *i* = 2. Bila kedua sisi membran berisi larutan, kita perlu mengimbangi selisih tekanan osmotiknya, Δπ. Pada Gambar 17.4, sisi kiri berisi air murni sehingga Δπ sama dengan π larutan di kanan.

Setelah aliran berhenti, naikkan lagi tekanan di sisi larutan. Kini air mengalir dari larutan garam ke sisi air murni, sesuai dengan tujuan kita semula. Peristiwa ini disebut **osmosis balik** (*reverse osmosis*, RO). Jika kita tetapkan arah menuju permeat sebagai arah positif, persamaan (17.7) memberi fluks positif saat Δ*P* > Δπ.

![Gambar 17.4 Panah biru menunjukkan aliran bersih air. Selisih tekanan didefinisikan dari sisi larutan dikurangi sisi air murni. Pada ΔP = Δπ aliran bersih nol.](fig/osmosis.png)

Pada membran RO komposit, air harus menembus lapisan poliamida yang rapat. Dalam model **difusi–larutan**, air terlebih dahulu larut dalam lapisan ini, berdifusi melintasinya, lalu keluar di sisi permeat. Bagi ion yang dikelilingi molekul air, perpindahan ke dalam poliamida jauh kurang menguntungkan. Karena itu banyak membran RO dapat menahan lebih dari 99 % NaCl pada kondisi uji tertentu. Molekul kecil netral seperti CO₂ dan NH₃ tidak membawa muatan yang harus dilepaskan dari selubung airnya sehingga lebih mudah lolos. Nanti kita akan melihat pengaruh CO₂ ini pada pH air yang kita tampung.

::: {.contoh}
**Contoh 17.16 · Tekanan untuk mengubah air laut menjadi air tawar**

Anggap air laut setara dengan larutan NaCl 35 g/L. (a) Hitung tekanan osmotiknya pada 25 °C. (b) Bila separuh air diambil sebagai permeat, berapa tekanan osmotik konsentrat yang tertinggal? (c) Energi minimum termodinamika untuk mengambil separuh air adalah π₀ ln [1/(1 − *r*)]/*r* per satuan volume permeat, dengan *r* = 0,5. Hitung dalam kWh/m³.

**Rencana.** Kita gunakan NaCl ideal sebagai pembanding dan anggap semua garam tertahan. Bagian umpan yang menjadi permeat kita sebut perolehan air *r*. Saat sebagian air keluar, jumlah garam yang sama berada dalam volume yang tinggal 1 − *r* kali semula. Karena itu, tekanan osmotik pada saat tersebut menjadi π₀/(1 − *r*), dengan π₀ tekanan osmotik awal.

Untuk memahami rumus energi, bayangkan air diambil sedikit demi sedikit dengan tekanan yang setiap saat hanya sedikit melebihi tekanan osmotik. Kerja untuk mengambil sedikit air sama dengan tekanan pada saat itu dikalikan volume air yang diambil. Jika *u* menyatakan bagian air yang sudah diambil, tekanan rata-rata dari awal sampai perolehan *r* adalah $\frac{1}{r}\int_0^r \pi_0\,du/(1-u)=\pi_0\ln[1/(1-r)]/r$. Inilah kerja minimum per volume permeat.

**Perkiraan.** Dalam satu liter terdapat sekitar 35/58 ≈ 0,6 mol NaCl. Setelah disosiasi kita memperoleh sekitar 1,2 mol partikel. Karena *RT* mendekati 25 L bar/mol, tekanan osmotik awalnya sekitar 30 bar. Ketika volume tinggal separuh, tekanan itu mendekati 60 bar.

**Penyelesaian.** (a) *c* = 35/58,44 = 0,599 M; π = 2 × 0,599 × 0,08314 × 298,15 = **29,7 bar**. (b) Garam yang sama dalam separuh volume: π ≈ **59,4 bar**. (c) *W* = 29,7 bar × ln 2/0,5 = 41,2 bar. Karena 1 bar = 10⁵ J/m³, *W* = 4,12 × 10⁶ J/m³ = **1,14 kWh/m³**.

**Memahami hasil.** Pada awal pemisahan, selisih tekanan 40 bar masih mampu mendorong air menembus membran. Namun, garam yang tertinggal menempati volume air yang makin kecil, sehingga larutannya makin pekat dan tekanan osmotiknya makin tinggi. Pada perolehan 50 %, tekanan yang sama tidak lagi cukup karena tekanan osmotik setempat sudah mendekati 59,4 bar. Agar air terus mengalir ke arah permeat di sepanjang modul, kita perlu memeriksa selisih tekanan setempat sampai ke ujung konsentrat. Penurunan tekanan sepanjang saluran dan polarisasi di permukaan membuat syarat di ujung itu makin berat.

Mengapa tekanan rata-rata untuk kerja minimum hanya 41,2 bar? Sebagian air diambil saat larutannya masih encer sehingga tekanan yang diperlukan saat itu lebih rendah. Hanya tetes terakhir yang memerlukan 59,4 bar, jadi nilai rata-ratanya wajar berada di antara 29,7 dan 59,4 bar. Untuk mengubahnya ke satuan listrik, kita gunakan 1 kWh = 3,6 × 10⁶ J. Energi 1,14 kWh/m³ adalah batas terendah menurut model reversibel. Pompa nyata, hambatan membran, dan aliran dalam saluran menambah kebutuhan energi di atas batas itu.

Air laut sendiri mengandung campuran ion yang saling berinteraksi. Sebagai gambaran, faktor koreksi osmotik 0,90 menurunkan taksiran awal menjadi 0,90 × 29,7 ≈ 26,7 bar. Faktor yang sama belum tentu berlaku untuk konsentrat. Jika kita hendak membandingkan RO dengan distilasi, kita juga perlu membedakan energi listrik dari kalor, karena satu kWh listrik tidak setara begitu saja dengan satu kWh kalor, lalu memperhitungkan pemulihan energi pada kedua proses.
:::

::: {.otak}
**Otak-atik · Air yang terlalu murni tetapi asam**

Air dari depot isi ulang yang memakai RO sering memiliki daya hantar hanya beberapa µS/cm, tetapi bila pH-nya diukur, hasilnya sekitar 5,5–6. Bagaimana air yang hampir tanpa ion dapat bersifat asam? Coba jelaskan sebelum membaca.

Pada Contoh 17.9 kita mengikuti perubahan resistivitas air yang menyerap CO₂. Kali ini kita cukup memakai langkah awal hitungan yang sama, yaitu mencari [H⁺]. CO₂ yang mencapai permeat dapat berasal dari umpan maupun dari udara setelah air ditampung. Andaikan air sudah setimbang dengan udara pada 25 °C, hampir tidak mengandung penyangga, dan *p*CO₂ = 4,2 × 10⁻⁴ atm. Dengan *K*H = 0,034 M/atm dan *K*a1 = 4,45 × 10⁻⁷, kita peroleh

[H⁺] = √(*K*a1 × *K*H × *p*CO₂) = √(4,45 × 10⁻⁷ × 0,034 × 4,2 × 10⁻⁴) = 2,5 × 10⁻⁶ M, pH = **5,6**.

Konsentrasi H⁺ sebesar 2,5 µmol/L sudah cukup untuk menurunkan pH sampai 5,6, padahal jumlah ion yang menyumbang daya hantar masih sangat kecil. Di dalam air tanah yang kaya bikarbonat, penambahan CO₂ yang sama menimbulkan perubahan pH yang jauh lebih kecil karena bikarbonat bertindak sebagai penyangga. Setelah sebagian besar bikarbonat tertahan oleh RO, kemampuan menyangga itu ikut hilang. Jadi, pH 5,6 di sini menandakan air yang hampir tanpa penyangga, bukan air yang mengandung banyak asam.

Angka 5,6 juga sering dipakai sebagai pembanding sederhana untuk air hujan yang setimbang dengan CO₂. Komposisi udara dan zat lain yang ikut larut dapat menggeser nilai tersebut. Pada air berdaya hantar rendah, pembacaan elektrode pH sendiri dapat lambat dan peka terhadap potensial sambungan cairan. Karena itu, catat dahulu keadaan sampel saat diukur, misalnya suhu dan lamanya terkena udara, sebelum menafsirkan selisih beberapa persepuluh satuan pH.
:::

Tadi kita menaikkan tekanan untuk memperoleh lebih banyak air. Ternyata tekanan yang lebih tinggi juga dapat menurunkan kadar garam permeat. Untuk melihat kaitannya, kita ikuti air dan garam secara terpisah. Dalam model difusi–larutan, fluks air *J*w = *A*(Δ*P* − Δπ), dengan *A* menyatakan permeansi air. Jika polarisasi diabaikan, fluks massa garam *J*s = *B*(*c*f − *c*p), dengan *B* menyatakan koefisien perpindahan garam melintasi membran. Perhatikan bahwa tekanan hanya muncul dalam fluks air, tidak dalam fluks garam. Bila *B* dalam LMH dan kadar garam dalam mg/L, satuan *J*s adalah mg m⁻² h⁻¹.

Semua garam yang menembus membran ikut keluar bersama permeat. Jadi, *J*s = *J*w*c*p. Menyamakan kedua bentuk *J*s memberi $c_\mathrm p=Bc_\mathrm f/(J_\mathrm w+B)$. Bila *J*w jauh lebih besar daripada *B*, penyebutnya dapat kita dekati dengan *J*w saja. Jika tekanan dinaikkan pada kadar umpan tetap, garam yang lolos per satuan waktu hampir tidak berubah, sedangkan air yang mengencerkannya bertambah. Itulah sebabnya permeat menjadi lebih encer.

::: {.contoh}
**Contoh 17.17 · Tekanan yang lebih tinggi, permeat yang lebih murni**

Air payau setara NaCl 2,0 g/L diolah dengan membran RO yang memiliki *A* = 1,0 L m⁻² h⁻¹ bar⁻¹ dan *B* = 0,15 L m⁻² h⁻¹ pada 25 °C. Hitung fluks air, konsentrasi permeat, dan rejeksi pada Δ*P* = 8, 12, dan 16 bar. Anggap *c*p jauh lebih kecil daripada *c*f dan abaikan polarisasi konsentrasi.

**Rencana.** Hitung π umpan dengan persamaan (17.11), lalu *J*w = *A*(Δ*P* − π) (π permeat dapat diabaikan), *J*s ≈ *B c*f, dan *c*p = *J*s/*J*w.

**Perkiraan.** π ≈ 2 × 0,034 M × 25 L bar/mol ≈ 1,7 bar. Pada 8 bar fluks sekitar 6 LMH; *B c*f = 300 mg m⁻² h⁻¹ dibagi 6 L: sekitar 50 mg/L.

**Penyelesaian.** π = 2 × (2,0/58,44) × 0,08314 × 298,15 = 1,70 bar. Pada 8 bar tersisa tekanan efektif 8,00 − 1,70 = 6,30 bar. Fluks airnya 1,0 × 6,30 = 6,30 LMH. Fluks garam mendekati 0,15 × 2.000 = 300 mg m⁻² h⁻¹. Maka setiap liter permeat membawa sekitar 300/6,30 = 47,6 mg garam dan rejeksinya 1 − 47,6/2.000 ≈ 0,976. Kita ulangi langkah yang sama untuk kedua tekanan lainnya.

| Δ*P* (bar) | 8 | 12 | 16 |
|---|---|---|---|
| *J*w (L m⁻² h⁻¹) | 6,3 | 10,3 | 14,3 |
| *c*p (mg/L) | 48 | 29 | 21 |
| *R* | 0,976 | 0,985 | 0,990 |

**Memahami hasil.** Tekanan yang diberikan naik dua kali, tetapi tekanan efektif naik dari 6,3 menjadi 14,3 bar. Karena itu fluks air naik lebih dari dua kali lipat. Sebagai pemeriksaan pendekatan, pada 8 bar persamaan lengkap untuk kadar permeat dengan fluks air yang sama memberi 300/(6,30 + 0,15) = 46,5 mg/L. Selisihnya dari 47,6 mg/L sekitar 2 %. Pada tekanan lebih tinggi, pengaruh *B* dalam penyebut makin kecil sehingga pendekatan kita makin baik.

Sebaliknya, pendekatan ini gagal ketika aliran air hampir berhenti. Selama alat berhenti, garam masih dapat berdifusi ke sisi permeat tanpa banyak air baru yang mengencerkannya. Ketika alat dinyalakan lagi, fraksi pertama dapat lebih asin daripada permeat pada operasi tunak. Karena itu, periksa kapan konduktivitas keluaran kembali stabil sebelum mengambil sampel yang mewakili operasi tunak.
:::

Sampai di sini kita memperhatikan permeat. Kini lihat sisi yang lain. Setiap liter air yang kita tampung meninggalkan sebagian besar garamnya di saluran konsentrat. Dengan rejeksi sempurna dan tanpa pengendapan, faktor pemekatannya 1/(1 − *r*), yaitu 2 pada perolehan 50 %, 4 pada 75 %, dan 10 pada 90 %. Jika Ca²⁺ dan SO₄²⁻ masing-masing menjadi empat kali lebih pekat, hasil kali konsentrasinya menjadi enam belas kali semula. Karena itu, risiko **pengerakan** dapat meningkat jauh lebih cepat daripada kadar satu ion saja.

Untuk menilai risiko kerak CaSO₄, kita bandingkan hasil kali keaktifan ionnya dengan *K*sp. Untuk CaCO₃ kita perlu pula menghitung berapa bagian karbon anorganik yang berupa CO₃²⁻ pada pH kerja. Pengasaman menggeser karbonat ke arah HCO₃⁻ dan CO₂ sehingga dapat menurunkan risiko kerak karbonat. CO₂ yang terbentuk dapat ikut mencapai permeat, seperti pada Otak-atik tadi. Kerak sulfat atau silika memerlukan penilaian tersendiri karena sulfat dan silika hampir tidak terpengaruh oleh pengasaman ringan. Bergantung pada komposisi air, pengolahan awal dapat mencakup pelunakan atau penggunaan zat penghambat kerak. Perhitungan kesetimbangan di Bab 4 dan Bab 5 membantu menentukan batas perolehan yang masuk akal.

::: {.ilmuwan}
**Jejak ilmuwan · Loeb, Sourirajan, dan membran yang tipis di satu sisi**

Pada akhir 1950-an, para peneliti sudah tahu bahwa lapisan selulosa asetat dapat menahan garam sambil meloloskan air; Reid dan Breton di Universitas Florida menunjukkannya pada 1959. Masalahnya terletak pada fluks. Lapisan yang cukup kuat untuk menahan tekanan puluhan bar terlalu tebal, sehingga air yang menembusnya terlalu sedikit untuk berguna.

Sekitar tahun 1960, Sidney Loeb dan Srinivasa Sourirajan di University of California, Los Angeles, menemukan cara membagi kedua tugas itu di antara dua bagian membran. Mereka mencetak larutan selulosa asetat dengan bahan pembentuk pori. Setelah sebagian pelarut di permukaan menguap, lapisan itu dicelupkan ke dalam air dingin dan kemudian diberi perlakuan panas. Pada satu sisi terbentuk kulit rapat yang sangat tipis, sementara bagian di bawahnya tetap tebal dan berpori.

Kulit tipis pada **membran asimetris** itulah yang menahan garam. Karena air hanya perlu menempuh jarak yang pendek di dalam kulit tersebut, fluksnya meningkat. Bagian berpori di bawahnya memberi kekuatan mekanis. Pada 1965 instalasi RO di Coalinga, California, mulai beroperasi. Pembagian fungsi antara lapisan selektif dan penyangga ini juga dapat kita kenali pada membran komposit poliamida modern.

*Pelajaran untuk kita.* Perhatikan di mana ketebalan lapisan masuk dalam hitungan. Pada persamaan (17.7), pengaruh ketebalan itu sudah tercakup dalam *L*p. Untuk bahan homogen yang sama, jarak difusi yang lebih pendek memperbesar permeansi jika hambatan penyangga dapat diabaikan. Dengan memberi tugas menahan tekanan kepada lapisan penyangga, Loeb dan Sourirajan dapat memperpendek jarak yang harus ditempuh air di bagian yang paling sukar dilaluinya.
:::

::: {.kuis}
**Kuis cepat 17.8**

(a) Hitung tekanan osmotik air payau dengan NaCl 3000 mg/L pada 25 °C. Mengapa pada perolehan air yang sama kebutuhan energi pemompaan RO dapat lebih kecil untuk air payau daripada untuk air laut? (b) Larutan glukosa 0,20 M dan NaCl 0,10 M memiliki tekanan osmotik yang hampir sama. Mengapa?
:::

## 17.9 Elektrodialisis dan membran penukar ion

Pada RO kita memindahkan air dan meninggalkan sebagian besar ion di sisi umpan. Cara lain untuk memperoleh air yang lebih tawar adalah memindahkan ion-ionnya ke saluran sebelah. Jika kita pasang dua elektrode, Na⁺ dan Cl⁻ akan bergerak berlawanan arah. Agar ion yang sudah berpindah tidak langsung bercampur kembali, kita perlu membran yang hanya memberi jalan kepada ion dengan tanda muatan tertentu.

Bayangkan gugus sulfonat pada resin di awal bab kini ditambatkan pada lembaran polimer. Muatan negatif tetap pada lembaran itu diimbangi oleh kation yang dapat bergerak. Karena ion yang bergerak di dalamnya hampir seluruhnya kation, **membran penukar kation** terutama menghantarkan kation. Pada **membran penukar anion**, gugus amonium kuaterner yang positif justru diimbangi oleh anion. Ion yang tandanya sama dengan muatan tetap disebut **koion**. Berkurangnya kadar koion di dalam membran akibat pembagian ion pada kesetimbangan disebut **eksklusi Donnan**.

::: {.dalam}
**Lebih dalam: dari mana eksklusi Donnan berasal?**

Untuk menghitung besarnya eksklusi ini, kita mulai dari membran penukar kation yang direndam dalam NaCl berkonsentrasi *c* tanpa arus. Nyatakan besar muatan negatif tetap *X* dan kedua konsentrasi ion dalam membran per liter fase cair yang sama di dalam membran. Karena muatan tiap ion satu, kenetralan listrik memberi [Na⁺]m = [Cl⁻]m + *X*.

Kelebihan kation di dalam membran berkaitan dengan beda potensial listrik antara kedua fase. Pada kesetimbangan, pengaruh beda potensial itu pada Na⁺ dan Cl⁻ sama besar dan berlawanan tanda. Bila kedua hubungan kesetimbangan elektrokimia dijumlahkan, suku listriknya saling meniadakan. Yang tersisa adalah jumlah logaritma keaktifan kedua ion, atau dalam bentuk lain, hasil kali keaktifannya. Dalam model ideal yang mengabaikan perbedaan afinitas nonlistrik antara kedua fase, hubungan itu menjadi

[Na⁺]m[Cl⁻]m = *c*².

Kedua persamaan memberi [Cl⁻]m = (−*X* + √(*X*² + 4*c*²))/2. Bila *X* ≫ *c*, hasilnya [Cl⁻]m ≈ *c*²/*X*. Untuk *X* = 2,0 M (khas membran) dan *c* = 0,010 M, [Cl⁻]m = 5,0 × 10⁻⁵ M: klorida di dalam membran **200 kali** lebih encer daripada di larutan. Pada *c* = 0,10 M perbandingannya 20, dan pada *c* = 0,50 M hanya 4,2.

Perubahan dari 200 menjadi 4,2 memperlihatkan mengapa membran yang sangat selektif di air encer masih dapat meloloskan cukup banyak koion di air garam. Membrannya sama dalam ketiga hitungan itu, dan *X* tetap 2,0 M. Yang berubah hanyalah besarnya *X* dibandingkan dengan konsentrasi di luar. Pada butiran resin pun berlaku pertimbangan serupa. Dalam pemisahan melalui **eksklusi ion**, asam lemah yang sebagian besar netral dapat memasuki air dalam resin sulfonat lebih leluasa daripada anion asam kuat. Karena menempuh volume cairan tambahan, asam lemah itu dapat keluar belakangan.
:::

**Elektrodialisis** (ED) menyusun membran penukar kation dan membran penukar anion berselang-seling di antara dua elektrode sehingga terbentuk banyak bilik sempit, sering kali sampai ratusan. Ketika arus dialirkan, kation bergerak ke katode dan anion ke anode. Di satu bilik, kation keluar melalui membran kation di satu sisi dan anion keluar melalui membran anion di sisi lain. Bilik ini menjadi makin encer dan disebut **diluat**. Di bilik sebelahnya, ion masuk tetapi sukar keluar karena membran berikutnya bermuatan sama dengan ion itu. Bilik ini menjadi makin pekat dan disebut **konsentrat**. Satu pasangan bilik disebut **pasangan sel**.

![Gambar 17.5 Tanda pada setiap membran menyatakan muatan tetapnya. Ikuti kedua ion dari bilik tengah (diluat). Na⁺ keluar ke kanan melalui membran kation. Cl⁻ keluar ke kiri melalui membran anion. Kedua bilik tetangga mendapat tambahan garam dari pasangan bilik di kedua sisinya.](fig/elektrodialisis.png)

Sekarang kita hitung arus yang harus disediakan. Misalkan *Q* adalah debit total semua aliran diluat dalam L/s. Simbol *Q* di sini menyatakan debit, sedangkan dalam pembahasan resin tadi *Q* menyatakan kapasitas. Jika perubahan volume akibat perpindahan air dapat diabaikan, penurunan konsentrasi Δ*c* mol/L berarti setiap detik kita memindahkan *Q*Δ*c* mol garam.

Untuk setiap mol NaCl, satu mol Na⁺ melewati membran kation dan satu mol Cl⁻ melewati membran anion di sisi lain. Keduanya meneruskan arus yang sama pada dua bagian rangkaian yang tersusun seri, sehingga muatannya tidak boleh kita jumlahkan. Cukup hitung ekuivalen salah satu tanda muatan. Jadi, banyaknya ekuivalen per mol garam *z* adalah 1 untuk NaCl dan 2 untuk CaCl₂. Dengan tetapan Faraday *F* = 96 485 C/mol muatan elementer, satu pasangan sel ideal memerlukan *zFQ*Δ*c* coulomb per detik.

Dalam tumpukan dengan *n* pasangan sel yang tersusun seri secara listrik, arus yang sama melewati setiap pasangan dan memindahkan garam di masing-masing pasangan itu. Jika fraksi arus yang efektif memindahkan garam adalah η, seluruh pasangan bersama-sama memindahkan *n*η*I*/*F* ekuivalen per detik. Menyamakan laju itu dengan kebutuhan pemindahan garam memberi

$$I = \frac{z\,F\,Q\,\Delta c}{n\,\eta} \qquad \text{(17.12)}$$

Dengan satuan di atas, hasilnya dalam C/s atau ampere. Kebocoran koion dan perpindahan balik garam dapat menurunkan efisiensi arus. Karena η berada di penyebut, arus yang harus disediakan bertambah ketika efisiensi turun.

::: {.contoh}
**Contoh 17.18 · Arus untuk mengurangi kadar garam air payau**

Air payau NaCl 0,050 M harus diturunkan menjadi 0,005 M dengan laju 1,0 m³/jam, memakai tumpukan elektrodialisis dengan 100 pasangan sel dan efisiensi arus 90 %. Hitung arus yang diperlukan.

**Rencana.** Ubah debit seluruh diluat menjadi liter per detik. Kalikan dengan selisih konsentrasi NaCl untuk memperoleh mol garam yang harus dipindahkan setiap detik. Karena *z* = 1, nilai itu juga menyatakan ekuivalen per detik.

**Perkiraan.** Setiap detik kita mengolah sekitar 0,28 L air. Dengan penurunan kadar 0,045 mol/L, ada sekitar 0,0125 mol NaCl yang harus dipindahkan setiap detik. Satu pasangan ideal perlu sekitar 1.200 A. Seratus pasangan pada efisiensi 90 % memerlukan sekitar 1.200/90 atau 13 A.

**Penyelesaian.** *Q* = 1000/3600 = 0,2778 L/s; laju garam = 0,2778 × 0,045 = 0,0125 mol/s. Dengan persamaan (17.12): *I* = 1 × 96 485 × 0,0125/(100 × 0,90) = **13,4 A**.

**Memahami hasil.** Kita dapat memeriksa 13,4 A dengan menghitung kembali garam yang dipindahkan. Dalam satu detik, setiap pasangan memindahkan 0,90 × 13,4/96 485 ≈ 0,000125 mol NaCl. Seratus pasangan bersama-sama memindahkan 0,0125 mol, tepat sebanyak yang harus kita keluarkan dari aliran diluat. Arus sekecil ini cukup karena setiap elektron yang lewat di rangkaian luar dipakai berulang kali, sekali di setiap pasangan sel. Namun, arus saja belum menunjukkan energi yang dipakai. Untuk menilai kebutuhan listriknya, kita juga perlu mengetahui tegangan seluruh tumpukan.
:::

Tegangan yang diperlukan untuk mempertahankan arus bergantung pada hambatan larutan dan membran serta perbedaan konsentrasi antara kedua bilik. Ketika diluat makin encer, daya hantarnya turun. Pada saat yang sama, persediaan ion di dekat permukaan membran makin sulit mengikuti laju perpindahannya. Kita bertemu lagi dengan lapisan batas dari subbab 17.6. Bedanya, di sini ion di sisi diluat justru berkurang di dekat permukaan membran, bukan menumpuk.

Ketika konsentrasi garam di permukaan mendekati nol, kita mendekati **rapat arus batas**. Besarnya bergantung pada konsentrasi diluat dan perpindahan massa dari aliran utama. Di atas batas ini, disosiasi air dapat menghasilkan H⁺ dan OH⁻ yang ikut membawa arus. Perubahan pH setempat dapat memicu pengendapan Mg(OH)₂ atau CaCO₃. Gerakan cairan yang ditimbulkan medan listrik juga dapat membawa tambahan ion ke permukaan. Jadi, di atas rapat arus batas, menaikkan arus tidak lagi menaikkan pemindahan garam dalam perbandingan yang sama; sebagian energinya habis untuk hal lain.

Pada **elektrodialisis dengan pembalikan polaritas** (EDR), arah medan listrik dibalik secara berkala dan jalur pengumpulan air dialihkan mengikuti pertukaran fungsi bilik. Perubahan ini membantu membatasi penumpukan kerak. Pada **elektrodeionisasi** (EDI), bilik diluat diisi resin penukar ion agar ion masih mempunyai lintasan penghantar ketika air sudah sangat encer. Di daerah kontak antarbahan penukar, disosiasi air menyediakan H⁺ dan OH⁻ untuk mengembalikan resin ke bentuk semula. Inilah sebabnya EDI dapat terus meregenerasi resin selama operasi. Dalam rangkaian pemurnian air, EDI sering ditempatkan sesudah RO.

::: {.contoh}
**Contoh 17.19 · Energi listrik untuk mengurangi kadar garam air payau**

Untuk tumpukan pada Contoh 17.18 (13,4 A, 100 pasangan sel, 1,0 m³/jam), anggap tegangan rata-rata 1,0 V per pasangan sel. Hitung daya listrik dan energi per meter kubik air tawar. Bagaimana energinya bila air payau hanya perlu diturunkan dari 0,050 M menjadi 0,025 M?

**Rencana.** Tegangan tiap pasangan dijumlahkan karena susunannya seri. Kalikan tegangan total dengan arus untuk memperoleh daya dalam watt, kemudian bagi daya dalam kW dengan debit dalam m³/jam. Kita hitung energi tumpukan saja dengan mengabaikan rugi pada elektrode, catu daya, dan pompa.

**Perkiraan.** Dengan arus sekitar 13 A dan tegangan 100 V, daya listrik yang diperlukan sekitar 1300 W atau 1,3 kW. Dalam satu jam, alat mengolah 1 m³ air dan menggunakan sekitar 1,3 kWh, sehingga kebutuhan energinya sekitar 1,3 kWh/m³.

**Penyelesaian.** Tegangan tumpukan = 100 × 1,0 = 100 V; daya = 13,4 × 100 = **1,34 kW**; energi = 1,34 kWh untuk 1,0 m³, yaitu **1,34 kWh/m³**. Bila Δ*c* hanya 0,025 M, bukan 0,045 M, arus dan energi turun sebanding, menjadi sekitar 0,025/0,045 = 0,56 kali, sekitar **0,74 kWh/m³**, dengan anggapan tegangan per pasangan sel sama.

**Memahami hasil.** Arus yang sama melewati setiap pasangan membran. Jika jumlah pasangan digandakan, setiap satuan muatan yang melalui rangkaian luar dapat memindahkan garam dua kali lebih banyak pada efisiensi arus yang sama. Untuk mempertahankan laju pemindahan garam semula, kita hanya memerlukan separuh arus. Jika tegangan per pasangan tetap, tegangan total menjadi dua kali lipat sehingga daya listrik tetap. Sebaliknya, bila sasaran penurunan kadar garam dikurangi, jumlah muatan yang harus lewat memang berkurang. Itulah alasan elektrodialisis menarik untuk air payau yang hanya perlu dikurangi sebagian garamnya. Untuk membandingkannya dengan RO pada air laut, kita perlu menghitung kembali tegangan, efisiensi arus, perolehan air, dan energi pemompaan pada mutu produk yang sama.
:::

Kegunaan membran penukar kation dapat pula kita lihat pada industri **klor-alkali**. Di ruang anode, Cl⁻ dioksidasi menjadi Cl₂. Di ruang katode, air direduksi menjadi H₂ dan OH⁻. Ion Na⁺ yang melintasi membran menuju ruang katode mengimbangi muatan OH⁻ yang terbentuk di sana. Karena membran membatasi perpindahan Cl⁻ ke katode dan perpindahan OH⁻ ke anode, larutan NaOH dapat diperoleh dengan kadar klorida rendah. Seberapa rendah kadar itu bergantung antara lain pada selektivitas dan keutuhan membran.

::: {.kuis}
**Kuis cepat 17.9**

(a) Mengapa membran penukar kation menolak Cl⁻ dengan baik pada NaCl 0,01 M tetapi kurang baik pada 0,5 M? (b) Bila jumlah pasangan sel dinaikkan menjadi 200 tanpa mengubah aliran dan Δ*c*, berapa arus yang diperlukan?
:::

## 17.10 Membran dalam analisis dan industri

Di dalam sel klor-alkali, perpindahan Na⁺ mengubah komposisi larutan yang kita kumpulkan. Di dalam alat analisis, jumlah zat yang berpindah jauh lebih sedikit, tetapi perpindahan itulah yang menentukan sinyal. Ada alat yang langsung membaca potensial pada membran, ada pula yang memanfaatkan membran untuk mengubah sampel sebelum pengukuran. Berikut beberapa contohnya.

- **Elektrode selektif ion** menghasilkan potensial yang terutama bergantung pada keaktifan ion sasaran. Contohnya adalah membran kaca untuk pH, kristal LaF₃ untuk fluorida, serta membran polimer dengan valinomisin untuk K⁺. Ion lain dapat ikut memengaruhi respons, sebagaimana akan dibahas dalam *Kimia Analitik 2*.
- **Elektrode difusi gas** memanfaatkan perpindahan molekul netral seperti NH₃ dan CO₂ melalui membran hidrofobik. Pada pengukuran amonia, pembasaan memperbesar bagian amonia yang berupa NH₃. Setelah mencapai larutan di balik membran, NH₃ mengubah pH larutan itu sehingga timbul respons elektrode.
- **Supresor kromatografi ion** ditempatkan sesudah kolom pemisah dan sebelum detektor konduktivitas. Anion yang sudah terpisah masih berada dalam eluen yang juga menghantarkan listrik. Supresor mengganti ion lawan agar daya hantar eluen turun dan perubahan akibat lewatnya analit lebih mudah terbaca.
- **Hemodialisis** mempertemukan darah dan dialisat pada sisi berbeda dari membran serat berongga. Urea dan zat terlarut kecil lain dapat berpindah mengikuti perbedaan potensial kimianya. Komposisi dialisat memengaruhi arah dan besarnya perpindahan elektrolit, sedangkan beda tekanan membantu mengeluarkan kelebihan air. Membran ini menggantikan sebagian fungsi penyaringan ginjal, termasuk pembuangan zat sisa, tetapi tidak mengambil alih fungsi hormonalnya.
- **Pengolahan sampel** juga banyak memakai membran. Penyaringan 0,45 µm dipakai dalam analisis air, dan ultrafiltrasi membuang protein sebelum analisis obat dalam plasma. Dengan dialisis mikro, cairan antarsel dapat diambil dari jaringan hidup.

::: {.contoh}
**Contoh 17.20 · Mengapa kromatografi ion perlu supresor?**

Eluen kromatografi anion berisi Na₂CO₃ 3,5 mM dan NaHCO₃ 1,0 mM. Gunakan konduktivitas molar ion dalam S cm² mol⁻¹ berikut ini. Untuk Na⁺ nilainya 50,1, untuk CO₃²⁻ 138,6 per mol ion, untuk HCO₃⁻ 44,5, untuk H⁺ 349,8, dan untuk Cl⁻ 76,3. (a) Taksir konduktivitas latar awal dengan komposisi stoikiometrik, abaikan hidrolisis dan interaksi antarion. (b) Sesudah seluruh Na⁺ ditukar dengan H⁺, anggap semua karbon anorganik tetap terlarut sebagai sistem asam karbonat dengan *K*a1 = 4,45 × 10⁻⁷. Taksir latar baru. (c) Sebagai pembanding terpisah, hitung konduktivitas larutan NaCl dan HCl yang masing-masing 0,10 mM dalam air.

**Rencana.** Dalam satu liter, 3,5 mmol Na₂CO₃ menyumbang 7,0 mmol Na⁺. NaHCO₃ menyumbang 1,0 mmol Na⁺ lagi. Jadi, supresor menukar 8,0 mmol Na⁺ per liter, sementara jumlah karbon tetap 3,5 + 1,0 = 4,5 mmol/L. Sesudah pertukaran, sebagian besar karbon berada sebagai CO₂ terlarut dan H₂CO₃ yang kita hitung bersama. Daya hantar kini terutama berasal dari H⁺ dan HCO₃⁻ hasil ionisasi pertama.

**Perkiraan.** Sebelum supresi, sumbangan Na⁺ saja sudah sekitar 8 × 50 = 400 µS/cm. Sesudah supresi hanya sebagian kecil asam karbonat yang terion. Dengan [H⁺] sekitar 4 × 10⁻⁵ M, latar yang kita harapkan tinggal belasan µS/cm.

**Penyelesaian.** (a) Konsentrasi 1 mM sama dengan 10⁻⁶ mol/cm³. Ketika kita mengalikannya dengan konduktivitas molar dan mengubah S/cm menjadi µS/cm, faktor 10⁻⁶ dan 10⁶ saling meniadakan. Jadi, untuk konsentrasi dalam mM, kita dapat langsung menjumlahkan hasil kali kadar dan konduktivitas molar tiap ion. Hasilnya 8,0 × 50,1 + 3,5 × 138,6 + 1,0 × 44,5 = **930,4 µS/cm**.

(b) Misalkan konsentrasi H⁺ yang terbentuk adalah *x* mol/L. Dengan mengabaikan ionisasi kedua dan autoionisasi air, [HCO₃⁻] = *x* dan konsentrasi bentuk netral 0,0045 − *x*. Jadi, $x^2/(0{,}0045-x)=4{,}45\times10^{-7}$. Akar positifnya 4,45 × 10⁻⁵ M atau 0,0445 mM. Latar yang kita peroleh mendekati 0,0445 × (349,8 + 44,5) = **17,6 µS/cm**.

(c) Untuk NaCl 0,10 mM kita peroleh 0,10 × (50,1 + 76,3) = **12,64 µS/cm**. Untuk HCl 0,10 mM hasilnya 0,10 × (349,8 + 76,3) = **42,61 µS/cm**.

**Memahami hasil.** Latar eluen dalam model ini turun sekitar 53 kali, sehingga perubahan kecil akibat lewatnya analit lebih mudah terlihat. Untuk memahami peran ion lawan, bandingkan kedua larutan pada bagian (c). Kontribusi Cl⁻ pada keduanya sama, yaitu 7,63 µS/cm. Seluruh selisihnya berasal dari H⁺ yang mobilitasnya jauh lebih tinggi daripada Na⁺. Akibatnya, konduktivitas larutan HCl sekitar 3,4 kali konduktivitas larutan NaCl pada kadar yang sama.

Di dalam detektor, pita klorida lewat bersama eluen. Tambahan H⁺ menggeser kesetimbangan asam karbonat dan dapat mengurangi ionisasi asam itu. Karena itu, tinggi puncak di atas garis dasar belum tentu naik 3,4 kali. Untuk menilai kepekaan dan nisbah sinyal terhadap derau, kita masih perlu mengukur sederet baku serta fluktuasi garis dasar pada kondisi pemisahan yang sebenarnya.
:::

Dalam contoh supresor kita sengaja mengubah bentuk kimia zat sebelum membaca sinyal. Ketika mengukur **fraksi bebas obat** dalam plasma, kita justru ingin mempertahankan pembagian zat yang sudah ada. Sebagian obat berikatan dengan protein seperti albumin dan sebagian lagi berada bebas dalam cairan. Bila albumin beserta obat yang terikat tertahan oleh membran UF, kadar obat dalam ultrafiltrat dapat kita gunakan untuk menaksir kadar bebas.

Taksiran itu baik bila obat bebas mudah menembus membran, tidak banyak menempel pada alat, dan kesetimbangan pengikatan tidak bergeser berarti selama pemisahan. Perubahan suhu atau pH, kebocoran protein, dan pengambilan filtrat dalam jumlah besar dapat mengubah hasil. Karena itu kita perlu menilai proses penyaringan bersama pengukuran kadarnya.

::: {.contoh}
**Contoh 17.21 · Obat bebas dalam plasma**

Pada contoh ini kadar fenitoin total dalam plasma 10,0 µg/mL dan kadar dalam sebagian kecil ultrafiltrat 0,80 µg/mL. Larutan baku fenitoin dalam penyangga tanpa protein memberi konsentrasi filtrat yang sama dengan konsentrasi awal. Taksir fraksi bebas dan jelaskan informasi apa yang diberikan oleh uji penyangga.

**Rencana.** Kita bandingkan dua konsentrasi pada basis volume yang dianggap setara. Pembilangnya kadar obat bebas yang ditaksir dari filtrat, sedangkan penyebutnya mencakup obat bebas dan obat yang terikat. Jika kita membagi massa obat dalam sedikit filtrat dengan massa seluruh obat dalam tabung, hasilnya bergantung pada banyaknya filtrat yang diambil dan tidak menyatakan fraksi bebas.

**Perkiraan.** Jika fenitoin bebas melewati membran tanpa kehilangan, kadar dalam ultrafiltrat mewakili kadar obat bebas di plasma. Dari 10 µg/mL fenitoin total, hanya 0,8 µg/mL yang terukur dalam ultrafiltrat. Kita memperkirakan sekitar 8 % fenitoin bebas dan 92 % terikat protein sebelum memperhitungkan hasil uji membran.

**Penyelesaian.** Fraksi bebas *f*u = 0,80/10,0 = **0,080** (8,0 %), sehingga 92 % terikat protein.

**Memahami hasil.** Larutan penyangga berfungsi sebagai pembanding karena tidak mengandung protein yang dapat mengikat obat. Jika kadarnya turun sesudah penyaringan, kita perlu menyelidiki kehilangan pada membran atau bagian alat lain. Hasil 100 % pada contoh ini mendukung penggunaan kadar filtrat sebagai taksiran awal. Namun, permukaan membran yang telah bersentuhan dengan plasma dapat berperilaku lain. Untuk memastikan taksiran 8,0 % itu, kita perlu memeriksa pengaruh matriks dan memastikan protein tidak ikut lolos.
:::

Perbedaan antara besaran yang dibaca alat dan besaran yang ingin kita laporkan juga kita jumpai pada alat **TDS** (*total dissolved solids*) saku. Alat ini mengukur konduktivitas, lalu memperkirakan kadar padatan terlarut dengan faktor yang bergantung pada komposisi garam. Misalnya, jika angka konduktivitas dalam µS/cm dikalikan 0,65, pembacaan 450 µS/cm akan ditampilkan sebagai 292,5 mg/L atau sekitar 290 mg/L. Pada faktor 0,50, air yang sama akan terbaca 225 mg/L. Kedua angka itu berasal dari satu pengukuran listrik yang sama. Karena itu, saat membandingkan dua hasil TDS, pastikan faktor konversinya sama.

::: {.kuis}
**Kuis cepat 17.10**

(a) Mengapa sampel harus dibasakan sebelum NH₄⁺ dapat ditentukan dengan elektrode difusi gas amonia? (b) Pada kromatografi kation dengan eluen HCl, supresor harus mengubah eluen menjadi apa agar latarnya rendah?
:::

::: {.awas}
**Awas · Kesalahan yang sering terjadi dengan resin dan membran**

1. **Lupa satuan ekuivalen.** Satu milimol Ca²⁺ memakai 2 meq kapasitas resin. Menghitung kapasitas dalam milimol membuat kolom tampak dua kali lebih besar daripada sesungguhnya untuk ion bermuatan dua, dan tiga kali untuk Fe³⁺ atau Al³⁺.
2. **Resin kering dimasukkan langsung ke kolom.** Resin mengembang ketika basah; kolom kaca yang diisi resin kering lalu dibasahi dapat pecah. Rendam dulu resin dalam air atau eluen, baru dikemas.
3. **Mengabaikan bentuk awal resin dan blangko.** Pada Contoh 17.5, sebagian resin yang masih berbentuk Na⁺ mengurangi H⁺ yang dapat dilepaskan sehingga hasil bisa terlalu rendah. Jika sisa asam regenerasi belum terbilas, titran justru ikut menetralkan asam itu sehingga hasil terlalu tinggi. Periksa bilasan dan blangko sebelum menafsirkan volume titran.
4. **Menyamakan cara menyimpan semua membran.** Pengeringan dapat mengubah struktur beberapa jenis membran yang sudah dibasahi. Ikuti ketentuan penyimpanan untuk bahan dan jenis membran yang digunakan.
5. **Mengabaikan adsorpsi.** Bila kadar analit dalam filtrat rendah, periksa apakah sebagian menempel pada membran. Bandingkan kadar baku sebelum dan sesudah penyaringan, lalu periksa apakah matriks sampel mengubah perolehannya.
:::

::: {.inti}
**Inti bab**

1. Resin penukar ion membawa gugus bermuatan tetap dan ion lawan yang dapat ditukar; kapasitas dihitung dalam ekuivalen, dan pertukaran selalu stoikiometrik.
2. Koefisien selektivitas membandingkan pembagian dua ion. Pada kadar renik, pengaruh konsentrasi ion eluen terhadap *D*v bergantung pada perbandingan muatan (17.2). Volume retensi mencakup volume fase bergerak (17.4).
3. Pada komposisi relatif Ca²⁺ dan Na⁺ yang sama, pengenceran memperbesar bagian muatan resin yang diimbangi Ca²⁺. Untuk regenerasi kita memakai larutan kaya Na⁺ dengan sedikit Ca²⁺.
4. Eksklusi ukuran memisahkan tanpa interaksi kimia, *V*e = *V*₀ + *K*SEC*V*i (17.5); dialisis berulang bekerja seperti ekstraksi berulang.
5. Proses membran dibedakan menurut gaya dorong (tekanan, konsentrasi, potensial listrik) dan apa yang ditahan; fluks *J* = *L*p(Δ*P* − Δπ) (17.7), rejeksi *R* = 1 − *c*p/*c*f, pemekatan dengan kehilangan (17.9).
6. Pada osmosis balik, beda tekanan harus melampaui beda tekanan osmotik setempat. Pada elektrodialisis, arus yang dibutuhkan mengikuti laju pemindahan ekuivalen garam (17.12).
7. Eksklusi Donnan membuat membran penukar ion selektif, terutama dalam larutan encer.
8. Selektivitas bergantung pada keadaan: isoterm heterovalen (17.3) menunjukkan larutan encer menaikkan faktor pemisahan Ca/Na dari sekitar 3 menjadi 90; resin asam lemah dan resin kelat bergantung pada pH; kapasitas kolom diperebutkan ion matriks.
9. Polarisasi meningkatkan kadar di permukaan membran yang menahan zat. Pada diafiltrasi volume tetap, kadar zat yang lolos bebas tinggal 1/e kali kadar sebelumnya setiap kali ditambahkan satu diavolume penyangga.
:::

::: {.terapan}
**Terapan · Depot air minum isi ulang**

Coba ikuti air dari tangki bahan baku sampai ke galon di sebuah depot isi ulang. Pada salah satu susunan alat, penyaring pasir menahan partikel yang tersuspensi. Karbon aktif kemudian mengadsorpsi sebagian senyawa organik. Jika airnya sadah, pelunak dapat ditempatkan sebelum membran RO agar risiko kerak berkurang. Sesudah penyaringan, pengolahan dapat mencakup disinfeksi dengan ultraviolet atau ozon. Setiap tahap mengatasi gangguan yang berbeda sehingga hasilnya perlu dinilai dengan pengukuran yang sesuai.

Misalkan angka TDS sebelum dan sesudah RO masing-masing 350 dan 35 mg/L dengan pengaturan alat yang sama. Konduktivitas turun sekitar 90 %. Jika kita hanya diberi angka 35 mg/L, kita belum tahu apakah RO-nya bekerja baik atau air bakunya memang sudah rendah garam. Untuk memeriksa ada tidaknya cemaran mikrobiologis atau zat kimia tertentu, kita memerlukan pengujian yang sesuai bagi masing-masing cemaran. Angka TDS saja tidak cukup untuk menyimpulkan bahwa air aman diminum.
:::

## Menuju bab berikutnya

Kita kini dapat kembali ke kolom lantanida di awal bab. Bila kita hanya melihat muatannya, Nd³⁺ dan Pr³⁺ menempati jumlah gugus sulfonat yang sama sehingga tampak mustahil dipisahkan. Ketika larutan sitrat mengalir, sebagian ion logam yang terlepas dari resin membentuk kompleks di dalam larutan. Selama berada sebagai kompleks, yang hanya lemah tertahan oleh resin, logam itu dapat ikut bergerak lebih jauh sebelum kembali terikat pada resin.

Misalkan hanya ion bebas yang tertahan berarti dan fraksi logam terlarut yang bebas adalah α. Dari seluruh logam terlarut berkonsentrasi *c*, hanya α*c* yang tersedia untuk pertukaran sebagai Ln³⁺. Jumlah yang tertahan per volume unggun lalu sebanding dengan *D*v,bebas × α*c*. Setelah dibagi dengan *c*, perbandingan distribusi untuk seluruh logam menjadi α*D*v,bebas. Ini sama dengan cara kita memasukkan fraksi bentuk yang dapat diekstraksi pada pembahasan kelat di Bab 16.

Pada pH dan kadar sitrat tertentu, dua lantanida dapat mempunyai fraksi bebas yang sedikit berbeda. Ion yang lebih lama berada dalam bentuk yang mudah terbawa eluen akan bergerak lebih jauh. Perbedaan jarak yang hampir tak terlihat setelah satu pertukaran dapat menjadi cukup besar setelah pertukaran berulang di sepanjang kolom. Agar kita dapat menampung keduanya dalam fraksi yang berbeda, jarak yang terkumpul itu masih harus cukup besar dibandingkan dengan lebar masing-masing pita.

Pada kolom distilasi di Bab 15, tabung Craig di Bab 16, dan unggun resin di bab ini, kita telah mengikuti cara pemisahan kecil berulang dari satu tahap ke tahap berikutnya. Di Bab 18 kita akan melihat bagaimana gagasan yang sama bekerja di atas pelat tipis. Setetes ekstrak jamu dan setetes larutan baku dibiarkan merambat bersama pelarut. Kalau salah satu bercak jamu berhenti sejajar dengan bercak baku, seberapa jauh kita dapat mempercayai kesamaan itu sebagai petunjuk identitas zatnya?
