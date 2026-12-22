<!-- PEMBUKA Bab 12 Edisi 1 -->
# Bab 12 Kesetimbangan Kimia

Pada awal abad ke-20, dunia menghadapi krisis yang jarang diingat sekarang: pupuk nitrogen hampir habis. Sumber utamanya, endapan sendawa di gurun Chili, diperkirakan hanya cukup untuk beberapa dasawarsa, padahal udara yang kita hirup berisi 78% nitrogen. Masalahnya, molekul N₂ hampir tidak mau bereaksi. Fritz Haber berhasil mereaksikannya dengan hidrogen menjadi amonia, tetapi reaksi itu tidak pernah berjalan tuntas. Pada suhu yang cukup tinggi agar reaksi berlangsung cepat, hanya beberapa persen amonia terbentuk sebelum reaksi seolah-olah berhenti. Pertanyaan yang harus dijawab Haber adalah pertanyaan termodinamika: di titik mana reaksi berhenti, dan bagaimana titik itu dapat digeser?

Jawabannya, yang kini memberi makan hampir separuh umat manusia, ada di bab ini. Setiap reaksi kimia dalam sistem tertutup akhirnya mencapai **kesetimbangan**, keadaan ketika reaksi maju dan reaksi balik berlangsung sama cepat sehingga komposisi tidak berubah lagi. Di Kimia Dasar, kesetimbangan dirumuskan lewat tetapan kesetimbangan *K* dan asas Le Chatelier, yang dihafal sebagai aturan. Di sini kita akan menurunkan keduanya dari potensial kimia. Hasil utamanya adalah salah satu persamaan terpenting dalam kimia:

$$
\Delta_\text{r}G^\circ = -RT\ln K .
$$

Dengan persamaan ini, tabel energi Gibbs pembentukan dari Bab 7 berubah menjadi tabel tetapan kesetimbangan untuk reaksi apa pun. Dan dengan persamaan Gibbs–Helmholtz dari Bab 7, kita akan memperoleh cara meramalkan bagaimana *K* berubah dengan suhu: persamaan van 't Hoff.

::: {.strategi}
**Pertanyaan pembuka**

1. Mengapa reaksi berhenti sebelum pereaksi habis, padahal Δ*G*° negatif?
2. Apa hubungan antara energi Gibbs standar reaksi dan tetapan kesetimbangan?
3. Mengapa tetapan kesetimbangan reaksi yang sama dapat dinyatakan dalam beberapa bentuk (*K*, *K*_c, *K*_x)?
4. Bagaimana tekanan dan gas lembam menggeser kesetimbangan?
5. Mengapa sintesis amonia dilakukan pada 450 °C dan 200–300 bar, padahal hasilnya lebih besar pada suhu rendah?
6. Apakah asas Le Chatelier selalu benar?
7. Bagaimana sel hidup menjalankan reaksi yang Δ*G*°-nya positif?
:::

::: {.tujuan}
**Tujuan belajar**

Setelah mempelajari bab ini, kamu mampu:

1. Mendefinisikan kemajuan reaksi dan energi Gibbs reaksi, serta menjelaskan mengapa *G* mempunyai minimum.
2. Menurunkan $\Delta_\text{r}G = \Delta_\text{r}G^\circ + RT\ln Q$ dan $\Delta_\text{r}G^\circ = -RT\ln K$.
3. Mengubah *K* menjadi *K*_c dan *K*_x, dan menangani kesetimbangan heterogen.
4. Menghitung komposisi kesetimbangan dari *K* dan komposisi awal.
5. Meramalkan pengaruh tekanan dan gas lembam pada komposisi kesetimbangan.
6. Memakai persamaan van 't Hoff untuk menghitung *K* pada suhu lain dan $\Delta_\text{r}H^\circ$ dari data *K*.
7. Menjelaskan asas Le Chatelier secara termodinamika beserta batasnya.
8. Memakai keadaan standar biokimia dan menghitung Δ*G* reaksi dalam sel.
:::

::: {.mat}
**Prasyarat**

Dari Bab 7: $\Delta_\text{r}G^\circ$ dari tabel (Tabel 7.1) dan persamaan Gibbs–Helmholtz (subbab 7.7). Dari Bab 9 dan 10: potensial kimia gas ideal $\mu = \mu^\circ + RT\ln(p/p^\circ)$, zat terlarut $\mu = \mu^\circ + RT\ln a$, dan fugasitas. Dari Kimia Dasar: stoikiometri dan tabel "awal–perubahan–kesetimbangan". Dari matematika: logaritma dan eksponen, serta menyelesaikan persamaan kuadrat.
:::


## 12.1 Energi Gibbs reaksi dan kemajuan reaksi

Ambil reaksi sederhana yang dapat dilihat dengan mata: $\text{N}_2\text{O}_4(g) \rightleftharpoons 2\text{NO}_2(g)$. Dinitrogen tetroksida tidak berwarna; nitrogen dioksida berwarna cokelat. Masukkan N₂O₄ murni ke dalam labu tertutup pada suhu kamar, dan warna cokelat muncul, makin pekat, lalu berhenti pada kepekatan tertentu. Mengapa berhenti di situ?

Untuk menjawabnya, kita perlu satu variabel yang menyatakan sejauh mana reaksi telah berjalan. Untuk reaksi umum $\sum\nu_\text{J}\text{J} = 0$, dengan koefisien stoikiometri $\nu_\text{J}$ positif untuk hasil dan negatif untuk pereaksi, banyaknya setiap zat berubah sesuai stoikiometri: $dn_\text{J} = \nu_\text{J}\,d\xi$. Variabel ξ disebut **kemajuan reaksi**, dengan satuan mol. Untuk N₂O₄ → 2NO₂, bila ξ = 0,3 mol, berarti 0,3 mol N₂O₄ telah bereaksi dan 0,6 mol NO₂ telah terbentuk.

Pada suhu dan tekanan tetap, persamaan fundamental (9.5) memberi perubahan energi Gibbs ketika reaksi maju sebesar *dξ*:
$$
dG = \sum_\text{J}\mu_\text{J}\,dn_\text{J} = \left(\sum_\text{J}\nu_\text{J}\mu_\text{J}\right)d\xi .
$$
Laju perubahan *G* terhadap kemajuan reaksi diberi nama:

::: {.inti}
$$
\Delta_\text{r}G = \left(\frac{\partial G}{\partial\xi}\right)_{T,p} = \sum_\text{J}\nu_\text{J}\mu_\text{J} . \qquad \text{(12.1)}
$$
**Energi Gibbs reaksi**: kemiringan kurva *G* terhadap ξ pada komposisi saat itu. Bila $\Delta_\text{r}G < 0$, reaksi maju spontan; bila $\Delta_\text{r}G > 0$, reaksi balik yang spontan; bila $\Delta_\text{r}G = 0$, sistem dalam kesetimbangan.
:::

Perhatikan bahwa $\Delta_\text{r}G$ di sini **bukan** selisih energi Gibbs antara keadaan awal dan akhir. Ia adalah turunan, yang nilainya berubah ketika komposisi berubah, karena setiap potensial kimia bergantung pada komposisi. Huruf Δ dipertahankan karena, seperti akan kita lihat, ia dapat dihitung sebagai "hasil dikurangi pereaksi" dari potensial kimia.

Mengapa *G* mempunyai minimum? Gambar 12.1 menjawabnya. Bila potensial kimia setiap zat tidak bergantung pada komposisi, *G* akan berubah lurus dari N₂O₄ murni ke NO₂ murni (garis putus-putus), dan reaksi akan berjalan tuntas ke arah ujung yang lebih rendah, atau tidak sama sekali. Tetapi begitu sedikit NO₂ terbentuk, kedua gas **bercampur**, dan pencampuran selalu menurunkan *G* (subbab 9.5). Suku pencampuran ini paling curam di dekat zat murni, sehingga kurva *G* selalu turun dulu, berapa pun posisi kedua ujungnya. Minimum kurva, tempat kemiringan $\Delta_\text{r}G$ nol, adalah kesetimbangan.

![Gambar 12.1 Energi Gibbs campuran N₂O₄–NO₂ terhadap kemajuan reaksi pada 25 °C dan 1 bar, mulai dari 1 mol N₂O₄. Garis putus-putus: tanpa suku pencampuran. Kurva: dengan pencampuran. Walaupun NO₂ murni mempunyai *G* lebih tinggi daripada N₂O₄ murni, kurva mempunyai minimum pada ξ ≈ 0,19 mol, yaitu kesetimbangan.](fig/b12-gxi.png){width=72%}

::: {.contoh}
**Contoh 12.1 · Ke mana reaksi berjalan?**

Pada 25 °C, $\Delta_\text{r}G^\circ = +4{,}73$ kJ mol⁻¹ untuk $\text{N}_2\text{O}_4(g) \rightarrow 2\text{NO}_2(g)$. Suatu campuran berisi N₂O₄ dengan tekanan parsial 0,80 bar dan NO₂ 0,20 bar. Hitung $\Delta_\text{r}G$ dan tentukan arah reaksi.

