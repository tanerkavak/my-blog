# Velthara: Kırık Taçların Çağı

Game Design Document · Sürüm 0.3 · Top-down Pixel RPG · Tek oyunculu · Godot 4

## 1. Genel Bakış

**Yüksek konsept:** Dünyayı kurtarmak zorunda olmayan bir oyuncu. Çiftçi, tüccar, paralı asker, soylu ya da kendi krallığını kuran biri olabilir. Dünya oyuncudan bağımsız yaşar ve oyuncunun her kararını hatırlar.

**Tür:** Yaşam simülasyonu (orta ağırlık) + gerçek zamanlı aksiyon RPG + yaşayan dünya simülasyonu.

**Referanslar:** Stardew Valley (günlük döngü, çiftlik), Kingdom Come: Deliverance (gerçekçi, acımasız dünya), Mount & Blade (paralı asker ve siyaset), AI Dungeon Master (dinamik anlatı).

**Fark yaratan özellik:** NPC’ler, görevler ve olay anlatımı AI tarafından yazılır, ancak dünya gerçeklerine yalnızca oyun motoru karar verir.

**Platform:** PC (Windows, Linux, macOS). **Oyuncu sayısı:** Tek. **Hedef oturum:** 45–90 dakika.

## 2. Tasarım Sütunları

1. **Oyuncunun bir yeri vardır, kahraman olmak zorunda değildir.** Her meslek ve yol geçerlidir.
2. **Dünya yaşar.** Oyuncu bir ay çiftlikte kalsa bile krallıklar savaşır, tüccarlar iflas eder, NPC’ler taşınır.
3. **Sistemler birbirine bağlıdır.** Savaş ekonomiyi, ekonomi NPC ilişkilerini, ilişkiler görevleri etkiler.
4. **Sonuçlar kalıcıdır.** Ölen NPC geri gelmez, bozulan güven kolay onarılmaz.
5. **AI anlatır, motor karar verir.** Tutarlılık her zaman yaratıcılığın önündedir.

## 3. Ana Oyun Döngüsü

**Dakikalık döngü:** Hareket et, etkileşime gir, savaş ya da üret, ödül al.

**Günlük döngü:** Plan yap (çiftlik, kasaba, orman), uygula, akşam han ve sosyal hayat, gece üretim ve uyku.

**Mevsimlik döngü:** Ürün planla, hasat et, satış stratejisi kur, mevsim olaylarına hazırlan, siyasi gelişmelere tepki ver.

| Saat | Önerilen etkinlik |
| --- | --- |
| 06:00 | Uyanma, günlük hazırlık |
| 07:00 | Çiftlik ve hayvan bakımı |
| 09:00 | Kasaba, ticaret |
| 11:00 | NPC ilişkileri ve görevler |
| 14:00 | Orman keşfi veya zindan |
| 18:00 | Han ve sosyal etkinlikler |
| 21:00 | Eve dönüş, üretim |
| 23:00 | Uyku (yeni güne geçiş) |

**Zaman:** 1 oyun günü = 16 gerçek dakika (ayarlanabilir). 1 mevsim = 28 gün, 1 yıl = 4 mevsim. Saatler zorunlu değildir. Gece dışarıda kalmak soğuk, yorgunluk ve yaratık riski getirir.

## 4. Karakter Sistemi

**Irklar (MVP için 3):** İnsan, Elf, Cüce. Sonraki sürümlerde Ork, Gölgekan, Veyran.

| Irk | Ana avantaj | Ana dezavantaj |
| --- | --- | --- |
| İnsan | Hızlı beceri gelişimi, ticarette iyi fiyat | Belirgin bir fiziksel bonus yok |
| Elf | Çeviklik, yay ve şifacılık bonusu | Düşük dayanıklılık |
| Cüce | Dayanıklılık, madencilik ve demircilik | Yavaş hareket |

**Başlangıç sınıfları (MVP için 3):** Savaşçı, Korucu, Gezgin. Sonra: Düzenbaz, Büyücü, Şifacı. Sınıf yalnızca başlangıç ekipmanı ve beceri eğimi verir, kilit koymaz.

**Temel özellikler:** Güç, Çeviklik, Dayanıklılık, Zekâ, İrade, Karizma (her biri 1–10).

| Özellik | Etkisi |
| --- | --- |
| Güç | Silah hasarı, taşıma kapasitesi |
| Çeviklik | Hareket hızı, kaçınma penceresi |
| Dayanıklılık | Maksimum can, stamina yenilenmesi |
| Zekâ | Simya, zanaat verimi |
| İrade | Büyü kaynağı, korku ve yorgunluk direnci |
| Karizma | Pazarlık, ilişki kazanma hızı |

