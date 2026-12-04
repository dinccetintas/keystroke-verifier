# 12 — Doğrusal embedding (D4, E1): seçenekler ve kaynaklar

Kaynaklar 2026-12-04'te bağımsız bir alt-ajan tarafından açıldı; alıntılar PDF/HTML metninden, yerleriyle.
Dosyalar oturumun geçici alanındaydı; kalıcı olan bu nottur.

## Sade anlatım

Bir denemeyi 19 sayılık bir vektör sayıyoruz (10 basma süresi, 9 geçiş süresi). Öğrenmesiz satır her sütunu
ayrı ayrı ölçekledi ve bu vektörler arasındaki uzaklığa baktı. Ama sütunlar bağımsız değil: biri bir tuşu yavaş
basınca öbürünü de yavaş basar. Aynı kişinin kendi denemeleri arasındaki bu "olağan oynama" bazı yönlerde büyük,
bazılarında küçük. Doğrusal embedding, eğitim kişilerinden bu yapıyı öğrenip uzayı tek bir matrisle yeniden
eğer: önemsiz oynamaların olduğu yönleri küçültür, kişileri ayıran yönleri büyütür. Matris yeni kişilere aynen
uygulanır; bu yüzden "17 kişiden öğrenilen yapı görülmemiş kişilere taşınıyor mu?" sorusunun en ucuz testidir.

## İki kovaryans

- **Kişi içi (within-class) kovaryans W:** her kişinin denemelerinin kendi ortalaması etrafındaki dağılımı,
  kişiler üzerinden ortalanmış. "Aynı kişi, farklı deneme" gürültüsü.
- **Kişiler arası (between-class) kovaryans B:** kişi ortalamalarının genel ortalama etrafındaki dağılımı.
  "Farklı kişi" sinyali.

## Seçenekler

