# Pedoman penulisan *Kimia Analitik 1: Dasar Analisis dan Pemisahan*

Ikuti `../PANDUAN-BUKU.md`, `../PROMPT-BUKU.md`, dan `../DESAIN-BUKU.md`. Hal khusus buku ini:

## Pembaca
Mahasiswa semester 2 yang sudah mengikuti Kimia Dasar dan sedang mengikuti Termodinamika Kimia serta Kimia Anorganik 1. Hasil termodinamika (ΔG° = −RT ln K, aktivitas, Nernst, Raoult) **tidak diturunkan ulang**: dipakai dengan rujukan bab dan subbab *Termodinamika Kimia*.

## Permintaan penyusun (12-12-2026)
"Pakai buku-buku internasional kimia analitik sebagai rujukan, ambil materi dari banyak buku, jangan sampai salah materi. Bab dan subbab lengkap, pemahaman konsep dari dasar sampai mendalam. Cara pengajaran seperti ilmuwan terkemuka yang menyusun bukunya, sehingga pembaca belajar dengan cara berpikir mereka, paham menyeluruh, bisa mengotak-atik, menjawab pertanyaan yang muncul di pikiran, dan berpikir seperti ilmuwan."

## Cara mengajar: berpikir seperti analis
Analis terkemuka (Kolthoff, Richards, Schwarzenbach, Martin dan Synge, Giddings) tidak menghafal prosedur. Mereka menurunkan prosedur dari kesetimbangan dan dari sumber galat. Buku ini mengajarkan kebiasaan itu:

1. **Setiap prosedur diturunkan, bukan diberikan.** Sebelum langkah laboratorium disebut, tanyakan: apa yang ingin diukur, reaksi apa yang dipakai, apa yang bisa mengganggu, dan seberapa besar pengaruhnya pada hasil. Prosedur muncul sebagai jawaban ("karena itu kita menambahkan … supaya …").
2. **Perkirakan dulu, hitung kemudian.** Contoh soal yang menghitung diberi langkah **Perkiraan.** (angka kasar, orde besaran) sebelum **Penyelesaian.**, lalu hasil dibandingkan dengan perkiraan.
3. **Setiap pendekatan diuji.** Bila ada asumsi (misalnya *x* ≪ *C*), hasilnya selalu dicek dan dinyatakan berapa persen galat yang ditimbulkannya.
4. **Pikirkan galat sebelum mengukur.** Setiap metode dibahas bersama sumber galatnya: mana yang sistematik, mana yang acak, mana yang paling besar, dan bagaimana mengurangi yang paling besar dulu.
5. **Otak-atik.** Setelah contoh penting, kotak `.otak` (**Otak-atik**) mengubah satu parameter ("Bagaimana jika sampelnya dua kali lebih encer?", "… jika pH dinaikkan satu satuan?") dan menunjukkan akibatnya dengan hitungan singkat. Tujuannya: pembaca melihat bagaimana hasil bergantung pada setiap besaran, bukan sekadar satu jawaban.
6. **Pertanyaan yang muncul di kepala dijawab.** Paragraf disusun mengikuti pertanyaan yang wajar muncul ("Mengapa tidak langsung …?", "Bukankah …?"). Pertanyaan itu ditulis terang-terangan lalu dijawab.
7. **Jejak ilmuwan.** Kotak `.ilmuwan` (**Jejak ilmuwan**, satu atau dua per bab) menceritakan bagaimana seorang ilmuwan menghadapi masalah analitik nyata: pertanyaannya, kesulitannya, cara berpikirnya, dan pelajaran untuk kita. Semua fakta sejarah (nama, tahun, angka) dicek ke sumber yang dapat dipercaya (nobelprize.org, memoar biografi NAS, artikel asli, buku sejarah kimia) dan sumbernya dicatat di `SUMBER.md`. Jangan mengarang kutipan langsung.
8. **Konsep dari dasar sampai mendalam.** Setiap subbab bergerak dari gambaran sederhana → definisi → hitungan → kasus nyata → batas model. Bagian yang lebih dalam diberi kotak `.dalam` supaya pembaca pemula bisa melewatinya tanpa kehilangan alur.

