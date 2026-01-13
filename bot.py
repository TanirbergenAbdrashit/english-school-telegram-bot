import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from openai import OpenAI
import config

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Initialize DeepSeek client
deepseek_client = OpenAI(
    api_key=config.DEEPSEEK_API_KEY,
    base_url=config.DEEPSEEK_BASE_URL
)

# Store conversation history for each user
user_conversations = {}


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle the /start command."""
    user_id = update.effective_user.id
    
    # Reset conversation history for this user
    user_conversations[user_id] = [
        {"role": "system", "content": config.SYSTEM_PROMPT}
    ]
    
    # Get greeting from AI
    try:
        response = deepseek_client.chat.completions.create(
            model=config.DEEPSEEK_MODEL,
            messages=user_conversations[user_id] + [
                {"role": "user", "content": "/start"}
            ],
            stream=False
        )
        
        greeting = response.choices[0].message.content
        user_conversations[user_id].append({"role": "assistant", "content": greeting})
        
        await update.message.reply_text(greeting)
        
    except Exception as e:
        logger.error(f"Error in start_command: {e}")
        await update.message.reply_text(
            "Здравствуйте! 👋\n"
            "Я виртуальный помощник школы английского языка.\n"
            "С радостью помогу подобрать подходящий курс."
        )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle the /help command."""
    help_text = (
        "🤖 Команды бота:\n\n"
        "/start - Начать диалог с ботом\n"
        "/help - Показать это сообщение\n"
        "/reset - Сбросить историю диалога\n\n"
        "Просто напишите ваш вопрос, и я с радостью помогу!"
    )
    await update.message.reply_text(help_text)


async def reset_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle the /reset command."""
    user_id = update.effective_user.id
    
    # Reset conversation history
    user_conversations[user_id] = [
        {"role": "system", "content": config.SYSTEM_PROMPT}
    ]
    
    await update.message.reply_text(
        "История диалога сброшена. Начнем сначала! 🙂"
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle user messages."""
    user_id = update.effective_user.id
    user_message = update.message.text
    
    # Initialize conversation history if not exists
    if user_id not in user_conversations:
        user_conversations[user_id] = [
            {"role": "system", "content": config.SYSTEM_PROMPT}
        ]
    
    # Add user message to history
    user_conversations[user_id].append({"role": "user", "content": user_message})
    
    try:
        # Get AI response
        response = deepseek_client.chat.completions.create(
            model=config.DEEPSEEK_MODEL,
            messages=user_conversations[user_id],
            stream=False
        )
        
        ai_response = response.choices[0].message.content
        
        # Add AI response to history
        user_conversations[user_id].append({"role": "assistant", "content": ai_response})
        
        # Send response to user
        await update.message.reply_text(ai_response)
        
    except Exception as e:
        logger.error(f"Error in handle_message: {e}")
        await update.message.reply_text(
            "Извините, произошла ошибка. Пожалуйста, попробуйте еще раз."
        )


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle errors."""
    logger.error(f"Update {update} caused error {context.error}")


def main():
    """Start the bot."""
    # Check if tokens are configured
    if not config.TELEGRAM_BOT_TOKEN:
        logger.error("TELEGRAM_BOT_TOKEN is not set. Please configure .env file.")
        return
    
    if not config.DEEPSEEK_API_KEY:
        logger.error("DEEPSEEK_API_KEY is not set. Please configure .env file.")
        return
    
    # Create application
    application = Application.builder().token(config.TELEGRAM_BOT_TOKEN).build()
    
    # Add handlers
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("reset", reset_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Add error handler
    application.add_error_handler(error_handler)
    
    # Start the bot
    logger.info("Bot is starting...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()
