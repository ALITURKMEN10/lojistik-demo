# Lojistik Belge ve Sefer Takip Demoları

Küçük lojistik ve filo firmaları için iki basit araç:

1. **Sefer kârlılık raporu** (`app.py`): Sefer Excel dosyasından toplam gelir, gider, kâr ve güzergâh bazında kârlılık çıkarır.
2. **Belge süre takibi** (`belge_takip.py`): Muayene, sigorta, ehliyet, SRC ve takograf gibi belgelerin bitiş tarihlerini takip eder, süresi dolmak üzere olanları renkle gösterir.
3. **E-posta uyarısı** (`uyari.py`): Süresi yaklaşan belgeleri Gmail üzerinden e-posta ile bildirir. `gonder.sh` ile zamanlanabilir.

## Kurulum

```bash
pip install pandas openpyxl streamlit
python create_sample.py      # seferler.xlsx üretir
python create_belgeler.py    # belgeler.xlsx üretir
python -m streamlit run app.py
python -m streamlit run belge_takip.py
```

E-posta için `.env` dosyası gerekir:

```
GMAIL_ADRES=...
GMAIL_UYGULAMA_SIFRESI=...
ALICI_ADRES=...
```

## Ekran görüntüleri

Görüntüler `vitrin/` klasöründedir.
