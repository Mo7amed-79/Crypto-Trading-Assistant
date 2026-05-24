import logging
from app.tasks.fetch_market import fetch_market
from app.tasks.fetch_news import fetch_news
from app.tasks.process_ai import process_ai
from app.tasks.notify import notify

logger = logging.getLogger(__name__)

class Orchestrator:
    def __init__(self):
        pass

    def run_once(self):
        logger.info('Starting pipeline run')
        market = fetch_market()
        news = fetch_news()
        signal = process_ai(market, news)
        notify(signal)
        logger.info('Pipeline run finished')

    def run_loop(self):
        # placeholder for scheduler-driven runs
        self.run_once()
