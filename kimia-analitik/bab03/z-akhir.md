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

## Subbab 3.1: Sampel dan populasi; galat sampling

Data: nilai kritis *t* dari Tabel 2.1 dan Lampiran F; massa atom dari Lampiran A. Kecuali disebut lain, tingkat kepercayaan 95 %. Soal bertanda **[P]** dibahas di akhir bab.

**1.** Jelaskan dengan contoh beras di gudang: apa yang dimaksud populasi, sampel bruto, sampel laboratorium, dan porsi uji?

**2.** Sepuluh sampel pupuk dari satu kiriman, masing-masing dianalisis sekali, memberi simpangan baku relatif 8,2 % untuk kadar kaliumnya. Pengulangan seluruh tahap analisis pada bahan homogen sebanding memberi 1,5 %. Anggap variasi analisis dan sampling independen. Hitung simpangan baku relatif sampling. Apa yang harus diperbaiki lebih dulu?

**3.** Setiap sampel tanah dianalisis tiga kali dan reratanya dipakai. Simpangan baku relatif satu analisis 0,9 %, sedangkan simpangan baku relatif rerata-rerata itu antarsampel 3,1 %. Hitung simpangan baku relatif sampling.

**4.** Simpangan baku sampling suatu bahan 3,5 %. Target simpangan baku keseluruhan 4,0 %. Berapa simpangan baku analisis paling besar yang masih diizinkan?

**5.** Bila $s_\text{s}$ = 6 %, berapa persen $s_\text{o}$ naik akibat analisis dengan $s_\text{m}$ = 2 %? Dan dengan $s_\text{m}$ = 0,5 %? Simpulkan aturan praktisnya.

**6.** Mengapa galat sampling tidak dapat dikurangi dengan mengganti alat ukur di laboratorium dengan alat yang lebih teliti?

## Subbab 3.2: Berapa banyak sampel dan berapa besar: teori sampling sederhana

**7.** [P] Kadar protein dalam gabah dari sebuah silo mempunyai simpangan baku relatif sampling 8 % (dari pengalaman sebelumnya); galat analisis dapat diabaikan. (a) Berapa sampel yang harus diambil agar rerata berada dalam ±5 % dari rerata populasi (95 %)? (b) Berapa bila targetnya ±2,5 %? (c) Mengapa perhitungan harus diulang beberapa kali?

**8.** Pada soal sebelumnya, berapa sampel diperlukan untuk $s_\text{s}$ = 4 % dan target ±2 % pada 95 % dan pada 99 %?

**9.** Porsi 0,50 g bahan memberi simpangan baku relatif sampling 6,0 %. (a) Hitung $K_\text{s}$. (b) Berapa *R* untuk porsi 4,0 g? (c) Berapa massa porsi untuk *R* = 1 %? (d) Berapa *R* untuk porsi 0,10 g?

**10.** Bahan dengan $K_\text{s}$ = 25 g digiling dari ukuran partikel 1 mm menjadi 0,25 mm. Bila $K_\text{s}$ sebanding dengan pangkat tiga diameter partikel, berapa $K_\text{s}$ baru dan berapa massa untuk *R* = 1 %?

**11.** Suatu bijih mengandung 5 % (dalam jumlah partikel) butir mineral berharga. Anggap semua partikel bulat, berdiameter 75 µm, dan bermassa jenis 3,0 g/cm³. Berapa partikel dan berapa gram sampel diperlukan agar simpangan baku relatif sampling 0,5 %?

**12.** Butir emas merupakan 1 dari 10 000 partikel dalam suatu bijih. (a) Berapa partikel diperlukan untuk simpangan baku relatif 5 %? (b) Berapa gram bila partikel bulat berdiameter 0,10 mm dan bermassa jenis efektif sama, 2,7 g/cm³? Anggap partikel pembawa emas mempunyai sifat fisik rata-rata bijih. (c) Berapa gram bila bijih digiling hingga 0,05 mm dengan fraksi jumlah partikel pembawa emas tetap?

**13.** Jelaskan mengapa analisis emas dalam bijih memerlukan porsi uji jauh lebih besar daripada analisis besi dalam bijih yang sama kehalusannya.

## Subbab 3.3: Rencana sampling dan penanganan sampel

**14.** Pilih rancangan sampling (acak, sistematik, berlapis, atau tertuju) dan beri alasan: (a) kadar rata-rata nitrat air sumur di satu desa; (b) sumber kebocoran minyak di sebuah pantai; (c) kadar timbal di sepanjang 2 km tepi jalan raya; (d) kadar air biji kopi dalam gudang yang berisi kopi dari tiga pemasok.

**15.** Sampel bruto 32 kg harus diperkecil menjadi sekitar 1 kg. Berapa kali pembagian dengan pembagi riffle diperlukan? Mengapa bahan perlu digiling dulu sebelum diperkecil lebih lanjut?

**16.** Kapan sampel komposit boleh dipakai dan kapan tidak? Beri satu contoh untuk masing-masing.

