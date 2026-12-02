# 00 — Sözlük

Projede sık geçen terimler, tek cümlelik tanımlar ve ayrıntının bulunduğu sayfa.

| Terim | Anlamı | Ayrıntı |
| --- | --- | --- |
| **Deneme (attempt)** | Parolanın bir kez yazılması; CMU'da bir satır (31 zamanlama). | brief, "Data" |
| **Oturum (session)** | Aynı gün art arda yazılan 50 deneme. Her kişinin 8 oturumu var, aralarında en az bir gün. | wiki 02 |
| **Enrolment (kayıt)** | Kullanıcının sisteme ilk tanıtıldığı denemeler. Production'da: hesap açarken parolayı birkaç kez yazmak. | aşağıda |
| **Şablon (template)** | Enrolment denemelerinden kurulan kişisel profil. Baseline'da: 31 özelliğin ortalaması ve ortalama mutlak sapması. | wiki 02 |
| **k (`enroll_k`)** | Şablonu kurmak için kullanılan enrolment denemesi sayısı. k=200: oturum 1-4'ün tamamı (cömert, laboratuvar). k=10: yalnızca oturum 1, rep 1-10 (gerçekçi kayıt). | aşağıda |
| **Gerçek test (genuine)** | Aynı kişinin sonraki denemeleri: oturum 5-8, 200 deneme, etiket 1. | wiki 02 |
| **Sahte test (impostor)** | Başka kişilerin aynı parolayı yazması: diğer 16 eval kişisi × 40 deneme, etiket 0. | wiki 02 |
| **Eval kişileri** | Sabit kuralla ayrılan 17 kişi. Yalnızca en sonda, model dondurulduktan sonra bir kez skorlanır. | wiki 02 |
| **Dev kişileri** | Kalan 34 kişi. Paylaşılan her şey (encoder, ayarlar, kohort, eşik) bunlardan öğrenilir. | wiki 02 |
| **Dev-CV** | Dev kişileri içinde yapılan prova: 34 kişi 17/17 ikiye bölünür, bir yarı eğitim, diğeri eval'in aynası. Roller değişir ve 5 farklı bölmeyle tekrarlanır (10 prova). | aşağıda |
| **Kohort** | Normalizasyon için "sıradan yabancılar" grubu. Asla eval kişileri; dev-CV'de eğitim yarısı. | wiki 03 |
| **Pooled** | Tüm kullanıcıların skorları tek havuzda, tek global eşik. Birincil sayı. | wiki 01 |
| **Kilitli kasa (lockbox)** | Eval kişilerinin model dondurulana kadar hiç skorlanmaması kuralı. | wiki 02 |

## k neden iki değerle soruluyor

| | k = 200 | k = 10 |
| --- | --- | --- |
| Şablonun kaynağı | Oturum 1-4, 4 gün, 200 deneme | Oturum 1, ilk 10 deneme |
| Production karşılığı | Kullanıcıyı aylarca izledikten sonra | Hesap açarken parolayı 10 kez yazdırmak |
| Zorluk | Kişinin değişkenliği iyi biliniyor | Kişi parolayı henüz tanımıyor; sapma tahmini gürültülü |
| Test | Her ikisinde de aynı: oturum 5-8 | |

Production'a yakın olan k=10'dur; popülasyondan öğrenilen bilginin (embedding, normalizasyon) en çok
kazandırması beklenen koşul da odur (plan, hipotez H3).

## Dev-CV neden var

Model seçimi yapmak zorundayız (hangi encoder, hangi normalizasyon, hangi eşik) ama eval kişilerine
bakamayız. Bu yüzden eval'in provasını dev kişileri arasında yaparız:

```
51 kişi
├── 17 eval ............. kilitli kasa, en sonda bir kez
└── 34 dev
     ├── yarı A (17) .... eğitim: encoder, ayarlar, kohort, eşik
     └── yarı B (17) .... doğrulama: eval protokolünün birebir aynısı
     sonra A ile B yer değiştirir; 5 farklı rastgele bölmeyle tekrar → 10 prova
```

Neden tek bölme değil: 17 kişiyle tek bir prova şansa çok bağlı; 10 provanın ortalaması ve yayılımı
hem daha güvenilir tahmin hem de "gürültü tabanı" verir.
