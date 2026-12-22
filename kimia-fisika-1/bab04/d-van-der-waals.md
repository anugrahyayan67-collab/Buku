## 4.4 Persamaan van der Waals

Sekarang kita ingin menghitung tekanan gas dari dua pengaruh yang sudah kita kenali. Persamaan van der Waals memperhitungkan keterbatasan ruang gerak molekul dan tarikan di antara mereka secara terpisah.

::: {.ilmuwan}
**Jejak ilmuwan · Johannes Diderik van der Waals, 1873**

Seandainya kita dapat mengurangi volume gas dengan volume semua molekulnya, apakah sisa ruang itu langsung dapat dipakai dalam persamaan gas ideal? Dalam kuliah Nobelnya pada 1910, van der Waals mengingat kembali kesulitan yang ia hadapi saat mengembangkan persamaan untuk gas dan cairan. Begitu ukuran partikel diperhitungkan, yang perlu ia telusuri adalah bagaimana gerak satu partikel dibatasi oleh kehadiran partikel lain. Ia juga membandingkan hasil persamaannya dengan pengamatan Thomas Andrews pada karbon dioksida. Menganggap koreksi volume tetap memudahkan perhitungan, tetapi ia menyadari bahwa anggapan ini perlu diuji ketika gas menjadi rapat.

*Pelajaran untuk kita:* pisahkan pertanyaan tentang besarnya sebuah molekul dari pertanyaan tentang ruang yang tidak bisa dicapai tetangganya. Kedua pertanyaan itu menghasilkan angka berbeda.
:::

**Koreksi ukuran.** Pusat sebuah molekul tidak dapat mendekati pusat tetangganya sesuka hati. Dalam model ini, kita kurangi volume wadah sebesar *nb*, dengan *b* menyatakan volume yang dikecualikan per mol. Jika baru pengaruh ini yang diperhitungkan, kita memperoleh

$$
p = \frac{nRT}{V - nb} .
$$

Koreksi ini menaikkan tekanan: ruang gerak yang lebih sempit membuat molekul menumbuk dinding lebih sering. Inilah pengaruh yang membuat $Z > 1$ pada tekanan tinggi.

Bayangkan dua molekul berbentuk bola keras berjari-jari *s*. Ketika permukaannya bersentuhan, jarak antara kedua pusatnya adalah $2s$. Selama pusat bola pertama tetap, pusat bola kedua tidak dapat memasuki bola berjari-jari $2s$ di sekelilingnya. Karena volume sebanding dengan pangkat tiga jari-jari, ruang yang dikecualikan untuk pasangan itu delapan kali volume satu bola. Bila kita menghitung dari setiap bola, satu pasangan terhitung dua kali. Jadi dalam batas gas renggang, bagian per molekul adalah $8/2=4$ kali volume satu bola. Pada kerapatan tinggi daerah yang dikecualikan bisa saling tumpang tindih. Itu sebabnya penjelasan geometris ini memiliki batas.

**Koreksi tarikan.** Sekarang tahan volume dan suhu tetap. Di dekat dinding, molekul tertarik ke arah bagian dalam gas. Akibatnya tekanan pada dinding berkurang. Dalam pendekatan sederhana ini, banyaknya molekul di lapisan dekat dinding sebanding dengan konsentrasi $n/V$. Jumlah tetangga yang menarik tiap molekul juga sebanding dengan $n/V$. Jika konsentrasi menjadi dua kali lipat, ada dua kali lebih banyak molekul yang mengalami tarikan dan kira-kira dua kali lebih banyak tetangga untuk tiap molekul. Perkiraan pengurangan tekanan menjadi empat kali lipat. Dengan menamai tetapan kesebandingannya *a*, kita peroleh

::: {.inti}
$$
p = \frac{nRT}{V - nb} - a\frac{n^2}{V^2} \qquad \text{atau} \qquad \left(p + \frac{a}{V_\text{m}^2}\right)(V_\text{m} - b) = RT \qquad \text{(4.3)}
$$
**Persamaan van der Waals.** Tetapan *a* menyatakan besarnya koreksi tarikan. Tetapan *b* menyatakan volume yang dikecualikan per mol, yang berbeda dari volume geometris molekul.
:::

