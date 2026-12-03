# Mülakat soru bankası

Her soru için: senin ilk cevabın, eksik kalan nokta, ve mülakatta verilecek toparlanmış cevap.

## Gün 1 — Protokol

### S1. Brief neden kişileri tamamen ayırıyor? Denemeleri rastgele dağıtsak ne olurdu?

- **İlk cevabın (2026-12-02):** Genelleşmek istiyoruz; rastgele dağıtırsak testteki örüntüyü eğitimde de
  öğrenmiş oluruz. Görmediğimiz kullanıcıda tahmin yapacağız, o yüzden kişi bazlı ayırmak sızıntıyı önler.
- **Eksik:** Hangi parçanın şişeceği. Şablon kişiye özeldir ve zaten o kişinin verisinden kurulur;
  sızan şey *paylaşılan* katmandır (encoder, ayar, kohort, eşik). Ayrıca sahteciler de yeni kişiler olmalı.
- **Toparlanmış:** "İki katman var: kişiye özel şablon ve herkesin paylaştığı encoder. Kişi-ayrık bölme
  paylaşılan katmanın test kişilerini — hem gerçek kullanıcıyı hem sahteciyi — hiç görmemesini sağlar;
  yoksa genellemeyi değil ezberi ölçerdik."

### S2. Neden enrolment oturum 1-4, test oturum 5-8?

- **İlk cevabın:** Emin değilim.
- **Toparlanmış:** "İki etki rastgele bölmede kaybolur: aynı gün yazılan denemeler birbirine fazla
  benzer, ve yazma ritmi günler içinde kayar. Production'da şablon hep geçmişten, deneme hep gelecekten
  gelir; protokol bunu taklit ediyor." Ayrıntı: `wiki/02-sizinti-ve-bolme.md`.

### S3. Accuracy neden yanıltıcı? İki ekip aynı eşiği ister mi?

- **İlk cevabın:** Hepsine fraud desem 640/840 accuracy alırım. Precision, recall, PR-AUC daha mantıklı;
  eşiği maliyete göre seçeriz: sürtünme + kaçan fraud + operasyon maliyeti.
- **Doğru olan:** Accuracy örneği ve maliyet çerçevesi.
- **Düzeltme:** (1) Brief'te pozitif sınıf *gerçek kullanıcı*; fraud alışkanlığının tersi. (2) Precision
  ve PR-AUC sınıf oranına bağlı; test oranı yapay olduğundan production'a taşınmaz. TPR/FPR taşınır.
- **Toparlanmış:** `wiki/01-dogrulama-metrikleri.md`, "Mülakatta nasıl anlatılır".

### S4. Protokolü tek bir kullanıcı üzerinden anlat.

- **İlk cevabın (2026-12-02):** Emin değilim.
- **Toparlanmış:** "s004'ü değerlendirirken şablonu oturum 1-4'ten kuruyorum; k=10'da yalnızca oturum
  1'in ilk 10 denemesinden. Test, s004'ün oturum 5-8'deki 200 denemesi (etiket 1) ve diğer 16 eval
  kişisinin oturum 5-8'de her oturumdan ilk 10 denemesi, toplam 640 (etiket 0). Kişi başı 840 satır;
  17 kişi ve iki enrolment boyutuyla 28.560. Dev kişileri skor dosyasında hiç yok; paylaşılan her şey
  onlardan öğreniliyor."
- **Tuzak:** k=10'da s004'ün geri kalan oturum 1-4 denemeleri hiç kullanılmaz.
- **Karıştırılan nokta (2026-12-02):** "s008, k=200, şablon hangi denemeler?" sorusuna test setiyle
  cevap verildi. Ayrım: şablon *geçmiş* (oturum 1-4, kayıt anı), test *gelecek* (oturum 5-8, sonraki
  girişler). k yalnızca şablonun boyutunu değiştirir; test iki k'da da aynıdır.

### S5. Normalizasyon kohortu olarak diğer 16 eval kişisini neden kullanamayız?

