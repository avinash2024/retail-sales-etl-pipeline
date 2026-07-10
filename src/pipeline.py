from extract import extract_data
from validate import validate_data
from transform import transform_data
from load import load_data


def run_pipeline():
    """
    Execute the complete ETL pipeline.
    """

    print("=" * 50)
    print("Retail Sales ETL Pipeline Started")
    print("=" * 50)

    df = extract_data()

    df = validate_data(df)

    df = transform_data(df)

    load_data(df)

    print("=" * 50)
    print("Pipeline completed successfully!")
    print("=" * 50)


if __name__ == "__main__":
    run_pipeline()