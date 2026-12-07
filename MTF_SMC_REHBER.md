# MTF SMC Analiz Sistemi — Rehber

Dosya: `mtf_smc_analiz_sistemi.pine` (Pine v6 gösterge). Grafiği **5 dakikaya** koy.

## 1. Sistem tek cümlede
**4H yönü söyler → 1H likiditenin nerede toplandığını gösterir → 15m yapının değiştiğini onaylar → 5m'de işleme girilir.**
Bir adım eksikse işlem yok. Tablo sana hangi adımda beklediğini söyler.

## 2. Her adımın sayısal tanımı (kod bunu uygular)

| Adım | Soru | Kodun kuralı |
|---|---|---|
| **4H** | Hangi yön? | Swing pivotlarla yapı: son swing high'ı kapanışla kıran = yükseliş, swing low'u kıran = düşüş. Ayrıca 4H aralığın %50'si (denge): altı Discount, üstü Premium. 4H OB/FVG = arz-talep bölgesi. |
| **1H** | Likidite nerede? | **EQH/EQL**: iki swing arası fark ≤ 0.15 ATR. Ek olarak 1H/4H son swing high/low (BSL/SSL). **Süpürme**: fitil seviyeyi geçer, mum seviyenin *geri içinde kapanır*. Kapanışla kırılırsa süpürme değil kırılımdır, sinyal vermez. |
| **15m** | Yapı değişti mi? | Süpürmeden **sonra** gelen BOS veya ChoCH (isteğe bağlı sadece ChoCH). Süpürmeden önceki yapı sayılmaz. |
| **5m** | Şimdi gir | Süpürme ve 15m onayından sonra 5m BOS/ChoCH, son 6 bar içinde. Giriş = tetik mumunun kapanışı. |

- **BOS** = trend yönünde son swing'in kapanışla kırılması. **ChoCH** = ters yönde ilk kırılım (trend değişimi).
- **FVG** = 3 mumluk boşluk (≥ 0.10 ATR), kapanışla delinince silinir.
- **OB** = itki mumundan önceki son ters mum. İtki mumu ≥ 1 ATR gövdeli olmalı ve son 10 barın tepesini/dibini kapanışla kırmalı. Kırılım yoksa OB sayılmaz.
- Stop: süpürmenin en uç noktasının ötesi + 0.3 ATR. Stop 1H ATR'nin 2.5 katından genişse işlem atlanır.
- TP1: en yakın karşı likidite (EQH/swing). TP2: 3R.

## 3. Haber katmanı (NFP / CPI / FOMC / Jobless)
- Haberden 15 dk önce ve 15 dk sonra **sinyal verilmez** (turuncu zemin).
- Jobless Claims her Perşembe 08:30 ET otomatik. NFP/CPI/FOMC için tarihler ayarlardan girilir (NFP her zaman ayın ilk Cuması **değil**; bu yüzden otomatik değil).
- Önceden girilenler (kaynak: BLS ve Fed takvimleri, saatler 08:30 ET / FOMC 14:00 ET): FOMC **9 Ara 2026**, CPI **10 Ara 2026**, NFP **8 Oca 2027**, CPI **13 Oca 2027**. Tarihler değişebilir; resmi takvimden kontrol et.
- Haber sonrası sonucu ayarlardan seçersen (`Haber Sonucu → Yön`) tablo sembolün yönünü gösterir (XAUUSD, DXY, USDxxx, xxxUSD için).

| Haber | Fazla / yüksek | Az / düşük |
|---|---|---|
| NFP | USD↑ Altın↓ | USD↓ Altın↑ |
| CPI | USD↑ Altın↓ | USD↓ Altın↑ |
| FOMC | Faiz artışı/şahin: USD↑ Altın↓ | İndirim/güvercin: USD↓ Altın↑ |
| Jobless | **Yüksek: USD↓ Altın↑** | Düşük: USD↑ Altın↓ |

