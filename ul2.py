from selenium import webdriver
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import time
options = uc.ChromeOptions()
driver = uc.Chrome(version_main=139, options=options)
driver.get("https://quotes.toscrape.com")
time.sleep(2)
for box in driver.find_elements(By.CLASS_NAME, "quote"):
    print(box.text)

time.sleep(15)
driver.quit()
