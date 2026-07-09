import json
from bs4 import BeautifulSoup
import requests
query = input("Enter what type of news your are interested:")
url = f"https://newsapi.org/v2/everything?q={query}&sortBy=publishedAt&apiKey=c7c4755f10434fb2b34a6879fa6ec387"
r = requests.get(url)
news = json.loads(r.text)
print(news)
for article in news['articles']:
    print(article['title'])
    print(article['description'])
    print("-----------------------------------------------------------------------------------------")