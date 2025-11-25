import streamlit as st
import numpy as np
import plotly.graph_objects as go
from math import pi

# --- Fungsi Perhitungan Geometri ---

def hitung_kubus(sisi):
    """Hitung Volume dan Luas Permukaan Kubus."""
    volume = sisi**3
    luas_permukaan = 6 * (sisi**2)
    return volume, luas_permukaan

def hitung_balok(p, l, t):
    """Hitung Volume dan Luas Permukaan Balok."""
    volume = p * l * t
    luas_permukaan = 2 * (p*l + p*t + l*t)
    return volume, luas_permukaan

def hitung_tabung(r, t):
    """Hitung Volume dan Luas Permukaan Tabung."""
    # Volume: pi * r^2 * t
    # Luas Permukaan: 2*pi*r*t (sisi) + 2*pi*r^2 (alas dan tutup)
    volume = pi * (r**2) * t
    luas_permukaan = 2 * pi * r * t + 2 * pi * (r**2)
    return volume, luas_permukaan

def hitung_bola(r):
    """Hitung Volume dan Luas Permukaan Bola."""
    # Volume: 4/3 * pi * r^3
    # Luas Permukaan: 4 * pi * r^2
    volume = (4/3) * pi * (r**3)
    luas_permukaan = 4 * pi * (r**2)
    return volume, luas_permukaan

# --- Fungsi Visualisasi 3D (Plotly) ---

def plot_kubus(sisi):
    """Membuat visualisasi Kubus."""
    # Koordinat kubus
    x = [0, sisi, sisi, 0, 0, sisi, sisi, 0]
    y = [0, 0, sisi, sisi, 0, 0, sisi, sisi]
    z = [0, 0, 0, 0, sisi, sisi, sisi, sisi]

    # Koneksi antar titik (alas, tutup, sisi tegak)
    i = [0, 1, 2, 3, 0, 4, 5, 6, 7, 4, 0, 1, 2, 3, 4]
    j = [1, 2, 3, 0, 4, 5, 6, 7, 4, 0, 5, 6, 7, 0, 1]
    k = [4, 5, 6, 7, 1, 2, 3, 0, 5, 6, 1, 2, 3, 4, 5]
    
    fig = go.Figure(data=[
        go.Mesh3d(
            x=x, y=y, z=z,
            # Menentukan wajah (faces) kubus
            i=[7, 0, 0, 0, 4, 4, 6, 6, 4, 0, 3, 2],
            j=[3, 4, 1, 2, 5, 6, 5, 2, 0, 1, 6, 3],
            k=[0, 7, 2, 3, 0, 5, 2, 5, 7, 2, 2, 6],
            color='lightblue', 
            opacity=0.60
        )
    ])
    fig.update_layout(scene=dict(aspectmode="data"), title='Visualisasi Kubus')
    return fig

def plot_tabung(r, t):
    """Membuat visualisasi Tabung."""
    # Membuat permukaan tabung (menggunakan silinder dari Plotly)
    N = 50
    theta = np.linspace(0, 2*pi, N)
    x = r * np.cos(theta)
    y = r * np.sin(theta)
    
    # Sisi Tabung
    X = np.outer(x, np.ones(2))
    Y = np.outer(y, np.ones(2))
    Z = np.outer(np.ones(N), [0, t])
    
    fig = go.Figure(data=[
        go.Surface(x=X, y=Y, z=Z, colorscale='Blues', opacity=0.7, showscale=False),
        # Tutup Atas
        go.Mesh3d(x=x, y=y, z=[t]*N, color='gray', opacity=0.8),
        # Tutup Bawah
        go.Mesh3d(x=x, y=y, z=[0]*N, color='gray', opacity=0.8)
    ])

    fig.update_layout(
        scene=dict(
            aspectmode="manual", 
            aspectratio=dict(x=1, y=1, z=t/r if r != 0 else 1)
        ), 
        title='Visualisasi Tabung'
    )
    return fig

# Untuk Balok dan Bola, visualisasi 3D-nya lebih kompleks. 
# Untuk menjaga kode tetap sederhana dan fokus pada interaktivitas inti Streamlit:
def plot_placeholder(nama):
    fig = go.Figure().add_annotation(
        x=2.5, y=2.5,
        text=f"Visualisasi 3D untuk {nama} Akan Tampil di Sini (Fitur Lanjutan)",
        showarrow=False,
        font=dict(size=14, color="gray")
    )
    fig.update_layout(xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                      yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                      height=400, title=f'Visualisasi {nama}')
    return fig


