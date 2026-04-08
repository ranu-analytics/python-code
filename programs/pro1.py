import requests
from bs4 import BeautifulSoup
url="https://quotes.toscrape.com/"
r = requests.get(url)
soup = BeautifulSoup(r.text,"html.parser")
quotes =soup.find_all("div", class_="quote")
for quote in quotes:
    text = quote.find("span", class_="text").get_text()
    author = quote.find("small",class_="author").get_text()

print("quote", text)
print("author", author)