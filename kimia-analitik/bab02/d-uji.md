## 2.9 Uji hipotesis: membandingkan dengan nilai acuan (uji t)

### Logika uji hipotesis

Kembali ke Contoh 2.4: bahan acuan bersertifikat 35,24 % Fe, dan lima ulangan seorang mahasiswa memberi rerata 35,09 %. Selisihnya −0,15. Apakah metodenya bias, atau selisih itu kebetulan dari galat acak? Lima hasil lain dari percobaan yang sama pasti memberi rerata yang sedikit berbeda, mungkin 35,13 atau 35,05. Pertanyaannya adalah apakah selisih −0,15 **terlalu besar untuk dianggap kebetulan**.

Statistika menjawab pertanyaan seperti ini dengan cara yang mirip pengadilan. Kita mulai dengan anggapan "tidak bersalah", yang disebut **hipotesis nol** H₀: tidak ada perbedaan, μ = 35,24, dan selisih yang teramati hanya akibat galat acak. Lalu kita hitung seberapa mungkin selisih sebesar itu (atau lebih besar) muncul bila H₀ benar. Bila peluang itu sangat kecil, kita **menolak H₀** dan menyimpulkan bahwa perbedaannya **nyata** (bermakna, *significant*). Batas "sangat kecil" disebut **taraf nyata** α, biasanya 0,05; padanannya, tingkat kepercayaan 95 %.

Langkah praktisnya selalu sama:

1. Rumuskan H₀ (tidak ada perbedaan) dan hipotesis alternatif H₁ (ada perbedaan).
2. Pilih α (biasanya 0,05).
3. Hitung **statistik uji** dari data (misalnya *t*).
4. Bandingkan dengan **nilai kritis** dari tabel untuk α dan derajat kebebasan yang sesuai.
5. Bila statistik uji melebihi nilai kritis, tolak H₀: perbedaannya nyata. Bila tidak, H₀ tidak ditolak.

Perhatikan kalimat terakhir. "H₀ tidak ditolak" **tidak sama** dengan "H₀ terbukti benar". Pengadilan yang membebaskan terdakwa karena bukti kurang tidak menyatakan bahwa terdakwa pasti tidak bersalah. Uji statistik dengan tiga data mungkin tidak cukup peka untuk mendeteksi bias yang sebenarnya ada.

### Uji t untuk satu rerata

Untuk uji dua sisi dengan ketidakpastian acuan yang dapat diabaikan, bandingkan rerata $\bar{x}$ dari *N* hasil dengan nilai acuan μ, hitunglah

$$t_\text{hitung} = \frac{|\bar{x} - \mu|}{s/\sqrt{N}} \qquad \text{(2.19)}$$

dan bandingkan dengan *t*_kritis untuk ν = *N* − 1 pada tingkat kepercayaan yang dipilih (Tabel 2.1). Rumus ini hanyalah selang kepercayaan (2.17) yang dibalik: *t*_hitung > *t*_kritis sama artinya dengan μ berada di luar selang kepercayaan $\bar{x} \pm ts/\sqrt{N}$.

::: {.contoh}
**Contoh 2.17 · Apakah metode besi itu bias?**

Lima ulangan analisis bahan acuan bijih besi (nilai sertifikat 35,24 % Fe) memberi 35,08; 35,12; 35,03; 35,15; 35,09 %. Apakah metodenya bias pada tingkat kepercayaan 95 %?

**Perkiraan.** Data berkisar 35,03–35,15, dan semuanya di bawah 35,24. Tidak satu pun hasil mencapai nilai sertifikat: tampaknya bias.

**Penyelesaian.** $\bar{x}$ = 35,094 %, *s* = 0,045 %, *N* = 5. H₀: μ = 35,24.
$$t_\text{hitung} = \frac{|35{,}094 - 35{,}24|}{0{,}045/\sqrt{5}} = \frac{0{,}146}{0{,}0201} = 7{,}2$$
Untuk ν = 4, *t*_kritis (95 %) = 2,776. Karena 7,2 > 2,776, H₀ ditolak: **metodenya bias**. Bahkan pada 99 % (*t*_kritis = 4,604) kesimpulannya sama.

**Memahami hasil.** Bias −0,15 satuan persen (−0,41 % relatif) kecil, tetapi data yang presisi membuatnya jelas terlihat. Bias negatif pada titrasi besi dengan permanganat biasanya berarti sebagian besi belum tereduksi menjadi Fe²⁺ sebelum dititrasi, misalnya karena reduktornya kurang atau waktu reduksinya terlalu singkat (Bab 13). Uji statistik tidak memberi tahu penyebabnya; ia hanya memberi tahu bahwa ada penyebab yang perlu dicari. Itulah pekerjaan kimiawan.
:::

![Gambar 2.10 Uji *t* dua sisi untuk Contoh 2.17 (ν = 4). Bila H₀ benar, *t* tersebar mengikuti kurva ini; daerah jingga di kedua ekor (masing-masing 2,5 %) adalah daerah penolakan, di luar ±2,776. Nilai *t* hitung 7,2 jauh di dalam daerah penolakan.](fig/uji-t.png)

### Uji satu sisi dan dua sisi

