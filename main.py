import os
import time
import requests
from bs4 import BeautifulSoup
import telegram

# Nuskaito aplinkos kintamuosius
TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]
URL = os.environ["AUTOPLIUS_URL"]
INTERVAL = int(os.environ.get("POLL_INTERVAL", 60))  # Kas kiek sekundžių tikrina

bot = telegram.Bot(token=TOKEN)
last_seen = ""

while True:
    try:
        response = requests.get(URL)
        soup = BeautifulSoup(response.text, "html.parser")
        first_listing = soup.find("a", class_="announcement-title")
        if first_listing:
            link = "https://autoplius.lt" + first_listing["href"]
            if link != last_seen:
                last_seen = link
                bot.send_message(chat_id=CHAT_ID, text=f"Naujas skelbimas: {link}")
    except Exception as e:
        print("Klaida:", e)

    time.sleep(INTERVAL)
