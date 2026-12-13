# Ringkasan Bab 3

| Gagasan | Isi pokok | Subbab |
|---|---|---|
| Rantai analisis | sampel → penyiapan → pengukuran → kalibrasi → hasil; rantai sekuat mata rantai terlemahnya | 3.1 |
| Variansi bertambah | $s_\text{o}^2 = s_\text{s}^2 + s_\text{m}^2$; sumber yang besar menentukan; bila $s_\text{m} < s_\text{s}/3$, analisis hampir tidak menambah ketidakpastian | 3.1 |
| Jumlah sampel | $n = t^2 s_\text{s}^2/e^2$, pilih *n* terkecil yang memenuhi syarat karena *t* bergantung pada *n* | 3.2 |
| Massa sampel | $mR^2 = K_\text{s}$ (Ingamells); $K_\text{s}$ turun sebanding pangkat tiga ukuran partikel; teori partikel $\sigma_\text{r} = \sqrt{(1-p)/(np)}$ | 3.2 |
| Rencana sampling | acak, sistematik, berlapis, tertuju; komposit untuk rata-rata, terpisah untuk keragaman; pengecilan (riffle, pemerempatan); pengawetan; rantai pengawasan | 3.3 |
| Penyiapan sampel | pelarutan asam, destruksi basah (terbuka, gelombang mikro tertutup), pengabuan kering, peleburan; waspadai kehilangan (penguapan, endapan) dan kontaminasi; nyatakan basis (kering udara, kering) | 3.4 |
| Standar | baku primer (murni, stabil, massa molar besar); CRM untuk akurasi dan ketertelusuran; blangko pereaksi, metode, lapangan | 3.5 |
| Kuadrat terkecil | $m = S_{xy}/S_{xx}$, $b = \bar{y} - m\bar{x}$, $s_y$, $s_m$, $s_b$; *r* tinggi bukan bukti linearitas, lihat residu | 3.6 |
| Ketidakpastian hasil | $s_x = (s_y/\lvert m\rvert)\sqrt{1/k + 1/n + (\bar{y}_\text{s} - \bar{y})^2/(m^2S_{xx})}$; terkecil di dekat titik tengah; jangan ekstrapolasi | 3.7 |
| Adisi standar | kalibrasi di dalam matriks sampel; titik potong sumbu *x* adalah $-b/m$. Kadar dalam labu adalah $b/m$; mengoreksi efek matriks sebanding, tidak mengoreksi gangguan aditif | 3.8 |
| Standar internal | rasio sinyal analit terhadap standar internal; $A_\text{X}/[\text{X}] = F\,A_\text{S}/[\text{S}]$; mengoreksi volume suntikan dan perubahan kondisi alat | 3.9 |
| Ciri kinerja | kepekaan = kemiringan; $c_\text{BD} = 3s_\text{bl}/m$; $c_\text{BK} = 10s_\text{bl}/m$; rentang linear dan dinamis; selektivitas | 3.10 |
| Validasi | selektivitas, linearitas, akurasi (CRM, metode pembanding, perolehan kembali), presisi, BD/BK, ketangguhan; Horwitz $\text{RSD}_R = 2^{1 - 0{,}5\log C}$ | 3.11 |
| Jaminan mutu | kartu kendali (±2σ peringatan, ±3σ tindakan, aturan pola); uji profisiensi $z = (x - X)/\sigma_\text{p}$; akreditasi ISO/IEC 17025 | 3.12 |

