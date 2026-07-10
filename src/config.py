from pathlib import Path

# Project Root
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Folders
DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_DIR = PROJECT_ROOT / "output"
LOG_DIR = PROJECT_ROOT / "logs"

# Files
RAW_DATA_FILE = DATA_DIR / "sales_data.csv"
CLEAN_DATA_FILE = OUTPUT_DIR / "clean_sales_data.csv"
SUMMARY_FILE = OUTPUT_DIR / "sales_summary.csv"
DATABASE_FILE = OUTPUT_DIR / "sales.db"
LOG_FILE = LOG_DIR / "pipeline.log"