# Durum

_Son güncelleme: 2026-12-04, Faz 2 (Embedding, brief Part 2): D3 bitti; sıradaki D5 (GRU A0)._

## Neredeyiz

Faz 0-1 `main`'de. Faz 2 dalı: `claude/charming-cerf-ccui6l` (oturumun zorunlu dalı). Eval kişileri hiç yüklenmedi.
Plan: `study/plans/part2-embedding.md` (D5b eklendi). Kabul edilen kararlar: 007, 008 (+ekler), 009.

## Bu oturumda biten

- **A/A tekrarı (002, ek 1):** sd 0,0027 → 0,0034, **eşik 0,011**. Kontrol satırı − baseline sonuçsuz; çıta baseline.
- **D2:** `models/windows.py` (10 tuşluk pencere, 50 tuşluk sözlük + shift biti, 8 ms ızgara filtresi),
  `models/sampler.py` (P×K, kişiler eşit şansla, K farklı birim; tek kaynaklı batch karıştırıcı).
- **Karar 009 (kabul):** P = 128/K (CMU'da 12, CA-159'da K ≤ 3); açısal prototip kaybı; D5b'de K ∈ {2,4,11},
  varsayılan 4, tek ayar (K=4'te), adımlar 4/K ile ölçekli, pilottan sonra, koşular yeniden kullanılmaz.
  Bağımsız eleştirmen önerdiğim H-shot hipotezini çürüttü (ana skorlayıcı kişi içinde = merkez kosinüs);
  hipotez geri çekildi, 008'e düzeltme notu.
- **Karar 008 eki:** encoder girdisi **türe göre** standardize (pozisyona göre değil).
- **D3:** `models/tensors.py`, `models/loss.py`, `models/train.py`, `eval/retrieval.py` (MAP@R, kaynaktan
  doğrulanmış), `eval/encoder_cv.py` (`run_fold`: sızıntı reddi, eğit, göm, 3 skorlayıcı + MAP@R). 262 test.
- **Türe göre öğrenmesiz satır:** 0,8554 (k=10 0,7817, k=200 0,9291); per-position kontrole göre −0,0079,
  sonuçsuz (tahmin tuttu). **Encoder'ın "yalnızca öğrenme değişir" referansı bu satır.**
- **Bulgu (001 notu):** brief protokolünde sahteler her oturumun 1-10. tekrarı, gerçekler 1-50; kimliksiz
  kanaryada AUC 0,44. Tüm doğrulayıcıları aşağı çeker; raporda belirtilecek.

## Sıradaki adımlar

0. **D4 (E1 doğrusal, P13)** — kullanıcı kararı: önce D4, sonra D5 (2026-12-04). Yeni oturum D4'le başlar.
1. **D5:** GRU encoder (Karar 008 madde 8). Kullanıcı kararları (2026-12-04), D5 başında Karar 010'a yazılacak:
   - Havuzlama **C: zaman ortalaması + standart sapma** (Okabe 1803.10963) → doğrusal katman → d=64.
     Sızıntı değil (yalnızca pencerenin kendi 10 adımı). Riskler: sd eksik zamanlama oranıyla kayabilir (D8 sınar);
     sqrt'ta küçük taban (gradyan sonsuzluğu). Önerilen sonraki tek-değişkenli deney: C eksi B (yalnızca ortalama).
   - Izgara **A:** öğrenme hızı {0,001; 0,0003} × adım {500; 2000}, iç bölmede (12/5), K=4.
   - Wiki 10'daki [doğrulanmadı] kaynaklar Karar 010'dan önce PDF'ten okunur.
2. Sonra D6 pilot (adımları dondurur) → D5b (K deneyi, 2 saat sınırı) → 007 koşuları (A0 taze seed'lerle).
3. Tahminler açık: P9-P12 (007), P13 E1, P14 (A0 öğrenmesiz satırı geçemez), P15 (009), madde 5 tahmini.

## Açık, kullanıcı kararı bekleyen

- **EER korkuluğu:** sınır 0,005 artık şans yayılımının 1,4 katı (002 ek 1'de değiştirilmedi; yeni karar ister).
- Anlat-geri: Gün 1 (S6-S10), Faz 1 (S11-S16). Kullanıcı söyleyince.
- Aktif süre: kullanıcı dolduracak.

## Kullanıcı hakkında

- Terimsiz, sade anlatım; seçenekler literatürden kaynakla gelir.
- Literatürü birebir uygulamak değil, referans alıp **farklı hipotez ve deneylerle katkı** istiyor (2026-12-04).
- Kararları önceden yazılmış kuralla verir; kritik kararlarda bağımsız eleştirmen ister.

## Bilinen ortam gerçekleri

- 4 çekirdek, 15 GB, GPU yok. Yeni konteynerde: `make setup data data-external parse-external` (~10 dk), sonra
  `cd data && sha256sum -c checksums.sha256`.
- **Lint kapısı:** `uv run ruff check . && uv run ruff format --check . && git commit` — `| tail` ile boru yapma,
  hata kodunu yutar (bu oturumda bir lint hatası böyle geçti).
- Commit mesajında atıf/`Co-Authored-By` yok (CLAUDE.md); kimlik `dinccetintas`.
- `scripts/` dışındaki geçici Python için `PYTHONPATH=.` (kökteki `evaluate.py`).
- Süreler: GRU adımı ≤128 pencerede ~17 ms; `run_fold` oyuncak encoder + 30 adım ~5 sn; MAP@R 6.800 denemede 3 sn.
- CA-159 zip'indeki `.py` asla çalıştırılmaz.
