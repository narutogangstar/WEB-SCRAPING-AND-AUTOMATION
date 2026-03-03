#auto scroll 
from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.get("https://ipcgames.com")

#scroll down 5 times
for number in range(5):
    driver.execute_script("window.scrollBy(0, document.body.scrollHeight);")
    time.sleep(2)
    