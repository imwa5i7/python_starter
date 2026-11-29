import numpy as np
import pandas as pd

np.random.seed(42)

n = 500

df = pd.DataFrame({
    "age": np.random.randint(18, 61, n),
    "daily_usage_hours": np.round(np.random.uniform(0.5, 8.0, n), 2),
    "monthly_spend": np.round(np.random.uniform(0, 5000, n), 2),
    "sessions_per_week": np.random.randint(1, 31, n),
    "app_rating": np.round(np.random.uniform(1.0, 5.0, n), 1),
    "subscription": np.random.choice(
        ["Free", "Basic", "Premium"],
        n,
        p=[0.50, 0.30, 0.20]
    ),
    "device": np.random.choice(
        ["Android", "iOS"],
        n
    ),
    "gender": np.random.choice(
        ["Male", "Female"],
        n
    ),
    "city": np.random.choice(
        ["Peshawar", "Islamabad", "Lahore", "Karachi", "Quetta"],
        n
    ),
    "payment_method": np.random.choice(
        ["Cash", "Card", "JazzCash", "Easypaisa"],
        n
    )
})

# Create churn based partly on user behavior
churn_probability = (
    0.45
    - 0.04 * df["daily_usage_hours"]
    - 0.01 * df["sessions_per_week"]
    + 0.03 * df["age"]
    + 0.04 * (df["app_rating"] < 3)
)

churn_probability = np.clip(churn_probability, 0.05, 0.85)

df["churn"] = np.where(
    np.random.random(n) < churn_probability,
    "Yes",
    "No"
)

df.head()


print("Shape:", df.shape)

print(df.head())

df.info()

# Add missing values
df.loc[np.random.choice(df.index, 10, replace=False), "monthly_spend"] = np.nan
df.loc[np.random.choice(df.index, 8, replace=False), "subscription"] = np.nan
df.loc[np.random.choice(df.index, 7, replace=False), "city"] = np.nan

# Add a few outliers
df.loc[0, "monthly_spend"] = 25000
df.loc[1, "daily_usage_hours"] = 18
df.loc[2, "sessions_per_week"] = 100

# Add duplicate rows
df = pd.concat([df, df.iloc[[10, 20, 30]]], ignore_index=True)

print("Final shape:", df.shape)


df.to_csv("mobile_app_user_churn.csv", index=False)

print("Dataset saved successfully.")


