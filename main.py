
import telebot
from telebot import types

TOKEN = "PUT_NEW_TOKEN_HERE"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("🍎 ابدأ اللعبة", "ℹ️ المساعدة")

    bot.send_message(
        message.chat.id,
        "مرحبا بك في Apple Mines 🍎\nأهلا بك!",
        reply_markup=markup
    )

@bot.message_handler(func=lambda m: m.text == "🍎 ابدأ اللعبة")
def game(message):
    markup = types.InlineKeyboardMarkup(row_width=5)

    for i in range(25):
        markup.add(
            types.InlineKeyboardButton(
                "❔",
                callback_data=f"cell_{i}"
            )
        )

    bot.send_message(
        message.chat.id,
        "اختر خانة من الشبكة 🍎",
        reply_markup=markup
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith("cell_"))
def select_cell(call):
    bot.answer_callback_query(call.id, "اخترت هذه الخانة!")
    bot.send_message(call.message.chat.id, "هذه نسخة تجريبية فقط.")

@bot.message_handler(func=lambda m: m.text == "ℹ️ المساعدة")
def help(message):
    bot.send_message(
        message.chat.id,
        "بوت Apple Mines التجريبي 🍎"
    )

print("Apple Mines started")
bot.infinity_polling()
