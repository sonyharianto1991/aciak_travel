import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Profil Kendaraan dan Driver", page_icon="🚐", layout="wide")


def find_file(candidates: list[str]) -> Path | None:
    search_roots = [Path('.'), Path('assets'), Path('pages')]
    for name in candidates:
        p = Path(name)
        if p.exists():
            return p
        for root in search_roots:
            q = root / name
            if q.exists():
                return q
    return None


car1 = find_file(["1.jpeg", "assets/1.jpeg"])
car2 = find_file(["2.jpeg", "assets/2.jpeg"])
car3 = find_file(["3.jpeg", "assets/3.jpeg"])
car4 = find_file(["4.jpeg", "assets/4.jpeg"])
driver = find_file(["driver.jpeg", "assets/driver.jpeg"])

st.markdown(
    """
    <style>
        [data-testid="stSidebar"] {display:none;}
        header[data-testid="stHeader"] {background: rgba(0,0,0,0);}
        .stApp { background: linear-gradient(180deg, #f7f9fc 0%, #eef4fa 100%); }
        .block-container { max-width: 1180px; padding-top: .8rem; padding-bottom: 2.5rem; }
        .nav-shell {
            position: sticky; top: .75rem; z-index: 999; background: rgba(255,255,255,.84);
            backdrop-filter: blur(14px); border: 1px solid rgba(226,232,240,.9);
            box-shadow: 0 12px 35px rgba(15,23,42,.08); border-radius: 22px;
            padding: .9rem 1.2rem; margin-bottom: 1.2rem;
        }
        .brand { text-align:center; font-weight:800; font-size:1.16rem; color:#0f172a; margin-bottom:.7rem; }
        .hero {
            background: linear-gradient(135deg, #0f172a 0%, #1d4ed8 100%);
            border-radius: 30px; color: white; padding: 2.5rem 2rem; margin-bottom: 1.4rem;
            box-shadow: 0 24px 55px rgba(15,23,42,.15);
        }
        .hero h1 { font-size: 2.9rem; font-weight: 900; margin-bottom: .7rem; }
        .hero p { color: rgba(255,255,255,.92); line-height: 1.8; }
        .premium-card {
            background: linear-gradient(180deg, rgba(255,255,255,.98) 0%, rgba(248,250,252,.96) 100%);
            border: 1px solid rgba(226,232,240,.95); border-radius: 28px; padding: 1.5rem;
            box-shadow: 0 18px 44px rgba(15,23,42,.08); height: 100%;
        }
        .premium-card h3, .premium-card h4 { color:#0f172a; margin-top:0; }
        .premium-card p { color:#334155; line-height:1.9; }
        .section-title { font-size: 1.95rem; font-weight: 800; color: #0f172a; margin-top: .4rem; }
        .section-sub { color: #64748b; margin-bottom: 1rem; line-height:1.7; }
        .point-box {
            background: rgba(248,250,252,.95); border: 1px solid rgba(226,232,240,.95);
            border-radius: 20px; padding: 1rem 1.1rem; margin-top: .9rem;
        }
        .point-box ul { margin: .2rem 0 0 1rem; color:#334155; line-height:1.8; }
        .caption-card {
            background: rgba(255,255,255,.9); border: 1px solid #e2e8f0; border-radius: 22px;
            padding: .95rem 1rem; box-shadow: 0 12px 28px rgba(15,23,42,.05); margin-bottom: .9rem;
        }
        div[data-testid="stPageLink"] > a {
            width: 100%; text-align: center; border: 1px solid #d7deea; border-radius: 10px;
            padding: 0.38rem 0.65rem; background: rgba(255,255,255,0.75); color: #0f172a;
            font-weight: 600; text-decoration: none;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="nav-shell"><div class="brand">PUTRA MINANG TRAVEL</div></div>', unsafe_allow_html=True)
nav1, nav2, nav3, nav4 = st.columns([1, 1.6, 1.55, 1.05])
with nav1:
    st.page_link("app.py", label="Home", use_container_width=True)
with nav2:
    st.page_link("pages/1_Pengalaman_Pariwisata.py", label="Pengalaman Pariwisata", use_container_width=True)
with nav3:
    st.page_link("pages/2_Profil_Kendaraan_dan_Driver.py", label="Profil Kendaraan", use_container_width=True)
with nav4:
    st.page_link("pages/3_Contact.py", label="Contact", use_container_width=True)

st.markdown(
    """
    <div class="hero">
        <h1>Profil Kendaraan dan Driver</h1>
        <p>
            Halaman ini menampilkan galeri kendaraan utama dan profil driver secara lebih ringkas,
            rapi, dan meyakinkan agar calon customer bisa langsung melihat kualitas layanan yang
            nyaman, profesional, dan terpercaya.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    "<div class='section-sub'>Galeri kendaraan ditampilkan lebih dulu agar pengunjung langsung melihat unit yang digunakan, lalu dilanjutkan dengan profil driver yang berpengalaman untuk mendukung perjalanan wisata maupun perjalanan resmi.</div>",
    unsafe_allow_html=True,
)

