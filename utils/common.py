import streamlit as st, pandas as pd
from pathlib import Path
@st.cache_data
def load():
 return pd.read_csv(Path(__file__).resolve().parents[1]/"data"/"sales_data.csv",parse_dates=["Order_Date"])
def style():
 st.markdown("""<style>
 .stApp{background:radial-gradient(circle at 10% 0%,#172554 0,#0b1120 40%,#080d18 100%);color:#e5edf7}
 [data-testid="stSidebar"]{background:#0d1526;border-right:1px solid #263a56}
 .block-container{max-width:1500px;padding-top:2rem}
 .kpi{background:linear-gradient(145deg,#17243a,#101a2b);border:1px solid #263a56;border-radius:14px;padding:15px;min-height:100px}
 .kpi small{color:#94a3b8;letter-spacing:1px;font-weight:700}.kpi h2{color:#f8fafc;margin:.4rem 0}
 </style>""",unsafe_allow_html=True)
def filters(df):
 st.sidebar.title("🎛️ SalesPulse")
 dates=st.sidebar.date_input("Order date range",(df.Order_Date.min().date(),df.Order_Date.max().date()))
 if not isinstance(dates,tuple) or len(dates)!=2: dates=(df.Order_Date.min().date(),df.Order_Date.max().date())
 d=df[(df.Order_Date.dt.date>=dates[0])&(df.Order_Date.dt.date<=dates[1])]
 for col in ["Region","Category","Segment"]:
  opts=sorted(df[col].unique()); selected=st.sidebar.multiselect(col,opts,default=opts)
  d=d[d[col].isin(selected)]
 return d
