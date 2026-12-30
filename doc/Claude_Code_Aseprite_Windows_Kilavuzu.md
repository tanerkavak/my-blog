- [spritekiln](https://github.com/brunocpf/spritekiln)

# Claude Code + Aseprite Otomasyonu (Windows)

Bu doküman, Windows üzerinde derlediğin Aseprite'i Claude Code ile
kullanarak 2D Top-Down RPG için pixel art, animasyon ve sprite sheet
üretme iş akışını açıklar.

## 1. Aseprite dosyasının konumu

Örnek kurulum yolu:

``` text
C:\Aseprite\aseprite.exe
```

Önce PowerShell'de çalıştığını kontrol et:

``` powershell
& "C:\Aseprite\aseprite.exe" --version
```

Sürüm bilgisi görünüyorsa Aseprite çalışıyor demektir. Dosyan başka bir
klasördeyse aşağıdaki örneklerde yolu kendi konumunla değiştir.

## 2. Proje klasör yapısı

Projenin ana klasöründe şu yapıyı oluştur:

``` text
my-rpg/
├── .claude/
│   └── settings.json
├── scripts/
├── assets/
│   └── characters/
└── CLAUDE.md
```

-   `.claude/settings.json`: Claude Code proje izinleri.
-   `CLAUDE.md`: Claude'a projede Aseprite'i nasıl kullanacağını anlatan
    talimatlar.
-   `scripts/`: Claude'un gerektiğinde oluşturacağı Lua scriptleri.
-   `assets/`: Üretilen karakter, animasyon ve diğer oyun varlıkları.

## 3. settings.json

`.claude/settings.json` dosyasına aşağıdaki örneği ekleyebilirsin:

``` json
{
  "permissions": {
    "allow": [
      "Bash(C:/Aseprite/aseprite.exe *)"
    ]
  }
}
```

Bu izin kuralı Aseprite komutlarını çalıştırmayı kolaylaştırır. Claude
Code yine de başka komutlar veya dosya işlemleri için izin isteyebilir.
İzinleri yalnızca güvendiğin proje ve komutlar için ver.

> Not: Claude Code'un terminal komutlarını çalıştırma biçimi kullandığın
> kabuk ve sürüme göre değişebilir. Komut izin kuralı tanınmazsa Claude
> Code'un gösterdiği izin ekranından Aseprite komutunu onayla.

## 4. CLAUDE.md talimatları

Proje ana klasöründeki `CLAUDE.md` dosyasına şunu koy:

``` markdown
# Aseprite Automation Rules

Aseprite executable:
C:\Aseprite\aseprite.exe

When I request pixel art creation, sprite editing,
animation, or sprite sheet export, use Aseprite
through its command-line interface where appropriate.

Workflow:
1. Understand the requested asset and its dimensions.
2. Plan the pixel art and animation frames.
3. If needed, create an Aseprite Lua script.
4. Run the script with Aseprite CLI.
5. Save editable .aseprite source files.
6. Export PNG sprite sheets when requested.
7. Export JSON frame metadata when requested.
8. Verify that the output files were created.
9. Report the exact output paths and any limitations.

Default game style:
- 2D top-down fantasy RPG
- 32x32 pixels unless another size is requested
- Consistent palette and visual style
- Original characters and assets
- Keep source files editable

Do not claim an asset was created unless the output
file exists and has been checked.
```

Bu talimatlar Claude'a Aseprite yolunu ve tercih ettiğin iş akışını
bildirir. Tek başına görsel üretim modeli sağlamaz; Claude'un tasarımı
piksel verisine dönüştürmesi ve Aseprite'in desteklediği işlemleri
çalıştırması gerekir.

## 5. Lua script nedir? Sen mi yazacaksın?

Hayır. Normal kullanımda Lua kodunu senin yazman gerekmez.

Lua, Aseprite'in bazı işlemlerini otomatikleştirmek için kullanılan bir
script dilidir. Claude Code gerektiğinde bu kodu kendisi oluşturabilir,
`scripts/` klasörüne kaydedebilir ve Aseprite ile çalıştırabilir.

Örnek komut:

``` powershell
& "C:\Aseprite\aseprite.exe" -b `
  -script "scripts\create_character.lua"
```

Buradaki `create_character.lua` dosyasını Claude oluşturabilir. Komutun
çalışması için scriptin Aseprite'in desteklediği Lua API'sine uygun
olması gerekir.

Her işlemde Lua şart değildir. Dosya açma, dönüştürme ve dışa aktarma
gibi bazı işler Aseprite CLI seçenekleriyle doğrudan yapılabilir.

## 6. Claude Code'a verilecek örnek istek

Claude Code'u proje klasöründe açıp şu isteği yaz:

``` text
Aseprite kullanarak özgün bir 2D top-down RPG şövalyesi oluştur.

- 32x32 piksel karakter hücresi kullan.
- 8 yön için uygun görünümler hazırla.
- Idle ve walk animasyonları oluştur.
- Tutarlı bir renk paleti kullan.
- Kaynağı düzenlenebilir .aseprite dosyası olarak kaydet.
- İstenen animasyonları PNG sprite sheet olarak dışa aktar.
- Gerekliyse JSON frame metadata dosyası oluştur.
- Dosyaları assets/characters/knight/ klasörüne koy.
- Gerekli Lua scriptlerini kendin oluştur ve çalıştır.
- Sonunda oluşturulan dosyaları kontrol edip yollarını bildir.
```

Claude'un yapacağı işler:

1.  İsteği analiz etmek ve karakter tasarımını planlamak.
2.  Gerekirse Lua scripti yazmak.
3.  Aseprite CLI komutlarını çalıştırmak.
4.  Düzenlenebilir kaynak dosyasını ve istenen çıktıları kaydetmek.
5.  Dosyaların gerçekten oluştuğunu kontrol etmek.

## 7. Sprite sheet dışa aktarma örneği

Bir Aseprite dosyasından PNG sprite sheet ve JSON metadata üretmek için:

``` powershell
& "C:\Aseprite\aseprite.exe" -b `
  "assets\characters\knight\knight.aseprite" `
  --sheet "assets\characters\knight\knight.png" `
  --data "assets\characters\knight\knight.json"
```

Animasyonu GIF olarak dışa aktarmak için:

``` powershell
& "C:\Aseprite\aseprite.exe" -b `
  "assets\characters\knight\knight.aseprite" `
  --save-as "assets\characters\knight\knight.gif"
```

Komut seçenekleri ve dosya biçimleri Aseprite sürümüne göre kontrol
edilmelidir.

## 8. Önemli sınırlar

-   Aseprite bir AI görsel üretim modeli değildir; pixel art dosyalarını
    oluşturmak, düzenlemek, animasyonlamak ve dışa aktarmak için
    kullanılan araçtır.
-   Claude'un kaliteli bir tasarım üretmesi otomatik olarak garanti
    edilmez. Sonuç, Claude'un üretebildiği piksel verisine, kullanılan
    yönteme ve verdiğin yönergelere bağlıdır.
-   Claude Code'un Aseprite'i çalıştırabilmesi için doğru executable
    yolu ve uygun terminal izinleri gerekir.
-   Her çıktıdan sonra dosyanın gerçekten oluştuğunu ve görsel olarak
    doğru olduğunu kontrol et.
-   Ticari kullanımda Aseprite lisansına, kullandığın derlemenin
    koşullarına ve üretilen/eklenen varlıkların lisanslarına uy.

## 9. Kısa kontrol listesi

-   [ ] `C:\Aseprite\aseprite.exe` mevcut.
-   [ ] PowerShell'de `--version` komutu çalışıyor.
-   [ ] Proje klasöründe `.claude/settings.json` oluşturuldu.
-   [ ] Proje ana klasöründe `CLAUDE.md` oluşturuldu.
-   [ ] Claude Code proje klasöründe başlatıldı.
-   [ ] Claude'a örnek şövalye isteği verildi.
-   [ ] Oluşturulan `.aseprite`, PNG ve JSON dosyaları kontrol edildi.

**Hedef:** Sen Claude Code'a doğal dille ne istediğini söylersin.
Claude, gerektiğinde Lua scriptlerini ve terminal komutlarını kendisi
hazırlar; Aseprite ile çalıştırır ve çıktıları proje klasörüne kaydeder.
