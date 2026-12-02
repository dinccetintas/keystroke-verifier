# Gün 1 planı — protokol, Karar 001 ve yürüyen iskelet

## Context

Genel plan onaylı ve repoda (`study/plan.md`). Bu plan onun Gün 1 satırını uygulanabilir adımlara
açıyor. Gün 1'in amacı model değil **ölçüm aleti**: herhangi bir embedding yazmadan önce protokolü
kendi cümlelerimizle yazmak, seçim kurallarını sabitlemek ve baseline'ı dev kişilerinde uçtan uca
skorlayıp güven aralığı üretebilmek. Bu hat yanlışsa sonraki her sayı yanlış olur; o yüzden hepsi
önce testle yazılır.

Gün 1 kapısı: `make dev-baseline` dev kişilerinde `scores.csv` biçiminde çıktı üretiyor, brief'in
scorer'ından geçiyor, bootstrap CI veriyor; eval kişileri için hiçbir sayı üretilmemiş.

## Bugün kaynağından doğrulananlar (ezber değil)

- CMU dosyası: 34 sütun, 20.400 satır, 51 kişi × 400, oturum 1-8, rep 1-50. Zamanlama sütun sırası:
  `H.period, DD.period.t, UD.period.t, H.t, … , H.Return` (31 sütun).
- CMU sayfası CSV için **yayınlanmış MD5** veriyor: `470235f96568f28f9ea0da62234ec857`. İndirme
  betiği bunu doğrular; kendi SHA-256'mızı da kaydeder.
- Sabit bölme kuralıyla eval kişileri: `s004 s008 s012 s016 s019 s022 s026 s029 s032 s035 s038 s041
  s044 s048 s051 s054 s057` (17). Brief'teki örnek satırlardaki `s004` ve `s008` ile tutarlı.
- Killourhy & Maxion protokolü (CMU sayfası, Q3-1): eğitim = kişinin **ilk 200** denemesi; gerçek test
  = **son 200**; sahte test = diğer her kişinin **ilk 5** denemesi; kişi başı EER, sonra ortalama ve
  standart sapma. Yayınlanan sonuçlar: scaled Manhattan 0,0962 (0,0694), Mahalanobis 0,1101 (0,0645),
  Manhattan 0,1529 (0,0925), Euclidean 0,1706 (0,0952).
- Yazarların R betiği EER'i doğrusal interpolasyonla hesaplıyor; brief'in scorer'ı en yakın ROC
  noktasını alıyor. İki EER tanımı küçük farklar verir; karşılaştırırken hangisini kullandığımızı yazarız.
- Saat doğruluğu ±200 mikrosaniye (CMU sayfası, Q2-1).

## Oturum sınırı

- **Bölüm A — bu oturum:** brief'i okumak, ilk iki wiki sayfası, Karar 001. Kod yok.
- **Bölüm B — yeni oturum:** yürüyen iskelet. Bu plan `study/plans/day1.md` olarak repoya kaydedilir
  ve `study/STATE.md` ona işaret eder; yeni oturum oradan başlar.

## Bölüm A — protokol ve Karar 001

**A1. Brief'i birlikte okumak.** Açık duran üç soruyla başlarız (kişi-ayrık bölme neden; oturum 5-8
neden; accuracy neden yetersiz ve iki ekip aynı eşiği ister mi). Cevaplarına göre anlatırım, sonra
protokolü sen kendi cümlelerinle özetlersin (anlat-geri).

**A2. İki wiki sayfası** (`study/wiki/`, Türkçe, beş başlıklı şablon):
- `01-dogrulama-metrikleri.md` — TPR/FPR/TNR/FNR, ROC ve AUC, EER, çalışma noktası; FPR@TPR95 ile
  FNR@TNR99'un iş anlamı; pooled ile kişi bazlı metrik farkı (tek global eşik neden daha zor).
- `02-sizinti-ve-bolme.md` — sızıntı türleri (kişi, zaman, ayar, normalizasyon), kişi-ayrık bölme,
  zaman sıralı enrolment/test, kilitli kasa.

