# 10 — Encoder mimarisi ve metrik kaybı: literatür

Kaynaklar 2026-12-03'te açılıp doğrulandı (PDF metninden alıntı).

## Keystroke encoder'ları

| Çalışma | Mimari | Kayıp | Not |
| --- | --- | --- | --- |
| TypeNet (arXiv 2101.05570) | 2 LSTM × 128, aralarında batch norm + dropout 0,5; çıktı 128 boyut; ~200k parametre | Triplet (margin 1,5) | Triplet 1,2% EER > contrastive 3,9% > softmax 6,0%. 2 katman/128 birimden ötesi "marginal". Dizi uzunluğu M ≥ 30 denendi, M = 10 yok. 68.000 eğitim kişisi |
| TypeFormer (arXiv 2212.13075) | LSTM + dikkat + Block-Recurrent Transformer | Triplet | Ağır. KVC protokolünde masaüstünde TypeNet'e kaybetti (6,76% vs 12,95%; arXiv 2311.06000) |
| KVC özeti (arXiv 2401.16559) | — | Metrik kayıpları (triplet, contrastive) çapraz entropiden iyi; ilk iki takım daha gelişmiş kayıp (SetMargin, ArcFace) | Tuş kodu küçük bir öğrenilmiş gömmeyle |
| Type2Branch (arXiv 2405.01088) | Çift yönlü GRU + 1D evrişim, 64 boyut | Set2set | Küçültülmüş ablation (genişlik 512 → 256, 1.000 eğitim + 1.000 değerlendirme kişisi, Tablo VII-VIII; **koşu sayısı, seed, CI verilmemiş**). EER %: taban 6,51; tuş gömmesi yok 6,57 (+%0,9); yalnızca evrişim 7,83 (+%20,4); yalnızca tekrarlayan 6,88 (+%5,7); tek yönlü 8,61 (+%25,1, **yalnızca-tekrarlayan satırına göre**, tabana göre değil); triplet 8,47 (+%30,1) |

## Genel metrik öğrenme

- Musgrave ve ark. (arXiv 2003.08505), adil kurulumda: yeni kayıplar "marginally better than, and sometimes on
  par with, classic methods". Triplet margin için en iyi değer "around 0.1" (L2-normalize embedding). Görüntü
  verisi, keystroke değil.
- Prototip ağları (Snell ve ark., arXiv 1703.05175): sınıfın prototipi destek kümesinin ortalaması; az veride
  "simpler inductive bias"; kare Öklid kosinüsten iyi; eğitimde testten fazla sınıf ("way"), aynı "shot".

## Bulunamayanlar

M ≈ 10 tuşta RNN / CNN / Transformer karşılaştırması; 1.000'den az eğitim kişisiyle öğrenme; model boyutu ya
da CPU maliyeti raporu. Bizim CMU ince ayarımız (17 kişi) literatürde doğrulanmış bir rejim değil.

## Bizim için okuma

- Mimari: küçük, çift yönlü, tekrarlayan (GRU/LSTM), 1-2 katman. Kanıt: TypeNet'in doygunluğu ve Type2Branch
  ablation'ı (koşu sayısı ve CI verilmemiş).
- Kayıp: önce klasik (triplet/contrastive ya da prototip), küçük margin. Daha gelişmiş kayıp ancak sonra.
- Tuş kimliği: CMU'da her denemede aynı 10 tuş, dış veride serbest metin. Kanıt karışık (+%0,9 ile 6,76→8,97%).

## Batch biçimi: P kişi × K pencere (2026-12-04, D3 öncesi)

Kaynaklar arXiv HTML metinlerinden okundu (Hermans: PDF ve ar5iv); alıntılar kısaltılmadan, yerleriyle.

