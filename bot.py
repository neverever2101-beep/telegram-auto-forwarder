import os
from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("9151598380:AAEpgmcraln4jIe0251e4-uxXsW6yin-maw")
SOURCE_ID = int(os.getenv("2278163868"))
DEST_ID = int(os.getenv("3812814530"))

async def forward_post(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    message = update.channel_post

    if message and message.chat_id == SOURCE_ID:
        await context.bot.copy_message(
            chat_id=DEST_ID,
            from_chat_id=SOURCE_ID,
            message_id=message.message_id
        )

app = Application.builder().token(TOKEN).build()

app.add_handler(
    MessageHandler(filters.ALL, forward_post)
)

app.run_polling(
    allowed_updates=["channel_post"]
)
