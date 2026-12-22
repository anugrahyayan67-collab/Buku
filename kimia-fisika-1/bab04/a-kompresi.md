# Bab 4 Gas nyata dan batas model ideal

Dua silinder berisi gas, masing-masing satu mol. Silinder pertama berisi nitrogen, silinder kedua karbon dioksida. Kita jaga keduanya pada 350 K dan kita atur beban pada masing-masing piston hingga tekanan gas mencapai 100 bar. Jika luas penampang kedua silinder sama, apakah kedua piston akan berhenti pada ketinggian yang sama?

Dalam model gas ideal, jenis molekul tidak muncul dalam persamaan volume. Dengan $R=0{,}08314$ L bar K⁻¹ mol⁻¹, kedua piston semestinya berhenti di tanda yang sama.

$$
V_\mathrm{m,ideal}=\frac{RT}{p}=\frac{(0{,}08314\ \mathrm{L\,bar\,K^{-1}\,mol^{-1}})(350\ \mathrm K)}{100\ \mathrm{bar}}=0{,}29099\ \mathrm{L\,mol^{-1}}.
$$

Mari kita tandai posisi itu pada dinding kedua silinder, lalu bandingkan dengan volume dari persamaan acuan masing-masing zat. Persamaan acuan merangkum banyak pengukuran sifat fluida. Angka di bawah adalah hasil hitungan dengan persamaan tersebut melalui CoolProp. Kita akan memakainya sebagai pembanding saat menguji model yang lebih sederhana.

| Gas | Volume satu mol pada 350 K dan 100 bar |
|---|---:|
| N₂ | 0,2988 L |
| CO₂ | 0,1923 L |

Piston nitrogen berhenti sedikit lebih tinggi daripada tanda kita. Piston karbon dioksida turun jauh melewatinya. Pada suhu dan tekanan yang sama, tiap mol nitrogen menempati ruang lebih besar daripada yang kita duga, sedangkan tiap mol CO₂ menempati ruang lebih kecil. Sebelum mencoba menjelaskan perbedaan arah ini, kita perlu mengukur besarnya penyimpangan dengan cara yang sama bagi kedua gas.

::: {.kuis}
**Pertanyaan pembuka**

1. Bagaimana kita membandingkan penyimpangan kedua gas dengan satu angka tanpa satuan?
2. Jika suatu gas tepat memenuhi $pV=nRT$ pada satu tekanan, apa yang perlu diperiksa sebelum memakai persamaan itu pada tekanan lain?
3. Bagaimana jarak antarmolekul menentukan apakah dua molekul saling menarik atau menolak?
4. Mengapa kita perlu mengoreksi volume dan tekanan sekaligus ketika gas makin rapat?
5. Mengapa pada suhu tertentu kita dapat mengembunkan uap dengan menekannya, sedangkan pada suhu lain permukaan cairan tak kunjung muncul?
6. Mengapa sedikit perubahan tekanan di dekat titik kritis dapat mengubah kemampuan CO₂ melarutkan kafein?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Menghitung faktor kompresi dan menyatakan galat relatif dengan acuan yang jelas.
2. Menghubungkan tarikan dan tolakan dengan tekanan gas pada volume tetap.
3. Membedakan jarak saat gaya nol dari jarak saat energi potensial nol.
4. Menghitung tekanan dan isi tabung dengan persamaan van der Waals.
5. Menafsirkan akar persamaan kubik dan membaca daerah dua fase pada isoterm.
6. Menurunkan tetapan kritis serta membandingkan dua gas pada keadaan sehubungan.
7. Memperkirakan penyimpangan pada tekanan rendah dari koefisien virial dan suhu Boyle.
8. Menguji ketelitian beberapa persamaan keadaan terhadap nilai acuan.
9. Menentukan daerah superkritis dan menjelaskan cara tekanan memengaruhi proses ekstraksi.
:::

::: {.mat}
**Prasyarat**

Gunakan tekanan absolut dan suhu dalam kelvin. Ingat kembali volume molar $V_\mathrm{m}=V/n$ dan persamaan gas ideal di subbab 2.4 serta hubungan suhu dengan gerak molekul di subbab 3.3. Untuk membaca kurva, perhatikan arah perubahan dan kemiringannya seperti di subbab 1.7.
:::

::: {.strategi}
**Jalur baca**

