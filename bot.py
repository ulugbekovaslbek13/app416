# Ishga tushirishdan oldin: pip install pyTelegramBotAPI
import telebot

# BotFather'dan olingan tokenni shu yerga qo'yasan
BOT_TOKEN = "BOT_TOKENINGNI_YOZ"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def welcome(message):
    user_name = message.from_user.first_name
    bot.reply_to(message, f"👋 Salom, {user_name}! \n🤖 Kiber-bot muvaffaqiyatli ishga tushdi!")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    # Nima yozsang, o'shani qaytaradi (Echo)
    bot.reply_to(message, f"Siz yozdingiz: {message.text}")

print("🤖 Bot ishlamoqda...")
bot.infinity_polling()