**Gelişim:** Kullanarak öğrenme. Kılıç kullandıkça kılıç becerisi, pazarlık yaptıkça ticaret becerisi artar. Beceri seviyeleri 1–20.

## 5. Gerçek Zamanlı Savaş

**Kontroller:** WASD hareket, sol tık hafif saldırı, sağ tık ağır saldırı, Space kaçınma, Shift koşma, Q yetenek, E etkileşim, Tab envanter. Gamepad desteği planlıdır.

**Temel mekanikler:** Saldırı animasyonu ve vuruş alanı, stamina, kaçınma, bloklama, zırh ve hasar azaltma, kanama, zehirlenme, sersemleme, silah türüne göre hareket seti.

**Başlangıç değerleri (dengeleme için):**

| Parametre | Değer |
| --- | --- |
| Maksimum stamina | 100 |
| Hafif saldırı maliyeti | 10 |
| Ağır saldırı maliyeti | 25 |
| Kaçınma maliyeti | 20 (0,25 sn dokunulmazlık) |
| Blok maliyeti | 15 stamina / karşılanan vuruş |
| Stamina yenilenmesi | 15/sn (1 sn bekleme sonrası) |
| Ağır saldırı çarpanı | 1,8× hasar, 0,6 sn hazırlık |

**Hasar formülü:** Hasar = (Silah hasarı × Saldırı çarpanı + Güç bonusu) − Zırh azaltması. En az 1.

**Tasarım kuralı:** Düşman güçlü olmasının sebebi can puanı değil, saldırı zamanlaması ve oyuncu hatalarının cezalandırılmasıdır. Her düşmanın okunabilir bir ön hazırlık animasyonu vardır.

| Düşman | Davranış | Zayıf nokta |
| --- | --- | --- |
| Orman Goblini | Hızlı, zayıf, sürü hâlinde kuşatır | Tek tek ayrıştırılınca kolay |
| Mezar Muhafızı | Yavaş, çok dayanıklı, ağır vuruş | Her saldırı sonrası uzun toparlanma |
| Haydut Okçu | Uzaktan atış, pozisyon değiştirir | Yakın mesafede kaçar, engel arkası |
| Kara Kurt | Yaklaşır, vurur, geri çekilir | Geri çekilme anında saldırıya açık |
| Haydut Lideri (mini boss) | Emir verir, çağrılan haydutlar ve darbe kombosu | Lideri öldürünce grup moral kaybeder |

**Düşman yapay zekâsı:** Durum makinesi (devriye, fark etme, kovalama, saldırı, geri çekilme). Moral sistemi: grubun yarısı ölürse kalanlar kaçabilir.

**Ölüm sistemi:** Taşınan paranın bir kısmı çalınır, bazı eşyalar düşer ve ölüm yerinden geri alınabilir, yaralanma ve hastalık tedavi gerektirebilir. NPC ölümü kalıcıdır. Zorluk seviyeleri (Rahat, Normal, Acımasız) ceza şiddetini ayarlar.

## 6. Çiftçilik ve Yaşam Simülasyonu

Çiftçilik oyunun ana amacı değildir, ekonomik ve sosyal hayatın önemli bir parçasıdır. Oyuncu Greyhaven yakınlarında küçük bir arazi edinebilir.

| Ürün | Büyüme (gün) | Mevsim | Kullanım |
| --- | --- | --- | --- |
| Buğday | 6 | İlkbahar, Yaz | Un, ekmek |
| Arpa | 5 | İlkbahar, Sonbahar | Yiyecek, bira |
| Havuç | 4 | İlkbahar, Sonbahar | Yemek |
| Patates | 7 | Sonbahar | Yemek, ticaret |
| Şifalı ot | 5 | Tüm mevsimler (ılıman) | İlaç |
| Keten | 8 | Yaz | Kumaş |

Değerler başlangıç önerisidir, ekonomi simülasyonuyla dengelenecektir.

**Çiftçilik mekanikleri:** Toprağı sürme, ekme, sulama, hasat, gübreleme, mevsimsel ürünler, hava koşuluna bağlı verim (yağmur sulama ihtiyacını azaltır, kuraklık ürünü bozar), zararlı ve hastalık.

