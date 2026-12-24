## 5.8 Proses isotermal, adiabatik, dan ekspansi bebas

Sekarang kita singkirkan piston dari percobaan pembuka. Sebagai gantinya kita siapkan bejana kaku berkapasitas 20 L dengan sekat di tengah. Satu mol gas ideal pada 300 K menempati ruang 10 L di kiri. Bagian kanan sudah dikosongkan. Dinding luar diisolasi dan sekat dapat dibuka tanpa memasok kerja yang berarti.

Setelah sekat terbuka, molekul yang semula akan memantul di tengah dapat terus bergerak sampai ke dinding kanan. Pada saat awal jauh lebih banyak molekul melintas ke kanan daripada ke kiri. Selang beberapa waktu, molekul dari kanan juga mulai kembali ke kiri. Ketika kedua arus rata-rata itu seimbang dan gerak aliran sudah mereda, gas menempati seluruh 20 L.

![Gambar 5.12 Sketsa ekspansi bebas. Titik-titik mewakili jumlah molekul yang sama sebelum dan sesudah sekat dibuka. Ikuti dinding luar bejana yang tetap diam.](fig/bebas.png)

Kita dapat menyelesaikan percobaan ini tanpa menebak tekanan di tengah perjalanan. Dinding luar tidak bergerak. Sekat tidak menerima kerja yang berarti dan tidak ada beban yang terdorong di ruang hampa. Maka $w=0$. Isolasi memberi $q=0$. Dari kedua keterangan ini saja kita sudah mengetahui $\Delta U=0$, bahkan sebelum kita mengetahui jenis gasnya.

Barulah ketika ingin meramalkan suhu akhir kita perlu memakai sifat zat. Untuk gas ideal dalam jumlah dan komposisi tetap, $U$ bertambah dengan suhu karena $C_V$ positif. Dua energi dalam yang sama lalu menuntut dua suhu setimbang yang sama. Jadi kita mendapatkan kembali 300 K. Untuk gas nyata, kenaikan energi interaksi dapat diimbangi penurunan energi gerak atau sebaliknya. Hukum pertama tetap memberikan $\Delta U=0$, tetapi suhu akhirnya memerlukan informasi tambahan tentang zat itu.

### Tiga pernyataan yang sering tertukar

Kata **isotermal** berarti suhu dipertahankan tetap sepanjang proses. Kata **adiabatik** menyatakan tak ada kalor yang melintasi batas selama proses. Istilah **ekspansi bebas** memberi keterangan tentang apa yang dilawan gas ketika memperoleh ruang tambahan. Dalam percobaan kita, dua syarat terakhir dipenuhi oleh dua bagian alat yang berbeda. Dinding luar menghalangi kalor, sedangkan ruang kosong membuat kerja pemuaian nol.

Perbedaan ini membantu kita membaca termometer secara hati-hati. Pada langkah cepat, suhu di dekat sekat dapat berbeda dari suhu di ujung kiri. Angka 300 K di awal dan akhir tidak membuktikan gas melewati deretan keadaan seragam pada 300 K. Demikian pula, kalor bersih nol selama satu rangkaian pemanasan lalu pendinginan belum berarti dindingnya adiabatik.

::: {.contoh}
**Contoh 5.19 · Empat jalan menuju keadaan gas yang sama**

Bandingkan ekspansi bebas tadi dengan satu langkah, dua langkah, dan pemuaian reversibel isotermal di 5.4. Apakah tekanan akhir dapat dipakai untuk mengenali alat yang digunakan?

**Perkiraan.** Keempat proses berakhir dengan satu mol gas ideal pada 300 K dan 20 L. Tekanan akhir semestinya sama meskipun hanya tiga alat yang memiliki baki.

**Penyelesaian.** Persamaan keadaan memberi $p_2=24{,}942\ \mathrm{L\,bar}/20\ \mathrm L=1{,}2471$ bar. Untuk kerja kita gunakan beban masing-masing alat. Dengan $\Delta U=0$ kita lalu menghitung $q=-w$.

