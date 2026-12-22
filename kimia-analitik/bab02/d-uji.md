## 2.9 Uji hipotesis: membandingkan dengan nilai acuan (uji t)

### Logika uji hipotesis

Dalam Contoh 2.4, rerata kadar besi yang diperoleh mahasiswa sekitar 0,15 poin persentase di bawah nilai sertifikat. Sekarang kita memiliki kelima hasil pengukurannya. Dari data ini kita dapat memperkirakan seberapa jauh rerata lima pengukuran biasanya berubah ketika percobaan diulang. Jarak itulah yang akan kita gunakan untuk menilai selisih 0,15 poin tadi.

Mula-mula kita anggap bahwa pada kondisi pengujian ini rerata populasi sama dengan nilai acuan, yaitu 35,24 % Fe. Pernyataan yang akan kita uji ini disebut **hipotesis nol** (H₀). Kita ingin mengetahui seberapa sering hasil yang setidaknya sama ekstremnya dengan hasil pengamatan akan muncul jika H₀ benar dan asumsi model terpenuhi. Peluang tersebut disebut **nilai p**.

Sebelum mengamati data, kita tetapkan batas untuk menilai kekuatan bukti. Batas ini disebut **taraf signifikansi** atau **taraf nyata**, dilambangkan dengan $\alpha$. Pada taraf 0,05, kita menolak H₀ jika nilai *p* lebih kecil daripada 0,05. Nilai *p* dihitung dengan mengandaikan H₀ benar. Angka itu tidak menyatakan peluang bahwa H₀ benar.

Jika memakai tabel nilai kritis, kita dapat membuat keputusan yang sama melalui langkah berikut.

1. Rumuskan H₀ (tidak ada perbedaan) dan hipotesis alternatif H₁ (ada perbedaan).
2. Pilih α (biasanya 0,05).
3. Hitung **statistik uji** dari data (misalnya *t*).
4. Bandingkan dengan **nilai kritis** dari tabel untuk α dan derajat kebebasan yang sesuai.
5. Periksa apakah statistik uji masuk ke daerah penolakan yang telah ditentukan. Jika ya, tolak H₀. Jika tidak, nyatakan bahwa data belum memberi cukup bukti untuk menolak H₀.

Bayangkan dua percobaan menghasilkan selisih rerata yang sama terhadap acuan. Pada percobaan pertama hanya ada tiga ulangan yang sangat bervariasi. Pada percobaan kedua ada dua puluh ulangan yang berdekatan. Percobaan pertama mungkin belum mampu membedakan selisih itu dari variasi acak. Jika H₀ tidak ditolak, kita masih perlu melihat seberapa lebar selang kepercayaan sebelum menilai perbedaan apa saja yang masih sesuai dengan data.

### Uji t untuk satu rerata

Pada uji dua sisi, penyimpangan ke atas dan ke bawah sama-sama penting. Kita ukur jarak antara rerata pengamatan $\bar{x}$ dan nilai acuan $\mu$ dengan mengambil nilai mutlak selisihnya. Agar jarak dapat dinilai terhadap variasi pengukuran, kita bagi dengan galat baku rerata $s/\sqrt{N}$. Satuan kadar saling meniadakan. Hasilnya menyatakan berapa galat baku jarak rerata kita dari acuan.

Gunakan persamaan berikut untuk pengamatan independen dari populasi yang dapat dimodelkan normal, dengan simpangan baku populasi tidak diketahui dan ketidakpastian nilai acuan dapat diabaikan. Di sini $\mu$ menyatakan nilai rerata yang diajukan dalam H₀.

$$t_\text{hitung} = \frac{|\bar{x} - \mu|}{s/\sqrt{N}} \qquad \text{(2.19)}$$

Bandingkan hasilnya dengan nilai kritis *t* dua sisi untuk $\nu=N-1$. Bila nilai hitung lebih besar, jarak dari rerata ke acuan juga lebih besar daripada setengah lebar selang kepercayaan pada tingkat yang bersesuaian. Jadi, kita dapat memeriksa keputusan dengan melihat apakah nilai acuan berada di luar selang yang dihitung melalui persamaan (2.17).

::: {.contoh}
**Contoh 2.17 · Menguji hasil penentuan besi terhadap nilai sertifikat**

Nilai sertifikat bahan acuan bijih adalah 35,24 % Fe. Lima penentuan independen memberi kadar Fe berturut-turut 35,08 %, 35,12 %, 35,03 %, 35,15 %, dan 35,09 %. Uji kemungkinan bias dalam kedua arah pada taraf 5 %. Anggap ketidakpastian sertifikat dapat diabaikan dan model normal sesuai untuk data ini.

**Perkiraan.** Kelima hasil berkisar antara 35,03 dan 35,15 % Fe. Bahkan hasil tertinggi masih di bawah nilai sertifikat sebesar 35,24 % Fe. Kita punya alasan untuk menduga adanya bias negatif. Untuk menilai seberapa kuat dugaan itu, kita perlu membandingkan selisih rerata dari nilai sertifikat dengan galat baku rerata.

**Penyelesaian.** Kita menguji H₀ bahwa rerata populasi sama dengan 35,24 % Fe terhadap kemungkinan bahwa reratanya berbeda dari nilai itu. Simpan angka tambahan dari lima pengamatan, sehingga $\bar{x}=35{,}094$ % dan *s* ≈ 0,04506 poin persentase. Galat baku rerata sekitar 0,04506/√5 = 0,02015 poin. Selisih bertanda adalah 35,094 − 35,24 = −0,146 poin. Untuk membandingkan dengan nilai kritis dua sisi, gunakan besar selisih itu.
$$t_\text{hitung}=\frac{|35{,}094-35{,}24|}{0{,}04506/\sqrt{5}}\approx7{,}25.$$
Dengan empat derajat kebebasan, nilai kritis dua sisi pada taraf 5 % adalah 2,776. Jarak rerata kita dari acuan mencapai sekitar 7,25 galat baku. Karena jarak ini melampaui batas 2,776 galat baku, kita menolak H₀. Bahkan pada taraf 1 %, nilai kritisnya 4,604 dan keputusan tetap sama.

**Memahami hasil.** Selang kepercayaan 95 % untuk rerata adalah 35,094 ± 2,776 × 0,02015 poin, atau sekitar 35,038 % hingga 35,150 %. Seluruh selang berada di bawah 35,24 %. Jadi, ada bukti bahwa hasil pada bahan acuan ini cenderung terlalu rendah dalam kondisi yang diuji.

Uji ini belum menunjukkan tahap mana yang menyebabkan selisih. Kita dapat memeriksa apakah seluruh besi larut, apakah semuanya telah direduksi menjadi Fe²⁺, dan apakah konsentrasi permanganat masih sesuai dengan hasil pembakuan. Untuk menilai dampak praktisnya, bandingkan pula besar penyimpangan dengan toleransi yang diperlukan pengguna hasil.
:::

