#!/usr/bin/env python3
"""Pulihkan bank soal Bab 10 bila hilang. Pertahankan suntingan yang sudah ada.
Tambahkan --hitung untuk mencetak pembanding numerik pada versi audit.
Untuk menyusun z-akhir.md setelah penyuntingan, jalankan python3 alat/soal.py bab10.
"""
from pathlib import Path
import argparse, re, runpy
ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "bab10" / "_soal.txt"
SNAPSHOT = r"""## Subbab 10.1: Argentometri dan syarat reaksi pengendapan

> Gunakan data Lampiran A–D pada 25 °C kecuali bila nilai lain diberikan. Abaikan aktivitas dan reaksi samping kecuali bila diminta. Anggap volume aditif dan gunakan konsentrasi formal setelah pencampuran. Untuk menghitung galat, gunakan volume akhir sebenarnya bila data mencukupi. Beberapa kunci memuat digit tambahan untuk memeriksa hitungan. Soal bertanda **[P]** dibahas di akhir bab.

Sebanyak 4,2468 g AgNO₃ baku primer dilarutkan menjadi 250,0 mL. Hitung konsentrasinya. ||| 0,1000 M
Sebanyak 0,2104 g NaCl memerlukan 35,62 mL AgNO₃. Hitung konsentrasi AgNO₃. Gunakan massa molar NaCl 58,44 g/mol. ||| 0,1011 M
Hitung fraksi analit yang belum mengendap di titik ekuivalen bila konsentrasi analit di titik ekuivalen 0,0100 M, untuk AgCl, AgBr, dan AgI. ||| AgCl 0,134 %, AgBr 0,00707 % dan AgI 0,0000911 %
Mengapa larutan AgNO₃ disimpan dalam botol cokelat, dan mengapa larutan KSCN harus dibakukan? ||| Botol cokelat mengurangi paparan cahaya yang dapat memicu perubahan fotokimia. KSCN mudah menyerap air. Pembakuan terhadap AgNO₃ menetapkan konsentrasi sebenarnya.
Berapa gram AgNO₃ harus ditimbang untuk membuat 500,0 mL larutan yang 1,00 mL-nya setara dengan 1,00 mg Cl⁻? ||| 0,02821 M. Massa hitung 2,3959 g atau 2,40 g sesuai data.
@rencana [P] Untuk titrasi klorida dengan AgNO₃ 0,1000 M tersedia buret 50 mL. Batas galat volume yang dikeluarkan ialah ±0,028 mL. Berapa massa minimum NaCl agar sumbangan galat relatif dari buret tidak melebihi 0,10 %? Jika garam diperkirakan mengandung 98 % NaCl, berapa massa yang perlu ditimbang agar titrasi memerlukan sekitar 35 mL? ||| minimal 28 mL titran, 164 mg NaCl; untuk 35 mL: 209 mg garam
@aktivitas [P] Hitung kelarutan AgBr (*K*sp 5,0 × 10⁻¹³) dalam air murni dan dalam HNO₃ 0,10 M (μ = 0,10), memakai persamaan Davies. Berapa persen kenaikannya? Anggap HNO₃ hanya berperan sebagai elektrolit pendukung dan abaikan kekuatan ion dari AgBr sendiri. ||| air: 7,07 × 10⁻⁷ M; μ 0,10: γ = 0,781, *s* = 9,05 × 10⁻⁷ M; naik 28 %
@kompleks [P] Dengan tetapan kompleks perak–klorida subbab 10.1 (log β₁ 3,31; log β₂ 5,31; log β₃ 5,35), hitung kelarutan total AgCl bila [Cl⁻] = 0,050 M dan 0,50 M. Spesies apa yang dominan pada masing-masing? Berapa kali kelarutan pada 0,50 M dibanding kelarutan minimum? ||| Pada 0,050 M diperoleh 2,31 × 10⁻⁶ M dan pada 0,50 M 2,88 × 10⁻⁵ M. AgCl₂⁻ paling banyak pada keduanya. AgCl₃²⁻ juga berarti pada 0,50 M. Kelarutan kedua 54,3 kali minimum.
Pada gravimetri perak sebagai AgCl, seorang praktikan menambahkan HCl pekat sangat berlebih "supaya pasti semua mengendap". Apa yang terjadi dan mengapa? ||| Pada kelebihan klorida yang besar, AgCl₂⁻ dan AgCl₃²⁻ dapat membawa perak ke filtrat. Massa endapan yang diperoleh berkurang sehingga kadar perak terhitung terlalu rendah.

## Subbab 10.2: Kurva titrasi pengendapan

Sebanyak 25,00 mL NaBr 0,1000 M dititrasi dengan AgNO₃ 0,1000 M. Hitung pAg dan pBr pada 10,00; 20,00; 24,50; 25,00; 25,50; 30,00; dan 40,00 mL. ||| Pasangan pAg dan pBr berurutan (10,93 dan 1,37), (10,35 dan 1,95), (9,31 dan 3,00), (6,15 dan 6,15), (3,00 dan 9,30), (2,04 dan 10,26), (1,64 dan 10,66).
Untuk titrasi soal sebelumnya, hitung dengan persamaan (10.3) volume yang memberi pAg 9,00; 7,00; dan 5,00. ||| 24,751 mL; 24,998 mL; 25,005 mL
Sebanyak 40,00 mL KSCN 0,0500 M dititrasi dengan AgNO₃ 0,0800 M. Hitung pAg pada 10,00; 24,90; 25,00; dan 25,10 mL. ||| 10,34; 8,05; 5,98; 3,91
@kurva [P] Sebanyak 50,00 mL NaCl 0,0200 M dititrasi dengan AgNO₃ 0,0200 M. Hitung pAg pada 49,50; 49,90; 50,00; 50,10; dan 50,50 mL. Bandingkan pAg pada 49,90 mL dengan hasil pendekatan stoikiometri, dan jelaskan selisihnya. ||| 5,75, 5,17, 4,87, 4,57 dan 3,99. Pada 49,90 mL pendekatan memberi 5,05. Selisih konsentrasi kedua ion tidak dapat disamakan dengan [Cl⁻] bila [Ag⁺] masih berarti.
Kapan pAg + pCl = p*K*sp berlaku pada skala konsentrasi ideal? Apakah hubungan itu dapat dipakai setelah penambahan AgNO₃ yang sangat kecil jika larutan belum jenuh? ||| Hubungan itu berlaku pada kejenuhan. Sebelum jenuh, hasil kali ion lebih kecil daripada *K*sp. Bila kedua ion ada, jumlah pAg dan pCl lebih besar daripada p*K*sp.
Turunkan persamaan (10.3) dari neraca massa perak dan klorida. ||| Kurangkan kedua neraca sehingga suku AgCl padat hilang. Jika *d* = [Ag⁺] − [Cl⁻], maka (*C*Ag − *d*)*V* = (*C*X + *d*)*V*X. Bagi kedua ruas dengan *C*Ag − *d*.
@gran [P] Sebanyak 40,00 mL larutan klorida dititrasi dengan AgNO₃ 0,0500 M memakai elektrode perak. Sesudah titik ekuivalen terbaca: 33,00 mL, 382,9 mV; 34,00 mL, 395,0 mV; 35,00 mL, 403,0 mV; 36,00 mL, 409,0 mV. Dengan $G = (40{,}00 + V)\cdot 10^{(E - 400)/59{,}16}$ (*E* dalam mV), tentukan *V*e dan [Cl⁻]. ||| G = 37,52; 60,91; 84,29; 107,88; *V*e = 31,40 mL; [Cl⁻] = 0,03925 M
Elektrode perak dengan *E*°′ = 0,558 V (terhadap kalomel jenuh). Hitung *E* di titik ekuivalen titrasi klorida dan titrasi iodida (pAg 4,87 dan 8,04). Mengapa nilai *E*°′ yang tepat tidak diperlukan untuk menemukan titik ekuivalen? Gunakan 25 °C dan anggap potensial acuan tetap. ||| 270 mV dan 82 mV; titik ekuivalen ditentukan dari bentuk kurva (titik belok) atau perpotongan garis Gran, dan *E*°′ hanya menggeser kurva atau mengubah kemiringan garis

## Subbab 10.3: Faktor yang menentukan ketajaman titik akhir

Hitung lompatan pAg antara 99,8 % dan 100,2 % titik ekuivalen untuk titrasi 50,00 mL klorida *C*/2 dengan AgNO₃ *C*, untuk *C* = 0,2; 0,1; dan 0,05 M. ||| 0,20 M: 2,00; 0,10 M: 1,43; 0,05 M: 0,91
Misalkan hasil kali kelarutan bersyarat AgCl dalam suatu campuran etanol dan air hanya sepersepuluh nilai dalam air. Untuk susunan soal 18 pada *C* = 0,1000 M, hitung perubahan pAg ekuivalen dan bandingkan kedua lompatan pada selang volume yang sama. ||| pAg ekuivalen naik 0,500 menjadi 5,372. Lompatan bertambah dari 1,426 menjadi 2,396. Kenaikan 0,970 hanya mendekati satu satuan.
Mengapa titik akhir titrasi klorida dapat muncul terlalu dini bila titran ditambahkan cepat tanpa pengocokan? ||| Di sekitar tetesan dapat terjadi kelebihan Ag⁺ setempat. Sebagian klorida masih teradsorpsi dan belum sempat bereaksi. Warna sesaat bisa hilang sesudah pengadukan.
@encer [P] Titran AgNO₃ 0,00500 M dipakai untuk 50,00 mL halida 0,00250 M. Hitung penurunan pAg dari 99,8 % ke 100,2 % volume ekuivalen untuk Cl⁻, Br⁻ dan I⁻. Halida mana yang memenuhi syarat latihan sekurang-kurangnya satu satuan pAg? Apa lagi yang perlu diperiksa sebelum memilih indikator? ||| AgCl 0,108, AgBr 1,383 dan AgI 5,127. Bromida dan iodida memenuhi syarat. Periksa juga letak ambang dan lebar perubahan warna.
@galatpag [P] Sebanyak 50,00 mL NaBr 0,0500 M dititrasi dengan AgNO₃ 0,1000 M (volume di titik akhir sekitar 75 mL). Hitung galat titik akhir bila titrasi dihentikan pada pAg 7,0; 6,0; 5,0; dan 4,0. Bandingkan jendela pAg untuk ±0,1 % dengan jendela klorida pada Contoh 10.9. Gunakan volume yang dihitung dari (10.3) untuk setiap pAg. ||| −0,01470 %, +0,00150 %, +0,02985 % dan +0,30029 %. Rentang bromida 4,477–7,824, dibandingkan dengan klorida 4,420–5,325.
Untuk Contoh 10.5, bandingkan galat pada pAg satu satuan di atas dan satu satuan di bawah pAg ekuivalen tanpa membulatkan pAg ekuivalen. Apa yang terjadi jika kedua volume total didekati dengan 75,00 mL? ||| Galat −0,39794 % dan +0,39900 %. Bila volume total disamakan, nilai mutlak galat sama karena [Ag⁺] dan [Cl⁻] bertukar nilai.

## Subbab 10.4: Titrasi campuran halida

Larutan berisi I⁻ 0,0100 M dan Cl⁻ 0,1000 M. Abaikan perubahan volume. Berapa [Ag⁺] saat AgCl mulai mengendap, dan berapa persen I⁻ yang belum mengendap? ||| [Ag⁺] = 1,8 × 10⁻⁹ M; [I⁻] = 4,6 × 10⁻⁸ M, 4,6 × 10⁻⁴ %
Larutan berisi Br⁻ dan Cl⁻ masing-masing 0,0500 M. (a) Untuk dua padatan murni tanpa pengenceran, berapa persen Br⁻ tersisa ketika AgCl mulai mengendap? (b) Dalam percobaan terpisah, anggap seluruh Br⁻ terhitung pada tahap pertama dan 1,5 % Cl⁻ awal salah terhitung sebagai Br⁻. Jika jumlah total tepat, berapa galat relatif masing-masing hasil? ||| Pada (a) tersisa 0,278 % bromida. Pada (b) hasil bromida terlalu tinggi 1,5 % dan klorida terlalu rendah 1,5 %.
@campuran [P] Sebanyak 25,00 mL campuran KI dan KCl dititrasi secara potensiometri dengan AgNO₃ 0,1000 M. Titik ekuivalen pertama 18,30 mL dan kedua 42,65 mL. Hitung konsentrasi I⁻ dan Cl⁻ dalam g/L sebagai KI dan KCl. Gunakan massa molar KI 166,00 dan KCl 74,55 g/mol. ||| I⁻ 0,07320 M setara 12,15 g/L KI. Cl⁻ 0,09740 M setara 7,261 g/L KCl.
Sebanyak 0,5000 g campuran NaCl dan KBr dilarutkan dan dititrasi dengan AgNO₃ 0,1000 M (metode Mohr) sampai 58,40 mL. Hitung % NaCl dan % KBr, dengan anggapan sampel hanya berisi kedua garam itu. Anggap volume sudah dikoreksi terhadap blanko. Gunakan 58,44 dan 119,00 g/mol untuk NaCl dan KBr. ||| NaCl 37,6 %; KBr 62,4 %
Mengapa satu perubahan warna kromat kurang memadai untuk menentukan dua kadar dalam campuran iodida dan klorida? Apa keuntungan mengikuti potensial elektrode perak? ||| Satu ambang kromat hanya menyediakan satu pembacaan dan permukaan AgI dapat mengganggu warna. Rekaman potensial dapat memperlihatkan dua daerah curam bila keduanya terpisah.
@taklangsung [P] Sebanyak 0,3000 g campuran yang hanya berisi KCl dan KBr menghasilkan 0,5200 g endapan AgCl + AgBr. Hitung % KCl dan % KBr. Berapa faktor pembesar galat penimbangan endapan terhadap massa KBr? Gunakan massa molar KCl 74,548, KBr 119,002, AgCl 143,318 dan AgBr 187,772 g/mol. Anggap massa awal tepat dan hitung pembesaran galat mutlak. ||| KCl 45,1 %; KBr 54,9 %; faktor gravimetri 1,9225 dan 1,5779, pembesar 1/(1,9225 − 1,5779) = 2,90
Mengapa analisis tidak langsung Cl⁻/Br⁻ dari mol dan massa tetap memberi hasil yang benar walaupun bromida dan klorida membentuk kristal campuran? ||| Jumlah ion perak dan massa endapan tetap aditif selama pengendapan kuantitatif, perbandingan Ag dengan halida tetap 1 : 1 dan padatan bebas pengotor. Pembagian kedua halida antarkristal tidak mengubah kedua total.

## Subbab 10.5: Metode Mohr

Hitung [Ag⁺] saat Ag₂CrO₄ mulai mengendap bila [CrO₄²⁻] = 0,0010 M, dan galat (%) untuk 2,00 mmol Cl⁻ dalam 80 mL. Gunakan konsentrasi kromat bebas dan hitung galat pada awal pengendapan saja. ||| [Ag⁺] = 3,5 × 10⁻⁵ M; [Cl⁻] = 5,2 × 10⁻⁶ M; galat +0,118 %
Titrasi 0,2500 g sampel memerlukan 32,15 mL AgNO₃ 0,1012 M dengan kromat; blanko indikator 0,10 mL. Hitung % Cl. ||| 45,99 %
@mohrph [P] Pada pH 5,5, berapa fraksi kromat yang berbentuk CrO₄²⁻ (p*K*a HCrO₄⁻ 6,51)? Hitung galat titik akhir untuk kromat total 0,0025 M dan 2,50 mmol Cl⁻ dalam 100 mL. Abaikan dikromat, kompleks perak dan jumlah Ag₂CrO₄ yang diperlukan agar warna terlihat. ||| Fraksi 0,0890 dan [Ag⁺] 7,34 × 10⁻⁵ M. Galat +0,284 %.
Mengapa amonia bebas dapat membuat hasil klorida pada metode Mohr terlalu tinggi? ||| Sebagian perak masuk ke kompleks amonia. Lebih banyak perak harus ditambahkan untuk mencapai konsentrasi Ag⁺ bebas yang diperlukan oleh kromat.
Dalam prosedur Mohr yang memakai suspensi CaCO₃ untuk blanko, kondisi apa yang perlu disamakan dan apa kegunaan CaCO₃? ||| Samakan volume, pH, jumlah kromat dan corak akhir. Air dan CaCO₃ harus bebas klorida. Suspensi meniru latar putih AgCl, tetapi tidak mereproduksi kesetimbangan AgCl.
Mengapa perubahan warna Mohr sulit diamati bila mula-mula ada Ag⁺ berlebih dalam labu dan NaCl di buret? Bagaimana membalik urutan pengukuran agar kadar perak tetap dapat ditentukan? ||| Ag₂CrO₄ langsung mengendap pada awal titrasi karena Ag⁺ berlebih, dan berubah lambat menjadi AgCl; tambahkan NaCl baku berlebih lalu titrasi balik sisa Cl⁻ dengan AgNO₃ memakai kromat
@amonium [P] Pada awal pengendapan Ag₂CrO₄ dalam sampel air limbah, amonia total 0,0500 M dan kromat total 0,00250 M. Terdapat 2,50 mmol klorida awal dalam volume akhir 100 mL. Ikuti model Contoh 10.13 dengan p*K*a NH₄⁺ = 9,25 dan p*K*a HCrO₄⁻ = 6,51. Hitung [NH₃] bebas, fraksi perak terlarut yang bebas dan galat pada pH 7,0, 7,5 dan 8,0. Untuk pH 7,0–8,0, cari batas atas pH bila galat maksimum +0,50 %. ||| NH₃ bebas 2,79 × 10⁻⁴, 8,63 × 10⁻⁴ dan 2,42 × 10⁻³ M. Fraksi Ag⁺ 0,349, 0,0661 dan 0,00966. Galat +0,260 %, +1,360 % dan +9,186 %. Batas pH sekitar 7,224.
Dengan kromat 0,0050 M, pada pH berapa Ag₂O mulai mengendap ketika [Ag⁺] mencapai nilai titik akhir ([Ag⁺][OH⁻] = 2,0 × 10⁻⁸)? Anggap angka kromat menyatakan konsentrasi bebas. ||| [Ag⁺] = 1,55 × 10⁻⁵ M dan pH 11,11

## Subbab 10.6: Metode Volhard

Sebanyak 25,00 mL larutan AgNO₃ dititrasi dengan KSCN 0,0950 M sampai 26,30 mL. Hitung konsentrasi AgNO₃. ||| 0,09994 M
Sebanyak 0,3500 g sampel bromida diasamkan dan diberi 40,00 mL AgNO₃ 0,1000 M. Sisa perak memerlukan 11,25 mL KSCN 0,1000 M. Hitung persen massa Br. Mengapa risiko konversi pada AgBr jauh lebih kecil daripada pada AgCl? ||| 65,64 % Br. Nisbah hasil kali kelarutan AgBr terhadap AgSCN hanya 0,455, sedangkan untuk AgCl sekitar 164. Pada [SCN⁻] yang sama, jauh lebih sedikit Br⁻ dilepaskan.
@volhard [P] Ulangi Contoh 10.16 untuk [Fe³⁺] bebas 0,100 M dengan [FeSCN²⁺] pada ambang warna 6,4 × 10⁻⁶ M. Kedua padatan tetap ada. Hitung [Cl⁻], sumbangan konversi dan galat total model sebelum koreksi blanko untuk 3,832 mmol klorida dalam 100 mL. Mengapa tanda kedua galat dapat berbeda? ||| [SCN⁻] = 5,97 × 10⁻⁸ M dan [Cl⁻] = 9,77 × 10⁻⁶ M. Konversi sekitar −0,0255 %. Galat total +0,00570 % karena [Ag⁺] tersisa lebih besar daripada jumlah tiga suku yang dikurangkan.
Sebanyak 10,00 mL larutan yang mengandung I⁻ ditambah 25,00 mL AgNO₃ 0,0500 M, lalu tawas besi(III) dan dititrasi dengan KSCN 0,0400 M sampai 8,60 mL. Hitung [I⁻]. Mengapa tawas besi baru ditambahkan setelah AgNO₃? ||| 0,09060 M. Fe³⁺ dapat mengoksidasi I⁻. Pengendapan AgI lebih dahulu menekan [I⁻] bebas sehingga gangguan berkurang.
Beri dua contoh anion yang dapat mengganggu Mohr tetapi cenderung kurang mengganggu Volhard dalam asam. Jelaskan pengaruh protonasi. ||| Karbonat dan fosfat. Protonasi menurunkan konsentrasi CO₃²⁻ dan PO₄³⁻ yang dapat membentuk garam perak. Besar gangguan tetap bergantung pada pH dan kadar.
Mengapa oksida nitrogen harus diusir dari larutan paduan perak dalam HNO₃ sebelum titrasi Volhard? ||| Nitrit dalam suasana asam dapat bereaksi dengan tiosianat dan menghasilkan warna yang mengganggu pengenalan kompleks FeSCN²⁺.
@balik [P] Sampel diperkirakan mengandung 2,0 mmol Cl⁻ dan dianalisis dengan metode Volhard (AgNO₃ 0,1000 M dan KSCN 0,1000 M, masing-masing ±0,1 %; pipet ±0,03 mL; buret ±0,02 mL). Bandingkan ketidakpastian relatif hasil bila AgNO₃ yang ditambahkan 25,00 mL dan 50,00 mL. Mana yang kamu pilih? Tafsirkan besaran ± sebagai ketidakpastian baku yang saling bebas dan ketidakpastian buret sebagai ketidakpastian volume yang dikeluarkan. ||| 25,00 mL: KSCN 5,00 mL, ±0,22 %; 50,00 mL: KSCN 30,00 mL, ±0,34 %; pilih 25,00 mL (25 % berlebih)
Pada titrasi langsung Ag⁺ dengan SCN⁻, warna merah muncul lalu hilang lagi ketika labu dikocok. Jelaskan dan sebutkan akibatnya bila analis berhenti pada warna pertama. ||| AgSCN menyerap Ag⁺ berlebih di permukaannya sebelum titik ekuivalen; SCN⁻ yang membentuk FeSCN²⁺ setempat kemudian bereaksi dengan Ag⁺ yang dilepaskan saat dikocok. Berhenti pada warna pertama memberi titik akhir terlalu dini (hasil perak terlalu rendah)

## Subbab 10.7: Metode Fajans

Sebanyak 20,00 mL larutan KCl dititrasi dengan AgNO₃ 0,0500 M memakai diklorofluoresein sampai 18,75 mL. Hitung konsentrasi KCl dalam g/L. Gunakan massa molar KCl 74,55 g/mol. ||| 3,49453 g/L sebelum pembulatan akhir atau 3,49 g/L pada tiga angka penting.
Jelaskan perubahan muatan permukaan AgCl selama titrasi klorida dengan Ag⁺ dan hubungannya dengan perubahan warna fluoresein. ||| Ketika Cl⁻ berlebih, permukaan cenderung negatif dan anion zat warna lebih banyak di larutan. Ketika Ag⁺ berlebih, permukaan cenderung positif dan adsorpsi zat warna membuat endapan merah muda.
Mengapa eosin lebih lazim dipilih untuk bromida daripada klorida dalam metode Fajans klasik? ||| Eosin dapat teradsorpsi terlalu dini pada AgCl sehingga klorida terhitung terlalu rendah. Pada AgBr, bromida lebih sukar digeser dalam kondisi kerja yang sesuai.
Indikator Fajans mana yang kamu pilih untuk titrasi klorida pada pH 5? Pada pH 8? Jelaskan. Bandingkan fraksi bentuk aktif menurut model Contoh 10.19. ||| Pada pH 5, fraksi fluoresein 0,038 dan diklorofluoresein 0,909. Pilih diklorofluoresein. Pada pH 8 fraksinya 0,975 dan 0,9999 sehingga keduanya dapat dipertimbangkan.
@fajans [P] Sebanyak 0,1532 g KBr murni dititrasi dengan AgNO₃ memakai eosin sampai 25,94 mL. Hitung konsentrasi AgNO₃, lalu jelaskan mengapa pembakuan ini cocok bila AgNO₃ akan dipakai untuk bromida dengan metode Fajans. Gunakan massa molar KBr 119,00 g/mol. ||| 0,04963 M. Jika jenis endapan, pH, jumlah indikator dan volume titrasi sebanding, bias relatif pembakuan dan sampel dapat saling mengimbangi.
Mengapa dekstrin ditambahkan pada titrasi Fajans? ||| dekstrin melindungi koloid AgX dari penggumpalan sehingga luas permukaan tetap besar dan perubahan warna di permukaan terlihat jelas
@indikator [P] Dalam model dua bentuk Contoh 10.19, hitung fraksi aktif fluoresein dan diklorofluoresein pada pH 6,5. Gunakan p*K*a efektif 6,4 dan 4,0. Untuk penetapan klorida, mana yang fraksinya lebih stabil terhadap sedikit perubahan pH? Jelaskan. ||| 0,557 dan 0,99685. Diklorofluoresein hampir seluruhnya dalam bentuk aktif menurut model. Fluoresein dekat titik tengah peralihan sehingga fraksinya lebih peka terhadap pH.
Endapan AgBr (massa jenis 6,47 g/cm³) berupa butiran kubus 0,10 µm. Hitung luas permukaan per gram. Berapa kali lebih besar dibanding butiran 5 µm? ||| 9,3 m²/g; 50 kali
Mengapa banyaknya NO₃⁻ dari titran AgNO₃ tidak dengan sendirinya menghalangi adsorpsi anion zat warna pada AgCl positif? ||| Muatan listrik menarik kedua anion. Afinitas khusus terhadap permukaan juga menentukan adsorpsi. Nitrat umumnya tertahan lebih lemah daripada indikator yang sesuai.

## Subbab 10.8: Penerapan: klorida dalam air, garam, dan makanan

Sebanyak 50,00 mL air payau dititrasi dengan AgNO₃ 0,0282 M (metode Mohr) sampai 21,45 mL; blanko 0,15 mL. Hitung klorida dalam mg/L. Anggap kebutuhan titran setelah blanko seluruhnya berasal dari klorida. Jika ada bromida, bagaimana sebaiknya hasil dilaporkan? ||| 426 mg/L. Bila ada bromida yang ikut bereaksi, laporkan halida tertitrasi sebagai klorida setara.
Sebanyak 2,000 g keju dianalisis dengan Volhard. Sesudah pengolahan sampel dengan 25,00 mL AgNO₃ 0,1000 M dan pemisahan AgCl, sisa perak memerlukan 13,30 mL KSCN 0,1000 M. Anggap blanko sudah dikoreksi. Hitung persen massa klorida yang dinyatakan sebagai NaCl. ||| 3,42 %
Sebanyak 10,00 mL cairan infus KCl diencerkan menjadi 100,0 mL. Alikuot 25,00 mL memerlukan 20,10 mL AgNO₃ 0,1000 M (metode Fajans). Hitung kadar KCl dalam % b/v. Gunakan massa molar KCl 74,55 g/mol dan anggap KCl satu-satunya sumber klorida. ||| 5,994 %
Salinitas air laut dahulu dihitung dari klorinitas Cl (‰) dengan S = 1,80655 Cl. Bila klorinitas 19,35 ‰, berapa salinitasnya? Apa yang sebenarnya diukur dengan titrasi perak pada air laut? ||| 34,96 pada skala historis. Titrasi mengukur kebutuhan perak untuk mengendapkan halida yang bereaksi, termasuk bromida dan iodida.
@yodium [P] Dalam 1 kg garam terdapat 50 mg KIO₃ dan sisanya NaCl. (a) Hitung batas atas galat relatif NaCl jika seluruh IO₃⁻ ikut mengendap secara 1 : 1 dengan Ag⁺. (b) Pada titrasi Mohr atas 1,000 g garam dengan AgNO₃ 0,5000 M dalam volume akhir 100 mL, kromat bebas 0,0025 M. Uji apakah AgIO₃ sudah jenuh pada awal pengendapan Ag₂CrO₄. Gunakan massa molar KIO₃ 214,0 g/mol dan *K*sp AgIO₃ 3,1 × 10⁻⁸. ||| Batas atas +0,00137 %. Hasil kali ion AgIO₃ sekitar 5,12 × 10⁻¹¹, lebih kecil daripada *K*sp. Model tidak memprediksi pengendapan AgIO₃ pada ambang itu.
Pilih metode argentometri untuk: (a) klorida dalam air sumur netral yang jernih; (b) klorida dalam sampel asam yang mengandung fosfat; (c) bromida dalam sediaan obat yang jernih; (d) klorida dalam limbah berwarna gelap. Jelaskan singkat. ||| (a) Mohr; (b) Volhard (balik, AgCl disaring); (c) Fajans dengan eosin; (d) potensiometri dengan elektrode perak (atau Volhard setelah pengenceran bila warnanya cukup hilang)
@salinitas [P] Sebanyak 5,00 mL air laut bermassa jenis 1,024 g/mL memerlukan 18,10 mL AgNO₃ 0,1500 M. Seperti Contoh 10.23, bandingkan klorida setara dengan klorinitas berdasarkan massa perak dan hitung kedua taksiran salinitas historis. Jika ketidakpastian baku volume titran 0,02 mL, apakah sumbangan ini saja memenuhi sasaran ketidakpastian 0,003 pada salinitas? ||| Klorida setara 18,798 g/kg memberi 33,960. Klorinitas konvensional 18,791 g/kg memberi 33,948. Sumbangan buret sekitar 0,038, melebihi sasaran.
Mengapa titrasi perak pada air laut disebut menentukan "klorinitas", bukan kadar klorida? ||| Perak bereaksi juga dengan Br⁻ dan I⁻. Klorinitas konvensional ditetapkan dari kebutuhan massa perak per massa air laut sehingga tidak mengukur klorida secara selektif.
"""

