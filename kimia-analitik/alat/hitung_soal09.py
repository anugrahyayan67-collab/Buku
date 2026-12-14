#!/usr/bin/env python3
"""Pulihkan bank soal Bab 9 bila hilang. Pertahankan suntingan yang sudah ada.
Tambahkan --hitung untuk mencetak pembanding numerik pada versi audit.
Untuk menyusun z-akhir.md setelah penyuntingan, jalankan python3 alat/soal.py bab09.
"""
from pathlib import Path
import argparse, re, runpy
ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "bab09" / "_soal.txt"
SNAPSHOT = r"""## Subbab 9.1: Indikator asam–basa

> Gunakan massa atom pada Lampiran A dan p*K*a pada Lampiran C, kecuali bila soal memberi nilai tersendiri. Untuk larutan air pada 25 °C gunakan *K*w = 1,0 × 10⁻¹⁴. Anggap volume aditif dan koefisien aktivitas sama dengan satu. Untuk galat indikator gunakan volume pada pH akhir dan pertahankan pengaruh pengenceran. Angka tambahan pada kunci dipertahankan untuk membandingkan perhitungan. Sesuaikan pembulatan hasil pengukuran dengan ketelitian datanya. Soal bertanda **[P]** dibahas di akhir bab.

Biru bromtimol mempunyai p*K*In 7,1 (kuning → biru). Hitung fraksi bentuk biru pada pH 6,1; 6,6; 7,1; 7,6; dan 8,1. ||| 0,091; 0,240; 0,500; 0,760; 0,909
Anggap perubahan warna mulai tampak ketika fraksi bentuk basa mencapai 10 % dan dianggap selesai pada 90 %. Berapa lebar selang pH ini? Bandingkan dengan aturan p*K*In ± 1. ||| pH berubah dari p*K*In − log 9 ke p*K*In + log 9, lebar 1,91 satuan, mendekati 2 satuan pada aturan ± 1
Pada titrasi 2,50 mmol asam monoprotik, analis menambahkan 0,15 mL fenolftalein 1,0 mg/mL (318,32 g/mol). Jika tiap molekul indikator mengikat paling banyak dua OH⁻, hitung batas atas konsumsi OH⁻ oleh indikator sebagai persentase kebutuhan stoikiometris analit. ||| 0,150 mg setara dengan 0,000471 mmol indikator. Kebutuhan maksimum 0,000942 mmol OH⁻ atau 0,038 %.
Dua analis memakai jumlah fenolftalein yang berbeda untuk volume sampel yang sama. Mengapa keduanya bisa melihat merah muda pertama pada pH yang berbeda? Mengapa pengaruh ini biasanya lebih kecil pada indikator dua warna? ||| Mata perlu konsentrasi minimum bentuk berwarna. Semakin banyak indikator, semakin kecil fraksi yang diperlukan. Pada indikator dua warna, corak terutama ditentukan oleh nisbah kedua bentuk selama keduanya masih terlihat.
HIn berwarna merah dan In⁻ kuning. Jika p*K*In = 5,0, pada pH berapa konsentrasi keduanya sama? Perkirakan rentang perubahannya. Apakah pada pH itu kedua warna pasti tampak sama kuat? ||| pH 5,0 dengan rentang kira-kira 4,0–6,0. Kekuatan warna juga bergantung pada daya serap tiap bentuk dan kepekaan mata.
@indik [P] Sebanyak 25,00 mL NH₃ 0,1000 M dititrasi dengan HCl 0,1000 M memakai hijau bromkresol (p*K*In 4,7; biru → kuning). Analis berhenti ketika 30 % indikator telah berubah ke bentuk kuning. (a) Pada pH berapa titrasi dihentikan? (b) Hitung galat titrasinya. (c) Bila ia menunggu sampai 90 % kuning, berapa galatnya? Gunakan p*K*In = 4,70 untuk seluruh hitungan ini dan abaikan jumlah asam yang dipakai indikator. ||| (a) pH = 4,7 + log(0,7/0,3) = 5,07; (b) +0,0104 %; (c) pH 3,75, galat +0,359 %

## Subbab 9.2: Titrasi asam kuat dan basa kuat

Sebanyak 50,00 mL HCl 0,0200 M dititrasi dengan NaOH 0,0400 M. Hitung pH pada 0; 10,00; 24,00; 25,00; 26,00; dan 30,00 mL. ||| 1,70; 2,00; 3,27; 7,00; 10,72; 11,40
Sebanyak 50,00 mL HCl dititrasi dengan NaOH yang konsentrasinya sama. Hitung pH pada 99,9 % dan 100,1 % titik ekuivalen untuk konsentrasi 0,1; 0,01; dan 0,001 M. Bagaimana perubahan lompatannya? ||| Pada 0,1 M diperoleh 4,30 → 9,70, pada 0,01 M 5,30 → 8,70 dan pada 0,001 M 6,28 → 7,72. Penyusutan sekitar dua satuan per pengenceran sepuluh kali mulai menyimpang ketika ionisasi air berarti.
Pada 50 °C, gunakan p*K*w = 13,28 dari Lampiran C. Berapa pH pada ekuivalen titrasi HCl dengan NaOH? Apakah larutan itu asam? ||| pH 6,64. Larutan netral karena [H⁺] = [OH⁻].
Sebanyak 25,00 mL HCl 0,1000 M dititrasi dengan NaOH 0,1000 M. Hitung galat bila titik akhir pada pH 4,0 (jingga metil) dan pada pH 10,0 (timolftalein). ||| −0,1998 % dan +0,2002 %. Selisih kecil pada nilai mutlaknya berasal dari perbedaan volume akhir.
Sebanyak 25,00 mL KOH 0,1000 M dititrasi dengan HCl 0,0500 M. Hitung pH pada 0; 25,00; 50,00; dan 60,00 mL. ||| 13,00; 12,40; 7,00; 2,23
Dua labu berisi volume dan jumlah mol yang sama dari HCl dan asam asetat. Keduanya dititrasi dengan NaOH yang sama. Mengapa kurvanya hampir berimpit setelah cukup banyak basa berlebih? ||| Pada volume titran yang sama, kelebihan formal OH⁻ per volume total sama. Hidrolisis asetat makin tertekan ketika [OH⁻] bertambah.

## Subbab 9.3: Titrasi asam lemah dengan basa kuat

Sebanyak 25,00 mL asam format 0,1000 M (p*K*a 3,745) dititrasi dengan NaOH 0,1000 M. Hitung pH pada 0; 5,00; 12,50; 20,00; 24,90; 25,00; 25,10; dan 30,00 mL. ||| 2,38; 3,16; 3,75; 4,35; 6,14; 8,22; 10,30; 11,96
Pada soal sebelumnya, pH di setengah titik ekuivalen berbeda dari p*K*a. Hitung selisihnya dan jelaskan penyebabnya. ||| pH 3,750, lebih tinggi 0,005; asam format cukup kuat sehingga penguraiannya sendiri mengubah [HA] dan [A⁻] dari nilai stoikiometri
Asam laktat 0,0800 M (p*K*a 3,86) dititrasi dengan NaOH 0,0800 M. Hitung pH titik ekuivalen dan pilih indikator. ||| pH 8,23. Biru timol pada peralihan kedua sesuai. Fenolftalein dapat dipakai bila berhenti pada merah muda pucat dan galatnya memenuhi syarat.
Asam borat 0,1000 M (p*K*a 9,24) dititrasi dengan NaOH 0,1000 M. Hitung pH pada 99,6 % dan 100,4 % titik ekuivalen. Apakah titrasi ini layak dengan indikator? ||| 10,92 → 11,01. Perubahan 0,09 terlalu kecil untuk membedakan kedua volume secara visual dengan indikator biasa. Pembentukan kompleks dengan manitol dapat memperkuat keasaman efektif.
Mengapa pH di daerah penyangga titrasi asam asetat hampir tidak bergantung pada konsentrasi, sedangkan pH awal dan pH titik ekuivalen bergantung? ||| Di bagian tengah penyangga, pengenceran hampir tidak mengubah nisbah asetat terhadap asam asetat. Sebaliknya, [H⁺] awal dan [OH⁻] pada ekuivalen masing-masing bergantung pada konsentrasi asam dan garam melalui kesetimbangan dengan air.
@lemah [P] Tiga alikuot asam asetat, masing-masing 25,00 mL, berkonsentrasi 0,1000 M, 0,0100 M dan 0,00100 M. Untuk setiap alikuot gunakan NaOH yang konsentrasinya sama dengan asam. Hitung pH ekuivalen dan kenaikan pH dari 99,8 % ke 100,2 % volume ekuivalen. Jika merah muda pertama teramati pada pH 8,30, pada konsentrasi mana galat mutlak melampaui 0,20 %? ||| Urutan dari pekat ke encer. pH ekuivalen 8,73, 8,23 dan 7,73. Kenaikan 2,55, 1,57 dan 0,72. Galat −0,0246 %, +0,0112 % dan +0,3702 %. Hanya 0,00100 M melampaui batas.

## Subbab 9.4: Titrasi basa lemah dengan asam kuat

Sebanyak 25,00 mL Tris 0,1000 M (p*K*a Tris-H⁺ 8,07) dititrasi dengan HCl 0,1000 M. Hitung pH pada 0; 12,50; 24,90; 25,00; 25,10; dan 30,00 mL. ||| 10,53; 8,07; 5,68; 4,69; 3,70; 2,04
Untuk Tris pada soal 19, pilih indikator pembakuan HCl. Apa yang terjadi jika analis menghentikan titrasi ketika warna fenolftalein hilang? ||| Hijau bromkresol mencakup pH 4,69. Merah metil juga dapat dipertimbangkan. Fenolftalein memudar sewaktu Tris masih menyangga larutan sehingga volume HCl terlalu kecil.
Hitung pH awal dan pH setengah titik ekuivalen untuk titrasi 25,00 mL metilamina 0,1000 M dengan HCl 0,1000 M (p*K*a CH₃NH₃⁺ 10,64). Mengapa pH di setengah titik ekuivalen tidak tepat 10,64? ||| 11,81 dan 10,63; metilamina cukup kuat sebagai basa sehingga reaksinya dengan air mengubah perbandingan [B]/[BH⁺] (cerminan asam kloroasetat)
Anilin 0,0500 M (p*K*a anilinium 4,60) dititrasi dengan HCl 0,0500 M. Hitung pH pada 98 %, 100 %, dan 102 % titik ekuivalen. Apakah titrasi ini layak dalam air? ||| 3,25, 3,11 dan 2,97. Perubahan hanya 0,27 satuan sebelum pembulatan. Titik akhir visual dalam air sulit ditetapkan dengan teliti.
Mengapa kurva NH₃ dengan HCl dan asam asetat dengan NaOH pada Gambar 9.2 dan 9.1 saling mencerminkan terhadap pH 7? Syarat apa yang dipakai? ||| Pada 25 °C dengan tetapan buku, p*K*b NH₃ = p*K*a asam asetat = 4,756. Untuk volume dan konsentrasi yang berpadanan, [H⁺] bertukar peran dengan [OH⁻]. Jumlah kedua pH ialah 14.
Amonia dapat bereaksi cukup jauh dengan asam asetat. Mengapa untuk menentukan kadar amonia secara visual kita tetap lebih mudah memakai HCl? ||| Untuk asam asetat, K ≈ 3,1 × 10⁴. Kedua pasangan konjugat menyangga perubahan pH di sekitar ekuivalen. HCl memindahkan proton lebih tuntas dan memberi perubahan lebih curam.

## Subbab 9.5: Memilih indikator dan galat indikator

Asam asetat 0,0500 M dititrasi dengan NaOH 0,0500 M (konsentrasi garam di titik ekuivalen 0,0250 M). Hitung galat bila titik akhir pada pH 7,0; 8,0; 9,0; dan 10,0. ||| −0,5669 %, −0,0530 %, +0,0343 % dan +0,4002 %
Asam format 0,1000 M dititrasi dengan NaOH 0,1000 M memakai merah metil (titik akhir pH 5,5). Hitung galatnya. ||| −1,73 %
Asam borat 0,1000 M dititrasi dengan NaOH 0,1000 M. Hitung galat pada pH akhir 10,50 dan 11,00. Hubungkan dengan kesulitan memilih warna akhir pada soal 16. ||| −4,59 % dan +0,295 %. Ada pH yang tepat untuk ekuivalen, tetapi perubahan warna yang kecil di daerah landai dapat mewakili selisih volume yang besar.
NH₃ 0,0500 M dititrasi dengan HCl 0,0500 M (garam 0,0250 M di titik ekuivalen). Hitung galat dengan titik akhir pH 4,0; 5,0; dan 6,0. ||| +0,4002 %, +0,0343 % dan −0,0530 %
@pilih [P] Pada titrasi asam asetat 0,1000 M dengan NaOH 0,1000 M, tentukan rentang pH akhir yang memberi galat antara −0,10 % dan +0,10 %. Rentang indikator mana dalam tabel subbab 9.1 yang seluruhnya masuk? Bagaimana jika kita memakai fenolftalein? ||| pH 7,751–9,704. Peralihan kedua biru timol (8,0–9,6) masuk seluruhnya. Fenolftalein (8,3–10,0) sesuai pada merah muda pucat, tetapi pH 10,0 sudah terlalu tinggi.
Mengapa campuran merah metil dan hijau bromkresol dalam perbandingan yang tepat dapat memudahkan pengamatan titik akhir? ||| Di dekat corak kelabu, perubahan kecil pada komposisi warna mudah terlihat. Kontras ini membantu mata mengenali titik akhir tanpa mengubah kemiringan kurva titrasi.

## Subbab 9.6: Persamaan induk kurva titrasi

Dengan persamaan induk, hitung volume NaOH 0,1000 M yang membawa 25,00 mL asam benzoat 0,0500 M ke pH 3,50; 4,20; 5,00; dan 9,00. ||| 1,99 mL; 6,22 mL; 10,78 mL; 12,50 mL
Hitung volume HCl 0,1000 M yang membawa 25,00 mL NH₃ 0,1000 M ke pH 10,0; 9,244; 7,0; dan 4,0. ||| 3,702 mL; 12,493 mL; 24,858 mL; 25,050 mL
Tuliskan neraca muatan untuk titrasi H₂A dengan NaOH dan tunjukkan bagaimana ia menghasilkan persamaan induk dengan *n̄* = α₁ + 2α₂. ||| [Na⁺] + [H⁺] = [OH⁻] + [HA⁻] + 2[A²⁻]. Kalikan dengan volume total. Dengan Δ = [H⁺] − [OH⁻] diperoleh *V* = *V*a(*C*a *n̄* − Δ)/(*C*b + Δ).
@induk [P] Campuran 25,00 mL berisi HCl 0,0500 M dan asam asetat 0,0500 M dititrasi dengan NaOH 0,1000 M. Dengan persamaan induk, hitung volume pada pH 2,0; 3,0; 4,756; dan 8,7. Di mana titik ekuivalen pertama dan kedua? ||| 9,11, 12,34, 18,74 dan 25,00 mL. Volume formal 12,50 dan 25,00 mL. Di sekitar 12,50 mL, ionisasi asam asetat mengaburkan perubahan akibat habisnya kelebihan HCl.
Mengapa persamaan induk tidak memerlukan pemilihan "daerah" kurva? ||| Neraca muatan dan massa yang sama berlaku di sepanjang kurva. Pada setiap pH, fraksi spesies dan kontribusi air dihitung bersama. Jika ada reaksi lain, spesiesnya harus ikut diperhitungkan.
Hitung dengan persamaan induk perubahan volume ketika pH berubah dari 8,72 ke 8,73 pada titrasi Contoh 9.4. Apa artinya bagi kemiringan kurva di titik ekuivalen? ||| Δ*V* = 0,0002459 mL. Kemiringan rata-rata setempat sekitar 40,7 satuan pH per mL. Dua titik ini belum membuktikan letak kemiringan maksimum.

## Subbab 9.7: Asam poliprotik dan campuran

Sebanyak 25,00 mL H₃PO₄ 0,0500 M dititrasi dengan NaOH 0,1000 M. Hitung pH pada 0; 6,25; 12,50; 18,75; 25,00; dan 37,50 mL. ||| 1,81; 2,35; 4,72; 7,20; 9,64; 12,11
Asam ftalat 0,1000 M (p*K*a 2,950 dan 5,408), 25,00 mL, dititrasi dengan NaOH 0,1000 M. Hitung pH pada titik ekuivalen pertama dan kedua, dan pH pada 24 dan 26 mL. Titik ekuivalen mana yang dapat dipakai? ||| Pada ekuivalen pertama dan kedua diperoleh 4,18 dan 8,97. Dari 24 ke 26 mL pH hanya naik dari 4,02 ke 4,34. Pilih titik kedua dengan fenolftalein.
Hitung massa asam tartrat (H₂C₄H₄O₆) dalam 25,00 mL anggur yang memerlukan 14,60 mL NaOH 0,1000 M sampai fenolftalein, dengan anggapan seluruh keasaman berasal dari asam tartrat. Nyatakan dalam g/L. Gunakan massa molar 150,09 g/mol dan anggap kedua proton tertitrasi. ||| 109,6 mg; 4,38 g/L
Sebanyak 25,00 mL campuran HCl dan H₃PO₄ dititrasi dengan NaOH 0,1000 M. Titik akhir hijau bromkresol 21,40 mL, timolftalein 30,65 mL (dari awal). Hitung konsentrasi kedua asam. Anggap kedua titik akhir mewakili ekuivalen fosfat pertama dan kedua setelah HCl dinetralkan. ||| H₃PO₄ 0,03700 M; HCl 0,04860 M
@fosfat [P] Sebanyak 25,00 mL campuran H₃PO₄ dan NaH₂PO₄ dititrasi dengan NaOH 0,1000 M: titik akhir pertama (pH 4,7) 12,00 mL dan kedua (pH 9,7) 30,00 mL dari awal. Hitung mmol masing-masing. Anggap kedua volume mewakili ekuivalen stoikiometris. Nilai pH hanya petunjuk pengamatan. ||| H₃PO₄ 1,200 mmol; NaH₂PO₄ 0,600 mmol
Sebanyak 25,00 mL asam oksalat 0,1000 M (p*K*a 1,250 dan 4,266) dititrasi dengan NaOH 0,1000 M. Hitung pH pada 24,00 dan 26,00 mL. Mengapa selisih p*K*a sekitar tiga belum menjamin titik akhir pertama mudah dilihat? ||| pH 2,73 dan 3,13. Hanya ada kenaikan 0,40 karena banyak H⁺ bebas dan tahap kedua sudah menyumbang oksalat di sekitar volume pertama.

## Subbab 9.8: Campuran karbonat: metode dua indikator

Lima sampel 25,00 mL dititrasi dengan HCl 0,1000 M dengan fenolftalein (*V*F) lalu jingga metil (*V*J, dari awal): (a) 15,20 dan 15,20 mL; (b) 12,00 dan 24,00 mL; (c) 0 dan 18,40 mL; (d) 16,10 dan 22,60 mL; (e) 6,40 dan 21,80 mL. Tentukan komposisi masing-masing. Gunakan model Warder dengan hanya tiga komponen formal yang dibahas di subbab 9.8. ||| (a) hanya OH⁻: 1,520 mmol; (b) hanya CO₃²⁻: 1,200 mmol; (c) hanya HCO₃⁻: 1,840 mmol; (d) OH⁻ 0,960 mmol, CO₃²⁻ 0,650 mmol; (e) CO₃²⁻ 0,640 mmol, HCO₃⁻ 0,900 mmol
@warder [P] Sebanyak 1,000 g soda kaustik teknis dilarutkan menjadi 250,0 mL. Alikuot 25,00 mL memerlukan 22,96 mL HCl 0,1000 M sampai fenolftalein dan 23,44 mL sampai jingga metil (dari awal). Hitung % NaOH dan % Na₂CO₃. Gunakan massa molar NaOH 39,997 g/mol dan Na₂CO₃ 105,99 g/mol. Abaikan basa lain. ||| NaOH 89,91 %; Na₂CO₃ 5,09 %
Dalam model Warder, mengapa *V*F > ½*V*J menyingkirkan HCO₃⁻ sebagai komponen formal awal tanpa mengharuskan [HCO₃⁻] tepat nol? ||| Ada kelebihan OH⁻ yang mengubah HCO₃⁻ menjadi CO₃²⁻. Kesetimbangan karbonat dengan air tetap memungkinkan sedikit HCO₃⁻.
Metode Winkler: alikuot pertama 25,00 mL memerlukan 30,40 mL HCl 0,1000 M sampai jingga metil. Alikuot kedua ditambah BaCl₂ berlebih, lalu memerlukan 6,00 mL sampai fenolftalein. Hitung mmol OH⁻ dan CO₃²⁻. Bandingkan dengan sampel A Contoh 9.13. Gunakan dua alikuot sama besar dan anggap pengendapan karbonat kuantitatif tanpa kehilangan OH⁻. ||| OH⁻ 0,600 mmol; CO₃²⁻ 1,220 mmol; sama dengan hasil metode dua indikator
Sebanyak 25,00 mL NaHCO₃ 0,0800 M dititrasi dengan HCl 0,1000 M (sistem tertutup). Hitung pH pada 0; 10,00; 19,00; 20,00; dan 21,00 mL. ||| 8,34; 6,35; 5,07; 3,85; 2,66
Mengapa beberapa prosedur memanaskan larutan menjelang titik akhir kedua titrasi karbonat, lalu mendinginkannya sebelum melanjutkan titrasi? ||| CO₂ yang lepas mengurangi penyanggaan. Pendinginan mengembalikan kondisi pengamatan indikator. Sesudah gas keluar, neraca karbon tertutup sudah tidak berlaku.

## Subbab 9.9: Larutan baku asam dan basa; gangguan CO₂

Larutan NaOH 0,1000 M menyerap CO₂ sebanyak 0,00200 mol per liter. Hitung kapasitas basanya terhadap fenolftalein dan terhadap jingga metil. Anggap volume tetap dan karbon anorganik tertahan sampai pembacaan. Nyatakan kapasitas dalam mol H⁺ per liter dengan pendekatan stoikiometris. ||| NaOH sisa 0,0960 M + Na₂CO₃ 0,0020 M; fenolftalein 0,0980 M; jingga metil 0,1000 M
Larutan pada soal sebelumnya dibakukan dengan KHP (fenolftalein), lalu dipakai untuk menitrasi HCl dengan jingga metil. Berapa galatnya? Bagaimana bila dipakai untuk asam asetat (fenolftalein)? Gunakan model soal 49. Abaikan kehilangan CO₂ dan galat perubahan warna. ||| Untuk HCl diperoleh −2,0 %. Untuk asam asetat diperoleh 0 % dari perbedaan kapasitas saja.
Sebanyak 0,8234 g KHP memerlukan 38,62 mL NaOH. Hitung konsentrasi NaOH. Mengapa KHP lebih disukai daripada asam oksalat dihidrat untuk pembakuan NaOH? Gunakan massa molar KHP 204,22 g/mol dan anggap NaOH bebas karbonat. ||| 0,1044 M; KHP tidak higroskopis, tidak kehilangan air hidrat, dan massa molarnya besar sehingga galat penimbangan relatif kecil
Sebanyak 0,4123 g Tris memerlukan 33,85 mL HCl dengan merah metil. Hitung konsentrasi HCl. Gunakan massa molar Tris 121,14 g/mol dan anggap titik akhir berimpit dengan ekuivalen. ||| 0,1005 M
@didih [P] Sertifikat suatu larutan HCl didih tetap yang dikumpulkan pada 760 mmHg menyatakan kadar HCl 20,222 % b/b. Gunakan nilai untuk lot ini dan massa molar HCl 36,458 g/mol. Berapa massa larutan yang diperlukan untuk membuat 1,000 L HCl 0,1000 M? ||| 18,03 g larutan
Bagaimana pemilihan larutan induk, air pengencer dan wadah penyimpanan membantu menekan kadar karbonat dalam NaOH? ||| Gunakan bagian jernih larutan NaOH pekat karena kelarutan karbonat di dalamnya rendah. Gunakan air rendah CO₂ yang sudah dingin dan simpan dalam wadah polietilena tertutup dengan pelindung terhadap CO₂.

## Subbab 9.10: Penerapan: nitrogen, asam makanan, dan alkalinitas air

Sebanyak 0,2500 g pakan ternak dianalisis dengan Kjeldahl (penangkap asam borat) dan memerlukan 21,35 mL HCl 0,0500 M; blanko 0,12 mL. Hitung % N dan % protein kasar (faktor 6,25). Gunakan 14,007 g/mol untuk N. Laporkan empat angka penting untuk perbandingan hasil hitung. ||| 5,947 % N; 37,17 % protein
Amonia dari 0,8000 g sampel ditangkap dalam 50,00 mL HCl 0,1000 M; sisa asam memerlukan 28,70 mL NaOH 0,1000 M. Hitung % N. Anggap blanko telah dikoreksi dan gunakan 14,007 g/mol untuk N. ||| 3,729 %
@kjeldahl [P] Dua sampel mengandung sumber nitrogen nonprotein yang berbeda, yakni 1,00 g urea atau 1,00 g melamin per 100 g sampel. Hitung kontribusi tiap senyawa terhadap pembacaan protein kasar jika seluruh nitrogennya terukur. Gunakan faktor 6,25 dan massa molar N, urea dan melamin berturut-turut 14,007, 60,06 dan 126,12 g/mol. ||| Urea mengandung 46,64 % N dan menyumbang 2,92 poin persentase. Melamin mengandung 66,64 % N dan menyumbang 4,16 poin persentase.
Sebanyak 25,00 mL cuka diencerkan menjadi 250,0 mL. Alikuot 25,00 mL memerlukan 34,20 mL NaOH 0,1000 M. Hitung kadar asam asetat dalam % b/v. Anggap seluruh keasaman berasal dari asam asetat (60,052 g/mol). ||| 8,22 % b/v
Sebanyak 20,00 g susu segar memerlukan 3,60 mL NaOH 0,1000 M sampai fenolftalein. Nyatakan keasaman sebagai % asam laktat (C₃H₆O₃). Gunakan massa molar 90,08 g/mol dan laporkan sebagai persentase massa ekuivalen asam laktat. ||| 0,162 %
Sebanyak 100,0 mL air dititrasi dengan H₂SO₄ 0,0200 M: 2,40 mL sampai pH 8,3 dan 7,60 mL sampai pH 4,5 (dari awal). Hitung alkalinitas P dan T (mg CaCO₃/L) dan bentuk alkalinitasnya. Hitung dua ekuivalen H⁺ per mol H₂SO₄. Gunakan massa molar CaCO₃ 100,09 g/mol dan model karbonat sederhana. ||| Dalam mg CaCO₃/L diperoleh P = 48,0 dan T = 152,1. Karena P < T/2, kontribusi karbonat 96,1 dan hidrogen karbonat 56,1.
Mengapa hasil Kjeldahl disebut protein kasar? Beri dua contoh sumber nitrogen yang dapat menaikkan hasil dan satu bentuk nitrogen yang perolehannya tidak terjamin tanpa modifikasi metode. ||| Faktor konversi berlaku untuk komposisi protein tertentu. Urea dan garam amonium juga menyumbang nitrogen. Nitrat atau nitrit tidak selalu terukur secara kuantitatif.

## Subbab 9.11: Titrasi dalam pelarut bukan air

Basa B dititrasi dengan HCl dalam air. Pada ekuivalen, konsentrasi formal total B dan BH⁺ ialah 0,0500 M. Jika p*K*a BH⁺ = 4,00, berapa fraksi B bebas? Uji syarat bahwa fraksi bebas harus di bawah 0,1 %. Apakah fraksi itu langsung menyatakan galat volume? ||| B bebas 4,37 %, sehingga syarat fraksi tidak terpenuhi. Pada volume ekuivalen, galat volume tetap nol menurut definisi.
@nonair [P] Sebanyak 0,2856 g KHP dititrasi dengan HClO₄ dalam asam asetat glasial sampai 13,92 mL (kristal violet) pada 22 °C. Hitung konsentrasinya, lalu konsentrasinya pada 27 °C (koefisien muai 0,0011 per °C). Gunakan massa molar KHP 204,22 g/mol, anggap blanko sudah dikoreksi dan simpan lima angka penting untuk membandingkan suhu. ||| 0,10047 M; 0,09992 M
Sampel obat 0,3420 g mengandung basa bebas bermassa molar 347,4 g/mol dengan satu gugus yang menerima proton. Diperlukan 9,77 mL HClO₄ 0,1003 M dalam asam asetat glasial sesudah koreksi blanko. Jika komponen lain tidak bereaksi, hitung kemurniannya. ||| 99,54 % sebelum pembulatan akhir atau 99,5 % sesuai volume titran
Dapatkah urutan kekuatan HClO₄, HCl, H₂SO₄, HBr dan HNO₃ dalam asam asetat glasial ditentukan hanya dari perilakunya dalam air encer? Tinjau pelepasan proton pertama. ||| Tidak. Air meratakan asam kuat menjadi H₃O⁺. Untuk mengurutkannya diperlukan data dalam pelarut yang sama dengan memperhatikan solvasi dan pasangan ion.
Mengapa kadar air perlu dikendalikan saat menitrasi basa dalam asam asetat glasial? Apa gangguan yang mungkin timbul bila amina primer bertemu dengan sisa anhidrida asetat? ||| Air ikut menerima proton dan mengubah medium. Asetilasi dapat mengubah amina menjadi amida yang jauh lebih lemah sebagai basa sehingga hasil dapat terlalu rendah.
Fenol mempunyai p*K*a 9,99 dalam air. Mengapa perubahan pH di sekitar ekuivalen dengan NaOH kurang tajam? Jelaskan apa yang harus diuji bila memakai tetrabutilamonium hidroksida dalam dimetilformamida. ||| Dalam air K ≈ 10⁴ untuk reaksi dengan OH⁻. Dalam pelarut lain solvasi dan kesetimbangan transfer proton berubah. Uji ketajaman titik akhir, blanko, pengaruh air dan perolehan kembali dalam medium tersebut.
"""

def validate(s):
    questions = [x for x in s.splitlines() if '|||' in x]
    tags = re.findall(r'^@(\w+) \[P\] ', s, re.M)
    if (len(questions) != 67 or s.count('## Subbab ') != 11
        or any(x.count('|||') != 1 or not all(t.strip() for t in x.split('|||')) for x in questions)
        or s.count('[P]') != SNAPSHOT.count('[P]')
        or tags != ['indik','lemah','pilih','induk','fosfat','warder','didih','kjeldahl','nonair']):
        raise ValueError('Periksa struktur bank soal Bab 9. Berkas lama tetap utuh.')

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
        runpy.run_path(str(ROOT / 'audit' / 'akun-B' / 'hitung09.py'),run_name='__main__')

if __name__ == '__main__':
    main()