![Gambar 2.10 Uji dua sisi dengan empat derajat kebebasan. Daerah jingga di setiap ekor mencakup 2,5 % luas kurva di bawah H₀. Selisih bertanda pada Contoh 2.17 negatif, sehingga statistik bertanda berada di ekor kiri. Besarnya sekitar 7,2, jauh melampaui batas 2,776.](fig/uji-t.png)

### Uji satu sisi dan dua sisi

Pada Contoh 2.17, rerata yang terlalu rendah maupun terlalu tinggi sama-sama dapat menunjukkan bias terhadap nilai acuan 35,24. Karena penyimpangan ke kedua arah sama pentingnya, kita menggunakan **uji dua sisi**. Taraf nyata α = 0,05 dibagi rata sehingga setiap ekor sebaran memuat 2,5 %.

Ada kalanya hanya satu arah yang menjawab persoalan kita. Untuk menguji apakah kadar timbal melampaui batas, misalnya, yang mendukung dugaan itu adalah rerata yang cukup jauh di atas batas. Pada **uji satu sisi** ini seluruh 5 % berada di ekor kanan. Untuk ν = 4, nilai kritisnya menjadi 2,132, lebih kecil daripada 2,776 pada uji dua sisi. Arah pengujian harus ditetapkan **sebelum** melihat data. Jika kita selalu memilih sisi yang sesuai dengan hasil yang sudah terlihat, kita memberi diri sendiri dua kesempatan untuk menolak hipotesis nol pada taraf 5 %.

**Periksa tanda sebelum membandingkan.** Untuk uji satu sisi ke atas, gunakan $t=(\bar{x}-\mu_0)/(s/\sqrt{N})$ tanpa nilai mutlak. Bila rerata di bawah batas, *t* negatif dan tidak mendukung klaim bahwa batas dilampaui. Untuk uji ke bawah, bandingkan dengan nilai kritis negatif di ekor kiri.

### Dua jenis kesalahan keputusan

Pada contoh besi, kita dapat menyimpulkan ada penyimpangan padahal rerata populasi sebenarnya sama dengan acuan. Menolak H₀ yang benar disebut **galat jenis I**. Jika prosedur uji memenuhi asumsinya, taraf $\alpha$ mengendalikan peluang keputusan seperti ini. Sebaliknya, kita dapat gagal mendeteksi penyimpangan yang benar-benar ada. Tidak menolak H₀ ketika suatu alternatif tertentu benar disebut **galat jenis II**. Peluangnya, $\beta$, bergantung antara lain pada besar penyimpangan yang hendak dideteksi.

Dengan jumlah ulangan dan variasi tetap, memperkecil $\alpha$ mempersempit daerah penolakan. Kita lebih jarang menolak H₀ yang benar, tetapi suatu penyimpangan tertentu juga menjadi lebih sulit dideteksi. Peluang mendeteksi penyimpangan tersebut disebut **daya uji**, yaitu $1-\beta$. Menambah pengamatan independen atau memperkecil variasi dapat meningkatkan daya uji. Pada Gambar 2.11, perhatikan bahwa kedua peluang kesalahan dihitung dari kurva yang berbeda.

![Gambar 2.11 Galat jenis I dan II. Kurva kiri: sebaran rerata bila H₀ benar (tidak ada bias); kurva kanan: bila sebenarnya ada bias. Garis putus-putus adalah nilai kritis. Luas jingga (α) adalah peluang menolak H₀ yang benar; luas biru muda (β) adalah peluang tidak mendeteksi bias yang ada.](fig/galat-jenis.png)

::: {.kuis}
**Kuis cepat 2.9**

Sebuah bahan acuan bersertifikat 2,50 mg/kg Cd. Tiga ulangan memberi $\bar{x}$ = 2,58 dan *s* = 0,05 mg/kg. Apakah ada bias pada 95 %? Bila hasilnya sama tetapi dari enam ulangan, apakah kesimpulannya berubah?
:::

## 2.10 Membandingkan dua rerata dan data berpasangan

### Dua rerata dari dua kelompok data

Pada percobaan Rayleigh, tidak ada nilai sertifikat yang dapat dipakai sebagai pembanding. Kita mempunyai dua kelompok penimbangan gas, masing-masing dengan rerata dan simpangan bakunya sendiri. Jika kedua cara penyiapan menghasilkan gas dengan massa rata-rata yang sama pada kondisi pengukuran yang sama, selisih rerata populasinya nol. Itulah H₀ yang kita uji.

Kedua kelompok kita perlakukan sebagai kelompok independen. Dengan memakai aturan pengurangan dari subbab 2.6, galat baku selisih diperoleh dari akar jumlah kuadrat kedua galat baku rerata. Pilihan cara menaksir kedua galat baku ini bergantung pada pengetahuan kita tentang variansi tiap kelompok.

Jika kondisi pengukuran memberikan alasan untuk menganggap kedua populasi memiliki variansi yang sama, kita dapat memperkirakan variansi bersama dari seluruh pengamatan. Masing-masing variansi sampel diberi bobot sebanyak derajat kebebasannya. Mengambil akar dari rata-rata berbobot ini memberi simpangan baku gabungan seperti pada persamaan (2.14).

$$s_\text{gab} = \sqrt{\frac{(N_1 - 1)\,s_1^2 + (N_2 - 1)\,s_2^2}{N_1 + N_2 - 2}} \qquad \text{(2.20)}$$

Dengan simpangan baku bersama ini, galat baku selisih menjadi $s_\text{gab}\sqrt{1/N_1+1/N_2}$. Membagi besar selisih rerata dengan galat bakunya memberi bentuk berikut.

$$t_\text{hitung} = \frac{|\bar{x}_1 - \bar{x}_2|}{s_\text{gab}}\sqrt{\frac{N_1 N_2}{N_1 + N_2}} \qquad \text{(2.21)}$$

Untuk uji dua sisi, bandingkan hasilnya dengan nilai kritis *t* pada $\nu=N_1+N_2-2$. Dua derajat kebebasan digunakan untuk menghitung dua rerata. Faktor akar dalam persamaan (2.21) adalah kebalikan dari $\sqrt{1/N_1+1/N_2}$.

Jika tidak ada dasar yang kuat untuk menganggap kedua variansi sama, kita dapat memakai **uji t Welch**. Pertahankan taksiran variansi setiap rerata secara terpisah. Untuk mempersingkat penulisan, sebut keduanya $v_1=s_1^2/N_1$ dan $v_2=s_2^2/N_2$. Kedua nilai ini bersatuan kuadrat dari satuan pengukuran. Maka $\sqrt{v_1+v_2}$ mempunyai satuan yang sama dengan selisih rerata.

$$t_\text{Welch}=\frac{|\bar{x}_1-\bar{x}_2|}{\sqrt{v_1+v_2}}.$$

