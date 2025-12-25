import pandas as pd

df = pd.read_json('product_logs.json')

df.to_csv('product_logs.csv', index=False)