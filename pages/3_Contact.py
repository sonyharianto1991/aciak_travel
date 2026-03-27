import streamlit as st

st.set_page_config(page_title="Contact", page_icon="📩", layout="wide")

WHATSAPP_NUMBER = "6281234567890"
WHATSAPP_MESSAGE = "Halo, saya ingin tanya layanan Putra Minang Travel."
WA_LINK = f"https://wa.me/{WHATSAPP_NUMBER}?text={WHATSAPP_MESSAGE.replace(' ', '%20')}"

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
        .card {
            background: rgba(255,255,255,.94); border: 1px solid rgba(226,232,240,.95);
            border-radius: 24px; padding: 1.35rem; box-shadow: 0 16px 36px rgba(15,23,42,.06); height: 100%;
        }
        .section-title { font-size: 1.95rem; font-weight: 800; color: #0f172a; margin-top: .4rem; }
        .section-sub { color: #64748b; margin-bottom: 1rem; line-height:1.7; }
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
        <h1>Contact</h1>
        <p>
            Silakan hubungi Putra Minang Travel untuk tanya jadwal, ketersediaan kendaraan,
            area layanan, airport transfer, custom trip, maupun itinerary perjalanan sesuai kebutuhan Anda.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

c1, c2 = st.columns([1.05, 1], gap="large")
with c1:
    st.markdown(
        """
        <div class="card">
            <h3>Hubungi kami</h3>
            <p>
                Konsultasikan kebutuhan perjalanan Anda secara langsung melalui WhatsApp.
                Jelaskan rencana perjalanan, jumlah penumpang, area penjemputan, dan tujuan agar
                kami dapat memberikan respon yang lebih tepat dan penawaran yang sesuai.
            </p>
            <p>
                Halaman ini memang dipisahkan khusus agar menu Contact terasa lebih profesional
                dan struktur website tetap rapi seperti website travel komersial.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        """
        <div class="card">
            <h3>Informasi yang bisa Anda kirim</h3>
            <ul>
                <li>Tanggal perjalanan</li>
                <li>Jumlah penumpang</li>
                <li>Lokasi jemput dan tujuan</li>
                <li>Jenis kebutuhan: wisata, airport transfer, antar kota, atau custom route</li>
                <li>Durasi perjalanan dan kebutuhan tambahan</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.link_button("💬 Hubungi via WhatsApp", WA_LINK, use_container_width=True)
