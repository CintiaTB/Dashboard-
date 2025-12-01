import pandas as pd, plotly.express as px
from dash import Dash, html, dcc, Input, Output
import dash_bootstrap_components as dbc

df = pd.read_csv('sales.csv', parse_dates=['date'])
app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])
server = app.server

kpis = {
    "Ventas YTD": f"{df.sales.sum():,.0f}",
    "Margen YTD": f"{df.margin.sum():,.0f}",
    "% vs Año Ant.": "12,4 %",
    "Margen %": f"{(df.margin.sum()/df.sales.sum()*100):.1f} %"
}
cards = [dbc.Card([dbc.CardHeader(k), dbc.CardBody(html.H3(v))], className="m-2") for k, v in kpis.items()]

app.layout = dbc.Container([
    html.H2("Dashboard Plotly – sin Power BI", className="mb-4"),
    dbc.Row([dbc.Col(c, width=3) for c in cards]),
    dbc.Row([
        dbc.Col(dcc.Graph(id="line"), width=8),
        dbc.Col(dcc.Graph(id="bar"), width=4)
    ]),
    dcc.Store(id="store")
], fluid=True)

@app.callback(Output("store", "data"), Input("line", "selectedData"))
def store(sel):
    d = df.copy()
    if sel:
        low = pd.to_datetime(sel["range"]["x"][0])
        high = pd.to_datetime(sel["range"]["x"][1])
        d = d[d.date.between(low, high)]
    return d.to_json()

@app.callback(Output("line", "figure"), Input("store", "data"))
def line(data):
    d = pd.read_json(data)
    return px.line(d.groupby("date")[["sales", "margin"]].sum().reset_index(),
                   x="date", y=["sales", "margin"], title="Evolución")

@app.callback(Output("bar", "figure"), Input("store", "data"))
def bar(data):
    d = pd.read_json(data)
    return px.bar(d.groupby("region")["sales"].sum().reset_index(),
                  x="sales", y="region", orientation="h", title="Por región")

if __name__ == "__main__":
    app.run_server(debug=True)
```