Pada Contoh 2.17 kita bertanya "apakah μ *berbeda* dari 35,24?", tanpa menetapkan arahnya. Perbedaan ke atas atau ke bawah sama-sama berarti bias. Ini **uji dua sisi**: α = 0,05 dibagi dua, 2,5 % di setiap ekor. Kadang pertanyaannya punya arah: "apakah kadar timbal *melebihi* batas?" atau "apakah metode baru *lebih* presisi?". Itu **uji satu sisi**: seluruh 5 % diletakkan di satu ekor, sehingga nilai kritisnya lebih kecil (untuk ν = 4, 2,132 alih-alih 2,776). Arah pertanyaan harus ditetapkan **sebelum** melihat data; memilih uji satu sisi setelah melihat arah perbedaannya adalah kecurangan halus yang menggandakan peluang kesimpulan palsu.

**Periksa tanda sebelum membandingkan.** Untuk uji satu sisi ke atas, gunakan $t=(\bar{x}-\mu_0)/(s/\sqrt{N})$ tanpa nilai mutlak. Bila rerata di bawah batas, *t* negatif dan tidak mendukung klaim bahwa batas dilampaui. Untuk uji ke bawah, bandingkan dengan nilai kritis negatif di ekor kiri.

### Dua jenis kesalahan keputusan

Uji statistik dapat salah dengan dua cara. **Galat jenis I** (positif palsu): menolak H₀ padahal ia benar, misalnya menyimpulkan metode bias padahal tidak. Pada uji kontinu yang tepat di batas H₀, peluangnya α. **Galat jenis II** (negatif palsu): tidak menolak H₀ padahal ia salah, misalnya gagal mendeteksi bias yang sebenarnya ada. Peluangnya disebut β.

Menurunkan α (misalnya ke 0,01) membuat kita lebih jarang menuduh tanpa dasar, tetapi lebih sering melewatkan perbedaan yang nyata: β naik. Satu-satunya cara menurunkan keduanya sekaligus adalah memperbanyak data atau memperbaiki presisi. Pilihan α mencerminkan akibat setiap kesalahan. Dalam contoh penapisan bukti, analis dapat memilih α kecil bila biaya kesalahan jenis I besar; laboratorium skrining yang hasil positifnya akan diperiksa ulang dapat memilih α lebih besar supaya β kecil.

![Gambar 2.11 Galat jenis I dan II. Kurva kiri: sebaran rerata bila H₀ benar (tidak ada bias); kurva kanan: bila sebenarnya ada bias. Garis putus-putus adalah nilai kritis. Luas jingga (α) adalah peluang menolak H₀ yang benar; luas biru muda (β) adalah peluang tidak mendeteksi bias yang ada.](fig/galat-jenis.png)

::: {.kuis}
**Kuis cepat 2.9**

Sebuah bahan acuan bersertifikat 2,50 mg/kg Cd. Tiga ulangan memberi $\bar{x}$ = 2,58 dan *s* = 0,05 mg/kg. Apakah ada bias pada 95 %? Bila hasilnya sama tetapi dari enam ulangan, apakah kesimpulannya berubah?
:::

## 2.10 Membandingkan dua rerata dan data berpasangan

### Dua rerata dari dua kelompok data

Kini kita kembali ke Rayleigh. Ia punya dua kelompok hasil, nitrogen dari udara dan nitrogen kimia, masing-masing dengan rerata dan sebarannya sendiri, tanpa nilai acuan. Pertanyaannya: apakah kedua rerata berbeda nyata? H₀ menyatakan bahwa kedua kelompok mempunyai rerata populasi yang sama ($\mu_1 = \mu_2$).

Bila rancangan pengukuran dan pengetahuan tentang metode mendukung asumsi varians yang sama, simpangan bakunya digabungkan dengan persamaan (2.14):

$$s_\text{gab} = \sqrt{\frac{(N_1 - 1)\,s_1^2 + (N_2 - 1)\,s_2^2}{N_1 + N_2 - 2}} \qquad \text{(2.20)}$$

lalu dihitung

$$t_\text{hitung} = \frac{|\bar{x}_1 - \bar{x}_2|}{s_\text{gab}}\sqrt{\frac{N_1 N_2}{N_1 + N_2}} \qquad \text{(2.21)}$$

dan dibandingkan dengan *t*_kritis untuk ν = *N*₁ + *N*₂ − 2. Faktor akar di ujung berasal dari rambatan galat: ketidakpastian selisih dua rerata adalah $\sqrt{s^2/N_1 + s^2/N_2} = s\sqrt{(N_1 + N_2)/(N_1N_2)}$.

Jika kesamaan varians sulit dipertahankan, gunakan **uji *t* Welch**, yang memakai $\sqrt{s_1^2/N_1 + s_2^2/N_2}$ dengan derajat kebebasan yang dikoreksi. Lembar kerja dan perangkat lunak statistika mengerjakannya otomatis (`T.TEST` dengan tipe 3).

::: {.contoh}
**Contoh 2.18 · Nitrogen Rayleigh: apakah kedua gas berbeda?**