## Gaya lain
- **Data nyata.** Contoh dari laboratorium kimia, pangan, air, lingkungan, farmasi, klinik, dan industri Indonesia bila ada (kadar garam ikan asin, kesadahan air sumur, asam cuka dapur, vitamin C, nitrogen pupuk).
- Kalimat penjelas sebanyak yang diperlukan, tanpa langkah yang dilompati (`PROMPT-BUKU.md`).

## Notasi
- Koma desimal. Konsentrasi molar *c* atau [X] (mol L⁻¹, ditulis M); konsentrasi analitik (formal) *c*ₓ atau *F*; aktivitas *a*ₓ, koefisien aktivitas γₓ.
- Tetapan: *K*ₐ, *K*_b, *K*_w, *K*ₛₚ, β*ₙ* (keseluruhan), *K*ₙ (bertahap), *K*′ (bersyarat), *K*_D (koefisien distribusi), *D* (perbandingan distribusi).
- Potensial baku *E*° dan potensial formal *E*°′ dalam V terhadap SHE pada 25 °C.
- Statistika: rerata $\bar{x}$, simpangan baku sampel *s*, simpangan baku populasi σ, derajat kebebasan ν (atau *N* − 1), simpangan baku relatif RSD (%).
- Massa molar *M* (g mol⁻¹), dihitung dari massa atom IUPAC 2021 dengan empat sampai lima angka penting.

## Kotak tambahan (selain kotak seri)
| Div | Judul tebal pertama | Dipakai untuk |
|---|---|---|
| `::: {.ilmuwan}` | **Jejak ilmuwan · Nama, tahun** | kisah dan cara berpikir ilmuwan; diakhiri kalimat *Pelajaran untuk kita* |
| `::: {.otak}` | **Otak-atik** | variasi contoh: "bagaimana jika …" dengan hitungan singkat |

Label langkah contoh tambahan: **Perkiraan.** (sebelum *Penyelesaian*).

## Gambar
matplotlib, palet gambar seri (`CLAUDE.md`). Skrip di `alat/gambar/babNN.py`, PNG di `babNN/fig/`. Kurva titrasi, diagram tangga, dan diagram spesiasi dihitung dari persamaan yang sama dengan teks (bukan digambar kira-kira).

## Desain
Gaya Edisi seri (`edisi/`), palet sendiri **toska petrol** (kesan larutan dan alat gelas): tua `#0b3a44`, utama `#13808f`, muda `#9ad6de`; aksen **emas** `#b9801a` / `#e9b949` sama dengan buku lain.

## Urutan kerja
Bab 1 → 18 berurutan (Bab 6–13 memakai Bab 4–5; Bab 16 memakai Bab 4–5; Bab 18 memakai Bab 14 dan 16). Satu sesi satu bab.

## Daftar periksa mutu tiap bab
1. **Kelengkapan**: cocokkan subbab dengan bab yang sama di Skoog, Harris, Harvey, Christian, Day & Underwood (dan Vogel/Svehla untuk Bab 6), serta RPS. Topik yang ada di sedikitnya dua buku acuan harus ada.
2. **Kebenaran**: setiap fakta, tetapan, dan prosedur dicek ke sedikitnya satu buku acuan; angka dihitung Python (`alat/hitung_babNN.py`).
3. **Cara berpikir**: ada *Perkiraan* pada contoh hitungan, pendekatan selalu diuji, ada kotak *Otak-atik* dan *Jejak ilmuwan*, pertanyaan wajar dijawab.
4. Kalimat penjelas, gambaran sebelum rumus, kotak *Awas* untuk kesalahan umum.
5. Gambar diperiksa visual; PDF dicetak dan diperiksa.
