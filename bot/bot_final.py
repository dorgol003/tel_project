import telebot
import base_final as base
import app_api_final as app_api
import media_bot_final as media_bot

bot = telebot.TeleBot(base.TOKEN)
print('bot created...')

media_bot.register_media_handlers(bot)

#1. start-reply keyboard
@bot.message_handler(commands=['start'])
def say_hello(message):
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = telebot.types.KeyboardButton(text= 'جستجوی فیلم')
    btn2 = telebot.types.KeyboardButton(text= 'فیلم تصادفی')
    btn3 = telebot.types.KeyboardButton(text= 'راهنما')
    markup.add(btn1, btn2, btn3)

    bot.send_message(message.chat.id,
                     text='به بات فیلم خوش آمدید \nیکی از گزینه های زیر را انتخاب کنید:',
                    reply_markup=markup)
    
#2. help-keyboardremove
@bot.message_handler(commands=['help'])
def show_help(message):
    help_text = (
        'راهنمای بات:\n'
        'جستجوی فیلم:نام فیلم را وارد کنید تا نتایج نمایش داده شود\n '
        'فیلم تصادفی:یک فیلم تصادفی نمایش داده میشود\n'
        'راهنما:همین پیام\n'
        'برای شروع مجدد /start را بزنید'
    )
    markup = telebot.types.ReplyKeyboardRemove()
    bot.send_message(message.chat.id, text=help_text, reply_markup=markup)

#3.About
@bot.message_handler(commands=['about'])
def show_about(message):
    bot.send_message(message.chat.id,
                     text='این بات برای پروژه درسی ساخته شده است.\n' \
                     'منبع داده:moviesapi.ir\n' \
                     'ساخته شده با python-telegram-bot')

#4.movie search
@bot.message_handler(func=lambda message: message.text == 'جستجوی فیلم')
def ask_movie_name(message):
    msg = bot.send_message(message.chat.id, text='لطفا نام فیلم مورد نظر را وارد کنید:')
    bot.register_next_step_handler(msg, search_movie)

def search_movie(message):
    try:
        movie_name = message.text
        result = app_api.get_movie_info_by_name(movie_name) 

        if result == 'ERROR':
            bot.send_message(message.chat.id, text='فیلمی با این نام پیدا نشد دوباره تلاش کنید')
            return

        title, country, year, imdb_rate = result

        markup = telebot.types.InlineKeyboardMarkup()
        btn = telebot.types.InlineKeyboardButton(
            text=f'{title} ({year})',
            callback_data=f'movie_{title}'
        )
        markup.add(btn)

        bot.send_message(message.chat.id,
                         text=f'نتیجه پیدا شد:\n{title} ({year})',
                         reply_markup=markup)
    except Exception as e:
        bot.send_message(message.chat.id, text=f'خطا در جستوجو: {str(e)}')

#5.inline button
@bot.callback_query_handler(func=lambda call:call.data.startswith('movie_'))
def show_movie_details(call):

    try:
        movie_title = call.data.replace('movie_','')
        result = app_api.get_movie_info_by_name(movie_title)

        if result == 'ERROR':
            bot.answer_callback_query(call.id, text='اطلاعات پیدا نشد')
            return
        title, country, year, imdb_rate = result

        details = (
            f'عنوان:{title}\n'
            f'سال ساخت:{year}\n'
            f'کشور:{country}\n'
            f'امتیاز IMDB:{imdb_rate}'
        )
        bot.edit_message_text(chat_id=call.message.chat.id,
                              message_id=call.message.message_id,
                              text=details)
        
        bot.answer_callback_query(call.id)
    
    except Exception as e:
        bot.answer_callback_query(call.id, text=f'خطا: {str(e)}')

#6.فیلم تصادفی
@bot.message_handler(func=lambda message: message.text == 'فیلم تصادفی')
def random_movie(message):
    import random
    try:
        all_movies = app_api.get_all_movies_from_db()   # ← تابع جدید
        
        if all_movies == 'ERROR' or not all_movies:
            bot.send_message(message.chat.id, text='دیتابیس خالیه! اول فیلم اضافه کنید.')
            return
        movie = random.choice(all_movies)
        title = movie.get('title', 'نامشخص')
        year = movie.get('year', 'نامشخص')
        country = movie.get('country', 'نامشخص')
        imdb_rate = movie.get('imdb_rating', 'نامشخص')        
        
        title, country, year, imdb_rate = result
        
        text = (
            f'فیلم تصادفی:\n'
            f'عنوان: {title}\n'
            f'سال: {year}\n'
            f'کشور: {country}\n'
            f'IMDb: {imdb_rate}'
        )
        bot.send_message(message.chat.id, text=text)
    
    except Exception as e:
        bot.send_message(message.chat.id, text=f'خطا: {str(e)}')

#7.راهنما از منو       
@bot.message_handler(func=lambda message: message.text == 'راهنما')
def help_from_menu(message):
    show_help(message)

#8.هندل پیام های ناشناس 
@bot.message_handler(func=lambda message: True)
def unknown_message(message):
    bot.send_message(message.chat.id, 
                     text='متوجه نشدم! از منوی زیر انتخاب کنید یا /start را بزنید.')

if __name__ == '__main__':
    bot.infinity_polling()