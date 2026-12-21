import streamlit as st, plotly.express as px
from utils.common import *
style(); df=load(); d=filters(df); st.title("📦 Product Performance")
if d.empty: st.warning("No matching records."); st.stop()
a,b,c=st.columns(3); a.metric("Units sold",f"{d.Quantity.sum():,}"); b.metric("Products",d.Product_Name.nunique()); c.metric("Avg discount",f"{d.Discount.mean():.1%}")
g=d.groupby("Category",as_index=False).agg(Revenue=("Sales","sum"),Profit=("Profit","sum"))
fig=px.bar(g,x="Category",y="Revenue",color="Profit",template="plotly_dark",color_continuous_scale="Teal"); st.plotly_chart(fig,use_container_width=True)
p=d.groupby("Product_Name",as_index=False).agg(Revenue=("Sales","sum"),Profit=("Profit","sum"),Units=("Quantity","sum")).sort_values("Revenue",ascending=False).head(15)
st.subheader("Top products"); st.dataframe(p,use_container_width=True,hide_index=True)
