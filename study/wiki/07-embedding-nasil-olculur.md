# 07 — Bir embedding nasıl ölçülür: skorlayıcı ve kalite ölçüsü

## Nedir

Encoder bir denemeyi vektöre çevirir. "Encoder iyi mi?" sorusunun iki ayrı parçası var:

1. **Skorlayıcı:** kişinin enrolment embedding'lerinden ve yeni bir embedding'den tek bir skor üreten kural.
2. **Kalite ölçüsü:** bu skorların ya da embedding uzayının ne kadar iyi olduğunu söyleyen sayı.

Bizde kalite ölçüsü sabit: dev-CV pooled AUC (Karar 002), çünkü brief bunu ölçüyor. Skorlayıcı ise bir seçim.

## Literatürde skorlayıcılar (kaynaktan doğrulandı, 2026-12-03)

| Aile | Kim kullanıyor | Not |
| --- | --- | --- |
| Enrolment örneklerine **ortalama Öklid** uzaklığı | TypeNet (arXiv 2101.05570): "averaging the Euclidean distances between each gallery embedding … and the query"; KVC kazananı LSIA (L2-normalize embedding); Type2Branch (arXiv 2405.01088) | Keystroke'ta standart. Merkez değil, her örneğe uzaklığın ortalaması |
| Merkeze **kosinüs** + **S-norm** | ECAPA-TDNN (arXiv 2005.07143): "cosine distance between embeddings … normalized using adaptive s-norm" | Konuşmacı doğrulamada standart. S-norm bir sahteci kohortu ister → Faz 3 |
| **PLDA / öğrenilmiş skorlayıcı** | Konuşmacı: Wang ve ark. 2022 (arXiv 2204.03965) kısıtlı PLDA kosinüsü geçiyor; Peng ve ark. 2022 güçlü embedding'lerde PLDA'nın üstünlüğü kayboluyor. KVC takımı YYama: embedding üstünde çift sınıflandırıcı, EER 5,65 vs 13,07 (Öklid) | Eğitilmesi gerekir → Faz 3 |
| **Klasik anomali dedektörleri** | CMU benchmark: 14 dedektör (Öklid, Manhattan, scaled Manhattan, Mahalanobis, k-NN, tek-sınıf SVM…); scaled Manhattan EER 0,0962 ile birinci | El yapımı özelliklerde, öğrenilmiş embedding'de değil |

Bulunamayan: aynı keystroke embedding'inde Öklid ile kosinüsü karşılaştıran kontrollü bir çalışma.

İlişki: L2-normalize vektörlerde Öklid² = 2 − 2·kosinüs. Yani "ortalama Öklid" ile "merkeze kosinüs" arasındaki
asıl fark ölçü değil, **merkez mi, örneklerin ortalaması mı** sorusudur.

## Literatürde kalite ölçüleri

- **Doğrulama metrikleri, görülmemiş kişilerde:** EER (global ve kişi başı), AUC, FNMR@FMR. KVC (arXiv
  2401.16559) "global" = herkes için tek eşik, bizim "pooled" ile aynı fikir.
- **Embedding uzayının kendisi:** Musgrave, Belongie, Lim, "A Metric Learning Reality Check" (arXiv 2003.08505)
  **MAP@R** öneriyor: skorlayıcıdan bağımsız, "rewards well clustered embedding spaces", Recall@1'den kararlı.

## Musgrave'nin dersi (bizim Karar 007'yle aynı fikir)

Yöntem farkı sanılan şeyin çoğu kurulum farkıydı: "unfair comparisons caused by changes in network
architecture, embedding size … and optimizers" ve "training … with test set feedback". Adil kurulumda
"most methods perform similarly". Çözüm: mimari ve boyut sabit, sınıf-ayrık doğrulama, tekrarlı koşu + CI.

## Bizim için anlamı

Bir skorlayıcı bir encoder'ı kayırabilir. Bu yüzden tek skorlayıcıyla yetinmek yerine:
**bir birincil skorlayıcı** (karar verir, önceden ilan edilir) + **ucuz bir tanı paneli** (embedding bir kez
hesaplanır, skorlamak saniyeler sürer). Sıralama skorlayıcıya göre değişiyorsa bu bir bulgudur ve Faz 3'e girdi olur.
Eğitim gerektiren skorlayıcılar (S-norm, PLDA, iki-sınıf) kohort ya da arka plan istediği için Faz 3'te.

## MAP@R: kaynaktan doğrulanmış tanım (2026-12-04, D3 öncesi)

Musgrave vd. 2020 (arXiv 2003.08505v3, §3.2, Denklem 3-4):

- **R:** sorguyla aynı sınıftan referans sayısı ("let R be the total number of references that are the same
  class as the query"). Sabit bir komşu sayısı değil; her sorgu için ayrı.
- **Tek sorgu:** MAP@R = (1/R) · Σ_{i=1..R} P(i); i. sonuç doğruysa P(i) = i'deki kesinlik, değilse 0.
- **Makalenin örneği (Tablo 3, R = 10):** yalnızca 1. doğru → %10; 1. ve 10. doğru → %12; 1. ve 2. doğru →
  %20; hepsi doğru → %100. Kodun testi bu dört satır.
- **Kaynağın söylemediği, bizim seçimimiz:** sorgu kendi referans kümesinden çıkarılır; referanslar aynı
  doğrulama yarısının diğer denemeleridir. Her deneme bir kez sorgu olur, sonuç sorguların ortalaması.
- **Neden panelde:** skorlayıcıdan bağımsız; "aynı kişinin denemeleri birbirine en yakın mı" sorusunu doğrudan
  ölçer.
