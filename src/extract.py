import pandas as pd
from config import RAW_DATA_FILE
from logger import logger

def extract_data():
    logger.info("Extract started.")

    print("Reading raw sales data...")

    df = pd.read_csv(RAW_DATA_FILE)

    logger.info(f"Loaded {len(df)} records.")

    print(f"Loaded {len(df)} records.")

    return df