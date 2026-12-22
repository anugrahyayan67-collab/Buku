# Sumber dan jejak hitungan Bab 2

Akun 1, tahap materi. Sumber pada tabel dibuka dan dicocokkan dengan klaim yang tercantum. Data latihan pada soal contoh berasal dari bahan lama 1.4–1.6 atau dinyatakan sebagai ilustrasi. Angka yang ditampilkan pada grafik silinder tidak berasal dari eksperimen Boyle.

| Lokasi dan klaim | Sumber yang diperiksa | Status dan batas |
|---|---|---|
| 2.1, tabung J, raksa, tahun 1662 | [First experiments with gases, §1.2, Gambar 1.1–1.2](https://kyoritsu-pub.sakura.ne.jp/app/file/goods_contents/3546.pdf#page=18), [OpenStax Chemistry 2e §9.2](https://openstax.org/books/chemistry-2e/pages/9-2-relating-pressure-volume-amount-and-temperature-the-ideal-gas-law) | Sesuai uraian sekunder. Tidak menisbatkan angka silinder kepada Boyle. |
| 2.2–2.3, Charles 1787, Gay-Lussac 1802, Avogadro 1811 | [University of Michigan, Chem 260, Lecture 18, hlm. 1](https://public.websites.umich.edu/~chem260/fall01/lecture18.pdf#page=1), [Purdue, Avogadro](https://chemed.chem.purdue.edu/genchem/history/avogadro.html) | Tahun dan perbandingan volume sesuai sumber pengajaran. |
| 2.4, tetapan gas | [NIST, CODATA, baris molar gas constant](https://physics.nist.gov/cuu/Constants/Table/allascii.txt) | 8,314462618… J mol⁻¹ K⁻¹. Bentuk lain dikonversi. Tabel volume memakai angka penjaga, contoh mengikuti KESEPAKATAN.md. |
| 2.4, simpangan gas nyata | [Texas A&M, Topic 3E, Tabel 9.3](https://www.chem.tamu.edu/class/majors/chem101h/chem/Topic_3E.pdf#page=10), [OpenStax §9.6](https://openstax.org/books/chemistry-2e/pages/9-6-non-ideal-gas-behavior) | He dan Ar gas pada 273,15 K dan 1 atm, 22,427 dan 22,369 L mol⁻¹. Data tabel sekunder. Perbandingan memakai penyebut gas nyata. |
| 2.4–2.7, massa molar | NIST Chemistry WebBook, [O₂](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7782447), [NaN₃](https://webbook.nist.gov/cgi/cbook.cgi?ID=C26628228), [N₂](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7727379), [CO](https://webbook.nist.gov/cgi/cbook.cgi?ID=C630080) | Nilai sebelum pembulatan berturut-turut 31,9988, 65,0099, 28,0134 dan 28,0101 g mol⁻¹. Massa molar lain diberikan sebagai masukan latihan. |
| Contoh 2.6, tekanan ban dingin | [NHTSA, Tire Safety, Tire Pressure](https://www.nhtsa.gov/vehicle-safety/tires) | Acuan ban dingin terverifikasi. Kenaikan volume 2% hanya ilustrasi. |
| 2.5, Cannizzaro 1858 dan massa relatif | [Science History Institute, Stanislao Cannizzaro](https://www.sciencehistory.org/education/scientific-biographies/stanislao-cannizzaro/) | Riwayat sesuai sumber. Persamaan matematis menggunakan notasi buku ini. |
| 2.6–2.7, Dalton dan gas di atas air | [OpenStax Chemistry 2e §9.3](https://openstax.org/books/chemistry-2e/pages/9-3-stoichiometry-of-gaseous-substances-mixtures-and-reactions) | Cek penjumlahan tekanan pada volume dan suhu sama serta koreksi uap. |
| Contoh 2.8, ketinggian dan tekanan oksigen | [CDC Yellow Book, Air Travel](https://www.cdc.gov/yellow-book/hcp/travel-air-sea/air-travel.html/) | Pengaruh penurunan tekanan parsial terverifikasi. Angka 0,500 atm dan komposisi kering adalah ilustrasi. |
| Contoh 2.9, keterbatasan ambang toksisitas | [Divers Alert Network, Developing Oxygen Toxicity Guidelines](https://world.dan.org/id/alert-diver/article/developing-oxygen-toxicity-guidelines/) | Variasi risiko dan paparan terverifikasi. 1,4 atm dipertahankan sebagai masukan aritmetika, tanpa menetapkan kedalaman aman. |
| Contoh 2.10, uap air jenuh pada 25 °C | [Delaware State University, materi Solutions, hlm. 47](https://cast.desu.edu/sites/cmnst/files/document/1/2015_trochapter_12-solutions.pdf#page=47) | Air murni cair dalam kesetimbangan dengan uap pada 298,15 K, 23,76 mmHg sesuai sumber. Faktor 133,3224 Pa/mmHg mengikuti NIST SP 811 B.9 yang diperiksa di Bab 1. |

**Belum terverifikasi dan tidak dipakai sebagai fakta.** Tahun 1801 untuk pernyataan Dalton, generalisasi simpangan di bawah 1% untuk seluruh daftar gas lama pada suhu kamar, waktu pengembangan dan volume sendok padatan, serta pasangan angka tepat 5 000 m dan 0,50 atm. Contoh kantong udara memakai persamaan model dari naskah lama dengan neraca Na dan N setara. Tidak ada klaim tentang konstruksi perangkat tertentu.

## Catatan produksi dan akses gambar

Sumber angka adalah alat/hitung_bab02.py. Skrip alat/gambar/bab02.py menghasilkan pratinjau PNG 220 dpi dengan Liberation Sans. Tiga gambar diperiksa pada lebar sekitar 520 piksel dalam warna dan abu-abu.

| Identitas | Lokasi dan arahan baca | Deskripsi serta dasar hitungan |
|---|---|---|
| KF1-B02-S01-G01 | 2.1, perhatikan persegi di dua panel | Lima pasangan angka di tabel naskah. Titik pada 1,50 L di 4,20 bar berada 0,20 bar di atas garis hitungan. Batas ±0,03 bar pada bacaan. Prediksi 6,00 L bar dibagi V. |
| KF1-B02-S02-G01 | 2.2, ikuti garis ke titik potong, pengganti b01-charles | Pada 1 bar, V = nR(θ + 273,15) jika θ dinyatakan sebagai angka Celsius. Untuk n sebesar 0,04, 0,08 dan 0,12 mol, semua garis mencapai nol di −273,15 °C. Tanda pada 0, 75, 150, 225 dan 300 °C adalah hasil hitungan. |
| KF1-B02-S04-G01 | 2.4, bandingkan pada volume sama, pengganti b01-boyle | Untuk 1 mol pada 273, 373 dan 473 K, kurva tekanan beralih menjadi garis lurus ketika absis diganti dengan 1/V. Gradien 22,69722, 31,01122 dan 39,32522 L bar. |

## Tambahan Astra · perangkat latihan

Latihan disusun dari 28 butir bahan lama dan 17 butir tambahan. Angka merupakan masukan latihan. Tekanan uap 17,54 mmHg diwarisi dari S23 sebagai data soal, bukan hasil pengukuran baru. Rujukan untuk bacaan stoikiometri gas dan campuran https://openstax.org/books/chemistry-2e/pages/9-3-stoichiometry-of-gaseous-substances-mixtures-and-reactions . Gambar 2.4 adalah sketsa asli dalam alat/gambar/gas_basah.py. Tekanan pada gambar menggunakan acuan absolut. Garis setinggi permukaan cairan mengandaikan air diam dan terhubung.

## Tambahan polesan · Otak-atik 2.7

Tekanan uap air 25 °C sebesar 3,17 kPa sama dengan 23,76 mmHg pada Contoh 2.10. Massa molar udara kering 28,97 g mol⁻¹ berasal dari komposisi pada soal 2.6. Massa jenis adalah hasil model ideal.