| Cara menyediakan ruang tambahan | $w$ pada gas | $q$ ke gas |
|---|---:|---:|
| Sekat dibuka, bejana terisolasi | 0 J | 0 J |
| Beban dikurangi sekaligus | −1 247,10 J | +1 247,10 J |
| Beban dikurangi dalam dua tahap | −1 454,95 J | +1 454,95 J |
| Pemuaian isotermal reversibel | −1 728,85 J | +1 728,85 J |

**Memahami hasil.** Pada baris pertama energi dalam tetap karena tidak ada energi yang dipertukarkan. Pada baris terakhir ada dua perpindahan besar yang saling mengimbangi. Pengukuran tekanan akhir saja akan gagal membedakan bahkan kedua baris yang paling jauh berbeda itu.
:::

### Mengembalikan gas ke tekanan semula

Dalam pemampatan, kita justru memasok kerja. Agar suhu gas ideal tidak naik, gas perlu menyerahkan energi kepada lingkungan. Untuk lintasan isotermal reversibel kita dapat memilih memakai perbandingan volume atau tekanan. Pada suhu tetap $p_1V_1=p_2V_2$, sehingga $V_2/V_1=p_1/p_2$. Menukar urutan perbandingan di dalam logaritma membalik tandanya.

$$
w_\mathrm{rev}=nRT\ln\frac{p_2}{p_1}. \qquad \text{(5.15)}
$$

::: {.contoh}
**Contoh 5.20 · Memampatkan nitrogen dengan dua pilihan beban**

Dua mol nitrogen dimodelkan sebagai gas ideal. Kita naikkan tekanannya dari 1,00 menjadi 10,0 bar. Gas mula-mula bersuhu 300 K dan pada akhir percobaan kembali setimbang dengan bak 300 K. Bandingkan pemampatan isotermal reversibel dengan pemasangan beban akhir sekaligus.

**Perkiraan.** Kerja masuk positif untuk keduanya. Pada pemampatan sekaligus kita sudah menekan dengan 10 bar ketika gas masih menempati volume paling besar, sehingga kebutuhan kerjanya lebih tinggi.

**Penyelesaian.** Pada lintasan reversibel kita boleh memakai Persamaan (5.15). Hasil kali $nRT=4\,988{,}4$ J, sehingga $w_\mathrm{rev}=(4\,988{,}4\ \mathrm J)\ln 10=+11{,}49$ kJ.

Untuk satu langkah, tekanan luar tetap sebesar $p_2$. Kita hanya menggunakan persamaan gas di keadaan awal dan akhir untuk menentukan kedua volume. Mengalikan selisih volume dengan tekanan lawan memberi

$$
w=-p_2\left(\frac{nRT}{p_2}-\frac{nRT}{p_1}\right)
=nRT\left(\frac{p_2}{p_1}-1\right)=+44{,}90\ \mathrm{kJ}.
$$

Karena suhu akhirnya kembali ke 300 K, kalor untuk kedua proses berturut-turut −11,49 dan −44,90 kJ.

**Memahami hasil.** Pendingin harus menerima tambahan sekitar 33,41 kJ pada cara kedua. Jika alat pendingin hanya dapat menyerap energi dengan laju terbatas, waktu tunggu untuk kembali ke 300 K juga perlu diperhitungkan.
:::

::: {.contoh}
**Contoh 5.21 · Memilih tempat berhenti di antara dua tahap**

Dua mol gas ideal pada 300 K dimampatkan dari 50,0 ke 10,0 L. Kita boleh berhenti sekali di 25,0 L. Pada setiap tahap tekanan luar dipasang sebesar tekanan akhir tahap dan gas diberi waktu untuk kembali ke 300 K. Berapa kerja yang dapat dihemat dibandingkan dengan satu tahap?

