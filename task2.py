import pandas as pd
df = pd.read_csv("30910210201085-Library-task1_combined_data.csv")

# 1. Handle Orphan Records
book_col = 'book_id' if 'book_id' in df.columns else 'book_id_x'
df_cleaned = df.dropna(subset=['member_id', book_col]).copy()

# 2. Handle Missing Values
if 'neighborhood' in df_cleaned.columns:
    df_cleaned['neighborhood'] = df_cleaned['neighborhood'].fillna('Unknown')

# 3. Standardize Inconsistent Formatting
if 'neighborhood' in df_cleaned.columns:
    df_cleaned['neighborhood'] = df_cleaned['neighborhood'].str.strip()
    df_cleaned['neighborhood'] = df_cleaned['neighborhood'].str.title()
if 'membership_status' in df_cleaned.columns:
    df_cleaned['membership_status'] = df_cleaned['membership_status'].str.strip()
    df_cleaned['membership_status'] = df_cleaned['membership_status'].str.title()

# 4. Handle Duplicates
df_cleaned = df_cleaned.drop_duplicates()

# 5. Save Cleaned Dataset
df_cleaned.to_csv("30910210201085-Library-task2_cleaned_data.csv", index=False)

print("--- Task 2 Cleaned Dataset Saved Successfully ---")



