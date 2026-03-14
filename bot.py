import telebot

TOKEN = "8550731069:AAHH4rBqy2WpXENZ6XFt7WgxAN6x8loEJx4"
ADMIN_ID = 8132676438  # আপনার Telegram ID

bot = telebot.TeleBot(TOKEN)

user_orders = {}

# Start
@bot.message_handler(commands=['start'])
def start(message):
    text = """
🛒 AVAILABLE PRODUCTS

1️⃣ DRIP CLIENT
2️⃣ HG CHITE
3️⃣ PATO TEAM
4️⃣ IOS FLUORITE

Select product:
"""
    bot.send_message(message.chat.id, text)

# Products
@bot.message_handler(func=lambda m: m.text == "DRIP CLIENT")
def drip(message):
    bot.send_message(message.chat.id, """
🛒 DRIP CLIENT APK MOD

1 Day : 90 INR
3 Days : 200 INR
7 Days : 350 INR
15 Days : 600 INR
30 Days : 900 INR

Send payment then screenshot.
""")

@bot.message_handler(func=lambda m: m.text == "HG CHITE")
def hg(message):
    bot.send_message(message.chat.id, """
HG CHITE PRICE

1 Day : 150 INR
7 Days : 350 INR
10 Days : 400 INR
30 Days : 750 INR

Send payment screenshot.
""")

@bot.message_handler(func=lambda m: m.text == "PATO TEAM")
def pato(message):
    bot.send_message(message.chat.id, """
PATO TEAM PRICE

7 DAYS - 559 Rs brutal
7 DAYS - 499 Rs safe
""")

@bot.message_handler(func=lambda m: m.text == "IOS FLUORITE")
def ios(message):
    bot.send_message(message.chat.id, """
IOS FLUORITE PRICE

1 Day - 399 Rs
7 Days - 1420 Rs
30 Days - 2200 Rs
""")

# Screenshot
@bot.message_handler(content_types=['photo'])
def payment(message):

    user_orders[message.from_user.id] = message.photo[-1].file_id

    bot.send_message(message.chat.id,"✅ Screenshot received. Waiting for admin approval.")

    bot.send_photo(
        ADMIN_ID,
        message.photo[-1].file_id,
        caption=f"New Payment\nUser ID: {message.from_user.id}"
    )

# Approve command
@bot.message_handler(commands=['approve'])
def approve(message):

    if message.from_user.id != ADMIN_ID:
        return

    try:
        user_id = int(message.text.split()[1])

        bot.send_message(user_id,
        """
✅ PAYMENT APPROVED

Here is your key:

KEY: DRIP-93847-KEY
""")

        bot.send_message(message.chat.id,"Approved")

    except:
        bot.send_message(message.chat.id,"Usage: /approve userid")

# Reject command
@bot.message_handler(commands=['reject'])
def reject(message):

    if message.from_user.id != ADMIN_ID:
        return

    try:
        user_id = int(message.text.split()[1])

        bot.send_message(user_id,"❌ Payment rejected.")

        bot.send_message(message.chat.id,"Rejected")

    except:
        bot.send_message(message.chat.id,"Usage: /reject userid")

bot.infinity_polling()