Karena kedua taksiran variansi dapat memiliki ketelitian berbeda, derajat kebebasan efektifnya perlu dihitung dari sumbangan masing-masing. Gunakan pendekatan Welch–Satterthwaite berikut.

$$\nu\approx\frac{(v_1+v_2)^2}{v_1^2/(N_1-1)+v_2^2/(N_2-1)}.$$

Derajat kebebasan ini dapat berupa pecahan. Gunakan nilai yang belum dibulatkan ketika menghitung peluang dengan perangkat lunak. Untuk sampel kecil, kedua cara uji ini mengandalkan model populasi yang mendekati normal. Tentukan pilihan uji berdasarkan rancangan dan sifat data. Uji *F* yang tidak menolak kesamaan variansi saja belum cukup untuk membenarkan penggabungan.

::: {.contoh}
**Contoh 2.18 · Membandingkan massa gas dari dua cara penyiapan**

Rayleigh melaporkan massa nitrogen (g) dalam bolanya pada keadaan baku. Nitrogen dari udara (oksigen diikat dengan tembaga panas, besi panas, dan besi(II) hidroksida): 2,3103; 2,3100; 2,3102. Nitrogen kimia (dari nitrogen monoksida, dinitrogen oksida, dua sediaan amonium nitrit, dan urea): 2,3001; 2,2990; 2,2987; 2,2985; 2,2987. Apakah perbedaannya nyata?

**Perkiraan.** Dari kedua kelompok penimbangan kita menaksir rerata sekitar 2,3102 g dan 2,2990 g. Selisihnya mendekati 0,011 g, sedangkan hasil penimbangan dalam tiap kelompok hanya menyebar beberapa persepuluh miligram di sekitar reratanya. Karena selisih antarrerata puluhan kali lebih besar daripada sebaran itu, kita menduga variasi acak penimbangan saja sulit menjelaskan perbedaan tersebut.

**Penyelesaian.** Kita gunakan penimbangan dari udara sebagai kelompok 1 dan penimbangan gas dari senyawa kimia sebagai kelompok 2. Untuk latihan ini kita perlakukan penimbangan sebagai pengamatan independen. Dengan persamaan (2.11) dan (2.12), kita memperoleh

| Asal gas | Banyak hasil | Rerata massa (g) | Simpangan baku (g) |
|---|---|---|---|
| Udara | 3 | 2,310167 | 0,0001528 |
| Senyawa kimia | 5 | 2,299000 | 0,0006403 |

Selisih rerata 0,011167 g setara dengan sekitar 11,17 mg. Variansi sampel kedua sekitar 17,6 kali variansi pertama. Pada uji *F* dua sisi dengan derajat kebebasan 4 dan 2, nilai kritis atas pada taraf 5 % sekitar 39,2. Dengan sedikit data, hasil itu masih memungkinkan perbedaan variansi yang cukup besar. Kita gunakan Welch sebagai perbandingan utama.

Dalam satuan mg, galat baku selisihnya sekitar $\sqrt{0{,}1528^2/3+0{,}6403^2/5}=0{,}300$ mg. Dari angka sebelum pembulatan kita memperoleh $t_\text{Welch}\approx37{,}27$ dan $\nu\approx4{,}71$. Bahkan jika kita memakai baris empat derajat kebebasan dengan nilai kritis dua sisi 2,776, selisih yang teramati jauh melampaui batas pada taraf 5 %.

Sebagai pembanding, kita dapat menghitung kembali statistik uji dengan asumsi variansi sama. Untuk itu kita gabungkan simpangan baku kedua kelompok. Semua massa pada dua persamaan berikut dinyatakan dalam gram.
$$s_\text{gab} = \sqrt{\frac{2 \times 0{,}000\,153^2 + 4 \times 0{,}000\,640^2}{6}} = 0{,}000\,53$$
$$t_\text{hitung}\approx\frac{2{,}310167-2{,}299000}{0{,}000530}\sqrt{\frac{3\times5}{3+5}}\approx28{,}8.$$
Dengan enam derajat kebebasan, nilai kritis dua sisi pada taraf 5 % sebesar 2,447. Kedua cara hitung memberi keputusan yang sama, meskipun nilai statistik ujinya berbeda.

**Memahami hasil.** Pada kedua model, selisih rerata sekitar 11 mg jauh lebih besar daripada variasi rerata yang diperkirakan dari data. Gas yang diperoleh dari udara secara konsisten lebih berat untuk volume dan kondisi yang dibandingkan. Perhatikan Gambar 2.12. Bahkan penimbangan terendah kelompok udara masih melebihi penimbangan tertinggi kelompok kedua.

Data ini memberi alasan untuk memeriksa komposisi kedua gas. Salah satu kemungkinan adalah ada komponen udara yang lebih berat dan tetap tertinggal setelah oksigen dipisahkan. Untuk mengenali komponen tersebut, Rayleigh dan Ramsay masih harus memisahkan dan memeriksa gasnya.
:::

![Gambar 2.12 Data nitrogen Rayleigh. Setiap titik adalah satu hasil penimbangan; garis pendek adalah rerata kelompok. Selisih antarkelompok (sekitar 11 mg) jauh lebih besar daripada sebaran di dalam setiap kelompok.](fig/rayleigh.png)

::: {.ilmuwan}
**Jejak ilmuwan · Lord Rayleigh dan William Ramsay, 1892–1894**

Ketika Rayleigh pertama kali melihat bahwa nitrogen dari udara sedikit lebih berat daripada nitrogen dari amonia, selisihnya hanya sekitar seperseribu. Dalam ceramahnya di Royal Institution, ia mengakui bahwa perbedaan itu membuatnya kesal dan tidak sabar. Ia bahkan menulis surat ke majalah *Nature* untuk meminta saran para kimiawan. Salah satu penjelasan yang diusulkan adalah bahwa sebagian nitrogen dari amonia terurai menjadi atom-atom yang lebih ringan.

Langkah Rayleigh berikutnya patut kita tiru. Naluri pertama, katanya, adalah menghilangkan perbedaan. Yang seharusnya dilakukan justru *memperbesarnya* supaya penyebabnya tampak. Pada cara amonia yang pertama, hanya sekitar sepertujuh nitrogen berasal dari amonia, sedangkan sisanya dari udara. Ia lalu mengganti udara dengan oksigen murni sehingga seluruh nitrogen berasal dari amonia. Perbedaannya membesar kira-kira lima kali, menjadi setengah persen. Nitrogen dari beberapa sumber kimia lain ternyata sama ringannya. Untuk menguji gagasan atom yang terurai, ia menyimpan nitrogen kimia selama delapan bulan. Kerapatannya tidak berubah, sehingga kemungkinan itu gugur.

