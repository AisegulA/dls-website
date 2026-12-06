# DLS — People portreleri / uygulanacak tasarım

## Teslim durumu
Bu paket, onaylı siteye **portre yerleşimi ve hover efektinin kodunu** ekler.
**Gerçek ekip fotoğrafları pakette yoktur ve henüz sayfaya eklenmiş değildir.**
Mevcut Wix sayfasının metnine erişildi, fakat portre dosyaları bu ortamda
indirilemedi. Bu nedenle hiçbir rastgele, üretilmiş veya yanlış kişiye ait
fotoğraf kullanılmadı. `portrait: null` değerleri bilerek boş bırakıldı.
Bu değerler doldurulmadan isimlerden oluşan mevcut People bölümü korunur.

## Görsel uygulama
Mevcut iki sütunlu Research team / Advisory board yapısını koru. Her kişinin
solunda küçük, dikey 4:5 portre; sağında adı, kurumu ve doğrulanmış profil
bağlantısı olsun. Fotoğraflar masaüstünde siyah-beyaz; kişinin satırına fareyle
gelindiğinde 750 ms içinde kendi doğal rengine dönsün. Fare ayrıldığında aynı
süreyle siyah-beyaza dönsün. Zoom, zıplama, gölge, rozet, dairesel maske,
yuvarlatılmış kart veya parlak renkli LinkedIn düğmesi ekleme.

İsimler her zaman görünür kalsın. Mevcut italik serif dilini ve ince ayırıcı
çizgileri koru. Kurucu logosuna, lacivert rengine ve diğer bölümlere dokunma.

## Erişilebilir davranış
- Klavye ile kişinin profil bağlantısına odaklanıldığında da renkli göster.
- Dokunmatik cihazlarda hover gerektirme; portreleri doğal renkleriyle göster.
- Azaltılmış hareket tercihinde animasyon süresini kaldır.
- Fotoğraf yüklenmezse yalnızca mevcut isim, kurum ve bağlantıyı göster.
- Fotoğrafları lazy-load et; ölçü ve en-boy oranını belirt.
- İsim fotoğrafın hemen yanında bulunduğu için img alt="" kullanılır.
  Fotoğrafı bağımsız bir bağlantıya dönüştürürsen erişilebilir adını ayrıca ekle.

## Claude için uygulama adımları
1. `https://www.digitallegalstudies.com/about` üzerindeki onaylı portreleri ve
   mevcut profil bağlantılarını envanterle. Kaynakta kişi adı ile fotoğrafın
   eşleşmesini kontrol et; yalnızca yüzden kimlik tahmini yapma. Fotoğraflara
   erişemezsen site sahibinin Wix Media Manager dışa aktarımını kullan.
2. Kullanımına izin verilen fotoğrafları `site/assets/people/` içine al.
   Başlangıç önerisi: 400 × 500 px WebP, yüzü kesmeyen kişi bazlı kırpım.
   Orijinalleri ayrı bir özel arşivde sakla. Sadece açık webde bulunması, başka
   bir siteden alınan portrenin yeniden kullanımına izin verildiği anlamına gelmez.
3. `site/assets/people-data.js` dosyasındaki `portrait` alanlarını yerel dosya
   yollarıyla doldur. Gerekiyorsa `objectPosition` ayarını kişi bazında değiştir.
   LinkedIn URL'si bilinmiyorsa tahmin etme; null bırak. Verilen mevcut bağlantıyı
   değiştirme. Kurum veya unvan ekleme/değiştirme: ayrıca doğrulama gerekir.
4. CSS ve JavaScript `site/index.html` içine zaten bağlanmıştır. Veri alanları
   doldurulduğunda her ilgili satır otomatik olarak portreli yerleşime dönüşür.
5. 1440, 1024, 768, 390 ve 320 px genişliklerinde taşma, yüz kırpımı, hover,
   klavye odağı, touch, reduced-motion ve eksik fotoğraf durumunu test et.
6. Prototipteki “Original team profiles and photographs” bağlantısını ancak
   bütün portreler ve bağlantılar taşınıp onaylandıktan sonra kaldır.
7. Önce test bağlantısı sun. Canlı Wix sitesi, alan adı ve DNS değişmesin.

## Dosyalar
- `site/assets/people-portraits.css`: yerleşim, gri → renk ve responsive kuralları.
- `site/assets/people-portraits.js`: mevcut isim/bağlantıları koruyan ekleme kodu.
- `site/assets/people-data.js`: aynı 10 kişi, boş fotoğraf alanları, mevcut tek
  LinkedIn adresi. Bilinmeyen bağlantılar doldurulmamıştır.
- `site/index.html`: son onaylı prototip + yalnızca bu üç dosyanın bağlantıları.

Bu teslim fotoğraf geçişini tarif eden bir moodboard veya yeni bir marka
tasarımı değildir; mevcut tasarım için hazır bir ilerletici eklentidir.
