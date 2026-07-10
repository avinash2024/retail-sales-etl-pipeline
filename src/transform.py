from logger import logger

def transform_data(df):

    logger.info("Transformation started.")

    print("Transforming data...")

    df["OrderDate"] = df["OrderDate"].astype("datetime64[ns]")

    df["Revenue"] = df["Quantity"] * df["Price"]

    df = df.sort_values("OrderDate")

    logger.info("Transformation completed.")

    print("Transformation completed.")

    return df