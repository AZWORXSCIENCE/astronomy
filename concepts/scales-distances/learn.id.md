# Skala dan Jarak Astronomi

*Catatan Pembelajaran Bahasa Indonesia — Selaras dengan `theory.md` Versi Kanonik Inggris `0.1.0` | Tingkat Validasi: `L0` | Lisensi: `NOASSERTION`.*

## 1. Notasi Ilmiah dan Satuan Panjang Astronomi

Astronomi mencakup rentang panjang lebih dari 25 orde besaran, mulai dari jejari planet (~10⁶ m) hingga jejari komoving alam semesta teramati (~4,4 × 10²⁶ m). Notasi ilmiah $a \times 10^n$ ($1 \le a < 10$) mencegah kesalahan pencatatan angka ekstrem. Meskipun meter (m) adalah satuan panjang dasar SI yang didefinisikan dari laju cahaya vakum eksak $c = 299.792.458\text{ m s}^{-1}$, astronom menggunakan tiga satuan panjang khusus yang semuanya harus dibedakan secara tegas dari satuan waktu.

**Satuan Astronomi (`au`)** ditetapkan secara eksak oleh **Resolusi B2 IAU 2012** sebesar **149.597.870.700 m** (≈ 1,496 × 10¹¹ m) dengan simbol huruf kecil `au`, sehingga tidak lagi bergantung pada ketidakpastian konstanta gravitasi $G$ maupun gangguan orbit Bumi. **Tahun Cahaya (`ly`)** didefinisikan IAU sebagai jarak yang ditempuh cahaya di ruang hampa dalam tepat satu **tahun Julian** (365,25 hari = 31.557.600 s):

$$1\,\mathrm{ly} = c \cdot t_{\mathrm{J}} = 9.460.730.472.580.800\,\mathrm{m} \approx 9,461 \times 10^{15}\,\mathrm{m} \approx 63.241,08\,\mathrm{au}$$

Walaupun mengandung kata "tahun", tahun cahaya adalah **satuan jarak (panjang)**, bukan satuan waktu. **Parsek (`pc`)** adalah satuan jarak pilihan astronom profesional; menurut **Resolusi B2 IAU 2015 (Catatan 4)**, 1 pc adalah jarak saat basis 1 au membentuk sudut 1 detik busur (`1″`) dalam konvensi sudut kecil:

$$1\,\mathrm{pc} = \frac{648.000}{\pi}\,\mathrm{au} \approx 206.264,806\,\mathrm{au} \approx 3,085677581 \times 10^{16}\,\mathrm{m} \approx 3,26156\,\mathrm{ly}$$

Untuk skala galaksi dan kosmologi dipakai kiloparsek (1 kpc = 10³ pc), megaparsek (1 Mpc = 10⁶ pc), dan gigaparsek (1 Gpc = 10⁹ pc).

## 2. Pengukuran Sudut, Ukuran Sudut, dan Paralaks Bintang

Satu lingkaran penuh bernilai 360° = 2π rad, dengan 1° = 60 menit busur (`60′`) dan 1′ = 60 detik busur (`60″`), sehingga 1 rad ≈ 206.264,806″. Benda berdiameter linear $D$ tegak lurus garis pandang pada jarak $d$ memiliki diameter sudut eksak:

$$\theta = 2\arctan\!\left(\frac{D}{2d}\right) \approx \frac{D}{d} \quad (\text{untuk } D \ll d)$$

Hampiran sudut kecil $\theta_{\mathrm{rad}} \approx D/d$ akurat di bawah 1% selama diameter sudut < 20°. Pada jarak 1 au, diameter sudut Matahari nominal adalah 1918,442″ (31,974′), hanya berselisih 7,21 × 10⁻⁶ relatif terhadap nilai hampiran 1918,455″.