**Penyelesaian.** Dari (12.1) dengan $\mu_\text{J} = \mu_\text{J}^\circ + RT\ln(p_\text{J}/p^\circ)$:
$$
\Delta_\text{r}G = 2\mu_{\text{NO}_2} - \mu_{\text{N}_2\text{O}_4} = \Delta_\text{r}G^\circ + RT\ln\frac{(p_{\text{NO}_2}/p^\circ)^2}{p_{\text{N}_2\text{O}_4}/p^\circ} = 4{,}73 + (2{,}479)\ln\frac{(0{,}20)^2}{0{,}80} = 4{,}73 - 7{,}43 = -2{,}70\ \text{kJ mol}^{-1} .
$$
Negatif: N₂O₄ masih terurai lebih lanjut.

**Memahami hasil.** Δ*G*° positif tidak berarti reaksi tidak terjadi. Ia hanya berarti reaksi tidak spontan bila **semua** zat berada pada keadaan standarnya (masing-masing 1 bar). Pada campuran yang miskin hasil, suku logaritma negatif dan dapat mengalahkan Δ*G*°. Setiap reaksi berjalan ke arah yang menurunkan *G* dari komposisi tempat ia berada.
:::

::: {.kuis}
**Kuis cepat 12.1** Mengapa kurva *G* pada Gambar 12.1 tidak pernah mempunyai minimum tepat di ξ = 0 atau ξ = 1?
:::


## 12.2 Energi Gibbs standar reaksi dan tetapan kesetimbangan

Contoh 12.1 sudah memperlihatkan polanya. Secara umum, untuk setiap zat $\mu_\text{J} = \mu_\text{J}^\circ + RT\ln a_\text{J}$, dengan $a_\text{J}$ aktivitas (untuk gas ideal $a = p/p^\circ$, untuk zat terlarut encer ideal $a = b/b^\circ$, untuk padatan dan cairan murni $a = 1$). Masukkan ke (12.1):
$$
\Delta_\text{r}G = \sum\nu_\text{J}\mu_\text{J}^\circ + RT\sum\nu_\text{J}\ln a_\text{J} = \Delta_\text{r}G^\circ + RT\ln\prod_\text{J}a_\text{J}^{\nu_\text{J}} .
$$
Hasil kali di ruas kanan disebut **kuosien reaksi** *Q*: aktivitas hasil dipangkatkan koefisiennya, dibagi aktivitas pereaksi dipangkatkan koefisiennya. Maka

::: {.inti}
$$
\Delta_\text{r}G = \Delta_\text{r}G^\circ + RT\ln Q , \qquad Q = \prod_\text{J}a_\text{J}^{\nu_\text{J}} . \qquad \text{(12.2)}
$$
**Energi Gibbs reaksi pada komposisi apa pun.** $\Delta_\text{r}G^\circ$ tetap (bergantung pada suhu saja); seluruh ketergantungan pada komposisi ada di *Q*.
:::

Pada kesetimbangan, $\Delta_\text{r}G = 0$, dan nilai *Q* pada saat itu diberi nama **tetapan kesetimbangan** *K*:

::: {.inti}
$$
\Delta_\text{r}G^\circ = -RT\ln K , \qquad K = \left(\prod_\text{J}a_\text{J}^{\nu_\text{J}}\right)_\text{setimbang} . \qquad \text{(12.3)}
$$
**Hubungan dasar kesetimbangan kimia.** *K* tidak bersatuan, karena setiap aktivitas tidak bersatuan, dan hanya bergantung pada suhu.
:::

Inilah "hukum aksi massa" Kimia Dasar, kini diturunkan, bukan dihafal. Penurunan ini juga menjelaskan dua hal yang di Kimia Dasar hanya disebut aturan. Pertama, padatan dan cairan murni tidak muncul dalam *K*, karena aktivitasnya satu. Kedua, *K* tidak bersatuan, karena setiap tekanan selalu dibagi tekanan standar dan setiap molalitas dibagi molalitas standar.

Persamaan (12.3) juga dapat dibaca sebagai $K = e^{-\Delta_\text{r}G^\circ/RT}$. Hubungan eksponensial ini membuat *K* sangat peka terhadap $\Delta_\text{r}G^\circ$. Pada 25 °C, *RT* = 2,48 kJ mol⁻¹, sehingga setiap 5,7 kJ mol⁻¹ pada $\Delta_\text{r}G^\circ$ mengubah *K* sepuluh kali lipat.

Tabel 12.1 Hubungan $\Delta_\text{r}G^\circ$ dan *K* pada 25 °C.

| $\Delta_\text{r}G^\circ$ (kJ mol⁻¹) | −100 | −50 | −10 | 0 | +10 | +50 | +100 |
|---|---|---|---|---|---|---|---|
| *K* | $3 \times 10^{17}$ | $6 \times 10^8$ | 57 | 1 | 0,018 | $1{,}7 \times 10^{-9}$ | $3 \times 10^{-18}$ |

Reaksi dengan $\Delta_\text{r}G^\circ$ di bawah sekitar −50 kJ mol⁻¹ praktis berjalan tuntas; di atas +50 kJ mol⁻¹, praktis tidak berjalan. Hanya reaksi dengan $|\Delta_\text{r}G^\circ|$ kurang dari beberapa puluh kJ mol⁻¹ yang menghasilkan campuran kesetimbangan dengan pereaksi dan hasil dalam jumlah yang sebanding. Untuk reaksi-reaksi itulah perhitungan kesetimbangan paling penting.

Gambar 12.2 menampilkan hubungan yang sama sebagai garis lurus: log *K* berbanding lurus dengan $-\Delta_\text{r}G^\circ$, dengan kemiringan $1/(RT\ln10)$. Pada suhu yang lebih tinggi garisnya lebih landai, sehingga $\Delta_\text{r}G^\circ$ yang sama menghasilkan *K* yang lebih dekat ke 1: energi termal yang lebih besar membuat selisih energi Gibbs yang sama "kurang menentukan". Perlu diingat bahwa $\Delta_\text{r}G^\circ$ sendiri juga berubah dengan suhu (subbab 12.6); gambar ini hanya memperlihatkan peran *RT* di penyebut.

![Gambar 12.2 Logaritma tetapan kesetimbangan terhadap $\Delta_\text{r}G^\circ$ pada 298,15 K dan 1000 K. Daerah hijau: reaksi praktis tuntas; daerah jingga: praktis tidak berjalan. Hanya reaksi di antara keduanya yang menghasilkan campuran pereaksi dan hasil dalam jumlah sebanding.](fig/b12-logK.png){width=80%}

::: {.contoh}
**Contoh 12.2 · Tiga tetapan dari tabel**

Hitung *K* pada 25 °C untuk (a) $\text{N}_2\text{O}_4(g) \rightleftharpoons 2\text{NO}_2(g)$; (b) $\text{N}_2(g) + 3\text{H}_2(g) \rightleftharpoons 2\text{NH}_3(g)$; (c) $\text{CO}(g) + \text{H}_2\text{O}(g) \rightleftharpoons \text{CO}_2(g) + \text{H}_2(g)$. Pakai Tabel 7.1.

**Penyelesaian.** (a) $\Delta_\text{r}G^\circ = 2(51{,}31) - 97{,}89 = +4{,}73$ kJ mol⁻¹; $K = \exp(-4730/2479) = 0{,}148$.

(b) $\Delta_\text{r}G^\circ = 2(-16{,}45) = -32{,}90$ kJ mol⁻¹; $K = \exp(32\,900/2479) = 5{,}8 \times 10^5$.

(c) $\Delta_\text{r}G^\circ = -394{,}36 - (-137{,}17 - 228{,}57) = -28{,}62$ kJ mol⁻¹; $K = 1{,}0 \times 10^5$.

**Memahami hasil.** Pada suhu kamar, sintesis amonia dan reaksi pergeseran air–gas sangat menguntungkan: kesetimbangannya jauh di sisi hasil. Masalah keduanya di industri adalah **laju**: pada 25 °C keduanya praktis tidak berjalan. Untuk mempercepatnya, suhu dinaikkan, dan seperti akan kita lihat di subbab 12.6, kenaikan suhu justru menurunkan *K* kedua reaksi eksoterm ini. Penguraian N₂O₄, dengan *K* mendekati satu, adalah contoh kesetimbangan yang benar-benar "di tengah".
:::

::: {.contoh}
**Contoh 12.3 · Aturan penggabungan *K***

Dari Contoh 12.2 (b), hitung *K* untuk (a) $\tfrac12\text{N}_2 + \tfrac32\text{H}_2 \rightleftharpoons \text{NH}_3$; (b) $2\text{NH}_3 \rightleftharpoons \text{N}_2 + 3\text{H}_2$.

**Penyelesaian.** (a) $\Delta_\text{r}G^\circ$ separuhnya, sehingga $\ln K$ separuhnya: $K = (5{,}8 \times 10^5)^{1/2} = 7{,}6 \times 10^2$. (b) $\Delta_\text{r}G^\circ$ berganti tanda: $K = 1/(5{,}8 \times 10^5) = 1{,}7 \times 10^{-6}$.

**Memahami hasil.** Karena $\ln K$ sebanding dengan $\Delta_\text{r}G^\circ$, dan $\Delta_\text{r}G^\circ$ mengikuti stoikiometri seperti entalpi dalam hukum Hess, aturan-aturan *K* dari Kimia Dasar langsung terbukti: mengalikan persamaan reaksi dengan *n* memangkatkan *K* dengan *n*; membalik reaksi membalik *K*; menjumlahkan reaksi mengalikan *K*-nya. Nilai *K* selalu harus disertai persamaan reaksi yang dimaksud.
:::

