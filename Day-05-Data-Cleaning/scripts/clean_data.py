import pandas as pd

df = pd.read_csv('../data/raw_data.csv')
print("Data loaded successfully")
print(df.head())

if 'age' in df.columns:
    df['age'] = df['age'].fillna(df['age'].median())

if 'gender' in df.columns:
    df['gender'] = df['gender'].fillna(df['gender'].mode()[0])


if 'quantity' in df.columns and 'price' in df.columns:
    df['total_value'] = df['quantity'] * df['price']

if 'order_date' in df.columns:
    df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
    df['order_month'] = df['order_date'].dt.month

df.to_csv('../outputs/cleaned_data.csv', index=False)
print("Cleaned data saved successfully")