| Hayvan | Ürün | İhtiyaç |
| --- | --- | --- |
| Tavuk | Yumurta | Yem, kümes |
| İnek | Süt | Yem, ahır |
| Koyun | Yün | Otlak |
| Keçi | Süt | Otlak |
| Domuz | Et | Yem, ağıl |
| At | Ulaşım | Yem, ahır, bakım |

Hayvanların beslenme, sağlık ve barınma ihtiyacı vardır. Bakımsızlık verimi düşürür, hastalık yayabilir.

**Orta ağırlık ilkesi:** Çiftlik görevleri günlük 30–40 dakikayı geçmemelidir. Sulama otomasyonu ve işçi tutma (orta oyundan itibaren) sıkıcı tekrarı azaltır.

## 7. Ev ve Mülk Sistemi

| Seviye | Yapı | İçerik | Tahmini maliyet |
| --- | --- | --- | --- |
| 1 | Köylü Evi | Yatak, sandık, şömine, küçük mutfak | Başlangıç |
| 2 | Taş Ev | Büyük depo, çalışma alanı, özel oda | 15 altın |
| 3 | Malikâne | Hizmetli odaları, geniş bahçe, ahır, misafir odası | 120 altın |

Ev bir yaşam alanıdır: dinlenme bonusu, yemek pişirme, eşya üretimi, NPC ağırlama. Sonraki sürümlerde dükkân, atölye, han ve küçük kale satın alınabilir. Mülkün bakımı ve vergisi vardır.

## 8. NPC ve İlişki Sistemi

Her NPC’nin kendi hayatı vardır.

| Alan | Örnek |
| --- | --- |
| İsim | Edric |
| Meslek | Demirci |
| Yaş | 46 |
| Kişilik | Şüpheci |
| Hedef | Borçlarını kapatmak |
| Korku | Loncasından atılmak |
| Güven | 35/100 |
| Hafıza | Oyuncunun kendisine yardım ettiğini bilir |
| Günlük rutin | Sabah dükkân, akşam han |

**İlişki seviyeleri:** 0–19 Yabancı, 20–39 Tanıdık, 40–59 Dostane, 60–79 Güvenilir, 80–100 Yakın dost.

**İlişkiyi etkileyenler:** Hediye (günlük sınırlı etki), söz tutma, yalan ve ortaya çıkması, zarar verme, ailesine yardım, ortak düşmanlar, görev sonuçları.

**Günlük rutin:** Her NPC’nin saatlik programı vardır (iş, yemek, han, ev). Hava, olay ve ruh hâli programı değiştirebilir.

**Hafıza:** Her NPC için olay kaydı tutulur (ne, ne zaman, nerede, duygusal ağırlık). Eski kayıtlar özetlenerek saklanır.

**MVP içeriği:** 15–20 NPC, bunların 5’i derin profilli (görev zincirleri), kalanı hafif profilli.

## 9. Ticaret ve Ekonomi

**Para birimi:** 1 gümüş = 100 bakır, 1 altın = 100 gümüş.

**Fiyat formülü:** Fiyat = Taban fiyat × Arz-talep çarpanı × Bölge çarpanı × İlişki indirimi. Her kasabanın kendi stoğu vardır.

**Dinamik etkenler:** Kuzeyde savaş demir fiyatını artırır, güneyde kuraklık buğdayı pahalandırır, haydutlar yolu keserse nakliye maliyeti artar, maden kapanırsa demirci üretimi düşer.

**Ekonomi tick’i:** Günde bir kez her kasaba için üretim, tüketim ve stok güncellenir. Oyuncu etkisi (örneğin büyük satış) fiyatı geçici olarak düşürür.

**Meslekler:** Demircilik, simya, terzilik, aşçılık. Yan uğraş ya da ana gelir kaynağı olabilir. Her mesleğin tarif defteri, kalite seviyesi ve ekipman gereksinimi vardır.

## 10. Görev ve Hikâye Sistemi

| Kaynak | Açıklama | Örnek |
| --- | --- | --- |
| A. Elle yazılmış | Ana hikâye, siyasi çatışmalar | Kırık Taçlar’ın sırrı |
| B. Sistem şablonu | Parametreli görev şablonları | Kayıp tüccarı bul, haydutları temizle, ilaç taşı |
| C. AI dinamik | NPC ilişkilerinden doğan görevler | Edric’in oğlu haydutlara katıldı, oğlunu bul |

**Görev veri yapısı:** Tetikleyici, veren NPC, hedefler, başarı ve başarısızlık koşulları, süre, olası sonuçlar, dünya durumuna etkiler.

