"""Jalankan dari direktori mana saja dengan Python 3, numpy, scipy. Tidak membaca skrip penulis."""
from pathlib import Path
from math import *
import statistics as s,csv,re
import numpy as np
from scipy import stats as st
P=Path(__file__).resolve().parent
R=P.parents[1]
def fmt(x):
 if isinstance(x,(list,tuple,np.ndarray)):return ' / '.join(map(fmt,x))
 return x if isinstance(x,str) else f'{x:.8g}'.replace('.',',')
def audit(b,nums,notes):
 q=[line.split('|||') for line in (R/f'bab{b:02}/_soal.txt').read_text().splitlines() if '|||' in line]
 d={}
 for group,note in notes.items():
  for i in str(group).split():
   l=list(map(int,i.split('-')))
   for j in range(l[0],l[-1]+1):
    assert j not in d,j
    d[j]=note
 assert set(d)==set(range(1,len(q)+1)),set(d)^set(range(1,len(q)+1))
 with (P/f'Bab-{b:02}.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f)
  w.writerow(['Soal','Pertanyaan','Kunci setelah telaah','Nilai pembanding sebelum pembulatan atau besaran bantu','Dasar pemeriksaan'])
  for j,(t,k) in enumerate(q,1):
   w.writerow([f'{b}.{j}',t.strip(),k.strip(),fmt(nums.get(j,'—')),d[j]])
   if j in nums: print(j,fmt(nums[j]),'|',k.strip()[:56])
 print('Bab',b,len(q),'soal,',len(nums),'dengan hitungan')
def buoy(r,w=8):return (1-.0012/w)/(1-.0012/r)
K=.00068
x=(sqrt(K*K+4*K*.050)-K)/2
a=1.95*.001*2.5/.002
f=2*55.845/159.687
Ni=58.693
audit(1,{
1:[.012-.003,.012+.003],14:[.2-.05,100*.05/.2],19:[.05*1.03,6.94/1.03],20:[10*.3,.02*1*1000,2*.2],21:[10/1025,50/10],
24:[j*.0021/.0418 for j in (3,10)],25:(.112-.008)/.0418,26:[.8/.01,1.2/.03],27:[.012/.30,100*.04*1290/412,.01*412/1290],28:12/5,
29:[[s.mean(t),s.stdev(t)] for t in [[10.1,9.9,10],[10.8,10.9,10.8],[9.2,10.9,10.1],[8.1,11.6,9]]],
32:250/100.086,33:1.5*(2*39.098+2*51.996+7*15.999),34:5000/180.156,35:1e-9/200.59*6.02214076e23,36:2*105.988,37:[2*55.845+3*15.999,137.33+32.06+4*15.999],38:4/39.997/.25,39:[2.50*40.078,2.50*40.078/10],40:9/58.44,41:[5e-3/55.845,1e-5/207.2],42:[1.84*960/98.072,910*.25/17.031],43:[-log10(.00025),10**-3.45,*[-log10(i) for i in (.01,.025,.06)]],44:10/180.156/.2,45:.01*39.098*1000,46:[x,.050-x,100*x/.050],47:10.77*1.025/22.99,48:[40*.789,400*.789/46.069],49:[1,.79],
50:.25*.05*169.874,51:[994/63.012,500*63.012/994],52:.5*(63.546+32.06+4*15.999+5*18.015)/63.546,53:(207.2+2*62.004)/207.2,54:(.1*20+.25*30)/50,55:[1000*5/250*10/100,250/5*100/10],56:250*.1,57:[j*50/k for k in (100,10) for j in (.5,1,2,4)],
59:.2215*2/105.988/.02136,60:12.84*.1*58.44*10/5000*100,61:.21/133.998*(2/5)/.03125,62:[a*40.078/10,a],63:.165/.5*Ni/(Ni+2*(4*12.011+7*1.008+2*14.007+2*15.999))*100,64:(5-.62)/2*100.086/250*100,65:8.25*.01410*35.45/.100,66:.1006*19.10*180.159,67:[42.1*f,f],69:[.05*2,.08,.02*5,.02*3],70:[158.032/5,126.064/2],71:22.5*.1*55.845,72:[1*2,103,.50*2],73:.1*158.032/5,
75:[25*buoy(1.48),25000*(buoy(1.48)-1)],76:450*(buoy(5.56)-1),77:[100*.0012*(1/r-1/8) for r in (.92,2.7)],78:[100*(buoy(.99705,w)-1) for w in (8.4,8)],79:15.3418-14.8296,81:24.9156*buoy(.99705)/.99705,82:248.75*buoy(.9982)/.9982,83:[.03/j*100 for j in (15,40)],84:[100*(.02/10+.08/100),100*((1+.02/10)/(1-.08/100)-1)],85:.1*.99565/.99820,86:27.62-.05+.009-.021*.762,88:[(2.0153-1.962)/2.0153*100,12.4*2.0153/1.962],89:25*.92,90:28.014/60.056*100,91:[1000*(15.3478-15.3462),1000*(15.3462-15.3459)]},
{1:'Bandingkan selang dengan ambang latihan dan aturan keputusan.',2:'Empat bidang berbeda dan analitnya.',3:'Pengembangan metode dan penggunaan pada sampel.',4:'Identitas besaran, satuan bila ada, basis, ketidakpastian.',5:'Ada atau tidak dibanding berapa banyak.',6:'Pisahkan komponen target dari matriks.',7:'Sampel dianalisis, kadar analit ditentukan.',8:'Jika Mg ikut tertitrasi, kebutuhan titran naik.',9:'Tujuan menentukan pilihan metode.',10:'Urutan tingkat kekhususan dan kewenangan.',11:'Reaksi pengendapan dan pembentukan kompleks.',12:'Kesepakatan prosedur dan pelaporan.',13:'Telusuri sumber kesalahan tiap tahap termasuk gangguan dan evaluasi.',14:'Kurangi kontribusi blangko lalu hitung fraksi terhadap hasil awal.',15:'Fraksi terlarut dipisahkan dahulu. Lihat EPA 200.8 §8.',16:'Tentukan apakah sasaran air sumur atau air stagnan.',17:'Bandingkan sumbangan varians.',18:'Satu hasil dapat diuji terhadap sasaran berbeda.',19:'Massa g dan kadar Li mg/kg. Klasifikasi keduanya secara terpisah.',20:'Urutan µg, ng, mg. Bandingkan jumlah absolut.',21:'Bagi 10 ng/L dengan 1,025 kg/L dan ubah ng/kg menjadi µg/kg. Faktor minimum dari BD dibagi kadar semula.',22:'Bedakan reaksi dengan detektor titik akhir.',23:'Ketertelusuran bergantung pada pembakuan dan pengukuran.',24:'Gunakan faktor 3 dan 10 sesuai model buku.',25:'Kurangi sinyal blangko, cek batas atas juga.',26:'Kemiringan dibagi simpangan baku sinyal.',27:'Rasio respons, persen galat dan batas atas ketat.',28:'Pertahankan sinyal dalam rentang tervalidasi.',29:'Pasangan rerata dan s untuk A sampai D. Hanya deskriptif.',30:'Nilai gangguan, rentang dan biaya pengenceran.',31:'Turunkan derau atau naikkan kemiringan pada kondisi tetap.','32-34 36-37':'Hitung dari jumlah atom dan satuan mg per mmol.',35:'Gunakan tetapan Avogadro. Hasil tak terdeteksi tidak membuktikan nol.','38-41':'Konversi ke liter. Pada 39 bagi sepuluh untuk mg/dL. Pada 41 anggap air encer.',42:'Massa satu liter larutan dikali fraksi massa.',43:'Gunakan logaritma desimal dan dua Cl per MgCl₂.',44:'Penyebut kg pelarut.',45:'Satu K per KCl dan 1 kg larutan per L.',46:'Akar positif memenuhi neraca HF dan tetapan disosiasi.',47:'Kerapatan mengubah g/kg menjadi g/L.',48:'Gunakan volume akhir campuran.',49:'Kalikan mg/kg dengan kg/L untuk memperoleh mg/L.',50:'Mol garam dikali massa molar.',51:'Hitung mol per liter sebelum pengenceran.',52:'Satu Cu per formula hidrat, kelima air turut ditimbang.',53:'Satu Pb per dua nitrat.',54:'Jumlahkan mmol sebelum membagi volume total.','55-57':'Kekekalan jumlah analit pada tiap pengenceran.',58:'Air dan karbon dioksida mengubah kemurnian.',59:'Dua HCl per karbonat.',60:'Klorida setara dengan perak, perhitungkan faktor sepuluh.',61:'Neraca atom dan muatan dalam asam, 2 permanganat per 5 oksalat.',62:'Satu Ca per oksalat, lima oksalat per dua permanganat.',63:'Gunakan fraksi massa Ni dalam endapan.',64:'Kurangi asam sisa sebelum membagi dua.',65:'Satu klorida per perak.',66:'Satu proton asam per aspirin tanpa hidrolisis ester.',67:'Dua Fe per oksida. Hasil persen lalu faktor.',68:'Bedakan laju pelarutan dengan kesetimbangan.','69-71 73-74':'Faktor ekuivalen mengikuti reaksi yang dipilih.',72:'Gunakan besar muatan, tanpa tanda.','75-78 80':'Bandingkan dengan faktor daya apung eksak. Buku memakai orde pertama.',79:'Selisih dua massa botol.','81-82':'Koreksi daya apung lalu bagi kerapatan pada suhu ukur.','83-84':'Galat relatif maksimum. Untuk 84 bandingkan orde pertama dan rasio eksak.',85:'Rasio massa jenis pada massa larutan tetap.',86:'Interpolasi linear, koreksi awal diabaikan bila kecil.',87:'Periksa jenis pipet dan cara pengosongan.',88:'Air hilang dibagi massa awal. Analit diasumsikan tetap.',89:'Basis diterima mengandung 92 persen bahan kering.',90:'Dua atom N per urea.',91:'Selisih mg berurutan, batas inklusif.',92:'Pertahankan data mentah dan jejak koreksi.'})
def ci(t,p=.95):return st.t.isf((1-p)/2,len(t)-1)*s.stdev(t)/sqrt(len(t))
def one(t,mu):return [s.mean(t),s.stdev(t),abs(st.ttest_1samp(t,mu).statistic)]
def outlier(t):
 v=sorted(t);l,h=v[0],v[-1]
 return [max(v[1]-l,h-v[-2])/(h-l),max(abs(j-s.mean(v)) for j in v)/s.stdev(v),s.mean(v),s.stdev(v)]
def pool(*groups):
 return sqrt(sum((len(t)-1)*s.variance(t) for t in groups)/sum((len(t)-1) for t in groups))
def two(x,y):
 return [s.variance(x)/s.variance(y),pool(x,y),abs(st.ttest_ind(x,y).statistic),abs(st.ttest_ind(x,y,equal_var=False).statistic)]
def pair(a,b):return [*one(np.subtract(a,b),0),abs(st.ttest_ind(a,b).statistic),s.mean(a),s.mean(b)]
from decimal import Decimal as D
xx=np.array([.1,.25,.5,1]);yy=np.array([17.58,45.12,91.13,183.50]);q=st.linregress(xx,yy)
u=np.array([.00004/.02,.035/28.4,.00014/.45]);fe=5*.02*28.4*55.845/450*100
h=10**-7.4; rev=hypot(.03*.1,.03*.1,.0002*25,.0002*5.2)
mol=1190*.37/36.46;rel=hypot(.01/1.19,.5/37)
p=[.4312,.4298,.4325,.4307,.4319]; r=[6.42,6.38,6.51,6.45,6.40,6.47,6.36,6.44];n=[12.62,12.71,12.58,12.66];cl=[54.2,54.6,54.4,54.8,54.3,54.5,54.7,54.1,54.4];ac=[18.42,18.37,18.45,18.39,18.44]
audit(2,{1:[11-.5,11+.5,11-3,11+3],4:[12.4+.2,12.9-.2],5:1-1,7:[4/i for i in [5,20,40]],8:100*(24.96/25-1),9:.30/.001,11:[comb(4,2)/16,2*comb(4,1)/16,2/16],14:[.1032-.1025,.07/.1025,.7/.1025],15:[4.52-4.6,-8/4.6],16:[[s.mean(v),max(v)-min(v),s.mean(v)-10] for v in [[10.08,10.11,10.05,10.09],[9.85,10.32,10.01,9.70]]],19:[-10/10,-10/40],20:[yy/(10*xx),q.slope,q.intercept,q.intercept_stderr],21:[(23.45-.15)*.1,23.45*.1,15/23.3],26:1-.8,28:[4.184*23.7,106.1-.85+2.371,log10(6.02e-4),10**-7.4],29:[10**-9.26,10**(9.26-14)],30:[str(round(D(i),2-D(i).adjusted())).replace('.',',') for i in ['2.345','2.355','.46501','18.25','7.0451']],31:2*22.99+12.011+3*15.999,32:.2/58.44/.1,33:9.8*1.05,35:[15.2346-14.7241,sqrt(2)*.0001],36:hypot(.03,.08),37:[fe,fe*np.linalg.norm(u),100*u*u/(u@u)],38:3*.02/2*100,39:[h,h*log(10)*.02,-log10(4e-8),.2/4/log(10)],40:[.1*(25-5.2),rev,100*rev/1.98],41:[sqrt(3)*hypot(.2,.05),3*hypot(.2,.05)],42:[10/15,hypot(5,10)*.2/225],44:[mol,mol*rel,100*rel],45:[s.mean(p),s.stdev(p),100*s.stdev(p)/s.mean(p),1000*s.stdev(p)/s.mean(p),st.sem(p)],46:[pool([12.1,12.4,12],[8.6,8.3,8.5,8.8],[15.2,15.6]),2+3+1],47:[100*(1-2*st.norm.sf(.50/.30)),100*st.norm.sf(.75/.30)],48:100*(st.norm.cdf(2)-st.norm.cdf(-1)),49:[.4/sqrt(j) for j in [4,9,25]]+[5**2],50:[np.ptp(r),np.ptp(r)/2.85,s.stdev(r)],51:[hypot(.8,.3),hypot(.8,.1)],53:[s.mean(n),*[ci(n,j) for j in [.90,.95,.99]]],54:[s.mean(n[:2]),ci(n[:2])],55:[st.norm.isf(.025)*.05/2,ceil((st.norm.isf(.025)*.05/.03)**2),st.t.isf(.025,3)*.05/2],56:[ceil((st.norm.isf(j)*.8/.5)**2) for j in [.025,.005]],58:st.t.isf(.025,[2,5,10,20,1e12]),59:[5.34-.06,5.21+.08],60:[st.norm.isf(.025),st.t.isf(.025,2)],61:one([2.47,2.53,2.49,2.55],2.5),62:one([10.6,11.2,10.9,10.4,11.0],10),63:one([496,489,502,493,491,498],500),64:[.08*sqrt(i)/.05 for i in (3,6)],68:two([.1012,.1007,.1015,.1010],[.1021,.1018,.1024,.1016,.1019]),69:pair([2.15,3.42,1.87,4.06,2.93,3.58,2.41],[2.08,3.30,1.85,3.95,2.80,3.52,2.29]),70:[(.18/.04)**2,st.f.isf(.025,4,4),.17*sqrt(5)/hypot(.18,.04),4*(.18**2+.04**2)**2/(.18**4+.04**4)],71:[(.11/.09)**2,hypot(.11,.09)/sqrt(2),.19*sqrt(6)/hypot(.11,.09)],75:[(21/12)**2,st.f.isf(.025,6,7)],76:[(.85/.42)**2,st.f.isf(.05,9,9)],77:[(.31/.19)**2,st.f.isf(.025,4,9)],78:[(.12/.08)**2,st.f.isf(.025,9,9)],80:outlier([7.24,7.31,7.29,7.68,7.27]),81:[*outlier(cl+[53.1]),s.mean(cl),s.stdev(cl),ci(cl)],82:[.017/.023,s.median([.512,.518,.515,.535])],83:outlier([42.1,42.5,41.9,42.3,43.6]),87:[*outlier(ac+[17.96]),s.mean(ac),s.stdev(ac),ci(ac),100*s.stdev(ac)/s.mean(ac)],89:.031*2},
{1:'Bandingkan seluruh selang dengan ambang latihan.',2:'Bedakan ulangan, model dan pembanding luar.',3:'Bias dikoreksi, ketidakpastian koreksi tetap dihitung.',4:'Uji apakah batas dalam bertemu.',5:'Satu nilai tidak memberi ragam sampel.',6:'Klasifikasi bergantung pada mekanisme dan kondisi tetap.',7:'Galat tetap dibagi volume acuan.',8:'Volume aktual dibagi volume yang dipakai menghitung.',9:'Massa hilang dibagi fraksi maksimum.',10:'Rasio gangguan konstan memberi galat relatif tetap.',11:'Empat tanda bebas menghasilkan 16 pola.',12:'Cegah pembacaan yang dipengaruhi harapan.',13:'Bias tetap bertahan saat dirata-ratakan.','14-15 19':'Selisih bertanda dibagi nilai acuan untuk bentuk relatif.',16:'Rerata, rentang dan galat per kelompok.',17:'Tentukan kondisi berubah.',18:'Kedekatan rerata dan ketersebaran hasil individual.',20:'Empat persen lalu kemiringan, intersep dan galat baku intersep.',21:'Kurangi volume blangko sebelum konversi.',22:'Cocokkan matriks dan pelarutan.',23:'Penambahan analit menguji perolehan kembali.',24:'Pisahkan perubahan intersep dan kemiringan.',25:'Periksa pula tahap persiapan bersama.',26:'Ketidakpastian selisih bergantung pada kovarians.',27:'Untuk pH hitung digit desimal.',28:'Pembulatan hanya pada akhir.',29:'Model ideal memakai Kw yang diberikan.',30:'Aritmetika desimal dengan aturan genap.',31:'Koefisien atom eksak.',32:'Gunakan liter.',33:'Bandingkan resolusi relatif dengan aturan sederhana.',34:'Gunakan notasi ilmiah.','35-36':'Gabungkan variansi bebas, absolut atau relatif.',37:'Persen Fe, u absolut dan tiga kontribusi variansi.',38:'Turunan logaritmik pangkat tiga.',39:'Turunan log dan antilog dengan model ideal.',40:'Jumlahkan empat kontribusi variansi untuk selisih dua hasil kali.',41:'Bandingkan pengulangan independen dan komponen yang sama berulang.',42:'Turunkan terhadap A dan B sebelum menggabungkan.',43:'Kesalahan kalibrasi bersama bertahan.',44:'Rambatan relatif untuk perkalian.',45:'Rerata, s, RSD persen, per mil dan galat baku.',46:'Bobot variansi sesuai derajat bebas.','47-48':'Luas di bawah kurva normal baku.',49:'Galat baku turun menurut akar jumlah data.',50:'Rentang, taksiran s dan s sampel.',51:'Jumlahkan variansi untuk komponen independen.',52:'Kendala jumlah deviasi nol mengurangi satu derajat bebas.','53-54':'Rerata dan setengah lebar selang t.','55-56':'Bulatkan kebutuhan ulangan ke atas. Gunakan z untuk σ diketahui.',57:'Tafsir frekuentis merujuk prosedur berulang.',58:'Kuantil t dua sisi, ν = N − 1.',59:'Irisan selang bukan uji selisih.',60:'Bandingkan faktor pada sebaran sebanding.','61-63':'Rerata, s, besar statistik t terhadap acuan. Nomor 62 berarah.',64:'Statistik t untuk dua ukuran sampel.',65:'Definisikan H₀ sebelum memberi arti galat.',66:'Pada ukuran sampel tetap, pengetatan α mengurangi daya.',67:'Gagal menolak tidak membuktikan bebas bias.',68:'F, s gabungan, t gabungan dan t Welch.',69:'Rerata selisih, s selisih, t pasangan, t bebas, kedua rerata.',70:'F, batas atas, t Welch dan derajat bebas efektif.',71:'F, s gabungan dan t.',72:'Gunakan identitas pasangan.',73:'Variansi selisih dua rerata independen.',74:'Taksiran acuan juga mempunyai ketidakpastian.','75-78':'F dan nilai kritis dengan urutan derajat bebas yang tepat.',79:'Uji satu sisi wajib menetapkan arah terlebih dahulu.','80-81 83 87':'Q, G, rerata dan s lengkap. Bila dikeluarkan, cek ulang statistik kelompok tersisa.',82:'Jarak terdekat dibagi rentang dan median.',84:'Uji berulang meningkatkan risiko penolakan palsu.',85:'Telusuri bukti teknis terlebih dahulu.',86:'Sejajarkan posisi desimal dengan ketidakpastian.',88:'Laporkan batas deteksi, hindari klaim nol.',89:'Faktor cakupan dikali ketidakpastian baku.',90:'Periksa kesetaraan kondisi, ukuran sampel dan komponen hilang.',91:'Periksa identitas besaran dan transparansi hasil.'})
def required(ss,e,confidence):
 return next(i for i in range(2,1000) if st.t.isf((1-confidence)/2,i-1)*ss/sqrt(i)<=e)
def fit(x,y):
 B=np.column_stack([x,np.ones(len(x))])
 m,b=np.linalg.lstsq(B,y,rcond=None)[0]
 residual=np.subtract(y,B@[m,b])
 sy=np.linalg.norm(residual)/sqrt(len(x)-2)
 cov=sy**2*np.linalg.inv(B.T@B)
 sm,sb=np.sqrt(np.diag(cov))
 def inv(target,k=inf):
  xx=(target-b)/m
  sx=sqrt(np.array([xx,1])@cov@[xx,1]+sy**2/k)/abs(m)
  return [xx,sx,st.t.isf(.025,len(x)-2)*sx]
 return [m,b,sy,sm,sb,np.corrcoef(x,y)[0,1],b/sb,residual],inv
phos,back=fit(np.arange(0,12,2),[.003,.152,.307,.449,.601,.748])
curve,_=fit(np.arange(6),[.002,.212,.405,.574,.722,.846])
lead,added=fit(np.arange(5)*2.5,[.82,1.31,1.83,2.30,2.81])
def weigh(M,z=1):
 m=.0025*M/z
 return [m,sqrt(2)*.0001/m*100]
def particles(p,r,d,rho):
 n=(1-p)/p/r**2
 return [n,n*pi/6*d**3*rho]
F=12450/10870*.4/.5
c=8720/11230*.4/F
zn=(.356-.008)*.05/.000752
ca=4.85*10*.1/.0020016
audit(3,{2:[sqrt(8.2**2-1.5**2),100*(1-(1.5/8.2)**2)],3:[.9/sqrt(3),sqrt(3.1**2-.9**2/3)],4:sqrt(4**2-3.5**2),5:[[hypot(6,j),100*(hypot(6,j)/6-1)] for j in (2,.5)],7:[required(8,i,.95) for i in (5,2.5)],8:[required(4,2,p) for p in (.95,.99)],9:[.5*6**2,sqrt(18/4),18,sqrt(18/.1)],10:25*.25**3,11:particles(.05,.005,.0075,3),12:[*particles(.0001,.05,.01,2.7),particles(.0001,.05,.005,2.7)[1]],15:log2(32),20:[zn,zn/.88],21:[ca,ca/10000],22:[100*(5-4.6125)/5,.85*5/4.6125],28:[weigh(105.99,2),weigh(121.14)],29:[weigh(122.12),weigh(204.22)],32:[.12-.05,100*.05/.12],33:phos,34:curve,39:[back(.380,2),back(.380,4),back(.050,2),back(.700,2)],43:[*lead[:3],-2*added(0)[0],2*added(0)[1],2*added(0)[2],.82*10/(1.83-.82)],44:100*(.0847/.1012-1),45:2.40*100/(3.95*26-2.4*25),48:[F,c,5*c],49:.85/.85,52:[.012+1.645*.0021,.012+3*.0021,3*.0021/.0748,10*.0021/.0748,(.026-.012)/.0748],53:[j*.15/2.48 for j in (3,10)],57:(6.15-1.92)/4*100,58:[2**(1-.5*log10(i)) for i in (.1,.001,1e-7,1e-8)],59:[2**4,18/16],63:[50+.6*i for i in (-2,2,-3,3)],64:[25+.4*i for i in (-2,2,-3,3)],65:[(i-124)/3.1 for i in [128.4,119,135.5,124.9]],66:[.5**9,2*.5**9],67:[200*st.norm.sf(j) for j in (2,3)]},
{1:'Telusuri bagian yang diambil dari populasi hingga porsi uji.','2-5':'Pisahkan komponen variansi bebas. Nomor 3 gunakan variansi rerata.',6:'Alat ukur hanya memengaruhi tahap pengukuran.','7-8':'Cari bilangan bulat terkecil yang memenuhi syarat setengah lebar selang t.','9-10':'Massa dikali kuadrat R dalam angka persen.','11-13':'Model partikel bebas berukuran dan bermassa seragam. Diameter dalam cm.',14:'Tentukan sasaran, kerangka sampling dan stratifikasi.',15:'Setiap pembagian mempertahankan setengah massa.',16:'Komposit menghilangkan variasi antarlokasi.',17:'Bedakan fraksi terlarut dan metode pengawetan, lihat rujukan.',18:'Telusuri waktu dan penjaga sampel.',19:'Pastikan kontaminasi dengan blangko wadah.',20:'Koreksi blangko, volume, massa dan fraksi padatan.',21:'Hitung faktor sepuluh sebelum mengalikan volume labu.',22:'Asumsikan hanya air hilang dan sulfur tetap.','23-26':'Sesuaikan metode dengan matriks, volatilitas, perolehan kembali dan blangko.',27:'Stabilitas dan kemurnian penimbangan.','28-29':'Massa g dan ketidakpastian baku relatif persen per bahan.',30:'Bandingkan dengan VIM 5.13 dan 5.14.',31:'Bandingkan tahap yang dijalani setiap blangko.',32:'Nilai bersih dan fraksi sinyal awal persen.','33-34':'m, b, sy, sm, sb, r, b/sb, lalu vektor residu dari matriks desain.',35:'Periksa kesalahan sumbu x relatif terhadap derau y.',36:'Periksa bentuk residu dan replikasi.',37:'Bedakan titik validasi dari titik pembentuk kurva.',38:'Konsentrasi standar harus mengapit sampel.',39:'Setiap kelompok berisi kadar, sx, setengah lebar selang dari kovarians regresi.',40:'Uji pengaruh n, k dan sebaran standar.',41:'Di luar rentang kalibrasi hubungan respons belum diuji.',42:'Derajat bebas residu dikurangi dua parameter.',43:'m, b, sy, kadar asli, s, setengah lebar dan hasil satu adisi.',44:'Kemiringan dibandingkan pada basis pengenceran sama.',45:'Gunakan volume akhir 26,00 mL.',46:'Periksa linieritas dan kesetaraan respons analit.',47:'Ekstrapolasi ke sumbu x memperbesar ketidakpastian.',48:'F respons, kadar larutan ukur dan kadar sampel.',49:'Faktor sama di pembilang dan penyebut.',50:'Pemisahan sinyal dan perilaku yang serupa.',51:'Galat bersama setelah penambahan standar.',52:'Ambang, sinyal 3s, BD, BK dan estimasi sampel.',53:'Faktor 3 dan 10 terhadap s dibagi kemiringan.',54:'Bandingkan derau dan sensitivitas.',55:'Bedakan rentang model linear dan rentang respons.',56:'Periksa gangguan matriks dan pemisahan.',57:'Kenaikan kadar dibagi penambahan efektif.',58:'Gunakan fraksi massa pada persamaan Horwitz asli.',59:'Rasio RSD aktual terhadap prediksi.',60:'Cocokkan karakteristik kinerja dengan bukti metode.',61:'Periksa kesetaraan bentuk kimia dan akses ekstraksi.',62:'Variasikan kondisi secara terkendali.','63-64':'Batas ±2σ dan ±3σ. Nomor 63 cek pola pada urutan asli.',65:'Selisih bertanda dibagi simpangan baku profisiensi.',66:'Sisi yang ditetapkan sebelumnya dan salah satu dari dua sisi.',67:'Jumlah dua ekor normal dalam persen.',68:'Telusuri penyebab dan verifikasi efektivitas perbaikan.'})
from scipy.optimize import brentq
Rgas=.008314462618
RT=Rgas*298.15
ag=1.77e-10*exp(65.43/Rgas*(1/298.15-1/353.15))
ba=1.1e-10
def oh(k):
 x=(k/4)**(1/3)
 return [x,14+log10(2*x)]
def weak(k,c):
 x=brentq(lambda v:v-1e-14/v-c*k/(k+v),1e-16,1,xtol=1e-23)
 return [x,-log10(x),100*x/c,-log10(sqrt(k*c)),100*(sqrt(k*c)/x-1)]
def base(k,c):
 x,p,a,*_=weak(1e-14/k,c)
 return [14-p,a]
def alpha(ks,c):
 v=10**np.cumsum([0]+ks)*c**np.arange(len(ks)+1)
 return [sum(ks),v/sum(v)]
def gamma(z,r,I):return 10**(-.51*z*z*sqrt(I)/(1+r*sqrt(I)/305))
k=1.75e-5
def hac(I):
 h=gamma(1,900,I);ac=gamma(-1,450,I);kc=k/(h*ac)
 x=weak(kc,.1)[0]
 return [h,ac,kc,-log10(kc),x,-log10(x*h)]
def agbr(logb):
 K=5e-13*10**logb
 return [K,.1*sqrt(K)/(1+2*sqrt(K))]
def gas(c):return 7-asinh(c/2e-7)/log(10)
a=1.8e-10
cr=sqrt(1.2e-12/.005)
sg=sqrt(ba)
qg=brentq(lambda v:v*(.001+v)-ba,0,.1,xtol=1e-18)
pc=brentq(lambda v:v*(.1+2*v)**2-1.7e-5,0,1)
h=10**-2.87
kc=h*h/(.1-h)
sAg=sqrt(a/(gamma(1,250,.05)*gamma(1,300,.05)))
sCa=(3.9e-11/(4*gamma(2,600,.05)*gamma(1,350,.05)**2))**(1/3)
sCa0=(3.9e-11/4)**(1/3)
audit(4,{2:[2.22/110.978/.5,2*2.22/110.978/.5],6:[1362.2-560.77-744.53,exp(-56.9/RT)],7:[exp(i/RT) for i in [11.4,5.7]],8:Rgas*log(2)/(1/298.15-1/308.15),9:[ag,sqrt(ag),200*143.32*sqrt(1.77e-10),200*143.32*sqrt(ag)],10:55.67+RT*log(1e-11),11:1.2e-12/a**2,12:6.76e-4/k,13:7.1e-12/(1e-14/5.70e-10)**2,16:[sg,sg*233390],17:oh(6.5e-6),18:oh(7.1e-12),19:(.05/(107.87+126.90+3*15.999))**2,20:[(1.7e-5/4)**(1/3),(1.7e-5/4)**(1/3)*278.1,pc,pc*278.1],21:[[v*200*233.39,v*200*233.39/250*100] for v in [sg,qg]],23:.001*.002**2,24:.0005*.00005,25:[a/.10,cr,a/cr,100*a/cr/.10],26:[14+log10(2e-39/1e-6)/3,14+log10(4.8e-20/.01)/2],27:[.01*ba/3.2e-7,100*ba/3.2e-7],29:[14-3.2,10**-10.8],30:[10**-9.75,10**-4.25],31:10**(5-2),32:13.28/2,34:[gas(.025),gas(-.006)],35:gas(.0001),36:[gas(2e-7),gas(-5e-8)],38:weak(1.8e-4,.05),39:weak(2.95e-8,.02),40:[weak(7.08e-4,.005),weak(1.36e-3,.01)],41:[kc,-log10(kc)],42:base(2.29e-11,.1),43:base(5.89e-6,.01),44:weak(10**-9.99,.0001),45:[1e-14/j for j in (6.76e-4,6.17e-10,k)],46:[base(6.76e-4,.10)[0],weak(5.70e-10,.05)[1],base(6.17e-10,.010)[0]],47:weak(5.89e-6,.02)[1],48:weak(1e-5,.010)[1],50:alpha([2.21,2.29,2.36,2.03],.1),51:.01/(10**7.22*.98**2),52:[agbr(13.46),agbr(7.22),agbr(13.46)[1]/agbr(7.22)[1]],53:alpha([2.72,2.17,1.66,1.12,.67,.03],1.),55:[10**(6.351-8.3),10**(8.3-10.329)],56:10**(7-7.199),57:[10.329-9.244,10**(10.329-9.244)],58:10**(4.756-1.99),59:[(.03+9*.01)/2,(4*.02+.05+.01)/2,8*.025/2],63:[gamma(2,0,.1),gamma(2,600,.1),10**(-.51*4*(sqrt(.1)/(1+sqrt(.1))-.03))],64:[gamma(1,900,.05),-log10(.05*gamma(1,900,.05))],65:[sAg,sAg/sqrt(a)],66:[sCa,sCa0,100*(sCa/sCa0-1)],67:[hac(.1),hac(0),100*(hac(.1)[4]/hac(0)[4]-1)]},
{1:'Klasifikasi menurut model disosiasi di air.',2:'CaCl₂ anhidrat dengan disosiasi lengkap.',3:'Kekekalan F dan P untuk spesies yang disebut.',4:'Bedakan jumlah terlarut dan fraksi terion.',5:'Pangkat stoikiometri. Padatan murni dan air sebagai pelarut beraktivitas satu.','6-7':'ΔG° dan eksponensial dengan RT dalam kJ/mol.','8-9':'Van ’t Hoff pada ΔH° dianggap tetap. Hitung kehilangan sebagai mg.',10:'Gunakan ΔG = ΔG° + RT ln Q.','11-13':'Balik dan kalikan tetapan reaksi sesuai koefisien.',14:'Periksa pengaruh pada Q saat padatan ada.',15:'Katalis memengaruhi laju. Tetapan ditentukan oleh energi bebas.',16:'Sulfat 1 banding 1. Konversi mg/L.','17-18':'Ksp = 4s³, OH bebas dua kali s.',19:'Ubah g/L menjadi mol/L lalu kuadratkan.',20:'Selesaikan s(0,10 + 2s)² = Ksp. Urutan mol/L dan g/L untuk tiap medium.',21:'Hitung massa dan persen untuk tiap larutan pencuci.',22:'Pangkat berbeda pada persamaan kelarutan.','23-24':'Perhitungkan pengenceran dua kali.',25:'Ambang AgCl, kromat, sisa Cl dan persennya.',26:'Batas bawah sisa Fe 10⁻⁶ M, batas atas awal Cu(OH)₂.',27:'Gunakan sulfat bebas pada ambang SrSO₄.',28:'Kinetika nukleasi dapat membatasi.','29-32':'pH + pOH = pKw sesuai suhu.',33:'Kemiringan elektrode dan kesetimbangan bergantung suhu.','34-36':'Neraca muatan termasuk autoionisasi air.',37:'Efek perataan pelarut.','38-40 44':'Neraca muatan termasuk air. H, pH, persen, pH pendekatan dan galat persen.',41:'Hitung Ka dari H, neraca massa HA dan A⁻.','42-43':'Kb dari asam konjugat. pH dan persen terprotonasi.',45:'Kw dibagi Ka.','46-48':'Neraca muatan model satu tahap. Hitung pH.',49:'Bandingkan keasaman dan kebasaan ion penyusun.','50 53':'log β total lalu fraksi dari n = 0 sampai kompleks terakhir.',51:'Dua NH₃ terikat per Ag.',52:'K gabungan dan s setiap ligan kemudian rasio s. Model kompleks 1 banding 2.',54:'Efek statistik dan pengecualian kooperatif.',55:'Gunakan dua pKa pembatas untuk rasio.',56:'Rasio basa terhadap asam.',57:'Selisih pKa dan tetapan transfer proton.',58:'Tetapan dari beda pKa.',59:'Setengah jumlah konsentrasi kali kuadrat muatan. Abaikan hidrolisis dan pasangan ion.',60:'Potensial atmosfer ionik dan energi interaksi.',61:'Kontribusi elektrostatik jarak jauh lenyap jika muatan nol.',62:'Gunakan hasil kali aktivitas tetap pada kejenuhan.',63:'Bandingkan hukum pembatas, diperluas dan Davies.',64:'Koefisien aktivitas proton dan pH.',65:'Kelarutan terkoreksi dan rasio terhadap model ideal.',66:'Kelarutan terkoreksi, ideal dan kenaikan persen.',67:'γ H, γ asetat, Kc, pKc, konsentrasi H, pH. Bandingkan dengan ideal dan kenaikan persen.'})
