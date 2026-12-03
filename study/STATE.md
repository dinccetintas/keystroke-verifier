# Durum

_Son güncelleme: 2026-12-03, Gün 1 Bölüm B, B11 sonrası ara kayıt._

## Neredeyiz

**Gün 1, Bölüm B: B1-B11 bitti** ve push edildi (dal `claude/optimistic-cray-ia0dih`; Bölüm A PR #1
ile `main`'de). **Sıradaki: B12** (rapor iskeleti), sonra B13 (denetçi, anlat-geri, `main`).
Eval kişileri hiç yüklenmedi; hiçbir eval sayısı yok.

## Biten (Bölüm B)

- B1-B3 veri: `make data` (MD5 kapısı), `splits.py`, `cmu.py` (şema + kilitli kasa).
- B4-B8 ölçüm aleti: `protocol.py` (`attempt_subject`), `baseline.py` + Karar 003 (MAD tabanı
  0,0002 s), `cv.py` + `configs/dev_cv_splits.json`, `scoring.py`, `bootstrap.py`.
- B9 `make dev-baseline`: pooled AUC k=10 0,792, k=200 0,915 (`docs/experiments.md`).
- B10 `scripts/km_check.py`: K&M dev'de 0,0912. **P1-P4 tuttu, P5 k=200'de tutmadı** (AUC);
  P3'ün nedeni (pratik mi, havuz mu) ayrıştırılmadı. Karar 001 "Evidence" dolduruldu.
  Yan bulgu: UD = DD − H tam; 31 özellikten 21'i bağımsız.
- B11 A/A (`eval/aa.py`, `scripts/aa_test.py`) → **Karar 002**: birincil = pooled AUC (k ortalaması);
  gerçek fark > 0,008 ve ≥ 8/10 fold; korkuluk EER +0,005, FNR@TNR99 +0,02; FPR@TPR95 yalnızca
  raporlanır; k'lar ayrı raporlanır. Gün 3'te seed gürültüsü ölçülüp eşik güncellenecek.
- 74 test yeşil, lint temiz.

## Sıradaki adımlar (ayrıntı: `study/plans/day1.md`)

1. B12: `docs/report/report.md` iskeleti; baseline dev sayıları, eval sütunları "kilitli".
2. Wiki 05 (gürültü tabanı, A/A, bootstrap) — kavram koddan sonra yazıldı, telafi edilmeli.
3. B13: bağımsız denetçi alt-ajan (yalnızca kod + brief), anlat-geri, kullanıcı onayıyla `main`.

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
