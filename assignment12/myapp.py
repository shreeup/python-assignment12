from dash import Dash, dcc, html, Input, Output
import plotly.express as px
import pandas as pd

df = px.data.gapminder()

print(df.head(10))
print(df.tail(10))

countries_list = df['country'].unique()
countries_series = pd.Series(countries_list)

dropdown_options = [
    {'label': country, 'value': country} for country in countries_series
]

# 3. Define the default value you want to appear
default_country_code = 'Canada'
# Initialize Dash app
app = Dash(__name__)

# Layout
app.layout = html.Div([
    html.H1("Global GDP Analysis"),
    dcc.Dropdown(
        id='country-dropdown',
        options=dropdown_options,
        value=default_country_code, 
        clearable=False
    ),
    dcc.Graph(id="gdp-growth")
])

# Callback for dynamic updates
@app.callback(
    Output("gdp-growth", "figure"),
    [Input("country-dropdown", "value")]
)
def update_graph(name):

    filtered_df = df[df['country'] == name]
    fig = px.line(filtered_df, x="year", y="gdpPercap", title=f"GDP Per Capita for {name}")
    return fig

# Run the app
if __name__ == "__main__": 
    app.run(debug=True) 