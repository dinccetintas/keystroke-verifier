# Keystroke Biometrics Take-Home — Araştırma ve Çalışma Planı (v2, mülakatçı eleştirisinden sonra)

## Context

Senior Data Scientist take-home: CMU keystroke verisinde (51 kişi, `.tie5Roanl`) hiç görülmemiş
kişilere genelleşen bir doğrulayıcı kurmak; dış veri (Aalto 136M) edinip ham olaylardan özellik
çıkarmak; embedding + sınıflandırıcı eğitmek; sabit protokolle AUC, FPR@TPR95, FNR@TNR99 raporlamak;
production yolunu yazmak. Brief sayıları sıralamıyor: "sayıları ne kadar iyi anladığını ve
açıkladığını" değerlendiriyor.

Hedefin: her kararı veriyle savunabildiğin, 60 dakikalık mülakatta satır satır anlatabildiğin bir proje.
Kodu ben yazarım; sen her adımda neyi, neden, nasıl yaptığımızı görür ve kararı verirsin.

Kararların: private GitHub reposu; hedef 7 gün; kapsam 8 saatle sınırlı değil, süre dürüstçe yazılır;
kavramlar temelden anlatılır; basamak basamak baseline ve her kararın katkısı sayıyla; açıklanabilirlik
arama kısıtı değil ek boyut; production izleme ve dashboard tasarımı; geniş veri seti araması ama
kaynak dengesi; araç beyanı çalışma belgelerinde ve commit'lerde yok, teslimde README'ye sen eklersin.

Ortam (doğrulandı): 4 çekirdek, 15 GB RAM, GPU yok, Python 3.13, `uv`. CMU CSV (4,7 MB) ve Aalto zip
(1,57 GB) buradan iniyor. Konteyner geçici: push edilmeyen iş kaybolur.

## Mülakatçı neye bakacak → biz ne göstereceğiz

| Alan | Ağırlık | Soracağı soru | Bizim kanıtımız |
| --- | --- | --- | --- |
| Değerlendirme titizliği | %30 | "Bu fark gerçek mi? Sızıntı olmadığını nereden biliyorsun?" | Kilitli eval, gürültü tabanı, eşli CI, leakage testleri, eşik aktarımı |
| Embedding + sınıflandırıcı | %25 | "Neden bu mimari? Ne denedin, ne işe yaramadı?" | İki eksenli ablation, katkı defteri, tek-sınıf/iki-sınıf argümanı |
| Veri edinimi + parser | %20 | "Bu edge-case'te parser ne yapıyor?" | Checksum'lı indirme, test edilmiş 5 edge-case, data card, veri seti taraması |
| İletişim | %20 | "Hata dengesini fraud ekibine nasıl anlatırsın?" | 4 sayfa rapor, iş diliyle hata dengesi, production planı |
| Kod kalitesi | %5 | "Tek komutla çalışıyor mu?" | `make all`, kilitli ortam, testler |

## Çekirdek ve uzantı

**Kural: anlatamıyorsan teslim edilmez.** Her faz sonunda modülü bana kendi cümlelerinle anlatırsın;
anlatamadığın parça ya sadeleşir ya çıkar. Karmaşıklık bütçesini saat değil bu belirler.

| | İçerik | Ne zaman |
| --- | --- | --- |
| **Çekirdek** | İndirme + checksum, parser + testler, data card'lar, veri seti taraması, baseline, değerlendirme hattı + CI, encoder ablation (dış verili/verisiz), tek-sınıf vs iki-sınıf, dayanıklılık, kişi bazlı analiz, eşik aktarımı, rapor + 1 sayfa production, yeniden üretim | Faz 0-5 |
| **Uzantı** | Kazanan model için tahmin düzeyinde açıklama; izleme spesifikasyonu + replay figürleri + dashboard taslağı; ikinci bir dış veri setini kullanmak; sentetik kullanıcı | Çekirdek kapısı geçildikten sonra; raporda ek olarak |

Uzantılar düşürülmüyor, sıralanıyor: çekirdek donup yeniden üretilebilir olmadan başlamaz.

## Nasıl çalışacağız

