import requests
from bs4 import BeautifulSoup
import time

BOT_TOKEN = "8907816097:AAESFrzIrcHQt2XNSG6TNt1SmsFeTAzDG44"
CHAT_ID = "-5216953155"

KEYWORDS = ["삼다수"]

sent = set()

def send(msg):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.get(url, params={
        "chat_id": CHAT_ID,
        "text": msg
    })

while True:
    r = requests.get("https://www.fmkorea.com/hotdeal")
    soup = BeautifulSoup(r.text, "html.parser")

    titles = soup.select("h3.hotdeal_var8 > a")

    for t in titles:
        title = t.text.strip()
        link = "https://www.fmkorea.com" + t["href"]

        if link in sent:
            continue

        if any(k.lower() in title.lower() for k in KEYWORDS):
            send(f"{title}\n{link}")
            sent.add(link)

    time.sleep(30)