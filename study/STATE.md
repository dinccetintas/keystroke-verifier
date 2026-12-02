# Durum

_Son güncelleme: 2026-12-02, Gün 1 Bölüm B ortası (B8 sonrası ara kayıt)._

## Neredeyiz

**Gün 1, Bölüm B sürüyor.** B1-B8 bitti ve push edildi (dal `claude/optimistic-cray-ia0dih`; Bölüm A
PR #1 ile `main`'de). **Sıradaki: B9** (`make dev-baseline`), sonra B10 (K&M kontrolü, P1-P5).
Henüz hiçbir model sayısı üretilmedi; eval kişileri hiç yüklenmedi.

## Biten (Bölüm B)

- B1 `data/download.py` + `make data`: yayınlanan MD5 kapısı, SHA-256 `data/checksums.sha256`'da.
- B2 `data/splits.py`: gerçek 51 ID'den çıkan eval listesi Karar 001'deki 17 ID ile aynı.
- B3 `data/cmu.py`: şema doğrulaması (bozuk veride durur), varsayılan yalnızca dev;
  `include_eval=True` yalnızca `configs/eval_freeze.yaml` varsa.
- B4 `eval/protocol.py`: şablon / test satırları; yazan kişi sütunu `attempt_subject` (brief'le aynı ad).
- B5 `verify/baseline.py` + wiki 04 + **Karar 003** (MAD tabanı 0,0002 s; dev'de hiç tetiklenmiyor).
- B6 `eval/cv.py` + `configs/dev_cv_splits.json` (seed 2026, 5 × 17/17); okurken dev kapsamı denetlenir.
- B7 `eval/scoring.py`: `score_group(table, group, fit)` → brief şeması + şablonlar.
- B8 `eval/bootstrap.py`: kişi bloklu, yüzdelik %95, 1000 tekrar; tek dosya ~15 s, eşli ~30 s.
- 63 test yeşil, lint temiz.

## Sıradaki adımlar (ayrıntı: `study/plans/day1.md`, "Bölüm B")

1. B9: `scripts/dev_baseline.py` + `make dev-baseline`; her fold dosyası `evaluate.py`'den geçer;
   `docs/experiments.md`'ye satır. (Açık: dev fold skorları commit'lenecek mi? Öneri: hayır,
   `outputs/dev/` altında, yeniden üretilebilir.)
2. B10: `scripts/km_check.py` → P1, P2; B9 ile P3-P5; sonuçlar Karar 001 "Evidence"a.
3. B11: gürültü tabanı + A/A → Karar 002. B12 rapor iskeleti. B13 denetçi, anlat-geri, `main`.

Gün 1 kapısı: hat uçtan uca dev'de çalışıyor; eval için hiçbir sayı üretilmemiş.

## Kullanıcı hakkında (anlatımı ayarlamak için)

- Kişi-ayrık bölmeyi ve maliyet tabanlı eşik seçimini sezgisel olarak biliyor.
- Yeni olan: pozitif sınıfın *gerçek kullanıcı* olması (fraud alışkanlığının tersi), precision'ın sınıf
  oranına bağlılığı, k / şablon / test ayrımı, dev-CV, kohort. Şablon ile test setini bir kez karıştırdı.
- Somut tablo ve sayısal örnekle anlatım iyi çalışıyor. Kod yazarken her modülde terimi yeniden bağla.

## Açık konular

- **Eğitim maliyeti ve kişi sayısı (kullanıcı sorusu, Gün 1):** dış veri bootstrap/skorlama maliyetini
  değiştirmez (val hep 17 CMU kişisi); eğitimi ve × 10 fold'u büyütür. Gün 2'de kişi sayısı seçilmeden önce
  epoch süresi alt kümede ölçülüp ölçeklenir; Gün 4 kimlik sayısı eğrisi doyma noktasını gösterir.
- **Veri seti taraması Gün 2'nin ilk işi** (kullanıcı kararı: önce Gün 1 bitsin). Alt-ajanla yapılacak,
  sonuç `docs/dataset_survey.md`'ye; kullanılacak setleri kullanıcı seçer.
- Aalto üzerinde embedding eğiten önceki çalışmalar henüz doğrulanmadı (literatür çıpası).

## Bilinen ortam gerçekleri

- 4 çekirdek, 15 GB RAM, GPU yok. Kod cihazdan bağımsız; GPU'ya geçiş ölçümle.
- Erişilebilir: CMU CSV `https://www.cs.cmu.edu/~keystroke/DSL-StrongPasswordData.csv` (4,7 MB),
  Aalto zip `https://userinterfaces.aalto.fi/136Mkeystrokes/data/Keystrokes.zip` (1,57 GB), PyPI,
  PyTorch CPU wheel'leri.
- Ruff markdown içindeki kod bloklarını da biçimlendiriyor; `study/` ruff dışında.
- Bu oturumda commit'lere araç atfı eklenmiyor (CLAUDE.md, kullanıcı kararı).

## Yeni oturumu başlatma cümlesi

> `study/STATE.md`'yi oku ve "Sıradaki adımlar"dan devam et. Önce nerede olduğumuzu üç cümleyle özetle.