**Jawaban kuis cepat.** **3.1** $s_\text{s} = \sqrt{2{,}5^2 - 0{,}8^2} = 2{,}37\,\%$. Hampir seluruh sebaran berasal dari perbedaan antartablet. **3.2** (a) $R = \sqrt{40/0{,}50} = 8{,}9\,\%$. (b) Mulai dengan *z*: $(1{,}96 \times 10/5)^2 = 15{,}4$; uji syarat dengan *t* hingga terpenuhi: 18 sampel. **3.3** Kadmium dari kendaraan menumpuk di dekat jalan, jadi lahan tidak homogen. Pilih sampling berlapis: lapis dekat jalan (misalnya 0–20 m) dan lapis sisanya, masing-masing dengan titik acak atau kisi. Sampel boleh dikompositkan *di dalam* setiap lapis untuk mendapatkan rerata lapis, lalu rerata lahan dihitung dengan bobot luas lapis. Mengompositkan seluruh lahan menghapus informasi bahwa sisi utara mungkin melampaui batas. **3.4** (a) Destruksi basah HNO₃ dalam wadah tertutup pada suhu sedang; bahaya: raksa menguap bila pengabuan kering atau wadah terbuka. (b) Peleburan dengan Na₂CO₃ atau litium metaborat; HF tidak boleh karena silikon hilang sebagai SiF₄; bahaya: kontaminasi dari cawan dan garam fluks. (c) Gerus, larutkan dalam HCl atau HNO₃ panas, saring bahan pengisi yang tak larut; bahaya: besi oksida yang tidak larut sempurna, kontaminasi besi dari alat gerus baja. (d) HNO₃ (1+1); bahaya: percikan saat reaksi berbuih, dan timah (bila ada) membentuk endapan asam metastanat yang dapat menyerap sedikit tembaga. **3.5** Kontaminasi terjadi di luar laboratorium: pada botol, pengawet, udara lapangan, atau pengangkutan. Hasil sampel yang mendekati 0,3 µg/L tidak dapat dipercaya. Selidiki dengan blangko botol dan blangko pengawet terpisah, ganti botol atau asam yang tercemar, dan ulangi sampling. **3.6** $\bar{x}$ = 2,0, $\bar{y}$ = 4,0, $S_{xy}$ = 3,9, $S_{xx}$ = 2,0, sehingga *m* = 1,95 dan *b* = 0,10. **3.7** Suku 1/*n* dan suku ketiga, juga faktor $s_y/m$. Keduanya diperkecil dengan lebih banyak standar, rentang standar yang lebar, sinyal sampel yang dekat dengan $\bar{y}$ (encerkan atau pekatkan sampel), dan teknik yang menurunkan $s_y$. **3.8** Adisi standar hanya mengoreksi perubahan kemiringan, yaitu efek matriks yang sebanding dengan konsentrasi. Zat yang memberi sinyal sendiri menambah sinyal tetap ke semua titik, sehingga garis tergeser ke atas, titik potong dengan sumbu *x* bergeser makin jauh dari nol, dan hasilnya terlalu tinggi. Gangguan semacam ini harus diatasi dengan blangko matriks, koreksi latar, atau pemisahan. **3.9** Luas propanol hanya 1,90/2,00 dari yang seharusnya, sehingga rasio $A_\text{X}/A_\text{S}$ terlalu besar dengan faktor 2,00/1,90. Hasil +5,3 % terlalu tinggi. **3.10** A: $3 \times 0{,}010/0{,}50 = 0{,}060$; B: $3 \times 0{,}001/0{,}10 = 0{,}030$. B lebih rendah meskipun kepekaannya lima kali lebih kecil. **3.11** $(21{,}1 - 12{,}4)/10{,}0 \times 100 = 87\,\%$. Untuk 12 mg/kg (*C* = 1,2 × 10⁻⁵): $\text{RSD}_R = 2^{1 - 0{,}5\log C} = 11\,\%$. **3.12** Batas peringatan 24,2 dan 25,8. Dua dari tiga titik (25,9 dan 25,9) melampaui batas peringatan atas yang sama: tidak terkendali, meskipun tidak ada titik di luar batas tindakan (26,2).

# Pertanyaan

## Subbab 3.1: Sampel dan populasi; galat sampling

1. Mengapa analisis yang sangat teliti atas sampel yang tidak mewakili lebih berbahaya daripada analisis yang kurang teliti atas sampel yang mewakili?
2. Mengapa yang dijumlahkan adalah variansi, bukan simpangan baku? Apa akibatnya bagi sumber galat yang kecil?

## Subbab 3.2: Berapa banyak sampel dan berapa besar: teori sampling sederhana

3. Mengapa galat sampling menjadi kecil bila bahan berupa larutan, tetapi besar bila bahan berupa campuran butiran kasar?
4. Konstanta sampling $K_\text{s}$ suatu bahan tidak tetap bila bahan itu digiling. Mengapa? Ke arah mana ia berubah?
5. Mengapa unsur yang terkonsentrasi dalam sedikit butir (emas, intan, mineral pengotor) paling sulit disampling?

## Subbab 3.3: Rencana sampling dan penanganan sampel

6. Apa bahaya sampling sistematik bila bahan mempunyai pola berkala yang jaraknya sama dengan jarak titik sampling?
7. Sampel yang diambil "di tempat yang mudah dijangkau" (bagian atas tumpukan, tepi sungai) sering bias. Mengapa?
8. Mengapa sampel untuk analisis renik memerlukan wadah yang lebih teliti dipilih daripada sampel untuk analisis komponen utama?

## Subbab 3.4: Menyiapkan sampel: pelarutan, destruksi basah dan kering, peleburan

9. Mengapa penyiapan sampel sering menjadi langkah paling lama dan paling rawan galat dalam analisis?
10. Bagaimana kamu dapat memeriksa apakah suatu destruksi melarutkan analit secara sempurna?

## Subbab 3.5: Standar: baku primer, bahan acuan baku, blangko

11. Apa yang dimaksud ketertelusuran metrologis? Mengapa hasil dua laboratorium yang sama-sama tertelusur ke SI dapat dibandingkan?
12. Mengapa blangko lapangan dapat menunjukkan kontaminasi yang tidak terlihat oleh blangko metode?

## Subbab 3.6: Kalibrasi eksternal dan metode kuadrat terkecil

13. Apa yang "diminimumkan" oleh metode kuadrat terkecil, dan mengapa kuadrat, bukan nilai mutlak?
14. Kuartet Anscombe memberi garis dan *r* yang sama untuk empat himpunan data yang sangat berbeda. Pelajaran apa yang diambil untuk kalibrasi?

## Subbab 3.7: Ketidakpastian hasil dari kurva kalibrasi

15. Mengapa pita kepercayaan kurva kalibrasi paling sempit di titik $(\bar{x}, \bar{y})$ dan melebar ke kedua ujung?
16. Mengapa ketidakpastian relatif hasil kalibrasi besar sekali pada konsentrasi mendekati nol?

## Subbab 3.8: Adisi standar

17. Mengapa adisi standar disebut "kalibrasi di dalam sampel"? Apa yang dikorbankan dibandingkan kalibrasi eksternal?
18. Kapan kamu memilih adisi standar, dan kapan cukup kalibrasi eksternal dengan standar yang matriksnya dicocokkan?

## Subbab 3.9: Standar internal

19. Standar internal dan adisi standar sama-sama menambahkan zat ke sampel. Apa beda tujuan keduanya?
20. Mengapa isotop berat (misalnya analit yang ditandai ¹³C atau deuterium) merupakan standar internal hampir ideal untuk spektrometri massa?

## Subbab 3.10: Ciri kinerja metode: kepekaan, batas deteksi, batas kuantitasi, rentang linear, selektivitas

21. Mengapa batas deteksi ditentukan oleh derau blangko, bukan oleh derau sampel pada konsentrasi tinggi?
22. Hasil "tidak terdeteksi" tidak sama dengan "nol". Jelaskan.

## Subbab 3.11: Validasi metode dan uji perolehan kembali

23. Mengapa menurut persamaan Horwitz presisi antarlaboratorium makin buruk ketika kadar makin rendah?
24. Mengapa metode yang sudah divalidasi di laboratorium lain tetap perlu diverifikasi di laboratoriummu sendiri?

## Subbab 3.12: Jaminan mutu: kartu kendali dan uji banding antarlaboratorium

25. Mengapa kartu kendali memakai sampel kontrol yang sama setiap hari, bukan sampel rutin?
26. Laboratorium selalu mendapat skor *z* antara +1,2 dan +1,8 dalam lima putaran uji profisiensi. Semua "memuaskan". Perlukah ia khawatir?

# Soal

%%SOAL%%

# Jawaban

%%JAWABAN%%

# Pembahasan soal terpilih

**Soal {{jumlah}}.** (a) Mulai dengan *z* = 1,96: $n = (1{,}96 \times 8/5)^2 = 9{,}8$, dibulatkan 10. Untuk *n* = 10, ν = 9, *t* = 2,262: $n = (2{,}262 \times 1{,}6)^2 = 13{,}1$, menjadi 14. Untuk ν = 13, *t* = 2,160: *n* = 11,9, menjadi 12. Untuk ν = 11, *t* = 2,201: *n* = 12,4, menjadi 13. Untuk ν = 12, *t* = 2,179: *n* = 12,2, tetap 13. Jawabannya **13 sampel**. (b) Dengan *e* = 2,5 %: mulai dari 39,3; satu putaran dengan *t* = 2,02 memberi 41,8; jawabannya **42 sampel**.

*Cara berpikir:* jumlah sampel sebanding dengan $1/e^2$. Menginginkan selang dua kali lebih sempit menuntut sekitar empat kali lebih banyak sampel (13 → 42, lebih dari tiga kali karena *t* juga mengecil). Sebelum menuntut ketelitian tinggi, tanyakan dulu: keputusan apa yang bergantung pada hasil ini, dan selebar apa selang yang masih memungkinkan keputusan itu? Perhatikan juga bahwa iterasi dapat berayun (14, 12, 13) sebelum stabil; itu wajar, karena *n* hanya dapat berupa bilangan bulat.

**Soal {{zn}}.** Konsentrasi terkoreksi blangko $0{,}356 - 0{,}008 = 0{,}348$ mg/L. Massa seng dalam larutan: $0{,}348\ \text{mg/L} \times 0{,}050\,00\ \text{L} = 0{,}0174$ mg. Kadar berdasarkan berat kering udara:

$$\frac{0{,}0174\ \text{mg}}{0{,}7520 \times 10^{-3}\ \text{kg}} = 23{,}1\ \text{mg/kg}$$

Berat kering sampel $0{,}7520 \times (1 - 0{,}120) = 0{,}6618$ g, sehingga kadar berdasarkan berat kering $23{,}1/0{,}880 = 26{,}3$ mg/kg.

*Cara berpikir:* tiga hal sering terlupa dalam soal yang tampaknya hanya aritmetika. Pertama, blangko dikurangkan *sebelum* dikali faktor pengenceran, karena blangko melewati prosedur yang sama. Kedua, satuan harus dikawal sampai akhir: mg/L × L = mg, lalu dibagi kg. Ketiga, basis harus dinyatakan. Selisih 14 % antara kedua basis bukan galat; itu dua cara berbeda menyatakan hasil yang sama, dan laporan tanpa basis tidak dapat dibandingkan.

**Soal {{kalibrasi}}.** (a) $\bar{x}$ = 5,00, $\bar{y}$ = 0,376 67, $S_{xx}$ = 70,0. Kuadrat terkecil memberi *m* = 0,074 49 L/mg dan *b* = 0,0042. Residu: −0,0012; −0,0012; +0,0048; −0,0022; +0,0009; −0,0011. Dari residu, $s_y = \sqrt{\sum d_i^2/(n-2)} = 0{,}0029$; $s_m = s_y/\sqrt{S_{xx}} = 0{,}000\,34$; $s_b = 0{,}0021$; *r* = 0,999 96.

(b) Residu kecil (paling besar 1,7 $s_y$) dan tandanya tidak berpola: tidak ada tanda kelengkungan. (c) $t = b/s_b = 0{,}004238/0{,}002073 \approx 2{,}04$, lebih kecil daripada $t_{4} = 2{,}776$. Titik potong tidak berbeda nyata dari nol.

*Cara berpikir:* *r* yang sangat dekat 1 menyenangkan, tetapi residulah yang memberi informasi. Bandingkan dengan soal berikutnya: data melengkung masih memberi *r* = 0,9956, tetapi residunya berpola negatif–positif–negatif yang patut dicurigai sebagai kelengkungan. Titik potong yang tidak nol secara nyata juga tidak otomatis buruk; itu dapat berasal dari blangko pereaksi. Yang penting, titik potong itu dipakai (bukan dipaksakan nol), karena memaksakan garis melalui titik asal akan menggeser kemiringan.

**Soal {{pita}}.** (a) $x = (0{,}380 - 0{,}0042)/0{,}074\,49 = 5{,}04$ mg/L. Dengan persamaan (3.10), *k* = 2, *n* = 6:

$$s_x = \frac{0{,}002\,86}{0{,}074\,49}\sqrt{\frac{1}{2} + \frac{1}{6} + \frac{(0{,}380 - 0{,}3767)^2}{0{,}074\,49^2 \times 70{,}0}} = 0{,}0384 \times 0{,}817 = 0{,}031\ \text{mg/L}$$

Dengan $t_4$ = 2,776: 5,04 ± 0,09 mg/L. (b) Dengan *k* = 4, akar menjadi 0,646: $s_x$ = 0,025, selang ±0,07. (c) Untuk *A* = 0,050: *x* = 0,61 mg/L, suku ketiga 0,275, $s_x$ = 0,037, selang ±0,10 mg/L (17 % relatif). Untuk *A* = 0,700: *x* = 9,34 mg/L, $s_x$ = 0,037, selang ±0,10 mg/L (1,1 % relatif).

*Cara berpikir:* tulis setiap suku di bawah akar dan lihat mana yang besar. Untuk sampel di dekat titik tengah, suku 1/*k* mendominasi, sehingga menambah ulangan sampel paling bermanfaat. Untuk sampel di ujung, suku ketiga ikut besar, dan cara terbaik adalah memindahkan sampel ke tengah dengan mengencerkan atau memekatkan. Ketidakpastian absolut di kedua ujung hampir sama, tetapi ketidakpastian relatif pada konsentrasi rendah jauh lebih besar: itulah sebabnya ada batas kuantitasi.

**Soal {{adisi}}.** (a) Konsentrasi Pb tambahan dalam labu: $V_\text{std} \times 50{,}0/10{,}00$ = 0; 2,50; 5,00; 7,50; 10,00 µg/L. Kuadrat terkecil: *m* = 0,1988 µA·L/µg, *b* = 0,820 µA, $s_y$ = 0,012 µA. Dengan persamaan (3.11), $x_\text{labu} = 0{,}820/0{,}1988 = 4{,}125$ µg/L. Sampel diencerkan dua kali (5,00 → 10,00 mL), sehingga kadar sampel **8,25 µg/L**.

Dengan persamaan (3.12), *n* = 5, $\bar{y}$ = 1,814, $S_{xx}$ = 62,5:

$$s_{x_\text{E}} = \frac{0{,}0120}{0{,}1988}\sqrt{\frac{1}{5} + \frac{1{,}814^2}{0{,}1988^2 \times 62{,}5}} = 0{,}0602 \times 1{,}238 = 0{,}075\ \mu\text{g/L}$$

Dalam sampel asli 0,149 µg/L; dengan $t_3$ = 3,182: ±0,47 µg/L. Hasil: Pb = 8,2 ± 0,5 µg/L.

(b) Dengan persamaan (3.13), $[\text{X}]_\text{f} = 0{,}82 \times 5{,}00/(1{,}83 - 0{,}82) = 4{,}06$ µg/L, sehingga sampel 8,1 µg/L.

*Cara berpikir:* adisi tunggal memberi angka yang dekat, tetapi tidak memberi cara memeriksa apakah hubungan sinyal–konsentrasi lurus, dan tidak memberi ketidakpastian dari data itu sendiri. Lima titik yang segaris (residu terbesar sekitar 0,016 µA) mendukung anggapan kelinearan di dalam matriks sampel. Perhatikan pula bahwa faktor 1,238 hasil pengakaran lebih besar daripada nilai yang biasa pada kalibrasi eksternal: titik nol sinyal berada jauh di luar data, dan ekstrapolasi selalu dibayar dengan ketidakpastian.

**Soal {{internal}}.** Dari campuran standar dengan persamaan (3.14):

$$F = \frac{A_\text{X}/[\text{X}]}{A_\text{S}/[\text{S}]} = \frac{12\,450/0{,}500}{10\,870/0{,}400} = 0{,}9163$$

Dalam larutan sampel: $[\text{X}] = \dfrac{A_\text{X}}{A_\text{S}} \cdot \dfrac{[\text{S}]}{F} = \dfrac{8720}{11\,230} \times \dfrac{0{,}400}{0{,}9163} = 0{,}339$ mg/mL. Sampel diencerkan 5 kali (5,00 → 25,00 mL), sehingga kadar metanol dalam sampel 1,69 mg/mL.

*Cara berpikir:* luas puncak mutlak tidak dipakai sama sekali, hanya rasionya. Karena itu galat yang mengenai kedua zat dengan faktor yang sama (volume suntikan, penguapan pelarut, perubahan kepekaan detektor) saling meniadakan. Galat yang *tidak* ditiadakan adalah galat dalam [S] sendiri: bila standar internal ditambahkan dengan pipet yang salah, kadar hitung berubah menurut rasio kadar standar yang diasumsikan terhadap yang sebenarnya (lihat Kuis cepat 3.9). Pipet standar internal adalah langkah yang harus paling teliti.

**Soal {{lod}}.** (a) Ambang keputusan: $0{,}012 + 1{,}645 \times 0{,}0021 = 0{,}0155$. Sinyal batas deteksi: $y_\text{BD} = 0{,}012 + 3 \times 0{,}0021 = 0{,}0183$. Batas deteksi $3 \times 0{,}0021/0{,}0748 = 0{,}084$ mg/L; batas kuantitasi $10 \times 0{,}0021/0{,}0748 = 0{,}28$ mg/L.

(b) Sinyal 0,026 melampaui ambang keputusan dan juga $y_\text{BD}$, jadi analit **terdeteksi**. Konsentrasinya $(0{,}026 - 0{,}012)/0{,}0748 = 0{,}19$ mg/L, di antara batas deteksi dan batas kuantitasi. Simpangan baku konsentrasi di dekat blangko sekitar $0{,}0021/0{,}0748 = 0{,}028$ mg/L, atau 15 % relatif pada 0,19 mg/L, lebih besar daripada 10 % yang menjadi dasar batas kuantitasi. Laporan yang jujur: "terdeteksi, di bawah batas kuantitasi (< 0,28 mg/L)", atau angka 0,19 mg/L dengan keterangan "perkiraan, di bawah BK".

*Cara berpikir:* ada tiga pertanyaan berbeda dengan tiga ambang berbeda. "Apakah ada sinyal?" dijawab ambang keputusan. "Konsentrasi berapa yang hampir pasti tertangkap?" dijawab batas deteksi. "Konsentrasi berapa yang dapat diberi angka dengan teliti?" dijawab batas kuantitasi. Mencampuradukkan ketiganya menimbulkan laporan yang menyesatkan, baik "nol" untuk analit yang sebenarnya ada maupun angka dua desimal untuk sinyal yang hampir tenggelam dalam derau.

**Soal {{kendali}}.** (a) Batas peringatan $50{,}0 \pm 2 \times 0{,}6$ = 48,8 dan 51,2; batas tindakan $50{,}0 \pm 3 \times 0{,}6$ = 48,2 dan 51,8.

(b) (i) 51,3 dan 51,4 berada di atas batas peringatan atas, dua dari tiga titik berturut-turut: **tidak terkendali**. Untuk tiga titik independen dengan distribusi normal, peluang sedikitnya dua titik di atas +2σ sekitar 0,00153. Bila aturan juga memeriksa sisi bawah, peluangnya sekitar 0,00306 per kelompok tiga titik. (ii) Tidak ada titik di luar batas peringatan, tetapi 49,1 → 50,8 naik terus selama tujuh titik, melewati aturan enam titik naik berturut-turut: **tidak terkendali**, ada pergeseran yang terus bertambah. (iii) 51,7 berada di zona peringatan, tetapi titik berikutnya kembali normal: **terkendali**; peluang satu titik di antara 2σ dan 3σ dari pusat, dihitung untuk kedua sisi, sekitar 4,28 %. (iv) 48,1 di bawah batas tindakan: **tidak terkendali**, hentikan analisis rutin.

*Cara berpikir:* setiap aturan adalah pernyataan peluang. Satu titik melampaui ±3σ dengan peluang sekitar 0,27 % pada model normal. Enam titik independen dari sebaran kontinu yang sama mempunyai 6! urutan yang sama mungkin. Dua urutan, terus naik atau terus turun, memicu alarm dengan peluang 2/720 atau 0,28 %. Tiap aturan memiliki peluang sendiri. Alarm perlu ditelusuri untuk mencari penyebabnya. Aturan pola (ii) paling berharga: ia menangkap kerusakan pelan, misalnya larutan baku yang menguap atau lampu yang melemah, sebelum satu pun titik melewati batas.

# Bacaan lanjut

- D. C. Harris dan C. A. Lucy, *Quantitative Chemical Analysis*, ed. 10 (Macmillan, 2020), Bab 4–5 dan 28: kuadrat terkecil, kalibrasi, jaminan mutu, adisi standar, standar internal, sampling dan penyiapan sampel.
- D. A. Skoog, D. M. West, F. J. Holler, dan S. R. Crouch, *Fundamentals of Analytical Chemistry*, ed. 10 (Cengage, 2022), Bab 8: sampling, standardisasi, dan kalibrasi.
- D. Harvey, *Analytical Chemistry 2.1* (LibreTexts, 2020), Bab 5 (standardisasi), Bab 7 (sampling), Bab 14 (mengembangkan metode standar); gratis di chem.libretexts.org.
- J. N. Miller dan J. C. Miller, *Statistics and Chemometrics for Analytical Chemistry*, ed. 7 (Pearson, 2018), Bab 4–5: kontrol mutu dan kalibrasi.
- EURACHEM, *The Fitness for Purpose of Analytical Methods*, ed. 2 (2014): pedoman validasi metode; gratis di eurachem.org.
- C. O. Ingamells dan P. Switzer, "A proposed sampling constant for use in geochemical analysis", *Talanta* 20 (1973) 547–568: asal persamaan $mR^2 = K_\text{s}$.
- W. Horwitz, "Evaluation of analytical methods used for regulation of foods and drugs", *Analytical Chemistry* 54 (1982) 67A–76A: "terompet Horwitz".
- F. J. Anscombe, "Graphs in statistical analysis", *The American Statistician* 27 (1973) 17–21: empat himpunan data dengan garis regresi yang sama.
- W. A. Shewhart, *Economic Control of Quality of Manufactured Product* (Van Nostrand, 1931): buku asal kartu kendali.
