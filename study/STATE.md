# Durum

_Son güncelleme: 2026-12-04, Faz 2 (Embedding, brief Part 2) ortası: kararlar bitti, kod sırada._

## Neredeyiz

Faz 0 (ölçüm aleti) ve Faz 1 (veri) `main`'de. Faz 2 dalı: `claude/charming-cerf-ccui6l` (oturumun zorunlu dalı;
CLAUDE.md'deki faz dalı adı yerine). Eval kişileri hiç yüklenmedi.

## Faz 2'de bu oturumda biten

- Plan: `study/plans/part2-embedding.md` (D0-D10). **Kullanıcı onayı bekliyor** (kararlar plan içinden verildi).
- **Karar 007** (dış veri protokolü, ön-kayıt): bağımsız eleştiriyle 12 bulgu işlendi; kısayol testleri 008'e
  devredildi. Birincil karşılaştırma A3 − A0; koşullu: karıştırılmış etiket, A1/A2, doz. **Durum: proposed,
  kullanıcı onayı bekliyor.**
- **Karar 008 kabul** (sekiz madde, hepsi kullanıcıyla, beş soru listesiyle: wiki 08):
  1. Skorlayıcı: L2-normalize, kayıt örneklerine ortalama Öklid; tanı paneli (merkez kosinüs, scaled
     Manhattan, MAP@R); kontrol satırı.
  2. Enter her girdiden çıkarıldı (ablation sonuçsuz: +0,0031, 7/10; k=200'de küçük bilgi, yazılı).
  3. 8 ms saat ızgarasındaki Aalto kullanıcıları dışarıda (eğitimde 538; kalan 15.462).
  4. Pencere 10 tuş (10 hold + 9 flight), kırpma, log yok (log sonuçsuz: −0,0018, 4/10).
  5. Eksik zamanlama: 0 + gösterge biti + eğitimde rastgele maskeleme q~U(0, 0,5); D8'de test edilecek.
  6. Tek kaynaklı P×K batch; A3'te kaynaklar pencere sayısıyla orantılı (CA-159 ~%3).
  7. Aalto: 15.462 kişinin hepsi.
  8. Çift yönlü GRU 2×64, d=64, 8 boyutlu tuş gömmesi, prototip kaybı. `torch` 2.15 CPU eklendi.
- **Yeni çıta:** öğrenmesiz kontrol satırı pooled AUC **0,8633** (baseline 0,8537). Fark +0,0096, 8/10:
  eşiğe 0,002'den yakın → Karar 002 gereği **A/A daha çok çiftle tekrarlanmalı** ("geçici olarak gerçek").
- Kod: `eval/compare.py` (Karar 002 kuralı), `verify/columns.py`, `verify/embedding.py`, `models/inputs.py`,
  `scripts/feature_ablation.py`, `scripts/transform_ablation.py`. 210 test, lint temiz.
- Wiki 07-11: skorlayıcılar, karar listesi, eksik zamanlama, encoder literatürü, sade anlatım.

## Sıradaki adımlar

1. Kullanıcıdan plan ve Karar 007 onayı.
2. A/A tekrarı (daha çok çift) → kontrol satırı kararı.
3. D2: dış veri pencereleri (10 tuş, ilk flight atılır, ızgara filtresi) + batch örnekleyici, testle.
4. D3: encoder dev-CV hattı (sızıntı assert'i, aynı seed aynı skor, karışık-etiket kanaryası).
5. D5: GRU A0, ayar ızgarası iç bölmede, 5 seed → seed eşiği (002 eki). Sonra pilot, sonra 007 koşuları.
6. Tahminler açık: P9-P12 (007), P13 E1, P14 (A0 kontrol satırını geçemez), madde 5 tahmini.

## Açık, kullanıcı kararı bekleyen

- Plan + Karar 007 onayı. E2 (MLP) kapıdan sonraya: önerildi, açıkça onaylanmadı.
- Anlat-geri: Gün 1 (S6-S10), Faz 1 (S11-S16). Kullanıcı söyleyince.
- Aktif süre: kullanıcı dolduracak.

## Kullanıcı hakkında

- Terimsiz, profesör gibi sade anlatım istiyor (2026-12-04): benzetme, kısa cümle, terimi açıklamadan kullanma.
- "Neden yalnızca bu seçenekler?" diye soruyor: seçenekler literatürden, kaynakla gelir.
- Kararları veriyle ve önceden yazılmış kuralla vermeyi seviyor; kritik kararlarda bağımsız eleştirmen.

## Bilinen ortam gerçekleri

- 4 çekirdek, 15 GB RAM, GPU yok. Yeni konteynerde: `make setup data data-external parse-external` (~10 dk;
  indirme yavaş), sonra `cd data && sha256sum -c checksums.sha256`. İndirme sırasında checksum dosyasının
  satır sırası geçici olarak değişebilir; hash'ler aynı kalır.
- Commit'i lint'e `&&` ile bağla. Ruff `docs/` altındaki markdown'u da biçimler.
- CA-159 zip'indeki `.py` asla çalıştırılmaz; arşivden okuyan Python `-I` ile.
