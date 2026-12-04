# 10 — Encoder mimarisi ve metrik kaybı: literatür

Kaynaklar 2026-12-03'te açılıp doğrulandı (PDF metninden alıntı).

## Keystroke encoder'ları

| Çalışma | Mimari | Kayıp | Not |
| --- | --- | --- | --- |
| TypeNet (arXiv 2101.05570) | 2 LSTM × 128, aralarında batch norm + dropout 0,5; çıktı 128 boyut; ~200k parametre | Triplet (margin 1,5) | Triplet 1,2% EER > contrastive 3,9% > softmax 6,0%. 2 katman/128 birimden ötesi "marginal". Dizi uzunluğu M ≥ 30 denendi, M = 10 yok. 68.000 eğitim kişisi |
| TypeFormer (arXiv 2212.13075) | LSTM + dikkat + Block-Recurrent Transformer | Triplet | Ağır. KVC protokolünde masaüstünde TypeNet'e kaybetti (6,76% vs 12,95%; arXiv 2311.06000) |
| KVC özeti (arXiv 2401.16559) | — | Metrik kayıpları (triplet, contrastive) çapraz entropiden iyi; ilk iki takım daha gelişmiş kayıp (SetMargin, ArcFace) | Tuş kodu küçük bir öğrenilmiş gömmeyle |
| Type2Branch (arXiv 2405.01088) | Çift yönlü GRU + 1D evrişim, 64 boyut | Set2set | Küçültülmüş ablation (1.000 eğitim kişisi, tek koşu): tuş gömmesi çıkınca +%0,9; yalnızca-evrişim +%20,4; tek yönlü GRU +%25,1; triplet set2set'ten %30 kötü |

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
  ablation'ı (tek koşu, CI yok).
- Kayıp: önce klasik (triplet/contrastive ya da prototip), küçük margin. Daha gelişmiş kayıp ancak sonra.
- Tuş kimliği: CMU'da her denemede aynı 10 tuş, dış veride serbest metin. Kanıt karışık (+%0,9 ile 6,76→8,97%).

## Batch biçimi: P kişi × K pencere (2026-12-04, D3 öncesi)

Kaynaklar arXiv HTML metinlerinden okundu; alıntılar kısaltılmadan, yerleriyle.

| Kaynak | P (kişi/sınıf) | K (örnek/kişi) | Ne diyor |
| --- | --- | --- | --- |
| Snell vd. 2017, Prototypical (1703.05175) | Omniglot 60, miniImageNet 20-30 | shot = test shot, + 15 sorgu | §2.6: "it can be extremely beneficial to train with a higher N_c, or “way”, than will be used at test-time"; "it is usually best to train and test with the same “shot” number" |
| Hermans vd. 2017, re-id (1703.07737) | 18 / 32 | 4 | §3.3: "P=18 persons with K=4 images each" (72), "P=32 persons with K=4" (128); §3.5: kişiler "uniformly without replacement". Değerlerin gerekçesi GPU belleği; başka değer denenmemiş |
| Musgrave vd. 2020 (2003.08505) | 8 | 4 | §3.1: "We set C=8 and M=4 for embedding losses"; batch 256 ile 32 "roughly the same" (FastAP hariç) |
| Wan vd. 2018, GE2E (1710.10467) | 64 | 10 | §3: "N=64 speakers and M=10 utterances"; kendi örneğini merkezden çıkarmak "makes training stable and helps avoid trivial solutions" |
| Chung vd. 2020, konuşmacı (2003.11982) | belirtilmemiş | 2-5 denendi | Tablo 2 (Fast ResNet-34, EER %): prototip M=2 2,32; M=3 2,39; M=4 2,89; M=5 3,21. §3.4: "perform best when the value of M matches the test scenario"; büyük batch metrik kayıplarda yardım ediyor ("harder negatives") |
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

**Literatürün cevaplamadığı soru (bizim hipotezimiz için aday).** "Shot'u eşle" kuralı neyi eşliyor:
kayıt sayısını mı, skorlayıcının karşılaştırma biçimini mi? Karar 008'in birincil skorlayıcısı test denemesini
kayıt örneklerinin **her birine** ayrı ayrı ölçüp ortalıyor; yani 10 kayıt da olsa 200 de olsa her karşılaştırma
1'e 1. Merkez skorlayıcısı (tanı panelinde) ise 10 ya da 200 örneğin ortalamasına bakıyor. Eşlenen şey
karşılaştırma biçimiyse, birincil skorlayıcı K = 2 ile, merkez skorlayıcısı büyük K ile daha iyi olmalı.
Bu, K ile skorlayıcı arasında bir etkileşim öngörür ve her koşuda iki skorlayıcı zaten hesaplandığı için ucuz
test edilir.
