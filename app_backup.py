import base64
from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="PUTRA MINANG TRAVEL",
    page_icon="🚐",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# =========================
# CONFIG
# =========================
WHATSAPP_NUMBER = "6281234567890"  # ganti nomor Anda
WHATSAPP_MESSAGE = "Halo, saya tertarik dengan layanan Aciak Travel Sumatera Barat. Mohon info paket dan ketersediaannya."
WA_LINK = f"https://wa.me/{WHATSAPP_NUMBER}?text={WHATSAPP_MESSAGE.replace(' ', '%20')}"

if "page" not in st.session_state:
    st.session_state.page = "Home"

# =========================
# HELPERS
# =========================
def find_file(candidates):
    roots = [Path("."), Path("assets"), Path("pages")]
    for name in candidates:
        p = Path(name)
        if p.exists():
            return p
        for root in roots:
            q = root / name
            if q.exists():
                return q
    return None

def img_to_base64(path):
    if path and path.exists():
        return base64.b64encode(path.read_bytes()).decode()
    return ""

hero_img = find_file(["hero.jpg", "assets/hero.jpg"])
driver_img = find_file(["driver.jpeg", "assets/driver.jpeg"])
car_imgs = [
    find_file(["1.jpeg", "assets/1.jpeg"]),
    find_file(["2.jpeg", "assets/2.jpeg"]),
    find_file(["3.jpeg", "assets/3.jpeg"]),
    find_file(["4.jpeg", "assets/4.jpeg"]),
]

auto_bg = img_to_base64(hero_img)

# =========================
# CSS
# =========================
st.markdown(
    f"""
    <style>
        [data-testid="stSidebar"] {{display:none;}}
        header[data-testid="stHeader"] {{background: rgba(0,0,0,0);}}

        .stApp {{
            background: linear-gradient(180deg, #f6f7fb 0%, #eef3f9 100%);
        }}

        .block-container {{
            max-width: 1220px;
            padding-top: 0.8rem;
            padding-bottom: 3rem;
        }}

        .nav-wrap {{
            position: sticky;
            top: 0.75rem;
            z-index: 999;
            background: rgba(255,255,255,0.82);
            backdrop-filter: blur(14px);
            border: 1px solid rgba(226,232,240,0.9);
            box-shadow: 0 12px 35px rgba(15,23,42,0.08);
            border-radius: 22px;
            padding: 0.9rem 1.2rem;
            margin-bottom: 1.3rem;
        }}

        .brand {{
            font-size: 1.15rem;
            font-weight: 800;
            color: #0f172a;
            text-align: center;
            margin-bottom: 0.6rem;
        }}

        .hero {{
            min-height: 640px;
            border-radius: 34px;
            overflow: hidden;
            display: flex;
            align-items: center;
            background:
              linear-gradient(90deg, rgba(3,7,18,0.76) 0%, rgba(3,7,18,0.55) 38%, rgba(3,7,18,0.18) 72%, rgba(3,7,18,0.10) 100%),
              url("data:image/jpeg;base64,{auto_bg}");
            background-size: cover;
            background-position: center center;
            box-shadow: 0 28px 70px rgba(2, 8, 23, 0.18);
            padding: 4rem 3rem;
            margin-bottom: 1.8rem;
        }}

        .hero-panel {{
            max-width: 680px;
            color: white;
        }}

        .eyebrow {{
            display: inline-block;
            padding: .45rem .9rem;
            border-radius: 999px;
            font-size: .84rem;
            font-weight: 600;
            background: rgba(255,255,255,.12);
            border: 1px solid rgba(255,255,255,.18);
            margin-bottom: 1rem;
        }}

        .hero-title {{
            font-size: 4rem;
            line-height: 1.03;
            font-weight: 900;
            margin-bottom: 1rem;
            letter-spacing: -1.3px;
        }}

        .hero-text {{
            font-size: 1.08rem;
            line-height: 1.8;
            color: rgba(255,255,255,0.94);
            max-width: 580px;
            margin-bottom: 1.4rem;
        }}

        .section-title {{
            font-size: 2rem;
            font-weight: 800;
            color: #0f172a;
            margin-top: 0.3rem;
            margin-bottom: 0.4rem;
        }}

        .section-sub {{
            color: #64748b;
            margin-bottom: 1.2rem;
        }}

        .card {{
            background: rgba(255,255,255,0.92);
            border: 1px solid rgba(226,232,240,0.95);
            border-radius: 24px;
            padding: 1.25rem;
            box-shadow: 0 16px 36px rgba(15,23,42,0.06);
            height: 100%;
        }}

        .cta-box {{
            margin-top: 2rem;
            background: linear-gradient(135deg, #0f172a 0%, #1d4ed8 100%);
            color: white;
            border-radius: 30px;
            padding: 2rem;
            box-shadow: 0 22px 55px rgba(29, 78, 216, 0.24);
        }}

        @media (max-width: 900px) {{
            .hero {{
                padding: 2rem 1.4rem;
                min-height: 540px;
            }}
            .hero-title {{
                font-size: 2.6rem;
            }}
        }}
    </style>
    """,
    unsafe_allow_html=True,
)

