import pandas as pd
from datetime import date, timedelta

bugun = date(2026, 12, 12)
satirlar = [
    {"plaka": "42 ABC 123", "belge": "Muayene", "bitis": bugun + timedelta(days=12)},
    {"plaka": "42 ABC 123", "belge": "Trafik Sigortası", "bitis": bugun + timedelta(days=90)},
    {"plaka": "42 XYZ 456", "belge": "Kasko", "bitis": bugun + timedelta(days=25)},
    {"plaka": "42 XYZ 456", "belge": "SRC Belgesi", "bitis": bugun - timedelta(days=5)},
    {"plaka": "42 DEF 789", "belge": "Ehliyet (Sürücü A.)", "bitis": bugun + timedelta(days=200)},
    {"plaka": "42 DEF 789", "belge": "Takograf Kalibrasyonu", "bitis": bugun + timedelta(days=28)},
]

pd.DataFrame(satirlar).to_excel("belgeler.xlsx", index=False)
print("belgeler.xlsx oluşturuldu")