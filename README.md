📊 Poll Results Visualizer

🔍 Overview

The Poll Results Visualizer is an interactive data analytics dashboard that converts raw poll/survey data into meaningful insights using visualizations and KPIs.

This project simulates real-world survey analysis systems used in business, research, and decision-making.

---

❓ Problem Statement

Organizations collect large volumes of survey data, but raw data is difficult to interpret.

There is a need for a system that:

- Analyzes poll responses
- Visualizes trends
- Provides actionable insights

---

💡 Solution

This project provides:

- Automated data generation and processing
- Interactive dashboard for analysis
- Real-time filtering and visualization
- Insight generation for decision-making

---

🚀 Features

- 📌 Synthetic poll data generation
- 📊 KPI metrics (Total responses, Top option, etc.)
- 📈 Interactive charts (Bar, Pie, Region-wise, Age-wise)
- 🎯 Analytics summary (lead margin, dominance score)
- 🎛 Filters (Region, Age Group)
- 📥 Download filtered report (CSV)
- ⚡ Real-time dashboard using Streamlit

---

🛠 Tech Stack

- Python
- Pandas, NumPy
- Plotly (Visualization)
- Streamlit (Dashboard)
- Matplotlib / Seaborn (backend charts)

---

🏗 Project Structure

Poll-Results-Visualizer/
│
├── data/
├── src/
├── outputs/
├── images/
│
├── app.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md

---

▶️ How to Run

1. Install dependencies

pip install -r requirements.txt

2. Run the dashboard

streamlit run app.py

---

📊 Dashboard Screenshots
![Dashboard 1](images/Screenshot-1.png)
![Dashboard 2](images/Screenshot-2.png)
![Dashboard 3](images/screenshot-3.png)
![Dashboard 4](images/Screenshot-4.png)
![Dashboard 5](images/Screenshot-5.png)


---

📈 Key Insights

- Identifies the most preferred option
- Measures dominance and competition
- Compares regional and demographic behavior
- Enables data-driven decision making

---

🎯 Use Cases

- Election poll analysis
- Customer feedback surveys
- Employee satisfaction surveys
- Product preference analysis
- Academic or event feedback

---

🧠 Future Improvements

- Upload custom CSV data
- Export PDF reports
- Real-time data integration
- Advanced analytics (ML models)
- Power BI integration

---

👩‍💻 Author

Archana