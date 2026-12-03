# Hepsiburada Product Scraper

Hepsiburada'daki ürünlerin adlarını ve fiyatlarını Selenium ile toplayan basit bir Python betiği.

## Özellikler

- İki kategori arasında seçim yapılır:
  - **1 - Elektronik** (`ev-elektronik-urunleri`)
  - **2 - Moda** (`giyim-ayakkabi`)
- Seçilen kategorinin 44 sayfasına kadar gezilir.
- Her ürünün adı ve fiyatı terminale `Ürün adı -> Fiyat` biçiminde yazdırılır.
- İşlem sonunda toplam ürün sayısı raporlanır.

## Gereksinimler

- Python 3.8+
- Google Chrome (ChromeDriver, `webdriver-manager` ile otomatik indirilir)

## Kurulum

```bash
git clone https://github.com/omerfarukiris/hepsiburada-product-scraper.git
cd hepsiburada-product-scraper
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Kullanım

```bash
python main.py
```

Program açıldığında kategori numarasını (`1` veya `2`) girin. Chrome penceresi açılır ve ürünler sayfa sayfa toplanır.

Örnek çıktı:

```
============================================================
         HEPSİBURADA VERİ TOPLAMA SİSTEMİ
============================================================

Veri toplamak istediğiniz kategoriyi seçiniz:

1 - Elektronik
2 - Moda
------------------------------------------------------------
Seçiminiz: 1

Örnek Ürün Adı -> 1.299,00 TL
...
====================================================================================================
Kategori Raporu
Toplam Ürün sayısı: 1056
====================================================================================================
```

## Notlar

- Betik, Hepsiburada'nın sayfa yapısındaki XPath ve CSS seçicilerine bağlıdır. Site tasarımı değişirse seçicilerin güncellenmesi gerekebilir.
- Bir sayfada hata oluşursa döngü durur ve o ana kadar toplanan sonuçlar raporlanır.
- Yalnızca indirimli fiyatı olan ürünlerin fiyatı okunur (`price-module_hasDiscount`). Bu yüzden ad ve fiyat listeleri her zaman birebir eşleşmeyebilir.
- Siteye aşırı yük bindirmemek için istekler arasında bekleme süresi bırakın ve sitenin kullanım koşullarına uyun.

## Teknolojiler

- [Selenium](https://www.selenium.dev/)
- [webdriver-manager](https://github.com/SergeyPirogov/webdriver_manager)