# =========================
# TOP NAVIGATION
# =========================
st.markdown('<div class="nav-wrap"><div class="brand">Aciak Travel Sumatera Barat</div></div>', unsafe_allow_html=True)

nav1, nav2, nav3, nav4 = st.columns([1, 1.4, 1.4, 1])

with nav1:
    if st.button("Home", use_container_width=True):
        st.session_state.page = "Home"

with nav2:
    if st.button("Pengalaman Pariwisata", use_container_width=True):
        st.session_state.page = "Pengalaman Pariwisata"

with nav3:
    if st.button("Profil Kendaraan", use_container_width=True):
        st.session_state.page = "Profil Kendaraan"

with nav4:
    if st.button("Contact", use_container_width=True):
        st.session_state.page = "Contact"

st.markdown("<div style='height: 10px'></div>", unsafe_allow_html=True)

# =========================
# ROUTING
# =========================
page = st.session_state.page

if page == "Home":
    st.markdown(
        """
        <div class="hero">
            <div class="hero-panel">
                <div class="eyebrow">Explore Sumatera Barat in Comfort</div>
                <div class="hero-title">Perjalanan premium yang nyaman, hangat, dan lebih personal.</div>
                <div class="hero-text">
                    Temani perjalanan Anda menjelajahi Sumatera Barat dengan layanan travel yang fokus pada
                    kenyamanan tamu, fleksibilitas itinerary, ketepatan waktu, dan pengalaman lokal yang lebih berkesan.
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<div class='section-title'>Kenapa memilih Aciak Travel</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-sub'>Layanan travel yang terasa lebih personal, cocok untuk wisata, keluarga, dan tamu luar kota.</div>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("<div class='card'><h4>🚐 Private Trip</h4><p>Perjalanan keluarga atau rombongan kecil dengan ritme yang lebih santai dan nyaman.</p></div>", unsafe_allow_html=True)
    with c2:
        st.markdown("<div class='card'><h4>🗺️ Flexible Route</h4><p>Rute bisa disesuaikan dengan kebutuhan perjalanan, city tour, airport transfer, atau lintas kota.</p></div>", unsafe_allow_html=True)
    with c3:
        st.markdown("<div class='card'><h4>🤝 Personal Service</h4><p>Komunikasi lebih mudah, pelayanan hangat, dan perjalanan terasa lebih tenang.</p></div>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="cta-box">
            <h3>Siap booking atau tanya itinerary?</h3>
            <p>Hubungi langsung via WhatsApp untuk cek ketersediaan, rute, dan kebutuhan perjalanan Anda.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.link_button("📲 Chat Sekarang", WA_LINK, use_container_width=True)

elif page == "Pengalaman Pariwisata":
    st.markdown("<div class='section-title'>Pengalaman Pariwisata</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-sub'>Perjalanan wisata keluarga, city tour, dan custom trip di berbagai area Sumatera Barat.</div>", unsafe_allow_html=True)

    a, b = st.columns(2)
    with a:
        st.markdown("<div class='card'><h4>Trip Wisata Keluarga</h4><p>Cocok untuk perjalanan santai bersama keluarga dengan itinerary yang fleksibel dan tempo yang nyaman.</p></div>", unsafe_allow_html=True)
    with b:
        st.markdown("<div class='card'><h4>Area Layanan</h4><p>Padang, Bukittinggi, Batusangkar, Payakumbuh, Lembah Harau, Danau Maninjau, Pariaman, dan Bandara Internasional Minangkabau.</p></div>", unsafe_allow_html=True)

    if hero_img:
        st.image(str(hero_img), use_container_width=True)

elif page == "Profil Kendaraan":
    st.markdown("<div class='section-title'>Profil Kendaraan dan Driver</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-sub'>Kendaraan nyaman dan siap mendukung perjalanan wisata maupun kebutuhan transportasi tamu.</div>", unsafe_allow_html=True)

    x, y = st.columns([1.1, 1], gap="large")
    with x:
        st.markdown(
            """
            <div class='card'>
                <h4>Informasi Kendaraan</h4>
                <p>Hiace/van yang nyaman untuk perjalanan wisata, airport transfer, dan perjalanan antar kota.</p>
                <p><strong>Kelebihan:</strong> kabin lega, nyaman untuk rombongan kecil, cocok untuk perjalanan jauh.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with y:
        if driver_img:
            st.image(str(driver_img), caption="Driver", use_container_width=True)

    cols = st.columns(2)
    idx = 0
    for img in car_imgs:
        if img:
            with cols[idx % 2]:
                st.image(str(img), use_container_width=True)
            idx += 1

elif page == "Contact":
    st.markdown("<div class='section-title'>Contact</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-sub'>Silakan hubungi untuk tanya jadwal, ketersediaan kendaraan, atau rencana itinerary.</div>", unsafe_allow_html=True)
    st.link_button("💬 Hubungi via WhatsApp", WA_LINK, use_container_width=True)