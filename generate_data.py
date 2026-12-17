"""Generate a reproducible synthetic retail transaction dataset."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "data" / "retail_sales.csv"
rng = np.random.default_rng(42)

n = 1200
categories = {
    "Electronics": ["Headphones", "Smart Watch", "Keyboard", "Mouse"],
    "Home & Kitchen": ["Lamp", "Storage Box", "Cookware", "Blender"],
    "Sports": ["Yoga Mat", "Football", "Water Bottle", "Dumbbells"],
    "Clothing": ["T-Shirt", "Jeans", "Sneakers", "Jacket"],
    "Beauty": ["Skincare Set", "Perfume", "Hair Dryer", "Lotion"],
}
category_names = list(categories)
category = rng.choice(category_names, n, p=[.24, .22, .17, .21, .16])
product = [rng.choice(categories[c]) for c in category]
dates = pd.to_datetime(rng.integers(
    pd.Timestamp("2024-01-01").value // 10**9,
    pd.Timestamp("2025-12-31").value // 10**9,
    n
), unit="s").normalize()
quantity = rng.integers(1, 6, n)
price_ranges = {
    "Electronics": (25, 350), "Home & Kitchen": (12, 180),
    "Sports": (8, 120), "Clothing": (15, 160), "Beauty": (8, 100)
}
unit_price = np.array([rng.uniform(*price_ranges[c]) for c in category]).round(2)
discount_rate = rng.choice([0, .05, .10, .15, .20], n, p=[.25, .25, .25, .15, .10])
gross_sales = (quantity * unit_price).round(2)
discount_amount = (gross_sales * discount_rate).round(2)
net_sales = (gross_sales - discount_amount).round(2)

df = pd.DataFrame({
    "order_id": [f"ORD{i:05d}" for i in range(1, n + 1)],
    "order_date": dates,
    "customer_id": [f"CUST{x:04d}" for x in rng.integers(1, 297, n)],
    "customer_age": rng.choice(np.append(np.arange(18, 71), np.nan), n),
    "customer_gender": rng.choice(["Female", "Male", "Other"], n, p=[.49, .48, .03]),
    "region": rng.choice(["North", "South", "East", "West"], n),
    "sales_channel": rng.choice(["Online", "In-store"], n),
    "category": category,
    "product": product,
    "quantity": quantity,
    "unit_price": unit_price,
    "discount_rate": discount_rate,
    "gross_sales": gross_sales,
    "discount_amount": discount_amount,
    "net_sales": net_sales,
})
df["order_month"] = df["order_date"].dt.to_period("M").astype(str)
OUT.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUT, index=False)
print(f"Created {len(df):,} synthetic rows: {OUT}")
