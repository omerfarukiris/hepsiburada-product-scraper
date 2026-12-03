from time import sleep

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

import time
import zipfile


print("=" * 60)
print("         HEPSİBURADA VERİ TOPLAMA SİSTEMİ")
print("=" * 60)

print("\nVeri toplamak istediğiniz kategoriyi seçiniz:\n")
print("1 - Elektronik")
print("2 - Moda")

print("-" * 60)

x = input("Seçiminiz: ")

print()

price = []
total_product = 0

if x == "1":

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install())
    )

    driver.maximize_window()
    driver.get("https://www.hepsiburada.com/")

    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_any_elements_located(
            (By.XPATH, "/html/body/div[1]/section[4]/div/div[2]/div/div/div/div/div/div/div[1]/div/ul/li[1]")
        )
    )

    technology_block = driver.find_element(
        By.XPATH,
        "/html/body/div[1]/section[4]/div/div[2]/div/div/div/div/div/div/div[1]/div/ul/li[1]"
    )

    sleep(2)
    technology_block.click()

    for page in range(1, 45):
        try:
            driver.get(
                f"https://www.hepsiburada.com/ev-elektronik-urunleri-c-2147483638?sayfa={page}"
            )

            WebDriverWait(driver, 10).until(
                expected_conditions.visibility_of_any_elements_located(
                    (By.CSS_SELECTOR, "a[class*='title-module_titleText']")
                )
            )

            all_items_name = driver.find_elements(
                By.CSS_SELECTOR,
                "a[class*='title-module_titleText']"
            )

            all_items_price = driver.find_elements(
                By.CSS_SELECTOR,
                "div[class*='price-module_hasDiscount']"
            )

            total_product += len(all_items_name)

            for name, price in zip(all_items_name, all_items_price):
                print(name.get_attribute("title"), "->", price.text)

        except Exception as e:
            print(f"{page}. sayfada hata oluştu: {e}")
            break

    print("=" * 100)
    print("Kategori Raparu")
    print(f"Toplam Ürün sayısı:{total_product}")
    print("=" * 100)

elif x == "2":

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install())
    )

    driver.maximize_window()
    driver.get("https://www.hepsiburada.com/")

    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_any_elements_located(
            (By.XPATH, "/html/body/div[1]/section[4]/div/div[2]/div/div/div/div/div/div/div[1]/div/ul/li[2]")
        )
    )

    fashion_block =driver.find_element(By.XPATH,"/html/body/div[1]/section[4]/div/div[2]/div/div/div/div/div/div/div[1]/div/ul/li[2]")
    fashion_block.click()

    # https: // www.hepsiburada.com / giyim - ayakkabi - c - 2147483636?sayfa = 4
    # (driver.find_element(By.CSS_SELECTOR, "div[class*='productCard-module_productCardRoot"))

    for page in range(1, 45):
        try:
            driver.get(f"https://www.hepsiburada.com/giyim-ayakkabi-c-2147483636?sayfa={page}")
            WebDriverWait(driver, 10).until(expected_conditions.visibility_of_any_elements_located((By.CSS_SELECTOR,"a[class*='title-module_titleText']")))
            all_items_name = driver.find_elements(By.CSS_SELECTOR,"a[class*='title-module_titleText']")
            all_items_price = driver.find_elements(By.CSS_SELECTOR,"div[class*='price-module_hasDiscount']")
            print("="*100)

            total_product += len(all_items_name)

            for name, price in zip(all_items_name, all_items_price):
                print(name.get_attribute("title"), "->", price.text)

            sleep(5)

        except Exception as e:
            print(f"{page}. sayfada hata oluştu: {e}")
            break

    print("=" * 100)
    print("Kategori Raparu")
    print(f"Toplam Ürün sayısı:{total_product}")
    print("=" * 100)