import os
import telebot
import requests

bot = telebot.TeleBot(os.environ['TELEGRAM_BOT_TOKEN'])
weather_api_key = os.environ['OPENWEATHER_API_KEY']


@bot.message_handler(commands=["weather"])
def send_weather(message):
    parts = message.text.split()
    if len(parts) > 1:
        city = " ".join(parts[1:])
    else:
        city = "New York"  # Default city, change as needed
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={weather_api_key}&units=metric"
    response = requests.get(url)
    data = response.json()
    if data["cod"] == 200:
        weather = data["weather"][0]["description"]
        temperature = data["main"]["temp"]
        bot.reply_to(
            message,
            f"The weather in {city} is {weather} with a temperature of {temperature}°C.",
        )
    else:
        bot.reply_to(message, f"Sorry, I couldn't find weather information for {city}.")


bot.infinity_polling()
