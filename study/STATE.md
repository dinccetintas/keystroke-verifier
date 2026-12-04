# Durum

_Son güncelleme: 2026-12-04, Faz 2 (Embedding, brief Part 2): A/A tekrarı ve D2 bitti; sıradaki D3._

## Neredeyiz

Faz 0 (ölçüm aleti) ve Faz 1 (veri) `main`'de. Faz 2 dalı: `claude/charming-cerf-ccui6l` (oturumun zorunlu dalı;
CLAUDE.md'deki faz dalı adı yerine). Eval kişileri hiç yüklenmedi. Plan: `study/plans/part2-embedding.md` (onaylı).
Kararlar: 007 (dış veri protokolü, ön-kayıt) ve 008 (girdi hattı, encoder) kabul.

## Bu oturumda biten

- **A/A tekrarı (Karar 002, ek 1).** Kural ve tahmin koşudan önce commit'lendi (`00863fe`). 200 çift, bootstrapsız.
  - Şans yayılımı (k ortalaması, 10 fold ortalaması, pooled AUC): 0,0027 → **0,0034**.
  - **Eşik 0,008 → 0,011** (`eval/compare.py`). Karar 007'nin seed kuralı: `max(0,011, 3 × sd_seed)`.
  - **Kontrol satırı − baseline (+0,0096, 8/10): sonuçsuz.** Resmi çıta baseline (0,8537) kalıyor. Kontrol satırı
    (0,8633) öğrenmesiz referans olarak raporlanır; her encoder ikisiyle de karşılaştırılır.
  - İlk 5 çift eski tabloyu birebir üretti. 8/10'a ulaşan yönlü çift oranı %5,8, bağımsız fold beklentisi %5,5.
- **D2.**
  - `models/windows.py`: 10 tuşluk örtüşmeyen pencereler, ilk flight atılır; 50 tuşluk sabit sözlük + shift biti;
    8 ms ızgara filtresi; CMU denemesi = tek pencere (`cmu_inputs` ile birebir).
  - `models/sampler.py`: `PKSampler` (kişiler eşit şansla, K farklı birim) ve `SourceMixer` (batch başına tek kaynak).
  - Gerçek veride Karar 008 sayıları testle tuttu: Aalto 15.462 kişi, 538 ızgara, 742.776 pencere; CA-159 22.798.
  - Kullanıcı kararları Karar 008'e işlendi: kişiler eşit şansla (madde 6), shift tuş başına bir bit (madde 8).
- 235 test, lint temiz. Wiki 05 (yeni eşik) ve 11 (pencere ve batch) güncel.

## Sıradaki adımlar

1. D3: encoder dev-CV hattı. Testle yazılacaklar: sızıntı assert'i, aynı seed aynı skor, karışık-etiket kanaryası.
   Hatta ayrıca:
   - girdi tensörü: kırpma, eğitim yarısı standardizasyonu, eksik = 0 + gösterge biti, eğitimde maskeleme
     q~U(0, 0,5) (Karar 008 madde 5);
   - tuş gömmesi ve shift biti.
2. **Karar 009 (önerildi, bağımsız eleştiriden sonra revize; kabul bekliyor):** P = 128 / K (CMU'da P = 12,
   CA-159'da K ≤ 3); kayıp açısal prototip (008 madde 8 eki); D5b'de A0 ile K ∈ {2, 4, 11}, varsayılan 4, tek ayar,
   eşit pencere, pilottan sonra; A0 sonra taze seed'lerle yeniden. H-shot hipotezi geri çekildi: ana skorlayıcı
   kişi içinde merkez kosinüsle aynı sırayı veriyor (008'e düzeltme notu).
3. Sıra: D5 (maliyet, K=4 ayarı iç bölmede) → D6 pilot → D5b → 007 koşuları (seed eşiği, 002 eki).
4. Tahminler açık: P9-P12 (007), P13 E1, P14 (A0 kontrol satırını geçemez), P15 (009), madde 5 tahmini.

## Açık, kullanıcı kararı bekleyen

- **EER korkuluğu:** sınır 0,005 eski EER yayılımının (0,0015) 3 katıydı; yeni yayılım 0,0036, sınır artık şansın
  1,4 katı. Gerçek bir iyileşme şansla veto edilebilir. Ek 1 bunu bilerek değiştirmedi; değişiklik yeni karar ister.
- Anlat-geri: Gün 1 (S6-S10), Faz 1 (S11-S16). Kullanıcı söyleyince.
- Aktif süre: kullanıcı dolduracak.

## Kullanıcı hakkında

- Terimsiz, profesör gibi sade anlatım istiyor: benzetme, kısa cümle, terimi açıklamadan kullanma.
- "Neden yalnızca bu seçenekler?" diye soruyor: seçenekler literatürden, kaynakla gelir.
- Kararları veriyle ve önceden yazılmış kuralla vermeyi seviyor; kritik kararlarda bağımsız eleştirmen.

## Bilinen ortam gerçekleri

- 4 çekirdek, 15 GB RAM, GPU yok. Yeni konteynerde: `make setup data data-external parse-external` (~10 dk),
  sonra `cd data && sha256sum -c checksums.sha256`.
- Commit'i lint'e `&&` ile bağla. Ruff `docs/` altındaki markdown'u da biçimler.
- Commit mesajında atıf/`Co-Authored-By` yok (CLAUDE.md); kimlik `dinccetintas`, e-posta önceki commit'lerdeki gibi.
- `src/keystroke/eval/bootstrap.py` kök dizindeki `evaluate.py`'yi import eder: `scripts/` dışındaki geçici Python için `PYTHONPATH=.`.
- A/A tek çift × fold: skor 0,7 sn, 1000'lik bootstrap 32 sn. Gerçek Aalto'da P×K batch 0,4 ms.
- CA-159 zip'indeki `.py` asla çalıştırılmaz; arşivden okuyan Python `-I` ile.
