import os
import telebot
from dotenv import load_dotenv


def main():
    load_dotenv()
    token = os.getenv("BOT_TOKEN")

    if not token:
        print("Помилка: токен не знайдено у файлі .env!")
        return

    bot = telebot.TeleBot(token)

    @bot.message_handler(commands=["start"])
    def send_welcome(message):
        bot.reply_to(message, "Привіт! Я ехо-бот. Напиши мені повідомлення, і я його повторю.")

    @bot.message_handler(func=lambda message: True)
    def echo_message(message):
        bot.send_message(message.chat.id, message.text)

    print("Бот запущений! Натисни червоний квадрат для зупинки.")
    bot.infinity_polling()


if __name__ == "__main__":
    main()