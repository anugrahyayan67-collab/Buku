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

## Catatan produksi Akun 1

Semua bacaan alat, nilai pembanding 370,50 K, batas simpangan, massa molar pembulatan dan kondisi latihan adalah masukan ilustratif. Konversi suhu termasuk Fahrenheit mengikuti NIST di atas. Uji ulang mandiri menggunakan alat/hitung_bab01.py dan alat/hitung_soal01.py.

| Identitas | Penempatan dan petunjuk baca | Deskripsi dan dasar |
|---|---|---|
| KF1-B01-S01-G01 | Pembuka, ikuti saluran | Satu tabung ke dua selaput. Udara mengimbangi sebagian gaya hanya di kiri. Sketsa 2,00 dan 3,00 bar. |
| KF1-B01-S05-G01 | 1.5, ikuti garis bertitik | Barometer hampir hampa di atas raksa. Di kanan, gas menekan permukaan lebih rendah. Sketsa pengganti b01-manometer. |
| KF1-B01-S07-G01 | 1.7, ikuti vertikal 1,02 bar | Tabel sebelum grafik memberi tiga titik tiap garis. Persegi 2,01 ± 0,01 bar di atas prediksi 1,98 bar pada tekanan absolut tetap. Panel kanan memperbesar skala tegak. |

Ketiga PNG sekaligus pratinjau. Kode di alat/gambar/bab01.py. Diperiksa pada lebar 510 piksel dalam warna dan abu-abu.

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
