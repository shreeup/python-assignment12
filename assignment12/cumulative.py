import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect to the database
conn = sqlite3.connect("../db/lesson.db")

query = """
SELECT o.order_id, SUM(p.price * l.quantity) AS total_price
FROM orders o 
JOIN line_items l ON o.order_id = l.order_id 
JOIN products p ON l.product_id = p.product_id 
GROUP BY o.order_id 
ORDER BY o.order_id;
"""

df = pd.read_sql_query(query, conn)

# Calculate cumulative revenue
# Note: df['total_price'].cumsum() is the more efficient 'Pandas' way!
def cumulative(row):
   totals_above = df['total_price'][0:row.name+1]
   return totals_above.sum()

# df['cumulative'] = df.apply(cumulative, axis=1)
df['cumulative'] = df['total_price'].cumsum()

# Plotting: x is order_id, y is the new cumulative column
df.plot(
    kind='line', 
    x='order_id', 
    y='cumulative', 
    marker='o', 
    color='teal',
    legend=True
)

plt.title('Cumulative Revenue Growth')
plt.xlabel('Order ID')
plt.ylabel('Cumulative Revenue ($)')
plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()

plt.show()
conn.close()
