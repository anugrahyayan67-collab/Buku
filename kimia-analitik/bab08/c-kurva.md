## 8.7 Kurva titrasi: sigmoid dan segmen garis

Sejauh ini titrasi kita anggap sebagai satu bilangan: volume di titik akhir. Untuk memahami **mengapa** titik akhir dapat dideteksi, dan seberapa teliti, kita perlu melihat seluruh perjalanan titrasi. **Kurva titrasi** adalah grafik suatu besaran yang berubah selama titrasi terhadap volume titran. Besaran itu dipilih sesuai cara deteksi: pH untuk titrasi asam–basa, pAg (= −log[Ag⁺]) untuk titrasi perak, pM untuk titrasi kompleks, potensial elektrode untuk titrasi redoks, daya hantar listrik untuk konduktometri, atau absorbans untuk fotometri.

Ada dua bentuk dasar.

- **Kurva sigmoid** (berbentuk huruf S): sumbu tegak adalah besaran **logaritmik** (pH, pAg, pM, atau potensial, yang sebanding dengan logaritma konsentrasi menurut persamaan Nernst). Perubahan terbesar terjadi di sekitar titik ekuivalen, dan titik akhir dicari di daerah lompatan itu.
- **Kurva segmen garis**: sumbu tegak sebanding **langsung** dengan konsentrasi (daya hantar, absorbans, arus). Kurva terdiri atas dua garis lurus dengan kemiringan berbeda, dan titik ekuivalen adalah perpotongan keduanya. Titik-titik di dekat titik ekuivalen justru kurang berguna, karena di sana reaksi belum lengkap dan garis melengkung.

Mengapa skala logaritmik memberi lompatan? Bayangkan 50,00 mL HCl 0,1 M. Pada awal titrasi [H⁺] = 0,1 M. Setelah 90 % dititrasi, [H⁺] tinggal sekitar 0,005 M; pH baru naik sekitar 1,3 satuan walaupun 45 mL titran sudah ditambahkan. Tetapi antara 99,8 % dan 100,2 %, [H⁺] berubah dari sekitar 10⁻⁴ M menjadi 10⁻¹⁰ M: enam orde besaran dalam 0,2 mL. Logaritma memperbesar perubahan relatif yang raksasa ini, sehingga titik ekuivalen tampak sebagai tebing yang curam.

::: {.contoh}
**Contoh 8.16 · Kurva titrasi asam kuat oleh basa kuat**

Sebanyak 50,00 mL HCl dititrasi dengan NaOH yang konsentrasinya sama. Hitung pH setelah penambahan 0; 10; 25; 40; 49; 49,9; 50; 50,1; 51; 60; dan 70 mL titran, untuk konsentrasi 0,1000 M dan 0,001000 M.

**Perkiraan.** Sebelum titik ekuivalen, pH ditentukan oleh H⁺ sisa; sesudahnya, oleh OH⁻ berlebih; tepat di titik ekuivalen, pH 7. Kedua larutan diencerkan **100 kali** (0,1000/0,001000). Selama ion berlebih masih mendominasi autoionisasi air, pH di setiap sisi bergeser sekitar log 100 = 2 satuan ke arah 7.

**Penyelesaian.** Sebelum titik ekuivalen, [H⁺] = (mmol HCl − mmol NaOH)/volume total. Sesudah titik ekuivalen, [OH⁻] = (mmol NaOH − mmol HCl)/volume total. Misalnya untuk 0,1000 M pada 49,0 mL: [H⁺] = (5,000 − 4,900)/99,0 = 1,01 × 10⁻³ M, pH 3,00. Pada 51,0 mL: [OH⁻] = 0,100/101,0 = 9,9 × 10⁻⁴ M, pOH 3,00, pH 11,00. Hasil lengkap (dihitung dengan memperhitungkan autoionisasi air, yang penting hanya sangat dekat titik ekuivalen):

| *V* NaOH (mL) | 0 | 10 | 25 | 40 | 49 | 49,9 | 50 | 50,1 | 51 | 60 | 70 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| pH (0,1000 M) | 1,00 | 1,18 | 1,48 | 1,95 | 3,00 | 4,00 | 7,00 | 10,00 | 11,00 | 11,96 | 12,22 |
| pH (0,001000 M) | 3,00 | 3,18 | 3,48 | 3,95 | 5,00 | 6,00 | 7,00 | 8,00 | 9,00 | 9,96 | 10,22 |

