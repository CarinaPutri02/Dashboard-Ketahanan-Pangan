from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Nusantara Food Atlas 2026", page_icon="🌾", layout="wide")

# Hilangkan bingkai bawaan Streamlit agar dashboard memenuhi layar.
st.markdown(
    """
    <style>
    header[data-testid="stHeader"], footer {display: none;}
    .stMainBlockContainer {padding: 0 !important; max-width: 100% !important;}
    .stMain {overflow: hidden;}
    .stMain [data-testid="stVerticalBlock"] {gap: 0;}
    .stMain iframe {display: block; width: 100%; height: 100vh !important; height: 100dvh !important; border: 0;}
    </style>
    """,
    unsafe_allow_html=True,
)

# Di dalam iframe Streamlit, tautan "#bagian" akan memuat ulang aplikasi.
# Skrip kecil ini membuatnya menggulir halaman; dashboard.html tetap tidak diubah.
NAV_FIX = """<script>
document.addEventListener('click', function (e) {
  var a = e.target.closest('a[href^="#"]');
  if (!a) return;
  e.preventDefault();
  var el = document.getElementById(a.getAttribute('href').slice(1));
  if (el) el.scrollIntoView({behavior: 'smooth'}); else window.scrollTo({top: 0, behavior: 'smooth'});
});
</script>"""

html = (Path(__file__).parent / "dashboard.html").read_text(encoding="utf-8")
head, sep, tail = html.rpartition("</body>")
st.iframe(head + NAV_FIX + sep + tail, height=900)
