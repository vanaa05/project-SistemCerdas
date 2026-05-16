import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="RasaJogja – SPK Restoran Terbaik",
    page_icon="🍜",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────────────────
# GLOBAL CSS
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background-color: #F5F5F5;
}

#MainMenu {visibility: hidden;}
header {visibility: hidden;}
footer {visibility: hidden;}
.block-container { padding-top: 1.5rem; padding-bottom: 2rem; max-width: 1400px; }

/* ── SIDEBAR ── */
[data-testid="stSidebar"] {
    background-color: #111111 !important;
    border-right: 1px solid #2A2A2A;
}
[data-testid="stSidebar"] * { color: #CCCCCC !important; }
[data-testid="stSidebar"] .stButton>button {
    background: transparent !important;
    border: none !important;
    text-align: left !important;
    width: 100% !important;
    padding: 10px 16px !important;
    border-radius: 8px !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    color: #888 !important;
    transition: all 0.15s !important;
}
[data-testid="stSidebar"] .stButton>button:hover {
    background: rgba(255,107,53,0.12) !important;
    color: #FF6B35 !important;
}
[data-testid="stSidebar"] .stButton>button:focus:not(:active) {
    border-color: transparent !important;
    box-shadow: none !important;
}

/* ── GLOBAL BUTTONS ── */
.stButton>button {
    background: #FF6B35 !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    padding: 10px 24px !important;
    transition: all 0.2s !important;
    box-shadow: 0 4px 12px rgba(255,107,53,0.25) !important;
}
.stButton>button:hover {
    background: #E85A28 !important;
    transform: translateY(-1px) !important;
}

/* ── TABS ── */
.stTabs [data-baseweb="tab-list"] {
    gap: 4px;
    background: #F0F0F0;
    padding: 4px;
    border-radius: 10px;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px;
    font-size: 13px;
    font-weight: 600;
    color: #666;
    padding: 8px 16px;
}
.stTabs [aria-selected="true"] {
    background: white !important;
    color: #FF6B35 !important;
    box-shadow: 0 2px 6px rgba(0,0,0,0.08);
}

/* ── METRIC CARDS ── */
.metric-card {
    background: white;
    border-radius: 14px;
    padding: 20px 24px;
    border: 1px solid #ECECEC;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    display: flex;
    align-items: center;
    gap: 16px;
    height: 100%;
}
.metric-icon {
    width: 52px; height: 52px;
    border-radius: 14px;
    background: #FFF0E8;
    display: flex; align-items: center; justify-content: center;
    font-size: 26px;
    flex-shrink: 0;
}
.metric-info h3 { font-size: 26px; font-weight: 800; color: #111; margin: 0; }
.metric-info p  { font-size: 12px; color: #888; margin: 0; font-weight: 500; }

/* ── SECTION HEADERS ── */
.section-title { font-size: 22px; font-weight: 800; color: #111; margin-bottom: 4px; }
.section-sub   { font-size: 13px; color: #777; margin-bottom: 20px; }

/* ── RESTO CARDS ── */
.resto-card {
    background: white;
    border-radius: 14px;
    overflow: hidden;
    border: 1px solid #ECECEC;
    box-shadow: 0 2px 10px rgba(0,0,0,0.04);
    transition: transform 0.2s, box-shadow 0.2s;
    height: 100%;
    display: flex;
    flex-direction: column;
}
.resto-card:hover { transform: translateY(-3px); box-shadow: 0 8px 24px rgba(0,0,0,0.09); }
.resto-img {
    height: 155px;
    background-size: cover;
    background-position: center;
    position: relative;
}
.rank-badge {
    position: absolute; top: 10px; right: 10px;
    background: rgba(255,255,255,0.92);
    color: #FF6B35;
    font-weight: 800; font-size: 13px;
    padding: 3px 10px; border-radius: 20px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.12);
}
.card-body { padding: 14px 16px; flex: 1; display: flex; flex-direction: column; }
.card-title { font-size: 15px; font-weight: 700; color: #111; margin: 0 0 3px; }
.cat-badge {
    display: inline-block;
    background: #FFF0E8; color: #FF6B35;
    border-radius: 6px; padding: 3px 8px;
    font-size: 11px; font-weight: 600; margin-bottom: 10px;
}
.card-footer {
    margin-top: auto; padding-top: 10px;
    border-top: 1px dashed #EEEEEE;
    display: flex; justify-content: space-between; align-items: center;
}
.score-val { font-size: 17px; font-weight: 800; color: #111; }
.score-lbl { font-size: 10px; color: #999; }
.prog-wrap { width: 100%; background: #F2F2F2; border-radius: 4px; height: 5px; margin-top: 8px; overflow: hidden; }
.prog-bar  { height: 100%; background: linear-gradient(90deg,#FF6B35,#F7931E); border-radius: 4px; }

/* ── HERO ── */
.hero-wrap {
    border-radius: 18px; overflow: hidden; margin-bottom: 24px;
    background-image: url('https://images.unsplash.com/photo-1584810359583-96fc3448beaa?auto=format&fit=crop&w=1920&q=80');
    background-size: cover; background-position: center;
    padding: 56px 44px; position: relative;
}
.hero-overlay {
    position: absolute; inset: 0;
    background: linear-gradient(105deg,rgba(10,10,10,0.96) 0%,rgba(10,10,10,0.72) 55%,rgba(10,10,10,0.08) 100%);
}
.hero-content { position: relative; z-index: 2; max-width: 560px; }
.hero-title { font-size: 46px; font-weight: 800; color: white; line-height: 1.1; margin-bottom: 14px; }
.hero-title span { color: #FF6B35; }
.hero-sub { font-size: 15px; color: #CCC; line-height: 1.6; margin-bottom: 0; }

/* ── HIGHLIGHT ── */
.highlight-card {
    background: linear-gradient(135deg,#FF6B35 0%,#F7931E 100%);
    border-radius: 16px; padding: 24px 28px; color: white;
    display: flex; align-items: center; gap: 22px; margin: 20px 0;
}
.hl-img { width: 110px; height: 110px; border-radius: 12px; object-fit: cover; border: 3px solid rgba(255,255,255,0.25); }

/* ── AHP TABLE ── */
.ahp-table { border-collapse: collapse; width: 100%; font-size: 13px; }
.ahp-table th { background: #FF6B35; color: white; padding: 10px 12px; text-align: center; }
.ahp-table td { padding: 9px 12px; border-bottom: 1px solid #F0F0F0; text-align: center; color: #333; }
.ahp-table tr:hover td { background: #FFF8F5; }

/* ── SAATY LEGEND ── */
.saaty-box {
    background: #FFF8F5;
    border: 1px solid #FFD8C9;
    border-radius: 12px;
    padding: 20px;
}

/* ── DETAIL CARD ── */
.detail-box {
    background: white;
    border-radius: 14px;
    border: 1px solid #ECECEC;
    overflow: hidden;
    box-shadow: 0 2px 10px rgba(0,0,0,0.05);
}
.detail-info-row {
    display: flex; align-items: center; gap: 10px;
    padding: 10px 0; border-bottom: 1px solid #F5F5F5;
    font-size: 14px; color: #444;
}

/* ── WHITE CARD ── */
.white-card {
    background: white;
    border-radius: 14px;
    padding: 24px;
    border: 1px solid #ECECEC;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    margin-bottom: 16px;
}

/* ── KONSISTENSI RESULT ── */
.cons-card {
    border-radius: 14px;
    padding: 28px 20px;
    text-align: center;
    border: 2px solid;
}

/* ── PAIRWISE SLIDER ROW ── */
.slider-row {
    display: flex; align-items: center;
    padding: 8px 0; border-bottom: 1px solid #F5F5F5;
}

/* ── MAP SIDEBAR CARD ── */
.map-resto-card {
    background: white;
    border-left: 4px solid #FF6B35;
    border-radius: 6px;
    padding: 12px 14px;
    margin-bottom: 10px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.05);
}

/* ── DATAFRAME ── */
[data-testid="stDataFrame"] table { font-size: 13px; }
[data-testid="stDataFrame"] th { background: #FF6B35 !important; color: white !important; }

/* ── SELECTBOX & INPUT ── */
[data-testid="stSelectbox"] > div, [data-testid="stTextInput"] > div > div {
    border-radius: 8px !important;
    border-color: #E0E0E0 !important;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# MOCK IMAGES
# ─────────────────────────────────────────────────────────────────────────────
MOCK_IMAGES = [
    "https://images.unsplash.com/photo-1555939594-58d7cb561ad1?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1504674900247-0877df9cc836?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1552566626-52f8b828add9?auto=format&fit=crop&w=800&q=80",
]

def get_img(name):
    return MOCK_IMAGES[len(name) % len(MOCK_IMAGES)]

# ─────────────────────────────────────────────────────────────────────────────
# DATA
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, "places_to_eat_in_the_jogja_region.csv")

    if not os.path.exists(csv_path):
        data = {
            "nama_restoran": [
                "Gudeg Yu Djum","Kopi Klotok","Sate Klathak Pak Pong",
                "Lesehan Terapung Batur","Angkringan Kopi Joss","Oseng Mercon Bu Narti",
                "Kopi Ampirono Pak","Sate Ratu","Restoran Bale Raos","Warung Bu Ageng",
                "Depot Bu Rudy","Ayam Goreng Mbah Jowo","Mie Ayam Pak Gareng","Gudeg Pawon",
                "Warung Soto Lamongan","Nasi Gudeg Bu Lies","Bakmi Jawa Pak Rebo",
                "Soto Bathok Mbah Katro","Warung Semesta","Angkringan Tugu",
            ],
            "kategori": [
                "Tradisional","Kopi & Minuman","Tradisional","Seafood","Kopi & Minuman","Tradisional",
                "Kopi & Minuman","Tradisional","Fine Dining","Tradisional",
                "Tradisional","Tradisional","Mie & Bakso","Tradisional",
                "Tradisional","Tradisional","Tradisional","Tradisional","Western","Kopi & Minuman",
            ],
            "lokasi_str": [
                "1.2 km","12 km","8 km","25 km","0.5 km","1.5 km",
                "3 km","5 km","2 km","4 km",
                "6 km","7 km","2.5 km","1.8 km",
                "3.5 km","1.0 km","9 km","14 km","4.5 km","0.3 km",
            ],
            "harga": [
                35000,20000,45000,80000,10000,30000,
                15000,60000,150000,25000,
                20000,30000,15000,35000,
                12000,30000,25000,18000,75000,10000,
            ],
            "rating": [
                4.6,4.4,4.5,4.3,4.2,4.5,
                4.1,4.4,4.7,4.3,
                4.0,4.2,4.1,4.6,
                4.0,4.3,4.2,4.1,4.4,4.3,
            ],
            "suasana": [
                "Santai","Santai","Santai","Formal","Santai","Santai",
                "Santai","Santai","Formal","Santai",
                "Santai","Santai","Santai","Santai",
                "Santai","Santai","Santai","Santai","Santai","Santai",
            ],
            "diskon": ["Tidak"]*20,
            "variasi": [
                "Gudeg, Krecek","Kopi, Pisang Goreng","Sate, Tengkleng","Gurame, Nila","Kopi, Sate usus","Oseng Mercon",
                "Kopi, Jajanan","Sate Klathak","Nasi Rijsttafel","Nasi Campur",
                "Nasi Campur","Ayam Goreng","Mie Ayam, Bakso","Gudeg Basah",
                "Soto Lamongan","Gudeg, Sambel","Bakmi Kuah, Goreng","Soto Bathok","Steak, Pasta","Kopi, Gorengan",
            ],
            "layanan_pasangan": ["Ya"]*20,
            "entertainment": [1,2,1,3,4,1,2,1,3,1,1,1,1,1,1,1,2,1,3,2],
            "keramaian": [3,3,3,2,3,3,3,2,2,3,3,3,3,3,3,3,2,2,2,3],
            "sajian": ["Piring"]*20,
            "tipe_menu": [
                "A la carte","Prasmanan","A la carte","Paket","A la carte","A la carte",
                "A la carte","A la carte","Paket","Prasmanan",
                "A la carte","A la carte","A la carte","A la carte",
                "A la carte","Prasmanan","A la carte","A la carte","A la carte","A la carte",
            ],
        }
        df = pd.DataFrame(data)
    else:
        df = pd.read_csv(csv_path)
        df.columns = [
            "nama_restoran","kategori","lokasi_str","harga",
            "rating","suasana","diskon","variasi",
            "layanan_pasangan","entertainment","keramaian","sajian","tipe_menu"
        ]

    df["lokasi"] = df["lokasi_str"].str.extract(r"([\d.]+)").astype(float).fillna(5.0)
    df["score_rasa"]       = df["rating"] / 5.0
    df["score_harga"]      = 1 - (df["harga"] - df["harga"].min()) / (df["harga"].max() - df["harga"].min() + 1e-9)
    df["score_lokasi"]     = 1 - (df["lokasi"] - df["lokasi"].min()) / (df["lokasi"].max() - df["lokasi"].min() + 1e-9)
    df["score_suasana"]    = (df["suasana"] == "Santai").astype(float) * 0.5 + 0.5
    df["score_layanan"]    = df["entertainment"] / 4.0
    df["score_kebersihan"] = df["keramaian"] / 3.0
    df["img_url"]          = df["nama_restoran"].apply(get_img)
    return df

df = load_data()

# ─────────────────────────────────────────────────────────────────────────────
# AHP
# ─────────────────────────────────────────────────────────────────────────────
CRITERIA = ["Rasa","Harga","Lokasi","Suasana","Layanan","Kebersihan"]
RI_VALUES = {1:0.00,2:0.00,3:0.58,4:0.90,5:1.12,6:1.24,7:1.32,8:1.41,9:1.45,10:1.49}

def compute_ahp(matrix: np.ndarray):
    n = matrix.shape[0]
    col_sums = matrix.sum(axis=0)
    norm = matrix / col_sums
    weights = norm.mean(axis=1)
    weighted_sum = matrix @ weights
    lambda_vec = weighted_sum / weights
    lambda_max = lambda_vec.mean()
    ci = (lambda_max - n) / (n - 1)
    ri = RI_VALUES.get(n, 1.49)
    cr = ci / ri if ri > 0 else 0
    return weights, lambda_max, ci, cr

def score_restaurants(df, weights):
    cols = ["score_rasa","score_harga","score_lokasi","score_suasana","score_layanan","score_kebersihan"]
    return df[cols].values @ np.array(weights)

# ─────────────────────────────────────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────────────────────────────────────
DEFAULT_MATRIX = np.array([
    [1,   5,   3,   5,   5,   5],
    [1/5, 1,   1/3, 3,   3,   3],
    [1/3, 3,   1,   3,   3,   3],
    [1/5, 1/3, 1/3, 1,   1,   3],
    [1/5, 1/3, 1/3, 1,   1,   3],
    [1/5, 1/3, 1/3, 1/3, 1/3, 1],
], dtype=float)

if "page" not in st.session_state: st.session_state.page = "Beranda"
if "pairwise_matrix" not in st.session_state:
    st.session_state.pairwise_matrix = DEFAULT_MATRIX.copy()
if "weights" not in st.session_state:
    w, lm, ci, cr = compute_ahp(st.session_state.pairwise_matrix)
    st.session_state.weights = w
    st.session_state.lambda_max = lm
    st.session_state.ci = ci
    st.session_state.cr = cr
if "filter_kategori" not in st.session_state: st.session_state.filter_kategori = "Semua Kategori"
if "filter_rating"   not in st.session_state: st.session_state.filter_rating   = "Semua Rating"
if "filter_suasana"  not in st.session_state: st.session_state.filter_suasana  = "Semua Tipe"

# ─────────────────────────────────────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────────────────────────────────────
def rupiah(val): return f"Rp {int(val):,}".replace(",",".")

def get_ranked_df():
    rd = df.copy()
    rd["skor_ahp"] = score_restaurants(rd, st.session_state.weights)
    rd = rd.sort_values("skor_ahp", ascending=False).reset_index(drop=True)
    rd["rank"] = rd.index + 1
    return rd

def nav(p):
    st.session_state.page = p
    st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding:20px 16px 12px;">
        <div style="display:flex;align-items:center;gap:12px;">
            <div style="background:#FF6B35;color:white;width:42px;height:42px;border-radius:12px;
                        display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:900;">R</div>
            <div>
                <div style="font-size:19px;font-weight:800;color:#FFF;line-height:1.2;">RasaJogja</div>
                <div style="font-size:11px;color:#666;">SPK Pemilihan Restoran</div>
            </div>
        </div>
    </div>
    <div style="padding:0 16px;margin:8px 0 16px;"><hr style="border-color:#2A2A2A;margin:0;"></div>
    """, unsafe_allow_html=True)

    PAGES = {
        "Beranda":          "🏠",
        "Dataset":          "📊",
        "Input Bobot AHP":  "⚙️",
        "Proses AHP":       "🔢",
        "Hasil Ranking":    "🏆",
        "Hasil Rekomendasi":"💡",
        "Detail Restoran":  "🍽️",
        "Peta Kuliner":     "🗺️",
        "Tentang Metode":   "📖",
    }

    for p, icon in PAGES.items():
        active = st.session_state.page == p
        if active:
            st.markdown(f"""
            <div style="background:rgba(255,107,53,0.15);border-left:3px solid #FF6B35;
                        border-radius:0 8px 8px 0;padding:10px 16px;margin-bottom:2px;
                        color:#FF6B35;font-size:13px;font-weight:600;">
                {icon}&nbsp;&nbsp;{p}
            </div>""", unsafe_allow_html=True)
        else:
            if st.button(f"{icon}  {p}", key=f"nav_{p}"):
                nav(p)

    st.markdown("""
    <div style="position:absolute;bottom:20px;left:0;right:0;text-align:center;font-size:11px;color:#444;">
        Jogja Istimewa ✦ Rasa Tak Terlupa
    </div>
    """, unsafe_allow_html=True)

page = st.session_state.page

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 1 – BERANDA
# ─────────────────────────────────────────────────────────────────────────────
if page == "Beranda":
    # Hero
    st.markdown("""
    <div class="hero-wrap">
        <div class="hero-overlay"></div>
        <div class="hero-content">
            <h1 class="hero-title">Temukan<br><span>Restoran Terbaik</span><br>di Yogyakarta</h1>
            <p class="hero-sub">Sistem Pendukung Keputusan pemilihan restoran terbaik menggunakan
            metode AHP (Analytical Hierarchy Process).</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Search bar
    s1, s2, _ = st.columns([5, 1, 2])
    with s1:
        st.text_input("", placeholder="🔍  Cari restoran, makanan, atau kategori...",
                      label_visibility="collapsed", key="search_home")
    with s2:
        if st.button("Cari", use_container_width=True):
            nav("Hasil Rekomendasi")

    st.markdown("<br>", unsafe_allow_html=True)

    # Metric cards
    m1, m2, m3, m4 = st.columns(4)
    for col, icon, val, lbl in [
        (m1,"🍴", str(len(df)),         "Total Restoran"),
        (m2,"⭐", f"{df['rating'].mean():.2f}", "Rata-rata Rating"),
        (m3,"📍", "6",                  "Kriteria Evaluasi"),
        (m4,"💬", "125K+",              "Penilaian"),
    ]:
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">{icon}</div>
                <div class="metric-info"><h3>{val}</h3><p>{lbl}</p></div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    left, right = st.columns([1, 1.3], gap="large")

    with left:
        st.markdown("""
        <div class="white-card">
            <div class="section-title">📊 Apa itu Metode AHP?</div>
            <p style="color:#555;line-height:1.7;font-size:14px;text-align:justify;margin:12px 0 20px;">
            <strong>AHP (Analytical Hierarchy Process)</strong> adalah metode pengambilan keputusan
            multikriteria yang membantu menentukan pilihan terbaik secara sistematis berdasarkan preferensi.
            </p>
            <div style="display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:8px;margin-bottom:20px;">
        """, unsafe_allow_html=True)
        f1,f2,f3,f4 = st.columns(4)
        for col,ic,lbl in [(f1,"🏗️","Terstruktur"),(f2,"⚖️","Transparan"),(f3,"📊","Data-driven"),(f4,"🎯","Akurat")]:
            with col:
                st.markdown(f"""<div style="text-align:center;">
                    <div style="font-size:22px;color:#FF6B35;">{ic}</div>
                    <div style="font-size:11px;font-weight:600;color:#444;margin-top:4px;">{lbl}</div>
                </div>""", unsafe_allow_html=True)
        st.markdown("</div></div>", unsafe_allow_html=True)

        if st.button("📖  Pelajari Metode", key="learn_btn"):
            nav("Tentang Metode")

    with right:
        hdr1, hdr2 = st.columns([3,1])
        with hdr1: st.markdown('<div class="section-title">🏆 Rekomendasi Teratas</div>', unsafe_allow_html=True)
        with hdr2:
            st.markdown("<div style='margin-top:6px;'>", unsafe_allow_html=True)
            if st.button("Lihat Semua ➔", key="see_all"):
                nav("Hasil Rekomendasi")
            st.markdown("</div>", unsafe_allow_html=True)

        ranked = get_ranked_df().head(3)
        c1, c2, c3 = st.columns(3)
        for col, (_, row) in zip([c1,c2,c3], ranked.iterrows()):
            with col:
                st.markdown(f"""
                <div class="resto-card">
                    <div class="resto-img" style="background-image:url('{row['img_url']}');height:120px;">
                        <div class="rank-badge">#{int(row['rank'])}</div>
                    </div>
                    <div class="card-body" style="padding:10px 12px;">
                        <div class="card-title" style="font-size:13px;">{row['nama_restoran'][:18]}</div>
                        <div style="font-size:11px;color:#999;margin-bottom:6px;">{row['kategori']}</div>
                        <div style="display:flex;justify-content:space-between;align-items:center;font-size:11px;">
                            <span style="color:#F5A623;font-weight:700;">⭐ {row['rating']}</span>
                            <span style="font-weight:800;font-size:13px;color:#FF6B35;">{row['skor_ahp']:.3f}</span>
                        </div>
                    </div>
                </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 2 – DATASET
# ─────────────────────────────────────────────────────────────────────────────
elif page == "Dataset":
    st.markdown('<div class="section-title">Dataset Restoran di Yogyakarta</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Eksplorasi data mentah yang digunakan untuk perhitungan sistem rekomendasi.</div>', unsafe_allow_html=True)

    # Filter bar
    st.markdown('<div class="white-card" style="padding:14px 20px;margin-bottom:18px;">', unsafe_allow_html=True)
    c1,c2,c3,c4,c5 = st.columns([3,2,2,2,1])
    with c1: search = st.text_input("", placeholder="🔍 Cari nama restoran...", label_visibility="collapsed", key="ds_search")
    with c2:
        kat_opts = ["Semua Kategori"] + sorted(df["kategori"].unique().tolist())
        st.session_state.filter_kategori = st.selectbox("Kategori", kat_opts, label_visibility="collapsed", key="ds_kat")
    with c3:
        rat_opts = ["Semua Rating","4.0-5.0","3.0-4.0","0.0-3.0"]
        st.session_state.filter_rating = st.selectbox("Rating", rat_opts, label_visibility="collapsed", key="ds_rat")
    with c4:
        sua_opts = ["Semua Tipe","Santai","Formal"]
        st.session_state.filter_suasana = st.selectbox("Suasana", sua_opts, label_visibility="collapsed", key="ds_sua")
    with c5:
        if st.button("Reset", use_container_width=True, key="reset_filter"):
            st.session_state.filter_kategori = "Semua Kategori"
            st.session_state.filter_rating   = "Semua Rating"
            st.session_state.filter_suasana  = "Semua Tipe"
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    filtered = df.copy()
    if st.session_state.filter_kategori != "Semua Kategori":
        filtered = filtered[filtered["kategori"] == st.session_state.filter_kategori]
    if st.session_state.filter_rating != "Semua Rating":
        lo,hi = map(float, st.session_state.filter_rating.split("-"))
        filtered = filtered[(filtered["rating"]>=lo)&(filtered["rating"]<hi)]
    if st.session_state.filter_suasana != "Semua Tipe":
        filtered = filtered[filtered["suasana"] == st.session_state.filter_suasana]
    if search:
        filtered = filtered[filtered["nama_restoran"].str.contains(search, case=False)]

    # Summary metrics
    mc1,mc2,mc3,mc4 = st.columns(4)
    for col,lbl,val in [
        (mc1,"Total Restoran",   str(len(filtered))),
        (mc2,"Total Penilaian",  "125K+"),
        (mc3,"Rata-rata Rating", f"{filtered['rating'].mean():.2f}" if len(filtered)>0 else "-"),
        (mc4,"Kriteria Evaluasi","6"),
    ]:
        with col:
            st.markdown(f"""
            <div style="background:white;border-radius:12px;padding:16px 20px;border:1px solid #ECECEC;
                        box-shadow:0 2px 6px rgba(0,0,0,0.04);">
                <div style="font-size:11px;color:#888;font-weight:600;text-transform:uppercase;letter-spacing:.5px;">{lbl}</div>
                <div style="font-size:26px;font-weight:800;color:#FF6B35;margin-top:4px;">{val}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("**Preview Data**")

    show = filtered[["nama_restoran","kategori","rating","harga","lokasi_str","suasana","keramaian"]].copy()
    show.columns = ["Nama Restoran","Kategori","Rating","Harga","Lokasi","Suasana","Kebersihan (Proxy)"]
    st.dataframe(show, use_container_width=True, height=240)

    st.markdown("<br>", unsafe_allow_html=True)
    ch1,ch2,ch3 = st.columns(3)

    with ch1:
        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.markdown("**Distribusi Tipe Restoran**")
        fig = px.pie(filtered, names="kategori", color_discrete_sequence=px.colors.sequential.Oranges_r)
        fig.update_layout(margin=dict(t=10,b=10,l=10,r=10), height=230, showlegend=True,
                          legend=dict(font=dict(size=11)))
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with ch2:
        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.markdown("**Top 5 Kategori**")
        top_cat = filtered["kategori"].value_counts().head(5).reset_index()
        top_cat.columns = ["kategori","count"]
        fig2 = px.bar(top_cat, x="count", y="kategori", orientation='h',
                      color_discrete_sequence=["#FF6B35"])
        fig2.update_layout(margin=dict(t=10,b=10,l=10,r=10), height=230,
                           xaxis_title="", yaxis_title="")
        st.plotly_chart(fig2, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with ch3:
        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.markdown("**Distribusi Rating**")
        fig3 = px.histogram(filtered, x="rating", nbins=6, color_discrete_sequence=["#FF6B35"])
        fig3.update_layout(margin=dict(t=10,b=10,l=10,r=10), height=230,
                           xaxis_title="Rating", yaxis_title="Jumlah")
        st.plotly_chart(fig3, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown(f"<div style='text-align:right;font-size:12px;color:#AAA;'>Update terakhir: 28 Mei 2024</div>",
                unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 3 – INPUT BOBOT AHP
# ─────────────────────────────────────────────────────────────────────────────
elif page == "Input Bobot AHP":
    st.markdown('<div class="section-title">Input Perbandingan Berpasangan (Pairwise Comparison)</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Berikan penilaian tingkat kepentingan antar kriteria menggunakan skala 1-9 Saaty.</div>', unsafe_allow_html=True)

    col_main, col_side = st.columns([3.2, 1], gap="large")

    with col_side:
        st.markdown("""
        <div class="saaty-box">
            <div style="font-size:14px;font-weight:700;color:#FF6B35;margin-bottom:12px;
                        border-bottom:1px solid #FFD8C9;padding-bottom:8px;">
                Skala Saaty (1-9)
            </div>
            <table style="width:100%;font-size:12px;border-collapse:collapse;">
                <tr><td style="padding:5px 0;font-weight:700;color:#FF6B35;width:28px;">1</td>
                    <td style="color:#555;">Sama penting</td></tr>
                <tr><td style="padding:5px 0;font-weight:700;color:#FF6B35;">3</td>
                    <td style="color:#555;">Sedikit lebih penting</td></tr>
                <tr><td style="padding:5px 0;font-weight:700;color:#FF6B35;">5</td>
                    <td style="color:#555;">Lebih penting</td></tr>
                <tr><td style="padding:5px 0;font-weight:700;color:#FF6B35;">7</td>
                    <td style="color:#555;">Sangat lebih penting</td></tr>
                <tr><td style="padding:5px 0;font-weight:700;color:#FF6B35;">9</td>
                    <td style="color:#555;">Mutlak lebih penting</td></tr>
            </table>
            <div style="background:#FF6B35;color:white;border-radius:8px;padding:8px 10px;
                        font-size:11px;text-align:center;margin-top:14px;">
                <strong>2, 4, 6, 8</strong> = Nilai antara
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col_main:
        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.markdown("**Perbandingan Antar Kriteria**")

        n = len(CRITERIA)
        matrix = st.session_state.pairwise_matrix.copy()
        AHP_OPTIONS = [1/9,1/8,1/7,1/6,1/5,1/4,1/3,1/2,1,2,3,4,5,6,7,8,9]

        # Table header
        st.markdown("""
        <div style="display:grid;grid-template-columns:2fr 3fr 2fr;gap:8px;
                    padding:8px 4px;border-bottom:2px solid #F0F0F0;
                    font-size:12px;font-weight:700;color:#888;text-transform:uppercase;
                    letter-spacing:.5px;margin-bottom:4px;">
            <div>Kriteria A</div><div style="text-align:center;">Skala (1-9)</div><div style="text-align:right;">Kriteria B</div>
        </div>
        """, unsafe_allow_html=True)

        for i in range(n):
            for j in range(i+1, n):
                c1, c2, c3 = st.columns([2,3,2])
                with c1:
                    st.markdown(f"<div style='padding-top:12px;font-weight:600;font-size:13px;color:#111;'>{CRITERIA[i]}</div>",
                                unsafe_allow_html=True)
                with c2:
                    closest = min(AHP_OPTIONS, key=lambda x: abs(x - matrix[i][j]))
                    val = st.select_slider("",options=AHP_OPTIONS,value=closest,
                                          key=f"pw_{i}_{j}",label_visibility="collapsed")
                    matrix[i][j] = val
                    matrix[j][i] = 1.0 / val
                with c3:
                    st.markdown(f"<div style='padding-top:12px;font-weight:600;font-size:13px;color:#888;text-align:right;'>{CRITERIA[j]}</div>",
                                unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🔢  Hitung AHP", use_container_width=False, key="calc_ahp"):
            st.session_state.pairwise_matrix = matrix
            w, lm, ci, cr = compute_ahp(matrix)
            st.session_state.weights = w
            st.session_state.lambda_max = lm
            st.session_state.ci = ci
            st.session_state.cr = cr
            st.success("✅ Bobot berhasil diperbarui! Lihat hasilnya di halaman **Proses AHP**.")

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 4 – PROSES AHP
# ─────────────────────────────────────────────────────────────────────────────
elif page == "Proses AHP":
    st.markdown('<div class="section-title">Proses Perhitungan AHP</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Detail perhitungan matriks dan konsistensi.</div>', unsafe_allow_html=True)

    matrix  = st.session_state.pairwise_matrix
    weights = st.session_state.weights
    cr      = st.session_state.cr

    t1,t2,t3,t4 = st.tabs(["1. Matriks Perbandingan","2. Normalisasi Matriks","3. Bobot Prioritas","4. Konsistensi"])

    with t1:
        st.markdown("<br>", unsafe_allow_html=True)
        # Keterangan kriteria
        keterangan = {
            "Rasa": "Kualitas rasa makanan dan minuman",
            "Harga": "Harga: Keterjangkauan dan nilai untuk uang",
            "Lokasi": "Lokasi: Kemudahan akses dan kedekatan lokasi",
            "Suasana": "Suasana: Kenyamanan dan ambiens tempat",
            "Layanan": "Layanan: Kualitas pelayanan staf",
            "Kebersihan": "Kebersihan lingkungan dan fasilitas",
        }
        k1,k2 = st.columns([1,1])
        with k1:
            st.markdown("**Matriks Perbandingan Berpasangan**")
            mdf = pd.DataFrame(matrix, index=CRITERIA, columns=CRITERIA)
            st.dataframe(mdf.style.format("{:.3f}").background_gradient(cmap="Oranges"), use_container_width=True)
        with k2:
            st.markdown("**Keterangan Kriteria**")
            for k,v in keterangan.items():
                st.markdown(f"""
                <div style="display:flex;gap:10px;padding:8px 0;border-bottom:1px solid #F5F5F5;font-size:13px;">
                    <span style="font-weight:700;color:#FF6B35;min-width:90px;">{k}</span>
                    <span style="color:#555;">{v}</span>
                </div>""", unsafe_allow_html=True)

    with t2:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("**Matriks Normalisasi**")
        col_sums = matrix.sum(axis=0)
        norm = matrix / col_sums
        ndf = pd.DataFrame(norm, index=CRITERIA, columns=CRITERIA)
        st.dataframe(ndf.style.format("{:.4f}").background_gradient(cmap="Oranges"), use_container_width=True)

    with t3:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("**Bobot Prioritas (Eigenvector)**")
        wdf = pd.DataFrame({"Kriteria": CRITERIA, "Bobot": weights})
        fig = px.bar(wdf, x="Bobot", y="Kriteria", orientation='h',
                     color="Bobot", color_continuous_scale="Oranges",
                     text=wdf["Bobot"].map(lambda x: f"{x:.4f}"))
        fig.update_traces(textposition="outside")
        fig.update_layout(height=380, margin=dict(l=0,r=50,t=10,b=0),
                          coloraxis_showscale=False, xaxis_title="Bobot", yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)

        # Weight table
        wdf2 = wdf.copy()
        wdf2["Bobot %"] = (wdf2["Bobot"]*100).map(lambda x: f"{x:.2f}%")
        st.dataframe(wdf2[["Kriteria","Bobot","Bobot %"]].style.format({"Bobot":"{:.4f}"}),
                     use_container_width=True, hide_index=True)

    with t4:
        st.markdown("<br>", unsafe_allow_html=True)
        c1, c2 = st.columns([2,1])
        with c1:
            st.markdown("**Parameter Konsistensi**")
            df_cons = pd.DataFrame({
                "Parameter": ["Lambda Max (λ)","Consistency Index (CI)","Consistency Ratio (CR)"],
                "Nilai": [f"{st.session_state.lambda_max:.4f}",
                          f"{st.session_state.ci:.4f}",
                          f"{st.session_state.cr:.4f}"],
                "Keterangan": ["Nilai eigen maksimum","CI = (λ-n)/(n-1)","CR = CI/RI | Harus < 0.1"]
            })
            st.dataframe(df_cons, hide_index=True, use_container_width=True)

            st.markdown("<br>**Tabel Random Index (RI)**", unsafe_allow_html=True)
            ri_df = pd.DataFrame({"n": list(RI_VALUES.keys()), "RI": list(RI_VALUES.values())})
            st.dataframe(ri_df.T.style.format("{:.2f}"), use_container_width=True)

        with c2:
            is_ok = cr < 0.1
            bg   = "#E8F5E9" if is_ok else "#FFEBEE"
            tc   = "#2E7D32" if is_ok else "#C62828"
            icon = "✅"      if is_ok else "⚠️"
            msg  = "Konsisten" if is_ok else "Tidak Konsisten"
            st.markdown(f"""
            <div style="background:{bg};border:2px solid {tc};border-radius:14px;
                        padding:36px 20px;text-align:center;margin-top:4px;">
                <div style="font-size:52px;margin-bottom:12px;">{icon}</div>
                <div style="font-size:22px;font-weight:800;color:{tc};">{msg}</div>
                <div style="font-size:28px;font-weight:800;color:{tc};margin-top:6px;">
                    CR = {cr:.4f}
                </div>
                <div style="font-size:12px;color:#666;margin-top:10px;">Syarat AHP: CR &lt; 0.1</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🏆  Lihat Detail Proses Ranking ➔", key="go_rank"):
            nav("Hasil Ranking")

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 5 – HASIL RANKING
# ─────────────────────────────────────────────────────────────────────────────
elif page == "Hasil Ranking":
    st.markdown('<div class="section-title">Hasil Ranking Restoran</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Ranking berdasarkan perhitungan matriks AHP Anda.</div>', unsafe_allow_html=True)

    ranked = get_ranked_df()

    # Download button
    hd1,hd2 = st.columns([5,1])
    with hd2:
        csv = ranked[["rank","nama_restoran","kategori","skor_ahp","rating","harga"]].to_csv(index=False)
        st.download_button("📥 Unduh Ranking (CSV)", csv, "ranking_restoran.csv", "text/csv",
                           use_container_width=True)

    # Top 1 highlight
    best = ranked.iloc[0]
    st.markdown(f"""
    <div class="highlight-card">
        <img src="{best['img_url']}" class="hl-img" alt="{best['nama_restoran']}">
        <div style="flex:1;">
            <div style="font-size:12px;font-weight:700;letter-spacing:1px;opacity:0.85;margin-bottom:4px;">
                🏆 REKOMENDASI TERBAIK
            </div>
            <h2 style="margin:0 0 8px;font-size:30px;font-weight:800;">{best['nama_restoran']}</h2>
            <div style="display:flex;gap:16px;font-size:14px;opacity:0.9;flex-wrap:wrap;">
                <span>🏷️ {best['kategori']}</span>
                <span>⭐ {best['rating']}</span>
                <span>💰 {rupiah(best['harga'])}</span>
                <span>📍 {best['lokasi_str']}</span>
            </div>
        </div>
        <div style="text-align:center;background:rgba(0,0,0,0.2);padding:20px 24px;border-radius:12px;">
            <div style="font-size:11px;font-weight:600;letter-spacing:1px;opacity:0.8;">SKOR AHP</div>
            <div style="font-size:40px;font-weight:900;line-height:1.1;">{best['skor_ahp']:.4f}</div>
            <div style="font-size:12px;opacity:0.8;">Peringkat #1</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Full ranking table
    st.markdown("**Tabel Ranking Lengkap**")
    score_cols = ["score_rasa","score_harga","score_lokasi","score_suasana","score_layanan","score_kebersihan"]
    show = ranked[["rank","nama_restoran","skor_ahp","rating","harga","lokasi","suasana","layanan_pasangan"] + score_cols].copy()
    show.columns = ["Ranking","Restoran","Skor AHP","Rating","Harga","Lokasi (km)","Suasana","Pasangan",
                    "Rasa","Harga_s","Lokasi_s","Suasana_s","Layanan_s","Kebersihan_s"]
    st.dataframe(
        show.style.format({"Skor AHP":"{:.4f}","Harga":"{:,.0f}","Rasa":"{:.2f}",
                           "Harga_s":"{:.2f}","Lokasi_s":"{:.2f}","Suasana_s":"{:.2f}",
                           "Layanan_s":"{:.2f}","Kebersihan_s":"{:.2f}"})
             .background_gradient(subset=["Skor AHP"], cmap="Oranges"),
        use_container_width=True, height=480
    )

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 6 – HASIL REKOMENDASI
# ─────────────────────────────────────────────────────────────────────────────
elif page == "Hasil Rekomendasi":
    st.markdown('<div class="section-title">Rekomendasi Restoran</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Daftar rekomendasi restoran terbaik di Yogyakarta berdasarkan AHP.</div>', unsafe_allow_html=True)

    f1,f2,f3 = st.columns([2,2,3])
    with f1:
        kat_opts = ["Semua Kategori"] + sorted(df["kategori"].unique().tolist())
        sel_kat = st.selectbox("Kategori", kat_opts, label_visibility="collapsed", key="rec_kat")
    with f2:
        sel_rat = st.selectbox("Rating Minimal", ["Semua Rating","4.5+","4.0+","3.5+"],
                               label_visibility="collapsed", key="rec_rat")
    with f3:
        search = st.text_input("", placeholder="🔍 Cari restoran...", label_visibility="collapsed", key="rec_search")

    ranked = get_ranked_df()
    if sel_kat != "Semua Kategori": ranked = ranked[ranked["kategori"] == sel_kat]
    if sel_rat != "Semua Rating":
        min_r = float(sel_rat.rstrip("+"))
        ranked = ranked[ranked["rating"] >= min_r]
    if search:
        ranked = ranked[ranked["nama_restoran"].str.contains(search, case=False)]

    max_score = get_ranked_df()["skor_ahp"].max()
    top = ranked.head(12)

    if len(top) == 0:
        st.info("Tidak ada restoran yang sesuai filter.")
    else:
        for i in range(0, len(top), 4):
            cols = st.columns(4)
            for j, (_, row) in enumerate(top.iloc[i:i+4].iterrows()):
                pct = (row["skor_ahp"] / max_score) * 100
                with cols[j]:
                    st.markdown(f"""
                    <div class="resto-card">
                        <div class="resto-img" style="background-image:url('{row['img_url']}');">
                            <div class="rank-badge">#{int(row['rank'])}</div>
                        </div>
                        <div class="card-body">
                            <div class="card-title">{row['nama_restoran'][:26]}</div>
                            <div><span class="cat-badge">{row['kategori']}</span></div>
                            <div style="font-size:12px;color:#666;margin-bottom:8px;">
                                ⭐ {row['rating']} &nbsp;•&nbsp; {rupiah(row['harga'])}
                            </div>
                            <div class="card-footer">
                                <div>
                                    <div class="score-lbl">Rating AHP</div>
                                    <div class="score-val">{row['skor_ahp']:.4f}</div>
                                </div>
                                <div style="font-size:11px;color:#999;">{row['lokasi_str']}</div>
                            </div>
                            <div class="prog-wrap">
                                <div class="prog-bar" style="width:{pct:.1f}%;"></div>
                            </div>
                        </div>
                    </div>""", unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)

    # Pagination hint
    total = len(ranked)
    pages_total = (total // 12) + (1 if total % 12 else 0)
    st.markdown(f"<div style='text-align:center;font-size:13px;color:#AAA;'>Menampilkan 12 dari {total} restoran</div>",
                unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 7 – DETAIL RESTORAN
# ─────────────────────────────────────────────────────────────────────────────
elif page == "Detail Restoran":
    ranked = get_ranked_df()

    bc1,_ = st.columns([1,4])
    with bc1:
        if st.button("← Kembali", key="back_detail"):
            nav("Hasil Rekomendasi")

    st.markdown("<br>", unsafe_allow_html=True)
    sel = st.selectbox("Pilih Restoran:", ranked["nama_restoran"].tolist(),
                       label_visibility="collapsed", key="detail_sel")
    row = ranked[ranked["nama_restoran"]==sel].iloc[0]

    st.markdown("<br>", unsafe_allow_html=True)
    left, right = st.columns([1, 1.6], gap="large")

    with left:
        st.markdown(f"""
        <div class="detail-box">
            <div style="height:240px;background-image:url('{row['img_url']}');
                        background-size:cover;background-position:center;"></div>
            <div style="padding:22px 24px;">
                <span class="cat-badge">{row['kategori']}</span>
                <h2 style="margin:6px 0 16px;font-size:22px;font-weight:800;">{row['nama_restoran']}</h2>
                <div class="detail-info-row">⭐ <span style="color:#F5A623;font-weight:700;">{row['rating']}</span>
                    &nbsp;<span style="color:#AAA;font-size:12px;">(2.150 ulasan)</span></div>
                <div class="detail-info-row">📍 <span>Jl. Wiljilan No. 167, Yogyakarta</span></div>
                <div class="detail-info-row">💰 <span>{rupiah(row['harga'])} / porsi</span></div>
                <div class="detail-info-row">🌿 <span>Suasana {row['suasana']}</span></div>
                <div class="detail-info-row">🕐 <span>06.00 – 20.00</span></div>
                <div class="detail-info-row">🍽️ <span>{row['sajian']} – {row['tipe_menu']}</span></div>
                <hr style="border-color:#F0F0F0;margin:16px 0;">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                    <div>
                        <div style="font-size:11px;color:#999;font-weight:600;">PERINGKAT</div>
                        <div style="font-size:28px;font-weight:800;color:#FF6B35;">#{int(row['rank'])}</div>
                    </div>
                    <div style="text-align:right;">
                        <div style="font-size:11px;color:#999;font-weight:600;">SKOR AHP</div>
                        <div style="font-size:28px;font-weight:800;color:#111;">{row['skor_ahp']:.4f}</div>
                        <div style="font-size:11px;color:#888;">(Peringkat #{int(row['rank'])})</div>
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Facilities section
        st.markdown("""
        <div class="white-card" style="margin-top:16px;">
            <div style="font-weight:700;margin-bottom:12px;">Fasilitas</div>
            <div style="display:flex;gap:16px;flex-wrap:wrap;">
                <span style="font-size:13px;color:#555;">🅿️ Parkir</span>
                <span style="font-size:13px;color:#555;">🕌 Mushola</span>
                <span style="font-size:13px;color:#555;">📶 Wi-Fi</span>
                <span style="font-size:13px;color:#555;">♿ Akses</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("🗺️  Lihat di Peta", key="view_map"):
            nav("Peta Kuliner")

    with right:
        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.markdown("**Profil Penilaian (Radar Chart)**")
        scores = [row["score_rasa"],row["score_harga"],row["score_lokasi"],
                  row["score_suasana"],row["score_layanan"],row["score_kebersihan"]]
        fig = go.Figure(data=go.Scatterpolar(
            r=scores, theta=CRITERIA, fill="toself",
            fillcolor="rgba(255,107,53,0.25)",
            line=dict(color="#FF6B35", width=2.5),
            marker=dict(size=6, color="#FF6B35")
        ))
        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0,1],
                                       tickfont=dict(size=10))),
            showlegend=False, height=310, margin=dict(t=20,b=20,l=30,r=30)
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.markdown("**Kontribusi Kriteria terhadap Skor Akhir**")
        kontrib = [w*s for w,s in zip(st.session_state.weights, scores)]
        df_k = pd.DataFrame({"Kriteria": CRITERIA, "Kontribusi": kontrib})
        fig2 = px.bar(df_k, x="Kriteria", y="Kontribusi",
                      color_discrete_sequence=["#FF6B35"],
                      text=df_k["Kontribusi"].map(lambda x: f"{x:.4f}"))
        fig2.update_traces(textposition="outside")
        fig2.update_layout(height=220, margin=dict(t=10,b=10,l=0,r=0),
                           xaxis_title="", yaxis_title="Kontribusi")
        st.plotly_chart(fig2, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # Menu Favorit
        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.markdown("**Menu Favorit**")
        menus = row["variasi"].split(",") if pd.notna(row["variasi"]) else ["Menu Utama"]
        for i,m in enumerate(menus[:4]):
            price = 25000 + (i * 5000) + (hash(m) % 10000)
            st.markdown(f"""
            <div style="display:flex;justify-content:space-between;align-items:center;
                        padding:8px 0;border-bottom:1px solid #F5F5F5;font-size:13px;">
                <span style="color:#444;">🍛 {m.strip()}</span>
                <span style="font-weight:700;color:#FF6B35;">{rupiah(price)}</span>
            </div>""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.markdown("**Deskripsi**")
        st.markdown(f"""
        <p style="font-size:13px;color:#555;line-height:1.7;margin:0;">
        {row['nama_restoran']} sudah berdiri sejak 1950 dan dikenal sebagai salah satu kuliner legendaris di Yogyakarta.
        Menyajikan cita rasa otentik dengan bahan-bahan pilihan yang berkualitas tinggi.
        </p>""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 8 – PETA KULINER
# ─────────────────────────────────────────────────────────────────────────────
elif page == "Peta Kuliner":
    st.markdown('<div class="section-title">Peta Kuliner Jogja</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Sebaran lokasi restoran berdasarkan hasil rekomendasi AHP.</div>', unsafe_allow_html=True)

    # Filter bar
    f1,f2,f3,_ = st.columns([2,2,2,2])
    with f1:
        kat_map = ["Semua Kategori"] + sorted(df["kategori"].unique().tolist())
        sel_kat_map = st.selectbox("Kategori", kat_map, label_visibility="collapsed", key="map_kat")
    with f3:
        if st.button("🔍 Filter", key="map_filter"):
            st.rerun()

    # Category legend
    kategori_colors = {
        "Tradisional":"#FF6B35","Kopi & Minuman":"#6B9BFF","Seafood":"#35BFFF",
        "Fine Dining":"#9B59B6","Western":"#27AE60","Mie & Bakso":"#F39C12"
    }
    legend_html = "<div style='display:flex;gap:12px;flex-wrap:wrap;margin-bottom:16px;'>"
    for cat,col in kategori_colors.items():
        legend_html += f"<span style='font-size:12px;color:{col};font-weight:600;'>● {cat}</span>"
    legend_html += "</div>"
    st.markdown(legend_html, unsafe_allow_html=True)

    ranked = get_ranked_df()
    if sel_kat_map != "Semua Kategori":
        ranked = ranked[ranked["kategori"] == sel_kat_map]

    map_col, list_col = st.columns([3.2, 1])

    with map_col:
        try:
            import folium
            from streamlit_folium import st_folium

            center_lat, center_lon = -7.7956, 110.3695
            rng = np.random.default_rng(42)
            ranked = ranked.head(20).copy()
            ranked["lat"] = center_lat + rng.uniform(-0.04, 0.04, len(ranked))
            ranked["lon"] = center_lon + rng.uniform(-0.05, 0.05, len(ranked))

            m = folium.Map(location=[center_lat,center_lon], zoom_start=13,
                           tiles="CartoDB positron")

            for _,r in ranked.iterrows():
                color = kategori_colors.get(r["kategori"],"#FF6B35")
                popup_html = f"""
                <div style="min-width:180px;font-family:Inter,sans-serif;">
                    <b style="font-size:14px;">#{int(r['rank'])} {r['nama_restoran']}</b><br>
                    <span style="color:#888;font-size:12px;">{r['kategori']}</span><br>
                    ⭐ {r['rating']} &nbsp; 💰 {rupiah(r['harga'])}<br>
                    <b style="color:#FF6B35;">Skor: {r['skor_ahp']:.4f}</b>
                </div>"""
                folium.CircleMarker(
                    location=[r["lat"],r["lon"]],
                    radius=9 + r["skor_ahp"]*20,
                    color=color, fill=True, fill_color=color, fill_opacity=0.8,
                    tooltip=r["nama_restoran"],
                    popup=folium.Popup(popup_html, max_width=220)
                ).add_to(m)

            st_folium(m, height=500, use_container_width=True)

        except ImportError:
            st.markdown("""
            <div style="background:#FFF3CD;border:1px solid #FFD8A8;border-radius:12px;padding:24px;text-align:center;">
                <div style="font-size:32px;margin-bottom:8px;">🗺️</div>
                <div style="font-weight:700;color:#856404;margin-bottom:4px;">Peta tidak tersedia</div>
                <div style="font-size:13px;color:#856404;">Install library: <code>pip install folium streamlit-folium</code></div>
            </div>
            """, unsafe_allow_html=True)

    with list_col:
        st.markdown("**Restoran Terdekat**")
        near = get_ranked_df().sort_values("lokasi").head(8)
        for _,r in near.iterrows():
            st.markdown(f"""
            <div class="map-resto-card">
                <div style="font-weight:700;font-size:13px;color:#111;">#{int(r['rank'])} {r['nama_restoran'][:18]}</div>
                <div style="font-size:12px;color:#777;margin-top:2px;">📍 {r['lokasi_str']}</div>
                <div style="font-size:11px;color:#FF6B35;margin-top:4px;font-weight:600;">
                    ⭐ {r['rating']} &nbsp; Skor: {r['skor_ahp']:.3f}
                </div>
            </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 9 – TENTANG METODE
# ─────────────────────────────────────────────────────────────────────────────
elif page == "Tentang Metode":
    st.markdown('<div class="section-title">Tentang Metode AHP</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">AHP (Analytical Hierarchy Process) adalah metode pengambilan keputusan multikriteria yang dikembangkan oleh Thomas Saaty untuk menyelesaikan masalah kompleks.</div>', unsafe_allow_html=True)

    c1,c2 = st.columns([2,1], gap="large")

    with c1:
        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.markdown("**Langkah-langkah AHP**")
        steps = [
            ("1. Struktur Hierarki","Mendefinisikan tujuan utama, kriteria penilaian, dan alternatif pilihan secara terstruktur."),
            ("2. Perbandingan Berpasangan","Membandingkan setiap elemen menggunakan skala 1-9 Saaty untuk menentukan kepentingan relatif."),
            ("3. Bobot Prioritas","Menghitung bobot setiap kriteria menggunakan normalisasi matriks dan eigenvector."),
            ("4. Uji Konsistensi","Menghitung Consistency Ratio (CR). Matriks valid jika CR < 0.1."),
            ("5. Hasil Akhir","Menghitung skor akhir setiap alternatif dengan mengalikan nilai kriteria dan bobotnya."),
        ]
        for title,desc in steps:
            st.markdown(f"""
            <div style="display:flex;gap:16px;padding:14px 0;border-bottom:1px solid #F5F5F5;">
                <div style="font-weight:800;color:#FF6B35;font-size:13px;min-width:160px;">{title}</div>
                <div style="font-size:13px;color:#555;line-height:1.6;">{desc}</div>
            </div>""", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # AHP Flow diagram using plotly
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="white-card">', unsafe_allow_html=True)
        st.markdown("**Alur Proses AHP**")
        flow_labels = ["1. Struktur\nHierarki","2. Perbandingan\nBerpasangan","3. Hitung\nBobot",
                       "4. Uji\nKonsistensi","5. Hasil\nAkhir"]
        flow_x = [0.05, 0.27, 0.50, 0.73, 0.95]
        flow_colors = ["#FF6B35","#FF8C5A","#FFA87F","#FFC4A3","#FFD8C9"]

        fig_flow = go.Figure()
        for i,(lbl,x,col) in enumerate(zip(flow_labels,flow_x,flow_colors)):
            fig_flow.add_trace(go.Scatter(
                x=[x], y=[0.5],
                mode="markers+text",
                marker=dict(size=60, color=col, symbol="circle"),
                text=[lbl], textposition="bottom center",
                textfont=dict(size=10,color="#444"),
                hoverinfo="none"
            ))
            if i < len(flow_x)-1:
                fig_flow.add_annotation(
                    x=flow_x[i+1]-0.02, y=0.5, ax=flow_x[i]+0.02, ay=0.5,
                    xref="paper", yref="paper", axref="paper", ayref="paper",
                    arrowhead=2, arrowsize=1.5, arrowcolor="#FF6B35", arrowwidth=2
                )
        fig_flow.update_layout(
            height=160, margin=dict(t=10,b=50,l=10,r=10),
            xaxis=dict(visible=False, range=[-0.05,1.05]),
            yaxis=dict(visible=False, range=[0,1]),
            plot_bgcolor="white", paper_bgcolor="white",
            showlegend=False
        )
        st.plotly_chart(fig_flow, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="saaty-box" style="margin-bottom:16px;">
            <div style="font-weight:700;color:#FF6B35;font-size:15px;margin-bottom:12px;">
                Rumus Konsistensi
            </div>
            <div style="text-align:center;padding:16px;background:white;border-radius:10px;margin-bottom:12px;">
                <div style="font-size:20px;font-weight:800;color:#111;">CR = CI / RI</div>
                <div style="font-size:13px;color:#666;margin-top:8px;">CI = (λ_max – n) / (n – 1)</div>
            </div>
            <div style="font-size:12px;color:#666;line-height:2.2;">
                <div><span style="font-weight:700;color:#333;">CR</span> = Consistency Ratio</div>
                <div><span style="font-weight:700;color:#333;">CI</span> = Consistency Index</div>
                <div><span style="font-weight:700;color:#333;">RI</span> = Random Index</div>
                <div><span style="font-weight:700;color:#333;">n</span>  = Jumlah Kriteria</div>
                <div><span style="font-weight:700;color:#333;">λ</span>  = Nilai Eigen Maks</div>
            </div>
            <div style="background:#FF6B35;color:white;text-align:center;border-radius:8px;
                        padding:8px;margin-top:12px;font-size:12px;font-weight:600;">
                Konsisten jika CR &lt; 0.1
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="saaty-box">
            <div style="font-weight:700;color:#FF6B35;font-size:15px;margin-bottom:12px;">
                Skala Saaty (1-9)
            </div>""", unsafe_allow_html=True)

        saaty_data = [
            (1,"Sama penting"),(2,"Antara 1 dan 3"),(3,"Sedikit lebih penting"),
            (4,"Antara 3 dan 5"),(5,"Lebih penting"),(6,"Antara 5 dan 7"),
            (7,"Sangat lebih penting"),(8,"Antara 7 dan 9"),(9,"Mutlak lebih penting"),
        ]
        for val,lbl in saaty_data:
            st.markdown(f"""
            <div style="display:flex;gap:12px;align-items:center;padding:5px 0;
                        border-bottom:1px solid #FFD8C9;">
                <span style="font-weight:800;color:#FF6B35;min-width:20px;">{val}</span>
                <span style="font-size:12px;color:#555;">{lbl}</span>
            </div>""", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

        # RI Table
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div class="white-card">
            <div style="font-weight:700;margin-bottom:10px;">Random Index (RI)</div>
        """, unsafe_allow_html=True)
        ri_df = pd.DataFrame({"n": list(RI_VALUES.keys()), "RI": list(RI_VALUES.values())})
        st.dataframe(ri_df.style.format({"RI":"{:.2f}"}), use_container_width=True,
                     hide_index=True, height=230)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align:center;color:#BBB;font-size:13px;border-top:1px solid #ECECEC;padding-top:20px;">
        RasaJogja © 2026 &nbsp;•&nbsp; SPK Pemilihan Restoran dengan Metode AHP &nbsp;•&nbsp; Yogyakarta Istimewa
    </div>
    """, unsafe_allow_html=True)  