import pandas as pd
import random
from datetime import date, timedelta

guzergahlar = ["Karaman-İstanbul", "Karaman-Ankara", "Karaman-İzmir", "Karaman-Mersin"]
plakalar = ["42 ABC 123", "42 XYZ 456", "42 DEF 789"]

satirlar = []
for _ in range(40):
    satirlar.append({
        "tarih": date(2026, 11, 1) + timedelta(days=random.randint(0, 40)),
        "plaka": random.choice(plakalar),
        "guzergah": random.choice(guzergahlar),
        "ucret": random.randint(15000, 30000),
        "yakit_gideri": random.randint(8000, 18000),
        "diger_gider": random.randint(500, 4000),
    })

pd.DataFrame(satirlar).to_excel("seferler.xlsx", index=False)
print("seferler.xlsx oluşturuldu")