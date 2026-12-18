import telebot
from telebot import types

TOKEN = "AAFc9B-JrvNSy0VA5vD1YhJM_EKMnpxBg0U"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(m):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("📦 Lihat Produk", callback_data="produk"))
    markup.add(types.InlineKeyboardButton("💬 Chat Admin WA", url="https://wa.me/6283120888476"))
    bot.send_message(m.chat.id, "Halo! Selamat datang di Toko Nokos Akmal 🤖\n\nKetik /produk buat cek stok.")

@bot.message_handler(commands=['produk'])
def produk(m):
    bot.send_message(m.chat.id, "📦 STOK READY:\n1. Nokos Indo - 15k\n2. Nokos US - 25k")

@bot.callback_query_handler(func=lambda c: True)
def cb(c):
    if c.data == "produk":
        bot.send_message(c.message.chat.id, "📦 STOK READY:\n1. Nokos Indo - 15k\n2. Nokos US - 25k")

bot.infinity_polling()
