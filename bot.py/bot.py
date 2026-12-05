import telebot
import os
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# هنا سيقرأ البوت التوكن من إعدادات Koyeb لاحقاً
TOKEN = os.getenv('TOKEN', 'ضع_التوكن_هنا_ان_لم_تضبطه_في_Koyeb')
bot = telebot.TeleBot(TOKEN)

def get_main_menu():
    markup = InlineKeyboardMarkup()
    markup.row(InlineKeyboardButton("📂 ملفات مواقع", callback_data="files"), InlineKeyboardButton("👤 بحث عن مستخدم", callback_data="search_user"))
    markup.row(InlineKeyboardButton("💻 إنشاء الحساب", callback_data="create_acc"), InlineKeyboardButton("📧 إيميل وهمي", callback_data="fake_email"))
    markup.row(InlineKeyboardButton("📱 معلومات IP", callback_data="ip_info"), InlineKeyboardButton("📖 فك حظر واتساب", callback_data="unban_wa"))
    markup.row(InlineKeyboardButton("🌀 بلاغات تيك توك", callback_data="tiktok_reports"), InlineKeyboardButton("👨‍💻 كيف تصبح هكر", callback_data="become_hacker"))
    markup.row(InlineKeyboardButton("😂 نكتة", callback_data="joke"), InlineKeyboardButton("⚜️ زخرفة", callback_data="decoration"))
    markup.row(InlineKeyboardButton("☑️ لعبة XO", callback_data="xo_game"), InlineKeyboardButton("🎰 عجلة الحظ", callback_data="lucky_wheel"))
    markup.row(InlineKeyboardButton("🚧 هجوم على موقع", callback_data="site_attack"))
    markup.row(InlineKeyboardButton("☑️ ابدأ اللعب", callback_data="start_play"), InlineKeyboardButton("🎨 صورة AI", callback_data="ai_image"))
    markup.row(InlineKeyboardButton("📘 شرح النظام", callback_data="system_explain"), InlineKeyboardButton("⚠️ التعليمات", callback_data="instructions"))
    markup.row(InlineKeyboardButton("⭐ تقييم البوت", callback_data="rate_bot"))
    return markup

def get_second_menu():
    markup = InlineKeyboardMarkup()
    markup.row(InlineKeyboardButton("🛠️ إنشاء فيروس", callback_data="virus"), InlineKeyboardButton("💻 الأجهزة المخترقة", callback_data="hacked_devices"))
    markup.row(InlineKeyboardButton("👁️ صفحات تصيد", callback_data="phishing"))
    markup.row(InlineKeyboardButton("📸 اختراق الكاميرا", callback_data="camera"), InlineKeyboardButton("⚠️ تلقيم روابط", callback_data="links"))
    markup.row(InlineKeyboardButton("🎤 تسجيل صوت", callback_data="voice"), InlineKeyboardButton("📍 اختراق الموقع", callback_data="site_hack"))
    markup.row(InlineKeyboardButton("📋 سحب الحافظة", callback_data="clipboard"), InlineKeyboardButton("☠️ نطاقات فرعية", callback_data="subdomains"))
    markup.row(InlineKeyboardButton("🔍 فحص السيرفر", callback_data="server_scan"))
    markup.row(InlineKeyboardButton("📺 بث التلفزيون", callback_data="tv"), InlineKeyboardButton("🔓 كلمة مرور", callback_data="password"))
    markup.row(InlineKeyboardButton("☎️ اتصال وهمي", callback_data="fake_call"), InlineKeyboardButton("👾 أدوات اختراق", callback_data="hack_tools"))
    markup.row(InlineKeyboardButton("📂 ملفات مواقع", callback_data="files"), InlineKeyboardButton("👤 بحث عن مستخدم", callback_data="search_user"))
    return markup

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id, "اختر القسم الذي تريده من الأسفل:", reply_markup=get_main_menu())

@bot.message_handler(commands=['menu2'])
def send_second_menu(message):
    bot.send_message(message.chat.id, "🔴 اختر القسم الذي تريده من الأسفل:", reply_markup=get_second_menu())

@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    try:
        bot.answer_callback_query(call.id, text=f"تم اختيار: {call.data}")
        if call.data == "site_attack":
            bot.edit_message_text("🔴 اختر القسم الذي تريده من الأسفل:", call.message.chat.id, call.message.message_id, reply_markup=get_second_menu())
        else:
            bot.send_message(call.message.chat.id, f"أنت ضغطت على: {call.data}")
    except Exception as e:
        print(e)

print("البوت يعمل...")
bot.infinity_polling()
