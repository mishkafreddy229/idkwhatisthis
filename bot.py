from config import *
from datetime import datetime
import telebot, time

bot = telebot.TeleBot(TOKEN)

now = datetime.now()

current_time = now.strftime("%H:%M:%S")

# Handle '/start' and '/help'
@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, """\
type /time\
""")


# Handle all other messages with content_type 'text' (content_types defaults to ['text'])

@bot.message_handler(commands=['time'])
def send_time(message):
    now = datetime.now()
    current_time = now.strftime("%H:%M:%S")
    bot.send_message(message.chat.id, f"Текущее время: {current_time}")
    
bot.infinity_polling()