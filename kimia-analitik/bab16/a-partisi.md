# Bab 16 Ekstraksi

Secangkir kopi mengandung ratusan senyawa: asam klorogenat yang memberi rasa asam dan pahit, gula dan asam amino yang menjadi aroma saat disangrai, minyak, melanoidin, dan kafein sekitar 1 % (arabika) sampai 2 % (robusta) dari massa biji. Sebagian kecil tetapi berarti dari kopi yang diminum di dunia adalah kopi tanpa kafein. Untuk membuatnya, industri harus mengambil hampir semua kafein dari biji hijau tanpa membawa keluar senyawa-senyawa lain yang nanti menjadi rasa dan aroma. Itu masalah analitik sejati: mengambil satu analit sebanyak-banyaknya, dan meninggalkan matriks sebanyak-banyaknya.

Cara pertama di awal abad ke-20 memakai pelarut organik, antara lain benzena, yang kemudian ditinggalkan karena beracun. Diklorometana dan etil asetat menyusul. Lalu pada tahun 1967, Kurt Zosel di Institut Max Planck untuk Riset Batu Bara di Mülheim memperhatikan bahwa kafein larut dalam karbon dioksida **superkritis**, yaitu CO₂ yang dipanaskan dan ditekan di atas titik kritisnya sehingga bersifat di antara gas dan cairan. Beberapa tahun kemudian ia mematenkan proses dekafeinasi dengan CO₂ superkritis, yang kini dipakai di seluruh dunia untuk mengolah sekitar 100 000 ton bahan mentah setiap tahun tanpa meninggalkan sisa pelarut beracun. Satu detail proses itu terasa aneh: biji kopi harus **dibasahi air** dulu, dan CO₂ dilewatkan melalui air sebelum masuk ke biji. Mengapa pelarut yang "kering" bekerja lebih buruk? Kita akan menjawabnya di akhir bab.

