import telebot
import requests
# requests bibliotekasy bizge baska bir ssylkaga zapros zhiberip zhane odan otvet aluga komektesedi
import json


bot = telebot.TeleBot('7130512506:AAFfzemfHxVDxEJcXqs6OPYbbGduws_7dOY')
API = '88b586cee58323bff6402930f6e70bae'

bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, 'Привет рад тебя видеть! Напиши назввание города')


@bot.message_handler(content_types=['text'])
def get_weather(message):
    city =message.text.strip().lower()
    res = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API}&units=metric')
    data = json.loads(res.text)
    temp = data["main"]["temp"]
    bot.reply_to(message,f'Сейчас погода: {temp}')

    image = 'sunny.png' if temp > 5.0 else 'grati777.png'
    file = open('./' + image, 'rb')
    bot.send_photo(message.chat.id, file)

# units=metric - pogodany celsida alu ushin
# f - жинақталған жол
#strip - это функция удаляет пробелы до и после самой стороки
#lower - это функция позволяет все превести к нижнему регистру

bot.polling(none_stop=True)