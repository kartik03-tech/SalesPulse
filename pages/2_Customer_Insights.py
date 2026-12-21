import streamlit as st, plotly.express as px
from utils.common import *
style(); df=load(); d=filters(df); st.title("👥 Customer Insights")
if d.empty: st.warning("No matching records."); st.stop()
c=d.groupby(["Customer_ID","Segment"],as_index=False).agg(Orders=("Order_ID","nunique"),Revenue=("Sales","sum"))
repeat=(c.Orders>1).sum(); a,b,c1=st.columns(3); a.metric("Customers",len(c)); b.metric("Repeat customers",int(repeat)); c1.metric("Repeat rate",f"{repeat/max(len(c),1):.1%}")
g=d.groupby("Segment",as_index=False).Sales.sum(); fig=px.pie(g,names="Segment",values="Sales",hole=.55,template="plotly_dark"); st.plotly_chart(fig,use_container_width=True)
st.subheader("Top customers"); st.dataframe(c.sort_values("Revenue",ascending=False).head(20),use_container_width=True,hide_index=True)
