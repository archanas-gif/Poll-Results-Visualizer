import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(layout="wide")

st.title("Advanced Poll Analytics System")
st.caption("Real-time simulation of survey intelligence system")

# -----------------------------
# DATA
# -----------------------------
@st.cache_data
def load_data():
    np.random.seed(42)
    n = 2000

    return pd.DataFrame({
        "region": np.random.choice(["East", "West", "North", "South"], n),
        "age_group": np.random.choice(["18-25", "26-35", "36-50", "50+"], n),
        "option_selected": np.random.choice(
            ["Price", "Quality", "Brand", "Product A", "Product B", "Product C"], n
        )
    })

df = load_data()

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("Control Panel")

regions = st.sidebar.multiselect(
    "Region",
    df["region"].unique(),
    default=df["region"].unique()
)

ages = st.sidebar.multiselect(
    "Age Group",
    df["age_group"].unique(),
    default=df["age_group"].unique()
)

view = st.sidebar.radio("View Mode", ["Overview", "Deep Analysis"])

# -----------------------------
# FILTER DATA
# -----------------------------
filtered = df[
    (df["region"].isin(regions)) &
    (df["age_group"].isin(ages))
]

# -----------------------------
# DOWNLOAD REPORT (NEW FEATURE)
# -----------------------------
st.sidebar.subheader("Download Report")

csv_data = filtered.to_csv(index=False)

st.sidebar.download_button(
    label="📥 Download Filtered Data",
    data=csv_data,
    file_name="poll_report.csv",
    mime="text/csv"
)

# -----------------------------
# KPIs
# -----------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Responses", len(filtered))
col2.metric("Top Option", filtered["option_selected"].value_counts().idxmax())
col3.metric("Options Count", filtered["option_selected"].nunique())
col4.metric("Regions", filtered["region"].nunique())

# -----------------------------
# SUMMARY
# -----------------------------
st.subheader("Analytics Summary")

counts = filtered["option_selected"].value_counts()

lead = counts.iloc[0] - counts.iloc[1] if len(counts) > 1 else counts.iloc[0]
dominance = (counts.iloc[0] / len(filtered)) * 100

st.write(f"Lead Margin: {lead}")
st.write(f"Dominance Score: {round(dominance,2)}%")

if dominance > 40:
    st.success("Strong dominant option detected")
else:
    st.warning("Competitive distribution detected")

# -----------------------------
# DASHBOARD CHARTS
# -----------------------------
st.subheader("Poll Visualization Dashboard")

c1, c2 = st.columns(2)

# Bar Chart
fig_bar = px.bar(
    x=counts.index,
    y=counts.values,
    labels={"x": "Options", "y": "Votes"},
    title="Vote Distribution"
)
c1.plotly_chart(fig_bar, use_container_width=True)

# Pie Chart
fig_pie = px.pie(
    values=counts.values,
    names=counts.index,
    title="Vote Share"
)
c2.plotly_chart(fig_pie, use_container_width=True)

# -----------------------------
# REGION ANALYSIS
# -----------------------------
region = pd.crosstab(filtered["region"], filtered["option_selected"])

fig_region = px.bar(
    region,
    title="Region Behavior",
    barmode="stack"
)
st.plotly_chart(fig_region, use_container_width=True)

# -----------------------------
# AGE ANALYSIS
# -----------------------------
age = pd.crosstab(filtered["age_group"], filtered["option_selected"])

fig_age = px.bar(
    age,
    title="Age Behavior",
    barmode="group"
)
st.plotly_chart(fig_age, use_container_width=True)

# -----------------------------
# INSIGHTS
# -----------------------------
st.subheader("Executive Insights")

top = counts.idxmax()
st.write(f"Most Preferred Option: {top}")

if dominance < 40:
    st.warning("No dominant option. Market is fragmented.")
else:
    st.success("Clear winner detected.")

st.markdown("""
### Business Recommendations
- Focus marketing on top segment
- Improve weaker segments
- Use demographic targeting
""")