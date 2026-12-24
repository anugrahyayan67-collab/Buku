# Bab 6 · Sumber, asal data, dan batas pemeriksaan

Diperiksa 24 Desember 2026. "Dibuka" berarti halamannya benar-benar dibaca pada bagian yang dipakai.

| Lokasi dan klaim | Sumber | Status dan batas |
|---|---|---|
| Tabel 6.1 dan 6.4, sebagian besar entalpi pembentukan, atom, dan ion | CODATA Key Values for Thermodynamics | Dibuka. Nilai Fe₂O₃, CaO, CaCO₃, glukosa, dan H₂SO₄ dari naskah lama atau tabel buku ajar, belum dibandingkan dengan sumber primer. |
| Hidrokarbon, alkohol, garam padat, CH₃Cl, kapasitas kalor Shomate | [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/) | Dibuka. Metana dipilih −74,81 agar sama dengan Bab 9. WebBook memuat −74,87 dan −74,6. |
| 6.3, asam benzoat 26 434 ± 3 J g⁻¹ | Sertifikat NIST SRM 39j | PDF sertifikat dibaca. Nilainya berlaku pada keadaan bom yang ditetapkan sertifikat. |
| 6.4, Lavoisier dan Laplace, 28 Juni 1783, musim dingin 1782–1783 | [Tulisan IUPAC 1987](https://publications.iupac.org/publications/pac/1987/pdf/5901x0091.pdf) | Ringkasan hasil penelusuran saja. |
| 6.6, data dan pernyataan Hess 1840 | [Terjemahan Hess](https://web.chemteam.info/Chem-History/Hess-1840.html) | Terjemahan dibuka. Jumlah kedua tercetak 595,7, sedangkan 518,9 + 77,8 = 596,7. Artikel aslinya belum dibuka. |
| 6.6, Tabel 6.2 entalpi ikatan dan data hidrogenasi benzena | Nilai buku ajar, sebagian dari naskah lama | Belum dibandingkan dengan sumber primer. Nilai rata-rata berbeda beberapa kilojoule antarbuku. |
| 6.6, ionisasi, afinitas elektron, jarak ion | Nilai umum | Belum dicatat sumber primernya. |
| 6.8, amonium nitrat 25,7 kJ mol⁻¹ | Kortüm melalui Wikipedia | Dibuka, sumber sekunder. |
| 6.8, entalpi kisi LiF dan CsF, kelarutan amonium nitrat | Nilai umum, ditulis "sekitar" | Belum dicatat sumber primernya. |
| 6.9, sifat nitrogen, helium, hidrogen, argon, CO₂, air, R-134a, propana | CoolProp 8.1 | Dihitung di alat/hitung_bab06.py. Entalpi penguapan propana 336 J g⁻¹ dan suhu balik CH₄ serta CO₂ dihitung terpisah. |
| 6.9, entalpi penyubliman CO₂ 25,2 kJ mol⁻¹ dan suhu nyala sendiri hidrogen sekitar 850 K | Nilai umum | Belum dicatat sumber primernya. |
| 6.9, penyebab nyala kebocoran hidrogen | [H2Tools](https://h2tools.org/bibcite/reference/5143), [MDPI Fire](https://mdpi.com/2571-6255/7/8/268) | Ringkasan hasil penelusuran. Keduanya mendaftar beberapa mekanisme dan menyebut belum ada kesepakatan. |
| 6.9, percobaan Joule dan Thomson tahun 1850-an; 6.2, Dulong dan Petit 1819 | Pengetahuan umum | Belum dicatat sumber primernya. |

## Catatan data

- Entalpi reaksi seng −153,39 kJ mol⁻¹ berlaku untuk larutan sangat encer. Percobaan pembuka mengabaikan uap air dan perbedaan sifat larutan.
- Data Gambar rekaman suhu (Contoh 6.21) dibuat dari model, begitu pula data hewan pada Contoh 6.31.
- Suhu nyala mengabaikan penguraian CO₂ dan air. Penurunan sekitar 100 K untuk metana dan 200 K untuk hidrogen adalah nilai umum.
- Suhu keluar hidrogen dari 700 bar semula tercatat 318 K. Hitungan ulang pada entalpi tetap memberi 329 K, dan nilai itu diperiksa dengan pencarian akar terpisah.

## Asal gambar

Semua gambar dibuat dengan alat/gambar/bab06.py. Gambar 6.1, 6.2, 6.4, 6.5, dan 6.17 sketsa. Gambar 6.6 data model.
