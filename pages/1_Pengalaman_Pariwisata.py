import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Pengalaman Pariwisata", page_icon="🗺️", layout="wide")

WHATSAPP_NUMBER = "6281234567890"
WHATSAPP_MESSAGE = "Halo, saya ingin tanya itinerary wisata dan pengalaman trip Putra Minang Travel."
WA_LINK = f"https://wa.me/{WHATSAPP_NUMBER}?text={WHATSAPP_MESSAGE.replace(' ', '%20')}"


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


# Existing photos
img_hero = find_file(["hero.jpg", "assets/hero.jpg"])
img_trip_1 = find_file(["1.jpeg", "assets/1.jpeg", "3.jpeg", "assets/3.jpeg"])
img_trip_2 = find_file(["4.jpeg", "assets/4.jpeg", "2.jpeg", "assets/2.jpeg"])

# City images expected from local project. If not available, fallback to hero/trip images.
padang_img = find_file(["padang.jpg", "assets/padang.jpg", "images/padang.jpg", "hero.jpg", "assets/hero.jpg"])
bukittinggi_img = find_file(["bukittinggi.jpg", "assets/bukittinggi.jpg", "images/bukittinggi.jpg", "3.jpeg", "assets/3.jpeg", "hero.jpg"])
batusangkar_payakumbuh_img = find_file([
    "batusangkar_payakumbuh.jpg", "assets/batusangkar_payakumbuh.jpg", "images/batusangkar_payakumbuh.jpg",
    "2.jpeg", "assets/2.jpeg", "1.jpeg", "assets/1.jpeg"
])
harau_maninjau_pariaman_img = find_file([
    "harau_maninjau_pariaman.jpg", "assets/harau_maninjau_pariaman.jpg", "images/harau_maninjau_pariaman.jpg",
    "hero.jpg", "assets/hero.jpg"
])

