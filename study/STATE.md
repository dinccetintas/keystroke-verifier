# Durum

_Son güncelleme: 2026-12-04, Faz 2 (Embedding, brief Part 2): D4 ve D5 bitti; sıradaki D6 pilot._

## Neredeyiz

Faz 0-1 `main`'de. Faz 2 dalı: `claude/charming-cerf-ccui6l`. Eval kişileri hiç yüklenmedi.
Plan: `study/plans/part2-embedding.md`. Kabul edilen kararlar: 007, 008 (+ekler, madde 9 = E1), 009, 010.

## Bu oturumda biten

- **D4 / E1 (Karar 008 madde 9):** kullanıcı seçimi WCCN (kişi içi beyazlatma), 19 girdi, ikinci basamak LDA
  (C − 1 = 16 boyut), referans sütun bazlı öğrenmesiz satır. Kod: `models/linear.py` (numpy, 8 test),
  `scripts/linear_embedding.py`; `encoder_cv` → `training_rows`, `training_windows`, `score_fold`.
- **Sonuç:** E1 WCCN **0,9022** (k=10 0,8607, k=200 0,9436). Baseline'a +0,0485, öğrenmesiz satıra +0,0389,
  ikisi de 10/10, **gerçek**. LDA − WCCN −0,0036, sonuçsuz → WCCN kalır. Sızıntı denetimi temiz.
  **Sistemin çıtası E1 = 0,9022.** P13 k=200 yarısında tutmadı; P13b, P13c tuttu.
- **Etiket karıştırma kontrolü (post-hoc, kullanıcı istedi):** karışık etiketli WCCN öğrenmesiz satıra +0,0341
  (gerçek); WCCN − karışık +0,0048 (sonuçsuz). **Kazancın ~%88'i kimlik etiketi gerektirmiyor**: sütunlar arası
  ilintiyi kaldırmak (PCA beyazlatmaya yakın). Tahmin tutmadı. Raporda "E1 kim kimdir öğrendi" denmez.
- **Wiki 12** (doğrusal embedding + düzeltilen okuma). **Wiki 10** TypeNet/Type2Branch PDF'ten düzeltildi.
- **D5 (Karar 010 kabul):** `models/gru.py` (havuzlama C), `eval/inner.py` + `configs/inner_split.json`
  (12/5, seed 2027, ızgaradan önce commit), `eval/tuning.py` (seçim + eşitlik kuralı, test önce),
  `scripts/gru_grid.py`. **Seçilen: 500 adım, lr 0,0003** (iç bölmede seed ortalaması 0,9198, sd 0,0063).
  İç AUC'ler 5 kişide; 10 katlık sayılarla karşılaştırılamaz. P16 kısmen tuttu (lr 0,0003'te 2000 adım 500'den
  düşük, eşik içinde). Eğitim kaybı 2000 adıma kadar düşüyor, iç doğrulama yükselmiyor.
- Maliyet: K=4 14,8 ms/adım; 500 adımlık koşu ≈ 11 sn. D5b 500 adımda ≈ 30 dk; 007 A0 (50 koşu) ≈ 10 dk.

## Sıradaki adımlar

0. **D6 pilot** (Karar 007): A0 ve A1, tuning fold'u, 1 seed; süre + sağlama kapısı AUC'si; CMU metriği yok.
   A1 için Aalto ön-eğitim hattı henüz yazılmadı (dış pencereler, kaynak başına batch, P = 128/K).
   Pilot yalnızca adım sayısını/hesap planını değiştirebilir.
1. D5b (K ∈ {2,4,11}, 5 seed × 10 fold, adımlar 4/K ile ölçekli) → C − B (Karar 010) → 007 koşuları.
2. Açık tahminler: P9-P12 (007), P14 (A0, E1'i geçemez; çıta 0,9022), P15 (009), C − B, madde 5 (D8).

## Açık, kullanıcı kararı bekleyen

- Etiket karıştırma sonucu sonrası takip (koşulmadı): kazanç basma/geçiş ilintisinden mi?
- **EER korkuluğu:** sınır 0,005 artık şans yayılımının 1,4 katı (yeni karar ister).
- Anlat-geri: Gün 1 (S6-S10), Faz 1 (S11-S16), D4 (WCCN). Kullanıcı söyleyince.
- Aktif süre: kullanıcı dolduracak.

## Kullanıcı hakkında

- Terimsiz, sade anlatım; seçenekler literatürden kaynakla gelir, kaynaklar PDF'ten doğrulanır.
- Literatürü birebir uygulamak değil, referans alıp **farklı hipotez ve deneylerle katkı** istiyor.
  D4'teki katkı sorusu ("kişi içi gürültünün şekli ortak mı?") etiket kontrolüyle cevapsız kaldı.
- Kararları önceden yazılmış kuralla verir; kritik kararlarda bağımsız eleştirmen ister.

## Bilinen ortam gerçekleri

- 4 çekirdek, 15 GB, GPU yok. Yeni konteynerde: `make setup data data-external parse-external` (~10 dk), sonra
  `cd data && sha256sum -c checksums.sha256`.
- **Lint kapısı:** `uv run ruff check . && uv run ruff format --check . && git commit` — `| tail` ile boru yapma.
- Commit mesajında atıf/`Co-Authored-By` yok (CLAUDE.md); kimlik `dinccetintas`.
- `scripts/` dışındaki geçici Python için `PYTHONPATH=.` (kökteki `evaluate.py`).
- Süreler: tam test takımı ~67 sn (284 test); D4 koşusu 2,5 dk; `score_fold` bir fold ~3,5 sn.
- CA-159 zip'indeki `.py` asla çalıştırılmaz.