| Kaynak | P (kişi/sınıf) | K (örnek/kişi) | Ne diyor |
| --- | --- | --- | --- |
| Snell vd. 2017, Prototypical (1703.05175) | Omniglot 60, miniImageNet 20-30 | shot = test shot, + 15 sorgu | §2.6: "it can be extremely beneficial to train with a higher N_c, or “way”, than will be used at test-time"; "it is usually best to train and test with the same “shot” number" |
| Hermans vd. 2017, re-id (1703.07737) | 18 / 32 | 4 | §3.3: "P=18 persons with K=4 images each" (72), "P=32 persons with K=4" (128); §3.5: kişiler "uniformly without replacement". GPU belleği batch boyutunun (72) gerekçesi, K=4'ün değil; başka değer denenmemiş |
| Musgrave vd. 2020 (2003.08505) | 8 | 4 | §3.1: "We set C=8 and M=4 for embedding losses" (gerekçe yok); §4.1: batch 256 ile 32 "roughly the same" (FastAP hariç) |
| Wan vd. 2018, GE2E (1710.10467) | 64 | 10 | §3: "N=64 speakers and M=10 utterances"; kendi örneğini merkezden çıkarmak "makes training stable and helps avoid trivial solutions" |
| Chung vd. 2020, konuşmacı (2003.11982) | belirtilmemiş | 2-5 denendi | Tablo 2 (Fast ResNet-34, EER %): prototip M=2 2,32; M=3 2,39; M=4 2,89; M=5 3,21. §3.4: "perform best when the value of M matches the test scenario"; büyük batch metrik kayıplarda yardım ediyor ("harder negatives"). Test skorları 10 × 10 parça benzerliğinin ortalaması |
| Type2Branch 2024, keystroke (2405.01088) | 40 | 15 | §IV-A: N=15 seçilmiş çünkü "no subject has fewer than 15 samples" |
| TypeNet 2021, keystroke (2101.05570) | belirtilmemiş | belirtilmemiş | §IV-D: "512 sequences in each batch", çiftler rastgele |

**Ortak ilke ve çelişki.** Snell ve Chung aynı şeyi söylüyor: eğitimdeki karşılaştırma testtekine benzesin
("shot'u eşle"). Ama Chung'un testi 1 kayda karşı 1 deneme, o yüzden M = 2 kazanıyor; Snell'in testi 1 veya
5 örnekli. Keystroke çalışmaları K'yi verinin izin verdiği en büyük değer olarak seçiyor (15), gerekçe veri.

**Bizim ölçtüğümüz kısıtlar.**
- CA-159: K ≤ 3'te 124 kişinin hepsi kalıyor, K = 4-5'te 122, K ≥ 6'da hiçbiri (kişi başı en çok 5 oturum).
- Aalto: K ≤ 6'da 15.461, K = 11'de 15.454 kişi.
- CMU ince ayar: iç bölmede 12, fold'larda 17 eğitim kişisi; P ≤ 12 sabit tutulabilir.
- CPU (GRU 2×64, 10 adım, ileri+geri): 48 ve 128 pencere ~17 ms/adım, 256 → 26 ms, 640 → 44 ms. 128 pencereye
  kadar batch büyüklüğü bedava; 128'de P × K tek bir takas ekseni olur (2×64, 4×32, 11×12).

**Önerdiğimiz ve geri çektiğimiz hipotez (ders olarak duruyor).** "Shot'u eşle" kuralının kayıt sayısını
değil skorlayıcının karşılaştırma biçimini eşlemesi gerektiğini öne sürdük: ana skorlayıcının her kayda ayrı
ölçtüğünü, yani 1'e 1 karşılaştırdığını sandık. Bağımsız eleştirmen bunun yanlış olduğunu gösterdi.

- **Cebir:** birim vektörlerde, x'in kayıtlara karesel uzaklıklarının ortalaması = 2 − 2 · ‖ē‖ · cos(x, ē);
  ē kayıtların ortalaması. Yani "her kayda uzaklığın ortalaması", aynı kişinin denemelerini merkeze kosinüsle
  **aynı sırada** dizer. Simülasyonda sıra korelasyonu 0,9998-1,0000.
- **Tek fark:** ‖ē‖, kişinin kayıtları ne kadar sıkıysa o kadar büyük. Pooled skorda kayıtları sıkı kişiye
  ölçek avantajı verir; kaba bir skor normalizasyonu gibi.
- **Gerçekten 1'e 1 olan:** en yakın kayda uzaklık (en yakın komşu); simülasyonda 0,76-0,99 korelasyonla
  farklı. Hipotez onunla kurulabilirdi; kullanıcı yalnızca K seçmeyi tercih etti (Karar 009).
