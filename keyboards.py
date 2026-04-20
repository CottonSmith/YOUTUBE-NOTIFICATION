from aiogram.types import ReplyKeyboardMarkup,KeyboardButton




main_menu = ReplyKeyboardMarkup(resize_keyboard=True, keyboard = [
[KeyboardButton(text=("start/stop_all")),KeyboardButton(text=("chanels"))],



])
notiflication_alerts = ReplyKeyboardMarkup(resize_keyboard=True, keyboard = [
[KeyboardButton(text=("watch_channels"))],
[KeyboardButton(text=("add_chanel")) , KeyboardButton(text=("remove_channel"))],
[KeyboardButton(text=("exit_main_menu"))]



])