**17.** Untuk setiap analit, sebutkan wadah dan cara pengawetan yang tepat: (a) logam renik dalam air sungai; (b) oksigen terlarut; (c) nitrogen amonia dalam air limbah; (d) raksa.

**18.** Apa itu rantai pengawasan dan mengapa penting untuk sampel yang dapat menjadi bukti hukum?

**19.** Sampel air untuk analisis fosfat disimpan dalam botol kaca yang dicuci dengan deterjen biasa. Hasilnya jauh lebih tinggi daripada perkiraan. Apa kemungkinan penyebabnya?

## Subbab 3.4: Menyiapkan sampel: pelarutan, destruksi basah dan kering, peleburan

**20.** [P] Daun kering udara (kadar air 12,0 %) seberat 0,7520 g didestruksi dengan HNO₃–H₂O₂ dalam oven gelombang mikro lalu diencerkan menjadi 50,00 mL. AAS memberi 0,356 mg/L Zn; blangko metode 0,008 mg/L. Hitung kadar seng dalam mg/kg berdasarkan berat kering udara dan berdasarkan berat kering.

**21.** Susu bubuk 2,0016 g diabukan pada 550 °C, abunya dilarutkan dalam HCl encer menjadi 100,0 mL, lalu diencerkan 10 kali. Larutan ukur mengandung 4,85 mg/L Ca. Hitung kadar Ca dalam mg/kg dan dalam persen.

**22.** Sampel 5,0000 g dikeringkan pada 105 °C hingga bobot tetap 4,6125 g. (a) Berapa kadar air? (b) Kadar sulfur sampel asli 0,85 %. Berapa kadar sulfur berdasarkan berat kering?

**23.** Pilih cara penyiapan dan beri alasan: (a) silikat dalam batuan; (b) emas dalam bijih; (c) kalium dalam daun; (d) arsen dalam ikan.

**24.** Mengapa pengabuan kering tidak cocok untuk raksa, sedangkan cocok untuk kalsium?

**25.** Sebutkan dua kerugian peleburan dibandingkan destruksi asam.

**26.** Pada destruksi gelombang mikro dalam wadah tertutup, mengapa kehilangan unsur yang mudah menguap lebih kecil daripada destruksi dalam gelas piala terbuka?

## Subbab 3.5: Standar: baku primer, bahan acuan baku, blangko

**27.** Sebutkan syarat baku primer. Mengapa NaOH padat tidak dapat dipakai sebagai baku primer?

**28.** Larutan HCl sekitar 0,1 M akan dibakukan sehingga titrasi memakai sekitar 25 mL (2,5 mmol HCl). Hitung massa Na₂CO₃ (105,99 g/mol, bereaksi dengan 2 H⁺) dan Tris (121,14 g/mol, 1 H⁺) yang diperlukan, serta ketidakpastian baku relatif penimbangan bila setiap penimbangan independen dengan ketidakpastian baku ±0,0001 g dan massa diperoleh dari dua penimbangan.

**29.** Massa asam benzoat (122,12 g/mol) untuk membakukan sekitar 25 mL NaOH 0,1 M? Gunakan ketidakpastian dua penimbangan seperti soal sebelumnya. Bandingkan dengan KHP (204,22 g/mol).

**30.** Jelaskan perbedaan bahan acuan (RM) dan bahan acuan bersertifikat (CRM). Mengapa CRM mahal?

**31.** Sebutkan tiga jenis blangko dan apa yang diukur oleh masing-masing.

**32.** Blangko metode untuk nitrat memberi rerata 0,05 mg/L dengan simpangan baku 0,02 mg/L. Sampel memberi 0,12 mg/L sebelum dikoreksi. Berapa hasil terkoreksi dan apa catatanmu?

## Subbab 3.6: Kalibrasi eksternal dan metode kuadrat terkecil

**33.** [P] Standar fosfat (mg/L P) dan absorbansinya: 0; 2,00; 4,00; 6,00; 8,00; 10,00 → 0,003; 0,152; 0,307; 0,449; 0,601; 0,748. (a) Hitung *m*, *b*, $s_y$, $s_m$, $s_b$, dan *r*. (b) Periksa residunya. (c) Apakah titik potong berbeda nyata dari nol?

**34.** Data 0; 1; 2; 3; 4; 5 mM memberi sinyal 0,002; 0,212; 0,405; 0,574; 0,722; 0,846. Hitung garis lurusnya, *r*, dan residunya. Apakah kalibrasi lurus layak dipakai?

**35.** Mengapa regresi dilakukan untuk *y* terhadap *x* dan bukan sebaliknya?

**36.** Mengapa *r* yang mendekati 1 bukan bukti linearitas? Bagaimana memeriksa linearitas yang benar?

**37.** Sebuah standar pemeriksaan independen di ujung atas rentang memberi selisih sinyal lima kali simpangan baku residu kurva kalibrasi. Apa yang harus diperiksa?

**38.** Mengapa standar harus mencakup rentang konsentrasi sampel dan sebaiknya tersebar merata?

## Subbab 3.7: Ketidakpastian hasil dari kurva kalibrasi

