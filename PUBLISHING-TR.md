# Aylık yazı yayınlama (5 dakikalık rehber)

Yeni bir yazı = `content/posts/` klasörüne eklenen tek bir Markdown dosyası. Tasarım koduna
dokunmazsın. Dosyayı kaydettiğin an GitHub siteyi kendisi yeniden kurar ve 1–2 dakikada yayına alır.

## Tarayıcıdan, hiçbir program kurmadan

1. github.com/AisegulA/dls-website → `content/posts` klasörünü aç.
2. `_template.md` dosyasını aç, sağ üstteki kopyala simgesiyle içeriğini kopyala.
3. Klasöre geri dön → **Add file → Create new file**.
4. Dosya adı = yazının adresi. Küçük harf, boşluk yerine tire, Türkçe karakter yok:
   `icsid-annulment-statistics-2027.md` → site adresi `/post/icsid-annulment-statistics-2027/`
5. Kopyaladığın şablonu yapıştır, üstteki alanları doldur, yazını altına yaz.
6. **Commit changes** → "Commit directly to the main branch" → Commit.
7. Birkaç dakika sonra yazı ana sayfadaki Journal bölümünde (en yeni iki yazı) ve `/blog/` listesinde görünür.
   Yayın durumunu depodaki **Actions** sekmesinden görebilirsin (yeşil tik = yayında).

## Üst bilgi alanları

| Alan | Ne yazılır |
|---|---|
| `title` | Başlık (zorunlu) |
| `date` | Yayın tarihi, `2027-01-15` biçiminde (zorunlu). Listeler bu tarihe göre sıralanır. |
| `author` | Yazar adı |
| `category` | Investment Arbitration · Regulation & Policy · Law & Technology · Legal Data & Methods (yeni bir kategori de yazabilirsin; filtreye kendiliğinden eklenir) |
| `tags` | `["ICSID", "Enforcement"]` |
| `summary` | 1–2 cümle; başlığın altında, listede ve paylaşım önizlemelerinde görünür |
| `cover` | Kapak fotoğrafı yolu, ör. `/images/icsid-annulment-statistics-2027/cover.jpg` |
| `cover_alt` | Fotoğrafın kısa açıklaması |
| `display_title` | İsteğe bağlı: başlığın italik ikinci yarısı, ör. `"Withdrawal *Is Not an Exit*"` |
| `draft: true` | Yazıyı yayımlamadan depoda tutar |

## Fotoğraf eklemek

`content/images/` içinde yazının adıyla bir klasör aç: **Add file → Upload files**, üst kısma
klasör adını yaz (`content/images/icsid-annulment-statistics-2027/`) ve dosyayı sürükle.
Genişlik 1400 px civarı, JPG yeterli. Metin içinde: `![Açıklama](/images/klasör/dosya.jpg)`

## Markdown kısa notlar
`## Ara başlık` · `*italik*` · `**kalın**` · `[bağlantı metni](https://...)` · `- madde` · `> alıntı`

## Hata olursa
Actions sekmesinde kırmızı çarpı görürsen siteye bir şey olmaz; eski hali yayında kalır.
Hata mesajı hangi dosyada neyin eksik olduğunu sade bir İngilizceyle söyler
(ör. `"date" must look like 2026-12-15`). Dosyayı düzelt, tekrar kaydet.

## Geri alma ve yedek
- Her kayıt GitHub'da bir sürümdür. Bir değişikliği geri almak için dosyanın **History**
  sayfasından önceki sürümü açıp içeriği geri yapıştırman yeterli.
- Tüm sitenin yedeği: depo sayfasında **Code → Download ZIP**. Yazılar düz Markdown olduğu
  için başka herhangi bir sisteme de taşınabilir.

# Sitenin geri kalanını düzenlemek

Her şey **github.com → AisegulA/dls-website** deposunda. GitHub hesabınla giriş yapman yeterli.
Bir dosyayı açıp sağ üstteki **kalem (Edit)** simgesine bas, değiştir, **Commit changes** de.
1–2 dakika sonra site güncellenir. Daha rahat bir editör istersen depo sayfasında klavyeden
**.** (nokta) tuşuna bas; tarayıcıda tam bir düzenleyici açılır.

| Neyi değiştirmek istiyorsun? | Hangi dosya |
|---|---|
| Ana sayfadaki metinler (başlıklar, paragraflar, bölümler) | `site/index.html` (Ctrl+F ile metni bul; yalnızca `>` ile `<` arasındaki yazıyı değiştir) |
| Kişi adı, unvanı, kurumu | `site/index.html` → "Research team" / "Advisory board" |
| Kişi fotoğrafı | `site/assets/people/` içindeki aynı adlı dosyayı yenisiyle değiştir (400×500 px) |
| Kişinin LinkedIn bağlantısı | `site/assets/people-data.js` ve `site/index.html` |
| Publications, Databases, LexComputa | `content/pages/publications.md`, `databases.md`, `lexcomputa.md` |
| Disclaimer | `content/pages/disclaimer.md` |
| Blog yazıları | `content/posts/` (yukarıdaki rehber) |
| Sekme simgesi ve paylaşım görseli | `site/assets/icons/` |

Emin olmadığın bir değişiklikte bana dosya adını söylemen yeterli; düzenlemeyi ben yaparım.

## Türkçe sayfalar

- **Türkçe ana sayfa (/tr/):** Metinler `content/tr/home.json` dosyasında; her satırda solda İngilizce, sağda Türkçe metin durur. Yalnızca sağ tarafı değiştir. İngilizce ana sayfadaki bir cümle değişirse derleme, eşleşmeyen satırı ekrana yazar.
- **Türkçe notlar (/tr/notlar/):** `content/notlar/_sablon.md` dosyasını kopyala, yeni bir adla kaydet (örneğin `hukuk-ve-veri-1.md`), metni yaz. İlk not eklendiğinde Türkçe ana sayfadaki "Yazılar" bölümü İngilizce yazılar yerine son iki notu gösterir ve /tr/notlar/ sayfası kendiliğinden oluşur.
- İngilizce yazılar çevrilmez; Türkçe ana sayfa onlara bağlantı verir.
