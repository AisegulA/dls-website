# Wix → GitHub taşıma kontrol listesi

Durum: **yayında** (6 Aralık 2026): https://www.digitallegalstudies.com — GitHub Pages.

## Tamamlananlar
- [x] Onaylı tasarım (`site/index.html`) birebir korunuyor. Build yalnızca Journal bölümündeki iki
      kartı en yeni iki yazıyla dolduruyor.
- [x] **Blog: Wix'teki 27 yazının tamamı** (Wix site haritası, 6 Aralık 2026) Markdown'a taşındı.
      Bunların 7'si eski RSS akışında görünmüyordu, bu yüzden önceki taslak sitede eksikti.
- [x] Başlık, tarih, yazar, özet, etiketler, kapak ve metin içi görseller Wix'teki yapılandırılmış
      veriden alındı. Tarihler Wix'in gösterdiği gibi İstanbul saatine göre.
- [x] Yazı adresleri aynı: `/post/<slug>`. Blog listesi aynı adreste: `/blog`. RSS aynı adreste: `/blog-feed.xml`.
- [x] Yazılardaki DLS yazı bağlantıları yeni adreslere çevrildi; dış bağlantılar olduğu gibi kaldı.
- [x] Görseller yerel olarak sunuluyor (`content/images/`); Wix'e bağımlılık yok.
- [x] People: 10 kişinin portresi ve LinkedIn bağlantısı Wix About sayfasından alındı.
      Her fotoğraf, sayfada üzerinde yazan isimle eşleştirildi. Kurucu LinkedIn bağlantısı prototipteki haliyle korundu.
- [x] Disclaimer & policies sayfası taşındı: `/disclaimer`.
- [x] Eski Wix sayfa adresleri (`/about`, `/projects`, `/publications`, `/databases`, `/lexcomputa`,
      `/contact`, `/about-7-1`, kategori sayfaları) ana sayfadaki ilgili bölüme yönleniyor.
      Alan adı taşındığında ölü bağlantı ya da döngü oluşmuyor.
- [x] Site haritası, robots.txt, 404 sayfası, paylaşım önizlemeleri (og:), canonical adresler.
- [x] SEO: sekmede ve Google sonuçlarında görünen DLS simgesi (favicon), Google için kurum ve site adı
      bilgisi (Organization + WebSite yapılandırılmış verisi; ad "Digital Legal Studies", kısa ad "DLS"),
      her yazı için BlogPosting verisi (başlık, tarih, yazar, görsel), 1200×630 paylaşım görseli.
      Önizleme adresi (github.io) arama motorlarına kapalı (noindex); gerçek alan adına geçince otomatik açılır.
- [x] Testler: 1440 / 1024 / 768 / 390 / 320 px'de taşma yok; klavye odağı ve dokunmatik ekranda
      renk davranışı doğru; azaltılmış hareket tercihine uyuluyor; 30 sayfa ve 44 dosyada kırık iç bağlantı yok.

## Senden gelmesi gerekenler
- [ ] **Renkli portreler.** Wix'teki 10 portre dosyasının hepsi zaten siyah-beyaz yüklenmiş.
      Gri → renk efekti kodda hazır ve çalışıyor, ama renkli dosya olmadan renge dönecek bir şey yok.
      Renkli orijinaller gelince aynı adlarla `site/assets/people/` içine konacak (400×500 WebP).