**Paralaks bintang tahunan** ($p$) adalah setengah pergeseran sudut tampak bintang dekat terhadap latar bintang jauh selama enam bulan akibat revolusi Bumi. Dalam limit sudut kecil Euclidean berlaku $d_{\mathrm{pc}} = 1 / p_{\mathrm{arcsec}}$. Misi **Gaia** milik ESA mengukur paralaks Proxima Centauri pada Gaia DR3 sebesar 768,0665 ± 0,0499 mas (jarak 1,30197 ± 0,00008 pc = 4,2465 ± 0,0003 ly). Pada **2 Desember 2026**, ESA merilis **Gaia DR4** (data 66 bulan, >400 TB, 1,5 triliun pengamatan atas 2,8 miliar sumber) yang bahkan memetakan struktur 3D Awan Magellan Besar secara langsung.

## 3. Waktu Tempuh Cahaya, Magnitudo, dan Tangga Jarak Kosmik

Dalam ruang lokal statis, waktu tempuh cahaya memenuhi $t_{\mathrm{light}} = d / c$, sehingga cahaya Matahari memerlukan 499,005 s (8 menit 19 detik) untuk menempuh 1 au. Skala logaritmik **magnitudo Pogson** menyatakan kecerlangan: angka lebih kecil atau negatif berarti lebih terang, dan selisih 5 magnitudo tepat setara rasio fluks 100 kali:

$$\frac{F_1}{F_2} = 10^{-0,4(m_1 - m_2)}, \qquad m - M = 5\log_{10}\!\left(\frac{d_{\mathrm{pc}}}{10\,\mathrm{pc}}\right)$$

**Magnitudo semu** ($m$) adalah kecerlangan tampak dari Bumi, sedangkan **magnitudo absolut** ($M$) adalah magnitudo semu pada jarak standar 10 pc tanpa serapan debu. Resolusi B2 IAU 2015 menetapkan titik nol bolometrik eksak $L_\circ = 3,0128 \times 10^{28}\text{ W}$ ($M_{\mathrm{Bol}} = 0$) dan $f_\circ = 2,518021002\ldots \times 10^{-8}\text{ W m}^{-2}$ ($m_{\mathrm{Bol}} = 0$), menempatkan Matahari nominal pada $M_{\mathrm{Bol},\odot} \approx +4,74\text{ mag}$ dan $m_{\mathrm{Bol},\odot} \approx -26,832\text{ mag}$. Karena ketidakpastian paralaks membesar pada jarak jauh ($\sigma_d / d \approx \sigma_p / p$), astronom membangun **tangga jarak kosmik** secara berjenjang: radar Tata Surya, paralaks geometris dan megamaser, bintang variabel Cepheid serta TRGB/JAGB, hingga supernova Tipe Ia dan aliran Hubble.

## 4. Contoh Soal, Kesalahpahaman Umum, dan Keterbatasan

Sebagai **contoh observasi**, paralaks Gaia DR3 Proxima Centauri 0,7680665″ menghasilkan $d = 1 / 0,7680665 = 1,30197 \pm 0,00008\text{ pc}$ (4,2465 ± 0,0003 ly atau 4,0175 × 10¹⁶ m), dengan waktu tempuh cahaya 4,2465 tahun Julian. Sebagai **contoh sintetik edukatif**, bintang bebas-debu berjarak 100 pc dengan $m = 8,5\text{ mag}$ memiliki modulus jarak $5\log_{10}(100) - 5 = 5,0\text{ mag}$ sehingga $M = 8,5 - 5,0 = +3,5\text{ mag}$.

Kesalahpahaman paling umum adalah mengira tahun cahaya adalah satuan waktu (salah; itu satuan jarak) atau mengira magnitudo negatif berarti cahaya negatif (salah; skala logaritmik menetapkan angka lebih kecil/negatif untuk objek lebih terang). Metode sederhana ini terbatas apabila galat paralaks relatif $\sigma_p / p \gtrsim 0,1$ (memicu bias statistik), bila terdapat ekstingsi debu antarbintang $A_\lambda > 0$, atau pada jarak kosmologis ($z \gtrsim 0,1$) ketika ekspansi ruang memisahkan jarak komoving, luminositas, dan diameter sudut serta menggugurkan $t = d/c$ statis.
