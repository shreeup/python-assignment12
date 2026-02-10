import plotly.express as px
import plotly.data as pldata
df = pldata.wind(return_type='pandas')

print(df.head(10))
print(df.tail(10))

df['strength'] = df['strength'].str.replace(r'([0-9]+).*', r'\1', regex=True)

# 3. Convert the column to float
df['strength'] = df['strength'].astype(float)

print(df)


fig = px.scatter(df, x="strength", y="frequency", 
                 color="direction",          
                 hover_name="direction",     
                 title="Interactive Scatter Plot of Strength vs Frequency")  

fig.write_html("wind.html")
fig.show()