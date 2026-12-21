import streamlit as st
from utils.common import *
style(); df=load(); d=filters(df); st.title("🔎 Data Explorer")
q=st.text_input("Search order, customer, product, city or state")
if q: d=d[d.astype(str).apply(lambda x:x.str.contains(q,case=False,na=False)).any(axis=1)]
st.write(f"{len(d):,} records"); st.dataframe(d,use_container_width=True,hide_index=True)
st.download_button("Download filtered CSV",d.to_csv(index=False).encode(), "salespulse_filtered.csv","text/csv")
