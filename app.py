import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

st.set_page_config(page_title="Road Accident Dashboard", page_icon="🚦", layout="wide")

st.title("🚦 Malakand Road Accident Analysis")
st.caption("Synthetic practice data for Malakand Division, 2023–2025 — not official accident statistics.")

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
TIMES = ["Morning", "Afternoon", "Evening", "Night", "Unknown"]


@st.cache_data
def load():
    from data_assessment import load_raw
    from data_cleaning import clean
    return clean(load_raw())


df = load()

# ---------- Sidebar slicers ----------
st.sidebar.header("Filters")
st.sidebar.caption("Khali filter ka matlab: sab shamil hain.")
filters = [("District", "district", sorted(df.district.unique())),
           ("Vehicle Type", "vehicle_type", sorted(df.vehicle_type.unique())),
           ("Time of Day", "time_of_day", TIMES),
           ("Year", "year", sorted(df.year.unique().tolist())),
           ("Month", "month_name", MONTHS),
           ("Day", "day_name", DAYS),
           ("Day Type", "day_type", ["Weekday", "Weekend"])]


def clear():
    for _, col, _ in filters:
        st.session_state[col] = []


data = df
for label, col, options in filters:
    picked = st.sidebar.multiselect(label, options, key=col, placeholder="All")
    if picked:
        data = data[data[col].isin(picked)]
st.sidebar.button("Clear all filters", on_click=clear, width="stretch")

if data.empty:
    st.warning("In filters ke liye koi record nahi. Koi filter hata dein.")
    st.stop()


# ---------- KPIs ----------
def top(col):
    return data[col].value_counts().idxmax()


kpis = [("Total Accidents", f"{len(data):,}"),
        ("Total Injuries", f"{data.injuries.sum():,}"),
        ("Avg Injuries", f"{data.injuries.mean():.2f}"),
        ("Top District", top("district")),
        ("Top Vehicle", top("vehicle_type")),
        ("Peak Time", top("time_of_day"))]
for row in (kpis[:3], kpis[3:]):
    for box, (label, value) in zip(st.columns(3), row):
        box.metric(label, value, border=True)

st.info(f"Showing {len(data):,} of {len(df):,} records ({len(data) / len(df):.1%}). "
        f"Most accidents: {top('district')} district. Busiest month: {top('month_name')}.")


# ---------- Charts ----------
def summary(col, order=None, value=None):
    g = data.groupby(col)
    s = g.size() if value is None else g[value].sum()
    s = s.reindex(order, fill_value=0) if order else s.sort_values(ascending=False)
    return s.rename("count").reset_index()


def show(box, fig, title):
    fig.update_layout(title=title, height=360, margin=dict(l=10, r=10, t=50, b=10),
                      xaxis_title=None, yaxis_title=None)
    box.plotly_chart(fig, width="stretch")


def bar(box, title, col, color, order=None, value=None):
    fig = px.bar(summary(col, order, value), x=col, y="count", text_auto=True,
                 color_discrete_sequence=[color])
    fig.update_xaxes(type="category")
    show(box, fig, title)


a, b = st.columns(2)
bar(a, "Accidents by District", "district", "#1f6f8b")
bar(b, "Accidents by Vehicle Type", "vehicle_type", "#8e5bb5")

a, b = st.columns(2)
pie = px.pie(summary("time_of_day", TIMES), names="time_of_day", values="count", hole=0.55)
show(a, pie, "Time of Day Share")
bar(b, "Yearly Accidents", "year", "#1e8449")

line = px.line(summary("month_name", MONTHS), x="month_name", y="count", markers=True, text="count")
line.update_traces(textposition="top center", line_color="#c0392b")
line.update_yaxes(rangemode="tozero")
show(st, line, "Monthly Accident Trend")

a, b = st.columns(2)
bar(a, "Injuries by District", "district", "#c0392b", value="injuries")
bar(b, "Injuries by Vehicle Type", "vehicle_type", "#b9770e", value="injuries")

a, b = st.columns(2)
bar(a, "Accidents by Day of Week", "day_name", "#5c6f82", order=DAYS)
heat = pd.crosstab(data.district, data.vehicle_type)
show(b, px.imshow(heat, text_auto=True, color_continuous_scale="Blues", aspect="auto"),
     "District × Vehicle Type")

# ---------- Data ----------
with st.expander("Filtered data dekhein"):
    st.dataframe(data, width="stretch", hide_index=True)
    st.download_button("Download CSV", data.to_csv(index=False), "filtered_accidents.csv", "text/csv")
