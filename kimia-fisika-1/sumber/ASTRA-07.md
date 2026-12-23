# Asal data dan batas pemeriksaan edisi kerja 07

Baca bersama sumber/babNN.md. Catatan ini hanya mencakup tambahan 07. Angka buatan untuk latihan penalaran tetap dibedakan dari hasil pengukuran dan keluaran model.

## Asal angka

- **Bab 1.** Aliran air, campuran gas, lapisan, sensor kalor, dua tekanan lingkungan, batang logam, residu dan batas pembacaan merupakan ilustrasi penulis. Massa molar dibulatkan di tempat penggunaannya. Gambar 1.5 memakai tiga pasangan data di tabel 1.7.
- **Bab 2.** Gas ideal, volume yang luput dari skala, piston dengan penahan, penggabungan atom, perubahan keadaan dan pemindahan sekat merupakan model. Tekanan uap air mengikuti data 25 °C pada bab. Selisih volume gas basah mengandaikan suhu, tekanan dan kejenuhan yang sama. Di Gambar 2.3 tidak ada gradien suhu, gesekan atau kebocoran.
- **Bab 4.** Grafik 4.3 menggunakan potensial pasangan klasik dan turunan negatif terhadap jarak. Contoh van der Waals dan virial tambahan menggunakan parameter rekaan yang dinyatakan dalam uraian. Perbandingan CO₂ di 4.8 mempertahankan parameter Contoh 4.13. Angka ω = 0,22394 diperiksa dari CoolProp. Tekanan acuan dihitung pada massa jenis molar 2000 mol m⁻³ dengan CoolProp 8.1.0, backend bawaan CO₂, persamaan Span–Wagner. Itu perbandingan model, bukan tiga pengukuran baru. Jalankan alat/uji_CO2_07.py. Rekamannya ada di laporan/cek-07/co2-07.txt.
- **Bab 10.** Waktu menunggu kristal, sifat leleh zat rekaan, kemiringan dua cetakan, pembagian massa di titik tripel dan kedua pulsa kalorimeter dibuat untuk menampilkan penalaran. Penghitungan air di 10.2 dan 10.5 memakai tekanan jenuh 3,17 kPa serta pendekatan gas ideal. Tabel 10.5 dibangun dari kebutuhan uap yang telah dibulatkan. Gambar 10.12 adalah diagram daya berlebih, tidak mewakili rekaman eksperimen.
- **Bab 11.** Kurva volume pada 11.3, 11.5 dan 11.6 adalah satu model polinomial yang konsisten. Kurva Z di 11.7 serta data ion di Gambar 11.14 juga ilustratif. Nilai w di 11.8 diwarisi dari Contoh 11.25. Pengecekan 11.14 memakai batas pembulatan perubahan yang dilaporkan, tanpa mengandaikan ketidakpastian eksperimen diketahui.

## Bacaan pembanding

Penelusuran pada tingkat bagian yang relevan. Daftar ini tidak menandakan bahwa seluruh buku acuan atau seluruh pustaka primer sudah diaudit.

- Bab 2 • hubungan keadaan gas ideal. [9.2 Relating Pressure, Volume, Amount, and Temperature: The Ideal Gas Law - Chemistry 2e | OpenStax](https://openstax.org/books/chemistry-2e/pages/9-2-relating-pressure-volume-amount-and-temperature-the-ideal-gas-law)
- Bab 2 • stoikiometri gas, campuran, dan gas basah. [9.3 Stoichiometry of Gaseous Substances, Mixtures, and Reactions - Chemistry 2e | OpenStax](https://openstax.org/books/chemistry-2e/pages/9-3-stoichiometry-of-gaseous-substances-mixtures-and-reactions)
- Bab 4 • energi potensial dan gaya. [Ch. 8 Summary - University Physics Volume 1 | OpenStax](https://openstax.org/books/university-physics-volume-1/pages/8-summary)
- Bab 4 • bentuk potensial pasangan. [Lennard-Jones Potential - Chemistry LibreTexts](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Supplemental_Modules_%28Physical_and_Theoretical_Chemistry%29/Physical_Properties_of_Matter/Atomic_and_Molecular_Properties/Intermolecular_Forces/Specific_Interactions/Lennard-Jones_Potential)
- Bab 4 • bentuk persamaan Peng–Robinson dan parameter, catatan kuliah University of Maryland. [Peng–Robinson](https://user.eng.umd.edu/~nsw/chbe250/pr-eos4b.pdf#page=1)
- Bab 10 • derajat kebebasan. [13.1: The Gibbs Phase Rule for Multicomponent Systems - Chemistry LibreTexts](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/DeVoes_Thermodynamics_and_Chemistry/13%3A_The_Phase_Rule_and_Phase_Diagrams/13.01%3A_The_Gibbs_Phase_Rule_for_Multicomponent_Systems)
- Bab 10 • kemiringan dan pengaruh suhu. [1.14.9: Clausius - Clapeyron Equation - Chemistry LibreTexts](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Topics_in_Thermodynamics_of_Solutions_and_Liquid_Mixtures/01%3A_Modules/1.24%3A_Misc/1.14.09%3A_Clausius_-_Clapeyron_Equation)
- Bab 11 • potensial kimia dan fugasitas. [7.8: Chemical Potential and Fugacity - Chemistry LibreTexts](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/DeVoes_Thermodynamics_and_Chemistry/07%253A_Pure_Substances_in_Single_Phases/7.08%253A_Chemical_Potential_and_Fugacity)
- Bab 11 • hubungan Gibbs–Duhem. [7.4: The Gibbs-Duhem Equation - Chemistry LibreTexts](https://chem.libretexts.org/Courses/Millersville_University/CHEM_341-_Physical_Chemistry_I/07%3A_Mixtures_and_Solutions/7.04%3A_The_Gibbs-Duhem_Equation)

## Batas

Rujukan terperinci untuk besaran standar yang digunakan ulang mengikuti berkas sumber per bab. Catatan tertunda di sana tetap berlaku. Contoh baru tentang nukleasi memakai model gugus bola dan dua kontribusi energi. Cari sumber primer bila hendak menambahkan data waktu induksi suatu sampel nyata. Periksa ulang tiap data laboratorium dan atribusi sejarah sebelum cetak.
