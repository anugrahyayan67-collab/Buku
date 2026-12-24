# Bab 12 · Sumber, asal data, dan batas pemeriksaan

Diperiksa 23 Desember 2026. "Dibuka" berarti halamannya benar-benar dibaca pada bagian yang dipakai.

| Lokasi dan klaim | Sumber | Status dan batas |
|---|---|---|
| 12.3, data aseton–kloroform 35,2 °C (Contoh 12.13, 12.21, Gambar 12.7) | [Lembar tugas J. Tellinghuisen, Vanderbilt](https://www.vanderbilt.edu/AnS/Chemistry/Tellinghuisen/Chem236/C236-Q11-07.pdf) | Dibuka. Pengukuran aslinya belum dibuka. Kurva di gambar adalah penghalusan data; tetapan Henry di naskah dibaca dari ekstrapolasi. |
| 12.3, tetapan Henry O₂, CO₂, N₂ dan kutipan Henry | [Henry's law, Wikipedia](https://en.wikipedia.org/wiki/Henry%27s_law) | Dibuka, sumber sekunder. $K$ N₂ dari naskah lama $8{,}68 \times 10^4$ bar, sedangkan tabel ini memberi sekitar $9{,}0 \times 10^4$. Belum dibandingkan dengan sumber primer. |
| 12.3, Henry membaca laporannya pada Desember 1802 | [Indeks Philosophical Transactions](https://jimclifford.ca/philosophical-transactions-ocr-1665-1869/articles/jstor-107068/) | Ringkasan hasil penelusuran saja. |
| 12.6, Raoult 1882 (0,62) dan 1887 | [Encyclopedia.com](https://www.encyclopedia.com/people/science-and-technology/chemistry-biographies/francois-marie-raoult), [Le Moyne](https://web.lemoyne.edu/~giunta/raoult.html) | Ringkasan hasil penelusuran saja. Artikel aslinya belum dibuka. |
| 12.7, van 't Hoff 1887 dan data Pfeffer | [Terjemahan 1887](https://chemteam.info/Chem-History/vantHoff.1887.html), [Kuliah Nobel van 't Hoff](https://is.muni.cz/el/sci/podzim2016/C4020/um/pom/vantHoff_Nobel-Lecture.pdf) | Terjemahan dibuka. Teksnya menulis 50,5 **milimeter** dan 1/15 atm, yang tampaknya salah salin. Kuliah Nobel (ringkasan penelusuran) menyebut sekitar dua pertiga atmosfer, dan nilai ini cocok dengan hitungan 0,67 atm. |
| 12.4, 12.6, 12.7, air laut: Δμ −46,8 J mol⁻¹, aktivitas 0,9813, titik beku −1,92 °C, 1,16 mol kg⁻¹ | TEOS-10 (paket gsw) | Dihitung di alat/hitung_bab12.py. |
| Tekanan uap benzena, toluena, dan air | CoolProp 8.1 | Dihitung di alat/hitung_bab12.py. |
| 12.5 dan 12.6, Tabel 12.1 dan entalpi peleburan naftalena, antrasena, fenantrena, sikloheksana, kamper | Nilai buku ajar | Belum dibandingkan dengan sumber primer. $K_\text{b}$ benzena 2,64 dari entalpinya dan 2,53 di tabel. |
| 12.6, cairan pendingin −15 °C dan eutektik NaCl −21 °C | Nilai umum | Belum dicatat sumber primernya. |
| 12.3, kalor pelarutan O₂; 12.4, kadar air madu; 12.1, kalor pencampuran benzena–toluena | Nilai umum | Belum diverifikasi. |
| 12.7, kebutuhan energi pabrik osmosis balik sekitar 3 kWh m⁻³, tekanan osmotik darah 7,7 bar | Nilai umum | Belum dicatat sumber primernya. |
| 12.7, urea menembus sel darah merah; 12.8, hemoglobin 64,5 kg mol⁻¹ | Pengetahuan umum | Belum dicatat sumber primernya. |
| Contoh 12.54, 12.55, 12.56, 12.57, dan 12.58 | Data latihan | Dibuat untuk latihan. Hanya Contoh 12.58 yang menyebutnya di naskah. |

## Catatan data

- Contoh 12.37 membandingkan titik beku TEOS-10 dengan rumus encer. Rumus logaritma dengan aktivitas dari 25 °C memberi −1,93 °C.
- Contoh 12.38 dan Gambar 12.12 menganggap penurunan titik beku sebanding dengan molalitas. Pada larutan garam pekat anggapan ini kasar.
- Pipa di laut (Otak-atik 12.7) mengabaikan pemampatan air dan perubahan suhu. Kedalaman 10,6 km peka terhadap keduanya.

## Asal gambar

Semua gambar dibuat dengan alat/gambar/bab12.py. Gambar 12.1, 12.2, 12.10, 12.11, 12.14, dan 12.15 adalah sketsa.