Her adımda aynı döngü: **Soru → Hipotez + tahmin (deneyden önce) → Seçenekler → En ucuz ayırt edici
deney → Kanıt → Karar kaydı** (`docs/decisions/NNN-*.md`, İngilizce, kısa; "baseline'a ve önceki
basamağa katkı: fark + eşli CI" satırı zorunlu) **→ wiki + anlat-geri**.

Roller: sen araştırma lideri ve karar verici; ben lead DS, öğretmen ve uygulayıcı (veri mühendisi,
araştırmacı, fraud paydaşı, mülakatçı şapkalarıyla). Bağımsız iki rol: **sızıntı/protokol denetçisi**
ve **kod gözden geçiren** — ayrı alt-ajanlar, yalnızca kodu görür, benim sonucumu değil; faz kapılarında çalışır.

Dil: sohbet ve çalışma notları Türkçe; kod, README, karar kayıtları, data card ve rapor İngilizce.

Hesaplama: varsayılan CPU, kod cihazdan bağımsız (`--device auto`). En ağır basamağın tek dev-CV koşusu
ölçülür; ~30 dakikayı aşarsa ön-eğitim Colab GPU'ya taşınır (notebook'u ben hazırlarım, sen çalıştırırsın)
ve CPU yolu çalışır kalır.

## Repo iskeleti

```
keystroke-verifier/
├── README.md            # tek komut, Python sürümü, çalışma süresi, edge-case tablosu
├── pyproject.toml, uv.lock, Makefile, .gitignore, .gitattributes
├── configs/             # deney başına YAML
├── src/keystroke/
│   ├── data/            # download.py, schema.py, cmu.py, aalto.py, parser.py, splits.py
│   ├── models/          # encoder.py, losses.py, augment.py
│   ├── verify/          # baseline.py, one_class.py, two_class.py, normalise.py
│   ├── eval/            # protocol.py, evaluate.py (brief'teki scorer birebir), bootstrap.py,
│   │                    # robustness.py, threshold_transfer.py
│   ├── explain/         # (uzantı) skor ayrıştırma, attribution, sadakat testi
│   ├── monitoring/      # (uzantı) drift metrikleri, walk-forward replay
│   └── train.py
├── scripts/  tests/  notebooks/ (yalnızca EDA; mantık src'de)
├── docs/
│   ├── decisions/  data_cards/  dataset_survey.md  experiments.md
│   ├── contribution_ledger.md   # deney kütüğünden otomatik üretilir
│   ├── monitoring/              # (uzantı)
│   └── report/                  # ≤4 sayfa
├── study/               # TR wiki, mülakat soru bankası, günlük — teslim paketine GİRMEZ
├── data/                # gitignore; checksums.sha256 ve seçilen Aalto kullanıcı ID listesi commit edilir
└── outputs/scores/      # baseline_scores.csv, model_scores.csv
```

Teslim paketi `git archive` ile üretilir; `study/` `.gitattributes` içinde `export-ignore`.
Araçlar: `uv`, `ruff`, `pytest` + Hypothesis, PyTorch CPU, numpy/pandas/scikit-learn, matplotlib,
düz YAML; deney takibi repo içinde CSV/JSON.

## Değerlendirme tasarımı (model yazmadan önce sabitlenir — Karar 001)

- **Sabit bölme.** ID'ler string olarak artan sıralanır, 0'dan numaralanır; `position % 3 == 2` eval
  (17), kalanı dev (34). Test üyeliği doğrular. CMU yükleyicisi varsayılan olarak yalnızca dev döndürür;
  eval açık kilit argümanı ister. EDA, data card istatistikleri ve parser eşikleri yalnızca dev'den.
- **Dev-CV şeması (öneri).** Tekrarlı kişi-ayrık 2-fold (17/17), 5 tekrar: her val yarısı eval'in tam
  aynası (17 kişi, kişi başı 640 sahte). Bedeli: encoder 17 kimlikle eğitilir, final model 34'le —
  kötümser tahmin. Bu açık kimlik sayısı öğrenme eğrisiyle (8→17→34) kapatılır; aynı eğri brief'in
  "az kimlik" sorusunun da cevabıdır. Pooled metrik fold içinde hesaplanıp ortalanır.
