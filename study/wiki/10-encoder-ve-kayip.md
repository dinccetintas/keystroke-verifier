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