**Çoklu sonuç:** “Kayıp tüccar” görevinde haydutları öldürmek, tüccarla anlaşmak, haydut tarafına geçmek, tüccarın öldüğünü keşfetmek ya da hiç müdahale etmemek mümkündür. Her sonuç NPC hafızasına, ekonomiye ve fraksiyon ilişkilerine yazılır.

**AI görevlerinin sınırı:** AI yalnızca motorun sunduğu geçerli kalıplardan görev önerir. Motor görevi doğrular (hedef gerçekten var mı, ödül dengeli mi) ve sonra oyuna ekler.

## 11. Dünya Simülasyonu

| Sistem | Simüle edilen |
| --- | --- |
| Krallıklar | Savaş, diplomasi, vergi |
| Köyler | Üretim, nüfus, refah |
| NPC’ler | Rutin, göç, ölüm |
| Ekonomi | Arz ve talep |
| Hava ve mevsim | Yağmur, kar, kuraklık |
| Haydutlar | Yol güvenliği |
| Din | İnanç, siyasi güç |
| Irklar | Göç, kültürel ilişkiler |

**Teknik yaklaşım:** Ekranda olmayan bölgeler günlük “soyut tick” ile simüle edilir (sayısal durum güncellemesi). Oyuncunun bulunduğu bölge gerçek zamanlı çalışır. Oyuncu bir bölgeye girdiğinde soyut durum görünür sahneye çevrilir.

**Bir aylık yokluk testi:** Oyuncu 28 gün çiftlikte kalırsa dünya durumu raporunda en az birkaç somut değişiklik (fiyat değişimi, bir NPC’nin taşınması, bir yolun kapanması) görülmelidir.

## 12. AI Dungeon Master Mimarisi

**Katmanlar:**

1. **Oyuncu:** Konuşur, savaşır, üretir, keşfeder.
2. **Godot oyun motoru:** Hareket, savaş, envanter, zaman.
3. **Dünya motoru:** Krallıklar, NPC durumu, ekonomi, görev doğrulama.
4. **AI Dungeon Master:** Diyalog, anlatı, yorumlama.
5. **Veritabanı:** NPC hafızası, oyuncu geçmişi, dünya durumu.

**Altın kural:** AI gerçeği uyduramaz. Ölüm, fiyat, envanter ve ilişki puanı gibi sonuçlara yalnızca oyun motoru karar verir. AI bunları doğal dile çevirir.

**Bir diyalog isteğinin akışı:**

1. Oyuncu bir şey söyler.
2. Motor ilgili gerçekleri çeker (NPC profili, hafıza, ekonomi, yakın olaylar).
3. AI’ya sınırlı bir bağlam paketi gönderilir.
4. AI hem konuşma metnini hem de yapılandırılmış niyet çıktısını (JSON) döndürür.
5. Motor niyeti doğrular (örneğin “indirim ver” ancak ilişki yeterliyse kabul edilir).
6. Sonuç hafızaya yazılır.

**Örnek niyet çıktısı:**

`{ “konusma”: “Demir mi? Kuzey yolu kapandı...”, “niyet”: “bilgi_ver”, “iliski_etkisi”: 0, “yeni_gorev_oneri”: null }`

**Güvenlik ve tutarlılık:** Bilgi sınırı (NPC bilmediği şeyi söylemez), kişilik kilidi, oyun dünyası dışına çıkan istekleri reddeden sistem istemi, çıktı doğrulaması.

**Performans:** Önbellek, kısa bağlam, hafıza özetleme, gecikme sırasında “düşünme” animasyonu. Çevrimdışı yedek: AI erişilemezse şablon diyaloglar kullanılır, oyun durmaz.

**Model seçimi:** Bulut API veya yerel LLM. Karar prototipte gecikme, maliyet ve kalite ölçümüne göre verilir.

## 13. Sanat ve Ses Yönü

Aşağıdaki kararlar öneridir, onay bekler.

| Karar | Öneri | Gerekçe |
| --- | --- | --- |
| Çözünürlük | 32×32 karo | Detay ve üretim maliyeti dengesi, tek geliştirici için uygun |
| Görsel ton | Stardew renkleri ile soluk, karanlık bir hikâye tonu arası | Sıcak çiftlik, soğuk savaş ayrımı |
| Harita yapısı | Birbirine bağlı küçük haritalar | Yükleme ve içerik yönetimi kolay, MVP’ye uygun |

