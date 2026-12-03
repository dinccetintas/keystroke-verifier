# Günlük

Her çalışma oturumu için bir kayıt. Aktif saatleri sen yazarsın; raporda toplamı
olduğu gibi veriyoruz.

## 2026-12-02 — Planlama

- **Yapılan:** Brief okundu, ortam yoklandı (CMU ve Aalto bu makineden iniyor),
  plan yazıldı, bağımsız bir gözden geçirici ve mülakatçı bakışıyla iki kez
  eleştirilip düzeltildi, repo iskeleti kuruldu.
- **Alınan kararlar:** 7 gün hedef; önce ince uçtan uca hat, sonra derinleşme;
  çekirdek ve uzantı ayrımı; eval kilitli kasa; açıklanabilirlik arama kısıtı değil.
- **Öğrenilen:** 17-34 kişiyle "anlamlı fark yoksa basit olanı seç" kuralı neredeyse
  her zaman basit modeli seçer; bu yüzden seçim ölçütü ve gürültü tabanı model
  karşılaştırmasından önce sabitlenmeli.
- **Sıradaki:** Karar 001 (protokol, fold şeması, birincil metrik) ve yürüyen iskelet.
- **Aktif süre:** _doldur_

## 2026-12-02 — Gün 1, Bölüm A (protokol)

- **Yapılan:** Brief'in protokolü CMU sayfasıyla doğrulandı (MD5, 17 eval ID'si, Killourhy & Maxion
  protokolü ve yayınlanan sonuçlar). Dört wiki sayfası (sözlük, metrikler, sızıntı, normalizasyon),
  soru bankası S1-S5, Karar 001.
- **Alınan kararlar:** Dev-CV = tekrarlı 17/17 iki yarı × 5; dış veri yalnızca eğitim tarafında, sınav
  CMU'da; P1-P5 önceden yazıldı; birincil metrik gürültü ölçülünce (Karar 002). Veri seti taraması
  Gün 2'ye bırakıldı.
- **Öğrenilen:** Pozitif sınıf gerçek kullanıcı; precision/PR-AUC test setinin yapay oranına bağlı olduğu
  için production'a taşınmaz. Şablon geçmiş (oturum 1-4), test gelecek (oturum 5-8); k yalnızca şablonun
  boyutunu değiştirir. Birini-dışarıda-bırak CV bu protokolde geçersiz (sızıntısız sahteci kalmıyor).
  Z-norm kişi bazlı AUC'yi değiştirmez, yalnızca pooled'ı.
- **Sıradaki:** Bölüm B, yeni oturumda.
- **Aktif süre:** _doldur_

## 2026-12-03 — Gün 1 kapısı: bağımsız denetim

- **Denetçi:** alt-ajan; yalnızca kod, brief, CLAUDE.md ve Karar 001 (bölüm 1-2) ile Karar 003'ün kararını
  gördü; sonuç dosyalarını okumadı. Kendi koşusu: 74 test, lint temiz; `evaluate.py` brief'le bayt bayt
  aynı (1791 bayt); veri MD5'i doğru; CV bölmesinde eval ID'si yok; dondurma kaydı hiç oluşmamış.
- **Hüküm:** eval sızıntısı OK, protokol sadakati OK, dev-CV kuralları OK. İhlal yok; üç risk:
  - R1 kilit yalnızca dosya varlığına bakıyordu (kural: commit + `pre-eval-freeze` etiketi) → **Karar 004**,
    `freeze_is_committed` (git varsa etiket + kayıt etikette + değişmemiş; git yoksa dosya yeterli).
  - R2 bootstrap birleştirilmiş fold'ları kabul ediyordu → `check_one_group` (17 kişi × 840 satır).
  - R3 yollar çalışma dizinine bağlıydı → `keystroke/paths.py`, `REPO_ROOT`.
  - Küçük: `cmu.py` açıklaması "zamanlamalara dokunmaz" diyordu, eksik değer kontrolü dokunuyor (düzeltildi;
    kullanıcıya da aynı yanlışı söylemiştim, düzelttim). `load_halves` 17/17 boyutunu denetlemiyordu (eklendi).
- **Denetçinin kontrol edemedikleri:** eval skorlama yolu, dondurma kaydı, embedding ve iki-sınıflı kod
  (kohort/arka plan kuralları) henüz yok → Gün 3 sonrası denetimde.
- **Kural (Karar 004):** scriptler `freeze_record`/`repo_root` parametrelerini hiç geçmez; CSV'yi yükleyici
  dışında kimse okumaz. Her kapı denetiminde grep ile kontrol edilir.