Parameter *a* dan *b* dipilih untuk tiap gas berdasarkan data percobaan (Tabel 4.1). Nilai *a* paling kecil untuk helium dan hidrogen, yang tarikan antarmolekulnya lemah. Nilai yang besar dijumpai pada NH₃ dan H₂O, yang molekulnya polar dan saling berikatan hidrogen.

Jangan membaca *a* sebagai ukuran kepolaran saja. Molekul CO₂ tidak mempunyai momen dipol, tetapi nilai *a*-nya 3,640, mendekati nilai NH₃. Awan elektronnya lebih besar daripada awan elektron helium atau nitrogen, sehingga tarikan dispersinya juga lebih kuat. Urutan *b* pun hanya mengikuti ukuran molekul secara kasar. Dalam tabel, *b* untuk N₂ lebih besar daripada *b* untuk O₂ dan Ar. Kedua angka itu dipilih supaya persamaan cocok dengan data suatu gas, jadi kekurangan modelnya ikut terbawa di dalamnya.

| Gas | *a* (L² bar mol⁻²) | *b* (L mol⁻¹) |
|---|---|---|
| He | 0,0346 | 0,0238 |
| H₂ | 0,2476 | 0,02661 |
| N₂ | 1,370 | 0,0387 |
| O₂ | 1,382 | 0,03186 |
| Ar | 1,355 | 0,03201 |
| CH₄ | 2,283 | 0,04278 |
| CO₂ | 3,640 | 0,04267 |
| NH₃ | 4,225 | 0,0371 |
| H₂O | 5,536 | 0,03049 |

Tabel 4.1 Parameter model van der Waals. Pilihan parameter dapat berbeda menurut data yang digunakan untuk menentukannya.

Periksa satuannya sebelum memakai tabel. Karena $a/V_\mathrm{m}^2$ menyatakan tekanan, satuan *a* harus berupa satuan tekanan dikalikan kuadrat volume molar. Satuan *b* harus sama dengan satuan volume molar agar keduanya dapat dikurangkan. Gunakan $V_\mathrm{m}>b$. Jika volume molar sangat besar dibandingkan dengan *b*, kedua koreksi makin kecil dan kita memperoleh kembali perilaku gas ideal.

::: {.contoh}
**Contoh 4.4 · Empat gas dalam wadah yang sama**

Satu mol gas dikurung dalam wadah 0,500 L pada 300 K. Hitung tekanannya menurut persamaan gas ideal dan menurut persamaan van der Waals untuk He, N₂, CH₄, dan CO₂.

**Perkiraan.** Nilai *b* untuk CH₄ dan CO₂ hampir sama. Koreksi ruang geraknya hampir sama besar, tetapi nilai *a* CO₂ lebih besar. Karena itu tekanan CO₂ semestinya lebih rendah daripada tekanan CH₄.

**Penyelesaian.** Untuk keempat gas, tekanan idealnya $p=RT/V_\mathrm{m}=(24{,}942\ \mathrm{L\,bar\,mol^{-1}})/(0{,}500\ \mathrm{L\,mol^{-1}})=49{,}9$ bar. Untuk CO₂, persamaan (4.3) memberi
$$
p = \frac{24{,}942\ \mathrm{L\,bar\,mol^{-1}}}{(0{,}500-0{,}04267)\ \mathrm{L\,mol^{-1}}} - \frac{3{,}640\ \mathrm{L^2\,bar\,mol^{-2}}}{(0{,}500\ \mathrm{L\,mol^{-1}})^2} \approx (54{,}538-14{,}560)\ \mathrm{bar} \approx 40{,}0\ \mathrm{bar}.
$$
Dengan cara yang sama: He 52,2 bar; N₂ 48,6 bar; CH₄ 45,4 bar.

**Memahami hasil.** Semua gas mula-mula mendapat koreksi ke atas karena ruang geraknya terbatas. Untuk helium, tarikan hanya sedikit mengurangi kenaikan ini. Untuk CO₂, tarikan lebih dari cukup untuk menghapus kenaikan tekanan. Itulah sebabnya kedua tekanan akhir berada di sisi yang berbeda dari 49,9 bar.
:::

Kembali ke titik potong pada Gambar 4.1. Tepat saat $Z=1$, tekanan model sama dengan $RT/V_\mathrm{m}$. Jika kita kurangkan tekanan ideal dari kedua ruas persamaan van der Waals, syaratnya menjadi