William Ramsay kemudian memeriksa kemungkinan sebaliknya. Bagaimana jika nitrogen dari udaralah yang terlalu berat karena mengandung gas lain yang belum dikenal? Ia mengalirkan nitrogen udara berulang-ulang di atas magnesium panas yang mengikat nitrogen. Volume gas menyusut dan kerapatan sisanya naik. Penemuan argon diumumkan pada pertemuan British Association pada Agustus 1894. Sepuluh tahun kemudian, Rayleigh menerima Hadiah Nobel Fisika dan Ramsay Hadiah Nobel Kimia.

*Pelajaran untuk kita.* Sebelum menggabungkan hasil yang diperoleh melalui dua cara penyiapan, pertahankan keterangan asal tiap pengamatan. Jika delapan massa gas tadi langsung dirata-ratakan, pola yang memisahkan kedua kelompok akan sulit dikenali.
:::

::: {.awas}
**Awas · Dua selang yang beririsan**

Misalkan dua rerata independen 10,0 dan 11,7 masing-masing mempunyai galat baku 0,50. Anggap sebarannya normal dan galat bakunya diketahui. Selang 95 % masing-masing adalah 9,02–10,98 dan 10,72–12,68. Keduanya beririsan. Apakah selisih rerata masih mungkin berbeda nyata dari nol?

Yang perlu kamu ukur adalah **selisih** 1,70. Galat bakunya √(0,50² + 0,50²) = 0,707. Dengan faktor 1,96, selang 95 % untuk selisih itu adalah 0,31–3,09. Seluruhnya di atas nol. Jika galat baku ditaksir dari sampel kecil, gunakan distribusi *t* dan derajat kebebasan yang sesuai. Bila setiap sampel diukur oleh kedua laboratorium, pertahankan pasangan hasil dari sampel yang sama dan periksa selisihnya seperti pada pembahasan berikut.
:::

![Gambar 2.13 Dua rerata dan selisihnya. Bandingkan irisan berwarna di panel atas dengan letak nol di panel bawah. Ini data ilustrasi dari kotak Awas pada subbab 2.10.](fig/selang-beda.png)

### Data berpasangan

Sekarang kita ingin membandingkan dua cara menentukan vitamin C, yaitu titrasi dan kromatografi cair kinerja tinggi (KCKT). Laboratorium menerima enam jenis jus. Kadar vitamin C antarsampel berkisar dari sekitar 30 sampai 62 mg/100 mL. Jika kita langsung mengelompokkan seluruh hasil menurut metode, variasi antarsampel ikut memperlebar sebaran kedua kelompok.

Kita mempunyai informasi tambahan yang penting. Setiap jus diperiksa dengan kedua metode. Karena itu, hasil titrasi jus pertama memiliki pasangan yang jelas, yaitu hasil KCKT untuk jus pertama juga. Kita dapat menilai perbedaan metode pada jus yang sama sebelum beralih ke jus berikutnya.

Untuk setiap pasangan, hitung $d_i$ dengan urutan pengurangan yang sama. Jika tidak ada perbedaan rata-rata antarmetode, rerata populasi selisih sama dengan nol. Kita kini memiliki satu kelompok selisih dan dapat memakai uji satu rerata pada kelompok itu. Dengan $\bar{d}$ sebagai rerata selisih dan $s_d$ sebagai simpangan baku selisih, statistik dua sisinya adalah

$$t_\text{hitung} = \frac{|\bar{d}|}{s_d/\sqrt{N}} \qquad \text{(2.22)}$$

Di sini *N* menyatakan banyaknya pasangan, sehingga $\nu=N-1$. Tiap pasangan perlu independen dari pasangan lain. Untuk jumlah pasangan kecil, perhatikan apakah sebaran **selisih** dapat dimodelkan normal. Kedua pengamatan di dalam satu pasangan memang berkaitan.

::: {.contoh}
**Contoh 2.19 · Titrasi dan KCKT pada enam jus yang sama**

Seorang analis mengukur kadar vitamin C dalam enam jenis jus. Dari setiap jus ia mengambil dua bagian, satu untuk titrasi dengan zat warna DCPIP dan satu lagi untuk kromatografi cair kinerja tinggi (KCKT). Setiap kolom pada tabel memuat dua hasil untuk jus yang sama.

| Jus | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Titrasi DCPIP (mg/100 mL) | 52,4 | 38,1 | 61,7 | 45,0 | 29,8 | 55,3 |
| KCKT (mg/100 mL) | 51,6 | 37,8 | 60,4 | 44,6 | 29,9 | 54,1 |

Uji apakah rerata selisih kedua metode berbeda dari nol pada taraf 5 %. Gunakan selisih titrasi dikurangi KCKT dan nyatakan arti tanda selisihnya.

**Perkiraan.** Pada lima dari enam jus, titrasi memberi hasil lebih tinggi. Dari tabel, kita bisa memperkirakan selisih rata-ratanya sekitar 0,6 mg/100 mL. Untuk menilai seberapa kuat bukti perbedaan ini, kita perlu melihat juga seberapa besar variasi selisih antarjus.

**Penyelesaian.** Agar tanda selisih selalu mempunyai arti yang sama, untuk tiap jus kita kurangkan hasil KCKT dari hasil titrasi. Pada jus pertama kita memperoleh 52,4 − 51,6 = +0,8 mg/100 mL. Pada jus kelima, hasilnya 29,8 − 29,9 = −0,1 mg/100 mL. Selisih negatif ini menunjukkan bahwa titrasi memberi hasil lebih rendah untuk jus tersebut, sehingga akan mengurangi rerata selisih yang kita hitung.

Keenam selisih dalam mg/100 mL adalah +0,8, +0,3, +1,3, +0,4, −0,1, dan +1,2. Jumlahnya 3,9, sehingga reratanya 3,9/6 = 0,65 mg/100 mL. Simpangan baku keenam selisih sekitar 0,5468 mg/100 mL. Galat baku rerata selisih menjadi 0,5468/√6 ≈ 0,2232 mg/100 mL.
$$t_\text{hitung}=\frac{|0{,}65|}{0{,}5468/\sqrt{6}}\approx2{,}91.$$
Nilai kritis dua sisi untuk lima derajat kebebasan adalah 2,571. Karena 2,91 lebih besar, kita menolak H₀. Selang kepercayaan 95 % untuk rerata selisih adalah 0,65 ± 2,571 × 0,2232, atau sekitar **0,08 sampai 1,22 mg/100 mL**. Seluruh selang berada di atas nol.

**Memahami hasil.** Untuk keenam jus ini, titrasi memberi hasil rata-rata 0,65 mg/100 mL lebih tinggi daripada KCKT. Jika kita mengabaikan bahwa kedua hasil dalam setiap pasangan berasal dari jus yang sama, variasi kadar antarjus akan ikut terhitung dan mengaburkan selisih kecil tersebut.

