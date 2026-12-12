import streamlit as st
import pandas as pd

st.title("Sefer Kârlılık Raporu")

dosya = st.file_uploader("Sefer Excel dosyasını yükleyin", type=["xlsx"])

if dosya is not None:
    df = pd.read_excel(dosya)

    gerekli = ["ucret", "yakit_gideri", "diger_gider"]
    eksik = [c for c in gerekli if c not in df.columns]
    if eksik:
        st.error(f"Bu dosyada şu sütunlar yok: {eksik}. seferler.xlsx yükleyin.")
        st.stop()

    df["toplam_gider"] = df["yakit_gideri"] + df["diger_gider"]
    df["kar"] = df["ucret"] - df["toplam_gider"]

    c1, c2, c3 = st.columns(3)
    c1.metric("Toplam gelir", f"{df['ucret'].sum():,.0f} TL")
    c2.metric("Toplam gider", f"{df['toplam_gider'].sum():,.0f} TL")
    c3.metric("Toplam kâr", f"{df['kar'].sum():,.0f} TL")

    st.subheader("Güzergâh bazında kârlılık")
    ozet = (
        df.groupby("guzergah")[["ucret", "toplam_gider", "kar"]]
        .sum()
        .sort_values("kar", ascending=False)
    )
    st.dataframe(ozet)
    st.bar_chart(ozet["kar"])

    st.subheader("Tüm seferler")
    st.dataframe(df)