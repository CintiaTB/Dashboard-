import pandas as pd, plotly.express as px, streamlit as st

st.set_page_config(page_title="Dashboard Ventas", layout="wide")
df = pd.read_csv("sales.csv", parse_dates=["date"])

kpis = {
    "Ventas YTD": f"{df.sales.sum():,.0f}",
    "Margen YTD": f"{df.margin.sum():,.0f}",
    "% vs Año Ant.": "12,4 %",
    "Margen %": f"{(df.margin.sum()/df.sales.sum()*100):.1f} %"
}
c1, c2, c3, c4 = st.columns(4)
for k, v in kpis.items():
    c = [c1, c2, c3, c4][list(kpis).index(k)]
    c.metric(k, v)

date_rng = st.date_input("Rango", [df.date.min(), df.date.max()])
dff = df[df.date.between(*date_rng)]

col1, col2 = st.columns([3, 2])
with col1:
    line = dff.groupby("date")[["sales", "margin"]].sum().reset_index()
    st.plotly_chart(px.line(line, x="date", y=["sales", "margin"]), use_container_width=True)
with col2:
    bar = dff.groupby("region")["sales"].sum().reset_index()
    st.plotly_chart(px.bar(bar, x="sales", y="region", orientation="h"), use_container_width=True)

csv = dff.to_csv(index=False)
st.download_button("Descargar CSV filtrado", csv, "ventas_filtrado.csv")
```

3) requirements.txt  

```
dash==2.14.1
streamlit==1.28.2
pandas==2.1.3
plotly==5.18.0
gunicorn==21.2.0
```