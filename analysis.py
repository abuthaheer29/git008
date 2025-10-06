import pandas as pd

df = pd.read_csv('data/sales_data.csv')
print('Data loaded successfully!')

total_sales = df['sales'].sum()
print(f'Total sales: {total_sales}')
