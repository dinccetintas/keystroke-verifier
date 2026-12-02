# Durum

_Son güncelleme: 2026-12-02, planlama oturumu sonu._

## Neredeyiz

Plan onaylandı, repo iskeleti kuruldu. **Gün 1, adım 1 başlıyor:** brief'i birlikte okumak ve
protokolü kendi cümlelerimizle yazmak. Henüz veri indirilmedi, model kodu yok.

## Biten

- Onaylı plan: `study/plan.md` (v2, mülakatçı eleştirisinden sonra).
- İskelet: kilitli ortam (Python 3.13, uv), `evaluate.py` (brief'ten bayt bayt), scorer için 3 test,
  karar şablonu, `make setup/test/lint/submission`.
- Doğrulandı: testler ve lint yeşil; `make submission` çıktısında `study/` yok.

## Sıradaki adımlar

Ayrıntılı ve onaylı Gün 1 planı: `study/plans/day1.md`. Bölüm A (protokol, wiki, Karar 001) bu
oturumda; Bölüm B (yürüyen iskelet, B1-B13) yeni oturumda. Özet:

1. Brief'i birlikte oku; ilk wiki sayfası: doğrulama metrikleri (TPR, FPR, ROC, EER, çalışma noktası).
2. Karar 001: protokol yorumu, dev-CV fold şeması, birincil seçim metriği.
   Öneriler planda: tekrarlı kişi-ayrık 2-fold (17/17, 5 tekrar); birincil metrik dev-CV pooled AUC
   (k=200 ve k=10 ortalaması). Metrik kararı baseline gürültüsü ölçüldükten sonra kesinleşir.
3. Yürüyen iskelet: CMU'yu indir (checksum), yalnızca dev yükle, scaled Manhattan (önce test),
   dev fold'larında `scores.csv` biçimi → scorer → bootstrap. Killourhy & Maxion kontrolü (kabul bandı
   önceden yazılır), gürültü tabanı. Rapor iskeleti açılır.

Gün 1 kapısı: hat uçtan uca dev'de çalışıyor.

## Açık sorular

- Kullanıcı başlangıç sorularını henüz yanıtlamadı (kişi-ayrık bölme neden, oturum 5-8 neden,
  accuracy neden yetersiz). Anlatımın derinliği cevaplara göre ayarlanacak.
- Killourhy & Maxion protokolü ve yayınlanan sonuçlar CMU sayfasından doğrulandı
  (`study/plans/day1.md`, "Bugün kaynağından doğrulananlar"). Aalto üzerinde embedding eğiten önceki
  çalışmalar henüz doğrulanmadı.

## Bilinen ortam gerçekleri

- 4 çekirdek, 15 GB RAM, GPU yok. Kod cihazdan bağımsız yazılacak; GPU'ya geçiş ölçümle (plan).
- Bu konteynerden erişilebilir: CMU CSV (4,7 MB,
  `https://www.cs.cmu.edu/~keystroke/DSL-StrongPasswordData.csv`), Aalto zip (1,57 GB,
  `https://userinterfaces.aalto.fi/136Mkeystrokes/data/Keystrokes.zip`), PyPI, PyTorch CPU wheel'leri.
- Ruff markdown içindeki kod bloklarını da biçimlendiriyor; `study/` bu yüzden ruff dışında.

## Yeni oturumu başlatma cümlesi

> `study/STATE.md`'yi oku ve "Sıradaki adımlar"dan devam et. Önce nerede olduğumuzu üç cümleyle özetle.