Rayleigh melaporkan massa nitrogen (g) dalam bolanya pada keadaan baku. Nitrogen dari udara (oksigen diikat dengan tembaga panas, besi panas, dan besi(II) hidroksida): 2,3103; 2,3100; 2,3102. Nitrogen kimia (dari nitrogen monoksida, dinitrogen oksida, dua sediaan amonium nitrit, dan urea): 2,3001; 2,2990; 2,2987; 2,2985; 2,2987. Apakah perbedaannya nyata?

**Perkiraan.** Rerata kira-kira 2,3102 dan 2,2990; selisihnya 0,011 g. Sebaran di dalam setiap kelompok hanya beberapa persepuluh ribu gram, puluhan kali lebih kecil daripada selisihnya. Hampir pasti nyata.

**Penyelesaian.** Udara: $\bar{x}_1$ = 2,310 17, $s_1$ = 0,000 15, $N_1$ = 3. Kimia: $\bar{x}_2$ = 2,299 00, $s_2$ = 0,000 64, $N_2$ = 5.

Cek presisi dengan uji *F* (subbab 2.11): $F = 0{,}000\,6403^2/0{,}000\,1528^2 \approx 17{,}6$, lebih kecil daripada $F_\text{kritis}$ (95 %, dua sisi, ν = 4 dan 2) = 39,2. Hasil ini belum memastikan variansi sama. Karena taksiran variansinya jauh berbeda, periksa dahulu dengan Welch. Dari data asli diperoleh *t* = 37,27 dengan ν ≈ 4,71. Selisih reratanya nyata pada taraf 5 %.

Untuk membandingkan kedua cara hitung, lihat juga hasil di bawah asumsi variansi sama. Jika kedua simpangan baku digabung, kita memperoleh
$$s_\text{gab} = \sqrt{\frac{2 \times 0{,}000\,153^2 + 4 \times 0{,}000\,640^2}{6}} = 0{,}000\,53$$
$$t_\text{hitung} = \frac{2{,}310\,17 - 2{,}299\,00}{0{,}000\,53}\sqrt{\frac{3 \times 5}{3 + 5}} = 28{,}8$$
Untuk ν = 6, *t*_kritis (95 %) = 2,447, dan bahkan pada 99,9 % hanya 5,96. Perbedaannya **sangat nyata**.

**Memahami hasil.** Peluang selisih sebesar itu muncul hanya karena galat acak kurang dari satu per sejuta. Jadi nitrogen dari udara memang lebih berat. Karena semua nitrogen kimia, dari lima sumber berbeda, sepakat satu sama lain, kemungkinan besar yang "aneh" adalah nitrogen udara: ia mengandung sesuatu yang lebih berat daripada nitrogen. Sesuatu itu ternyata argon, sekitar 1 % volume udara. Perhatikan pula sebaran nitrogen kimia yang lebih besar daripada nitrogen udara; ini tidak mengherankan, karena nitrogen kimia dibuat dengan lima cara berbeda.
:::

![Gambar 2.12 Data nitrogen Rayleigh. Setiap titik adalah satu hasil penimbangan; garis pendek adalah rerata kelompok. Selisih antarkelompok (sekitar 11 mg) jauh lebih besar daripada sebaran di dalam setiap kelompok.](fig/rayleigh.png)

::: {.ilmuwan}
**Jejak ilmuwan · Lord Rayleigh dan William Ramsay, 1892–1894**

Ketika Rayleigh pertama kali melihat bahwa nitrogen dari udara sedikit lebih berat daripada nitrogen dari amonia, selisihnya hanya sekitar seperseribu. Dalam ceramahnya di Royal Institution, ia mengakui bahwa ia memandang perbedaan itu dengan kesal dan tidak sabar, dan bahkan menulis surat ke majalah *Nature* meminta saran para kimiawan. Penjelasan yang diusulkan beragam: barangkali nitrogen dari amonia sebagian terurai menjadi atom-atom yang lebih ringan.

Langkah Rayleigh berikutnya adalah pelajaran berpikir yang berharga. Naluri pertama, katanya, adalah menghilangkan perbedaan; tetapi yang seharusnya dilakukan adalah *memperbesarnya* supaya penyebabnya tampak. Pada cara amonia yang pertama, hanya sekitar sepertujuh nitrogennya berasal dari amonia, sisanya dari udara. Ia lalu mengganti udara dengan oksigen murni, sehingga seluruh nitrogen berasal dari amonia. Perbedaannya membesar kira-kira lima kali, menjadi setengah persen. Ia membuat nitrogen kimia dari beberapa sumber lain, dan semuanya sama ringannya. Ia menyimpan nitrogen kimia selama delapan bulan untuk menguji gagasan atom yang terurai: kerapatannya tidak berubah. Kemungkinan itu gugur.

William Ramsay kemudian mengusulkan kebalikannya: bukan nitrogen kimia yang terlalu ringan, melainkan nitrogen udara yang mengandung gas berat yang belum dikenal. Ia mengalirkan nitrogen udara berulang-ulang di atas magnesium panas yang mengikat nitrogen; volume gas menyusut, dan kerapatan sisanya naik. Penemuan argon diumumkan pada pertemuan British Association pada Agustus 1894. Sepuluh tahun kemudian, Rayleigh menerima Hadiah Nobel Fisika dan Ramsay Hadiah Nobel Kimia.

