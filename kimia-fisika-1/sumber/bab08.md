# Bab 8 · Sumber, asal data, dan batas pemeriksaan

Diperiksa 23 Desember 2026. "Dibuka" berarti halaman atau berkasnya benar-benar dibaca pada bagian yang dipakai.

| Lokasi dan klaim | Sumber | Status dan batas |
|---|---|---|
| 8.3, Jejak ilmuwan Gibbs | [The Scientific Papers of J. Willard Gibbs, jilid 1](https://archive.org/details/scientificpapers01gibbuoft), hlm. 165–168 | Dibuka pada teks OCR. Uraian di naskah adalah parafrasa. |
| 8.4, belerang rombik dan 8.5, monoklin serta peleburan | JANAF [S-001](https://janaf.nist.gov/tables/S-001.html), [S-002](https://janaf.nist.gov/tables/S-002.html), [S-003](https://janaf.nist.gov/tables/S-003.html) | Dibuka. Entalpi transisi dan peleburan dihitung dari selisih kolom H−H(Tr), yaitu 0,401 dan 1,721 kJ mol⁻¹. |
| 8.4, ΔS CO₂ 298–1 000 K, 55,50 J K⁻¹ mol⁻¹ | JANAF [C-095](https://janaf.nist.gov/tables/C-095.html) | Dibuka. Rumus kapasitas kalor tiga suku berasal dari naskah lama dan hanya dibandingkan dengan JANAF. |
| Contoh 8.37, dua kristal belerang | JANAF S-002 dan S-003 | Angka cocok. Belum diperiksa seberapa independen kedua entropi di tabel itu dari data transisinya. Artikel asli Eastman dan McGavock belum dibuka. |
| 8.5, entropi penguapan dan volume gas; 8.2, acuan argon, udara, dan CO₂; Contoh 8.40 | CoolProp 8.1.0 (HEOS) | Dihitung ulang di alat/hitung_bab08.py. Entalpi peleburan argon 1 188 J mol⁻¹ dari naskah lama, belum dibandingkan dengan sumber primer. |
| 8.6, Nernst | [Kuliah Nobel Nernst](https://www.nobelprize.org/uploads/2018/06/nernst-lecture.pdf) | Dibuka. Anggapan Berthelot, kurva yang bersinggungan, dan lebih dari 100 penelitian ada di hlm. 358–359. |
| 8.6, alat kalorimeter dan pendinginan magnetik | [Kuliah Nobel Giauque](https://www.nobelprize.org/uploads/2018/06/giauque-lecture.pdf) | Dibuka, hlm. 227–240. |
| Contoh 8.39, tabel nitrogen | [Salinan tabel buku ajar di catatan kuliah D. Teaney](https://derek-teaney.github.io/F23_Phy306/lectures/Entropy_Materials.pdf) | Dibuka. Data aslinya Giauque dan Clayton, J. Am. Chem. Soc. 55, 4875 (1933), belum dibuka. |
| 8.6, selisih es 3,4 J K⁻¹ mol⁻¹ | [Berg dkk.](https://arxiv.org/abs/cond-mat/0609211) yang mengutip Giauque dan Stout, 0,82 ± 0,05 kal | Dibuka lewat hasil penelusuran. Artikel 1936 belum dibuka. |
| 8.6, selisih CO 4,6 J K⁻¹ mol⁻¹ | [Kozliak dan Lambert, Entropy 10, 274 (2008)](https://www.mdpi.com/1099-4300/10/3/274) | Dibaca lewat petikan penelusuran. Data asli Clayton dan Giauque, 1932, belum dibuka. |
| Tabel 8.1, sebagian besar zat dan ion | [CODATA Key Values](https://www.codata.info/resources/databases/key1.html) | Dibuka. H₂, N₂, O₂, H₂O, CO, CO₂, NH₃, He, Ar, I₂, Hg, CaO, grafit, Na⁺, Cl⁻, Mg²⁺, Ag⁺, AgCl. |
| Fe, CaCO₃, Fe₂O₃ | [Tabel NBS 1982](https://srd.nist.gov/JPCRD/jpcrdS2Vol11.pdf), hlm. 2-177 dan 2-272 | Dibuka pada gambar halamannya. |
| NaCl, MgCl₂, CH₄, intan | [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/) | Dibuka. NaCl 72,11, MgCl₂ 89,62, CH₄ 186,25–186,26, intan 2,38. |
| 8.7, amonia pada 700 K, air pada 400 dan 500 K | JANAF H-083, N-023, H-050, H-064, O-029 | Dibuka. |
| Soal tembaga 2 K, γ dan *a* | Nilai buku ajar | Belum terverifikasi. Dipakai sebagai data soal. |
| 8.8, tubuh manusia sekitar 100 J per sekon | Nilai umum untuk istirahat | Belum dicatat sumber primernya. Hanya dipakai untuk orde besaran. |
| CO₂ udara 420 ppm | Nilai umum | Data soal, dibulatkan. |
| Contoh 8.8, nitrogen nyata lewat regulator; Contoh 8.32, volume gas pada titik didih; soal kripton | CoolProp (HEOS) | Dihitung di alat/hitung_bab08.py. |
| Contoh 8.17, 8.43, dan soal boron serta brom, kelimpahan isotop | Nilai buku ajar | Belum dibandingkan dengan tabel IUPAC. |
| Contoh 8.30, es kering, 25,2 kJ mol⁻¹ | Nilai buku ajar | Bab 10 memperoleh 26,1 kJ mol⁻¹ dari tekanan uap. Perbedaannya wajar untuk dua cara. |
| Contoh 8.32, Hildebrand 1915; Contoh 8.44, Kauzmann 1948 | Pengetahuan umum | Artikel aslinya belum dibuka. |
| 8.5, entropi peleburan heksana dan benzena | NIST Chemistry WebBook | Dibuka. 13,08 kJ mol⁻¹ pada 177,8 K dan 9,87 kJ mol⁻¹ pada 278,7 K. Logam, metana, dan dekana memakai nilai buku ajar, belum dibandingkan. |
| Contoh 8.36, tembaga | Dibuat dari γ dan *a* buku ajar | Datanya bukan hasil ukur langsung. |
| Contoh 8.41, suhu Debye 105, 343, dan 2 230 K | Nilai buku ajar | Belum dibandingkan dengan sumber primer. |
| Contoh 8.46 dan 8.51, gas mulia, Hg, Pb²⁺, SO₄²⁻, PbSO₄, Ca²⁺, CO₃²⁻, OH⁻ | CODATA Key Values | Dibuka. |
| Contoh 8.47, pentana dan heksana | NIST Chemistry WebBook (tinjauan Scott, 1974) | Dibuka. Etana sampai butana memakai nilai buku ajar. |
| Contoh 8.55, suhu kerja katalis sekitar 650 K | Nilai umum | Belum dicatat sumbernya. |
| Otak-atik ozon | Nilai buku ajar untuk ozon | Belum dibandingkan. |

## Catatan data

NH₃ memakai 192,77 dan CaO 38,1 J K⁻¹ mol⁻¹ (CODATA), berbeda dari naskah lama (192,45 dan 39,75 dari tabel NBS). Entalpi reaksinya memakai data yang sejenis, yaitu −91,88 kJ mol⁻¹ untuk amonia dan +178,5 kJ mol⁻¹ untuk batu kapur. Bab 6, 9, 15 dan Lampiran C perlu memakai pilihan yang sama.

## Asal gambar

Kedua puluh tiga gambar dibuat di alat/gambar/bab08.py. Gambar 8.7 dan 8.19 adalah sketsa. Gambar 8.16 memakai data Contoh 8.39. Gambar 8.13 memakai keluaran CoolProp. Lainnya digambar dari rumus dan data di naskah.
