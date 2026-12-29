import os
import json
import html

import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import folium

from streamlit_folium import st_folium

# =========================================================
# 1. KONFIGURASI HALAMAN
# =========================================================

st.set_page_config(
    page_title="Healthcare Intelligence NTB",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# =========================================================
# 2. TEMA DAN CSS
# =========================================================

st.markdown(
    """
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background-color: #F5F8F5;
    }

    /* Sembunyikan sidebar */
    [data-testid="stSidebar"] {
        display: none;
    }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
        max-width: 1500px;
    }

    /* HEADER BRAND */
    .top-brand {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 12px 18px;
        background: white;
        border: 1px solid #E2EBE4;
        border-radius: 14px;
        margin-bottom: 12px;
    }

    .brand-icon {
        font-size: 30px;
    }

    .brand-name {
        color: #123D2B;
        font-size: 18px;
        font-weight: 800;
        line-height: 1.2;
    }

    .brand-subtitle {
        color: #829087;
        font-size: 11px;
        letter-spacing: 1.5px;
    }

    /* NAVIGASI HORIZONTAL */
    div[role="radiogroup"] {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        background: white;
        padding: 12px 15px;
        border: 1px solid #E2EBE4;
        border-radius: 14px;
        margin-bottom: 18px;
    }

    div[role="radiogroup"] label {
        background: #F1F6F2;
        border-radius: 9px;
        padding: 8px 14px;
        margin: 0;
        transition: 0.2s;
    }

    div[role="radiogroup"] label:hover {
        background: #DCEDE1;
    }

    div[role="radiogroup"] label p {
        color: #365844;
        font-size: 13px;
        font-weight: 600;
    }

    /* HERO */
    .hero {
        background: linear-gradient(120deg, #123D2B, #217A4A);
        padding: 30px 34px;
        border-radius: 18px;
        color: white;
        margin-bottom: 24px;
    }

    .hero h1 {
        color: white;
        font-size: 30px;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .hero p {
        color: #D9F0E1;
        font-size: 14px;
        margin-bottom: 0;
    }

    .eyebrow {
        color: #A8E3BC;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 2px;
        margin-bottom: 10px;
    }

    /* JUDUL */
    .section-title {
        color: #173F2C;
        font-size: 21px;
        font-weight: 700;
        margin-top: 22px;
        margin-bottom: 4px;
    }

    .section-subtitle {
        color: #748579;
        font-size: 13px;
        margin-bottom: 18px;
    }

    /* METRIK */
    div[data-testid="stMetric"] {
        background: white;
        padding: 18px 20px;
        border-radius: 14px;
        border: 1px solid #E5EDE6;
        box-shadow: 0 2px 8px rgba(25, 70, 42, 0.04);
    }

    div[data-testid="stMetricLabel"] {
        color: #718176;
        font-size: 13px;
    }

    div[data-testid="stMetricValue"] {
        color: #176B45;
        font-weight: 800;
    }

    /* GRAFIK */
    div[data-testid="stPlotlyChart"] {
        background: white;
        border-radius: 14px;
        padding: 8px;
        border: 1px solid #E5EDE6;
    }

    /* KARTU INSIGHT */
    .insight-card {
        background: white;
        border-left: 4px solid #26965B;
        border-radius: 10px;
        padding: 16px 18px;
        margin-bottom: 12px;
        color: #35483B;
        font-size: 14px;
    }

    /* KARTU REKOMENDASI */
    .recommendation-card {
        background: #FFFFFF;
        border: 1px solid #DCE9DF;
        border-left: 4px solid #26965B;
        border-radius: 12px;
        padding: 18px;
        margin-bottom: 12px;
    }

    .recommendation-card h4 {
        color: #176B45;
        margin-bottom: 8px;
    }

    .recommendation-card p {
        color: #53645A;
        font-size: 14px;
    }

    /* FOOTER */
    .footer {
        color: #829087;
        font-size: 12px;
        text-align: center;
        padding: 25px 0 10px 0;
        line-height: 1.8;
    }

    div[data-testid="stDataFrame"] {
        border-radius: 12px;
    }

</style>
""",
    unsafe_allow_html=True,
)


# =========================================================
# 3. MEMUAT DATA
# =========================================================

DATA_DIR = "data"


@st.cache_data
def load_data():

    df_final = pd.read_csv(
        os.path.join(DATA_DIR, "analisis_final_kesenjangan_fasilitas_kesehatan_ntb.csv")
    )

    df_rekomendasi = pd.read_csv(
        os.path.join(DATA_DIR, "rekomendasi_analitis_fasilitas_kesehatan_ntb.csv")
    )

    df_spasial = pd.read_csv(
        os.path.join(DATA_DIR, "fasilitas_spasial_rs_klinik_ntb.csv")
    )

    df_integrasi = pd.read_csv(
        os.path.join(DATA_DIR, "integrasi_fasilitas_kesehatan_ntb.csv")
    )

    with open(
        os.path.join(DATA_DIR, "batas_wilayah_ntb.geojson"), "r", encoding="utf-8"
    ) as f:
        geojson = json.load(f)

    return (df_final, df_rekomendasi, df_spasial, df_integrasi, geojson)


try:
    df_final, df_rekomendasi, df_spasial, df_integrasi, geojson = load_data()

except Exception as e:

    st.error(f"Gagal memuat dataset: {e}")

    st.info(
        "Periksa kembali nama file dan pastikan seluruh dataset "
        "berada di dalam folder data."
    )

    st.stop()


# =========================================================
# 4. PERSIAPAN DATA
# =========================================================

df_final["wilayah_key"] = df_final["wilayah_key"].str.upper()

df_rekomendasi["wilayah_key"] = df_rekomendasi["wilayah_key"].str.upper()

df_spasial["wilayah_peta"] = df_spasial["wilayah_peta"].str.upper()

df_final = df_final.merge(
    df_rekomendasi[["wilayah_key", "rekomendasi_analitis"]],
    on="wilayah_key",
    how="left",
)

df_spasial["latitude_peta"] = pd.to_numeric(
    df_spasial["latitude_peta"], errors="coerce"
)

df_spasial["longitude_peta"] = pd.to_numeric(
    df_spasial["longitude_peta"], errors="coerce"
)

df_spasial = df_spasial.dropna(subset=["latitude_peta", "longitude_peta"])


# Fungsi untuk menampilkan nama wilayah dengan format rapi
def nama_wilayah(value):
    return str(value).title()


# =========================================================
# 5. HEADER DAN NAVIGASI
# =========================================================

st.markdown(
    """
    <div class="top-brand">
        <div class="brand-icon">🌿</div>
        <div>
            <div class="brand-name">HEALTHCARE INTELLIGENCE</div>
            <div class="brand-subtitle">
                PLATFORM ANALISIS FASILITAS KESEHATAN NTB
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# Menu navigasi horizontal
menu_pages = [
    "Ringkasan",
    "Distribusi Fasilitas",
    "Analisis Geografis",
    "Analisis Kesenjangan",
    "Analisis Prioritas",
    "Rekomendasi",
]

page = st.radio(
    "Navigasi utama",
    menu_pages,
    horizontal=True,
    label_visibility="collapsed",
)


# =========================================================
# 6. FILTER WILAYAH
# =========================================================

col_filter, col_info = st.columns([1, 2])

with col_filter:

    wilayah_options = ["Semua Wilayah"] + sorted(
        df_final["wilayah_key"].unique().tolist()
    )

    selected_wilayah = st.selectbox("Pilih Kabupaten / Kota", wilayah_options)

with col_info:

    st.markdown(
        """
        <div style="
            background:#EAF3EC;
            padding:12px 16px;
            border-radius:10px;
            margin-top:27px;
            color:#365844;
            font-size:13px;">
            <b>Periode Data:</b> 2024
            &nbsp; | &nbsp;
            <b>Cakupan:</b> 10 Kabupaten / Kota di Nusa Tenggara Barat
        </div>
        """,
        unsafe_allow_html=True,
    )


# =========================================================
# 7. FILTER DATA BERDASARKAN WILAYAH
# =========================================================

if selected_wilayah == "Semua Wilayah":

    df_view = df_final.copy()
    df_map = df_spasial.copy()

else:

    df_view = df_final[df_final["wilayah_key"] == selected_wilayah].copy()

    df_map = df_spasial[df_spasial["wilayah_peta"] == selected_wilayah].copy()


# =========================================================
# 8. HEADER UTAMA
# =========================================================

st.markdown(
    """
<div class="hero">
    <div class="eyebrow">ANALISIS DATA KESEHATAN · NUSA TENGGARA BARAT</div>
    <h1>Healthcare Accessibility Gap Intelligence</h1>
    <p>
        Analisis ketersediaan fasilitas kesehatan, distribusi spasial,
        dan kesenjangan antarwilayah di Provinsi Nusa Tenggara Barat.
    </p>
</div>
""",
    unsafe_allow_html=True,
)


# =========================================================
# HALAMAN 1: RINGKASAN
# =========================================================

if page == "Ringkasan":

    st.markdown(
        '<div class="section-title">Ringkasan Fasilitas Kesehatan</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="section-subtitle">
            Gambaran umum ketersediaan profil fasilitas kesehatan
            di seluruh wilayah NTB.
        </div>
        """,
        unsafe_allow_html=True,
    )

    population = df_view["jumlah_penduduk"].sum()

    hospitals = df_view["jumlah_rumah_sakit"].sum()

    puskesmas = df_view["jumlah_puskesmas"].sum()

    clinics = df_view["jumlah_profil_klinik"].sum()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Jumlah Penduduk", f"{population:,.0f}")

    c2.metric("Rumah Sakit", f"{hospitals:,.0f}")

    c3.metric("Puskesmas", f"{puskesmas:,.0f}")

    c4.metric("Profil Klinik", f"{clinics:,.0f}")

    st.markdown(
        '<div class="section-title">Distribusi Profil Fasilitas</div>',
        unsafe_allow_html=True,
    )

    chart_data = df_view.melt(
        id_vars="wilayah_key",
        value_vars=["jumlah_rumah_sakit", "jumlah_puskesmas", "jumlah_profil_klinik"],
        var_name="Jenis Fasilitas",
        value_name="Jumlah",
    )

    chart_data["wilayah_key"] = chart_data["wilayah_key"].apply(nama_wilayah)

    chart_data["Jenis Fasilitas"] = chart_data["Jenis Fasilitas"].map(
        {
            "jumlah_rumah_sakit": "Rumah Sakit",
            "jumlah_puskesmas": "Puskesmas",
            "jumlah_profil_klinik": "Profil Klinik",
        }
    )

    fig = px.bar(
        chart_data,
        x="wilayah_key",
        y="Jumlah",
        color="Jenis Fasilitas",
        barmode="group",
        color_discrete_sequence=["#176B45", "#64A97B", "#B4D9BE"],
        labels={
            "wilayah_key": "Kabupaten / Kota",
            "Jumlah": "Jumlah Profil",
            "Jenis Fasilitas": "Jenis Fasilitas",
        },
    )

    fig.update_layout(
        template="plotly_white",
        height=430,
        legend_title="",
        margin=dict(l=15, r=15, t=25, b=15),
        xaxis_tickangle=-35,
    )

    st.plotly_chart(fig, width="stretch")

    st.markdown(
        '<div class="section-title">Temuan Utama</div>',
        unsafe_allow_html=True,
    )

    highest = df_final.loc[df_final["total_profil_fasilitas"].idxmax()]

    lowest = df_final.loc[df_final["total_profil_fasilitas"].idxmin()]

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            f"""
            <div class="insight-card">
                <b>Jumlah Profil Fasilitas Terbanyak</b><br>
                {nama_wilayah(highest['wilayah_key'])} memiliki
                {int(highest['total_profil_fasilitas'])}
                profil fasilitas kesehatan tercatat.
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:

        st.markdown(
            f"""
            <div class="insight-card">
                <b>Jumlah Profil Fasilitas Paling Sedikit</b><br>
                {nama_wilayah(lowest['wilayah_key'])} memiliki
                {int(lowest['total_profil_fasilitas'])}
                profil fasilitas kesehatan tercatat.
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.caption(
        "Catatan: Angka klinik menunjukkan profil klinik yang teridentifikasi "
        "dan masih dapat mencakup kandidat duplikasi yang belum terselesaikan."
    )


# =========================================================
# HALAMAN 2: DISTRIBUSI FASILITAS
# =========================================================

elif page == "Distribusi Fasilitas":

    st.markdown(
        '<div class="section-title">Analisis Distribusi Fasilitas</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="section-subtitle">
            Perbandingan jumlah profil fasilitas kesehatan dan rasio
            ketersediaannya terhadap jumlah penduduk.
        </div>
        """,
        unsafe_allow_html=True,
    )

    ratio_options = {
        "Rumah Sakit per 100.000 Penduduk": "rs_per_100k",
        "Puskesmas per 100.000 Penduduk": "puskesmas_per_100k",
        "Profil Klinik per 100.000 Penduduk": "klinik_per_100k",
    }

    selected_ratio = st.selectbox("Pilih indikator rasio", list(ratio_options.keys()))

    ratio_col = ratio_options[selected_ratio]

    fig = px.bar(
        df_view.sort_values(ratio_col, ascending=False),
        x="wilayah_key",
        y=ratio_col,
        color=ratio_col,
        color_continuous_scale=["#D9EBDD", "#176B45"],
        labels={"wilayah_key": "Kabupaten / Kota", ratio_col: selected_ratio},
    )

    fig.update_layout(
        template="plotly_white",
        height=430,
        coloraxis_showscale=False,
        xaxis_tickangle=-35,
    )

    st.plotly_chart(fig, width="stretch")

    st.markdown("### Rincian Profil Fasilitas")

    facility_table = df_view[
        [
            "wilayah_key",
            "jumlah_rumah_sakit",
            "jumlah_puskesmas",
            "jumlah_profil_klinik",
            "total_profil_fasilitas",
        ]
    ].copy()

    facility_table["wilayah_key"] = facility_table["wilayah_key"].apply(nama_wilayah)

    facility_table = facility_table.rename(
        columns={
            "wilayah_key": "Kabupaten / Kota",
            "jumlah_rumah_sakit": "Rumah Sakit",
            "jumlah_puskesmas": "Puskesmas",
            "jumlah_profil_klinik": "Profil Klinik",
            "total_profil_fasilitas": "Total Profil Fasilitas",
        }
    )

    st.dataframe(
        facility_table,
        width="stretch",
        hide_index=True,
    )

    st.caption(
        "Rasio merupakan perbandingan jumlah profil fasilitas terhadap "
        "jumlah penduduk, bukan ukuran langsung waktu tempuh atau akses geografis."
    )


# =========================================================
# HALAMAN 3: ANALISIS GEOGRAFIS
# =========================================================

elif page == "Analisis Geografis":

    st.markdown(
        '<div class="section-title">Peta Distribusi Fasilitas Kesehatan</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="section-subtitle">
            Sebaran lokasi rumah sakit dan klinik yang memiliki koordinat
            dan lolos proses validasi spasial.
        </div>
        """,
        unsafe_allow_html=True,
    )

    if df_map.empty:

        st.warning(
            "Tidak terdapat titik fasilitas yang dapat ditampilkan "
            "untuk wilayah ini."
        )

    else:

        m = folium.Map(
            location=[-8.6, 117.4],
            zoom_start=8 if selected_wilayah == "Semua Wilayah" else 10,
            tiles="OpenStreetMap",
        )

        folium.GeoJson(
            geojson,
            name="Batas Kabupaten/Kota",
            style_function=lambda feature: {
                "fillColor": "#A9D8B6",
                "color": "#26764A",
                "weight": 1.5,
                "fillOpacity": 0.12,
            },
        ).add_to(m)

        for _, row in df_map.iterrows():

            jenis = str(row["jenis_data"]).lower()

            if "rumah" in jenis or "hospital" in jenis:

                color = "#176B45"
                label = "Rumah Sakit"

            else:

                color = "#E6A23C"
                label = "Klinik"

            nama = html.escape(str(row["nama_fasilitas_peta"]))

            wilayah = html.escape(str(row["wilayah_peta"]).title())

            popup_text = f"<b>{nama}</b><br>" f"{label}<br>" f"{wilayah}"

            folium.CircleMarker(
                location=[row["latitude_peta"], row["longitude_peta"]],
                radius=5,
                color=color,
                fill=True,
                fill_color=color,
                fill_opacity=0.85,
                popup=folium.Popup(popup_text, max_width=250),
            ).add_to(m)

        folium.LayerControl().add_to(m)

        st_folium(m, width=1200, height=580, key="ntb_facility_map")

        st.markdown("### Keterangan Peta")

        st.markdown("""
            - 🟢 Rumah Sakit
            - 🟠 Klinik
            """)

        st.info(
            f"Peta menampilkan {len(df_map)} titik fasilitas "
            "dengan koordinat yang lolos seleksi validasi. "
            "Puskesmas belum ditampilkan karena koordinatnya "
            "belum tersedia dalam dataset."
        )


# =========================================================
# HALAMAN 4: ANALISIS KESENJANGAN
# =========================================================

elif page == "Analisis Kesenjangan":

    st.markdown(
        '<div class="section-title">Analisis Kesenjangan Fasilitas</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="section-subtitle">
            Identifikasi kesenjangan ketersediaan fasilitas berdasarkan
            jumlah penduduk dan kepadatan wilayah.
        </div>
        """,
        unsafe_allow_html=True,
    )

    gap_data = df_view[
        [
            "wilayah_key",
            "jumlah_gap_penduduk",
            "jumlah_gap_spasial",
            "total_indikator_gap",
        ]
    ].copy()

    gap_long = gap_data.melt(
        id_vars="wilayah_key",
        value_vars=["jumlah_gap_penduduk", "jumlah_gap_spasial"],
        var_name="Dimensi",
        value_name="Jumlah Indikator Kesenjangan",
    )

    gap_long["wilayah_key"] = gap_long["wilayah_key"].apply(nama_wilayah)

    gap_long["Dimensi"] = gap_long["Dimensi"].map(
        {
            "jumlah_gap_penduduk": "Kesenjangan Penduduk",
            "jumlah_gap_spasial": "Kesenjangan Spasial",
        }
    )

    fig = px.bar(
        gap_long,
        x="wilayah_key",
        y="Jumlah Indikator Kesenjangan",
        color="Dimensi",
        barmode="group",
        color_discrete_sequence=["#176B45", "#9BCBA9"],
        labels={"wilayah_key": "Kabupaten / Kota"},
    )

    fig.update_layout(template="plotly_white", height=420, xaxis_tickangle=-35)

    st.plotly_chart(fig, width="stretch")

    st.markdown("### Ringkasan Kesenjangan")

    gap_table = gap_data.sort_values("total_indikator_gap", ascending=False).copy()

    gap_table["wilayah_key"] = gap_table["wilayah_key"].apply(nama_wilayah)

    gap_table = gap_table.rename(
        columns={
            "wilayah_key": "Kabupaten / Kota",
            "jumlah_gap_penduduk": "Indikator Kesenjangan Penduduk",
            "jumlah_gap_spasial": "Indikator Kesenjangan Spasial",
            "total_indikator_gap": "Total Indikator Kesenjangan",
        }
    )

    st.dataframe(
        gap_table,
        width="stretch",
        hide_index=True,
    )

    st.caption(
        "Indikator kesenjangan menggunakan tolok ukur rata-rata relatif "
        "provinsi, bukan standar minimum pelayanan resmi atau pengukuran "
        "langsung waktu tempuh menuju fasilitas."
    )


# =========================================================
# HALAMAN 5: ANALISIS PRIORITAS
# =========================================================

elif page == "Analisis Prioritas":

    st.markdown(
        '<div class="section-title">Analisis Prioritas Wilayah</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="section-subtitle">
            Evaluasi kestabilan sinyal prioritas berdasarkan
            perbandingan dua skenario indikator.
        </div>
        """,
        unsafe_allow_html=True,
    )

    priority_data = df_view.sort_values("skor_6_indikator", ascending=False).copy()

    priority_chart = go.Figure()

    priority_chart.add_trace(
        go.Bar(
            x=priority_data["wilayah_key"].apply(nama_wilayah),
            y=priority_data["skor_6_indikator"],
            name="Skenario 6 Indikator",
            marker_color="#176B45",
        )
    )

    priority_chart.add_trace(
        go.Bar(
            x=priority_data["wilayah_key"].apply(nama_wilayah),
            y=priority_data["skor_4_indikator"],
            name="Skenario 4 Indikator",
            marker_color="#9BCBA9",
        )
    )

    priority_chart.update_layout(
        template="plotly_white",
        barmode="group",
        height=430,
        xaxis_tickangle=-35,
        legend_title="Skenario Analisis",
        yaxis_title="Skor Indikator Kesenjangan",
    )

    st.plotly_chart(priority_chart, width="stretch")

    st.markdown("### Stabilitas Prioritas Wilayah")

    stability_table = priority_data[
        [
            "wilayah_key",
            "skor_6_indikator",
            "kelompok_skenario_6",
            "skor_4_indikator",
            "kelompok_skenario_4",
            "stabilitas_prioritas",
        ]
    ].copy()

    stability_table["wilayah_key"] = stability_table["wilayah_key"].apply(nama_wilayah)

    stability_table = stability_table.rename(
        columns={
            "wilayah_key": "Kabupaten / Kota",
            "skor_6_indikator": "Skor 6 Indikator",
            "kelompok_skenario_6": "Kelompok 6 Indikator",
            "skor_4_indikator": "Skor 4 Indikator",
            "kelompok_skenario_4": "Kelompok 4 Indikator",
            "stabilitas_prioritas": "Stabilitas Prioritas",
        }
    )

    st.dataframe(
        stability_table,
        width="stretch",
        hide_index=True,
    )

    st.markdown("### Distribusi Kelompok Prioritas")

    group_counts = df_view["kelompok_skenario_6"].value_counts().reset_index()

    group_counts.columns = ["Kelompok Prioritas", "Jumlah Wilayah"]

    fig_group = px.pie(
        group_counts,
        names="Kelompok Prioritas",
        values="Jumlah Wilayah",
        hole=0.55,
        color_discrete_sequence=["#176B45", "#4D9B69", "#9BCBA9", "#DCEBDD"],
    )

    fig_group.update_layout(template="plotly_white", height=370)

    st.plotly_chart(fig_group, width="stretch")

    st.caption(
        "Ambang batas kelompok prioritas merupakan klasifikasi eksploratif "
        "untuk analisis. Peringkat yang sama menunjukkan nilai seri, "
        "bukan urutan peringkat yang unik."
    )


# =========================================================
# HALAMAN 6: REKOMENDASI
# =========================================================

elif page == "Rekomendasi":

    st.markdown(
        '<div class="section-title">Rekomendasi Analitis</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-subtitle">'
        "Rekomendasi tindak lanjut berdasarkan temuan analisis "
        "ketersediaan dan kesenjangan fasilitas kesehatan."
        "</div>",
        unsafe_allow_html=True,
    )

    for _, row in df_view.sort_values("skor_6_indikator", ascending=False).iterrows():

        wilayah = row["wilayah_key"]
        stability = row["stabilitas_prioritas"]
        recommendation = row["rekomendasi_analitis"]

        skor_6 = int(row["skor_6_indikator"])
        skor_4 = int(row["skor_4_indikator"])

        st.markdown(
            f"""
<div class="recommendation-card">
    <h4>{wilayah}</h4>
    <p>
        <b>Stabilitas prioritas:</b>
        {stability}
    </p>
    <p>
        <b>Skor 6 indikator:</b> {skor_6}
        &nbsp; | &nbsp;
        <b>Skor 4 indikator:</b> {skor_4}
    </p>
    <p>{recommendation}</p>
</div>
""",
            unsafe_allow_html=True,
        )

    st.caption(
        "Rekomendasi merupakan usulan tindak lanjut berdasarkan "
        "analisis data, bukan keputusan final mengenai investasi "
        "pembangunan fasilitas."
    )

# =========================================================
# 9. EKSPOR DATA
# =========================================================

st.markdown("---")

st.markdown("### Ekspor Data Analisis")

csv = df_view.to_csv(index=False).encode("utf-8-sig")

st.download_button(
    label="⬇️ Unduh Hasil Analisis (CSV)",
    data=csv,
    file_name="analisis_kesenjangan_fasilitas_ntb.csv",
    mime="text/csv",
)


# =========================================================
# 10. FOOTER
# =========================================================

st.markdown(
    """
    <div class="footer">
        <b>HEALTHCARE ACCESSIBILITY GAP INTELLIGENCE · NTB</b><br>
        Analisis berbasis data ketersediaan dan distribusi fasilitas kesehatan<br>
        Provinsi Nusa Tenggara Barat · 2024
    </div>
    """,
    unsafe_allow_html=True,
)
