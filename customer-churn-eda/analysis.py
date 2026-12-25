from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
ROOT = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
df = pd.read_csv(ROOT / "customers.csv")
assert df.customer_id.is_unique, "Customer IDs must be unique"
assert df.churned_next_30d.isin([0, 1]).all()
assert not df.isna().any().any(), "Review missing values before analysis"
df["recency_band"] = pd.cut(df.days_since_last_order, [-1, 30, 60, 90, float("inf")], labels=["0–30", "31–60", "61–90", "91+"])
df["support_band"] = pd.cut(df.support_tickets, [-1, 0, 2, 4, float("inf")], labels=["0", "1–2", "3–4", "5+"])
def summarize(key):
    result = df.groupby(key, observed=True).agg(customers=("customer_id", "count"), churned=("churned_next_30d", "sum"), avg_spend=("monthly_spend_inr", "mean"))
    result["churn_rate"] = result.churned / result.customers
    return result
recency = summarize("recency_band")
support = summarize("support_band")
out = ROOT / "outputs"
out.mkdir(exist_ok=True)
recency.to_csv(out / "recency_summary.csv")
support.to_csv(out / "support_summary.csv")
summary = {"customers": len(df), "churned": int(df.churned_next_30d.sum()), "churn_rate": float(df.churned_next_30d.mean()), "avg_spend_inr": float(df.monthly_spend_inr.mean())}
pd.DataFrame([summary]).to_csv(out / "kpis.csv", index=False)
assert recency.customers.sum() == support.customers.sum() == len(df)
assert recency.churned.sum() == support.churned.sum() == summary["churned"]
fig, axs = plt.subplots(1, 2, figsize=(11, 4))
for ax, result, title in zip(axs, [recency, support], ["Churn rate by recency (days)", "Churn rate by support tickets"]):
    ax.bar(result.index.astype(str), result.churn_rate * 100, color="#2B7190")
    ax.set_title(title); ax.set_ylabel("Churn rate (%)"); ax.set_ylim(0, 100)
    ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(out / "churn_charts.png", dpi=130)
plt.close(fig)
print(pd.DataFrame([summary]).to_string(index=False))