**39.** [P] Dengan kalibrasi fosfat pada soal 33, (a) sampel diukur dua kali dengan rerata absorbansi 0,380. Hitung konsentrasi, $s_x$, dan selang kepercayaan 95 %. (b) Bagaimana bila diukur empat kali? (c) Ulangi (a) untuk absorbansi 0,050 dan 0,700. Simpulkan.

**40.** Sebutkan tiga cara memperkecil $s_x$ dan suku persamaan (3.10) yang dipengaruhi masing-masing.

**41.** Mengapa hasil yang diperoleh dengan ekstrapolasi di luar rentang standar tidak boleh dilaporkan?

**42.** Sinyal sampel diukur 3 kali. Hasil analisis laboratorium dilaporkan sebagai rerata ± $t \cdot s_x$ dengan *t* untuk ν = *n* − 2. Mengapa derajat kebebasannya ditentukan oleh jumlah standar, bukan jumlah ulangan sampel?

## Subbab 3.8: Adisi standar

**43.** [P] Timbal dalam air ditentukan dengan voltametri lucutan anodik. Ke dalam labu 10,00 mL dimasukkan 5,00 mL sampel dan 0; 0,50; 1,00; 1,50; 2,00 mL standar Pb 50,0 µg/L, lalu diencerkan sampai tanda. Arus puncak: 0,82; 1,31; 1,83; 2,30; 2,81 µA. (a) Hitung kadar Pb dalam sampel dan selang kepercayaan 95 %. (b) Bandingkan dengan hasil adisi tunggal (hanya labu pertama dan ketiga).

**44.** Kemiringan kalibrasi dalam air murni 0,1012 L/mg, sedangkan kemiringan adisi standar dalam sampel 0,0847 L/mg. Berapa persen sinyal ditekan oleh matriks? Ke arah mana galat hasil bila memakai kalibrasi eksternal?

**45.** Sampel 25,0 mL memberi sinyal 2,40. Setelah ditambah 1,00 mL standar 100 mg/L (tanpa pengenceran ke volume tetap), sinyalnya 3,95. Hitung konsentrasi analit dalam sampel.

**46.** Sebutkan dua anggapan adisi standar. Apa yang terjadi bila salah satunya tidak terpenuhi?

**47.** Mengapa ketidakpastian hasil adisi standar umumnya lebih besar daripada kalibrasi eksternal dengan jumlah titik yang sama?

## Subbab 3.9: Standar internal

**48.** [P] Metanol dalam minuman ditentukan dengan kromatografi gas memakai 1-propanol sebagai standar internal. Campuran standar berisi metanol 0,500 mg/mL dan propanol 0,400 mg/mL memberi luas puncak 12 450 dan 10 870. Sampel 5,00 mL ditambah propanol lalu diencerkan menjadi 25,00 mL sehingga kadar propanol 0,400 mg/mL; luas puncak metanol 8720 dan propanol 11 230. Hitung *F* dan kadar metanol dalam sampel.

**49.** Pada soal sebelumnya, volume suntikan sampel ternyata 15 % lebih kecil daripada standar. Bagaimana pengaruhnya terhadap luas puncak dan terhadap hasil?

**50.** Sebutkan syarat zat yang dipilih sebagai standar internal.

**51.** Kapan standar internal paling bermanfaat? Beri dua contoh teknik.

## Subbab 3.10: Ciri kinerja metode: kepekaan, batas deteksi, batas kuantitasi, rentang linear, selektivitas

**52.** [P] Sepuluh blangko memberi rerata absorbansi 0,012 dan simpangan baku 0,0021. Kemiringan kalibrasi 0,0748 L/mg. (a) Hitung ambang keputusan (model normal pendekatan, positif palsu sekitar 5 %), sinyal batas deteksi $y_\text{BD}$, batas deteksi, dan batas kuantitasi. (b) Sampel memberi absorbansi 0,026. Bagaimana kamu melaporkannya?

**53.** Metode voltametri: simpangan baku blangko 0,15 µA, kepekaan 2,48 µA/µM. Hitung batas deteksi dan batas kuantitasi.

**54.** Bedakan kepekaan dan batas deteksi. Dapatkah metode yang kepekaannya lebih tinggi mempunyai batas deteksi lebih buruk?

**55.** Apa beda rentang linear dan rentang dinamis?

**56.** Apa yang dimaksud selektivitas? Sebutkan dua cara memperbaiki selektivitas metode.

## Subbab 3.11: Validasi metode dan uji perolehan kembali

**57.** Sampel air memberi 1,92 mg/L nitrat. Porsi lain ditambah setara 4,00 mg/L tanpa perubahan volume yang berarti dan memberi 6,15 mg/L. Hitung perolehan kembali dan nilai apakah dapat diterima.

**58.** Dengan persamaan Horwitz, hitung $\text{RSD}_R$ yang diharapkan untuk kadar 10 %, 0,1 %, 0,1 mg/kg, dan 10 µg/kg.

**59.** Uji antarlaboratorium aflatoksin pada kadar 1 mg/kg (10⁻⁶) memberi $\text{RSD}_R$ 18 %. Hitung HorRat (perbandingan RSD hasil terhadap ramalan Horwitz). Apakah metode wajar?

