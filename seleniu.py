from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
# driver = webdriver.Chrome()
from selenium.webdriver.chrome.options import Options
from selenium_stealth import stealth
from seleniumbase import SB
from aiogram.types import BotCommand
from aiogram import Bot,Dispatcher,F
import asyncio
import random 
from db import write_to_json
from db import read_json
from init import bot
import asyncio
from config import token
import requests
from bs4 import BeautifulSoup
def send_message(id,text,bot_token):
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    params = {"chat_id": id,
    "text": text,"parse_mode": "Markdown"
    }

    response = requests.get(url, params=params)
    response.raise_for_status()
    



list_of_chanels=["https://www.youtube.com/@ExileShow","https://www.youtube.com/@QuantumGames","https://www.youtube.com/@t2x2_show","https://www.youtube.com/@t2x2_latest_news","https://www.youtube.com/@CybrixNarezki"]

user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.6200.0 Safari/537.36"
with SB(uc=True, browser="chrome",do_not_track=True,user_data_dir="user_data",undetected=True,headless=False,agent=user_agent) as sb:
    sb.open(random.choice(list_of_chanels))
    sleep(random.uniform(10.2,11.4))
    while True:
        polzovatel = read_json("database.json")
        for user in polzovatel:
            if user["notification_active"] == True:

                    print(user["tg_id"])
                    for chanel in user["channels"]:
                        print(chanel)


                    
                        sb.open(chanel["link"])
                        soup = BeautifulSoup(sb.get_page_source(), features="html.parser")
                        title = soup.find(['title']).text
                        if title == "404 Not Found":
                            print("иф")
                            user["channels"].remove(chanel)
                            write_to_json(what_write=polzovatel,where_write="database.json")
                           
                        
                        else:
                        # срабатывает если нормальный канал
                            print("елсе")
                            sleep(random.uniform(1.2,3.62))
                            sb.click("#tabsContent > yt-tab-group-shape > div.tabGroupShapeTabs > yt-tab-shape:nth-child(2)")
                            sleep(random.uniform(1.2,3.62))
                            video_title = sb.find_element("#content > yt-lockup-view-model > div > div > yt-lockup-metadata-view-model > div.ytLockupMetadataViewModelTextContainer > h3 > a > span")
                            video_url = sb.get_attribute("#content > yt-lockup-view-model > div > div > yt-lockup-metadata-view-model > div.ytLockupMetadataViewModelTextContainer > h3 > a", "href")
                            print(video_url)
                            if video_title.text == chanel["last_video_name"]:
                                # проверка на налличие новых видео
                                print(f"у {chanel} нет новых видео")
                            else:
                                # если есть новые видео
                                print(user["Chat_Id"],chanel,video_title.text)
                                name_of_chanel = chanel["link"].split("@")[1]
                                tekst = f"На канале [{name_of_chanel}]({chanel['link']}) \nНовое видео **{video_title.text}** \n\n{video_url}"
                                send_message(id=user['Chat_Id'],text=tekst, bot_token=token)
                                chanel["last_video_name"] = video_title.text
                                write_to_json(what_write=polzovatel,where_write="database.json")
                            sleep(random.uniform(3.4,5.21))
                        

