# 03 — Skor normalizasyonu ve kohort

## Nedir

Her kullanıcının şablonu farklı ölçekte skor üretir. Normalizasyon, skorları "bu deneme sıradan bir
yabancıdan ne kadar daha iyi" ölçeğine çevirir; böylece tek bir global eşik herkese uyar.

**Kohort:** normalizasyon istatistiklerini hesaplamak için kullanılan "sıradan yabancılar" grubu.
Kimin kohort olabileceği bir sızıntı kuralıdır (aşağıda).

Üç yaygın yöntem (`s` ham skor, `t` şablon, `x` test denemesi):

| Yöntem | Ne zaman hesaplanır | Formül | Sezgi |
| --- | --- | --- | --- |
| **Z-norm** | Enrolment anında, şablon başına bir kez | `(s − μ_t) / σ_t`; μ_t, σ_t = kohort denemelerinin bu şablona karşı skorları | "Bu şablon yabancılara genelde ne skor verir?" |
| **T-norm** | Test anında, deneme başına | `(s − μ_x) / σ_x`; μ_x, σ_x = bu denemenin kohort şablonlarına karşı skorları | "Bu deneme herkese ne kadar benziyor?" |
| **S-norm** | İkisi birden | Z-norm ve T-norm skorlarının ortalaması | İki yönü dengeler |

## Neden önemli

**Sorun, sayılarla.** İki kullanıcı, ikisi de kendi içinde mükemmel ayrışıyor:

| Kullanıcı | Gerçek skorlar | Sahte skorlar |
| --- | --- | --- |
| A (tutarlı yazıyor) | ≈ −5 | ≈ −15 |
| B (değişken yazıyor) | ≈ −20 | ≈ −40 |

Eşik −10 ise A'nın gerçek denemeleri kabul, B'ninkilerin hepsi ret. Kişi bazlı AUC ikisinde de 1,
pooled metrik kötü.

**Z-norm ile:**
- A: kohort skorları ortalama −15, sapma 3 → gerçek deneme (−5 + 15) / 3 ≈ **+3,3**
- B: kohort skorları ortalama −40, sapma 6 → gerçek deneme (−20 + 40) / 6 ≈ **+3,3**

Artık tek eşik (ör. +2) ikisine de uyar.

**Önemli matematiksel gözlem.** Z-norm her şablona ayrı bir artan doğrusal dönüşüm uygular
(σ_t > 0). Bir kullanıcının skorlarının sırası değişmez, bu yüzden **kişi bazlı AUC ve kişi bazlı EER
Z-norm'dan hiç etkilenmez; yalnızca pooled metrikler değişir.** T-norm ise deneme başına farklı
dönüşüm uyguladığı için kişi içindeki sırayı da değiştirebilir. Deneyde bunu bir sağlama olarak
kullanacağız: Z-norm sonrası kişi bazlı AUC değişirse kodda hata var.

**Kohort kuralı (brief, Rules):** *"normalisation cohorts and background sets must come from
development subjects or your Part 1 data."*
- Diğer eval kişileri kohort olamaz: onlar testteki sahtecilerin kendisi. Kohortu onlarla kurmak,
  "sıradan yabancı" ölçüsünü sınavda bizi deneyecek kişilere göre ayarlamaktır. Production'da
  saldırganı önceden tanımayız.
- Kural kişiye göredir, denemeye göre değil: diğer eval kişilerinin yalnızca oturum 1-4'ü de yasak.

## Bu projede nerede

- `src/keystroke/verify/normalise.py` (Gün 3, ucuz basamaklar).
- Dev-CV'de val yarısındaki bir kişinin kohortu = **eğitim yarısındaki 17 dev kişisi** (val yarısı
  eval'in aynası olduğu için orası kohort olamaz). Eval'de kohort = 34 dev kişisi, isteğe bağlı dış veri.
- Hipotez H4 (plan): normalizasyon pooled metrikleri kişi bazlı metriklerden fazla iyileştirir.
  Yukarıdaki gözlemden Z-norm için kişi bazlı tarafın değişmemesi beklenir.
- Adil baseline: `baseline_scores.csv` normalizasyonsuz (brief tanımı); normalizasyonlu scaled
  Manhattan ayrı bir satır olarak raporlanır, kazancın kaynağı ayrışsın diye.
- **Açık tasarım kararı (Gün 3):** kohortun hangi denemeleri kullanılacak. Aday: sahte test
  örneklemesinin aynası (oturum 5-8, her oturumdan rep 1-10), böylece kohort test anındaki sahtecilere
  benzer koşulda yazılmış olur.

## Mülakatta nasıl anlatılır

> "Her kullanıcının şablonu farklı ölçekte skor veriyor; production tek eşik kullandığı için bu pooled
> metriği bozuyor. Z-norm'da her şablona geliştirme kişilerinden bir kohort skorlatıp skoru 'tipik bir
> yabancıdan kaç standart sapma iyi' ölçeğine çeviriyorum. Bu dönüşüm kişi içindeki sırayı korur, yani
> kişi bazlı AUC değişmez, yalnızca pooled iyileşir. Kohort asla değerlendirme kişilerinden gelmez."

Olası takip soruları:
- "k=10'da σ_t güvenilir mi?" — σ_t şablona karşı skorlanan kohort denemelerinden gelir, şablonun
  10 denemesinden değil; kohort büyükse kararlıdır. Ama şablonun kendisi gürültülü olduğu için
  kohort skorları da daha dağınık olur.
- "Kohort kişileri sahtecilerden çok farklıysa?" — Normalizasyon yanlış ölçeklenir; bu yüzden kohortu
  test koşuluna benzer seçiyoruz ve dış veri eklemenin etkisini ayrıca ölçüyoruz.

## Kaynak

- Brief, "Rules" (kohort kuralı) ve "Part 4" (pooled metrik, tek global eşik) — `study/brief.md`.
- Z-norm ve T-norm konuşmacı doğrulama literatüründen gelir. Sık atıf yapılan bir kaynak:
  R. Auckenthaler, M. Carey, H. Lloyd-Thomas, "Score Normalization for Text-Independent Speaker
  Verification Systems", *Digital Signal Processing* 10(1-3): 42-54, 2000
  (https://dblp.org/rec/journals/dsp/AuckenthalerCL00.html). Bibliyografik bilgi doğrulandı; tam metin
  henüz okunmadı, bu sayfadaki formüller ona dayanmıyor.
- Z-norm'un kişi bazlı AUC'yi değiştirmediği iddiası tanımdan çıkar: AUC sıralamaya bağlıdır ve artan
  dönüşüm sıralamayı korur.
