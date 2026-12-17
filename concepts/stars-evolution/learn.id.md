# Sifat dan Evolusi Bintang

*Catatan Pembelajaran Bahasa Indonesia — Selaras dengan `theory.md` Versi Kanonik Inggris `0.1.0` | Tingkat Validasi: `L0` | Lisensi: `NOASSERTION`.*

## 1. Pembentukan Bintang, Protobintang, dan Kesetimbangan Hidrostatik

Bintang lahir dari keruntuhan gravitasi awan molekul dingin (10–30 K) saat massa gumpalan melampaui **massa Jeans**. Keruntuhan memanaskan inti menjadi **protobintang** (*protostar*). Begitu suhu inti melampaui ~10⁷ K (model inti Matahari 1,571 × 10⁷ K dan kerapatan 1,622 × 10⁵ kg m⁻³), **fusi nuklir hidrogen** berkelanjutan menyala (batas massa minimal 0,08 $M_\odot$; di bawahnya terbentuk katai cokelat). Bintang stabil mempertahankan **kesetimbangan hidrostatik**:

$$\frac{dP}{dr} = -\frac{G M(r)\,\rho(r)}{r^2}$$

Secara astrofisika konseptual, penggabungan empat proton menjadi satu inti helium-4 menyusutkan massa ~0,7% yang berubah menjadi energi radiasi ($E = \Delta m c^2$). Matahari nominal ($L_\odot^{\mathrm{N}} = 3,828 \times 10^{26}\text{ W}$) memancarkan setara massa pada laju $L/c^2 = 4,259 \times 10^9\text{ kg s}^{-1}$.

## 2. Radiasi Benda Hitam, Klasifikasi Spektrum, dan Diagram H–R

Hukum **Stefan–Boltzmann** dan **Pergeseran Wien** (dengan konstanta eksak CODATA 2022 $\sigma = 5,670374419\ldots \times 10^{-8}\text{ W m}^{-2}\text{ K}^{-4}$ dan $b = 2,897771955\ldots \times 10^{-3}\text{ m K}$) menghubungkan radius $R$, temperatur efektif $T_{\mathrm{eff}}$, luminositas $L$, dan panjang gelombang puncak $\lambda_{\max}$:

$$L = 4\pi R^2 \sigma T_{\mathrm{eff}}^4, \qquad \lambda_{\max} = \frac{b}{T}$$

Garis serapan fotosfer mengelompokkan bintang berdasarkan **penurunan temperatur permukaan** (bukan perbedaan komposisi kimia utama) ke dalam tujuh kelas spektrum **O** (≥30.000 K, biru), **B** (10.000–30.000 K), **A** (7.500–10.000 K), **F** (6.000–7.500 K), **G** (5.200–6.000 K; Matahari G2 V di 5772 K, puncak 502,0 nm), **K** (3.700–5.200 K), dan **M** (2.400–3.700 K, merah). Memetakan luminositas terhadap temperatur efektif terbalik menghasilkan **Diagram Hertzsprung–Russell (H–R)** yang dipetakan presisi oleh ESA Gaia: ~90% bintang berada pada pita **deret utama**, **raksasa merah** dan **maharaksasa** di kanan atas, serta **katai putih** di kiri bawah.

## 3. Evolusi Bintang Berdasarkan Massa Awal dan Sisa Kompak

**Massa awal** menentukan umur dan akhir hayat bintang. Karena luminositas deret utama naik tajam ($L \propto M^{3,5}$ secara empiris hampiran), umur deret utama mengikuti $\tau_{\mathrm{MS}} \approx 10\,\mathrm{Gyr}\,(M/M_\odot)^{-2,5}$ sehingga bintang 10 $M_\odot$ hanya bertahan ~32 juta tahun sedangkan bintang 0,5 $M_\odot$ bertahan >50 miliar tahun. Bintang bermassa ~0,08–8 $M_\odot$ berevolusi menjadi **raksasa merah**, melepaskan nebula planeter, dan berakhir sebagai **katai putih** karbon–oksigen dengan **batas Chandrasekhar** ~1,4 $M_\odot$. Bintang masif (≳ 8 $M_\odot$) menjadi **maharaksasa**, membentuk inti besi, meledak sebagai **supernova keruntuhan inti**, dan menyisakan **bintang neutron** (seperti pulsar masif PSR J0740+6620) atau **lubang hitam bermassa bintang** (jejari Schwarzschild $R_s = 2GM/c^2 \approx 2,953\,\mathrm{km}\,(M/M_\odot)$), sebagaimana dibuktikan oleh gelombang gravitasi LIGO/Virgo (GW150914) dan astrometri Gaia (Gaia BH3 bermassa 32,70 ± 0,82 $M_\odot$ serta 23 lubang hitam dorman baru di Gaia DR4).

## 4. Contoh Hitungan, Kesalahpahaman Umum, dan Keterbatasan Model

Untuk **Sirius A** ($R = 1,711\,R_\odot^{\mathrm{N}}$, $T_{\mathrm{eff}} = 9940\text{ K}$), hukum Stefan–Boltzmann menghasilkan $L = 25,75\,L_\odot^{\mathrm{N}}$ dan hukum Wien $\lambda_{\max} = 291,5\text{ nm}$; untuk arketipe sintetik, raksasa merah ($50\,R_\odot^{\mathrm{N}}$, 3500 K) memancarkan $338,0\,L_\odot^{\mathrm{N}}$ (puncak 827,9 nm), sedangkan katai putih ($0,01\,R_\odot^{\mathrm{N}}$, 25.000 K) memancarkan $0,0352\,L_\odot^{\mathrm{N}}$ (puncak 115,9 nm). Kesalahpahaman umum adalah mengira bintang merah lebih panas daripada bintang biru (padahal bintang biru jauh lebih panas). Bintang nyata menyimpang dari spektrum benda hitam ideal akibat garis serapan fotosfer, dan model evolusi bintang tunggal yang disederhanakan mengabaikan transfer massa bintang ganda, rotasi, medan magnet, dan metalisitas.
