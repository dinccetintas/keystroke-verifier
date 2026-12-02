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
