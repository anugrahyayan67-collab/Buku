## 4.5 Isoterm dan pengembunan

Pada hitungan metana tadi kita mencari satu volume pada satu tekanan. Sekarang bayangkan kita mencatat tekanan setelah setiap gerakan kecil piston dan menunggu sampai suhu kembali ke nilai semula. Grafik tekanan terhadap volume pada suhu tetap disebut **isoterm**.

Thomas Andrews membandingkan isoterm CO₂ pada sejumlah suhu dalam percobaan yang dilaporkannya pada 1869. Bayangkan kita mengulangi pengamatan itu dengan dua suhu yang mengapit suhu kritis. Setiap kali piston kita geser, kalor dapat berpindah melalui dinding silinder hingga suhu gas kembali sama dengan suhu penangas.

Pada suhu tinggi, misalnya 50 °C, isoterm CO₂ menurun mulus ketika volume bertambah. Pada suhu rendah, misalnya 20 °C, sesuatu yang baru terjadi. Mula-mula, ketika gas ditekan, volumenya berkurang dan tekanannya naik seperti biasa. Lalu, pada tekanan tertentu, tetes cairan pertama muncul. Sejak saat itu, menekan piston lebih jauh tidak menaikkan tekanan sama sekali: volume terus berkurang, tetapi yang terjadi hanyalah makin banyak gas berubah menjadi cairan. Isotermnya menjadi **garis mendatar**. Tekanan di sepanjang garis itu adalah **tekanan uap** cairan pada suhu tersebut. Baru setelah semua gas mencair, tekanan naik lagi, dan kali ini dengan sangat curam, karena cairan hampir tidak dapat dimampatkan.

Ikuti kurva terbawah pada Gambar 4.3 dari kanan ke kiri. Persamaan van der Waals untuk satu fase menghasilkan lengkungan naik-turun. Di bagian tengah, memperkecil volume justru menurunkan tekanan. Jika piston sedikit terdorong masuk, tekanan dari dalam makin lemah sehingga piston terdorong lebih jauh lagi. Keadaan seperti ini tidak stabil.

![Gambar 4.3 Isoterm van der Waals. Setiap sumbu menyatakan rasio terhadap nilai di titik kritis, tempat perbedaan cairan dan uap menghilang. Angka 0,85 berarti suhu mutlaknya 85% dari suhu kritis. Pada kurva itu, garis mendatar putus-putus memotong dua daerah yang luasnya sama.](fig/isoterm.png)

Pada kesetimbangan, sebagian zat mengembun. Dalam **konstruksi Maxwell**, kita mengganti lengkungan itu dengan garis mendatar. Garis itu ditarik pada tekanan yang membuat luas yang terpotong di atas garis sama dengan luas di bawahnya (lihat isoterm 0,85 pada Gambar 4.3). Ujung kiri garis itu adalah volume molar cairan, ujung kanannya volume molar gas, dan tingginya adalah tekanan uap yang diramalkan persamaan van der Waals. Pada $T_\text{r} = 0{,}85$, tekanan uap itu $0{,}50\,p_\text{c}$.

Untuk setiap suhu yang memungkinkan cairan dan uap zat murni berdampingan, hanya ada satu tekanan kesetimbangan cair–uap. Bab 10 akan menghubungkan syarat ini dengan energi Gibbs molar kedua fase. Untuk saat ini, perhatikan bahwa kedua ujung garis menunjukkan volume dua fase yang berbeda pada tekanan yang sama.

::: {.contoh}
**Contoh 4.6 · Tiga akar persamaan van der Waals**

Untuk CO₂ pada 280 K dan 50 bar, persamaan van der Waals mempunyai tiga akar nyata. (a) Hitung ketiganya. (b) Apa arti masing-masing? (c) Hitung massa jenis yang bersesuaian dengan akar terkecil dan terbesar.

**Perkiraan.** Cairan menempati volume lebih kecil daripada uap untuk massa yang sama. Jadi akar terkecil semestinya memberi massa jenis tertinggi. Kita belum dapat menetapkan fase yang stabil hanya dari urutan akar.

**Rencana.** Periksa dulu apakah setiap akar lebih besar daripada *b*. Sesudah itu, lihat kemiringan isoterm pada tiap akar. Untuk memilih di antara dua cabang luar, bandingkan tekanan yang diberikan dengan tekanan uap pada 280 K.

**Penyelesaian.** (a) Pakai cara Contoh 4.5 dengan parameter CO₂ dari Tabel 4.1, $T=280$ K dan $p=50$ bar. Ketiga volume molarnya adalah 0,08230, 0,12571, dan 0,30024 L mol⁻¹.

(b) Akar terkecil mewakili cabang cairan dan akar terbesar mewakili cabang uap. Akar tengah berada di bagian yang tidak stabil. Dua akar luar hanya dapat mewakili dua fase yang saling setimbang pada tekanan uap model.

(c) Dengan $\rho=M/V_\mathrm{m}$, cabang cairan memberi $(44{,}01\ \mathrm{g\,mol^{-1}})/(0{,}08230\ \mathrm{L\,mol^{-1}})\approx535$ g L⁻¹. Cabang uap memberi sekitar 147 g L⁻¹.

**Memahami hasil.** Untuk CO₂ nyata pada 280 K, [tabel Span dan Wagner, Tabel 34](https://www.nist.gov/system/files/documents/srd/jpcrd516.pdf#page=53) memberi tekanan uap 4,1607 MPa atau 41,607 bar. Tekanan 50 bar lebih tinggi, sehingga fase stabilnya cair. Namun, konstruksi Maxwell untuk parameter dalam Tabel 4.1 memberi sekitar 52,8 bar. Menurut model itu, 50 bar masih berada di sisi uap. Perbedaan beberapa bar di dekat pengembunan dapat mengubah pilihan fase.
:::

::: {.dalam}
**Lebih dalam · Dari dua luas ke 52,83 bar**

Untuk mencoba garis mendatar pada tekanan $p^*$, sebut kedua akar terluar $v_1$ dan $v_3$. Keduanya volume molar. Pada selang kecil selebar $dv$, luas bertanda antara kurva dan garis adalah $[p(v)-p^*]\,dv$. Daerah di atas garis memberi sumbangan positif dan daerah di bawahnya negatif. Kita mencari tekanan yang membuat jumlahnya nol.

$$
A=\int_{v_1}^{v_3}[p(v)-p^*]\,dv
=RT\ln\frac{v_3-b}{v_1-b}+a\left(\frac1{v_3}-\frac1{v_1}\right)-p^*(v_3-v_1).
$$

Rasio di dalam logaritma tidak bersatuan. Ketiga suku mempunyai satuan L bar mol⁻¹. Pada 280 K, untuk $p^*=52$ bar, luas bersihnya +0,157 L bar mol⁻¹. Jika garis dinaikkan ke 53 bar dan semua titik potong dihitung ulang, luasnya menjadi −0,031 L bar mol⁻¹. Perubahan tanda ini mengapit jawabannya. Dengan mempersempit selang, kita memperoleh 52,83 bar. Ramalan ini sekitar 27% di atas tekanan acuan. Ketelitian kita dalam menemukan akar tidak memperbaiki ketelitian persamaan yang kita pakai.
:::

::: {.kuis}
**Kuis cepat 4.5** Mengapa tekanan tidak naik ketika gas yang sedang mencair ditekan lebih lanjut pada suhu tetap?
:::

