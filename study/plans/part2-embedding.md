# Faz 2 planı — brief Part 2: Embedding

## Context

Faz 0 ölçüm aletini (dev-CV, Karar 002 kuralı), Faz 1 veriyi (eğitimde Aalto 16.000, CA-159 124 kişi; ortak temsil) kurdu.
Faz 2'nin işi: CMU dev kişilerinde eğitilen bir encoder `f(deneme) → R^d`, ve brief'in üç sorusuna sayıyla cevap:
**az kimlik** (ne yardım etti, ne etmedi, nasıl biliyoruz), **dayanıklılık** (eksik/gürültülü zamanlama),
**sızıntısız model seçimi**. Çıta: baseline, dev-CV pooled AUC **0,854** (k ortalaması). Eval kişileri kilitli.

Derinlik kuralı: önce brief'in istediği en küçük savunulabilir sürüm (aşağıdaki çekirdek); kapıdan sonra ek
iş ancak bir karara cevap veriyorsa.

## Kapı

1. Dış veri sorusu cevaplı (olumlu ya da olumsuz), Karar 007 protokolüyle.
2. Katkı defterinde her basamak: baseline'a ve önceki basamağa fark + kat sayısı + eşli CI.
3. Dayanıklılık deneyi dev'de tasarlanmış ve koşulmuş (eval'de Faz 4'te bir kez).
4. Gerçek/sahte mesafe figürü (val-fold dev kişileri).
5. Bağımsız kod gözden geçirme + sızıntı denetimi; anlat-geri soruları `study/interview.md`'de.

## Kullanıcı kapıları

1. Bu plan + **Karar 007** (ön-kayıtlı dış veri protokolü). ✅ Onaylandı (2026-12-04); E2 kapıdan sonraya.
2. Faz 2 açık kararları (aşağıda). ✅ Karar 008, hepsi verildi (2026-12-04).
3. Yeni bağımlılık: `torch` (CPU). ✅ Eklendi (2.15).
4. Seed tabanı ölçülünce Karar 002'ye ek (eşik). Dış veri kollarından önce.

## Basamaklar (her biri tek şeyi değiştirir)

| Basamak | Encoder | Değişen tek şey | Neden var |
| --- | --- | --- | --- |
| E0 | Ham 31 özellik (baseline) | — | Çıta, 0,854 |
| E1 | Doğrusal (LDA/whitening, 31 özellik) | Öğrenilmiş doğrusal izdüşüm | En ucuz öğrenilmiş embedding; dış verisiz |
| E3-A0 | Küçük dizi encoder, yalnızca CMU | Girdi dizi oluyor + doğrusal olmayan model | Dış veriyi okuyabilen tek biçim |
| E3-A3 | Aynı, Aalto + CA-159 ön-eğitim | Yalnızca dış veri | Brief'in "with/without" sorusu |

Not: E1 → E3-A0 iki şeyi birden değiştirir (girdi biçimi ve model). Bu dürüstçe yazılır. Arayı kapatan E2
(31 özellikte küçük MLP) kapıdan sonraya, yalnızca fark açıklanamazsa.

## Adımlar

| # | Çıktı | Ne yapar | Testin / kanıtın sabitlediği |
| --- | --- | --- | --- |
| D0 | `docs/decisions/007-*.md` | Dış veri protokolü, sonuçtan önce; bağımsız eleştiri | Kullanıcı onayı, commit, sonra koşu |
| D1 | `study/wiki/07-embedding-ve-metrik-ogrenme.md` | Kavram koddan önce: embedding, metrik kaybı, ön-eğitim/ince ayar, zero-shot | Anlat-geri: "17 kimlikle neden ezber riski var?" |
| D2 | `src/keystroke/models/inputs.py` | Pencere, girdi dönüşümü, NaN maskesi, saat dither'ı, Enter seçeneği | TDD: şekil, maske, dither ızgarayı siler, CMU denemesi tek pencere |
| D3 | `src/keystroke/eval/encoder_cv.py` | Encoder'dan bağımsız dev-CV hattı: fold train'de eğit, val'i göm, sabit doğrulayıcıyla skorla | Sızıntı assert'i (val kişisi eğitimde yok), aynı seed aynı skor, karışık-etiket kanaryası |
| D4 | E1 doğrusal | İlk öğrenilmiş basamak | Katkı satırı (baseline'a fark) |
| D5 | E3 encoder + A0 | Maliyet ölçümü, ayar fold'unda ızgara, 5 seed → seed tabanı | Karar 002 eki; kimlik eğrisi 8/12/17 (Karar 001'in vaadi) |
| D5b | K deneyi (Karar 009) | A0, K ∈ {2, 4, 11}, P = 12, 10 fold; tek ayar (K=4), adımlar 4/K ile ölçekli; D6 pilotundan sonra | K seçimi (varsayılan 4); koşular yeniden kullanılmaz |
| D6 | Pilot | A0 ve A1, ayar fold'u, 1 seed: süre ve sağlama kapısı | CMU metriği hesaplanmaz; yalnızca hesap planı |
| D7 | Karar 007 koşuları | Sağlama kapısı → A0 (5 seed) → A3 (3 seed); koşullu: karışık etiket → A1, A2 → doz → kısayol | Her koşu `docs/experiments.md`'ye |
| D8 | Dayanıklılık (dev) | Val-fold test denemelerinde zamanlamaların %0-50'si düşürülür/bozulur; baseline ve en iyi encoder | Eğri; maske yolu Karar 006'daki NaN ile aynı |
| D9 | Mesafe figürü | Val-fold kişilerinde gerçek/sahte mesafe dağılımı, baseline vs encoder | `docs/report/` figürü |
| D10 | Kapı | Bağımsız kod gözden geçiren + sızıntı denetçisi (yalnızca kod); karar kayıtları; rapor paragrafı | Bulgular journal'a, düzeltmeler commit'li |

## Faz 2'nin açık kararları (kullanıcı verir; D2'den önce)

1. Pencere ve girdi dönüşümü
2. NaN maskesinin okunması
3. Enter
4. Saat ızgarası
5. Tek kaynaklı batch
6. Aalto kişi sayısı
7. Faz 2'nin sabit doğrulayıcısı
8. Encoder ve kayıp

Sorular ve seçenekler sohbette; verilen cevaplar Karar 008'e (girdi hattı ve encoder) yazılır.

## Hesap bütçesi

4 çekirdek, GPU yok. Karar 007 koşularının hepsi en fazla 6 saat duvar saati. Ön-eğitim fold'dan bağımsızdır
(CMU görmez): kol × seed başına bir kez, ince ayar fold başına. D5'te tek koşunun süresi ölçülür; toplam tahmin
6 saati aşarsa Aalto kişi sayısı ya da adım sayısı düşer (kullanıcıya sorulur).

## Önceden yazılan tahminler

Karar 007'de P9-P12. Ek:

- P13: E1 (doğrusal) baseline'ı k=10'da geçer, k=200'de geçemez (sonuçsuz).
- P14: E3-A0, 17 kimlikle, E1'i geçemez (plan H1).
- P15: Karar 009 (K seçimi). D5b kullanıcının seçimiyle eklendi (2026-12-04).
