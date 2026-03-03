# Topic : Login automation 

from selenium import webdriver

from selenium.webdriver.common.by import By

from selenium.webdriver.support.wait import WebDriverWait

import time 

from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Firefox()

driver.get("https://quotes.toscrape.com/login")

time.sleep(0.5)

# grab the username input and send your username

usernameInput = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "username"))
)

usernameInput.send_keys("admin")

# grab the  password input and send your password

passwordInput = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "password"))
)

passwordInput.send_keys("admin")

#now grab the login button and click it
LoginButton = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Login']"))
)

LoginButton.click()