st.markdown(
    """
    <style>
        [data-testid="stSidebar"] {display:none;}
        .stApp { background: linear-gradient(180deg, #f7f9fc 0%, #eef4fa 100%); }
        .block-container { max-width: 1180px; padding-top: 1rem; padding-bottom: 2.5rem; }
        .hero-card {
            background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%);
            border-radius: 30px; color: white; padding: 2.6rem 2rem; margin-bottom: 1.5rem;
            box-shadow: 0 24px 55px rgba(15,23,42,.16);
        }
        .hero-card h1 { font-size: 2.9rem; font-weight: 900; margin-bottom: .7rem; }
        .hero-card p { color: rgba(255,255,255,.92); font-size: 1.05rem; line-height: 1.8; }
        .card {
            background: rgba(255,255,255,.92); border: 1px solid #e2e8f0; border-radius: 26px;
            padding: 1.25rem; box-shadow: 0 18px 40px rgba(15,23,42,.06); height: 100%;
        }
        .section-title { font-size: 1.95rem; font-weight: 800; color: #0f172a; margin-top: .5rem; }
        .section-sub { color: #64748b; margin-bottom: 1rem; }
        .mini-card {
            background: linear-gradient(180deg, #ffffff 0%, #f8fbff 100%);
            border: 1px solid #e5edf6; border-radius: 24px; padding: 1rem 1rem 1.15rem 1rem;
            box-shadow: 0 18px 40px rgba(15,23,42,.05); height: 100%;
        }
        .mini-card h4 { margin-top: .65rem; margin-bottom: .35rem; color:#0f172a; }
        .badge {
            display:inline-block; padding: .25rem .7rem; border-radius: 999px;
            background:#eff6ff; color:#1d4ed8; font-size:.78rem; font-weight:700; margin-top:.35rem;
        }
        div[data-testid="stPageLink"] > a {
            display: block; text-align: center; background: #ffffff; color: #334155;
            border: 1px solid #cbd5e1; border-radius: 999px; padding: .62rem 1rem;
            font-weight: 600; text-decoration: none;
        }
        div[data-testid="stPageLink"] > a:hover { border-color:#1d4ed8; color:#1d4ed8; }
        .active-nav a {
            background: linear-gradient(135deg, #0f172a 0%, #1d4ed8 100%) !important;
            color: white !important; border-color: transparent !important;
            box-shadow: 0 10px 24px rgba(29,78,216,.25);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div style="position:sticky;top:.75rem;z-index:999;background:rgba(255,255,255,.85);backdrop-filter:blur(14px);border:1px solid rgba(226,232,240,.95);box-shadow:0 12px 35px rgba(15,23,42,.08);border-radius:22px;padding:.9rem 1.2rem;margin-bottom:1.3rem;"><div style="font-size:1.15rem;font-weight:800;color:#0f172a;text-align:center;margin-bottom:.6rem;letter-spacing:.6px;">Putra Minang Travel</div></div>', unsafe_allow_html=True)
nav1, nav2, nav3, nav4 = st.columns([1, 1.5, 1.35, 1])
with nav1:
    st.page_link("app.py", label="Home", use_container_width=True)
with nav2:
    st.markdown('<div class="active-nav">', unsafe_allow_html=True)
    st.page_link("pages/1_Pengalaman_Pariwisata.py", label="Pengalaman Pariwisata", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
with nav3:
    st.page_link("pages/2_Profil_Kendaraan_dan_Driver.py", label="Profil Kendaraan", use_container_width=True)
with nav4:
    st.page_link("pages/3_Contact.py", label="Contact", use_container_width=True)

st.markdown(
    """
    <div class="hero-card">
        <h1>Pengalaman Pariwisata</h1>
        <p>
            Halaman ini menampilkan pengalaman membawa tamu berkeliling Sumatera Barat dengan nuansa yang lebih premium,
            lebih visual, dan lebih meyakinkan bagi calon customer yang sedang mencari layanan perjalanan yang nyaman.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("<div class='section-title'>Jenis perjalanan yang dilayani</div>", unsafe_allow_html=True)
st.markdown("<div class='section-sub'>Cocok untuk tamu wisata, keluarga, kunjungan luar kota, hingga agenda custom route.</div>", unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="large")
with col1:
    st.markdown(
        """
        <div class="card">
            <h3>Trip Wisata Keluarga</h3>
            <p>Untuk tamu yang ingin menikmati Sumatera Barat dengan suasana santai, aman, dan nyaman. Rute dapat disesuaikan dengan kebutuhan keluarga dan tempo perjalanan.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if img_trip_1:
        st.image(str(img_trip_1), use_container_width=True)
with col2:
    st.markdown(
        """
        <div class="card">
            <h3>Custom Route & Tamu Luar Kota</h3>
            <p>Cocok untuk itinerary multi-destinasi, keperluan tamu bisnis, penjemputan tamu khusus, atau perjalanan yang membutuhkan pengaturan waktu lebih rapi.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if img_trip_2:
        st.image(str(img_trip_2), use_container_width=True)

st.markdown("<div class='section-title'>Area perjalanan favorit</div>", unsafe_allow_html=True)
st.markdown("<div class='section-sub'>Setiap area favorit dibuat terpisah agar tampil lebih hidup. Tinggal tambahkan file foto kota sesuai nama file yang sudah disiapkan di project Anda.</div>", unsafe_allow_html=True)

r1c1, r1c2 = st.columns(2, gap="large")
with r1c1:
    with st.container(border=False):
        st.markdown("<div class='mini-card'>", unsafe_allow_html=True)
        if padang_img:
            st.image(str(padang_img), use_container_width=True)
        st.markdown("<h4>Padang</h4><p>Kuliner, pusat kota, kawasan pantai, dan titik awal perjalanan yang paling sering dipilih tamu sebelum melanjutkan ke destinasi lain di Sumatera Barat.</p><span class='badge'>Kuliner & City Ride</span>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
with r1c2:
    with st.container(border=False):
        st.markdown("<div class='mini-card'>", unsafe_allow_html=True)
        if bukittinggi_img:
            st.image(str(bukittinggi_img), use_container_width=True)
        st.markdown("<h4>Bukittinggi</h4><p>Jam Gadang, suasana kota wisata yang sejuk, pusat oleh-oleh, dan salah satu destinasi favorit untuk tamu keluarga maupun rombongan dari luar kota.</p><span class='badge'>Iconic Destination</span>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

r2c1, r2c2 = st.columns(2, gap="large")
with r2c1:
    with st.container(border=False):
        st.markdown("<div class='mini-card'>", unsafe_allow_html=True)
        if batusangkar_payakumbuh_img:
            st.image(str(batusangkar_payakumbuh_img), use_container_width=True)
        st.markdown("<h4>Batusangkar & Payakumbuh</h4><p>Cocok untuk perjalanan budaya, wisata keluarga, kuliner khas, dan perjalanan santai dengan pemandangan alam serta nuansa Minangkabau yang kuat.</p><span class='badge'>Culture & Family Trip</span>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
with r2c2:
    with st.container(border=False):
        st.markdown("<div class='mini-card'>", unsafe_allow_html=True)
        if harau_maninjau_pariaman_img:
            st.image(str(harau_maninjau_pariaman_img), use_container_width=True)
        st.markdown("<h4>Harau, Maninjau, Pariaman</h4><p>Pemandangan alam yang kuat, spot foto yang berkesan, udara yang menyegarkan, dan jalur perjalanan yang sangat cocok untuk tamu yang ingin menikmati sisi terbaik Sumatera Barat.</p><span class='badge'>Nature Escape</span>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<div class='section-title'>Nilai layanan</div>", unsafe_allow_html=True)
v1, v2, v3 = st.columns(3)
with v1:
    st.success("Penjemputan dan pengantaran yang lebih tepat waktu")
with v2:
    st.success("Komunikasi jelas sebelum dan selama perjalanan")
with v3:
    st.success("Rute fleksibel mengikuti kebutuhan customer")

st.link_button("💬 Tanyakan Itinerary via WhatsApp", WA_LINK, use_container_width=True)