*Pelajaran untuk kita:* perbedaan kecil yang konsisten adalah informasi, bukan gangguan. Sebelum menganggap selisih sebagai "galat percobaan", uji dulu apakah ia lebih besar daripada yang dapat dijelaskan oleh galat acak. Bila ya, rancang percobaan yang memperbesarnya.
:::

::: {.awas}
**Awas · Dua selang yang beririsan**

Misalkan dua rerata independen 10,0 dan 11,7 masing-masing mempunyai galat baku 0,50. Anggap sebarannya normal dan galat bakunya diketahui. Selang 95 % masing-masing ialah 9,02–10,98 dan 10,72–12,68. Keduanya beririsan. Apakah selisih rerata masih mungkin berbeda nyata dari nol?

Yang perlu kamu ukur ialah **selisih** 1,70. Galat bakunya √(0,50² + 0,50²) = 0,707. Dengan faktor 1,96, selang 95 % untuk selisih itu ialah 0,31–3,09. Seluruhnya di atas nol. Jika galat baku ditaksir dari sampel kecil, gunakan distribusi *t* dan derajat kebebasan yang sesuai. Bila setiap sampel diukur oleh kedua laboratorium, periksa hubungan antarpasangan lebih dahulu.
:::

![Gambar 2.13 Dua rerata dan selisihnya. Bandingkan irisan berwarna di panel atas dengan letak nol di panel bawah. Ini data ilustrasi dari kotak Awas pada subbab 2.10.](fig/selang-beda.png)

### Data berpasangan

Sebuah laboratorium ingin tahu apakah metode titrasi vitamin C memberi hasil yang sama dengan metode kromatografi cair kinerja tinggi (KCKT). Ia menganalisis enam jus yang *berbeda*, masing-masing dengan kedua metode. Mengapa tidak memakai uji *t* dua rerata di atas? Karena kadar vitamin C keenam jus sangat berbeda, dari sekitar 30 sampai 62 mg/100 mL. Sebaran *antarjus* ini sangat besar dan akan menenggelamkan perbedaan *antarmetode* yang kecil. Kuncinya, setiap jus dianalisis dengan kedua metode: data tersusun **berpasangan**.

Untuk data berpasangan, hitung selisih $d_i$ setiap pasangan. Bila kedua metode sama, rerata selisih seharusnya nol. Jadi kita menguji apakah $\bar{d}$ berbeda dari nol, dengan uji *t* satu rerata:

$$t_\text{hitung} = \frac{|\bar{d}|}{s_d/\sqrt{N}} \qquad \text{(2.22)}$$

dengan $s_d$ simpangan baku selisih dan ν = *N* − 1 (*N* = banyaknya pasangan).

::: {.contoh}
**Contoh 2.19 · Titrasi lawan KCKT untuk vitamin C**

| Jus | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Titrasi DCPIP (mg/100 mL) | 52,4 | 38,1 | 61,7 | 45,0 | 29,8 | 55,3 |
| KCKT (mg/100 mL) | 51,6 | 37,8 | 60,4 | 44,6 | 29,9 | 54,1 |

Apakah kedua metode berbeda nyata pada 95 %?

**Perkiraan.** Titrasi lebih tinggi pada lima dari enam jus, rata-rata sekitar 0,6. Selisih-selisihnya tersebar sekitar ±0,5. Mungkin nyata, tetapi tipis.

**Penyelesaian.** Selisih (titrasi − KCKT): 0,8; 0,3; 1,3; 0,4; −0,1; 1,2. Rerata $\bar{d}$ = 0,65; $s_d$ = 0,55; *N* = 6.
$$t_\text{hitung} = \frac{0{,}65}{0{,}55/\sqrt{6}} = 2{,}91$$
*t*_kritis (95 %, ν = 5) = 2,571. Karena 2,91 > 2,571, **perbedaannya nyata**: titrasi memberi hasil rata-rata 0,65 mg/100 mL lebih tinggi.

**Memahami hasil.** Bandingkan bila data ini salah diperlakukan sebagai dua kelompok bebas: rerata titrasi 47,05 dan KCKT 46,40, tetapi simpangan baku masing-masing kelompok sekitar 11 karena kadar jusnya berbeda-beda; *t* yang diperoleh hanya sekitar 0,1, dan perbedaan yang nyata tidak terdeteksi sama sekali. Dari sisi kimia, hasil titrasi yang lebih tinggi masuk akal: 2,6-diklorofenolindofenol bukan pereaksi khas vitamin C; ia juga direduksi oleh zat pereduksi lain dalam jus (misalnya ion besi(II), sulfit dari pengawet, atau senyawa reduktor yang terbentuk ketika jus dipanaskan), sedangkan KCKT memisahkan asam askorbat dari zat-zat itu sebelum mengukurnya.
:::

::: {.kuis}
**Kuis cepat 2.10**

Dua analis menentukan kadar abu lima sampel tepung, setiap sampel dikerjakan oleh keduanya. Mengapa uji *t* berpasangan lebih tepat daripada uji *t* dua rerata? Sebutkan satu keadaan ketika uji dua rerata yang tepat.
:::

## 2.11 Membandingkan presisi: uji F

