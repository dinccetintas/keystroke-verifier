# 01 — Doğrulama metrikleri

## Nedir

Doğrulayıcı her deneme için bir **skor** üretir; skor bir **eşiğin** üstündeyse deneme kabul edilir.
Metrikler, eşik değiştikçe iki hata türünün nasıl değiştiğini ölçer.

**Bu projede yön sabittir (brief böyle tanımlıyor):** pozitif sınıf = *gerçek kullanıcı*, yüksek skor =
daha gerçek. Fraud tespitinden gelen alışkanlık tersidir (pozitif = fraud). Karıştırmamak için tablo:

| Olay | Brief'teki ad | Fraud dilindeki karşılığı | Bedeli |
| --- | --- | --- | --- |
| Gerçek kullanıcı kabul edildi | True positive, **TPR** | Doğru "temiz" | — |
| Gerçek kullanıcı reddedildi | False negative, **FNR = 1 − TPR** | Yanlış alarm | Sürtünme, destek çağrısı, kayıp müşteri |
| Sahteci reddedildi | True negative, **TNR = 1 − FPR** | Yakalanan fraud (fraud recall'u) | — |
| Sahteci kabul edildi | False positive, **FPR** | Kaçan fraud | Dolandırıcılık zararı |

- **ROC eğrisi:** eşik en katıdan en gevşeğe kayarken (FPR, TPR) noktalarının çizdiği eğri.
- **AUC:** eğrinin altındaki alan. Anlamı: rastgele seçilen bir gerçek denemenin skorunun, rastgele
  seçilen bir sahte denemenin skorundan yüksek olma olasılığı. Eşikten bağımsız sıralama kalitesi.
- **Çalışma noktası:** eğri üzerinde seçilmiş tek bir eşik. Brief ikisini istiyor:
  - **FPR @ TPR = %95** — "gerçek kullanıcıların %95'ini kabul etmeye söz verirsek sahtecilerin yüzde
    kaçı geçer?" Kullanılabilirlik öncelikli nokta.
  - **FNR @ TNR = %99** — "sahtecilerin %99'unu durdurmaya söz verirsek gerçek kullanıcıların yüzde
    kaçını engelleriz?" Güvenlik öncelikli nokta.
- **EER:** FPR ile FNR'nin eşit olduğu nokta. Yalnızca literatürle kıyas için; hiçbir ürün bu noktada
  çalışmak zorunda değil.

## Neden önemli

**Accuracy neden olmaz.** Bir kullanıcının test setinde 200 gerçek, 640 sahte deneme var. Her şeye
"sahte" diyen bir model 640 / 840 = %76,2 accuracy alır ve tek bir gerçek kullanıcıyı içeri almaz.

**Precision ve PR-AUC neden olmaz.** Precision sınıf oranına bağlıdır; test setindeki oran (%76 sahte)
yapaydır, production'daki oran bilinmez ve çok farklıdır. Aynı model, iki farklı oranda (sayılar
örnektir, sonuç değildir; model sahtecilerin %99'unu yakalıyor, gerçek kullanıcıların %10'unu engelliyor):

| Ortam | Sahteci oranı | "Engelle" kararlarının isabeti |
| --- | --- | --- |
| Test seti | 640 / 840 ≈ %76 | 633,6 / (633,6 + 20) ≈ **%97** |
| Production (varsayım: 100.000 girişte 100 sahteci) | %0,1 | 99 / (99 + 9.990) ≈ **%1** |

TPR ve FPR ise her biri tek bir sınıfın içinde hesaplanır, orandan etkilenmez; laboratuvardan
production'a taşınan sayılar bunlardır. Production oranı bilindiğinde precision bu ikisinden Bayes
kuralıyla türetilir. Brief'in ROC tabanlı metrik seçmesinin nedeni bu.

**Eşik bir maliyet kararıdır.** Beklenen maliyet, eşik `t` için:

```
maliyet(t) = P(sahteci) × FPR(t) × C_dolandırıcılık
           + P(gerçek)  × FNR(t) × (C_sürtünme + C_operasyon)
```

İki hata türü, üç maliyet kalemi: sürtünme ve operasyon (inceleme, ek doğrulama) aynı hatadan,
gerçek kullanıcının reddinden doğar. Maliyetleri biz bilmiyoruz; bizim işimiz eğriyi ve iki uç
çalışma noktasını dürüstçe vermek, eşiği fraud ekibi seçer.

**Pooled metrik neden daha zor.** *Pooled* = tüm kullanıcıların skorları tek havuzda, **tek global
eşik**; production böyle çalışır ve birincil sayı budur. *Kişi bazlı* = her kullanıcı için ayrı ROC,
sonra ortalama ve en kötü kişi. Her kullanıcı kendi içinde iyi ayrışsa bile skor ölçekleri farklıysa
(birinin gerçek skorları −5 civarı, diğerinin −20) tek eşik ikisine birden uymaz; pooled metrik kişi
bazlı ortalamadan kötü çıkar. Skor normalizasyonunun çözdüğü sorun budur.

**Sayıların kabalığı.** Kişi başı 640 sahte denemede %1 FPR = 6 deneme; kişi bazlı FNR@TNR99 birkaç
denemeye bağlıdır ve gürültülüdür. Havuzda 17 × 640 = 10.880 sahte deneme var, %1'i 108.

## Bu projede nerede

- `evaluate.py` — brief'in scorer'ı. `fpr@tpr0.95`: TPR ≥ 0,95'e ulaşan ilk ROC noktasının FPR'si.
  `fnr@tnr0.99`: FPR ≤ 0,01 olan noktalardaki en yüksek TPR'nin 1'den farkı. Üç görünüm: pooled,
  kişi bazlı ortalama, kişi bazlı en kötü.
- `tests/test_reference_scorer.py` — yönü sabitler: skorun işareti ters çevrilirse AUC 0 olur.
- Karar 001 ve 002 — birincil seçim metriği ve gürültü tabanı.
- Eşik aktarımı (plan): scorer eşiği test verisinde seçer; production'da eşik önceden sabittir.

## Mülakatta nasıl anlatılır

> "Pozitif sınıf gerçek kullanıcı. İki hata var: gerçek kullanıcıyı engellemek sürtünme, sahteciyi
> geçirmek dolandırıcılık. Accuracy ve precision sınıf oranına bağlı, test setindeki oran yapay;
> o yüzden orandan bağımsız TPR ve FPR'ye bakıyoruz ve iki çalışma noktası veriyoruz: biri
> kullanılabilirliği, diğeri güvenliği sabitliyor. Birincil sayı pooled, çünkü production tek eşik kullanır."

Olası takip soruları:
- "Precision'ı hiç mi raporlamazsın?" — Production oranı için bir varsayım verilirse TPR/FPR'den
  türetirim; test setindeki oranla hesaplanan precision yanıltıcıdır.
- "FNR@TNR99 neden gürültülü?" — Eşiği belirleyen şey sahte skorların en üst %1'lik kuyruğu; havuzda
  yaklaşık 108 deneme.
- "Scorer eşiği test verisinde seçiyor, bu sızıntı değil mi?" — Metriğin tanımı olarak herkes için
  aynı; ama production eşiği dev'de seçilmeli. Bu yüzden eşik aktarımını ayrıca raporluyoruz.

## Kaynak

- Brief, "Part 4 — Evaluation": metrik tanımları, pooled ve kişi bazlı görünümler (`study/brief.md`).
- `evaluate.py`: referans scorer'ın kendisi.
- scikit-learn belgeleri, `roc_curve` ve `roc_auc_score`:
  https://scikit-learn.org/stable/modules/model_evaluation.html#roc-metrics
