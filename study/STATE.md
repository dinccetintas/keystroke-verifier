# Durum

_Son güncelleme: 2026-12-04, Faz 2 (Embedding, brief Part 2): D4 bitti; D5 Karar 010 onayı bekliyor._

## Neredeyiz

Faz 0-1 `main`'de. Faz 2 dalı: `claude/charming-cerf-ccui6l`. Eval kişileri hiç yüklenmedi.
Plan: `study/plans/part2-embedding.md`. Kabul edilen kararlar: 007, 008 (+ekler, madde 9 = E1), 009.
**Önerilen, onay bekleyen: 010** (GRU havuzlama, ızgara, C − B deneyi).

## Bu oturumda biten

- **D4 / E1 (Karar 008 madde 9):** kullanıcı seçimi WCCN (kişi içi beyazlatma), 19 girdi, ikinci basamak LDA
  (C − 1 = 16 boyut), referans sütun bazlı öğrenmesiz satır. Kod: `models/linear.py` (numpy, 8 test),
  `scripts/linear_embedding.py`; `encoder_cv` → `training_rows`, `training_windows`, `score_fold`.
- **Sonuç:** E1 WCCN **0,9022** (k=10 0,8607, k=200 0,9436). Baseline'a +0,0485, öğrenmesiz satıra +0,0389,
  ikisi de 10/10, **gerçek**. LDA − WCCN −0,0036 (1/10), sonuçsuz → WCCN kalır.
  P13 k=200 yarısında tutmadı (orada da geçti); P13b, P13c tuttu. Bağımsız sızıntı denetimi temiz.
  **Sistemin çıtası artık E1 = 0,9022.** P14 (A0, E1'i geçemez) buna karşı okunur.
- **Wiki 12** (doğrusal embedding, kaynaklar doğrulanmış). **Wiki 10** TypeNet/Type2Branch PDF'ten düzeltildi:
  ikisi de dizi indirgemesini yazmıyor; Type2Branch koşu sayısı vermiyor; "tek yönlü +%25,1" yalnızca-tekrarlayan
  satırına göre. (Karar 008 madde 8'deki "single runs" ifadesi Karar 010'da düzeltildi.)
- **D5 hazırlığı:** `models/gru.py` (2×64 çift yönlü GRU, tuş gömmesi 8, havuzlama C = ortalama + sqrt(var+1e-5),
  doğrusal → 64; 5 test). Maliyet: K=4 14,8 ms/adım; 2000 adımlık koşu ≈ 34 sn; ızgara ≈ 4 dk; D5b 2000 adımda
  ≈ 110 dk (2 saat sınırına yakın). `docs/experiments.md` "cost".

## Sıradaki adımlar

0. **Kullanıcı Karar 010'u onaylar/değiştirir.** Benim önerilerim (kullanıcının değil): iç bölme kuralı
   (17 kişi sıralı, `default_rng(2027)` karıştır, 12/5, `configs/inner_split.json`), yapılandırma başına 3 seed,
   eşitlik kuralı (fark < en iyinin seed sd'si → daha ucuz yapılandırma), P16, C − B tahmini.
1. Onaydan sonra: iç bölme dosyası + testi → ızgara koşusu (12 koşu, ~4 dk) → `docs/experiments.md`.
2. Sonra D6 pilot (adımları dondurur) → D5b (K) → [C − B, onaylanırsa] → 007 koşuları (A0 taze seed'lerle).
3. Açık tahminler: P9-P12 (007), P14, P15 (009), P16 (010), madde 5 tahmini (D8).

## Açık, kullanıcı kararı bekleyen

- Karar 010 (yukarıda).
- **EER korkuluğu:** sınır 0,005 artık şans yayılımının 1,4 katı (yeni karar ister).
- Anlat-geri: Gün 1 (S6-S10), Faz 1 (S11-S16), D4 (WCCN). Kullanıcı söyleyince.
- Aktif süre: kullanıcı dolduracak.

## Kullanıcı hakkında

- Terimsiz, sade anlatım; seçenekler literatürden kaynakla gelir, kaynaklar PDF'ten doğrulanır.
- Literatürü birebir uygulamak değil, referans alıp **farklı hipotez ve deneylerle katkı** istiyor.
  D4'teki katkı sorusu: kişi içi gürültünün şekli kişiler arasında ortak mı? (WCCN evet diyor.)
- Kararları önceden yazılmış kuralla verir; kritik kararlarda bağımsız eleştirmen ister.

## Bilinen ortam gerçekleri

- 4 çekirdek, 15 GB, GPU yok. Yeni konteynerde: `make setup data data-external parse-external` (~10 dk), sonra
  `cd data && sha256sum -c checksums.sha256`.
- **Lint kapısı:** `uv run ruff check . && uv run ruff format --check . && git commit` — `| tail` ile boru yapma.
- Commit mesajında atıf/`Co-Authored-By` yok (CLAUDE.md); kimlik `dinccetintas`.
- `scripts/` dışındaki geçici Python için `PYTHONPATH=.` (kökteki `evaluate.py`).
- Süreler: tam test takımı ~60 sn (276 test); D4 koşusu 2,5 dk; `score_fold` bir fold ~3,5 sn.
- CA-159 zip'indeki `.py` asla çalıştırılmaz.