**Önemli uyarı:** Bu tablo sadece "genelde" doğrudur. Önemli olan sayının *beklentiye göre* sürprizi ve Fed'in bunu nasıl fiyatladığıdır. Araştırmada gördüğüm broker analizleri NFP sonrası altının sürprize ters yönde hareket ettiğini ortalamada gösteriyor, ama farklı çalışmalar farklı sonuç veriyor ve etki saatler içinde zayıflıyor. Şubat 2026'da güçlü NFP'ye rağmen altın düşmedi. İlk dakikalardaki hareket sık sık sahte çıkar. Kural: **haber anında işlem yok; haberden sonra yapı oturunca sistem yine 4H→1H→15m→5m sırasını izler.**

## 4. Tabloyu nasıl okursun
1. **4H Yön** NÖTR ise → işlem yok.
2. **Alt/Üst likidite** satırında "✓ SÜPÜRÜLDÜ" bekle. Yön yükselişse alt likidite (SSL) süpürülmeli, düşüşse üst (BSL).
3. **15m yapı** ✓ olmadan 5m'e bakma.
4. **Tetik** ✓ olunca üçgen + etiket (giriş/SL/TP1/TP2) çıkar.
5. **SONUÇ** satırı "BEKLE: …" ile eksik adımı yazar.

Kurulum skoru /6: yön, süpürme, POI teması, Discount/Premium, 15m onay, tetik. Sinyal için yön+süpürme+15m+tetik şart; POI ve Discount'u ayarlardan zorunlu yapabilirsin.

## 5. Hatalarını azaltacak kurallar
- Adım atlama yok. Çoğu hata 4H yönüne ters işlemden veya süpürme olmadan 5m'de erken girişten gelir.
- Aynı süpürme için tek sinyal verilir (tekrar giriş yok).
- Sinyal sadece **mum kapanışında** gelir, sonradan kaybolmaz.
- Seans filtresini aç (London 02-05, NY 07-10, New York saati). Bunlar sık kullanılan pencerelerdir ama kesin bir standart yoktur; ayarlardan değiştir.
- Önce replay/demo'da en az 30-50 sinyali kendi gözünle değerlendir.

## 6. Sınırlar (dürüst not)
- Bu kod burada **TradingView'de derlenip test edilmedi** (bu ortamda TradingView yok). Pine Editor'e yapıştırıp hata verirse hata satırını bana ilet, düzeltirim.
- SMC kavramları kaynaklara göre farklı tanımlanır; ben yukarıdaki sayısal tanımları seçtim. Performansını gösteren bağımsız bir çalışma bulamadım. Geriye dönük kanıt yok, yani bu bir **disiplin ve checklist aracı**, kâr garantisi değil.
- HTF sinyalleri o HTF mum kapanınca görünür (repaint olmaması için). 4H için bu gecikme doğaldır.
- Ayarlar (pivot uzunluğu, ATR toleransları) sembole göre ince ayar ister. Altın için varsayılanlar mantıklı başlangıçtır.

