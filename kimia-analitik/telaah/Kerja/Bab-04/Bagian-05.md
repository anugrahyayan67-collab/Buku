# Kelompok 05 · KL-T03-R1 · §4.9–4.10

Pemeriksa g5. Baca ulang sesudah suntingan, termasuk hubungan Contoh 4.10, 4.15, 5.8, Tabel B.1, C.1 dan D.1. Digunakan kembali audit/putaran2/Bab-04.csv nomor 45–54. Hasil terbatas pada model air ideal 25 °C. Angka antara ditahan untuk uji, jawaban setara yang dibulatkan pada ketelitian data dapat diterima.

## Temuan dan bukti uji ulang

- G05-01 · §4.9. Perbandingan garam besi dengan asam fosfat tidak mengendalikan kadar dan reaksi samping. Ganti dengan penelusuran proton pada air terkoordinasi. Reaksi menjaga muatan +3 dan atom. Persamaan 4.14 berasal dari pembatalan HA dan A⁻. Rerata pKa amonium asetat kini diturunkan dari dua neraca dan dua tetapan. Nilai 7,00 sesuai hampir samanya Ka dan Kb.
- G05-02 · Contoh 4.16. Asetat dan amonium menghasilkan pH 8,88 dan 5,12. Pada Fe, akar kuadrat persamaan hidrolisis memberi x = 0,00543215 M. Sisa Fe³⁺ ≈ 0,004568 M. Uji baru di alat/hitung_bab04.py memberi Q ≈ 2,85 × 10⁻³⁸ atau 14,25 kali Ksp tabel. Larutan lewat jenuh dalam model. Soal dan interpretasi kini membatasi pH 2,27 pada larutan sebelum pengendapan. Kuis 4.9 menyebut pembatasan serupa. Urutan kelima garam dalam kunci cocok dengan perbandingan Ka Fe dan NH₄⁺ serta Kb asetat dan sianida.
- G05-03 · §4.10. Persamaan 4.15 dijabarkan untuk dua tahap, lalu 4.16 dibatasi pada kompleks berinti tunggal dan [L] bebas tetap. Tabel Contoh 4.17 memberi jumlah bobot 75 151 222,29 dan Cu²⁺ bebas 1,33065 × 10⁻¹¹ M, sehingga pH ambang 9,77859. Q meningkat 100 kali dari pH 9 ke 10. Kuis 4.10 menguji batas simpulan. Log β₂ = 7,22, kadar sama pada 10⁻³·⁶¹ M, K₂/K₁ ≈ 3,98. Penyebab struktural tidak dapat ditetapkan hanya dari data ini.
- G05-04 · Gambar 4.7. Dua label lama melintasi kurva. Perbaikan pada alat/gambar/bab04.py membedakan garis, penanda dan posisi label. Periksa PNG semula dan hasil baru dalam abu-abu ukuran baca. Kisi 601 titik dari 6 sampai 0, jumlah lima fraksi diuji satu di setiap titik. Pada p[NH₃] = 1 didapat 0,247779 dan 0,748280. Batas 1,48 menunjukkan dua fraksi terakhir sama. Ketika ligan mendekati nol, suku pangkat positif hilang dan fraksi bebas menuju satu.
- G05-05 · Contoh 4.18 dan soal 52. Skrip semula untuk AgBr dengan amonia mengabaikan pemakaian ligan. Kedua skrip kini memakai penyebut 1 + 2√K. Uji ulang kelarutan dalam amonia awal 1,0 M untuk AgCl, AgBr dan AgI berturut-turut 0,0492700, 0,00286411 dan 0,0000371114 M. Perbandingan kompleks Ag berligan dua terhadap satu melebihi 7 000 pada kasus AgCl. Rujuk Contoh 5.8 untuk protonasi.
- G05-06 · Soal 46. Pendekatan akar untuk NaF berada dekat batas pembulatan. Skrip soal memasukkan kontribusi air dengan pendekatan √(KbF + Kw), pH 8,08646, cocok dengan neraca lengkap 8,08649.

## Penilaian per butir

| Nomor | Bukti atau kriteria |
|---|---|
| Konsep 20 | Terima penjumlahan reaksi atau pembatalan faktor dalam hasil kali KaKb pada suhu sama bila disertai kedua reaksi. |
| 21 | Kekeruhan hanya petunjuk. Penurunan pH menekan hidrolisis dan menurunkan Q hidroksida. |
| 22 | Bobot turun 10 dan 10⁴ kali. Fraksi memerlukan normalisasi. |
| 23 | K gabungan dan volume memberi kapasitas sekitar 70 mg versus 0,087 mg. Bandingkan dengan 10 mg. |
| Soal 45 | Bagi Kw dengan Ka, urutan CN⁻, asetat, F⁻ dari terkuat. |
| 46 | pH 8,09, 5,27 dan 10,60. Untuk KCN fraksi 3,95 %, gunakan kuadrat untuk ketelitian 0,01 pH. |
| 47 | Gunakan Ka piridinium dan akar positif, pH 3,468. |
| 48 | pH 3,507. Sekitar 3,5 dapat diterima. Ksp tabel memberi Q/Ksp sekitar 1,07 sehingga soal secara eksplisit membatasi model. |
| 49 | Netral, asam, basa, asam, hampir netral, asam. Nilai alasan kedua ion untuk amonium asetat. |
| 50 | log β₄ 8,89, lima fraksi termasuk bentuk bebas menjumlah satu sebelum pembulatan. |
| 51 | Kurangi ligan terikat dua kali kadar Ag, hasil bebas 6,274 × 10⁻¹⁰ M. |
| 52 [P] | Pembahasan diperluas. Batas 0,050 M mengungkap kesalahan asumsi ligan tetap. Tiosulfat 0,0441825 M atau 8,296 g/L, amonia 0,000286411 M, rasio 154,26. |
| 53 | Kompleks Ni enam ligan sedikit unggul atas lima dengan rasio 1,07, keduanya di bawah 50 %. |
| 54 | Alasan statistik untuk tempat setara. Terima penjelasan hambatan ruang dengan batasnya. Ag sebagai pengecualian. |

## Sumber dan batas

Kotak Terapan dipertahankan. [NIOSH Pocket Guide, potassium cyanide](https://www.cdc.gov/niosh/npg/npgd0522.html), bagian sifat fisik dan ketidakcocokan, menyebut bahaya pelepasan HCN jika terkena asam. [NIOSH, hydrogen cyanide](https://www.cdc.gov/niosh/npg/npgd0333.html) mendukung volatilitas dan bahaya paparan. [IUPAC Gold Book, formation constant, F02485](https://goldbook.iupac.org/terms/view/F02485), cuplikan indeks edisi 5 untuk notasi bertahap dan keseluruhan, halaman penuh gagal dimuat. Terbuka untuk verifikasi primer kondisi medium dan fase di balik data Lampiran B–D, termasuk hidroksida Fe/Al dan tetapan kompleks Ag, Cu, Ni dan Zn. SOP limbah laboratorium setempat dan cetak fisik tidak ditelaah.