- **İlk cevabın:** Emin değilim.
- **Toparlanmış:** "Kohort, şablonun 'tipik bir yabancıya' verdiği skoru ölçmek için. Diğer eval
  kişileri testteki sahtecilerin kendisi; onlarla normalize edersem ölçeği beni sınavda deneyecek
  kişilere göre ayarlamış olurum. Brief de açıkça yasaklıyor. Kohort dev kişilerinden gelir; dev-CV'de
  yalnızca eğitim yarısından." Ayrıntı: `wiki/03-skor-normalizasyonu.md`.

## Gün 1 — Ölçüm aleti (Bölüm B)

İlk cevaplar anlat-geri oturumunda doldurulacak (Gün 1 kapısının açık işi).

### S6. Eval kişilerine erken bakmadığını nasıl kanıtlarsın?

- **İlk cevabın:** _henüz sorulmadı._
- **Toparlanmış:** "Kural kodda: yükleyici varsayılan olarak yalnızca 34 dev kişisini döndürüyor; eval
  kişileri ancak dondurma kaydı `pre-eval-freeze` etiketli commit'te varsa açılıyor (Karar 004). CV
  bölmesi okunurken tam olarak dev kişilerini kapsadığı denetleniyor. Bağımsız bir denetçi yalnızca kodu
  görerek eval'den sayı üreten bir yol aramadı-buldu değil, bulamadı; bulduğu üç zayıflığı kapattım. Git
  geçmişinde dondurma kaydı eval sayılarından önce görünüyor."
- **Tuzak:** Şema kontrolü eval satırlarına da bakıyor (satır sayısı, eksik değer). Hiçbir istatistik
  üretmiyor; bunu saklamadan söyle.

### S7. Baseline'ın doğru yazıldığını nereden biliyorsun?

- **İlk cevabın:** _henüz sorulmadı._
- **Toparlanmış:** "Yazarların kendi protokolünü ve R betiğini Python'a taşıyıp 34 dev kişisinde koştum:
  scaled Manhattan 0,091, yayınlanan 0,096; dört dedektörün sıralaması yayınlananla aynı. Sonucu görmeden
  önce [0,06; 0,13] bandını yazmıştım (P1)."
- **Tuzak:** Neden 0,096'nın tam aynısı değil? 51 değil 34 kişi, sahte havuzu 50 değil 33; fark 0,4
  standart hata.

### S8. "Bu model 0,006 AUC daha iyi." Gerçek mi?

- **İlk cevabın:** _henüz sorulmadı._
- **Toparlanmış:** "Kararım hayır, sonuçsuz. İki eşit modeli karşılaştıran bir A/A testiyle şansla
  görülen farkı ölçtüm: k ortalamasında pooled AUC farkının sd'si 0,003. Kuralı model yokken yazdım:
  fark > 0,008 ve 10 fold'un en az 8'inde pozitif (Karar 002)."
- **Tuzak:** "10 fold'un 10'unda kazandı" tek başına yetmez: fold'lar aynı 34 kişiyi paylaşıyor; A/A'da
  eşit iki model FPR@TPR95'te 10/10 aynı yönde ayrıştı. Ayrıntı: `wiki/05-gurultu-tabani.md`.

### S9. Bootstrap'te neden satırları değil kişileri yeniden örnekledin?

- **İlk cevabın:** _henüz sorulmadı._
- **Toparlanmış:** "Bir kişinin 840 satırı aynı şablonu ve aynı yazanı paylaşıyor, bağımsız değil.
  Bizim verimizde satır bazlı aralık kişi bloklu olandan 7,7 kat dar çıktı; yanlış güven verirdi."

### S10. Önceden yazdığın bir tahmin tutmadı mı?

- **İlk cevabın:** _henüz sorulmadı._
- **Toparlanmış:** "P5: pooled AUC'nin kişi bazlı ortalamadan düşük olacağını tahmin ettim; k=10'da tuttu,
  k=200'de tutmadı. Ama eşik gerektiren metriklerde pooled açıkça kötü (FNR@TNR99 0,71'e 0,48). Öğrendiğim:
  tek global eşiğin bedeli AUC'de değil çalışma noktalarında görünüyor. Bu yüzden Karar 002'de EER ve
  FNR@TNR99'u korkuluk yaptım."
