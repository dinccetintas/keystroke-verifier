# Faz 1 planı — brief Part 1: dış veri seçimi, indirme, parser, data card

## Context

Genel plan (`study/plan.md`, Faz 1) ve Faz 0 (ölçüm aleti) geride; ölçüm aleti hazır, eval kişileri
hiç yüklenmedi. Faz 1'in amacı model değil **veri yolu**: dışarıdan getirilecek ham tuş olaylarını ve
CMU satırlarını tek bir tuş vuruşu temsiline çeviren, edge-case'leri yazılı kurala bağlanmış ve testle
sabitlenmiş bir parser. Encoder (Faz 2) bu temsili okuyacak; parser yanlışsa sonraki her ön-eğitim
sonucu yanlış olur ve bunu metrikten fark edemeyiz. O yüzden önce kavram, sonra test, sonra kod.

Faz 1 kapısı (kullanıcı kararıyla genişledi: **brief Part 1'in tamamı bugün**): parser testleri yeşil
(birim + özellik tabanlı + altın dosya + CMU gidiş-dönüş), seçilen setin indirilmesi checksum'la
tekrarlanabilir, edge-case kuralları karar kaydında ve README'de, **kullanılan her set için data card**.

## Karar çerçevesi: her veri kararından önce sorulan sorular

Bir dış set ancak beş soruya cevap verirse kullanılır; cevaplar Karar 005'te tablo olarak durur.

| # | Soru | Neden önemli | Nasıl cevaplanır |
| --- | --- | --- | --- |
| Q1 Geçerlilik | Ham basış + bırakış + tuş etiketi var mı? | Brief şartı; yoksa ortak temsil kurulamaz | Belge + şema, kaynağından |
| Q2 Genelleme | CMU'nun eksiğini kapatıyor mu? | Eksiğimiz **kişi sayısı** (34 kimlik), tuş sayısı değil; set farklı kişi kazandırmalı | Kullanıcı sayısı, kişi başı veri |
| Q3 Alan farkı | Hedefe ne kadar benziyor (fiziksel klavye, kısa sabit metin, laboratuvar)? Fark nasıl kapatılır? | Fazla kişi, yanlış alandan gelirse encoder yanlış şeyi öğrenir | Cihaz, metin türü, saat çözünürlüğü; ~11 tuşluk pencereler |
| Q4 Tekrar üretim | Betikle, e-postasız, sabit URL, izinli lisans? | Değerlendirici veriyi sıfırdan kurabilmeli | HEAD isteği, lisans metni, SHA-256 |
| Q5 Sınanabilirlik | Yardım edip etmediğini nasıl bileceğiz? | Genelleme iddiası ancak görülmemiş kişilerde ölçülür | Dış set içi ayrı kişilerde doğrulama + CMU dev-CV'de dış verili/verisiz (Faz 2) |

Genelleme ilkesi tek cümle: **dış veri encoder'a "kişiler arası fark nedir"i öğretir; bunun işe
yaradığının tek kanıtı, eğitimde hiç görülmemiş CMU val kişilerindeki fark ve eşli CI'dır.**

## Kullanıcı kapıları (bu sırayla; her biri onay ister)

1. **Bu plan.** Onaysız kod yok.
2. **Veri seti seçimi.** `docs/dataset_survey.md` (alt-ajan yazıyor) okunur, setleri sen seçersin →
   Karar 005. Seçim C3'ten itibaren her şeyi belirler.
3. **Temsil ve edge-case kuralları** (C2 sonunda) → Karar 006. Kural kodlanmadan önce onaylanır.
4. **Yeni bağımlılıklar:** `hypothesis` (yalnızca dev grubu) ve `torch` CPU (C12; Faz 2'de zaten gerekecekti). Gerekçe: gidiş-dönüş ve değişmezlik
   özelliklerini elle seçilmiş birkaç örnek yerine üretilmiş binlerce örnekte sınamak.

## Adımlar

| # | Çıktı | Ne yapar | Testin / kanıtın sabitlediği şey |
| --- | --- | --- | --- |
| C1 | `docs/dataset_survey.md` | Alt-ajan taraması (yalnızca kaynaktan doğrulanmış bilgi); Aalto'da embedding eğiten önceki çalışmalar (TypeNet, KVC) da burada | Her iddianın açılmış bir kaynağı var; doğrulanamayan "unverified" |
| C2 | `study/wiki/06-tus-olaylari-ve-parser.md` | Kavram koddan önce: olay akışı, hold/DD/UD tanımları, saat çözünürlüğü, beş edge-case ve seçenekleri | Anlat-geri sorusu: "negatif flight neden hata değil?" |
| C3 | `src/keystroke/data/download.py` genişler (`make data-external`) | Seçilen seti akışla indirir, SHA-256 kaydeder, eşleşmezse durur; yalnızca seçilen kullanıcıları açar | Ağsız test: bozuk dosyada hata, aynı dosyada sessiz geçiş (CMU testinin aynısı) |
| C4 | `src/keystroke/data/events.py` | Ortak tipler: ham olay `(key, press_t, release_t)` ve tuş vuruşu `(key, hold, flight)`; şema/aralık sözleşmesi | Sözleşme ihlalinde açık hata |
| C5 | `src/keystroke/data/parser.py` | Saf fonksiyon: ham olay akışı → tuş vuruşu dizisi + ne yapıldığının sayaçları | Edge-case başına en az bir elle hesaplanmış test (aşağıda) |
| C6 | `src/keystroke/data/<set>.py` | Seçilen setin dosya biçimini okuyup ham olaylara çevirir (kişi, deneme/cümle) | Elle doğrulanmış küçük altın dosya (biçimi taklit eden sentetik örnek; gerçek veri commit edilmez) |
| C7 | `cmu.py` → olaylar | CMU satırı: `press_0 = 0`, `press_i = Σ DD`, `release_i = press_i + H_i` → aynı parser | Gidiş-dönüş: 31 özellik geri geliyor (float toleransında); Hypothesis: zaman kaydırmaya değişmezlik, hold ≥ 0, DD = H + UD |
| C8 | `scripts/parse_external.py` + sayaç raporu | Seçilen kullanıcıları parse eder; her kural kaç kez tetiklendi; süre ve disk | Data card'ların girdisi; maliyet ölçümü (aşağıda) |
| C9 | `docs/data_cards/<set>.md`, README "Data" bölümü | Kullanılan her set için bir sayfa (brief'in alanları: kullanıcı/deneme sayısı, cihaz, metin türü, saat çözünürlüğü, filtreler ve nedeni, CMU'dan farkı); README'de beş edge-case kuralı. CMU kartının istatistikleri yalnızca dev kişilerinden | Kartlardaki her sayı C8 raporundan ya da kaynaktan; elle yazılmış sayı yok |
| C10 | `src/keystroke/data/external_split.py` + `configs/<set>_split.json` | **(Faz 2'den öne çekildi)** Dış set kişileri seed'li olarak eğitim / doğrulama kişilerine ayrılır; liste commit'lenir | Kişi-ayrık (kesişim boş), aynı seed aynı liste, CMU kişileriyle hiç karışmaz |
| C11 | `src/keystroke/data/windows.py` | **(Faz 2'den öne çekildi)** Tuş vuruşu dizisini CMU şifresi boyunda (~11 tuş) pencerelere böler; Return ve değiştirici kuralları parser'la aynı | Pencere uzunluğu, adım, dizinin sonu; CMU denemesi tek pencere olarak aynen geçer |
| C12 | `scripts/measure_cost.py` | **(Faz 2'den öne çekildi)** Geçici küçük bir dizi modeliyle (commit edilir ama "model" değildir) 1.000 kişilik alt kümede epoch süresi → kullanıcı sayısı seçimi | Ölçüm tabloya; seçilen sayı ve gerekçe Karar 005'e eklenir |
| C13 | Kapı | Bağımsız kod gözden geçiren alt-ajan (yalnızca kod + brief Part 1) ve brief Part 1 maddelerinin tek tek kontrolü | Bulgular journal'a; düzeltmeler commit'li |

## Edge-case'ler: seçenekler ve önerim (Karar 006'da kesinleşir)

| Durum | Seçenekler | Önerim ve neden |
| --- | --- | --- |
| Örtüşen tuşlar (negatif flight) | (a) sıfıra kırp (b) koru (c) denemeyi at | **(b) koru.** CMU'da UD negatif olabiliyor; bilgi taşıyor (hızlı yazanların imzası). Sıralama basış zamanına göre. |
| Shift gibi değiştiriciler | (a) ayrı tuş say (b) at, sonraki tuşun etiketine işle (c) at | **(b).** CMU Shift'i `R`'nin parçası sayar; ortak temsil CMU'yla aynı tuş dizisini görmeli. Bayrak sütunu tutulur. |
| Basışsız bırakma / bırakışsız basış | (a) eşleşmeyeni at (b) tahminle doldur | **(a)** tuş etiketiyle eşleme; eşleşmeyen vuruş atılır, oran sayılır; oran eşiği aşan deneme atılır. Doldurma yok: uydurma zamanlama encoder'a öğretilmemeli. |
| Auto-repeat, uç zamanlamalar | (a) ilk basışı tut, tekrarları at (b) hepsini tut; uçlar için (a) kırp (b) böl (c) at | Tekrar: **(a)**. Uç: eşik **yalnızca dev + dış veri dağılımından** bu fazda seçilir: dağılımın kuyruğuna bakılır, tek ve basit bir kural konur (karar 006); aşan aralık diziyi o noktada böler. |
| Eksik tuş etiketi | (a) keycode'dan geri kazan (b) `UNK` ile çalış | Setin şemasına bağlı; Aalto'da harf ve keycode birlikteyse (a). Encoder'da tuş gömmesi var/yok zaten deneniyor (plan, dış veri zinciri). |

**Açık soru (senin kararın):** `flight` hangisi? UD (bırak → bas, negatif olabilir) mı, DD (bas → bas)
mi? Önerim: dizide **hold + UD** tutmak; DD = H + UD olduğu için kayıpsız, ve örtüşme doğrudan
negatif UD olarak görünür. Faz 0 bulgusu (31 özelliğin 21'i bağımsız) bununla tutarlı.

## Önceden yazılan tahminler (C8'de sınanır)

- P6: CMU gidiş-dönüşü 31 özelliği 1e-9 içinde geri verir (vermiyorsa hata parser'da).
- P7: Seçilen dış sette negatif UD oranı CMU-dev'den yüksek (serbest/transkripsiyon metni,
  daha uzun ve tanıdık kelimeler). CMU-dev oranı C7'de dev'den hesaplanıp karşılaştırmadan önce yazılır.
- P8: Eşleşmeyen basış/bırakma kayıp oranı tuş vuruşlarının %1'inin altında; üstündeyse eşleme kuralı
  gözden geçirilir, eşik gevşetilmez.

## Maliyet: kaç dış kullanıcı?

Kullanıcı sayısı **bugün seçilir** (kullanıcı kararıyla eğitim verisinin hazırlığı Faz 1'e alındı). Önce parse
ve disk maliyeti (C8: 1.000 kullanıcılık seed'li alt küme → kullanıcı başı süre ve bayt), sonra eğitim
maliyeti (C12: aynı alt kümede epoch süresi). Hedef: tek dev-CV fold'u ön-eğitimiyle birlikte CPU'da
~30 dakikayı aşmayacak en büyük kullanıcı sayısı (genel plandaki Colab eşiği). Seçilen ID listesi
seed'li ve commit'li olur (`configs/`), ham veri ve parse çıktısı commit edilmez.

Ortam: disk ~60 GB boş, 4 çekirdek, 15 GB RAM. Aalto zip'i (~1,57 GB) tamamı açılmaz; yalnızca
seçilen kullanıcıların dosyaları çıkarılır.

## Kararlar ve hafıza

- **Karar 005** — dış veri seçimi (kullanılan ve reddedilenler, gerekçe, lisans).
- **Karar 006** — tuş vuruşu temsili ve beş edge-case kuralı.
- Wiki 06 koddan önce; `study/interview.md`'ye Faz 1 soruları faz sonunda; `docs/experiments.md`'ye
  satır yok (bugün dev-CV koşusu yok).

## Doğrulama

- `make test`, `make lint` yeşil; yeni testler ağa ve gerçek dosyaya bağlı değil (gerçek dosya isteyen
  az sayıdaki kontrol dosya yoksa atlanır).
- `make data-external` taze dizinde aynı SHA-256'yı üretiyor.
- CMU gidiş-dönüşü dev kişilerinde çalışıyor; eval kişileri yüklenmiyor (`load_cmu` varsayılanı).
- Sayaç raporu: her kural kaç vuruşu/denemeyi etkiledi; data card'lara girer.
- Brief Part 1 kontrol listesi: (1) bul + getir, tarama raporu; (2) checksum'lı betik; (3) ortak temsil,
  CMU dahil; (4) set başına data card; beş edge-case README'de.

## Zaman bütçesi

Part 1 bugün kapanır; derinlik tuzağına düşmemek için: taramada en fazla 2 set kullanılır (biri Aalto),
EDA yalnızca data card'ın istediği sayılar kadar (derin dağılım analizi yok); uç eşikler tek basit kuralla bu fazda kapanır.

## Dal ve oturum

Bu oturum `claude/affectionate-sagan-jh2oty` dalında çalışır (ortamın izin verdiği tek push hedefi);
kapı geçilince senin onayınla `main`'e alınır. Oturum sonu: STATE baştan, journal kaydı, commit + push.