**Memahami hasil.** Untuk larutan 0,1 M, 40 mL pertama hanya menaikkan pH 0,95 satuan, sedangkan 0,2 mL di sekitar titik ekuivalen (49,9 → 50,1 mL) menaikkannya 6 satuan. Indikator apa pun yang berubah warna antara pH 4 dan 10 memberi titik akhir dalam rentang ±0,1 mL, yaitu ±0,2 %. Itulah sebabnya fenolftalein (berubah sekitar pH 8–10) dan merah metil (sekitar pH 4,4–6,2) sama-sama baik untuk titrasi ini, seperti yang sudah kita lihat di Contoh 8.4. Untuk larutan 0,001 M, lompatan dalam 0,2 mL tinggal 2 satuan pH; fenolftalein, yang baru berubah di atas pH 8, memberi titik akhir yang terlambat.
:::

![Gambar 8.1 Kurva titrasi 50,0 mL HCl oleh NaOH yang sama pekat, pada 0,1 M dan 0,001 M (Contoh 8.16). Pita warna menandai rentang perubahan warna fenolftalein dan merah metil. Pada 0,1 M lompatan pH melewati kedua pita; pada 0,001 M lompatan menyempit sehingga merah metil sudah mulai berubah sebelum titik ekuivalen.](fig/kurva-asam-kuat.png)

::: {.otak}
**Otak-atik: berapa besar lompatan bila diencerkan?**

Dari tabel Contoh 8.16, lompatan pH dari 49,9 ke 50,1 mL adalah 6,0 satuan untuk 0,1 M dan 2,0 satuan untuk 0,001 M; dari 49 ke 51 mL, 8,0 dan 4,0 satuan. Pengenceran 100 kali memperkecil lompatan sekitar 4 satuan. Dua satuan hilang dari sisi asam dan dua dari sisi basa. Bisakah kamu meramalkan angka ini tanpa tabel?

Sebelum titik ekuivalen, pH ≈ −log(*C* × sisa fraksi/2), karena volume hampir dua kali lipat; sesudahnya, pOH ≈ −log(*C* × kelebihan fraksi/2). Lompatan pH dari kekurangan 0,2 % ke kelebihan 0,2 % kira-kira 14 + 2 log(*C* × 0,001), selama hasilnya tidak mendekati nol. Untuk *C* = 0,1: 14 + 2 × (−4) = 6. Untuk *C* = 0,001: 14 + 2 × (−6) = 2. **Setiap pengenceran sepuluh kali memotong lompatan 2 satuan pH.** Pada 10⁻⁴ M rumus kasar memberi nol. Di sinilah pendekatan itu gagal. Dengan memasukkan autoionisasi air pada 25 °C, pH pada 49,9 dan 50,1 mL menjadi 6,79 dan 7,21. Lompatan 0,42 satuan ini terlalu sempit untuk kebanyakan indikator visual pada ketelitian tersebut. Rumus kasar ini menjelaskan aturan praktis yang sering ditulis tanpa alasan: "titrasi asam kuat perlu konsentrasi sekurang-kurangnya sekitar 10⁻³ M".
:::

### Kurva segmen garis: konduktometri

Pada **titrasi konduktometri**, daya hantar larutan diukur setelah setiap penambahan titran. Daya hantar adalah jumlah sumbangan semua ion, masing-masing sebanding dengan konsentrasinya dan **daya hantar ionik molar**-nya (λ). Ion H⁺ dan OH⁻ jauh lebih lincah dari ion lain, karena mereka berpindah dengan "melompat" dari satu molekul air ke molekul berikutnya (mekanisme Grotthuss), sehingga titrasi asam–basa memberi perubahan daya hantar yang besar.

::: {.contoh}
**Contoh 8.17 · Titrasi konduktometri HCl oleh NaOH**

