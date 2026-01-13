# English School Telegram Bot 🤖

AI-powered Telegram bot for an English language school using DeepSeek API. The bot helps users find suitable English courses, answers questions, and guides them toward booking trial lessons.

## Features

- 🗣️ Bilingual support (Russian and Kazakh)
- 🤖 AI-powered conversations using DeepSeek API
- 💬 Context-aware dialogue management
- 📚 Course recommendations based on user needs
- 🎯 Non-intrusive approach to lead generation
- 📝 Conversation history per user

## Prerequisites

- Python 3.8 or higher
- Telegram Bot Token (from @BotFather)
- DeepSeek API Key

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd english-school-telegram-bot
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure environment variables:**
   - Copy `.env.example` to `.env`:
     ```bash
     copy .env.example .env
     ```
   - Edit `.env` file and add your tokens:
     ```
     TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
     DEEPSEEK_API_KEY=your_deepseek_api_key_here
     ```

## Usage

1. **Start the bot:**
   ```bash
   python bot.py
   ```

2. **Bot commands:**
   - `/start` - Start a conversation with the bot
   - `/help` - Show available commands
   - `/reset` - Reset conversation history

3. **Interact with the bot:**
   - Open Telegram and search for your bot
   - Send `/start` to begin
   - Ask questions in Russian or Kazakh
   - The bot will help you find suitable English courses

## Project Structure

```
english-school-telegram-bot/
├── bot.py              # Main bot implementation
├── config.py           # Configuration and system prompt
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variables template
├── .env                # Your actual environment variables (not in git)
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## Configuration

The bot's behavior is defined in `config.py` through the `SYSTEM_PROMPT`. Key aspects:

- **Languages**: Russian and Kazakh
- **Style**: Friendly, professional, non-pushy
- **Goal**: Help users find courses and guide them to trial lessons
- **Message format**: Short (1-5 sentences), mobile-friendly

## API Information

### DeepSeek API
- Base URL: `https://api.deepseek.com`
- Model: `deepseek-chat`
- Compatible with OpenAI SDK

### Telegram Bot API
- Uses `python-telegram-bot` library (v20.7)
- Polling mode for receiving updates

## Troubleshooting

**Bot not responding:**
- Check if `.env` file exists and contains valid tokens
- Verify the bot is running without errors
- Check your internet connection

**API errors:**
- Verify DeepSeek API key is valid
- Check API rate limits
- Review logs for specific error messages

**Import errors:**
- Make sure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

## Development

To modify the bot's behavior:
1. Edit the `SYSTEM_PROMPT` in `config.py`
2. Modify handlers in `bot.py` as needed
3. Test changes before deploying

## License

This project is created for educational purposes.

## Support

For questions or issues, please contact the development team.
