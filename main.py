import os
import logging
from telegram import Bot
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger

# --- Configuration ---
# Your bot token from BotFather. Render will inject this from an environment variable.
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
# Your personal Telegram Chat ID. The bot will send messages here.
# Instructions to find this are in the deployment steps below.
TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')

# Your motivational message
MOTIVATION_MESSAGE = "⏰ Reminder: Don't procrastinate! You have a goal to achieve in 2026. Stay focused and take one step forward now!"

# --- Bot Logic ---
bot = Bot(token=TELEGRAM_BOT_TOKEN)
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

def send_motivation():
    """Sends the motivational message to the specified chat."""
    try:
        bot.send_message(chat_id=TELEGRAM_CHAT_ID, text=MOTIVATION_MESSAGE)
        logger.info("Motivational message sent!")
    except Exception as e:
        logger.error(f"Failed to send message: {e}")

def start_scheduler():
    """Starts the scheduler to send a message every 30 minutes."""
    scheduler = BackgroundScheduler()
    # Send a message immediately on start (optional, good for testing)
    send_motivation()
    # Schedule the message to be sent every 30 minutes
    scheduler.add_job(
        send_motivation,
        trigger=IntervalTrigger(minutes=30),
        id='motivation_job',
        replace_existing=True
    )
    scheduler.start()
    logger.info("Scheduler started. Messages will be sent every 30 minutes.")
    # Keep the program running
    try:
        # This keeps the main thread alive. For a web service, you would run an app server here.
        # For a Background Worker on Render, this simple loop is sufficient.
        while True:
            pass
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()
        logger.info("Scheduler stopped.")

if __name__ == '__main__':
    # Validate that critical environment variables are set
    if not TELEGRAM_BOT_TOKEN:
        logger.error("The TELEGRAM_BOT_TOKEN environment variable is not set.")
        exit(1)
    if not TELEGRAM_CHAT_ID:
        logger.error("The TELEGRAM_CHAT_ID environment variable is not set.")
        exit(1)
    start_scheduler()