Salah satu kemungkinan penjelasan adalah adanya zat pereduksi lain dalam jus yang ikut bereaksi dengan indikator 2,6-diklorofenolindofenol (DCPIP). KCKT dapat memisahkan beberapa zat itu dari asam askorbat. Untuk memastikan penyebab selisih dan menentukan metode mana yang lebih dekat dengan kadar sebenarnya, kita masih perlu memeriksa gangguan atau memakai bahan acuan yang sesuai.
:::

::: {.kuis}
**Kuis cepat 2.10**

Dua analis menentukan kadar abu lima sampel tepung, setiap sampel dikerjakan oleh keduanya. Mengapa uji *t* berpasangan lebih tepat daripada uji *t* dua rerata? Sebutkan satu keadaan ketika uji dua rerata yang tepat.
:::

## 2.11 Membandingkan presisi: uji F

Dua metode dapat menghasilkan rerata yang hampir sama, tetapi metode pertama mungkin memberi hasil yang jauh lebih rapat. Untuk membandingkan presisi, kita membandingkan variansi hasil pengulangan. Jika variansi populasi sama, kedua variansi sampel menaksir besaran yang sama. Rasionya diharapkan berada di sekitar satu, walaupun dapat menyimpang cukup jauh saat ulangan sedikit. Karena kedua variansi mempunyai satuan yang sama, rasionya tidak bersatuan. Rasio ini disebut statistik **F**.

$$F = \frac{s_1^2}{s_2^2} \qquad \text{(2.23)}$$

Misalkan kita ingin menguji klaim bahwa alat baru lebih presisi. Kalau klaim itu benar, variansi alat baru lebih kecil. Maka rasio variansi lama terhadap variansi baru cenderung lebih besar daripada satu. Untuk **uji satu sisi** ini, taruh variansi alat lama di atas sejak awal. Contohnya, jika *s* lama 0,12 dan *s* baru 0,31, rasio yang kita dapat hanya 0,15. Arah hasilnya berlawanan dengan klaim. Membalik rasio setelah melihat hasil justru dapat membuat kita mendukung klaim yang keliru.

Untuk **uji dua sisi**, pertanyaannya cukup apakah presisi berbeda. Kita boleh meletakkan variansi sampel yang lebih besar di atas dan memakai batas atas 97,5 % untuk taraf nyata total 5 %. Ikut pindahkan derajat kebebasan saat menukar posisi. Kolom Tabel F.3 mengikuti kelompok di atas dan barisnya mengikuti kelompok di bawah.

Kedua cara memerlukan kelompok pengukuran yang independen dan populasi yang dapat dimodelkan normal. Uji *F* peka terhadap pencilan dan penyimpangan dari kenormalan. Tidak terdeteksinya perbedaan variansi belum cukup untuk membenarkan penggabungan.

::: {.contoh}
**Contoh 2.20 · Apakah metode baru lebih presisi?**

Metode KCKT baru untuk suatu obat diuji dengan enam ulangan dan memberi *s* = 0,12 %. Metode titrasi lama memberi *s* = 0,31 % dari enam ulangan pada sampel yang sama. (a) Apakah metode baru lebih presisi? (b) Bagaimana bila pertanyaannya hanya "apakah presisinya berbeda?"

**Perkiraan.** Simpangan baku hasil titrasi lama sekitar dua setengah kali simpangan baku hasil KCKT. Uji *F* membandingkan variansi, sehingga kita perlu menguadratkan perbandingan simpangan baku tadi. Kita perkirakan variansi hasil titrasi sekitar enam sampai tujuh kali variansi hasil KCKT.

**Penyelesaian.** Kita anggap kedua rangkaian pengukuran dilakukan secara independen pada bahan homogen dan hasil tiap metode mengikuti sebaran normal. Untuk menguji dugaan bahwa metode baru lebih presisi, kita tempatkan variansi metode lama di pembilang. Jika simpangan baku metode baru lebih kecil, rasio ini akan lebih besar daripada satu. Setiap kelompok memiliki enam hasil, sehingga masing-masing menyumbang lima derajat kebebasan.
$$F = \frac{0{,}31^2}{0{,}12^2} = 6{,}67 \qquad \nu_1 = \nu_2 = 5$$

(a) Bila sejak awal kita ingin menguji peningkatan presisi, gunakan seluruh taraf 5 % di ekor atas. Nilai kritisnya 5,05. Rasio 6,67 melampaui batas itu, sehingga ada bukti yang mendukung peningkatan presisi metode baru.

(b) Bila sejak awal kita ingin mendeteksi perubahan presisi ke arah mana pun, masing-masing ekor mendapat 2,5 %. Batas atas kini menjadi 7,15. Rasio 6,67 belum cukup untuk menolak kesamaan variansi dengan uji dua sisi.

**Memahami hasil.** Rasio 6,67 terletak di antara 5,05 dan 7,15. Dalam uji dua sisi, sebagian peluang galat jenis I disisihkan untuk mendeteksi kemungkinan bahwa presisi metode baru justru lebih rendah. Akibatnya, peluang yang tersisa di ekor atas lebih kecil dan kita memerlukan rasio yang lebih besar untuk menyimpulkan bahwa presisi meningkat. Kedua bagian soal menggambarkan dua rancangan yang mungkin dipilih sebelum percobaan. Dalam satu penelitian, pertahankan arah uji yang sudah ditentukan sebelum hasil dibaca.
:::

::: {.kuis}
**Kuis cepat 2.11**

Dua neraca diuji dengan menimbang anak timbangan yang sama sepuluh kali. Neraca A: *s* = 0,12 mg; neraca B: *s* = 0,08 mg. Apakah presisinya berbeda nyata pada 95 % (dua sisi)? Pakai $F_\text{kritis}$(9, 9) = 4,03.
:::

## 2.12 Data pencilan: uji Q dan uji Grubbs

Dari enam penentuan klorida, lima hasil berada di antara 20,15 % dan 20,24 %. Hasil keenam mencapai 20,61 %. Jaraknya ke hasil terdekat jauh lebih besar daripada jarak antarnilai lain. Pengamatan yang letaknya jauh dari kelompok utama seperti ini kita sebut **dugaan pencilan**.

Mungkin ada masalah pada satu titrasi. Mungkin pula bagian sampel itu memang berbeda komposisinya. Menghapus nilai tertinggi akan menurunkan rerata dan memperkecil simpangan baku, sehingga keputusan tentang satu angka ini dapat mengubah kesan pembaca terhadap presisi metode.

**Periksa catatan laboratorium lebih dahulu.** Telusuri pembacaan buret, identitas sampel, urutan kerja, dan kejadian yang tercatat. Jika ada bukti bahwa hasil tidak sah, misalnya sebagian sampel tumpah sebelum analisis, dokumentasikan alasan pengecualiannya. Jika kesalahan hanya terjadi saat menyalin angka, perbaiki dari catatan asli. Jika belum ada penyebab yang jelas, uji statistik dapat membantu menilai seberapa jauh hasil itu menyimpang menurut model yang kita gunakan.

