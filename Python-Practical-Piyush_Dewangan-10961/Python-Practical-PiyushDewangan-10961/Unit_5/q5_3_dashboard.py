# Name     : Piyush Dewangan
# Roll No  : 10961
# Unit     : 5
# Question : 5.3 - Executive Business Analytics Dashboard
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(10961)

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = np.array([120, 135, 150, 145, 170, 180, 175, 190, 210, 220, 240, 260])   # Rs. thousands
expenses = np.array([90, 100, 110, 112, 125, 130, 128, 140, 150, 158, 170, 180])
profit = revenue - expenses
ad_spend = np.array([10, 12, 15, 14, 18, 20, 19, 22, 25, 27, 30, 34])
categories = ["Electronics", "Clothing", "Grocery", "Home", "Sports"]
category_sales = np.array([480, 360, 520, 290, 210])
order_values = rng.normal(loc=850, scale=250, size=300).clip(100, None)

plt.style.use("seaborn-v0_8-whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Executive Business Analytics Dashboard - 2026", fontsize=18, fontweight="bold")

# (1) Line plot
ax = axes[0, 0]
ax.plot(months, revenue, marker="o", color="#2980b9", linewidth=2, label="Revenue")
ax.plot(months, expenses, marker="s", color="#c0392b", linewidth=2, linestyle="--", label="Expenses")
ax.fill_between(months, expenses, revenue, color="#2980b9", alpha=0.1)
ax.set_title("Monthly Revenue vs Expenses")
ax.set_xlabel("Month")
ax.set_ylabel("Amount (Rs. thousands)")
ax.legend()

# (2) Scatter plot with trend line
ax = axes[0, 1]
ax.scatter(ad_spend, profit, s=90, c=profit, cmap="viridis", edgecolor="black", label="Months")
m, b = np.polyfit(ad_spend, profit, 1)
xs = np.linspace(ad_spend.min(), ad_spend.max(), 50)
ax.plot(xs, m * xs + b, color="red", linestyle=":", label=f"Trend (slope={m:.2f})")
ax.set_title("Ad Spend vs Profit")
ax.set_xlabel("Ad Spend (Rs. thousands)")
ax.set_ylabel("Profit (Rs. thousands)")
ax.legend()

# (3) Bar chart
ax = axes[1, 0]
bars = ax.bar(categories, category_sales, color=plt.cm.Set2.colors[:5], edgecolor="black", label="Sales")
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 8, str(bar.get_height()),
            ha="center", fontweight="bold")
ax.set_title("Category-wise Sales")
ax.set_xlabel("Category")
ax.set_ylabel("Sales (Rs. thousands)")
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{int(v):,}"))
ax.legend()

# (4) Histogram
ax = axes[1, 1]
ax.hist(order_values, bins=15, color="#8e44ad", edgecolor="white", alpha=0.85, label="Orders")
ax.axvline(order_values.mean(), color="orange", linewidth=2, label=f"Mean = Rs. {order_values.mean():.0f}")
ax.set_title("Order Value Distribution")
ax.set_xlabel("Order Value (Rs.)")
ax.set_ylabel("Number of Orders")
ax.legend()

fig.tight_layout(rect=[0, 0, 1, 0.96])
fig.savefig(os.path.join(BASE, "dashboard.png"), dpi=200)
print("Saved dashboard.png")
