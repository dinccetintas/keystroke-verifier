# 06 — Tuş olayları, ortak temsil ve parser

## Nedir

Klavye iki tür olay üretir: **basış** (keydown) ve **bırakış** (keyup). Her olayın bir tuşu ve bir
zamanı vardır. Parser bu olay akışını tuş vuruşu dizisine çevirir. Her vuruş için üç bilgi tutulur:

- **key:** hangi tuş (`r`, `R`, `space`, `UNK`…),
- **hold** = bırakış − basış: tuşu ne kadar basılı tuttun,
- **flight** = bu basış − önceki bırakış (**UD**): bir önceki tuşu bıraktıktan ne kadar sonra bastın.

CMU'nun üç sütun türü bu ikisinden çıkar: `H` = hold, `UD` = flight, `DD` = önceki hold + flight.

**Küçük sayısal örnek** (zamanlar saniye):

| Tuş | Basış | Bırakış | hold | flight (UD) | DD |
| --- | --- | --- | --- | --- | --- |
| t | 0,00 | 0,08 | 0,08 | — | — |
| i | 0,05 | 0,13 | 0,08 | 0,05 − 0,08 = **−0,03** | 0,05 |
| e | 0,30 | 0,37 | 0,07 | 0,30 − 0,13 = 0,17 | 0,25 |

`i`'ye `t` henüz bırakılmadan basılmış, yani tuşlar **örtüşmüş**. Flight negatif çıkıyor. Bu bir hata
değil; hızlı yazanların imzası. CMU-dev'de `UD.a.n` denemelerin %32'sinde negatif.

## Neden önemli

- **Tek encoder, birçok kaynak.** CMU, Aalto ve CA-159 farklı biçimlerde gelir. Encoder hepsini ancak
  aynı dizi biçiminde okuyabilir. CMU satırı da bu diziye çevrilir; geri çevrildiğinde 31 özellik aynen
  çıkmalı (gidiş-dönüş testi).
- **Neden UD?** Brief örtüşmeyi "negatif flight" diye tanımlıyor. Bunu yalnızca UD ifade edebilir: DD hep
  pozitiftir. DD gerekirse hold + UD'den kayıpsız hesaplanır.
- **Kirli veri sessizce modele girerse** encoder kişiyi değil hatayı öğrenir: ör. eşleşmemiş bir basış
  dakikalarca "basılı" görünür. Her kural bu yüzden yazılı, testli ve sayaçlı.

## Beş kirli durum ve kuralımız (Karar 006)

| Durum | Kural | Neden |
| --- | --- | --- |
| Örtüşen tuşlar | Korunur, flight negatif kalır; vuruşlar basış zamanına göre sıralanır | Bilgi taşıyor; CMU'da da var |
| Shift gibi değiştiriciler | Ayrı vuruş sayılmaz, atılır; sonraki tuş kendi zamanını ve büyük harfli etiketini taşır | CMU `R`'yi tek vuruş sayıyor; dev'de `H.Shift.r` medyanı (0,094 s) öteki tuşlarla aynı, yani zaman `r` tuşuna ait |
| Basışsız bırakış / bırakışsız basış | Eşi olmayan olay atılır, sayılır | Uydurma zaman encoder'a öğretilmemeli |
| Auto-repeat, uç zamanlamalar | Bırakılmadan gelen tekrar basışlar atılır; çok uzun hold atılır; çok uzun flight diziyi böler | Tekrar basış insan ritmi değil; dakikalık duraklama yazış değil, ara |
| Eksik tuş etiketi | Keycode'dan geri kazanılır; kazanılamazsa `UNK` | Zamanlama geçerli; tuş kimliğini kullanıp kullanmamak Faz 2'de ayrıca sınanır |

## Sık karıştırılan

- **Flight her zaman pozitif değildir.** Pozitif olan DD'dir.
- **Saat çözünürlüğü ≠ hassasiyet.** Milisaniye yazılması, saatin her milisaniyeyi doğru ölçtüğü
  anlamına gelmez. Aalto'nun tarayıcı saati 10-15 ms hassasiyette; bazı cihazlar 8 ms'lik ızgaraya oturuyor.
  CMU ±0,2 ms. Bu fark kişi farkı sanılmamalı (Faz 2'de ortak ızgara + jitter).
- **Hold < 0 imkânsızdır.** Görülürse eşleme hatası vardır; parser sözleşmesi bunu reddeder.

## Anlat-geri sorusu

Bir arkadaşına anlatır gibi: "Negatif flight neden hata değil? Shift'i neden ayrı tuş saymıyoruz?
Eşleşmeyen bir basışı doldurmak yerine neden atıyoruz?"
