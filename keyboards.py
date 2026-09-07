from aiogram.types import ReplyKeyboardMarkup,KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton




# # main_menu = ReplyKeyboardMarkup(resize_keyboard=True, keyboard = [
# # [KeyboardButton(text=("start/stop_all")),KeyboardButton(text=("chanels"))],



# ])




notiflication_alerts_OFF = InlineKeyboardMarkup(inline_keyboard= [
    [
        InlineKeyboardButton(text="🔴 Notifications", callback_data="Получать уведомления")
    ],
    [
        InlineKeyboardButton(text="💬 watch_channels", callback_data="watch_channels"),
    ],
    [
        InlineKeyboardButton(text="➕ add_chanel", callback_data="add_chanel")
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

def Remove_channell(chanel_name):
    return InlineKeyboardMarkup(inline_keyboard= [
    [
        InlineKeyboardButton(text="удалить канал", callback_data=f"remove_{chanel_name}")
    ],
    [
        InlineKeyboardButton(text="назад", callback_data="back_to_menu")
    ]

    
])



notiflication_alerts_ON = InlineKeyboardMarkup(inline_keyboard= [
    [
        InlineKeyboardButton(text="🟢 Notifications", callback_data="Не Получать уведомления")
    ],
    [
        InlineKeyboardButton(text="💬 watch_channels", callback_data="watch_channels"),
    ],
    [
        InlineKeyboardButton(text="➕ add_chanel", callback_data="add_chanel")
    ],

    
])