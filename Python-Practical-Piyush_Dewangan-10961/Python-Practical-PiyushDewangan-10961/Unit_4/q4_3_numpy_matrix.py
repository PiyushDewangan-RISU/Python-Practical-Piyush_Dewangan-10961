# Name     : Piyush Dewangan
# Roll No  : 10961
# Unit     : 4
# Question : 4.3 - NumPy Numerical Sales Matrix Analyzer
import numpy as np

rng = np.random.default_rng(10961)
STORES = ["Store A", "Store B", "Store C", "Store D"]

# 1D array of 120 values -> (30, 4) matrix; a few invalid entries (-1) injected
flat = rng.integers(200, 1000, size=120)
flat[[7, 45, 98]] = -1
data = flat.reshape(30, 4)                 # 30 days x 4 stores
weekly = data.reshape(3, 10, 4)            # 3 blocks of 10 days x 4 stores
print("1D shape:", flat.shape, "| matrix:", data.shape, "| weekly view:", weekly.shape)

# ---- Replace invalid values with masked column medians ----
masked = np.ma.masked_less(data, 0)
medians = np.ma.median(masked, axis=0)
clean = np.where(data < 0, medians, data).astype(float)
print("\nInvalid values replaced with store medians:", medians)

# ---- Statistics ----
print("\nColumn-wise (per store):")
print("  Sum   :", clean.sum(axis=0))
print("  Mean  :", clean.mean(axis=0).round(2))
print("  Std   :", clean.std(axis=0).round(2))
print("  Best day (argmax):", clean.argmax(axis=0) + 1)
print("Row-wise (per day), first 5 days:")
print("  Sum   :", clean.sum(axis=1)[:5])
print("  Mean  :", clean.mean(axis=1)[:5].round(2))
print("  Best store (argmax):", [STORES[i] for i in clean.argmax(axis=1)[:5]])

# ---- Slicing ----
print("\nBlock 2 (days 11-20), Store B & C:\n", clean[10:20, 1:3])
print("Last 5 days of Store D:", clean[-5:, 3])
print("Every 5th day, all stores:\n", clean[::5])
print("Block-1 mean per store:", clean[:10].mean(axis=0).round(2))

# ---- Boolean indexing: outliers above 90th percentile ----
p90 = np.percentile(clean, 90)
outliers = clean[clean > p90]
print(f"\n90th percentile = {p90:.2f}; outliers ({outliers.size}):", outliers)
rows, cols = np.where(clean > p90)
for r, c in zip(rows, cols):
    print(f"  Day {r + 1}, {STORES[c]}: {clean[r, c]:.0f}")

# ---- Broadcasting ----
share = clean / clean.sum(axis=1, keepdims=True) * 100     # % share per day
print("\nPercentage share of first 3 days:\n", share[:3].round(2))
tax_rates = np.array([1.05, 1.12, 1.18, 1.18])             # per-store tax factor
print("With store-wise tax, first 3 days:\n", (clean * tax_rates)[:3].round(2))
normalized = (clean - clean.mean(axis=0)) / clean.std(axis=0)
print("Normalized (z-score) first 3 days:\n", normalized[:3].round(2))
