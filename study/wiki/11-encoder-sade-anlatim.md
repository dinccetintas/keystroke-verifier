# 11 — Encoder, kayıp ve ayar ızgarası: sade anlatım

Kullanıcının isteğiyle (2026-12-04), terimsiz anlatım. Kaynaklı ayrıntı: wiki 10.

## Encoder nedir

Bir denemeyi (10 tuş, her tuşta basılı kalma süresi ve önceki tuştan geçiş süresi) 64 sayılık bir
"parmak izi"ne çeviren fonksiyon. İyi bir encoder'da aynı kişinin parmak izleri birbirine yakın düşer.
Aşağıdaki üç aday da encoder'dır; farkları denemeyi **nasıl okudukları**.

- **MLP:** 40 sayıyı tek seferde okur, her kutuya ayrı bir ağırlık verir; bir form gibi, her kutu ayrı soru.
  CMU'da "3. kutu" hep "i tuşunun basılı kalma süresi" olduğu için anlamlı. Aalto'da 3. kutu her pencerede
  başka bir tuş, o yüzden kutuya özgü öğrenilen şey dış veriden CMU'ya taşınmaz.
- **GRU (tekrarlayan ağ):** tuşları soldan sağa tek tek okur, her adımda **aynı okuma kuralını** uygular ve
  okuduklarının bir özetini aklında taşır; cümleyi kelime kelime okuyan biri gibi. "Hızlı geçiş, ardından
  uzun basış" gibi bir alışkanlığı pencerenin neresinde olursa olsun tanır. Çift yönlü: bir kez soldan sağa,
  bir kez sağdan sola okur, iki özeti birleştirir.
- **CNN (evrişim):** pencerede 2-3 tuşluk bir büyüteç gezdirir; yakın tuşlar arasındaki örüntüyü yakalar,
  bütünü daha az görür.

## Kayıp nedir

Eğitim sırasında modele "ne kadar yanlış yaptın" diyen tek sayı; model ağırlıklarını bu sayı küçülecek yöne
azar azar kaydırır. Bizim istediğimiz "aynı kişi yakın, farklı kişi uzak"; kayıp bunu sayıya çevirir.

- **Triplet (üçlü):** A'nın bir denemesi, A'nın başka bir denemesi, B'nin bir denemesi. Kural: A'nın iki
  denemesi arasındaki mesafe, A ile B arasındakinden en az bir **güvenlik payı** (margin) kadar küçük olsun.
  Payın büyüklüğü ayrıca ayarlanması gereken bir sayı.
- **Prototip:** her kişinin birkaç denemesinin ortalaması alınır; bu ortalama o kişinin "prototipi". Model,
  yeni bir denemeyi kendi sahibinin prototipine, başkalarınınkinden daha yakın koymaya zorlanır. Bu, test
  anında yaptığımızın aynısı: kişinin kayıt denemelerinden bir şablon, yeni deneme ona yakın mı.
  Ayarlanacak güvenlik payı yok.

## İki ayrı "ızgara"

- **Saat ızgarası (Karar 008, madde 3):** bazı bilgisayarların zamanı 8 ms'lik adımlarla yuvarlaması. Bitti.
- **Ayar ızgarası (Karar 007):** denenecek ayar kombinasyonlarının tablosu. İki ayar × iki değer = 4 deneme:
  öğrenme hızı (model her adımda ağırlıklarını ne kadar büyük kaydırır) × adım sayısı (kaç kez kaydırır).
  Triplet seçilirse güvenlik payı üçüncü bir ayar olur; ya ızgara büyür ya da onu tahminle sabitleriz.
