from aiogram.types import ReplyKeyboardMarkup,KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton




# # main_menu = ReplyKeyboardMarkup(resize_keyboard=True, keyboard = [
# # [KeyboardButton(text=("start/stop_all")),KeyboardButton(text=("chanels"))],



# ])




notiflication_alerts = InlineKeyboardMarkup(inline_keyboard= [
    [
        InlineKeyboardButton(text="start/stop_all", callback_data="Получать уведомления")
    ],
    [
        InlineKeyboardButton(text="watch_channels", callback_data="watch_channels"),
    ],
    [
        InlineKeyboardButton(text="add_chanel", callback_data="add_chanel"), InlineKeyboardButton(text="remove_channel", callback_data="remove_channel")
    ],

    
])


def genering_klaviatura(chanels):
    list = []
    for chanel_name in chanels:
        list.append([
            InlineKeyboardButton(text= chanel_name, callback_data=f"watch_{chanel_name}")
        ])
    list.append([
        InlineKeyboardButton(text="назад",callback_data= "back_to_main_menu" )
    ])
    test = InlineKeyboardMarkup(inline_keyboard = list)
    
    return test


Remove_channel = InlineKeyboardMarkup(inline_keyboard= [
    [
        InlineKeyboardButton(text="удалить канал", callback_data="remove_channel")
    ],
    [
        InlineKeyboardButton(text="назад", callback_data="back_to_menu")
    ]

    
])