# import requests
# from bs4 import BeautifulSoup

# url = 'https://www.example.com'

# response = requests.get(url)

# soup = BeautifulSoup(response.text, 'html.parser')

# print(soup.prettify())

from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup

app = FastAPI()

@app.get("/News")
def get_news():
    url = 'https://indianexpress.com'
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    title = []

    for news in soup.find_all('a', class_='topblockNews__sidebarTitle'):
        title.append(news.text)
    return {"news": title}