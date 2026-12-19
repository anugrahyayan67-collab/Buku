# Ringkasan Bab 5

| Gagasan | Isi pokok | Subbab |
|---|---|---|
| Kesetimbangan ganda | bila beberapa reaksi berbagi spesies, satu persamaan dapat meleset jauh; uji dengan membandingkan tetapan reaksi samping dengan konsentrasi spesies ($K_\text{b}/F$) | 5.1 |
| Neraca | neraca massa: total yang dimasukkan = jumlah semua bentuk (perhatikan stoikiometri); neraca muatan: $\sum z[\text{kation}] = \sum \lvert z\rvert[\text{anion}]$, termasuk H⁺, OH⁻, dan ion penonton; galat neraca ion untuk memeriksa data | 5.2 |
| Metode sistematis | reaksi → tetapan → neraca massa → neraca muatan → hitung persamaan = tak diketahui → selesaikan (pendekatan diuji atau komputer); tanyakan dulu: sistem tertutup atau terbuka? | 5.3 |
| Kelarutan dan pH | Tanpa ion senama, $s=\sqrt{K_\mathrm{sp}/\alpha}$ untuk MA dan $s=(K_\mathrm{sp}/(4\alpha^2))^{1/3}$ untuk MA₂. Pada pH tetap, bagi *K*sp dengan α untuk MA atau α² untuk MA₂ saat memakai kadar anion total. | 5.4 |
| Kelarutan dan kompleks | $\alpha_\text{M} = 1/(1 + \sum\beta_n[\text{L}]^n)$, $s = \sqrt{K_\text{sp}/\alpha_\text{M}}$; penyangga amonia memisahkan Fe, Al (mengendap) dari Zn, Cu (kompleks amina); hidroksida amfoter larut dalam OH⁻ berlebih; ligan yang juga basa: [L] bebas = α_L × kadar ligan yang belum terikat, sehingga kekuatan pengompleks bergantung pada pH (AgCl larut dalam amonia dan mengendap lagi bila diasamkan) | 5.5 |
| Henderson–Hasselbalch | $\text{pH} = \text{p}K_\text{a} + \log([\text{A}^-]/[\text{HA}])$; dengan *F*ᵦ/*F*ₐ sah bila [H⁺], [OH⁻] ≪ *F*; gagal untuk larutan encer atau p*K*a ekstrem, pakai $[\text{HA}] = F_\text{a} - [\text{H}^+] + [\text{OH}^-]$; aktivitas menggeser pH terukur | 5.6 |
| Kapasitas penyangga | $\beta = dc_\text{b}/d\text{pH}$, maksimum $0{,}576C$ pada pH = p*K*a; efektif dalam p*K*a ± 1; sebanding dengan konsentrasi total; membuat penyangga: pilih p*K*a, konsentrasi, hitung perbandingan, ukur dan sesuaikan; penyangga campuran (universal): β = jumlah sumbangan semua pasangan; lebar tetapi lebih rendah | 5.7 |
| Asam poliprotik | *K*a bertahap menurun; pH asam ≈ monoprotik dengan *K*a₁ (diuji); [A²⁻] ≈ *K*a₂; basa penuh ≈ monoprotik dengan *K*b₁ = *K*w/*K*a terakhir | 5.8 |
| Spesies amfoter | kondisi proton $[\text{H}^+] + [\text{H}_2\text{A}] = [\text{A}^{2-}] + [\text{OH}^-]$; $[\text{H}^+] = \sqrt{(K_1K_2F + K_1K_\text{w})/(K_1 + F)}$; pH ≈ ½(p*K*₁ + p*K*₂) bila *F* ≫ *K*₁ | 5.9 |
| Fraksi α | $\alpha$ = suku/*D*, $D = [\text{H}^+]^n + K_1[\text{H}^+]^{n-1} + \cdots$; bergantung pada pH untuk tetapan yang sama; kurva bertetangga berpotongan di p*K*a; jumlah proton rata-rata *n̄* = Σ*j*α*j*; β = 2,303([OH⁻] + [H⁺] + *C*·ragam jumlah proton); spesies amfoter murni berada di lembah β | 5.10 |
| Diagram log | garis datar di daerah dominan, kemiringan ±1, ±2 di luar; titik sistem (p*K*a, log *F*); pH dari perpotongan kondisi proton; asam diprotik: dua titik sistem; satu diagram memberi pH H₂A, NaHA, dan Na₂A | 5.11 |
| Asam amino | zwiter ion = bentuk amfoter; pI = ½(p*K* di kedua sisi bentuk netral); histidina dan protein sebagai penyangga; penyangga Good (MES, MOPS, HEPES); Tris peka suhu | 5.12 |
| Komputer | persamaan induk dari neraca muatan dengan satu peubah [H⁺]; bisection atau Goal Seek; iterasi aktivitas; komputer tidak memilih reaksi | 5.13 |

**Jawaban kuis cepat.**

**5.1** (a) Memadai: protonasi Cl⁻ dapat diabaikan. (b) Tidak: hidrolisis CO₃²⁻ berarti karena *K*b₁ lebih besar dari [CO₃²⁻]. (c) Memadai: SO₄²⁻ basa sangat lemah. (d) Tidak: PO₄³⁻ mengalami hidrolisis cukup besar (*K*b₁ = 0,022).

**5.2** (a) 0,050 = [NH₄⁺] + [NH₃]; [NH₄⁺] + [H⁺] = [Cl⁻] + [OH⁻] dengan [Cl⁻] = 0,050 M. (b) [Ag⁺] = 2([CO₃²⁻] + [HCO₃⁻] + [H₂CO₃]); [Ag⁺] + [H⁺] = 2[CO₃²⁻] + [HCO₃⁻] + [OH⁻].

**5.3** (a) CaF₂(s) ⇌ Ca²⁺ + 2F⁻; F⁻ + H₂O ⇌ HF + OH⁻; H₂O ⇌ H⁺ + OH⁻. (b) Tak diketahui lima ([Ca²⁺], [F⁻], [HF], [H⁺], [OH⁻]); persamaan lima (*K*sp, *K*b, *K*w, neraca massa 2[Ca²⁺] = [F⁻] + [HF], neraca muatan 2[Ca²⁺] + [H⁺] = [F⁻] + [OH⁻]). (c) *K*b = 1,5 × 10⁻¹¹, [F⁻] ≈ 4,3 × 10⁻⁴ M, *K*b/*F* = 3,5 × 10⁻⁸: protonasi dapat diabaikan.

**5.4** (a) Cl⁻ berasal dari asam kuat sehingga tidak menarik proton; CO₃²⁻ basa yang diprotonasi asam. (b) 6,96 × 10⁻⁵ M pada pH 4 dan 4,13 × 10⁻⁵ M pada pH 7, perbandingan 1,7.

**5.5** (a) 2,9 × 10⁻³ M. (b) Sekitar 2 kali, karena *s* ≈ $\sqrt{K_\text{sp}\beta_2}$[NH₃] sebanding dengan [NH₃].

**5.6** (a) NH₃ 10,0 mmol, NH₄⁺ 15,0 mmol: pH = 9,244 + log(10/15) = 9,07. (b) NH₃ 11,0, NH₄⁺ 14,0 mmol: pH 9,14.

**5.7** (a) Amonia (p*K*a 9,24, dalam ± 0,3 dari 9,5). (b) β = 0,106 M per satuan pH.

**5.8** pH 4,18 (tahap pertama saja); [CO₃²⁻] ≈ *K*a₂ = 4,7 × 10⁻¹¹ M.

**5.9** HPO₄²⁻ adalah bentuk amfoter di antara H₂PO₄⁻ dan PO₄³⁻, jadi dipakai *K*a₂ dan *K*a₃; persamaan (5.8) memberi pH 9,73 (rata-rata p*K*a 9,77).

**5.10** (a) 7,20; (b) 4,67; (c) 8,20.

**5.11** (a) NH₄Cl: kondisi proton [H⁺] = [NH₃] + [OH⁻], perpotongan garis H⁺ dan NH₃ di pH 5,12. (b) NH₃: [NH₄⁺] + [H⁺] = [OH⁻], perpotongan garis NH₄⁺ dan OH⁻ di pH 11,12.

**5.12** (a) HOOC–CH₂–CH(NH₃⁺)–COO⁻: satu karboksil terdeprotonasi, satu belum, dan gugus amonium bermuatan positif. (b) Bentuk netral berada di antara p*K*a 1,99 dan 3,90, jadi pI = (1,99 + 3,90)/2 = 2,95.

**5.13** Peubahnya [H⁺]: $2C + [\text{H}^+] = A + [\text{OH}^-] + C(\alpha_{\text{HCO}_3^-} + 2\alpha_{\text{CO}_3^{2-}})$, dengan Na⁺ = 2*C* dan Cl⁻ = *A* sebagai ion penonton.

# Pertanyaan

## Subbab 5.1: Mengapa satu persamaan tidak cukup

1. Jelaskan dengan asas Le Châtelier mengapa reaksi karbonat dengan air menaikkan kelarutan CaCO₃.
2. Sebutkan tiga tanda bahwa perhitungan "satu persamaan" mungkin gagal.

## Subbab 5.2: Neraca massa dan neraca muatan

3. Mengapa setiap konsentrasi dalam neraca muatan dikalikan besar muatannya, sedangkan di neraca massa tidak?
4. Neraca muatan sering dikatakan "selalu benar, tetapi kadang tidak berguna". Kapan ia tidak memberi persamaan baru?
5. Bagaimana laboratorium air memakai neraca muatan untuk memeriksa data? Apa yang dapat dan tidak dapat disimpulkan dari galat yang besar?

## Subbab 5.3: Metode sistematis langkah demi langkah

6. Mengapa langkah "hitung jumlah persamaan dan tak diketahui" penting sebelum menyelesaikan?
7. Apa beda sistem tertutup dan terbuka dalam perhitungan kelarutan CaCO₃? Persamaan mana yang berubah?
8. Jelaskan pola umum "anggap kecil, selesaikan, uji" dan kriteria yang biasa dipakai untuk menerima pendekatan.

## Subbab 5.4: Kelarutan yang dipengaruhi pH

9. Mengapa kelarutan AgCl tidak bergantung pada pH, sedangkan kelarutan CaF₂ bergantung?
10. Apa yang dimaksud hasil kali kelarutan bersyarat, dan apa keuntungannya?

## Subbab 5.5: Kelarutan yang dipengaruhi pembentukan kompleks

11. Mengapa kelarutan AgCl dalam amonia kira-kira sebanding dengan [NH₃], bukan dengan [NH₃]²?
12. Jelaskan mengapa kelarutan suatu garam dapat mencapai minimum ketika anion senama ditambahkan berangsur-angsur.
13. Mengapa kemampuan amonia melarutkan AgCl bergantung pada pH, padahal β kompleks Ag(NH₃)₂⁺ tetap?

## Subbab 5.6: Larutan penyangga: cara kerja dan persamaan Henderson–Hasselbalch

14. Bagian mana dari persamaan Henderson–Hasselbalch yang tepat dan bagian mana yang pendekatan?
15. Mengapa pH penyangga hampir tidak berubah ketika diencerkan sepuluh kali?
16. Mengapa resep penyangga selalu diakhiri dengan pengukuran pH dan penyesuaian?

## Subbab 5.7: Kapasitas penyangga; membuat penyangga

17. Jelaskan arti fisis tiga suku dalam persamaan kapasitas penyangga.
18. Dari mana asal aturan "penyangga efektif dalam p*K*a ± 1"? Apakah itu batas tajam?
19. Apa keuntungan dan kerugian penyangga universal dibandingkan penyangga satu pasangan?
20. Mengapa kapasitas penyangga campuran sama dengan jumlah kapasitas masing-masing pasangan?

## Subbab 5.8: Asam poliprotik: *K*a bertahap

21. Berikan dua alasan mengapa *K*a₂ selalu lebih kecil daripada *K*a₁.
22. Mengapa [A²⁻] dalam larutan asam diprotik murni kira-kira sama dengan *K*a₂, tidak bergantung pada konsentrasi asam?

## Subbab 5.9: Spesies amfoter: larutan NaHA

23. Apa yang dimaksud kondisi proton? Tuliskan untuk larutan NaHCO₃.
24. Mengapa pH larutan amonium asetat sekitar 7, padahal kedua ionnya bereaksi dengan air?

## Subbab 5.10: Fraksi α dan diagram spesiasi

25. Apa beda informasi yang diberikan diagram tangga (Bab 4) dan diagram spesiasi?
26. Jelaskan dengan fraksi α mengapa pengasaman laut menyulitkan hewan bercangkang kapur.
27. Apa arti fisis jumlah proton rata-rata *n̄*, dan bagaimana hubungannya dengan kurva titrasi?
28. Mengapa larutan NaH₂PO₄ murni mempunyai pH yang stabil terhadap pengenceran tetapi tidak stabil terhadap penambahan asam?

## Subbab 5.11: Diagram logaritma konsentrasi

29. Mengapa diagram log konsentrasi lebih berguna daripada diagram spesiasi untuk sistem H₂S?
30. Pada diagram log konsentrasi, bagaimana kamu melihat sekilas bahwa suatu suku boleh diabaikan dalam kondisi proton?

## Subbab 5.12: Asam amino dan penyangga biologis

31. Mengapa gugus karboksil glisin lebih asam daripada asam asetat? Mengapa protein paling sukar larut di dekat titik isoelektriknya?

## Subbab 5.13: Menyelesaikan kesetimbangan dengan komputer

32. Program komputer memberikan pH 8,7 untuk larutan asam asetat. Langkah apa yang kamu periksa lebih dulu?

# Soal

%%SOAL%%

# Jawaban

%%JAWABAN%%

# Pembahasan soal terpilih

**Soal {{neraca}}.** (a) Air sumur secara keseluruhan netral. Untuk mencari berapa banyak Na⁺ yang belum terhitung, kita perlu membandingkan muatan positif dan negatif dalam satu liter air. Membagi kadar dalam mg/L dengan massa molar dalam mg/mmol memberi mmol ion per liter. Setiap mmol Ca²⁺ menyumbang dua kali muatan satu mmol K⁺, sehingga hasil untuk Ca²⁺ masih harus kita kalikan dua untuk memperoleh meq/L.

Untuk Ca²⁺ kita peroleh 60,1/40,078 × 2 = 2,999 meq/L. Dengan cara yang sama, Mg²⁺ menyumbang 9,7/24,305 × 2 = 0,798 meq/L dan K⁺ menyumbang 2,0/39,098 = 0,051 meq/L. Jumlah muatan positif yang sudah terhitung ialah 3,848 meq/L.

Di antara anion, hanya SO₄²⁻ yang bermuatan rangkap. Besar sumbangan HCO₃⁻ ialah 244/61,017 = 3,999 meq/L, Cl⁻ sebesar 35,5/35,45 = 1,001 meq/L, dan SO₄²⁻ sebesar 48,0/96,06 × 2 = 0,999 meq/L. Jumlahnya 5,999 meq/L.

Jika seluruh kekurangan muatan positif berasal dari Na⁺, sumbangannya harus sebesar 5,999 − 3,848 = 2,151 meq/L. Karena Na⁺ bermuatan satu, jumlah itu setara dengan 2,151 mmol/L. Kadar natrium yang kita perkirakan ialah 2,151 × 22,990 = 49,5 mg/L.

(b) Hasil pengukuran Na⁺ sebesar 46,0 mg/L setara dengan 2,001 meq/L. Dengan memasukkan hasil ini, kita memperoleh jumlah muatan positif 5,849 meq/L. Nilai ini sedikit lebih kecil daripada besar muatan negatif, sehingga tanda galat neraca ion seharusnya negatif. Hasilnya (5,849 − 5,999)/(5,849 + 5,999) × 100 % = −1,3 %. Data dapat diterima karena galatnya masih dalam batas ± 2 %.

*Cara berpikir:* neraca muatan dapat dipakai dua arah: menghitung ion yang tidak diukur (dulu natrium sering "dihitung dari selisih"), atau memeriksa data bila semua ion diukur. Cara pertama berbahaya karena semua galat pengukuran lain bertumpuk pada angka natrium; cara kedua memberi pengujian yang independen. Galat −1,3 % juga mengingatkan bahwa ion minor (NO₃⁻, F⁻, Fe, Mn) dan galat pengukuran masing-masing beberapa persen selalu membuat neraca tidak tepat nol.

**Soal {{caox}}.** Mulailah dari bagian yang boleh tertinggal. Dari 0,010 M kalsium, hanya 0,1 % yang boleh tetap larut, yaitu 1,0 × 10⁻⁵ M. Berarti 0,00999 mol CaC₂O₄ harus mengendap per liter. Setiap mol padatan membawa satu mol oksalat. Jadi kadar oksalat yang masih terlarut, jika semua bentuknya dijumlahkan, adalah 0,050 − 0,00999 = 0,04001 M.

$$[\mathrm{Ca}^{2+}]=\frac{K_\mathrm{sp}}{\alpha(0{,}04001)}\le 10^{-5}\quad\Longrightarrow\quad \alpha\ge\frac{1{,}7\times10^{-9}}{10^{-5}(0{,}04001)}.$$

Dari persamaan (5.9), $\alpha=1/(1+h/K_2+h^2/(K_1K_2))$. Pada batas itu, dengan *K*₁ = 10⁻¹·²⁵⁰ dan *K*₂ = 10⁻⁴·²⁶⁶, kita mendapat *h* ≈ 0,01068 M atau pH 1,9716. Angka 1,97 sedikit di bawah ambang. Jika hanya tersedia langkah 0,01, pilih **1,98** agar syarat terpenuhi dalam model ideal. Ketelitian angka ini menjelaskan cara memilih batas dalam soal. Dalam eksperimen, ketidakpastian tetapan dan pengukuran pH juga perlu diperhitungkan.

*Cara berpikir:* pertanyaan "pH berapa?" dibalik menjadi "fraksi berapa?", lalu fraksi diubah ke pH. Hasil pH 2 tampak mengejutkan rendah: oksalat berlebih menutupi sebagian besar kerugian akibat protonasi. Namun di dekat batas, kesempurnaan pengendapan sangat peka terhadap pH dan kelebihan pereaksi, dan pada pH rendah kristal tumbuh lambat. Karena itu prosedur gravimetri memulai pengendapan dalam suasana asam (agar kristal besar) lalu menaikkan pH perlahan sampai sekitar 4 atau lebih (agar sempurna). Perhitungan memberi batas; prosedur memberi cadangan aman.

**Soal {{cuamonia}}.** Pada pH 9,24, [OH⁻] = 10⁻⁴·⁷⁶ M. Jadi batas [Cu²⁺] bebas sebelum jenuh adalah (4,8 × 10⁻²⁰)/(10⁻⁴·⁷⁶)² = 1,59 × 10⁻¹⁰ M. Kita perlu mengubah tembaga total menjadi ion bebas untuk membandingkan keduanya.

(a) Jumlahkan log *K* bertahap 4,04, 3,43, 2,80 dan 1,48 secara kumulatif. Hasilnya log β₁ hingga log β₄ sebesar 4,04, 7,47, 10,27 dan 11,75. Pada *L* = [NH₃] = 0,50 M, $D=1+\sum_{i=1}^4\beta_i L^i$ sekitar 3,75 × 10¹⁰. Jika semua Cu larut, [Cu²⁺] = 0,010/*D* ≈ 2,67 × 10⁻¹³ M. Nilai ini di bawah batas jenuh, sehingga Cu(OH)₂ tidak mengendap.

(b) Pada *L* = 0,050 M, *D* tinggal sekitar 5,92 × 10⁶. Dugaan [Cu²⁺] = 1,69 × 10⁻⁹ M melampaui batas. Setelah pengendapan, kadar total terlarut menjadi *D* × 1,59 × 10⁻¹⁰ ≈ 9,40 × 10⁻⁴ M. Jadi sekitar 90,6 % tembaga mengendap.

(c) Untuk Fe(OH)₃, gunakan pangkat tiga pada [OH⁻]. Batas [Fe³⁺] = (2 × 10⁻³⁹)/(10⁻⁴·⁷⁶)³ = 3,81 × 10⁻²⁵ M. Fe(OH)₃ mengendap dalam model ini.

*Cara berpikir:* pada pH yang sama, yang berubah hanya [NH₃] bebas, tetapi karena kompleks Cu(NH₃)₄²⁺ memuat empat ligan, menurunkan [NH₃] sepuluh kali menurunkan 1/α hampir 10⁴ kali. Inilah sebabnya analisis kualitatif menyuruh "tambahkan amonia **berlebih**": sedikit amonia mula-mula mengendapkan Cu(OH)₂ biru pucat, dan baru amonia berlebih melarutkannya menjadi larutan biru tua. Satu pengamatan di laboratorium (endapan yang muncul lalu hilang) adalah kurva α yang dilihat langsung.

**Soal {{hhgagal}}.** Henderson–Hasselbalch memberi pH = p*K*a = 2,87 untuk keduanya. Dengan persamaan (5.6), [OH⁻] diabaikan:

$$K_\text{a} = \frac{[\text{H}^+](F + [\text{H}^+])}{F - [\text{H}^+]}, \quad K_\text{a} = 1{,}36 \times 10^{-3}$$

(a) *F* = 0,10: [H⁺] = 1,33 × 10⁻³ M, pH 2,88. (b) *F* = 0,010: [H⁺] = 1,10 × 10⁻³ M, pH 2,96, dengan [HA] = 0,0089 M dan [A⁻] = 0,0111 M.

*Cara berpikir:* pada (b), [H⁺] dari HH (1,36 × 10⁻³ M) adalah 14 % dari *F*, jauh di atas batas 5 %. Penguraian asam memindahkan 1,1 mM dari kolom HA ke kolom A⁻, mengubah perbandingan dari 1,00 menjadi 1,25. Ujinya sederhana dan selalu sama: hitung dulu dengan HH, lalu bandingkan [H⁺] yang diperoleh dengan *F*. Untuk asam dengan p*K*a di bawah sekitar 3, hampir selalu diperlukan persamaan lengkap, kecuali penyangganya pekat.

**Soal {{kapasitas}}.** (a) Mula-mula HOAc 5,00 mmol dan OAc⁻ 5,00 mmol (pH 4,756). Untuk pH 3,756 perbandingan basa/asam harus 0,100: (5,00 − *x*)/(5,00 + *x*) = 0,100, *x* = 4,09 mmol. (b) Konsentrasi total *C* = 0,200 M, jadi β pada p*K*a = 0,576 × 0,200 = 0,115 M per satuan pH; untuk 0,0500 L dan ΔpH = 1, ramalan β × *V* × ΔpH = 5,8 mmol.

*Cara berpikir:* β adalah kemiringan sesaat, seperti kecepatan pada satu titik. Ia meramalkan dengan baik perubahan kecil (misalnya 0,1 satuan pH: 0,58 mmol, sangat dekat dengan hitungan tepat 0,57 mmol), tetapi untuk perubahan besar kita harus "menjumlahkan" kemiringan yang terus mengecil, dan karena β turun saat pH menjauh dari p*K*a, ramalan linear terlalu besar. Dalam praktik, ingat dua angka: penyangga 1:1 dapat menyerap asam kuat sekitar 80 % dari mol basanya sebelum pH turun satu satuan (4,09 dari 5,00), dan setelah itu pertahanannya runtuh cepat.

**Soal {{hujan}}.** [CO₂(aq)] = 0,034 × 4,2 × 10⁻⁴ = 1,43 × 10⁻⁵ M, tetap (sistem terbuka). Kondisi proton (bahan awal CO₂ + H₂O): [H⁺] = [HCO₃⁻] + 2[CO₃²⁻] + [OH⁻]. Dengan [HCO₃⁻] = *K*a₁[CO₂]/[H⁺] dan [CO₃²⁻] serta [OH⁻] diabaikan:

$$[\text{H}^+]^2 = K_\text{a1}[\text{CO}_2] = 4{,}46 \times 10^{-7} \times 1{,}43 \times 10^{-5} \quad\Rightarrow\quad [\text{H}^+] = 2{,}52 \times 10^{-6}\ \text{M}$$

pH 5,60. [HCO₃⁻] = 2,5 × 10⁻⁶ M; [CO₃²⁻] = *K*a₂ = 4,7 × 10⁻¹¹ M. Uji: [OH⁻] = 4 × 10⁻⁹ M dan 2[CO₃²⁻] jauh lebih kecil daripada [HCO₃⁻]: pendekatan sah.

*Cara berpikir:* air hujan yang benar-benar bersih sudah bersifat asam, pH 5,6, hanya karena CO₂ udara. Karena itu "hujan asam" didefinisikan sebagai hujan dengan pH **di bawah 5,6**, bukan di bawah 7: asam tambahan itu berasal dari SO₂ dan NOₓ. Angka 5,6 pun tidak tetap: kadar CO₂ udara terus naik, dan karena [H⁺] ∝ √*P*CO₂, kenaikan CO₂ sebesar 20 % menurunkan pH hujan "bersih" sekitar 0,04 satuan.

**Soal {{amfoter}}.** Dengan *K*₁ = 7,11 × 10⁻³, *K*₂ = 6,32 × 10⁻⁸ dalam persamaan (5.8): untuk *F* = 1,0 × 10⁻³ M, pH 5,13; untuk 1,0 × 10⁻⁴ M, pH 5,60 (penyelesaian lengkap 5,61).

*Cara berpikir:* rumus sederhana ½(p*K*₁ + p*K*₂) lahir dari anggapan *K*₁ + *F* ≈ *F*. Untuk dihidrogen fosfat, *K*₁ sebesar 7 × 10⁻³ sudah tujuh kali *F* = 10⁻³; penyebut didominasi *K*₁, dan [H⁺]² ≈ *K*₂*F* + *K*w, seperti asam lemah H₂PO₄⁻ biasa. Secara kimia: dalam larutan encer, reaksi H₂PO₄⁻ sebagai basa (membentuk H₃PO₄) tidak lagi dapat "menangkap" proton yang dilepas reaksinya sebagai asam, karena H₃PO₄ sendiri cukup kuat untuk terurai kembali. Selalu periksa perbandingan *K*₁/*F* sebelum memakai rata-rata p*K*a.

**Soal {{tris}}.** (a) p*K*a(37 °C) = 8,07 − 0,028 × 12 = 7,73. (b) Pada 37 °C diperlukan [Tris]/[Tris-H⁺] = 10^(7,40 − 7,734) = 0,463. Perbandingan ini tidak berubah ketika larutan didinginkan ke 25 °C (jumlah HCl yang ditambahkan tetap), tetapi pH yang terbaca pada 25 °C adalah 8,07 + log 0,463 = 7,74. Jadi penyangga dititrasi dengan HCl sampai pH meter menunjukkan 7,74 pada 25 °C.

*Cara berpikir:* yang ditetapkan saat membuat penyangga adalah **perbandingan mol** (berapa HCl yang ditambahkan); pH adalah akibatnya dan bergantung pada suhu lewat p*K*a. Untuk penyangga yang p*K*a-nya peka suhu (Tris, amina lain), tentukan perbandingan pada suhu pemakaian, lalu terjemahkan ke pH yang terbaca pada suhu pembuatan. Penyangga karboksilat dan fosfat jauh kurang peka suhu, salah satu alasan Good mencantumkan "pengaruh suhu kecil" dalam kriterianya.

**Soal {{induk}}.** (a) 0,010 M CO₃²⁻ dan 0,0050 M H⁺: setengah karbonat diubah menjadi HCO₃⁻, sehingga HH memberi pH = p*K*a₂ = 10,33. (b) Persamaan induk: Na⁺ = 0,020, Cl⁻ = 0,0050,

$$0{,}020 + [\text{H}^+] = 0{,}0050 + \frac{K_\text{w}}{[\text{H}^+]} + 0{,}010(\alpha_{\text{HCO}_3^-} + 2\alpha_{\text{CO}_3^{2-}})$$

diselesaikan dengan bisection: pH 10,29. (c) Pada pH 10,3, [OH⁻] ≈ 2 × 10⁻⁴ M, yaitu 4 % dari [CO₃²⁻] = 0,005 M. Reaksi CO₃²⁻ + H₂O → HCO₃⁻ + OH⁻ mengubah perbandingan dari 1:1 menjadi sekitar 0,0048:0,0052, dan pH turun 0,04.

*Cara berpikir.* Pada pH 10,3, pembentukan OH⁻ sekitar 0,2 mmol/L cukup untuk mengubah perbandingan dua komponen yang masing-masing hanya 5 mmol/L. Apakah pergeseran 0,04 penting bergantung pada ketelitian yang diminta. Persamaan induk membantu mengukur pengaruh suku yang kita abaikan.

**Soal {{ligbasa}}.** Pada pH 9,0, fraksi NH₃ di antara bentuk yang belum terikat adalah $a=1/(1+10^{9{,}244-9{,}0})=0{,}363$. Dengan perkiraan dua ligan per ion perak, $L\approx a(1{,}0-2s)$. Masukkan ke $s\approx0{,}0547L$ sehingga $s\approx0{,}0547a/(1+2\times0{,}0547a)$ dalam mol/L.

Pada pH 9,0 kita memperoleh *s* ≈ 0,0191 M dan *L* ≈ 0,349 M. Pada pH 10,5, *a* meningkat menjadi 0,947 sehingga *s* ≈ 0,0469 M dan *L* ≈ 0,859 M. Neraca lengkap Contoh 5.8 memberikan hasil yang sama pada ketelitian ini.

Ketika asam ditambahkan, protonasi NH₃ mengurangi ligan bebas. Ag⁺ yang terlepas dapat mengendap kembali dengan Cl⁻. Jika HCl digunakan, pereaksi itu sendiri membawa Cl⁻ sehingga asal klorida dalam endapan menjadi rancu. HNO₃ menyediakan proton tanpa menambahkan klorida.

*Cara berpikir:* pisahkan dua pertanyaan. "Seberapa kuat Ag⁺ mengikat NH₃?" dijawab β, yang tetap. "Berapa NH₃ yang tersedia?" dijawab pH. Hampir semua pengaruh pH pada kompleks berjalan lewat pertanyaan kedua.

**Soal {{universal}}.** Dengan persamaan (5.7) untuk dua pasangan: pada pH 4,756, suku asetat 0,576 × 0,050 = 0,0288, suku borat dapat diabaikan; pada pH 9,24 sebaliknya; pada pH 7,0, asetat menyumbang 2,303 × 0,050 × *K*a[H⁺]/(*K*a + [H⁺])² = 6,4 × 10⁻⁴ dan borat 6,6 × 10⁻⁴, jumlahnya 0,0013 M, dua puluh kali lebih kecil dari puncaknya.

*Cara berpikir:* p*K*a yang berjarak 4,5 satuan meninggalkan lembah yang dalam di tengahnya. Penyangga universal yang baik memerlukan p*K*a yang tersebar kira-kira setiap 2 satuan.

**Soal {{nbar}}.** Pada pH 1,25 dan 4,27 dua spesies bertetangga sama banyak, sehingga *n̄* = 1,50 dan 0,50 dengan β = 0,0289 M. Pada pH 2,76 (rata-rata p*K*), *n̄* = 1,00, tetapi H₂C₂O₄ dan C₂O₄²⁻ masing-masing masih sekitar 3 % dari total, sehingga ragam jumlah proton 0,058 dan β = 2,303 × 0,050 × 0,058 = 0,0067 M.

*Cara berpikir:* ragam jumlah proton pada titik amfoter kira-kira 2 × 10^(−ΔpK/2) bila ΔpK besar. Untuk oksalat (ΔpK = 3) itu 0,06; untuk fosfat (ΔpK = 5) hanya 0,006.

**Soal {{diagramfosfat}}.** Garis H₃PO₄ di kanan p*K*₁: log = −2 + 2,148 − pH; garis HPO₄²⁻ di kiri p*K*₂: log = −2 − 7,199 + pH. Keduanya bertemu di pH 4,67 pada log *C* = −4,53. Garis H⁺ di pH itu −4,67, hanya 0,14 di bawahnya, sehingga [H⁺] tidak dapat diabaikan terhadap [H₃PO₄]. Kondisi proton lengkap memberi pH 4,79.

*Cara berpikir:* diagram tidak hanya memberi jawaban, tetapi juga memberi tahu kapan rumus sederhana pH = ½(p*K*₁ + p*K*₂) gagal: bila garis H⁺ (atau OH⁻) lewat dekat titik potong, rumus itu meleset. Itulah pesan persamaan (5.8) yang terbaca tanpa aljabar.

# Bacaan lanjut

- D. C. Harris dan C. A. Lucy, *Quantitative Chemical Analysis*, ed. 10 (Macmillan, 2020), Bab 8–10: pendekatan sistematis, kesetimbangan asam–basa monoprotik dan poliprotik, penyangga, fraksi, dan lembar kerja.
- D. A. Skoog, D. M. West, F. J. Holler, dan S. R. Crouch, *Fundamentals of Analytical Chemistry*, ed. 10 (Cengage, 2022), Bab 11: penyelesaian masalah kesetimbangan untuk sistem kompleks, kelarutan yang dipengaruhi pH dan kompleks.
- D. Harvey, *Analytical Chemistry 2.1* (LibreTexts, 2020), Bab 6: penyangga, diagram tangga, dan penyelesaian kesetimbangan dengan perangkat lunak.
- R. de Levie, *Principles of Quantitative Chemical Analysis* (McGraw-Hill, 1997) dan *Aqueous Acid–Base Equilibria and Titrations* (Oxford, 1999): persamaan induk dari neraca muatan dan penyelesaiannya dengan lembar kerja.
- J. N. Butler, *Ionic Equilibrium: Solubility and pH Calculations* (Wiley, 1998): diagram logaritma, kondisi proton, karbonat, dan sistem terbuka.
- L. J. Henderson, "Concerning the relationship between the strength of acids and their capacity to preserve neutrality", *American Journal of Physiology* 21 (1908) 173–179.
- D. D. Van Slyke, "On the measurement of buffer values …", *Journal of Biological Chemistry* 52 (1922) 525–570: definisi kapasitas penyangga.
- N. E. Good dan rekan, "Hydrogen ion buffers for biological research", *Biochemistry* 5 (1966) 467–477.
- D. L. Parkhurst dan C. A. J. Appelo, panduan PHREEQC (U.S. Geological Survey, tersedia gratis di usgs.gov): program spesiasi air yang memakai prinsip subbab 5.13.
- C. Dawes (2003). *What is the critical pH and why does a tooth dissolve in acid?* Journal of the Canadian Dental Association 69(11), 722–724. PMID 14653937. Pembahasan ketergantungan pH kritis pada kadar kalsium dan fosfat.