# --- Fungsi Utama Streamlit ---

def main():
    st.set_page_config(
        page_title="Virtual Lab Bangun Ruang 3D",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.title("🧱 Virtual Lab Bangun Ruang Tiga Dimensi")
    st.markdown("Hitung Volume, Luas Permukaan, dan lihat visualisasi bangun ruang secara interaktif.")

    st.sidebar.header("Pilih Bangun Ruang")
    
    bangun_ruang = st.sidebar.selectbox(
        "Pilih Bangun Ruang:",
        ["Kubus", "Balok", "Tabung", "Bola"]
    )
    
    # Inisialisasi variabel hasil
    volume = None
    luas_permukaan = None
    fig = None
    
    st.subheader(f"📐 Bangun Ruang: {bangun_ruang}")
    
    # --- Input Parameter Bangun Ruang ---
    
    if bangun_ruang == "Kubus":
        st.sidebar.markdown("### Parameter Kubus")
        s = st.sidebar.slider("Panjang Sisi ($s$)", 1.0, 10.0, 3.0, 0.5)
        volume, luas_permukaan = hitung_kubus(s)
        fig = plot_kubus(s)
        st.info(f"Rumus: Volume ($V$) = $s^3$ | Luas Permukaan ($L$) = $6s^2$")
        
    elif bangun_ruang == "Balok":
        st.sidebar.markdown("### Parameter Balok")
        p = st.sidebar.slider("Panjang ($p$)", 1.0, 10.0, 5.0, 0.5)
        l = st.sidebar.slider("Lebar ($l$)", 1.0, 10.0, 3.0, 0.5)
        t = st.sidebar.slider("Tinggi ($t$)", 1.0, 10.0, 4.0, 0.5)
        volume, luas_permukaan = hitung_balok(p, l, t)
        fig = plot_placeholder("Balok")
        st.info(f"Rumus: $V = p \\times l \\times t$ | $L = 2(pl + pt + lt)$")

    elif bangun_ruang == "Tabung":
        st.sidebar.markdown("### Parameter Tabung")
        r = st.sidebar.slider("Jari-jari Alas ($r$)", 0.5, 5.0, 2.0, 0.1)
        t = st.sidebar.slider("Tinggi ($t$)", 1.0, 10.0, 6.0, 0.5)
        volume, luas_permukaan = hitung_tabung(r, t)
        fig = plot_tabung(r, t)
        st.info(f"Rumus: $V = \\pi r^2 t$ | $L = 2\\pi r (r+t)$")

    elif bangun_ruang == "Bola":
        st.sidebar.markdown("### Parameter Bola")
        r = st.sidebar.slider("Jari-jari ($r$)", 0.5, 5.0, 3.0, 0.1)
        volume, luas_permukaan = hitung_bola(r)
        fig = plot_placeholder("Bola")
        st.info(f"Rumus: $V = \\frac{4}{3}\\pi r^3$ | $L = 4\\pi r^2$")
        
    # --- Tampilan Hasil dan Visualisasi ---
    
    col_vis, col_hasil = st.columns([2, 1])
    
    with col_vis:
        st.header("✨ Visualisasi 3D Interaktif")
        if fig:
            st.plotly_chart(fig, use_container_width=True)
            st.markdown("*(Gunakan mouse untuk memutar, memperbesar, dan menggeser visualisasi 3D)*")
        
    with col_hasil:
        st.header("🧮 Hasil Perhitungan")
        if volume is not None and luas_permukaan is not None:
            st.metric(
                label="Volume ($V$)",
                value=f"{volume:.4f} satuan kubik"
            )
            st.metric(
                label="Luas Permukaan ($L$)",
                value=f"{luas_permukaan:.4f} satuan persegi"
            )
        
        st.markdown("""
        ### 💡 Eksplorasi
        * Coba ubah salah satu parameter (misalnya sisi Kubus) dan amati bagaimana perubahan tersebut memengaruhi Volume dan Luas Permukaan.
        * Perhatikan hubungan antara ukuran dan hasil perhitungan.
        """)

if __name__ == "__main__":
    main()
