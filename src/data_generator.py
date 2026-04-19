import pandas as pd
import numpy as np
import os

def generate_poll_data(n=2000, save_path="data/poll_data.csv"):
    np.random.seed(42)

    os.makedirs("data", exist_ok=True)

    data = {
        "respondent_id": range(1, n + 1),
        "region": np.random.choice(["East", "West", "North", "South"], n),
        "age_group": np.random.choice(["18-25", "26-35", "36-50", "50+"], n),
        "date": pd.date_range(start="2024-01-01", periods=n, freq="h"),  # ✅ FIXED
        "question": ["What matters most?"] * n,
        "option_selected": np.random.choice(
            ["Price", "Quality", "Brand", "Product A", "Product B", "Product C"], n
        )
    }

    df = pd.DataFrame(data)

    # Add realistic bias
    mask = df["age_group"] == "18-25"
    df.loc[mask, "option_selected"] = np.random.choice(
        ["Brand", "Product A", "Quality"], size=mask.sum()
    )

    df.to_csv(save_path, index=False)

    return df


if __name__ == "__main__":
    df = generate_poll_data()
    print("✅ Data Generated Successfully!")
    print(df.head())