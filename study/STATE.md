# Durum

_Son güncelleme: 2026-12-03, Faz 1 (Veri, brief Part 1) sonu. Sıradaki oturum: Faz 2 (Embedding)._

## Neredeyiz

Fazlar artık brief'in Part'larına göre (`study/plan.md`). **Faz 1 bitti**: indirme, parser, CMU dönüşümü,
data card'lar, README "Data" bölümü, bağımsız kod incelemesi (C11). `main`'e alındı. Eval kişileri hiç yüklenmedi.

## Faz 1'de biten (ayrıntı: `study/plans/part1-data.md`, `study/journal.md`)

- **Karar 005:** Part 1 verisi = Aalto 136M masaüstü (full/laptop, qwerty) + CA-159 (Zenodo 20635546).
  KeyRecs Part 1 verisi değil; kullanılırsa Part 2'de ayrı kol olur, yalnızca eğitimde. Etiketleri de
  karışık: `DU` sütunu aslında UD. Ek bulgular: CA-159 oturumları çoğunlukla dakikalar arayla
  (H8 sınırlı). Aalto'da 20.000 kişi sınırı ve gerekçesi.
- **Karar 006 (+ iki ek):** temsil `(key, shifted, hold, flight=UD, t_press)`, NaN maskesi, segmentler yalnızca
  kesintide bölünür. Eşikler: hold > 0,5 s NaN (sonraki flight da NaN), flight > 5 s bölme.
  - Ek 1: CapsLock yok sayılır.
  - Ek 2 (C11 incelemesi):
    - Aalto satırları yeniden eşlenmez.
    - Komut tuşu kendi bırakılışına kadar etkili; bırakılış yoksa yalnızca sonraki tuşu etkiler.
    - Her Backspace bir tuş siler; silinen oran Aalto'da %6, CA-159'da %9.
- Kod `src/keystroke/data/` ve `scripts/` altında; `make data data-external parse-external` (~1 dk parse).
  Data card'lar `docs/data_cards/`; her sayı `data/processed/data_card_stats.json`'dan.
- Tahminler: P6 tuttu (gidiş-dönüş). P7 yalnızca Aalto'da tuttu (negatif flight %22,6; CA-159 %11,4;
  CMU %11,1). P8 tuttu (eşsiz olaylar < %0,01).
- C11 kapısı: bağımsız kod incelemesi 9 bulgu getirdi, hepsi test edilip işlendi (journal). 186 test, lint temiz.
- Plandan sapma: C10'un çıktısı `configs/<set>_split.json` değil, `data/<set>_user_ids.txt` oldu
  (ID + train/val, seed 0, val %20).

## Sıradaki adımlar: Faz 2, Embedding (`study/plan.md`)

1. Faz 2 planı `study/plans/part2-embedding.md` önerilir, kullanıcı onaylar. Kod ondan sonra yazılır.
   **Planın ilk adımı (önerildi, kullanıcı onayı bekliyor):** dış verinin faydasını ölçecek ön-kayıtlı deney
   protokolü, sonuç görülmeden yazılır. Gerekçe: veri aşaması yalnızca doğruluğu kanıtlar; fayda ancak CMU
   dev-CV'de ölçülür, ve sonradan kurulan deney veriyi kazandıracak biçimde kurulabilir. İçeriği:
   - kollar: yalnızca CMU / +Aalto / +CA-159 / +ikisi;
   - eşit bütçe: aynı mimari, adım sayısı ve ayar araması;
   - doz-yanıt: 0 / 1k / 5k / 20k Aalto kişisi;
   - negatif kontrol: kişi etiketleri karıştırılmış Aalto (kazanç kimlikten mi, genel ritimden mi?);
   - kısayol testi: Enter ve saat ızgarası maskelenince kazanç kalıyor mu;
   - seed gürültüsü ve Karar 002 eşiği; "dış veriyi ne zaman bırakırız" kuralı.
   Erken uyarı: en küçük model tek fold'da yalnızca-CMU ve +Aalto ile (kanıt değil, yalnızca yön).
   Gün 1 baseline'ı çıtadır (pooled AUC 0,854). Dış veri onu değiştiremez: başka kişilerden öğrenmez, Aalto'da
   `.tie5Roanl` yazan da yok.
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

- **Anlat-geri:** Gün 1 parça 2-5 (S6-S10) ve Faz 1 (S11-S16, `study/interview.md`). Kullanıcı söyleyince.
- **`main`:** Faz 0 ve Faz 1 `main`'de (ab8ad08, kullanıcı onayıyla). Faz 2 yeni dalda başlar.
- **pyarrow** bağımlılığı plansız eklendi (parquet için). İstenirse CSV'ye dönülebilir.
- **Aktif süre:** kullanıcı dolduracak.

## İleriye dönük takipler

- P3'ün nedeni ayrıştırılmadı; k=10'da en kötü kişi AUC 0,35 (oturum kayması hipotezi). UD = DD − H tam.

## Kullanıcı hakkında

- Kısa, sade açıklama istiyor; uzun metin istemiyor. Bütünü kaçırmadan, aşırı derinleşmeden.
- Kritik kararlarda bağımsız eleştirmen istiyor (005 ve 006'da yapıldı). Somut sayıyla anlatım iyi çalışıyor.
- Kavram soruları için ayrı bir oturum kullanıyor; notlar wiki'ye işlenir.

## Bilinen ortam gerçekleri

- 4 çekirdek, 15 GB RAM, GPU yok. Ham veri konteynerde: Aalto zip 1,57 GB, CA-159 12,6 MB. Yeni konteynerde
  önce `make data data-external parse-external` çalıştırılır.
- Commit'i lint'e `&&` ile bağla. Commit'lerde araç atfı yok. Ruff `docs/` altındaki markdown'u da biçimler.
- CA-159 zip'indeki `.py` dosyası asla çalıştırılmaz. Arşivden okuyan Python `-I` ile çalışır.