### Uji Q (Dixon)

Untuk satu nilai yang dicurigai di ujung deret, urutkan hasil dari kecil ke besar. Ukur jaraknya ke tetangga terdekat, lalu bandingkan dengan jarak dari nilai terkecil ke terbesar. Pada bentuk **uji Q Dixon** yang dipakai di sini, kedua jarak mempunyai satuan yang sama. Rasionya menunjukkan seberapa besar bagian rentang yang ditempati satu celah itu.

$$Q = \frac{|x_\text{curiga} - x_\text{terdekat}|}{x_\text{terbesar} - x_\text{terkecil}} \qquad \text{(2.24)}$$

Bandingkan *Q* dengan nilai kritis untuk ukuran sampel dan taraf yang dipilih. Nilai yang melampaui batas menandai ketidaksesuaian dengan model satu kelompok tanpa pencilan. Karena rumus hanya memakai titik ujung dan tetangga terdekat, hasilnya peka terhadap keberadaan lebih dari satu nilai ekstrem. Pakai tabel yang sesuai dengan bentuk statistik *Q* ini.

![Gambar 2.14 Uji *Q* untuk data klorida. Celah antara data yang dicurigai (20,61) dan tetangga terdekatnya (20,24) dibandingkan dengan rentang seluruh data (20,15 sampai 20,61).](fig/pencilan.png)

### Uji Grubbs

Uji **Grubbs** memakai seluruh pengamatan untuk menghitung rerata dan simpangan baku. Pada uji dua sisi untuk satu pencilan, pilih hasil yang jarak mutlaknya dari rerata paling besar. Bagi jarak itu dengan simpangan baku yang dihitung dari seluruh data, termasuk nilai yang sedang diuji.

$$G = \frac{|x_\text{curiga} - \bar{x}|}{s} \qquad \text{(2.25)}$$

Jika *G* melampaui nilai kritis, kita memperoleh bukti terhadap model normal tanpa pencilan. Dalam latihan ini, kedua uji kita bandingkan untuk mempelajari cara kerjanya. Dalam analisis rutin, tentukan uji utama dan aturan tindak lanjut sebelum melihat hasil. Mencoba berbagai uji lalu memilih yang memberi keputusan paling disukai akan mengubah risiko kesalahan.

Tabel 2.2 Nilai kritis uji *Q* (Dixon) dan uji Grubbs *G*, tingkat kepercayaan 95 %, uji dua sisi. Nilai *Q* dari Rorabacher (1991), diperiksa ulang dengan simulasi; nilai *G* dihitung dari sebaran *t*. Tabel lengkap di Lampiran F.

| *N* | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|
| *Q*_kritis | 0,970 | 0,829 | 0,710 | 0,625 | 0,568 | 0,526 | 0,493 | 0,466 |
| *G*_kritis | 1,155 | 1,481 | 1,715 | 1,887 | 2,020 | 2,127 | 2,215 | 2,290 |

::: {.contoh}
**Contoh 2.21 · Menilai hasil klorida 20,61 %**

Untuk data klorida di atas, yaitu 20,15; 20,22; 20,18; 20,61; 20,19; dan 20,24 %, tidak ada catatan laboratorium yang menjelaskan hasil 20,61 %. Ujilah hasil itu dengan uji *Q* dan uji Grubbs pada tingkat kepercayaan 95 %.

**Perkiraan.** Hasil 20,61 % dan tetangga terdekatnya, 20,24 %, terpisah sejauh 0,37 poin persentase, sedangkan kelima hasil lain hanya mencakup rentang 0,09 poin persentase. Celah sebesar kira-kira empat kali rentang kelima hasil itu membuat kita menduga bahwa kedua uji akan menandai hasil tertinggi sebagai pencilan.

**Penyelesaian.** Agar mudah mengenali kedua ujung rentang dan tetangga terdekat hasil yang kita curigai, kita urutkan dahulu keenam kadar dari yang terkecil hingga yang terbesar. Urutannya adalah 20,15, 20,18, 20,19, 20,22, 20,24, dan 20,61 %.

*Uji Q.* Kita ingin mengetahui berapa bagian dari seluruh rentang data yang ditempati oleh celah antara dua hasil tertinggi. Karena itu, kita bagi selisih kedua hasil tersebut dengan selisih antara hasil tertinggi dan terendah.
$$Q = \frac{20{,}61 - 20{,}24}{20{,}61 - 20{,}15} = \frac{0{,}37}{0{,}46} = 0{,}80$$
Pada *N* = 6, nilai kritis *Q* dalam Tabel 2.2 adalah 0,625. Celah 0,37 poin persentase mencakup sekitar 80 % rentang data. Karena 0,80 > 0,625, uji ini menandai 20,61 % sebagai pencilan.

*Uji Grubbs.* Sekarang kita ukur jarak hasil tertinggi dari rerata dalam satuan simpangan baku. Untuk menghitung keduanya, kita tetap menyertakan hasil yang sedang diuji. Dari keenam hasil kita peroleh $\bar{x}$ = 20,265 dan *s* = 0,172.
$$G = \frac{|20{,}61 - 20{,}265|}{0{,}172} = 2{,}01$$
Nilai kritis *G* untuk enam pengamatan adalah 1,887. Hasil 2,01 juga melampaui batas. Kedua perhitungan menggunakan data yang sama, jadi keduanya tidak memberikan dua bukti independen.

Untuk melihat pengaruh hasil itu, hitung kembali statistik dari lima nilai lain. Rerata turun dari 20,265 % menjadi 20,196 % dan *s* turun dari sekitar 0,172 menjadi 0,035 poin persentase.

**Memahami hasil.** Keputusan tentang 20,61 % sangat memengaruhi taksiran presisi. Jika protokol yang disepakati mengizinkan pengecualian berdasarkan uji ini, laporkan nilai yang disisihkan, alasan, uji, taraf, dan banyaknya hasil yang dipakai. Simpan pula perhitungan dengan seluruh data. Jika hasil sebesar ini muncul lagi pada bagian sampel lain, periksa kemungkinan bahwa bahan memang tidak homogen.
:::

::: {.otak}
**Otak-atik: pencilan dalam tiga data**

Andaikan hanya tiga hasil yang ada: 20,15; 20,18; 20,61. Celah antara dua hasil terbesar kini mencakup hampir seluruh rentang. Apakah itu sudah cukup untuk menandai hasil terakhir sebagai pencilan? Kita memperoleh $Q = (20{,}61 - 20{,}18)/(20{,}61 - 20{,}15) = 0{,}93$, lebih kecil daripada *Q*_kritis = 0,970 untuk *N* = 3. Dengan kriteria ini, kita **tidak dapat** menyisihkan hasil terakhir.

