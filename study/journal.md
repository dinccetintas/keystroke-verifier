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

## 2026-12-02 / 03 — Gün 1, Bölüm B (yürüyen iskelet)

- **Yapılan:** B1-B12: indirme (MD5), bölme, yükleyici + kilitli kasa, protokol, scaled Manhattan, dev-CV
  yarıları, skorlama, kişi bloklu bootstrap, `make dev-baseline`, K&M kontrolü, A/A testi, rapor iskeleti.
  B13: bağımsız denetim (yukarıdaki kayıt) ve üç düzeltme. Wiki 04-05, Kararlar 002-004, soru bankası S6-S10.
  Kullanıcı kavram soruları için ayrı bir oturum açtırdı.
- **Alınan kararlar:** MAD tabanı = saat doğruluğu 0,0002 s (003); birincil metrik pooled AUC, gerçek fark
  > 0,008 ve ≥ 8/10 fold, EER ve FNR@TNR99 korkuluk, FPR@TPR95 yalnızca rapor (002); kilit git varken
  commit + etiket ister (004); dev fold skorları git dışında; `typist` → `attempt_subject`.
- **Öğrenilen:** Baseline yayınlanan sonucu yeniden üretiyor (0,091 / 0,096). Tek global eşiğin bedeli AUC'de
  değil çalışma noktalarında görünüyor (P5). Satır bazlı bootstrap 7,7 kat dar; fold'lar bağımsız değil
  (A/A'da 10/10 şans). UD = DD − H tam. Dış veri bootstrap maliyetini değil eğitim maliyetini büyütür.
- **Hatalar:** İki kez lint'i geçmeden commit (zincirde `;`), düzeltme commit'leriyle kapatıldı. Kayda bir
  aritmetik hatası (P1 "0,7 SE", doğrusu 0,4) ve kullanıcıya bir yanlış ("şema kontrolü zamanlamalara
  dokunmaz") — ikisi de düzeltildi.
- **Açık:** Gün 1 kapısının anlat-geri (parça 2-5) ve `main`'e alma adımları kullanıcı kararıyla sonraya.
- **Sıradaki:** Gün 2, veri seti taramasıyla, yeni oturumda.
- **Aktif süre:** _doldur_

## 2026-12-03 — Faz 1 (Veri, brief Part 1): tarama → indirme → parser → data card → kapı

- **Yapılan:** C1-C11.
  - Veri seti taraması (alt-ajan, `docs/dataset_survey.md`).
  - Karar 005: Aalto masaüstü + CA-159; iki bağımsız eleştirmen.
  - Karar 006: temsil ve parser kuralları; iki eleştirmen ve iki ek.
  - Kod: `download.py` (3 kaynak), parser, CMU dönüşümü, Aalto ve CA-159 okuyucuları, seed'li dış bölme.
  - Betikler: `parse_external.py`, `data_card_stats.py`. Make hedefleri: `data-external`, `parse-external`.
  - 3 data card ve README "Data" bölümü. Fazlar brief'in Part'larına göre yeniden düzenlendi.
- **Tahminler:** P6 tuttu (CMU gidiş-dönüş). P7 yalnızca Aalto'da tuttu: negatif flight %22,6; CA-159 %11,4;
  CMU %11,1. P8 tuttu: eşsiz olaylar < %0,01.
- **Tam parse'ın bulduğu kural hataları (Karar 006, ek 1):**
  - Takılı komut tuşu oturumu yutuyordu: 1.286 tuş siliniyordu, düzeltmeden sonra 25.
  - CapsLock sahte `shifted` üretiyordu: 771 oturumun 63'ü yarıdan fazla shifted çıkıyordu.
- **Ölçümle çıkan bulgular:**
  - CA-159 oturumları çoğunlukla aynı oturuşta: 632 aralığın 627'si 1 saatin altında. H8 sınırlandı
    (Karar 005, bulgular).
  - Enter dış kaynaklarda neredeyse yok (Aalto 14, CA-159 1).
  - KeyRecs etiketleri karışık.
- **C11 bağımsız kod incelemesi:** alt-ajan yalnızca kodu, brief'i ve Karar 006'yı gördü; 9 bulgu getirdi.
  Hepsi sentetik girdiyle yeniden üretildi ve test edildi (Karar 006, ek 2).
  1. Aalto satırları yeniden eşleniyordu: uydurma hold oluşuyor ve tuş düşüyordu (1.102 kez). Satır kimliğiyle düzeltildi.
  2. Alan sayısı yanlış satır bölmüyordu. Düzeltildi.
  3. `splitlines` cümle içindeki U+0085'te satırı bölüyordu. Yalnızca `\n`'de bölünüyor.
  4. Maskelenen hold sonraki flight'ı da maskeliyordu. Kod doğru, kararın tablosu eksikti; netleştirildi.
  5. Bırakılışı kaybolan Shift: ölçüldü (2.518'de 14), değiştirilmedi.
  6. Komut tuşu artık kendi bırakılışına kadar etkili. Bırakılış yoksa yalnızca bir sonraki tuşu etkiliyor.
  7. Her Backspace bir tuş siliyor, segment sınırını aşarak. Ctrl+Backspace bir kelime siliyor. Silinen tuş
     oranı Aalto'da %6,0'a, CA-159'da %9,1'e çıktı. Gerekçe: `=` 143 kez basılmış, son metinde hiç yok;
     yeni kural hiçbirini bırakmıyor.
  8. Parse öncesi checksum doğrulanıyor; farklı bir seçim commit'li ID listesinin üzerine yazılamıyor.
  9. Eksik testler eklendi.
  - Sonuç: 186 test, lint temiz. Parse yeniden koşuldu, kartlar güncellendi.
- **Öğrenilen:**
  - Sayaçlar hata dedektörü. İki eşit sayaç (`auto_repeat` = `unpaired_release` = 1.102) bir hatanın imzasıydı;
    ben açıklayıp geçmiştim, gözden geçiren yakaladı.
  - Bir kuralın doğruluğu, kaynağın kendi "son metni" ile sınanabilir (`typed_text`).
- **Hatalar:**
  - data_card_stats yol hataları.
  - Bir kartta "Enter yalnızca CMU'da" iddiası ölçülmeden yazılmıştı; düzeltildi.
  - Aalto 1.102 eşitliğini önce "zararsız" diye kartlara yazmıştım; yanlıştı.
- **Açık:**
  - Anlat-geri: Gün 1 parça 2-5 ve Faz 1 (S11-S16).
  - `main`'e alma; `origin/main` güncel değil.
  - pyarrow onayı.
- **Sıradaki:** Faz 2 (Embedding), yeni oturumda, plan önerisiyle.
- **Aktif süre:** _doldur_

- **Ek (aynı gün):** Kullanıcı onayıyla Faz 1 `main`'e alındı (ab8ad08). "origin/main güncel değil" notu
  yanlıştı: Gün 1 Bölüm B birleştirmesi (dc88e81) zaten `main`'deydi.

## 2026-12-03 / 04 — Faz 2 (Embedding) başlangıcı: protokol ve girdi kararları

- **Yapılan:** Faz 2 planı; Karar 007 (dış veri protokolü, ön-kayıt) + bağımsız eleştiri (12 bulgu; iki engelleyici:
  ayar fold'u seçime sızıyordu, seed tabanı paylaşılan ön-eğitim gürültüsünü görmüyordu). Karar 008'in sekiz
  maddesi kullanıcıyla tek tek verildi. Veri yeni konteynerde yeniden kuruldu, checksum'lar ve kart sayıları tuttu.
- **Deneyler (dev-CV, `docs/experiments.md`):** Enter ablation sonuçsuz (+0,0031, 7/10), tahmin tuttu → Enter
  çıktı. Girdi dönüşümü: log, kırpmaya göre sonuçsuz (−0,0018); k'lar ters yöne çekiyor. Öğrenmesiz kontrol
  satırı baseline'ı geçti (+0,0096, 8/10) ama eşiğe yakın; A/A tekrarı gerekli. Tahminimin bu yarısı tutmadı.
- **Kullanıcıdan öğrenilen:** karar vermek için bir düşünme düzeni istedi → beş soru (wiki 08). "Neden yalnızca iki
  seçenek?" sorusu literatür taramasına götürdü (wiki 07, 09, 10). Terimli anlatımı anlamadı → sade anlatım (wiki 11).
- **Hatalar:** ilk seçenek listeleri dar kaldı (skorlayıcı, saat ızgarası, mimari); "ızgara" iki anlamda kullanıldı;
  kontrol satırının baseline'a katkısını "bedava" diye fazla iddialı sundum (birden çok şey değişiyor).
- **Açık:** plan + 007 onayı; A/A tekrarı; D2'den itibaren kod.
- **Aktif süre:** _doldur_
- **Ek (2026-12-04):** Kullanıcı planı ve Karar 007'yi onayladı (E2 kapıdan sonraya). Kod turu yeni oturumda
  başlar: bağlam çok doldu, devir STATE'ten.

## 2026-12-04 — Faz 2: A/A tekrarı ve D2 (pencereler, batch örnekleyici)

- **Yapılan:**
  - A/A tekrarı. Önce kural ve tahmin Karar 002'ye ek olarak commit'lendi, sonra 200 çift koşuldu.
  - D2: `models/windows.py` ve `models/sampler.py`, testle.
  - Kullanıcının iki kararı Karar 008'e işlendi: kişiler eşit şansla, shift bir bit.
- **Kullanıcı kararları:**
  - Eşik = 3 × yeni sd. 200 çift, bootstrapsız: eşik sayısı için yalnızca nokta farkı gerekiyor, bootstrap 50 kat pahalı.
  - P×K'de kişiler eşit şansla seçilir; shift tuş başına bir bit.
- **Sonuç:**
  - Yayılım 0,0027 → 0,0034, eşik 0,008 → 0,011.
  - Kontrol satırı (+0,0096) artık **sonuçsuz**; çıta baseline. Karar 007, 008, rapor, wiki 05 ve mülakat notu güncellendi.
- **Tahmin:**
  - Yayılım tahmin aralığında çıktı (0,0022-0,0038).
  - Eşik tahminden yüksek geldi (0,009-0,010 demiştim, 0,011).
  - Kontrol satırı eğildiğim tarafa ("sonuçsuz") düştü.
  - Fold korelasyonunun 8/10 oranını belirgin artıracağı tahmini zayıf çıktı: %5,8, bağımsız fold beklentisi %5,5.
- **Öğrenilen:**
  - 5 değerden hesaplanan yayılım kaba bir tahmindi; eşiğe yakın bir karar, ölçümün kendisini sağlamlaştırmayı gerektirdi.
  - Kural katı: 200 A/A çiftinden yalnızca biri 0,0096'ya ulaştı, yine de karar "sonuçsuz". Bu bilinçli bir bedel.
  - D2'de Karar 008'e yazılmış sayılar (742.776 pencere, 538 ızgara kullanıcısı) gerçek veride test olarak işe yaradı.
- **Hatalar:**
  - İlk commit'e araç atıf satırı koydum (CLAUDE.md yasaklıyor); push'tan önce düzelttim.
  - CMU şifresini testte yanlış yazdım (`.tie5ronal`); test yakaladı, doğrusu `.tie5Roanl`.
- **Açık:**
  - EER korkuluğu artık şansın 1,4 katı (yeni karar gerekir).
  - P ve K değerleri D3'ten önce.
- **Sıradaki:** D3, yeni oturumda STATE'ten.
- **Aktif süre:** _doldur_
- **Ek (aynı gün): P ve K.** Literatür (7 kaynak, alıntılı) wiki 10'a. Kullanıcı "literatürü referans al, farklı
  hipotez kur" dedi → H-shot önerildi. Bağımsız eleştirmen 12 bulgu getirdi; engelleyici olan doğrulandı: ana
  skorlayıcı kişi içinde merkez kosinüsle aynı sırayı veriyor, hipotezin dayanağı yanlıştı (Karar 008'deki aynı
  hata düzeltildi). Kullanıcı kararları: hipotez bırakıldı, yalnızca K seçilir; kayıp açısal prototip; tek ayar,
  eşit pencere. Karar 009 revize, kabul bekliyor. **Hata:** skorlayıcının ne yaptığını cebirinden değil adından
  okudum; iki karar kaydına sızdı.
- **Ek (aynı gün): Karar 009 kabul, D3.** Kullanıcı kararları: standardizasyon türe göre (+ öğrenmesiz satır).
  D3 kodu: girdi tensörleri, açısal prototip kaybı, eğitim döngüsü, MAP@R (Musgrave Tablo 3 ile test),
  `run_fold`. Kanarya beklenmedik biçimde 0,44 verdi; hipotez (tekrar sırası) tek deneyle doğrulandı:
  brief protokolünde sahteler yalnızca 1-10. tekrarlardan. Karar 001'e not. Türe göre öğrenmesiz satır −0,0079,
  sonuçsuz; tahmin tuttu. **Hatalar:** lint kapısını `| tail` ile bozdum, bir hata commit'e girdi (düzeltildi);
  kayıp testindeki bir örnek amaçladığını sınamıyordu (düzeltildi); bazı test+kod çiftlerini aynı anda yazdım,
  TDD sırası gevşedi; açısal prototip kavramı wiki'ye koddan sonra yazıldı.
- **Ek (aynı gün): durum soruları ve D5 kaynakları.** Kullanıcı ölçümlerin encoder'la mı yapıldığını sordu:
  hayır, gerçek veride henüz eğitilmiş encoder yok; ölçümler öğrenmesiz satırlar ve A/A. Durumu dosyalardan
  toplarken buldum: STATE'te "sıradaki D5" yazmıştım, plan D4 (E1 doğrusal) diyor; düzeltildi, sıra
  kullanıcıya soruldu. Havuzlama ve öğrenme hızı kaynakları wiki 10'a yazıldı (bir kısmı doğrulanmadı).
- **Ek (aynı gün): D5 kararları.** Kullanıcı: önce D4, sonra D5; havuzlama C (ortalama + sd), ızgara A.
  Kullanıcı sd'nin sızıntı olup olmadığını sordu: değil, yalnızca pencerenin kendi adımlarından hesaplanıyor;
  asıl risk eksik zamanlamalarla kayması (D8'de sınanır). Karar 010 D5 başında yazılacak.

## 2026-12-04 (yeni oturum) — D4 bitti, D5 Karar 010 onayında

- **Başlangıç:** dal 4d01f27'ye ileri alındı; veri kuruldu, üç checksum OK.
- **Kaynaklar (iki bağımsız alt-ajan, PDF'ten):** D4 seçenekleri (Dehak 2011, Hatch 2006, Goldberger 2004,
  Ledoit-Wolf, scikit-learn, Killourhy-Maxion 2009) wiki 12'ye; TypeNet/Type2Branch düzeltmeleri wiki 10'a.
  Önemli: iki keystroke makalesi de dizi indirgemesini yazmıyor; Type2Branch koşu sayısı vermiyor; "+%25,1"
  yanlış satıra göreydi. Sabit metinli keystroke'ta LDA/WCCN kullanan çalışma bulunamadı.
- **Kullanıcı kararı (D4):** WCCN = E1, 19 girdi, LDA (hepsi) ikinci basamak, referans sütun bazlı satır.
  Ben 31 özelliğin rankının 21 olduğunu (DD = H + UD) ve 19 girdide W'nin koşul sayısının 13 olduğunu ölçüp
  getirdim; kullanıcı mesajındaki "31 özellik" bu yüzden 19'a döndü.
- **Sonuç:** WCCN 0,9022; baseline'a +0,0485, öğrenmesiz satıra +0,0389 (10/10, gerçek). LDA − WCCN −0,0036,
  sonuçsuz. P13'ün k=200 yarısı tutmadı — tahminim, havuzlanmış kovaryansın yalnızca az kayıtlı durumda yardım
  edeceğiydi; k=200'de de yardım etti (+0,0175 öğrenmesiz satıra), yani kişinin kendi 200 denemesi bile ortak
  kovaryans yapısını kendisi yakalamıyor (skorlayıcı kişi başına kovaryans tahmin etmiyor). Bağımsız sızıntı
  denetimi temiz.
- **D5 hazırlığı:** GRU modülü (test önce), maliyet ölçümü (metrik yok), Karar 010 taslağı (önerildi).
- **Süreç notları:** testler koddan önce yazıldı ve kırmızı görüldü; lint kapısı borusuz çalıştı ve bir B023
  uyarısı yakaladı. Kayıttaki commit kimliği koşudan önce commit edilen koda işaret ediyor.
- **Açık:** Karar 010'daki iç bölme kuralı, seed sayısı, eşitlik kuralı ve C − B tahmini benim önerim, kullanıcı
  onayı bekliyor.
- **Ek (aynı gün): Karar 010 kabul, etiket kontrolü, ızgara.** Kullanıcı Karar 010'u önerilerimle onayladı ve
  etiket karıştırma kontrolünü istedi. Tahmini koşudan önce yazdım ("etiketler önemli"); **tutmadı**: karışık
  etiketli WCCN kazancın %88'ini koruyor. D4 için yukarıda yazdığım okuma ("ortak kovaryans yapısı") bu kanıtla
  zayıfladı; 008 ve wiki 12'de düzeltildi. Ders: kazancı "öğrenilen şeye" bağlamadan etiket kontrolünü koş.
  İç bölme ızgaradan önce commit edildi; ızgara 500 adım / 0,0003'ü seçti. Seed yayılımı yapılandırmalar arası
  farkla aynı büyüklükte. **Süreç:** seçim kuralının testi ve kodu aynı komutta yazıldı (test önce ama kırmızısı
  görülmedi); lint kapısı iki kez durdurdu, her seferinde düzeltilip yeniden geçti.

## 2026-12-05 — D6 pilot ve D5b (kararlar kullanıcıdan devralındı)

- **Yetki devri:** kullanıcı A1 hattının anlatımından sonra "benim yerime en doğru kararları ver ve ilerle"
  dedi. Dört öneri Karar 011'e yazıldı, durumunda devir açıkça belirtildi, pilottan önce commit edildi.
- **Pilot:** sağlama kapısı test önce (6 test, bilinen uçlar: kimlik embedding'i AUC 1, sabit 0,5). 200 adımlık
  duman testi kütüğe yazmadan çalıştırıldı (bir hatayla 20 dk kaybetmemek için). Kural ön-eğitimi 5.000 adımda
  durdurdu; 50.000'e kadar kapı yalnızca +0,017 artıyor. P18'in "20k" yarısı tutmadı.
- **D5b:** K=4 kaldı, P15 tuttu (sıralama dahil). Asıl öğrenilen: GRU'nun seed gürültüsü (sd ~0,004-0,010)
  deterministik A/A'nın 3 katı; Karar 007'nin A3 − A0 karşılaştırması ~0,03'e varan bir eşikle karşılaşabilir.
  Betimsel: A0 bu ayarla baseline'ın bile altında (0,849); E1 0,902.
- **Süreç notları:** wiki 13 koddan sonra yazıldı (kavram önce kuralı kaydı); seed kuralı ve kapı test önce,
  kırmızı görüldü. D5b pilotla aynı anda koşturulmadı (zaman ölçümünü bozmamak için).