$$
\frac{RTb}{V_\mathrm{m}(V_\mathrm{m}-b)}=\frac{a}{V_\mathrm{m}^2}.
$$

Ruas kiri adalah tambahan tekanan akibat keterbatasan ruang. Ruas kanan adalah besarnya pengurangan akibat tarikan. Kalikan kedua ruas dengan $V_\mathrm{m}^2(V_\mathrm{m}-b)$. Hasilnya $RTbV_\mathrm{m}=a(V_\mathrm{m}-b)$, sehingga $V_\mathrm{m}=ab/(a-RTb)$. Agar titik potong ini muncul pada volume positif yang berhingga, harus berlaku $a>RTb$. Untuk CO₂ pada 350 K, kedua koreksi sekitar 868 bar pada $V_\mathrm{m}=0{,}06476$ L mol⁻¹. Tekanan akhirnya sekitar 449,3 bar. Dua koreksi yang masing-masing lebih besar daripada tekanan akhir bisa saling menghapus. Sekarang kita tahu mengapa satu titik yang tampak ideal bisa mengecoh.

::: {.contoh}
**Contoh 4.5 · Berapa banyak metana dalam tabung CNG?**

Tabung gas alam terkompresi (CNG) bervolume 50,0 L diisi metana sampai 200 bar pada 25 °C. Berapa kilogram metana di dalamnya menurut (a) persamaan gas ideal, (b) persamaan van der Waals?

**Perkiraan.** Kurva metana pada 350 K masih di bawah satu pada 200 bar. Pada suhu yang lebih rendah ini kita menduga tarikan masih penting sehingga taksiran massa ideal terlalu kecil.

**Rencana.** Kita akan mencari volume molar dari akar persamaan pangkat tiga, lalu menghitung jumlah mol dengan $n=V/V_\mathrm{m}$.

**Penyelesaian.** (a) $n=pV/(RT)=(200\ \mathrm{bar})(50{,}0\ \mathrm{L})/(24{,}79\ \mathrm{L\,bar\,mol^{-1}})\approx403$ mol. Dengan massa molar 16,04 g mol⁻¹ dan angka sebelum pembulatan, massanya 6,47 kg.

(b) Mengalikan (4.3) dengan $V_\text{m}^2$ menghasilkan persamaan pangkat tiga
$$
pV_\text{m}^3 - (pb + RT)V_\text{m}^2 + aV_\text{m} - ab = 0 .
$$
Kita cari akar nyata yang lebih besar daripada *b*. Untuk mencoba sendiri tanpa program, masukkan volume molar 0,100 dan 0,105 L mol⁻¹ ke persamaan tekanan. Hasilnya 204,91 bar dan 191,32 bar. Karena tekanan berubah secara kontinu dalam selang ini, ada volume di antaranya yang memberi tepat 200 bar. Persempit selang itu sampai tekanan cukup dekat dengan 200 bar. Cara lain adalah memakai Python.

```python
import numpy as np
R, T, p = 0.08314, 298.15, 200.0
a, b = 2.283, 0.04278                  # CH4
print(np.roots([p, -(p*b + R*T), a, -a*b]))   # V_m = 0.1017 L/mol
```
Dengan $V_\text{m} \approx 0{,}10169$ L mol⁻¹, kita memperoleh $n=(50{,}0\ \mathrm L)/(0{,}10169\ \mathrm{L\,mol^{-1}})\approx492$ mol. Jadi massanya sekitar 7,89 kg.

**Memahami hasil.** Menurut model van der Waals, massa metana sekitar 22% lebih besar daripada ramalan ideal. Kedua hasil berbeda 1,42 kg. Untuk mengetahui seberapa dekat masing-masing taksiran dengan isi tabung, kita dapat menggunakan hitungan acuan. Volume acuan 0,10212 L mol⁻¹ memberi massa sekitar 7,85 kg. Taksiran ideal terlalu rendah 17,6%, sedangkan taksiran van der Waals terlalu tinggi 0,42%. Angka 22% tadi membandingkan kedua model terhadap hasil ideal. Angka 17,6% membandingkan hasil ideal terhadap acuan.
:::

::: {.kuis}
**Kuis cepat 4.4** Dalam persamaan van der Waals, apa yang terjadi bila $a = 0$ dan $b = 0$? Bila hanya $a = 0$, apakah *Z* lebih besar atau lebih kecil dari 1?
:::

