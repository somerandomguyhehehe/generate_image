from config import token
import telebot
import os
from main import api
bot = telebot.TeleBot(token)

@bot.message_handler(commands=['start'])
def start_handler(message):
    bot.send_message(message.chat.id, 'Hello! I am an AI image generator bot. Enter your prompt, and I will generate you an image.')

@bot.message_handler(func = lambda message: True)
def photo_message(message):
    prompt = message.text
    file_path = api.download_image(prompt)
    with open(file_path, 'rb') as photo:
        bot.send_document(message.chat.id, photo)

bot.polling()