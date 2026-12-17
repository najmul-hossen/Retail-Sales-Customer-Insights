import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "retail_sales.csv"
if not DATA.exists():
    raise SystemExit("Dataset not found. Run: python generate_data.py")

df = pd.read_csv(DATA, parse_dates=["order_date"])
print("Shape:", df.shape)
print("Missing values:\n", df.isna().sum())
df["customer_age"] = df["customer_age"].fillna(df["customer_age"].median())
df = df.drop_duplicates(subset=["order_id"])
df["order_month"] = df["order_date"].dt.to_period("M").astype(str)

kpis = {
    "Total Revenue": round(df["net_sales"].sum(), 2),
    "Total Orders": int(df["order_id"].nunique()),
    "Unique Customers": int(df["customer_id"].nunique()),
    "Average Order Value": round(df.groupby("order_id")["net_sales"].sum().mean(), 2),
    "Units Sold": int(df["quantity"].sum()),
}
print("\nKPI SUMMARY")
for key, value in kpis.items():
    print(f"{key}: {value}")

out = ROOT / "reports"
out.mkdir(exist_ok=True)
monthly = df.groupby("order_month", as_index=False)["net_sales"].sum()
category = df.groupby("category", as_index=False).agg(
    revenue=("net_sales", "sum"), units=("quantity", "sum"),
    orders=("order_id", "nunique")
).sort_values("revenue", ascending=False)
region = df.groupby("region", as_index=False)["net_sales"].sum().sort_values("net_sales", ascending=False)
channel = df.groupby("sales_channel", as_index=False)["net_sales"].sum()
age_bins = [0, 24, 34, 44, 54, 100]
age_labels = ["18-24", "25-34", "35-44", "45-54", "55+"]
df["age_group"] = pd.cut(df["customer_age"], bins=age_bins, labels=age_labels)
age = df.groupby("age_group", observed=False)["net_sales"].sum().reset_index(name="revenue")

monthly.to_csv(out / "monthly_revenue.csv", index=False)
category.to_csv(out / "category_performance.csv", index=False)
region.to_csv(out / "regional_performance.csv", index=False)
channel.to_csv(out / "channel_performance.csv", index=False)
age.to_csv(out / "age_group_performance.csv", index=False)

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(monthly["order_month"], monthly["net_sales"], marker="o")
ax.set(title="Monthly Net Revenue", xlabel="Month", ylabel="Net Revenue")
ax.tick_params(axis="x", rotation=60)
fig.tight_layout()
fig.savefig(out / "monthly_revenue.png", dpi=150)
plt.close(fig)
for frame, col, title, filename in [
    (category, "category", "Revenue by Category", "category_revenue.png"),
    (region, "region", "Revenue by Region", "regional_revenue.png"),
    (channel, "sales_channel", "Revenue by Sales Channel", "channel_revenue.png"),
]:
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(frame[col], frame["revenue"] if "revenue" in frame else frame["net_sales"])
    ax.set(title=title, ylabel="Net Revenue")
    fig.tight_layout()
    fig.savefig(out / filename, dpi=150)
    plt.close(fig)
print("\nAnalysis outputs saved in reports/")
