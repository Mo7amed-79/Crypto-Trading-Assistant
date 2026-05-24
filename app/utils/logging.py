import logging.config
from app.config.config import CONFIG


def setup_logging():
    try:
        import yaml
        with open('config/logging.yaml') as f:
            cfg = yaml.safe_load(f)
            logging.config.dictConfig(cfg)
    except Exception:
        logging.basicConfig(level=CONFIG.get('logging', {}).get('level', 'INFO'))
