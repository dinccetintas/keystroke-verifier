# 09 — Eksik zamanlama: encoder'a nasıl gösterilir, nasıl eğitilir

## Nedir

Bir zamanlama NaN olabilir: parser maskeledi (Karar 006) ya da dayanıklılık testinde kasıtlı düşürüldü.
Sinir ağı NaN okuyamaz; iki soru var: (1) yerine ne yazılır ve ağa "bu eksik" denir mi, (2) ağ eğitimde
eksikliği görür mü.

## Bizim veri (ölçüldü, 2026-12-03)

Pencere içinde eksik hold: Aalto %0,06, CA-159 %0,01, CMU %0. Dayanıklılık testinde ise %50'ye kadar.
Yani hiçbir şey yapmazsak encoder eksikliği eğitimde neredeyse hiç görmez: bu bir **dağılım kayması**.

## Literatür (kaynaktan doğrulandı)

| Bulgu | Kaynak |
| --- | --- |
| LSTM'de en iyi: sıfırla doldur + eksiklik göstergesi; "adding the missing data indicators improves performance in all metrics" | Lipton, Kale, Wetzel, MLHC 2016, arXiv 1606.04130 |
| Göstergeyle beslemek RF dışında tüm modelleri iyileştiriyor (GRU-mean 0,819 → GRU-simple 0,838 AUC); ama eksiklik etiketle ilişkisizse gösterge "irrelevant information" olabilir | Che ve ark., GRU-D, Sci Rep 2018, arXiv 1606.01865 |
| Sabitle doldurmak, eksiklik bilgisizse ve **eğitimde de varsa** tutarlı | Josse ve ark., arXiv 1902.06931 |
| Ortalamayla doldurmak varyansı küçültür, ilişkileri bozar | van Buuren, FIMD §1.3.3 |
| Eğitimde girdi kanalı düşürmek test anında eksik kanala dayanıklılık verir (tüm kanal, tek değer değil) | ModDrop arXiv 1501.00102; Sensor Dropout arXiv 1705.10422 |
| Öğrenilmiş maske belirteci; eğitimde gözlenen değerleri yeniden maskeleme | ReMasker, arXiv 2309.13793 |

Bulunamayan: keystroke'ta düşürülen zamanlamalara dayanıklılığı inceleyen bir çalışma; tek tek değer
düşürmenin test dayanıklılığını artırdığını gösteren doğrudan kanıt.

## Akıl yürütme

- Standardize edilmiş veride 0 = ortalama zamanlama, çok sık görülen gerçek bir değer. Gösterge yoksa
  "doldurulmuş" ile "tam ortalama yazılmış" ayırt edilemez. Gösterge bunu ayırır; maliyeti 19 ek bit.
- Josse'nin koşulu ("eğitimde de var") bizde sağlanmıyor; eğitimde rastgele maskeleme bu koşulu kurar.
- Kanıt dolaylı olduğu için iki bileşen de bir testle sınanır, ve testi geçemeyen bileşen çıkar (basit olan kalır).
