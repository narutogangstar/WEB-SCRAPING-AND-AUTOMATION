import selenium
from selenium import webdriver
import time
from selenium.webdriver.common.by import By 

driver = webdriver.Chrome()
driver.get("https://quotes.toscrape.com/")


#find the quote divs using class name "quote"

quoteDivs = driver.find_elements(By.CLASS_NAME, "quote")



for item in quoteDivs:
    author_span = item.find_element( By.CLASS_NAME, "author")
    author_name = author_span.text
    
    if author_name == "Albert Einstein":
        quote_span = item.find_element( By.CLASS_NAME, "text")
        quote_text = quote_span.text
        
    


firstQuoteDiv = quoteDivs[0]

quote_span = firstQuoteDiv.find_element( By.CLASS_NAME, "text")
actual_text = quote_span.text
author_span = firstQuoteDiv.find_element( By.CLASS_NAME, "author")
actual_author = author_span.text
print(actual_text)
print(actual_author)