**Saat pertama membaca**, ikuti 4.1, 4.2, 4.4, 4.5, lalu bagian awal 4.6 sampai kuis pertamanya. Urutan ini membawa kita dari dua piston yang berhenti di tempat berbeda ke penjelasannya, lalu ke syarat agar gas dapat mengembun. Kotak *Lebih dalam* tentang luas Maxwell dan penurunan titik kritis boleh dilewati dahulu.

**Pendalaman.** Subbab 4.3 memberi bentuk pada tarikan dan tolakan yang sudah kita bahas dengan kata-kata. Sisa 4.6 membandingkan gas pada skala kritisnya masing-masing. Subbab 4.7 memperlihatkan mengapa sebuah model dapat tepat di satu tekanan tetapi meleset di tekanan lain.

**Pencarian kembali.** Untuk menghitung isi tabung bertekanan, lihat Contoh 4.5. Bila yang diketahui hanya suhu dan tekanan kritis, lihat Contoh 4.8. Untuk koreksi pada tekanan rendah, pakai Contoh 4.10. Bila persamaan kubik memberi tiga akar, Contoh 4.6 menunjukkan cara memilihnya.

**Cek setelah contoh.** Setelah Contoh 4.1, kalikan tekanan ideal dengan faktor kompresi yang kamu peroleh. Hasilnya harus mengembalikan 40,0 bar sampai batas pembulatan. Jika hasilnya justru melebihi tekanan ideal, periksa urutan pembagian dan pastikan kedua tekanan dibandingkan pada volume yang sama.
:::

## 4.1 Faktor kompresi $Z$

Selisih volume sebesar 0,01 L terasa kecil bila volume gas mencapai beberapa liter. Untuk sampel yang hanya menempati 0,02 L, selisih yang sama berarti separuh volumenya. Agar ukuran penyimpangan tidak bergantung pada banyaknya sampel, kita bagi volume molar gas dengan volume molar ideal pada suhu dan tekanan yang sama. Rasio ini disebut **faktor kompresi**.

$$
Z = \frac{V_\text{m}}{V_{\text{m,ideal}}} = \frac{pV_\text{m}}{RT} , \qquad \text{(4.1)}
$$

dengan $V_{\text{m,ideal}} = RT/p$ volume molar gas ideal. Untuk gas ideal, $Z = 1$ pada semua kondisi. Untuk gas nyata, *Z* memberi tahu kita ke arah mana gas itu menyimpang:

* Bila $Z < 1$, gas menempati volume lebih kecil daripada ramalan ideal.
* Bila $Z > 1$, gas menempati volume lebih besar daripada ramalan ideal.

Dalam kedua silinder tadi, satuan L mol⁻¹ pada pembilang dan penyebut saling menghapus. Dengan menyimpan angka sebelum pembulatan, kita memperoleh

$$
Z_{\mathrm{N_2}}\approx\frac{0{,}2988\ \mathrm{L\,mol^{-1}}}{0{,}2910\ \mathrm{L\,mol^{-1}}}\approx1{,}027,\qquad
Z_{\mathrm{CO_2}}\approx\frac{0{,}1923\ \mathrm{L\,mol^{-1}}}{0{,}2910\ \mathrm{L\,mol^{-1}}}\approx0{,}661.
$$

Untuk menaksir volume tabung, kita mungkin ingin tahu seberapa besar kesalahan jika memakai angka ideal. Sekarang pembaginya adalah volume acuan. Karena $V_{\mathrm{m,ideal}}/V_\mathrm{m}=1/Z$, galat relatif bertanda adalah $(1/Z-1)\times100\%$. Ramalan ideal untuk N₂ terlalu rendah 2,6%, sedangkan untuk CO₂ terlalu tinggi 51,3%. Jika toleransinya 5%, kita bisa memakai persamaan ideal untuk satu silinder saja.

Gambar 4.1 mempertahankan suhu 350 K sambil mengubah tekanan. Garis-garisnya dihitung dengan **model van der Waals** yang akan kita bangun di subbab 4.4. Perhatikan dahulu ujung kirinya. Ketika tekanan mendekati nol, semua kurva menuju satu. Interaksi antarmolekul makin jarang berpengaruh karena molekul makin berjauhan. Pada 100 bar, baca juga letak kedua tanda silang. Itulah nilai acuan dari pembuka. Jarak vertikal tanda silang dari kurva gas yang sama menunjukkan keterbatasan model.

![Gambar 4.1 Faktor kompresi pada 350 K dari perhitungan van der Waals. Garis mendatar menandai ramalan ideal. Tanda silang menunjukkan hitungan acuan CoolProp. Tiga lingkaran pada kurva CO₂ menunjukkan keadaan yang akan kita uji.](fig/kompresi.png)

