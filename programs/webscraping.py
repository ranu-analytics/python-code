import requests
from bs4 import BeautifulSoup

base_url = "https://quotes.toscrape.com/page/{}/"

page = 1
all_data = []

while True:
    url = base_url.format(page)
    r = requests.get(url)

    soup = BeautifulSoup(r.text, "html.parser")
    quotes = soup.find_all("div", class_="quote")

    # stop when no quotes found
    if not quotes:
        break

    for quote in quotes:
        text = quote.find("span", class_="text").get_text()
        author = quote.find("small", class_="author").get_text()

        print("Quote:", text)
        print("Author:", author)
        print("-" * 50)

        # storing data
        all_data.append({
            "quote": text,
            "author": author
        })

    page += 1

print("\nTotal Quotes:", len(all_data))