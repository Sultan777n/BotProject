# import telebot
# import webbrowser
# from telebot import types
# import sqlite3
#
#
# bot = telebot.TeleBot('7130512506:AAFfzemfHxVDxEJcXqs6OPYbbGduws_7dOY')
# name = ''
#
# @bot.message_handler(commands=['start'])
# def start(message):
#     conn = sqlite3.connect('uxui.sql')
#     cur = conn.cursor()
#
#     cur.execute('CREATE TABLE IF NOT EXISTS users (id int auto_increment primary key, name varchar(50), pass varchar(50))')
#     conn.commit()  #commit установка, создание, обновление, удаление база данных
#     cur.close()
#     conn.close()
#
#     bot.send_message(message.chat.id, 'Привет, сейчас тебя зарегистрируем! Введите ваше имя')
#     bot.register_next_step_handler(message, user_name)
#
# def user_name(message):
#     global name
#     name =message.text.strip()
#     bot.send_message(message.chat.id, ' Введите ваше пароль')
#     bot.register_next_step_handler(message, user_pass)
#
# def user_pass(message):
#     password = message.text.strip()
#
#     conn = sqlite3.connect('uxui.sql')
#     cur = conn.cursor()
#
#     cur.execute("INSERT INTO users (name, pass) VALUES('%s', '%s')" %(name, password))
#     conn.commit()  #f formatirovannyi stroka
#     cur.close()
#     conn.close()
#
#     markup = telebot.types.InlineKeyboardMarkup()
#     markup.add(telebot.types.InlineKeyboardButton('Список пользователей', callback_data='users'))
#     bot.send_message(message.chat.id, 'Пользователь зарегистрован!', reply_markup=markup)
#
#
# @bot.callback_query_handler(func=lambda call: True)
# def callback(call):
#     conn = sqlite3.connect('uxui.sql')
#     cur = conn.cursor()
#
#     cur.execute('SELECT * FROM users ')
#     users = cur.fetchall()    #fetchall() function - вернет нам все найденные записи
#
#     info = ''
#     for el in users:
#         info += f'Name: {el[1]}, password: {el[2]}\n'
#
#     cur.close()
#     conn.close()
#
#     bot.send_message(call.message.chat.id, info)

#    markup =types.ReplyKeyboardMarkup()
#   btn1 = types.KeyboardButton('Перейти на сайт')
#    markup.row(btn1)
 #   btn2 = types.KeyboardButton('Удалить фото')
  #  btn3 = types.KeyboardButton('Изменить текст')
   # markup.row(btn2, btn3)
    #file = open('./photo.jpg', 'rb')   #rb формат для чтения
   # bot.send_photo(message.chat.id, file, reply_markup=markup)
    #bot.send_audio(message.chat.id, file, reply_markup=markup) Format mp3
    #bot.send_video(message.chat.id, file, reply_markup=markup) Format mp4

    # bot.send_message(message.chat.id, 'Привет', reply_markup=markup)
    #bot.register_next_step_handler(message, on_click)

# def on_click(message):
#     if message.text == 'Перейти на сайт':
#         bot.send_message(message.chat.id, 'Website is open')
#     elif message.text == 'Удалить фото':
#         bot.send_message(message.chat.id, 'Deleted')
#
#
#
#
# @bot.message_handler(commands=['site', 'website'])
# def site(message):
#     webbrowser.open('https://narxoz.edu.kz/')
#
# @bot.message_handler(commands=['start','main','hello'])
# def main(message):
#     bot.send_message(message.chat.id,f'Привет, {message.from_user.first_name} {message.from_user.last_name}')
#
#
# @bot.message_handler(commands=['help'])
# def main(message):
#     bot.send_message(message.chat.id,'<b>Help</b> <em><u>information</u></em>', parse_mode='html')
# # тег <b> сделает жирным, тег <em> сделает курсивным, тег <u> сделает подчеркнутым
#
# @bot.message_handler()
# def info(message):
#     if message.text.lower() == 'привет':
#         bot.send_message(message.chat.id, f'Привет, {message.from_user.first_name} {message.from_user.last_name}')
#     elif message.text.lower() == 'id':
#         bot.reply_to(message,f'ID: {message.from_user.id}')
#
#
#
# @bot.message_handler(content_types=['photo'])
# def get_photo(message):
#     markup =types.InlineKeyboardMarkup()
#     btn1 = types.InlineKeyboardButton('Перейти на сайт', url='https://google.com')
#     markup.row(btn1)
#     btn2 = types.InlineKeyboardButton('Удалить фото', callback_data='delete')
#     btn3 = types.InlineKeyboardButton('Изменить текст', callback_data='edit')
#     markup.row(btn2, btn3)
#     bot.reply_to(message,'Какое красивое фото!', reply_markup=markup)
#
#
# @bot.callback_query_handler(func=lambda callback: True)
# def callback_message(callback):
#     if callback.data == 'delete':
#         bot.delete_message(callback.message.chat.id, callback.message.message_id-1)
#     elif callback.data == 'edit':
#         bot.edit_message_text('Edit text', callback.message.chat.id, callback.message.message_id)
#
# bot.polling(non_stop=True)