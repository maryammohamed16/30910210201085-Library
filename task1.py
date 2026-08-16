import sqlite3
import pandas as pd

# Load SQLite data
conn = sqlite3.connect("library.db")
members = pd.read_sql_query("SELECT * FROM members", conn)
checkouts = pd.read_sql_query("SELECT * FROM checkouts", conn)
books_sql = pd.read_sql_query("SELECT * FROM books", conn)
conn.close()

# 1. Merge checkouts, members and books
merged_members = pd.merge(checkouts, members, on='member_id', how='left')
books_json = pd.read_json('book_catalog.json')
books_full = pd.merge(books_sql, books_json, on='book_id', how='left')
full_data = pd.merge(merged_members, books_full, on='book_id', how='left')

# 3. Parse summer checkouts HTML
summer = pd.read_html('summer_checkouts.html')[0]
summer.columns = ['member_id', 'book_id', 'checkout_date']

# 4. Merge all data and export final file
combined = pd.concat([full_data, summer], ignore_index=True)
combined.to_csv('30910210201085-Library-task1_combined_data.csv', index=False)

print("--- CSV File Was Created Successfully ---")