| Seçenek | Ne öğrenir | Ayar | Kaynak |
| --- | --- | --- | --- |
| **WCCN** (kişi içi beyazlatma) | Yalnızca W: x → Bᵀx, BBᵀ = W⁻¹. Kişi içi gürültü her yönde eşit ve ilintisiz olur; boyut aynı kalır | Yok (W iyi koşulluysa) | Hatch vd. 2006; Dehak vd. 2011 |
| **LDA** (Fisher) | W ve B: kişi farkının kişi içi gürültüye oranı en büyük yönler; en çok C − 1 boyut | Boyut sayısı | Dehak vd. 2011; scikit-learn |
| LDA + WCCN | LDA'nın indirdiği uzayda yeniden W beyazlatma | Boyut | Dehak vd. 2011 (en iyi sonuç) |
| PCA beyazlatma | Yalnızca toplam kovaryans; **kimlik etiketi kullanmaz** | (Boyut) | — (kontrol niteliğinde) |
| NCA | Doğrusal matris, yinelemeli eğitim: olasılıksal en-yakın-komşu doğruluğu | Öğrenme hızı, adım, boyut | Goldberger vd. 2004 |
| Küçülme (shrinkage) | W'yi birim matrise doğru çeker; az örnekte W'yi tersinir yapar | Yoğunluk (Ledoit-Wolf'ta veriden) | Ledoit & Wolf; Hatch vd. 2006 |

**Teknik not (koddan, belgeden değil):** scikit-learn'ün `eigen` çözücüsü `linalg.eigh(Sb, Sw)` çözer ve SciPy
belgesine göre vᵀ·Sw·v = I. Yani bu yolla bulunan LDA izdüşümü, indirdiği uzayda kişi içi kovaryansı zaten birim
yapar: **"LDA + WCCN" ile "eigen çözücülü LDA" aynı şeydir.** Ayrıca `eigen` dönüşümü ortalamayı çıkarmaz
(`X @ scalings_`); L2 normalizasyonu orijine göre yapıldığı için biz ortalamayı kendimiz çıkarmalıyız.

## Doğrulanmış alıntılar

- **Dehak vd. 2011**, IEEE TASLP 19(4) (MIT CSAIL PDF). Özet: "The second system directly uses the cosine
  similarity as the final decision score … We found that the best results are obtained when LDA is followed by
  WCCN." §III-D: WCCN "uses the inverse of the within-class covariance to normalize the cosine kernel."
  Denk. 13-14: W = (1/S) Σₛ (1/nₛ) Σᵢ (wᵢˢ − w̄ₛ)(wᵢˢ − w̄ₛ)ᵗ; φ(w) = Bᵗw, W⁻¹ = BBᵗ (Cholesky).
  s.793: LDA ile istenmeyen yönler atılıp WCCN indirgenmiş uzayda; boyut 200 (yalnız LDA'da 250).
  **İnce nokta:** Tablo IV, NIST06 İngilizce: WCCN tek başına EER %1,87, LDA(200)+WCCN %2,05. "En iyi" MinDCF ve
  tüm denemeler için geçerli, her ölçüt için değil.
- **Hatch, Kajarekar, Stolcke 2006**, Interspeech, s.1471-1474. WCCN yönleri "to minimize a particular upper
  bound on error rate" ağırlıklandırır; "R = W⁻¹"; A, W⁻¹'in Cholesky çarpanı. W gürültülüdür: "a certain amount
  of smoothing is usually required … Ŵs ≜ (1 − α)·Ŵ + α·I"; "α is tuned on a set of held-out cross-validation
  data". Eğitim kovaryansı sıfır olan yönlerden kaçmak için WCCN bir PCA alt uzayında yapılmış.
- **Goldberger vd. 2004**, NCA, NeurIPS: "directly maximizes a stochastic variant of the leave-one-out KNN
  score"; "the cost function above is not convex"; boyut "must be set by the user".
- **Ledoit & Wolf** (çalışma kâğıdı, Şubat 2001; JMVA 2004 dizgisi değil): örnek kovaryans ile birim matrisin
  "asymptotically optimal convex linear combination"; ağırlık veriden tutarlı tahmin edilir; sonuç "always
  invertible, even in the case pn > n".
- **scikit-learn 1.9.1** `LinearDiscriminantAnalysis`: n_components "(<= min(n_classes - 1, n_features))";
  "shrinkage works only with 'lsqr' and 'eigen' solvers"; `lsqr` "only works for classification". Yani
  küçülme + dönüşüm yalnızca `eigen` ile.
- **Killourhy & Maxion 2009** (CMU verisinin makalesi), Tablo 2, EER (sd): Manhattan (scaled) 0,096 (0,069);
  Nearest Neighbor (Mahalanobis) 0,100; Mahalanobis 0,110 (0,065); Manhattan 0,153; Euclidean 0,171.
  Mahalanobis'te ortalama ve kovaryans her kişinin kendi 200 eğitim denemesinden (§5.6, §6.1'den çıkarım);
  düzenleme yok.

## Bulunamayan

Sabit metinli keystroke verisinde LDA, WCCN ya da öğrenilmiş doğrusal izdüşüm kullanan bir çalışma bulunamadı
(5 arama, 3 aday açıldı). En yakını serbest metin: Šeděnka vd. (arXiv 1407.4179), 486 kullanıcı, "EER around 5%
when using LDA, and below 7% without LDA". Keystroke'ta WCCN hiç bulunamadı.

## Bizim için okuma

1. **Bizim katkımız olabilecek soru.** Killourhy'de kişi başına kovaryans (Mahalanobis, 200 denemeden) ölçekli
   Manhattan'ı geçemedi. WCCN aynı türden bir matrisi **17 kişiden havuzlayarak** (6.800 deneme) tahmin eder ve
   yeni kişilere taşır. Soru: kişi içi gürültünün şekli kişiler arasında ortak mı? Ortaksa havuzlanmış matris,
   özellikle kişinin kendi verisinin az olduğu k = 10'da yardım etmeli (P13 bununla tutarlı).
2. **Girdi.** CMU'nun 31 özelliğinin rankı 21 (DD = H + UD; dev kişilerinde ölçüldü): W tekil olur, küçülme ya
   da alt uzay şart. 19 girdide (Enter yok, DD yok) bu sorun yok; Karar 008 madde 2 de Enter'ı her encoder
   girdisinden çıkardı.
3. **Ölçek bağımsızlığı.** Küçülme yoksa WCCN ve LDA girdinin sütun ölçeğinden bağımsızdır (sonradan gelen
   uzaklık Mahalanobis uzaklığıdır). Bu yüzden "yalnızca öğrenme değişir" referansı hem sütun bazlı hem tür bazlı
   öğrenmesiz satır olabilir; ikisi de raporlanır.
4. **C − 1 sınırı.** LDA en çok 16 boyut verir (fold'da 17 kişi), iç bölmede 11. Boyut ayarlanırsa ayar iç
   bölmede yapılmalı; ayarlanmazsa kural önceden yazılmalı (ör. "hepsi").
5. **Ölçülen olgu (2026-12-04, fold 0 eğitim yarısı, 17 kişi × 400 = 6.800 deneme, 19 girdi, sütun bazlı
   standardize):** W'nin özdeğerleri 0,137-1,836, koşul sayısı 13,4. W iyi koşullu; küçülme gerekmiyor. Hatch'in
   α ayarı ve Ledoit-Wolf, 31 özellik (tekil W) seçilirse gündeme gelir.

## Sonuç ve düzeltilen okuma (2026-12-04)

WCCN, öğrenmesiz satırı +0,0389 geçti (gerçek). Ama etiketler karıştırılınca da +0,0341 kaldı: kazancın yaklaşık
%88'i kimlik etiketine ihtiyaç duymuyor. Karışık etiketle "kişi içi" kovaryans toplam kovaryansa döner, yani bu
kol PCA beyazlatmasına yakın. Sade dille: kazancı sağlayan şey "insanlar nasıl farklılaşır"ı öğrenmek değil,
19 sütunun birbirini tekrar etmesini (örneğin basma ve geçiş süreleri arasındaki ilinti) uzaklıktan çıkarmak.
Yukarıdaki "Bizim için okuma, madde 1"deki soru ("kişi içi gürültünün şekli ortak mı?") bu kanıtla
cevaplanmadı: etiketin katkısı gürültü tabanının altında. **Ders:** öğrenilmiş bir modelin kazancını
"öğrendiği şeye" bağlamadan önce etiketi bozan kontrolü koş.
