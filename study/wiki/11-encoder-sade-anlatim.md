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

## Pencere ve batch (D2, 2026-12-04)

- **Pencere:** encoder'ın bir seferde okuduğu parça. CMU'da bir deneme Enter'sız 10 tuş, o yüzden dış
  veride de 10 ardışık tuş alınır, hep aynı yazım parçasının (segment) içinden. Parçalar üst üste
  binmez: 25 tuşluk bir segmentten iki pencere çıkar, kalan 5 tuş kullanılmaz. Her pencerede 10 basılı
  kalma süresi (hold) ve tuşlar arasındaki 9 aralık (flight) var. Pencerenin ilk tuşundan önceki aralık
  pencere dışındaki bir tuşa baktığı için atılır; CMU denemesinde de ilk tuşa gelen bir aralık yok.
- **Batch:** modelin bir adımda baktığı küçük yığın. P kişi × K pencere: örneğin 32 kişiden 4'er pencere.
  Böylece yığında hem "aynı kişi" çiftleri (aynı kişinin 4 penceresi) hem "farklı kişi" çiftleri olur;
  prototip kaybı tam bunu ister.
- **Neden bir kişinin K penceresi farklı cümlelerden (oturumlardan) gelir?** Aynı cümleden iki pencere
  alsak model "aynı metin = aynı kişi" kısayolunu öğrenebilirdi. CMU'da herkes aynı metni yazıyor; o
  kısayol orada işe yaramaz. Farklı cümle zorunluluğu, modeli metni değil yazış biçimini tanımaya iter.
- **Kişiler eşit şansla seçilir:** çok yazan biri, az yazandan daha sık seçilmez. Model kimlik sayısından
  öğrenir; bedeli, az yazanın pencereleri daha sık tekrar eder.
- **Bir batch tek kaynak:** Aalto ile CA-159 aynı yığına girmez. Karışsalar model "hangi siteden geldi"
  farkıyla kişileri ayırabilirdi; bu da CMU'da işe yaramayan bir kısayol.

## D3'te kurulanlar, sade (2026-12-04)

- **Açısal prototip kaybı:** batch'teki her kişinin K penceresinden sonuncusu "soru", kalanların ortalaması
  "prototip". Model her soruyu kendi kişisinin prototipine, diğerlerininkinden daha **aynı yönde** koymaya
  zorlanır (kosinüs: iki ok arasındaki açı). Ölçek w ve kayma b de öğrenilir: w, "ne kadar emin olunca
  ödüllendireyim" ayarını modelin kendisi bulsun diye. Bütün prototipler aynı sayıda pencereden kurulur; ilk
  taslakta öyle değildi ve geometri yüzünden yanlış kişiler yakın görünüyordu (Karar 009 eleştirisi).
- **Türe göre standardizasyon:** tüm hold'lar tek bir ortalama/sd ile, tüm flight'lar tek bir ortalama/sd ile
  ölçeklenir. "3. kutu = i tuşu" yalnızca CMU'da doğru; serbest metinde değil. Tuşlar arasındaki farkı tuş
  gömmesi öğrenir. Bedeli ölçüldü: öğrenmesiz satır −0,008 (sonuçsuz), k=10'da kayıp, k=200'de kazanç.
- **Eksik değer:** 0 (ortalama) + "bu eksikti" biti. Eğitimde her pencere rastgele bir oranda (0-%50)
  zamanlamasını kaybeder; model eksikle yaşamayı öğrenir.
- **Kanarya ve bulduğu şey:** doğrulama kişilerinin kimlikleri karıştırılınca AUC 0,5 olmalıydı; 0,44 çıktı.
  Sebep hat değil, brief'in protokolü: sahte denemeler her oturumun ilk 10 tekrarından, gerçekler 1-50'den.
  İlk tekrarlar "ısınma" anı ve kaydın ilk 10 tekrarına benziyor. Gerçek denemeler de 1-10 ile sınırlanınca
  AUC 0,50'ye döndü. Ders: bir kanaryanın beklentisi de hipotezdir; sapınca önce açıklamayı sına.