def validate(s):
    questions = [x for x in s.splitlines() if '|||' in x]
    tags = re.findall(r'^@(\w+) \[P\] ', s, re.M)
    if (len(questions) != 63 or s.count('## Subbab ') != 8
        or any(x.count('|||') != 1 or not all(t.strip() for t in x.split('|||')) for x in questions)
        or s.count('[P]') != SNAPSHOT.count('[P]')
        or tags != ['rencana', 'aktivitas', 'kompleks', 'kurva', 'gran', 'encer', 'galatpag', 'campuran', 'taklangsung', 'mohrph', 'amonium', 'volhard', 'balik', 'fajans', 'indikator', 'yodium', 'salinitas']):
        raise ValueError('Periksa struktur bank soal Bab 10. Berkas lama tetap utuh.')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--hitung',action='store_true')
    args = parser.parse_args()
    validate(SNAPSHOT)
    BANK.parent.mkdir(parents=True,exist_ok=True)
    try:
        with BANK.open('x',encoding='utf-8',newline='\n') as out:
            out.write(SNAPSHOT)
        print('Bank soal revisi dipulihkan.')
    except FileExistsError:
        current = BANK.read_text(encoding='utf-8')
        validate(current)
        print('Bank soal dipertahankan tanpa ditulis ulang.')
        if current != SNAPSHOT:
            print('Ada suntingan lokal. Hitungan audit mengacu pada data versi revisi yang disertakan.')
    if args.hitung:
        runpy.run_path(str(ROOT / 'audit' / 'akun-B' / 'hitung10.py'),run_name='__main__')

if __name__ == '__main__':
    main()