- **Birincil seçim metriği (öneri).** Dev-CV pooled AUC, k=200 ve k=10 ortalaması; FPR@TPR95 ve
  FNR@TNR99 korkuluk (gürültü tabanından fazla kötüleşemez). Gerekçe: FNR@TNR99 ~100 sahte örneğin
  kuyruğuna dayanır, seçim için fazla gürültülü. Nihai karar baseline üzerinde her metriğin gürültüsü
  ölçülünce, herhangi bir model karşılaştırmasından önce verilir.
- **Gürültü tabanı.** Baseline'ın dev-CV'deki tekrar/fold/seed yayılımı ölçülür → "tespit edilebilir en
  küçük fark". Bunun altındaki farklar "yardım etti" değil **"sonuçsuz"** diye kayda geçer.
- **Deneme defteri.** Dev-CV'de koşulan her konfigürasyon kütüğe yazılır, sessizce atılan olmaz;
  raporda sayısı verilir. Çok deneme = iyimser dev tahmini; dev→eval düşüşü beklenir ve raporlanır.
- **Val-fold kişileri eval kişisi gibidir.** Standardizasyon, whitening, normalizasyon kohortu ve
  iki-sınıf arka planı yalnızca train-fold kişilerinden (+ kullanılıyorsa dış veri); fold ID'lerinde `assert`.
- **Eval kilitli kasa.** Dondurma kaydı commit edilmeden hiçbir eval sayısı üretilmez, baseline dahil.
  Kayıt: koşulacak tüm eval çalıştırmaları, teslim edilecek tek varyant, seed kuralı, dayanıklılık ızgarası,
  dev'de seçilmiş eşikler. Sonra `pre-eval-freeze` etiketi, sonra `make eval` (`make all` eval'i açmaz).
  Açılıştan sonra yalnızca protokol/skorlama hatası düzeltilir; model değişmez, her şey raporda yazılır.
- **Kostümlü prova.** Açılıştan önce bir dev yarısı "sahte eval" olarak `make eval` kod yolundan geçer;
  hatalar gerçek açılıştan önce çıkar.
- **Final yeniden eğitim.** Tarif dev-CV'de seçilir (epoch/schedule sabit); final encoder 34 dev kişisinde
  aynı tarifle eğitilir, kohort ve arka plan yeniden hesaplanır.
- **Bootstrap.** Birim `subject` sütunu; her `enroll_k` için ayrı, 17'den 17 yerine koyarak, 1.000×;
  çekilen kişi 840 satırlık bloğunu getirir, tekrarlar kalır, `attempt_subject`'e göre süzme yok;
  referans `operating_points` ile. Model−baseline için aynı çekilişlerle eşli bootstrap. 3-5 seed.
- **Eşik aktarımı (hata dengesinin production hali).** Scorer eşiği eval üzerinde seçer; production'da
  eşik önceden sabittir. Eşikler dev'de seçilir (TPR95 ve TNR99 hedefleri için), eval'de gerçekleşen
  TPR/FPR raporlanır. Vaat ile gerçekleşen arasındaki fark, kalibrasyon ve normalizasyon tartışmasının kanıtıdır.
