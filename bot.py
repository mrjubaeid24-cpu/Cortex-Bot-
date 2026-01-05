import telebot
from telebot import types

API_TOKEN = '8331407175:AAHHGnG-LZEvoAfdejyxGXqW7Uv9VZplqKw'
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    dashboard_text = (
        "╔════════════════════════╗\n"
        "      👑 𝐙𝐔𝐁𝐀𝐘𝐄𝐑 𝐂𝐎𝐑𝐓𝐄𝐗 👑\n"
        "╚════════════════════════╝\n"
        " 🌑 ᴛʜᴇ ᴍᴀꜱᴛᴇʀ ᴏꜰ ᴅɪɢɪᴛᴀʟ ꜱʜᴀᴅᴏᴡꜱ\n"
        " 🛡️ ᴛʜᴇ ꜱɪʟᴇɴᴛ ɢᴜᴀʀᴅɪᴀɴ ᴏꜰ ᴍɪɢʀᴀɴᴛꜱ\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "✨ ꜱʏꜱᴛᴇᴍ: 🛡️ ᴇɴᴄʀʏᴘᴛᴇᴅ & ᴀᴄᴛɪᴠᴇ ✅\n"
        "👤 ᴀᴅᴍɪɴ:  " + message.from_user.first_name + "\n"
        "📡 ꜱᴛᴀᴛᴜꜱ: ⚡ ʜɪɢʜ ᴘᴇʀꜰᴏʀᴍᴀɴᴄᴇ\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "          🌌 ᴄᴏɴᴛʀᴏʟ ᴘᴀɴᴇʟ 🌌\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━"
    )
    
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn1 = types.InlineKeyboardButton("👁️‍🗨️ LIVE CAMERA", callback_data='cam')
    btn2 = types.InlineKeyboardButton("🎙️ AUDIO BUG", callback_data='audio')
    btn3 = types.InlineKeyboardButton("📍 TRACK LOCATION", callback_data='loc')
    btn4 = types.InlineKeyboardButton("💬 SOCIAL SPY", callback_data='social')
    btn5 = types.InlineKeyboardButton("🖼️ GALLERY ACCESS", callback_data='gallery')
    btn6 = types.InlineKeyboardButton("📱 DEVICE INFO", callback_data='info')
    
    markup.add(btn1, btn2, btn3, btn4, btn5, btn6)
    bot.reply_to(message, dashboard_text, reply_markup=markup, parse_mode='Markdown')

bot.infinity_polling()
