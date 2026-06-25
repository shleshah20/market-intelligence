from loguru import logger
import sys

logger.remove()

logger.add(
    sys.stdout,
    level="INFO",
    colorize=True
)

logger.add(
    "logs/scraper.log",
    rotation="10 MB",
    retention="5 days",
    level="DEBUG"
)