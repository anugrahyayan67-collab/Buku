# Bengkel Ilmuwan — Jilid 1: Dari Satu Ayunan sampai Cahaya

Osilasi, Gelombang, Bunyi, dan Optik Gelombang. Seri "Bengkel Ilmuwan"; hanya Jilid 1 yang dikerjakan. Buku berakhir di optik gelombang dan latihan penutup, tanpa jembatan ke Kimia Kuantum.

Cara mencetak (gaya seri, turunan `kimia-anorganik/edisi`): `python3 bengkel-ilmuwan/edisi/cetak.py` (`--lewati-bab` bila isi bab tidak berubah, `--cetak` untuk versi bolak-balik) → `bengkel-ilmuwan/Bengkel-Ilmuwan-Jilid-1.pdf`. Gambar isi: `python3 alat/fig_*.py`; ilustrasi pembuka bab dan halaman bagian: `edisi/pembuka2.py` (tambahkan `bNN` setiap bab baru); sampul: `edisi/sampul.py`; palet petrol–kuningan: `edisi/bi.css`.

Susunan berkas: `pembuka/a-isi.md` (`# Pembuka Judul`), `babNN/a-isi.md` (`# Bab N Judul`, subbab `## N.k`, contoh `**Contoh N.k · Judul**`), `babNN/z-akhir.md` (`# Ringkasan Bab N`, `# Latihan` dengan `## A./B./C.` dan `**N.k**`, `# Pembahasan Latihan`), `bagian.md` (nama dan pengantar bagian, `{bab=a-b}`), `edisi/depan.md` (Kata Pengantar, Cara Memakai). Kotak: `.naskah`, `.rekaan`, `.modern`, `.ketukar`, `.lab`, `.tujuan`, `.mat`, `.contoh`.

## Peta cakupan dan status

| Bagian | Bab | Inti yang diajarkan | Kasus/benang merah | Sumber sejarah (NASKAH) | Status |
|---|---|---|---|---|---|
| Pembuka | Satu tali, dua cara melihat | yang bergetar di tempat vs yang berpindah; titik P vs puncak | tali f = 2 Hz, λ = 0,80 m | — | ☑ |
| I | 1 Kapan satu getaran selesai? | setimbang, simpangan, amplitudo, T, f, ω, fase, grafik x–t; posisi sama ≠ keadaan sama | bandul 1 m, balok-pegas | Huygens 1673, Pars I hlm. 9–10 | ☑ |
| I | 2 Kenapa benda berbalik? | gaya pemulih, GHS, x–v–a, energi, T pegas & bandul, sudut kecil | | (Huygens: L ∝ T², sudah dikutip di Bab 1) | ☐ |
| I | 3 Kenapa ayunan membesar atau mereda? | redaman, osilasi paksa, frekuensi alami, resonansi; masalah gabungan Bagian I | | | ☐ |
| II | 4 Yang merambat itu apa? | pulsa, periodik, transversal/longitudinal, λ f v, y(x,t), laju pada tali; "Lebih dalam": persamaan gelombang | | d'Alembert 1747 (transkripsi) | ☐ |
| II | 5 Saat gelombang bertemu | pantulan, superposisi, beda fase & lintasan, interferensi | | Euler (opsional) | ☐ |
| II | 6 Pola yang tetap di tempat | gelombang berdiri, simpul/perut, harmonik; kasus memendekkan tali vs menaikkan tegangan; masalah gabungan Bagian II | | | ☐ |
| III | 7 Bunyi di udara | rapatan/renggangan, laju bunyi, intensitas & dB, pelayangan, Doppler | | Doppler 1842 (konteks cahaya bintang) | ☐ |
| III | 8 Nada dalam pipa | resonansi, pipa terbuka/tertutup, simpul tekanan vs simpangan | | | ☐ |
| III | 9 Pola cahaya | muka gelombang, pembiasan, pemantulan total, celah ganda, kisi, celah tunggal, polarisasi; masalah gabungan Bagian III | | Huygens 1690 (Traité), Young 1804 | ☐ |
| Penutup | Kasus tanpa nama bab | soal campuran + satu penyelidikan; pembahasan cara memutuskan | | | ☐ |
| Akhir | daftar isi, peta konsep, glosarium, pembahasan, sumber | | | | ☐ |

## Kesinambungan (wajib dipakai di bab berikutnya)

**Simbol.** x simpangan (pegas, m); θ sudut bandul (rad), θ₀ amplitudo sudut; s = Lθ busur; A amplitudo (> 0); T periode (s); f frekuensi (Hz); ω = 2πf frekuensi sudut (rad/s); φ konstanta fase (rad), "fase" = ωt + φ; Δφ beda fase; v kecepatan benda (m/s) di Bab 1–3. Mulai Bab 4: y(x, t) simpangan medium, λ, k = 2π/λ, v laju gelombang; agar tidak bertabrakan, kecepatan titik medium ditulis v_y. L panjang bandul/tali, m massa, g = 9,81 m/s², k_p tetapan pegas (huruf k dipakai untuk bilangan gelombang mulai Bab 4; di Bab 2 tetapan pegas ditulis k dan diberi catatan).

**Konvensi.** x(t) = A cos(ωt + φ). Posisi awal dan arah gerak bersama-sama menentukan φ. Kanan/atas positif. Koma desimal.

**Gambar.** Pembuka P.1–P.2; Bab 1: 1.1 bandul (titik A kiri, O setimbang, B kanan) dan pegas (−A, O, +A); 1.2 film satu getaran; 1.3 grafik x–t (P, Q); 1.4 T vs θ₀ (L = 1 m); 1.5 beda fase. Label A/O/B dipakai lagi di Bab 2.

**Angka yang sudah dipakai.** Bandul L = 1,00 m: T₀ = 2,006 s; T(10°) = 2,010; T(20°) = 2,021; T(30°) = 2,041; T(45°) = 2,086; T(60°) = 2,153; T(90°) = 2,368 s (rasio 1,180). Bandul "detik" (satu kali lewat = 1 s): L = 0,994 m.

**Sumber yang sudah dibaca.**
- Huygens, *Horologium oscillatorium*, Paris: F. Muguet, 1673. Dibaca dari pindaian Internet Archive `bub_gb_On3nGwI2HJkC` (salinan Biblioteca Nazionale Centrale di Firenze), halaman 9 dan 10 dicek dari gambar halaman; tautan e-rara yang diberikan tertahan pemeriksaan peramban. Dipakai: Pars I hlm. 9 (dua bandul, 34 : 29), hlm. 10 (panjang ∝ kuadrat waktu; bandul tiga kaki 3600 *recursus* per jam).
- OpenStax University Physics Vol. 1, 15.1 (notasi T, f, ω, φ, x = A cos(ωt + φ)).
