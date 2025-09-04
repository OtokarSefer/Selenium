from selenium import webdriver
import undetected_chromedriver as uc
import distutils
options = uc.ChromeOptions()
driver = uc.Chrome(versoin_main=139, options=options)

import time

query = "otokar"

driver = uc.Chrome()
driver.get("https://www.google.com")
time.sleep(2)
box = driver.find_element("name", "q")
box.send_keys(query)
box.submit()
print("Otsisin: ", query)
time.sleep(15)
driver.quit()