**Perkiraan.** Kita menghindari pemakaian beban terbesar pada 25 L pertama. Penghematannya mestinya cukup besar, tetapi kerja masuk masih akan melebihi batas reversibel.

**Penyelesaian.** Pada 25,0 L tekanan setimbang adalah $49{,}884\ \mathrm{L\,bar}/25{,}0\ \mathrm L=1{,}99536$ bar. Pada 10,0 L tekanan menjadi 4,9884 bar. Tabel ini memakai volume yang berkurang sebagai panjang positif karena kita sedang menghitung kerja masuk.

| Cara | Perhitungan kerja masuk dalam L bar | Hasil |
|---|---|---:|
| Sekaligus | $4{,}9884\times40$ | 19,95 kJ |
| Berhenti di 25 L | $1{,}99536\times25+4{,}9884\times15$ | 12,47 kJ |
| Reversibel | $49{,}884\ln(50/10)$ | 8,03 kJ |

**Memahami hasil.** Satu perhentian menghemat sekitar 7,48 kJ. Masih ada selisih 4,44 kJ terhadap pemampatan reversibel. Angka terakhir menunjukkan seberapa banyak lagi yang mungkin dihemat dalam model yang sama.
:::

::: {.dalam}
**Lebih dalam · Apakah 25 L pilihan terbaik?**

Untuk setiap tahap, hasil Contoh 5.20 memberi kerja masuk sebesar $nRT$ dikalikan perbandingan volume awal terhadap volume akhir dikurangi satu. Misalkan perbandingan dua tahap berturut-turut $a$ dan $b$. Hasil kalinya tetap $ab=50/10=5$, sedangkan kerja total sebanding dengan $a+b-2$.

Selisih kuadrat $(\sqrt a-\sqrt b)^2$ tidak pernah negatif. Dengan mengembangkannya kita memperoleh $a+b\geq 2\sqrt{ab}$. Nilai terkecil tercapai saat $a=b=\sqrt5$. Jadi kita perlu membuat perbandingan kedua tahap sama. Volume perantara terbaik adalah $\sqrt{(50\ \mathrm L)(10\ \mathrm L)}=22{,}36$ L, yang memerlukan kerja 12,33 kJ. Berpindah dari 25 L ke 22,36 L hanya menghemat sekitar 0,14 kJ lagi.
:::

### Saat perpindahan kalor dapat diabaikan

Tutup sekarang hubungan dengan bak air dan dorong piston ke dalam. Molekul yang datang menuju piston bertumbukan dengan permukaan yang bergerak menyongsongnya. Dalam model tumbukan lenting, molekul memantul dengan komponen kelajuan lebih besar dalam arah gerak piston. Setelah banyak tumbukan antarmolekul, tambahan energi tersebar ke seluruh gas. Itulah cara kerja pemampatan dapat meningkatkan suhu walaupun dinding tak menyalurkan kalor.

Jika gas mengangkat beban sambil mengembang, keadaan berbalik. Piston menjauh saat molekul menumbuknya. Energi untuk menggerakkan piston kini berasal dari gas sendiri. Tanpa pasokan kalor pengganti, energi dalam berkurang dan suhu gas ideal turun. Kita harus menyebut adanya beban dalam alasan ini. Pada ekspansi bebas tadi tidak ada beban yang membawa pergi energi.

Perhatikan kurva yang berawal di titik sama pada Gambar 5.13. Sesudah volume bertambah, tekanan gas yang suhunya turun lebih rendah daripada tekanan gas yang tetap hangat pada volume yang sama. Itulah asal kemiringan yang lebih curam pada kurva adiabatik reversibel, atau **adiabat**.

![Gambar 5.13 Hitungan untuk gas ideal dengan kapasitas kalor tetap. Pada volume dua kali semula, bandingkan tekanan akhir sepanjang isoterm dan dua adiabat reversibel.](fig/adiabat.png)

### Menentukan suhu akhir tanpa mengetahui kerja terlebih dahulu