**60.** Sebutkan parameter validasi metode dan cara memeriksa masing-masing.

**61.** Mengapa perolehan kembali 100 % belum menjamin bahwa analit asli dalam sampel terekstraksi sempurna?

**62.** Apa yang diuji dalam uji ketangguhan (*robustness*)? Beri dua contoh.

## Subbab 3.12: Jaminan mutu: kartu kendali dan uji banding antarlaboratorium

**63.** [P] Sampel kontrol mempunyai μ = 50,0 dan σ = 0,6 (mg/L). (a) Hitung batas peringatan dan batas tindakan. (b) Nilailah setiap rangkaian hasil berikut: (i) 50,3; 51,3; 49,9; 51,4; (ii) 49,1; 49,4; 49,6; 49,9; 50,3; 50,6; 50,8; (iii) 51,7; 50,2; 49,8; (iv) 48,1.

**64.** Sampel kontrol dengan μ = 25,0 dan σ = 0,4. Hitung batas peringatan dan batas tindakannya.

**65.** Pada uji profisiensi, nilai yang ditetapkan 124,0 mg/kg dan $\sigma_\text{p}$ = 3,1 mg/kg. Hitung skor *z* dan nilailah hasil: 128,4; 119,0; 135,5; 124,9 mg/kg.

**66.** Pada satu kelompok sembilan titik independen, berapa peluang semuanya berada di atas atau semuanya di bawah garis tengah jika kedua sisi sama mungkin? Mengapa pola ini diperiksa meskipun setiap titik masih dalam batas peringatan?

**67.** Berapa peluang satu titik berada di luar batas peringatan (±2σ) dan di luar batas tindakan (±3σ) bila metode terkendali?

**68.** Laboratorium yang mendapat |*z*| ≥ 3 dalam uji profisiensi. Apa yang harus dilakukannya?


# Jawaban

