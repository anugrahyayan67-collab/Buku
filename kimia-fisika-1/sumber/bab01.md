# Sumber dan asal data • Bab 1 Astra 08

Kasus tabung, data instrumen, contoh dan latihan disusun sebagai simulasi pembelajaran. Angka dalam catatan laboratorium pembuka tidak berasal dari pengukuran lapangan. Ilustrasi baru 1.2, 1.3, 1.5, 1.6, 1.8 dan 1.9 dibuat untuk bab ini dengan alat/gambar/bab01_08.py. Nomor lama lainnya dipetakan di serah/bab01.md.

## Bacaan pembanding menurut pokok bahasan

- [DeVoe • Thermodynamics and Chemistry, §2.1 • letak batas sistem, 1.1](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/DeVoes_Thermodynamics_and_Chemistry/02%3A_Systems_and_Their_Properties/2.01%3A_The_System_Surroundings_and_Boundary)
- [DeVoe • §2.3 • sifat dan pengukuran, 1.3–1.5](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/DeVoes_Thermodynamics_and_Chemistry/02%3A_Systems_and_Their_Properties/2.03%3A_Some_Basic_Properties_and_Their_Measurement)
- [Ellgen • §2.9 • termometri gas, 1.4](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Thermodynamics_and_Chemical_Equilibrium_%28Ellgen%29/02%3A_Gas_Laws/2.09%3A_Temperature_and_the_Ideal_Gas_Thermometer)
- [Ellgen • Bab 7 • fungsi keadaan, 1.6](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Thermodynamics_and_Chemical_Equilibrium_%28Ellgen%29/07%3A_State_Functions_and_The_First_Law)
- [OpenStax • Chemistry 2e §9.1 • tekanan gas dan manometer, 1.5](https://openstax.org/books/chemistry-2e/pages/9-1-gas-pressure)
- [NIST • ketidakpastian baku, 1.7](https://physics.nist.gov/cuu/Constants/definitions.html)
- [BIPM • definisi mol, 1.2](https://www.bipm.org/en/si-base-units/mole)
- [NIST • suhu dan satuan, 1.4](https://www.nist.gov/pml/owm/si-units-temperature)
- [Museo Galileo • percobaan Torricelli, 1.5](https://catalogue.museogalileo.it/indepth/TorricellianExperiment.html)
- [BIPM • definisi kelvin, 1.4](https://www.bipm.org/en/si-base-units/kelvin)

Daftar ini menunjukkan tempat memeriksa konsep. Jangkauan pembacaan sumber daring bervariasi, termasuk cuplikan dan ikhtisar bab. Belum semua angka atau pernyataan dicocokkan secara independen ke dokumen primer. Bedakan batas simpangan yang diasumsikan dalam kasus penimbangan dari ketidakpastian baku. Rujukan bernomor di bawah mengikuti edisi terdahulu.

## Riwayat rujukan

**Tambahan Bab 1 pada Astra 07.** Baca sumber/ASTRA-07.md untuk batas model, sumber pembanding dan asal ilustrasi baru. Gambar tambahan dapat dibuat ulang dengan alat/gambar/pendalaman07.py.

# Sumber Bab 1

| Klaim | Lokasi | Sumber | Status |
|---|---|---|---|
| definisi mol dan tetapan Avogadro | 1.2 | [BIPM, mol](https://www.bipm.org/en/si-base-units/mole) | dibuka penulis Bab 1 |
| kelvin, tetapan Boltzmann, titik tripel | 1.4 | [NIST, suhu](https://www.nist.gov/pml/owm/si-units-temperature) | dibuka penulis Bab 1 |
| bar, atm, torr, mmHg dan psi | 1.5 dan soal 41 | [NIST SP 811, B.9](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9) | dibuka penulis Bab 1 |
| asal nama hukum ke-nol | belum dipakai | | belum terverifikasi |
| tekanan udara dan titik didih air di Bandung | belum dipakai | | belum terverifikasi |
| koreksi termometer gas | belum dipakai | | belum terverifikasi |
| Rekomendasi IUPAC 1 bar sejak 1982 | 1.5, tabel satuan dan paragraf sesudahnya | [Green Book, edisi 4 ringkas, bagian (v) Standard pressures, molality, and concentration](https://iupac.org/wp-content/uploads/2025/03/IUPAC-GB4Abridged.pdf#page=65) | dibuka, rekomendasi untuk tabulasi |
| Surat Torricelli kepada Ricci, 11 Juni 1644, dan penafsiran tekanan pada bak | 1.5 Jejak ilmuwan | [Museo Galileo, Torricellian experiment](https://catalogue.museogalileo.it/indepth/TorricellianExperiment.html) | uraian arsip museum dibuka, tahun surat, tanpa kutipan atau klaim tahun penemuan |
| Perbandingan massa jenis 13,6 dan tinggi kolom | 1.5 | [OpenStax, Chemistry 2e §9.1](https://openstax.org/books/chemistry-2e/pages/9-1-gas-pressure) | dibuka, angka dibulatkan untuk ilustrasi |
| Ekstrapolasi tekanan dan pengembunan | 1.4 | [OpenStax, Chemistry 2e §9.2](https://openstax.org/books/chemistry-2e/pages/9-2-relating-pressure-volume-amount-and-temperature-the-ideal-gas-law) | dibuka |
| Titik didih dan tekanan udara di ketinggian | 1.4 Terapan | [OpenStax, Chemistry 2e §10.3](https://openstax.org/books/chemistry-2e/pages/10-3-phase-transitions) | dibuka, tanpa atribusi angka ilustratif ke lokasi tertentu |

## Gambar dan kondisi percobaan · Astra 06

Semua bacaan alat, nilai pembanding 370,50 K, batas simpangan, massa molar pembulatan dan kondisi latihan adalah masukan ilustratif. Konversi suhu termasuk Fahrenheit mengikuti NIST di atas. Uji ulang mandiri menggunakan alat/hitung_bab01.py dan alat/hitung_soal01.py.

| Identitas | Penempatan dan petunjuk baca | Deskripsi dan dasar |
|---|---|---|
| KF1-B01-S01-G01 | Pembuka, ikuti saluran | Gambar 1.1. Selaput dan skala bersama menunjukkan 2,00 bar di atas 1,00 bar udara serta 3,00 bar terhadap vakum. |
| KF1-B01-S03-G01 | 1.3, bandingkan ruang 2,40 L | Gambar 1.2. Sepuluh tanda terisi untuk 0,100 mol dan dua puluh untuk 0,200 mol. Tanda mewakili 0,010 mol. Letaknya skematis. |
| KF1-B01-S05-G01 | 1.5, ikuti garis bertitik | Gambar 1.3. Barometer hampir hampa di atas raksa. Di kanan, gas menekan permukaan lebih rendah. Sketsa pengganti b01-manometer. |
| KF1-B01-S07-G01 | 1.7, ikuti vertikal 1,02 bar | Gambar 1.4. Tabel sebelum grafik memberi tiga titik tiap garis. Persegi 2,01 ± 0,01 bar di atas prediksi 1,98 bar pada tekanan absolut tetap. Panel kanan memperbesar skala tegak. |

Keempat PNG memiliki kode di alat/gambar/bab01.py. Penomoran pada laporan lama mengikuti tiga gambar versi terdahulu. Periksa lagi keterbacaan saat masuk ukuran cetak.

## Pemeriksaan soal

Nomor lokal mengacu pada z-akhir.md. Untuk tiap nomor, data, asumsi dan kunci ada pada satu baris di _soal.txt. Acuan hitung sebelum pembulatan ada di alat/hitung_soal01.py. Terima notasi setara dan beda paling banyak setengah satuan terakhir untuk angka yang diminta. Pada soal konsep terima uraian yang memenuhi alasan berikut meskipun susunan kata berbeda.

| Nomor berurutan | Yang diperiksa pada setiap nomor, sesuai urutan |
|---|---|
| 1–8 | Batas luar termos, uap dari cangkir, aliran pada sel, kalor melewati ampul, batas gabungan tangki, permukaan khayal, energi melalui piston, kemungkinan aliran bersih nol. Jangan menyamakan massa tetap dengan tidak adanya pertukaran. |
| 9–16 | Kurangi tara, bedakan molekul dan atom, uji satuan massa molar, pilih penyebut persen, samakan mol, ubah satuan kubik, pulihkan massa tiap gas, hitung indeks atom. Uji balik dengan massa atau jumlah entitas. |
| 17–24 | Gandakan sistem, periksa M/ρ, skalakan pembilang dan penyebut, pulihkan massa total, jumlahkan volume, tetapkan kondisi pemanasan, cek keseragaman, bandingkan gaya pada piston. |
| 25–33 | Pergeseran titik nol, arah rasio, batas rasio dekat satu, penyebut kelvin, benda perantara, limit tekanan, substitusi ke dua skala, pisahkan tekanan, uji beda dua suhu. |
| 34–42 | Jaga angka penting, cek orde atmosfer, balik ρgh, cek tanda kolom, sertakan udara, periksa resultan, bandingkan kerapatan, tambahkan acuan, ubah cm ke m. |
| 43–50 | Kendala persamaan, aliran meski tunak, tanda pendinginan, data kurang, gradien suhu, pengunci, lintasan alternatif, perubahan komposisi. Pada 46 terima pasangan variabel relevan lain. |
| 51–58 | Kenali penanda, baca garis datar, jarak dari pusat, jumlah batas, selisih ujung terdekat, nol signifikan, galat sistematik, resolusi dan pembulatan. |

## Catatan sumber untuk revisi Astra 06 · 22 Desember 2026

Dua pembanding urutan dan cara menjelaskan dipakai secara terarah. Lingkupnya sebatas bagian relevan yang dapat diakses, tanpa klaim telah membaca seluruh edisi.

| Sumber | Bagian yang dipakai dan keputusan |
|---|---|
| [Howard DeVoe, Thermodynamics and Chemistry, §2.1](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/DeVoes_Thermodynamics_and_Chemistry/02%3A_Systems_and_Their_Properties/2.01%3A_The_System_Surroundings_and_Boundary) | Pembagian sistem, lingkungan dan batas. Di 1.1, siswa dapat memilih gas atau selaput bergantung pada pertanyaan eksperimen. |
| [Thomas Engel dan Philip Reid, Physical Chemistry, Thermodynamics, Statistical Thermodynamics, and Kinetics, edisi 4 global, pratinjau Bab 1](https://api.pageplace.de/preview/DT0400.9781292347714_A41441286/preview-9781292347714_A41441286.pdf#page=22) | Susunan awal penggunaan variabel makroskopik, definisi sistem dan kesetimbangan. Buku ini memulai dari satu pengamatan yang membawa alasan untuk mencatat variabel tersebut. |
| [OpenStax, University Physics volume 1, Bab 14](https://openstax.org/books/university-physics-volume-1/pages/14-summary) | Hubungan antara tekanan absolut, ukur dan atmosfer serta manometer. Digunakan untuk memeriksa arah penjumlahan, bukan sebagai sumber data percobaan. |
| [IUPAC Gold Book, standard pressure](https://goldbook.iupac.org/terms/view/S05921) | Pengecekan rekomendasi acuan lewat cuplikan entri. Acuan utama paket tetap Green Book pada tabel di atas. |

Definisi mol ditinjau melalui BIPM, hubungan Celsius dengan kelvin dan konversi tekanan melalui NIST, serta identitas dan tanggal surat Torricelli melalui katalog Museo Galileo. Tautan ada di tabel pertama. Pemeriksaan ini tidak berlaku untuk semua data buku. Riwayat asal nama hukum ke-nol dan contoh suhu di kota tertentu tidak diperlukan untuk perhitungan latihan.

**Data rancangan sendiri.** Timbangan 125,40 g dan 128,20 g, dua termometer 308 dan 300 K, indikator 35 °C, barometer yang berubah, galat bersama, luas selaput, serta angka alat A, B, C adalah ilustrasi. Sketsa 1.2 dibuat dari volume dan jumlah mol Contoh 1.3, dengan perbandingan simbol yang dihitung ulang di alat/hitung_bab01.py. Model gaya menggunakan bidang datar, tekanan merata dan arah normal. Nilai titik tripel 273,16 K dipakai sebagai acuan pendekatan, sedangkan pergeseran skala 273,15 tepat.
