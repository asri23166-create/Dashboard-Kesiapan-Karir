# ╔══════════════════════════════════════════════════════════════════╗
# ║   DASHBOARD KLASIFIKASI KESIAPAN KARIR MAHASISWA                ║
# ║   Kelompok 1 — Data Science Project                             ║
# ║   Versi: Google Colab Ready  ✨ Enhanced UI                     ║
# ╚══════════════════════════════════════════════════════════════════╝



import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import joblib, time, os, io, base64

# ══════════════════════════════════════════════════════════════════
# PAGE CONFIG
# ══════════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="Career Readiness · Kelompok 1",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ══════════════════════════════════════════════════════════════════
# CSS — TEMA GELAP PREMIUM (Neon Indigo + Teal)
# ══════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Base ─────────────────────────────────────────── */
*, *::before, *::after { box-sizing: border-box; }

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif !important;
}

.stApp {
    background: #09090f;
    background-image:
        radial-gradient(ellipse 80% 50% at 20% -10%, rgba(99,60,220,.35) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 80% 110%, rgba(0,200,180,.2) 0%, transparent 60%);
}

/* ── Sidebar ─────────────────────────────────────── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d0d1a 0%, #0a0a16 100%) !important;
    border-right: 1px solid rgba(120,80,255,.18);
}
[data-testid="stSidebar"] > div { padding-top: 0 !important; }

/* ── Sidebar logo area ───────────────────────────── */
.sidebar-brand {
    padding: 28px 20px 18px;
    text-align: center;
    border-bottom: 1px solid rgba(120,80,255,.15);
    margin-bottom: 18px;
}
.sidebar-brand .brand-icon {
    font-size: 52px;
    filter: drop-shadow(0 0 18px rgba(120,80,255,.8));
    display: block;
    margin-bottom: 8px;
}
.sidebar-brand .brand-name {
    font-family: 'Syne', sans-serif;
    font-size: 15px; font-weight: 800;
    background: linear-gradient(135deg, #a78bfa, #2dd4bf);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: .03em;
}
.sidebar-brand .brand-sub {
    font-size: 11px; color: #4a4a6a; margin-top: 3px;
}

/* ── Nav radio ───────────────────────────────────── */
[data-testid="stSidebar"] .stRadio > div { gap: 4px !important; }
[data-testid="stSidebar"] .stRadio label {
    background: rgba(255,255,255,.03) !important;
    border: 1px solid rgba(255,255,255,.06) !important;
    border-radius: 10px !important;
    padding: 10px 16px !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    color: #888 !important;
    cursor: pointer !important;
    transition: all .2s !important;
    display: block !important;
    width: 100% !important;
}
[data-testid="stSidebar"] .stRadio label:hover {
    background: rgba(120,80,255,.12) !important;
    color: #c4b5fd !important;
    border-color: rgba(120,80,255,.3) !important;
}
[data-testid="stSidebar"] .stRadio [aria-checked="true"] + label,
[data-testid="stSidebar"] .stRadio input:checked + div label {
    background: linear-gradient(135deg, rgba(124,58,237,.3), rgba(45,212,191,.15)) !important;
    border-color: rgba(124,58,237,.5) !important;
    color: #e9d5ff !important;
}

/* ── Glass Cards ─────────────────────────────────── */
.card {
    background: rgba(255,255,255,.04);
    border: 1px solid rgba(255,255,255,.08);
    border-radius: 20px;
    padding: 24px;
    margin-bottom: 16px;
    backdrop-filter: blur(8px);
    transition: transform .25s ease, box-shadow .25s ease;
}
.card:hover {
    transform: translateY(-3px);
    box-shadow: 0 12px 40px rgba(0,0,0,.4);
}

/* ── Stat tiles ──────────────────────────────────── */
.stat-tile {
    background: rgba(255,255,255,.04);
    border: 1px solid rgba(255,255,255,.07);
    border-radius: 16px;
    padding: 20px 18px 16px;
    text-align: center;
    position: relative;
    overflow: hidden;
}
.stat-tile::after {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; height: 3px;
    border-radius: 16px 16px 0 0;
}
.stat-tile.green::after  { background: #10b981; }
.stat-tile.blue::after   { background: #3b82f6; }
.stat-tile.amber::after  { background: #f59e0b; }
.stat-tile.red::after    { background: #ef4444; }
.stat-tile .tile-icon    { font-size: 28px; margin-bottom: 8px; display: block; }
.stat-tile .tile-num     { font-family: 'Syne', sans-serif; font-size: 36px; font-weight: 800; }
.stat-tile .tile-label   { font-size: 11px; color: #555; margin-top: 4px; text-transform: uppercase; letter-spacing: .07em; }

/* ── Verdict Banners ─────────────────────────────── */
.verdict-banner {
    border-radius: 24px; padding: 32px 24px;
    text-align: center; position: relative; overflow: hidden;
    margin-bottom: 24px;
}
.verdict-banner::before {
    content: '';
    position: absolute; inset: 0;
    background: radial-gradient(circle at 50% 0%, rgba(255,255,255,.12), transparent 70%);
}
.verdict-sangat-siap { background: linear-gradient(135deg, #064e3b, #065f46, #047857); box-shadow: 0 0 60px rgba(5,150,105,.35); }
.verdict-siap        { background: linear-gradient(135deg, #1e3a5f, #1e40af, #1d4ed8); box-shadow: 0 0 60px rgba(29,78,216,.35); }
.verdict-hampir      { background: linear-gradient(135deg, #78350f, #92400e, #b45309); box-shadow: 0 0 60px rgba(180,83,9,.35); }
.verdict-belum       { background: linear-gradient(135deg, #7f1d1d, #991b1b, #b91c1c); box-shadow: 0 0 60px rgba(185,28,28,.35); }

.verdict-banner .v-icon   { font-size: 56px; display: block; margin-bottom: 14px; filter: drop-shadow(0 4px 12px rgba(0,0,0,.4)); }
.verdict-banner .v-title  { font-family: 'Syne', sans-serif; font-size: 32px; font-weight: 800; color: #fff; letter-spacing: -.01em; }
.verdict-banner .v-sub    { font-size: 14px; color: rgba(255,255,255,.7); margin-top: 6px; }

/* ── Progress bar ────────────────────────────────── */
.prog-wrap {
    background: rgba(255,255,255,.08);
    border-radius: 99px; height: 8px; overflow: hidden;
    margin: 6px 0 8px;
}
.prog-fill { height: 8px; border-radius: 99px; transition: width 1s ease; }

/* ── Info boxes ──────────────────────────────────── */
.box { border-radius: 0 12px 12px 0; padding: 14px 18px; margin: 10px 0; font-size: 13px; }
.box-info    { background: rgba(99,102,241,.12); border-left: 3px solid #6366f1; color: #c4b5fd; }
.box-warn    { background: rgba(245,158,11,.12); border-left: 3px solid #f59e0b; color: #fcd34d; }
.box-success { background: rgba(16,185,129,.12); border-left: 3px solid #10b981; color: #6ee7b7; }
.box-danger  { background: rgba(239,68,68,.12);  border-left: 3px solid #ef4444; color: #fca5a5; }

/* ── Recommendation card ─────────────────────────── */
.reco-card {
    background: rgba(255,255,255,.03);
    border: 1px solid rgba(255,255,255,.07);
    border-radius: 12px; padding: 12px 16px; margin: 5px 0;
    font-size: 13px; color: #d1d5db;
    transition: background .2s;
}
.reco-card:hover { background: rgba(120,80,255,.1); }
.reco-card.weak  { border-left: 3px solid #f59e0b; color: #fcd34d; }

/* ── Step badge ──────────────────────────────────── */
.step-badge {
    background: linear-gradient(135deg, #7c3aed, #2563eb);
    color: white; border-radius: 50%; width: 30px; height: 30px;
    display: inline-flex; align-items: center; justify-content: center;
    font-family: 'Syne', sans-serif; font-weight: 800; font-size: 13px;
    margin-right: 12px; flex-shrink: 0;
    box-shadow: 0 4px 12px rgba(124,58,237,.5);
}

/* ── Section heading ─────────────────────────────── */
.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 17px; font-weight: 700;
    color: #a78bfa; margin: 24px 0 14px;
    display: flex; align-items: center; gap: 8px;
}
.section-title::after {
    content: '';
    flex: 1; height: 1px;
    background: linear-gradient(90deg, rgba(167,139,250,.3), transparent);
}

/* ── Page header ─────────────────────────────────── */
.page-header {
    font-family: 'Syne', sans-serif;
    font-size: 28px; font-weight: 800;
    background: linear-gradient(135deg, #a78bfa 0%, #2dd4bf 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    margin-bottom: 4px;
}
.page-sub { font-size: 14px; color: #4a4a6a; margin-bottom: 24px; }

/* ── Buttons ─────────────────────────────────────── */
.stButton > button {
    background: linear-gradient(135deg, #7c3aed, #2563eb) !important;
    color: white !important; border: none !important;
    border-radius: 14px !important; padding: 13px 30px !important;
    font-family: 'Syne', sans-serif !important; font-weight: 700 !important;
    font-size: 14px !important; letter-spacing: .03em !important;
    width: 100% !important;
    transition: all .25s !important;
    box-shadow: 0 4px 20px rgba(124,58,237,.3) !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 30px rgba(124,58,237,.55) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ── Inputs / Selects ────────────────────────────── */
.stTextInput input, .stNumberInput input {
    background: rgba(255,255,255,.06) !important;
    color: #e0e0e0 !important;
    border: 1px solid rgba(255,255,255,.12) !important;
    border-radius: 12px !important;
    padding: 10px 14px !important;
    transition: border-color .2s !important;
}
.stTextInput input:focus, .stNumberInput input:focus {
    border-color: rgba(124,58,237,.6) !important;
    box-shadow: 0 0 0 3px rgba(124,58,237,.15) !important;
}
.stSelectbox > div > div {
    background: rgba(255,255,255,.06) !important;
    border: 1px solid rgba(255,255,255,.12) !important;
    border-radius: 12px !important; color: #e0e0e0 !important;
}

/* ── Tabs ────────────────────────────────────────── */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(255,255,255,.04);
    border-radius: 14px; padding: 5px; gap: 4px;
    border: 1px solid rgba(255,255,255,.07);
}
.stTabs [data-baseweb="tab"] {
    border-radius: 10px; color: #5a5a7a !important;
    font-weight: 600; font-size: 13px;
    padding: 9px 18px !important;
    transition: all .2s !important;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #7c3aed, #2563eb) !important;
    color: white !important;
    box-shadow: 0 4px 14px rgba(124,58,237,.4) !important;
}

/* ── File uploader ───────────────────────────────── */
.stFileUploader {
    background: rgba(255,255,255,.03) !important;
    border: 2px dashed rgba(124,58,237,.35) !important;
    border-radius: 18px !important;
    transition: border-color .2s !important;
}
.stFileUploader:hover { border-color: rgba(124,58,237,.6) !important; }

/* ── Slider ──────────────────────────────────────── */
.stSlider [data-baseweb="slider"] [role="slider"] {
    background: linear-gradient(135deg, #7c3aed, #2dd4bf) !important;
    border: 2px solid #fff !important;
    width: 18px !important; height: 18px !important;
}

/* ── Dataframe ───────────────────────────────────── */
.stDataFrame { border-radius: 14px !important; overflow: hidden; }
.stDataFrame thead { background: rgba(124,58,237,.25) !important; }

/* ── Misc ────────────────────────────────────────── */
hr { border-color: rgba(255,255,255,.07) !important; }
h1,h2,h3,h4 { font-family: 'Syne', sans-serif; color: #e0e0e0; }
p, span, label, div { color: #c0c0c8; }
#MainMenu, footer, header { visibility: hidden; }

/* ── Scrollbar ───────────────────────────────────── */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: rgba(255,255,255,.04); }
::-webkit-scrollbar-thumb { background: rgba(124,58,237,.4); border-radius: 99px; }
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# PLOTLY THEME
# ══════════════════════════════════════════════════════════════════
PLOTLY_BASE = dict(
    template='plotly_dark',
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font=dict(color='#E5E7EB'),
    margin=dict(t=44, b=16, l=16, r=16)
)

def fig_layout(fig, title, height=320, **kwargs):

    base_layout = PLOTLY_BASE.copy()

    # Override margin jika ada
    if 'margin' in kwargs:
        base_layout['margin'] = kwargs.pop('margin')

    fig.update_layout(
        title=dict(
            text=title,
            x=0.02,
            font=dict(size=18)
        ),
        height=height,
        **base_layout,
        **kwargs
    )

    return fig


# ══════════════════════════════════════════════════════════════════
# LOAD MODEL
# ══════════════════════════════════════════════════════════════════
@st.cache_resource
def load_model():
    try:
        model    = joblib.load('best_model_clean.pkl')
        le       = joblib.load('label_encoder.pkl')
        scaler   = joblib.load('scaler_clean.pkl')
        features = joblib.load('feature_names_clean.pkl')
        return model, le, scaler, features, True
    except Exception:
        return None, None, None, None, False

model, label_encoder, scaler, feature_names, model_loaded = load_model()

CATEGORIES = ['Perlu Persiapan', 'Hampir Siap',
              'Siap Masuk Industri', 'Sangat Siap']

MODUL_INFO = {
    'Skor M1 (Background)': ('M1', 'Background',  '🏫'),
    'Skor M2 (Skills)'    : ('M2', 'Skills',       '💻'),
    'Skor M3 (Industry)'  : ('M3', 'Industry',     '🏭'),
    'Skor M4 (Interest)'  : ('M4', 'Interest',     '❤️'),
    'Skor M5 (Compass)'   : ('M5', 'Compass',      '🧭'),
    'Skor M6 (Company)'   : ('M6', 'Company',      '🏢'),
    'Skor M7 (Branding)'  : ('M7', 'Branding',     '✨'),
    'Skor M8 (Ambisi)'    : ('M8', 'Ambisi',       '🎯'),
    'Skor M9 (Resiliensi)': ('M9', 'Resiliensi',   '💪'),
}

# ══════════════════════════════════════════════════════════════════
# HELPERS
# ══════════════════════════════════════════════════════════════════
def predict(input_dict):
    if model_loaded:
        df_in = pd.DataFrame([input_dict])
        for col in feature_names:
            if col not in df_in.columns:
                df_in[col] = 0
        df_in   = df_in[feature_names]
        df_sc   = scaler.transform(df_in)
        pred    = model.predict(df_sc)[0]
        proba   = model.predict_proba(df_sc)[0]
        verdict = label_encoder.inverse_transform([pred])[0]
        # Cari index verdict di classes_ agar conf akurat
        classes = list(label_encoder.classes_)
        conf    = proba[classes.index(verdict)] * 100 if verdict in classes else proba.max() * 100
        return verdict, conf, proba
    else:
        # ── Demo Mode ──────────────────────────────────────────────
        # Ambil semua skor M1-M9
        skor_keys = [k for k in input_dict if 'Skor' in str(k)]
        avg  = np.mean([input_dict[k] for k in skor_keys]) if skor_keys else 70

        # Normalisasi IPK ke skala 0-100 (IPK max = 4.0)
        ipk      = input_dict.get('IPK', 3.0)
        ipk_norm = (ipk / 4.0) * 100

        # Faktor tambahan
        frek     = input_dict.get('Frekuensi Belajar', 2)       # 1-4
        iview    = input_dict.get('Kesiapan Interview', 2)       # 1-4
        bhs      = input_dict.get('Level Bahasa Inggris', 2)     # 1-3
        bonus    = (frek / 4 * 5) + (iview / 4 * 5) + (bhs / 3 * 5)  # maks +15

        # Skor final skala 0-100
        total = avg * 0.70 + ipk_norm * 0.20 + bonus * 0.10

        if   total >= 82: v, i = 'Sangat Siap',         3
        elif total >= 68: v, i = 'Siap Masuk Industri', 2
        elif total >= 53: v, i = 'Hampir Siap',         1
        else:             v, i = 'Perlu Persiapan',     0

        # Confidence proporsional dengan jarak ke threshold
        thresholds = [0, 53, 68, 82, 100]
        lo, hi     = thresholds[i], thresholds[i + 1]
        conf       = 60 + ((total - lo) / (hi - lo)) * 35   # range 60–95%
        conf       = float(np.clip(conf, 60, 95))

        proba = np.zeros(4)
        proba[i] = conf / 100
        rem = 1 - proba[i]
        if i > 0:             proba[i-1] = rem * 0.6
        if i < 3:             proba[i+1] = rem * (0.4 if i > 0 else 1.0)
        proba = proba / proba.sum()   # normalisasi agar sum = 1

        return v, conf, proba

# ── Kolom teks yang TIDAK boleh masuk model ──────────────────────
_TEXT_COLS = {
    'Nama', 'Email', 'Nama Lengkap', 'Universitas', 'Perguruan Tinggi',
    'Program Studi', 'Prodi', 'Bidang Minat', 'Work Style', 'Jalur Karir',
    'Motivasi', 'Ukuran Perusahaan', 'Posisi Impian', 'Dream Job',
    'Archetype', 'Total Score',
}

# Mapping teks → angka untuk kolom ordinal dari CSV
_ORDINAL_MAP = {
    'Frekuensi Belajar': {
        'jarang': 1, '< 1': 1,
        'cukup': 2, '1–3': 2, '1-3': 2,
        'sering': 3, '3–5': 3, '3-5': 3,
        'sangat sering': 4, '> 5': 4,
    },
    'Kesiapan Interview': {
        'belum': 1, 'tidak': 1,
        'sedikit': 2,
        'cukup': 3,
        'sangat': 4,
    },
    'Minat Wirausaha': {
        'tidak': 1,
        'sedikit': 2,
        'berminat': 3,
        'sangat': 4,
    },
    'Level Bahasa Inggris': {
        'basic': 1,
        'intermediate': 2,
        'advanced': 3,
    },
}

def _parse_ordinal(col_name, val):
    """Konversi nilai teks ordinal ke angka. Jika sudah angka, langsung return."""
    try:
        return float(val)
    except (ValueError, TypeError):
        val_lower = str(val).lower().strip()
        mapping   = _ORDINAL_MAP.get(col_name, {})
        for key, num in mapping.items():
            if key in val_lower:
                return float(num)
        return 2.0   # fallback: nilai tengah

def clean_row(row_dict):
    """
    Bersihkan satu baris data sebelum masuk ke predict():
    1. Hapus kolom teks yang tidak relevan
    2. Konversi kolom ordinal dari teks → angka
    3. Paksa semua nilai menjadi float
    4. Isi NaN / None dengan 0
    """
    cleaned = {}
    for col, val in row_dict.items():
        # Lewati kolom teks non-numerik
        if col in _TEXT_COLS:
            continue
        # Kolom ordinal yang mungkin berisi teks
        if col in _ORDINAL_MAP:
            cleaned[col] = _parse_ordinal(col, val)
            continue
        # Coba konversi ke float
        try:
            f = float(val)
            cleaned[col] = 0.0 if (f != f) else f   # ganti NaN → 0
        except (ValueError, TypeError):
            # Nilai teks tak dikenal → skip
            pass
    return cleaned

def verdict_meta(v):
    m = {
        'Sangat Siap'        : ('#10b981', '🌟', 'verdict-sangat-siap', 'green'),
        'Siap Masuk Industri': ('#3b82f6', '🚀', 'verdict-siap',        'blue'),
        'Hampir Siap'        : ('#f59e0b', '⚡', 'verdict-hampir',      'amber'),
        'Perlu Persiapan'    : ('#ef4444', '🔥', 'verdict-belum',       'red'),
    }
    return m.get(v, ('#888', '❓', 'verdict-belum', 'red'))

def skor_color(s):
    if s >= 80: return '#10b981'
    if s >= 65: return '#3b82f6'
    if s >= 50: return '#f59e0b'
    return '#ef4444'

def skor_label(s):
    if s >= 80: return ('🟢', 'Baik')
    if s >= 65: return ('🔵', 'Cukup')
    if s >= 50: return ('🟡', 'Perlu Ditingkatkan')
    return ('🔴', 'Perlu Perhatian')

def get_rekomendasi(verdict, skor_dict):
    weak = sorted(skor_dict.items(), key=lambda x: x[1])[:3]
    reco_map = {
        'Perlu Persiapan': {
            'pesan': '🌱 Kamu masih perlu banyak persiapan. Mulai dari dasar dan konsisten!',
            'steps': [
                '📚 Ikuti kursus online di Coursera / Dicoding / Udemy',
                '💻 Bangun proyek sederhana untuk portofolio',
                '🗣️ Latih kemampuan komunikasi dan presentasi',
                '📝 Perbarui CV dan profil LinkedIn sekarang',
                '🤝 Bergabung komunitas di bidang yang kamu minati',
                '🎯 Konsultasikan rencana karir dengan mentor',
            ]
        },
        'Hampir Siap': {
            'pesan': '⚡ Kamu sudah di jalur yang benar! Tinggal sedikit lagi.',
            'steps': [
                '🏆 Ikut kompetisi atau hackathon untuk mengasah skill',
                '🔖 Ambil 1–2 sertifikasi profesional yang relevan',
                '🔍 Riset mendalam 5–10 perusahaan target',
                '🎤 Latihan mock interview minimal 3 kali',
                '📂 Lengkapi portofolio dengan 2–3 proyek nyata',
                '🌐 Aktif networking di LinkedIn',
            ]
        },
        'Siap Masuk Industri': {
            'pesan': '🚀 Kamu sudah siap! Saatnya mulai apply pekerjaan.',
            'steps': [
                '📤 Apply ke 10–15 posisi yang sesuai bidangmu',
                '🌐 Networking dengan profesional di LinkedIn',
                '📰 Ikuti perkembangan tren industri terbaru',
                '🎯 Persiapkan negosiasi gaji dan benefit',
                '✨ Poles personal branding di media sosial',
                '📊 Perbarui portofolio dengan proyek terbaru',
            ]
        },
        'Sangat Siap': {
            'pesan': '🌟 Luar biasa! Kamu sangat siap memasuki dunia kerja.',
            'steps': [
                '🏢 Targetkan perusahaan impian atau top startup',
                '👔 Pertimbangkan posisi senior atau leadership track',
                '🌏 Eksplorasi kesempatan kerja internasional',
                '📣 Bagikan ilmu dengan mentoring adik tingkat',
                '💡 Mulai personal project atau side hustle',
                '🏅 Bangun reputasi sebagai expert di bidangmu',
            ]
        }
    }
    data = reco_map.get(verdict, reco_map['Hampir Siap'])
    weak_items = [
        f'⚠️ Tingkatkan {m} — skor saat ini: {s:.0f}/100'
        for m, s in weak
    ]
    return data['pesan'], data['steps'], weak_items

# ══════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <span class="brand-icon">🎓</span>
        <div class="brand-name">Career Readiness</div>
        <div class="brand-sub">Sistem Klasifikasi Kesiapan Karir</div>
    </div>
    """, unsafe_allow_html=True)

    page = st.radio(
        "nav",
        ["🏠  Beranda",
         "📝  Prediksi Manual",
         "📁  Prediksi Massal",
         "📊  Dashboard Analisis",
         "ℹ️  Panduan"],
        label_visibility="collapsed"
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # Status model
    if not model_loaded:
        st.markdown("""
        <div class="box box-warn">
            ⚠️ <b>Demo Mode</b><br>
            File .pkl belum dimuat. Upload model untuk prediksi nyata.
        </div>
        """, unsafe_allow_html=True)
        with st.expander("📦 Upload File Model"):
            for fname, label in [
                ('best_model_clean.pkl', 'Model Utama'),
                ('label_encoder.pkl',   'Label Encoder'),
                ('scaler_clean.pkl',    'Scaler'),
                ('feature_names_clean.pkl', 'Feature Names'),
            ]:
                up = st.file_uploader(label, type=['pkl'], key=fname)
                if up:
                    with open(fname, 'wb') as f: f.write(up.read())
                    st.success(f"✅ {label} diupload!")
            if st.button("🔄 Reload Model"):
                st.cache_resource.clear()
                st.rerun()
    else:
        st.markdown("""
        <div class="box box-success">
            ✅ <b>Model Aktif</b><br>
            Machine Learning siap digunakan.
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div style="margin-top:28px; text-align:center; font-size:11px; color:#333; padding-bottom:16px;">
        Kelompok 1 · Data Science<br>
        © 2024 Career Readiness Classifier
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# PAGE: BERANDA
# ══════════════════════════════════════════════════════════════════
if page == "🏠  Beranda":

    # Hero
    st.markdown("""
    <div style="text-align:center; padding: 52px 0 40px;">
        <div style="font-size:72px; filter:drop-shadow(0 0 30px rgba(120,80,255,.9));">🎓</div>
        <div style="font-family:'Syne',sans-serif; font-size:42px; font-weight:800;
             background:linear-gradient(135deg,#a78bfa 0%,#38bdf8 50%,#2dd4bf 100%);
             -webkit-background-clip:text; -webkit-text-fill-color:transparent;
             line-height:1.25; margin-top:14px;">
            Sistem Klasifikasi<br>Kesiapan Karir Mahasiswa
        </div>
        <p style="font-size:16px; color:#555; margin-top:18px; max-width:560px;
           margin-left:auto; margin-right:auto; line-height:1.7;">
            Prediksi tingkat kesiapan karirmu secara otomatis berdasarkan skor
            asesmen skill M1–M9 dan latar belakang akademik menggunakan Machine Learning.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Stats bar
    c1, c2, c3, c4 = st.columns(4)
    stats = [
        ('🟢','Sangat Siap','#10b981','Siap penuh — targetkan perusahaan impian','green'),
        ('🟡','Hampir Siap','#f59e0b','Di jalur benar — perlu sedikit peningkatan','amber'),
        ('🔵','Siap Masuk Industri','#3b82f6','Sudah siap — mulai apply sekarang','blue'),
        ('🔴','Perlu Persiapan','#ef4444','Perlu banyak pengembangan diri','red'),
    ]
    for col, (icon, title, clr, desc, cls) in zip([c1,c2,c3,c4], stats):
        with col:
            st.markdown(f"""
            <div class="card stat-tile {cls}" style="padding-top:22px;">
                <span class="tile-icon">{icon}</span>
                <div style="font-family:'Syne',sans-serif; font-size:14px;
                     font-weight:700; color:{clr}; margin-bottom:6px;">{title}</div>
                <div style="font-size:11px; color:#3a3a5a; line-height:1.5;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Cara pakai
    st.markdown('<div class="section-title">📖 Cara Menggunakan</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    steps = [
        ("1", "Isi Data Diri & Akademik",
         "Masukkan informasi dasar: universitas, prodi, semester, IPK."),
        ("2", "Isi Skor Asesmen M1–M9",
         "Geser slider sesuai skor asesmen skill yang kamu miliki (0–100)."),
        ("3", "Klik Tombol Prediksi",
         "Sistem memproses data secara otomatis dengan Machine Learning."),
        ("4", "Lihat Hasil & Rekomendasi",
         "Dapatkan verdict, analisis detail skor, dan saran pengembangan."),
    ]
    for i, (num, title, desc) in enumerate(steps):
        col = c1 if i % 2 == 0 else c2
        with col:
            st.markdown(f"""
            <div class="card" style="display:flex; align-items:flex-start; gap:0; padding:18px 20px;">
                <span class="step-badge">{num}</span>
                <div>
                    <div style="font-family:'Syne',sans-serif; font-weight:700;
                         font-size:15px; color:#e0e0e0;">{title}</div>
                    <div style="font-size:13px; color:#4a4a6a; margin-top:4px;
                         line-height:1.6;">{desc}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Model info
    st.markdown('<div class="section-title">🤖 Teknologi Machine Learning</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    ml_cards = [
        ('🌲', 'Random Forest',   '#7c3aed',
         'Ensemble learning dengan ratusan decision tree untuk prediksi yang robust & akurat.'),
        ('⚡', 'XGBoost',          '#0891b2',
         'Gradient boosting bertenaga tinggi — algoritma terbaik untuk data tabular.'),
        ('⚖️', 'SMOTE Balancing', '#059669',
         'Teknik oversampling cerdas untuk menangani ketidakseimbangan kelas data.'),
    ]
    for col, (icon, title, clr, desc) in zip([c1,c2,c3], ml_cards):
        with col:
            st.markdown(f"""
            <div class="card" style="text-align:center; border-top:3px solid {clr}; padding-top:20px;">
                <div style="font-size:36px; margin-bottom:12px;
                     filter:drop-shadow(0 0 10px {clr}88);">{icon}</div>
                <div style="font-family:'Syne',sans-serif; font-weight:700;
                     font-size:15px; color:{clr}; margin-bottom:8px;">{title}</div>
                <div style="font-size:12px; color:#3a3a5a; line-height:1.6;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# PAGE: PREDIKSI MANUAL
# ══════════════════════════════════════════════════════════════════
elif page == "📝  Prediksi Manual":

    st.markdown('<div class="page-header">📝 Prediksi Kesiapan Karir</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Isi semua data dengan jujur sesuai kondisi kamu saat ini. Hasil lebih akurat = data lebih jujur.</div>', unsafe_allow_html=True)

    # ── Bagian 1: Data Diri ─────────────────────────────────────
    st.markdown('<div class="section-title">👤 Data Diri & Akademik</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1: nama  = st.text_input("👤 Nama Lengkap", placeholder="contoh: Budi Santoso")
    with c2: email = st.text_input("📧 Email", placeholder="contoh: budi@email.com")
    with c3: prodi = st.selectbox("📚 Program Studi", [
        "Pilih...", "Data Science", "Teknik Informatika",
        "Sistem Informasi", "Ilmu Komputer",
        "Statistika", "Manajemen", "Lainnya"])

    c1, c2, c3, c4 = st.columns(4)
    with c1: universitas = st.selectbox("🏫 Perguruan Tinggi", [
        "Pilih...", "Universitas Gadjah Mada", "Institut Teknologi Bandung",
        "Universitas Indonesia", "ITS", "Lainnya"])
    with c2: semester = st.selectbox("📅 Semester", ["Pilih..."]+list(range(1,9)))
    with c3: ipk = st.number_input("🎓 IPK", min_value=0.0, max_value=4.0, value=3.0, step=0.01)
    with c4: bahasa = st.selectbox("🌐 Level Bahasa Inggris", ["Pilih...","Basic","Intermediate","Advanced"])

    c1, c2, c3 = st.columns(3)
    with c1: frekuensi = st.selectbox("📖 Frekuensi Belajar", [
        "Pilih...", "Jarang (< 1 jam/hari)",
        "Cukup (1–3 jam/hari)", "Sering (3–5 jam/hari)",
        "Sangat Sering (> 5 jam/hari)"])
    with c2: interview = st.selectbox("🎤 Kesiapan Interview", [
        "Pilih...", "Belum siap sama sekali",
        "Sedikit siap", "Cukup siap", "Sangat siap"])
    with c3: minat_wu = st.selectbox("💡 Minat Wirausaha", [
        "Pilih...", "Tidak berminat",
        "Sedikit berminat", "Berminat", "Sangat berminat"])

    # ── Bagian 2: Skor M1–M9 ───────────────────────────────────
    st.markdown('<div class="section-title">📊 Skor Asesmen Skill M1–M9</div>', unsafe_allow_html=True)
    st.markdown('<div class="box box-info">💡 Geser slider sesuai skor asesmen yang kamu peroleh. Rentang nilai: <b>0 – 100</b></div>', unsafe_allow_html=True)

    skor_vals = {}
    moduls_list = list(MODUL_INFO.items())
    for row_items in [moduls_list[:3], moduls_list[3:6], moduls_list[6:]]:
        cols = st.columns(len(row_items))
        for col, (key, (kode, nama_m, icon)) in zip(cols, row_items):
            with col:
                val = st.slider(f"{icon} {kode} — {nama_m}", 0, 100, 70,
                                key=f"skor_{kode}")
                skor_vals[key] = val
                c = skor_color(val)
                em, lb = skor_label(val)
                st.markdown(f"""
                <div style="text-align:center; margin-top:-8px; margin-bottom:4px;">
                    <div class="prog-wrap" style="max-width:100%;">
                        <div class="prog-fill" style="width:{val}%; background:{c};"></div>
                    </div>
                    <span style="font-size:11px; color:{c};">{em} {val}/100 · {lb}</span>
                </div>
                """, unsafe_allow_html=True)

    # Live average
    avg_skor = np.mean(list(skor_vals.values()))
    c_avg = skor_color(avg_skor)
    em_avg, lb_avg = skor_label(avg_skor)
    st.markdown(f"""
    <div class="card" style="text-align:center; border:1px solid {c_avg}44;
         background:linear-gradient(135deg, {c_avg}10, {c_avg}05); padding:24px;">
        <div style="font-size:12px; color:#555; text-transform:uppercase;
             letter-spacing:.08em; margin-bottom:8px;">📊 Rata-rata Skor Asesmen</div>
        <div style="font-family:'Syne',sans-serif; font-size:52px; font-weight:800;
             color:{c_avg}; line-height:1;">
            {avg_skor:.1f}
            <span style="font-size:20px; color:#333; font-weight:400;">/100</span>
        </div>
        <div class="prog-wrap" style="max-width:300px; margin:12px auto 8px;">
            <div class="prog-fill" style="width:{avg_skor}%;
                 background:linear-gradient(90deg, {c_avg}, {c_avg}88);"></div>
        </div>
        <div style="font-size:13px; color:{c_avg};">{em_avg} {lb_avg}</div>
    </div>
    """, unsafe_allow_html=True)

    # ── Bagian 3: Preferensi ────────────────────────────────────
    st.markdown('<div class="section-title">🎯 Preferensi & Karakteristik Karir</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        dream_job  = st.text_input("💼 Posisi Impian", placeholder="contoh: Data Analyst")
        bidang     = st.selectbox("🔭 Bidang Minat", [
            "Pilih...", "tech, data", "finance",
            "marketing", "consulting", "engineering", "Lainnya"])
    with c2:
        work_style  = st.selectbox("🏢 Work Style", ["Pilih...","remote","onsite","hybrid","flexible"])
        jalur_karir = st.selectbox("🛤️ Jalur Karir", ["Pilih...","expand","specialist","generalist","entrepreneur"])
    with c3:
        motivasi = st.selectbox("🔥 Motivasi", ["Pilih...","growth","impact","financial","passion","stability"])
        ukuran   = st.selectbox("🏭 Ukuran Perusahaan", ["Pilih...","startup","small","medium","big","corporate"])

    # ── Tombol Prediksi ─────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    _, c_btn, _ = st.columns([1, 2, 1])
    with c_btn:
        predict_btn = st.button("🔮  PREDIKSI KESIAPAN KARIR SAYA", use_container_width=True)

    if predict_btn:
        if not nama:
            st.error("⚠️ Nama lengkap wajib diisi!")
        elif semester == "Pilih..." or prodi == "Pilih...":
            st.error("⚠️ Lengkapi setidaknya Nama, Program Studi, dan Semester!")
        else:
            frek_list = ['Jarang (< 1 jam/hari)', 'Cukup (1–3 jam/hari)',
                         'Sering (3–5 jam/hari)', 'Sangat Sering (> 5 jam/hari)']
            int_list  = ['Belum siap sama sekali','Sedikit siap','Cukup siap','Sangat siap']
            wu_list   = ['Tidak berminat','Sedikit berminat','Berminat','Sangat berminat']
            bhs_list  = ['Basic','Intermediate','Advanced']

            input_data = {
                'IPK'               : ipk,
                'Semester'          : int(semester) if isinstance(semester, int) else 7,
                'Frekuensi Belajar' : frek_list.index(frekuensi)+1 if frekuensi != 'Pilih...' else 2,
                'Kesiapan Interview': int_list.index(interview)+1  if interview != 'Pilih...' else 2,
                'Minat Wirausaha'   : wu_list.index(minat_wu)+1    if minat_wu  != 'Pilih...' else 2,
                'Level Bahasa Inggris': bhs_list.index(bahasa)+1   if bahasa    != 'Pilih...' else 2,
                **skor_vals
            }

            st.session_state.update({
                'predicted': True, 'input_data': input_data,
                'nama': nama, 'universitas': universitas,
                'prodi': prodi, 'ipk': ipk, 'semester': semester,
                'bahasa': bahasa, 'dream_job': dream_job,
                'skor_vals': skor_vals, 'avg_skor': avg_skor,
            })

            with st.spinner("🤖 Menganalisis profil karir kamu..."):
                time.sleep(1.5)
                v, conf, proba = predict(clean_row(input_data))
                st.session_state.update({'verdict': v, 'confidence': conf, 'proba': proba})

            st.balloons()
            st.success("✅ Analisis selesai! Lihat hasilmu di bawah.")
            st.markdown("<br>", unsafe_allow_html=True)

            # Tampilkan hasil
            v_r    = st.session_state['verdict']
            conf_r = st.session_state['confidence']
            proba_r= st.session_state['proba']
            sv_r   = st.session_state['skor_vals']
            clr_v, icon_v, css_v, _ = verdict_meta(v_r)

            st.markdown(f"""
            <div class="verdict-banner {css_v}">
                <span class="v-icon">{icon_v}</span>
                <div class="v-title">{v_r.upper()}</div>
                <div class="v-sub">Tingkat Kesiapan Karir · {nama}</div>
                <div style="margin:18px auto 0; background:rgba(255,255,255,.2);
                     border-radius:99px; height:8px; max-width:280px;">
                    <div style="background:white; height:8px; border-radius:99px;
                         width:{conf_r:.0f}%;"></div>
                </div>
                <div style="font-size:13px; color:rgba(255,255,255,.65); margin-top:8px;">
                    Confidence Score: <b style="color:white;">{conf_r:.1f}%</b>
                </div>
            </div>
            """, unsafe_allow_html=True)

            tab1, tab2, tab3 = st.tabs(["📊 Analisis Skor", "📈 Visualisasi", "💡 Rekomendasi"])

            with tab1:
                st.markdown('<div class="section-title" style="margin-top:16px;">Breakdown Skor M1–M9</div>', unsafe_allow_html=True)
                label_map = {k: f"{v[0]} {v[1]}" for k, v in MODUL_INFO.items()}
                for key, val in sv_r.items():
                    lbl   = label_map.get(key, key)
                    clr_s = skor_color(val)
                    em_s, lb_s = skor_label(val)
                    st.markdown(f"""
                    <div style="margin-bottom:14px;">
                        <div style="display:flex; justify-content:space-between; margin-bottom:5px;">
                            <span style="font-size:13px; font-weight:600; color:#d0d0d8;">{lbl}</span>
                            <span style="font-size:13px; color:{clr_s}; font-weight:700;">
                                {val:.0f}/100 &nbsp;{em_s} {lb_s}
                            </span>
                        </div>
                        <div class="prog-wrap">
                            <div class="prog-fill" style="width:{val}%; background:{clr_s};"></div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                total_avg_r = np.mean(list(sv_r.values()))
                ct = skor_color(total_avg_r)
                st.markdown(f"""
                <div class="card" style="text-align:center; border-color:{ct}44; margin-top:8px;">
                    <span style="color:#555; font-size:13px;">Rata-rata Total Skor:&ensp;</span>
                    <span style="font-family:'Syne',sans-serif; font-size:24px;
                          font-weight:800; color:{ct};">{total_avg_r:.1f}/100</span>
                </div>
                """, unsafe_allow_html=True)

            with tab2:
                c1, c2 = st.columns(2)
                with c1:
                    labels  = [MODUL_INFO[k][0] for k in sv_r]
                    values  = list(sv_r.values())
                    colors_ = [skor_color(v) for v in values]
                    fig_bar = go.Figure(go.Bar(
                        x=labels, y=values,
                        marker=dict(color=colors_,
                                    line=dict(color='rgba(255,255,255,.1)', width=1)),
                        text=[f"{v:.0f}" for v in values],
                        textposition='outside',
                        textfont=dict(color='#e0e0e0', size=11)
                    ))
                    fig_bar.add_hline(y=70, line_dash='dot', line_color='#f59e0b',
                        annotation_text="Batas Cukup (70)",
                        annotation_font=dict(color='#f59e0b', size=11))
                    fig_layout(fig_bar, "Skor per Modul", 320,
                        xaxis=dict(tickfont=dict(color='#666', size=11)),
                        yaxis=dict(range=[0,120], tickfont=dict(color='#555'),
                                   gridcolor='rgba(255,255,255,.04)'))
                    st.plotly_chart(fig_bar, use_container_width=True)

                with c2:
                    theta = [f"{MODUL_INFO[k][0]} {MODUL_INFO[k][1]}" for k in sv_r]
                    r_val = list(sv_r.values())
                    theta.append(theta[0]); r_val.append(r_val[0])
                    fig_radar = go.Figure(go.Scatterpolar(
                        r=r_val, theta=theta, fill='toself',
                        fillcolor='rgba(124,58,237,.2)',
                        line=dict(color='#7c3aed', width=2),
                        marker=dict(color='#a78bfa', size=7,
                                    line=dict(color='white', width=1))
                    ))
                    fig_radar.update_layout(
                        title=dict(text="Radar Profil Skill",
                                   font=dict(family='Syne', color='#e0e0e0', size=14)),
                        polar=dict(
                            bgcolor='rgba(255,255,255,.02)',
                            radialaxis=dict(range=[0,100],
                                tickfont=dict(color='#444', size=9),
                                gridcolor='rgba(255,255,255,.06)'),
                            angularaxis=dict(tickfont=dict(color='#888', size=10))
                        ),
                        height=320, **PLOTLY_BASE
                    )
                    st.plotly_chart(fig_radar, use_container_width=True)

                fig_prob = go.Figure(go.Bar(
                    x=proba_r * 100, y=CATEGORIES, orientation='h',
                    marker=dict(
                        color=['#ef4444','#f59e0b','#3b82f6','#10b981'],
                        opacity=0.85,
                        line=dict(color='rgba(255,255,255,.08)', width=1)
                    ),
                    text=[f"{p*100:.1f}%" for p in proba_r],
                    textposition='outside',
                    textfont=dict(color='#e0e0e0', size=12)
                ))
                fig_layout(fig_prob, "Distribusi Probabilitas Prediksi", 260,
                    xaxis=dict(range=[0,130], tickfont=dict(color='#555')),
                    yaxis=dict(tickfont=dict(color='#aaa')))
                st.plotly_chart(fig_prob, use_container_width=True)

            with tab3:
                pesan, steps_r, weak_r = get_rekomendasi(
                    v_r, {label_map.get(k,k): val for k, val in sv_r.items()})
                clr_vv, icon_vv, css_vv, _ = verdict_meta(v_r)

                st.markdown(f"""
                <div class="verdict-banner {css_vv}" style="padding:20px 24px;">
                    <div style="font-size:22px; font-weight:700; color:white;">{icon_vv} {v_r}</div>
                    <p style="color:rgba(255,255,255,.8); margin-top:8px; font-size:14px;">{pesan}</p>
                </div>
                """, unsafe_allow_html=True)

                c1, c2 = st.columns(2)
                with c1:
                    st.markdown('<div class="section-title" style="margin-top:0;">🎯 Langkah Pengembangan</div>', unsafe_allow_html=True)
                    for step in steps_r:
                        st.markdown(f'<div class="reco-card">{step}</div>', unsafe_allow_html=True)
                with c2:
                    st.markdown('<div class="section-title" style="margin-top:0;">⚠️ Area Perlu Ditingkatkan</div>', unsafe_allow_html=True)
                    for wr in weak_r:
                        st.markdown(f'<div class="reco-card weak">{wr}</div>', unsafe_allow_html=True)

                # Download laporan
                label_map2 = {k: f"{v[0]} {v[1]}" for k, v in MODUL_INFO.items()}
                report_txt = f"""╔══════════════════════════════════════════╗
║   LAPORAN KESIAPAN KARIR MAHASISWA      ║
╚══════════════════════════════════════════╝

PROFIL MAHASISWA
─────────────────
Nama          : {nama}
Email         : {email}
Universitas   : {universitas}
Program Studi : {prodi}
Semester      : {semester}
IPK           : {ipk}
Posisi Impian : {dream_job}

HASIL PREDIKSI
─────────────────
Verdict       : {v_r}
Confidence    : {conf_r:.1f}%
Rata-rata Skor: {avg_skor:.1f} / 100

BREAKDOWN SKOR M1–M9
─────────────────────
{chr(10).join([f"{label_map2.get(k,k):<30}: {val:.0f}/100" for k,val in sv_r.items()])}

REKOMENDASI PENGEMBANGAN
─────────────────────────
{chr(10).join(steps_r)}

AREA PERLU DITINGKATKAN
───────────────────────
{chr(10).join(weak_r)}

─────────────────────────────────────────
Sistem Klasifikasi Kesiapan Karir · Kelompok 1 · Data Science © 2024
"""
                st.markdown("<br>", unsafe_allow_html=True)
                _, c_dl, _ = st.columns([1, 2, 1])
                with c_dl:
                    st.download_button(
                        "📥  Download Laporan (.txt)",
                        data=report_txt,
                        file_name=f"Laporan_{nama.replace(' ','_')}.txt",
                        mime="text/plain",
                        use_container_width=True
                    )

# ══════════════════════════════════════════════════════════════════
# PAGE: PREDIKSI MASSAL
# ══════════════════════════════════════════════════════════════════
elif page == "📁  Prediksi Massal":

    st.markdown('<div class="page-header">📁 Prediksi Massal dari CSV / Excel</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Upload file CSV atau Excel berisi data mahasiswa untuk prediksi kesiapan karir secara massal sekaligus.</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="box box-warn">
        ⚠️ Pastikan file memiliki kolom yang sama dengan data training.
        Kolom <b>Archetype</b> dan <b>Total Score</b> tidak perlu disertakan (akan dihapus otomatis).
    </div>
    """, unsafe_allow_html=True)

    uploaded = st.file_uploader("📤 Upload File (CSV / Excel)", type=['csv','xlsx','xls'],
                                help="Maksimal 200 MB per file")

    if uploaded:
        try:
            df_upload = (pd.read_csv(uploaded) if uploaded.name.endswith('.csv')
                         else pd.read_excel(uploaded))
            st.markdown(f"""
            <div class="box box-success">
                ✅ File <b>{uploaded.name}</b> berhasil dimuat:
                <b>{df_upload.shape[0]}</b> baris, <b>{df_upload.shape[1]}</b> kolom
            </div>
            """, unsafe_allow_html=True)
            st.dataframe(df_upload.head(), use_container_width=True)

            _, c_btn, _ = st.columns([1, 2, 1])
            with c_btn:
                run_btn = st.button("🔮  Jalankan Prediksi Massal", use_container_width=True)

            if run_btn:
                with st.spinner("🤖 Memproses semua data..."):
                    for col in ['Archetype', 'Total Score']:
                        if col in df_upload.columns:
                            df_upload.drop(columns=[col], inplace=True)
                    time.sleep(0.8)
                    verdicts, confidences = [], []
                    progress = st.progress(0)
                    n = len(df_upload)
                    for idx, (_, row) in enumerate(df_upload.iterrows()):
                        v, conf, _ = predict(clean_row(row.to_dict()))
                        verdicts.append(v); confidences.append(round(conf, 2))
                        progress.progress((idx+1) / n)
                    progress.empty()

                df_result = df_upload.copy()
                df_result['Verdict Kesiapan'] = verdicts
                df_result['Confidence (%)']   = confidences
                st.success(f"✅ Prediksi massal selesai — {n} mahasiswa diproses!")

                # Stats
                dist = pd.Series(verdicts).value_counts()
                c1, c2, c3, c4 = st.columns(4)
                cat_meta = {
                    'Sangat Siap'        : ('🟢', '#10b981', 'green'),
                    'Siap Masuk Industri': ('🔵', '#3b82f6', 'blue'),
                    'Hampir Siap'        : ('🟡', '#f59e0b', 'amber'),
                    'Perlu Persiapan'    : ('🔴', '#ef4444', 'red'),
                }
                for col, cat in zip([c1,c2,c3,c4], CATEGORIES[::-1]):
                    count = dist.get(cat, 0)
                    pct   = count / n * 100
                    ic, clr, cls = cat_meta.get(cat, ('⚪','#888','red'))
                    with col:
                        st.markdown(f"""
                        <div class="card stat-tile {cls}">
                            <span class="tile-icon">{ic}</span>
                            <div class="tile-num" style="color:{clr};">{count}</div>
                            <div style="font-size:11px; color:{clr}88; margin-top:2px;">{pct:.1f}%</div>
                            <div class="tile-label">{cat}</div>
                        </div>
                        """, unsafe_allow_html=True)

                # Pie chart
                fig_pie = go.Figure(go.Pie(
                    labels=list(dist.index),
                    values=list(dist.values),
                    hole=.55,
                    marker=dict(colors=['#10b981','#3b82f6','#f59e0b','#ef4444'],
                                line=dict(color='#09090f', width=3)),
                    textfont=dict(size=12, color='white'),
                ))
                fig_pie.add_annotation(text=f"<b>{n}</b><br>Mahasiswa",
                                       font=dict(family='Syne', size=16, color='#e0e0e0'),
                                       showarrow=False)
                fig_layout(fig_pie, "Distribusi Kesiapan Karir", 340,
                           legend=dict(font=dict(color='#888'),
                                       bgcolor='rgba(0,0,0,0)'))
                st.plotly_chart(fig_pie, use_container_width=True)

                st.markdown("<br>", unsafe_allow_html=True)
                st.dataframe(df_result, use_container_width=True)

                csv_dl = df_result.to_csv(index=False).encode('utf-8')
                _, c_dl, _ = st.columns([1,2,1])
                with c_dl:
                    st.download_button("📥  Download Hasil Prediksi (.csv)",
                                       data=csv_dl,
                                       file_name="hasil_prediksi_massal.csv",
                                       mime="text/csv",
                                       use_container_width=True)
        except Exception as e:
            st.error(f"❌ Terjadi error: {e}")
            st.markdown("""
            <div class="box box-warn">
                <b>Tips perbaikan:</b><br>
                • Pastikan kolom skor (M1–M9) berisi angka, bukan teks<br>
                • Kolom seperti Nama, Universitas, Prodi akan diabaikan otomatis<br>
                • Hapus kolom <b>Archetype</b> dan <b>Total Score</b> jika ada<br>
                • Pastikan IPK berformat angka (contoh: <code>3.50</code> bukan <code>"3,50"</code>)
            </div>
            """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# PAGE: DASHBOARD ANALISIS
# ══════════════════════════════════════════════════════════════════
elif page == "📊  Dashboard Analisis":

    st.markdown('<div class="page-header">📊 Dashboard Analisis Data</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Visualisasi distribusi dan performa model menggunakan data demo sintetis.</div>', unsafe_allow_html=True)

    # Generate demo data
    np.random.seed(42)
    N = 200
    skor_demo = {k: np.random.randint(30, 100, N) for k in
                 ['M1 Background','M2 Skills','M3 Industry','M4 Interest',
                  'M5 Compass','M6 Company','M7 Branding','M8 Ambisi','M9 Resiliensi']}
    avg_demo  = np.mean(list(skor_demo.values()), axis=0)
    ipk_demo  = np.round(np.random.uniform(2.5, 4.0, N), 2)
    totals    = avg_demo * 0.7 + ipk_demo * 10 * 0.3
    verdict_demo = np.where(totals >= 82, 'Sangat Siap',
                   np.where(totals >= 68, 'Siap Masuk Industri',
                   np.where(totals >= 55, 'Hampir Siap', 'Perlu Persiapan')))
    df_demo = pd.DataFrame(skor_demo)
    df_demo['IPK']    = ipk_demo
    df_demo['Verdict']= verdict_demo

    # KPIs
    dist_d = pd.Series(verdict_demo).value_counts()
    c1, c2, c3, c4 = st.columns(4)
    cat_m = {'Sangat Siap':('green','#10b981'),
              'Siap Masuk Industri':('blue','#3b82f6'),
              'Hampir Siap':('amber','#f59e0b'),
              'Perlu Persiapan':('red','#ef4444')}
    for col, cat in zip([c1,c2,c3,c4], CATEGORIES[::-1]):
        cnt = dist_d.get(cat, 0)
        cls, clr = cat_m.get(cat, ('red','#ef4444'))
        with col:
            st.markdown(f"""
            <div class="card stat-tile {cls}" style="padding:20px 14px 16px;">
                <div class="tile-num" style="color:{clr}; font-size:40px;">{cnt}</div>
                <div style="font-size:10px; color:{clr}66; margin-top:2px;">{cnt/N*100:.1f}%</div>
                <div class="tile-label">{cat}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Row 1: Bar + Box
    c1, c2 = st.columns(2)
    with c1:
        colors_v = ['#ef4444','#f59e0b','#3b82f6','#10b981']
        fig1 = go.Figure(go.Bar(
            x=CATEGORIES, y=[dist_d.get(c, 0) for c in CATEGORIES],
            marker=dict(color=colors_v, opacity=.85,
                        line=dict(color='rgba(255,255,255,.08)', width=1)),
            text=[dist_d.get(c, 0) for c in CATEGORIES],
            textposition='outside', textfont=dict(color='#e0e0e0', size=12)
        ))
        fig_layout(fig1, "Distribusi Kategori Kesiapan", 320,
            xaxis=dict(tickfont=dict(color='#666', size=11)),
            yaxis=dict(tickfont=dict(color='#444'),
                       gridcolor='rgba(255,255,255,.04)'))
        st.plotly_chart(fig1, use_container_width=True)

    with c2:
        fig2 = go.Figure()
        for cat, clr in zip(CATEGORIES, colors_v):
            subset = df_demo[df_demo['Verdict']==cat]['M2 Skills']
            if len(subset):
                fig2.add_trace(go.Box(
                    y=subset, name=cat, marker_color=clr,
                    line=dict(color=clr), fillcolor='rgba(255,255,255,0.1)',
                    boxmean=True
                ))
        fig_layout(fig2, "Distribusi M2 Skills per Kategori", 320,
            xaxis=dict(tickfont=dict(color='#666', size=10)),
            yaxis=dict(tickfont=dict(color='#444'),
                       gridcolor='rgba(255,255,255,.04)'),
            legend=dict(font=dict(color='#888'), bgcolor='rgba(0,0,0,0)'))
        st.plotly_chart(fig2, use_container_width=True)

    # Row 2: Radar + Feature Importance
    c1, c2 = st.columns(2)
    with c1:
        avg_by_cat = df_demo.groupby('Verdict')[list(skor_demo.keys())].mean().round(1)
        fig3 = go.Figure()
        for cat, clr in zip(CATEGORIES, colors_v):
            if cat in avg_by_cat.index:
                r_v  = list(avg_by_cat.loc[cat])
                r_v.append(r_v[0])
                th   = list(skor_demo.keys())
                th.append(th[0])
                fig3.add_trace(go.Scatterpolar(
                    r=r_v, theta=th, fill='toself',
                    name=cat, opacity=.55,
                    line=dict(color=clr, width=2)
                ))
        fig3.update_layout(
            title=dict(text="Radar Skor per Kategori",
                       font=dict(family='Syne', color='#e0e0e0', size=14)),
            polar=dict(bgcolor='rgba(255,255,255,.02)',
                radialaxis=dict(range=[0,100],
                    tickfont=dict(color='#444', size=8),
                    gridcolor='rgba(255,255,255,.06)'),
                angularaxis=dict(tickfont=dict(color='#888', size=9))),
            legend=dict(font=dict(color='#888'), bgcolor='rgba(0,0,0,0)'),
            height=380, **PLOTLY_BASE
        )
        st.plotly_chart(fig3, use_container_width=True)

    with c2:
        feat_imp = {
            'M2 Skills'     : 0.053, 'M4 Interest'  : 0.053,
            'M3 Industry'   : 0.052, 'M7 Branding'  : 0.050,
            'M9 Resiliensi' : 0.047, 'M8 Ambisi'    : 0.025,
            'M1 Background' : 0.016, 'M5 Compass'   : 0.013,
            'Frek. Belajar' : 0.010, 'Interview'    : 0.009,
        }
        fi_df = pd.DataFrame(feat_imp.items(), columns=['Fitur','Importance']).sort_values('Importance')
        fig4 = go.Figure(go.Bar(
            x=fi_df['Importance'], y=fi_df['Fitur'], orientation='h',
            marker=dict(color=fi_df['Importance'], colorscale='Purp',
                        line=dict(color='rgba(255,255,255,.06)', width=1)),
            text=[f"{v:.4f}" for v in fi_df['Importance']],
            textposition='outside', textfont=dict(color='#aaa', size=10)
        ))
        fig_layout(
            fig4,
            "Feature Importance (Tanpa Kolom Bocor)",
            380,
            xaxis=dict(
                tickfont=dict(color='#555')
                ),
            yaxis=dict(
                tickfont=dict(color='#aaa')
                )
            )

    # Heatmap
    skor_cols = list(skor_demo.keys())
    corr = df_demo[skor_cols].corr().round(2)
    fig5 = go.Figure(go.Heatmap(
        z=corr.values, x=skor_cols, y=skor_cols,
        colorscale='RdBu', zmid=0,
        text=corr.values.round(2), texttemplate='%{text}',
        textfont=dict(size=10, color='white')
    ))
    fig5.update_layout(title="Heatmap Korelasi Antar Skor Asesmen",
                       height=440, xaxis=dict(tickfont=dict(color='#666', size=10)),
                       yaxis=dict(tickfont=dict(color='#666', size=10)));
    st.plotly_chart(fig5, use_container_width=True)


# ══════════════════════════════════════════════════════════════════
# PAGE: PANDUAN
# ══════════════════════════════════════════════════════════════════
elif page == "ℹ️  Panduan":

    st.markdown('<div class="page-header">ℹ️ Panduan Penggunaan</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Semua yang perlu kamu ketahui tentang sistem ini.</div>', unsafe_allow_html=True)

    # FAQ
    st.markdown('<div class="section-title">❓ Pertanyaan Umum (FAQ)</div>', unsafe_allow_html=True)
    faqs = [
        ("🤔 Apa itu sistem ini?",
         "Sistem klasifikasi kesiapan karir mahasiswa menggunakan Machine Learning (Random Forest & XGBoost) berdasarkan skor asesmen skill M1–M9 dan data akademik."),
        ("📊 Apa itu skor M1–M9?",
         "9 modul asesmen: M1 Background, M2 Skills, M3 Industry, M4 Interest, M5 Compass, M6 Company, M7 Branding, M8 Ambisi, M9 Resiliensi."),
        ("🎯 Bagaimana membaca verdict?",
         "4 kategori: Perlu Persiapan (banyak pengembangan), Hampir Siap (jalur benar), Siap Masuk Industri (siap apply), Sangat Siap (siap penuh)."),
        ("🔄 Kenapa Archetype & Total Score dihapus?",
         "Kedua fitur itu menyebabkan data leakage sehingga model mencapai 100% akurasi yang tidak valid. Dihapus agar model lebih jujur dan generalisasi lebih baik."),
        ("💾 Apakah data saya tersimpan?",
         "Data hanya ada selama sesi browser aktif. Download laporan untuk menyimpan hasilmu secara permanen."),
        ("📱 Bisa diakses di HP?",
         "Ya! Dashboard ini responsive dan dapat diakses dari HP, tablet, maupun laptop."),
    ]
    c1, c2 = st.columns(2)
    for i, (q, a) in enumerate(faqs):
        col = c1 if i % 2 == 0 else c2
        with col:
            st.markdown(f"""
            <div class="card" style="border-top:2px solid rgba(124,58,237,.4);">
                <div style="font-family:'Syne',sans-serif; font-weight:700;
                     font-size:14px; color:#a78bfa; margin-bottom:8px;">{q}</div>
                <div style="font-size:13px; color:#4a4a6a; line-height:1.7;">{a}</div>
            </div>
            """, unsafe_allow_html=True)

    # Modul M1–M9
    st.markdown('<div class="section-title">📋 Penjelasan Modul Asesmen M1–M9</div>', unsafe_allow_html=True)
    moduls_detail = [
        ("M1","Background","#7c3aed","🏫","Latar belakang pendidikan, pengalaman organisasi, dan sertifikasi."),
        ("M2","Skills",    "#0891b2","💻","Kemampuan teknis (hard skills) seperti programming dan tools relevan."),
        ("M3","Industry",  "#059669","🏭","Pemahaman tentang dinamika industri dan tren dunia kerja."),
        ("M4","Interest",  "#dc2626","❤️","Kejelasan minat dan passion terhadap bidang karir yang dituju."),
        ("M5","Compass",   "#d97706","🧭","Kejelasan arah karir dan rencana pengembangan diri jangka panjang."),
        ("M6","Company",   "#7c3aed","🏢","Pengetahuan tentang perusahaan dan preferensi lingkungan kerja."),
        ("M7","Branding",  "#0891b2","✨","Kemampuan personal branding dan komunikasi profesional."),
        ("M8","Ambisi",    "#059669","🎯","Tingkat ambisi, motivasi berprestasi, dan dorongan berkembang."),
        ("M9","Resiliensi","#dc2626","💪","Kemampuan menghadapi tekanan dan adaptasi terhadap perubahan."),
    ]
    c1, c2, c3 = st.columns(3)
    for i, (kode, nm, clr, icon, desc) in enumerate(moduls_detail):
        col = [c1, c2, c3][i % 3]
        with col:
            st.markdown(f"""
            <div class="card" style="border-top:3px solid {clr}; text-align:center;">
                <div style="font-size:28px; margin-bottom:8px;
                     filter:drop-shadow(0 0 8px {clr}88);">{icon}</div>
                <div style="font-family:'Syne',sans-serif; font-weight:800;
                     font-size:20px; color:{clr};">{kode}</div>
                <div style="font-weight:600; font-size:13px;
                     color:#d0d0d8; margin:4px 0 8px;">{nm}</div>
                <div style="font-size:12px; color:#3a3a5a; line-height:1.6;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    # Skala
    st.markdown('<div class="section-title">📏 Skala Penilaian Skor</div>', unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    for col, (rng, clr, icon, lbl, desc, cls) in zip([c1,c2,c3,c4], [
        ("0–49",   "#ef4444","🔴","Perlu Perhatian",  "Segera fokus pengembangan","red"),
        ("50–64",  "#f59e0b","🟡","Perlu Ditingkatkan","Masih ada gap yang perlu diisi","amber"),
        ("65–79",  "#3b82f6","🔵","Cukup Baik",       "Bisa lebih ditingkatkan","blue"),
        ("80–100", "#10b981","🟢","Sangat Baik",       "Pertahankan dan kembangkan","green"),
    ]):
        with col:
            st.markdown(f"""
            <div class="card stat-tile {cls}" style="text-align:center;">
                <span class="tile-icon">{icon}</span>
                <div style="font-family:'Syne',sans-serif; font-size:22px;
                     font-weight:800; color:{clr};">{rng}</div>
                <div style="font-weight:600; font-size:12px;
                     color:#c0c0c8; margin:6px 0 4px;">{lbl}</div>
                <div style="font-size:11px; color:#3a3a5a;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    # Footer
    st.markdown("""
    <br>
    <div style="text-align:center; padding:24px; border-top:1px solid rgba(255,255,255,.06);
         margin-top:16px;">
        <div style="font-size:28px; filter:drop-shadow(0 0 12px rgba(120,80,255,.7));">🎓</div>
        <div style="font-family:'Syne',sans-serif; font-size:15px; font-weight:700;
             background:linear-gradient(135deg,#a78bfa,#2dd4bf);
             -webkit-background-clip:text; -webkit-text-fill-color:transparent;
             margin-top:8px;">
            Sistem Klasifikasi Kesiapan Karir Mahasiswa
        </div>
        <div style="font-size:12px; color:#2a2a3a; margin-top:6px;">
            Kelompok 1 · Data Science Project · © 2024<br>
            Powered by Random Forest & XGBoost Machine Learning
        </div>
    </div>
    """, unsafe_allow_html=True)