## Kaynaklar
- [Top-down MTF (ICT/SMC)](https://tradingstrategyguides.com/day-10-multi-timeframe-analysis-ict-smc-the-top-down-approach-explained/)
- [SMC Entry Models Cheatsheet](https://my.tradingview.com/chart/EURUSD/QMjVhvIn-SMC-Entry-Models-Cheatsheet)
- [Equal Highs/Lows as Liquidity](https://www.luxalgo.com/library/concept/equal-highs-lows-as-liquidity/)
- [Liquidity sweep nedir](https://www.tradingview.com/chart/EURUSD/q8GInP0z-What-Is-a-Liquidity-Sweep-and-How-Can-You-Use-It-in-Trading)
- [Premium & Discount](https://www.luxalgo.com/library/concept/premium-and-discount.md)
- [Fed FOMC takvimi](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)
- [BLS CPI takvimi](https://www.bls.gov/schedule/news_release/cpi.htm)
- [BLS Employment Situation takvimi](https://www.bls.gov/schedule/news_release/empsit.htm)
- [FXStreet: Altının NFP sürprizlerine tepkisi](https://www.fxstreet.com/analysis/us-june-nonfarm-payrolls-preview-analyzing-gold-price-reaction-to-nfp-surprises-202307061107)

## 7. Backtest (strateji sürümü)
`mtf_smc_strateji.pine` göstergeyle aynı kuralları işletir. Strategy Tester'da şunlara bak: işlem sayısı (en az 100 olmadan sonuca güvenme), profit factor, maksimum düşüş, ve sonuçların farklı aylarda tutarlı olup olmadığı. Komisyon %0.02 ve 2 tick kayma varsayılır; kendi brokerına göre değiştir. TradingView'in kendi geçmiş veri sınırı (özellikle 5m) test süresini kısıtlar. Sonuçlar gelecek için garanti değildir.

## 8. 4 saatte bir bilgi alarmı (`mtf_smc_4h_rapor.pine`)
1. Pine Editor'e yapıştır → Add to chart (5m, 1H veya 4H grafik olur).
2. Alarm oluştur → Koşul: **MTF SMC 4H Bilgi Raporu** → **"alert() işlev çağrılarının herhangi biri"** → Bildirim: uygulama/e-posta.
3. Her 4H mum açılışında rapor gelir: yön, Premium/Discount, 1H alt/üst likidite, son süpürme, 15m yapı, "şimdi ne bekliyorum" planı ve yaklaşan haber.
4. Ayrıca 4H yön değişince ve 1H likidite süpürülünce ayrı bildirim gelir (ayarlardan kapatılabilir).
Not: Alarm tek bir sembol için kurulur; XAUUSD için bir, başka sembol için ayrı alarm gerekir.

## 9. AL / SAT bildirimleri
- **Rapor göstergesi:** Her mesajın başında `KARAR:` satırı gelir: `⚪ BEKLE`, `🟢 YÖN: AL`, `🔴 YÖN: SAT`, `🟡 AL/SAT KURULUMU başladı` veya `🟡 HAZIRLANIYOR`.
- **Giriş göstergesi** (`mtf_smc_analiz_sistemi.pine`), alarm koşulu "alert() işlev çağrılarının herhangi biri":
  - `🟡 AL/SAT kurulumu olgunlaşıyor`: süpürme + 15m onay tamam, sadece 5m tetik eksik. Grafiğe bak.
  - `🟢 AL (LONG)` / `🔴 SAT (SHORT)`: giriş, stop, TP1, TP2 ve skor ile birlikte gelir.
- Tek alarm yeterli: giriş göstergesinde "alert() işlev çağrılarının herhangi biri"ni seç. Eski LONG/SHORT `alertcondition` seçenekleri de durur ama mesajı kısadır.

## 10. Aşama sistemi (net uyarı dili)
Resimdeki sıra (4H Yön → 1H Likidite → 15m BOS/ChoCH → 5m Place trade) 4 aşama olarak uyarılara çevrildi. Her mesaj hangi aşamada olduğunu, neyin tamam olduğunu ve ne yapacağını yazar:

| Uyarı | Anlamı | Ne yaparsın |
|---|---|---|
| ⚪ AŞAMA 1/4 – YÖN BELLİ | 4H yön var, sadece o yönde ara | Hiçbir şey yapma. 1H'de likidite süpürmesini izle. |
| 🟡 AŞAMA 2/4 – LİKİDİTE ALINDI | 1H likidite süpürüldü | 15m grafiğe geç, BOS/ChoCH bekle. Girme. |
| 🟠 AŞAMA 3/4 – 15m ONAY GELDİ | Süpürme sonrası 15m yapı onayladı | 5m grafiğe geç, 5m BOS/ChoCH kapanışını bekle. Planlanan stop mesajda yazar. Girme. |
| 🟢 AŞAMA 4/4 → AL/SAT | 5m tetik geldi | Giriş, stop, TP1, TP2 ile gelir. Grafik, haber ve spread'i kontrol et, sonra gir. |
| ⛔ TETİK GELDİ AMA ENGELLİ | Tetik var, filtre engelliyor (haber, seans, geniş stop) | Alma. Sebep mesajda yazar. |
| ❌ KURULUM İPTAL | 4H yön döndü, süpürme ucu kırıldı (sahte süpürme) veya süre doldu | Bu kurulumu bırak. Yeni süpürme bekle. |

Her mesajda ✅/⬜ ile dört adımın durumu görünür. "Bonus" satırı fiyatın doğru bölgede (Discount/Premium) olup olmadığını ve OB/FVG teması olup olmadığını gösterir.
Yeni kural: süpürmenin ucu (long'da dip) sonradan kırılırsa süpürme sahte sayılır ve kurulum iptal olur.