::: {.kuis}
**Kuis cepat 12.2** Suatu reaksi mempunyai *K* = 1. Berapa $\Delta_\text{r}G^\circ$-nya? Apakah ini berarti pada kesetimbangan jumlah pereaksi dan hasil sama?
:::


## 12.3 *K*, *K*_c, dan *K*_x

Tetapan (12.3) disebut tetapan kesetimbangan **termodinamika**, karena memakai aktivitas. Untuk gas ideal, aktivitas adalah $p_\text{J}/p^\circ$, sehingga *K* dapat ditulis sebagai $K = \prod(p_\text{J}/p^\circ)^{\nu_\text{J}}$. Dalam praktik, komposisi gas sering lebih mudah dinyatakan dengan konsentrasi molar atau fraksi mol, sehingga kita perlu cara mengubahnya.

Dengan $p_\text{J} = [\text{J}]RT$ (gas ideal) dan $p_\text{J} = x_\text{J}p$ (hukum Dalton):

$$
K = K_c\left(\frac{c^\circ RT}{p^\circ}\right)^{\Delta\nu} , \qquad K = K_x\left(\frac{p}{p^\circ}\right)^{\Delta\nu} , \qquad \text{(12.4)}
$$

dengan $K_c = \prod([\text{J}]/c^\circ)^{\nu_\text{J}}$, $K_x = \prod x_\text{J}^{\nu_\text{J}}$, dan $\Delta\nu = \sum\nu_\text{J}$ (gas) perubahan banyaknya mol gas dalam reaksi. Bila $\Delta\nu = 0$, ketiganya sama.

Bentuk kedua sangat penting: **K tidak bergantung pada tekanan, tetapi K_x bergantung**. Komposisi kesetimbangan (fraksi mol) adalah yang kita amati, dan bila $\Delta\nu \ne 0$, ia berubah ketika tekanan total berubah. Ini akan kita pakai di subbab 12.5.

::: {.contoh}
**Contoh 12.4 · *K*_c untuk N₂O₄**

Hitung $K_c$ untuk $\text{N}_2\text{O}_4 \rightleftharpoons 2\text{NO}_2$ pada 25 °C, dengan *K* = 0,148 dan $c^\circ = 1$ mol L⁻¹.

**Penyelesaian.** Δν = 2 − 1 = 1. Dengan $c^\circ RT/p^\circ = (1\ \text{mol L}^{-1})(0{,}083\,14\ \text{L bar K}^{-1}\text{mol}^{-1})(298{,}15\ \text{K})/(1\ \text{bar}) = 24{,}79$:
$$
K_c = \frac{K}{24{,}79} = \frac{0{,}148}{24{,}79} = 5{,}98 \times 10^{-3} .
$$

**Memahami hasil.** Satu liter gas ideal pada 1 bar dan 25 °C hanya berisi 0,040 mol, jauh di bawah 1 mol L⁻¹, sehingga konsentrasi dalam mol L⁻¹ kecil dan $K_c$ jauh lebih kecil daripada *K*. Kedua tetapan menggambarkan kesetimbangan yang sama; yang berbeda hanya keadaan acuannya.
:::

### Kesetimbangan heterogen

Bila padatan atau cairan murni ikut bereaksi, aktivitasnya satu dan mereka tidak muncul dalam *K*. Untuk penguraian batu kapur, $\text{CaCO}_3(s) \rightleftharpoons \text{CaO}(s) + \text{CO}_2(g)$, tetapan kesetimbangannya hanya $K = p_{\text{CO}_2}/p^\circ$. Tekanan CO₂ di atas campuran CaCO₃ dan CaO pada kesetimbangan, yang disebut **tekanan penguraian**, ditentukan oleh suhu saja, sesuai dengan aturan fasa (Contoh 11.2).

::: {.contoh}
**Contoh 12.5 · Tekanan penguraian batu kapur**

Untuk penguraian CaCO₃, $\Delta_\text{r}G^\circ(298\ \text{K}) = +130{,}4$ kJ mol⁻¹ dan $\Delta_\text{r}G^\circ(1000\ \text{K}) = +17{,}6$ kJ mol⁻¹ (Bab 7, Soal 35). Hitung tekanan penguraian pada kedua suhu.

**Penyelesaian.** Pada 298 K: $K = \exp(-130\,400/2479) = 1{,}4 \times 10^{-23}$, sehingga $p_{\text{CO}_2} = 1{,}4 \times 10^{-23}$ bar. Pada 1000 K: $K = \exp[-17\,600/(8{,}314 \times 1000)] = 0{,}12$, sehingga $p_{\text{CO}_2} = 0{,}12$ bar.

**Memahami hasil.** Pada suhu kamar, batu kapur sama sekali stabil: tekanan CO₂ di udara ($4 \times 10^{-4}$ bar) jauh di atas tekanan penguraiannya, sehingga yang cenderung terjadi justru sebaliknya, kapur tohor menyerap CO₂ dan kembali menjadi batu kapur (itulah sebabnya plester kapur mengeras di udara). Pada 1000 K, tekanan penguraian 0,12 bar, sudah jauh di atas tekanan CO₂ udara, sehingga batu kapur di dalam tanur yang terbuka terurai terus. Tanur kapur dijalankan sekitar 900–1000 °C supaya penguraiannya cepat.
:::

::: {.kuis}
**Kuis cepat 12.3** Untuk reaksi $\text{H}_2(g) + \text{I}_2(g) \rightleftharpoons 2\text{HI}(g)$, apakah *K*, *K*_c, dan *K*_x sama? Mengapa?
:::


## 12.4 Menghitung komposisi kesetimbangan

Dengan *K* di tangan, pertanyaan praktisnya adalah: bila kita mulai dari campuran tertentu, berapa banyak setiap zat pada kesetimbangan? Caranya sama untuk semua reaksi. Nyatakan banyaknya setiap zat dengan satu variabel, kemajuan reaksi ξ (atau fraksi terurai α); nyatakan aktivitas setiap zat dengan variabel itu; masukkan ke *K*; selesaikan.

::: {.contoh}
**Contoh 12.6 · Penguraian N₂O₄**

Sebanyak 1,00 mol N₂O₄ dibiarkan mencapai kesetimbangan dengan NO₂ pada 25 °C dan tekanan total 1,00 bar (*K* = 0,148). Hitung fraksi N₂O₄ yang terurai dan fraksi mol NO₂.

**Rencana.** Misalkan fraksi terurai α. Susun tabel banyaknya zat, lalu nyatakan tekanan parsial dengan fraksi mol dan tekanan total.

**Penyelesaian.**

| | N₂O₄ | NO₂ | total |
|---|---|---|---|
| awal (mol) | 1 | 0 | 1 |
| kesetimbangan (mol) | 1 − α | 2α | 1 + α |
| fraksi mol | (1 − α)/(1 + α) | 2α/(1 + α) | |

Dengan $p_\text{J} = x_\text{J}p$:
$$
K = \frac{(p_{\text{NO}_2}/p^\circ)^2}{p_{\text{N}_2\text{O}_4}/p^\circ} = \frac{4\alpha^2}{(1 - \alpha)(1 + \alpha)}\cdot\frac{p}{p^\circ} = \frac{4\alpha^2}{1 - \alpha^2}\cdot\frac{p}{p^\circ} .
$$
Selesaikan untuk α: $\alpha = \sqrt{K/(K + 4p/p^\circ)} = \sqrt{0{,}148/4{,}148} = 0{,}189$. Fraksi mol NO₂: $2(0{,}189)/1{,}189 = 0{,}318$.

**Memahami hasil.** Hampir seperlima N₂O₄ terurai, tepat letak minimum pada Gambar 12.1. Perhatikan bahwa walaupun $\Delta_\text{r}G^\circ$ positif, hampir sepertiga molekul dalam campuran adalah NO₂: reaksi dengan *K* di sekitar 0,1–10 selalu menghasilkan campuran yang berarti.
:::

::: {.contoh}
**Contoh 12.7 · Hidrogen iodida**

Untuk $\text{H}_2(g) + \text{I}_2(g) \rightleftharpoons 2\text{HI}(g)$, *K* = 50 pada sekitar 700 K. Mula-mula 1,00 mol H₂ dan 1,00 mol I₂ dimasukkan ke dalam wadah. Berapa mol HI pada kesetimbangan?

**Penyelesaian.** Dengan kemajuan reaksi *x*: H₂ dan I₂ masing-masing 1 − *x*, HI 2*x*. Karena Δν = 0, tekanan total dan banyaknya mol total saling menghapus:
$$
K = \frac{(2x)^2}{(1 - x)^2} = 50 \quad\Rightarrow\quad \frac{2x}{1 - x} = \sqrt{50} = 7{,}07 \quad\Rightarrow\quad x = 0{,}780 .
$$
HI: 1,56 mol; H₂ dan I₂ masing-masing 0,220 mol.

**Memahami hasil.** Untuk reaksi dengan Δν = 0, komposisi kesetimbangan tidak bergantung pada tekanan maupun volume wadah. Reaksi ini adalah salah satu yang pertama dipelajari secara kuantitatif oleh Max Bodenstein pada 1890-an, dan pengukurannya dari kedua arah (mulai dari H₂ + I₂ atau dari HI murni) memberi *K* yang sama, bukti langsung bahwa kesetimbangan adalah keadaan, bukan riwayat.
:::

