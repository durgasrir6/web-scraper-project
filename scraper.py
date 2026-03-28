import requests
from bs4 import BeautifulSoup
import csv

# Create CSV file
with open('quotes.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Quote', 'Author'])

    # Loop through multiple pages
    for page in range(1, 6):
        url = f"http://quotes.toscrape.com/page/{page}/"

        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')

        quotes = soup.find_all('span', class_='text')
        authors = soup.find_all('small', class_='author')

        for i in range(len(quotes)):
            quote = quotes[i].text
            author = authors[i].text

            print("Quote:", quote)
            print("Author:", author)
            print("-" * 50)

            writer.writerow([quote, author])

print("Data saved to quotes.csv successfully!")