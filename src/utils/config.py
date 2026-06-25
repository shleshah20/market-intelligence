from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DATA = BASE_DIR / "data" / "raw"
PROCESSED_DATA = BASE_DIR / "data" / "processed"
LOG_DIR = BASE_DIR / "logs"

RAW_DATA.mkdir(parents=True, exist_ok=True)
PROCESSED_DATA.mkdir(parents=True, exist_ok=True)
LOG_DIR.mkdir(parents=True, exist_ok=True)

MAX_TWEETS = 2000

DATA_DIR = BASE_DIR / "data"

RAW_DIR = DATA_DIR / "raw"

PROCESSED_DIR = DATA_DIR / "processed"

REPORT_DIR = BASE_DIR / "reports"

LOG_DIR = BASE_DIR / "logs"

FIGURE_DIR = REPORT_DIR / "figures"
JSON_DIR = REPORT_DIR / "json"


WORKERS = 4

BATCH_SIZE = 500

HASHTAGS = [
    "#nifty50",
    "#sensex",
    "#banknifty",
    "#intraday"
]

for directory in [
    RAW_DIR,
    PROCESSED_DIR,
    REPORT_DIR,
    FIGURE_DIR,
    JSON_DIR,
    LOG_DIR
]:
    directory.mkdir(parents=True, exist_ok=True)