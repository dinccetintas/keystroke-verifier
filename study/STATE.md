# Durum

_Son güncelleme: 2026-12-03, Gün 1 sonu. Sıradaki oturum: Gün 2._

## Neredeyiz

**Gün 1 teknik olarak bitti; kapının iki işi açık** (aşağıda). Gün 1'in tamamı
`claude/optimistic-cray-ia0dih` dalında ve push edildi; **`main`'e henüz alınmadı** (`main`'de yalnızca
Bölüm A var). Gün 2 bu dalın üzerine kurulur. Eval kişileri hiç yüklenmedi; hiçbir eval sayısı yok.

## Gün 1'de biten

- Veri: `make data` (MD5 kapısı), `splits.py`, `cmu.py` (şema + kilitli kasa, Karar 004).
- Ölçüm aleti: `protocol.py`, `baseline.py` (Karar 003: MAD tabanı 0,0002 s), `cv.py` +
  `configs/dev_cv_splits.json`, `scoring.py`, `bootstrap.py` (kişi bloklu, tek grup zorunlu), `aa.py`.
- Sonuçlar (`docs/experiments.md`): baseline pooled AUC k=10 0,792, k=200 0,915; K&M dev'de 0,091
  (yayınlanan 0,096). P1-P4 tuttu, P5 k=200'de tutmadı (Karar 001 "Evidence").
- **Karar 002:** birincil = pooled AUC (k ortalaması, baseline 0,854); gerçek fark > 0,008 ve ≥ 8/10
  fold; korkuluk EER +0,005, FNR@TNR99 +0,02; FPR@TPR95 yalnızca raporlanır; k'lar ayrı raporlanır.
- Bağımsız denetim: ihlal yok, üç risk kapatıldı (`study/journal.md`, 2026-12-03).
- Wiki 04 (scaled Manhattan), 05 (gürültü tabanı); rapor iskeleti `docs/report/report.md`; S6-S10.
- 89 test yeşil, lint temiz.

## Gün 1 kapısının açık işleri (kullanıcı Gün 2'ye geçmeyi seçti)

1. **Anlat-geri, parça 2-5:** protokol, baseline, dev-CV, bootstrap + A/A. Parça 1'i (veri, kilitli
   kasa) Claude cevapladı; kullanıcı kendi cümleleriyle özetleyecek. Sorular `study/interview.md` S6-S10.
2. **`main`'e alma** — kullanıcı onayıyla, anlat-geriden sonra.

## Sıradaki adımlar: Gün 2 (`study/plan.md`, takvim satırı 2)

1. **Veri seti taraması** (alt-ajan) → `docs/dataset_survey.md`; kullanılacak setleri kullanıcı seçer.
   Aalto'da embedding eğiten önceki çalışmalar da burada kaynağından doğrulanır.
2. Önce Gün 2 planı `study/plans/day2.md` yazılır, kullanıcı onaylar.
3. Seçilen setin indirilmesi + checksum; parser önce testle, edge-case'ler; CMU gidiş-dönüş.
4. **Eğitim maliyeti:** kişi sayısı seçilmeden önce epoch süresi alt kümede ölçülüp ölçeklenir.
   (Bootstrap/skorlama maliyeti değişmez: val hep 17 CMU kişisi.)

Gün 2 kapısı: parser testleri yeşil.

## İleriye dönük takipler

- Gün 3: ilk öğrenilen modelde 3-5 seed → Karar 002'nin eşiği seed gürültüsüne göre güncellenir.
- P3'ün nedeni (sahte pratiği mi, havuz büyüklüğü mü) ayrıştırılmadı; tek değişkenli ucuz deney mümkün.
- k=10'da en kötü kişi AUC 0,35: oturum 1 → 5-8 kayması hipotezi; EDA'da dev verisiyle sınanır.
- UD = DD − H tam: 31 özellikten 21'i bağımsız; encoder girdisi seçilirken kullanılır.

## Kullanıcı hakkında

- Kişi-ayrık bölmeyi, maliyet tabanlı eşiği sezgisel biliyor. Somut tablo ve sayısal örnekle anlatım iyi çalışıyor. Her modülde terimi yeniden bağla.
- Kavram soruları için ayrı bir oturum kullanıyor ("Kavram soruları — keystroke verifier"); oradan
  gelen notlar ilgili wiki sayfasına işlenir.

## Bilinen ortam gerçekleri

- 4 çekirdek, 15 GB RAM, GPU yok; `make dev-baseline` ~1 dk, A/A ~7 dk. Erişilebilir: CMU, Aalto zip `https://userinterfaces.aalto.fi/136Mkeystrokes/data/Keystrokes.zip`
  (1,57 GB), PyPI, PyTorch CPU wheel'leri.
- Ruff `docs/` altındaki markdown kod bloklarını da biçimlendirir; `study/` ruff dışında.
- Commit'i lint'e bağla: `make lint && git commit ...` (`;` ile değil). Commit'lerde araç atfı yok.