Pada tiga hasil saja, sulit membedakan dua kemungkinan. Hasil 20,61 mungkin menyimpang, tetapi dua hasil yang lain juga bisa kebetulan sangat berdekatan. Ulangan tambahan yang direncanakan dengan baik dapat memperlihatkan apakah hasil berikutnya mengelompok dekat dua angka pertama atau justru tersebar lebih lebar.

Sebagai ringkasan tambahan, kita dapat melaporkan **median**, yaitu nilai tengah setelah pengurutan. Di sini mediannya 20,18. Selama 20,61 tetap menjadi nilai terbesar, perubahan pada angka itu tidak mengubah median. Bila kita memiliki simpangan baku jangka panjang (σ) yang sesuai dengan kondisi percobaan, kita juga dapat memeriksa seberapa besar penyimpangan terhadap acuan independen. Jarak lebih dari 3σ dapat menjadi alasan untuk menyelidiki hasil itu lebih lanjut.
:::

::: {.awas}
**Awas: uji pencilan bukan izin membuang data yang tidak disukai**

- Hindari mengulangi uji satu pencilan setiap kali sebuah nilai disisihkan. Rerata dan simpangan baku berubah setelah penyisihan, dan pengujian berulang dapat meningkatkan peluang membuang hasil yang sah.
- Uji *Q* dan Grubbs mengandaikan sebaran normal. Untuk sebaran yang condong (misalnya kadar renik yang dekat batas deteksi), data ekstrem bisa wajar.
- Bila pencilan tidak dibuang tetapi dicurigai, pertimbangkan median atau statistika tahan pencilan (*robust*), yang dipakai luas pada uji profisiensi.
:::

::: {.kuis}
**Kuis cepat 2.12**

Lima hasil penentuan kalsium (mg/L): 42,1; 42,5; 41,9; 42,3; 43,6. Uji data 43,6 dengan uji *Q* dan uji Grubbs pada 95 %.
:::

## 2.13 Melaporkan hasil analisis

Bayangkan rekanmu hendak menggunakan konsentrasi NaOH yang kamu laporkan untuk menghitung kadar asam dalam cuka. Jika catatan hanya memuat “0,1011 ± 0,0005”, ia belum mengetahui satuan, dasar pengukuran, atau arti angka sesudah tanda ±. Laporan yang dapat dipakai kembali memuat lima keterangan berikut.

1. **Besaran dan nilai yang dilaporkan.** Sebutkan analit, identitas sampel, dan apakah hasil mewakili satu pengamatan atau rerata beberapa ulangan.
2. **Ukuran ketidakpastian.** Nyatakan apa yang diwakili angka setelah tanda ±. Untuk selang kepercayaan, cantumkan tingkat kepercayaan dan jumlah ulangan.
3. **Satuan dan dasar pelaporan.** Bedakan, misalnya, persen massa pada basis kering dari persen massa sebagaimana diterima, serta kadar sebagai Fe dari kadar sebagai Fe₂O₃.
4. **Metode pengukuran.** Sebutkan prinsip dan kondisi yang memengaruhi interpretasi hasil agar pembaca dapat menilai kesesuaian metode.
5. **Pengolahan data.** Catat koreksi blangko, faktor pengenceran, dan alasan setiap pengecualian data. Pertahankan hubungan antara hasil akhir dan catatan asli.

### Berapa angka yang ditulis?

Umumnya kita menyajikan ketidakpastian dengan satu atau dua angka penting. Setelah itu, bulatkan nilai hasil sampai tempat desimal yang sama. Jika angka penting pertama ketidakpastian 1 atau 2, mempertahankan dua angka sering menghindari perubahan relatif yang besar. Misalnya, mengubah 0,14 menjadi 0,1 akan memperkecil ketidakpastian yang tertulis hampir 30 %.

| Hasil kalkulator | Ditulis | Alasan |
|---|---|---|
| 48,15 ± 0,4866 | 48,2 ± 0,5 | ketidakpastian pada desimal pertama |
| 0,100 59 ± 0,000 151 | 0,1006 ± 0,0002 atau 0,100 59 ± 0,000 15 | angka pertama ketidakpastian 1: boleh dua angka |
| 7,860 ± 0,0151 | 7,860 ± 0,015 | dua angka penting |
| 35,094 ± 0,0559 | 35,09 ± 0,06 | |

Pada baris terakhir tabel, 0,0559 dibulatkan menjadi 0,06. Karena angka terakhir ketidakpastian berada di tempat perseratus, kita juga membulatkan 35,094 sampai tempat perseratus. Simpan angka sebelum pembulatan dalam catatan agar hasilnya masih dapat digunakan dalam perhitungan lanjutan.

### Hasil di sekitar batas deteksi

Jika sinyal sampel belum dapat dibedakan dari blangko, tuliskan, misalnya, “Pb tidak terdeteksi dengan batas deteksi 0,15 mg/L”. Pernyataan “Pb = 0 mg/L” melampaui informasi yang tersedia. Bila sinyal berada di atas batas deteksi tetapi di bawah batas kuantitasi, sebutkan bahwa analit terdeteksi dan cantumkan batas kuantitasinya, seperti pada Contoh 1.6. Ikuti ketentuan metode bila diperlukan pelaporan nilai perkiraan.

### Ketidakpastian yang diperluas

Pada Contoh 2.9 kita menggabungkan ketidakpastian beberapa masukan untuk memperoleh **ketidakpastian baku gabungan**, $u_\mathrm{c}$. Jika kita memerlukan interval cakupan yang lebih luas, kita dapat mengalikan besaran ini dengan **faktor cakupan** *k* untuk memperoleh **ketidakpastian diperluas**, $U=k u_\mathrm{c}$. Karena *k* tidak bersatuan, *U* memiliki satuan yang sama dengan hasil.

Misalnya, jika $u_\mathrm{c}$ sebesar 0,03 poin persentase dan *k* = 2, maka *U* = 0,06 poin persentase. Kita dapat menulis “Fe = (35,09 ± 0,06) % massa, ketidakpastian diperluas dengan *k* = 2”. Cakupan sekitar 95 % untuk *k* = 2 merupakan pendekatan ketika sebaran hasil mendekati normal dan derajat kebebasan efektif cukup besar. Bedakan interval ini dari selang kepercayaan rerata yang hanya dihitung dari pengulangan. Pedoman GUM dan EURACHEM/CITAC membahas penyusunan anggaran ketidakpastian lebih lanjut.

::: {.contoh}
**Contoh 2.22 · Dari data mentah ke laporan**

Empat pembakuan independen larutan NaOH dengan KHP dan indikator fenolftalein menghasilkan 0,1012 M, 0,1007 M, 0,1015 M, dan 0,1010 M. Catatan laboratorium tidak menunjukkan masalah. Susun laporan rerata konsentrasi dengan selang kepercayaan dua sisi 95 %.

