import streamlit as st, plotly.express as px
from utils.common import *
style(); df=load(); d=filters(df); st.title("🌎 Regional Analytics")
if d.empty: st.warning("No matching records."); st.stop()
g=d.groupby("Region",as_index=False).agg(Revenue=("Sales","sum"),Profit=("Profit","sum"),Orders=("Order_ID","nunique"))
fig=px.bar(g,x="Region",y="Revenue",color="Profit",template="plotly_dark",color_continuous_scale="Teal"); st.plotly_chart(fig,use_container_width=True)
s=d.groupby(["Region","State"],as_index=False).Sales.sum()
fig=px.treemap(s,path=["Region","State"],values="Sales",color="Sales",template="plotly_dark"); st.plotly_chart(fig,use_container_width=True)
st.dataframe(g,use_container_width=True,hide_index=True)