Untuk reaksi dengan perbandingan koefisien yang lebih rumit, persamaan untuk ξ menjadi persamaan pangkat tiga atau lebih, yang diselesaikan secara numerik: coba satu nilai ξ, hitung *Q*, bandingkan dengan *K*, lalu perbaiki. Kalkulator ilmiah dan lembar kerja melakukannya dalam hitungan detik.

::: {.contoh}
**Contoh 12.8 · Reaksi pergeseran air–gas**

Reaksi $\text{CO}(g) + \text{H}_2\text{O}(g) \rightleftharpoons \text{CO}_2(g) + \text{H}_2(g)$ dipakai untuk mengubah CO menjadi H₂ tambahan dalam pembuatan hidrogen. Pakai $\Delta_\text{r}H^\circ = -41{,}16$ kJ mol⁻¹ dan $\Delta_\text{r}S^\circ = -42{,}08$ J K⁻¹ mol⁻¹, keduanya dianggap tetap. (a) Hitung *K* pada 1100 K. (b) Berapa fraksi CO yang berubah bila CO dan uap air dimasukkan dengan perbandingan 1 : 1? (c) Bagaimana bila perbandingannya 1 : 3?

**Penyelesaian.** (a) $\Delta_\text{r}G^\circ = -41{,}16 - (1100)(-0{,}042\,08) = +5{,}13$ kJ mol⁻¹; $K = \exp[-5130/(8{,}314 \times 1100)] = 0{,}571$.

(b) Δν = 0. $x^2/(1 - x)^2 = 0{,}571$, sehingga $x/(1 - x) = 0{,}756$ dan *x* = 0,430: 43% CO berubah.

(c) $x^2/[(1 - x)(3 - x)] = 0{,}571$. Dengan mencoba nilai, *x* = 0,666: 67% CO berubah.

**Memahami hasil.** Pada suhu tinggi, *K* reaksi eksoterm ini turun di bawah satu, sehingga konversinya terbatas. Industri memakai dua cara: menjalankan reaksi dalam dua tahap, tahap kedua pada suhu lebih rendah (sekitar 500 K, tempat *K* jauh lebih besar) dengan katalis yang aktif pada suhu itu, dan memakai uap air berlebih. Hasil (c) menunjukkan cara kedua: menambah salah satu pereaksi mendorong pereaksi lain bereaksi lebih banyak, karena *Q* turun dan reaksi harus maju untuk mengembalikannya ke *K*.
:::

::: {.awas}
**Konsentrasi awal bukan konsentrasi kesetimbangan.** Kesalahan paling umum adalah memasukkan jumlah atau tekanan **awal** ke dalam rumus *K*. Tetapan kesetimbangan hanya berlaku untuk komposisi **pada kesetimbangan**. Nyatakan dulu setiap jumlah pada kesetimbangan dengan satu variabel (ξ atau α), baru masukkan ke *K*. Dan untuk gas, ingat bahwa tekanan parsial bergantung pada jumlah mol **total**, yang ikut berubah bila Δν ≠ 0.
:::

::: {.kuis}
**Kuis cepat 12.4** Dalam Contoh 12.7, bila mula-mula dimasukkan 2,00 mol HI murni, berapa mol H₂ pada kesetimbangan?
:::


## 12.5 Pengaruh tekanan dan gas lembam

Karena $\Delta_\text{r}G^\circ$ didefinisikan pada tekanan standar yang tetap, 1 bar, *K* **tidak bergantung pada tekanan**. Tetapi komposisi kesetimbangan dapat bergantung pada tekanan, lewat hubungan $K_x = K(p/p^\circ)^{-\Delta\nu}$ dari (12.4).

- Bila Δν > 0 (reaksi menambah banyaknya mol gas), $K_x$ turun ketika tekanan naik: kesetimbangan bergeser ke pereaksi.
- Bila Δν < 0, $K_x$ naik ketika tekanan naik: kesetimbangan bergeser ke hasil.
- Bila Δν = 0, tekanan tidak berpengaruh.

Ini adalah bentuk kuantitatif dari pernyataan Kimia Dasar "kenaikan tekanan menggeser kesetimbangan ke arah jumlah mol gas yang lebih sedikit". Alasan termodinamikanya: energi Gibbs setiap mol gas naik sebesar $RT\ln(p/p^\circ)$ bila tekanannya dinaikkan (subbab 7.8). Sisi reaksi yang berisi lebih sedikit mol gas mengalami kenaikan *G* yang lebih kecil, sehingga pada tekanan tinggi sisi itulah yang energi Gibbsnya lebih rendah.

::: {.contoh}
**Contoh 12.9 · N₂O₄ pada tekanan berbeda**

Ulangi Contoh 12.6 pada tekanan total 0,100 bar dan 10,0 bar.

**Penyelesaian.** Dari $\alpha = \sqrt{K/(K + 4p/p^\circ)}$:

| *p* (bar) | 0,100 | 1,00 | 10,0 |
|---|---|---|---|
| α | 0,520 | 0,189 | 0,061 |
| $x_{\text{NO}_2}$ | 0,684 | 0,318 | 0,115 |

**Memahami hasil.** Menurunkan tekanan sepuluh kali melipattigakan penguraian; menaikkannya sepuluh kali memotongnya menjadi sepertiga. Pada tekanan sangat rendah, α → 1: setiap reaksi yang menambah jumlah molekul gas akhirnya berjalan hampir tuntas bila gasnya cukup diencerkan, karena entropi pencampuran menjadi makin menguntungkan. Ini juga menjelaskan mengapa molekul-molekul di ruang antarbintang, pada tekanan yang sangat kecil, cenderung terurai menjadi atom dan radikal.
:::

Gambar 12.3 memperluas tabel itu ke rentang tekanan yang lebar. Derajat penguraian berubah paling cepat ketika $4p/p^\circ$ sebanding dengan *K*, yaitu di sekitar 0,04 bar; jauh di bawahnya N₂O₄ hampir seluruhnya terurai, dan jauh di atasnya α turun sebanding dengan $p^{-1/2}$.

![Gambar 12.3 Derajat penguraian N₂O₄ dan fraksi mol NO₂ pada kesetimbangan terhadap tekanan total pada 25 °C (*K* = 0,148). Titik-titik adalah hasil Contoh 12.9.](fig/b12-tekanan.png){width=80%}

Bagaimana bila gas lembam, seperti argon atau nitrogen yang tidak ikut bereaksi, ditambahkan? Jawabannya bergantung pada caranya.

**Pada volume tetap**, menambahkan gas lembam menaikkan tekanan total, tetapi tidak mengubah tekanan parsial gas-gas yang bereaksi (setiap tekanan parsial $n_\text{J}RT/V$ tidak berubah). *Q* tidak berubah, sehingga kesetimbangan tidak bergeser.

**Pada tekanan total tetap**, menambahkan gas lembam menambah volume dan mengurangi tekanan parsial gas-gas yang bereaksi. Pengaruhnya sama dengan menurunkan tekanan: kesetimbangan bergeser ke arah jumlah mol gas yang lebih banyak.

::: {.contoh}
**Contoh 12.10 · Mengencerkan dengan argon**

Sebanyak 1,00 mol N₂O₄ dicampur dengan 4,00 mol argon, dan campuran dibiarkan setimbang pada 25 °C dan tekanan total 1,00 bar. Hitung fraksi N₂O₄ yang terurai.

**Penyelesaian.** Banyaknya mol total pada kesetimbangan: $(1 - \alpha) + 2\alpha + 4 = 5 + \alpha$. Tekanan parsial: $p_{\text{NO}_2} = 2\alpha p/(5 + \alpha)$, $p_{\text{N}_2\text{O}_4} = (1 - \alpha)p/(5 + \alpha)$. Maka
$$
K = \frac{4\alpha^2}{(1 - \alpha)(5 + \alpha)}\cdot\frac{p}{p^\circ} = 0{,}148 .
$$
Dengan mencoba nilai: α = 0,357.

**Memahami hasil.** Argon tidak bereaksi, tetapi ia menaikkan penguraian dari 19% menjadi 36%, karena ia mengurangi tekanan parsial N₂O₄ dan NO₂ seolah-olah tekanan total diturunkan menjadi sekitar seperlima. Dalam industri, gas lembam yang menumpuk di dalam reaktor yang memakai ulang gas sisa, misalnya argon dalam sintesis amonia, justru **merugikan** reaksi yang mengurangi jumlah mol, sehingga sebagian gas harus terus dibuang untuk mencegah argon terkumpul.
:::

::: {.kuis}
**Kuis cepat 12.5** Untuk reaksi $\text{PCl}_5(g) \rightleftharpoons \text{PCl}_3(g) + \text{Cl}_2(g)$ dalam wadah kaku, bagaimana pengaruh menambahkan helium terhadap banyaknya PCl₅ pada kesetimbangan?
:::


## 12.6 Pengaruh suhu: persamaan van 't Hoff

Tekanan menggeser komposisi kesetimbangan tanpa mengubah *K*. Suhu mengubah *K* itu sendiri, karena $\Delta_\text{r}G^\circ$ bergantung pada suhu. Bagaimana tepatnya?

Dari (12.3), $\ln K = -\Delta_\text{r}G^\circ/RT$. Turunkan terhadap suhu, dan pakai persamaan Gibbs–Helmholtz (7.12), $d(\Delta_\text{r}G^\circ/T)/dT = -\Delta_\text{r}H^\circ/T^2$:

::: {.inti}
$$
\frac{d\ln K}{dT} = \frac{\Delta_\text{r}H^\circ}{RT^2} \qquad\text{atau}\qquad \frac{d\ln K}{d(1/T)} = -\frac{\Delta_\text{r}H^\circ}{R} . \qquad \text{(12.5)}
$$
**Persamaan van 't Hoff.** Untuk reaksi endoterm ($\Delta_\text{r}H^\circ > 0$), *K* naik bila suhu naik; untuk reaksi eksoterm, *K* turun.
:::

Bila $\Delta_\text{r}H^\circ$ dianggap tetap dalam rentang suhu yang dipakai, integralnya:

$$
\ln\frac{K_2}{K_1} = -\frac{\Delta_\text{r}H^\circ}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right) . \qquad \text{(12.6)}
$$

Bentuknya identik dengan persamaan Clausius–Clapeyron (8.5), dan itu bukan kebetulan: penguapan adalah "reaksi" $\text{A}(l) \rightleftharpoons \text{A}(g)$ dengan $K = p/p^\circ$, sehingga Clausius–Clapeyron adalah kasus khusus van 't Hoff. Seperti pada Bab 8, plot ln *K* terhadap 1/*T* memberi garis (hampir) lurus dengan kemiringan $-\Delta_\text{r}H^\circ/R$ (Gambar 12.4). Cara inilah yang paling sering dipakai untuk mengukur entalpi reaksi yang sukar diukur dengan kalorimeter.

![Gambar 12.4 Plot van 't Hoff untuk sintesis amonia (eksoterm, kemiringan positif) dan penguraian N₂O₄ (endoterm, kemiringan negatif), dihitung dari data tabel. Kurva amonia sedikit melengkung karena $\Delta_\text{r}H^\circ$-nya berubah dengan suhu.](fig/b12-vanthoff.png){width=72%}

::: {.contoh}
**Contoh 12.11 · N₂O₄ pada hari panas**

Untuk $\text{N}_2\text{O}_4 \rightleftharpoons 2\text{NO}_2$, *K* = 0,148 pada 25 °C dan $\Delta_\text{r}H^\circ = +57{,}2$ kJ mol⁻¹. (a) Hitung *K* pada 65 °C. (b) Sebaliknya, bila *K* terukur pada 25 °C dan 65 °C berturut-turut 0,148 dan 2,27, berapa $\Delta_\text{r}H^\circ$?

**Penyelesaian.** (a) Dari (12.6):
$$
\ln\frac{K_2}{0{,}148} = -\frac{57\,200}{8{,}314}\left(\frac{1}{338{,}15} - \frac{1}{298{,}15}\right) = +2{,}730 , \qquad K_2 = 0{,}148\,e^{2{,}730} = 2{,}27 .
$$
(b) Balik (12.6): $\Delta_\text{r}H^\circ = R\ln(K_2/K_1)/(1/T_1 - 1/T_2) = (8{,}314)(2{,}730)/(3{,}968 \times 10^{-4}) = 57{,}2$ kJ mol⁻¹.

**Memahami hasil.** Kenaikan 40 °C melipatgandakan *K* lima belas kali, dan campuran berubah dari cokelat pucat menjadi cokelat tua. Percobaan sederhana ini, merendam tabung berisi NO₂ dalam air panas dan air es, adalah peragaan klasik pengaruh suhu pada kesetimbangan. Perubahan warna itu juga merupakan pengukuran $\Delta_\text{r}H^\circ$ bila intensitas warnanya diukur dengan spektrofotometer.
:::

::: {.contoh}
**Contoh 12.12 · Amonia pada 500 K**

Untuk $\text{N}_2 + 3\text{H}_2 \rightleftharpoons 2\text{NH}_3$, $K(298\ \text{K}) = 5{,}8 \times 10^5$ dan $\Delta_\text{r}H^\circ = -92{,}22$ kJ mol⁻¹. Hitung *K* pada 500 K dengan (12.6), lalu bandingkan dengan Contoh 7.14.

**Penyelesaian.**
$$
\ln\frac{K}{5{,}81 \times 10^5} = \frac{92\,220}{8{,}314}\left(\frac{1}{500} - \frac{1}{298{,}15}\right) = -15{,}02 , \qquad K = (5{,}81 \times 10^5)e^{-15{,}02} = 0{,}17 .
$$
Di Contoh 7.14, $\Delta_\text{r}G^\circ(500\ \text{K}) = +7{,}3$ kJ mol⁻¹, sehingga $K = \exp[-7260/(8{,}314 \times 500)] = 0{,}17$. Sama.

**Memahami hasil.** Kenaikan suhu dari 298 K ke 500 K menurunkan *K* tiga juta kali. Kedua cara memberi hasil yang sama karena memakai anggapan yang sama: $\Delta_\text{r}H^\circ$ tetap. Perhitungan yang lebih teliti, yang memperhitungkan perubahan $\Delta_\text{r}H^\circ$ dengan suhu lewat kapasitas kalor (kotak berikut), memberi *K* = 0,094 pada 500 K. Untuk rentang suhu yang lebar, koreksi ini penting.
:::

::: {.dalam}
**Lebih dalam: bila Δ*H*° berubah dengan suhu.** Dari hukum Kirchhoff (Bab 4), $\Delta_\text{r}H^\circ(T) = \Delta_\text{r}H^\circ(T_1) + \Delta_\text{r}C_p^\circ(T - T_1)$ bila $\Delta_\text{r}C_p^\circ$ tetap. Memasukkannya ke (12.5) dan mengintegralkan memberi
$$
\ln\frac{K_2}{K_1} = -\frac{\Delta_\text{r}H^\circ(T_1) - T_1\Delta_\text{r}C_p^\circ}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right) + \frac{\Delta_\text{r}C_p^\circ}{R}\ln\frac{T_2}{T_1} .
$$
Untuk sintesis amonia, $\Delta_\text{r}C_p^\circ = 2(35{,}06) - 29{,}13 - 3(28{,}82) = -45{,}5$ J K⁻¹ mol⁻¹. Dengan koreksi ini, *K* pada 723 K adalah $3{,}6 \times 10^{-5}$, sedangkan tanpa koreksi $1{,}9 \times 10^{-4}$, lima kali lebih besar. Nilai yang dikoreksi dekat dengan hasil pengukuran. Gambar 12.4 dan 12.5 memakai rumus yang dikoreksi.
:::

::: {.contoh}
**Contoh 12.13 · Suhu tanur kapur**

Pada suhu berapa tekanan penguraian CaCO₃ mencapai 1 bar? Pakai $\Delta_\text{r}H^\circ = 178{,}3$ kJ mol⁻¹ dan $\Delta_\text{r}S^\circ = 160{,}6$ J K⁻¹ mol⁻¹, dianggap tetap.

**Penyelesaian.** Tekanan penguraian 1 bar berarti *K* = 1, atau $\Delta_\text{r}G^\circ = 0$: $T = \Delta_\text{r}H^\circ/\Delta_\text{r}S^\circ = 178\,300/160{,}6 = 1110$ K, atau 837 °C.

**Memahami hasil.** Nilai terukur sekitar 895 °C. Selisih 60 °C datang dari anggapan Δ*H*° dan Δ*S*° tetap pada rentang 800 K. Suhu ketika *K* = 1 adalah batas kasar antara "hampir tidak bereaksi" dan "hampir tuntas" untuk reaksi yang menghasilkan gas dari padatan; di atasnya, CO₂ keluar dengan tekanan melebihi tekanan udara, dan batu kapur terurai dengan cepat.
:::

::: {.kuis}
**Kuis cepat 12.6** Pada plot van 't Hoff, garis untuk reaksi endoterm miring ke mana? Mengapa?
:::


## 12.7 Asas Le Chatelier secara termodinamika

Henri Le Chatelier merumuskan pada 1884: bila kesetimbangan diganggu, sistem bergeser untuk melawan gangguan itu. Asas ini sangat berguna sebagai panduan, dan kini kita dapat melihat dari mana asalnya, serta di mana batasnya.

- **Suhu.** Dari van 't Hoff, menaikkan suhu menaikkan *K* reaksi endoterm. Reaksi bergeser ke arah yang menyerap kalor, "melawan" pemanasan. Ini akibat langsung persamaan Gibbs–Helmholtz.
- **Tekanan.** Dari (12.4), menaikkan tekanan menggeser kesetimbangan gas ke arah yang mengurangi jumlah mol, "melawan" kenaikan tekanan. Lebih umum, $(\partial\ln K_x/\partial p)_T = -\Delta_\text{r}V/RT$: kesetimbangan bergeser ke arah volume yang lebih kecil, berlaku juga untuk reaksi dalam larutan dan padatan.
- **Komposisi.** Menambahkan pereaksi menurunkan *Q* di bawah *K*, sehingga $\Delta_\text{r}G < 0$ dan reaksi maju.

Pada dua hal pertama, asas Le Chatelier selalu benar, karena ia hanyalah terjemahan tanda $\Delta_\text{r}H^\circ$ dan $\Delta_\text{r}V$. Tetapi pada hal ketiga, ada kejutan.

::: {.contoh}
**Contoh 12.14 · Menambah nitrogen mengurangi amonia**

