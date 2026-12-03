# 04 — Scaled Manhattan (baseline dedektör)

## Nedir

Bir kişinin şablonu iki vektörden oluşur, ikisi de yalnızca o kişinin enrolment denemelerinden:

- **ortalama** `μ_j`: her özelliğin (31 zamanlama) ortalaması,
- **ortalama mutlak sapma (MAD)** `a_j = ortalama_i |x_ij − μ_j|`: kişinin o özellikte ne kadar oynadığı.

Yeni bir deneme `x` için skor: `s(x) = − Σ_j |x_j − μ_j| / a_j`.

Sözle: her özellikte "ortalamadan kaç tipik sapma uzaktasın", 31 özellik boyunca toplanır, eksiyle
çarpılır. Ortalama vektörün kendisi 0 alır (en yüksek skor). Uzaklaştıkça skor daha negatif olur.

**Küçük sayısal örnek** (2 özellik):

| | H.t | DD.t.i |
| --- | --- | --- |
| Enrolment 1 | 0,10 | 0,20 |
| Enrolment 2 | 0,14 | 0,40 |
| μ | 0,12 | 0,30 |
| a (MAD) | 0,02 | 0,10 |
| Test x | 0,16 | 0,30 |
| \|x − μ\| / a | 0,04 / 0,02 = 2 | 0 / 0,10 = 0 |

Skor = −(2 + 0) = **−2**. H.t'deki 0,04 s'lik fark, bu kişi H.t'de çok tutarlı olduğu için (a = 0,02)
2 sapma sayılır. Aynı fark DD.t.i'de olsaydı yalnızca 0,4 sapma sayılırdı.

## Neden önemli

- **Ölçekleme kişiye özel.** Düz Manhattan her milisaniyeyi eşit sayar; scaled Manhattan "bu kişi için
  bu fark olağan mı" diye sorar. K&M 2009'da 14 dedektör arasında birinci (EER 0,096); düz Manhattan
  0,153.
- **Birime bağlı değil.** Bir özelliği sabit bir sayıyla çarpmak (saniye → milisaniye) hem farkı hem
  MAD'i aynı oranda büyütür; skor değişmez. Testlerimiz bunu sabitliyor.
- **Kırılgan nokta: küçük MAD.** Payda sıfıra yaklaşırsa o tek özellik skoru domine eder; sıfırsa
  bölme tanımsız. k = 10'da MAD 10 denemeden tahmin edildiği için gürültülü. P4 tahmininin (k = 10
  daha kötü) gerekçesi bu.
- **Taban (Karar 003):** MAD en az 0,0002 s, yani saat doğruluğu. Dev'de en küçük MAD 0,0025 s;
  taban hiç tetiklenmiyor, yalnızca koruma.
- **İşaret.** Makale skoru "anomali" olarak verir (yüksek = yabancı); brief'in scorer'ı "yüksek = gerçek"
  bekler. Eksi işareti bunu çevirir; unutulursa AUC 1 − AUC olur (scorer testimiz bunu gösteriyor).
- **Ölçek kişiye göre değişir.** Tutarlı yazan biri için sahte skorlar çok negatif, tutarsız biri için
  daha az negatif çıkar; tek global eşik ikisine birden uymaz. P5'in (pooled AUC < kişi bazlı AUC) ve
  wiki 03'ün konusu.

## Bu projede nerede

- `src/keystroke/verify/baseline.py` — şablon kurma ve skorlama.
- `docs/decisions/001-evaluation-protocol.md` — MAD'in ortalama etrafında alınması yorumu.
- `docs/decisions/003-mad-floor.md` — sıfır sapma tabanı.
- Gün 1 B10: K&M protokolüyle yeniden üretim (P1, P2).

## Mülakatta nasıl anlatılır

> "Baseline her kişi için 31 zamanlamanın ortalamasını ve ortalama mutlak sapmasını tutuyor. Yeni bir
> denemede her özellikteki farkı o kişinin tipik sapmasına bölüp topluyorum; yani 'senin için kaç
> sapma uzaktayız'. Birimden bağımsız, parametresiz ve CMU benchmark'ında en iyi klasik dedektör.
> Zayıf yanı: sapma 10 denemeden tahmin edilince gürültülü, ve skor ölçeği kişiden kişiye değiştiği
> için tek global eşik zor."

Olası takip: *"Neden standart sapma değil de ortalama mutlak sapma?"* — Mutlak sapma uç değerlere daha
az duyarlı; bir denemede yaşanan duraksama (ör. 1 saniyelik bekleme) karesi alınınca sapmayı çok daha
fazla şişirirdi. Bu bizim gerekçemiz; makale seçimi yalnızca Araújo vd.'ye atfediyor.

## Kaynak

- Killourhy, K. S. & Maxion, R. A. (2009). *Comparing Anomaly-Detection Algorithms for Keystroke
  Dynamics.* DSN 2009. Bölüm 5.5 (dedektör tanımı), Tablo 2 (EER 0,096 / 0,069).
  http://www.cs.cmu.edu/~keystroke/KillourhyMaxion09.pdf — 2026-12-02'de okundu.
- CMU benchmark sayfası (saat doğruluğu ±200 µs; yayınlanan EER tablosu):
  https://www.cs.cmu.edu/~keystroke/
- Brief, "Part 3 — Baseline".
