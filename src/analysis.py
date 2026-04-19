import pandas as pd

# -----------------------------
# LOAD DATA
# -----------------------------
def load_data(path="data/poll_data.csv"):
    return pd.read_csv(path)


# -----------------------------
# CLEAN DATA
# -----------------------------
def clean_data(df):
    df = df.dropna().copy()
    df["date"] = pd.to_datetime(df["date"])
    return df


# -----------------------------
# KPIs
# -----------------------------
def calculate_kpis(df):
    return {
        "total": len(df),
        "top_option": df["option_selected"].value_counts().idxmax(),
        "options_count": df["option_selected"].nunique(),
        "regions_count": df["region"].nunique()
    }


# -----------------------------
# DISTRIBUTION
# -----------------------------
def vote_distribution(df):
    counts = df["option_selected"].value_counts()
    percentage = (counts / len(df)) * 100

    return pd.DataFrame({
        "Votes": counts,
        "Percentage": percentage.round(2)
    })


# -----------------------------
# REGION ANALYSIS
# -----------------------------
def region_analysis(df):
    return pd.crosstab(df["region"], df["option_selected"])


# -----------------------------
# AGE ANALYSIS
# -----------------------------
def age_analysis(df):
    return pd.crosstab(df["age_group"], df["option_selected"])


# -----------------------------
# INSIGHTS
# -----------------------------
def generate_insights(df):
    counts = df["option_selected"].value_counts()

    top_option = counts.idxmax()
    lead_margin = counts.iloc[0] - counts.iloc[1] if len(counts) > 1 else counts.iloc[0]
    dominance = (counts.iloc[0] / len(df)) * 100

    return {
        "top_option": top_option,
        "lead_margin": int(lead_margin),
        "dominance_score": round(dominance, 2),
        "market_status": "Dominant" if dominance > 40 else "Fragmented"
    }