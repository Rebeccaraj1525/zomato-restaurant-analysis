import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ── Load Data ─────────────────────────────────────
df = pd.read_csv("zomato.csv", encoding="latin1")

# ── Basic Info ────────────────────────────────────
print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())
print("\nMissing Values:")
print(df.isnull().sum())
print("\nBasic Stats:")
print(df.describe())

# ── Chart 1: Top 10 Cities by Restaurant Count ────
plt.figure(figsize=(12, 6))
top_cities = df['City'].value_counts().head(10)
sns.barplot(x=top_cities.values, y=top_cities.index, palette="Blues_r")
plt.title("Top 10 Cities by Number of Restaurants", fontsize=16, fontweight="bold")
plt.xlabel("Number of Restaurants", fontsize=13)
plt.ylabel("City", fontsize=13)
plt.tight_layout()
plt.savefig("chart1_top_cities.png", dpi=150)
plt.show()
print("Chart 1 done ✅")

# ── Chart 2: Rating Distribution ──────────────────
plt.figure(figsize=(10, 5))
df["Aggregate rating"].hist(bins=20, color="#2196F3", edgecolor="white")
plt.title("Distribution of Restaurant Ratings", fontsize=16, fontweight="bold")
plt.xlabel("Rating", fontsize=13)
plt.ylabel("Number of Restaurants", fontsize=13)
plt.tight_layout()
plt.savefig("chart2_rating_distribution.png", dpi=150)
plt.show()
print("Chart 2 done ✅")

# ── Chart 3: Top 10 Cuisines ──────────────────────
plt.figure(figsize=(12, 6))
top_cuisines = df["Cuisines"].value_counts().head(10)
sns.barplot(x=top_cuisines.values, y=top_cuisines.index, palette="Oranges_r")
plt.title("Top 10 Most Popular Cuisines", fontsize=16, fontweight="bold")
plt.xlabel("Number of Restaurants", fontsize=13)
plt.ylabel("Cuisine", fontsize=13)
plt.tight_layout()
plt.savefig("chart3_top_cuisines.png", dpi=150)
plt.show()
print("Chart 3 done ✅")

# ── Chart 4: Online Delivery vs Ratings ───────────
plt.figure(figsize=(8, 5))
sns.boxplot(x="Has Online delivery", y="Aggregate rating",
            data=df, palette=["#FF7043", "#4CAF50"])
plt.title("Online Delivery vs Restaurant Ratings", fontsize=16, fontweight="bold")
plt.xlabel("Has Online Delivery", fontsize=13)
plt.ylabel("Rating", fontsize=13)
plt.tight_layout()
plt.savefig("chart4_delivery_vs_rating.png", dpi=150)
plt.show()
print("Chart 4 done ✅")

# ── Chart 5: Top 10 Countries by Restaurants ──────
plt.figure(figsize=(12, 6))
top_countries = df["Country Code"].value_counts().head(10)
sns.barplot(x=top_countries.values, y=top_countries.index.astype(str),
            palette="Greens_r")
plt.title("Top 10 Countries by Number of Restaurants", fontsize=16, fontweight="bold")
plt.xlabel("Number of Restaurants", fontsize=13)
plt.ylabel("Country Code", fontsize=13)
plt.tight_layout()
plt.savefig("chart5_top_countries.png", dpi=150)
plt.show()
print("Chart 5 done ✅")

# ── Chart 6: Price Range Distribution ─────────────
plt.figure(figsize=(8, 5))
price_counts = df["Price range"].value_counts().sort_index()
colors = ["#4CAF50", "#2196F3", "#FF7043", "#9C27B0"]
plt.bar(["Budget\n(1)", "Mid Range\n(2)", "Expensive\n(3)", "Luxury\n(4)"],
        price_counts.values, color=colors, edgecolor="white")
plt.title("Restaurant Price Range Distribution", fontsize=16, fontweight="bold")
plt.xlabel("Price Range", fontsize=13)
plt.ylabel("Number of Restaurants", fontsize=13)
plt.tight_layout()
plt.savefig("chart6_price_range.png", dpi=150)
plt.show()
print("Chart 6 done ✅")

print("\n🎉 All 6 charts saved successfully!")