**A3. Karar 001** (`docs/decisions/001-evaluation-protocol.md`, İngilizce). Üç bölüm:
1. *Protokol yorumu* — bölme kuralı ve 17 ID; Part 4 tablosu; satır sayıları (840 / 28.560);
   belirsiz noktalardaki yorumumuz (ör. dev-CV'de sahteciler aynı val yarısından gelir).
2. *Dev-CV şeması* — seçenekler: (a) tekrarlı kişi-ayrık 17/17 yarılar, 5 tekrar; (b) 5-fold;
   (c) birini-dışarıda-bırak. Öneri (a): her val yarısı eval'in tam aynası (17 kişi, 640 sahte);
   bedeli, encoder'ın 17 kimlikle eğitilmesi. Bu açık Gün 4'teki kimlik sayısı eğrisiyle kapatılır.
3. *Birincil metrik ve gürültü tabanı* — **bekleyen** olarak yazılır: aday pooled AUC (k=200 ve k=10
   ortalaması), korkuluklar FPR@TPR95 ve FNR@TNR99. Bölüm B'de baseline'ın gürültüsü ölçülünce
   Karar 002 ile kesinleşir; o ana kadar hiçbir model karşılaştırması yapılmaz.

Karar 001'de önceden yazılacak tahminler (Bölüm B'de sınanır):
- K&M kontrolü kabul bandı: 34 dev kişisinde scaled Manhattan ortalama EER **0,06-0,13**. Gerekçe:
  yayınlanan 0,0962, kişiler arası sapma 0,0694, 34 kişide ortalamanın standart hatası ≈ 0,012;
  ±3 standart hata. Ek yumuşak kontrol: dört dedektörün sıralaması yayınlananla aynı.
- Bizim protokolde baseline: k=10, k=200'den belirgin kötü (10 denemeden sapma tahmini gürültülü);
  pooled AUC, kişi bazlı ortalama AUC'den düşük (kişiler arası skor ölçeği farkı).

Bölüm A sonu: commit + push, `study/STATE.md` ve günlük güncellenir, `study/plans/day1.md` yazılır.

## Bölüm B — yürüyen iskelet (yeni oturum)

Her modül aynı sırayla: ne yazacağımı anlatırım → test → kod → birlikte okuruz. Modüller küçük ve saf
fonksiyonlardır; aynı kod dev yarıları ve (ileride) eval için kullanılır, böylece eval yolu ilk gün
test edilmiş olur.

