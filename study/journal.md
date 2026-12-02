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
