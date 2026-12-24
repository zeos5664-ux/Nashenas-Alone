import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.environ["BOT_TOKEN"]
ADMIN_ID = int(os.environ["ADMIN_ID"])

# ارتباط پیام‌ها برای پاسخ ناشناس
message_map = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🖤 به ناشناس Alone خوش اومدی!\n\n"
        "پیامت رو بفرست تا به صورت ناشناس منتقل بشه."
    )

async def receive_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    message = update.message

    if user.id == ADMIN_ID:
        if message.reply_to_message:
            target_id = message_map.get(
                message.reply_to_message.message_id
            )

            if target_id:
                await context.bot.copy_message(
                    chat_id=target_id,
                    from_chat_id=ADMIN_ID,
                    message_id=message.message_id
                )
                await message.reply_text("✅ پیام ناشناس ارسال شد.")
        return

    copied = await context.bot.copy_message(
        chat_id=ADMIN_ID,
        from_chat_id=user.id,
        message_id=message.message_id
    )

    message_map[copied.message_id] = user.id

    await message.reply_text(
        "✅ پیامت با موفقیت و به صورت ناشناس ارسال شد."
    )

async def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.ALL & ~filters.COMMAND, receive_message)
    )

    print("Anonymous Alone is running!")
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await app.updater.idle()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
