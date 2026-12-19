import os
from datetime import datetime
from html import escape
from zoneinfo import ZoneInfo
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st
import streamlit.components.v1 as components

# ==============================================================================
# KONFIGURASI HALAMAN
# ==============================================================================
st.set_page_config(
    page_title="RetailMine Analytics | Online Retail II",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==============================================================================
# WARM LIGHT ORANGE DESIGN SYSTEM (Nunito + Rounded Panels)
# ==============================================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=Nunito:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Nunito', -apple-system, BlinkMacSystemFont, sans-serif;
        color: #1C1917;
    }

    /* Background halaman utama */
    .stApp {
        background-color: #FAF8F5;
    }

    /* ===================== DARK SIDEBAR NAVIGATION ===================== */
    section[data-testid="stSidebar"] {
        background-color: #161616;
        border-right: 1px solid #262626;
    }
    section[data-testid="stSidebar"] > div {
        padding-top: 1.25rem;
    }
    section[data-testid="stSidebar"] div[data-testid="stVerticalBlock"] {
        gap: 0.2rem;
    }
    [data-testid="stSidebarCollapseButton"] button,
    [data-testid="stSidebarHeader"] button {
        color: #A8A29E !important;
    }

    /* Brand box */
    .sb-brand {
        display: flex;
        align-items: center;
        gap: 12px;
        background-color: #232323;
        border-radius: 18px;
        padding: 14px 16px;
        margin-bottom: 18px;
    }
    .sb-brand .sb-title {
        color: #FAFAF9;
        font-size: 16px;
        font-weight: 800;
        line-height: 1.15;
    }
    .sb-brand .sb-sub {
        color: #A8A29E;
        font-size: 11.5px;
        margin-top: 2px;
    }

    /* Label section (Main / Mining / Evaluation) */
    .nav-section {
        color: #78716C;
        font-size: 12.5px;
        font-weight: 600;
        margin: 0;
        padding: 16px 0 18px 12px;
        line-height: 1.4;
    }

    /* Tombol menu navigasi */
    section[data-testid="stSidebar"] [class*="st-key-nav_"] button {
        background-color: transparent !important;
        border: none !important;
        color: #E7E5E4 !important;
        justify-content: flex-start !important;
        padding: 10px 12px !important;
        border-radius: 12px !important;
        font-weight: 500 !important;
        box-shadow: none !important;
        transition: background-color 150ms ease-out, color 150ms ease-out;
    }
    section[data-testid="stSidebar"] [class*="st-key-nav_"] button > div {
        justify-content: flex-start !important;
        width: 100%;
        gap: 12px;
    }
    section[data-testid="stSidebar"] [class*="st-key-nav_"] button p {
        font-size: 14.5px;
        text-align: left;
    }
    section[data-testid="stSidebar"] [class*="st-key-nav_"] button:focus,
    section[data-testid="stSidebar"] [class*="st-key-nav_"] button:focus-visible,
    section[data-testid="stSidebar"] [class*="st-key-nav_"] button:active {
        outline: none !important;
        box-shadow: none !important;
        border: none !important;
    }
    section[data-testid="stSidebar"] [class*="st-key-nav_"] button:hover {
        background-color: #232323 !important;
        color: #FFFFFF !important;
    }
    /* Menu aktif: latar abu gelap + teks & ikon oranye */
    section[data-testid="stSidebar"] [class*="st-key-nav_"] button[kind="primary"],
    section[data-testid="stSidebar"] [class*="st-key-nav_"] button[data-testid="stBaseButton-primary"] {
        background-color: #262626 !important;
        color: #F97316 !important;
        font-weight: 700 !important;
    }

    /* Kartu CTA di bawah sidebar */
    .st-key-cta_card {
        background-color: #232323;
        border-radius: 18px;
        padding: 16px;
        margin-top: 28px;
    }
    .sb-cta-text {
        color: #D6D3D1;
        font-size: 13px;
        line-height: 1.5;
        margin: 8px 0 10px 0;
    }
    .sb-stats {
        margin-bottom: 14px;
    }
    .sb-stats .meta-row {
        display: flex;
        justify-content: space-between;
        font-family: 'IBM Plex Mono', monospace;
        font-size: 11.5px;
        color: #A8A29E;
        line-height: 1.7;
    }
    .sb-stats .meta-row span:last-child {
        color: #FAFAF9;
        font-weight: 600;
    }
    section[data-testid="stSidebar"] .st-key-cta_cart button {
        background-color: #EA580C !important;
        border: none !important;
        color: #FFFFFF !important;
        border-radius: 12px !important;
        font-weight: 700 !important;
        margin-top: 6px;
    }
    section[data-testid="stSidebar"] .st-key-cta_cart button:hover {
        background-color: #F97316 !important;
        color: #FFFFFF !important;
    }

    /* Kartu definisi metrik Apriori */
    .def-card {
        background-color: #FFFFFF;
        border: 1px solid #E5DFD7;
        border-radius: 22px;
        padding: 16px 18px;
        height: 100%;
        box-shadow: 0 1px 3px rgba(28, 25, 23, 0.04);
    }
    .def-card .def-title {
        font-size: 15px;
        font-weight: 800;
        color: #EA580C;
        margin-bottom: 4px;
    }
    .def-card .def-q {
        font-size: 12px;
        font-weight: 700;
        color: #57534E;
        margin-bottom: 8px;
    }
    .def-card .def-body {
        font-size: 13.5px;
        color: #1C1917;
        line-height: 1.5;
    }
    .def-card .def-ex {
        margin-top: 10px;
        background-color: #FFF7ED;
        border-radius: 12px;
        padding: 8px 10px;
        font-size: 12.5px;
        color: #9A3412;
        line-height: 1.45;
    }

    /* Nota / struk checkout */
    .receipt {
        background-color: #FFFFFF;
        border: 1px dashed #D6CFC7;
        border-radius: 18px;
        padding: 20px 22px;
        font-family: 'IBM Plex Mono', monospace;
        color: #1C1917;
        max-width: 640px;
    }
    .receipt .r-head {
        text-align: center;
        border-bottom: 1px dashed #D6CFC7;
        padding-bottom: 10px;
        margin-bottom: 10px;
    }
    .receipt .r-shop {
        font-family: 'Nunito', sans-serif;
        font-size: 17px;
        font-weight: 800;
    }
    .receipt .r-meta {
        font-size: 11.5px;
        color: #57534E;
        line-height: 1.6;
    }
    .receipt table {
        width: 100%;
        border-collapse: collapse;
        font-size: 12px;
    }
    .receipt th {
        text-align: left;
        color: #57534E;
        font-weight: 600;
        border-bottom: 1px dashed #D6CFC7;
        padding: 6px 4px;
    }
    .receipt table, .receipt tr {
        border: none !important;
        background: transparent !important;
    }
    .receipt th {
        border-top: none !important;
        border-left: none !important;
        border-right: none !important;
    }
    .receipt td {
        border: none !important;
        padding: 6px 4px;
        vertical-align: top;
    }
    .receipt .num {
        text-align: right;
        white-space: nowrap;
    }
    .receipt .src {
        font-size: 10.5px;
        color: #EA580C;
    }
    .receipt .r-total {
        border-top: 1px dashed #D6CFC7;
        margin-top: 8px;
        padding-top: 8px;
        font-size: 12.5px;
    }
    .receipt .r-total .row {
        display: flex;
        justify-content: space-between;
        line-height: 1.8;
    }
    .receipt .r-total .grand {
        font-size: 15px;
        font-weight: 700;
    }
    .receipt .r-foot {
        text-align: center;
        font-size: 11px;
        color: #78716C;
        border-top: 1px dashed #D6CFC7;
        margin-top: 10px;
        padding-top: 10px;
    }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2.5rem;
        max-width: 1380px;
    }

    /* Rounded White Cards untuk Metric, Chart, Expander, Dataframe */
    div[data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #E5DFD7;
        border-radius: 22px;
        padding: 18px 20px;
        box-shadow: 0 1px 3px rgba(28, 25, 23, 0.04);
    }
    div[data-testid="stMetric"] label {
        color: #57534E !important;
        font-size: 12px !important;
        font-weight: 700 !important;
    }
    div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
        font-family: 'IBM Plex Mono', monospace;
        font-size: 25px !important;
        font-weight: 600 !important;
        color: #1C1917 !important;
    }

    /* Highlighted Warm Orange Card */
    .orange-card {
        background-color: #EA580C;
        border: 1px solid #DC4C07;
        color: #FFFFFF;
        border-radius: 22px;
        padding: 18px 20px;
        box-shadow: 0 2px 6px rgba(234, 88, 12, 0.16);
    }
    .orange-card .label {
        font-size: 12px;
        font-weight: 700;
        color: #FFEDD5;
        margin-bottom: 6px;
    }
    .orange-card .value {
        font-family: 'IBM Plex Mono', monospace;
        font-size: 25px;
        font-weight: 600;
        color: #FFFFFF;
        line-height: 1.2;
    }
    .orange-card .sub {
        font-size: 12px;
        color: #FFEDD5;
        margin-top: 6px;
    }

    /* White Bento Card wrapper */
    .bento-card {
        background-color: #FFFFFF;
        border: 1px solid #E5DFD7;
        border-radius: 22px;
        padding: 18px 20px;
        box-shadow: 0 1px 3px rgba(28, 25, 23, 0.04);
        margin-bottom: 14px;
    }

    /* Sidebar Brand & Dataset Metadata Box (Solid, Non-Transparent) */
    .brand-box {
        background-color: #FFFFFF;
        border: 1px solid #E5DFD7;
        border-radius: 22px;
        padding: 16px;
        margin-bottom: 14px;
        box-shadow: 0 1px 3px rgba(28, 25, 23, 0.04);
    }
    .dataset-badge {
        background-color: #FAF8F5;
        border: 1px solid #E5DFD7;
        border-radius: 16px;
        padding: 10px 12px;
        margin-top: 12px;
    }
    .dataset-badge .title {
        font-size: 11px;
        font-weight: 700;
        color: #44403C;
        letter-spacing: 0.3px;
        margin-bottom: 6px;
    }
    .dataset-badge .meta-row {
        display: flex;
        justify-content: space-between;
        font-family: 'IBM Plex Mono', monospace;
        font-size: 11px;
        color: #57534E;
        line-height: 1.55;
    }
    .dataset-badge .meta-row span:last-child {
        color: #1C1917;
        font-weight: 600;
    }

    /* Pill Buttons & Inputs */
    div.stButton > button {
        border-radius: 9999px !important;
        border: 1px solid #D6CFC7 !important;
        font-weight: 600 !important;
    }
    div.stButton > button:hover {
        border-color: #EA580C !important;
        color: #EA580C !important;
    }

    /* Expander & Table styling */
    details {
        background-color: #FFFFFF !important;
        border: 1px solid #E5DFD7 !important;
        border-radius: 22px !important;
        padding: 6px 14px !important;
    }
    div[data-testid="stDataFrame"] {
        background-color: #FFFFFF;
        border: 1px solid #E5DFD7;
        border-radius: 18px;
        padding: 6px;
    }
    .pill-tag {
        display: inline-block;
        background-color: #FFF7ED;
        border: 1px solid #FED7AA;
        color: #C2410C;
        font-size: 12px;
        font-weight: 700;
        padding: 5px 14px;
        border-radius: 9999px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# ANIMASI: TRANSISI HALAMAN & TEKS
# Catatan: setiap halaman memakai nama keyframe sendiri (…0, …1, …2, …3).
# Saat halaman berganti, nama animasi ikut berganti sehingga browser memutar ulang
# animasinya, walaupun Streamlit memakai ulang elemen HTML yang sama.
# ==============================================================================
def build_animation_css(n_pages=4):
    ease = "cubic-bezier(0.22, 1, 0.36, 1)"
    css = []
    for n in range(n_pages):
        css.append(f"""
        @keyframes pageIn{n} {{ from {{ opacity: 0; transform: translateY(16px); }} to {{ opacity: 1; transform: none; }} }}
        @keyframes titleIn{n} {{ from {{ opacity: 0; transform: translateY(12px); filter: blur(6px); }} to {{ opacity: 1; transform: none; filter: blur(0); }} }}
        @keyframes barIn{n} {{ from {{ width: 0; opacity: 0; }} to {{ width: 64px; opacity: 1; }} }}
        @keyframes fadeUp{n} {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: none; }} }}

        .st-key-page_{n} {{ animation: pageIn{n} 0.55s {ease} both; }}
        .st-key-page_{n} h1 {{ animation: titleIn{n} 0.8s {ease} both; }}
        .st-key-page_{n} h1::after {{
            content: ""; display: block; height: 4px; border-radius: 9999px;
            background: linear-gradient(90deg, #EA580C, #FDBA74);
            margin-top: 10px; animation: barIn{n} 0.7s {ease} 0.35s both;
        }}
        .st-key-page_{n} [data-testid="stCaptionContainer"] {{ animation: fadeUp{n} 0.6s {ease} 0.18s both; }}
        .st-key-page_{n} h3 {{ animation: fadeUp{n} 0.6s {ease} 0.12s both; }}
        .st-key-page_{n} div[data-testid="stMetric"] {{ animation: fadeUp{n} 0.6s {ease} both; }}
        .st-key-page_{n} div[data-testid="stColumn"]:nth-child(2) div[data-testid="stMetric"] {{ animation-delay: 0.08s; }}
        .st-key-page_{n} div[data-testid="stColumn"]:nth-child(3) div[data-testid="stMetric"] {{ animation-delay: 0.16s; }}
        """)
    css.append(f"""
        /* Kartu muncul membesar sedikit (rekomendasi, KPI oranye) */
        @keyframes popIn {{ 0% {{ opacity: 0; transform: translateY(14px) scale(0.96); }} 100% {{ opacity: 1; transform: none; }} }}
        .pop-in {{ animation: popIn 0.6s {ease} both; }}

        /* Kartu definisi naik perlahan */
        @keyframes riseIn {{ from {{ opacity: 0; transform: translateY(18px); }} to {{ opacity: 1; transform: none; }} }}
        .rise-in {{ animation: riseIn 0.7s {ease} both; }}

        /* Judul "Recommended Bundles": teks tersingkap dari kiri ke kanan */
        @keyframes wipeIn {{ from {{ clip-path: inset(0 100% 0 0); opacity: 0.2; }} to {{ clip-path: inset(0 0 0 0); opacity: 1; }} }}
        .stApp h3.wipe-in {{ animation: wipeIn 0.9s {ease} both; }}
        .wipe-in .hl {{
            background: linear-gradient(90deg, #EA580C, #F59E0B, #EA580C);
            background-size: 200% auto;
            -webkit-background-clip: text; background-clip: text;
            color: transparent;
            animation: shimmer 2.4s linear 0.9s 1 both;
        }}
        @keyframes shimmer {{ from {{ background-position: 200% center; }} to {{ background-position: 0% center; }} }}

        /* Nota keluar seperti struk yang sedang dicetak */
        @keyframes printIn {{ from {{ clip-path: inset(0 0 100% 0); transform: translateY(-8px); }} to {{ clip-path: inset(0 0 0 0); transform: none; }} }}
        .print-in {{ animation: printIn 1.1s {ease} both; }}

        /* Nama aplikasi di sidebar: kilau sekali saat aplikasi dibuka */
        .sb-brand .sb-title {{
            background: linear-gradient(90deg, #FAFAF9 0%, #FAFAF9 40%, #FDBA74 50%, #FAFAF9 60%, #FAFAF9 100%);
            background-size: 250% auto;
            -webkit-background-clip: text; background-clip: text;
            color: transparent;
            animation: shimmer 2.2s ease-in-out 0.4s 1 both;
        }}

        /* Menu sidebar: geser sedikit saat di-hover */
        section[data-testid="stSidebar"] [class*="st-key-nav_"] button p,
        section[data-testid="stSidebar"] [class*="st-key-nav_"] button [data-testid="stIconMaterial"] {{
            transition: transform 180ms {ease};
        }}
        section[data-testid="stSidebar"] [class*="st-key-nav_"] button:hover p {{ transform: translateX(3px); }}

        /* Hormati pengaturan "kurangi gerakan" di perangkat pengguna */
        @media (prefers-reduced-motion: reduce) {{
            .stApp *, .stApp *::after {{
                animation: none !important;
                transition: none !important;
            }}
            .sb-brand .sb-title {{ color: #FAFAF9; background: none; }}
            .wipe-in .hl {{ color: #EA580C; background: none; }}
        }}
    """)
    return "<style>" + "".join(css) + "</style>"

st.markdown(build_animation_css(), unsafe_allow_html=True)

# ==============================================================================
# HELPER LOAD DATA (Mendukung folder 'output/', 'data/', maupun root '.')
# ==============================================================================
def find_file(filename):
    for folder in ["output", "data", "."]:
        path = os.path.join(folder, filename)
        if os.path.exists(path):
            return path
    return None

@st.cache_data
def load_csv_safe(filename):
    path = find_file(filename)
    if path is None:
        return None
    return pd.read_csv(path)

@st.cache_data
def load_sales_data():
    summary_path = find_file("product_sales_summary.csv")
    if summary_path is not None:
        return pd.read_csv(summary_path), True

    clean_path = find_file("online_retail_clean.csv")
    if clean_path is not None:
        cols = ["invoice", "stock_code", "description", "quantity", "revenue", "country", "year_month"]
        return pd.read_csv(clean_path, usecols=cols), False

    return None, False

def style_plotly(fig, height=350):
    fig.update_layout(
        height=height,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(family="Nunito, sans-serif", color="#1C1917", size=12),
        title_font=dict(size=15, color="#1C1917"),
        margin=dict(l=16, r=16, t=44, b=16),
        xaxis=dict(gridcolor="#EFEAE3", zerolinecolor="#E5DFD7"),
        yaxis=dict(gridcolor="#EFEAE3", zerolinecolor="#E5DFD7"),
    )
    return fig


def sync_item(source_key, target_key):
    """Menyamakan dua selectbox item: nilai dari source_key disalin ke target_key & nilai bersama."""
    value = st.session_state[source_key]
    st.session_state[target_key] = value
    st.session_state["selected_item"] = value


def render_kpi_card(label, value, prefix="", delay=0.0, highlight=False, duration=1.6, height=102):
    """Kartu KPI dengan angka yang menghitung naik (count-up) dari 0 ke nilai akhir.

    Dirender di dalam iframe kecil (components.html) karena st.markdown tidak menjalankan JavaScript.
    Nilai akhir sudah tertulis di HTML, jadi kalau JavaScript gagal angka tetap tampil benar.
    """
    value = float(value) if pd.notna(value) else 0.0
    final_txt = f"{prefix}{value:,.0f}"
    if highlight:
        card_css = "background:#EA580C; border:1px solid #DC4C07; box-shadow:0 2px 6px rgba(234,88,12,0.16);"
        label_color, value_color = "#FFEDD5", "#FFFFFF"
    else:
        card_css = "background:#FFFFFF; border:1px solid #E5DFD7; box-shadow:0 1px 3px rgba(28,25,23,0.04);"
        label_color, value_color = "#57534E", "#1C1917"
    components.html(
        f"""
        <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@600&family=Nunito:wght@700&display=swap" rel="stylesheet">
        <style>
            html, body {{ margin: 0; padding: 0; background: transparent; overflow: hidden; }}
            .card {{
                {card_css}
                box-sizing: border-box;
                margin: 3px 3px 6px 3px;
                border-radius: 22px;
                padding: 18px 20px;
                animation: rise 0.6s cubic-bezier(0.22, 1, 0.36, 1) {delay}s both;
            }}
            .label {{
                font-family: 'Nunito', sans-serif; font-size: 12px; font-weight: 700;
                color: {label_color}; margin-bottom: 6px;
                white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
            }}
            .value {{
                font-family: 'IBM Plex Mono', monospace; font-size: 25px; font-weight: 600;
                color: {value_color}; line-height: 1.2;
                font-variant-numeric: tabular-nums; white-space: nowrap;
            }}
            @keyframes rise {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: none; }} }}
            @media (prefers-reduced-motion: reduce) {{ .card {{ animation: none; }} }}
        </style>
        <div class="card">
            <div class="label">{escape(str(label))}</div>
            <div class="value" id="v">{final_txt}</div>
        </div>
        <script>
            (function () {{
                const el = document.getElementById("v");
                const target = {value!r};
                const prefix = {prefix!r};
                const fmt = new Intl.NumberFormat("en-GB", {{ maximumFractionDigits: 0 }});
                const show = (x) => {{ el.textContent = prefix + fmt.format(Math.round(x)); }};
                if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {{ show(target); return; }}
                const duration = {duration} * 1000, startDelay = {delay} * 1000;
                const ease = (t) => 1 - Math.pow(1 - t, 4);   // easeOutQuart: cepat di awal, melambat di akhir
                show(0);
                setTimeout(() => {{
                    const t0 = performance.now();
                    function tick(now) {{
                        const t = Math.min((now - t0) / duration, 1);
                        show(target * ease(t));
                        if (t < 1) requestAnimationFrame(tick); else show(target);
                    }}
                    requestAnimationFrame(tick);
                }}, startDelay);
            }})();
        </script>
        """,
        height=height,
    )


@st.cache_data
def build_price_map(df):
    """Harga satuan rata-rata per produk = total revenue / total quantity."""
    g = df.groupby("description")[["revenue", "quantity"]].sum()
    g = g[g["quantity"] > 0]
    return (g["revenue"] / g["quantity"]).to_dict()

def receipt_totals(receipt):
    priced = [it for it in receipt["items"] if it["price"] is not None]
    total = sum(it["price"] * it["qty"] for it in priced)
    from_rec = sum(it["price"] * it["qty"] for it in priced if it["source"] == "Rekomendasi Apriori")
    n_rec = sum(1 for it in receipt["items"] if it["source"] == "Rekomendasi Apriori")
    return total, from_rec, n_rec

def render_receipt(receipt):
    rows = ""
    for i, it in enumerate(receipt["items"], start=1):
        price_txt = f"£{it['price']:,.2f}" if it["price"] is not None else "—"
        sub_txt = f"£{it['price'] * it['qty']:,.2f}" if it["price"] is not None else "—"
        rows += (
            f"<tr><td>{i}. {escape(it['name'])}<div class='src'>{escape(it['source'])}</div></td>"
            f"<td class='num'>{it['qty']}</td><td class='num'>{price_txt}</td><td class='num'>{sub_txt}</td></tr>"
        )
    total, from_rec, n_rec = receipt_totals(receipt)
    total_qty = sum(it["qty"] for it in receipt["items"])
    st.markdown(
        f"""
        <div class="receipt print-in">
            <div class="r-head">
                <div class="r-shop">RetailMine Store</div>
                <div class="r-meta">Nota Pembelian (Simulasi)<br>No: {receipt['no']}<br>{receipt['time']}</div>
            </div>
            <table>
                <tr><th>Produk</th><th class="num">Qty</th><th class="num">Harga</th><th class="num">Subtotal</th></tr>
                {rows}
            </table>
            <div class="r-total">
                <div class="row"><span>Total item</span><span>{total_qty}</span></div>
                <div class="row"><span>Dari rekomendasi Apriori</span><span>{n_rec} item · £{from_rec:,.2f}</span></div>
                <div class="row grand"><span>TOTAL</span><span>£{total:,.2f}</span></div>
            </div>
            <div class="r-foot">Harga = rata-rata harga jual produk di dataset (revenue ÷ quantity).<br>
            Terima kasih telah berbelanja · Simulasi, bukan transaksi nyata.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

def receipt_to_text(receipt):
    width = 60
    lines = [
        "RetailMine Store".center(width),
        "Nota Pembelian (Simulasi)".center(width),
        "-" * width,
        f"No    : {receipt['no']}",
        f"Waktu : {receipt['time']}",
        "-" * width,
    ]
    for i, it in enumerate(receipt["items"], start=1):
        price_txt = f"£{it['price']:,.2f}" if it["price"] is not None else "-"
        sub_txt = f"£{it['price'] * it['qty']:,.2f}" if it["price"] is not None else "-"
        lines.append(f"{i}. {it['name']}")
        lines.append(f"   {it['qty']} x {price_txt}".ljust(width - 12) + sub_txt.rjust(12))
        lines.append(f"   [{it['source']}]")
    total, from_rec, n_rec = receipt_totals(receipt)
    lines += [
        "-" * width,
        f"Dari rekomendasi Apriori: {n_rec} item (£{from_rec:,.2f})",
        "TOTAL".ljust(width - 14) + f"£{total:,.2f}".rjust(14),
        "-" * width,
        "Simulasi, bukan transaksi nyata.".center(width),
    ]
    return "\n".join(lines)

df_sales, is_summary = load_sales_data()
df_rfm = load_csv_safe("rfm_clustered.csv")
df_eval = load_csv_safe("clustering_evaluation.csv")
df_k = load_csv_safe("k_selection_metrics.csv")
df_pca = load_csv_safe("pca_variance.csv")
df_rules = load_csv_safe("apriori_rules.csv")
df_sup_tune = load_csv_safe("apriori_support_tuning.csv")

# ==============================================================================
# SIDEBAR
# ==============================================================================
NAV_SECTIONS = [
    ("Main", [
        ("Product & Sales Explorer", ":material/storefront:"),
    ]),
    ("Mining", [
        ("Apriori Product Recommender", ":material/shopping_basket:"),
        ("RFM Customer Segmentation", ":material/groups:"),
    ]),
    ("Evaluation", [
        ("Methodology & Algorithm Performance", ":material/insights:"),
    ]),
]

if "page" not in st.session_state:
    st.session_state["page"] = "Product & Sales Explorer"

def go_to(target_page):
    st.session_state["page"] = target_page

with st.sidebar:
    n_cust = f"{len(df_rfm):,}" if df_rfm is not None else "5,838"
    n_rules = f"{len(df_rules):,}" if df_rules is not None else "302"

    # Brand box (logo + nama aplikasi)
    st.markdown(
        """
        <div class="sb-brand">
            <svg width="38" height="38" viewBox="0 0 38 38" xmlns="http://www.w3.org/2000/svg">
                <rect width="38" height="38" rx="10" fill="#EA580C"/>
                <rect x="9" y="20" width="5" height="9" rx="1.5" fill="#FFFFFF"/>
                <rect x="16.5" y="14" width="5" height="15" rx="1.5" fill="#FFFFFF"/>
                <rect x="24" y="9" width="5" height="20" rx="1.5" fill="#FFEDD5"/>
            </svg>
            <div>
                <div class="sb-title">RetailMine<br>Analytics</div>
                <div class="sb-sub">Online Retail II Unsupervised</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Menu navigasi per section, dengan ikon & penanda halaman aktif
    nav_idx = 0
    for section_label, items in NAV_SECTIONS:
        st.markdown(f'<div class="nav-section">{section_label}</div>', unsafe_allow_html=True)
        for item_label, item_icon in items:
            st.button(
                item_label,
                icon=item_icon,
                key=f"nav_{nav_idx}",
                type="primary" if st.session_state["page"] == item_label else "secondary",
                on_click=go_to,
                args=(item_label,),
                use_container_width=True,
            )
            nav_idx += 1

    st.markdown(
        '<div class="nav-section" style="font-weight:500; line-height:1.5; padding-top:22px;">'
        'Metode: K-Medoids (PAM), PCA, Apriori &middot; K-Means sebagai pembanding</div>',
        unsafe_allow_html=True,
    )

    # Kartu CTA di bagian bawah sidebar
    with st.container(key="cta_card"):
        st.markdown(
            f"""
            <div style="color:#F97316; font-size:20px; line-height:1;">🛒</div>
            <div class="sb-cta-text">Coba simulasi keranjang belanja dan lihat rekomendasi produk otomatis dari Apriori.</div>
            <div class="sb-stats">
                <div class="meta-row"><span>Clean rows</span><span>997,363</span></div>
                <div class="meta-row"><span>Customers</span><span>{n_cust}</span></div>
                <div class="meta-row"><span>Apriori rules</span><span>{n_rules}</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button(
            "Coba Simulasi",
            icon=":material/add:",
            key="cta_cart",
            on_click=go_to,
            args=("Apriori Product Recommender",),
            use_container_width=True,
        )

page = st.session_state["page"]

# ==============================================================================
# HALAMAN 1: PRODUCT & SALES EXPLORER
# ==============================================================================
if page == "Product & Sales Explorer":
    with st.container(key="page_0"):
        h_left, h_right = st.columns([4, 1])
        with h_left:
            st.title("Product & Sales Explorer")
            st.caption("Explore revenue trends, country distribution, and top-performing SKUs across Online Retail II")
        with h_right:
            st.markdown('<div style="text-align:right; padding-top:14px;"><span class="pill-tag">Unsupervised Mining</span></div>', unsafe_allow_html=True)

        if df_sales is None:
            st.error("File `product_sales_summary.csv` atau `online_retail_clean.csv` belum ditemukan.")
            st.stop()

        # Filter Card
        with st.container():
            f1, f2, f3, f4 = st.columns([2.2, 1.5, 1.0, 1.2])
            with f1:
                keyword = st.text_input("Product Keyword Search", placeholder="e.g. TEACUP, CHRISTMAS, JUMBO BAG...")
            with f2:
                countries = ["All Countries"] + sorted(df_sales["country"].dropna().unique().tolist())
                selected_country = st.selectbox("Country", countries)
            with f3:
                top_n = st.selectbox("Top-N", [10, 15, 20, 30], index=0)
            with f4:
                sort_by = st.selectbox("Sort By", ["Revenue (£)", "Quantity Sold"])

            months = sorted(df_sales["year_month"].dropna().unique().tolist())
            if len(months) >= 2:
                start_m, end_m = st.select_slider("Month Range", options=months, value=(months[0], months[-1]))
                mask_m = (df_sales["year_month"] >= start_m) & (df_sales["year_month"] <= end_m)
            else:
                mask_m = pd.Series(True, index=df_sales.index)

        df_filt = df_sales[mask_m].copy()
        if selected_country != "All Countries":
            df_filt = df_filt[df_filt["country"] == selected_country]
        if keyword.strip():
            df_filt = df_filt[df_filt["description"].str.contains(keyword.strip().upper(), na=False)]

        # Row 1: 4 KPI Cards (Kartu ke-4 menggunakan Warm Orange Accent)
        k1, k2, k3, k4 = st.columns(4)
        if not is_summary and "invoice" in df_filt.columns:
            lbl_4, val_4 = "Total Invoices", df_filt["invoice"].nunique()
        else:
            lbl_4, val_4 = "Active Countries", df_filt["country"].nunique()
        with k1:
            render_kpi_card("Total Revenue", df_filt["revenue"].sum(), prefix="£", delay=0.00)
        with k2:
            render_kpi_card("Total Quantity Sold", df_filt["quantity"].sum(), delay=0.08)
        with k3:
            render_kpi_card("Unique Products", df_filt["stock_code"].nunique(), delay=0.16)
        with k4:
            render_kpi_card(lbl_4, val_4, delay=0.24, highlight=True)

        st.write("")

        # Row 2: Monthly Revenue Trend & Top 10 Countries
        c_left, c_right = st.columns([1.4, 1])
        with c_left:
            monthly = df_filt.groupby("year_month", as_index=False)["revenue"].sum().sort_values("year_month")
            fig_trend = px.area(
                monthly, x="year_month", y="revenue", markers=True,
                title="Monthly Revenue Trend (£)",
                labels={"year_month": "Month", "revenue": "Revenue (£)"},
                color_discrete_sequence=["#EA580C"],
            )
            fig_trend.update_traces(line=dict(width=2.5), fillcolor="rgba(234, 88, 12, 0.14)")
            st.plotly_chart(style_plotly(fig_trend, height=360), use_container_width=True)

        with c_right:
            top_c = (
                df_filt.groupby("country", as_index=False)["revenue"]
                .sum()
                .nlargest(10, "revenue")
                .sort_values("revenue")
            )
            fig_c = px.bar(
                top_c, x="revenue", y="country", orientation="h",
                title="Top 10 Countries by Revenue (£)",
                labels={"revenue": "Revenue (£)", "country": "Country"},
                color_discrete_sequence=["#FB923C"],
            )
            st.plotly_chart(style_plotly(fig_c, height=360), use_container_width=True)

        # Row 3: Top-N Best-Selling Products
        sort_col = "revenue" if sort_by == "Revenue (£)" else "quantity"
        top_prod = (
            df_filt.groupby(["stock_code", "description"], as_index=False)
            .agg(quantity=("quantity", "sum"), revenue=("revenue", "sum"))
            .nlargest(top_n, sort_col)
        )

        st.subheader(f"Top {top_n} Best-Selling Products")
        col_bar, col_tbl = st.columns([1, 1.25])
        with col_bar:
            fig_prod = px.bar(
                top_prod.sort_values(sort_col),
                x=sort_col, y="description", orientation="h",
                hover_data=["stock_code", "quantity", "revenue"],
                labels={"description": "", "revenue": "Revenue (£)", "quantity": "Quantity"},
                color_discrete_sequence=["#EA580C"],
            )
            st.plotly_chart(style_plotly(fig_prod, height=max(360, top_n * 28)), use_container_width=True)

        with col_tbl:
            st.dataframe(
                top_prod.rename(columns={
                    "stock_code": "StockCode",
                    "description": "Description",
                    "quantity": "Qty",
                    "revenue": "Revenue (£)",
                }),
                use_container_width=True,
                hide_index=True,
                height=max(360, top_n * 28),
            )

# ==============================================================================
# HALAMAN 2: APRIORI PRODUCT RECOMMENDER
# ==============================================================================
elif page == "Apriori Product Recommender":
    with st.container(key="page_1"):
        st.title("Apriori Product Recommender")
        st.caption("Interactive market basket rule explorer with Support, Confidence & Lift filtering")

        if df_rules is None:
            st.error("File `apriori_rules.csv` belum ditemukan.")
            st.stop()

        # --- PENGERTIAN SINGKAT SUPPORT, CONFIDENCE & LIFT ---
        d1, d2, d3 = st.columns(3)
        with d1:
            st.markdown(
                """
                <div class="def-card rise-in" style="animation-delay:0.05s;">
                    <div class="def-title">Support</div>
                    <div class="def-q">Seberapa sering dibeli bersamaan?</div>
                    <div class="def-body">Persentase transaksi yang memuat <b>Item A dan Item B sekaligus</b>,
                    dari seluruh transaksi. Makin besar, makin umum pasangan produk ini.</div>
                    <div class="def-ex">Contoh: support 0,02 = 2 dari setiap 100 transaksi berisi kedua produk.</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with d2:
            st.markdown(
                """
                <div class="def-card rise-in" style="animation-delay:0.13s;">
                    <div class="def-title">Confidence</div>
                    <div class="def-q">Kalau beli A, seberapa besar peluang beli B?</div>
                    <div class="def-body">Dari semua transaksi yang memuat <b>Item A</b>, berapa persen yang
                    <b>juga memuat Item B</b>. Makin tinggi, makin bisa diandalkan rekomendasinya.</div>
                    <div class="def-ex">Contoh: confidence 35% = 35 dari 100 pembeli A juga membeli B.</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with d3:
            st.markdown(
                """
                <div class="def-card rise-in" style="animation-delay:0.21s;">
                    <div class="def-title">Lift</div>
                    <div class="def-q">Apakah A benar-benar mendorong pembelian B?</div>
                    <div class="def-body">Membandingkan peluang membeli B saat A ada di keranjang dengan peluang
                    membeli B secara umum. <b>Lift &gt; 1</b> = saling mendorong, <b>= 1</b> = tidak berhubungan,
                    <b>&lt; 1</b> = jarang dibeli bersama.</div>
                    <div class="def-ex">Contoh: lift 7× = pembeli A 7 kali lebih mungkin membeli B dibanding pelanggan rata-rata.</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.write("")

        # Batas slider support mengikuti data rules (rules sudah ditambang dengan min_support = 0.02,
        # jadi slider hanya bisa MENYARING ke atas, tidak bisa memunculkan rules di bawah 0.02)
        sup_min = float(df_rules["support"].min())
        sup_max = float(df_rules["support"].max())
        sup_lo = round(sup_min - 0.0005, 3) if sup_min > 0.0005 else 0.0
        sup_hi = round(sup_max + 0.0005, 3)

        # --- PILIHAN ITEM YANG TERHUBUNG (atas & simulasi keranjang) ---
        # "selected_item" = nilai bersama yang disimpan permanen di session_state.
        # Dua selectbox (item_top & item_cart) selalu diisi dari nilai ini, dan saat salah satunya
        # diganti, callback sync_item menyalin nilainya ke selectbox lain.
        item_list = sorted(df_rules["antecedents_str"].unique().tolist())
        if st.session_state.get("selected_item") not in item_list:
            st.session_state["selected_item"] = item_list[0]
        for _k in ("item_top", "item_cart"):
            if st.session_state.get(_k) not in item_list:
                st.session_state[_k] = st.session_state["selected_item"]
        selected_item = st.session_state["selected_item"]

        c1, c2, c3, c4 = st.columns([2.2, 1, 1, 1])
        with c1:
            st.selectbox(
                "Select Item A (Antecedent)",
                item_list,
                key="item_top",
                on_change=sync_item,
                args=("item_top", "item_cart"),
            )
        with c2:
            min_sup = st.slider(
                "Min Support", sup_lo, sup_hi, sup_lo, 0.001, format="%.3f",
                help="Proporsi transaksi yang memuat Item A dan Item B sekaligus. "
                     "Rules ditambang dengan min_support = 0.02, jadi nilai di bawah itu tidak menambah rules.",
            )
        with c3:
            min_conf = st.slider("Min Confidence", 0.10, 1.00, 0.30, 0.05)
        with c4:
            min_lift = st.slider("Min Lift", 1.0, float(df_rules["lift"].max()), 1.5, 0.5)

        rec = df_rules[
            (df_rules["antecedents_str"] == selected_item)
            & (df_rules["support"] >= min_sup)
            & (df_rules["confidence"] >= min_conf)
            & (df_rules["lift"] >= min_lift)
        ].sort_values(["lift", "confidence"], ascending=[False, False])

        if rec.empty:
            st.warning("Tidak ada rekomendasi yang memenuhi ambang batas Support/Confidence/Lift saat ini.")
        else:
            st.markdown(
                f'<h3 class="wipe-in">Recommended Bundles for: <span class="hl">{escape(selected_item)}</span></h3>',
                unsafe_allow_html=True,
            )
            cols = st.columns(min(3, len(rec)))
            for idx, (_, row) in enumerate(rec.head(3).iterrows()):
                with cols[idx]:
                    if idx == 0:
                        st.markdown(
                            f"""
                            <div class="orange-card pop-in" style="animation-delay:0.10s;">
                                <div class="label">Top Recommendation #1</div>
                                <div style="font-size:15px; font-weight:700; margin-bottom:10px;">{row['consequents_str']}</div>
                                <div class="sub">Conf: <b>{row['confidence']*100:.1f}%</b> &nbsp;|&nbsp; Lift: <b>{row['lift']:.2f}x</b></div>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )
                    else:
                        st.markdown(
                            f"""
                            <div class="bento-card pop-in" style="animation-delay:{0.10 + idx * 0.09:.2f}s;">
                                <div style="font-size:11px; font-weight:700; color:#57534E; margin-bottom:6px;">Recommendation #{idx + 1}</div>
                                <div style="font-size:15px; font-weight:700; color:#1C1917; margin-bottom:10px;">{row['consequents_str']}</div>
                                <div style="font-family:'IBM Plex Mono',monospace; font-size:12px; color:#EA580C; font-weight:600;">
                                    Conf: {row['confidence']*100:.1f}% &nbsp;|&nbsp; Lift: {row['lift']:.2f}x
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )

            st.dataframe(
                rec.rename(columns={
                    "antecedents_str": "Item A (Antecedent)",
                    "consequents_str": "Item B (Consequent)",
                    "support": "Support",
                    "confidence": "Confidence",
                    "lift": "Lift",
                }).style.format({"Support": "{:.4f}", "Confidence": "{:.2%}", "Lift": "{:.2f}"}),
                use_container_width=True,
                hide_index=True,
            )

            with st.expander("How Apriori Works (Support, Confidence & Lift)"):
                top_row = rec.iloc[0]
                st.markdown(
                    f"""
                    - **Top Rule:** Buying **{top_row['antecedents_str']}** strongly associates with buying **{top_row['consequents_str']}**.
                    - **Support ({top_row['support']:.2%}):** Proportion of all baskets containing both items together.
                    - **Confidence ({top_row['confidence']:.2%}):** Probability of purchasing Item B given Item A is in the basket.
                    - **Lift ({top_row['lift']:.2f}x):** Purchasing Item A increases the likelihood of buying Item B by **{top_row['lift']:.2f}x** compared to random chance.
                    """
                )

        # --- SIMULASI KERANJANG MARKETPLACE ---
        st.divider()
        st.subheader("Simulasi Keranjang Marketplace")
        st.caption("Simulasikan pengalaman belanja: tambahkan produk ke keranjang lalu lihat penawaran produk pelengkap otomatis dari Apriori.")

        if "cart" not in st.session_state:
            st.session_state["cart"] = []
        if "cart_source" not in st.session_state:
            st.session_state["cart_source"] = {}

        price_map = build_price_map(df_sales) if df_sales is not None else {}

        st.selectbox(
            "Pilih Produk untuk Keranjang",
            item_list,
            key="item_cart",
            on_change=sync_item,
            args=("item_cart", "item_top"),
            help="Terhubung dengan pilihan 'Select Item A' di bagian atas: mengganti salah satunya akan mengganti keduanya.",
        )

        b_col1, b_col2, b_col3 = st.columns([2, 1, 1])
        with b_col1:
            if st.button(f"🛒 Beli / Tambah '{selected_item}' ke Keranjang", use_container_width=True):
                if selected_item not in st.session_state["cart"]:
                    st.session_state["cart"].append(selected_item)
                    st.session_state["cart_source"][selected_item] = "Dipilih pelanggan"
                    st.session_state.pop("receipt", None)
                    st.rerun()
        with b_col2:
            checkout_clicked = st.button("✅ Checkout (Simulasi)", use_container_width=True, disabled=len(st.session_state["cart"]) == 0)
        with b_col3:
            if st.button("🗑️ Kosongkan Keranjang", use_container_width=True, disabled=len(st.session_state["cart"]) == 0):
                st.session_state["cart"] = []
                st.session_state["cart_source"] = {}
                st.rerun()

        # Checkout -> buat nota, simpan di session_state, lalu kosongkan keranjang
        if checkout_clicked and st.session_state["cart"]:
            now = datetime.now(ZoneInfo("Asia/Jakarta"))
            items = []
            for name in st.session_state["cart"]:
                price = price_map.get(name)
                items.append({
                    "name": name,
                    "qty": 1,
                    "price": price,
                    "source": st.session_state["cart_source"].get(name, "Dipilih pelanggan"),
                })
            st.session_state["receipt"] = {
                "no": f"SIM-{now:%Y%m%d-%H%M%S}",
                "time": f"{now:%d/%m/%Y %H:%M:%S} WIB",
                "items": items,
            }
            st.session_state["cart"] = []
            st.session_state["cart_source"] = {}
            st.rerun()

        # Tampilkan nota jika sudah checkout
        if "receipt" in st.session_state:
            receipt = st.session_state["receipt"]
            st.success(f"Checkout berhasil! Berikut nota pembelian simulasi **{receipt['no']}**.")
            render_receipt(receipt)

            r1, r2, _ = st.columns([1, 1, 2])
            with r1:
                st.download_button(
                    "⬇️ Unduh Nota (.txt)",
                    data=receipt_to_text(receipt),
                    file_name=f"nota_{receipt['no']}.txt",
                    mime="text/plain",
                    use_container_width=True,
                )
            with r2:
                if st.button("Tutup Nota", use_container_width=True):
                    st.session_state.pop("receipt", None)
                    st.rerun()

        if st.session_state["cart"]:
            cart_left, cart_right = st.columns([1, 1.4])
            with cart_left:
                cart_rows = ""
                for idx_c, item_c in enumerate(st.session_state["cart"], start=1):
                    p = price_map.get(item_c)
                    p_txt = f"£{p:,.2f}" if p is not None else "—"
                    src = st.session_state["cart_source"].get(item_c, "")
                    tag = ' <span style="font-size:11px; color:#EA580C;">(rekomendasi)</span>' if src == "Rekomendasi Apriori" else ""
                    cart_rows += (
                        f'<div style="display:flex; justify-content:space-between; gap:10px; font-size:14px; margin-bottom:6px;">'
                        f'<span>{idx_c}. <b>{escape(item_c)}</b>{tag}</span>'
                        f'<span style="font-family:\'IBM Plex Mono\',monospace; white-space:nowrap;">{p_txt}</span></div>'
                    )
                st.markdown(
                    f"""
                    <div class="bento-card">
                        <div style="font-size:12px; font-weight:700; color:#EA580C; margin-bottom:10px;">
                            KERANJANG BELANJA ({len(st.session_state["cart"])} ITEM)
                        </div>
                        {cart_rows}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            with cart_right:
                upsell = df_rules[
                    (df_rules["antecedents_str"].isin(st.session_state["cart"]))
                    & (~df_rules["consequents_str"].isin(st.session_state["cart"]))
                ].sort_values(["lift", "confidence"], ascending=[False, False]).drop_duplicates(subset=["consequents_str"])

                st.markdown("**Apakah Anda ingin menambahkan produk ini juga?**")
                if upsell.empty:
                    st.info("Semua produk rekomendasi utama sudah ada di keranjang Anda.")
                else:
                    for u_idx, (_, u_row) in enumerate(upsell.head(4).iterrows()):
                        u_c1, u_c2 = st.columns([3, 1])
                        with u_c1:
                            st.write(f"• **{u_row['consequents_str']}** *(Confidence {u_row['confidence']*100:.1f}%, Lift {u_row['lift']:.2f}x)*")
                        with u_c2:
                            if st.button("+ Tambahkan", key=f"add_upsell_{u_idx}_{u_row['consequents_str']}"):
                                st.session_state["cart"].append(u_row["consequents_str"])
                                st.session_state["cart_source"][u_row["consequents_str"]] = "Rekomendasi Apriori"
                                st.rerun()
        elif "receipt" not in st.session_state:
            st.info("Keranjang masih kosong. Pilih produk di atas lalu klik **Beli / Tambah ke Keranjang** untuk melihat simulasi rekomendasi marketplace.")

# ==============================================================================
# HALAMAN 3: RFM CUSTOMER SEGMENTATION
# ==============================================================================
elif page == "RFM Customer Segmentation":
    with st.container(key="page_2"):
        st.title("RFM Customer Segmentation")
        st.caption("K-Medoids (PAM, k = 4) segmentation of 5,838 customers on Z-score RFM, shown on a 2D PCA projection")

        if df_rfm is None:
            st.error("File `rfm_clustered.csv` belum ditemukan.")
            st.stop()

        SEG_ORDER = ["Champions", "Active Regulars", "At Risk", "Hibernating / Lost"]
        SEG_COLORS = {
            "Champions": "#0D9488",
            "Active Regulars": "#2563EB",
            "At Risk": "#EA580C",
            "Hibernating / Lost": "#64748B",
        }
        seg_order = [s for s in SEG_ORDER if s in df_rfm["Segment"].unique()] + sorted(
            s for s in df_rfm["Segment"].unique() if s not in SEG_ORDER
        )

        col_a, col_b = st.columns([1.2, 2])
        with col_a:
            algo_choice = st.radio(
                "Clustering Algorithm View",
                ["K-Medoids (Segment Label)", "Cluster_KMedoids (Raw ID)", "Cluster_KMeans (Pembanding)"],
            )
        with col_b:
            selected_segs = st.multiselect("Filter Segments", seg_order, default=seg_order)

        df_rfm_filt = df_rfm[df_rfm["Segment"].isin(selected_segs)].copy()
        if algo_choice == "K-Medoids (Segment Label)":
            color_col = "Segment"
        elif algo_choice == "Cluster_KMedoids (Raw ID)":
            df_rfm_filt["Cluster_KMedoids_Str"] = "Cluster " + df_rfm_filt["Cluster_KMedoids"].astype(str)
            color_col = "Cluster_KMedoids_Str"
        else:
            df_rfm_filt["Cluster_KMeans_Str"] = "Cluster " + df_rfm_filt["Cluster_KMeans"].astype(str)
            color_col = "Cluster_KMeans_Str"

        palette = ["#EA580C", "#0D9488", "#2563EB", "#D97706"]
        fig_pca = px.scatter(
            df_rfm_filt,
            x="PC1", y="PC2", color=color_col,
            hover_data=["customer_id", "Recency", "Frequency", "Monetary"],
            opacity=0.75,
            color_discrete_sequence=palette,
            color_discrete_map=SEG_COLORS if color_col == "Segment" else None,
            category_orders={"Segment": seg_order, color_col: sorted(df_rfm_filt[color_col].unique().tolist())}
            if color_col != "Segment" else {"Segment": seg_order},
            title=f"2D PCA Cluster Scatter Plot ({algo_choice})",
        )
        st.plotly_chart(style_plotly(fig_pca, height=460), use_container_width=True)

        st.subheader("Segment Profile & Recommended Marketing Strategy")
        profile_tbl = (
            df_rfm_filt.groupby("Segment", as_index=False)
            .agg(
                Customers=("customer_id", "count"),
                Avg_Recency_Days=("Recency", "mean"),
                Avg_Frequency=("Frequency", "mean"),
                Avg_Monetary_GBP=("Monetary", "mean"),
            )
            .sort_values("Avg_Monetary_GBP", ascending=False)
        )

        strategy_map = {
            "Champions": "VIP early access, exclusive rewards & retention perks.",
            "Active Regulars": "Frequency-building & Apriori cross-sell bundling to grow basket size.",
            "At Risk": "Targeted win-back offers & personalised reminders before they lapse.",
            "Hibernating / Lost": "Low-cost automated seasonal reactivation campaigns.",
        }
        profile_tbl["Recommended Action"] = profile_tbl["Segment"].map(lambda s: strategy_map.get(s, "Targeted promotional campaign."))

        st.dataframe(
            profile_tbl.style.format({
                "Customers": "{:,}",
                "Avg_Recency_Days": "{:.1f}",
                "Avg_Frequency": "{:.2f}",
                "Avg_Monetary_GBP": "£{:,.2f}",
            }),
            use_container_width=True,
            hide_index=True,
        )

        # --- TAMBAHAN VISUALISASI NOTEBOOK: PARETO 80/20, SPEARMAN & PROFIL RFM ---
        st.divider()
        p_left, p_right = st.columns([1.3, 1])
        with p_left:
            rfm_sorted = df_rfm.sort_values("Monetary", ascending=False).reset_index(drop=True)
            rfm_sorted["cum_cust_pct"] = (rfm_sorted.index + 1) / len(rfm_sorted) * 100
            rfm_sorted["cum_rev_pct"] = rfm_sorted["Monetary"].cumsum() / rfm_sorted["Monetary"].sum() * 100
            pareto_sample = rfm_sorted.iloc[:: max(1, len(rfm_sorted) // 120)].copy()

            fig_pareto = go.Figure()
            fig_pareto.add_trace(
                go.Scatter(
                    x=pareto_sample["cum_cust_pct"],
                    y=pareto_sample["cum_rev_pct"],
                    mode="lines",
                    fill="tozeroy",
                    fillcolor="rgba(234, 88, 12, 0.14)",
                    line=dict(color="#EA580C", width=2.5),
                    name="Kumulatif Omzet (%)",
                )
            )
            fig_pareto.add_hline(y=80, line_dash="dash", line_color="#0D9488", annotation_text="Target 80% Omzet")
            fig_pareto.update_layout(
                title="Kurva Pareto 80/20 Konsentrasi Omzet Pelanggan",
                xaxis_title="% Pelanggan Teratas",
                yaxis_title="% Kumulatif Omzet",
            )
            st.plotly_chart(style_plotly(fig_pareto, height=340), use_container_width=True)

        with p_right:
            corr_mat = df_rfm[["Recency", "Frequency", "Monetary"]].corr(method="spearman").round(3)
            fig_corr = px.imshow(
                corr_mat,
                text_auto=".3f",
                color_continuous_scale=["#0D9488", "#FAF8F5", "#EA580C"],
                zmin=-1, zmax=1,
                title="Korelasi Spearman (Recency, Frequency, Monetary)",
            )
            st.plotly_chart(style_plotly(fig_corr, height=340), use_container_width=True)

        st.subheader("Distribusi Profil Segmen (Recency, Frequency, Monetary)")
        seg_med = (
            df_rfm_filt.groupby("Segment", as_index=False)[["Recency", "Frequency", "Monetary"]]
            .median()
            .sort_values("Monetary", ascending=False)
        )
        b1, b2, b3 = st.columns(3)
        with b1:
            fig_r = px.bar(
                seg_med, x="Segment", y="Recency", text_auto=".1f",
                title="Median Recency (Hari)",
                color="Segment", color_discrete_map=SEG_COLORS,
                category_orders={"Segment": seg_order},
            )
            fig_r.update_layout(showlegend=False)
            st.plotly_chart(style_plotly(fig_r, height=300), use_container_width=True)
        with b2:
            fig_f = px.bar(
                seg_med, x="Segment", y="Frequency", text_auto=".1f",
                title="Median Frequency (Transaksi)",
                color="Segment", color_discrete_map=SEG_COLORS,
                category_orders={"Segment": seg_order},
            )
            fig_f.update_layout(showlegend=False)
            st.plotly_chart(style_plotly(fig_f, height=300), use_container_width=True)
        with b3:
            fig_m = px.bar(
                seg_med, x="Segment", y="Monetary", text_auto=",.0f",
                title="Median Monetary (£)",
                color="Segment", color_discrete_map=SEG_COLORS,
                category_orders={"Segment": seg_order},
            )
            fig_m.update_layout(showlegend=False)
            st.plotly_chart(style_plotly(fig_m, height=300), use_container_width=True)

# ==============================================================================
# HALAMAN 4: METHODOLOGY & ALGORITHM PERFORMANCE
# ==============================================================================
elif page == "Methodology & Algorithm Performance":
    with st.container(key="page_3"):
        st.title("Methodology & Algorithm Performance")
        st.caption("Elbow curves, Silhouette & Davies-Bouldin scores, PCA explained variance & Apriori metrics")

        # --- 1. RINGKASAN KUALITAS DATA (DI ATAS SENDIRI) ---
        with st.expander("Ringkasan Kualitas Data: Missing Value, Outlier & Skewness", expanded=True):
            q1, q2, q3 = st.columns(3)
            with q1:
                st.markdown("**1. Missing Value (Mentah vs Bersih)**")
                df_mv = pd.DataFrame([
                    {"Variabel": "description", "Mentah": "4.382 (0,41%)", "Bersih": "0 (0,00%)"},
                    {"Variabel": "customer_id", "Mentah": "243.007 (22,77%)", "Bersih": "226.754 (22,74%)"},
                    {"Variabel": "invoice, stock_code, qty, price, revenue", "Mentah": "0 (0,00%)", "Bersih": "0 (0,00%)"},
                ])
                st.dataframe(df_mv, use_container_width=True, hide_index=True)

            with q2:
                st.markdown("**2. Penanganan Outlier (Aturan Median & RFM)**")
                df_out = pd.DataFrame([
                    {"Kategori Outlier": "Harga Ekstrem (>100× median)", "Jumlah": "9 baris", "Tindakan": "Dibuang (salah input)"},
                    {"Kategori Outlier": "Harga Menengah (10×–100× median)", "Jumlah": "757 baris", "Tindakan": "Ditandai (price_outlier)"},
                    {"Kategori Outlier": "Outlier Pelanggan (RFM)", "Jumlah": "Seluruh 5.838 akun", "Tindakan": "Z-score + K-Medoids (medoid tahan outlier)"},
                ])
                st.dataframe(df_out, use_container_width=True, hide_index=True)

            with q3:
                st.markdown("**3. Nilai Skewness**")
                df_skew = pd.DataFrame([
                    {"Variabel": "quantity", "Mean vs Med": "10,83 vs 4,00", "Interpretasi": "Right-Skewed"},
                    {"Variabel": "price (£)", "Mean vs Med": "3,32 vs 2,10", "Interpretasi": "Right-Skewed"},
                    {"Variabel": "revenue (£)", "Mean vs Med": "19,11 vs 10,00", "Interpretasi": "Right-Skewed"},
                ])
                st.dataframe(df_skew, use_container_width=True, hide_index=True)

        # --- 2. AUDIT TRAIL PEMBERSIHAN DATA ---
        with st.expander("Audit Trail Pembersihan Data (1.067.371 → 997.363 Baris)", expanded=True):
            st.caption("Ringkasan 70.008 baris yang disaring agar data transaksi bebas duplikat, pembatalan, dan kode non-produk.")
            df_audit = pd.DataFrame([
                {"Tahap Pembersihan": "0. Data Mentah (2 Sheet)", "Baris Tersisa": "1.067.371", "Dibuang": "—", "Alasan Pembersihan": "Gabungan data transaksi 2009–2010 & 2010–2011"},
                {"Tahap Pembersihan": "1. Hapus Duplikat", "Baris Tersisa": "1.033.036", "Dibuang": "34.335", "Alasan Pembersihan": "Menghapus baris identik agar transaksi tidak terhitung ganda"},
                {"Tahap Pembersihan": "2. Buang Invoice 'A'", "Baris Tersisa": "1.033.030", "Dibuang": "6", "Alasan Pembersihan": "Penyesuaian utang macet (bad debt), bukan belanja pelanggan"},
                {"Tahap Pembersihan": "3a. Pisahkan Invoice 'C'", "Baris Tersisa": "1.013.926", "Dibuang": "19.104", "Alasan Pembersihan": "Transaksi pembatalan/retur dipisahkan dari penjualan"},
                {"Tahap Pembersihan": "3b. Buang Penjualan Dibatalkan", "Baris Tersisa": "1.007.835", "Dibuang": "6.091", "Alasan Pembersihan": "Penjualan awal yang berpasangan dengan invoice pembatalan 'C'"},
                {"Tahap Pembersihan": "4. Buang Kode Non-Produk", "Baris Tersisa": "1.003.336", "Dibuang": "4.499", "Alasan Pembersihan": "Ongkos kirim, biaya bank, & kode sistem (POST, D, M, DOT)"},
                {"Tahap Pembersihan": "5. Buang Qty ≤ 0 & Price ≤ 0", "Baris Tersisa": "997.373", "Dibuang": "5.963", "Alasan Pembersihan": "Jumlah barang atau harga nol/negatif yang tidak valid"},
                {"Tahap Pembersihan": "6. Buang Harga Salah Input", "Baris Tersisa": "997.364", "Dibuang": "9", "Alasan Pembersihan": "Harga ekstrem >100× median produk (salah ketik)"},
                {"Tahap Pembersihan": "7. Seragamkan Deskripsi & Negara", "Baris Tersisa": "997.363", "Dibuang": "1", "Alasan Pembersihan": "Normalisasi teks deskripsi & negara (data bersih final)"},
            ])
            st.dataframe(df_audit, use_container_width=True, hide_index=True)

        with st.expander("Unsupervised Pipeline Summary", expanded=True):
            st.markdown(
                """
                1. **Data Cleaning (13 Stages):** Merged 2 sheets (`1,067,371` rows) → removed cross-sheet duplicates, `'A'` bad debt invoices, `'C'` matched cancellations, non-product codes (`POST`/`DOT`/`M`), `qty/price <= 0`, price errors `>100x` median, standardized product descriptions & marked `is_guest` → **`997,363` clean rows** (`5,838` RFM customers).
                2. **RFM & Transformation:** Z-score standardized `Recency`, `Frequency`, `Monetary` (no log transform; medoids are already robust to outliers).
                3. **PCA:** Projected 3D standardized RFM onto `PC1` & `PC2` for 2D cluster visualization only (`88.05%` cumulative variance).
                4. **K-Medoids (PAM, `n_init = 10`):** Selected $k = 4$ from $k \\in [2, 6]$ via the Elbow of total distance to medoids and the *Silhouette Score*, then compared with K-Means on the same data using *Silhouette Score* and *Davies-Bouldin Index*.
                5. **Apriori:** Mined frequent itemsets (`min_support = 0.02`, `Lift > 1.0`) for real-time product bundling.
                """
            )

        st.subheader("1. Pemilihan Jumlah Klaster (k)")
        if df_k is not None:
            m_left, m_right = st.columns(2)
            with m_left:
                elbow_col = "Total_Cost" if "Total_Cost" in df_k.columns else "Inertia"
                fig_elbow = px.line(
                    df_k, x="k", y=elbow_col, markers=True,
                    title="Elbow Method (Total Jarak ke Medoid vs k)" if elbow_col == "Total_Cost" else "Elbow Method (Inertia vs k)",
                    labels={"Total_Cost": "Total Jarak ke Medoid"},
                    color_discrete_sequence=["#EA580C"],
                )
                st.plotly_chart(style_plotly(fig_elbow, height=340), use_container_width=True)

            with m_right:
                fig_sil_dbi = make_subplots(specs=[[{"secondary_y": True}]])
                fig_sil_dbi.add_trace(
                    go.Scatter(
                        x=df_k["k"], y=df_k["Silhouette_Score"],
                        mode="lines+markers", name="Silhouette Score (↑)",
                        line=dict(color="#EA580C", width=2.5), marker=dict(size=7),
                    ),
                    secondary_y=False,
                )
                if "Davies_Bouldin_Index" in df_k.columns:
                    fig_sil_dbi.add_trace(
                        go.Scatter(
                            x=df_k["k"], y=df_k["Davies_Bouldin_Index"],
                            mode="lines+markers", name="Davies-Bouldin Index (↓)",
                            line=dict(color="#0D9488", width=2.5, dash="dash"), marker=dict(size=7),
                        ),
                        secondary_y=True,
                    )
                    fig_sil_dbi.update_yaxes(title_text="Davies-Bouldin Index", secondary_y=True, gridcolor="rgba(0,0,0,0)")
                fig_sil_dbi.update_yaxes(title_text="Silhouette Score", secondary_y=False, gridcolor="#EFEAE3")
                fig_sil_dbi.update_layout(title_text="Silhouette Score & Davies-Bouldin Index vs k", xaxis_title="k")
                st.plotly_chart(style_plotly(fig_sil_dbi, height=340), use_container_width=True)

        st.subheader("2. Perbandingan K-Medoids (Terpilih) vs K-Means")
        df_eval_show = df_eval if df_eval is not None else pd.DataFrame([
            {"Algoritma": "K-Medoids (PAM)", "Silhouette_Score": 0.4669, "Davies_Bouldin_Index": 0.8452},
            {"Algoritma": "K-Means", "Silhouette_Score": 0.5915, "Davies_Bouldin_Index": 0.6360},
        ])
        st.dataframe(
            df_eval_show.style.format({"Silhouette_Score": "{:.4f}", "Davies_Bouldin_Index": "{:.4f}"}),
            use_container_width=True,
            hide_index=True,
        )
        if "Cluster_KMeans" in df_rfm.columns and "Cluster_KMedoids" in df_rfm.columns:
            sizes_km = sorted(df_rfm["Cluster_KMeans"].value_counts().tolist(), reverse=True)
            sizes_kmed = sorted(df_rfm["Cluster_KMedoids"].value_counts().tolist(), reverse=True)
            st.caption(
                "Ukuran klaster K-Medoids: " + " / ".join(f"{n:,}".replace(",", ".") for n in sizes_kmed)
                + " pelanggan · K-Means: " + " / ".join(f"{n:,}".replace(",", ".") for n in sizes_km) + " pelanggan."
            )
        st.info(
            "Skor K-Means terlihat lebih unggul, tetapi itu karena K-Means memisahkan segelintir pelanggan ekstrem "
            "menjadi klaster sangat kecil, sementara sebagian besar pelanggan menumpuk di satu klaster. "
            "K-Medoids dipilih karena pusat klasternya adalah pelanggan nyata (tahan outlier) dan keempat segmennya "
            "seimbang serta mudah diterjemahkan menjadi strategi pemasaran."
        )

        st.subheader("3. PCA Explained Variance")
        if df_pca is not None:
            st.dataframe(
                df_pca.style.format({
                    "Explained_Variance_Ratio": "{:.2%}",
                    "Cumulative_Variance": "{:.2%}",
                }),
                use_container_width=True,
                hide_index=True,
            )

        st.subheader("4. Distribusi Aturan Apriori")
        if df_sup_tune is not None:
            fig_sup = px.line(
                df_sup_tune,
                x="min_support",
                y="Jumlah_Rules_Lolos",
                markers=True,
                title="Sensitivitas Penentuan min_support Apriori (Jumlah Rules Lolos)",
                labels={"min_support": "min_support", "Jumlah_Rules_Lolos": "Jumlah Rules Lolos (Lift > 1.0)"},
                color_discrete_sequence=["#EA580C"],
            )
            fig_sup.add_vline(x=0.02, line_dash="dash", line_color="#0D9488", annotation_text="Terpilih (0.02)")
            st.plotly_chart(style_plotly(fig_sup, height=320), use_container_width=True)
        if df_rules is not None:
            fig_rules = px.scatter(
                df_rules, x="support", y="confidence", color="lift",
                hover_data=["antecedents_str", "consequents_str"],
                title="Apriori Rules: Support vs Confidence (Color = Lift)",
                color_continuous_scale=["#FED7AA", "#EA580C", "#431407"],
            )
            st.plotly_chart(style_plotly(fig_rules, height=360), use_container_width=True)