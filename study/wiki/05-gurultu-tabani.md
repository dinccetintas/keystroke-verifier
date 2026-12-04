# 05 — Gürültü tabanı: kişi bloklu bootstrap, eşli fark, A/A testi

## Nedir

Bir model 0,854 AUC aldı, diğeri 0,860. Bu 0,006'lık fark gerçek mi, şans mı? **Gürültü tabanı**, hiçbir
şey değişmediğinde şans eseri görülebilecek farkın büyüklüğüdür. Üç araçla ölçüyoruz:

| Araç | Cevapladığı soru |
| --- | --- |
| **Kişi bloklu bootstrap** | "Başka 17 kişi gelseydi bu sayı ne kadar oynardı?" |
| **Eşli fark** | "Aynı kişilerde iki model arasındaki fark ne kadar oynardı?" |
| **A/A testi** | "İki eşit model arasında şansla ne kadar fark çıkıyor?" |

**Bootstrap, tek cümlede:** elimizdeki örneği evren yerine koyup ondan iadeli örnek çekmek. Her çekişte
metriği yeniden hesaplarsın; 1000 çekişin %2,5 ve %97,5 yüzdelikleri %95 güven aralığıdır (yüzdelik
yöntemi).

## Neden önemli

**1. Ne yeniden örneklenir? Kişi, satır değil.** Bir val yarısında 28.560 satır var ama yalnızca 17 kişi.
Bir kişinin 840 satırı aynı şablonu ve aynı yazanı paylaşır, birbirinden bağımsız değildir. Satırları
tek tek örneklemek "28.560 bağımsız gözlemim var" demek olur. Bizim verimizde (fold r0_h0, k = 200,
AUC 0,925):

| Yöntem | %95 CI | Genişlik |
| --- | --- | --- |
| Satır bazlı bootstrap | [0,920; 0,930] | 0,010 |
| **Kişi bloklu bootstrap** | [0,886; 0,961] | **0,076** |

Gerçek belirsizlik 7,7 kat daha büyük. Nedeni de tabloda görünüyor: aynı fold'da kişi bazlı AUC 0,79 ile
1,00 arasında değişiyor. Hangi 17 kişinin geldiği, sayıyı satırlardaki gürültüden çok daha fazla oynatıyor.
Satır bazlı aralık bu yüzden yanıltıcı derecede güven verir.

**2. Eşli fark neden?** İki modeli ayrı ayrı bootstrap'lersen, ikisinin aralığı da "bu 17 kişi zor muydu"
belirsizliğini taşır ve büyük ölçüde örtüşür. Eşli bootstrap'te her çekişte **aynı kişiler** iki modele
birden uygulanır ve farkı alınır. Zor kişiler iki modeli birlikte aşağı çeker, farkta birbirini götürür.
Geriye yalnızca "modeller bu kişilerde ne kadar farklı" kalır. İki özdeş dosyanın farkı bu yüzden tam
olarak [0, 0] çıkar (testimiz bunu sabitliyor).

**3. A/A testi neden?** Bootstrap aralıkları "bu 17 kişi" belirsizliğini ölçer. Ama modelin kendisinin de
gürültüsü var: şablon, sınırlı sayıda denemeden tahmin ediliyor. A/A testi iki **eşit** modeli
karşılaştırır. Gerçek fark sıfır olduğu için iki şey öğreniriz:

- **Bootstrap doğru mu?** %95 aralıklar sıfırı yaklaşık %95 oranla içermeli. Bizde 0,90-1,00 (50 aralıkta
  ±0,03 olağan). Sağlam.
- **Şansla ne kadar fark çıkıyor?** k ortalamasında pooled AUC farkının sd'si 5 çiftle 0,0027 çıkmıştı;
  200 çiftle 0,0034 (2026-12-04). Eşik bunun 3 katı, yukarı yuvarlanmış: 0,008'den **0,011**'e çıktı.
  Ders: 5 değerden hesaplanan bir yayılım kaba bir tahmin; eşiğe yakın bir karar, ölçümün kendisini
  sağlamlaştırmayı gerektirdi (Karar 002, ek 1).

