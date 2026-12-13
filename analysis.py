import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def clean(raw):
    df = raw.copy()
    required = ["InvoiceNo", "StockCode", "Description", "Quantity", "InvoiceDate", "UnitPrice", "CustomerID", "Country"]
    if not set(required).issubset(df.columns):
        raise ValueError("Unexpected dataset schema")
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
    for col in ["Quantity", "UnitPrice"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["InvoiceNo"] = df["InvoiceNo"].astype("string").str.strip()
    cancelled = df["InvoiceNo"].str.upper().str.startswith("C", na=False)
    valid = (~cancelled & df["InvoiceNo"].notna() & df["InvoiceNo"].ne("") &
             df["InvoiceDate"].notna() & np.isfinite(df["Quantity"]) &
             np.isfinite(df["UnitPrice"]) & df["Quantity"].gt(0) & df["UnitPrice"].gt(0))
    sales = df.loc[valid].copy()
    sales["Revenue"] = sales["Quantity"] * sales["UnitPrice"]
    quality = {"raw_rows": len(raw), "exact_duplicate_rows": int(raw.duplicated().sum()),
               "missing_customer_ids": int(raw.CustomerID.isna().sum()),
               "cancellation_lines": int(cancelled.sum()), "excluded_rows": len(raw)-len(sales)}
    return sales, quality

def summarize(sales):
    if sales.empty:
        raise ValueError("No eligible sales")
    orders = sales.groupby("InvoiceNo")["Revenue"].sum()
    return {"gross_sales_gbp": round(float(orders.sum()), 2), "orders": int(len(orders)),
            "known_customers": int(sales.CustomerID.nunique()),
            "average_order_value_gbp": round(float(orders.mean()), 2),
            "units": int(sales.Quantity.sum())}

def run(path, output):
    raw = pd.read_excel(path)
    sales, quality = clean(raw)
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    kpis = summarize(sales)
    monthly = sales.groupby(sales.InvoiceDate.dt.to_period("M"))["Revenue"].sum()
    countries = sales.groupby("Country")["Revenue"].sum().nlargest(10)
    products = sales.groupby("StockCode")["Revenue"].sum().nlargest(10)
    for name, series in [("monthly_sales", monthly), ("top_countries", countries), ("top_product_codes", products)]:
        series.to_csv(output / (name + ".csv"))
        ax = series.plot(kind="bar", figsize=(10, 5), title=name.replace("_", " ").title())
        ax.set_ylabel("Gross sales (GBP)")
        plt.tight_layout()
        plt.savefig(output / (name + ".png"), dpi=150)
        plt.close()
    (output / "summary.json").write_text(json.dumps({"quality": quality, "kpis": kpis}, indent=2))
    print(json.dumps({"quality": quality, "kpis": kpis}, indent=2))
    return kpis

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", default="outputs")
    args = parser.parse_args()
    run(args.input, args.output)