Di Bab 14 kita sudah melihat kerangka umumnya: satu tahap kesetimbangan antara dua fase memindahkan fraksi 1/(1 + *DV*₂/*V*₁), dan pengulangan memperbaikinya. Bab ini mengisi kerangka itu dengan kimia. Kita mulai dari hukum partisi dan koefisien distribusi (subbab 16.1), lalu melihat bagaimana reaksi samping di fase air, terutama protonasi, mengubah perbandingan distribusi (subbab 16.2). Kita menghitung ekstraksi tunggal dan berulang (subbab 16.3) dan memakai pH untuk memisahkan asam dan basa (subbab 16.4). Ion logam yang bermuatan tidak larut dalam pelarut organik, kecuali dibungkus pengkelat (subbab 16.5) atau dipasangkan dengan ion lawan yang besar (subbab 16.6). Distribusi lawan arus Craig mengulang ekstraksi ratusan kali (subbab 16.7). Bab ditutup dengan ekstraksi padat–cair dan Soxhlet (subbab 16.8), ekstraksi fase padat (subbab 16.9), teknik modern termasuk fluida superkritis (subbab 16.10), dan cara merancang ekstraksi (subbab 16.11).

Satu peringatan sejak awal. Koefisien distribusi *K*D adalah tetapan untuk **satu spesies** di antara dua fase. Yang diukur analis adalah **perbandingan distribusi** *D*, yaitu konsentrasi total analit dalam semua bentuknya di satu fase dibagi di fase lain. Keduanya hanya sama bila analit tidak bereaksi apa pun. Hampir semua kekuatan ekstraksi sebagai alat analitik datang dari perbedaan *K*D dan *D* ini: analis tidak dapat mengubah *K*D, tetapi dapat mengubah *D* sesuka hati dengan pH, pengkelat, dan ion lawan.

::: {.kuis}
**Pertanyaan pembuka**

1. Mengapa iodin dapat diekstraksi dari air ke dalam heksana atau CCl₄, tetapi ion I⁻ tidak?
2. Bila sejumlah pelarut tertentu tersedia, mengapa lebih baik dipakai dalam beberapa bagian kecil daripada sekaligus?
3. Bagaimana asam benzoat dapat dipisahkan dari anilina hanya dengan mengatur pH?
4. Mengapa ion Cu²⁺ yang larut dalam air dapat berpindah ke kloroform bila ditambah 8-hidroksikuinolina?
5. Apa keuntungan ekstraksi fase padat dibandingkan corong pisah untuk sampel air sebanyak 1 L?
6. Mengapa CO₂ superkritis dapat menjadi pelarut yang "dapat disetel"?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. membedakan koefisien distribusi *K*D dan perbandingan distribusi *D*;
2. menghitung fraksi terekstraksi pada ekstraksi tunggal dan berulang;
3. menurunkan dan memakai *D* untuk asam lemah dan basa lemah sebagai fungsi pH;
4. menghitung *D* dan pH½ untuk ekstraksi ion logam dengan pengkelat, dan memilih pH untuk memisahkan dua logam;
5. menjelaskan ekstraksi pasangan ion;
6. menghitung sebaran zat dalam distribusi lawan arus Craig dan pengaruh jumlah tahap terhadap pemisahan;
7. menjelaskan ekstraksi Soxhlet, ekstraksi fase padat, mikroekstraksi fase padat, QuEChERS, dan ekstraksi fluida superkritis;
8. memilih pelarut dan merancang prosedur ekstraksi untuk masalah analitik.
:::

::: {.mat}
**Prasyarat**

Asam lemah, basa lemah, dan fraksi α (subbab 5.10); pembentukan kompleks dan tetapan pembentukan (Bab 11); faktor perolehan kembali, faktor pemisahan, dan ekstraksi berulang (subbab 14.2 dan 14.9); keatsirian dan penguap putar (subbab 15.8). p*K*a dari Lampiran C.
:::

::: {.strategi}
**Jalur baca · 16.1, 16.2, 16.3**

Ekstraksi memindahkan analit dari satu pelarut ke pelarut lain yang tidak bercampur, dan jumlah yang pindah ditentukan oleh kesetimbangan pembagian di antara keduanya. Subbab 16.1 memperkenalkan koefisien distribusi, subbab 16.2 menunjukkan bagaimana reaksi samping seperti ionisasi mengubahnya menjadi perbandingan distribusi, dan subbab 16.3 menghitung berapa yang terambil dalam satu kali dan beberapa kali ekstraksi. Ikuti jumlah analit di fase air dan fase organik setelah keduanya setimbang.

**Cek setelah contoh.** Kalikan setiap konsentrasi dengan volume fasenya sebelum membandingkan; bila tidak ada kehilangan, jumlah mol di kedua fase harus kembali ke jumlah awal.
:::

## 16.1 Partisi di antara dua pelarut: koefisien distribusi

Kocok larutan iodin dalam air dengan karbon tetraklorida, lalu biarkan memisah. Lapisan bawah (CCl₄, lebih rapat) menjadi ungu, lapisan atas (air) hampir tak berwarna. Iodin, molekul nonpolar, lebih "betah" di pelarut nonpolar. Pada kesetimbangan, potensial kimia iodin sama di kedua fase, dan akibatnya perbandingan konsentrasinya tetap:

$$K_\text{D} = \frac{[\text{A}]_\text{org}}{[\text{A}]_\text{aq}} \qquad \text{(16.1)}$$

Inilah **hukum partisi** Nernst, dan *K*D disebut **koefisien distribusi** (atau koefisien partisi). Ia bergantung pada zat, pasangan pelarut, dan suhu, tetapi tidak pada konsentrasi selama larutan cukup encer. Untuk I₂ antara CCl₄ dan air, *K*D ≈ 85.

Dari sudut termodinamika, *K*D = exp(−Δ*G*°pindah/*RT*), dengan Δ*G*°pindah energi Gibbs baku untuk memindahkan satu mol zat dari air ke pelarut organik. Molekul yang besar dan nonpolar harus "membuka rongga" di jaringan ikatan hidrogen air, dan air "membayar" dengan menata diri di sekitarnya. Memindahkannya ke pelarut organik melepaskan penataan itu: Δ*G*°pindah negatif, *K*D besar. Ion, sebaliknya, distabilkan kuat oleh hidrasi; memindahkannya ke pelarut nonpolar sangat mahal, sehingga *K*D ion praktis nol. Logaritma koefisien partisi oktanol–air, log *P*, dipakai di farmasi dan ilmu lingkungan sebagai ukuran baku kelipofilan.

::: {.contoh}
**Contoh 16.1 · Satu kali ekstraksi iodin**

Sebanyak 50,0 mL larutan I₂ 1,00 × 10⁻³ M dalam air dikocok dengan 10,0 mL CCl₄ (*K*D = 85). Berapa persen iodin yang terekstraksi, dan berapa konsentrasinya di masing-masing fase?

**Perkiraan.** Walaupun volume CCl₄ hanya seperlima, *K*D = 85 jauh lebih besar dari 5, jadi sebagian besar iodin pindah: mungkin lebih dari 90 %.

**Penyelesaian.** Fraksi tertinggal di air *q* = *V*aq/(*V*aq + *K*D*V*org) = 50,0/(50,0 + 850) = 0,0556. Terekstraksi **94,4 %**. Mol I₂ awal 0,0500 mmol; di air tertinggal 2,78 × 10⁻³ mmol, [I₂]aq = **5,6 × 10⁻⁵ M**; di CCl₄ 0,0472 mmol, [I₂]org = **4,7 × 10⁻³ M**. Cek: 4,7 × 10⁻³/5,6 × 10⁻⁵ = 85.

**Memahami hasil.** Yang menentukan hasil adalah hasil kali *K*D*V*org/*V*aq = 17, bukan *K*D sendiri. Ekstraksi juga **memekatkan**: konsentrasi iodin di fase organik hampir lima kali konsentrasi awalnya di air, karena volume organik lebih kecil. Inilah dasar ekstraksi untuk analisis renik.
:::

Bagaimana *K*D diukur? Cara paling langsung adalah **labu kocok** (*shake-flask*): larutan analit yang konsentrasinya diketahui dikocok dengan pelarut kedua sampai setimbang, kedua fase dipisahkan, dan konsentrasi diukur di satu fase atau, lebih baik, di keduanya. Dua kebiasaan kecil menentukan mutu hasilnya. Pertama, kedua pelarut **dijenuhkan satu sama lain** lebih dulu: oktanol melarutkan cukup banyak air, dan air melarutkan sedikit oktanol, sehingga volume dan sifat fase berubah bila pelarut kering dipakai. Kedua, neraca massa diperiksa: jumlah analit di kedua fase harus sama dengan jumlah awal. Bila tidak, analit hilang ke dinding, terurai, atau tertahan di antarmuka.

::: {.contoh}
**Contoh 16.2 · Mengukur *K*D dan membaca energinya**

Sebanyak 25,0 mL larutan analit 0,0200 M dalam air dikocok dengan 10,0 mL oktanol jenuh air. Setelah setimbang, konsentrasi di fase air 0,00350 M. (a) Hitung *K*D bila fase organik tidak dianalisis. (b) Hitung Δ*G*°pindah untuk I₂ (*K*D = 85) pada 25 °C. (c) Dalam satu deret homolog, setiap gugus CH₂ tambahan menaikkan log *P* sekitar 0,5. Bila log *P* 1-butanol 0,88, perkirakan log *P* 1-pentanol.

**Perkiraan.** (a) Lebih dari 80 % analit pindah ke volume yang kurang dari separuh: *K*D sekitar 10. (b) *K*D = 85 berarti Δ*G*° sekitar −*RT* × 4,4 ≈ −11 kJ/mol.

**Penyelesaian.** (a) Analit di oktanol = 25,0 × (0,0200 − 0,00350) = 0,4125 mmol; [A]org = 0,4125/10,0 = 0,04125 M; *K*D = 0,04125/0,00350 = **11,8**. (b) Δ*G*°pindah = −*RT* ln *K*D = −8,314 × 298,15 × ln 85 = **−11,0 kJ/mol**. (c) log *P* ≈ 0,88 + 0,5 = **1,4**, yaitu *K*D sekitar 3 kali lebih besar.

**Memahami hasil.** Pada (a), *K*D dihitung dari selisih, sehingga setiap kehilangan analit di luar kedua fase akan terbaca sebagai "terekstraksi" dan *K*D terlalu besar; itulah alasan mengukur kedua fase. Bagian (b) menunjukkan betapa kecil energi di balik pemisahan yang tampak besar: hanya 11 kJ/mol, kira-kira sebesar satu ikatan hidrogen yang lemah, cukup untuk membuat 99 % iodin pindah. Bagian (c) adalah dasar perkiraan log *P* dari struktur: sumbangan gugus-gugus kira-kira dapat dijumlahkan, karena Δ*G*°pindah juga kira-kira dapat dijumlahkan.
:::

::: {.kuis}
**Kuis cepat 16.1**

(a) Pada Contoh 16.1, berapa volume CCl₄ yang diperlukan agar 99 % iodin terekstraksi dalam satu kali? (b) Mengapa *K*D ion praktis nol untuk pelarut seperti heksana?
:::

## 16.2 Perbandingan distribusi dan pengaruh reaksi samping

Sekarang ambil asam lemah HA, misalnya asam benzoat. Bentuk netral HA dapat berpindah ke eter atau kloroform, tetapi anion A⁻ tertinggal di air. Analis tidak dapat mengukur HA dan A⁻ secara terpisah; yang diukur adalah analit total di setiap fase. Maka didefinisikan **perbandingan distribusi**:

$$D = \frac{c_\text{A,org}}{c_\text{A,aq}} = \frac{\text{konsentrasi total semua bentuk di fase organik}}{\text{konsentrasi total semua bentuk di fase air}} \qquad \text{(16.2)}$$

Untuk asam lemah yang hanya HA-nya terekstraksi, *c*A,org = [HA]org dan *c*A,aq = [HA]aq + [A⁻]aq. Dengan *K*D = [HA]org/[HA]aq dan *K*a = [H⁺][A⁻]/[HA]:

$$D = \frac{K_\text{D}[\text{HA}]_\text{aq}}{[\text{HA}]_\text{aq}(1 + K_\text{a}/[\text{H}^+])} = K_\text{D}\,\frac{[\text{H}^+]}{[\text{H}^+] + K_\text{a}} = K_\text{D}\,\alpha_\text{HA} \qquad \text{(16.3)}$$

*D* adalah *K*D dikalikan fraksi analit dalam bentuk yang dapat terekstraksi. Cara berpikir ini berlaku untuk semua reaksi samping: tuliskan semua bentuk analit di setiap fase, tentukan bentuk mana yang berpindah, lalu kalikan *K*D dengan fraksi bentuk itu. Reaksi samping lain yang penting: **dimerisasi** di fase organik (asam karboksilat dalam benzena membentuk dimer berikatan hidrogen, sehingga *D* naik dengan konsentrasi), **pembentukan kompleks** di fase air (I₂ + I⁻ → I₃⁻ menurunkan *D* iodin), dan pengkelatan ion logam (subbab 16.5).

::: {.contoh}
**Contoh 16.3 · Iodida menahan iodin di air**

Untuk I₂ antara CCl₄ dan air, *K*D = 85; dalam air, I₂ + I⁻ ⇌ I₃⁻ dengan *K* = 710. Hitung *D* bila fase air mengandung KI 0,10 M (anggap [I⁻] tetap).

**Perkiraan.** *K*[I⁻] = 71: sebagian besar iodin di air berupa I₃⁻ yang tidak terekstraksi. *D* turun kira-kira 70 kali, menjadi sekitar 1.

**Penyelesaian.** Di air, *c*aq = [I₂] + [I₃⁻] = [I₂](1 + 710 × 0,10) = 72[I₂]. *D* = 85[I₂]aq/(72[I₂]aq) = **1,18**.

**Memahami hasil.** Penambahan KI tidak mengubah *K*D, tetapi mengubah *D* 72 kali. Analis memakai efek ini dua arah: KI dipakai untuk melarutkan iodin dalam air (larutan baku iodin di Bab 13 selalu mengandung KI), dan iodin dapat "ditarik kembali" dari CCl₄ ke air dengan mengocoknya dengan larutan KI pekat. Mengubah *D* dengan kimia fase air adalah alat utama ekstraksi analitik.
:::

Dimerisasi di fase organik layak dihitung, karena ia menjelaskan pengamatan yang membingungkan. Bila asam karboksilat HA membentuk dimer (HA)₂ di pelarut nonpolar dengan tetapan *K*₂ = [(HA)₂]/[HA]²org, dan ionisasi di air diabaikan (pH rendah), maka *c*org = [HA]org + 2[(HA)₂] dan

$$D = K_\text{D}\left(1 + 2K_2K_\text{D}[\text{HA}]_\text{aq}\right) \qquad \text{(16.4)}$$

*D* naik lurus dengan konsentrasi di fase air. Kebalikannya, bila analit membentuk agregat di fase **air** (misalnya surfaktan di atas konsentrasi misel kritisnya), *D* turun dengan naiknya konsentrasi. Pengukuran *D* pada beberapa konsentrasi adalah cara sederhana untuk mendeteksi reaksi samping semacam ini: bila *D* tetap, analit berada dalam satu bentuk di kedua fase.

Cara berpikir ini juga dapat dibalik untuk **menentukan tetapan**. Persamaan (16.3) mengandung dua tetapan, *K*D dan *K*a, sehingga dua pengukuran *D* pada pH yang berbeda sudah cukup untuk menghitung keduanya.

::: {.contoh}
**Contoh 16.4 · Membaca *K*D dan p*K*a dari dua pengukuran**

Suatu asam karboksilat baru dibagi di antara oktanol dan bufer (volume sama). Pada pH 1,0 terukur *D* = 120; pada pH 6,0 terukur *D* = 7,12. Hitung *K*D dan p*K*a.

**Perkiraan.** pH 1 pasti jauh di bawah p*K*a asam karboksilat (biasanya 3–5), jadi *D* ≈ *K*D ≈ 120. Pada pH 6, *D* turun 17 kali; tiap satu satuan pH di atas p*K*a menurunkan *D* sepuluh kali, jadi p*K*a sekitar 6 − 1,2 ≈ 4,8.

**Penyelesaian.** Dari persamaan (16.3), *K*a = [H⁺](*K*D/*D* − 1) = 1,0 × 10⁻⁶ × (120/7,12 − 1) = 1,59 × 10⁻⁵, sehingga p*K*a = **4,80** dan *K*D = **120**.

**Memahami hasil.** Anggapan "pada pH 1 semuanya HA" dapat dicek: dengan p*K*a 4,80, fraksi A⁻ pada pH 1 hanya 1,6 × 10⁻⁴, jadi *D* pada pH 1 memang sama dengan *K*D sampai empat angka. Cara ini dipakai di industri farmasi untuk mengukur p*K*a dan log *P* calon obat sekaligus, dan menunjukkan pola pikir yang berulang di buku ini: model kesetimbangan bukan hanya untuk meramal, tetapi juga untuk **membaca tetapan dari pengukuran**.
:::

::: {.kuis}
**Kuis cepat 16.2**

(a) Untuk asam benzoat (*K*D = 100, p*K*a 4,20), berapa *D* pada pH 4,20? (b) Mengapa asam asetat dalam benzena memberi *D* yang naik dengan naiknya konsentrasi total?
:::

## 16.3 Ekstraksi tunggal dan berulang

Dengan *D* menggantikan *K*D, rumus subbab 14.9 berlaku langsung. Setelah *n* kali ekstraksi masing-masing dengan volume *V*org segar, fraksi yang tertinggal di fase air adalah

$$q_n = \left(\frac{V_\text{aq}}{V_\text{aq} + D V_\text{org}}\right)^n \qquad \text{(16.5)}$$

Bila volume total pelarut tetap, membagi pelarut menjadi lebih banyak bagian selalu menaikkan perolehan kembali, tetapi dengan hasil yang makin kecil. Dalam batas pembagian tak hingga, fraksi tertinggal mendekati exp(−*DV*total/*V*aq).

::: {.contoh}
**Contoh 16.5 · Membagi 50 mL pelarut**

Analit dengan *D* = 3,0 diekstraksi dari 50,0 mL air dengan total 50,0 mL pelarut organik. Bandingkan perolehan kembali untuk 1 × 50, 2 × 25, 5 × 10, dan 10 × 5 mL, serta batas pembagian tak hingga.

**Perkiraan.** Satu kali: *q* = 50/(50 + 150) = 0,25, jadi 75 %. Batasnya 1 − e⁻³ ≈ 95 %. Hasil pembagian di antaranya.

**Penyelesaian.**

| Pembagian | 1 × 50 | 2 × 25 | 5 × 10 | 10 × 5 | tak hingga |
|---|---|---|---|---|---|
| Terekstraksi | 75,0 % | 84,0 % | 90,5 % | 92,7 % | 95,0 % |

**Memahami hasil.** Pembagian pertama (1 → 2) memberi tambahan 9 %, pembagian berikutnya makin sedikit. Tetapi tidak ada pembagian yang mencapai 99 %: untuk itu diperlukan pelarut lebih banyak atau *D* lebih besar. Di laboratorium, tiga kali ekstraksi biasanya kompromi yang baik antara perolehan kembali, waktu, dan kesalahan karena setiap pemisahan lapisan juga kehilangan sedikit cairan. Bila *D* kecil, cara yang lebih cerdas adalah **menaikkan *D*** (pH, penggaraman, pelarut lain), bukan menambah jumlah ekstraksi.
:::

**Penggaraman** (*salting out*) adalah salah satu cara menaikkan *D* zat organik netral: garam seperti NaCl atau MgSO₄ dalam jumlah besar mengikat banyak molekul air untuk hidrasi, sehingga "air bebas" untuk melarutkan zat organik berkurang, dan zat organik terdorong ke fase organik. Cara ini juga membantu memecah emulsi.

Ekstraksi juga dapat dijalankan **bolak-balik**. Analit yang sudah pindah ke fase organik dapat dikembalikan ke fase air segar dengan mengubah pH, sehingga *D*-nya menjadi sangat kecil. Langkah **ekstraksi balik** ini membuang pengganggu yang ikut terekstraksi tetapi tidak berubah oleh pH, misalnya zat netral. Dua langkah dengan dua faktor pemisahan yang berbeda dikalikan, persis seperti pemisahan bertahap di Bab 14.

::: {.contoh}
**Contoh 16.6 · Ekstraksi balik memisahkan asam dari zat netral**

Ekstrak eter (50 mL) berisi asam benzoat (*K*D = 100, p*K*a 4,20) dan naftalena, zat netral dengan *D* eter–air sekitar 2000. Ekstrak dikocok dua kali dengan 50 mL NaOH encer (pH 12,0), lapisan air digabung, diasamkan sampai pH 2,0, lalu diekstraksi satu kali dengan 50 mL eter segar. Hitung (a) persen asam benzoat dan naftalena yang pindah ke air basa, dan (b) persen asam benzoat yang kembali ke eter segar.

**Perkiraan.** Pada pH 12, *D* asam benzoat praktis nol, jadi semuanya pindah ke air; naftalena dengan *D* = 2000 hanya sekitar 1/2000 per kali yang pindah.

**Penyelesaian.** (a) Pada pH 12: *D*benzoat = 100 × 10⁻¹²/(10⁻¹² + 10⁻⁴·²⁰) = 1,6 × 10⁻⁶; fraksi ke air per kali = 1/(1 + *D*) ≈ 1,0000: **> 99,999 %** setelah satu kali. Naftalena ke air per kali = 1/(1 + 2000) = 5,0 × 10⁻⁴; setelah dua kali **0,10 %**. (b) Pada pH 2,0: *D*benzoat = 99,4; kembali ke eter 99,4/100,4 = **99,0 %**.

**Memahami hasil.** Dari campuran 1 : 1, asam benzoat akhir hanya membawa sekitar 0,1 % naftalena, dengan perolehan kembali 99 %. Langkah pertama memanfaatkan *K*D (asam dan zat netral sama-sama larut di eter, analit dipisahkan dari matriks air); langkah kedua memanfaatkan p*K*a (hanya asam yang berubah bentuk). Inilah logika setiap skema pemurnian "asam–basa–netral" di laboratorium organik dan toksikologi forensik.
:::

::: {.kuis}
**Kuis cepat 16.3**

(a) Dengan *D* = 3,0, *V*aq = 50,0 mL, dan 25 mL pelarut per kali, berapa kali ekstraksi diperlukan agar terekstraksi ≥ 99 %? (b) Mengapa mengekstraksi sepuluh kali dengan volume kecil jarang dipakai dalam praktik walaupun perolehannya lebih tinggi?
:::

## 16.4 Ekstraksi asam dan basa lemah: pengaruh pH

Persamaan (16.3) menunjukkan bahwa *D* asam lemah bergantung pada pH dalam dua daerah. Bila pH jauh di bawah p*K*a, hampir semua analit berupa HA dan *D* ≈ *K*D. Bila pH jauh di atas p*K*a, *D* ≈ *K*D[H⁺]/*K*a: setiap kenaikan satu satuan pH menurunkan *D* sepuluh kali. Untuk basa lemah B, yang terekstraksi adalah bentuk netral B, sedangkan BH⁺ tertinggal; dengan *K*a dari asam konjugat BH⁺:

$$D = K_\text{D}\,\frac{K_\text{a}}{[\text{H}^+] + K_\text{a}} \qquad \text{(16.6)}$$

Basa terekstraksi baik pada pH tinggi dan tertahan di air pada pH rendah, kebalikan dari asam.

![Gambar 16.1 log *D* terhadap pH untuk asam benzoat (*K*D 100, p*K*a 4,20) dan sebuah amina (*K*D 50, p*K*a BH⁺ 9,5), dari persamaan (16.3) dan (16.6). Pada pH 2 asam terekstraksi (log *D* 2,0) sementara amina tertahan (log *D* −5,8); pada pH 12 kebalikannya. Di sekitar pH 7 keduanya sebagian besar bermuatan dan *D*-nya di bawah 1. Garis putus tegak menandai p*K*a masing-masing.](fig/logd-ph.png)

::: {.contoh}
**Contoh 16.7 · Memisahkan asam dari basa dengan pH**

Campuran asam benzoat (*K*D = 100, p*K*a 4,20) dan suatu amina (*K*D = 50, p*K*a BH⁺ 9,50) dalam air akan dipisahkan dengan eter (volume sama). (a) Hitung *D* dan persen terekstraksi masing-masing pada pH 2,0. (b) Lapisan air kemudian dibasakan sampai pH 12,0 dan diekstraksi lagi dengan eter. Berapa persen amina terekstraksi?

**Perkiraan.** Pada pH 2 asam benzoat hampir seluruhnya HA (dua satuan di bawah p*K*a), *D* ≈ 100; amina hampir seluruhnya BH⁺ (7,5 satuan di bawah p*K*a), *D* sangat kecil.

**Penyelesaian.** (a) Asam benzoat: *D* = 100 × 10⁻²/(10⁻² + 10⁻⁴·²⁰) = 99,4; terekstraksi 99,4/100,4 = **99,0 %**. Amina: *D* = 50 × 10⁻⁹·⁵/(10⁻² + 10⁻⁹·⁵) = 1,6 × 10⁻⁶; terekstraksi **1,6 × 10⁻⁴ %**. (b) Pada pH 12,0: *D* amina = 50 × 10⁻⁹·⁵/(10⁻¹² + 10⁻⁹·⁵) = 49,8; terekstraksi **98,0 %**.

**Memahami hasil.** Faktor pemisahan pada pH 2 lebih dari 10⁷: pemisahan yang hampir sempurna hanya dengan mengatur pH. Ini adalah kerangka "ekstraksi asam–basa" yang dipakai setiap hari di laboratorium organik dan forensik untuk memisahkan senyawa asam, basa, dan netral dalam satu campuran. Aturan praktisnya: untuk mengekstraksi asam, buat pH dua satuan di bawah p*K*a; untuk basa, dua satuan di atas p*K*a dari BH⁺.
:::

::: {.otak}
**Otak-atik · Mengapa aspirin diserap di lambung, tetapi tidak kembali dari darah?**

Membran sel bersifat lipid, mirip fase organik: hanya bentuk netral obat yang mudah menembusnya. Aspirin adalah asam lemah dengan p*K*a ≈ 3,5. Coba hitung dulu fraksi bentuk netralnya di lambung (pH ≈ 1,5) dan di plasma darah (pH 7,4).

Di lambung: fraksi HA = 1/(1 + 10^(1,5 − 3,5)) = 0,99. Di plasma: 1/(1 + 10^(7,4 − 3,5)) = 1,3 × 10⁻⁴. Bentuk netral menyeberang membran sampai **konsentrasi HA** di kedua sisi sama. Tetapi di plasma, setiap HA yang tiba langsung terion menjadi A⁻ yang tidak dapat kembali. Akibatnya obat "terperangkap" di sisi yang pH-nya tinggi, dengan perbandingan total sekitar 10^(7,4 − 1,5) ≈ 10⁶ pada kesetimbangan ideal.

Inilah **hipotesis partisi pH** dalam farmakologi, dan inilah persamaan (16.3) yang sama dengan corong pisah. Ia juga menjelaskan mengapa basa lemah seperti kodein cenderung terkumpul di cairan yang lebih asam, dan mengapa ahli toksikologi memeriksa isi lambung untuk mencari basa tertentu. (Dalam kenyataan, sebagian besar aspirin justru diserap di usus halus karena luas permukaannya sangat besar; pH bukan satu-satunya faktor.)
:::

Pemisahan juga mungkin antara dua **asam** yang p*K*a-nya berbeda jauh. Pada pH di antara kedua p*K*a, asam yang lebih kuat sudah menjadi anion, sedangkan asam yang lebih lemah masih netral. Faktor pemisahan β = *D*₁/*D*₂ dapat dihitung untuk setiap pH, dan analis memilih pH yang memberi β cukup besar dengan perolehan kembali cukup tinggi.

::: {.contoh}
**Contoh 16.8 · Memisahkan fenol dari asam benzoat**

Larutan eter berisi fenol (*K*D ≈ 30, p*K*a 9,99) dan asam benzoat (*K*D = 100, p*K*a 4,20) dikocok dengan bufer berair (volume sama). Hitung persen masing-masing yang tetap di eter pada pH 6, 7, 8, dan 9, lalu pilih pH yang paling baik.

**Perkiraan.** Pada pH 8, asam benzoat hampir empat satuan di atas p*K*a-nya, *D* ≈ 100 × 10⁻³·⁸ ≈ 0,016; fenol dua satuan di bawah p*K*a-nya, *D* ≈ 30.

**Penyelesaian.** Dengan persamaan (16.3):

| pH | 6 | 7 | 8 | 9 |
|---|---|---|---|---|
| *D* asam benzoat | 1,56 | 0,158 | 0,0158 | 0,00158 |
| *D* fenol | 30,0 | 30,0 | 29,7 | 27,2 |
| asam benzoat di eter | 60,9 % | 13,7 % | 1,6 % | 0,16 % |
| fenol di eter | 96,8 % | 96,8 % | 96,7 % | 96,5 % |

**Memahami hasil.** Pada pH 8–9, hampir semua asam benzoat pindah ke air sedangkan fenol tetap di eter. pH 9 memberi pemisahan terbaik, tetapi mendekati p*K*a fenol; sedikit kesalahan pH (misalnya 9,5) sudah membuat fenol mulai ikut pindah. Bufer natrium bikarbonat (pH ≈ 8,3) adalah pilihan klasik karena berada di tengah jendela yang aman. Perhatikan bahwa fenol yang tertinggal di air (3,3 % per kali) bukan karena terion, tetapi karena *K*D-nya hanya 30; itu bagian dari *K*D, bukan dari pH.
:::

::: {.kuis}
**Kuis cepat 16.4**

(a) Fenol (p*K*a 9,99, *K*D ≈ 30 untuk eter–air) dan asam benzoat dalam eter dikocok dengan NaHCO₃ (pH ≈ 8,3). Senyawa mana yang pindah ke air? (b) Pada pH berapa *D* asam benzoat tepat sama dengan 1?
:::