Sebanyak 100,0 mL HCl 0,0100 M dititrasi dengan NaOH 0,100 M (titran sepuluh kali lebih pekat supaya pengenceran kecil). Daya hantar ionik molar pada pengenceran tak hingga (S cm² mol⁻¹, 25 °C): H⁺ 349,65; Na⁺ 50,08; Cl⁻ 76,31; OH⁻ 198,0. Hitung daya hantar κ (mS/cm) pada penambahan 0 sampai 16 mL, baik apa adanya maupun setelah dikoreksi untuk pengenceran (dikali (*V*₀ + *V*)/*V*₀), dengan menganggap λ tidak bergantung konsentrasi.

**Perkiraan.** Titik ekuivalen pada 10,0 mL. Sebelum itu, setiap H⁺ (λ 350) digantikan Na⁺ (λ 50): daya hantar turun tajam. Sesudahnya, Na⁺ dan OH⁻ ditambahkan tanpa ada yang dihilangkan: daya hantar naik, tetapi lebih landai karena OH⁻ kurang lincah dari H⁺.

**Penyelesaian.** κ (mS/cm) = Σ λᵢ *c*ᵢ dengan *c*ᵢ dalam mol/L. Pada awal: κ = (349,65 + 76,31) × 0,0100 = 4,260 mS/cm. Pada 4,0 mL: H⁺ = (1,000 − 0,400)/104,0, Na⁺ = 0,400/104,0, Cl⁻ = 1,000/104,0 mol/L; κ = 2,944 mS/cm. Hasil lengkap:

| *V* NaOH (mL) | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 |
|---|---|---|---|---|---|---|---|---|---|
| κ (mS/cm) | 4,260 | 3,589 | 2,944 | 2,323 | 1,725 | 1,149 | 1,572 | 1,979 | 2,373 |
| κ terkoreksi | 4,260 | 3,661 | 3,061 | 2,462 | 1,863 | 1,264 | 1,760 | 2,256 | 2,752 |

**Memahami hasil.** Setelah dikoreksi untuk pengenceran, kedua cabang benar-benar lurus. Kemiringannya juga dapat dimengerti: cabang turun berkurang 0,300 mS/cm per mL, sebanding dengan λ(H⁺) − λ(Na⁺) = 299,6; cabang naik bertambah 0,248 mS/cm per mL, sebanding dengan λ(Na⁺) + λ(OH⁻) = 248,1. Perpotongan dua garis tepat di 10,0 mL. Karena titik ekuivalen didapat dari perpotongan garis yang ditarik melalui titik-titik **jauh** dari titik ekuivalen, konduktometri dapat dipakai untuk asam sangat lemah atau larutan sangat encer yang lompatan pH-nya terlalu kecil untuk indikator. Kelemahannya: ion lain yang tidak ikut bereaksi menambah daya hantar latar dan menurunkan kepekaan relatif, sehingga konduktometri buruk untuk sampel yang kaya garam.
:::

**Campuran asam kuat dan asam lemah.** Konduktometri sangat berguna justru ketika kurva pH sulit dibaca. Bila larutan berisi HCl dan asam asetat bersama-sama, kurva pH hanya menunjukkan lompatan kecil di titik ekuivalen pertama, karena asam asetat mulai menyangga sebelum HCl habis. Daya hantar, sebaliknya, berubah kemiringan dengan jelas: selama HCl dinetralkan, H⁺ yang sangat lincah diganti Na⁺; selama asam asetat dinetralkan, molekul HOAc yang hampir tidak menghantar diganti Na⁺ dan OAc⁻; sesudah semuanya habis, Na⁺ dan OH⁻ bertambah.

::: {.contoh}
**Contoh 8.18 · Satu kurva, dua titik ekuivalen**

Sebanyak 100,0 mL larutan berisi HCl 0,00500 M dan asam asetat 0,00500 M (p*K*a 4,756) dititrasi dengan NaOH 0,100 M. Daya hantar ionik molar seperti Contoh 8.17, ditambah OAc⁻ 40,9 S cm² mol⁻¹. Hitung daya hantar terkoreksi pengenceran pada 0–15 mL, tarik garis lurus pada tiga cabangnya, dan tentukan kedua titik ekuivalen.

**Perkiraan.** Titik ekuivalen di 5,0 mL (HCl) dan 10,0 mL (HOAc). Kemiringan cabang pertama sekitar −0,1 × (349,65 − 50,08)/100 ≈ −0,30 mS/cm per mL; cabang kedua +0,1 × (50,08 + 40,9)/100 ≈ +0,091; cabang ketiga +0,1 × (50,08 + 198,0)/100 ≈ +0,248.

**Penyelesaian.** Pada setiap titik, [H⁺] dihitung dari neraca muatan dengan disosiasi asam asetat diperhitungkan, lalu κ = Σλ*c* dikali (100 + *V*)/100:

| *V* (mL) | 0 | 2 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 13 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| κ terkoreksi (mS/cm) | 2,137 | 1,542 | 0,964 | 0,747 | 0,750 | 0,825 | 0,910 | 0,998 | 1,087 | 1,335 | 1,831 | 2,327 |
| pH | 2,30 | 2,53 | 2,98 | 3,55 | 4,19 | 4,59 | 4,94 | 5,36 | 8,21 | 10,95 | 11,42 | 11,64 |

Garis lurus dari titik 0–4 mL (kemiringan −0,294), 7–9 mL (+0,087), dan 11–15 mL (+0,248) berpotongan di **5,04 mL** dan **9,98 mL**.

**Memahami hasil.** Kurva pH pada tabel naik hanya 0,6 satuan antara 4 dan 5 mL dan 0,6 lagi antara 5 dan 6 mL: tidak ada lompatan yang dapat dikenali indikator di titik ekuivalen pertama, karena asam asetat 0,005 M sudah mulai bereaksi. Daya hantar memisahkan kedua asam dengan galat sekitar 1 % untuk HCl dan 0,2 % untuk total, hanya dari titik-titik yang **jauh** dari titik ekuivalen. Titik 5 dan 6 mL sendiri membulat (asam asetat sedikit terionisasi di awal cabang kedua), dan itulah sebabnya titik-titik itu tidak dipakai untuk menarik garis. Kemiringan cabang-cabangnya juga "menandatangani" ion yang terlibat, sehingga bentuk kurva sekaligus memeriksa apakah kimianya seperti yang kita kira.
:::

![Gambar 8.2 Titrasi konduktometri. Kiri: HCl 0,0100 M (Contoh 8.17), data apa adanya (lingkaran terbuka) dan terkoreksi pengenceran (titik penuh); dua garis lurus berpotongan di 10,0 mL. Kanan: campuran HCl dan asam asetat (Contoh 8.18); tiga cabang lurus memberi titik ekuivalen 5,04 mL (HCl) dan 9,98 mL (total asam).](fig/konduktometri.png)

::: {.kuis}
**Kuis cepat 8.7**

(a) Berapa pH setelah 45,00 mL NaOH 0,1000 M ditambahkan ke 50,00 mL HCl 0,1000 M? (b) Kurva titrasi fotometri, dengan absorbans sebagai sumbu tegak, termasuk jenis sigmoid atau segmen garis? Mengapa?
:::

## 8.8 Mendeteksi titik akhir: indikator, potensiometri, turunan, dan Gran

### Indikator visual

**Indikator** adalah zat yang berubah warna (atau membentuk endapan, atau berpendar) sebagai tanggapan terhadap perubahan besaran yang dititrasi. Indikator asam–basa adalah asam atau basa lemah yang bentuk asam dan bentuk basanya berbeda warna; mata manusia melihat perubahan ketika perbandingan kedua bentuk bergeser dari sekitar 1 : 10 menjadi 10 : 1, yaitu dalam rentang sekitar 2 satuan pH di sekitar p*K*a indikator. Indikator untuk titrasi pengendapan, kompleks, dan redoks bekerja dengan gagasan serupa dan akan dibahas di bab masing-masing.

Aturan memilih indikator mengikuti langsung dari kurva titrasi: **rentang perubahan warna indikator harus jatuh di dalam lompatan kurva**. Bila lompatan lebar (Contoh 8.16, 0,1 M), banyak indikator cocok. Bila lompatan sempit, pilihan menyempit dan galat titrasi membesar. Bila lompatan tidak ada, indikator visual tidak dapat dipakai, dan kita harus beralih ke deteksi instrumental.

### Titrasi potensiometri

Pada **titrasi potensiometri**, potensial sebuah elektrode indikator (elektrode kaca untuk pH, elektrode perak untuk Ag⁺, elektrode platina untuk redoks) dicatat terhadap elektrode pembanding setelah setiap penambahan titran. Hasilnya adalah kurva sigmoid lengkap, bukan hanya satu titik perubahan warna. Keuntungannya: dapat dipakai untuk larutan berwarna atau keruh, tidak bergantung pada mata analis, dapat diotomatiskan, dan memberi informasi tambahan seperti p*K*a. Kerugiannya: lebih lambat (elektrode perlu waktu untuk mantap) dan memerlukan alat.

Di mana titik ekuivalen pada kurva potensiometri? Untuk reaksi 1 : 1 dengan kurva simetris, titik ekuivalen adalah **titik belok**, yaitu titik dengan kemiringan terbesar. Untuk menemukannya dengan teliti dari data diskret, kita memakai turunan.

::: {.contoh}
**Contoh 8.19 · Titik ekuivalen dari turunan pertama dan kedua**

Asam asetat (25,00 mL, sekitar 0,1 M) dititrasi dengan NaOH 0,1000 M sambil diukur pH-nya. Data di sekitar titik ekuivalen:

| *V* (mL) | 24,00 | 24,50 | 24,80 | 24,90 | 25,00 | 25,10 | 25,20 | 25,50 | 26,00 |
|---|---|---|---|---|---|---|---|---|---|
| pH | 6,14 | 6,45 | 6,85 | 7,15 | 8,73 | 10,30 | 10,60 | 11,00 | 11,29 |

Tentukan titik ekuivalen dari turunan pertama dan turunan kedua.

**Perkiraan.** Lompatan terbesar terjadi antara 24,90 dan 25,10 mL; titik ekuivalen sekitar 25,0 mL.

**Penyelesaian.** **Turunan pertama** ΔpH/Δ*V* dihitung untuk setiap pasangan titik berurutan dan diletakkan di titik tengah volumenya. Misalnya antara 24,90 dan 25,00 mL: (8,73 − 7,15)/0,10 = 15,8 per mL di 24,95 mL.

| *V* tengah (mL) | 24,25 | 24,65 | 24,85 | 24,95 | 25,05 | 25,15 | 25,35 | 25,75 |
|---|---|---|---|---|---|---|---|---|
| ΔpH/Δ*V* | 0,62 | 1,33 | 3,0 | 15,8 | 15,7 | 3,0 | 1,33 | 0,58 |

Puncak turunan pertama berada antara 24,95 dan 25,05 mL, sekitar 25,00 mL.

**Turunan kedua** Δ(ΔpH/Δ*V*)/Δ*V* dihitung dengan cara sama dari tabel turunan pertama:

| *V* tengah (mL) | 24,45 | 24,75 | 24,90 | 25,00 | 25,10 | 25,25 | 25,55 |
|---|---|---|---|---|---|---|---|
| Δ²pH/Δ*V*² | 1,8 | 8,3 | 128 | −1,0 | −127 | −8,3 | −1,9 |

Turunan kedua berganti tanda dari +128 (di 24,90 mL) ke −1,0 (di 25,00 mL). Interpolasi linear titik nolnya: 24,90 + 0,10 × 128/(128 + 1,0) = 24,999 mL.

**Memahami hasil.** Titik nol turunan kedua menunjuk titik belok, tempat kemiringan maksimum, dengan ketelitian jauh lebih baik dari jarak antartitik data (0,1 mL). Perhatikan bahwa data diambil rapat (0,1 mL) di dekat titik ekuivalen dan renggang (0,5 mL) di luar; titrasi potensiometri yang baik dikerjakan begitu. pH di titik ekuivalen ini sekitar 8,73, bukan 7, karena larutan berisi ion asetat yang bersifat basa lemah; itulah sebabnya fenolftalein cocok dan merah metil tidak cocok untuk asam lemah (Bab 9). Kelemahan cara turunan: derau pengukuran diperbesar setiap kali diturunkan, sehingga turunan kedua dari data yang berderau dapat memberi beberapa titik nol palsu.
:::

::: {.dalam}
**Apakah titik belok selalu sama dengan titik ekuivalen?** Tidak persis. Titik belok tepat sama dengan titik ekuivalen hanya bila kurvanya simetris di sekitar titik itu, yaitu untuk reaksi 1 : 1 dengan reaksi yang sangat lengkap. Pada reaksi yang stoikiometrinya tidak 1 : 1, misalnya MnO₄⁻ dengan lima Fe²⁺, kurva potensial tidak simetris dan titik belok sedikit bergeser dari titik ekuivalen (Bab 13). Pada titrasi asam lemah yang sangat encer atau sangat lemah, kelengkapan reaksi yang terbatas juga menggeser titik kemiringan maksimum sedikit ke depan titik ekuivalen. Untuk titrasi biasa pada konsentrasi sekitar 0,1 M pergeseran ini jauh lebih kecil daripada galat buret, sehingga titik belok aman dipakai. Untuk analisis yang sangat teliti, atau bila kurva jelas tidak simetris, titik ekuivalen lebih baik dicari dengan mencocokkan seluruh kurva dengan persamaan kesetimbangannya, atau dengan cara Gran yang tidak memakai titik belok sama sekali.
:::

![Gambar 8.3 Data Contoh 8.19 (atas), turunan pertama yang memuncak di sekitar titik ekuivalen (tengah), dan turunan kedua yang memotong nol di 24,999 mL (bawah). Kurva tipis di panel atas adalah kurva teoretis yang tidak dibulatkan.](fig/turunan.png)

### Plot Gran: menemukan titik ekuivalen dari data jauh sebelumnya

Turunan memerlukan data yang rapat **di sekitar** titik ekuivalen, tepat di daerah tempat elektrode paling lambat mantap dan larutan paling peka terhadap CO₂ dan kotoran. Gunnar Gran mengusulkan jalan sebaliknya: ubah kurva sigmoid menjadi garis lurus memakai data **sebelum** titik ekuivalen, lalu ekstrapolasikan.

Untuk titrasi asam lemah HA oleh NaOH, di daerah penyangga (sekitar 10–90 % titrasi), [A⁻] dan [HA] sebanding dengan mol basa yang sudah ditambahkan dan mol asam yang tersisa:

$$[\text{A}^-] \approx \frac{C_b V_b}{V_a + V_b}, \qquad [\text{HA}] \approx \frac{C_b (V_e - V_b)}{V_a + V_b}$$

Substitusi ke tetapan kesetimbangan *K*a = [H⁺][A⁻]/[HA] memberi

$$V_b \cdot 10^{-\text{pH}} = K_a (V_e - V_b) \qquad \text{(8.6)}$$

Bila **fungsi Gran** *G* = *V*b · 10⁻ᵖᴴ dialurkan terhadap *V*b, hasilnya garis lurus dengan kemiringan −*K*a yang memotong sumbu *V* tepat di *V*e. (Ketelitian yang lebih tinggi menuntut koefisien aktivitas, yang di sini kita anggap tetap selama titrasi.)

::: {.contoh}
**Contoh 8.20 · Plot Gran untuk asam asetat**

Dari titrasi yang sama dengan Contoh 8.19, data pH di daerah penyangga adalah:

| *V*b (mL) | 10 | 12 | 14 | 16 | 18 | 20 | 22 |
|---|---|---|---|---|---|---|---|
| pH | 4,58 | 4,72 | 4,86 | 5,01 | 5,17 | 5,36 | 5,62 |

Tentukan titik ekuivalen dan *K*a dengan plot Gran.

**Perkiraan.** Pada 12,5 mL (setengah titik ekuivalen) pH ≈ p*K*a ≈ 4,76, sehingga *K*a ≈ 1,7 × 10⁻⁵. Titik ekuivalen dekat 25 mL.

**Penyelesaian.** Hitung *G* = *V*b × 10⁻ᵖᴴ (dalam satuan 10⁻⁵ mL):

| *V*b (mL) | 10 | 12 | 14 | 16 | 18 | 20 | 22 |
|---|---|---|---|---|---|---|---|
| *G* (× 10⁻⁵) | 26,303 | 22,866 | 19,325 | 15,636 | 12,169 | 8,730 | 5,277 |

Regresi linear (subbab 3.6) memberi kemiringan −1,759 × 10⁻⁵ dan perpotongan 4,390 × 10⁻⁴ mL. Titik ekuivalen = perpotongan/(−kemiringan) = 4,390 × 10⁻⁴/1,759 × 10⁻⁵ = 24,96 mL; *K*a = 1,76 × 10⁻⁵.

**Memahami hasil.** Tidak ada satu pun titik data yang lebih dekat dari 3 mL ke titik ekuivalen, tetapi titik ekuivalen ditemukan dengan selisih 0,04 mL dari nilai sebenarnya (25,00 mL). Selisih kecil itu berasal dari pembulatan pH ke dua desimal: dengan pH yang tidak dibulatkan, regresi memberi 25,006 mL dan *K*a 1,75 × 10⁻⁵. Pelajaran praktisnya: pembacaan pH meter ke 0,01 satuan menentukan ketelitian plot Gran, karena setiap galat 0,01 pada pH mengubah *G* sekitar 2,3 %. Dan bonusnya, satu titrasi memberi dua hasil sekaligus: kadar dan tetapan keasaman.
:::

![Gambar 8.4 Plot Gran dari Contoh 8.20. Ketujuh titik, semuanya sedikitnya 3 mL sebelum titik ekuivalen, jatuh pada satu garis; ekstrapolasi garis memotong sumbu volume di 24,96 mL.](fig/gran.png)

::: {.ilmuwan}
**Jejak ilmuwan · Gunnar Gran dan garis lurus dari kurva S**

Gunnar Gran, kimiawan Swedia, menerbitkan cara linearisasinya dalam dua tahap: bagian pertama bersama rekan-rekannya di *Acta Chemica Scandinavica* pada 1950 (volume 4, halaman 559–577), dan bagian kedua, "Determination of the equivalence point in potentiometric titrations. Part II", di *The Analyst* pada 1952 (volume 77, halaman 661–671). Masalah yang ia tangani sangat praktis. Cara turunan memerlukan data rapat tepat di sekitar titik ekuivalen, padahal di sanalah elektrode paling lambat mantap; dan untuk asam lemah atau larutan encer, lompatan potensial di titik ekuivalen landai, sehingga puncak turunan kabur.

Gagasan Gran adalah membalik pertanyaan. Daripada mencari titik yang paling curam, ia bertanya: **besaran apa yang berubah secara linear terhadap volume titran?** Jawabannya diturunkan langsung dari kesetimbangan, seperti persamaan (8.6), dan berlaku untuk titrasi asam kuat, asam lemah, pengendapan, dan redoks dengan fungsi yang berbeda-beda. Karena data jauh dari titik ekuivalen dipakai, elektrode mantap lebih cepat, larutan lebih stabil, dan penyimpangan dari garis lurus langsung memperlihatkan bila ada sesuatu yang salah, misalnya karbonat dalam titran.

*Pelajaran untuk kita:* bila sebuah grafik melengkung dan sulit dibaca, cari transformasi yang membuatnya lurus. Garis lurus mudah diekstrapolasi, mudah diuji dengan regresi, dan penyimpangannya langsung terlihat. Cara berpikir ini muncul lagi di plot Lineweaver–Burk, plot Arrhenius, dan kurva kalibrasi.
:::

::: {.kuis}
**Kuis cepat 8.8**

(a) Hanya dengan dua titik data dari Contoh 8.20, (10 mL; pH 4,58) dan (20 mL; pH 5,36), perkirakan titik ekuivalen dengan plot Gran. (b) Mengapa titik nol turunan kedua sama dengan titik kemiringan maksimum kurva?
:::

## 8.9 Titrasi gravimetri dan titrator otomatis

### Menimbang titran, bukan mengukur volumenya

Contoh 8.9 memperlihatkan bahwa buret, bukan neraca, adalah sumber galat terbesar dalam titrasi. Buret 50 mL dibaca sampai ±0,02 mL, dan volume yang diantarkan juga bergantung pada suhu, kebersihan dinding, dan lapisan cairan yang tertinggal. Pada **titrasi gravimetri** (titrasi berbobot), titran dimasukkan ke botol semprot atau alat suntik, botol ditimbang sebelum dan sesudah titrasi, dan **massa** titran yang terpakai dicatat. Konsentrasi titran dinyatakan dalam mol per kilogram larutan (molalitas larutan, mol/kg).

Keuntungannya banyak: neraca analitik membaca 0,1 mg dari belasan gram (ketelitian sekitar 0,001 %), massa tidak bergantung pada suhu, tidak ada koreksi kalibrasi alat gelas, dan tidak ada galat paralaks. Titrasi gravimetri adalah salah satu cara paling teliti untuk membakukan larutan dan dipakai lembaga metrologi untuk menetapkan kemurnian bahan acuan.

::: {.contoh}
**Contoh 8.21 · Klorida dengan titrasi gravimetri**

Larutan AgNO₃ yang dibakukan secara gravimetri mempunyai konsentrasi 0,05023 mol/kg larutan. Untuk menitrasi klorida dalam sampel diperlukan 18,4612 g larutan itu. Hitung mmol dan mg klorida. Bandingkan galat relatif pembacaan dengan titrasi volumetri biasa yang memerlukan volume sama (sekitar 18,5 mL), bila ketidakpastian penimbangan 0,2 mg dan ketidakpastian volume buret 0,028 mL.

**Perkiraan.** 0,05 mmol/g × 18,5 g ≈ 0,93 mmol Cl⁻, sekitar 33 mg.

**Penyelesaian.** mmol Cl⁻ = 0,05023 mmol/g × 18,4612 g = 0,92731 mmol; massa = 0,92731 × 35,453 = 32,88 mg. Galat relatif penimbangan = 0,0002/18,4612 = 0,0011 %. Galat relatif buret = 0,028/18,46 = 0,15 %.

**Memahami hasil.** Galat pembacaan titrasi gravimetri sekitar seratus kali lebih kecil dari titrasi volumetri. Batas ketelitian sekarang pindah ke tempat lain: kemurnian baku primer, kelengkapan reaksi, dan terutama penentuan titik akhir. Bila titik akhir hanya dapat dikenali sampai satu tetes (sekitar 0,03 g), galat titik akhir 0,16 % menjadi dominan. Karena itu titrasi gravimetri biasanya diakhiri dengan tetesan yang sangat kecil, atau dipadukan dengan deteksi potensiometri dan plot Gran. Ini contoh baik dari prinsip umum di Bab 2: memperbaiki komponen yang sudah kecil galatnya tidak berguna; perbaiki komponen dengan galat terbesar.
:::

### Titrator otomatis

**Titrator otomatis** menggabungkan buret bermotor (piston yang digerakkan motor langkah, dengan resolusi sampai 1/10 000 volume buret), elektrode, dan komputer. Komputer menambahkan titran dalam langkah besar ketika potensial berubah lambat dan langkah kecil ketika potensial berubah cepat, mencatat seluruh kurva, lalu menghitung titik ekuivalen dari turunan atau dengan cara Gran. Mesin ini tidak lebih "pintar" dari analis; ia menerapkan prinsip subbab 8.7 dan 8.8 dengan konsistensi yang tidak dapat dicapai tangan manusia, siang malam, dan mencatat semua data untuk ditelusuri. Titrator otomatis juga memungkinkan titrasi yang hampir mustahil dikerjakan dengan tangan, misalnya titrasi Karl Fischer untuk kadar air (Bab 13) atau titrasi beberapa analit sekaligus yang memberi lebih dari satu titik ekuivalen.

Kekurangannya pun perlu diketahui. Titrator hanya sebaik elektrodenya dan algoritmenya: elektrode yang lambat memberi titik akhir yang terlambat, dan algoritme turunan dapat tertipu oleh derau atau oleh dua titik ekuivalen yang berdekatan. Analis yang memahami kurva titrasi dapat membaca grafik yang dicetak mesin dan melihat bila mesin salah; analis yang hanya menekan tombol tidak.

::: {.kuis}
**Kuis cepat 8.9**

(a) Berapa mmol Ag⁺ dalam 12,3185 g larutan AgNO₃ 0,05023 mol/kg? (b) Sebutkan satu keuntungan titrator otomatis dibanding titrasi dengan tangan, dan satu hal yang tetap harus diperiksa analis.
:::

::: {.inti}
**Inti Bab 8**

- Titrasi mengukur jumlah pereaksi yang konsentrasinya diketahui; titik ekuivalen adalah konsep stoikiometri, titik akhir adalah pengamatan. Galat titrasi adalah selisih keduanya, ditambah galat pembacaan dan blanko.
- Reaksi titrasi harus stoikiometri, cepat, lengkap (*K* cukup besar terhadap konsentrasi), dan titik akhirnya dapat dideteksi.
- Konsentrasi titran berpangkal pada baku primer yang ditimbang; setiap langkah tambahan dalam rantai baku menambah ketidakpastian.
- Semua perhitungan dapat dikerjakan dengan mol dan stoikiometri; titer dan berat faktor adalah jalan pintas untuk analisis rutin.
- Bila titrasi langsung gagal, gunakan titrasi balik (dengan blanko), tidak langsung, atau penggantian.
- Kurva sigmoid memberi lompatan di titik ekuivalen yang mengecil 2 satuan pH setiap pengenceran sepuluh kali; kurva segmen garis memberi titik ekuivalen dari perpotongan.
- Titik ekuivalen dapat dicari dari indikator, turunan kurva potensiometri, atau ekstrapolasi plot Gran dari data jauh sebelum titik ekuivalen.

- Syarat "cepat" kuantitatif: *t*½ = 1/(*kc*) membesar seribu kali di dekat titik ekuivalen; reaksi dengan *k* ≲ 10⁴ M⁻¹ s⁻¹ memerlukan panas, katalis, atau titrasi balik. Titrasi balik menghitung selisih dua besaran; kelebihan pereaksi yang terlalu besar melipatgandakan ketidakpastian.
- Konduktometri memisahkan asam kuat dan asam lemah dalam satu kurva: tiga cabang lurus dengan kemiringan yang ditentukan daya hantar ion yang diganti; titik dekat titik ekuivalen tidak dipakai.
:::

## Menuju bab berikutnya

Sekarang kita dapat kembali ke dua analis di awal bab. Keduanya menimbang 0,5106 g KHP, yaitu 2,5002 mmol. Analis pertama membaca 24,60 mL saat warna merah muda pertama bertahan, dan, karena ia pernah mengukur **blanko indikator** sebesar 0,04 mL (subbab 8.2), ia mengurangkannya: 24,56 mL, sehingga konsentrasi NaOH 2,5002/24,56 = 0,1018 M. Analis kedua menitrasi agak terlalu cepat menjelang akhir, melewati titik akhir sekitar 0,10 mL sebelum warna merah muda yang pekat menghentikannya, lalu tidak mengurangkan blanko. Ia membaca 24,70 mL dan melaporkan 2,5002/24,70 = 0,1012 M. Selisih 0,14 mL, kurang dari tiga tetes, sudah cukup menghasilkan selisih 0,57 %. Analis pertama yang benar, bukan karena tangannya lebih terampil, tetapi karena ia tahu **apa yang sedang diukurnya**: ia membedakan titik akhir dari titik ekuivalen dan mengukur galat sistematiknya sendiri.

Bab ini memberi kita kerangka umum: titik ekuivalen, titik akhir, larutan baku, kurva titrasi, dan cara mendeteksi titik akhir. Tetapi ada pertanyaan yang sengaja kita tunda. Mengapa titrasi asam asetat mempunyai titik ekuivalen di pH 8,73, bukan 7? Mengapa ion amonium tidak dapat dititrasi dengan baik oleh NaOH, padahal asam asetat dapat? Bagaimana menitrasi asam fosfat yang mempunyai tiga proton, atau campuran karbonat dan hidroksida? Dan bagaimana sebenarnya indikator bekerja, dan bagaimana memilihnya dengan perhitungan, bukan hafalan? Semua pertanyaan itu adalah pertanyaan tentang **kesetimbangan asam–basa** selama titrasi. Bab 9 akan menghitung kurva titrasi asam–basa dari awal sampai akhir, untuk asam kuat, asam lemah, basa lemah, dan asam poliprotik, dengan alat kesetimbangan yang sudah kita bangun di Bab 4 dan 5.