Suatu campuran $\text{N}_2$, $\text{H}_2$, dan $\text{NH}_3$ berada dalam kesetimbangan pada suhu dan tekanan total tetap, dengan 3,0 mol N₂, 1,0 mol H₂, dan 1,0 mol NH₃. Ke dalamnya ditambahkan 0,10 mol N₂, sementara tekanan total dijaga tetap. Ke arah mana reaksi bergeser?

**Rencana.** Hitung bagaimana *Q* berubah. Dengan $p_\text{J} = n_\text{J}p/n$:
$$
Q = \frac{p_{\text{NH}_3}^2}{p_{\text{N}_2}p_{\text{H}_2}^3}(p^\circ)^2 = \frac{n_{\text{NH}_3}^2\,n^2}{n_{\text{N}_2}\,n_{\text{H}_2}^3}\left(\frac{p^\circ}{p}\right)^2 .
$$

**Penyelesaian.** Mula-mula *n* = 5,0 mol. Setelah penambahan, *n* = 5,1 mol dan $n_{\text{N}_2} = 3{,}1$ mol. Perbandingan *Q* baru terhadap *Q* lama (= *K*):
$$
\frac{Q_\text{baru}}{K} = \left(\frac{5{,}1}{5{,}0}\right)^2\left(\frac{3{,}0}{3{,}1}\right) = (1{,}0404)(0{,}9677) = 1{,}007 .
$$
*Q* > *K*: reaksi bergeser ke **kiri**, mengurai amonia.

**Memahami hasil.** Menambah pereaksi N₂ justru mengurangi hasil! Penambahan N₂ punya dua akibat: menaikkan tekanan parsial N₂ (mendorong reaksi maju), tetapi juga mengencerkan H₂ dan NH₃ di dalam campuran pada tekanan total tetap. Karena H₂ muncul dengan pangkat tiga di penyebut, pengenceran H₂ lebih berpengaruh. Dapat ditunjukkan bahwa ini terjadi setiap kali fraksi mol N₂ melebihi 1/2. Asas Le Chatelier gagal di sini karena "melawan gangguan" tidak terdefinisi dengan jelas ketika satu gangguan mengubah beberapa konsentrasi sekaligus.
:::

::: {.awas}
**Le Chatelier adalah panduan, bukan hukum.** Asas Le Chatelier tidak dapat diturunkan sebagai pernyataan umum, dan ia tidak memberi besaran pergeseran. Cara yang selalu benar adalah membandingkan *Q* dengan *K* setelah gangguan: bila *Q* < *K*, reaksi maju; bila *Q* > *K*, reaksi mundur. Untuk suhu, hitung *K* baru dengan van 't Hoff; untuk tekanan dan komposisi, hitung *Q* baru.
:::

::: {.kuis}
**Kuis cepat 12.7** Katalis mempercepat reaksi maju dan reaksi balik. Apakah katalis menggeser kesetimbangan? Jelaskan dengan $\Delta_\text{r}G^\circ$.
:::


## 12.8 Kesetimbangan dalam industri dan biokimia

### Proses Haber–Bosch

Kini kita dapat menjawab pertanyaan pembuka bab. Sintesis amonia eksoterm ($\Delta_\text{r}H^\circ = -92$ kJ mol⁻¹) dan mengurangi jumlah mol gas (Δν = −2). Termodinamika menghendaki suhu rendah dan tekanan tinggi. Gambar 12.5 memperlihatkan fraksi mol amonia pada kesetimbangan untuk campuran N₂ dan H₂ dengan perbandingan 1 : 3.

![Gambar 12.5 Fraksi mol amonia pada kesetimbangan dari campuran N₂ : H₂ = 1 : 3, dihitung dengan anggapan gas ideal dan *K* yang dikoreksi untuk kapasitas kalor. Hasil naik dengan tekanan dan turun dengan suhu. Pita jingga: rentang suhu pabrik, yang dipaksakan oleh laju reaksi, bukan oleh kesetimbangan.](fig/b12-haber.png){width=72%}

::: {.contoh}
**Contoh 12.15 · Hasil amonia di pabrik**

Pada 450 °C (723 K), *K* sintesis amonia adalah $3{,}6 \times 10^{-5}$. Hitung fraksi mol amonia pada kesetimbangan dari campuran 1 : 3 pada 300 bar, dengan anggapan gas ideal.

**Penyelesaian.** Dengan kemajuan reaksi ξ dari 1 mol N₂ dan 3 mol H₂: N₂ 1 − ξ, H₂ 3(1 − ξ), NH₃ 2ξ, total 4 − 2ξ. Maka
$$
K = \frac{(2\xi)^2(4 - 2\xi)^2}{(1 - \xi)\cdot27(1 - \xi)^3}\left(\frac{p^\circ}{p}\right)^2 = 3{,}6 \times 10^{-5} .
$$
Dengan *p* = 300 bar dan mencoba nilai: ξ = 0,454, sehingga $x_{\text{NH}_3} = 0{,}908/3{,}092 = 0{,}29$.

**Memahami hasil.** Gambar 12.5 menunjukkan bahwa pada 300 °C dan tekanan yang sama hasilnya hampir 70%, tetapi pada suhu itu katalis besi bekerja terlalu lambat. Pabrik memilih 400–500 °C sebagai kompromi antara laju dan hasil, lalu mengambil amonia dengan mendinginkan gas keluar (amonia mencair, N₂ dan H₂ tidak) dan mengembalikan gas sisa ke reaktor. Dengan daur ulang, hampir semua N₂ dan H₂ akhirnya menjadi amonia, walaupun setiap lintasan hanya mengubah sebagian kecil. Pengukuran nyata pada 450 °C dan 300 bar memberi sekitar 35% amonia, lebih tinggi daripada perhitungan gas ideal. Contoh berikut menunjukkan dari mana selisih itu datang.
:::

::: {.contoh}
**Contoh 12.16 · Koreksi fugasitas untuk hasil amonia**

Di subbab 9.5 kita mencatat bahwa kesetimbangan bertekanan tinggi memerlukan fugasitas. Pada 723 K dan 300 bar, koefisien fugasitas menurut persamaan van der Waals (rumus kotak Lebih dalam subbab 9.5, dengan tetapan Tabel 2.1) adalah φ(N₂) = 1,099, φ(H₂) = 1,121, dan φ(NH₃) = 0,857. Anggap setiap gas di dalam campuran mempunyai koefisien fugasitas yang sama dengan bila ia murni pada tekanan total. Hitung ulang fraksi mol amonia pada Contoh 12.15.

**Rencana.** Untuk gas nyata, aktivitas adalah $f_\text{J}/p^\circ = \varphi_\text{J}p_\text{J}/p^\circ$. Tetapan kesetimbangan *K* tidak berubah, tetapi kini ia memuat hasil kali koefisien fugasitas di samping tekanan parsial.

**Penyelesaian.** Memasukkan $a_\text{J} = \varphi_\text{J}p_\text{J}/p^\circ$ ke (12.3) memisahkan *K* menjadi dua faktor, $K = K_\varphi K_p$, dengan
$$
K_\varphi = \frac{\varphi_{\text{NH}_3}^2}{\varphi_{\text{N}_2}\varphi_{\text{H}_2}^3} , \qquad K_p = \frac{(p_{\text{NH}_3}/p^\circ)^2}{(p_{\text{N}_2}/p^\circ)(p_{\text{H}_2}/p^\circ)^3} .
$$
Dengan angka di atas, $K_\varphi = (0{,}857)^2/[(1{,}099)(1{,}121)^3] = 0{,}474$. Tekanan parsial pada kesetimbangan karenanya harus memenuhi
$$
K_p = \frac{K}{K_\varphi} = \frac{3{,}6 \times 10^{-5}}{0{,}474} = 7{,}6 \times 10^{-5} ,
$$
dua kali nilai yang dipakai pada perhitungan gas ideal. Persamaan Contoh 12.15 dengan $7{,}6 \times 10^{-5}$ di ruas kanan memberi ξ = 0,523, sehingga $x_{\text{NH}_3} = 1{,}046/2{,}954 = 0{,}35$.

**Memahami hasil.** Koreksi fugasitas menaikkan hasil dari 29% menjadi 35%, sesuai dengan pengukuran. Penyumbang terbesar adalah amonia. Molekulnya polar dan saling menarik kuat (*a* van der Waals-nya terbesar di antara ketiga gas), sehingga φ < 1: amonia nyata "kurang ingin melarikan diri" daripada amonia ideal, dan lebih banyak yang dapat terbentuk sebelum potensial kimianya menyamai pereaksi. N₂ dan H₂ pada 723 K jauh di atas suhu Boyle-nya, sehingga tolakan yang dominan dan φ > 1; pereaksi yang "lebih ingin melarikan diri" juga mendorong reaksi ke kanan. Pada tekanan rendah semua φ mendekati 1, $K_\varphi$ mendekati 1, dan koreksi ini lenyap. Itulah sebabnya perhitungan gas ideal cukup untuk kebanyakan kesetimbangan di laboratorium, tetapi tidak untuk reaktor bertekanan ratusan bar.
:::

