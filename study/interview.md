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
  bölmesi okunurken tam olarak dev kişilerini kapsadığı denetleniyor. Yalnızca kodu gören bağımsız bir
  denetçi eval'den sayı üreten bir yol aradı ve bulamadı; bulduğu üç zayıflığı kapattım. Git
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
  görülen farkı ölçtüm: k ortalamasında pooled AUC farkının sd'si 0,0034 (200 çift). Kuralı model yokken
  yazdım: fark > 3 × sd (0,011) ve 10 fold'un en az 8'inde pozitif (Karar 002 ve ek 1)."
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

## Faz 1 — Veri (Part 1)

### S11. Neden Aalto ve CA-159? Hedefe en çok benzeyen KeyRecs'i neden ana veriye almadın?

- **İlk cevabın:** _henüz sorulmadı._
- **Toparlanmış:** "Seçimi beş soruyla yaptım: geçerlilik, hedefe benzerlik, kimlik sayısı, kaynağın
  tekrarlanabilirliği, sınanabilirlik. Aalto çok kimlik veriyor (162 bin uygun kişi), CA-159 ikinci bir ham olay
  biçimi ve kişi başına 5 oturum. KeyRecs CMU'ya en çok benzeyen set, ama ham olay değil, hazır öznitelik veriyor.
  Etiketleri de karışık: `DU` sütunu aslında UD; bunu 25 bin çiftte ölçtüm. Brief Part 1'de ham olaydan
  parse istiyor. KeyRecs'i dışlamadım: kullanılırsa Part 2'de ayrı bir kol olur, yalnızca eğitimde. Hakem her
  durumda CMU dev-CV."
- **Tuzak:** "Aalto web'den, CMU laboratuvar; yanlış veri değil mi?" Hedefe benzerlikle kimlik sayısı arasında
  bir takas var. Hangisinin kazandığına ben karar vermiyorum, CMU dev-CV karar veriyor (H7). Önceden yazdığım
  risk de şu: Aalto belki yalnızca ön-eğitim + ince ayarla işe yarar.

### S12. Flight'ı neden UD olarak tanımladın? Negatif değerler sorun değil mi?

- **Toparlanmış:** "Brief örtüşen tuşları negatif flight olarak tanımlıyor; bunu yalnızca UD ifade edebilir. DD
  her zaman pozitif, örtüşmeyi gizler. DD'yi kaybetmiyorum: DD = önceki hold + UD, ve `t_press` de saklı.
  Örtüşme CMU'da flight'ların %11'i, Aalto'da %22'si. Bu zaten kaynaklar arası bir fark."

### S13. Parser'ın bir kuralının yanlış olduğunu nasıl fark ettin?

- **Toparlanmış:** "Tam parse sırasında her kural kendi sayacını artırıyordu. İki sayı beklenmedik çıktı. Birincisi:
  bir CA-159 oturumu 408 tuşunu kaybetmişti. Bırakılışı hiç kaydedilmemiş bir Meta tuşu, sonraki her tuşu kısayol
  sanmıştı. İkincisi: 771 oturumun 63'ü yarıdan fazla 'shifted' çıkmıştı, çünkü CapsLock'un başlangıç durumu
  bilinmiyor. İkisini önce testle sabitledim, sonra düzelttim ve Karar 006'ya ek olarak yazdım. Model eğitilmeden
  önce oldu. Kaldırılan tuş sayısı 1.286'dan 25'e indi."

### S14. Eşikleri (hold 0,5 s, flight 5 s) nereden aldın? CMU'dan değil mi?

- **Toparlanmış:** "Hayır. CMU dev kişileri dev-CV'de doğrulama kişisi; eşiği onlardan alsaydım doğrulama
  verisiyle ayar yapmış olurdum. 0,5 s ölçülen auto-repeat başlangıcının hemen altında. 5 s dış verinin
  p99,99'unun üstünde. Sabitler kodda duruyor, değişmeleri yeni bir karar kaydı ister. CMU'ya hiç filtre
  uygulanmıyor, çünkü protokol her denemeyi skorluyor."

### S15. Dış veri CMU'dan nasıl farklı ve bu neyi riske atıyor?

- **Toparlanmış:** "Üç fark var. (1) Zaman: CMU 8 güne yayılıyor. CA-159'un 5 oturumu ise çoğu kişide birkaç
  dakika arayla yazılmış; ölçtüm, 632 aralığın 627'si bir saatin altında. Dış veride günden güne değişim yok.
  (2) Saat: CMU ±200 µs, tarayıcı kaynakları tam milisaniye. Aalto kişilerinin %3,3'ü 8 ms ızgarada; model kişiyi
  ritminden değil ızgaradan tanıyabilir. (3) Kaynak ipuçları: Enter her CMU denemesini bitiriyor, dış veride
  neredeyse yok. Bu riskleri data card'lara ve Karar 005'e yazdım. Part 2 bunları test eder."
- **Tuzak:** "CA-159'u çok oturumlu olduğu için seçtin, yanlış mıydı?" Seçimin tek gerekçesi bu değildi: ikinci
  ham biçim ve 155 kimlik de vardı. Ama H8'in iddiası zayıfladı: artık 'farklı günler' değil 'aynı oturuşta
  farklı metinler'i sınıyor. Bunu sonuçla birlikte raporlarım.

### S16. Bağımsız inceleme ne buldu, sen neden kaçırdın?

- **Toparlanmış:** "En önemlisi şuydu: Aalto'da her satır zaten bir tuş vuruşu, ama ben basma ve bırakmayı ayırıp
  tuşa göre yeniden eşliyordum. Aynı tuş iki satırda zamanda örtüşünce bir satırın basmasıyla öbürünün
  bırakması eşleşiyordu; uydurma bir hold çıkıyordu. Sayaçlarda imzası vardı: auto-repeat ve eşsiz bırakma ikisi
  de tam 1.102. Ben bunu açıklayıp geçmiştim, gözden geçiren hata olarak gördü. Bu yüzden inceleyene sonucumu
  değil yalnızca kodu veriyorum. Dokuz bulgunun her birini önce sentetik girdiyle yeniden ürettim, testle
  sabitledim, sonra düzelttim ve karara ek olarak yazdım."
- **Tuzak:** "Silinen tuş oranı %9'a çıktı, bu kadar veriyi atmak doğru mu?" Silinen tuşlar son metinde yok. CMU'da
  silinmiş tuş hiç yok, çünkü hatalı denemeler yeniden yazdırılmış. Bunu dosyanın kendi `typed_text`'iyle
  sınadım.