- **Adil baseline.** `baseline_scores.csv` brief tanımının aynısı (ham 31 özellik, ortalama mutlak sapma,
  normalizasyon yok; k=10'da sıfır sapma koruması varsa yazılır). Ek satır: aynı normalizasyonla scaled Manhattan.
- **Yayınla çapraz kontrol.** Scaled Manhattan, Killourhy & Maxion protokolüyle yalnızca dev'de; kabul
  bandı koşmadan önce yazılır.
- **"Dış verisiz" tanımı.** Dış veri hiçbir yerde yok: encoder, arka plan, kohort. Kollar bunun dışında özdeş.
- **Sınıf dengesizliği.** ROC metrikleri orandan bağımsız, yeniden örnekleme yok; iki-sınıfta sınıf
  ağırlığı, metric learning'de kişi-dengeli batch, production'da düşük sahteci oranı → kalibrasyon.

## Deney tasarımı: iki eksen (brief'in Part 2 / Part 3 ayrımı)

**Encoder ekseni** (`f(attempt) → R^d`), her biri dış verili ve verisiz denenebildiği ölçüde:
- E0 kimlik (ham 31 özellik) → E1 doğrusal (dev'den öğrenilen whitening/LDA) → E2 31-boyutta küçük MLP +
  metrik kaybı → E3 `(key, hold, flight)` dizisi okuyan küçük sequence encoder (dış veride ön-eğitim +
  CMU-dev ince ayar) → E4 E3 + augmentation/regularizasyon.

**Doğrulayıcı ekseni** (kişinin enrolment embedding'lerinden skor):
- V0 scaled Manhattan → V1 merkeze uzaklık / k-NN → V2 popülasyona doğru büzülmüş (shrinkage) kişi
  ölçeği → V3 iki-sınıf: enrol pozitif, sabit arka plan negatif, sınıf ağırlıklı lojistik regresyon.
- Ayrı anahtar: skor normalizasyonu (yok / Z / T / S-norm, dev kohortu).

E0+V0 zorunlu baseline. Her deney **tek ekseni** değiştirir; katkı defteri bunu satır satır gösterir.

Hipotezler (deneyden önce karar kaydına yazılır):
- H1: 34 kimlikle sıfırdan derin encoder kimlikleri ezberler; val kişilerinde E1'i geçemez.
- H2: Dış veri ön-eğitimi en çok k=10'da kazandırır.
- H3: **k=10 ana hikâyedir.** Tek oturumdan 10 denemeyle kişi ölçeği (MAD) gürültülüdür; popülasyon
  bilgisini katmak (V2 büzülme, öğrenilmiş embedding, normalizasyon) en çok burada kazandırır.
- H4: Skor normalizasyonu pooled metrikleri per-subject'ten fazla iyileştirir.
- H5: k=10'da tek-sınıf ≥ iki-sınıf (10 pozitifle sınır ezberlenir; test sahtecileri görülmemiş kişiler,
  arka plan onları temsil etmeyebilir); k=200'de iki-sınıf öne geçebilir.
- H6: Kayıp fonksiyonu seçimi, veri ve örnekleme kararlarından az önemlidir.

**Dış veri için yorumlanabilir negatif sonuç zinciri.** (1) Aalto'da eğitilen encoder ayrı tutulmuş
Aalto kullanıcılarında doğrulama yapabiliyor mu — yapamıyorsa sorun veri değil bizim eğitimimiz;
(2) CMU-dev'de ince ayarsız; (3) ince ayarla; (4) dış kimlik sayısı eğrisi. Aktarım tasarımı da test
edilir: ~11 tuşluk pencereler, tuş kimliği gömmesi var/yok. Kaynak dengesi: kaynak-dengeli batch, kişi
başı deneme tavanı, kaynak başı kişi tavanı; ölçüt hep CMU dev-CV.

**Kişi bazlı analiz yöntemi.** Biyometrideki "hayvanat bahçesi" çerçevesi (kolay kabul edilenler, sık
reddedilenler, kolay taklit edilenler, iyi taklitçiler). Kişi başına tanılar: enrolment içi tutarlılık,
oturum 1-4 → 5-8 kayması, yazma hızı, popülasyon ortalamasına yakınlık. Birini-dışarıda-bırak etkisiyle
"CI genişliğini hangi kişiler belirliyor" gösterilir. Yöntem dev'de geliştirilir, eval'de bir kez uygulanır.

**Dayanıklılık.** Bozma tuş olayı düzeyinde (DD = H + UD olduğundan tek sütun silmek geri kazanılabilir);
eksik değer kuralı baseline ve model için yazılı; doldurma yalnızca kişinin enrolment'ından ya da dev
istatistiklerinden. Dev'de tasarlanır, dondurulmuş modelle eval'de bir kez koşulur; `scores.csv` bozulmamış veriden.

## Veri (Part 1)

- **Tarama.** Aalto 136M ile başla; sonra Google Dataset Search, Zenodo, Kaggle, IEEE DataPort, Mendeley
  Data, PhysioNet, Hugging Face, GitHub, Papers with Code ve survey makalelerinin veri seti tabloları.
  Ölçütler: ham press/release, e-postasız script indirme, lisans, kullanıcı sayısı, cihaz, metin türü,
  saat çözünürlüğü, tuş etiketi, CMU'ya benzerlik. Kullanılan ve reddedilen her aday gerekçesiyle
  `dataset_survey.md`'de. Hiçbir özellik ezberden yazılmaz, kaynağından doğrulanır.
- **Ortak temsil.** `(key, hold, flight)` dizisi. CMU satırı DD kümülatif toplamıyla sentetik olaya
  çevrilip aynı parser'dan geçer; gidiş-dönüş testi.
- **Beş edge-case.** Her biri için kural + test + README satırı + data card'da etkilenen satır sayısı.
- **Yeniden üretim.** İki yol: `make all` (tam, dış verili; süresi README'de) ve dış verisiz hızlı yol.
  Seçilen Aalto kullanıcı ID listesi seed'li ve commit'li; indirme checksum doğrular, eşleşmezse durur.

## Test stratejisi (katmanlı)

- **TDD** — doğru cevabı önceden bilinen parçalar: parser + edge-case'ler, bölme, deneme listesi,
  metrikler, bootstrap, scaled Manhattan.
- **Özellik tabanlı (Hypothesis)** — zaman kaydırmaya değişmezlik, hold ≥ 0, DD = H + UD, gidiş-dönüş.
- **Altın dosya** — elle doğrulanmış küçük ham örnekler.
- **Veri sözleşmeleri** — aşama sınırlarında şema/aralık doğrulaması.
- **ML davranış testleri** — tek batch ezberi, aynı seed aynı skor, etiket karıştırma kanaryası
  (karışık etiketle model çökmeli), eğitilmemiş encoder tabanı, leakage assert'leri.
- **Protokol değişmezleri** — 17 kişi, kişi×k başına 840, toplam 28.560 satır; her bootstrap tekrarı 17 × 840.

## Fazlar: brief'in Part'larına göre (2026-12-03 kullanıcı kararıyla günlerden fazlara geçildi)

Her faz bir brief bölümünü kapatır; faz kapısı geçilince sıradakine geçilir. Derinlik kuralı: her fazda
önce brief'in istediği asgari ve savunulabilir sürüm; ek derinlik ancak kapı geçildikten sonra ve
yalnızca bir karara cevap veriyorsa.

| Faz | Brief | İş | Kapı | Durum |
| --- | --- | --- | --- | --- |
| 0 Ölçüm aleti | Part 3 baseline, Part 4 | Protokol (Karar 001), bölme, kilitli kasa, scaled Manhattan, dev-CV, scorer, bootstrap, gürültü tabanı (Karar 002) | Hat dev'de uçtan uca çalışıyor | Bitti |
| 1 Veri | Part 1 | Tarama + seçim, checksum'lı indirme, parser + beş edge-case testi, CMU gidiş-dönüş, data card'lar (yalnızca kartın istediği istatistikler), dış set kişi-ayrık bölmesi, ~11 tuşluk pencereler, eğitim maliyeti → dış kullanıcı sayısı | Parser testleri yeşil, data card'lar ve README edge-case bölümü yazılı | **Şimdi** (`study/plans/part1-data.md`) |
| 2 Embedding | Part 2 | E1 doğrusal → E2 küçük MLP → E3 dizi encoder; dış verili/verisiz; dış set içi sağlama; dayanıklılık tasarımı; gerçek/sahte mesafe figürü | Dış veri sorusu cevaplı (olumlu ya da olumsuz), katkı defterinde satırlar | Sırada |
| 3 Sınıflandırıcı | Part 3 | Tek-sınıf vs iki-sınıf, skor normalizasyonu, V2 büzülme; kostümlü prova, dondurma | `pre-eval-freeze` etiketi | |
| 4 Değerlendirme | Part 4 | Eval açılır: tablo + CI, kişi bazlı analiz, eşik aktarımı, dayanıklılık | Çekirdek tamam | |
| 5 Production + teslim | Part 5, deliverables | Production sayfası, rapor, temiz checkout provası, süre beyanı; uzantılar ancak bundan sonra | Teslim paketi | |

Rapor ilk fazdan itibaren yaşar: her faz kendi paragrafını ve figürünü yazarak kapanır.

## Rapor iskeleti (≤4 sayfa, 4 figür, 1 ana tablo)

1. **Problem, protokol, veri** — neyi ölçüyoruz, Part 1'de ne bulduk/kullandık, yaklaşım şeması.
2. **Sonuçlar** — ana tablo (baseline vs model, iki k, pooled + CI, kişi ortalaması/en kötü), dış verili/
   verisiz, kısaltılmış katkı defteri. Figür: gerçek/sahte mesafe dağılımı; ROC/DET.
3. **Analiz** — iş diliyle hata dengesi (ör. N girişte kaç gerçek kullanıcı engellenir, kaç sahteci geçer),
   eşik aktarımı, kişi bazlı analiz ve CI genişliği, dayanıklılık eğrisi, işe yaramayanlar.
4. **Production (≤1 sayfa) + iki hafta daha olsa + harcanan süre.**

## Uzantılar (çekirdek kapısından sonra)

- **Tahmin düzeyinde açıklama.** Brief istemiyor; fark yaratıcı. Kazanan modele uygulanır: scaled
  Manhattan/doğrusal embedding'de tam toplamsal ayrıştırma; sinir ağında tuş başına occlusion ve
  Integrated Gradients (Captum); model-bağımsız KernelSHAP; en yakın enrolment örnekleri. Sadakat testi:
  en yüksek katkılı tuşları silmek skoru rastgele silmeden çok düşürmeli. Çıktı: bir kabul ve bir ret örneği.
  Production notu: gerekçe fraud ekibine gider, kullanıcıya gösterilmez.
- **İzleme.** Spesifikasyon tablosu (metrik, tanım, pencere, eşik, alarm, sahibi, aksiyon): girdi kalitesi
  (eksik oran, saat çözünürlüğü, özellik kayması), etiketsiz skor/karar (skor dağılımı, kabul oranı,
  şablon yaşı), gecikmeli etiketle sonuç (FAR; yeniden deneme ve destek çağrısından FRR vekili), sistem,
  dilim bazında adalet; yeniden eğitim tetikleyicileri. **Dashboard taslağı** gerçek veriyle: dev
  kişilerinin oturumları zaman ekseni (walk-forward replay) + enjekte edilen arızalarla alarmların tetiklenmesi.
  Replay figürleri Part 5 sayfasındaki iddiaların (kayma, şablon güncelleme) kanıtı olarak çekirdek rapora girer.

## Riskler

| Risk | Yanıt |
| --- | --- |
| Dış veri yardım etmez | Negatif sonuç zinciri bunu yorumlanabilir kılar; brief negatif sonucu kabul ediyor |
| Derin encoder baseline'ı geçemez | "Best model" doğrusal/basit olur; ablation neden öyle olduğunu gösterir |
| Eval'de dev'e göre düşüş | Önceden beklenir, deneme sayısıyla birlikte raporlanır |
| Süre aşımı | Önce uzantılar, sonra E4; çekirdek ve rapor korunur |
| Mülakatta anlatılamayan modül | Anlat-geri kapısı; anlatılamayan çıkar |

## Onaydan sonraki ilk adımlar

1. Sen boş bir private GitHub reposu açıp `owner/isim` yazarsın (öneri: `keystroke-verifier`); bağlar ve klonlarım.
2. İskeleti kurarım (klasörler, `pyproject.toml` + `uv.lock`, `Makefile`, `.gitignore`, `.gitattributes`,
   README taslağı, karar şablonu, `study/`). İlk commit + push.
3. Gün 1: brief'i birlikte okur, Karar 001'i yazar, yürüyen iskeleti kurarız.

## Doğrulama (uçtan uca)

- `uv run pytest` — tüm katmanlar yeşil.
- Dev fold skor dosyaları brief'teki referans scorer'dan geçiyor; kendi metrik kodumuzla aynı sonuç.
- Dev-only Killourhy & Maxion kontrolü önceden yazılan bantta.
- Kostümlü prova `make eval` yolunu hatasız geçiyor; sonra gerçek açılış.
- Taze klonda `make all` (+ `make eval`) → metrikler belirtilen toleransta (sabit seed ve thread sayısı).
- Katkı defteri deney kütüğünden yeniden üretiliyor ve rapordaki tabloyla aynı.
- Faz kapılarında bağımsız denetçi: leakage ve brief maddeleri.
- Teslim kontrol listesi: brief'in deliverables maddeleri tek tek, README'deki araç beyanı satırı dahil;
  `git archive` çıktısında `study/` yok.