**Sanat araçları:** Aseprite (sprite), Tiled (harita). **Arayüz:** Okunabilir, kenar odaklı HUD (can, stamina, saat, para), envanter ve ilişki paneli ayrı ekranlar.

**Ses:** Mevsime ve bölgeye göre ambiyans, savaşta tempo artan müzik, ana temalar için gitar ve flüt ağırlıklı enstrümantasyon.

## 14. Teknik Mimari

| Teknoloji | Kullanım |
| --- | --- |
| Godot 4 | Ana oyun motoru |
| GDScript | Oyun mekanikleri |
| JSON | NPC, görev, eşya, tarif verileri |
| SQLite | Yerel kayıt, NPC hafızası, dünya durumu |
| Aseprite, Tiled | Sanat ve harita |
| AI API veya yerel LLM | Dungeon Master |

**Mimari ilkeleri:** Veri odaklı tasarım (içerik koddan ayrı JSON dosyalarında), olay otobüsü (sistemler birbirini doğrudan çağırmaz, olay yayınlar), kayıt sistemi sürümlüdür, AI katmanı soyutlanmıştır (sağlayıcı değiştirmek kolaydır).

**Kayıt:** Her uyku anında otomatik kayıt, ayrıca elle kayıt. Dünya durumu ve NPC hafızası SQLite’ta saklanır.

## 15. MVP: Greyhaven Dikey Dilim

| Kapsam | Hedef |
| --- | --- |
| Bölge | 1 oynanabilir bölge, 1 köy |
| NPC | 15–20 |
| Irk / sınıf | 3 / 3 |
| Düşman | 5 (1 mini boss dahil) |
| Savaş | Gerçek zamanlı |
| Yaşam | Çiftçilik, envanter, ev geliştirme (seviye 1–2), ticaret |
| Sosyal | NPC ilişkileri, AI diyalog |
| Görev | 10–15 dinamik görev, 1 ana görev zinciri |
| İçerik | 1 küçük zindan |

**Başarı ölçütleri:** Yeni bir oyuncu 10 dakikada kontrolleri öğrenir. 5 oyun günü boyunca can sıkıcı bir tekrar hissi olmaz. En az 3 NPC oyuncunun geçmiş kararına doğal biçimde atıfta bulunur. AI olmadan da oyun oynanabilir.

## 16. Geliştirme Yol Haritası

| Aşama | İçerik | Tahmini süre |
| --- | --- | --- |
| 0. Hazırlık | Sanat stili, test sahnesi, proje yapısı | 2–3 hafta |
| 1. Çekirdek | Hareket, kamera, gerçek zamanlı savaş, 2 düşman | 6–8 hafta |
| 2. Yaşam | Zaman, envanter, çiftçilik, ev | 6–8 hafta |
| 3. Dünya | NPC rutinleri, ekonomi, köy | 6–8 hafta |
| 4. AI | Diyalog, hafıza, görev önerisi | 6–8 hafta |
| 5. İçerik ve cila | Zindan, görevler, denge, arayüz | 8–10 hafta |
| 6. Test | Kapalı test, hata düzeltme | 4 hafta |

Süreler tek geliştirici için kaba tahmindir.

## 17. Riskler ve Önlemler

| Risk | Önlem |
| --- | --- |
| Kapsam büyümesi | MVP’yi sabit tutmak, her özelliği “dikey dilim için gerekli mi?” sorusundan geçirmek |
| AI tutarsızlığı | Motor doğrulaması, bilgi sınırı, yedek şablonlar |
| AI maliyet ve gecikme | Önbellek, kısa bağlam, yerel model seçeneği |
| Denge sorunu (ekonomi, savaş) | Erken simülasyon ve sayısal testler |
| Sanat üretim yükü | Sınırlı palet, yeniden kullanılabilir karo setleri |
| Dünya simülasyonu karmaşıklığı | Soyut tick, basit ve ölçülebilir kurallar |

## 18. Açık Kararlar

1. Piksel çözünürlüğü (öneri: 32×32).
2. Görsel ton (öneri: soluk ve sıcak karışım).
3. Harita yapısı (öneri: bağlı küçük haritalar).
4. AI sağlayıcısı: bulut API mi, yerel model mi?
5. Oyuncunun ana hikâyeye bağlılığı: tamamen isteğe bağlı mı, belirli bir noktadan sonra zorunlu mu?
6. Çok oyunculu ya da çevrimiçi veri planı var mı (şimdilik tek oyunculu)?
