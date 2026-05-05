import requests
from bs4 import BeautifulSoup
import string
import os

base_url = "https://www.nature.com"

def page_processing(page, article_type):
    url = f"https://www.nature.com/nature/articles?sort=PubDate&year=2020&page={page}"
    os.mkdir(f"Page_{page}")
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    articles = soup.find_all('article')
    data = [(article.find('a').text, article.find("a")['href']) for article in articles if article.find('span', {"data-test": "article.type"}).text.strip() == article_type]
    if not data:
        return
    titles, links = zip(*data)
    for title, link in zip(titles, links):
        file_name = "".join(char for char in title if char not in string.punctuation)
        file_name = file_name.replace(" ", "_")
        link = base_url + link
        response_article = requests.get(link)
        soup_article = BeautifulSoup(response_article.text, 'html.parser')
        content = soup_article.find('p', {"class": "article__teaser"})
        file = open(f"Page_{page}/{file_name}.txt", "w", encoding="utf-8")
        with file as f:
            f.write(content.text)

num_pages = int(input())
article_type = input()
for page in range(1, num_pages+1):
    page_processing(page, article_type)
print("Saved all articles.")

# file = open("source.html", "wb")
# if response.status_code == 200:
#     with file as f:
#         file.write(response.text.encode())
#     print("Content saved")
# else:
#     print(f"The URL returned {response.status_code}")

# print(titles)
# print(links)
