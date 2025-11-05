from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
from datetime import datetime

def scrape_crypto_data():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    url = "https://coinmarketcap.com/"
    driver.get(url)
    time.sleep(5)

    coins = []
    rows = driver.find_elements(By.XPATH, '//table//tbody/tr')[:10]

    for row in rows:
        name = row.find_element(By.XPATH, './td[3]//p').text
        price = row.find_element(By.XPATH, './td[4]//span').text
        change_24h = row.find_element(By.XPATH, './td[5]//span').text
        market_cap = row.find_element(By.XPATH, './td[10]//span').text

        coins.append({
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Name": name,
            "Price": price,
            "24h Change": change_24h,
            "Market Cap": market_cap
        })

    driver.quit()

    df = pd.DataFrame(coins)
    df.to_csv("crypto_prices_log.csv", mode='a', header=not pd.io.common.file_exists("crypto_prices_log.csv"), index=False)
    print(f"✅ Data logged at {datetime.now()}")

# Run every hour
while True:
    scrape_crypto_data()
    print("⏳ Waiting for 1 hour...")
    time.sleep(3600)  # wait for 3600 seconds = 1 hour
