# 02 — Sızıntı ve bölme

## Nedir

**Sızıntı (leakage):** modelin, ayarların ya da eşiğin, production'da elinde olmayacak bir bilgiden
yararlanması. Sonuç: testte görülen sayı production'da tekrarlanmaz.

Bu problemde iki ayrı katman var ve kuralları farklı:

| Katman | Kime ait | Eval kişisinin verisi girebilir mi? |
| --- | --- | --- |
| **Şablon** (kişinin enrolment denemelerinden kurulan profil) | Tek kullanıcıya | Evet, yalnızca kendi enrolment denemeleri, yalnızca kendi şablonu için |
| **Paylaşılan her şey**: encoder, hiperparametreler, standardizasyon, normalizasyon kohortu, iki-sınıf arka planı, eşik, parser eşikleri | Tüm kullanıcılara | Hayır, hiçbir biçimde |

## Sızıntı türleri

| Tür | Nasıl olur | Hangi sayıyı şişirir | Önlemimiz |
| --- | --- | --- | --- |
| **Kişi** | Aynı kişinin denemeleri hem eğitimde hem testte | Encoder kimlikleri ezberler; "yeni insana genelleme" yerine "tanıdığını tanıma" ölçülür | Kişi-ayrık bölme: 17 eval kişisi eğitimde hiç yok |
| **Zaman** | Enrolment ve test aynı oturumlardan rastgele seçilir | Şablon, testle aynı gün yazılmış denemeleri içerir; kayma gizlenir | Enrolment oturum 1-4, test oturum 5-8 |
| **Ayar** | Model ya da hiperparametre eval sonucuna bakılarak seçilir | Eval'e en iyi uyan varyant şans eseri iyi görünür | Kilitli kasa: eval bir kez açılır; seçim dev-CV'de |
| **Kohort / arka plan** | Normalizasyon kohortu ya da negatifler diğer eval kişilerinden alınır | Model test sahtecilerini önceden tanır | Kohort ve arka plan yalnızca dev kişileri ve dış veri |
| **İstatistik** | Standardizasyon ya da whitening tüm veride hesaplanır | Test dağılımı eğitime sızar | Yalnızca eğitim kişilerinde hesaplanır |
| **Eşik** | Production eşiği test verisinde seçilir | Vaat edilen hata oranı gerçekleşmez | Eşik dev'de seçilir, eval'de gerçekleşen oran raporlanır |
| **Ön-işleme** | EDA ve parser eşikleri eval kişilerine bakılarak belirlenir | Filtreler teste göre ayarlanmış olur | CMU yükleyicisi varsayılan olarak yalnızca dev döndürür |

## Neden önemli

**Kişi-ayrık bölme.** Production'da model, eğitimde hiç görmediği insanlarla karşılaşır. Denemeleri
rastgele dağıtırsak test, encoder'ın o kişileri ne kadar iyi ezberlediğini ölçer. Sahteciler için de
aynısı geçerli: test sahtecileri eğitimde varsa model onları tanır; gerçek saldırgan ise yeni biridir.

**Zaman sırası.** İki ayrı etki var; ikisi de rastgele bölmede kaybolur:
- *Oturum içi benzerlik.* Aynı gün art arda yazılan denemeler birbirine, başka bir günün
  denemelerinden daha çok benzer. Şablonda testle aynı günden örnek varsa gerçek skorlar yapay
  biçimde yükselir.
- *Kayma (drift).* İnsan yeni bir parolayı yazdıkça hızlanır ve ritmi oturur; günler arasında ruh hâli,
  yorgunluk, oturuş değişir. Production'da şablon hep geçmişten, deneme hep gelecekten gelir.

k=10 koşulu bunun en sert hâli: şablon yalnızca ilk oturumun ilk 10 denemesinden kurulur, yani kişinin
parolayı en az bildiği andan. Kaymanın büyüklüğünü varsaymıyoruz; dev kişilerinde oturum 5, 6, 7, 8
için ayrı ayrı ölçeceğiz. Zaman serilerindeki "walk-forward" fikrinin buradaki karşılığı budur:
geçmişle kur, gelecekte sına.

**Küçük veri sızıntıya daha duyarlı.** 17 eval kişisiyle güven aralıkları geniş; birkaç puanlık yapay
kazanç sonucu tamamen değiştirebilir ve fark edilmesi zordur.

## Bu projede nerede

- Bölme kuralı: ID'ler string olarak artan sıralanır, 0'dan numaralanır, `position % 3 == 2` eval.
  Eval kişileri: `s004 s008 s012 s016 s019 s022 s026 s029 s032 s035 s038 s041 s044 s048 s051 s054 s057`.
- `src/keystroke/data/splits.py` ve `cmu.py` (Gün 1, Bölüm B): yükleyici varsayılan olarak yalnızca
  dev; eval için dondurma kaydı dosyası gerekir.
- **Dev-CV eval'in aynasıdır:** 34 dev kişisi 17/17 yarılara bölünür; val yarısındaki kişiler eval
  kişisi gibi muamele görür (aynı enrolment/test kuralı, sahteciler aynı yarıdan, kohort ve
  istatistikler yalnızca eğitim yarısından).
- **Kilitli kasa:** dondurma kaydı commit edilmeden eval kişileri için hiçbir sayı üretilmez, baseline
  dahil. Açıldıktan sonra model değişmez.
- Kod kanaryaları: eval ID'lerinde `assert`, etiket karıştırma testi, eğitilmemiş encoder tabanı.

## Mülakatta nasıl anlatılır

> "İki katmanı ayırdım. Kullanıcının kendi enrolment'ı yalnızca kendi şablonuna girer. Paylaşılan her
> şey — encoder, ayarlar, normalizasyon kohortu, eşik — yalnızca geliştirme kişilerinden ve dış veriden
> gelir. Değerlendirme kişilerini baseline için bile, model dondurulana kadar skorlamadım; seçimlerin
> hepsi geliştirme kişilerinde, değerlendirme protokolünün aynasıyla yapıldı."

Olası takip soruları:
- "Diğer 16 eval kişisini normalizasyon kohortu yapsan sonuç iyileşmez miydi?" — İyileşirdi ve tam da
  bu yüzden yasak: kohort test sahtecilerinin kendisi olurdu. Production'da saldırganı önceden tanımayız.
- "Scorer zaten sahtecileri eval kişilerinden alıyor, bu sızıntı değil mi?" — Hayır; onlar yalnızca
  test anında skorlanıyor, hiçbir şeyin kurulmasına ya da ayarlanmasına girmiyor.
- "Dev-CV sonucun eval'den iyi çıkarsa?" — Beklenir: dev'de çok sayıda varyant denendi, kazanan kısmen
  şansla seçildi. Deneme sayısını ve düşüşü raporluyoruz.

## Kaynak

- Brief, "Data" (sabit bölme), "Part 4" (protokol tablosu, "random splits hide that") ve "Rules"
  (`study/brief.md`).
- CMU sayfası, Q2-1: oturumlar arasında en az bir gün beklenmiş
  (https://www.cs.cmu.edu/~keystroke/).
