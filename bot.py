import telebot
from telebot import types

# তোমার বটের টোকেন
API_TOKEN = '8331407175:AAHHGnG-LZEvoAfdejyxGXqW7Uv9VZplqKw'
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start', 'menu'])
def send_welcome(message):
    dashboard_text = (
        "┌───────────────────┐\n"
        "│    👑  <b>ZUBAYER CORTEX</b>  👑    │\n"
        "├───────────────────┤\n"
        "│ 👤 <b>MASTER:</b> DIGITAL SHADOWS │\n"
        "│ 🛡️ <b>STATUS:</b> HIGH PERFORMANCE │\n"
        "└───────────────────┘\n\n"
        "🚀 <i>Elite Monitoring System Active...</i>"
    )
    
    markup = types.InlineKeyboardMarkup(row_width=2)
    
    # তোমার চাওয়া ২৫টি অ্যাডভান্স ফাংশন
    buttons = [
        types.InlineKeyboardButton("📸 Live Camera", callback_data='cam'),
        types.InlineKeyboardButton("🎙️ Audio Record", callback_data='audio'),
        types.InlineKeyboardButton("📍 Live Location", callback_data='loc'),
        types.InlineKeyboardButton("⌨️ Keylogger", callback_data='key'),
        types.InlineKeyboardButton("📩 SMS Spy", callback_data='sms'),
        types.InlineKeyboardButton("🖼️ Gallery Access", callback_data='gallery'),
        types.InlineKeyboardButton("📞 Call Logs", callback_data='calls'),
        types.InlineKeyboardButton("📂 File Manager", callback_data='files'),
        types.InlineKeyboardButton("📱 Contact List", callback_data='contacts'),
        types.InlineKeyboardButton("🎤 Call Record", callback_data='call_rec'),
        types.InlineKeyboardButton("📺 Screen Live", callback_data='screen'),
        types.InlineKeyboardButton("🔔 Notifications", callback_data='notif'),
        types.InlineKeyboardButton("🔕 Phone Lock", callback_data='lock'),
        types.InlineKeyboardButton("📢 Play Alarm", callback_data='alarm'),
        types.InlineKeyboardButton("🌐 Browser Hist", callback_data='hist'),
        types.InlineKeyboardButton("👻 Hidden Icon", callback_data='hide'),
        types.InlineKeyboardButton("🛡️ Anti-Uninstall", callback_data='anti')
    ]
    
    markup.add(*buttons)
    bot.send_message(message.chat.id, dashboard_text, reply_markup=markup, parse_mode='HTML')

bot.infinity_polling()
