# Durum

_Son güncelleme: 2026-12-05, Faz 2 (Embedding, brief Part 2): D4, D5, D6 pilot ve D5b bitti; sıradaki D7 (Karar 007 koşuları)._

## Neredeyiz

Faz 0-1 `main`'de. Faz 2 dalı: `claude/charming-cerf-ccui6l`. Eval kişileri hiç yüklenmedi.
Plan: `study/plans/part2-embedding.md`. Kabul edilen kararlar: 007, 008 (+ekler, madde 9 = E1), 009, 010, 011.
**Karar 011 kullanıcının yetki devriyle verildi** ("benim yerime en doğru kararları ver ve ilerle", 2026-12-05).

## Biten (bu ve önceki oturum)

- **E1 (WCCN, 19 girdi) = 0,9022, sistemin çıtası.** Baseline'a +0,0485, öğrenmesiz satıra +0,0389 (gerçek).
  Etiket karıştırma kontrolü: kazancın ~%88'i etiketsiz (sütun ilintisini kaldırmak); "E1 kimliği öğrendi" denmez.
- **D5 (Karar 010):** GRU havuzlama C; iç bölme `configs/inner_split.json`; ızgara → **500 adım, lr 0,0003**.
- **D6 pilot (Karar 011):** sağlama kapısı `eval/gate.py`, ön-eğitim `models/pretrain.py`, `scripts/pilot.py`.
  Rastgele ağırlık kapısı 0,773; A1 5k adımda Aalto 0,945, CA-159 0,907 (geçti). **Ön-eğitim adımı = 5.000**
  (kuralla). 23,5 ms/adım. Dış ölçekleyiciye CMU eklenmesi en çok %0,38 kaydırıyor. P12 (Aalto), P17, P19 tuttu;
  P18'in durma noktası yarısı tutmadı (20k değil 5k).
- **D5b (Karar 009):** K=2 0,8587, K=4 0,8493, K=11 0,8287 (5 seed × 10 fold). Hiçbiri K=4'ü geçmedi → **K=4**.
  P15 tuttu. **Seed sd 0,0099 → eşik 0,0297**: GRU'nun seed gürültüsü A/A'nın 3 katı.
  Betimsel: A0 (K=4) baseline'ın da altında; P14 Karar 007'nin taze seed'li A0'ı ile karar verilir.
- Yeni: `eval/compare.py` `compare_seeded`, `seed_sd` (Karar 007 seed kuralları, testli). Wiki 13.

## Sıradaki adımlar (D7, Karar 007; ayrı oturum önerilir)

0. **A3 kodu:** Aalto + CA-159 ön-eğitimi `SourceMixer` ile (pencere sayısıyla orantılı, ~%3 CA-159), CA-159
   K=3, P=42; ölçekleyici Aalto + CA-159 eğitim pencerelerinden (Karar 011 madde 2); 5.000 adım.
1. **A3'ün kendi ızgarası** (Karar 007: her kol kendi yapılandırmasını iç bölmede seçer), A0'la aynı kural
   (Karar 010: 3 seed, eşitlik kuralı). A0'ınki zaten seçili (500 / 0,0003).
2. **A0: 5 taze seed** (D5b'nin 0-4'ü kullanılmaz; örn. 100-104) × 10 fold. **A3: 3 ön-eğitim seed'i** + 30
   ince ayar, seed'ler eşli. Zero-shot (ince ayarsız) A3 de skorlanır (betimsel).
3. Karar: `compare_seeded(A3, A0, max(sd A0, sd A3))`; baseline ve E1'e karşı da raporlanır. Koşullu kollar
   (karışık etiket → A1, A2 → doz) yalnızca A3 − A0 geçerse.
4. Bütçe: ön-eğitim ~2 dk/seed, ince ayar ~11 sn/fold → asgari set ~20 dk.
5. Sonra C − B (Karar 010), D8 dayanıklılık, D9 figür, D10 kapı.

## Açık, kullanıcı kararı bekleyen

- Etiket kontrolü sonrası takip (koşulmadı): E1 kazancı basma/geçiş ilintisinden mi?
- **EER korkuluğu:** sınır 0,005 şans yayılımının 1,4 katı (yeni karar ister).
- Anlat-geri: Gün 1 (S6-S10), Faz 1 (S11-S16), D4 (WCCN), D6 (ön-eğitim, kapı). Kullanıcı söyleyince.

## Kullanıcı hakkında

- Terimsiz, sade anlatım; seçenekler literatürden kaynakla gelir, kaynaklar PDF'ten doğrulanır.
- Referans alıp **farklı hipotez ve deneylerle katkı** istiyor. Kritik kararlarda bağımsız eleştirmen ister.
- 2026-12-05: kararları bana devretti; devredilen kararlar kayıtta öyle işaretlenir.

## Bilinen ortam gerçekleri

- 4 çekirdek, 15 GB, GPU yok. Yeni konteynerde: `make setup data data-external parse-external` (~10 dk), sonra
  `cd data && sha256sum -c checksums.sha256`. `outputs/` (ağırlıklar, D5b koşu CSV'leri) commit edilmez, kaybolur.
- **Lint kapısı:** `uv run ruff check . && uv run ruff format --check . && git commit` — `| tail` ile boru yapma.
- Commit mesajında atıf/`Co-Authored-By` yok (CLAUDE.md); kimlik `dinccetintas`.
- `scripts/` dışındaki geçici Python için `PYTHONPATH=.`; betik modülü içe aktarırken `PYTHONPATH=.:scripts`.
- Süreler: tam test ~80 sn (306 test); dış pencere yükleme ~25 sn; D5b 38 dk; pilot ~22 dk.
- CA-159 zip'indeki `.py` asla çalıştırılmaz.
