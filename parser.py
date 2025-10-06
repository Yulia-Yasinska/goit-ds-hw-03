import requests
from bs4 import BeautifulSoup
import json

url = 'https://quotes.toscrape.com/'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'lxml')

quotes = soup.find_all('span', class_='text')
authors = soup.find_all('small', class_='author')
tags_divs = soup.find_all('div', class_='tags')

json_quotes = []
json_authors = {}

for i in range(len(quotes)):
    quote_text = quotes[i].text.strip()
    author_name = authors[i].text.strip()
    tagsforquote = tags_divs[i].find_all('a', class_='tag')
    tags = [t.text for t in tagsforquote]

    json_quotes.append({
        "tags": tags,
        "author": author_name,
        "quote": quote_text
    })

    if author_name not in json_authors:
        author_href = soup.find_all('div', class_='quote')[i].find('a')['href']
        author_link = url.rstrip('/') + author_href
        author_page = requests.get(author_link)
        author_soup = BeautifulSoup(author_page.text, 'html.parser')

        fullname = author_soup.find('h3', class_='author-title').text.strip()
        born_date = author_soup.find('span', class_='author-born-date').text.strip()
        born_location = author_soup.find('span', class_='author-born-location').text.strip()
        description = author_soup.find('div', class_='author-description').text.strip()

        json_authors[author_name] = {
            "fullname": fullname,
            "born_date": born_date,
            "born_location": born_location,
            "description": description
        }


with open('quotes.json', 'w', encoding='utf-8') as f:
    json.dump(json_quotes, f, ensure_ascii=False, indent=2)

with open('authors.json', 'w', encoding='utf-8') as f:
    json.dump(list(json_authors.values()), f, ensure_ascii=False, indent=2)