Untuk gas ideal yang mengembang adiabatik kita mengetahui $q=0$. Persamaan (5.11) memberi $w=nC_{V,\mathrm m}(T_2-T_1)$ jika kapasitas kalor tetap. Namun kita sering belum tahu baik kerja maupun suhu akhirnya. Informasi tentang beban menentukan cara memperoleh persamaan kedua. Untuk lintasan reversibel, tekanan lawan mengikuti tekanan gas. Untuk satu langkah dengan beban tetap, kita memakai tekanan beban itu sepanjang langkah.

::: {.dalam}
**Lebih dalam · Menurunkan hubungan suhu dan volume pada adiabat**

Ambil satu langkah sangat kecil pada lintasan adiabatik reversibel gas ideal dengan kerja volume saja. Perubahan energi dalam pada langkah itu sama dengan kerja. Ganti tekanan dengan $nRT/V$ karena gas setiap saat sangat dekat dengan kesetimbangan.

$$
nC_{V,\mathrm m}\,dT=-p\,dV=-\frac{nRT}{V}\,dV.
$$

Kedua ruas berdimensi energi. Kita ingin menjumlahkan perubahan suhu di satu sisi dan perubahan volume di sisi lain. Bagi dengan $nT$, lalu jumlahkan dari keadaan 1 sampai 2. Jika $C_{V,\mathrm m}$ tetap, hasilnya

$$
C_{V,\mathrm m}\ln\frac{T_2}{T_1}=-R\ln\frac{V_2}{V_1}.
$$

Dari (5.12), $R/C_{V,\mathrm m}=(C_{p,\mathrm m}-C_{V,\mathrm m})/C_{V,\mathrm m}$. Kita beri nama $\gamma$ pada rasio $C_{p,\mathrm m}/C_{V,\mathrm m}$. Dengan demikian $R/C_{V,\mathrm m}=\gamma-1$. Bagi kedua ruas dengan kapasitas kalor molar, balik perbandingan volume agar tandanya positif, kemudian ambil eksponensial kedua ruas. Kita memperoleh hubungan pertama di bawah ini.

Untuk hubungan kedua, gunakan $p_2/p_1=(T_2/T_1)(V_1/V_2)$. Satu faktor tambahan $V_1/V_2$ menaikkan pangkat dari $\gamma-1$ menjadi $\gamma$. Terakhir, ganti $V_1/V_2$ dengan $(p_2/p_1)^{1/\gamma}$ untuk memperoleh hubungan suhu dengan tekanan.
:::

::: {.inti}
**Adiabat reversibel gas ideal.** Untuk komposisi dan kapasitas kalor tetap dengan kerja volume saja, gunakan bentuk yang memuat data yang diketahui.

$$
\frac{T_2}{T_1}=\left(\frac{V_1}{V_2}\right)^{\gamma-1},\qquad
\frac{p_2}{p_1}=\left(\frac{V_1}{V_2}\right)^\gamma. \qquad \text{(5.16)}
$$

$$
\frac{T_2}{T_1}=\left(\frac{p_2}{p_1}\right)^{(\gamma-1)/\gamma},
\qquad \gamma=\frac{C_{p,\mathrm m}}{C_{V,\mathrm m}}. \qquad \text{(5.17)}
$$
:::

Semua perbandingan di sini tanpa satuan. Gunakan suhu dalam kelvin dan tekanan absolut. Jika volume tidak berubah, kedua rasio pada (5.16) menjadi satu. Jika gas mengembang dua kali, $V_1/V_2$ menjadi setengah. Karena $\gamma>1$ untuk gas ideal dengan kapasitas kalor positif, suhu berkurang. Pemeriksaan arah seperti ini cepat menangkap perbandingan yang terbalik.

::: {.contoh}
**Contoh 5.22 · Suhu udara di dalam pompa sepeda**

