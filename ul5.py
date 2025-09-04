from selenium import webdriver
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
options = uc.ChromeOptions()
driver = uc.Chrome(version_main=139, options=options)

try:
    driver.get("https://the-internet.herokuapp.com/")
    time.sleep(2)
    driver.find_element(By.LINK_TEXT, "Checkboxes").click()
    time.sleep(2)
    checkboxes = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "input[type='checkbox']"))
    )
    for checkbox in checkboxes:
        if not checkbox.is_selected():
            time.sleep(2)
            checkbox.click()
    driver.back()
finally:
    driver.quit()
