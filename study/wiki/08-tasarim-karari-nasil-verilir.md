# 08 — Bir tasarım kararı nasıl verilir: beş soru

Faz 2'nin açık kararları için kullanıcıyla birlikte kuruldu (2026-12-03). Her seçenek sırayla bu beş sorudan geçer.

1. **Amaç ne?** Encoder'ın tek işi: hiç görülmemiş CMU kişilerinde aynı kişinin denemelerini yakın, farklı
   kişilerinkini uzak koymak. Seçim buna hizmet ediyor mu?
2. **Hangi bilgiyi koruyor, hangisini atıyor?** Kişiyi ayırt eden bilgi (ritim, hold, flight) kalmalı. Kaynağı
   ya da cihazı ele veren bilgi (saat ızgarası, Enter) gitmeli: buna **kısayol** denir. Kısayolu öğrenen model
   eğitimde iyi görünür, CMU'da işe yaramaz.
3. **Ölçümü bozuyor mu?** Basamaklar arasında hâlâ tek şey mi değişiyor? Val kişileri eval kişisi gibi korunuyor mu?
4. **Yanlışsa geri dönmek pahalı mı?** Ucuzsa en basit savunulabilir seçeneği al, gerekirse deneyle sına.
   Pahalıysa şimdi düşün.
5. **Mülakatta tek cümleyle savunabilir misin?** Savunamıyorsan fazla karmaşık.

Ek kural (kullanıcının sorusundan, karar 7): "neden yalnızca bu seçenekler?" sorusu sorulur. Seçenek listesi
literatürden çıkarılır, ezberden değil (örnek: `07-embedding-nasil-olculur.md`).

Sıra: önce ölçüm, sonra bilgi, en son eğitim.