- [ ] **Daha büyük portreler:** Amna Zaman (Wix'teki dosya 152×130 px), Bilge Kaan Güner (297×141 px)
      ve Georgios Dimitropoulos (200×200 px) bulanık görünebilir.
- [ ] **Portre kullanım izni:** kişilerin, fotoğraflarının yeni sitede de kullanılmasına onay vermesi.
- [ ] **Kategorisiz 4 yazı:** Wix'te kategori atanmamış; şimdilik kategorisiz gösteriliyor.
      İstersen her birine bir `category:` satırı ekle:
      `can-jurisdiction-depend-on-how-the-dispute-is-characterised`, `a-record-year-for-icsid-what-the-fy2026-numbers-reveal`,
      `an-arbitration-financed-in-instalments`, `eu-greenland-fdi-screening-critical-minerals`.
- [ ] **İletişim adresi.** "Get in touch" şimdilik Wix iletişim sayfasına gidiyor. Depoda
      Settings → Secrets and variables → Actions → **Variables** → `DLS_CONTACT_EMAIL` adıyla
      e-posta adresini eklersen bağlantı e-postaya dönüşür. Adres depoda değil, bu ayarda tutulur.
- [ ] **Logo master dosyası** (vektör). Şu an ekran görüntüsünden alınan logo kullanılıyor.

## Alan adı taşınmadan önce yapılacaklar
- [x] Publications (20 kitap kapaklarıyla + 47 makale), Databases (17 kaynak) ve LexComputa sayfaları
      Wix'teki metinleriyle aynı adreslere taşındı: `/publications`, `/databases`, `/lexcomputa`.
      Ana sayfadaki bağlantılar artık bu sayfalara gidiyor. (Wix'te bozuk görünen bir kitap künyesi düzeltildi:
      Leeuw & Schmeets, *Empirical Legal Research: A Guidance Book for Lawyers, Legislators and Regulators*.)
- [x] Projects sayfasına giden bağlantılar senin isteğinle kaldırıldı.
- [ ] Wix abone listesi: Wix'te 4 kişi var; bir bülten servisi seçilince taşınacak.
- [ ] Wix iletişim formu kapanacak; yerine e-posta bağlantısı ya da bir form servisi gelecek.
- [ ] Footer'daki "Unpublished design prototype" ifadesi kaldırılacak.
      ("Current website", "Original team profiles and photographs" ve Legal Text Engineering altındaki
      yanlış LexComputa bağlantısı 6 Aralık'ta kaldırıldı.)
- [ ] Google Fonts yerine yazı tipleri siteden sunulabilir (isteğe bağlı).

## Alan adı taşıma (yalnızca senin onayınla)
1. Depoda `CNAME` dosyası: `www.digitallegalstudies.com`; GitHub Pages → Custom domain.
2. Wix DNS'te yalnızca `www` CNAME → `aisegula.github.io` ve kök alan için GitHub'ın 4 A kaydı.
   **MX ve TXT (e-posta) kayıtlarına dokunulmaz.**
3. HTTPS sertifikası çıkınca "Enforce HTTPS".
3b. [x] Google Search Console: alan adı doğrulandı (6 Aralık 2026, aiseakkyn@gmail.com hesabı; Wix DNS'e
    `google-site-verification=…` TXT kaydı eklendi — silinmemeli), site haritası gönderildi.
4. **Geri dönüş:** DNS kayıtlarını eski Wix değerlerine döndürmek siteyi birkaç saat içinde Wix'e geri alır.
   Değiştirmeden önce mevcut DNS kayıtlarının ekran görüntüsü alınacak.
5. Wix planı, yeni site en az birkaç hafta sorunsuz çalıştıktan sonra yenileme tarihinde iptal edilir.

## Not: kalıcı (301) yönlendirmeler
GitHub Pages sunucu tarafında 301 yönlendirmesi yapamıyor. Eski adresler tarayıcıda anında yönleniyor
ve arama motorlarına doğru adres canonical etiketiyle bildiriliyor. Yazı adresleri zaten aynı kaldığı için
SEO açısından kritik bir kayıp beklenmiyor.

## 6 Aralık 2026 — alan adı taşındı (geri dönüş bilgisi)
Değiştirilen kayıtlar (Wix → Domains → Manage DNS Records):

| Kayıt | Eski değer (Wix) | Yeni değer (GitHub Pages) |
|---|---|---|
| A `digitallegalstudies.com` | 185.230.63.107, 185.230.63.186, 185.230.63.171 | 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 |
| CNAME `www` | cdn3.wixdns.net | aisegula.github.io |

Dokunulmayanlar: MX (Google Workspace, 5 kayıt), TXT (SPF `v=spf1 include:_spf.google.com ~all`),
CNAME `en` ve `tr` (Wix'in eski dil alt alan adları; `cdn3.wixdns.net`), ad sunucuları ns12/ns13.wixdns.net.

**Geri dönmek için:** A kayıtlarını eski üç değere, `www` CNAME'i `cdn3.wixdns.net` değerine çevir,
dördüncü A kaydını (185.199.111.153) sil; GitHub → Settings → Pages → Custom domain → Remove.
Wix sitesi 6 Aralık 2026’da yayından kaldırıldı (Unpublish); geri dönmek için Wix editöründe tekrar Publish.

Alan adı Wix'te kayıtlı; yenileme: 13 Mayıs 2027. Wix site paketi iptal edilse bile alan adı yenilemesi sürmeli.
