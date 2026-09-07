from aiogram.types import BotCommand
from aiogram import Bot,Dispatcher,F
import asyncio
import random 
from aiogram.types import CallbackQuery
from keyboards import notiflication_alerts_ON
from keyboards import notiflication_alerts_OFF
from keyboards import genering_klaviatura
from keyboards import Remove_channell
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from db import write_to_json
from db import read_json
from init import bot
from aiogram.types import Message






class States(StatesGroup):
    waiting_chanell = State()
    waiting_chanell_remove = State()








disp = Dispatcher()

@disp.message(F.text=="/start")
async def  start(messege): 
    print(messege)
    user = {"tg_id": messege.from_user.id,"channels": [],"notification_active": True,"Chat_Id": messege.chat.id, "temp_messages": [] }
    x = "No"
    read = read_json("database.json")
 
    for i in read:


        if i["tg_id"] == messege.from_user.id:
            x = "Yes"
            if i["notification_active"]== True:
                keyboard = notiflication_alerts_ON
            else:
                keyboard = notiflication_alerts_OFF
                break
    if x == "No":
        read.append(user)
        keyboard = notiflication_alerts_ON
        
        write_to_json(what_write=read,where_write="database.json")
    # await messege.answer(f"здрасте! {messege.from_user.first_name}",reply_markup=genering_klaviatura(chanels=["sdasda", "ya shas puknu", 'grom']))
    await messege.answer(f"здрасте! {messege.from_user.first_name}",reply_markup=keyboard)


@disp.callback_query(F.data.startswith('remove_'))
async def  start(callback:CallbackQuery, state: FSMContext):
    read = read_json("database.json")
    for i in read:
        if i["tg_id"] ==  callback.from_user.id:
            chanelll_Name = (callback.data.replace("remove_" ,""))
            for chanel in i["channels"]:
                if chanel["link"].replace("https://www.youtube.com/@","") == chanelll_Name:
                    i["channels"].remove(chanel)
                    write_to_json(what_write=read,where_write="database.json")
                    if i["notification_active"] == True:
                        await callback.message.edit_text(f"главное меню",reply_markup=notiflication_alerts_ON)
                    else:
                        await callback.message.edit_text(f"главное меню",reply_markup=notiflication_alerts_OFF)
    # УДАЛЕНИЕ






@disp.callback_query(F.data == "add_chanel")
async def  start(callback:CallbackQuery, state: FSMContext): 
    read = read_json("database.json")
      
    temp_message = await callback.message.answer(f"Введите название канала")
    for i in read:
        if i["tg_id"] == callback.from_user.id:
            i["temp_messages"].append(temp_message.message_id)
            write_to_json(what_write=read,where_write="database.json")
            break

    await state.set_state(States.waiting_chanell)
    
    

@disp.message(States.waiting_chanell)
async def  start(messege: Message, state: FSMContext):
    print("dee")
    spisok_kanalov = []
    read = read_json("database.json")
    if "https://www.youtube.com/@" not in messege.text:
        
        
        temp_message = await messege.answer("ты тут это дурака из меня не делай и давай пиши снова")
        await asyncio.sleep(2)
        await messege.delete()
        for i in read:
            if i["tg_id"] == messege.from_user.id:
                i["temp_messages"].append(temp_message.message_id)
                write_to_json(what_write=read,where_write="database.json")
                break
        return


   
    
   
    
    for i in read:
        

        if i["tg_id"] == messege.from_user.id:
            for kanal in i["channels"]:
                spisok_kanalov.append(kanal["link"])
            if messege.text in spisok_kanalov:
                temp_message = await messege.answer("этот канал уже исть")
                await asyncio.sleep(2)  
                await messege.delete()
                i["temp_messages"].append(temp_message.message_id)
                write_to_json(what_write=read,where_write="database.json")
                return
            else:
                
                i["channels"].append({'link': messege.text, 'last_video_name': ""})
                temp_message = await messege.answer(f"Ваш канал {messege.text} добавлен")

                i["temp_messages"].append(temp_message.message_id)

                for x in i["temp_messages"]:
                    await bot.delete_message(i["Chat_Id"], x)
                i["temp_messages"] = []
                write_to_json(what_write=read,where_write="database.json")
                await state.clear()
                break
                
            
            
        
               
@disp.callback_query(F.data=="watch_channels")
async def  watch_channels(callback:CallbackQuery): 
    users = read_json("database.json")
 
    for user in users:


        if user["tg_id"] == callback.from_user.id:
            
            
            Name = []
            for channel in user["channels"]:
                youtubers_name = channel["link"].split("@")[1]
                Name.append(youtubers_name)
            # await callback.message.answer(f"cписок каналов:",reply_markup=genering_klaviatura(chanels=Name))
            await callback.message.edit_text(f"cписок каналов:",reply_markup=genering_klaviatura(chanels=Name))


@disp.callback_query(F.data=="back_to_main_menu")
async def  watch_channels(callback:CallbackQuery):
    read = read_json("database.json")
    for i in read:
        if i["tg_id"] == callback.from_user.id:
                x = "Yes"
                if i["notification_active"]== True:
                    keyboard = notiflication_alerts_ON
                else:
                    keyboard = notiflication_alerts_OFF
    await callback.message.edit_text(f"главное меню",reply_markup=keyboard)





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

@disp.callback_query(F.data=="Получать уведомления")
async def  watch_channels(callback:CallbackQuery):
    read = read_json("database.json")
 
    for i in read:
        if i["tg_id"] == callback.from_user.id:
           i['notification_active'] = True
           write_to_json(what_write=read,where_write="database.json")
           keyboard = notiflication_alerts_ON
           await callback.message.edit_text(f"главное меню",reply_markup=keyboard)
           break

@disp.callback_query(F.data=="Не Получать уведомления")
async def  watch_channels(callback:CallbackQuery):
    read = read_json("database.json")
    for i in read:
        if i["tg_id"] == callback.from_user.id:
           i['notification_active'] = False
           write_to_json(what_write=read,where_write="database.json")
           keyboard = notiflication_alerts_OFF
           await callback.message.edit_text(f"главное меню",reply_markup=keyboard)
           break

@disp.callback_query(F.data.startswith("watch_"))
async def  start(callback:CallbackQuery, state: FSMContext): 
    await callback.message.edit_text(f"Канал: {callback.data.replace("watch_","")}",reply_markup=Remove_channell(callback.data.replace("watch_","")))


@disp.callback_query(F.data=="back_to_menu")
async def  watch_channels(callback:CallbackQuery):
    users = read_json("database.json")
 
    for user in users:


        if user["tg_id"] == callback.from_user.id:
            
            
            Name = []
            for channel in user["channels"]:
                youtubers_name = channel["link"].split("@")[1]
                Name.append(youtubers_name)
    await callback.message.edit_text(f"ваши каналы",reply_markup=genering_klaviatura(chanels=Name))

async def command_menu(bot):
    comands= [BotCommand(command="/start",description="start bot")                                                                                                      


    ]
    await bot.set_my_commands(comands)


async def main():
    await command_menu(bot=bot)
    await disp.start_polling(bot)



if __name__=="__main__":
    asyncio.run(main())