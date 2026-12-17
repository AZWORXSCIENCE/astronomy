# Gravitasi dan Gerak Orbit

*Catatan Pembelajaran Bahasa Indonesia — Selaras dengan `theory.md` Versi Kanonik Inggris `0.1.0` | Tingkat Validasi: `L0` | Lisensi: `NOASSERTION`.*

## 1. Hukum Gravitasi Universal Newton, Medan, dan Energi Potensial

Dua benda bermassa $m_1$ dan $m_2$ yang terpisah sejauh $r$ saling tarik-menarik melalui gaya sentral:

$$F = G\frac{m_1 m_2}{r^2}, \qquad U(r) = -\frac{G m_1 m_2}{r}$$

dengan konstanta gravitasi Newton CODATA 2022 $G = 6,67430(15) \times 10^{-11}\text{ m}^3\text{ kg}^{-1}\text{ s}^{-2}$ (ketidakpastian relatif $2,2 \times 10^{-5}$). Karena pelacakan wahana antariksa mengukur produk $\mu = GM$ jauh lebih teliti dibandingkan pengukuran laboratorium $G$ saja, astronomi modern menggunakan parameter massa nominal Resolusi B3 IAU 2015 seperti $(GM)_\odot^{\mathrm{N}} = 1,3271244 \times 10^{20}\text{ m}^3\text{ s}^{-2}$ dan $(GM)_{\mathrm{E}}^{\mathrm{N}} = 3,986004 \times 10^{14}\text{ m}^3\text{ s}^{-2}$. Medan gravitasi $\vec{g} = -(GM/r^2)\hat{r}$ memberi percepatan yang tidak bergantung pada massa benda uji sesuai Prinsip Ekuivalensi Lemah. Energi potensial gravitasi bernilai negatif karena acuan nol diambil pada jarak tak hingga.

## 2. Pusat Massa (Barisenter), Hukum Kepler, dan Kekekalan

Dalam sistem dua benda terisolasi, keduanya mengorbit titik pusat massa bersama (**barisenter**) dengan jarak $r_1 = r\,m_2 / (m_1 + m_2)$ dari benda pertama. Pada sistem Bumi–Bulan, barisenter terletak 4.670,8 km dari pusat Bumi (masih di dalam Bumi berjejari 6.371,0 km); sebaliknya, pada sistem Matahari–Jupiter, barisenter terletak 742.443 km dari pusat Matahari ($1,067\,R_\odot^{\mathrm{N}}$), tepat di **luar** permukaan Matahari. Goyangan bintang induk terhadap barisenter inilah dasar deteksi eksoplanet melalui kecepatan radial dan astrometri.

Kekekalan energi mekanik dan momentum sudut ($\vec{L} = \vec{r} \times \vec{p}$) menghasilkan tiga Hukum Kepler: (1) orbit terikat berbentuk elips dengan barisenter di salah satu fokus ($0 \le e < 1$); (2) torsi nol menjaga momentum sudut tetap sehingga luas sapuan per satuan waktu konstan (tercepat di periapsis, terlambat di apoapsis); dan (3) periode orbit memenuhi bentuk Newton Hukum III Kepler:

$$T^2 = \frac{4\pi^2}{G(m_1 + m_2)}\,a^3$$

Dari kekekalan energi diperoleh persamaan **vis-viva** $v^2 = G(m_1 + m_2)(2/r - 1/a)$. Pada orbit lingkaran ($r = a$, $m \ll M$) berlaku $v_c = \sqrt{GM/r}$, dan syarat $E = 0$ menetapkan **kecepatan lepas** vakum $v_{\mathrm{esc}} = \sqrt{2GM/r} = \sqrt{2}\,v_c$.

## 3. Gaya Pasang Surut dan Koreksi Relativitas Umum

Gradien medan gravitasi $1/r^2$ antara sisi dekat dan sisi jauh benda berjejari $R_{\mathrm{body}}$ memunculkan **gaya pasang surut** ($\propto GM R_{\mathrm{body}} / r^3$) yang menggerakkan pasang surut laut di Bumi serta menyebabkan Bulan menjauh 3,8 cm per tahun. Model dua-benda Newton mengabaikan gangguan banyak benda (*N-body*), kepepatan planet ($J_2$), gesekan atmosfer, tekanan radiasi, dan **Relativitas Umum (GR)** Einstein ($\epsilon = GM/(rc^2) < 10^{-5}$ di Tata Surya). Di dalam GR, kelengkungan ruang-waktu memicu presesi perihelion tambahan $\Delta\varpi_{\mathrm{GR}} = \frac{6\pi GM}{a c^2(1 - e^2)}$ sebesar 42,98″ per abad untuk Merkurius, pembelokan cahaya dan tundaan waktu radar, serta radiasi gelombang gravitasi pada biner kompak.

## 4. Contoh Hitungan, Kesalahpahaman Umum, dan Catatan Keselamatan

Untuk **orbit lingkaran ideal Bumi** pada 1 au dengan $(GM)_\odot^{\mathrm{N}}$, kecepatan lingkaran adalah 29,785 km s⁻¹, periode 365,2569 hari, dan kecepatan lepas dari Matahari di 1 au adalah 42,122 km s⁻¹; memasukkan eksentrisitas Bumi ($e = 0,01671022$) ke persamaan vis-viva memberi laju perihelion 30,287 km s⁻¹ dan aphelion 29,291 km s⁻¹, selaras dengan NASA Earth Fact Sheet (30,29 dan 29,29 km s⁻¹). Astronot di orbit Bumi rendah (ketinggian 400 km) melayang bukan karena gravitasi nol—gravitasi di sana masih ~89% nilai permukaan—melainkan karena jatuh bebas terus-menerus. **Catatan Keselamatan:** Persamaan dan kode Python ini adalah **model edukatif dua-benda ideal** dan **bukan** panduan navigasi wahana antariksa operasional.
