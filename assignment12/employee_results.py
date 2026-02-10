import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os
from sqlalchemy import DATE

# db_path = "../../db/lesson.db"

# if os.path.exists(db_path):
#     print("The database exists.  Do you want to recreate it (y/n)?")
# else:
#     print("No database...")

# Connect to the database
conn = sqlite3.connect("../db/lesson.db")

# Aggregation with HAVING
query = """
SELECT last_name, SUM(price * quantity) AS revenue FROM employees e JOIN orders o ON e.employee_id = o.employee_id JOIN line_items l ON o.order_id = l.order_id JOIN products p ON l.product_id = p.product_id GROUP BY e.employee_id;
"""

df = pd.read_sql_query(query, conn)

# 3. Create the Bar Chart
# Setting x='last_name' and y='revenue'
df.plot(
    kind='bar', 
    x='last_name', 
    y='revenue', 
    color='teal',
    legend=False
)

# 4. Refine the labels for clarity
plt.title('Total Revenue by Employee')
plt.xlabel('Employee Last Name')
plt.ylabel('Revenue ($)')
plt.xticks(rotation=45) # Tilts labels to prevent overlapping
plt.tight_layout()

# 5. Display and Close
plt.show()
conn.close()