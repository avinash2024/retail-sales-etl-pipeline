import sqlite3
import pandas as pd
from config import DATABASE_FILE, CLEAN_DATA_FILE, SUMMARY_FILE
from logger import logger

def load_data(df):

    logger.info("Loading started.")

    print("Loading data...")

    # Save cleaned CSV
    df.to_csv(CLEAN_DATA_FILE, index=False)

    # Save to SQLite
    conn = sqlite3.connect(DATABASE_FILE)

    df.to_sql(
        "sales",
        conn,
        if_exists="replace",
        index=False
    )

    # Create summary
    summary = pd.DataFrame({
        "Metric": [
            "Total Orders",
            "Total Revenue",
            "Average Revenue",
            "Highest Sale",
            "Lowest Sale"
        ],
        "Value": [
            len(df),
            df["Revenue"].sum(),
            round(df["Revenue"].mean(), 2),
            df["Revenue"].max(),
            df["Revenue"].min()
        ]
    })

    summary.to_csv(SUMMARY_FILE, index=False)

    conn.close()

    logger.info("Loading completed.")

    print("Data successfully loaded.")
    print("Sales summary created.")

    return df