# Durum

_Son güncelleme: 2026-12-03, Faz 1 (Veri, brief Part 1) sonu. Sıradaki oturum: Faz 2 (Embedding)._

## Neredeyiz

Fazlar artık brief'in Part'larına göre (`study/plan.md`). **Faz 1 bitti**: indirme, parser, CMU dönüşümü,
data card'lar, README "Data" bölümü, bağımsız kod incelemesi (C11). İş `claude/affectionate-sagan-jh2oty`
dalında. Eval kişileri hiç yüklenmedi.

## Faz 1'de biten (ayrıntı: `study/plans/part1-data.md`, `study/journal.md`)

- **Karar 005:** Part 1 verisi = Aalto 136M masaüstü (full/laptop, qwerty) + CA-159 (Zenodo 20635546).
  KeyRecs Part 1 verisi değil; kullanılırsa Part 2'de ayrı kol olur, yalnızca eğitimde. Etiketleri de
  karışık: `DU` sütunu aslında UD. Ek bulgular: CA-159 oturumları çoğunlukla dakikalar arayla
  (H8 sınırlı). Aalto'da 20.000 kişi sınırı ve gerekçesi.
- **Karar 006 (+ ek):** temsil `(key, shifted, hold, flight=UD, t_press)`, NaN maskesi, segmentler yalnızca
  kesintide bölünür. Eşikler: hold > 0,5 s NaN, flight > 5 s bölme. Ek: komut tuşu yalnızca sonraki tuşu
  etkiler; CapsLock yok sayılır. Düzeltme: Enter dış kaynaklarda neredeyse yok.
- Kod: `download.py` (3 kaynak, MD5/SHA-256 kapısı), `keystrokes.py`, `cmu_keystrokes.py`, `aalto.py`,
  `ca159.py`, `external_split.py`; `scripts/parse_external.py`, `scripts/data_card_stats.py`.
- Komutlar: `make data`, `make data-external`, `make parse-external` (yaklaşık 1 dk).
- Data card'lar `docs/data_cards/{cmu,aalto,ca159}.md`. Her sayı `data/processed/data_card_stats.json`'dan.
- Tahminler: P6 tuttu (gidiş-dönüş). P7 yalnızca Aalto'da tuttu (negatif flight %22,5; CA-159 %11,5;
  CMU %11,1). P8 tuttu (eşsiz olaylar < %0,01).
- Plandan sapma: C10'un çıktısı `configs/<set>_split.json` değil, `data/<set>_user_ids.txt` oldu
  (ID + train/val, seed 0, val %20).

## Sıradaki adımlar: Faz 2, Embedding (`study/plan.md`)

1. Faz 2 planı `study/plans/part2-embedding.md` önerilir, kullanıcı onaylar. Kod ondan sonra yazılır.
2. Faz 2'nin açacağı kararlar:
   - pencere uzunluğu ve model girdisi dönüşümü (log/clip);
   - NaN maskesini encoder nasıl okuyacak;
   - Enter maskelensin mi;
   - saat ızgarası: tüm kaynaklar ortak ızgaraya + jitter;
   - batch'ler tek kaynaktan kurulsun;
   - kaç Aalto kişisiyle eğitilecek (epoch süresi önce alt kümede ölçülür).
3. Hipotezler: H7 (Aalto yalnızca ön-eğitim + ince ayarla yardım eder) ve H8 (CA-159 oturumları; sınırı
   Karar 005'te). İlk öğrenilen modelde 3-5 seed; Karar 002'nin eşiği seed gürültüsüne göre güncellenir.

## Açık, kullanıcı kararı bekleyen

- **Anlat-geri:** Gün 1 parça 2-5 (S6-S10) ve Faz 1 (S11-S15, `study/interview.md`). Kullanıcı söyleyince.
- **`main`'e alma:** STATE eskiden "Gün 1 main'e alındı" diyordu. Ama `origin/main` 0c3a10d'de; Bölüm B
  birleştirmesi (dc88e81) yalnızca bu dalda. Faz 0 ve Faz 1, kullanıcı onayıyla birlikte `main`'e alınır.
- **pyarrow** bağımlılığı plansız eklendi (parquet için). İstenirse CSV'ye dönülebilir.
- **Aktif süre:** kullanıcı dolduracak.

## İleriye dönük takipler

- P3'ün nedeni ayrıştırılmadı. k=10'da en kötü kişinin AUC'si 0,35; oturum kayması hipotezi dev EDA'da sınanacak.
- UD = DD − H tam: 31 özellikten 21'i bağımsız.
- CA-159'da 2 kişinin 3 oturumu var; arşivde 795 değil 791 dosya var.

## Kullanıcı hakkında

- Kısa, sade açıklama istiyor; uzun metin istemiyor. Bütünü kaçırmadan, aşırı derinleşmeden.
- Kritik kararlarda bağımsız eleştirmen istiyor (005 ve 006'da yapıldı). Somut sayıyla anlatım iyi çalışıyor.
- Kavram soruları için ayrı bir oturum kullanıyor; notlar wiki'ye işlenir.

## Bilinen ortam gerçekleri

- 4 çekirdek, 15 GB RAM, GPU yok. Ham veri konteynerde: Aalto zip 1,57 GB, CA-159 12,6 MB. Yeni konteynerde
  önce `make data data-external parse-external` çalıştırılır.
- Commit'i lint'e `&&` ile bağla. Commit'lerde araç atfı yok. Ruff `docs/` altındaki markdown'u da biçimler.
- CA-159 zip'indeki `.py` dosyası asla çalıştırılmaz. Arşivden okuyan Python `-I` ile çalışır.