::: {.panjang}
| No. | Jawaban | No. | Jawaban |
|---|---|---|---|
| 1 | populasi = seluruh beras di gudang; sampel bruto = gabungan beras dari banyak karung; sampel laboratorium = bagian sampel bruto yang sudah diperkecil dan dikirim ke laboratorium; porsi uji = bagian yang ditimbang untuk satu analisis | 35 | pada regresi biasa, ketidakpastian *x* dianggap dapat diabaikan setelah dikonversi ke skala sinyal. Jika kedua sumbu sama-sama penting, model perlu disesuaikan |
| 2 | $s_\text{s}$ = 8,1 %; sampling, karena hampir seluruh variansi (97 %) berasal dari sana | 36 | kurva yang melengkung dapat memiliki korelasi tinggi. Periksa residu terhadap konsentrasi. Dengan ulangan pada kadar yang sama, bandingkan ketidaksesuaian model dengan galat murni |
| 3 | simpangan baku rerata tiga analisis 0,52 %; $s_\text{s}$ = 3,06 % | 37 | periksa catatan pembuatan standar itu (galat kasar?) dan kemungkinan kelengkungan di ujung atas; buat ulang standar atau persempit rentang; jangan dibuang tanpa alasan |
| 4 | 1,9 % | 38 | ekstrapolasi tidak terjamin lurus dan ketidakpastiannya besar; titik yang merata membuat $S_{xx}$ cukup besar dan linearitas teruji di seluruh rentang |
| 5 | 6,32 % (naik 5,4 %); 6,02 % (naik 0,35 %); bila $s_\text{m}$ < $s_\text{s}$/3, analisis hampir tidak menambah ketidakpastian | 39 | (a) 5,04 mg/L; $s_x$ = 0,031; 5,04 ± 0,09 mg/L; (b) $s_x$ = 0,025; ± 0,07; (c) 0,61 ± 0,10 mg/L dan 9,34 ± 0,10 mg/L; ketidakpastian terkecil di dekat titik tengah, dan relatifnya besar pada konsentrasi rendah |
| 6 | alat yang lebih teliti tidak dapat memperbaiki porsi yang tidak mewakili. Periksa rancangan, stratifikasi dan homogenitas. Ulangan independen mengurangi komponen acak pada rerata | 40 | ulangi sampel (1/*k*); tambah standar (1/*n*); perlebar rentang atau dekatkan sinyal sampel ke $\bar{y}$ ($S_{xx}$ dan suku ketiga); turunkan $s_y$ dengan teknik lebih cermat |
| 7 | (a) 13 (b) 42 (c) nilai *t* bergantung pada *n*. Pilih *n* terkecil yang memenuhi syarat, lalu periksa *n* − 1 | 41 | model belum diuji di luar rentang. Encerkan jika terlalu tinggi. Jika terlalu rendah, pertimbangkan pemekatan atau metode dengan BK lebih rendah |
| 8 | 18 dan 31 | 42 | $s_y$ diperkirakan dari residu kurva kalibrasi dengan *n* − 2 derajat kebebasan |
| 9 | (a) 18 g; (b) 2,1 %; (c) 18 g; (d) 13 % | 43 | (a) 8,2 ± 0,5 µg/L (8,25; $s$ = 0,15); (b) 8,1 µg/L |
| 10 | 0,39 g; 0,39 g | 44 | −16 %; hasil kalibrasi eksternal 16 % terlalu rendah |
| 11 | 7,6 × 10⁵ partikel; 0,50 g | 45 | 5,62 mg/L |
| 12 | (a) 4,0 × 10⁶; (b) 5,7 g; (c) 0,71 g | 46 | respons tambahan dan analit asli harus setara dalam matriks yang relatif tetap. Sinyal setelah koreksi blangko harus sebanding dengan kadar total. Gangguan aditif atau perubahan kemiringan membiaskan ekstrapolasi |
| 13 | partikel emas sangat jarang (*p* sangat kecil), sehingga $\sigma_\text{r} = \sqrt{(1-p)/(np)}$ menuntut jumlah partikel sangat besar; besi tersebar di banyak partikel | 47 | titik yang dicari (sinyal nol) berada di luar rentang data, sehingga suku ketiga (3.12) besar |
| 14 | (a) acak; (b) tertuju (berdasarkan pengetahuan lokasi bocoran); (c) sistematik (grid sepanjang jalan); (d) berlapis menurut pemasok | 48 | *F* = 0,9163; 0,339 mg/mL dalam larutan ukur; 1,69 mg/mL dalam sampel |
| 15 | 5 kali (32 → 16 → 8 → 4 → 2 → 1); menggiling menurunkan $K_\text{s}$ sehingga massa yang lebih kecil tetap mewakili | 49 | kedua luas turun 15 %, rasionya tetap, hasil tidak berubah |
| 16 | boleh untuk rata-rata (kadar rata-rata pupuk satu truk); tidak untuk keragaman atau titik panas (mencari titik tanah tercemar) | 50 | tidak ada dalam sampel; mirip sifat kimia dan perilakunya dengan analit; sinyalnya terpisah jelas; stabil dan tidak bereaksi; sinyal sebanding konsentrasi |
| 17 | (a) misalnya wadah polietilena bersih, saring dahulu untuk logam terlarut, lalu awetkan filtrat sesuai EPA 200.8 (b) botol kaca bertutup tanpa gelembung, fiksasi di tempat untuk Winkler dan simpan gelap (c) wadah plastik atau kaca, pendinginan dan pengasaman sesuai metode nitrogen amonia (d) kaca atau fluoropolimer khusus dan pengawetan sesuai EPA 1631E. Persyaratan satu metode tidak otomatis berlaku pada metode lain | 51 | bila sinyal berubah karena volume suntikan, kondisi alat, atau kehilangan dalam penyiapan; kromatografi gas, ICP-OES/ICP-MS, spektrometri massa (standar isotop) |
| 18 | catatan siapa, kapan, di mana, dengan cara apa sampel diambil, dipegang, dan disimpan; tanpa catatan itu hasil dapat ditolak karena sampel mungkin tertukar atau berubah | 52 | (a) 0,0155; 0,0183; 0,084 mg/L; 0,28 mg/L; (b) sinyal di atas ambang (terdeteksi) tetapi konsentrasi 0,19 mg/L di bawah batas kuantitasi: laporkan "terdeteksi, < 0,28 mg/L" |
| 19 | residu deterjen yang mengandung fosfat dapat mencemari sampel. Uji blangko wadah, gunakan bahan pembersih bebas fosfat dan bilas sesuai prosedur | 53 | 0,18 µM dan 0,60 µM |
| 20 | 23,1 mg/kg (kering udara); 26,3 mg/kg (kering) | 54 | kepekaan = kemiringan; batas deteksi = 3 $s_\text{bl}$/kemiringan; ya, bila derau blangkonya jauh lebih besar |
| 21 | 2,42 × 10³ mg/kg; 0,242 % | 55 | rentang linear: sinyal sebanding konsentrasi; rentang dinamis: seluruh rentang tempat sinyal masih bertambah dengan konsentrasi sehingga dapat dipakai (boleh melengkung), sampai sinyal jenuh |
| 22 | (a) 7,75 % bila hanya air yang hilang (b) 0,92 % jika sulfur tidak ikut hilang | 56 | kemampuan mengukur analit tanpa gangguan zat lain; pemisahan (ekstraksi, kromatografi), penopeng (*masking*), pengaturan pH, pemilihan panjang gelombang lain |
| 23 | (a) peleburan Na₂CO₃ (atau destruksi HF bila Si tidak diukur); (b) air raja atau *fire assay*; (c) pengabuan kering atau destruksi basah HNO₃; (d) destruksi basah dalam wadah tertutup, karena pengabuan kering dapat menguapkan arsen | 57 | 105,8 %. Jika kriteria latihan yang ditetapkan sebelumnya 90–110 %, hasil memenuhi. Tanpa kriteria metode, keputusan penerimaan belum dapat dibuat |
| 24 | raksa dan senyawanya mudah menguap pada suhu pengabuan sehingga hilang; kalsium membentuk oksida atau karbonat yang tidak menguap | 58 | 2,8 %; 5,7 %; 23 %; 32 % |
| 25 | fluks dalam jumlah besar menambah garam (dan pengotor) ke larutan; suhu tinggi dapat melarutkan sebagian wadah (kontaminasi); lebih sulit untuk analisis renik | 59 | ramalan 16 %; HorRat 1,1; wajar (umumnya 0,5–2) |
| 26 | wadah tertutup mengurangi keluarnya uap. Tetap periksa perolehan kembali karena kehilangan saat membuka atau memindahkan larutan masih mungkin terjadi | 60 | selektivitas (blangko matriks, pengganggu), linearitas dan rentang (kalibrasi, residu), akurasi (CRM, metode pembanding, perolehan kembali), presisi (keterulangan, presisi antara, ketertiruan), batas deteksi dan kuantitasi, ketangguhan (ubah kondisi sedikit) |
| 27 | kemurnian diketahui, stabil, dapat dilarutkan dalam medium yang sesuai dan bereaksi stoikiometris. Massa molar besar menguntungkan. NaOH menyerap air dan CO₂ | 61 | analit tambahan berada di permukaan dalam bentuk mudah larut, analit asli mungkin terikat kuat dalam matriks |
| 28 | Na₂CO₃ 0,1325 g (0,107 %). Tris 0,30285 g atau 0,3028 g dengan pembulatan ke genap (0,047 %) | 62 | apakah hasil tetap bila kondisi berubah sedikit; pH ±0,2, suhu kolom ±2 °C, waktu destruksi ±10 %, pemasok pereaksi lain |
| 29 | 0,3053 g (0,046 %); KHP 0,5106 g (0,028 %) | 63 | (a) 48,8 dan 51,2; 48,2 dan 51,8; (b) (i) tidak terkendali (dua dari tiga di atas batas peringatan); (ii) tidak terkendali (enam titik berturut-turut naik); (iii) terkendali, satu titik di zona peringatan; (iv) tidak terkendali (di luar batas tindakan) |
| 30 | RM harus cukup homogen dan stabil untuk tujuan tertentu. CRM disertai dokumentasi nilai tersertifikasi, ketidakpastian dan ketertelusuran. Karakterisasi serta uji homogenitas dan stabilitas menambah biaya | 64 | 24,2 dan 25,8; 23,8 dan 26,2 |
| 31 | blangko pereaksi (pengotor pereaksi), blangko metode (seluruh prosedur laboratorium), blangko lapangan (kontaminasi saat sampling, pengangkutan, penyimpanan) | 65 | 1,42 memuaskan; −1,61 memuaskan; 3,71 tidak memuaskan; 0,29 memuaskan |
| 32 | 0,07 mg/L. Blangko menyumbang sekitar 42 % dari sinyal awal. Periksa variasi dan sumber blangko, jumlah ulangan serta batas kuantitasi sebelum melaporkan angka | 66 | untuk sembilan titik independen yang sama mungkin di kedua sisi, peluang semua di atas atau semua di bawah ialah 2 × (1/2)⁹ = 1/256 ≈ 0,39 %. Pola ini peka terhadap pergeseran pusat yang kecil |
| 33 | (a) *m* = 0,074 49 L/mg; *b* = 0,0042; $s_y$ = 0,0029; $s_m$ = 0,000 34; $s_b$ = 0,0021; *r* = 0,999 96; (b) residu ≤ 0,005 tanpa pola; (c) *t* = 2,04 < 2,776, tidak berbeda nyata | 67 | sekitar 4,6 % dan 0,27 % |
| 34 | *m* = 0,169; *b* = 0,037; *r* = 0,9956; residu −0,035; +0,006; +0,029; +0,029; +0,008; −0,037 berpola lengkung; tidak layak, pakai rentang lebih sempit atau fungsi kuadrat | 68 | telusuri penyebab, periksa hasil rutin yang terdampak, dokumentasikan tindakan perbaikan dan pastikan efektivitasnya dengan pengujian baru |
:::


# Pembahasan soal terpilih

**Soal 7.** (a) Mulai dengan *z* = 1,96: $n = (1{,}96 \times 8/5)^2 = 9{,}8$, dibulatkan 10. Untuk *n* = 10, ν = 9, *t* = 2,262: $n = (2{,}262 \times 1{,}6)^2 = 13{,}1$, menjadi 14. Untuk ν = 13, *t* = 2,160: *n* = 11,9, menjadi 12. Untuk ν = 11, *t* = 2,201: *n* = 12,4, menjadi 13. Untuk ν = 12, *t* = 2,179: *n* = 12,2, tetap 13. Jawabannya **13 sampel**. (b) Dengan *e* = 2,5 %: mulai dari 39,3; satu putaran dengan *t* = 2,02 memberi 41,8; jawabannya **42 sampel**.

*Cara berpikir:* jumlah sampel sebanding dengan $1/e^2$. Menginginkan selang dua kali lebih sempit menuntut sekitar empat kali lebih banyak sampel (13 → 42, lebih dari tiga kali karena *t* juga mengecil). Sebelum menuntut ketelitian tinggi, tanyakan dulu: keputusan apa yang bergantung pada hasil ini, dan selebar apa selang yang masih memungkinkan keputusan itu? Perhatikan juga bahwa iterasi dapat berayun (14, 12, 13) sebelum stabil; itu wajar, karena *n* hanya dapat berupa bilangan bulat.

**Soal 20.** Konsentrasi terkoreksi blangko $0{,}356 - 0{,}008 = 0{,}348$ mg/L. Massa seng dalam larutan: $0{,}348\ \text{mg/L} \times 0{,}050\,00\ \text{L} = 0{,}0174$ mg. Kadar berdasarkan berat kering udara:

$$\frac{0{,}0174\ \text{mg}}{0{,}7520 \times 10^{-3}\ \text{kg}} = 23{,}1\ \text{mg/kg}$$

Berat kering sampel $0{,}7520 \times (1 - 0{,}120) = 0{,}6618$ g, sehingga kadar berdasarkan berat kering $23{,}1/0{,}880 = 26{,}3$ mg/kg.

*Cara berpikir:* tiga hal sering terlupa dalam soal yang tampaknya hanya aritmetika. Pertama, blangko dikurangkan *sebelum* dikali faktor pengenceran, karena blangko melewati prosedur yang sama. Kedua, satuan harus dikawal sampai akhir: mg/L × L = mg, lalu dibagi kg. Ketiga, basis harus dinyatakan. Selisih 14 % antara kedua basis bukan galat; itu dua cara berbeda menyatakan hasil yang sama, dan laporan tanpa basis tidak dapat dibandingkan.

**Soal 33.** (a) $\bar{x}$ = 5,00, $\bar{y}$ = 0,376 67, $S_{xx}$ = 70,0. Kuadrat terkecil memberi *m* = 0,074 49 L/mg dan *b* = 0,0042. Residu: −0,0012; −0,0012; +0,0048; −0,0022; +0,0009; −0,0011. Dari residu, $s_y = \sqrt{\sum d_i^2/(n-2)} = 0{,}0029$; $s_m = s_y/\sqrt{S_{xx}} = 0{,}000\,34$; $s_b = 0{,}0021$; *r* = 0,999 96.

(b) Residu kecil (paling besar 1,7 $s_y$) dan tandanya tidak berpola: tidak ada tanda kelengkungan. (c) $t = b/s_b = 0{,}004238/0{,}002073 \approx 2{,}04$, lebih kecil daripada $t_{4} = 2{,}776$. Titik potong tidak berbeda nyata dari nol.

*Cara berpikir:* *r* yang sangat dekat 1 menyenangkan, tetapi residulah yang memberi informasi. Bandingkan dengan soal berikutnya: data melengkung masih memberi *r* = 0,9956, tetapi residunya berpola negatif–positif–negatif yang patut dicurigai sebagai kelengkungan. Titik potong yang tidak nol secara nyata juga tidak otomatis buruk; itu dapat berasal dari blangko pereaksi. Yang penting, titik potong itu dipakai (bukan dipaksakan nol), karena memaksakan garis melalui titik asal akan menggeser kemiringan.

**Soal 39.** (a) $x = (0{,}380 - 0{,}0042)/0{,}074\,49 = 5{,}04$ mg/L. Dengan persamaan (3.10), *k* = 2, *n* = 6:

$$s_x = \frac{0{,}002\,86}{0{,}074\,49}\sqrt{\frac{1}{2} + \frac{1}{6} + \frac{(0{,}380 - 0{,}3767)^2}{0{,}074\,49^2 \times 70{,}0}} = 0{,}0384 \times 0{,}817 = 0{,}031\ \text{mg/L}$$

Dengan $t_4$ = 2,776: 5,04 ± 0,09 mg/L. (b) Dengan *k* = 4, akar menjadi 0,646: $s_x$ = 0,025, selang ±0,07. (c) Untuk *A* = 0,050: *x* = 0,61 mg/L, suku ketiga 0,275, $s_x$ = 0,037, selang ±0,10 mg/L (17 % relatif). Untuk *A* = 0,700: *x* = 9,34 mg/L, $s_x$ = 0,037, selang ±0,10 mg/L (1,1 % relatif).

*Cara berpikir:* tulis setiap suku di bawah akar dan lihat mana yang besar. Untuk sampel di dekat titik tengah, suku 1/*k* mendominasi, sehingga menambah ulangan sampel paling bermanfaat. Untuk sampel di ujung, suku ketiga ikut besar, dan cara terbaik adalah memindahkan sampel ke tengah dengan mengencerkan atau memekatkan. Ketidakpastian absolut di kedua ujung hampir sama, tetapi ketidakpastian relatif pada konsentrasi rendah jauh lebih besar: itulah sebabnya ada batas kuantitasi.

**Soal 43.** (a) Konsentrasi Pb tambahan dalam labu: $V_\text{std} \times 50{,}0/10{,}00$ = 0; 2,50; 5,00; 7,50; 10,00 µg/L. Kuadrat terkecil: *m* = 0,1988 µA·L/µg, *b* = 0,820 µA, $s_y$ = 0,012 µA. Dengan persamaan (3.11), $x_\text{labu} = 0{,}820/0{,}1988 = 4{,}125$ µg/L. Sampel diencerkan dua kali (5,00 → 10,00 mL), sehingga kadar sampel **8,25 µg/L**.

Dengan persamaan (3.12), *n* = 5, $\bar{y}$ = 1,814, $S_{xx}$ = 62,5:

$$s_{x_\text{E}} = \frac{0{,}0120}{0{,}1988}\sqrt{\frac{1}{5} + \frac{1{,}814^2}{0{,}1988^2 \times 62{,}5}} = 0{,}0602 \times 1{,}238 = 0{,}075\ \mu\text{g/L}$$

Dalam sampel asli 0,149 µg/L; dengan $t_3$ = 3,182: ±0,47 µg/L. Hasil: Pb = 8,2 ± 0,5 µg/L.

(b) Dengan persamaan (3.13), $[\text{X}]_\text{f} = 0{,}82 \times 5{,}00/(1{,}83 - 0{,}82) = 4{,}06$ µg/L, sehingga sampel 8,1 µg/L.

*Cara berpikir:* adisi tunggal memberi angka yang dekat, tetapi tidak memberi cara memeriksa apakah hubungan sinyal–konsentrasi lurus, dan tidak memberi ketidakpastian dari data itu sendiri. Lima titik yang segaris (residu terbesar sekitar 0,016 µA) mendukung anggapan kelinearan di dalam matriks sampel. Perhatikan pula bahwa faktor 1,238 hasil pengakaran lebih besar daripada nilai yang biasa pada kalibrasi eksternal: titik nol sinyal berada jauh di luar data, dan ekstrapolasi selalu dibayar dengan ketidakpastian.

**Soal 48.** Dari campuran standar dengan persamaan (3.14):

$$F = \frac{A_\text{X}/[\text{X}]}{A_\text{S}/[\text{S}]} = \frac{12\,450/0{,}500}{10\,870/0{,}400} = 0{,}9163$$

Dalam larutan sampel: $[\text{X}] = \dfrac{A_\text{X}}{A_\text{S}} \cdot \dfrac{[\text{S}]}{F} = \dfrac{8720}{11\,230} \times \dfrac{0{,}400}{0{,}9163} = 0{,}339$ mg/mL. Sampel diencerkan 5 kali (5,00 → 25,00 mL), sehingga kadar metanol dalam sampel 1,69 mg/mL.

*Cara berpikir:* luas puncak mutlak tidak dipakai sama sekali, hanya rasionya. Karena itu galat yang mengenai kedua zat dengan faktor yang sama (volume suntikan, penguapan pelarut, perubahan kepekaan detektor) saling meniadakan. Galat yang *tidak* ditiadakan adalah galat dalam [S] sendiri: bila standar internal ditambahkan dengan pipet yang salah, kadar hitung berubah menurut rasio kadar standar yang diasumsikan terhadap yang sebenarnya (lihat Kuis cepat 3.9). Pipet standar internal adalah langkah yang harus paling teliti.

**Soal 52.** (a) Ambang keputusan: $0{,}012 + 1{,}645 \times 0{,}0021 = 0{,}0155$. Sinyal batas deteksi: $y_\text{BD} = 0{,}012 + 3 \times 0{,}0021 = 0{,}0183$. Batas deteksi $3 \times 0{,}0021/0{,}0748 = 0{,}084$ mg/L; batas kuantitasi $10 \times 0{,}0021/0{,}0748 = 0{,}28$ mg/L.

(b) Sinyal 0,026 melampaui ambang keputusan dan juga $y_\text{BD}$, jadi analit **terdeteksi**. Konsentrasinya $(0{,}026 - 0{,}012)/0{,}0748 = 0{,}19$ mg/L, di antara batas deteksi dan batas kuantitasi. Simpangan baku konsentrasi di dekat blangko sekitar $0{,}0021/0{,}0748 = 0{,}028$ mg/L, atau 15 % relatif pada 0,19 mg/L, lebih besar daripada 10 % yang menjadi dasar batas kuantitasi. Laporan yang jujur: "terdeteksi, di bawah batas kuantitasi (< 0,28 mg/L)", atau angka 0,19 mg/L dengan keterangan "perkiraan, di bawah BK".

*Cara berpikir:* ada tiga pertanyaan berbeda dengan tiga ambang berbeda. "Apakah ada sinyal?" dijawab ambang keputusan. "Konsentrasi berapa yang hampir pasti tertangkap?" dijawab batas deteksi. "Konsentrasi berapa yang dapat diberi angka dengan teliti?" dijawab batas kuantitasi. Mencampuradukkan ketiganya menimbulkan laporan yang menyesatkan, baik "nol" untuk analit yang sebenarnya ada maupun angka dua desimal untuk sinyal yang hampir tenggelam dalam derau.

**Soal 63.** (a) Batas peringatan $50{,}0 \pm 2 \times 0{,}6$ = 48,8 dan 51,2; batas tindakan $50{,}0 \pm 3 \times 0{,}6$ = 48,2 dan 51,8.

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
