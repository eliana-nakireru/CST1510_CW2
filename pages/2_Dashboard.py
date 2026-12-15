"""My question about the data: Which continent has the highest 
cases that ended in death?"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()

st.title("Dashboard")
st.caption("If you would like to group and measure the data, use the sidebar. The question at the bottom looks at death rates by continent.")
conn = connect_database()
df = get_all_records(conn)
conn.close()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()
all_data = df.copy()    # Table for the question below

# choose what to look at
text_columns = list(df.select_dtypes(exclude="number").columns)
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]

category = st.sidebar.selectbox("Group by (text column)", text_columns)
value = st.sidebar.selectbox("Measure (number column)", number_columns)

# filter
choices = sorted(df[category].dropna().unique())
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default=choices)
df = df[df[category].isin(chosen)].dropna(subset=[value])

if df.empty:
    st.warning("No rows match these filters.")
    st.stop()

# headline numbers
c1, c2, c3 = st.columns(3)
c1.metric("Rows", f"{len(df):,}")
c2.metric(f"Average {value}", f"{df[value].mean():,.0f}")
c3.metric(f"Highest {value}", f"{df[value].max():,.0f}")

# charts
left, right = st.columns(2)
left.subheader(f"Rows per {category}")
left.bar_chart(df[category].value_counts())
right.subheader(f"Average {value} per {category}")
right.bar_chart(df.groupby(category)[value].mean())

st.subheader(f"Every row: {value}")
st.line_chart(df[value].reset_index(drop=True))


# Question about the data
st.divider()         
st.header("Question:")
st.subheader("Which continent has the highest cases that ended in death?")
totals = all_data.groupby("continent")[["cases", "deaths"]].sum()
rate = totals["deaths"] / totals["cases"] * 100
st.bar_chart(rate.sort_values(ascending=False), color="#ffb6c1")
st.caption("Deaths as a percentage of cases, per continent.")