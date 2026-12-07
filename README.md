# TradingView Pine Script dosyaları

| Dosya | Tür | Ne işe yarar |
|---|---|---|
| `skr_sistem_strateji.pine` | **Strateji** | Ana alım-satım sistemi. TSI + sıkışma + Ichimoku (MEMATİ/POLAT) + OBV trend/uyumsuzluk + üst zaman dilimi onayını puanlayarak işlem açar; stop, hedef, başa baş ve iz süren stop içerir. Strategy Tester ile geçmiş test yapılır. |
| `skr_11tf_obv_tablosu.pine` | Gösterge | 11 zaman dilimli MEMATİ/POLAT alarm ve OBV tablosu (izleme paneli). |
| `tsi_choch_strategy.pine` | Strateji | Sadece TSI + CHoCH'tan oluşan önceki basit strateji. |
| `tsi_choch.pine` | Gösterge | Orijinal TSI oversold → CHoCH göstergesi. |
| `obv_trend_uyumsuzluk_sikisma.pine` | Gösterge (v4) | OBV trend çizgisi, kırılım, uyumsuzluk ve sıkışma alarmları. |

## Kurulum
1. TradingView → Pine Editor → dosya içeriğini yapıştır → *Add to chart*.
2. Strateji sonuçları için **Strategy Tester** sekmesi.
3. Alarm: Alarm oluştur → Koşul olarak göstergeyi/stratejiyi seç → **"Any alert() function call"**.
| `mtf_smc_analiz_sistemi.pine` | Gösterge | 4H yön → 1H likidite (EQH/EQL, OB, FVG) → 15m BOS/ChoCH → 5m tetik + haber filtresi. Kontrol listesi tablosu, giriş/SL/TP çizimi, alarmlar. Rehber: `MTF_SMC_REHBER.md` |
| `mtf_smc_strateji.pine` | **Strateji** | `mtf_smc_analiz_sistemi.pine` ile aynı mantık; Strategy Tester'da geriye dönük test için. %1 risk, TP1 (%50) + TP2 (3R), TP1 sonrası başa baş stop. |
| `mtf_smc_4h_rapor.pine` | Gösterge | Her 4 saatte alarmla genel durum raporu (4H yön, 1H likidite/süpürme, 15m yapı, plan, haber). Yön değişimi ve süpürme alarmı da var. |
