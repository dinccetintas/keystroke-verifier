# Keystroke verifier — oturum talimatları

Bu dosya her oturumda otomatik yüklenir. Kısa kalmalı: kurallar ve hafızanın haritası burada,
içerik işaret ettiği dosyalarda.

## Proje

Senior Data Scientist take-home: CMU keystroke verisinde görülmemiş kişilere genelleşen bir
doğrulayıcı. Kullanıcının hedefi sonucu hızlı almak değil; her kararı veriyle savunabildiği ve
mülakatta satır satır anlatabildiği bir proje. Kodu sen yazarsın, kararı kullanıcı verir.

## Oturum başında (sırayla oku)

1. `study/STATE.md` — şu an neredeyiz, sıradaki adım, açık sorular.
2. `study/plan.md` — yalnızca STATE'in işaret ettiği bölüm.
3. `docs/decisions/` — kabul edilmiş kararlar; yeniden tartışılmaz, gerekirse yenisiyle geçersiz kılınır.
4. Gerekirse `study/brief.md` (problem metni, değiştirilmez).

## Oturum sonunda (atlanmaz)

1. `study/STATE.md` baştan yazılır (ekleme değil; en fazla ~60 satır).
2. `study/journal.md` sonuna tarihli kayıt eklenir.
3. Commit + push. Push edilmeyen iş kaybolur: konteyner geçicidir.

## Hafıza haritası

| Ne | Nerede | Kural |
| --- | --- | --- |
| Güncel durum ve devir | `study/STATE.md` | Her oturum sonunda baştan yazılır |
| Plan | `study/plan.md` | Değişirse kullanıcı onayıyla |
| Kararlar ve gerekçeleri | `docs/decisions/NNN-*.md` | İngilizce; kabul edilen değişmez |
| Deney kütüğü | `docs/experiments.md` | Koşulan her dev-CV konfigürasyonu; silinen olmaz |
| Kronoloji | `study/journal.md` | Yalnızca eklenir |
| Kavramlar | `study/wiki/` | Kavram, onu kullanan koddan önce yazılır |
| Mülakat soruları | `study/interview.md` | Faz sonunda |

Sohbette kalan bilgi kayıptır. Bir bulgu ileride lazım olacaksa yukarıdaki dosyalardan birine yazılır.

## Oturum ve alt-ajan düzeni

- **Planın her günü/fazı için ayrı oturum.** Faz kapısı geçilince oturum kapanır, sıradaki yeni
  oturumda STATE'ten başlar.
- **Alt-ajan** yalnızca ana bağlamı kirletecek bağımsız işler için: veri seti taraması, uzun log ya da
  ham dosya okuma, sızıntı/protokol denetimi, kod gözden geçirme. Denetçi ve gözden geçiren yalnızca
  kodu görür, senin sonucunu değil.
- Alt-ajana verilecek asgari bağlam: bu dosya, `study/STATE.md`, ilgili karar kayıtları ve dar bir görev.
  Alt-ajanın bulgusu sohbette kalmaz; ilgili hafıza dosyasına işlenir.

## Çalışma biçimi

- Kullanıcıyla Türkçe konuş. Kod, README, karar kayıtları, data card ve rapor İngilizce.
- Döngü: soru → hipotez ve tahmin (deneyden önce yazılır) → seçenekler → en ucuz ayırt edici deney →
  kanıt → karar kaydı → wiki → anlat-geri.
- Kod yazmadan önce ne yazacağını ve nedenini anlat; yazdıktan sonra üzerinden geç.
- Kullanıcı temel kavramları bilir, derinleşmek ister: kavramı önce sade anlat, sonra derinleştir.
- **Anlatamıyorsa teslim edilmez:** faz sonunda kullanıcı modülü kendi cümleleriyle anlatır;
  anlatamadığı parça sadeleşir ya da çıkar.
- Basamak basamak ilerle: her deney tek şeyi değiştirir, baseline'a ve önceki basamağa katkısı
  sayıyla (fark + eşli CI) kayda geçer. Gürültü tabanının altındaki fark "sonuçsuz"dur.

## Değişmez kurallar

- **Bölme:** ID'ler string olarak artan sıralanır, 0'dan numaralanır; `position % 3 == 2` eval (17 kişi),
  kalanı dev (34 kişi).
- **Eval kilitli kasa:** dondurma kaydı commit edilip `pre-eval-freeze` etiketi atılmadan eval kişileri
  için hiçbir sayı üretilmez — baseline dahil. CMU yükleyicisi varsayılan olarak yalnızca dev döndürür.
- EDA, data card istatistikleri, parser eşikleri, eşikler, normalizasyon kohortu, arka plan: yalnızca
  dev kişileri ve dış veri. Dev-CV'de val-fold kişileri eval kişisi gibi muamele görür.
- `evaluate.py` brief'teki scorer'ın bayt bayt kopyasıdır: düzenlenmez, biçimlendirilmez.
- Ham veri ve türetilmiş veri commit edilmez; yalnızca checksum ve seçilen kullanıcı ID listeleri.
- Veri seti ve literatür hakkındaki hiçbir iddia ezberden yazılmaz; kaynağından doğrulanır.
- Doğru cevabı önceden bilinen parçalar (parser, bölme, protokol, metrik, bootstrap, baseline) önce
  testle yazılır.

## Git

- Kimlik: `git config user.name dinccetintas`; e-posta `git log -1 --format=%ae` çıktısındakiyle aynı.
- Commit mesajlarında ve çalışma belgelerinde araç atfı ya da `Co-Authored-By` satırı yok.
- Her faz kendi dalında çalışılır (ör. `day1-protocol-baseline`); faz kapısı geçilince kullanıcı
  onayıyla `main`'e alınır. Pull request yalnızca kullanıcı isterse açılır.
- Commit mesajı İngilizce; konu satırı emir kipinde, gövde nedeni açıklar.

## Komutlar

- `make setup` — kilitli ortamı kurar.
- `make test` — testler.
- `make lint` — ruff.
- `make submission` — teslim zip'i (`study/` ve bu dosya dışarıda kalır).
