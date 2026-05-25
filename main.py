from aiogram.types import BotCommand
from aiogram import Bot,Dispatcher,F
import asyncio
import random 
from keyboards import main_menu
from keyboards import notiflication_alerts
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from db import write_to_json
from db import read_json
from init import bot






class States(StatesGroup):
    waiting_chanell = State()
    waiting_chanell_remove = State()








disp = Dispatcher()

@disp.message(F.text=="/start")
async def  start(messege): 
    print(messege)
    user = {"tg_id": messege.from_user.id,"channels": [],"notification_active": True,"Chat_Id": messege.chat.id}
    x = "No"
    read = read_json("database.json")
 
    for i in read:


        if i["tg_id"] == messege.from_user.id:
            x = "Yes"
    if x == "No":
        read.append(user)
        write_to_json(what_write=read,where_write="database.json")
    await messege.answer(f"здрасте! {messege.from_user.first_name} {messege.from_user.last_name}",reply_markup=main_menu)

@disp.message(F.text=="chanels")
async def  start(messege): 
    print(messege)
    await messege.answer(f"вы зашли в меню бота", reply_markup=notiflication_alerts)

@disp.message(F.text=="exit_main_menu")
async def  start(messege): 
    print(messege)
    await messege.answer(f"вы вышли в главное меню", reply_markup=main_menu)






@disp.message(F.text=="add_chanel")
async def  start(messege, state: FSMContext): 
    print(messege)
    await messege.answer(f"Введите название канала")
    await state.set_state(States.waiting_chanell)
    

@disp.message(States.waiting_chanell)
async def process_age(messege, state: FSMContext):
    if "https://www.youtube.com/@" not in messege.text:
        await messege.answer("ты тут это дурака из меня не делай и давай пиши снова")
        return


    await messege.answer(f"Ваш канал {messege.text} добавлен")
    await state.clear()
    read = read_json("database.json")
 
    for i in read:
        

        if i["tg_id"] == messege.from_user.id:
            
            i["channels"].append({'link': messege.text, 'last_video_name': ""})
            break
    write_to_json(what_write=read,where_write="database.json")

@disp.message(F.text=="watch_channels")
async def  watch(messege): 
    print(messege)
    users = read_json("database.json")
 
    for user in users:


        if user["tg_id"] == messege.from_user.id:
            
            
            Name = "*Ваши каналы:*\n\n "
            for channel in user["channels"]:
                Name = (f"{Name}- `{channel["link"]}`\n")
            print(Name)
            await messege.answer(str(Name), 
            parse_mode="Markdown")

@disp.message(F.text=="remove_channel")
async def  remove(messege, state: FSMContext): 
    print(messege)
    users = read_json("database.json")
 
    for user in users:


        if user["tg_id"] == messege.from_user.id:
            
            
            Name = "*Ваши каналы:*\n\n"
            for channel in user["channels"]:
                Name = (f"{Name}- `{channel["link"]}`\n")
            print(Name)
            await messege.answer(str(Name)+"\n" + "введите название канала",
            parse_mode="Markdown" )
            await state.set_state(States.waiting_chanell_remove)


@disp.message(States.waiting_chanell_remove)
async def process_age(messege, state: FSMContext):

    await messege.answer(f"Ваш канал {messege.text} удален")
    await state.clear()
    read = read_json("database.json")
 
    for i in read:


        if i["tg_id"] == messege.from_user.id:
            for chanel in i["channels"]:
                if chanel["link"] == messege.text:
                    i["channels"].remove(chanel)
            break
    write_to_json(what_write=read,where_write="database.json")
    await watch(messege=messege)

@disp.message(F.text=="start/stop_all")
async def  start(messege): 
    read = read_json("database.json")
 
    for i in read:
        if i["tg_id"] == messege.from_user.id:
           i['notification_active'] = not i['notification_active']
           if i['notification_active'] == True:
            await messege.answer(f"уведомления включены")
           else:
            await messege.answer(f"уведомления выключены")
           write_to_json(what_write=read,where_write="database.json")


async def command_menu(bot):
    comands= [BotCommand(command="/start",description="start bot")                                                                                                      


    ]
    await bot.set_my_commands(comands)


async def main():
    await command_menu(bot=bot)
    await disp.start_polling(bot)



if __name__=="__main__":
    asyncio.run(main())