Selama bagian langkah ketika katup masih tertutup, volume udara turun menjadi separuh semula. Suhu awal 300 K. Gunakan udara ideal dengan $\gamma=1{,}40$. Bandingkan model adiabatik reversibel dengan pemampatan isotermal.

**Perkiraan.** Untuk mencapai separuh volume pada suhu tetap, tekanan cukup naik dua kali. Jika suhu juga meningkat, kita mengharapkan tekanan akhir lebih dari dua kali semula.

**Penyelesaian.** Pada model adiabatik reversibel, (5.16) memberi $T_2=(300\ \mathrm K)2^{0{,}40}=396$ K dan $p_2/p_1=2^{1{,}40}=2{,}64$. Pada pemampatan isotermal suhu tetap 300 K dan $p_2/p_1=2$.

**Memahami hasil.** Andaikan piston lalu ditahan dan udara mendingin kembali sampai 300 K tanpa kebocoran. Tekanannya turun dari 2,64 ke 2 kali tekanan semula pada volume yang kini tetap. Penurunan itu bisa terjadi meski tidak ada udara keluar. Pada pompa sesungguhnya kita perlu mengetahui kapan katup mulai membuka dan seberapa cepat energi berpindah ke dinding.
:::

::: {.contoh}
**Contoh 5.23 · Menguji taksiran suhu pada akhir langkah kompresi**

Untuk menelaah pemanasan udara sebelum bahan bakar masuk ke silinder mesin diesel, gunakan perbandingan volume awal terhadap akhir 18. Suhu awal 300 K. Seberapa peka hasil model adiabatik reversibel terhadap pilihan $\gamma$?

**Perkiraan.** Perbandingan volume jauh lebih besar daripada pada pompa. Perubahan kecil di pangkat dapat menghasilkan selisih suhu yang terasa.

**Penyelesaian.** Kita bandingkan dua asumsi kapasitas kalor tetap. Dengan $\gamma=1{,}40$ diperoleh $(300\ \mathrm K)18^{0{,}40}=953$ K. Jika kita coba $\gamma=1{,}34$, hasilnya $(300\ \mathrm K)18^{0{,}34}=802$ K.

**Memahami hasil.** Selisih sekitar 152 K dari angka sebelum pembulatan setara dengan 15,9% terhadap taksiran pertama. Kedua model menerangkan mengapa udara di akhir pemampatan dapat sangat panas, tetapi tak satu pun memberikan suhu terukur sebuah mesin tertentu. Untuk rentang selebar ini kita perlu mengetahui kapasitas kalor sebagai fungsi suhu, pertukaran kalor, dan jalannya pemampatan.
:::

::: {.contoh}
**Contoh 5.24 · Dua cara menurunkan tekanan argon**

Satu mol argon ideal pada 300 K dan 10,0 bar mengembang adiabatik hingga tekanannya 1,00 bar. Gunakan $C_{V,\mathrm m}=\tfrac32R$. Bandingkan proses reversibel dengan satu tahap melawan tekanan luar tetap 1,00 bar.

**Perkiraan.** Keduanya mengangkat beban. Pada proses reversibel beban awal lebih besar, sehingga kita mengharapkan lebih banyak energi keluar dan gas menjadi lebih dingin. Tekanan akhir sama belum menjamin volume akhir sama.

**Penyelesaian.** Pada proses reversibel, $\gamma=5/3$ dan pangkat tekanan di (5.17) menjadi $2/5$. Diperoleh $T_2=(300\ \mathrm K)(0{,}100)^{2/5}=119{,}43$ K. Dari perubahan energi dalam, kerja pada gas adalah $(1\ \mathrm{mol})(\tfrac32 R)(119{,}43-300)\ \mathrm K=-2{,}25$ kJ.

Pada proses satu tahap, tekanan luar tetap sama dengan tekanan akhir $p_2$. Kita tulis neraca dahulu. Suhu yang dicari masih muncul di kedua sisi karena volume akhir ikut bergantung pada suhu itu.

