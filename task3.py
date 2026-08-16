import pandas as pd
df = pd.read_csv("task2_cleaned_data.csv")
# 1. Calculate borrowing counts per neighborhood
neighborhood_counts= df.groupby('neighborhood')['book_id_x'].count().sort_values(ascending=False)
print("--- Top Borrowing Neighborhoods ---")
print(neighborhood_counts)
# 2. Find the most borrowed books
top_books = df.groupby('book_id_x')['neighborhood'].count().sort_values(ascending=False).head(5)
print("--- Most Borrowed Books --- ")
print(top_books)
