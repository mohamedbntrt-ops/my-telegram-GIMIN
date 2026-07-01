import telebot
import google.generativeai as genai

# التوكنات الخاصة بك
BOT_TOKEN = "8992316969:AAFg2_qSwViin4JwZcDeNXVhuHEdaaRjaEM"
API_KEY = "AIzaSyAQAb8RN6K_gbZgt0AfPVKWT8lPHwtEg2cAfhooNV3r1sQd-RfJiw"

# إعداد البوت و الـ AI
bot = telebot.TeleBot(BOT_TOKEN)
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-pro')

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "مرحباً! أنا بوت ذكاء اصطناعي جاهز لمساعدتك. اسألني أي شيء!")

@bot.message_handler(func=lambda message: True)
def chat_ai(message):
    try:
        # إرسال النص لـ Gemini
        response = model.generate_content(message.text)
        bot.reply_to(message, response.text)
    except Exception as e:
        bot.reply_to(message, f"❌ حدث خطأ: {e}")

bot.polling(none_stop=True)
