import telebot
from config import TOKEN
from extensions import CurrencyConverter, APIException

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['start', 'help'])
def send_instructions(message):
    instructions = """
💰 *Конвертер валют*

*Как использовать:*
валюта1 валюта2 количество

*Примеры:*
евро рубль 100 - конвертирует 100 евро в рубли
доллар евро 50 - конвертирует 50 долларов в евро
рубль доллар 5000 - конвертирует 5000 рублей в доллары

*Доступные команды:*
/start, /help - показать эту инструкцию
/values - показать доступные валюты

*Доступные валюты:* рубль, доллар, евро
    """
    bot.send_message(message.chat.id, instructions, parse_mode='Markdown')


@bot.message_handler(commands=['values'])
def send_currencies(message):
    currencies = """
*Доступные валюты:*

• 🇷🇺 *рубль* (руб) - российский рубль
• 🇺🇸 *доллар* (дол, usd) - американский доллар  
• 🇪🇺 *евро* (eur) - евро

*Можно использовать как русские, так и английские названия*
    """
    bot.send_message(message.chat.id, currencies, parse_mode='Markdown')


@bot.message_handler(content_types=['text'])
def convert_currency(message):
    try:
        text = message.text.strip().split()

        if len(text) != 3:
            raise APIException("Неверный формат. Используйте: валюта1 валюта2 количество")

        base, quote, amount = text
        result = CurrencyConverter.get_price(base, quote, amount)

        response = f"💱 *{amount} {base.upper()}* = *{result} {quote.upper()}*"
        bot.send_message(message.chat.id, response, parse_mode='Markdown')

    except APIException as e:
        bot.send_message(message.chat.id, f"❌ *Ошибка:* {e}", parse_mode='Markdown')
    except Exception as e:
        bot.send_message(message.chat.id, f"⚠️ *Произошла неизвестная ошибка:* {e}", parse_mode='Markdown')


if __name__ == '__main__':
    print("Бот запущен...")
    bot.polling(none_stop=True)