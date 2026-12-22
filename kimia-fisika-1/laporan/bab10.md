# Laporan Bab 10 (dikerjakan Claude)

**Peta.** Bab lama 8.1–8.9 menjadi 10.1–10.8. Subbab air dan CO₂ disatukan di 10.5. Rincian 242 butir ada di `kerja/bab10.csv`.

**Ditulis baru.** Pembuka dua silinder es kering (kartu), Gambar 10.1, Gambar 10.2 (es dan air dihitung), Gambar 10.3 (pasangan μ–T dan p–T dengan sumbu suhu sama), Jalur baca, Jejak ilmuwan Thomson, dua Otak-atik, kotak Awas tentang pemanasan dan pendidihan, serta baris transisi λ pada Gambar 10.10. Semua gambar digambar ulang dari data dengan palet buku ini.

**Pendalaman di luar kartu.** Cairan lewat panas dan batu didih; polimorf obat; jumlah zat tiap fase dalam wadah tertutup; pengaruh tekanan pada tekanan uap; penalaran Clapeyron dengan angka sebelum diferensial; grafit–intan; entalpi penguapan yang berubah beserta tabel galat; persamaan Antoine; cara mengukur tekanan uap; kelembapan dan titik embun; batas pengisian tabung CO₂; tabel titik tripel dan kritis enam zat; kekecualian helium; kompresibilitas di titik kritis; cara menghitung komponen; penurunan persamaan Ehrenfest; parameter keteraturan. Jumlah akhir: 25 contoh, 11 gambar, 87 soal, 11 pembahasan.

**Yang dikoreksi dari naskah lama**
- Rujukan "persamaan (8.4)" untuk Clapeyron di bagian orde kedua seharusnya (8.3).
- "Urutan padat, cair, gas selalu sama" tidak berlaku di bawah tekanan titik tripel. Kalimatnya diganti.
- Es pada −5 °C meleleh di sekitar 600 bar, bukan 670 bar. Garis lurus sudah meleset 12 % di sana dan 22 % pada −10 °C.
- Tekanan Hellas 1155 Pa tidak ditemukan sumbernya, diganti sekitar 1200 Pa. Ditambahkan bahwa hitungan itu hanya menyangkut pendidihan.
- Kesesuaian suhu kritis van der Waals dengan data tidak dapat dipakai sebagai bukti, karena *a* dan *b* dihitung dari data kritis.
- Soal benzena memakai ΔH 10,59, sedangkan contohnya 9,87. NIST memberi 9,87.
- Jawaban kuis tentang titik kritis diperbaiki. Titik itu adalah ujung sinambung garis orde pertama.
- Perbandingan 220 J mol⁻¹ dengan *RT* sebagai alasan air dingin-lewat bertahan dihapus. Penghalangnya adalah pembentukan inti.

**Dikeluarkan.** Es VII di bulan-bulan planet, penyemaian awan dengan perak iodida, porsi hujan Bergeron menurut wilayah, aturan "laju dua kali setiap 10 °C", dan nilai "terukur" yang tidak ditemukan sumbernya.

**Usul untuk bab lain.** Bab 9: pertanyaan lama nomor 11, "mengapa setiap zat akhirnya menguap", perlu diganti sesuai kartu Bab 10. Bab 9 harus memberi $\Delta_\text{vap}G^\circ = 8{,}55$ kJ mol⁻¹ untuk air di 9.9. Bab 18: ukuran inti kritis dirujuk dari 10.1.

**Uji.** `gerbang.py 10` lolos. Angka materi di `alat/hitung_bab10.py`, kunci soal di `alat/hitung_soal10.py`. Ini uji ulang mandiri, belum pemeriksaan oleh orang lain.

**Lanjut dari sini.** Dibaca Septian. Data berstatus "belum terverifikasi" di `sumber/bab10.md` dicek bersama Lampiran C.
