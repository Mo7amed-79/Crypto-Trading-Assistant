from app.services.telegram_client import TelegramClient


def notify(signal):
    tc = TelegramClient()
    message = f"Signal: {signal['action']} (confidence: {signal.get('confidence')})\nReason: {signal.get('reason')}"
    tc.send_message(message)
