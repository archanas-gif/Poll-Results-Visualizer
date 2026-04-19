from src.data_generator import generate_poll_data
from src.analysis import *
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create outputs folder
os.makedirs("outputs", exist_ok=True)

print("🚀 Generating Data...")
generate_poll_data()

# Load & clean
df = load_data()
df = clean_data(df)

# KPIs
kpis = calculate_kpis(df)
print("\n📊 KPIs:")
print(kpis)

# Distribution
summary = vote_distribution(df)
print("\n📈 Distribution:")
print(summary)

# -----------------------------
# VISUALS
# -----------------------------

# Bar
plt.figure()
sns.barplot(x=summary.index, y=summary["Votes"])
plt.title("Vote Distribution")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/bar_chart.png")
plt.show()

# Pie
plt.figure()
plt.pie(summary["Votes"], labels=summary.index, autopct="%1.1f%%")
plt.title("Vote Share")
plt.savefig("outputs/pie_chart.png")
plt.show()

# Region
region_df = region_analysis(df)
region_df.plot(kind="bar", stacked=True)
plt.title("Region Behavior")
plt.tight_layout()
plt.savefig("outputs/region_chart.png")
plt.show()

# Age
age_df = age_analysis(df)
age_df.plot(kind="bar")
plt.title("Age Behavior")
plt.tight_layout()
plt.savefig("outputs/age_chart.png")
plt.show()

# Insights
insights = generate_insights(df)
print("\n🧠 Insights:")
print(insights)