Kadang pertanyaannya bukan tentang rerata, melainkan tentang sebaran: apakah metode baru lebih presisi daripada metode lama? Apakah dua set data cukup mirip sebarannya untuk digabungkan? Untuk itu dibandingkan variansinya dengan **uji F**:

$$F = \frac{s_1^2}{s_2^2} \qquad \text{(2.23)}$$

Misalkan kita ingin menguji klaim bahwa alat baru lebih presisi. Kalau klaim itu benar, variansi alat baru lebih kecil. Maka rasio variansi lama terhadap variansi baru cenderung lebih besar dari satu. Untuk **uji satu sisi** ini, taruh variansi alat lama di atas sejak awal. Contohnya, jika *s* lama 0,12 dan *s* baru 0,31, rasio yang kita dapat hanya 0,15. Arah hasilnya berlawanan dengan klaim. Membalik rasio setelah melihat hasil justru dapat membuat kita mendukung klaim yang keliru.

Untuk **uji dua sisi**, pertanyaannya cukup apakah presisi berbeda. Kita boleh meletakkan variansi sampel yang lebih besar di atas dan memakai batas atas 97,5 % untuk taraf nyata total 5 %. Ikut pindahkan derajat kebebasan saat menukar posisi. Kolom Tabel F.3 mengikuti kelompok di atas dan barisnya mengikuti kelompok di bawah.

Kedua cara memerlukan kelompok pengukuran yang independen dan populasi yang dapat dimodelkan normal. Uji *F* peka terhadap pencilan dan penyimpangan dari kenormalan. Tidak terdeteksinya perbedaan variansi belum cukup untuk membenarkan penggabungan.

::: {.contoh}
**Contoh 2.20 · Apakah metode baru lebih presisi?**

Metode KCKT baru untuk suatu obat diuji dengan enam ulangan dan memberi *s* = 0,12 %. Metode titrasi lama memberi *s* = 0,31 % dari enam ulangan pada sampel yang sama. (a) Apakah metode baru lebih presisi? (b) Bagaimana bila pertanyaannya hanya "apakah presisinya berbeda?"

**Perkiraan.** Simpangan baku lama sekitar dua setengah kali yang baru. Karena uji memakai varians, rasio yang lebih besar terhadap yang lebih kecil akan berada di sekitar enam sampai tujuh.

**Penyelesaian.**
$$F = \frac{0{,}31^2}{0{,}12^2} = 6{,}67 \qquad \nu_1 = \nu_2 = 5$$

(a) Pertanyaan berarah: uji satu sisi. $F_\text{kritis}$ (95 %, satu sisi, 5 dan 5) = 5,05. Karena 6,67 > 5,05, **metode baru nyata lebih presisi**.

(b) Pertanyaan tanpa arah: uji dua sisi. $F_\text{kritis}$ (95 %, dua sisi) = 7,15. Karena 6,67 < 7,15, perbedaan presisi **tidak** nyata.

**Memahami hasil.** Data yang sama memberi kesimpulan berbeda bergantung pada pertanyaannya. Itu bukan kelemahan statistika; pertanyaan berarah memang memerlukan bukti lebih sedikit, karena kemungkinan arah yang lain sudah disingkirkan dari awal. Justru karena itu, arah harus ditetapkan sebelum data dilihat. Perhatikan juga bahwa simpangan baku yang berbeda hampir tiga kali belum tentu "nyata" berbeda dengan enam data: variansi dari sedikit data sangat tidak pasti.
:::

::: {.kuis}
**Kuis cepat 2.11**

Dua neraca diuji dengan menimbang anak timbangan yang sama sepuluh kali. Neraca A: *s* = 0,12 mg; neraca B: *s* = 0,08 mg. Apakah presisinya berbeda nyata pada 95 % (dua sisi)? Pakai $F_\text{kritis}$(9, 9) = 4,03.
:::

## 2.12 Data pencilan: uji Q dan uji Grubbs

Enam penentuan klorida memberi: 20,15; 20,22; 20,18; 20,61; 20,19; 20,24 %. Hasil 20,61 tampak jauh dari yang lain. Bila disertakan, reratanya 20,265 % dan simpangan bakunya 0,17 %; bila dibuang, 20,196 % dan 0,035 %. Satu angka mengubah simpangan baku hampir lima kali. Bolehkah ia dibuang?

Ini salah satu keputusan yang paling sering disalahgunakan di laboratorium. Membuang data karena "tidak cocok" dengan harapan kita adalah cara paling mudah untuk memalsukan hasil tanpa sadar. Sebaliknya, mempertahankan data yang jelas berasal dari galat kasar merusak rerata dan simpangan baku. Kita memerlukan aturan yang ditetapkan **sebelum** melihat data dan diterapkan dengan sama terhadap data yang "menguntungkan" maupun "merugikan".

**Langkah pertama selalu memeriksa catatan laboratorium.** Bila ada alasan kimia atau teknis yang tercatat (larutan tumpah, endapan yang tampak berwarna aneh, buret yang bocor), data itu dibuang karena alasan itu, tanpa memerlukan uji statistik. Uji statistik dipakai hanya bila tidak ada alasan yang diketahui.

### Uji Q (Dixon)

Uji *Q* membandingkan **celah** antara data yang dicurigai dan tetangga terdekatnya dengan **rentang** seluruh data:

$$Q = \frac{|x_\text{curiga} - x_\text{terdekat}|}{x_\text{terbesar} - x_\text{terkecil}} \qquad \text{(2.24)}$$

Bila *Q* > *Q*_kritis (Tabel 2.2), data itu boleh dibuang dengan tingkat kepercayaan yang dipilih. Uji *Q* sederhana dan cocok untuk 3–10 data, tetapi hanya untuk satu pencilan.

![Gambar 2.14 Uji *Q* untuk data klorida. Celah antara data yang dicurigai (20,61) dan tetangga terdekatnya (20,24) dibandingkan dengan rentang seluruh data (20,15 sampai 20,61).](fig/pencilan.png)

### Uji Grubbs

Uji Grubbs, yang dianjurkan oleh ISO 5725 untuk uji antarlaboratorium, membandingkan simpangan data yang dicurigai dari rerata dengan simpangan baku seluruh data (termasuk data yang dicurigai):

$$G = \frac{|x_\text{curiga} - \bar{x}|}{s} \qquad \text{(2.25)}$$

Bila *G* > *G*_kritis (Tabel 2.2), data itu dinyatakan pencilan. Uji Grubbs memakai semua data, bukan hanya tiga data seperti uji *Q*, sehingga untuk data yang lebih banyak ia lebih andal.

Tabel 2.2 Nilai kritis uji *Q* (Dixon) dan uji Grubbs *G*, tingkat kepercayaan 95 %, uji dua sisi. Nilai *Q* dari Rorabacher (1991), diperiksa ulang dengan simulasi; nilai *G* dihitung dari sebaran *t*. Tabel lengkap di Lampiran F.

| *N* | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|
| *Q*_kritis | 0,970 | 0,829 | 0,710 | 0,625 | 0,568 | 0,526 | 0,493 | 0,466 |
| *G*_kritis | 1,155 | 1,481 | 1,715 | 1,887 | 2,020 | 2,127 | 2,215 | 2,290 |

::: {.contoh}
**Contoh 2.21 · Haruskah 20,61 dibuang?**

Untuk data klorida di atas (20,15; 20,22; 20,18; 20,61; 20,19; 20,24 %), tidak ada catatan laboratorium yang menjelaskan hasil 20,61. Uji dengan uji *Q* dan uji Grubbs pada 95 %.

**Perkiraan.** Jarak 20,61 ke tetangga terdekatnya, 20,24, adalah 0,37, padahal kelima data lain hanya tersebar dalam 0,09. Celah sekitar empat kali sebaran data lainnya kemungkinan besar akan ditolak oleh kedua uji. Kita tetap perlu menghitung, karena dengan hanya enam data kebetulan semacam itu bisa saja terjadi.

**Penyelesaian.** Urutkan: 20,15; 20,18; 20,19; 20,22; 20,24; 20,61.

*Uji Q:*
$$Q = \frac{20{,}61 - 20{,}24}{20{,}61 - 20{,}15} = \frac{0{,}37}{0{,}46} = 0{,}80$$
*Q*_kritis (*N* = 6) = 0,625. Karena 0,80 > 0,625, data dibuang.

*Uji Grubbs:* dengan semua data, $\bar{x}$ = 20,265 dan *s* = 0,172.
$$G = \frac{|20{,}61 - 20{,}265|}{0{,}172} = 2{,}01$$
*G*_kritis (*N* = 6) = 1,887. Karena 2,01 > 1,887, data dibuang.

Setelah 20,61 dibuang: $\bar{x}$ = 20,196 %, *s* = 0,035 %, *N* = 5.

**Memahami hasil.** Kedua uji sepakat. Tetapi pencilan yang dibuang harus tetap **dicatat dan dilaporkan** ("satu hasil, 20,61 %, ditolak dengan uji Grubbs pada 95 %"), bukan dihapus diam-diam. Bila pencilan muncul berulang kali, itu tanda ada masalah dalam prosedur yang harus dicari, bukan dibuang terus-menerus.
:::

::: {.otak}
**Otak-atik: pencilan dalam tiga data**

Andaikan hanya tiga hasil yang ada: 20,15; 20,18; 20,61. Hasil terakhir tampak lebih "aneh" lagi. Namun $Q = (20{,}61 - 20{,}18)/(20{,}61 - 20{,}15) = 0{,}93$, lebih kecil daripada *Q*_kritis = 0,970 untuk *N* = 3. Data itu **tidak dapat** ditolak!

Mengapa? Dengan tiga data, kita tidak punya gambaran sebaran yang baik. Bisa saja 20,61 benar dan dua data lainnya kebetulan berdekatan. Statistika jujur mengatakan: data terlalu sedikit untuk memutuskan. Ada tiga jalan keluar yang lebih baik daripada membuang data dengan perasaan: (1) kerjakan ulangan tambahan, karena dengan lebih banyak data pencilan akan tampak jelas atau ternyata bukan pencilan; (2) laporkan **median** (nilai tengah, di sini 20,18), yang tidak terpengaruh oleh satu nilai ekstrem; (3) bila presisi metode sudah diketahui dari pengalaman panjang (σ), uji apakah simpangan 20,61 lebih dari 3σ dari dua data lainnya.
:::

