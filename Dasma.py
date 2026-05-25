import streamlit as st
import urllib.parse

st.set_page_config(page_title="Ftesë Dasme - Rina & Gzimi", page_icon="💍", layout="centered")

NUMRI_IM = "38349671635"

st.markdown("""
    <style>
    .stApp { background-color: #FDFBF7; }
    .titulli { font-family: 'Georgia', serif; color: #8C6239; text-align: center; font-size: 42px; font-weight: bold; margin-top: 20px; }
    .emrat { font-family: 'Helvetica Neue', sans-serif; color: #4A4A4A; text-align: center; font-size: 28px; font-weight: bold; letter-spacing: 2px; margin-bottom: 20px; }
    .teksti { font-family: 'Georgia', serif; color: #555555; text-align: center; font-size: 16px; font-style: italic; line-height: 1.8; padding: 0 10px; }
    .detajet { font-family: 'Georgia', serif; color: #6B4F35; text-align: center; font-size: 16px; font-weight: bold; background-color: #F5EFEB; padding: 15px; border-radius: 10px; margin: 25px 0; }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="titulli">Ftesë Dasme</div>', unsafe_allow_html=True)
st.markdown('<div class="emrat">RINA & GZIMI</div>', unsafe_allow_html=True)

st.markdown("""
<div class="teksti">
    Me kënaqësi të veçantë dhe me emocione në zemër,<br>
    ju ftojmë të bëheni pjesë e rrugëtimit tonë të ri<br>
    dhe të festoni bashkë med ne fillimin e jetës sonë bashkëshortore.
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="detajet">
    📅 Data: 15 Shtator 2026 &nbsp;|&nbsp; ⏰ Ora: 18:00<br>
    📍 Restoranti: "Kopshti Mbretëror"
</div>
""", unsafe_allow_html=True)

st.markdown("<h4 style='text-align: center; color: #8C6239; font-family: Georgia;'>Kujtimet Tona</h4>", unsafe_allow_html=True)
Koli, Kol2 = st.columns(2)

with Koli:
    st.image("https://images.unsplash.com/photo-1519741497674-611481863552?q=80&w=400", use_container_width=True)
with Kol2:
    st.image("https://images.unsplash.com/photo-1583939003579-730e3918a45a?q=80&w=400", use_container_width=True)

st.markdown("<br><hr><br>", unsafe_allow_html=True)

st.markdown("<h4 style='text-align: center; color: #4A4A4A;'>Konfirmoni Pjesëmarrjen</h4>", unsafe_allow_html=True)
emri_musafirit = st.text_input("Emri dhe Mbiemri juaj:", placeholder="Shkruani emrin këtu...")

def krijo_link_whatsapp(statusi):
    if not emri_musafirit.strip():
        return "#"
    mesazhi = f"Pershendetje Gzim, une jam {emri_musafirit}. Per ftesen e dasmes konfirmoj se: {statusi}!"
    mesazhi_koduar = urllib.parse.quote(mesazhi)
    return f"https://wa.me/{NUMRI_IM}?text={mesazhi_koduar}"

col_po, col_jo = st.columns(2)

with col_po:
    link_po = krijo_link_whatsapp("Po, do te vij me kenaqesi")
    if emri_musafirit.strip():
        st.link_button("🟢 Po, do të vij", link_po, use_container_width=True)
    else:
        st.button("🟢 Po, do të vij", disabled=True, use_container_width=True)

with col_jo:
    link_jo = krijo_link_whatsapp("Jo, e kam te pamundur")
    if emri_musafirit.strip():
        st.link_button("🔴 Jo, nuk mundem", link_jo, use_container_width=True)
    else:
        st.button("🔴 Jo, nuk mundem", disabled=True, use_container_width=True)
