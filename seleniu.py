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

user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.6200.0 Safari/537.36"
with SB(uc=True, browser="chrome",do_not_track=True,user_data_dir="user_data",undetected=True,headless=False,agent=user_agent) as sb:
    while True:
        polzovatel = read_json("database.json")
        for user in polzovatel:
                print(user["tg_id"])
                for chanel in user["channels"]:
                    print(chanel)


                    sb.open(chanel["link"])
                    sleep(random.uniform(1.2,3.62))
                    sb.click("#tabsContent > yt-tab-group-shape > div.tabGroupShapeTabs > yt-tab-shape:nth-child(2)")
                    video_title = sb.find_element("#video-title")
                    
                    if video_title.text == chanel["last_video_name"]:
                        print(f"у {chanel} нет новых видео")
                    else:
                        print(f"у канала {chanel} новое видео под названием {video_title.text}")
                        chanel["last_video_name"] = video_title.text
                        write_to_json(what_write=polzovatel,where_write="database.json")
                    sleep(random.uniform(3.4,5.21))

    

