import telebot

def register_media_handlers(bot):
    """ثبت هندلرهای media روی بات اصلی"""
    
    @bot.message_handler(commands=['media'])
    def show_media_menu(message):
        markup = telebot.types.InlineKeyboardMarkup(row_width=2)
        photo_offline = telebot.types.InlineKeyboardButton(text='تصویر آفلاین', callback_data='photo_offline')
        photo_online = telebot.types.InlineKeyboardButton(text='تصویر آنلاین', callback_data='photo_online')
        video_offline = telebot.types.InlineKeyboardButton(text='ویدیو آفلاین', callback_data='video_offline')
        video_online = telebot.types.InlineKeyboardButton(text='ویدیو آنلاین', callback_data='video_online')
        document_offline = telebot.types.InlineKeyboardButton(text='فایل آفلاین', callback_data='document_offline')

        markup.add(photo_offline, photo_online, video_offline, video_online, document_offline)
        bot.send_message(message.chat.id, text='یکی از گزینه های زیر را انتخاب کنید', reply_markup=markup)

    @bot.callback_query_handler(func=lambda call: call.data in ['photo_offline', 'photo_online', 'video_offline', 'video_online', 'document_offline'])
    def show_media(call):
        call_id = call.message.chat.id

        if call.data == 'photo_online':
            bot.send_photo(call_id,
                          photo="https://picsum.photos/600/400",
                           caption='تصویر آنلاین اینترنتی')
        if call.data == 'video_offline':
            with open('./media/cat.mp4', 'rb') as video_local:
                bot.send_video(call_id,
                    video=video_local,
                           caption='ویدیو محلی - بچه گربه سفید')
        if call.data == 'video_online':
            bot.send_video(call_id,
                    video="https://sample-videos.com/video123/mp4/720/big_buck_bunny_720p_1mb.mp4",
                           caption='ویدیو اینترنتی آنلاین')

        if call.data == 'photo_offline':
            with open('./media/1041.jpg', 'rb') as photo_local:
                bot.send_photo(call_id,
                               photo=photo_local,
                               caption='تصویر محلی')

        if call.data == 'document_offline':
            with open('./media/doc.pdf', 'rb') as file_local:
                bot.send_document(call_id,
                               document=file_local,
                               caption='فایل محلی')

        bot.answer_callback_query(call.id)