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

## Kirli durumlar ve kuralımız (Karar 006, iki eleştiriden sonra)

İki ilke: **güvenilmeyen bir süre uydurulmaz, NaN ile maskelenir**; **yazma kesildiyse (duraklama,
düzeltme, kısayol, fare tıklaması) dizi bölünür**, kesintinin üstünden flight hesaplanmaz.

| Durum | Kural | Neden |
| --- | --- | --- |
| Örtüşen tuşlar | Korunur, flight negatif; basış zamanına göre sıralanır | Bilgi taşıyor; CMU'da da var |
| Shift, CapsLock | Atılır, sonraki tuşa `shifted = 1` işaretlenir; tuş küçük harfe indirgenir (`R` → `r`) | CMU `R`'yi tek vuruş sayıyor; Aalto keycode'unda büyük/küçük harf ayrımı yok |
| Ctrl/Alt kısayolları | Tuş atılır, dizi bölünür | Ctrl+V yazı değil komut |
| Eşi olmayan basış / bırakış | Bırakışsız basış: tuş kalır, hold NaN; basışsız bırakış atılır | Zaman uydurulmaz |
| Auto-repeat | Bırakılmadan gelen tekrar basışlar yok sayılır; uzun hold maskelenir | Tekrar ~0,5 s sonra başlıyor, insan ritmi değil |
| Uç zamanlamalar | hold > 0,5 s → NaN; flight > 5 s → bölme | Uzun hold çoğunlukla kaybolmuş bırakış; uzun flight duraklama |
| Düzeltme tuşları (Backspace, oklar) | Atılır, dizi bölünür; Backspace'ten önceki hatalı tuş da atılır | CMU denemeleri hatasız (hata olunca baştan yazılıyor) |
| Eksik/yanlış etiket | Aalto'da tuş kimliği keycode'dan; tanınmayan `UNK` | Aalto'nun LETTER sütunu bazen komşu satırın harfini taşıyor |

## Sık karıştırılan

- **Flight her zaman pozitif değildir.** Pozitif olan DD'dir.
- **Saat çözünürlüğü ≠ hassasiyet.** Milisaniye yazılması, saatin her milisaniyeyi doğru ölçtüğü
  anlamına gelmez. Aalto'nun tarayıcı saati 10-15 ms hassasiyette; bazı cihazlar 8 ms'lik ızgaraya oturuyor.
  CMU ±0,2 ms. Bu fark kişi farkı sanılmamalı (Faz 2'de ortak ızgara + jitter).
- **Hold < 0 imkânsızdır.** Görülürse eşleme hatası vardır; parser sözleşmesi bunu reddeder.

## Anlat-geri sorusu

Bir arkadaşına anlatır gibi: "Negatif flight neden hata değil? Shift'i neden ayrı tuş saymıyoruz?
Eşleşmeyen bir basışı doldurmak yerine neden atıyoruz?"
