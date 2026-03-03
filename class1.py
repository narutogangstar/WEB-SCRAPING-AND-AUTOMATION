# Topic : WEB SCRAPING
# Web scraping  : Process of collecting data from websites
# Libraries/Packages used: BeautifulSoup, Requests, Scrapy, Selenium etc

# Qs : write a code to open any website taking user input 

import webbrowser 

url = str(input("Enter the website URL (youtube.com): "))

full_url = f"https://{url}"

print ("opening website .....")

webbrowser.open(full_url)

print("Website opened successfully!")

