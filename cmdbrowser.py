import os
import requests
from bs4 import BeautifulSoup

os.system("cls")
while True:
    url = input("\nEnter website (or `q` to quit):")
    if url == "q":
        break
    if not url.startswith("http"):
        url = "https://" + url
        
    page = requests.get(url)
    soup = BeautifulSoup(page.text, "html.parser")
    
    print("\n----PAGE TEXT")
    print(soup.get_text()[:1000])
    
