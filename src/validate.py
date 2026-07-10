from logger import logger

def validate_data(df):

    logger.info("Validation started.")

    print("Validating data...")

    if df.isnull().sum().sum() > 0:
        raise ValueError("Missing values found.")

    if df["OrderID"].duplicated().any():
        raise ValueError("Duplicate Order IDs found.")

    if (df["Quantity"] <= 0).any():
        raise ValueError("Invalid Quantity found.")

    if (df["Price"] <= 0).any():
        raise ValueError("Invalid Price found.")

    logger.info("Validation successful.")

    print("Data validation successful.")

    return df