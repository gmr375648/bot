import sys
import subprocess

# auto install telebot if not installed
try:
    import telebot
except ModuleNotFoundError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pyTelegramBotAPI"])
    import telebot

TOKEN = "8002325002:AAHrqoqiGO4iBgyTZo2b0M_Btf4cmu8rYAw"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start_message(message):
    bot.reply_to(message, "Hello! Bot is running 🤖")

@bot.message_handler(func=lambda message: message.text.lower() == "hello")
def hello_message(message):
    bot.reply_to(message, "Hi there! 👋")

bot.polling()
