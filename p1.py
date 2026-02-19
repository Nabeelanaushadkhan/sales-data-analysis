import pandas as pd

df = pd.read_csv('sales.csv')

# Create Total Sales column
df['Total Sales'] = df['Price'] * df['Quantity']

# Show first 5 rows
print(df.head())
df['Total Sales'].sum()

df.sort_values(by='Total Sales', ascending=False).head(3)
df.groupby('Category')['Total Sales'].sum()

import matplotlib.pyplot as plt

df.groupby('Category')['Total Sales'].sum().plot(kind='bar')
plt.title('Sales by Category')
plt.show()