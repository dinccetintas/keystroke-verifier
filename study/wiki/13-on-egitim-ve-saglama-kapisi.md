# 13 — Ön-eğitim, ince ayar ve sağlama kapısı (A1, D6)

Kararlar: 007 (protokol), 011 (ayrıntılar, kullanıcının yetki devriyle). Kod: `models/pretrain.py`,
`eval/gate.py`, `scripts/pilot.py`. Not: bu sayfa kodla aynı oturumda, koddan sonra yazıldı (süreç kayması,
journal'da).

## Sade anlatım

- **Ön-eğitim:** GRU önce binlerce Aalto kullanıcısının serbest metin pencereleriyle eğitilir: "aynı kişinin iki
  penceresi yakın, farklı kişilerinki uzak" olsun diye. CMU'yu hiç görmez.
- **İnce ayar:** sonra bu ağırlıklardan başlanıp fold'un 17 CMU kişisiyle, A0'la aynı tarifle eğitilir.
  Yalnızca encoder'ın ağırlıkları taşınır; kayıp başlığı ve optimizasyon durumu sıfırdan başlar. Böylece A1 ile
  A0 arasındaki tek fark "nereden başladık".
- **Neden bir kez:** ön-eğitim CMU'ya dokunmadığı için fold'a bağlı değildir. Seed başına bir kez yapılır, 10 fold
  aynı başlangıcı paylaşır. Bedeli: şanslı bir ön-eğitim seed'i bütün fold'ları birlikte iter; Karar 007'nin
  "her seed eşleşmesinde pozitif" kuralı bunun için var.

## Ölçekleyici neden dış veriden

Ağ girdiyi "ortalamadan kaç standart sapma uzak" diye okur. Ön-eğitimde hangi ölçek kullanıldıysa ince ayarda da o
kullanılmalı; yoksa aynı süre farklı bir sayı olarak gelir. Ön-eğitim fold'dan bağımsız olduğu için ölçek de dış
veriden bir kez hesaplanır. Ölçüldü (pilot duman testi): CMU'nun tuning fold'u eklenseydi istatistikler en çok
%0,38 kayardı.

## Sağlama kapısı ne ölçer, ne ölçmez

- Dış doğrulama kullanıcılarında (eğitimde hiç görülmemiş kişiler) küçük bir doğrulama testi: ilk 10 pencereyle
  kayıt, kaydın değmediği cümle/oturumlardan gerçek denemeler, 16 başka kişiden sahteler.
- **Neden aynı cümle dışarıda:** aynı metni yazan iki pencere, kim yazdığından bağımsız olarak benzer tuşlara sahip.
  Kayıtla aynı cümleden gelen bir gerçek deneme kolay olurdu; kapı ağın metni değil kişiyi tanıdığını görmeli.
- **Neden rastgele ağırlıkla karşılaştırma:** eğitilmemiş GRU bile süreleri bir şekilde geçirir ve kişileri biraz
  ayırır (duman testinde AUC ≈ 0,77). "Eğitim bir şey öğretti mi" sorusu bu tabana karşı sorulur.
- **Ne söylemez:** kapıyı geçmek, ön-eğitimin CMU'da yardım edeceğini söylemez. Yalnızca eğitimin çalıştığını ve
  dış veride kimlik öğrenildiğini söyler. Hakem CMU dev-CV'dir.

## Adım sayısı kuralı (Karar 011)

Kapı AUC'si 5k, 10k, 20k ve 50k adımda ölçülür. Bir sonraki ölçüm 0,01'den az eklediği ilk nokta seçilir. Kapı CMU
görmediği için bu seçim CMU karşılaştırmasına bilgi sızdırmaz; ama dış veriye uyumu ödüllendirir, CMU'ya uyumu değil.
