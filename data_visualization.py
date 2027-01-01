import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("books_data.csv")

# Clean Price Column
df["Price"] = pd.to_numeric(
    df["Price"].astype(str).str.replace(r"[^0-9.]", "", regex=True),
    errors="coerce"
)

# Set Visualization Style
sns.set_style("whitegrid")

# 1. Top 10 Expensive Books
top_books = df.nlargest(10, "Price")

plt.figure(figsize=(10, 5))
sns.barplot(data=top_books, x="Price", y="Book Name")
plt.title("Top 10 Most Expensive Books")
plt.xlabel("Price (£)")
plt.ylabel("Book Name")
plt.tight_layout()
plt.savefig("top_10_expensive_books.png")
plt.show()

# 2. Average Price by Rating
rating_price = df.groupby("Rating")["Price"].mean().reset_index()

plt.figure(figsize=(8, 5))
sns.barplot(data=rating_price, x="Rating", y="Price")
plt.title("Average Book Price by Rating")
plt.xlabel("Book Rating")
plt.ylabel("Average Price (£)")
plt.tight_layout()
plt.savefig("average_price_by_rating.png")
plt.show()

# 3. Book Price Distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["Price"], bins=20, kde=True)
plt.title("Book Price Distribution")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("book_price_distribution.png")
plt.show()

# 4. Rating Distribution
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Rating",
              order=["One", "Two", "Three", "Four", "Five"])
plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("book_rating_distribution.png")
plt.show()

print("Data Visualization Completed Successfully!")