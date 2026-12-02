# Durum

_Son güncelleme: 2026-12-02, Gün 1 Bölüm A sonu._

## Neredeyiz

**Gün 1, Bölüm A bitti** (protokol, wiki, Karar 001). **Sıradaki: Gün 1, Bölüm B — yürüyen iskelet**,
yeni oturumda. Henüz veri indirilmedi, pipeline kodu yok. Dal: `day1-protocol-baseline`.

## Biten

- Onaylı genel plan `study/plan.md`; onaylı Gün 1 planı `study/plans/day1.md`.
- İskelet: kilitli ortam (Python 3.13, uv), `evaluate.py` (brief'ten bayt bayt), scorer için 3 test.
- Wiki: `00-sozluk`, `01-dogrulama-metrikleri`, `02-sizinti-ve-bolme`, `03-skor-normalizasyonu`.
- Soru bankası `study/interview.md`: S1-S5.
- **Karar 001 kabul edildi** (`docs/decisions/001-evaluation-protocol.md`): protokol yorumu; dev-CV =
  tekrarlı 17/17 iki yarı × 5 tekrar, seed'li; pooled metrik yarı içinde hesaplanıp ortalanır; dış veri
  yalnızca eğitim tarafında (kimlik, kohort, arka plan), sınav hep CMU; tahminler P1-P5, P1 bandı
  [0,06; 0,13] sonradan genişletilmez. Birincil metrik Karar 002'ye ertelendi.

## Sıradaki adımlar (ayrıntı: `study/plans/day1.md`, "Bölüm B")

1. B1-B3: CMU indirme (yayınlanan MD5 `470235f96568f28f9ea0da62234ec857`), bölme, yalnızca-dev yükleyici.
2. B4-B8: protokol, scaled Manhattan, CV yarıları, skorlama, bootstrap — hepsi önce testle.
3. B9-B10: `make dev-baseline`, Killourhy & Maxion kontrolü; P1-P5'i sına, Karar 001 "Evidence"a yaz.
4. B11: gürültü tabanı ve A/A testi → Karar 002 (birincil metrik, "sonuçsuz" eşiği).
5. B12-B13: rapor iskeleti, bağımsız denetçi, anlat-geri, kullanıcı onayıyla `main`'e birleştirme.

Gün 1 kapısı: hat uçtan uca dev'de çalışıyor; eval için hiçbir sayı üretilmemiş.

## Kullanıcı hakkında (anlatımı ayarlamak için)

- Kişi-ayrık bölmeyi ve maliyet tabanlı eşik seçimini sezgisel olarak biliyor.
- Yeni olan: pozitif sınıfın *gerçek kullanıcı* olması (fraud alışkanlığının tersi), precision'ın sınıf
  oranına bağlılığı, k / şablon / test ayrımı, dev-CV, kohort. Şablon ile test setini bir kez karıştırdı.
- Somut tablo ve sayısal örnekle anlatım iyi çalışıyor. Kod yazarken her modülde terimi yeniden bağla.

## Açık konular

- **Veri seti taraması Gün 2'nin ilk işi** (kullanıcı kararı: önce Gün 1 bitsin). Alt-ajanla yapılacak,
  sonuç `docs/dataset_survey.md`'ye; kullanılacak setleri kullanıcı seçer.
- Aalto üzerinde embedding eğiten önceki çalışmalar henüz doğrulanmadı (literatür çıpası).
- Sıfır sapma tabanı (k=10) B5'te dev verisine bakılarak seçilecek.

## Bilinen ortam gerçekleri

- 4 çekirdek, 15 GB RAM, GPU yok. Kod cihazdan bağımsız; GPU'ya geçiş ölçümle.
- Erişilebilir: CMU CSV `https://www.cs.cmu.edu/~keystroke/DSL-StrongPasswordData.csv` (4,7 MB),
  Aalto zip `https://userinterfaces.aalto.fi/136Mkeystrokes/data/Keystrokes.zip` (1,57 GB), PyPI,
  PyTorch CPU wheel'leri.
- Ruff markdown içindeki kod bloklarını da biçimlendiriyor; `study/` ruff dışında.
- Bu oturumda commit'lere araç atfı eklenmiyor (CLAUDE.md, kullanıcı kararı).

## Yeni oturumu başlatma cümlesi

> `study/STATE.md`'yi oku ve "Sıradaki adımlar"dan devam et. Önce nerede olduğumuzu üç cümleyle özetle.
