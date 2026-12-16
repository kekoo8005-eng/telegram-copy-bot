
import os
import threading
import logging
from flask import Flask
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    CopyTextButton
)
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.environ["BOT_TOKEN"]

VODAFONE_NUMBER = "01041868527"
INSTAPAY_USER = "keroghaly11@instapay"
INSTAPAY_LINK = "https://ipn.eg/S/keroghaly11/instapay/5ceBMx"

web = Flask(__name__)


@web.route("/")
def home():
    return "Payment bot is running!", 200


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome!\n\n"
        "To create a payment request, send:\n"
        "/pay 250\n\n"
        "Replace 250 with the required amount."
    )


async def pay(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text(
            "Please enter an amount.\nExample: /pay 250"
        )
        return

    try:
        amount = int(context.args[0])
        if amount < 1 or amount > 100000:
            raise ValueError
    except ValueError:
        await update.message.reply_text(
            "Invalid amount. Please enter a whole number."
        )
        return

    vodafone_code = (
        f"*9*7*{VODAFONE_NUMBER}*{amount}#"
    )

    keyboard = [
        [
            InlineKeyboardButton(
                "Copy Vodafone Cash Code",
                copy_text=CopyTextButton(text=vodafone_code)
            )
        ],
        [
            InlineKeyboardButton(
                "Copy InstaPay Address",
                copy_text=CopyTextButton(text=INSTAPAY_USER)
            )
        ],
        [
            InlineKeyboardButton(
                "Open InstaPay",
                url=INSTAPAY_LINK
            )
        ]
    ]

    message = (
        "PAYMENT DETAILS\n"
        "━━━━━━━━━━━━━━━━\n\n"
        f"Amount: {amount} EGP\n\n"
        "1. VODAFONE CASH\n"
        f"Wallet Number: {VODAFONE_NUMBER}\n"
        f"Transfer Code: {vodafone_code}\n\n"
        "2. INSTAPAY\n"
        f"Payment Address: {INSTAPAY_USER}\n\n"
        "━━━━━━━━━━━━━━━━\n"
        "Please select your preferred payment method."
    )

    await update.message.reply_text(
        message,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


def run_bot():
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("pay", pay))
    application.run_polling()


if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    web.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
