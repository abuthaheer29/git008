import pandas as pd

df = pd.read_csv('data/sales_data.csv')
print("Data loaded successfully!")

total_sales = df['sales'].sum()
total_profit = df['profit'].sum()
profit_margin = (total_profit / total_sales) * 100

print(f"Total Sales: {total_sales}")
print(f"Total Profit: {total_profit}")
print(f"Overall Profit Margin: {profit_margin:.2f}%")
