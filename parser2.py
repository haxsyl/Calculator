import requests
from bs4 import BeautifulSoup

response = requests.get("https://news.ycombinator.com")
soup = BeautifulSoup(response.text, "html.parser")

titles = soup.find_all("span", class_="titleline")

for i, title in enumerate(titles[:10], 1):
    print(f"{i}. {title.text}")