| # | Dosya | Ne yapar | Testin sabitlediği şey |
| --- | --- | --- | --- |
| B1 | `src/keystroke/data/download.py` | CMU CSV'yi `data/raw/cmu/`'ya indirir; yayınlanan MD5'i doğrular, SHA-256'yı `data/checksums.sha256`'ya yazar; uyuşmazlıkta durur | Bozuk dosyada hata; aynı dosyada sessiz geçiş (ağ gerektirmeyen test) |
| B2 | `src/keystroke/data/splits.py` | `split_subjects(ids) → (dev, eval)` | String sıralama, `% 3 == 2`; `s004` ve `s008` eval; gerçek 51 ID ile 17 ID'lik liste birebir |
| B3 | `src/keystroke/data/cmu.py` | `load_cmu(path, include_eval=False)`; şema doğrulaması (34 sütun, sütun sırası, kişi başı 400 satır) | Varsayılan yalnızca dev döndürür; `include_eval=True`, dondurma kaydı dosyası yoksa hata verir |
| B4 | `src/keystroke/eval/protocol.py` | Bir kişi grubu ve `enroll_k` için enrolment / gerçek test / sahte test satırlarını seçer | k=200 → oturum 1-4; k=10 → oturum 1 rep 1-10; test oturum 5-8; sahteler rep 1-10; kişi başı 200 + 640; enrolment ile test kesişmez; 17 kişide toplam 28.560 |
| B5 | `src/keystroke/verify/baseline.py` | Scaled Manhattan: skor = −Σ \|x − ortalama\| / ortalama mutlak sapma | Elle hesaplanmış küçük örnek; ortalama vektörün skoru 0; bir özelliği sabitle çarpmak skoru değiştirmez; sıfır sapma koruması |
| B6 | `src/keystroke/eval/cv.py` | Tekrarlı kişi-ayrık yarılar (seed'li) | Yarılar ayrık, 17/17, aynı seed aynı bölme, her kişi tekrar başına bir kez val |
| B7 | `src/keystroke/eval/scoring.py` | Bir kişi grubunu skorlar, `scores.csv` şemasında tablo döndürür | Sütun adları ve sırası brief'le aynı; ayrışan sentetik kişilerde AUC ≈ 1 |
| B8 | `src/keystroke/eval/bootstrap.py` | Kişi bloklu bootstrap; tek dosya CI ve eşli fark CI; metrikler `evaluate.operating_points` ile | Her tekrar kişi sayısı × 840 satır; aynı seed aynı sonuç; iki özdeş dosyada fark CI'ı [0, 0] |
| B9 | `scripts/dev_baseline.py` + `make dev-baseline` | Baseline'ı dev-CV'de koşar, yarı başına scorer tablosu ve yayılımı yazar, `docs/experiments.md`'ye satır ekler | — (çıktısı aşağıdaki kontrollerle doğrulanır) |
| B10 | `scripts/km_check.py` | K&M protokolü, yalnızca dev: dört dedektör, kişi başı EER, ortalama ve sapma | Sonuç Karar 001'deki bantla karşılaştırılır |

Tasarım notları:
- **Kilitli kasa kodda.** `load_cmu(include_eval=True)` yalnızca `configs/eval_freeze.yaml` varsa
  çalışır. Git etiketine bağlamıyorum: teslim zip'inde etiket olmaz, değerlendirici çalıştıramazdı.
- **Sıfır sapma koruması.** k=10'da bir özelliğin 10 değeri aynıysa bölme tanımsız. Öneri: sapmayı
  ölçüm çözünürlüğüyle tabanlamak; kaç kez tetiklendiği dev'de sayılır ve README'ye yazılır. Kesin
  değer B5'te, dev verisine bakılarak ve karar kaydıyla seçilir.
- **Test verisi sentetik.** Birim testleri ağa ve gerçek dosyaya bağlı değildir; gerçek dosya
  gerektiren az sayıdaki kontrol dosya yoksa atlanır.
- **Yeni bağımlılık yok.** İndirme standart kütüphaneyle; numpy/pandas/scikit-learn zaten kilitli.

**B11. Gürültü tabanı ve Karar 002.**
- Baseline'ın 10 val yarısındaki her metriğinin yayılımı (yarılar arası standart sapma) ve bootstrap
  CI genişliği: hangi metrik seçim için yeterince kararlı?
- **A/A testi:** aynı dedektör, enrolment satırları yerine koyarak yeniden örneklenmiş hâliyle kendisiyle
  karşılaştırılır. Gerçek fark sıfır olduğundan görülen eşli fark dağılımı "şansla ne kadar fark
  çıkar"ın ölçüsüdür; bunun üst sınırı gürültü tabanımız olur.
- Karar 002: birincil metrik, korkuluklar ve "sonuçsuz" eşiği kesinleşir.

**B12. Rapor iskeleti.** `docs/report/report.md`: dört sayfa başlığı ve baseline'ın dev sayılarıyla
ilk tablo taslağı (eval sütunları boş, "kilitli" notuyla).

**B13. Gün 1 kapısı.** Bağımsız denetçi alt-ajanı yalnızca kodu ve brief'i görür: eval ID'leri herhangi
bir yoldan sayı üretiyor mu, protokol brief'le aynı mı. Sonra anlat-geri: modülleri sen anlatırsın.
Onayınla dal `main`'e alınır.

## Doğrulama

- `make test` ve `make lint` yeşil.
- `make dev-baseline` çıktısındaki her yarı dosyası `python evaluate.py <dosya>` ile hatasız skorlanıyor;
  kendi bootstrap kodumuzun nokta tahmini scorer'la aynı.
- Satır sayısı değişmezleri: val yarısı başına 17 × 840 × 2 = 28.560.
- K&M kontrolü önceden yazılan bantta; değilse hata önce baseline'da aranır, bant sonradan değiştirilmez.
- A/A testinde eşli fark CI'ı sıfırı içeriyor (içermiyorsa bootstrap ya da eşleme hatalı).
- `grep` ve denetçi: eval ID'leri yalnızca `splits.py` testinde ve dondurma mantığında geçiyor;
  `outputs/` altında eval kişisine ait satır yok.
- `study/STATE.md` Gün 2'yi gösteriyor; her şey push edilmiş.
