from extract import extract_data
from validate import validate_data
from transform import transform_data
from load import load_data

df = extract_data()

df = validate_data(df)

df = transform_data(df)

df = load_data(df)

print(df.head())