::: {.awas}
**Awas: uji pencilan bukan izin membuang data yang tidak disukai**

- Jangan menerapkan uji pencilan berulang-ulang pada data yang sama: setelah satu data dibuang, data berikutnya selalu tampak "lebih menyimpang" terhadap simpangan baku yang mengecil.
- Uji *Q* dan Grubbs mengandaikan sebaran normal. Untuk sebaran yang condong (misalnya kadar renik yang dekat batas deteksi), data ekstrem bisa wajar.
- Bila pencilan tidak dibuang tetapi dicurigai, pertimbangkan median atau statistika tahan pencilan (*robust*), yang dipakai luas pada uji profisiensi.
:::

::: {.kuis}
**Kuis cepat 2.12**

Lima hasil penentuan kalsium (mg/L): 42,1; 42,5; 41,9; 42,3; 43,6. Uji data 43,6 dengan uji *Q* dan uji Grubbs pada 95 %.
:::

## 2.13 Melaporkan hasil analisis

Semua perhitungan di bab ini bermuara pada satu kalimat dalam laporan. Kalimat itu harus memberi pembaca semua yang ia perlukan untuk memakai hasilnya, dan tidak lebih. Laporan yang baik menjawab lima pertanyaan:

1. **Berapa nilai terbaiknya?** Biasanya rerata (atau median bila ada pencilan yang dipertahankan).
2. **Seberapa pasti?** Selang kepercayaan (dengan tingkat kepercayaannya) atau simpangan baku, dan banyaknya ulangan.
3. **Dalam satuan dan basis apa?** mg/L, % b/b basis kering, sebagai Fe atau sebagai Fe₂O₃.
4. **Dengan metode apa?** Supaya pembaca tahu galat sistematik apa yang mungkin ada.
5. **Apa yang dibuang atau dikoreksi?** Koreksi blangko, pencilan yang ditolak, faktor pengenceran.

### Berapa angka yang ditulis?

Aturan praktisnya: **ketidakpastian ditulis dengan satu atau dua angka penting, dan hasil dibulatkan pada desimal yang sama dengan ketidakpastiannya.** Dua angka penting untuk ketidakpastian dipakai bila angka pertamanya 1 atau 2 (karena membulatkan 0,14 menjadi 0,1 mengubahnya hampir 30 %); satu angka cukup bila angka pertamanya besar.

| Hasil kalkulator | Ditulis | Alasan |
|---|---|---|
| 48,15 ± 0,4866 | 48,2 ± 0,5 | ketidakpastian pada desimal pertama |
| 0,100 59 ± 0,000 151 | 0,1006 ± 0,0002 atau 0,100 59 ± 0,000 15 | angka pertama ketidakpastian 1: boleh dua angka |
| 7,860 ± 0,0151 | 7,860 ± 0,015 | dua angka penting |
| 35,094 ± 0,0559 | 35,09 ± 0,06 | |

Simpan semua angka selama perhitungan; pembulatan ini hanya untuk laporan akhir.

### Hasil di sekitar batas deteksi

Bila sinyal sampel tidak dapat dibedakan dari blangko, jangan melaporkan "0" atau "tidak ada". Laporkan "< BD" beserta nilai batas deteksinya (misalnya "Pb < 0,15 mg/L"), karena "tidak terdeteksi" selalu relatif terhadap kepekaan metode (subbab 1.6). Hasil di antara batas deteksi dan batas kuantitasi dapat dilaporkan dengan catatan bahwa ketidakpastiannya besar.

### Ketidakpastian yang diperluas

Laboratorium terakreditasi umumnya melaporkan **ketidakpastian yang diperluas** *U* = *k* × *u*_c, dengan *u*_c ketidakpastian baku gabungan dari anggaran ketidakpastian (subbab 2.6) dan *k* faktor cakupan, biasanya 2 (setara kira-kira tingkat kepercayaan 95 % untuk derajat kebebasan besar). Pernyataan seperti "Fe = 35,09 % ± 0,06 % (*k* = 2)" berarti ketidakpastian baku gabungannya 0,03 %. Pendekatan ini diatur dalam *Guide to the Expression of Uncertainty in Measurement* (GUM) dan pedoman EURACHEM/CITAC, dan dibahas lebih lanjut di buku *Statistika untuk Kimia*.

::: {.contoh}
**Contoh 2.22 · Dari data mentah ke laporan**

Empat pembakuan larutan NaOH dengan KHP memberi 0,1012; 0,1007; 0,1015; 0,1010 M. Catatan laboratorium tidak menunjukkan masalah. Susunlah laporan hasilnya.

**Perkiraan.** Keempat hasil berbeda paling banyak 0,0008 M, kurang dari 1 % dari 0,101 M, jadi tidak ada yang tampak menyimpang dan simpangan bakunya hanya beberapa persepuluh persen. Dengan empat data, nilai *t* untuk 95 % sekitar 3, sehingga selang kepercayaannya kira-kira satu setengah kali simpangan baku, sekitar ±0,0005 M.

**Penyelesaian.**