$$
nC_{V,\mathrm m}(T_2-T_1)=-p_2(V_2-V_1).
$$

Ganti $V_2$ dengan $nRT_2/p_2$ dan $V_1$ dengan $nRT_1/p_1$. Setelah membagi dengan $nR$, kita dapat melihat dengan jelas bagian mana yang memuat $T_2$.

$$
\tfrac32(T_2-T_1)=-T_2+(p_2/p_1)T_1.
$$

Pindahkan $-T_2$ ke kiri dan $-\tfrac32T_1$ ke kanan. Hasilnya $\tfrac52 T_2=(1{,}5+0{,}1)T_1$, sehingga $T_2=192$ K. Kerjanya menjadi $(1\ \mathrm{mol})(\tfrac32R)(192-300)\ \mathrm K=-1{,}35$ kJ.

**Memahami hasil.** Pada tekanan akhir 1 bar, $V_2=nRT_2/p_2$ memberi 9,93 L untuk proses reversibel dan 15,96 L untuk satu langkah. Volume awal 2,494 L. Penurunan tekanan menjadi sepersepuluh semula ternyata membuat volume bertambah sekitar empat kali atau 6,4 kali, bergantung pada pendinginan. Kita juga dapat memeriksa kerja satu langkah langsung dari $-(1\ \mathrm{bar})(15{,}96-2{,}494)\ \mathrm L$.
:::

::: {.terapan}
**Terapan · Udara yang melintasi pegunungan**

Bayangkan sejumlah udara bergerak naik mengikuti lereng. Tekanan di sekelilingnya menurun, sehingga udara memuai sambil mendesak lingkungan. Jika pertukaran kalor kecil dan belum terjadi pengembunan, penurunan suhu dapat ditaksir seperti ekspansi adiabatik udara kering. Misalnya, dari 298 K dan 1,00 bar ke 0,80 bar, pendekatan reversibel dengan $\gamma=1{,}40$ memberi $298(0{,}80)^{2/7}$ K atau sekitar 280 K.

Jika uap air mulai mengembun, perubahan fase turut memengaruhi neraca energi. Udara yang naik umumnya mendingin lebih lambat daripada taksiran kering tadi. Bila sebagian air turun sebagai hujan, udara yang menuruni lereng seberang membawa lebih sedikit air. Pemampatan selama turun menghangatkannya dan menurunkan kelembapan relatifnya. Untuk menentukan suhu sebenarnya kita membutuhkan riwayat kelembapan dan hujan, di samping perubahan tekanan.
:::

| Keterangan dalam percobaan | Kesimpulan langsung | Data yang masih diperlukan |
|---|---|---|
| Bejana kaku | Kerja volume nol | Ada tidaknya kerja lain dan kalor |
| Proses adiabatik | Tidak ada kalor menyeberang | Cara kerja dan beban selama gerak |
| Ekspansi bebas ke vakum | Kerja melawan ruang kosong nol | Isolasi dan kemungkinan kerja lain |
| Gas ideal pada suhu awal dan akhir sama | $\Delta U=0$ untuk jumlah dan komposisi tetap | Lintasan untuk memperoleh kerja |
| Isotermal reversibel gas ideal | Kerja volume mengikuti (5.6) | Jumlah mol, suhu, dan rasio volume |
| Adiabatik reversibel gas ideal dengan $\gamma$ tetap dan hanya kerja volume | (5.16) dan (5.17) berlaku | Nilai $\gamma$ dan rasio volume atau tekanan |

::: {.kuis}
**Kuis cepat 5.8** Dua gas ideal identik bersuhu awal 300 K masing-masing memperoleh ruang dua kali semula dalam alat berisolasi. Gas pertama mengangkat beban secara reversibel dengan $\gamma=1{,}40$. Gas kedua mengisi ruang hampa. Ramalkan kedua suhu akhir dan jelaskan mengapa memakai (5.16) dua kali akan menyesatkan.
:::