::: {.terapan}
**Kesetimbangan yang memberi makan dunia.** Proses Haber–Bosch kini menghasilkan sekitar 180 juta ton amonia per tahun, hampir seluruhnya untuk pupuk, dan menghabiskan sekitar 1–2% energi dunia. Diperkirakan separuh nitrogen dalam protein tubuh manusia saat ini pernah melewati reaktor Haber–Bosch. Indonesia mempunyai beberapa pabrik amonia–urea besar, yang memakai gas alam sebagai sumber hidrogen, lewat reaksi reformasi uap $\text{CH}_4 + \text{H}_2\text{O} \rightleftharpoons \text{CO} + 3\text{H}_2$ dan reaksi pergeseran air–gas (Contoh 12.8). Setiap tahap rantai produksi itu adalah persoalan kesetimbangan dan laju yang diselesaikan dengan prinsip-prinsip bab ini.
:::

Proses kontak untuk asam sulfat menghadapi persoalan yang sama. Oksidasi $\text{SO}_2 + \tfrac12\text{O}_2 \rightleftharpoons \text{SO}_3$ sangat menguntungkan pada suhu kamar ($K = 2{,}6 \times 10^{12}$), tetapi lambat. Pada 700 K, tempat katalis vanadium pentoksida bekerja, *K* turun menjadi sekitar 290, masih cukup besar untuk konversi di atas 95% dengan udara berlebih, dan pada 1000 K turun menjadi 1,8. Pabrik memakai beberapa lapisan katalis dengan pendinginan di antaranya, supaya gas yang sudah sebagian bereaksi kembali ke suhu tempat *K* tinggi.

### Kesetimbangan dalam sel hidup

Reaksi biokimia berlangsung dalam air pada pH sekitar 7, bukan pada keadaan standar kimia yang mengandaikan setiap zat terlarut beraktivitas 1, termasuk H⁺ (pH 0). Karena itu biokimiawan memakai **keadaan standar biokimia**: semua zat pada aktivitas 1 **kecuali** H⁺, yang ditetapkan pada pH 7. Energi Gibbs standar biokimia diberi tanda aksen, $\Delta_\text{r}G^{\circ\prime}$. Untuk reaksi yang menghasilkan ν mol H⁺:

$$
\Delta_\text{r}G^{\circ\prime} = \Delta_\text{r}G^\circ + \nu RT\ln(10^{-7}) = \Delta_\text{r}G^\circ - 39{,}95\,\nu\ \text{kJ mol}^{-1}\ (\text{pada}\ 25\ ^\circ\text{C}) . \qquad \text{(12.7)}
$$

Untuk reaksi yang tidak melibatkan H⁺, kedua nilai sama.

::: {.contoh}
**Contoh 12.17 · Dua keadaan standar**

Reaksi $\text{A} \rightarrow \text{B} + \text{H}^+$ mempunyai $\Delta_\text{r}G^\circ = +10{,}0$ kJ mol⁻¹ pada 25 °C. Hitung $\Delta_\text{r}G^{\circ\prime}$ dan tetapan kesetimbangan biokimia $K'$.

**Penyelesaian.** Dari (12.7) dengan ν = 1: $\Delta_\text{r}G^{\circ\prime} = 10{,}0 - 39{,}95 = -29{,}95$ kJ mol⁻¹. $K' = \exp(29\,950/2479) = 1{,}8 \times 10^5$.

**Memahami hasil.** Reaksi yang tidak menguntungkan pada pH 0 sangat menguntungkan pada pH 7, karena H⁺ yang dihasilkan "diserap" oleh larutan yang miskin H⁺. Tanpa membedakan kedua keadaan standar, kesimpulan tentang arah reaksi biokimia bisa terbalik.
:::

Bab 7 menyebut bahwa hidrolisis ATP, dengan $\Delta_\text{r}G^{\circ\prime} = -30{,}5$ kJ mol⁻¹, adalah "mata uang energi" sel. Tetapi konsentrasi di dalam sel jauh dari 1 mol L⁻¹, sehingga Δ*G* yang sebenarnya harus dihitung dengan (12.2).

::: {.contoh}
**Contoh 12.18 · ATP di dalam sel darah merah**

Di dalam sel darah merah, [ATP] = 2,25 mmol L⁻¹, [ADP] = 0,25 mmol L⁻¹, dan [Pᵢ] = 1,65 mmol L⁻¹. Hitung Δ*G* hidrolisis ATP ($\text{ATP} + \text{H}_2\text{O} \rightarrow \text{ADP} + \text{P}_\text{i}$) pada 37 °C, dengan $\Delta_\text{r}G^{\circ\prime} = -30{,}5$ kJ mol⁻¹ dan aktivitas air satu.

**Penyelesaian.** Dengan konsentrasi dalam mol L⁻¹ sebagai aktivitas:
$$
Q = \frac{(2{,}5 \times 10^{-4})(1{,}65 \times 10^{-3})}{2{,}25 \times 10^{-3}} = 1{,}83 \times 10^{-4} ,
$$
$$
\Delta_\text{r}G = -30{,}5 + (8{,}314 \times 10^{-3})(310{,}15)\ln(1{,}83 \times 10^{-4}) = -30{,}5 - 22{,}2 = -52{,}7\ \text{kJ mol}^{-1} .
$$

**Memahami hasil.** Di dalam sel, setiap mol ATP yang dihidrolisis memberikan sekitar 53 kJ, jauh lebih banyak daripada nilai standarnya. Sel menjaga perbandingan ATP/ADP jauh dari kesetimbangan (pada kesetimbangan, ATP praktis habis), seperti baterai yang terus diisi. "Energi" ATP sebenarnya adalah energi dari **ketidaksetimbangan** itu. Kematian, secara termodinamika, adalah ketika sel berhenti menjaga reaksi-reaksinya jauh dari kesetimbangan.
:::

Pasangan reaksi yang dibahas di Bab 7, seperti pembentukan glutamin, kini dapat dinyatakan dengan *K*. Fosforilasi glukosa, $\text{glukosa} + \text{P}_\text{i} \rightarrow \text{glukosa-6-fosfat}$, mempunyai $\Delta_\text{r}G^{\circ\prime} = +13{,}8$ kJ mol⁻¹ dan $K' = 0{,}0038$: praktis tidak berjalan. Dipasangkan dengan hidrolisis ATP oleh enzim heksokinase, reaksi bersihnya mempunyai $\Delta_\text{r}G^{\circ\prime} = -16{,}7$ kJ mol⁻¹ dan $K' = 840$ pada 25 °C. Memasangkan dengan ATP mengalikan tetapan kesetimbangan dengan sekitar $2 \times 10^5$, sebuah "pengungkit" yang dipakai sel untuk ribuan reaksi.

![Gambar 12.6 Pasangan reaksi dalam sel: fosforilasi glukosa yang tidak menguntungkan (kiri) didorong oleh hidrolisis ATP (tengah). Energi Gibbs standar biokimia kedua reaksi dijumlahkan, sehingga tetapan kesetimbangannya dikalikan (kanan).](fig/b12-atp.png){width=84%}

::: {.kuis}
**Kuis cepat 12.8** Mengapa $\Delta_\text{r}G^{\circ\prime}$ untuk reaksi yang tidak melibatkan H⁺ sama dengan $\Delta_\text{r}G^\circ$?
:::


## 12.9 Kesetimbangan dalam larutan

Sebagian besar kesetimbangan yang dikenal mahasiswa dari kimia dasar terjadi di dalam air: ionisasi asam lemah, kelarutan garam, ionisasi air sendiri. Tabel *K*$_\text{a}$ dan *K*$_\text{sp}$ di buku kimia dasar tampak seperti daftar angka yang harus dihafal. Termodinamika memperlihatkan bahwa angka-angka itu tidak berdiri sendiri: semuanya dapat dihitung dari tabel energi Gibbs pembentukan yang sama dengan yang kita pakai untuk reaksi gas, asalkan kita punya nilai Δ$_\text{f}$*G*° untuk **ion** dalam air.

### Energi Gibbs pembentukan ion

Ion tidak pernah dapat dibuat sendirian; larutan selalu netral. Karena itu, nilai Δ$_\text{f}$*G*° satu ion tidak dapat diukur langsung. Jalan keluarnya adalah konvensi: Δ$_\text{f}$*G*°, Δ$_\text{f}$*H*°, dan *S*° untuk H⁺(aq) ditetapkan **nol** pada semua suhu. Dengan acuan ini, nilai ion lain diperoleh dari reaksi yang dapat diukur. Misalnya, dari pembentukan HCl(aq) yang terukur dan acuan H⁺ = 0, kita memperoleh Δ$_\text{f}$*G*°(Cl⁻, aq) = −131,23 kJ mol⁻¹. Selama setiap reaksi yang kita hitung seimbang muatannya, konvensi ini tidak memengaruhi hasil, sama seperti pilihan unsur sebagai acuan nol untuk Δ$_\text{f}$*H*° di subbab 4.7.

| Zat | Δ$_\text{f}$*G*° (kJ mol⁻¹) | Zat | Δ$_\text{f}$*G*° (kJ mol⁻¹) |
|---|---|---|---|
| H⁺(aq) | 0 (konvensi) | Ag⁺(aq) | +77,11 |
| OH⁻(aq) | −157,24 | Cl⁻(aq) | −131,23 |
| H₂O(l) | −237,13 | AgCl(s) | −109,79 |
| CH₃COOH(aq) | −396,46 | NH₄⁺(aq) | −79,31 |
| CH₃COO⁻(aq) | −369,31 | NH₃(aq) | −26,50 |

Tabel 12.2 Energi Gibbs pembentukan standar beberapa spesies dalam air pada 25 °C (keadaan standar 1 mol kg⁻¹).

