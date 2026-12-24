# Bab 4 · Acuan aktif Astra 11

## Cakupan dan asal data

- [Physical Chemistry for the Biosciences, §2.4](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Physical_Chemistry_for_the_Biosciences_%28LibreTexts%29/02%3A_Properties_of_Gases/2.04%3A_Real_Gases) memberi pembanding untuk makna parameter persamaan gas nyata. [Howard DeVoe, Thermodynamics and Chemistry](https://batch.libretexts.org/print/Letter/Finished/chem-20400/Full.pdf#page=109) memberi pembanding untuk pembatasan deret pada tekanan rendah. Bahan perbandingan berupa bagian terkait yang tersedia lewat penelusuran.
- Perhitungan acuan menggunakan CoolProp 8.1.0 dengan model HEOS. Lihat dokumentasi [karbon dioksida](https://coolprop.org/fluid_properties/fluids/CarbonDioxide.html) dan [nitrogen](https://coolprop.org/fluid_properties/fluids/Nitrogen.html). Untuk CO₂ rujukan persamaan ialah Span dan Wagner, 1996, [DOI 10.1063/1.555991](https://doi.org/10.1063/1.555991). Di bab ini Z dihitung dari volume dengan R buku. Perbedaan dengan Z internal yang memakai nilai R lain dapat terlihat pada digit terakhir.
- Tabel 4.1 tetap memakai parameter pembelajaran dari pustaka versi sebelumnya. Tabel 4.2 menggunakan data kritis dan pembulatan buku. Pada 4.8, suhu 0,7 kali suhu kritis CO₂ lebih rendah daripada titik tripel. Nilai faktor asentrik 0,22394 diambil dari parameter fluida, tanpa menyamakan tekanan sublimasi dengan tekanan uap cairan. Soal 79 tetap memakai pembulatan latihan 0,225 yang disebut dalam soal.
- Tabel 4.3 memakai B dalam deret terhadap konsentrasi molar. Fungsi PropsSI dengan keluaran Bvirial memberikan m³ mol⁻¹. Kalikan dengan satu juta untuk memperoleh cm³ mol⁻¹. Pada 273,00 K hasil untuk He, N₂, Ar, O₂ dan CO₂ adalah +11,95, −10,33, −21,24, −21,78 dan −150,49. Pada 273,15 K CO₂ memberi −150,30. Nilai lama −10,5, −21,7 dan −149,7 untuk N₂, Ar dan CO₂ dikeluarkan dari perhitungan aktif karena asal eksperimen persisnya belum dapat dibuktikan. Tidak ada klaim bahwa hasil perangkat lunak ini merupakan pengukuran primer. [Kompilasi NIST](https://www.nist.gov/publications/virial-coefficients-pure-gases) memberi konteks tentang cara memperoleh koefisien dari percobaan. Suhu Boyle kolom ketiga tetap berasal dari tabel OVGU dalam daftar lama. Gambar 4.11 adalah interpolasi dua parameter, bukan kurva HEOS.
- Rujukan sejarah, parameter Lennard–Jones, informasi pelarut dan bacaan primer di daftar lama dipertahankan dengan batas pemeriksaan semula. Penomoran di bawah mengikuti versi lama. Peta contoh lama 1–14 ke nomor baru berturut-turut 2, 5, 7, 10, 12, 14, 16, 17, 18, 19, 20, 21, 22 dan 25. Gambar lama 1–7 menjadi 2, 4, 5, 7, 10, 11 dan 13.

## Gambar dan uji

Gambar 4.1 membandingkan skala tinggi dengan acuan HEOS. Gambar 4.3 adalah ilustrasi arah pergeseran dan tidak menyatakan isoterm CO₂ hasil pengukuran. Gambar 4.6 memakai geometri bola keras. Gambar 4.8 memakai data zat rekaan. Gambar 4.9 dan 4.14 memakai HEOS. Gambar 4.12 memakai angka tercetak hasil model pada tiga suhu. Gambar 4.5 berasal dari pendalaman07.py. Untuk mereproduksi gambar lainnya jalankan alat/gambar/bab04.py lalu alat/gambar/bab04_11.py. Skrip tambahan mengoptimalkan palet PNG.

Keluaran uji ada di laporan/cek-11. Nomor Astra 11 digunakan dalam uji_bab04_11.py. Penomoran dalam dua skrip lama mengikuti keterangan di bagian atas masing-masing skrip.

## Arsip keputusan lama · penomoran dan data sebelum Astra 11

> **Tambahan Bab 4 pada Astra 07.** Baca sumber/ASTRA-07.md untuk batas model, sumber pembanding dan asal ilustrasi baru. Gambar tambahan dapat dibuat ulang dengan alat/gambar/pendalaman07.py.
> 
> # Bab 4 · Sumber, angka pembanding dan catatan gambar
> 
> ## Dasar hitungan
> 
> Semua tekanan adalah tekanan absolut. Untuk mereproduksi contoh, jalankan `python3 alat/hitung_bab04.py` dengan NumPy. Opsi `--acuan` menghitung kembali angka pembanding memakai CoolProp 8.1.0 (HEOS). Pemanggilan tanpa opsi memakai angka acuan tersimpan sehingga tidak perlu mengunduh data. Nilai Z dihitung dari volume molar dengan R buku. Perbedaan beberapa satuan pada digit terakhir dapat timbul bila memakai R internal perangkat lunak.
> 
> | Lokasi dan klaim | Sumber yang dibuka | Status dan batas |
> |---|---|---|
> | 4.1–4.9, R | [NIST, CODATA, molar gas constant](https://physics.nist.gov/cuu/Constants/Table/allascii.txt) | 8,314462618… J mol⁻¹ K⁻¹. Pembulatan buku 8,314 dan 0,08314 L bar mol⁻¹ K⁻¹. |
> | Pembuka, 4.1, 4.4–4.9, penutup | CoolProp untuk [CO₂](https://coolprop.org/fluid_properties/fluids/CarbonDioxide.html), [N₂](https://coolprop.org/fluid_properties/fluids/Nitrogen.html) dan [CH₄](https://coolprop.org/fluid_properties/fluids/Methane.html) | Hasil persamaan acuan dihitung langsung. Data latihan Contoh 4.1 tidak disajikan sebagai hasil ukur. |
> | 4.3, model argon | [Bagian 3.1.2, Lennard-Jones argon](https://arxiv.org/pdf/cond-mat/0409652#page=12) | Parameter model 3,405 Å dan 119,8 K. Energi satu pasangan dikalikan bilangan Avogadro untuk basis molar. |
> | 4.4, riwayat 1873 dan pendekatan volume | [Kuliah Nobel van der Waals, 1910](https://www.nobelprize.org/uploads/2018/06/waals-lecture.pdf) | Uraian pelaku tentang ukuran bola, interaksi, percobaan Andrews dan asumsi b tetap. |
> | 4.4, Tabel 4.1 | [Peverati, 11.2, tabel van der Waals](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/The_Live_Textbook_of_Physical_Chemistry_%28Peverati%29/11%3A_Ideal_and_Non-Ideal_Gases/11.02%3A_Behaviors_of_Non-Ideal_Gases) dan [UCSD, tabel parameter air](https://kjsmith.physics.ucsd.edu/2025/Spring/physics210a/LECTURES/STATMECH.pdf#page=108) | Delapan gas pertama dicocokkan dengan Peverati. Baris H₂O memakai 5,536 dan 0,03049. Untuk semua zat a dalam L² bar mol⁻² dan b dalam L mol⁻¹. |
> | 4.5, isoterm CO₂ | [Andrews, Bakerian Lecture, 1869](https://www3.nd.edu/~powers/ame.20231/andrews1869.pdf) | Artikel asli dibuka. Suhu 20 dan 50 °C dipilih untuk ilustrasi, bukan salinan titik ukur. |
> | 4.5, Contoh 4.6 | [Span dan Wagner, Tabel 34](https://www.nist.gov/system/files/documents/srd/jpcrd516.pdf#page=53) | Tekanan jenuh acuan 4,1607 MPa pada 280 K. Nilai model 52,8303 bar diperoleh dari integral luas bertanda. |
> | 4.6, Tabel 4.2, elpiji | CoolProp 8.1.0, keluaran Tcrit, Pcrit, rhomolar_critical dan Q=1. Cek silang suhu kritis di NIST untuk [CO₂](https://webbook.nist.gov/cgi/cbook.cgi?ID=C124389&Mask=7) dan [N₂](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7727379&Mask=7) | Semua baris dihitung ulang. Volume molar dalam cm³ mol⁻¹ adalah satu juta dibagi kerapatan molar SI. Pada 303,15 K, propana 10,790 bar dan n-butana 2,834 bar. Massa molar 50 g mol⁻¹ merupakan asumsi latihan. |
> | 4.7, Tabel 4.3 | [OVGU, Physical Chemistry I, Table 1.5](https://www.ich.ovgu.de/ich_media/Physikalische%2BChemie/Vorlesungen_%2B%C3%9Cbungen/PC%2BI.pdf#page=11), [Second Virial Coefficient of CO₂, tabel 1](https://es.scribd.com/document/532840856/4-Second-virial-coefficient-of-CO2) | Kelima suhu Boyle dicocokkan pada sumber pertama. B pada 273 K untuk Ar, CO₂ dan N₂ cocok dengan sumber kedua. Nilai He dan O₂ dari CoolProp. Sumber eksperimen primer tiga nilai B lama belum terverifikasi. |
> | 4.8, rumus teknik | [Cambridge, persamaan Redlich–Kwong](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7028072E7E737400732A3E94A0A78DA8/9781108492430c4_113-142.pdf/mathematical-models-for-single-phase-flow.pdf#page=7), [Fundamentals of Thermodynamics, definisi faktor asentrik](https://www.arma.org.au/wp-content/uploads/2017/03/Fundamentals-of-thermodynamics.pdf#page=847) | Pangkat suhu, koefisien dan rasio tekanan jenuh pada suhu tereduksi 0,7 diperiksa. Tahun terbit diperiksa pada metadata bibliografis ACS, lihat tambahan di bawah. |
> | 4.9, contoh pelarut | [Dekafeinasi, abstrak penelitian](https://www.sciencedirect.com/science/article/pii/S1466856425002383), [TURI, Liquid Carbon Dioxide](https://www.turi.org/publications/alternatives-assessment-for-perchloroethylene-for-the-dry-cleaning-industry/#page=23), [GA-C24239, Lampiran A](https://www.fischer-tropsch.org/DOE/DOE_reports/10529/10529%2C%20Part%201%2C%20Sec%201%20-%20Appendices%20A%20-%20C.pdf#page=81) | Proses ekstraksi kopi, perbedaan pencucian dengan CO₂ cair dan superkritis serta pengaruh kerapatan air pada kelarutan. Tidak mengasumsikan seluruh minyak larut. |
> | Penutup, katup | CoolProp, simulasi N₂ dalam fungsi acuan | Dari 10 bar ke 1 bar, 298,15 menjadi 296,23 K. Model aliran tunak tanpa kalor atau kerja poros, perubahan energi kinetik dan potensial diabaikan. Penjelasan ditunda ke 6.9. |
> 
> ## Nilai kontrol dan gambar
> 
> | Kondisi | Acuan | Pemakaian |
> |---|---:|---|
> | N₂, CO₂ pada 350 K dan 100 bar | 0,298839 dan 0,192347 L mol⁻¹ | Pembuka dan 4.1 |
> | CO₂ pada 350 K dan 450 bar | 0,051104 L mol⁻¹ | Z acuan 0,79029 dan Z model 1,00118 |
> | CH₄ pada 298,15 K, 200 bar dan 250 K, 92 bar | 0,102122 dan 0,159464 L mol⁻¹ | Contoh 4.5 dan 4.8 |
> | N₂ pada 298,15 K dan 20 bar | Z = 0,997016 | Contoh 4.10 |
> | CO₂ pada 273,15 K dan 1 atau 10 bar | Z = 0,993409 dan 0,930054 | Contoh 4.11 |
> | CO₂ pada 300 K dan 0,500 L mol⁻¹ | 38,7384 bar | Contoh 4.13 |
> | CO₂ pada 313,15 K dan 100 atau 90 bar | 628,612 dan 485,502 g L⁻¹ | Contoh 4.14 dan Otak-atik |
> 
> Jalankan `python3 alat/gambar/bab04.py` dari direktori utama proyek. Keenam gambar PNG dibuat ulang pada 220 dpi. Parameter tersedia di tabel bab dan skrip. Keterangan gambar memandu pembacaan kurva.
> 
> | Identitas | Lokasi | Uraian untuk pembaca dan pemeriksaan |
> |---|---|---|
> | KF1-B04-S01-G01 | 4.1, kompresi | Ikuti kurva CO₂ dari 400 ke 500 bar. Tiga lingkaran mengapit garis satu. Tanda silang 450 bar jauh di bawahnya. |
> | KF1-B04-S03-G01 | 4.3, lj | Bedakan perpotongan nol di 0,3405 nm dan dasar di 0,3822 nm. |
> | KF1-B04-S05-G01 | 4.5, isoterm | Dua daerah berbeda arsiran memiliki luas sama pada suhu tereduksi 0,85. Tekanan tereduksi 0,50449. |
> | KF1-B04-S06-G01 | 4.6, zumum | Baca titik metana pada tekanan tereduksi dua. Z 0,664 berada di antara kurva 1,2 dan 1,5. |
> | KF1-B04-S07-G01 | 4.7, virialB | Cari perpotongan sumbu nol. Dua kurva berdekatan, gunakan tabel untuk membedakan Ar dan O₂. Pencocokan dua titik tidak berlaku sebagai persamaan acuan. |
> | KF1-B04-S09-G01 | 4.9, co2 | Dua panah pemampatan pada sketsa berskala tekanan logaritmik. Hanya lintasan 280 K memotong kurva pengembunan. Batas padatan digambar skematis. |
> 
> ## Uji ulang mandiri dan angka latihan
> 
> Nomor cetak mengacu pada z-akhir.md. Kolom lokasi di kerja/bab04.csv menghubungkan nomor sumber S1–S76 dengan nomor cetak. Skrip alat/hitung_soal04.py menggunakan NumPy, SciPy dan CoolProp 8.1.0. Skrip menguji akar dari fungsi tekanan langsung dengan pembatasan selang dan memeriksa luas dengan integrasi numerik. Ini memberi jalur hitung berbeda dari pencarian akar polinom dan luas analitik pada Langkah 1.
> 
> | Lokasi | Asal dan pemeriksaan |
> |---|---|
> | Soal 5, 14–20 dan 30 | Parameter latihan dari bahan lama. Pada soal 5 kedua tekanan diperlakukan sebagai hipotesis. Angka Avogadro dibulatkan dari tabel CODATA di atas. |
> | Soal 26, 35 dan 37 | Parameter Tabel 4.1. Akar diuji pada persamaan tekanan. Pada 304 K lengkungan sangat kecil dan dapat hilang karena resolusi grafik. |
> | Soal 41–57 | Tabel 4.2 dipakai sesuai angka tercetak. Soal 42 menurunkan pasangan parameter dari titik kritis sehingga hasilnya dapat berbeda dari parameter tabulasi Tabel 4.1. |
> | Soal 58–68 | Persamaan virial orde pertama dan data Tabel 4.3. Galat pada soal 64–65 dibandingkan dengan taksiran virial. |
> | Soal 69–75 | Parameter Redlich–Kwong dihitung dari (4.12) dan diuji memakai fungsi tekanan. |
> | Soal 78 | Keluaran CoolProp untuk Water pada 673,15 K dan 25 MPa sebesar 166,5358 kg m⁻³ atau 166,5358 g L⁻¹. |
> | Soal 79 | Nilai model 563 g L⁻¹ dari soal asal diperiksa melalui persamaan kubik Peng–Robinson dengan ω latihan 0,225. Hasilnya 562,797 g L⁻¹. |
> | Soal 80–81 | Rujukan ekstraksi dan sifat air di daftar 4.9. Hindari menyimpulkan bahwa semua pelarut lain menyisakan residu atau bahwa semua minyak larut. |
> 
> ## Tambahan Astra · metadata artikel 4.8
> 
> - Redlich dan Kwong, *On the Thermodynamics of Solutions. V. An Equation of State. Fugacities of Gaseous Solutions*, 1949. https://doi.org/10.1021/cr60137a013 dan https://pubmed.ncbi.nlm.nih.gov/18125401/
> - Peng dan Robinson, *A New Two-Constant Equation of State*, 1976. https://doi.org/10.1021/i160057a011
> 
> Tahun dicocokkan dengan hasil penelusuran bibliografis penerbit. Ini tidak menyatakan seluruh artikel sudah dibaca. Tiga nilai B pada 273 K tetap memerlukan bukti eksperimen asli.
> 
> ## Tambahan polesan · pembanding B dan Z
> 
> - CoolProp pada 273,15 K memberi B sebesar 11,95 untuk He, −10,30 untuk N₂, −21,2 untuk Ar, −21,74 untuk O₂, dan −150,3 cm³ mol⁻¹ untuk CO₂. Tiga nilai pustaka pada Tabel 4.3 (N₂ −10,5, Ar −21,7, CO₂ −149,7) berbeda paling banyak 0,6 cm³ mol⁻¹. Ini mendukung besarnya. Data eksperimen aslinya tetap belum dibuka.
> - Z acuan CO₂ pada 350 K kembali ke satu pada 614 bar (CoolProp).