**Perkiraan.** Keempat hasil berbeda paling banyak 0,0008 M, kurang dari 1 % dari konsentrasi sekitar 0,101 M. Kita perkirakan simpangan baku relatifnya hanya beberapa persepuluh persen. Dengan empat pembakuan independen, galat baku rerata sama dengan separuh simpangan baku satu pembakuan. Nilai kritis *t* untuk tingkat kepercayaan 95 % mendekati 3. Jadi, dari rerata kita perlu menjangkau sekitar satu setengah kali simpangan baku ke tiap sisi, atau kira-kira ±0,0005 M.

**Penyelesaian.**

Kita periksa lebih dahulu apakah ada hasil yang terpisah jauh dari kelompoknya. Setelah diurutkan, hasilnya 0,1007 M, 0,1010 M, 0,1012 M, dan 0,1015 M. Kedua celah terluar sama besar. Pemeriksaan dengan bentuk *Q* pada persamaan (2.24) memberi 0,0003/0,0008 ≈ 0,38. Nilai ini di bawah batas 0,829 pada Tabel 2.2. Kita pertahankan keempat hasil.

Jumlah keempat konsentrasi adalah 0,4044 M, sehingga reratanya 0,10110 M. Jumlah kuadrat simpangan dari rerata adalah 0,00000034 M². Setelah dibagi dengan tiga derajat kebebasan lalu diambil akarnya, kita memperoleh *s* ≈ 0,000337 M. RSD sekitar 0,33 %.

Simpangan baku tadi menggambarkan sebaran hasil satu per satu. Karena yang akan kita laporkan adalah rerata empat pembakuan independen, kita gunakan galat baku rerata sebesar 0,000337/√4 ≈ 0,000168 M. Pada tiga derajat kebebasan, nilai kritis *t* dua sisi untuk 95 % adalah 3,182. Setengah lebar selangnya adalah
$$3{,}182\times\frac{0{,}000337}{2}\ \text{M}\approx0{,}000536\ \text{M}.$$

*Laporan.* Pembakuan NaOH dengan KHP menggunakan indikator fenolftalein menghasilkan konsentrasi rata-rata **(0,1011 ± 0,0005) mol/L**. Angka setelah tanda ± menyatakan setengah lebar selang kepercayaan 95 % untuk rerata empat pembakuan independen. Seluruh hasil digunakan.

**Memahami hasil.** Jika ingin membandingkan variasi yang diamati dengan anggaran pada Contoh 2.9, perhatikan besaran yang dibandingkan. Simpangan baku satu pembakuan di sini sekitar 0,00034 M. Ketidakpastian baku dari model satu pembakuan di Contoh 2.9 sekitar 0,00015 M. Sementara itu, 0,0005 M dalam laporan adalah setengah lebar selang kepercayaan untuk **rerata empat pembakuan**.

Perbedaan antara dua angka pertama dapat mendorong kita memeriksa penilaian titik akhir, kondisi larutan, serta apakah semua sumber variasi sudah diperhitungkan. Empat pengamatan saja belum memastikan penyebabnya. Selain itu, ketidakpastian kemurnian dari satu bahan baku yang sama dapat memengaruhi semua pembakuan tanpa memperlebar sebaran hasil antarulangan.
:::

::: {.strategi}
**Strategi: memilih uji statistik**

| Pertanyaan | Uji | Rumus |
|---|---|---|
| Rerata pengukuran dibandingkan dengan satu acuan yang ketidakpastiannya dapat diabaikan | *t* satu sampel | (2.19) |
| Selisih rerata dua kelompok independen | *t* Welch jika variansi tidak diasumsikan sama, atau *t* gabungan jika kesamaan variansi beralasan | Subbab 2.10, bagian Welch atau (2.20)–(2.21) |
| Selisih dua metode pada tiap sampel yang sama | *t* berpasangan | (2.22) |
| Perbandingan variansi dua kelompok independen yang mendekati normal | *F* | (2.23) |
| Satu hasil ekstrem dalam kelompok kecil | Periksa catatan, lalu terapkan uji pencilan sesuai rencana | (2.24) atau (2.25) |
| Jumlah ulangan untuk mencapai sasaran setengah lebar selang jika σ diketahui | Perencanaan berdasarkan galat baku rerata | (2.18) |

Tetapkan α dan arah uji (satu atau dua sisi) **sebelum** melihat data. Jika perbedaan tidak signifikan, periksa selang kepercayaan untuk melihat seberapa besar perbedaan yang masih sesuai dengan hasil pengukuran.
:::

::: {.inti}
**Inti**

Pilih uji berdasarkan cara data dikumpulkan. Bila dua hasil berasal dari sampel yang sama, pertahankan pasangannya. Ketika menafsirkan hasil uji, laporkan juga besar selisih, arah, dan ketidakpastiannya agar pembaca dapat menilai apakah perbedaan tersebut penting untuk keputusan yang akan diambil.
:::

::: {.kuis}
**Kuis cepat 2.13**

Tulis ulang laporan berikut dengan benar: (a) "Kadar Fe = 35,094356 % ± 0,0559 %"; (b) "Pb = 0,00 mg/L" (batas deteksi metode 0,005 mg/L); (c) "Kadar air = 12,3 %" untuk sampel tepung yang dianalisis tiga kali dengan *s* = 0,4 %.
:::

## Menuju bab berikutnya

Pada awal bab, kita membandingkan dua hasil analisis bijih, 35,24 % dan 35,41 % Fe. Selisih 0,17 poin persentase itu baru dapat kita nilai setelah mengetahui asal kedua angka. Jika 35,24 % adalah nilai sertifikat dengan ketidakpastian yang dapat diabaikan, kita dapat membandingkan hasil ulangan terhadap satu acuan. Jika kedua angka itu rerata dari dua kelompok independen, kita memerlukan ukuran dan sebaran masing-masing kelompok. Jika dua analis mengukur beberapa bijih yang sama, kita perlu menyimpan pasangan hasil untuk setiap bijih.

Pada percobaan Rayleigh, keterangan tentang cara penyiapan gas memungkinkan kita melihat pola yang hilang jika semua hasil digabung. Pada percobaan jus, identitas setiap jus memungkinkan kita menghitung selisih antarmetode tanpa mencampurnya dengan variasi kadar antarjus. Keputusan tentang apa yang perlu dicatat sejak awal ternyata menentukan perbandingan apa yang dapat kita lakukan kemudian.

Masih ada satu hal yang tidak dapat dipastikan dengan mengulang analisis satu botol air berkali-kali. Kita dapat memperoleh rerata yang sangat teliti untuk isi botol itu, tetapi seberapa baik hasilnya mewakili seluruh sungai bergantung pada cara air diambil. Di Bab 3 kita akan menelusuri pemilihan sampel yang mewakili bahan asal, cara menghubungkan sinyal alat dengan kadar melalui kalibrasi, dan pemeriksaan mutu yang membantu kita menemukan penyimpangan.