*Periksa pencilan:* urutan 0,1007; 0,1010; 0,1012; 0,1015. Data terjauh dari rerata (0,1015 atau 0,1007) mempunyai $Q = 0{,}0003/0{,}0008 = 0{,}38$, jauh di bawah 0,829. Tidak ada pencilan.

*Statistik:* $\bar{x}$ = 0,101 10 M; *s* = 0,000 34 M; RSD = 0,33 %.

*Selang kepercayaan 95 %:* *t* = 3,182 (ν = 3).
$$\frac{t\,s}{\sqrt{N}} = \frac{3{,}182 \times 0{,}000\,34}{2} = 0{,}000\,54\ \text{M}$$

*Laporan:* **Konsentrasi NaOH = 0,1011 ± 0,0005 M** (rerata ± selang kepercayaan 95 %, *N* = 4; dibakukan dengan KHP, titik akhir fenolftalein).

**Memahami hasil.** Bandingkan selang ini (±0,0005 M, atau 0,5 %) dengan anggaran ketidakpastian Contoh 2.9 (±0,0002 M, atau 0,15 %, untuk satu pembakuan). Sebaran nyata empat pembakuan lebih besar daripada yang diramalkan dari ketidakpastian buret dan neraca saja. Itu petunjuk berharga: ada sumber galat acak yang belum masuk anggaran, mungkin penilaian titik akhir fenolftalein yang pudar, atau CO₂ yang terserap selama titrasi. Membandingkan "galat yang diramalkan" dengan "galat yang teramati" adalah cara terbaik untuk menemukan sumber galat yang tersembunyi.
:::

::: {.strategi}
**Strategi: memilih uji statistik**

| Pertanyaan | Uji | Rumus |
|---|---|---|
| Apakah rerata saya sesuai dengan nilai acuan (bahan acuan, nilai label)? | *t* satu rerata | (2.19) |
| Apakah dua kelompok data (bebas) mempunyai rerata yang sama? | *t* Welch, atau *t* gabungan bila asumsi varians sama beralasan | (2.23), (2.21) |
| Apakah dua metode sama, diuji pada sampel-sampel yang berbeda kadarnya? | *t* berpasangan | (2.22) |
| Apakah dua metode atau alat sama presisinya? | *F* | (2.23) |
| Bolehkah satu data yang menyimpang dibuang? | catatan laboratorium dulu, lalu *Q* (*N* kecil) atau Grubbs | (2.24), (2.25) |
| Berapa ulangan yang perlu dikerjakan? | ukuran sampel dari selang kepercayaan | (2.18) |

Untuk setiap uji: tetapkan α dan arah (satu atau dua sisi) **sebelum** melihat data, dan ingat bahwa "tidak nyata" tidak sama dengan "terbukti sama".
:::

::: {.inti}
**Inti**

Uji statistik menjawab satu pertanyaan: apakah perbedaan yang teramati lebih besar daripada yang dapat ditimbulkan oleh galat acak? Bila ya, ada penyebab yang harus dicari dengan ilmu kimia. Laporan yang baik memuat nilai terbaik, ketidakpastian dengan tingkat kepercayaannya, banyaknya ulangan, satuan dan basis, metode, serta semua data yang dibuang atau dikoreksi.
:::

::: {.kuis}
**Kuis cepat 2.13**

Tulis ulang laporan berikut dengan benar: (a) "Kadar Fe = 35,094356 % ± 0,0559 %"; (b) "Pb = 0,00 mg/L" (batas deteksi metode 0,005 mg/L); (c) "Kadar air = 12,3 %" untuk sampel tepung yang dianalisis tiga kali dengan *s* = 0,4 %.
:::

## Menuju bab berikutnya

Kita kembali ke Rayleigh. Selisih 11 mg antara dua bola nitrogen bukan "galat percobaan", karena uji statistik menunjukkan bahwa selisih itu berkali-kali lebih besar daripada sebaran penimbangannya sendiri. Ketika galat acak sudah diukur dengan jujur, sisanya harus dijelaskan dengan kimia, dan penjelasan itu adalah unsur baru. Statistika tidak menemukan argon; statistika memberi Rayleigh keberanian untuk **tidak** membuang selisih yang kecil.

Bab ini memberi kita bahasa untuk ketidakpastian. Kita membedakan galat acak, sistematik, dan kasar; menulis angka dengan angka penting yang jujur; merambatkan ketidakpastian dari setiap pengukuran ke hasil akhir; menghitung rerata, simpangan baku, dan selang kepercayaan; serta memakai uji *t*, uji *F*, dan uji pencilan untuk mengambil keputusan.

Tetapi Rayleigh beruntung dalam satu hal: sampelnya adalah gas murni yang dapat ia buat sendiri, dan neracanya mengukur massa secara langsung. Kebanyakan analis tidak seberuntung itu. Sampel mereka diambil dari bahan yang besar dan tidak seragam, satu bongkah bijih atau satu sungai, dan alat mereka tidak mengukur kadar secara langsung, tetapi sinyal yang harus diterjemahkan menjadi kadar. Bab 3 membahas kedua sisi itu: **sampling**, yang sering menjadi sumber ketidakpastian terbesar, dan **kalibrasi**, yang menghubungkan sinyal dengan konsentrasi, beserta sistem jaminan mutu yang menjaga keduanya.