st.markdown("<div class='section-title'>Galeri Kendaraan</div>", unsafe_allow_html=True)
st.markdown("<div class='section-sub'>Dokumentasi kendaraan yang digunakan untuk mendukung perjalanan wisata, penjemputan tamu, dan transportasi antar kota. </div>", unsafe_allow_html=True)
st.markdown("<div class='section-sub'>Kendaraan yang digunakan adalah Toyota Hiace keluaran terbaru dengan kondisi prima, selalu bersih, dan terawat secara berkala. Setiap kendaraan rutin diservis dan diperiksa untuk memastikan keamanan serta kenyamanan selama perjalanan. </div>", unsafe_allow_html=True)
st.markdown("<div class='section-sub'>Kami memastikan setiap perjalanan menggunakan kendaraan yang aman, nyaman, dan layak jalan, sehingga pelanggan dapat menikmati perjalanan tanpa khawatir, baik untuk wisata keluarga, perjalanan bisnis, maupun antar kota. </div>", unsafe_allow_html=True)
g1, g2 = st.columns(2, gap="large")
with g1:
    if car1:
        st.image(str(car1), use_container_width=True)
        st.markdown("<div class='caption-card'><strong>Tampilan samping kendaraan</strong><br>Kabin yang lega dan ideal untuk perjalanan wisata atau antar kota.</div>", unsafe_allow_html=True)
    if car3:
        st.image(str(car3), use_container_width=True)
        st.markdown("<div class='caption-card'><strong>Tampilan kendaraan saat operasional</strong><br>Memberikan kesan rapi, bersih, dan siap melayani customer.</div>", unsafe_allow_html=True)
with g2:
    if car4:
        st.image(str(car4), use_container_width=True)
        st.markdown("<div class='caption-card'><strong>Tampilan depan kendaraan</strong><br>Cocok untuk penjemputan tamu dan perjalanan resmi maupun wisata.</div>", unsafe_allow_html=True)
    if car2:
        st.image(str(car2), use_container_width=True)
        st.markdown("<div class='caption-card'><strong>Dokumentasi malam hari</strong><br>Menunjukkan kesiapan kendaraan untuk kebutuhan perjalanan dengan waktu yang fleksibel.</div>", unsafe_allow_html=True)

st.markdown("<div class='section-title'>Profil Driver</div>", unsafe_allow_html=True)
st.markdown("<div class='section-sub'>Driver berpengalaman menjadi salah satu kunci perjalanan yang aman, nyaman, dan terasa lebih tenang dari awal hingga akhir.</div>", unsafe_allow_html=True)

left, right = st.columns([1.05, 0.95], gap="large")
with left:
    st.markdown(
        """
        <div class='premium-card'>
            <h3>👨‍✈️ Driver Berpengalaman</h3>
            <p>
                Perjalanan Anda akan didampingi oleh driver yang telah memiliki pengalaman berpuluh tahun
                membawa kendaraan untuk berbagai kebutuhan perjalanan, baik di wilayah Sumatera Barat,
                lintas Sumatera, maupun perjalanan ke Pulau Jawa.
            </p>
            <p>
                Pengalaman panjang ini menjadi nilai penting karena driver memahami karakter jalan,
                kondisi lalu lintas, medan perjalanan, dan pilihan rute yang lebih efisien untuk menjaga
                kenyamanan, keamanan, dan ketepatan waktu selama perjalanan.
            </p>
            <p>
                Selain berpengalaman, driver juga mengedepankan sikap ramah, sopan, dan komunikatif,
                sehingga tamu merasa lebih nyaman selama perjalanan. Untuk perjalanan wisata, pengetahuan
                terhadap area dan destinasi juga membantu perjalanan terasa lebih terarah dan menyenangkan.
            </p>
            <div class='point-box'>
                <strong>Keunggulan driver:</strong>
                <ul>
                    <li>Pengalaman puluhan tahun di bidang transportasi dan perjalanan</li>
                    <li>Menguasai rute di Sumatera Barat, lintas Sumatera, hingga perjalanan ke Jawa</li>
                    <li>Mengutamakan keselamatan, kenyamanan, dan pelayanan yang baik</li>
                    <li>Ramah, profesional, dan siap membantu kebutuhan perjalanan tamu</li>
                </ul>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with right:
    if driver:
        st.image(str(driver), caption="Driver Berpengalaman", use_container_width=True)

st.markdown("<div class='section-title'>Konsultasi kendaraan & driver</div>", unsafe_allow_html=True)
st.write(
    "Untuk detail kapasitas, harga, kebutuhan bagasi, area penjemputan, dan kebutuhan khusus perjalanan, silakan lanjut ke halaman Contact agar penawaran yang diberikan lebih sesuai dengan kebutuhan customer."
)
st.page_link("pages/3_Contact.py", label="📩 Buka Halaman Contact", use_container_width=True)
