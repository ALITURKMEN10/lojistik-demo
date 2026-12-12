import streamlit as st
import pandas as pd
import glob
import os
from datetime import date, timedelta

esik = st.slider("Uyarı eşiği (gün)", min_value=1, max_value=90, value=30)
st.title("Belge Süre Takibi")

def belge_dosyasi_olustur():
    bugun = date.today()
    satirlar = [
        {"plaka": "42 ABC 123", "belge": "Muayene", "bitis": bugun + timedelta(days=12)},
        {"plaka": "42 ABC 123", "belge": "Trafik Sigortası", "bitis": bugun + timedelta(days=90)},
        {"plaka": "42 XYZ 456", "belge": "Kasko", "bitis": bugun + timedelta(days=25)},
        {"plaka": "42 XYZ 456", "belge": "SRC Belgesi", "bitis": bugun - timedelta(days=5)},
        {"plaka": "42 DEF 789", "belge": "Ehliyet (Sürücü A.)", "bitis": bugun + timedelta(days=200)},
        {"plaka": "42 DEF 789", "belge": "Takograf Kalibrasyonu", "bitis": bugun + timedelta(days=28)},
    ]
    pd.DataFrame(satirlar).to_excel("belgeler.xlsx", index=False)

if not os.path.exists("belgeler.xlsx"):
    belge_dosyasi_olustur()

dosyalar = sorted(f for f in glob.glob("*.xlsx") if not f.startswith("~$"))
secilen = st.selectbox(
    "Belge dosyası",
    dosyalar,
    index=dosyalar.index("belgeler.xlsx"),
)

df = pd.read_excel(secilen)

if "bitis" not in df.columns:
    st.error("Bu dosya belge dosyası değil. Listeden belgeler.xlsx seçin.")
    st.stop()

df["bitis"] = pd.to_datetime(df["bitis"])
bugun = pd.Timestamp(date.today())
df["kalan_gun"] = (df["bitis"] - bugun).dt.days

def durum(gun):
    if gun < 0:
        return "SÜRESİ DOLDU"
    if gun <= esik:
        return "YAKLAŞIYOR"
    return "GEÇERLİ"

df["durum"] = df["kalan_gun"].apply(durum)

c1, c2, c3 = st.columns(3)
c1.metric("Süresi dolan", int((df["durum"] == "SÜRESİ DOLDU").sum()))
c2.metric("30 gün içinde", int((df["durum"] == "YAKLAŞIYOR").sum()))
c3.metric("Geçerli", int((df["durum"] == "GEÇERLİ").sum()))

def renklendir(satir):
    if satir["durum"] == "SÜRESİ DOLDU":
        return ["background-color: #7f1d1d"] * len(satir)
    if satir["durum"] == "YAKLAŞIYOR":
        return ["background-color: #78350f"] * len(satir)
    return [""] * len(satir)

st.dataframe(df.style.apply(renklendir, axis=1))

uyari_df = df[df["kalan_gun"] <= esik].sort_values("kalan_gun")
st.subheader("Bugünkü uyarılar")
if uyari_df.empty:
    st.success("Şu an uyarı yok.")
else:
    for _, s in uyari_df.iterrows():
        gun = s["kalan_gun"]
        metin = "SÜRESİ DOLDU" if gun < 0 else f"{gun} gün kaldı"
        st.warning(f"{s['plaka']} - {s['belge']}: {metin}")