### *K*$_\text{a}$ dan *K*$_\text{sp}$ dari tabel

Dengan tabel itu, setiap tetapan kesetimbangan dalam larutan dihitung dengan dua langkah yang sudah kita kenal: hitung Δ$_\text{r}$*G*° dari Δ$_\text{f}$*G*° hasil dikurangi pereaksi, lalu pakai *K* = exp(−Δ$_\text{r}$*G*°/*RT*) dari (12.5). Karena aktivitas ion dalam larutan encer sama dengan molalitasnya (subbab 10.7), *K* itu adalah *K*$_\text{a}$ atau *K*$_\text{sp}$ yang dikenal, dinyatakan dalam molalitas.

::: {.contoh}
**Contoh 12.19 · *K*$_\text{sp}$ AgCl dan *K*$_\text{a}$ asam asetat dari energi Gibbs**

Dari Tabel 12.2, hitung (a) *K*$_\text{sp}$ AgCl pada 25 °C, (b) *K*$_\text{a}$ dan p*K*$_\text{a}$ asam asetat, (c) p*K*$_\text{a}$ ion amonium.

**Penyelesaian.** (a) Untuk $\text{AgCl}(s) \rightleftharpoons \text{Ag}^+(aq) + \text{Cl}^-(aq)$,
$$
\Delta_\text{r}G^\circ = 77{,}11 + (-131{,}23) - (-109{,}79) = +55{,}67\ \text{kJ mol}^{-1} ,
$$
$$
K_\text{sp} = \exp\left(-\frac{55\,670}{(8{,}314)(298{,}15)}\right) = 1{,}76 \times 10^{-10} .
$$
(b) Untuk $\text{CH}_3\text{COOH}(aq) \rightleftharpoons \text{H}^+(aq) + \text{CH}_3\text{COO}^-(aq)$, $\Delta_\text{r}G^\circ = 0 + (-369{,}31) - (-396{,}46) = +27{,}15$ kJ mol⁻¹, sehingga $K_\text{a} = 1{,}75 \times 10^{-5}$ dan p*K*$_\text{a}$ = 4,76.

(c) Untuk $\text{NH}_4^+ \rightleftharpoons \text{H}^+ + \text{NH}_3$, Δ$_\text{r}$*G*° = −26,50 − (−79,31) = +52,81 kJ mol⁻¹, dan p*K*$_\text{a}$ = Δ$_\text{r}$*G*°/(*RT* ln 10) = 9,25.

**Memahami hasil.** Ketiga nilai sama dengan tabel kimia dasar, padahal kita hanya memakai energi Gibbs. Rumus p*K*$_\text{a}$ = Δ$_\text{r}$*G*°/(5,708 kJ mol⁻¹) pada 25 °C memberi alat ingat yang berguna: setiap 5,7 kJ mol⁻¹ energi Gibbs standar ionisasi menaikkan p*K*$_\text{a}$ satu satuan. Selisih p*K*$_\text{a}$ asam asetat dan ion amonium (4,5 satuan) berarti selisih energi Gibbs ionisasi sekitar 26 kJ mol⁻¹, kira-kira sebesar satu ikatan hidrogen yang kuat.
:::

Begitu p*K*$_\text{a}$ diketahui, bentuk mana yang dominan pada pH tertentu langsung terbaca. Dari $K_\text{a} = [\text{H}^+][\text{A}^-]/[\text{HA}]$, perbandingan $[\text{A}^-]/[\text{HA}] = 10^{\text{pH} - \text{p}K_\text{a}}$: pada pH = p*K*$_\text{a}$ kedua bentuk sama banyak, dan setiap satuan pH menggeser perbandingannya sepuluh kali (Gambar 12.7). Di sekitar p*K*$_\text{a}$, campuran asam dan basa konjugatnya melawan perubahan pH; inilah larutan penyangga. Pada pH darah 7,4, asam asetat hampir seluruhnya berupa ion asetat, sedangkan amonia hampir seluruhnya berupa ion amonium, sebuah fakta yang penting bagi cara tubuh membuang nitrogen lewat ginjal.

![Gambar 12.7 Fraksi bentuk asam (garis penuh) dan basa konjugat (garis putus) asam asetat dan ion amonium terhadap pH pada 25 °C, dihitung dari p*K*$_\text{a}$ Contoh 12.19. Kedua bentuk sama banyak pada pH = p*K*$_\text{a}$.](fig/b12-spesiasi.png){width=80%}

### Ionisasi air dan suhu

Reaksi $\text{H}_2\text{O}(l) \rightleftharpoons \text{H}^+(aq) + \text{OH}^-(aq)$ mempunyai Δ$_\text{r}$*G*° = −157,24 − (−237,13) = +79,89 kJ mol⁻¹, sehingga *K*$_\text{w}$ = 1,01 × 10⁻¹⁴ pada 25 °C, yaitu p*K*$_\text{w}$ = 14,00. Reaksi ini sangat endoterm (Δ$_\text{r}$*H*° = +55,8 kJ mol⁻¹), karena ikatan O–H harus diputus dan ion yang terbentuk harus disusun ulang oleh air di sekitarnya. Menurut van 't Hoff (subbab 12.6), *K*$_\text{w}$ naik tajam dengan suhu (Gambar 12.8).

![Gambar 12.8 p*K*$_\text{w}$ air terhadap suhu, dihitung dengan persamaan van 't Hoff dari nilai pada 25 °C dengan Δ$_\text{r}$*H*° tetap, dibandingkan dengan nilai terukur. Garis putus: pH larutan netral, p*K*$_\text{w}$/2.](fig/b12-kw.png){width=76%}

Akibat yang sering mengejutkan: **pH larutan netral bukan selalu 7**. Netral berarti [H⁺] = [OH⁻], sehingga pH netral = p*K*$_\text{w}$/2. Pada 37 °C, suhu tubuh, p*K*$_\text{w}$ ≈ 13,6, sehingga pH netral sekitar 6,8. Darah dengan pH 7,4 lebih basa daripada netral sebanyak 0,6 satuan, bukan 0,4. Pada 100 °C, air murni mempunyai pH sekitar 6,1 tetapi tetap netral.

::: {.contoh}
**Contoh 12.20 · pH air murni pada beberapa suhu**

Dari p*K*$_\text{w}$ = 14,00 pada 25 °C dan Δ$_\text{r}$*H*° = 55,84 kJ mol⁻¹, hitung pH air murni pada 0 °C, 37 °C, dan 100 °C. Nilai terukur p*K*$_\text{w}$ pada 0 °C dan 100 °C adalah 14,94 dan 12,26.

**Penyelesaian.** Dari van 't Hoff dalam bentuk logaritma basis 10,
$$
\text{p}K_\text{w}(T) = 14{,}00 + \frac{\Delta_\text{r}H^\circ}{R\ln 10}\left(\frac{1}{T} - \frac{1}{298{,}15\ \text{K}}\right) .
$$
Pada 0 °C: p*K*$_\text{w}$ = 14,89, pH = 7,45. Pada 37 °C: p*K*$_\text{w}$ = 13,62, pH = 6,81. Pada 100 °C: p*K*$_\text{w}$ = 12,03, pH = 6,02.

**Memahami hasil.** Pada 0 °C hitungan meleset hanya 0,05 satuan, tetapi pada 100 °C sudah 0,23 satuan. Penyebabnya adalah anggapan Δ$_\text{r}$*H*° tetap: reaksi ini mempunyai Δ$_\text{r}$*C*$_p$° yang besar dan negatif (sekitar −200 J K⁻¹ mol⁻¹), sehingga Δ$_\text{r}$*H*° mengecil pada suhu tinggi. Untuk rentang suhu yang lebar, koreksi Kirchhoff (subbab 4.9) harus dimasukkan ke dalam van 't Hoff, seperti pada soal van 't Hoff dengan Δ*C*$_p$ di akhir bab. Bagi biokimia, pesan pentingnya adalah bahwa pH buffer harus disebut **bersama suhunya**.
:::

::: {.kuis}
**Kuis cepat 12.9** Larutan pada 50 °C mempunyai pH 6,8. Apakah larutan itu asam, netral, atau basa? (p*K*$_\text{w}$ = 13,26 pada 50 °C.)
:::

### Menuju bab berikutnya

Bab ini mengubah seluruh termodinamika yang kita bangun menjadi alat peramal kesetimbangan. Dari tabel $\Delta_\text{f}G^\circ$, kita menghitung *K*; dari $\Delta_\text{r}H^\circ$, kita meramalkan bagaimana *K* berubah dengan suhu; dari Δν, bagaimana komposisi berubah dengan tekanan. Asas Le Chatelier, yang di Kimia Dasar dihafal, kini muncul sebagai akibat, lengkap dengan batasnya.

Bab berikutnya membawa gagasan yang sama ke sistem yang paling langsung mengukur energi Gibbs: **sel elektrokimia**. Di Bab 7 kita melihat bahwa $-\Delta_\text{r}G$ adalah kerja listrik maksimum, $\Delta_\text{r}G = -nFE$. Menggabungkannya dengan (12.2) akan menghasilkan persamaan Nernst, yang menghubungkan tegangan sel dengan komposisi, dan dengan (12.3), hubungan antara potensial sel standar dan tetapan kesetimbangan. Voltmeter ternyata adalah alat paling teliti untuk mengukur energi Gibbs reaksi.

