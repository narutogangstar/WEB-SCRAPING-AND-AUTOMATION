
# Topic: Scrap data from a static website


# packages needed: 
# 1. requests - to request data from the website
# 2. BeautifulSoup - to beautify the data

# Installation process:
# pip install requests
# pip install beautifulsoup4

import requests

from bs4 import BeautifulSoup
url = "https://www.bcc-ca.gov.bd/"

response = requests.get(url)

print (response)

beautified_content = BeautifulSoup(response.content, 'html.parser')

print(beautified_content)






