import os
import smtplib
from email.message import EmailMessage
import pandas as pd
from datetime import date


def uyari_listesi(dosya_adi, esik_gun=30):
    df = pd.read_excel(dosya_adi)
    df["bitis"] = pd.to_datetime(df["bitis"])
    bugun = pd.Timestamp(date.today())
    df["kalan_gun"] = (df["bitis"] - bugun).dt.days
    uyarilar = df[df["kalan_gun"] <= esik_gun].copy()
    uyarilar["mesaj"] = uyarilar.apply(
        lambda s: f"{s['plaka']} - {s['belge']}: "
        + ("SÜRESİ DOLDU" if s["kalan_gun"] < 0 else f"{s['kalan_gun']} gün kaldı"),
        axis=1,
    )
    return uyarilar[["plaka", "belge", "bitis", "kalan_gun", "mesaj"]]


def eposta_gonder(alici, metin):
    gonderen = os.environ["GMAIL_ADRES"]
    sifre = os.environ["GMAIL_UYGULAMA_SIFRESI"]

    msg = EmailMessage()
    msg["Subject"] = "Belge süre uyarısı"
    msg["From"] = gonderen
    msg["To"] = alici
    msg.set_content(metin)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(gonderen, sifre)
        smtp.send_message(msg)


if __name__ == "__main__":
    liste = uyari_listesi("belgeler.xlsx", esik_gun=30)
    liste.to_csv("uyari_raporu.csv", index=False, encoding="utf-8-sig")

    if liste.empty:
        print("Uyarı yok, e-posta gönderilmedi.")
    else:
        metin = "Aşağıdaki belgelerin süresi dolmak üzere:\n\n" + "\n".join(liste["mesaj"])
        alici = os.environ["ALICI_ADRES"]
        eposta_gonder(alici, metin)
        print(f"{alici} adresine {len(liste)} uyarı gönderildi.")