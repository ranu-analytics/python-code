import requests
from bs4 import BeautifulSoup

base_url = "https://quotes.toscrape.com/page/{}/"

all_data = []
page = 1

while True:
    url = base_url.format(page)
    r = requests.get(url)

    if r.status_code != 200:
        break

    soup = BeautifulSoup(r.text, "html.parser")
    quotes = soup.find_all("div", class_="quote")

    # Stop when no quotes found
    if not quotes:
        break

    for quote in quotes:
        text = quote.find("span", class_="text").get_text()
        author = quote.find("small", class_="author").get_text()
        tags = [tag.get_text() for tag in quote.find_all("a", class_="tag")]

        all_data.append({
            "quote": text,
            "author": author,
            "tags": ", ".join(tags)
        })

    print(f"Page {page} scraped ✅")
    page += 1

# Print total data
print(f"\nTotal Quotes: {len(all_data)}")

# Show sample
for item in all_data[:5]:
    print(item)