**4. A/A'nın iki kolu da neden yeniden örneklendi?** İadeli çekişte n satırdan ortalama yalnızca
`1 − (1 − 1/n)^n ≈ 1 − 1/e ≈ %63`'ü farklı olur; k = 10'da yaklaşık 6,5 farklı deneme. Yeniden
örneklenmiş şablon orijinalden **gerçekten** biraz kötüdür. Orijinali bununla karşılaştırsaydık sıfırdan
farklı bir sonucun bootstrap hatası mı yoksa bu gerçek kötüleşme mi olduğunu ayıramazdık. İki kolu da
farklı seed'lerle yeniden örneklemek, ikisini aynı ölçüde kötüleştirir; beklenen fark tam sıfır olur.

**5. Fold'lar bağımsız değil: 10/10 tuzağı.** "10 fold'un 10'unda da kazandı" kulağa ikna edici gelir.
Ama 5 tekrarın her biri aynı 34 kişiyi yeniden bölüyor; fold'lar aynı kişileri paylaşıyor, birbirinden
bağımsız değil. A/A testinde FPR@TPR95'te bir çift eşit kol, **10 fold'un 10'unda da aynı yönde** farklı
çıktı; tamamen şans. Bu yüzden Karar 002 yalnızca işaret tutarlılığına değil, büyüklüğe de bakıyor (iki
koşul birlikte).

**6. Metrikler aynı ölçüde gürültülü değil.** Kuyruğa bakan metrikler daha gürültülüdür:
FPR@TPR95 eşiği en düşük %5 gerçek skora, FNR@TNR99 eşiği en yüksek %1 sahte skora bağlı. Birkaç kişinin
birkaç denemesi eşiği oynatır. Bizde (k ortalaması, A/A sd'si): EER 0,0015, AUC 0,0027,
FNR@TNR99 0,0062, FPR@TPR95 0,0197. Seçimi en kararlı metrikle yapıp gürültülü olanları korkuluk ya da
yalnızca rapor olarak tutuyoruz.

## Bu projede nerede

- `src/keystroke/eval/bootstrap.py` — kişi bloklu bootstrap, tek dosya ve eşli fark.
- `src/keystroke/eval/aa.py`, `scripts/aa_test.py` — A/A kolu ve koşusu.
- `docs/decisions/002-selection-metric-and-noise-floor.md` — birincil metrik, 0,008 eşiği, korkuluklar.
- `docs/experiments.md` — "baseline" ve "A/A" girdileri (CI genişlikleri, kapsama oranları).

## Mülakatta nasıl anlatılır

> "17 kişilik bir val yarısında belirsizliğin asıl kaynağı hangi kişilerin geldiği; bir kişinin 840
> satırı bağımsız değil. O yüzden kişileri blok olarak yeniden örnekledim; satır bazlı bootstrap aralığı
> bizim verimizde 7,7 kat dar çıkıyor, yani yanıltıcı. Modelleri eşli karşılaştırıyorum: her çekişte aynı
> kişiler iki modele de gidiyor, zor kişiler farkta birbirini götürüyor. Eşiği tahmin etmedim, ölçtüm:
> iki eşit modeli karşılaştıran bir A/A testi, bootstrap aralıklarının sıfırı yaklaşık %95 kapsadığını
> ve şansla görülen AUC farkının sd'sinin 0,0034 olduğunu gösterdi (200 çift). Gerçek fark eşiğim 0,011."

Olası takip: *"10 fold'un 10'unda kazanan model neden yetmiyor?"* — Fold'lar aynı 34 kişiyi paylaşıyor,
bağımsız değiller; A/A testinde iki eşit model FPR@TPR95'te 10/10 aynı yönde ayrıştı. İşaret tutarlılığı
ancak büyüklük koşuluyla birlikte anlamlı.

İkinci takip: *"Neden 1000 tekrar?"* — %95 aralığın uçları yaklaşık 25'er çekişe dayanıyor; bu, uçları
kararlı tahmin etmek için yeterli ve fold başına 15 saniye sürüyor. Bu bizim pratik gerekçemiz,
dış kaynaktan doğrulanmış bir kural değil.

## Kaynak

- Bu sayfadaki her sayı bizim deneylerimizden: `docs/experiments.md` ("baseline", "A/A"), Karar 002 ve
  satır/kişi karşılaştırması (fold r0_h0, k = 200, 1000 tekrar, seed 0; 2026-12-03'te koşuldu).
- `1 − 1/e` sonucu: `(1 − 1/n)^n → e^{−1}`, standart limit.
- Bootstrap'in genel teorisi için klasik başvuru Efron & Tibshirani (1993), *An Introduction to the
  Bootstrap*; bu oturumda kaynağından okunmadı, burada ondan alınmış bir iddia yok.
