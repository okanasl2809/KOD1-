# Trend+Dönüş Kombo portföy sınaması

`portfoy_test.py`, göstergenin v2 kurallarını ortak sermayeli portföy olarak Python'da çalıştırır.
Veri TradingView `get-ohlcv` (günlük, format=columns) çıktısıdır; depoda tutulmaz.

Denenen: BTC, ETH, SPY, QQQ, NVDA, XU100 (2007/2017 - 2026). Denenmeyen: Altın, AAPL.
XU100 TL bazındadır; dolar portföyüne eklenmesi sonucu şişirir.

| Portföy (XU100 dahil) | Yıllık | En büyük düşüş | Sharpe (aylık) |
|---|---|---|---|
| Strateji | %16,7 | %26,5 | 1,00 |
| Al-tut, eşit ağırlık | %23,9 | %64,1 | 0,94 |
| Al-tut, aynı ortalama pozisyon | %14,7 | %44,7 | 0,95 |

- Komşu ayarlarda sonuç benzer kalıyor (tek tek değiştirildi).
- Rastgele giriş (100 deneme): trend motoru Sharpe'ta 97/100'ü geçiyor, dönüş motoru 79/100.
- NVDA, BTC, ETH çıkarılınca yıllık %5,2, Sharpe 0,68.
- En iyi 20 işlem toplam kârın %96'sı.