- **Ders:** bir skorlayıcının "ne yaptığını" adından değil cebirinden oku. Aynı hata Karar 008'in skorlayıcı
  tablosunda da vardı; düzeltme notu düşüldü.

## D5 öncesi: diziyi tek vektöre indirme ve öğrenme hızı (2026-12-04)

arXiv HTML metinlerinden okundu. Chung ve Okabe tam metin. TypeNet (v3, 2021-09-13) ve Type2Branch (v2,
2025-02-10) satırları 2026-12-04'te PDF'ten doğrulandı (bağımsız alt-ajan, alıntılar sayfa numarasıyla);
önceki [doğrulanmadı] işaretleri kaldırıldı, düzeltmeler kalın.

| Kaynak | Diziden tek vektöre | Optimizasyon |
| --- | --- | --- |
| Okabe vd. 2018 (1803.10963), konuşmacı | §2: "a pooling layer that converts variable-length frame-level features into a fixed-dimensional vector". Ortalama, istatistik (ortalama+sd), dikkatli ortalama, dikkatli istatistik karşılaştırıldı. EER %, SRE12 (Tablo 1): 2,57 / 1,58 / 1,99 / 1,47; VoxCeleb (Tablo 3): 4,70 / 4,19 / 4,52 / 3,85 | Belirtilmemiş |
| Chung vd. 2020 (2003.11982), konuşmacı | §3.2: VGG-M-40'ta "temporal average pooling … mean of the features along the time domain"; Thin ResNet'te self-attentive pooling | §3.3: "Adam optimizer with an initial learning rate of 0.001 decreasing by 5% every 10 epochs"; 500 epoch |
| Snell vd. 2017 (1703.05175) | Dizi değil (CNN) | §3.1: Adam, "initial learning rate of 10−3", her 2000 epizotta yarıya; CUB'da sabit 10−4 |
| TypeNet (2101.05570 v3), keystroke | **İndirgeme belirtilmemiş.** §4.2 s.5: "the output of the model f(x) is an array of size 1 × 128"; "son durum", "havuzlama" ya da "dense" geçmiyor. Girdi tuş başına 5 sayı (4 süre + tuş kodu/255), maskelemeli sıfır dolgu | §4.4 s.7: "learning rate of 0.05, Adam optimizer with β1 = 0.9, β2 = 0.999 and ε = 10−8"; "200 epochs with 150 batches per epoch and 512 sequences in each batch". Takvim, ağırlık azaltma, gradyan kırpma, erken durdurma bulunamadı. Dropout 0,5 + recurrent dropout 0,2; 200.458 parametre |
| Type2Branch (2405.01088 v2), keystroke | **GRU dalının indirgemesi belirtilmemiş** (Şekil 3'te de havuzlama/son durum adımı yok). §III-D s.7: evrişim dalı "utilizes global average pooling"; "the outputs of both branches are concatenated, and the final embedding vector is produced by three dense layers"; son katman aktivasyonsuz + L2 normalizasyon, 64 boyut. GRU: 2 çift yönlü × 512 | §IV-A s.8: Adam, "10−4", "No scheduling is used"; epoch = 20.000 adım (masaüstü); erken durdurma (doğrulama kaybı, sabır 12) → "lasted 18 epochs"; batch K = 40 kişi × N = 15 örnek |

**Bulunamayan:** keystroke'ta "son durum" ile "zaman ortalaması" karşılaştırması. Okabe'nin sıralaması
yüzlerce çerçeveli konuşmada; 10 adımda sd'nin ne kadar bilgi taşıdığı açık soru (bizim hipotez adayımız).

**PDF okumasının bizim için anlamı (2026-12-04).** İki keystroke çalışması da "diziyi tek vektöre nasıl
indirdik" sorusunu cevapsız bırakıyor; yani havuzlama C (ortalama + sd) kararımızın keystroke'tan doğrudan
kanıtı yok, kanıt konuşmacı doğrulamasından (Okabe) geliyor. Öğrenme hızı aralığı geniş: TypeNet 0,05,
Type2Branch 10−4, Chung/Snell 10−3. Izgara A'nın {0,001; 0,0003} değerleri bu aralığın ortasında ve tahmin değil.
Type2Branch'ın uzun eğitimi (18 × 20.000 adım) erken durdurmayla seçilmiş; bizim adım ızgarası onun yerine geçiyor.
