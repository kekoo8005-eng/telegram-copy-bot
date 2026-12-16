
import os
import logging
import requests
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

TOKEN = os.environ["BOT_TOKEN"]

VODAFONE_NUMBER = "01041868527"
INSTAPAY_USER = "keroghaly11@instapay"
INSTAPAY_LINK = "https://ipn.eg/S/keroghaly11/instapay/5ceBMx"

logging.basicConfig(level=logging.INFO)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً بيك ❤️\n"
        "لإنشاء فاتورة دفع اكتب:\n"
        "/pay 250\n\n"
        "استبدل 250 بالمبلغ المطلوب."
    )


async def pay(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text(
            "اكتب المبلغ بالشكل ده:\n/pay 250"
        )
        return

    try:
        amount = float(context.args[0])
        if not amount.is_integer() or not 1 <= amount <= 100000:
            raise ValueError
        amount = int(amount)
    except ValueError:
        await update.message.reply_text("اكتب مبلغ صحيح بالأرقام.")
        return

    vodafone_code = f"*9*7*{VODAFONE_NUMBER}*{amount}#"

    keyboard = [
        [
            InlineKeyboardButton(
                "📱 نسخ كود فودافون كاش",
                copy_text={"text": vodafone_code}
            )
        ],
        [
            InlineKeyboardButton(
                "📋 نسخ عنوان إنستا باي",
                copy_text={"text": INSTAPAY_USER}
            )
        ],
        [
            InlineKeyboardButton(
                "🔗 فتح رابط إنستا باي",
                url=INSTAPAY_LINK
            )
        ]
    ]

    message = (
        "💳 تفاصيل الدفع\n"
        "━━━━━━━━━━━━━━\n"
        f"💰 المبلغ المطلوب: {amount} جنيه\n\n"
        "1️⃣ فودافون كاش\n"
        f"رقم المحفظة: {VODAFONE_NUMBER}\n"
        f"كود التحويل: {vodafone_code}\n\n"
        "2️⃣ إنستا باي\n"
        f"عنوان الدفع: {INSTAPAY_USER}\n\n"
        "━━━━━━━━━━━━━━\n"
        "اختر طريقة الدفع المناسبة ليك من الأزرار بالأسفل."
    )

    await update.message.reply_text(
        message,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("pay", pay))

    app.run_polling()


if __name__ == "__main__":
    main()