::: {.otak}
**Otak-atik · Seberapa jauh kita boleh bergeser?**

Ikuti kurva CO₂ setelah melewati titik terendahnya. Di sekitar 450 bar, kurva hampir tepat memotong garis $Z=1$. Tutup angka di bawah 400 dan 500 bar dan duga apakah kedua nilainya akan berada di sisi yang sama dari garis acuan.

| Tekanan (bar) | 400 | 450 | 500 |
|---|---:|---:|---:|
| $Z$ hitungan | 0,913 | 1,001 | 1,089 |

Misalkan kita ingin membandingkan kedua model dan hanya menerima selisih volume sampai 1% dari volume **ideal**. Ukurannya adalah $100|Z-1|\%$. Titik tengah lolos dengan selisih sekitar 0,1%. Di sebelah kiri volumenya 8,7% lebih kecil dan di sebelah kanan 8,9% lebih besar. Kita tidak dapat memakai persamaan ideal untuk menggantikan kurva van der Waals di seluruh rentang 400–500 bar dengan toleransi tadi. Untuk menentukan batas yang lebih dekat, ulangi pengujian dengan langkah tekanan yang lebih kecil.
:::

Bila langkahnya diperkecil menjadi 5 bar, model memberi $Z=0{,}99240$ pada 445 bar dan $Z=1{,}00995$ pada 455 bar. Keduanya masih memenuhi batas 1%. Pada 440 dan 460 bar, selisihnya sudah mencapai 1,64% dan 1,87%. Jadi kita telah mengapit kedua batas daerah itu dalam model.

::: {.awas}
**Garis mana yang sedang kita uji?** Lihat tanda silang pada 450 bar. Untuk CO₂, perhitungan acuan memberi $Z=0{,}7903$. Jika kita memakai persamaan ideal, volume yang kita ramalkan terlalu besar sekitar $(1/0{,}7903-1)\times100\%=26{,}5\%$. Menurut persamaan acuan itu, CO₂ pada 350 K baru kembali ke $Z=1$ di sekitar 614 bar, jauh di luar rentang gambar. Kita baru saja menemukan tempat dua persamaan sederhana hampir sepakat. Untuk memutuskan apakah salah satunya cukup teliti bagi CO₂, kita tetap memerlukan pembanding dari luar kedua persamaan itu.
:::

Mengapa model van der Waals bisa kembali memberi volume ideal pada satu tekanan tinggi? Simpan pertanyaan ini sewaktu kita beralih dari volume satu mol gas ke jarak antara dua molekul.

::: {.contoh}
**Contoh 4.1 · Menghitung faktor kompresi dari data**

Dalam contoh ilustratif ini, pada 300 K, satu mol CO₂ yang dikurung dalam wadah 0,500 L dianggap bertekanan 40,0 bar. (a) Hitung *Z*. (b) Berapa tekanan yang diramalkan persamaan gas ideal, dan berapa persen kesalahannya?

**Perkiraan.** Pada 300 K, nilai *RT* mendekati 25 L bar mol⁻¹. Membaginya dengan setengah liter per mol memberi tekanan ideal sekitar 50 bar. Tekanan yang diberikan hanya sekitar empat perlima nilai itu, sehingga kita menduga *Z* dekat 0,8.

**Penyelesaian.** (a) Dengan $R = 0{,}083\,14$ L bar K⁻¹ mol⁻¹:
$$
Z = \frac{(40{,}0\ \text{bar})(0{,}500\ \text{L mol}^{-1})}{(0{,}083\,14\ \text{L bar K}^{-1}\text{mol}^{-1})(300\ \text{K})} = 0{,}802 .
$$
(b) Gas ideal: $p = RT/V_\text{m} = 49{,}9$ bar, 25% terlalu tinggi.

**Memahami hasil.** Dua persentase muncul karena pembaginya berbeda. Dibandingkan dengan 49,9 bar, tekanan 40,0 bar lebih rendah sekitar 20%. Untuk menilai kesalahan ramalan, kita memakai 40,0 bar sebagai acuan. Selisih 9,9 bar itu sekarang merupakan sekitar 25% dari nilai acuan.
:::

::: {.kuis}
**Kuis cepat 4.1** Untuk suatu gas, $Z = 1{,}10$ pada kondisi tertentu. Apakah volume molarnya lebih besar atau lebih kecil daripada gas ideal pada suhu dan tekanan yang sama? Berapa persen?
:::

